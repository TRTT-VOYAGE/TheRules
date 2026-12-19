#!/usr/bin/env node
/**
 * Build a public-only TRTT Voyage Spider Web registry snapshot.
 *
 * The script reads only GitHub's public user-repository endpoint. It never
 * requests private repository data, reads secrets from source files, or writes
 * to GitHub. The workflow that calls it is responsible for opening a PR.
 */
import { readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const OWNER = process.env.GITHUB_ACCOUNT_LOGIN || "TRTT-VOYAGE";
const OUTPUT_FILE = process.env.OUTPUT_FILE || "registry/public-spider-web-graph.json";
const API_URL = process.env.GITHUB_API_URL || "https://api.github.com";
const MAX_PAGES = 10;
const PER_PAGE = 100;

function safeRepoName(value) {
  return typeof value === "string" &&
    /^[A-Za-z0-9_.-]+$/.test(value) &&
    value !== "." &&
    value !== "..";
}

function copyReviewedMetadata(previous = {}) {
  const metadata = {};
  for (const key of ["hub", "classification", "project_category", "readme_review_status", "category_evidence"]) {
    if (Object.hasOwn(previous, key)) metadata[key] = previous[key];
  }
  return metadata;
}

export function buildRegistry(existing, repositories, observedDate = new Date().toISOString().slice(0, 10), pages = 1) {
  if (!existing || !Array.isArray(existing.nodes)) {
    throw new Error("Existing registry must contain a nodes array.");
  }
  if (!Array.isArray(repositories)) {
    throw new Error("Public repository response must be an array.");
  }

  const previousById = new Map(existing.nodes.map((node) => [node.id, node]));
  const nodes = repositories
    .filter((repo) => repo && repo.private === false && repo.fork !== true)
    .filter((repo) => repo.owner?.login?.toLowerCase() === OWNER.toLowerCase())
    .map((repo) => {
      if (!safeRepoName(repo.name)) {
        throw new Error("GitHub returned a repository name outside the accepted public slug format.");
      }
      const id = `${OWNER}/${repo.name}`;
      const previous = previousById.get(id) || {};
      return {
        id,
        name: repo.name,
        url: `https://github.com/${OWNER}/${repo.name}`,
        default_branch: typeof repo.default_branch === "string" ? repo.default_branch : null,
        visibility: "public",
        archived: repo.archived === true,
        fork: false,
        ...copyReviewedMetadata(previous),
        classification: previous.classification || "UNCLASSIFIED_AUTOMATED_DISCOVERY",
        audit_status: "METADATA_ONLY_NOT_AUDITED",
        project_category: previous.project_category ?? null,
        readme_review_status: previous.readme_review_status || "NOT_REVIEWED",
      };
    })
    .sort((a, b) => a.id.localeCompare(b.id));

  const ids = new Set(nodes.map((node) => node.id));
  if (nodes.length === 0) throw new Error("Public repository discovery returned no eligible repositories.");
  if (ids.size !== nodes.length) throw new Error("Duplicate repository identifiers were returned.");

  const edgeMap = new Map();
  for (const edge of Array.isArray(existing.edges) ? existing.edges : []) {
    if (ids.has(edge.source) && ids.has(edge.target)) {
      edgeMap.set([edge.source, edge.target, edge.relationship].join("|"), edge);
    }
  }
  const discoveryHub = `${OWNER}/TRTT-VOYAGE-DISCOVERY-HUB`;
  if (ids.has(discoveryHub)) {
    for (const node of nodes) {
      if (node.id === discoveryHub) continue;
      const key = [discoveryHub, node.id, "public_portfolio_listing"].join("|");
      if (!edgeMap.has(key)) {
        edgeMap.set(key, {
          source: discoveryHub,
          target: node.id,
          relationship: "public_portfolio_listing",
          status: "VERIFIED_FROM_PUBLIC_GITHUB_REPOSITORY_METADATA",
          dependency: false,
        });
      }
    }
  }
  const edges = [...edgeMap.values()].sort((a, b) => a.target.localeCompare(b.target));

  const registry = {
    schema_version: existing.schema_version || "1.0.0",
    graph_id: existing.graph_id || "trtt-voyage-public-spider-web",
    observed_date: observedDate,
    source: {
      type: "GitHub public user repositories REST API",
      query: `GET /users/${OWNER}/repos?type=public&sort=updated&per_page=${PER_PAGE}`,
      pages,
      returned_non_fork_records: nodes.length,
      public_records_included: nodes.length,
      private_records: "EXCLUDED_WITHOUT_PUBLIC_IDENTIFIERS_OR_COUNTS",
    },
    privacy: {
      public_registry_only: true,
      private_repository_names_urls_metadata_and_counts_excluded: true,
    },
    semantics: existing.semantics || {
      edges: "Public portfolio directory links only; not technical dependencies, runtime integrations, code ownership, or proof of operational connectivity.",
      unclassified_nodes: "Require repository README/source inspection before assigning a hub or dependency relationship.",
    },
    hub_roles: existing.hub_roles || {},
    nodes,
    edges,
  };

  validateRegistry(registry);
  return registry;
}

export function validateRegistry(registry) {
  if (!registry || !Array.isArray(registry.nodes) || registry.nodes.length === 0) {
    throw new Error("Registry must contain at least one node.");
  }
  const ids = new Set();
  for (const node of registry.nodes) {
    if (node.visibility !== "public" || node.fork !== false) {
      throw new Error("Registry contains a non-public or fork record.");
    }
    if (!/^[A-Za-z0-9_.-]+\/[A-Za-z0-9_.-]+$/.test(node.id || "") || !node.id.startsWith(`${OWNER}/`)) {
      throw new Error("Registry contains an invalid repository identifier.");
    }
    if (node.url !== `https://github.com/${node.id}`) {
      throw new Error("Registry URL does not match its canonical repository identifier.");
    }
    if (ids.has(node.id)) throw new Error("Registry contains duplicate repository identifiers.");
    ids.add(node.id);
    if (Object.hasOwn(node, "private")) throw new Error("Registry must not publish a private flag.");
  }
  if (registry.source?.public_records_included !== registry.nodes.length) {
    throw new Error("Public record count does not match the node list.");
  }
  for (const edge of registry.edges || []) {
    if (!ids.has(edge.source) || !ids.has(edge.target)) throw new Error("Registry contains an edge to a missing repository.");
  }
  if (registry.source?.private_records !== "EXCLUDED_WITHOUT_PUBLIC_IDENTIFIERS_OR_COUNTS") {
    throw new Error("Private repository data boundary is missing.");
  }
  return true;
}

export async function fetchPublicRepositories(fetchImpl = fetch) {
  const all = [];
  for (let page = 1; page <= MAX_PAGES; page += 1) {
    const url = new URL(`${API_URL}/users/${encodeURIComponent(OWNER)}/repos`);
    url.search = new URLSearchParams({
      type: "public",
      sort: "updated",
      per_page: String(PER_PAGE),
      page: String(page),
    }).toString();

    const headers = {
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
      "User-Agent": "TRTT-Public-Registry-Refresh",
    };
    if (process.env.GITHUB_TOKEN) headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;

    const response = await fetchImpl(url, { headers });
    if (!response.ok) {
      throw new Error(`GitHub public repository request failed: HTTP ${response.status}`);
    }
    const batch = await response.json();
    if (!Array.isArray(batch)) throw new Error("GitHub returned an unexpected repository payload.");
    all.push(...batch.filter((repo) => repo?.private === false && repo?.fork !== true));
    if (batch.length < PER_PAGE) return { repositories: all, pages: page };
  }
  throw new Error("Repository pagination reached the safety ceiling; refusing to publish a possibly truncated registry.");
}

async function main() {
  const existing = JSON.parse(await readFile(OUTPUT_FILE, "utf8"));
  const { repositories, pages } = await fetchPublicRepositories();
  const registry = buildRegistry(existing, repositories, new Date().toISOString().slice(0, 10), pages);
  await writeFile(OUTPUT_FILE, `${JSON.stringify(registry, null, 2)}\n`, "utf8");
  console.log(`PASS: generated ${registry.nodes.length} public non-fork records across ${pages} page(s); private records were excluded.`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  main().catch((error) => {
    console.error(`FAIL: ${error.message}`);
    process.exitCode = 1;
  });
}

#!/usr/bin/env node
/**
 * Build a public-only TRTT Voyage Spider Web registry snapshot.
 *
 * Reads only GitHub's public user-repository endpoint. Stable GitHub numeric
 * repository IDs preserve reviewed metadata across repository renames.
 * Existing evidence edges are retained only when both endpoints still exist.
 * This generator never writes to GitHub; the workflow proposes changes by PR.
 */
import { readFile, writeFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const OWNER = process.env.GITHUB_ACCOUNT_LOGIN || "TRTT-VOYAGE";
const OUTPUT_FILE = process.env.OUTPUT_FILE || "registry/public-spider-web-graph.json";
const API_URL = process.env.GITHUB_API_URL || "https://api.github.com";
const MAX_PAGES = 10;
const PER_PAGE = 100;
const REVIEWED_KEYS = ["hub", "classification", "project_category", "readme_review_status", "category_evidence"];

function safeRepoName(value) {
  return typeof value === "string" && /^[A-Za-z0-9_.-]+$/.test(value) && value !== "." && value !== "..";
}

function copyReviewedMetadata(previous = {}) {
  const metadata = {};
  for (const key of REVIEWED_KEYS) {
    if (Object.hasOwn(previous, key)) metadata[key] = previous[key];
  }
  return metadata;
}

function repositoryIdentity(repo) {
  const login = repo?.owner?.login;
  if (typeof login !== "string" || login.toLowerCase() !== OWNER.toLowerCase()) {
    throw new Error("Repository owner does not match the configured account.");
  }
  if (!Number.isSafeInteger(repo.id) || repo.id <= 0) {
    throw new Error("GitHub repository response is missing a stable numeric repository ID.");
  }
  if (!safeRepoName(repo.name)) {
    throw new Error("GitHub returned a repository name outside the accepted public slug format.");
  }
  return { id: `${login}/${repo.name}`, repository_id: repo.id, owner: login };
}

export function buildRegistry(existing, repositories, observedDate = new Date().toISOString().slice(0, 10), pages = 1) {
  if (!existing || !Array.isArray(existing.nodes)) throw new Error("Existing registry must contain a nodes array.");
  if (!Array.isArray(repositories)) throw new Error("Public repository response must be an array.");

  const previousByRepositoryId = new Map(
    existing.nodes.filter((node) => Number.isSafeInteger(node.repository_id)).map((node) => [node.repository_id, node])
  );
  const previousByCanonicalId = new Map(existing.nodes.map((node) => [node.id, node]));
  const eligible = repositories.filter((repo) =>
    repo && repo.private === false && repo.fork !== true &&
    repo.owner?.login?.toLowerCase() === OWNER.toLowerCase()
  );

  const seenRepositoryIds = new Set();
  const nodes = eligible.map((repo) => {
    const identity = repositoryIdentity(repo);
    if (seenRepositoryIds.has(identity.repository_id)) throw new Error("Duplicate stable repository IDs were returned.");
    seenRepositoryIds.add(identity.repository_id);
    const previous = previousByRepositoryId.get(identity.repository_id) ||
      previousByCanonicalId.get(identity.id) || {};
    return {
      id: identity.id,
      repository_id: identity.repository_id,
      name: repo.name,
      url: `https://github.com/${identity.id}`,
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
  }).sort((a, b) => a.id.localeCompare(b.id));

  if (nodes.length === 0) throw new Error("Public repository discovery returned no eligible repositories.");

  const currentIds = new Set(nodes.map((node) => node.id));
  const oldIdByRepositoryId = new Map(
    existing.nodes.filter((node) => Number.isSafeInteger(node.repository_id)).map((node) => [node.repository_id, node.id])
  );
  const newIdByRepositoryId = new Map(nodes.map((node) => [node.repository_id, node.id]));

  // Preserve README evidence edges in their canonical {from,to} format.
  // Legacy {source,target} records are normalized without changing semantics.
  const edgeMap = new Map();
  for (const original of Array.isArray(existing.edges) ? existing.edges : []) {
    const from = original.from ?? original.source;
    const to = original.to ?? original.target;
    const fromNode = existing.nodes.find((node) => node.id === from);
    const toNode = existing.nodes.find((node) => node.id === to);
    const canonicalFrom = fromNode?.repository_id ? newIdByRepositoryId.get(fromNode.repository_id) : from;
    const canonicalTo = toNode?.repository_id ? newIdByRepositoryId.get(toNode.repository_id) : to;
    if (!currentIds.has(canonicalFrom) || !currentIds.has(canonicalTo)) continue;
    const edge = { ...original, from: canonicalFrom, to: canonicalTo };
    delete edge.source;
    delete edge.target;
    const key = [edge.from, edge.to, edge.relationship, edge.evidence_scan_id || "", edge.source_line || ""].join("|");
    edgeMap.set(key, edge);
  }

  // Re-key canonical hub roles by stable repository ID so renames cannot
  // leave a stale owner/name reference in the routing map.
  const hubRoles = {};
  for (const [role, oldCanonicalId] of Object.entries(existing.hub_roles || {})) {
    const oldNode = existing.nodes.find((node) => node.id === oldCanonicalId);
    const stableId = oldNode?.repository_id;
    const currentCanonicalId = stableId ? newIdByRepositoryId.get(stableId) : null;
    if (currentCanonicalId) hubRoles[role] = currentCanonicalId;
  }
  for (const node of nodes) {
    if (node.hub && !hubRoles[node.hub]) hubRoles[node.hub] = node.id;
  }

  const priorSource = existing.source || {};
  const registry = {
    ...existing,
    schema_version: existing.schema_version || "1.0.0",
    graph_id: existing.graph_id || "trtt-voyage-public-spider-web",
    observed_date: observedDate,
    source: {
      ...priorSource,
      type: "GitHub public user repositories REST API",
      query: `GET /users/${OWNER}/repos?type=public&sort=updated&per_page=${PER_PAGE}`,
      pages,
      returned_non_fork_records: nodes.length,
      public_records_included: nodes.length,
      private_records: "EXCLUDED_WITHOUT_PUBLIC_IDENTIFIERS_OR_COUNTS",
    },
    privacy: {
      ...(existing.privacy || {}),
      public_registry_only: true,
      private_repository_names_urls_metadata_and_counts_excluded: true,
    },
    hub_roles: hubRoles,
    nodes,
    edges: [...edgeMap.values()].sort((a, b) => a.from.localeCompare(b.from) || a.to.localeCompare(b.to)),
  };

  validateRegistry(registry);
  return registry;
}

export function validateRegistry(registry) {
  if (!registry || !Array.isArray(registry.nodes) || registry.nodes.length === 0) {
    throw new Error("Registry must contain at least one node.");
  }
  const ids = new Set();
  const repositoryIds = new Set();
  for (const node of registry.nodes) {
    if (node.visibility !== "public" || node.fork !== false) throw new Error("Registry contains a non-public or fork record.");
    if (!/^[A-Za-z0-9_.-]+\/[A-Za-z0-9_.-]+$/.test(node.id || "") || !node.id.startsWith(`${OWNER}/`)) {
      throw new Error("Registry contains an invalid repository identifier.");
    }
    if (!Number.isSafeInteger(node.repository_id) || node.repository_id <= 0) {
      throw new Error("Registry node is missing a stable numeric repository ID.");
    }
    if (node.url !== `https://github.com/${node.id}`) throw new Error("Registry URL does not match its canonical repository identifier.");
    if (ids.has(node.id)) throw new Error("Registry contains duplicate repository identifiers.");
    if (repositoryIds.has(node.repository_id)) throw new Error("Registry contains duplicate stable repository IDs.");
    ids.add(node.id);
    repositoryIds.add(node.repository_id);
    if (Object.hasOwn(node, "private")) throw new Error("Registry must not publish a private flag.");
  }
  if (registry.source?.public_records_included !== registry.nodes.length) throw new Error("Public record count does not match the node list.");
  for (const edge of registry.edges || []) {
    if (!ids.has(edge.from) || !ids.has(edge.to)) throw new Error("Registry contains an edge to a missing repository.");
    if (edge.relationship === "portfolio_reference" && (!edge.source_path || !Number.isInteger(edge.source_line) || !edge.evidence || !edge.source_readme_sha)) {
      throw new Error("Portfolio reference edge is missing README evidence.");
    }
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
    url.search = new URLSearchParams({ type: "public", sort: "updated", per_page: String(PER_PAGE), page: String(page) }).toString();
    const headers = {
      Accept: "application/vnd.github+json",
      "X-GitHub-Api-Version": "2022-11-28",
      "User-Agent": "TRTT-Public-Registry-Refresh",
    };
    if (process.env.GITHUB_TOKEN) headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
    const response = await fetchImpl(url, { headers });
    if (!response.ok) throw new Error(`GitHub public repository request failed: HTTP ${response.status}`);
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
  await writeFile(OUTPUT_FILE, `${JSON.stringify(registry, null, 2)}\\n`, "utf8");
  console.log(`PASS: generated ${registry.nodes.length} public non-fork records; preserved ${registry.edges.length} evidence edges; private records excluded.`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  main().catch((error) => {
    console.error(`FAIL: ${error.message}`);
    process.exitCode = 1;
  });
}

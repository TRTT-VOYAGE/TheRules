import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { buildRegistry, validateRegistry, fetchPublicRepositories } from "./refresh-public-spider-web-registry.mjs";

const existing = {
  schema_version: "1.0.0",
  graph_id: "trtt-voyage-public-spider-web",
  observed_date: "2026-12-22",
  source: {
    readme_reference_evidence: { scan_id: "scan-original", repositories_scanned: 15 },
    readme_reference_scans: [{ scan_id: "scan-batch", repositories_scanned: 89 }],
  },
  semantics: { edges: "portfolio references only" },
  hub_roles: { discovery: "TRTT-VOYAGE/Old-Discovery-Name", governance: "TRTT-VOYAGE/TheRules" },
  nodes: [
    { id: "TRTT-VOYAGE/Old-Discovery-Name", repository_id: 1491147427, hub: "discovery", classification: "HUB_ROLE_VERIFIED_FROM_EXISTING_DOCUMENTATION", project_category: "repository_discovery", readme_review_status: "REVIEWED", category_evidence: { basis: "Reviewed hub mapping" } },
    { id: "TRTT-VOYAGE/TheRules", repository_id: 1487013965, hub: "governance", classification: "HUB_ROLE_VERIFIED_FROM_EXISTING_DOCUMENTATION" },
    { id: "TRTT-VOYAGE/Alpha", repository_id: 1001, hub: "discovery", classification: "PROJECT_CATEGORY_VERIFIED_FROM_README", project_category: "verified_category", readme_review_status: "REVIEWED" },
    { id: "TRTT-VOYAGE/Beta", repository_id: 1002, classification: "UNCLASSIFIED_AUTOMATED_DISCOVERY" },
  ],
  edges: [
    { from: "TRTT-VOYAGE/Alpha", to: "TRTT-VOYAGE/Beta", relationship: "portfolio_reference", source_path: "README.md", source_line: 12, evidence: "[Beta](https://github.com/TRTT-VOYAGE/Beta)", source_readme_sha: "a".repeat(40), observed_at: "2026-12-22", evidence_scan_id: "scan-original" },
    { from: "TRTT-VOYAGE/Old-Discovery-Name", to: "TRTT-VOYAGE/Alpha", relationship: "portfolio_reference", source_path: "README.md", source_line: 2, evidence: "[Alpha](https://github.com/TRTT-VOYAGE/Alpha)", source_readme_sha: "b".repeat(40), observed_at: "2026-12-22", evidence_scan_id: "scan-original" },
  ],
};

const repos = [
  { id: 1491147427, name: "TRTT-LOOP-BOSS-DISCOVERY", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
  { id: 1487013965, name: "TheRules", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
  { id: 1001, name: "Alpha", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
  { id: 1002, name: "Beta", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "trunk" },
  { id: 1003, name: "Private-Do-Not-Leak", owner: { login: "TRTT-VOYAGE" }, private: true, fork: false, default_branch: "main" },
  { id: 1004, name: "Forked", owner: { login: "TRTT-VOYAGE" }, private: false, fork: true, default_branch: "main" },
  { id: 1005, name: "OtherOwner", owner: { login: "someone-else" }, private: false, fork: false, default_branch: "main" },
];

test("stable repository IDs preserve reviewed metadata across a repository rename", () => {
  const registry = buildRegistry(existing, repos, "2026-12-22", 2);
  const discovery = registry.nodes.find((node) => node.repository_id === 1491147427);
  assert.equal(discovery.id, "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY");
  assert.equal(discovery.hub, "discovery");
  assert.equal(discovery.project_category, "repository_discovery");
  assert.equal(registry.hub_roles.discovery, "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY");
});

test("preserves all valid evidence edges and rekeys renamed endpoints", () => {
  const registry = buildRegistry(existing, repos, "2026-12-22", 2);
  assert.equal(registry.edges.length, 2);
  assert.ok(registry.edges.some((edge) => edge.from === "TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY"));
  assert.ok(registry.edges.every((edge) => edge.relationship === "portfolio_reference"));
  assert.ok(registry.edges.every((edge) => edge.source_path && edge.source_line && edge.evidence && edge.source_readme_sha));
  assert.equal(registry.source.readme_reference_evidence.scan_id, "scan-original");
  assert.equal(registry.source.readme_reference_scans[0].scan_id, "scan-batch");
});

test("emits stable IDs for every public non-fork node and excludes private/fork/foreign records", () => {
  const registry = buildRegistry(existing, repos, "2026-12-22", 2);
  assert.equal(registry.nodes.length, 4);
  assert.ok(registry.nodes.every((node) => Number.isSafeInteger(node.repository_id)));
  const serialized = JSON.stringify(registry);
  assert.equal(serialized.includes("Private-Do-Not-Leak"), false);
  assert.equal(serialized.includes("OtherOwner"), false);
  assert.equal(registry.source.private_records, "EXCLUDED_WITHOUT_PUBLIC_IDENTIFIERS_OR_COUNTS");
  assert.equal(validateRegistry(registry), true);
});

test("drops only edges whose endpoint no longer exists", () => {
  const registry = buildRegistry(existing, repos.slice(0, 3), "2026-12-22", 1);
  assert.equal(registry.edges.length, 1);
  assert.equal(registry.edges[0].to, "TRTT-VOYAGE/Alpha");
});

test("normalizes legacy source/target edges without changing their meaning", () => {
  const legacy = { ...existing, edges: [{ source: "TRTT-VOYAGE/Alpha", target: "TRTT-VOYAGE/Beta", relationship: "legacy_reference" }] };
  const registry = buildRegistry(legacy, repos, "2026-12-22", 2);
  assert.deepEqual(registry.edges.map((edge) => [edge.from, edge.to]), [["TRTT-VOYAGE/Alpha", "TRTT-VOYAGE/Beta"]]);
  assert.equal("source" in registry.edges[0], false);
  assert.equal("target" in registry.edges[0], false);
});

test("rejects duplicate stable repository IDs", () => {
  const duplicate = [...repos.slice(0, 4), { ...repos[2], name: "Different-Name-Same-ID" }];
  assert.throws(() => buildRegistry(existing, duplicate, "2026-12-22", 2), /Duplicate stable repository IDs/);
});

test("rejects a public record without a stable numeric repository ID", () => {
  const malformed = [{ ...repos[2], id: undefined }];
  assert.throws(() => buildRegistry(existing, malformed, "2026-12-22", 1), /stable numeric repository ID/);
});

test("fails closed when the public discovery result is empty", () => {
  assert.throws(() => buildRegistry(existing, [], "2026-12-22", 1), /no eligible repositories/);
});

test("queries only the public endpoint and returns a bounded page result", async () => {
  const calls = [];
  const result = await fetchPublicRepositories(async (url, options) => {
    calls.push({ url: String(url), options });
    return { ok: true, json: async () => [
      { id: 1, name: "Visible", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false },
      { id: 2, name: "Hidden", owner: { login: "TRTT-VOYAGE" }, private: true, fork: false },
    ] };
  });
  assert.equal(calls.length, 1);
  assert.equal(new URL(calls[0].url).searchParams.get("type"), "public");
  assert.equal(new URL(calls[0].url).searchParams.get("per_page"), "100");
  assert.equal(result.pages, 1);
  assert.equal(result.repositories.length, 1);
});

test("fails closed on GitHub API errors and malformed payloads", async () => {
  await assert.rejects(fetchPublicRepositories(async () => ({ ok: false, status: 403 })), /HTTP 403/);
  await assert.rejects(fetchPublicRepositories(async () => ({ ok: true, json: async () => ({ repositories: [] }) })), /unexpected repository payload/);
});


test("six-hub freshness scan remains bound to its exact public README revisions", () => {
  const registry = JSON.parse(readFileSync(new URL("../registry/public-spider-web-graph.json", import.meta.url), "utf8"));
  const scanId = "TRTT-SPIDER-WEB-README-REFERENCE-SCAN-20261222-BATCH-20";
  const scan = registry.source.readme_reference_scans.find((item) => item.scan_id === scanId);
  assert.ok(scan, "six-hub freshness scan record must exist");
  assert.equal(scan.repositories_scanned, 6);
  assert.equal(scan.readmes_read_ok, 6);
  assert.equal(scan.repositories.length, 6);
  assert.ok(scan.repositories.every((item) => item.status === "READ_OK" && /^[a-f0-9]{40}$/.test(item.readme_sha)));

  const hubRepositories = new Set(Object.values(registry.hub_roles));
  assert.deepEqual(new Set(scan.repositories.map((item) => item.full_name)), hubRepositories);

  const shaByRepository = Object.fromEntries(scan.repositories.map((item) => [item.full_name, item.readme_sha]));
  const refreshedEdges = registry.edges.filter((edge) => edge.evidence_scan_id === scanId);
  assert.equal(refreshedEdges.length, scan.portfolio_reference_edges);
  assert.equal(new Set(refreshedEdges.map((edge) => `${edge.from}|${edge.to}`)).size, scan.distinct_directed_repository_pairs);

  for (const edge of refreshedEdges) {
    assert.equal(edge.source_readme_sha, shaByRepository[edge.from], `stale source SHA for ${edge.from}`);
    assert.equal(edge.source_path, "README.md");
    assert.ok(Number.isInteger(edge.source_line) && edge.source_line > 0);
    assert.ok(typeof edge.evidence === "string" && edge.evidence.length > 0);
    assert.equal(edge.relationship, "portfolio_reference");
  }

  const nodeIds = new Set(registry.nodes.map((node) => node.id));
  assert.ok(registry.edges.every((edge) => nodeIds.has(edge.from) && nodeIds.has(edge.to)));
  assert.ok(registry.edges.every((edge) => edge.relationship === "portfolio_reference"));
  assert.equal(registry.privacy.public_registry_only, true);
  assert.equal(registry.source.private_records, "EXCLUDED_WITHOUT_PUBLIC_IDENTIFIERS_OR_COUNTS");
});


test("public Spider Web snapshot retains one unique stable numeric ID per node", () => {
  const registry = JSON.parse(readFileSync(new URL("../registry/public-spider-web-graph.json", import.meta.url), "utf8"));
  const scan = registry.source.repository_id_scan;
  assert.ok(scan, "public repository ID scan record must exist");
  assert.match(scan.query, /user:TRTT-VOYAGE fork:false/);
  assert.equal(scan.public_non_fork_repositories, registry.nodes.length);
  assert.equal(scan.registry_nodes_matched, registry.nodes.length);
  assert.equal(scan.stable_numeric_ids_added, registry.nodes.length);
  assert.equal(scan.unmatched_public_records, 0);
  assert.equal(scan.unmatched_registry_nodes, 0);

  const ids = registry.nodes.map((node) => node.repository_id);
  assert.ok(ids.every((id) => Number.isSafeInteger(id) && id > 0));
  assert.equal(new Set(ids).size, ids.length, "stable repository IDs must be unique");
  assert.equal(validateRegistry(registry), true);
});

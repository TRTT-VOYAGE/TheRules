import test from "node:test";
import assert from "node:assert/strict";
import { buildRegistry, validateRegistry, fetchPublicRepositories } from "./refresh-public-spider-web-registry.mjs";

const existing = {
  schema_version: "1.0.0",
  graph_id: "trtt-voyage-public-spider-web",
  semantics: { edges: "directory links only" },
  hub_roles: { governance: "TRTT-VOYAGE/TheRules" },
  nodes: [
    {
      id: "TRTT-VOYAGE/Alpha",
      hub: "discovery",
      classification: "PROJECT_CATEGORY_VERIFIED_FROM_README",
      project_category: "verified_category",
      readme_review_status: "REVIEWED_CATEGORY_ONLY_NOT_CODE_AUDITED",
      category_evidence: { basis: "Reviewed README category." },
    },
  ],
  edges: [
    { source: "TRTT-VOYAGE/Alpha", target: "TRTT-VOYAGE/Beta", relationship: "public_portfolio_listing" },
    { source: "TRTT-VOYAGE/Alpha", target: "TRTT-VOYAGE/Removed", relationship: "public_portfolio_listing" },
  ],
};

const repos = [
  { name: "Alpha", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
  { name: "Beta", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: true, default_branch: "trunk" },
  { name: "PRIVATE-DO-NOT-LEAK", owner: { login: "TRTT-VOYAGE" }, private: true, fork: false, default_branch: "main" },
  { name: "Forked", owner: { login: "TRTT-VOYAGE" }, private: false, fork: true, default_branch: "main" },
  { name: "OtherOwner", owner: { login: "someone-else" }, private: false, fork: false, default_branch: "main" },
];

test("builds a public-only registry and preserves reviewed labels", () => {
  const registry = buildRegistry(existing, repos, "2026-12-17", 1);
  assert.equal(registry.nodes.length, 2);
  assert.equal(registry.source.public_records_included, 2);
  assert.equal(registry.source.returned_non_fork_records, 2);
  assert.equal(registry.observed_date, "2026-12-17");
  assert.equal(registry.nodes[0].project_category, "verified_category");
  assert.equal(registry.nodes[0].hub, "discovery");
  assert.equal(registry.nodes[1].project_category, null);
  assert.equal(registry.nodes[1].classification, "UNCLASSIFIED_AUTOMATED_DISCOVERY");
  assert.equal(registry.nodes[1].archived, true);
  assert.equal(registry.edges.length, 1);
  assert.equal(JSON.stringify(registry).includes("PRIVATE-DO-NOT-LEAK"), false);
  assert.equal(JSON.stringify(registry).includes("OtherOwner"), false);
  assert.equal(validateRegistry(registry), true);
});

test("adds a public directory edge from Discovery Hub to every other public node", () => {
  const discoveryExisting = {
    ...existing,
    nodes: [{ id: "TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB" }, { id: "TRTT-VOYAGE/Alpha" }],
    edges: [],
  };
  const discoveryRepos = [
    { name: "TRTT-VOYAGE-DISCOVERY-HUB", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
    { name: "Alpha", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
    { name: "Beta", owner: { login: "TRTT-VOYAGE" }, private: false, fork: false, archived: false, default_branch: "main" },
  ];
  const registry = buildRegistry(discoveryExisting, discoveryRepos, "2026-12-19", 1);
  assert.equal(registry.nodes.length, 3);
  assert.equal(registry.edges.length, 2);
  assert.deepEqual(registry.edges.map((edge) => edge.target), ["TRTT-VOYAGE/Alpha", "TRTT-VOYAGE/Beta"]);
  assert.ok(registry.edges.every((edge) => edge.source === "TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB" && edge.dependency === false));
});

test("rejects malformed or non-public records", () => {
  const registry = buildRegistry(existing, repos, "2026-12-17", 1);
  registry.nodes[0].visibility = "private";
  assert.throws(() => validateRegistry(registry), /non-public/);
});

test("rejects a non-canonical URL", () => {
  const registry = buildRegistry(existing, repos, "2026-12-17", 1);
  registry.nodes[0].url = "https://example.com/Alpha";
  assert.throws(() => validateRegistry(registry), /canonical/);
});

test("fails closed when the public discovery result is empty", () => {
  assert.throws(() => buildRegistry(existing, [], "2026-12-17", 1), /no eligible repositories/);
});

test("fails closed on duplicate identifiers", () => {
  const duplicate = [repos[0], { ...repos[0] }];
  assert.throws(() => buildRegistry(existing, duplicate, "2026-12-17", 1), /Duplicate/);
});

test("queries only the public endpoint and returns a bounded page result", async () => {
  const calls = [];
  const result = await fetchPublicRepositories(async (url, options) => {
    calls.push({ url: String(url), options });
    return {
      ok: true,
      json: async () => [
        { name: "Visible", private: false, fork: false },
        { name: "Hidden", private: true, fork: false },
      ],
    };
  });
  assert.equal(calls.length, 1);
  assert.equal(new URL(calls[0].url).searchParams.get("type"), "public");
  assert.equal(new URL(calls[0].url).searchParams.get("per_page"), "100");
  assert.equal(result.pages, 1);
  assert.equal(result.repositories.length, 1);
});

test("fails closed when the GitHub API returns an error", async () => {
  await assert.rejects(
    fetchPublicRepositories(async () => ({ ok: false, status: 403 })),
    /HTTP 403/
  );
});

test("fails closed when the GitHub API payload is malformed", async () => {
  await assert.rejects(
    fetchPublicRepositories(async () => ({ ok: true, json: async () => ({ repositories: [] }) })),
    /unexpected repository payload/
  );
});

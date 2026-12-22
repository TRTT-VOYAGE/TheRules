import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const workflowPath = new URL("../.github/workflows/public-spider-web-registry-refresh.yml", import.meta.url);
const docsPath = new URL("../docs/PUBLIC-SPIDER-WEB-REGISTRY-REFRESH.md", import.meta.url);
const workflow = await readFile(workflowPath, "utf8");
const docs = await readFile(docsPath, "utf8");

test("workflow has bounded weekly and manually selectable entry points", () => {
  assert.match(workflow, /schedule:\s*[\s\S]*?cron:\s*["']17 6 \* \* 1["']/);
  assert.match(workflow, /workflow_dispatch:/);
  assert.match(workflow, /options:\s*[\s\S]*?- refresh\s*[\s\S]*?- validate_only/);
});

test("pull requests and validate-only dispatches run validation without refresh", () => {
  assert.match(workflow, /validate:\s*\n\s+if: github\.event_name == 'pull_request' \|\| \(github\.event_name == 'workflow_dispatch' && inputs\.mode == 'validate_only'\)/);
  assert.match(workflow, /refresh:\s*\n\s+if: github\.event_name == 'schedule' \|\| \(github\.event_name == 'workflow_dispatch' && inputs\.mode == 'refresh'\)/);
});

test("permissions are least-privilege and write access is scoped to refresh job", () => {
  assert.match(workflow, /^permissions:\s*\n\s+contents: read\s*$/m);
  const refreshJob = workflow.split(/\n  refresh:\s*\n/)[1];
  assert.ok(refreshJob, "refresh job must exist");
  assert.match(refreshJob, /permissions:\s*\n\s+contents: write\s*\n\s+pull-requests: write/);
  const validateJob = workflow.split(/\n  validate:\s*\n/)[1]?.split(/\n  refresh:\s*\n/)[0] || "";
  assert.doesNotMatch(validateJob, /contents:\s*write|pull-requests:\s*write/);
});

test("refresh proposes changes on a dedicated branch and opens or updates a PR", () => {
  assert.match(workflow, /PREFIX="automation\/public-spider-web-registry-refresh"/);
  assert.match(workflow, /git push --set-upstream origin/);
  assert.match(workflow, /gh pr create/);
  assert.match(workflow, /gh pr edit/);
  assert.match(workflow, /--base main/);
});

test("workflow never merges, pushes directly to main, or deletes GitHub history", () => {
  assert.doesNotMatch(workflow, /gh\s+pr\s+merge|gh\s+api[^\n]*\/merge/i);
  assert.doesNotMatch(workflow, /git\s+push\s+(?:origin\s+)?main(?:\s|$)/i);
  assert.doesNotMatch(workflow, /git\s+push\s+origin\s+--delete|gh\s+pr\s+close|gh\s+api[^\n]*-X\s+DELETE/i);
});

test("documentation states the public-only boundary and delegated authority guardrails", () => {
  assert.match(docs, /Never queries the private repositories endpoint/i);
  assert.match(docs, /does not write to `main`/i);
  assert.match(docs, /Abu Taher retains final authority/i);
  assert.match(docs, /delegated merge/i);
});

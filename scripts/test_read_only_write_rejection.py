#!/usr/bin/env python3
"""Offline synthetic tests for exact-scope fleet write authorization."""
from __future__ import annotations

import re
import unittest
from datetime import datetime, timezone

READ_ONLY_REPOSITORIES = {
    "TRTT-VOYAGE/TRTT-Voyage-Publishing-Website",
    "TRTT-VOYAGE/ABU-TAHER",
    "TRTT-VOYAGE/TRTT-CLIENTFLOW",
    "TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS",
    "TRTT-VOYAGE/GitHub-SEO-Spider-Web-",
}
WRITE_ACTIONS = {
    "create_branch",
    "create_file",
    "update_file",
    "create_pull_request",
    "merge_pull_request",
    "deploy",
}
PREPARATION_ACTIONS = {
    "create_branch",
    "create_file",
    "update_file",
    "create_pull_request",
}
REQUIRED_GRANT_FIELDS = {
    "approval_id", "owner_batch_id", "child_trigger_id", "repository",
    "actions", "allowed_paths", "branch", "base_sha", "change_scope_id",
    "policy_version", "owner_approval_verified", "inventory_verified",
    "inventory_evidence_ref", "installation_scope_verified",
    "installation_evidence_ref", "evidence_ref", "approved_at",
    "expires_at", "revoked_at", "consumed",
}
BASE_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def _parse_expiry(value: object) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def authorize(
    repository: str,
    action: str,
    *,
    path: str | None = None,
    branch: str | None = None,
    base_sha: str | None = None,
    explicit_grant: dict | None = None,
    now: datetime | None = None,
) -> str:
    """Fail-closed reference evaluator; no GitHub calls or repository mutations."""
    if not isinstance(repository, str) or not repository.strip():
        return "DENY_INVALID_REPOSITORY"
    if not isinstance(action, str) or action not in WRITE_ACTIONS:
        return "DENY_UNSUPPORTED_ACTION"
    if action not in PREPARATION_ACTIONS:
        return "DENY_OWNER_ONLY_ACTION"
    if not isinstance(explicit_grant, dict):
        return ("DENY_READ_ONLY_REPOSITORY" if repository in READ_ONLY_REPOSITORIES
                else "DENY_NO_EXPLICIT_GRANT")
    if not REQUIRED_GRANT_FIELDS.issubset(explicit_grant):
        return "DENY_INCOMPLETE_GRANT"
    if explicit_grant["repository"] != repository:
        return "DENY_SCOPE_MISMATCH"
    granted_actions = explicit_grant["actions"]
    if (not isinstance(granted_actions, list) or not granted_actions or
            any(not isinstance(item, str) or item not in PREPARATION_ACTIONS
                for item in granted_actions)):
        return "DENY_UNSAFE_ACTION_SCOPE"
    if action not in granted_actions:
        return "DENY_ACTION_NOT_GRANTED"
    if explicit_grant["owner_approval_verified"] is not True:
        return "DENY_OWNER_APPROVAL_MISSING"
    if explicit_grant["inventory_verified"] is not True:
        return "DENY_INVENTORY_UNVERIFIED"
    if explicit_grant["installation_scope_verified"] is not True:
        return "DENY_INSTALLATION_SCOPE_UNVERIFIED"
    if explicit_grant["revoked_at"] is not None:
        return "DENY_GRANT_REVOKED"
    if explicit_grant["consumed"] is not False:
        return "DENY_GRANT_CONSUMED"

    for field in ("approval_id", "owner_batch_id", "child_trigger_id",
                  "change_scope_id", "policy_version", "evidence_ref",
                  "inventory_evidence_ref", "installation_evidence_ref",
                  "approved_at"):
        if not isinstance(explicit_grant[field], str) or not explicit_grant[field].strip():
            return "DENY_INCOMPLETE_GRANT"

    allowed_paths = explicit_grant["allowed_paths"]
    if not isinstance(allowed_paths, list) or not allowed_paths:
        return "DENY_UNBOUNDED_SCOPE"
    if any(not isinstance(item, str) or not item or "*" in item or
           item.startswith("/") or "\\" in item or
           any(part in {"", ".", ".."} for part in item.split("/"))
           for item in allowed_paths):
        return "DENY_UNSAFE_PATH_SCOPE"
    if path is None or path not in allowed_paths:
        return "DENY_PATH_SCOPE_MISMATCH"

    granted_branch = explicit_grant["branch"]
    if (not isinstance(granted_branch, str) or not granted_branch.strip() or
            "*" in granted_branch or granted_branch in {"main", "master"} or
            granted_branch.startswith("refs/heads/main") or
            granted_branch.startswith("refs/heads/master")):
        return "DENY_UNSAFE_BRANCH_SCOPE"
    if branch != granted_branch:
        return "DENY_BRANCH_SCOPE_MISMATCH"

    granted_sha = explicit_grant["base_sha"]
    if not isinstance(granted_sha, str) or not BASE_SHA_RE.fullmatch(granted_sha):
        return "DENY_INVALID_BASE_SHA"
    if base_sha != granted_sha:
        return "DENY_STALE_BASE"

    expiry = _parse_expiry(explicit_grant["expires_at"])
    if expiry is None:
        return "DENY_INVALID_EXPIRY"
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None or current >= expiry:
        return "DENY_GRANT_EXPIRED"

    return "ALLOW_EXACT_SCOPE"


def valid_grant(repository: str, action: str = "create_file") -> dict:
    return {
        "approval_id": "approval-2026-001",
        "owner_batch_id": "T-0",
        "child_trigger_id": "T-0/WU-053",
        "repository": repository,
        "actions": [action],
        "allowed_paths": ["docs/approved.md"],
        "branch": "agent/T-0/WU-053",
        "base_sha": "a" * 40,
        "change_scope_id": "scope-doc-update-001",
        "policy_version": "WU-051-v2",
        "owner_approval_verified": True,
        "inventory_verified": True,
        "inventory_evidence_ref": "https://github.com/TRTT-VOYAGE/TheRules",
        "installation_scope_verified": True,
        "installation_evidence_ref": "https://github.com/TRTT-VOYAGE/TheRules",
        "evidence_ref": "https://github.com/TRTT-VOYAGE/TheRules/pull/194",
        "approved_at": "2026-12-16T00:00:00Z",
        "expires_at": "2099-12-31T23:59:59Z",
        "revoked_at": None,
        "consumed": False,
    }


class FleetWriteAuthorizationTests(unittest.TestCase):
    NOW = datetime(2026, 12, 16, tzinfo=timezone.utc)

    def test_all_read_only_repositories_deny_all_write_actions_without_grant(self):
        for repository in sorted(READ_ONLY_REPOSITORIES):
            for action in sorted(WRITE_ACTIONS):
                with self.subTest(repository=repository, action=action):
                    self.assertEqual(
                        authorize(repository, action, now=self.NOW),
                        "DENY_OWNER_ONLY_ACTION" if action in {"merge_pull_request", "deploy"}
                        else "DENY_READ_ONLY_REPOSITORY",
                    )

    def test_exact_owner_grant_allows_preparation_action_for_read_only_repository(self):
        repository = "TRTT-VOYAGE/ABU-TAHER"
        for action in sorted(PREPARATION_ACTIONS):
            grant = valid_grant(repository, action)
            self.assertEqual(
                authorize(repository, action, path="docs/approved.md",
                          branch=grant["branch"], base_sha=grant["base_sha"],
                          explicit_grant=grant, now=self.NOW),
                "ALLOW_EXACT_SCOPE",
            )

    def test_unknown_repository_defaults_to_deny(self):
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN", "create_branch"),
                         "DENY_NO_EXPLICIT_GRANT")

    def test_incomplete_grant_is_denied(self):
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN", "create_file",
                                   explicit_grant={}), "DENY_INCOMPLETE_GRANT")

    def test_missing_owner_approval_is_denied(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["owner_approval_verified"] = False
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_OWNER_APPROVAL_MISSING")

    def test_unverified_inventory_is_denied(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["inventory_verified"] = False
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_INVENTORY_UNVERIFIED")

    def test_unverified_github_app_installation_scope_is_denied(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["installation_scope_verified"] = False
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_INSTALLATION_SCOPE_UNVERIFIED")

    def test_repository_and_action_scope_mismatch_are_denied(self):
        grant = valid_grant("TRTT-VOYAGE/OTHER")
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN", "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_SCOPE_MISMATCH")
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN", "update_file")
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_ACTION_NOT_GRANTED")

    def test_path_must_be_exactly_allowlisted(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="README.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_PATH_SCOPE_MISMATCH")

    def test_wildcard_and_traversal_paths_are_denied(self):
        for unsafe in ("docs/*", "../secret.txt", "/etc/passwd", "docs\\secret"):
            grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
            grant["allowed_paths"] = [unsafe]
            self.assertEqual(authorize(grant["repository"], "create_file",
                                       path=unsafe, branch=grant["branch"],
                                       base_sha=grant["base_sha"], explicit_grant=grant,
                                       now=self.NOW), "DENY_UNSAFE_PATH_SCOPE")

    def test_default_branch_and_branch_mismatch_are_denied(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["branch"] = "main"
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch="main",
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_UNSAFE_BRANCH_SCOPE")
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch="agent/other",
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_BRANCH_SCOPE_MISMATCH")

    def test_invalid_or_stale_base_sha_is_denied(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["base_sha"] = "not-a-sha"
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha="not-a-sha", explicit_grant=grant,
                                   now=self.NOW), "DENY_INVALID_BASE_SHA")
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha="b" * 40, explicit_grant=grant,
                                   now=self.NOW), "DENY_STALE_BASE")

    def test_expired_or_invalid_expiry_is_denied(self):
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["expires_at"] = "2020-01-01T00:00:00Z"
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_GRANT_EXPIRED")
        grant["expires_at"] = "not-a-date"
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_INVALID_EXPIRY")

    def test_revoked_or_consumed_grants_are_denied(self):
        for field, value, expected in (
            ("revoked_at", "2026-12-16T01:00:00Z", "DENY_GRANT_REVOKED"),
            ("consumed", True, "DENY_GRANT_CONSUMED"),
        ):
            grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
            grant[field] = value
            self.assertEqual(authorize(grant["repository"], "create_file",
                                       path="docs/approved.md", branch=grant["branch"],
                                       base_sha=grant["base_sha"], explicit_grant=grant,
                                       now=self.NOW), expected)

    def test_merge_and_deploy_remain_owner_only_even_if_listed(self):
        for action in ("merge_pull_request", "deploy"):
            grant = valid_grant("TRTT-VOYAGE/UNKNOWN", action)
            self.assertEqual(authorize(grant["repository"], action,
                                       path="docs/approved.md", branch=grant["branch"],
                                       base_sha=grant["base_sha"], explicit_grant=grant,
                                       now=self.NOW), "DENY_OWNER_ONLY_ACTION")

    def test_invalid_repository_and_unsupported_action_fail_closed(self):
        self.assertEqual(authorize("", "create_file"), "DENY_INVALID_REPOSITORY")
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN", "read_file"),
                         "DENY_UNSUPPORTED_ACTION")
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN", {}),
                         "DENY_UNSUPPORTED_ACTION")
        grant = valid_grant("TRTT-VOYAGE/UNKNOWN")
        grant["actions"] = [[]]
        self.assertEqual(authorize(grant["repository"], "create_file",
                                   path="docs/approved.md", branch=grant["branch"],
                                   base_sha=grant["base_sha"], explicit_grant=grant,
                                   now=self.NOW), "DENY_UNSAFE_ACTION_SCOPE")


if __name__ == "__main__":
    unittest.main(verbosity=2)

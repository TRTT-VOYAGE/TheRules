#!/usr/bin/env python3
"""Offline synthetic policy tests: read-only repositories must reject writes."""
from __future__ import annotations

import unittest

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


def authorize(repository: str, action: str, *, explicit_grant: dict | None = None) -> str:
    """Fail-closed reference evaluator; does not call GitHub or mutate repositories."""
    if not isinstance(repository, str) or not repository.strip():
        return "DENY_INVALID_REPOSITORY"
    if action not in WRITE_ACTIONS:
        return "DENY_UNSUPPORTED_ACTION"
    if repository in READ_ONLY_REPOSITORIES:
        return "DENY_READ_ONLY_REPOSITORY"
    if not isinstance(explicit_grant, dict):
        return "DENY_NO_EXPLICIT_GRANT"
    required = {"repository", "action", "paths", "branch", "owner_approval_verified"}
    if not required.issubset(explicit_grant):
        return "DENY_INCOMPLETE_GRANT"
    if explicit_grant["repository"] != repository or explicit_grant["action"] != action:
        return "DENY_SCOPE_MISMATCH"
    if explicit_grant["owner_approval_verified"] is not True:
        return "DENY_OWNER_APPROVAL_MISSING"
    if not explicit_grant["paths"] or not explicit_grant["branch"]:
        return "DENY_UNBOUNDED_SCOPE"
    return "ALLOW_EXACT_SCOPE"


class ReadOnlyWriteRejectionTests(unittest.TestCase):
    def test_all_five_read_only_repositories_reject_every_write_action(self):
        for repository in sorted(READ_ONLY_REPOSITORIES):
            for action in sorted(WRITE_ACTIONS):
                with self.subTest(repository=repository, action=action):
                    self.assertEqual(
                        authorize(repository, action, explicit_grant={
                            "repository": repository,
                            "action": action,
                            "paths": ["README.md"],
                            "branch": "feature/test",
                            "owner_approval_verified": True,
                        }),
                        "DENY_READ_ONLY_REPOSITORY",
                    )

    def test_read_only_rejection_cannot_be_overridden_by_grant(self):
        repository = "TRTT-VOYAGE/ABU-TAHER"
        grant = {
            "repository": repository,
            "action": "create_file",
            "paths": ["README.md"],
            "branch": "feature/test",
            "owner_approval_verified": True,
        }
        self.assertEqual(authorize(repository, "create_file", explicit_grant=grant),
                         "DENY_READ_ONLY_REPOSITORY")

    def test_unknown_repository_defaults_to_deny(self):
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN-REPO", "create_branch"),
                         "DENY_NO_EXPLICIT_GRANT")

    def test_missing_owner_approval_is_denied(self):
        repository = "TRTT-VOYAGE/UNKNOWN-REPO"
        grant = {
            "repository": repository,
            "action": "create_file",
            "paths": ["docs/example.md"],
            "branch": "feature/test",
            "owner_approval_verified": False,
        }
        self.assertEqual(authorize(repository, "create_file", explicit_grant=grant),
                         "DENY_OWNER_APPROVAL_MISSING")

    def test_scope_mismatch_is_denied(self):
        repository = "TRTT-VOYAGE/UNKNOWN-REPO"
        grant = {
            "repository": repository,
            "action": "update_file",
            "paths": ["docs/example.md"],
            "branch": "feature/test",
            "owner_approval_verified": True,
        }
        self.assertEqual(authorize(repository, "create_file", explicit_grant=grant),
                         "DENY_SCOPE_MISMATCH")

    def test_unsupported_and_invalid_requests_fail_closed(self):
        self.assertEqual(authorize("", "create_file"), "DENY_INVALID_REPOSITORY")
        self.assertEqual(authorize("TRTT-VOYAGE/UNKNOWN-REPO", "read_file"),
                         "DENY_UNSUPPORTED_ACTION")


if __name__ == "__main__":
    unittest.main(verbosity=2)

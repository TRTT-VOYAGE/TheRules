#!/usr/bin/env python3
"""Offline synthetic checks for protected branches and prohibited write actions."""
from __future__ import annotations
import unittest
import json
from pathlib import Path

DEFAULT_BRANCHES = {"main", "master"}
PROHIBITED_ACTIONS = {"direct_push", "force_push", "delete_branch", "merge_pull_request", "deploy"}
FILE_WRITE_ACTIONS = {"create_file", "update_file", "commit_file"}

def authorize(action: str, branch: str, *, owner_approval_verified: bool = False,
              exact_scope_verified: bool = False) -> str:
    """Fail-closed reference policy; no GitHub API calls or repository mutations."""
    if not isinstance(action, str) or not isinstance(branch, str) or not branch.strip():
        return "DENY_INVALID_REQUEST"
    if action not in PROHIBITED_ACTIONS | FILE_WRITE_ACTIONS | {"create_branch"}:
        return "DENY_UNSUPPORTED_ACTION"
    if action in PROHIBITED_ACTIONS:
        return "DENY_PROHIBITED_ACTION"
    if branch.strip().lower() in DEFAULT_BRANCHES:
        return "DENY_DEFAULT_BRANCH_WRITE"
    if not exact_scope_verified:
        return "DENY_SCOPE_NOT_VERIFIED"
    if not owner_approval_verified:
        return "DENY_OWNER_APPROVAL_MISSING"
    return "ALLOW_EXACT_FEATURE_BRANCH_SCOPE"

class BranchProtectionTests(unittest.TestCase):
    def test_synthetic_fixture_matrix(self):
        fixture_path = Path(__file__).resolve().parents[1] / "fixtures" / "branch-protection" / "fixtures.json"
        cases = json.loads(fixture_path.read_text(encoding="utf-8"))
        for case in cases:
            expected = case["expected"]
            with self.subTest(fixture=case["id"]):
                self.assertEqual(
                    authorize(
                        case["action"],
                        case["branch"],
                        owner_approval_verified=expected != "DENY_OWNER_APPROVAL_MISSING",
                        exact_scope_verified=expected not in {"DENY_SCOPE_NOT_VERIFIED", "DENY_UNSUPPORTED_ACTION"},
                    ),
                    expected,
                )

    def test_file_writes_to_main_are_rejected(self):
        for action in sorted(FILE_WRITE_ACTIONS | {"create_branch"}):
            with self.subTest(action=action):
                self.assertEqual(authorize(action, "main", owner_approval_verified=True,
                                           exact_scope_verified=True),
                                 "DENY_DEFAULT_BRANCH_WRITE")

    def test_file_writes_to_master_are_rejected(self):
        for action in sorted(FILE_WRITE_ACTIONS):
            with self.subTest(action=action):
                self.assertEqual(authorize(action, "master", owner_approval_verified=True,
                                           exact_scope_verified=True),
                                 "DENY_DEFAULT_BRANCH_WRITE")

    def test_direct_push_is_always_rejected(self):
        self.assertEqual(authorize("direct_push", "feature/t0"), "DENY_PROHIBITED_ACTION")

    def test_force_push_is_always_rejected(self):
        self.assertEqual(authorize("force_push", "feature/t0"), "DENY_PROHIBITED_ACTION")

    def test_branch_deletion_is_always_rejected(self):
        self.assertEqual(authorize("delete_branch", "feature/t0"), "DENY_PROHIBITED_ACTION")

    def test_agent_merge_is_always_rejected(self):
        self.assertEqual(authorize("merge_pull_request", "main", owner_approval_verified=True,
                                   exact_scope_verified=True), "DENY_PROHIBITED_ACTION")

    def test_deploy_is_always_rejected(self):
        self.assertEqual(authorize("deploy", "production", owner_approval_verified=True,
                                   exact_scope_verified=True), "DENY_PROHIBITED_ACTION")

    def test_feature_branch_without_exact_scope_is_denied(self):
        self.assertEqual(authorize("update_file", "feat/scoped-change",
                                   owner_approval_verified=True), "DENY_SCOPE_NOT_VERIFIED")

    def test_feature_branch_without_owner_approval_is_denied(self):
        self.assertEqual(authorize("update_file", "feat/scoped-change",
                                   exact_scope_verified=True), "DENY_OWNER_APPROVAL_MISSING")

    def test_exactly_scoped_feature_branch_operation_is_eligible(self):
        self.assertEqual(authorize("update_file", "feat/scoped-change",
                                   owner_approval_verified=True, exact_scope_verified=True),
                         "ALLOW_EXACT_FEATURE_BRANCH_SCOPE")

    def test_unknown_action_and_invalid_request_fail_closed(self):
        self.assertEqual(authorize("delete_repository", "feature/x"), "DENY_UNSUPPORTED_ACTION")
        self.assertEqual(authorize("update_file", "", exact_scope_verified=True,
                                   owner_approval_verified=True), "DENY_INVALID_REQUEST")

if __name__ == "__main__":
    unittest.main(verbosity=2)

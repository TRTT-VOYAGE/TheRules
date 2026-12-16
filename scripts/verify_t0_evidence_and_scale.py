#!/usr/bin/env python3
"""Offline reference checks for T-0/WU-061–WU-080; standard library only."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from urllib.parse import urlparse

STATUSES = {
    "PLANNED", "INSPECTED", "IMPLEMENTED", "TESTED", "PR-READY",
    "MERGED", "VERIFIED", "BLOCKED", "NOT TESTED", "NOT VERIFIED",
    "WAITING FOR OWNER", "CANCELLED", "UNASSIGNED",
}
REF_PATHS = {
    "commit": re.compile(r"^/[^/]+/[^/]+/commit/[0-9a-f]{40}$"),
    "pull_request": re.compile(r"^/[^/]+/[^/]+/pull/[1-9][0-9]*$"),
    "test_run": re.compile(r"^/[^/]+/[^/]+/actions/runs/[1-9][0-9]*$"),
    "document": re.compile(r"^/[^/]+/[^/]+/(blob|tree)/[^/]+/.+$"),
    "manual_review": re.compile(r"^/[^/]+/[^/]+/(issues|pull)/[1-9][0-9]*$"),
}
ID_RE = re.compile(r"^T-[0-9]+/WU-[0-9]{3}$")


def parse_time(value: str) -> datetime:
    if not isinstance(value, str) or not value:
        raise ValueError("timestamp is required")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    return parsed.astimezone(timezone.utc)


def validate_reference(reference: dict) -> None:
    kind = reference.get("kind")
    if kind not in REF_PATHS:
        raise ValueError("unsupported evidence reference kind")
    parsed = urlparse(reference.get("url", ""))
    if parsed.scheme != "https" or parsed.hostname != "github.com":
        raise ValueError("evidence URL must use https://github.com")
    if parsed.username or parsed.password or not REF_PATHS[kind].fullmatch(parsed.path):
        raise ValueError("evidence URL does not match its declared reference type")
    parse_time(reference.get("observed_at", ""))


def evidence_freshness(observed_at: str, now: str, max_age_days: int = 30) -> str:
    observed, current = parse_time(observed_at), parse_time(now)
    age = (current - observed).total_seconds()
    if age < 0:
        return "INVALID_FUTURE"
    return "FRESH" if age <= max_age_days * 86400 else "STALE"


def validate_child_record(record: dict) -> None:
    if not ID_RE.fullmatch(record.get("id", "")):
        raise ValueError("invalid child work-unit ID")
    if record.get("status") not in STATUSES:
        raise ValueError("invalid status")
    if not record.get("objective"):
        raise ValueError("objective is required")
    parse_time(record.get("updated_at", ""))
    evidence = record.get("evidence", [])
    for ref in evidence:
        validate_reference(ref)
    kinds = {ref["kind"] for ref in evidence}
    status = record["status"]
    if status == "IMPLEMENTED" and not kinds.intersection({"commit", "document"}):
        raise ValueError("IMPLEMENTED requires commit or document evidence")
    if status == "TESTED" and "test_run" not in kinds:
        raise ValueError("TESTED requires test-run evidence")
    if status == "PR-READY" and "pull_request" not in kinds:
        raise ValueError("PR-READY requires pull-request evidence")
    if status in {"MERGED", "VERIFIED"}:
        gh = record.get("github", {})
        if gh.get("merged") is not True or not re.fullmatch(r"[0-9a-f]{40}", gh.get("merge_commit_sha", "")):
            raise ValueError("MERGED/VERIFIED requires GitHub merged=true and merge commit SHA")
    if status == "VERIFIED" and not record.get("post_merge_checks"):
        raise ValueError("VERIFIED requires post-merge checks")


def rollup(records: list[dict]) -> dict:
    counts = {status: 0 for status in sorted(STATUSES)}
    seen = set()
    for record in records:
        validate_child_record(record)
        if record["id"] in seen:
            raise ValueError("duplicate child work-unit ID")
        seen.add(record["id"])
        counts[record["status"]] += 1
    return {key: value for key, value in counts.items() if value}


def detect_pr_discrepancies(expected: dict, actual: dict) -> list[str]:
    issues = []
    if not actual:
        return ["MISSING_PR"]
    if expected.get("head_sha") and actual.get("head", {}).get("sha") != expected["head_sha"]:
        issues.append("WRONG_HEAD_SHA")
    if actual.get("state") == "closed" and actual.get("merged") is not True:
        issues.append("CLOSED_UNMERGED")
    if expected.get("status") == "MERGED":
        if actual.get("merged") is not True or not actual.get("merge_commit_sha"):
            issues.append("MERGE_NOT_CONFIRMED")
    if expected.get("branch_head_sha") and actual.get("head", {}).get("sha") != expected["branch_head_sha"]:
        issues.append("STALE_BRANCH_HEAD")
    return issues


def blocker_report(cause: str, affected_scope: str, next_action: str, owner_decision: str) -> dict:
    values = [cause, affected_scope, next_action, owner_decision]
    if not all(isinstance(value, str) and value.strip() for value in values):
        raise ValueError("blocker report requires cause, scope, next action and Owner decision")
    return dict(cause=cause, affected_scope=affected_scope,
                next_safe_action=next_action, owner_decision=owner_decision)


def deterministic_report(records: list[dict]) -> str:
    ordered = sorted(records, key=lambda row: row["id"])
    summary = rollup(ordered)
    payload = {"summary": summary, "records": ordered}
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n"


def portfolio_metrics(programme_ids: list[str], owner_batch_ids: list[str], child_ids: list[str]) -> dict:
    if len(set(programme_ids)) != len(programme_ids):
        raise ValueError("duplicate Programme Trigger IDs")
    if len(set(owner_batch_ids)) != len(owner_batch_ids):
        raise ValueError("duplicate Owner Trigger IDs")
    if len(set(child_ids)) != len(child_ids):
        raise ValueError("duplicate Child Work Unit IDs")
    if any(not re.fullmatch(r"PT-[0-9]{6}", item) for item in programme_ids):
        raise ValueError("invalid Programme Trigger ID")
    if any(not re.fullmatch(r"T-[0-9]+", item) for item in owner_batch_ids):
        raise ValueError("invalid Owner Trigger ID")
    if any(not ID_RE.fullmatch(item) for item in child_ids):
        raise ValueError("invalid Child Work Unit ID")
    return {
        "programme_triggers": len(programme_ids),
        "owner_trigger_batches": len(owner_batch_ids),
        "child_work_units": len(child_ids),
    }


def partition_for(sequence: int, partitions: int) -> int:
    if sequence < 1 or partitions < 1:
        raise ValueError("sequence and partition count must be positive")
    return (sequence - 1) % partitions


def synthetic_profile(size: int, partitions: int = 16) -> dict:
    import tracemalloc

    counts = [0] * partitions
    digest = hashlib.sha256()
    serialized_bytes = 0
    tracemalloc.start()
    started = time.perf_counter()
    for sequence in range(1, size + 1):
        partition = partition_for(sequence, partitions)
        counts[partition] += 1
        record = json.dumps({"id": f"PT-{sequence:06d}", "partition": partition},
                            sort_keys=True, separators=(",", ":")) + "\n"
        encoded = record.encode("ascii")
        serialized_bytes += len(encoded)
        digest.update(encoded)
    elapsed = time.perf_counter() - started
    _, peak_memory_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {
        "records": size,
        "partitions": partitions,
        "partition_counts": counts,
        "sha256": digest.hexdigest(),
        "elapsed_seconds": round(elapsed, 6),
        "peak_memory_bytes": peak_memory_bytes,
        "serialized_bytes": serialized_bytes,
        "storage_mode": "streaming synthetic reference; no persistent store",
    }


def concurrent_allocate(workers: int, per_worker: int) -> list[int]:
    lock, counter = threading.Lock(), 0
    values = []
    output_lock = threading.Lock()

    def allocate():
        nonlocal counter
        local = []
        for _ in range(per_worker):
            with lock:
                counter += 1
                local.append(counter)
        with output_lock:
            values.extend(local)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(lambda _: allocate(), range(workers)))
    return values


def concurrent_claim(task_id: str, attempts: int = 12) -> list[int]:
    lock, owner = threading.Lock(), None
    winners = []

    def claim(worker: int):
        nonlocal owner
        with lock:
            if owner is None:
                owner = worker
                winners.append(worker)

    with ThreadPoolExecutor(max_workers=attempts) as pool:
        list(pool.map(claim, range(attempts)))
    return winners


def crash_replay_model(crash_after_write: bool) -> dict:
    store = {"effects": {}, "acks": set()}
    command_id = "cmd-001"
    if command_id not in store["effects"]:
        store["effects"][command_id] = {"count": 1}
    if not crash_after_write:
        store["acks"].add(command_id)
    if command_id not in store["effects"]:
        store["effects"][command_id] = {"count": 1}
    store["acks"].add(command_id)
    return {"effect_count": store["effects"][command_id]["count"], "acknowledged": command_id in store["acks"]}


def snapshot_checksum(snapshot: dict) -> str:
    encoded = json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def backup_restore_model(snapshot: dict) -> dict:
    backup = copy.deepcopy(snapshot)
    before = snapshot_checksum(snapshot)
    restored = copy.deepcopy(backup)
    return {"restored": restored, "before_sha256": before, "after_sha256": snapshot_checksum(restored)}


def verify_snapshot_checksum(snapshot: dict, expected_sha256: str) -> bool:
    """Return whether a snapshot matches a well-formed SHA-256 checksum."""
    if not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_sha256):
        return False
    return snapshot_checksum(snapshot) == expected_sha256


def idempotency_replay(existing_record: dict | None, incoming_key: str, incoming_payload: dict) -> str:
    """Accept new intent, replay identical intent, and reject conflicting key reuse."""
    if not isinstance(incoming_key, str) or not incoming_key.strip():
        raise ValueError("idempotency key is required")
    if existing_record is None or existing_record.get("idempotency_key") != incoming_key:
        return "ACCEPT_NEW"
    if existing_record.get("payload") == incoming_payload:
        return "REPLAY_EXISTING"
    raise ValueError("idempotency key cannot be reused with a different payload")


RETRYABLE_STATUS_CODES = {408, 425, 429, 500, 502, 503, 504}


def retry_decision(attempt: int, max_attempts: int, status_code: int) -> str:
    """Choose a bounded retry action without sleeping or making network calls."""
    if attempt < 1 or max_attempts < 1 or attempt > max_attempts:
        raise ValueError("attempt must be within the positive retry budget")
    if status_code not in RETRYABLE_STATUS_CODES:
        return "FAIL_FAST"
    return "PAUSE" if attempt == max_attempts else "RETRY"


def dead_letter_record(task_id: str, failure_code: str, attempts: int, payload: dict, evidence_url: str) -> dict:
    """Build a reviewable terminal-failure record; retain payload/evidence and never auto-requeue."""
    parsed = urlparse(evidence_url if isinstance(evidence_url, str) else "")
    if not task_id or not failure_code or attempts < 1:
        raise ValueError("task ID, failure code and positive attempt count are required")
    if not isinstance(payload, dict):
        raise ValueError("dead-letter payload must be an object")
    if parsed.scheme != "https" or parsed.hostname != "github.com" or parsed.username or parsed.password:
        raise ValueError("dead-letter evidence must be a public-safe GitHub HTTPS URL")
    return {
        "task_id": task_id,
        "failure_code": failure_code,
        "attempts": attempts,
        "payload": copy.deepcopy(payload),
        "evidence_url": evidence_url,
        "status": "BLOCKED",
        "owner_review_required": True,
        "automatic_requeue": False,
    }


def reenter_dead_letter(record: dict, owner_approved: bool = False) -> dict:
    """Authorize manual re-entry only; this does not dispatch or requeue work."""
    if not isinstance(record, dict) or record.get("status") != "BLOCKED":
        raise ValueError("only a blocked dead-letter record can be reviewed")
    if owner_approved is not True:
        raise ValueError("explicit Owner approval is required for re-entry")
    updated = copy.deepcopy(record)
    updated["status"] = "REENTRY_AUTHORIZED"
    updated["owner_review_required"] = False
    updated["reentry_authorized"] = True
    updated["automatic_requeue"] = False
    return updated


def session_handoff(task_id: str, completed_step: str, next_step: str, wakeup_mode: str = "manual") -> dict:
    """Describe an interaction-bound handoff; background wake-up is unsupported."""
    if not all(isinstance(value, str) and value.strip() for value in (task_id, completed_step, next_step)):
        raise ValueError("task ID and handoff steps are required")
    if wakeup_mode != "manual":
        raise ValueError("only manual, interaction-bound session handoff is supported")
    return {
        "task_id": task_id,
        "completed_step": completed_step,
        "next_step": next_step,
        "wakeup_mode": "manual",
        "background_wakeup": False,
    }


def transition_batch(batch: dict, action: str) -> dict:
    """Apply a safe batch-level pause/resume/cancel without changing child history."""
    if not isinstance(batch, dict) or batch.get("state") not in {"ACTIVE", "PAUSED", "CANCELLED"}:
        raise ValueError("batch must have a supported lifecycle state")
    transitions = {
        ("ACTIVE", "PAUSE"): "PAUSED",
        ("PAUSED", "RESUME"): "ACTIVE",
        ("ACTIVE", "CANCEL"): "CANCELLED",
        ("PAUSED", "CANCEL"): "CANCELLED",
    }
    key = (batch["state"], action)
    if key not in transitions:
        raise ValueError("invalid batch state transition")
    updated = copy.deepcopy(batch)
    updated["state"] = transitions[key]
    return updated


def capacity_release_gate(manifest: dict) -> tuple[bool, list[str]]:
    required = ("environment", "commit_sha", "dataset_records", "runs",
                "python_version", "measured_fields", "soak_evidence",
                "results", "limitations")
    missing = [key for key in required if not manifest.get(key)]
    if not re.fullmatch(r"[0-9a-f]{40}", manifest.get("commit_sha", "")):
        missing.append("valid_commit_sha")
    if not isinstance(manifest.get("dataset_records"), int) or manifest.get("dataset_records", 0) < 100_000:
        missing.append("dataset_records>=100000")
    if not isinstance(manifest.get("runs"), int) or manifest.get("runs", 0) < 3:
        missing.append("runs>=3")
    fields = {"elapsed_seconds", "peak_memory_bytes", "serialized_bytes"}
    if not fields.issubset(set(manifest.get("measured_fields", []))):
        missing.append("complete_measured_fields")
    results = manifest.get("results", {})
    if not all(isinstance(results.get(key), (int, float)) and results[key] >= 0 for key in fields):
        missing.append("measured_results")
    if not isinstance(manifest.get("limitations"), list) or not manifest["limitations"]:
        missing.append("limitations")
    return not missing, sorted(set(missing))


class EvidenceScaleTests(unittest.TestCase):
    NOW = "2026-12-14T12:00:00Z"

    def ref(self, kind, url):
        return {"kind": kind, "url": url, "observed_at": self.NOW}

    def test_reference_types_and_urls(self):
        for kind, url in [
            ("commit", "https://github.com/acme/app/commit/" + "a" * 40),
            ("pull_request", "https://github.com/acme/app/pull/12"),
            ("test_run", "https://github.com/acme/app/actions/runs/99"),
            ("document", "https://github.com/acme/app/blob/main/docs/evidence.md"),
            ("manual_review", "https://github.com/acme/app/issues/9"),
        ]:
            validate_reference(self.ref(kind, url))
        with self.assertRaises(ValueError):
            validate_reference(self.ref("commit", "https://evil.example/acme/app/commit/" + "a" * 40))

    def test_timestamp_timezone_and_freshness(self):
        self.assertEqual(evidence_freshness("2026-12-01T00:00:00Z", self.NOW), "FRESH")
        self.assertEqual(evidence_freshness("2026-10-01T00:00:00Z", self.NOW), "STALE")
        self.assertEqual(evidence_freshness("2026-12-15T00:00:00Z", self.NOW), "INVALID_FUTURE")
        with self.assertRaises(ValueError):
            parse_time("2026-12-14T12:00:00")

    def test_child_record_status_gates_and_rollup(self):
        doc = self.ref("document", "https://github.com/acme/app/blob/main/docs/a.md")
        test = self.ref("test_run", "https://github.com/acme/app/actions/runs/1")
        record = {"id":"T-0/WU-061","objective":"validate refs","status":"TESTED",
                  "updated_at":self.NOW,"evidence":[doc,test]}
        self.assertEqual(rollup([record]), {"TESTED":1})
        bad = dict(record, id="T-0/WU-062", evidence=[doc])
        with self.assertRaises(ValueError):
            validate_child_record(bad)

    def test_duplicate_child_ids_rejected(self):
        doc = self.ref("document", "https://github.com/acme/app/blob/main/docs/a.md")
        rec = {"id":"T-0/WU-061","objective":"x","status":"IMPLEMENTED","updated_at":self.NOW,"evidence":[doc]}
        with self.assertRaises(ValueError):
            rollup([rec, rec])

    def test_pr_discrepancies(self):
        expected = {"head_sha":"a"*40,"branch_head_sha":"a"*40,"status":"MERGED"}
        actual = {"state":"closed","merged":False,"head":{"sha":"b"*40}}
        self.assertEqual(set(detect_pr_discrepancies(expected, actual)),
                         {"WRONG_HEAD_SHA","CLOSED_UNMERGED","MERGE_NOT_CONFIRMED","STALE_BRANCH_HEAD"})
        self.assertEqual(detect_pr_discrepancies({}, {}), ["MISSING_PR"])

    def test_merge_requires_github_confirmation(self):
        rec = {"id":"T-0/WU-066","objective":"merge","status":"MERGED","updated_at":self.NOW,
               "evidence":[],"github":{"merged":False}}
        with self.assertRaises(ValueError):
            validate_child_record(rec)

    def test_verified_requires_post_merge_checks(self):
        rec = {"id":"T-0/WU-067","objective":"verify","status":"VERIFIED","updated_at":self.NOW,
               "evidence":[],"github":{"merged":True,"merge_commit_sha":"a"*40}}
        with self.assertRaises(ValueError):
            validate_child_record(rec)

    def test_blocker_report_fields(self):
        result = blocker_report("missing source","T-52","refresh inventory","Owner approves source")
        self.assertEqual(result["affected_scope"], "T-52")
        with self.assertRaises(ValueError):
            blocker_report("", "T-52", "next", "approval")

    def test_deterministic_report(self):
        doc = self.ref("document", "https://github.com/acme/app/blob/main/docs/a.md")
        rows = [{"id":"T-0/WU-062","objective":"b","status":"IMPLEMENTED","updated_at":self.NOW,"evidence":[doc]},
                {"id":"T-0/WU-061","objective":"a","status":"IMPLEMENTED","updated_at":self.NOW,"evidence":[doc]}]
        self.assertEqual(deterministic_report(rows), deterministic_report(list(reversed(rows))))

    def test_portfolio_metrics_separate_counters(self):
        result = portfolio_metrics(["PT-000001"], ["T-0"], ["T-0/WU-001"])
        self.assertEqual(result, {"programme_triggers":1,"owner_trigger_batches":1,"child_work_units":1})
        with self.assertRaises(ValueError):
            portfolio_metrics(["PT-000001","PT-000001"], ["T-0"], ["T-0/WU-001"])

    def test_synthetic_profiles_and_partition_counts(self):
        for size in (100, 1_000, 10_000, 100_000, 1_000_000):
            profile = synthetic_profile(size)
            self.assertEqual(profile["records"], size)
            self.assertEqual(sum(profile["partition_counts"]), size)
            self.assertEqual(len(profile["sha256"]), 64)

    def test_cross_partition_lookup(self):
        partitions = 16
        for sequence in (1, 16, 17, 100, 10_000, 100_000, 1_000_000):
            p = partition_for(sequence, partitions)
            self.assertEqual(p, (sequence - 1) % partitions)
            self.assertEqual(partition_for(sequence, partitions), p)

    def test_concurrent_allocation_is_unique(self):
        values = concurrent_allocate(12, 100)
        self.assertEqual(len(values), 1200)
        self.assertEqual(len(set(values)), 1200)
        self.assertEqual(sorted(values), list(range(1, 1201)))

    def test_concurrent_claim_has_one_winner(self):
        self.assertEqual(len(concurrent_claim("task-1", 32)), 1)

    def test_crash_replay_has_one_effect(self):
        for crash in (True, False):
            result = crash_replay_model(crash)
            self.assertEqual(result, {"effect_count":1,"acknowledged":True})

    def test_backup_restore_checksum(self):
        result = backup_restore_model({"records":[1,2,3],"events":["a","b"]})
        self.assertEqual(result["before_sha256"], result["after_sha256"])
        self.assertEqual(result["restored"]["records"], [1,2,3])

    def test_snapshot_checksum_rejects_tampering(self):
        snapshot = {"records": [1, 2, 3], "events": ["a", "b"]}
        checksum = snapshot_checksum(snapshot)
        self.assertTrue(verify_snapshot_checksum(snapshot, checksum))
        self.assertFalse(verify_snapshot_checksum({"records": [1, 2, 4], "events": ["a", "b"]}, checksum))
        self.assertFalse(verify_snapshot_checksum(snapshot, "bad-checksum"))

    def test_idempotency_rejects_conflicting_payload_reuse(self):
        existing = {"idempotency_key": "intent-001", "payload": {"repo": "TheRules", "path": "docs/a.md"}}
        self.assertEqual(idempotency_replay(existing, "intent-001", existing["payload"]), "REPLAY_EXISTING")
        self.assertEqual(idempotency_replay(existing, "intent-002", {"repo": "TheRules"}), "ACCEPT_NEW")
        original = copy.deepcopy(existing)
        with self.assertRaises(ValueError):
            idempotency_replay(existing, "intent-001", {"repo": "other/repo"})
        self.assertEqual(existing, original)

    def test_retry_budget_pauses_without_unbounded_retry(self):
        self.assertEqual(retry_decision(1, 3, 429), "RETRY")
        self.assertEqual(retry_decision(3, 3, 503), "PAUSE")
        self.assertEqual(retry_decision(1, 3, 400), "FAIL_FAST")
        with self.assertRaises(ValueError):
            retry_decision(4, 3, 503)

    def test_dead_letter_requires_owner_review_and_authorized_reentry(self):
        payload = {"repo": "TheRules", "path": "docs/a.md"}
        record = dead_letter_record("task-1", "RETRY_EXHAUSTED", 3,
                                    payload, "https://github.com/acme/app/issues/9")
        self.assertEqual(record["status"], "BLOCKED")
        self.assertEqual(record["payload"], payload)
        self.assertEqual(record["evidence_url"], "https://github.com/acme/app/issues/9")
        self.assertTrue(record["owner_review_required"])
        self.assertFalse(record["automatic_requeue"])
        with self.assertRaises(ValueError):
            reenter_dead_letter(record)
        approved = reenter_dead_letter(record, owner_approved=True)
        self.assertEqual(approved["status"], "REENTRY_AUTHORIZED")
        self.assertTrue(approved["reentry_authorized"])
        self.assertFalse(approved["automatic_requeue"])
        self.assertEqual(record["status"], "BLOCKED")
        with self.assertRaises(ValueError):
            dead_letter_record("task-1", "RETRY_EXHAUSTED", 3, payload,
                               "https://evil.example/issue/9")

    def test_session_handoff_is_manual_only(self):
        result = session_handoff("task-1", "validate", "owner-review")
        self.assertFalse(result["background_wakeup"])
        self.assertEqual(result["wakeup_mode"], "manual")
        with self.assertRaises(ValueError):
            session_handoff("task-1", "validate", "resume", wakeup_mode="background")

    def test_batch_pause_resume_cancel_preserves_child_states(self):
        original = {"state": "ACTIVE", "child_statuses": {"WU-001": "TESTED", "WU-002": "PLANNED"}}
        paused = transition_batch(original, "PAUSE")
        resumed = transition_batch(paused, "RESUME")
        cancelled = transition_batch(resumed, "CANCEL")
        self.assertEqual(paused["state"], "PAUSED")
        self.assertEqual(resumed["state"], "ACTIVE")
        self.assertEqual(cancelled["state"], "CANCELLED")
        self.assertEqual(cancelled["child_statuses"], original["child_statuses"])
        self.assertEqual(original["state"], "ACTIVE")
        with self.assertRaises(ValueError):
            transition_batch(cancelled, "RESUME")

    def test_capacity_gate_blocks_incomplete_claims(self):
        self.assertFalse(capacity_release_gate({})[0])
        manifest = {"environment":"local","commit_sha":"a"*40,"dataset_records":100_000,"runs":3,
                    "python_version":"3.13","measured_fields":["elapsed_seconds","peak_memory_bytes","serialized_bytes"],
                    "soak_evidence":"https://github.com/acme/app/blob/main/docs/soak.md",
                    "results":{"elapsed_seconds":1.0,"peak_memory_bytes":1024,"serialized_bytes":2048},
                    "limitations":["synthetic process-local profile only"]}
        self.assertTrue(capacity_release_gate(manifest)[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", type=int, action="append", default=[])
    args = parser.parse_args()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(EvidenceScaleTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    for size in args.profile:
        print(json.dumps(synthetic_profile(size), sort_keys=True))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())

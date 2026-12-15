#!/usr/bin/env python3
"""Offline reference tests for T-0 batch/lifecycle/queue prerequisites; not a production runtime."""
import hashlib
import json
import re
import threading
import unittest

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)

def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def canonical_path(path):
    if not isinstance(path, str) or not path or path.startswith("/") or "\\" in path:
        return False
    return all(part not in ("", ".", "..") for part in path.split("/"))

def canonical_repository(repository):
    if (not isinstance(repository, str) or repository != repository.strip()
            or repository.count("/") != 1 or "\\" in repository
            or any(char.isspace() for char in repository)):
        return None
    owner, name = repository.split("/")
    if (not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?", owner)
            or not re.fullmatch(r"[A-Za-z0-9._-]+", name)
            or name in {".", ".."}):
        return None
    return owner.casefold() + "/" + name.casefold()

def dependency_graph_valid(graph):
    for node, deps in graph.items():
        if node in deps or len(deps) != len(set(deps)) or any(x not in graph for x in deps):
            return False
    visiting, done = set(), set()
    def visit(node):
        if node in visiting: return False
        if node in done: return True
        visiting.add(node)
        if not all(visit(x) for x in graph[node]): return False
        visiting.remove(node); done.add(node); return True
    return all(visit(x) for x in graph)

def manifest_valid(slots):
    if len(slots) != 100 or sorted(x["slot"] for x in slots) != list(range(1, 101)):
        return False
    assigned = [x.get("programme_id") for x in slots if x.get("assigned")]
    return len(assigned) == len(set(assigned)) and all(assigned) and all(
        (x.get("assigned") and bool(x.get("programme_id"))) or
        (not x.get("assigned") and x.get("programme_id") is None) for x in slots)

TRANSITIONS = {
    "unassigned": {"planned"}, "planned": {"inspected", "blocked", "cancelled"},
    "inspected": {"implemented", "blocked", "cancelled"},
    "implemented": {"tested", "not_tested", "blocked"},
    "tested": {"pr_ready", "not_verified", "blocked"},
    "pr_ready": {"merged", "blocked"}, "merged": {"verified", "not_verified"},
    "blocked": {"planned", "inspected", "implemented", "cancelled"},
    "not_tested": {"implemented", "tested", "blocked"},
    "not_verified": {"tested", "pr_ready", "blocked"},
    "verified": set(), "cancelled": set()
}

def transition_valid(old, new, evidence=(), pr_url=None, merged=False, merge_sha=None, post_checks=()):
    if new not in TRANSITIONS.get(old, set()): return False
    if new == "tested" and not any(x.get("kind") == "test" and x.get("url") for x in evidence): return False
    if new == "pr_ready" and not pr_url: return False
    if new == "merged" and not (merged and merge_sha): return False
    if new == "verified" and (not post_checks or not all(post_checks)): return False
    return True

def event_hash(event, previous):
    return digest(previous + canonical(event))

def verify_chain(events):
    previous = "0" * 64
    for row in events:
        if row["previous_hash"] != previous or row["hash"] != event_hash(row["event"], previous):
            return False
        previous = row["hash"]
    return True

class EventLog:
    def __init__(self):
        self.rows, self.version, self.lock = [], 0, threading.Lock()
    def append(self, event, expected_version):
        with self.lock:
            if expected_version != self.version: return False
            previous = self.rows[-1]["hash"] if self.rows else "0" * 64
            self.rows.append({"event": event, "previous_hash": previous,
                              "hash": event_hash(event, previous)})
            self.version += 1
            return True

def idempotency_key(record):
    stable = {k:v for k,v in record.items() if k not in {"updated_at", "attempt", "note"}}
    return "trtt:programme:" + digest(canonical(stable))

def projection(rows):
    out = {}
    for row in rows:
        event = row["event"]
        out[event["task_id"]] = event["next_state"]
    return out

def queue_admit(task, allowed_repositories):
    repository = canonical_repository(task.get("repository"))
    allowed = {canonical_repository(value) for value in allowed_repositories}
    owner = task.get("owner")
    return (isinstance(owner, str) and owner.casefold() == "trtt-voyage" and
            repository is not None and repository in allowed and
            canonical_path(task.get("path", "")))

def queue_order(tasks):
    return sorted(tasks, key=lambda x: (-x["priority"], x["created_at"], x["task_id"]))

class TaskClaims:
    def __init__(self):
        self.data, self.lock = {}, threading.Lock()
    def claim(self, task_id, worker, now, lease_until):
        with self.lock:
            current = self.data.get(task_id)
            if current and current["lease_until"] > now: return False
            self.data[task_id] = {"worker": worker, "lease_until": lease_until}
            return True

def checkpoint_valid(cp):
    return (cp.get("branch", "").startswith("trigger/") and
            bool(re.fullmatch(r"[0-9a-f]{40}", cp.get("head_sha", ""))) and
            isinstance(cp.get("completed_steps"), list) and bool(cp.get("next_step")) and
            isinstance(cp.get("checks"), list) and "blocker" in cp)

def export_import(records):
    payload = canonical(records)
    return json.loads(payload), digest(payload)

def archive_events(rows):
    # Archive preserves the complete hash-linked history; pruning is not enabled by this reference policy.
    return {"events": list(rows), "retention": "append-only", "checksum": digest(canonical(rows))}

def allocate_concurrently(count):
    lock, counter, values = threading.Lock(), [0], []
    def allocate():
        with lock:
            counter[0] += 1
            values.append(counter[0])
    workers = [threading.Thread(target=allocate) for _ in range(count)]
    for worker in workers: worker.start()
    for worker in workers: worker.join()
    return values

class PrerequisiteTests(unittest.TestCase):
    def test_wu027_canonical_path(self):
        self.assertTrue(canonical_path("docs/policy.md"))
        for bad in ("../x", "/x", "a//b", "a/./b", "a\\\\b"):
            self.assertFalse(canonical_path(bad))
        self.assertEqual(canonical_repository("TRTT-VOYAGE/TheRules"),
                         "trtt-voyage/therules")
        self.assertEqual(canonical_repository("trtt-voyage/therules"),
                         "trtt-voyage/therules")
        for bad in ("TRTT-VOYAGE", "/TheRules", "TRTT-VOYAGE/",
                    "TRTT-VOYAGE//TheRules", "TRTT VOYAGE/TheRules",
                    "TRTT-VOYAGE\\\\TheRules", "../TheRules"):
            self.assertIsNone(canonical_repository(bad))
        allowed = {"TRTT-VOYAGE/TheRules"}
        task = {"owner": "trtt-voyage", "repository": "trtt-voyage/therules",
                "path": "Docs/Policy.md"}
        self.assertTrue(queue_admit(task, allowed))
        self.assertFalse(queue_admit({**task, "repository": "TRTT-VOYAGE/Other"}, allowed))

    def test_wu028_dependency_graph(self):
        self.assertTrue(dependency_graph_valid({"a": [], "b": ["a"]}))
        self.assertFalse(dependency_graph_valid({"a": ["b"], "b": ["a"]}))
        self.assertFalse(dependency_graph_valid({"a": [], "b": ["a", "a"]}))

    def test_wu029_exact_manifest(self):
        rows = [{"slot": i, "assigned": i <= 2,
                 "programme_id": f"TRTT-P{i:010d}" if i <= 2 else None} for i in range(1, 101)]
        self.assertTrue(manifest_valid(rows))
        self.assertFalse(manifest_valid(rows[:-1]))
        self.assertFalse(manifest_valid(rows + [rows[-1]]))

    def test_wu030_export_import_checksum(self):
        rows = [{"id": "a", "status": "planned"}, {"id": "b", "status": "tested"}]
        restored, checksum = export_import(rows)
        self.assertEqual(restored, rows)
        self.assertEqual(checksum, digest(canonical(rows)))

    def test_wu031_transition_graph(self):
        self.assertTrue(transition_valid("planned", "inspected"))
        self.assertFalse(transition_valid("planned", "verified"))

    def test_wu032_evidence_gates(self):
        ev = [{"kind": "test", "url": "https://github.com/TRTT-VOYAGE/TheRules/actions/runs/1"}]
        self.assertTrue(transition_valid("implemented", "tested", evidence=ev))
        self.assertFalse(transition_valid("implemented", "tested"))
        self.assertTrue(transition_valid("tested", "pr_ready", pr_url="https://github.com/TRTT-VOYAGE/TheRules/pull/1"))
        self.assertFalse(transition_valid("pr_ready", "merged", merged=False))
        self.assertTrue(transition_valid("merged", "verified", post_checks=[True, True]))
        self.assertFalse(transition_valid("merged", "verified", post_checks=[True, False]))

    def test_wu033_event_contract(self):
        event = {"event_id":"e1","task_id":"t1","actor":"owner","prior_state":"planned",
                 "next_state":"inspected","timestamp":"2026-12-14T00:00:00Z",
                 "authorization":"owner","evidence":[],"schema_version":"1.0"}
        self.assertTrue(all(k in event for k in ("event_id","task_id","actor","prior_state",
                         "next_state","timestamp","authorization","evidence","schema_version")))

    def test_wu034_tamper_detection(self):
        log = EventLog()
        self.assertTrue(log.append({"task_id":"t","next_state":"planned"}, 0))
        self.assertTrue(verify_chain(log.rows))
        log.rows[0]["event"]["next_state"] = "verified"
        self.assertFalse(verify_chain(log.rows))

    def test_wu035_idempotency_stability(self):
        a = {"id":"p1","intent":"build","updated_at":"1"}
        b = {**a, "updated_at":"2"}
        self.assertEqual(idempotency_key(a), idempotency_key(b))

    def test_wu036_duplicate_replay(self):
        a = {"id":"p1","intent":"build"}
        self.assertEqual(idempotency_key(a), idempotency_key(dict(a)))

    def test_wu037_conflicting_payload(self):
        self.assertNotEqual(idempotency_key({"id":"p1","intent":"a"}),
                            idempotency_key({"id":"p1","intent":"b"}))

    def test_wu038_atomic_append_conflict(self):
        log = EventLog()
        barrier = threading.Barrier(2)
        results = []
        def writer(name):
            barrier.wait()
            results.append(log.append({"task_id":name,"next_state":"implemented"}, 0))
        threads = [threading.Thread(target=writer, args=(str(i),)) for i in range(2)]
        for t in threads: t.start()
        for t in threads: t.join()
        self.assertEqual(sum(results), 1)
        self.assertTrue(verify_chain(log.rows))

    def test_wu039_projection_rebuild(self):
        log = EventLog()
        log.append({"task_id":"t","next_state":"planned"}, 0)
        log.append({"task_id":"t","next_state":"implemented"}, 1)
        self.assertEqual(projection(log.rows), {"t":"implemented"})

    def test_wu040_retention_archive(self):
        log = EventLog()
        log.append({"task_id":"t","next_state":"planned"}, 0)
        archive = archive_events(log.rows)
        self.assertEqual(archive["retention"], "append-only")
        self.assertTrue(verify_chain(archive["events"]))
        self.assertEqual(archive["checksum"], digest(canonical(archive["events"])))

    def test_wu041_queue_admission(self):
        allowed = {"TRTT-VOYAGE/TheRules"}
        task = {"owner":"TRTT-VOYAGE","repository":"TRTT-VOYAGE/TheRules","path":"docs/a.md"}
        self.assertTrue(queue_admit(task, allowed))
        self.assertFalse(queue_admit({**task,"repository":"TRTT-VOYAGE/TRTT-CLIENTFLOW"}, allowed))
        self.assertFalse(queue_admit({**task,"path":"../secret"}, allowed))

    def test_wu042_deterministic_queue_order(self):
        tasks = [{"priority":1,"created_at":"2026-01-02","task_id":"b"},
                 {"priority":2,"created_at":"2026-01-03","task_id":"c"},
                 {"priority":1,"created_at":"2026-01-01","task_id":"a"}]
        self.assertEqual([x["task_id"] for x in queue_order(tasks)], ["c","a","b"])

    def test_wu043_concurrent_claim_single_winner(self):
        claims, barrier, results = TaskClaims(), threading.Barrier(12), []
        def worker(i):
            barrier.wait()
            results.append(claims.claim("task", f"w{i}", 10, 20))
        threads = [threading.Thread(target=worker, args=(i,)) for i in range(12)]
        for t in threads: t.start()
        for t in threads: t.join()
        self.assertEqual(sum(results), 1)

    def test_wu044_expired_lease_reclaim(self):
        claims = TaskClaims()
        self.assertTrue(claims.claim("task","a",1,5))
        self.assertFalse(claims.claim("task","b",2,6))
        self.assertTrue(claims.claim("task","b",5,9))

    def test_wu045_checkpoint_contract(self):
        cp = {"branch":"trigger/a","head_sha":"a"*40,"completed_steps":["inspect"],
              "next_step":"test","checks":[],"blocker":None}
        self.assertTrue(checkpoint_valid(cp))
        self.assertFalse(checkpoint_valid({**cp,"head_sha":"bad"}))

    def test_wu046_resume_next_step(self):
        cp = {"branch":"trigger/a","head_sha":"a"*40,"completed_steps":["inspect","plan"],
              "next_step":"implement","checks":["lint"],"blocker":None}
        self.assertTrue(checkpoint_valid(cp))
        self.assertEqual(cp["next_step"], "implement")

    def test_wu025_concurrent_allocation(self):
        values = allocate_concurrently(500)
        self.assertEqual(len(values), 500)
        self.assertEqual(len(set(values)), 500)

if __name__ == "__main__":
    unittest.main(verbosity=2)

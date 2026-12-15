

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# T-0/WU-004 — Six-Repository Open Pull Request Snapshot

**Observed:** 2026-12-15T20:07:37.986Z (UTC)
**Method:** GitHub REST repository metadata, default-branch commit, open-pull-request collection, and open-issue collection; each open issue collection was filtered to exclude pull requests.
**Scope:** the six mandatory public repositories only.
**Authority:** TheRules is the only repository authorized for writes in this batch; the other five remain read-only.
**Master PR:** [TheRules #185](https://github.com/TRTT-VOYAGE/TheRules/pull/185)
**PR branch head at preparation:** `f2bc849c75e2c2ee67295308f4ea47996f45ea86`

> **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 1. Current repository and open-PR inventory

| Repository | Visibility / archive | Default branch SHA | Open PRs |
|---|---|---|---|
| [TRTT Voyage Publishing Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Public · not archived | `7483f4907d9bcfabd0ad09eb037b1ce3af9cfe1b` | 1 — [#228](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/228) |
| [ABU-TAHER](https://github.com/TRTT-VOYAGE/ABU-TAHER) | Public · not archived | `9f49b8ee213939e8be57784119f8dcac055d9852` | 2 — [#43](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/43), [#42](https://github.com/TRTT-VOYAGE/ABU-TAHER/pull/42) |
| [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | Public · not archived | `9a46267ea625b9e5bfd3f582f69bfac81c1967ba` | 0 |
| [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Public · not archived | `c618257bd36586eeed281c4595ecff2558e4bf59` | 4 — [#189](https://github.com/TRTT-VOYAGE/TheRules/pull/189), [#188](https://github.com/TRTT-VOYAGE/TheRules/pull/188), [#187](https://github.com/TRTT-VOYAGE/TheRules/pull/187), [#185](https://github.com/TRTT-VOYAGE/TheRules/pull/185) |
| [DR-DK SOVEREIGN AI OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Public · not archived | `e150ea402bce5acf545eee35a6e93b4dee76ca2b` | 0 |
| [GitHub SEO Spider Web](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-) | Public · not archived | `943a5e08a8334c2e88ebcb001b4dd71a3ea8c06a` | 1 — [#20](https://github.com/TRTT-VOYAGE/GitHub-SEO-Spider-Web-/pull/20) |

**Total open PRs returned: 8 across six repositories.** TheRules #185 remains OPEN and UNMERGED. PR counts describe the observation above and can change after the snapshot.

## 2. Open issue inventory (pull requests excluded)

| Repository | Open issues | References |
|---|---:|---|
| Publishing Website | 0 | — |
| ABU-TAHER | 0 | — |
| ClientFlow | 0 | — |
| TheRules | 0 | — |
| DR-DK AI-OS | 10 | [#585](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/585), [#584](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/584), [#576](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/576), [#537](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/537), [#527](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/527), [#518](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/518), [#470](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/470), [#399](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/399), [#268](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/268), [#248](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS/issues/248) |
| Spider Web | 0 | — |

**Total open issues: 10.** No issue was edited, closed, or assigned.

## 3. Interpretation and limits

- All six repository metadata responses reported public visibility and `archived=false`.
- Open PRs were counted from each repository's dedicated open-pull-request endpoint. Open issues were counted from the issues endpoint after excluding entries containing a `pull_request` object.
- Default-branch SHAs are the exact `main` commit SHAs observed above.
- This snapshot does not refresh commit status contexts, workflow check runs, branch protection, deployments, or runtime behavior. Those remain **NOT TESTED / NOT VERIFIED** by WU-004.
- Repository API visibility does not grant write authority. TheRules remains the sole write-authorized repository for this batch; five others remain read-only.
- No private repository names, URLs, source, metadata or relationships are included.
- No repository other than TheRules was changed.

## 4. WU-004 acceptance

**Result: IMPLEMENTED.** The six-repository open-PR inventory and exact references are recorded from the dedicated GitHub open-PR endpoint. This is a dated snapshot, not a permanent guarantee.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

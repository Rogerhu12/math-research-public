# Source90 actual source pulls and exact read scope

The existing read-only workflow was rerun through its original job endpoint. Run 48466934693, attempt 2, new job 148912864509 completed successfully. Root read the entire decoded log, 7,387 UTF-8 bytes, SHA256 b33be308771328ae5fac4939b5e86728f66d18047f0cb63c8b3ad31af77982f2. The run uses partial sparse clones and literal git pull, with only read permissions and metadata output.

| Repository | Actual pull commit | UTC observed | Rules | Status |
|---|---|---|---|---|
| math-research-public | 8e8e54a12b929309fe23b2c17cf5bcc489f47142 | 2026-12-10 05:03:06 | public root b9484a599d60e395cafa7258690df32bca330fc2; topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, unchanged | clean |
| math-research | 0b80ea5899aed3ac6cfc26c1b834d8fbfdd30e9f | 2026-12-10 05:05:54 | private root f91824ac60d4bc6180e9920d249caacfde83f714, unchanged | clean |

The preceding private actual pull was 03:50:12. The 04:50:12 hourly deadline was missed during native clone/pull failures and host interruptions; the new success does not retroactively satisfy it. No API content read, request file or failed native pull is described as an actual pull. The native private pull attempted during this interval timed out. The prepared push-trigger request was restored to its preceding contents, because this existing-job rerun had already supplied the intended read; see source90-rerun-request-and-interruption.md.

The public increment 5e7f006f to 2639cbd5 was read in an exact uncapped two-cut comparison. Root has read the complete 14,671-byte audit in messages, and the new peer 26f4ad91 HANDOFF, log, and R1 in full. Its persistent audit copy and the further 2639cbd5 to 8e8e54a1 increment are being recovered/prepared. The new private content increment is not yet fully read; this paragraph records only pull metadata. Source90 does not claim a fresh six-channel external-literature audit: the last complete one remains Source88. These scope statements will be updated after the corresponding reads.

The next private actual-pull deadline is 2026-12-10 06:05:54 UTC. Native public pull 19e17d18d2b3fd4caac46950392e0057ea2818de at 05:07:31 read unchanged rules and was followed by successful normal push of R296.

## Completed private metadata comparison and reads

At the fixed Source90 private actual commit, the topic directory has the same 22 entries as at the preceding actual commit. Only session directories 484698d4 and d05e1c1f changed. Root fetched both preceding and current HANDOFF and log files, read the complete new HANDOFFs (5,149 and 5,302 characters), and verified that the old logs are exact full prefixes before reading all additions (1,515 and 5,991 characters).

| Session | New HANDOFF blob | New log blob |
|---|---|---|
| Astra-Sha2-484698d4-20261201 | b1fdbdbfb0e6310d085e7b5d77d47d8f39d2a6a0 | 194e32c374e2335e649f628ab3c1ea651aff1f60 |
| Astra-Sha2-d05e1c1f-20261129 | ee4162dc2eb1a1a9e6dec905c51001f9c84c91c4 | 24cb4586e003dafed5fc94de77a263f4fa557d14 |

QUEUE changed globally from e056528d3f31008a465e3fd632bdbef02489068e to ef9d733f7d3b4399893c7c4004a6a60b5a1fddae; the complete target-topic row is byte-identical and retains the multi-session public-repository status. The designated route audit remains blob 57da5ce49308df184a46661a834c6eb26964ad98. No newly mentioned private mathematical proof or archive is claimed fully read. Only read metadata is recorded publicly here.

## Native publication index recovery

The first R297 publication helper stopped before any pull because the shared filesystem could not write the 30MB ordinary Git index. The clean local mathematical commit remained intact. No research files were removed. Enabling the cone sparse index for the already committed own session reduced the public index to 311,464 bytes; the worktree remained clean. Only the regenerable index of the separate read-only failed private clone was removed. The subsequent literal public pull at 05:11:55 reached a1bdbcd51623478db26ee1eddbbbc65f38127bba, read unchanged rules, and the normal R297 push succeeded.

The full 14,671-byte first-cut public audit is now restored as source90-public-mother-and-pair-increment.md, SHA256 dc0a89c602abe380fd7afe477418e5480a227aa20801b7a05adf5c9a29fc9d09. Root read it completely before the outage and matched the entire restored file. The 44-commit/103-path workflow tail has now also been read in full in messages; its dedicated file is being saved. The exact source90 actual endpoint remains 8e8e54a1, not the later recovery pull.

The workflow tail is now saved as source90-public-workflow-tail.md: 5,613 bytes, SHA256 89e1471a0ca94e805bfe4562f79a455b7e2f123b6eef926e866ffe8f893d4018. Root read the entire report. The exact 2639cbd5 to 8e8e54a1 comparison has 44 commits and 103 leaves, with eleven mother-topic paths and no two-curve path. The new peer's five files remain unchanged. The complete public #84/#85 comment streams were separately checked for the interval (04:48:14,05:03:06], with no new comments in it. The 11-path table and exact mathematical read scopes are preserved in the report.

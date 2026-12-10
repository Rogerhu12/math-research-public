# Source90 actual source pulls and exact read scope

The existing read-only workflow was rerun through its original job endpoint. Run 48466934693, attempt 2, new job 148912864509 completed successfully. Root read the entire decoded log, 7,387 UTF-8 bytes, SHA256 b33be308771328ae5fac4939b5e86728f66d18047f0cb63c8b3ad31af77982f2. The run uses partial sparse clones and literal git pull, with only read permissions and metadata output.

| Repository | Actual pull commit | UTC observed | Rules | Status |
|---|---|---|---|---|
| math-research-public | 8e8e54a12b929309fe23b2c17cf5bcc489f47142 | 2026-12-10 05:03:06 | public root b9484a599d60e395cafa7258690df32bca330fc2; topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, unchanged | clean |
| math-research | 0b80ea5899aed3ac6cfc26c1b834d8fbfdd30e9f | 2026-12-10 05:05:54 | private root f91824ac60d4bc6180e9920d249caacfde83f714, unchanged | clean |

The preceding private actual pull was 03:50:12. The 04:50:12 hourly deadline was missed during native clone/pull failures and host interruptions; the new success does not retroactively satisfy it. No API content read, request file or failed native pull is described as an actual pull. The native private pull attempted during this interval timed out. The prepared push-trigger request was restored to its preceding contents, because this existing-job rerun had already supplied the intended read; see source90-rerun-request-and-interruption.md.

The public increment 5e7f006f to 2639cbd5 was read in an exact uncapped two-cut comparison. Root has read the complete 14,671-byte audit in messages, and the new peer 26f4ad91 HANDOFF, log, and R1 in full. Its persistent audit copy and the further 2639cbd5 to 8e8e54a1 increment are being recovered/prepared. The new private content increment is not yet fully read; this paragraph records only pull metadata. Source90 does not claim a fresh six-channel external-literature audit: the last complete one remains Source88. These scope statements will be updated after the corresponding reads.

The next private actual-pull deadline is 2026-12-10 06:05:54 UTC. Native public pull 19e17d18d2b3fd4caac46950392e0057ea2818de at 05:07:31 read unchanged rules and was followed by successful normal push of R296.

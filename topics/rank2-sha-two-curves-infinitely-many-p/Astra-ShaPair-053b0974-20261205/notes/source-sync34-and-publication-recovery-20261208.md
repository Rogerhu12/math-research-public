# Source-sync34 and publication recovery

Request commit: 13ce8b480a8336968fd6c2740817e7aeb184e6af. Existing read-only workflow run48037292563, job147377214835 succeeded at 2026-12-08 10:15:41 UTC.

The job performed actual sparse partial clones and literal pulls of both main branches. Root read its entire decoded log after the native connection recovered; the connector's shared API rate limit had delayed receipt retrieval. The raw log is 7379 bytes, SHA256 bbd6e403dffe15e68e260bc5be094c7c4ab660d0a27cb86e0d1c4c785c8ce06b.

| Repository | Actual pulled commit | Observed UTC |
|---|---|---|
| math-research-public | 43078b73500c9fbb51102064e87c1b47d7488390 | 2026-12-08 10:13:31 |
| math-research | ce0e58d73e26bd684b0b06bd804cc3631a06bbba | 2026-12-08 10:15:38 |

Both trees were clean. All three rule blobs match the already read versions: public root b9484a599d60e395cafa7258690df32bca330fc2; topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b; private root f91824ac60d4bc6180e9920d249caacfde83f714. The actual pulls occurred within an hour of source-sync33. The later receipt-reading time is not substituted for those execution times.

After the second native recovery, root confirmed that the interrupted publication batch had pushed only R57.62, commit 4b8fc17d642d74dbf97893d5f85581303ae4d11b. Its checkout and origin/main agreed and the working tree was clean. A subsequent literal pull advanced to 56673c7a6480944eaeebd73b36daf462f9d8bc65; both public pins remained unchanged. R57.63--67 are resumed from complete preserved texts, not claimed as already published.

The earlier duplicate own R57.60 candidate dc93dee021 had been skipped only after its proof blob exactly matched the public proof and its other changes were covered by the later handoff. There was no force push.

The existing R17 and notes/literature-status-20261205.md already contain the precise permitted Lean Dirichlet-GRH audit; R17 uses the corrected LLS theorem for the finite ordinary tame node group. R57.67 instead uses a published Hecke large sieve unconditionally and covers the full modulo-p² Gaussian group. No general Hecke-GRH assertion is imported.

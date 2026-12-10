# Exact recovery of the completed first-request protocol fixture

The original two-layer fixture ended in session 32433 on 2026-11-12. Its four checks stopped at the first BVP call, with zero new Node requests. The r3 startup identity failure, the distinct current unaudited and previous audited heights, and the pending physical solver and acceptance obligations retain their original scope. [Original checks](2026-11-12-strong-physical-merit-first-request-correction.md) · [Stable-file manifest](2026-11-12-strong-physical-merit-first-request-stable-files.json)

The retired ordinary file is `notes/2026-11-12-strong-physical-merit-first-request-r1-tail-fixture_0001.json.gz`, 302113 bytes, Git `f9bc0a3018af9fc091fb1749741560bc880e47a9`, SHA-256 `ac10e7b56340d2e918721a8590851b0a97c3bca597e57d21bb5aedbc71397c0d`. Its complete numerical response came from a separate 301861-byte packet. The recovery program verifies the original writer, fixture, configuration and that primary. It reproduces the original ordered JSON, newline and gzip envelope and requires the complete target SHA-256. [Recovery program](../scripts/restore_first_request_fixture.py)

| Input in historical commit `8ef38046e8b04adc6da1093c0730e1fc8747c2c9` | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `computations/strong_actual_recorded_tail_port.py` | 14744 | `75b78c6bac685ea22126d48af20c6aacf813d449` | `7fc687bd4608f5656140dc19abebccfb66074684c46651513efe68818ec311f0` |
| `computations/strong_physical_merit_first_request_check.py` | 9751 | `1bfaede4c9227e31b436d991fc0c8a486b79d061` | `1edd731cfb9aec8a9320bb3eabe81d9c66c416f598cdaf4dab9ea2fd9daf5147` |
| `notes/2026-11-12-strong-actual-q105-freeq4-m24-tol7-disk-r2-config.json` | 2960 | `f07129ee6c5b954298dd9b9e4fd2d44329de327a` | `b91d89d6197f8c7fb586738db272f2395186be52829a121b6f2d4c0aab4ecc03` |
| `notes/2026-11-12-strong-actual-q105-sameH-tail-audit-exactraw-r1-response_0001.json.gz` | 301861 | `bde1f04fd182e4e0ebe2fc4687d266786d672ed5` | `92989c9bbeb8514c4dd3e395a6b0527c850028727d8f9e9d17090914f2b6a186` |

From a repository checkout, fetch the historical commit if absent, then restore to a disposable directory. An existing destination must match exactly.

```sh
git fetch --depth=1 --filter=blob:none origin 8ef38046e8b04adc6da1093c0730e1fc8747c2c9
python3 topics/visible-flex-larger-amplitude/scripts/restore_first_request_fixture.py --repo . --ref 8ef38046e8b04adc6da1093c0730e1fc8747c2c9 --dest /path/to/disposable-checkout
```

The affine protocol and disk-r2 termination manifests give the same exact identity at their historical names ending in `affine-protocol-r1-tail-fixture_0001.json.gz` and `disk-r2-tail-response_0001.json.gz`. Copying the verified restored file to either manifest's original name recovers that alias. Only the first-request copy is removed here. The production r4 command plan consumes the independent audited anchor. [Affine manifest](2026-11-12-strong-physical-merit-affine-stable-files.json) · [Disk-r2 manifest](2026-11-12-strong-actual-q105-freeq4-m24-tol7-disk-r2-terminated-stable-files.json) · [Production plan](2026-11-12-strong-actual-q105-freeq4-m24-tol7-physical-merit-r4-command-plan.json)

Native audit 48480135992/job148925394647 reconstructed all bytes and compared them with the original Git file at `3632157b298659aff7d358f74dba622efe0638f7`. The reconstructed plain JSON had SHA-256 `6019335bd9e36b9bc05dd56c136209a9f180df8e8fcd17d664069b1e95138d9f`, with historical gzip OS byte 3. Of 21176 topic/workflow texts at most 100000 bytes, the precise two fixture names or their SHA appeared in the administrative audit, three historic manifests and the original dispatch record. Fourteen larger texts were outside the search. The manual comparison reads the immutable original commit. [Byte comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48480135992) · [Manual comparison update](https://github.com/Rogerhu12/math-research-public/commit/c964ea297f1d3365290f426e62b3d9e31ab91c2e)

The separate administrative-table audit covered 118 documents and 284 directly linked small JSON ledgers. It found 72 table rows whose file identity and all digests occurred together in a single record, for 5288 digest bytes. All administrative tables remain in place. [Table audit](https://github.com/Rogerhu12/math-research-public/actions/runs/48478731825)

# Delayed Actions receipt and the next native source pull

The complete receipt of the read-only request at `0f910d8e51e30419042e2b3e7b1a3433a12e762e` became readable only after GitHub's primary quota recovered. Run **47897378891**, job **146903502049**, completed successfully. Root read the entire decoded job log, including the literal clone/pull commands, success checks and all rule hashes.

| Repository | Actual pulled main | Actual completion observed in the runner |
|---|---|---|
| Public | `b0f249bea685fdde30ab8e2c82a3012fb49f14c0` | 2026-12-07 19:01:43 UTC |
| Private | `767bfe65e409d1d6f09fd2addffc3ab9fd73eb00` | 2026-12-07 19:03:13 UTC |

The runner used actual `blob:none` sparse clones followed by literal `git pull --ff-only --no-stat --no-tags --quiet origin main`. Both checkouts were clean, and all three README pins matched the already-read rules: public root `b9484a599d60e395cafa7258690df32bca330fc2`, topic `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`, private root `f91824ac60d4bc6180e9920d249caacfde83f714`.

The [complete decoded log](source-sync-run-17-20261207.log) has 7,381 UTF-8 bytes, SHA-256 `0e60f617e516bea25ef38f31aecd9006573b03d387fb1a006822a17aea1b0206`, and Git blob SHA `d8c8e2b4f26c35e06d4193445094ecc83281c76d`. The displayed secret is masked; no credential is stored here.

This delayed evidence corrects the earlier conservative report of an hourly gap: **the private source was actually pulled before its 19:18:54 deadline**. At the time of the native retry report, that runner result had not yet been verified and was correctly not counted as an observed success. The later native public/private pulls at 19:20:05/19:20:13 and the public non-fast-forward rebase at 19:26:05 remain separate actual operations.

After another native recovery, a fresh public sparse partial clone and literal `git pull --rebase --no-stat --quiet origin main` completed at **2026-12-07 19:46:17 UTC**, reading main **a49bab4b1f8e6c36a583da936d386f340bffc941**. The checkout was clean, and both public README pins were checked again and unchanged. The latest private actual pull remains **0331265e3990c968115c95b6a749caeef7fd7a3b at 19:20:13 UTC**. Next deadlines are public 20:46:17 and private 20:20:13 UTC.

Publication encountered a non-fast-forward and immediately completed a literal pull --rebase at 2026-12-07 19:49:22 UTC. The actual fetched remote main was `d7f499ca4601880b5563ebdbbc6bb5166a9b1105`; both public README pins were unchanged. The next public deadline is 20:49:22 UTC. This is the fetched source commit, not the temporary rebased result.

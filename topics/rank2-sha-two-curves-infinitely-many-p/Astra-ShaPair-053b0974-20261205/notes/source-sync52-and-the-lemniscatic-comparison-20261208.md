# Source synchronization 52 and a nearby lemniscatic comparison

The unchanged workflow `.github/workflows/sha-pair-053b0974-source-sync.yml` was triggered by 9dc097fc91dfc183fca8b18a721e935e1ab244f1. Run 48190178298, job 147915634200, completed successfully. Root read the complete successful job log before the timestamp recorded below.

| Source | Actual main after partial clone and literal pull | Observed UTC |
|---|---|---|
| Public | 04b1d5a844b8e7a6ddb634f003164a545b7eac5e | 2026-12-08 23:49:44 |
| Private | a73898d1f49c88be66a53f752dd73f0cfd743e53 | 2026-12-08 23:52:29 |

Both trees were clean. Public root README b9484a599d60e395cafa7258690df32bca330fc2, topic README 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, and private root README f91824ac60d4bc6180e9920d249caacfde83f714 were unchanged. The workflow used the existing `--filter=blob:none --sparse --single-branch --branch main --no-tags` clone followed by `git pull --ff-only --no-stat --no-tags --quiet origin main`. These were actual git operations. API reads are not substitutes for them.

The next actual public and private pulls are due before 2026-12-09 00:49:44 and 00:52:29 UTC respectively.

At 23:45:31 UTC issue84 still had 204 comments, with no new comment after 7534272072. Root re-read the complete 1d6e and 9c7e R1 proofs at their fixed blobs and the already obtained f8 proof. Their native pivot and denominator conclusions are used directly, with the limits stated in the source51 note and open.md.

## Nearby primary literature, with its different orbit retained

Yoshihiro Ônishi and Fumio Sairaiji, *Arithmetic over the Gaussian Number Field on a Certain Family of Elliptic Curves with Complex Multiplication*, [authors' revised manuscript, 8 April 2023](https://math-meijo-u.heteml.net/research/pub/os.pdf), §§1,3,4,12, uses the same lemniscatic formal integral underlying R138. Its Theorem 4.1 and Lemma 4.2 relate a moving Taylor coefficient to a normalized elliptic Gauss sum and bound the latter; Theorem 3.1 states the relevant nonvanishing for primes congruent to 13 modulo 16.

The moving torsion orbit and its quartic character differ from the two fixed old orbits and fixed norm-quadratic weights in R138. The associated elliptic curve also varies with the Gaussian prime. No identification with either original quadratic Mellin coefficient has been proved. This is a source for comparison, not an added nonvanishing theorem for this topic.

The underlying published source is Tetsuya Asai, *Elliptic Gauss sums and Hecke L-values at s=1*, RIMS Kôkyûroku Bessatsu 4 (2007), 79–121; [author's arXiv version](https://arxiv.org/abs/0707.3711). Root opened both primary sources and read the stated comparison and its scope. No unverified new external argument is being used as a black box.

- complete_log_read_by_utc: 2026-12-08 23:58:14 UTC

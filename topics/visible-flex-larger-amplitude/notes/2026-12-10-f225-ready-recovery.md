# Recover the frozen d12/f225 ready state

The earlier endpoint solver's primary response contains a complete copy of its ready state. The attached manifest fixes the original paths, mode, commit, byte counts, SHA-256 and Git blob identities. On the immutable snapshot the stored gzip has 384322 bytes. Pretty-printing its top-level `ready` member gives exactly the separate 210091-byte ready file. The original plan binds all thirteen scientific source hashes, parameters and the old warm input; its actual finite run, summary and primary remain in history. Its reported convergence concerns the earlier new-metric endpoint computation only. Any future use of this state remains due under the original scientific budget and checks.

Run from the repository root. A partial clone can first fetch the historical commit if it is absent.

```sh
git fetch --filter=blob:none origin 8ef38046e8b04adc6da1093c0730e1fc8747c2c9
python3 topics/visible-flex-larger-amplitude/scripts/restore_f225_ready.py \\
  --repo . \\
  --manifest topics/visible-flex-larger-amplitude/notes/2026-12-10-f225-ready-recovery.json \\
  --dest .
```

The output appears at the original `topics/visible-flex-larger-amplitude/notes/2026-11-12-closure-newg-strong-m20-frozen-d12-f225-ready.json` path. It can instead be restored into a scratch root by changing `--dest`, or checked without writing by using `--verify-only`. The operation reads the historical scientific response, verifies its two hashes, applies the historical serialization and checks both output hashes before publishing the bytes. The pre-retirement native job additionally verified the exact identity of the separately tracked output. No scientific computation is replayed and the 342155-byte Nelder source-gap record stays protected.

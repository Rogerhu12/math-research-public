# Recover four original ready extractions

This administrative recovery retains the original consumers and scientific producer. Four derived JSON copies, totaling 579773 bytes, are removed by an ordinary commit; all historical commits are preserved. Their independent primary gzip objects and original writer are pinned by commit, byte count, Git blob and SHA-256 in [ready-extraction-manifest.json](ready-extraction-manifest.json). The q098 output and the unrelated Nelder producer-gap file are excluded.

From a partial clone, run:

```bash
python3 topics/visible-flex-larger-amplitude/scripts/ready-extractions/restore_ready_extractions.py --repo . --manifest topics/visible-flex-larger-amplitude/scripts/ready-extractions/ready-extraction-manifest.json --dest /path/to/disposable-checkout
```

If the pinned historical commit is absent, fetch only that commit with `git fetch --filter=blob:none origin 8ef38046e8b04adc6da1093c0730e1fc8747c2c9`. The script does not fetch or pull. It verifies the original writer but never imports or executes it. It decompresses the archived primary, serializes only its `actual_tail.ready` member with the original expression, and validates the complete output identity before writing any consumer path. Existing different contents are not overwritten.

Before this deletion, native publication 48429481482 ran the same administrative extraction with `--verify-only --check-current`; all four paths had to match their expected current mode and full byte identity. This is recovery from the independently archived primary output, not a scientific rerun of the fullflow solver. Large scientific bodies stay inside the native process. The exact audit is Git blob b41ca4e6fe29a87b47ac751e2f31527cd8b979c7 (6394 bytes).

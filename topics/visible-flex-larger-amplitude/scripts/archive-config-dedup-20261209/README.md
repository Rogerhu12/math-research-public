# Exact archived configuration duplicates

This ordinary cleanup removes only the 73 byte-identical archived copies listed in notes/2026-12-09-archived-config-duplicates.json. All seven canonical files remain in their original paths. Every old copy has exactly the same bytes, Git blob SHA and SHA-256 as its listed canonical file. No numerical computation is required to reproduce it.

From the topic directory, restore all 80 original names into a separate scratch tree:

python3 scripts/archive-config-dedup-20261209/restore.py notes/2026-12-09-archived-config-duplicates.json . --restore-into /tmp/larger-original-archived-configs

Use that restored tree for historical consumers which require the old copied paths. The restorer verifies every source and every restored target and is idempotent. The original paths also remain available in Git history before this ordinary cleanup commit.

The native publisher verifies the current type/mode, size, Git blob SHA and SHA-256 at each retained and removed path, then restores all names in scratch before pushing. Seven original files, 73 duplicates and 192650 removed ordinary bytes are accounted for. No source, scientific parameter, nonce or unique return is altered. The unrelated Nelder output with an unresolved producer hash remains untouched.

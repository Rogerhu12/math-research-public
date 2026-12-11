# Reversible whitespace changes in earlier JSON records

The JSON values and key order are unchanged. The original byte layout is reconstructed by the accompanying formatter and verified by its original SHA256. Original historical hashes continue to identify those reconstructed bytes. The full unmodified records also remain in Git history at 461e22fbd4b4835e9828feb805d60b06ab866784.

Tracked executable sources, serialized source records and all small workflow files were checked for original-file hash dependencies. Any such record was left unchanged. This change preserves completed and unfinished scientific outputs and executes no scientific iteration.

To emit the original bytes of a listed file, run the formatter from the topic directory and pass the relative path.

    python3 scripts/restore_legacy_json_layouts_2.py notes/example.json

372 files were restored byte for byte before this commit. The full restoration records are in the adjacent legacy-json-layouts-2-*.json files.

# Exact recovery of historical JSON formatting

Each listed file retains exactly the same JSON literal tokens in the same order. Only whitespace outside strings is compacted. Every candidate was restored byte for byte using the recorded indentation and final newline before this commit. Numbers, strings, source text inside strings, parameters, arrays and returned values are unchanged. No scientific budget is executed or replaced.

The helper scripts/restore_legacy_json_format.py emits the original bytes after checking the supplied original SHA256. Use --indent with the recorded number of spaces or tab, add --trailing-newline when the table says yes, and supply --sha256. The entire original tree is also retained at commit bfb75410aa7cde8abaf7a612362a411da594386c. Sources referenced by executable or serialized filenames or by executable original-byte hashes were excluded.

| File | Original bytes | Compact bytes | Indent | Final newline | Original Git blob | Original SHA256 |
|---|---|---|---|---|---|---|
| notes/2026-12-11-r1875-raised-physical-geodesics.json | 6179 | 3667 | 2 | yes | 8de0e94e6befd3554d25840c4d4063b18b7269eb | 74753de425bd5b4cd9b851ec0c54a394d28d90f6c1111b619f413aee8ecde7da |
| notes/2026-12-11-r1863-all-node-elliptic-shoulder.json | 3629 | 2554 | 2 | yes | a86b8f48de19d055957b7bdf021c1df87f1c675e | decd397f3acc60291476d88315f5e0a41a756f9dd6786ab237b0fd498daa1707 |
| notes/2026-12-11-r1847-whitney-curvature-shoulder.json | 3346 | 2278 | 2 | yes | e16b1378591bc5ee771c44489db15436e8fc8841 | c3550ec2e2c4eccbd3e51d7b3afd067a2f7ea57e8d24461838f2adfd1987d4fa |
| notes/2026-12-11-r1839-real-harmonic-shoulder.json | 3176 | 2127 | 2 | yes | dba4c107da4e1fc6de11a26a4cfdd4bb2c4d2e29 | 2f25f413ba46bc1fd288f4b2faeaf6e5cfe10900d7a9fbf3e43bddbd7770b3c5 |

# Reproducing the retained uniform-flow certificate

The proof evidence for workflow run 43307149760 remains in the nine block manifests, execution receipts and worker logs. On 2026-12-06 the 154 currently present completed leaf JSON payloads (9,679,014 bytes) were individually SHA-256 checked against those unchanged manifests and removed as reproducible bulk. Previously removed binary arrays remain reproducible from the same inputs. The diagnostic span_0002_root.json, which is not a completed leaf in the retained manifest list, is retained.

No successful mathematical verification was repeated for this storage change. Every completed leaf still has its exact interval, subdivision word, expected JSON hash and, where applicable, array hash and size in its block manifest. Source, input, parameters and original execution receipts are retained.

## Pinned inputs

Run: 43307149760. Original trigger commit: e251d0d7982f8666671e112dc31b0bc2dfcadb21.

Worker: scripts/fourfold_phase_core_flow_cover.py, SHA-256
569ffd0e582865d840cdb5a31241da50609f0c3ad049b1d8850992b8bbbaa000.

Object: data/phase_ring_continuation/type_fixed_step02_d5_exact_affine_step5_object.json, SHA-256
91040c2271fa32c42e79d2af1ee706d4362683ecbc18f1000de2521b8c136848.

The original input and direction hashes are respectively
0d17500ac49c845b402145c4d0a48170b7163ec0d7e6ed6f0eedcc1c649ca59b
and 8db5d57d65ea49cfe3a0df250714392300c98feeb2e0de2774aacbb4764d89ab.
All dependency hashes are in each manifest's identity.dependency_sha256.

The exact center is -7789843107295549/4611686018427387904 and the parameter half-width is 1/1000000000. Identity parameters are modes=4, primitive_nodes=512, angular_nodes=1024, bits=192, native_order=32, native_radius=1/64, outer_radius=3, sample_radius=5/4, time_nodes=40, time_terms=24, flow_degree=32, normalized_angular_strip=1/16, momentum_scale=8, and the original maximum subdivision depth 8.

## Regeneration

Run from the topic directory, with the pinned source and dependency versions and their documented numerical runtime. Generate into a temporary output directory, not into the repository:

~~~sh
python scripts/fourfold_phase_core_flow_cover.py --first-span FIRST --last-span LAST --out-dir OUTPUT
~~~

The nine half-open blocks (FIRST, LAST) are (0,20), (20,40), (40,60), (60,80), (80,100), (100,120), (120,140), (140,160), and (160,174). Compare the regenerated identities and completed leaf hashes with the corresponding retained manifest. This is a reproduction recipe, not a request to rerun any already successful certificate.

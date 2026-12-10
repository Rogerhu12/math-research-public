# One frozen physical S4 receiving shoulder

The proof is [R1548](../../results/R1548-a-frozen-s4-strip-pays-initial-space-and-finite-curvature.md); the full [input and run ledger](../../notes/2026-12-10-r1548-frozen-shoulder-budgets.md) records the exact original word, source groups, parameters, completed budgets and hashes.

Files in this package:

- directed_frozen_shoulder.py is the exact original 128-bit interval verifier.
- original-free-shoulder-source.json and original-free-depth-source.json retain the two previously unregistered original producer groups. Their seven earlier parent groups are already retained under R1539, R1545 and R1546 and are not duplicated here.
- directed-native-workflow.yml is the literal workflow that produced run 48465810624.
- restore_sources.py restores literal small source files, or separately downloads the exact original frozen artifact. It never starts an optimization or a scientific verification.

With authenticated gh available, source-only restoration is:

~~~sh
python restore_sources.py /tmp/r1548-work
python restore_sources.py --original-artifact /tmp/r1548-work
~~~

The original completed verification used Python 3.12, numpy 2.2.6 and python-flint 0.8.0 at 128 bits, invoking directed_frozen_shoulder.py with each part number 0,1,2,3 in separate native jobs. The archived workflow is the exact environment and invocation. No extra verification was run for registration.

The original physical input is the k=0,n=9 result of quarter_screw_free_depth_shoulder.py in run 48463361077. Its production environment used numpy 2.2.6 and scipy 1.15.3 with one BLAS thread. The original producer program includes both n=9 and n=13; its literal full budget is preserved. If reconstruction is later needed after the original artifact expires, matching the 45-entry coefficient SHA-256 in the ledger is required before calling it the same fixed physical input.

The verified graph is not a completed whole-cap movie. Its initial curvature, support, diameter contribution and explicit central finite common metric are proved. The actual complete cap-to-band common metric and global all-time normal tube remain open.

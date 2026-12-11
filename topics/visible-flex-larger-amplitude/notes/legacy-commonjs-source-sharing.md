# Byte-exact sharing of historical CommonJS sources

Each listed source is reconstructed from its unchanged local base and explicit line edits. SHA256 checks verify the base and the complete original bytes. Running a wrapper with --restore-original-source emits those original bytes without executing its calculation. Historical Git commits also retain the original full files.

All selected files were screened against tracked executable sources, serialized source identities, loader filenames and small workflow files. Historical hashes in prose identify the reconstructed original bytes. Every reconstruction was tested through Node, compared byte for byte and syntax checked. Separate harmless CommonJS fixtures verified the main and imported module identity, exports, filename, directory, relative require and argument scope using the installed Node runtime. The wrappers use the module object's existing _compile method to retain that scope. They require a Node version with that method. No original scientific calculation was executed, and no result or budget changed.

| Original path | Unchanged base | Original bytes | Wrapper bytes | Original SHA256 |
|---|---|---|---|---|
| computations/reverse_6b811939/three_moment_21/ellipse_closed_xyz.js | computations/reverse_6b811939/ellipse_lp11/ellipse_closed_xyz.js | 10870 | 3225 | 9456b3c7afab006023135cf9b37f7572c23416dc66f2ec4160028587a5effde1 |
| computations/reverse_6b811939/three_moment_21/d2_sg_lightcone.js | computations/reverse_6b811939/ellipse_lp11/d2_sg_lightcone.js | 7974 | 1638 | 1d4a94c52ea73bf966e9e08c929d5f947e85ab9f8b9cc242f4df0ce8c5251b62 |
| computations/reverse_6b811939/chord_diagonal_priced_interval.js | computations/reverse_6b811939/chord_diagonal_bridge_interval.js | 8930 | 5104 | 62953c425a83de0c525ad7aa034b4e1c696933501631823330e17b5bb8ed89e6 |
| computations/reverse_6b811939/c2_polarized_continuation.js | computations/reverse_6b811939/c2_polarized_cubic_fit.js | 6221 | 3387 | 2032bddee17bd19720c4e359eca8d1ac63306846225f3b70a5211bf8600e45d7 |
| computations/reverse_6b811939/circle_front/weak_variable_normal_balls_v2.js | computations/reverse_6b811939/circle_front/weak_variable_normal_balls.js | 3141 | 1652 | c8c58e3140508ad1b2af91d555b48c5a8dccbcbc64e835c6cc57768ec019b8d8 |
| computations/reverse_6b811939/chord_scaled_seed.js | computations/reverse_6b811939/chord_diagonal_algebraic_seed.js | 2831 | 1405 | cd05c2d1d957ddea3686adbc934393f62c7d9d29943109e7685cea9497bf3cd3 |
| computations/reverse_6b811939/circle_front/fixed_band_weld.js | computations/reverse_6b811939/circle_front/hard_cartesian_weld.js | 3706 | 2417 | b068b80ce9cbff98ada8b6f31ed94beb9a88e52dcde98828fb89a2f3e35509e5 |
| computations/reverse_6b811939/three_moment_21/d2_sg_closed.js | computations/reverse_6b811939/ellipse_lp11/d2_sg_closed.js | 3502 | 2377 | f7f9a4e421fb148f5a2f128ab254d14f03b654ae657d1d2c0ee921f62f02b2e3 |
| computations/reverse_6b811939/circle_front/gauss_area_control.js | computations/reverse_6b811939/circle_front/gauss_slow_waist.js | 2633 | 1499 | 22b3a84c13214eb9306f4b11bdb159e1a6124e7e4224bb07d95cc0b8166158b9 |

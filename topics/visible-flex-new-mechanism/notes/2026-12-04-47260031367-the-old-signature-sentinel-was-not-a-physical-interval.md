# The original signature sentinel was not part of the physical arclength interval

Official [run 47260031367](https://github.com/Rogerhu12/math-research-public/actions/runs/47260031367), job 144796924317, used trigger `2a330a4460d298a79bd576d3be83e2172f9234ce`. The attempt stopped during reconstruction of the previously saved signed-radius state. Its first call used the auxiliary pair [-2,-1] to denote an identically active cutoff. The partition builder incorrectly added these numbers to the physical interval [0,1]. The inverse-arclength cover correctly rejected that outside query.

No new linear program, physical curve candidate or full annulus direction was evaluated. Two preliminary arclength charts had been assembled in memory before the exception, without a restorable file. The next attempt necessarily rebuilds those preliminary charts; it does not repeat the earlier 64 candidates or any returned full surface.

The correction keeps the original exact spline knots, checks that they span [0,1], and adds only cutoff endpoints strictly inside that physical interval. The frozen original state still uses its identically active gate. This changes neither its field definition nor the new entrance-sign restriction.

The recorded exception was ArithmeticError: The arc inverse cover is empty. The inner elapsed time was 228619281 ns; the outer invocation was 915950161 ns including the inner program. The 2411-byte summary has SHA-256 `e13e1bec447760c39369c68edca3cc80deb4949c6b7d7f2987a0f7d11a8e94b2`. Artifact 15805388973 has 1867 ZIP bytes and SHA-256 `2950e486b969bb243cd49834bf6997a0ded6cae51083efed235b2f7dc92efa8b`.

The repaired sign-partition source is blob `5bab5430c0b227cf7d2945d4522a41e5fe5f3d49` and the updated configuration is `3fa0c715aa21087d4045f938f1e098cff81a08c1`. The remaining source and workflow definitions are unchanged. This failed initialization gives no scientific acceptance or exclusion of the new whole bridge.

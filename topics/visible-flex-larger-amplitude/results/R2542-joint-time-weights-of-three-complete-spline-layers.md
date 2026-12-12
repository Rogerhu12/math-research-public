# R2542. Joint time weights of three complete spline layers

**Finite numerical test.** Use the full physical R2151 movie and the three additive spline layers in each row. The first two are R2246 section 3 and the listed R2354 section. Keep the induced metric at the actual initial position in that row. Each triple below gives the sampled whole-sphere spectral Gram error in ppb before synchronization, after cubic synchronization and after the joint weight solve. The middle time sample is the binary64 node .49999999999999994.

R2354|Third|Middle|.972|1
---|---|---:|---:|---:
1|R2386 fine|10612,5632,.09706|611.19,641.70,60.96|.09180,.09180,.09104
0|R2438 section 1|14197,8734,682.31|946.45,919.97,73.92|.31054,.31054,.31167
1|R2426 section 2|5597,4784,178.25|157.90,116.54,20.15|.20176,.20176,.20016
1|R2434 section 2|12999,13330,1994.72|1005.45,1359.38,150.58|.19869,.19869,.19326

Use an independent scalar coefficient for each stored initial correction and each positive-time position correction, evaluated on its own native radial and angular space. Initially interpolate the three cardinal vectors by their respective not-a-knot cubics. Synchronize by sampling this concatenation on the last layer's time grid including zero and interpolating those vectors by a single not-a-knot spline. Lock zero. At every positive test time whiten the columns of the entire derivative field by their Gram eigenbasis with ridge $10^{-17}$ times the largest eigenvalue. Use eight damped weighted Gauss–Newton steps on the real three-component position Gram residual, powers $2,2,2,2,2.6,3.2,4.2,6$. Along each trial direction use the actual quadratic residual on the thirteen fractions $j/12$ including zero and average the fractions by the program's exponential weights.

The training and auditing grids use $(81,57,23,2,.5)$ and $(152,112,47,4,.372)$ in the program's new_grid convention with grading .65 and .73. Reconstruct positions from scratch for the audit. Time nodes are the union of the 97 Lobatto points, the listed fourteen additional probes in the program and the final layer's saved times. At .703125 even the first row moves from .06678 to .08122 ppb. At .972 the first row's maximum absolute coefficient reaches 10.76. The middle gain does not extend to the late shoulder and cap. This test prices only the actual finite weight changes. It gives no lower bound for other weights or for freely varying spatial positions.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/a667dd186efde57aa7e8a3fdf418ac77e8a36484/.github/workflows/larger-6b811939-joint-time-weights-for-all-three-physical-layers.yml) · [Public run 48943925984](https://github.com/Rogerhu12/math-research-public/actions/runs/48943925984). Three parts per row, every third clock starting at offsets 0, 1 and 2. Part and coupled-state NPZ SHA-256.

```
0 47521c7ebdb02a9b213b819708dbe80e5169bf7d992de956005677eb691c0652
1 e86ddeffd8873b65e337bd49b1018a4bd50773f4c86f8149db246c21b4addc2b
2 3611ada0434908aa627131cfc4f46657a14677b0cd9c954661a2d15c210947d3
3 43b89161bb0755c32f41d2eb83cb4394a81dce98fad9114eec5e89d1eae28764
4 2d94e482ff3f55444171a113f7054bad175541b27301d39088db10ef9f7e80c7
5 fb453738b42d831b1b6759f03295d2927f6e32b83162663568aab347d1184161
6 cff7650b616345430ef96e276e603b29c02661c47c4d1c9bf1c9b106128113b2
7 125726df4f5ede3000adfcf30c118eb786412b905dbbe31b4d23f30b23da0d0f
8 5ca5a8d191d77dfdca61658b08a5d2ac7d83c09ac521618fc966b9ad67870d88
9 4bafe861783a90b4df98277b371675adb4cff64edb6038822d6f17c1bcbfe69b
10 639270e5c0f8a529f0ced1eb4c243bca03f16dc2004e56fbb522e37a188768be
11 e85784001ab500bd8f219882644b7a0400042d20725b713a0c8aee6f0bb0e27a
```

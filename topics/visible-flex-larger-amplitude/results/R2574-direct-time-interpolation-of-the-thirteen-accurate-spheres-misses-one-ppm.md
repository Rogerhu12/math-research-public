# R2574. Direct time interpolation of the thirteen accurate spheres misses one ppm

**The thirteen-clock B sample does not extend by ordinary cubic or linear interpolation.** Retain the three physical position layers of R2530 B at their original clocks. Call this predictor $P$ and the underlying R2151 motion $Q$. Add to $P$ the fourth high-grid position solve from R2530 at the thirteen selected positive times, with zero increment at zero. Let $F_i$ be the resulting surfaces and $g$ the metric of $F_0=P(0)$. Interpolate either the fourth correction alone on $P$ or the total correction on $Q$. Every choice below uses the same $g$ and physical parameter. The reported peaks are maxima of the sampled relative spectral error in ppm.

Motion|Peak|Time of peak
---|---:|---:
$P$|13.465677|81/192
$P$ plus not-a-knot cubic of $F_i-P(t_i)$|13.612629|81/192
$P$ plus chords of $F_i-P(t_i)$|13.493163|81/192
$Q$ plus chords of $F_i-Q(t_i)$|45.706951|29/192
$Q$ plus not-a-knot cubic of $F_i-Q(t_i)$|70.054599|80/192

The last two constructions remove all interior clocks of the first three correction layers. The largest sampled absolute curvature across the five checks was below 3.019704. There is no inference from that sample to a reach bound. Adding a fourth correction computed only at the thirteen times leaves a time error hundreds of thousands of times the target scale at $t=81/192$ in both of the first two extensions. Keep the actual endpoint positions and solve for new interior positions.

**Sampling.** Use the union of $j/192$, 97 Lobatto times, the fourteen common nodes, their midpoints and all internal predictor nodes. This yields 354 distinct binary64 times. On each radial chart include the native knots, high-grid knots and two points with offsets $(j+.368)/2$ on each high-grid span. Include both mirrors and 185 angular points with offset .249 on the quadrant. This gives $(1653+1075)\cdot187$ sites per time. The metric and principal curvatures are evaluated from actual position jets. These are floating point measurements.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/c925e2928e25b3916f1c78bcec3c0033a31cd9b3/.github/workflows/larger-6b811939-actual-fine-sphere-at-interpolated-native-positions.yml) · [Public run 48951173741](https://github.com/Rogerhu12/math-research-public/actions/runs/48951173741). Parts 0 through 7 use cyclic time assignment. Columns give part, sample count, report SHA-256, state SHA-256, artifact ID and ZIP SHA-256.

~~~
0 45 8e3fae0236dc3950e0b4a07602c2d645d5517cfd18c54184c0ecc238970f537f 0d6537d3a01bde0b2170a407925093fcf094fdb805c5308d6d165eea6d999512 16607696223 abbfed0b2417099ad0f6343c3a4c6ce45bf23e8b74f3e98b643c0e501e6dc1da
1 45 a98b525ad8cf5279bd6ad72bdd1d3f099302d9de363a2e4f09ef66aa21d389c6 3ad2e5ce38ee1d78af48facffc5885ec1dbb42a8b3882b65a3b0fc6199279d6a 16607800713 ef44a1d0610244c875913bf0c5e37498c0d6affc85301d2e27718a72f8bf942d
2 44 8d3645d7d04d099160e1354e931f8f4c17acacb3f355f0aad07d769279f3a6f9 b4ac097420168ed46762a45011252e590cb288cf65570ca913cad51ab44c0b20 16607761069 468aaadbbde13f50c21e40007481ef3649b114283aab5f31b96fd32cbe9c367a
3 44 ac06fc6f5eb719a36ebd06d9cebf532ff73566531f2a9c6ace31ba3aea0c00ff d40ca1a8eec7d9ee7dd917ea39fa27677e92c2236b27b4c2b107e01e8e3eaa48 16608510588 4243ab17cad780f215418e0b0c38a67315ac722a53533cf8c921f900bc299fbc
4 44 239a31b6482debc3630ae9eb16e0a15fb8c33c20a0cd076bdca0866fd4c959aa 54d5786b8e1a062eef5785675c13d6d326cf8da61671048bdc21213266650e1a 16607658751 5bd25733fa9389b5cbbdf432022e5a40f695091e0c3f37aa1dde3d69ff8f2f04
5 44 48107f046bc14425f32d7e7ba863952752276401dcf2a2dd2a8938e904e8ca3f 5c64cab0ac367be84c799b7a6125968737136af9d5cf5021831e4e685bf6cb14 16607873126 b33f51eefb31ba4c3fe275d2abc9baa05b14353f79ba8ccf07e33a3dc9544d07
6 44 d9d9d28a5a1ef96f6ffcfaeed7d577e7e2a67089c42db7987d7fe6f07fbd602e bedee1814215f78c736aef3560d562479cea3bf23edb1fcc621601070d03b7b1 16609010444 ffa8168cc62038442aea20f0e83f583ec351a43a9cdea3be7e8e494463d0f257
7 44 e66b4cdc85e385950f6fa88ba9d2b93460a0cbfca2b7451801117097c7d0315c d1d2c7f2df9c03ca96842b13b753c9353d1d9dd0e8b2862d8e76d67bf38d425e 16608447652 b43f2c295a833aa684168327683e2902ede3e32ee8526eb36d38a0918510501f
~~~

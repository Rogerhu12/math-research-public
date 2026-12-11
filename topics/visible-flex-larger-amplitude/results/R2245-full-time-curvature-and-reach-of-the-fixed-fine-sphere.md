# R2245. Full-time curvature and reach of the fixed fine sphere

For every physical time and every material point of the exact R2142 movie with the R2151 realization, both absolute principal curvatures are strictly less than 3.0229 and
$$
 \operatorname{reach}(F_t)\ge .3308>.1D'_0 .
$$
The computation proves positivity of both curvature comparison forms at the coefficient 3.0228 on the full domain. R2155's immersion and positive weighted support apply to this same physical surface. Its focal identity then gives the displayed reach bound, since $.3308\cdot3.0229<1$ and $D'_0<3.30795$. Thus the entire fixed fine movie has embedded normal tubes of the required thickness, in addition to its previously certified material and Euclidean displacements. Proving arbitrarily small relative metric error through further fixed-input refinements is a separate requirement.

**Cover.** R2241 certifies 19,801 of the 20,736 complete native radial, half-angle and time roots. The second pass checks the 24 original reports, requires exactly 20,736 distinct root quadruples, and visits only the 935 that have a nonpassing child. Every one of the 935 further roots has zero open descendants. The positive-radius charts include the joins. The regular flat polar derivatives and their limiting frames cover the poles, and the material reflection gives the other fundamental sectors.

**Common correction vertices.** Retain R2241's positive joint Bernstein vertices for the old physical sphere. The fine sphere adds the exact increment of R2237. On any subbox, its fifteen tangent/Hessian components are a single convex combination of the neighboring cleared-increment grid vectors, up to R2237's componentwise interpolation, arithmetic, time-denominator and seam-repair allowances. Indeed trilinear interpolation uses the same eight nonnegative weights in all fifteen coordinates. Enlarge each component additionally by three R2237 sampling reserves plus $10^{-12}$ to allow independently rounded reevaluation of the selected grid vertices. For each subbox select all grid nodes bracketing the actual old time, native radius and old half-angle parameter. The latter equals $12\tan(q/2)$ minus the root sector index. The stored neighbor padding includes both adjacent grid vertices and outward coordinate reserves. The old rational de Casteljau subdivision splits the underlying material interval at its parameter midpoint in the chosen axis, so these restrictions apply to every descendant.

Use the same shortened central normal $n_0$, the same positive test on $n_0\cdot z$, and the same two symmetric forms $3.0228(n_0\cdot z)g\pm H$ as R2241. Expand each matrix about the sum of the midpoints of the two enclosing coordinate ranges. The quadratic Taylor remainder is bounded by interval products over the ranges of both the original and correcting coordinates. Retain all fifteen signed linear terms. The admissible linear matrix is in a Minkowski sum of the joint old and joint correction matrix hulls, enlarged by the explicit remaining interval error. The two convex weights may be treated as independent; this encloses their actual dependence.

First use the sum of the minimum eigenvalue bounds of the two sets of linear matrices. If this fails, for each directional angle $\phi$ use the symmetric matrix quadratic form
$$
 a+b\cos\phi+c\sin\phi,\qquad
 a=(M_{11}+M_{22})/2,\quad b=(M_{11}-M_{22})/2,\quad c=M_{12}.
$$
Here $\phi$ is twice the ordinary vector direction. At each of 48 equally spaced directions add the minimum over original vertices to the minimum over increment vertices in this *same* direction. Let $R_o,R_i$ be the separate largest $\sqrt{b^2+c^2}$ over the two sets. For any pair of matrices, at its minimizing angle the nearest tested direction overestimates the minimum by at most $(1-\cos(\pi/48))(R_o+R_i)<.002142(R_o+R_i)$. This follows directly from the sinusoidal form, even if the minimizing material vertices depend on direction. Subtract that reserve together with the scalar matrix remainder and the recorded floating arithmetic allowances. Only positive lower eigenvalues for both signs pass. The two positive semidefinite cones are convex, so the same comparison holds for every enclosed old and correcting jet. The positivity of $n_0\cdot z$ gives a valid tangent plane. Finally $(n_0\cdot z)g\preceq |z|g$ gives the two true curvature inequalities.

The original-vertex allowance is $5.2\cdot10^{-8}$ here, exceeding the $5\cdot10^{-8}$ cost in the original R2118 joint-vertex representation. The numeric kernel adds its explicit product, affine accumulation, eigenvalue and directional evaluation reserves. All 24 sections returned with no open leaves. The root and descendant tests are sufficient inequalities over closed sets, independent of sampled curvature peaks.

**Reproduction.** Restore [the two second-pass programs](../notes/r2245-193.json), the R2241 programs and reports, and R2237's Fourier/Jacobi routines and its two verified increment archives. The public workflow checks the original R2118 native program blob and fine state checksums; compile the C++ source using its recorded non-contracting flags. Run joint.py for sections 0 through 23. Run 48878907533 produced the following reports; every listed root was certified.

| Section | Remaining roots certified | Artifact | Detailed report SHA-256 |
|---:|---:|---:|---|
| 0 | 40 | 16570033358 | bf1721b082f58561b95aca39f0fa490a3e1e6297e5abdea9d8c27c9415cd0af5 |
| 1 | 42 | 16570337540 | 333a9fe4e6ba2a1d7993386f77371dfcccfd2e9549b5259f63a228333b080168 |
| 2 | 43 | 16571665867 | 1844e98d4312e9967b16189259f966cc1e4459bf5db0d77db48654706803b809 |
| 3 | 40 | 16570702111 | 4edde76cf1a9c4ecffa41a0c04fd7d5a44b570050b01b898eeb3b4566a5c4baf |
| 4 | 37 | 16571580925 | cd9a2297783338f12a22d39f17b255d400694e4773502e6886a961b4e3643a27 |
| 5 | 38 | 16571865845 | 7d7d77224e6694e8d452678e9568bd250bce46a971d587051269834744eacee0 |
| 6 | 40 | 16571740959 | e98f508736f04df6e333b8008deac425ffb1c7c90c215362ca183615766fef94 |
| 7 | 44 | 16571377962 | 6aa5de7a563eccffd80b42b54b11b6cf1906682fe54c240e2ba3986b2d6590c5 |
| 8 | 36 | 16571520808 | 76174921755f6a130adae9ed00ca84ea6c191ea506ab04a8f9610e5d798e1dd0 |
| 9 | 36 | 16570747060 | 884cde692103ea113fc9e8a49f728bc98a649eb7d37f9e0e749dbc17754cf1d9 |
| 10 | 35 | 16571181682 | f4a4b3c8a55d118e05e0faf5b1b91f8fde7a700630e2255d58e4ed66b762ed22 |
| 11 | 37 | 16571361464 | fe75d7997ab418e9ab27699067c77088b17b3feeac879f391ac5b1a925a3d02b |
| 12 | 34 | 16571143743 | 25331b70eff24e36b250da3000c3e0dca3bf9d0b59b1c305029001120c0c1e2e |
| 13 | 39 | 16570688556 | de02812ea33c5dd7e461030b0ffd807ba8c268b8649dd52fd5d105d5329c83b4 |
| 14 | 44 | 16571406473 | 8a488c82a5fc182191f5ff6a4d8fc32e152ad79fcafe48f2c80c5bfab1e9b073 |
| 15 | 49 | 16572045546 | b633ad236fd3b71689af023654e08747457f63832a97d2a39803d076938a5d47 |
| 16 | 35 | 16572200034 | 8110193bf276acdbf20c200f344bd11e3aec3cf34a69d9311c9889e2e9917e68 |
| 17 | 34 | 16571985467 | 3857dd12820cea02a2b2a62c3e8f2fcadfdb44201efc253e8ff04a1b78d2d802 |
| 18 | 35 | 16571431091 | fe25d5048a0da3db26209cd07a73e4a2773c8be9bb1bb1c81ec038a84737ef18 |
| 19 | 37 | 16571417978 | 63d31158342166dca6ba2a1edd7bd88706dca48d8856b7a1d7f3d11137fd1c49 |
| 20 | 40 | 16570462104 | 13fcc84a1c897780e7e8489e7c8078d42685b76150731554d2f1aba95b29998e |
| 21 | 40 | 16571383495 | f0704113886f897713ed6cd1a69e06dd463067c2cea5ed7b857b5972b483f8f8 |
| 22 | 40 | 16570123081 | 96e3450b4f5aface540664600b10846baa97b42d354243a9006de6b60007de02 |
| 23 | 40 | 16570864203 | 82edffa6f1ace5f1e7a5df6855bc70633f0312529d727130240b5ca96353a73e |

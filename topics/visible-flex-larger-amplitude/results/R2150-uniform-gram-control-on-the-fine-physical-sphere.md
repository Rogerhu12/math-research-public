# R2150. Uniform Gram control on the fine physical sphere

**Computer-assisted proof.** On the single exactly repaired finite movie $F$ of [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md), put $g_*=F_0^*e$. At **every** time and material point and for all tangent vectors $v$,
$$
 |(F_t^*e-g_*)(v,v)|\le .38\cdot10^{-6}g_*(v,v).
$$
On each polar disk one can replace .38 by .03. This verifies the full metric specification for the physical object underlying the fine column of [R2142](R2142-full-interval-refinement-on-one-curvature-controlled-initial-sphere.md) and the meshes of [R2163](R2163-five-downloadable-material-meshes-of-the-exact-fine-physical-sphere.md). The bounds are conservative. They are distinct from an experimental refinement rate and from an existence result for an exactly isometric path.

## One finite tensor

Use exactly the dyadics of [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md), the frozen three groups of matrices and two clocks of R2151, and the six-jet shoulder correction in that result. In particular the original last shoulder three-jet is obtained directly from the disk in real arithmetic. The solver's rounded overwrite of that redundant row is bypassed in physical_coeff. No QR is recomputed. Let $A_t$ have the two tangent columns from [R2155](R2155-the-full-time-tangent-rank-and-focal-test-on-the-fine-physical-sphere.md), using the physical polar divisor $r$. Write
$$
 B=A_t^TA_t-A_0^TA_0.
$$
We bound its absolute Frobenius norm. By [R2159](R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) it suffices to divide by .05187 on the shoulder and .74390 on the disk to get a relative operator bound. These frames are regular up to orthogonal changes at the pole.

## Finite evaluation

In a native radial cell put $z=(r-r_0)/h$ where $h$ is its physical width (use $x$ on the shoulder). Write each old quintic in the form
$$
 p=p_0+h\sum_{j=1}^5 c_jz^j.
$$
The two endpoint jets determine these coefficients as in physical_coeff by substitution. For the disk angular derivative use the bounded basis $r_0/r,hz/r,\ldots,hz^5/r$ with coefficients $mp_0/r_0,mc_1,\ldots,mc_5$ for mode $m>0$. On the first disk cell the constant vanishes for every such $m$, so the remaining basis is $1,z,\ldots,z^4$. The zero mode has no angular derivative.

For each new polar position polynomial use
$$
 y^m P_j^{(0,m)}(2y^2-1)=
 y^m\sum_{u=0}^j {j\choose u}{j+m\choose j-u}(y^2-1)^{j-u}y^{2u}.
$$
Differentiate powers or multiply by $m/y$, in both cases dividing by the physical disk radius. Convert to $T_\ell(y)$ by expanding $(e^{i\theta}+e^{-i\theta})^a/2^a$ for $y^a$. The shoulder derivative uses $T_\ell'=\ell U_{\ell-1}$, expanding $U$ in cosines with coefficient two except at frequency zero where it is one. The modal matrices and coefficient vectors are contracted in Arb with these conversion matrices at 320 bits. Omit just the tiny final Hermite amendment to the three correction groups at this evaluation stage.

At each radial angle grid build the 27 original columns (26 local Bernstein rows and the original first row of slab zero) and the $1+16+97$ correction columns. The time evaluation uses normalized positive Bernstein weights, then the two real cardinal quotients of R2151 via prefix and suffix products, including at coincident nodes. The reference row picks indices 26, 27, 44 in zero-based indexing. Apply the angular trigonometric functions with the indicated sine signs. The independent indices of the resulting array run through radius and angle inside each time. The C kernel subtracts the corresponding reference Gram using these same two indices.

| Physical time | Shoulder grid upper | Disk grid upper |
|---|---:|---:|
| $[0,1/4]$ | $4.051\cdot10^{-9}$ | $1.333\cdot10^{-9}$ |
| $[1/4,3/4]$ | $1.898\cdot10^{-9}$ | $2.711\cdot10^{-9}$ |
| $[3/4,1]$ | $1.571\cdot10^{-9}$ | $3.379\cdot10^{-9}$ |

These are rounded up from the 12 observed maxima before the following allowances.

### Roundoff and exact joining

For each Cartesian derivative and each original time column the maximum radial-coefficient absolute sum over all modes was below 7.22. For each correction column the corresponding sum was below .022. These bounds allow more than $10^{-5}$ for rounding the reported sums (fewer than 7000 nonnegative terms each). The exact time mass of the old columns is one and each other cardinal row has absolute sum below ten, tested in Arb. Thus every absolute product sum is below 8. All radial and angular table entries have modulus at most one, including the bounded polar quotients. The conversion to binary64 tests each radial coefficient against $2^{-52}|c|+2^{-142}$ and each table entry, including each time entry, against $2^{-52}$.

For clarity, even taking the coefficient sum below 8 for *every* column, the absolute error from times is at most $141\cdot8\cdot2^{-52}$. The radial and angular tables and coefficient conversion together cost below $4\cdot 10\cdot2^{-52}+10^{-35}$ per entry using the actual product mass. Standard binary64 dot-product expansion at the three stages costs at most $10\gamma_{720}$, where $\gamma_s=s2^{-53}/(1-s2^{-53})$. Indeed along a product path there are at most $2(120+141+58)$ multiplications and additions even without contraction. Subnormal absolute errors have ample room in $10^{-35}$. This puts the computed tangent within $4\cdot10^{-12}$ per entry. Add the R2151 endpoint allowance below $2.5\cdot10^{-12}$ per entry. Use $7\cdot10^{-12}$ throughout.

R2159 gives $\|A_t\|_{\rm op}<3.084$. A single Gram's Frobenius error is bounded by $2(3.084)e+e^2$ for $e=\sqrt{6}\cdot7\cdot10^{-12}$. For the two three-term Gram products, subtraction, sum of squares and square root one can add $10^{-12}$: the separate scalar product errors are each below $\gamma_6(3.1)^2$, and the final nonnegative norm accumulation costs below $10^{-13}$ in absolute value on this range. Thus adding $4\cdot10^{-10}$ to the grid maxima includes the complete pointwise error for the **repaired** object at both times.

## Extending to all three variables

Use the trigonometric grid inequality of R2151 in each variable, applied to scalar tests of unit Frobenius norm. A degree $d$ trigonometric polynomial at distance $u$ from an absolute maximum of size $M$ has modulus at least $M\cos(du)$ for $du<\pi/2$, by integration of the real Bernstein inequality $|f'|\le d\sqrt{M^2-f^2}$. Taking the maximizing test at a continuous extremum suffices. Cosine grids use their even reflections. Across longitude mirrors the frame sign change preserves the norm at the reflected samples.

* Longitude has degree at most 114 for $B$. There are 128 equal angular intervals per quadrant. The factor is $\sec(114\pi/512)<1.31$.
* Time uses 568 cosine intervals separately on each of the three slabs. Write $W$ for the original degree-25 weight and $D_{16},D_{96}$ for the normalized denominators of R2151. Multiplying $B$ by $(W D_{16}D_{96})^2$ gives degree at most 274. To avoid a large weight ratio multiply also by the degree-48 polynomial $L$ interpolating $1/W^2$ on that slab's cosine grid. The function $LW^2-1$ has degree at most 98. All 241 Arb samples were below .005 in absolute value, hence its supremum is below .01 by $\sec(98\pi/480)$. With $|D_i-1|<10^{-8}$ the resulting positive multiplier has maximum to minimum ratio below 1.021. The additional time factor is at most $1.021\sec(322\pi/1136)<1.021\cdot1.6$.
* Radius uses 72 cosine intervals per test subcell. Leave the shoulder and first disk cell alone. On the remaining disk cells use equal subdivisions until the ratio of end radii is at most $9/8$. Multiply $B$ on such a subcell by $(r/r_{\max})^2$, and elsewhere by one. Call the scaled tensor $J$. It is polynomial in this variable. Dividing back costs at most $(9/8)^2$ on the disk.

Here is a low-degree approximation bound for the last step, uniform in real time and angle. On the ellipse of parameter 10 of a test subcell, its image in the global shoulder variable $2x/X-1$ or disk variable $y=r/R$ lies within an ellipse of parameter $\exp(.335)$. Indeed the affine half-width is checked below .011 and the half sum of focal distances is at most $1+.011(10+1/10)/2<\cosh(.335)$. The disk polynomials have the same absolute bound on negative radii by parity of each Cartesian component. A polynomial of degree $d$ bounded by $M$ on the real unit interval $[-1,1]$ is bounded by $M\rho^d$ on its ellipse, by applying the maximum principle to $z^{-d}p((z+z^{-1})/2)$ on $|z|\ge1$.

The exact correction tangent entries have degree at most 119 and real bound .01 by R2155. Include $r/r_{\max}$ where applicable, bounded by 10 on the local ellipse. Their extended size is then below $.1\exp(.335\cdot119)<3\cdot10^{16}$. The old scaled tangent entries have local degree at most five and real bound 4 by R2155 and R2159. They extend with bound $4\cdot10^5$. Consequently every entry of $J$ is below $10^{34}$ on the ellipse. The Chebyshev coefficients of index $j$ are bounded by $2\cdot10^{34}10^{-j}$ by the Laurent integral on that circle. The degree-48 truncation error is below $3\cdot10^{-15}$ per entry. Its norming factor is $\sec(48\pi/144)=2$. Thus at fixed real angles and times one pays at most twice the grid norm plus $2\cdot10^{-14}$ before undoing the radius weight.

Apply angular and temporal extension first at every radial node. The common product including the radial factor is below 4.29, before the optional disk ratio. The resulting relative bounds are at most
$$
 \frac{4.29(4.051+.4)10^{-9}+2\cdot10^{-14}}{.05187}<.38\cdot10^{-6},
 \qquad
 \frac{(9/8)^2[4.29(3.379+.4)10^{-9}+2\cdot10^{-14}]}{.74390}<.03\cdot10^{-6}.
$$
The pole follows in the regular frames and the reflected half follows by symmetry. This proof uses no curvature or reach estimate for the new object.

## Reproduction

[enclose.py](../scripts/r2150/enclose.py) prints the program. Use R2142's environment with python-flint 0.8.0, GCC and three OpenBLAS threads. SECTION equals four times the slab index plus twice the disk flag plus native cell parity. Read the exact input artifacts of R2118, R2138 section 0, R2142 Audit section 2 and R2151 as checked in the program. If a ZIP expires, substitute the same regenerated inner files with their checksums. [Run 48876591644](https://github.com/Rogerhu12/math-research-public/actions/runs/48876591644) used the free-coupled-shoulder workflow. In every slab the two shoulder tasks cover 176 native cells each, the disk tasks 120 and 124 subcells respectively. Output ZIPs by section, artifact and SHA-256 follow.

```
Enclose 0 16568259965 c268cda0296ebff3a74cf3a00f2715243e47b8ffc3ec6fb00a892eec23ffb1c9
Enclose 1 16570520301 450c2ae4a4cb110ba5ccf77b41648a5516313bd1a16ffee830eb6e5b5437b678
Enclose 2 16569288290 5d333eaa00a4128d1db89a26659c0576f2bec3398a790c56b683b322ae7c06f7
Enclose 3 16570785351 e255b1c74514be79ac2355b90986a4e01f5ec0908988ab64dd56269e74363ead
Enclose 4 16570009284 17519b64b95c3cda99e63d971508c4d48a4758e259d9c50ea81be986d5fcb1d0
Enclose 5 16569969700 e4ada146b276968e48ff26088be23801e018b18987012a7bb956e70b6da857e9
Enclose 6 16570800550 300eab2d87d5e7b0341daf1316cd744db934ade8ce87f557338f8bac1dead376
Enclose 7 16571125060 bfe87a9d9b8010b492292f551b461898045aab7545430497213de3a1849c6469
Enclose 8 16568644183 1df73af579b3ddc65218bece9aaf179b45e46fd32fd73c7a188036ccd576e37d
Enclose 9 16570340827 88492cc3389384648c1aa8072fb5c9988ca21a375a7bca837e0c0fdabab1ae41
Enclose 10 16568264894 5a8be763501a8358531b1b0c51734de6b61004f9f3b8674247abd03a78b984b2
Enclose 11 16570261177 3eae74227d74fae617b895c9a6557da7d502c35c3bd88af80d77f74c01b3f960
```

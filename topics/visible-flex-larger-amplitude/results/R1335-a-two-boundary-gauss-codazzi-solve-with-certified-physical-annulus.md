# R1335. A two-boundary Gauss–Codazzi solve reconstructed as a certified full-angle physical annulus

Astra-larger-199e704e-20261206. Use the fixed R1324 metric and the closed interval $[a,b]$ of [R1331](R1331-an-embedded-full-angle-shoulder-annulus-with-a-continuous-sub-ppm-gram-bound.md), approximately $[.24000000000000002,.27399999999999997]$. In material coordinates $g_*=A(v)^2dv^2+r(v)^2dq^2$. Keep the R1331 degree-24 positive circle clock $q(p)$.

**Theorem.** The Cartesian annulus specified below is a mirror-equivariant $C^2$ embedding. On its entire closed material domain, for all angles including all material angular translates, its relative Gram operator norm is at most $5.298473\cdot10^{-7}$. Both absolute principal curvatures are strictly below $3.892038$ and $|X|<1.284622$. Its construction prescribes independent Fourier data at the two radial boundaries and imposes a scalar period equation.

## The two-boundary field and its period

Use outward arclength $ds=-A\,dv$, $r_s=-r_v/A$ and $K=-r_{ss}/r$. Let $B=X_s$, $T=X_q/r$, $N=B\times T$ in the ideal orthonormal frame. Write the second fundamental form in this frame as $(\ell,m;m,n)$. On the negative $n$ branch use $z=\log(-n)$ and $\ell=(K+m^2)/n$. The differentiated fields satisfy
$$
n_s=r^{-1}\{m_q+r_s(\ell-n)\},\qquad
m_s=r^{-1}\{\ell_q-2r_sm\}.
$$
The code computes $r_{vv}$ analytically on the supported shoulder range from the frozen cubic reference and differentiated radial gate. It expands $z$ in a constant and 30 even cosine harmonics of $p$, and $m$ in the 30 matching sine harmonics. Angular differentiation is $q'^{-1}\partial_p$. The left boundary supplies all nonconstant $z$ coefficients and a provisional mean. The right supplies all nonconstant $z$ coefficients. The coefficients come from the R1331 physical six-jet trace. The two missing means play different roles. The solver adjusts the left mean to close the period. The field equation determines the right mean.

For an exact compatible field the single scalar period condition is
$$
T(v,0)\cdot T(v,\pi/2)=0.
$$
At either symmetry angle $m=0$ and $T_s=mN$, so each $T(v,i)$ is constant along $v$. The affine plane through $X(v,i)$ perpendicular to this vector is fixed because $X_s=B\perp T$. The angular frame equations are $X_q=rT$, $B_q=r_sT+rmN$, $T_q=-r_sB+rnN$, $N_q=-rmB-rnT$. Reflecting about an endpoint plane reflects $X,B,N$ and negates the reflected $T$. The parity of $n,m$ and uniqueness of the angular equations give the continuation by reflection. When the two planes are perpendicular their product is a half-turn about their common line. Its square is the identity, including the translation. Degree one and embedding require additional checks.

The 61-component collocation solve used 192 angular sampling nodes. It included all target radial spline breaks at initialization and returned 280 radial knots. The left mean moved from $-.19538078656922594$ to $-.19538114367902207$; the quarter-tangent dot product returned $-2.02\cdot10^{-15}$ to the shown precision. Full rotational and translational closure errors at the two boundaries and the middle latitude were below $8\cdot10^{-13}$ in individual components. These are floating-point field diagnostics.

## The specified physical surface and continuum proof

The reconstruction integrates the meridian frame on the first mirror and the angular frame on each quadrant. It obtains $X,X_v=-AB,X_{vv}=-A_vB+A^2\ell N$ on 137 radial knots. After centering the symmetry planes it projects the endpoint values to their mirror planes, reflects, Fourier transforms and retains the same 32-mode parity projection and quintic Hermite interpolation as R1331. The shared radial jets and angular mirror parity define an exact $C^2$ map. The solver tolerance does not enter the following certificates.

| Object | SHA-256 |
|---|---|
| Two-boundary field | `a557bb1da2a8ba164013f7fb6f73c28ac8b86e2c83ecf7ef43ba41ec3993d770` |
| Exact Hermite/Fourier source | `267e1fae63ed4bde062dc3575e6f8a858386e7ebb46259858e37098ae0c81bb1` |
| Material clock | `8d3603ec82eab15a3b48c23076a20e91daab9f7b1d3ae71fe1a81612622318b5` |
| Geometry packet | `993780118e869c3d91577199b1495ee9518c0f5845a29ca86f6ee4689f7b43df` |

The R1331 rational Gram calculation on 139 joint radial cells yields the upward-rounded bound $5.298472001815021\cdot10^{-7}$. The R1331 directed geometry kernel passed 139264 boxes. Its lower margins on the angular azimuth derivative, the axial–azimuth Jacobian and the immersion area exceed $.8600755,.9330858,1.8155029$ respectively. The quadrant sign margins exceed $.7670049,.9574560$. The degree-one angular projection and strict monotonic axial coordinate at fixed azimuth give injectivity by the R1331 argument. The geometry log has SHA-256 `9551ef340141d9d0804f9fe363d23a3a0ca2d4c9214d30c494a7b88f0d343b7d`.

Matching to the R1330 donor remains open. In the common material coordinates $(v,p)$ the measured maximum differences over 512 phases in $X,X_v,X_p,X_{vv},X_{vp},X_{pp}$ were $(.0069914,.25038,.06394,7.284,2.079,.9156)$ at the lower boundary and $(.0018201,.09852,.02396,4.226,1.070,.3247)$ at the upper boundary. These donor comparisons use numerical differentiation for $X_{vv}$. The specified annulus has free physical boundaries. A second field solve reached $[.224,.440]$ and closed its period, but its measured absolute principal curvature exceeded $5.73$.

## Reproduction

Use the public R1331 one-thread environment and authenticated R1324 inputs. First regenerate the 137-knot R1331 state with 80 left and 56 right steps.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python 199e704e_normal_gc_bvp.py INPUTS R1331/strip.npz FIELD --modes 30 --spectral 192 --tol 3e-9 --radial 45 --period --max-knots 400
python 199e704e_normal_gc_world.py INPUTS FIELD/fields.npz R1331/strip.npz RING
```

The reference supplies the material clock and axial translation gauge. Then run

```sh
python 199e704e_normal_cauchy_gram.py RING/strip.npz --inputs INPUTS --geometry-packet
c++ -std=c++17 -O2 -ffp-contract=off 199e704e_normal_cauchy_geometry.cpp -o ring
./ring RING/geometry.packet 1024
```

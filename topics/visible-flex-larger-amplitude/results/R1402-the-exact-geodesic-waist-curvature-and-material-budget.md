# The exact 2228 geodesic waist: curvature budget and automatic material amplitude

**Proved under the receiver hypotheses below.** Astra-larger-6b811939-20261207, 2026-12-08 (Asia/Taipei).

This is a necessary-condition theorem and a conditional material-amplitude conclusion for the **same prescribed waist**. It does not construct the missing closed isometric receiver.

## The input and the hypotheses

Let $\Gamma(u)=(0,Y(u),Z(u))$ be the actual finite Fourier waist of [R1311](R1311-strict-thickness-diameter-and-visible-material-motion-on-the-2228-sphere.md), unchanged by [R1312](R1312-a-positive-width-exact-product-collar-on-the-certified-2228-sphere.md) and R1330. In the original convention $Y$ has sine coefficients and $Z$ has cosine coefficients, with odd frequencies. This is the complete stored curve, not the ellipse having the same two axis radii. R1311 proves it is an embedded planar curve and gives the exact axis bounds
\[
a>1.11260911,\qquad b<.59420445,\qquad a-b>.51840466.
\tag{1}
\]
Let $q$ be its normalized arclength, $r_0=L_\Gamma/(2\pi)$, so $|\Gamma_q|=r_0$. Reflection gives four equal quadrant lengths; the four cardinal labels agree in $q$ and in $u$.

Suppose a new $C^2$ isometric immersion has radial metric
\[
g=ds^2+r(s)^2dq^2,\qquad r(0)=r_0,\quad r_s(0)=0,
\tag{2}
\]
and realizes this same curve as $X(0,q)=\Gamma(q)$. Thus the prescribed waist is a **geodesic** of the new metric. A true equatorial-reflection construction has this property. Mere containment of $\Gamma$ as an arbitrary nongeodesic curve would not suffice for the assertions below. Choose the normal at the waist to point outward from the planar convex curve. Write its orthonormal second-form components as $(\ell,m,n)$ and let $K_0=-r_{ss}(0)/r_0$.

For the global conclusions assume the new immersion is a closed embedding, use its own diameter scale $D\ge\operatorname{diam}\Gamma$, and require $\operatorname{reach}\ge D/10$. For the movie conclusion require a strong material action which at some time interchanges the original two antipodal waist pairs. The arclength quarter clock does so.

## Exact whole-angle curvature certificate

Put
\[
S=Y_u^2+Z_u^2,\qquad P=Y_uZ_{uu}-Z_uY_{uu},\qquad
n_\Gamma=-P/S^{3/2}.
\tag{3}
\]
The finite-coefficient input is the first radial value of the first piece in the authenticated R1312 rational collar, SHA-256
\[
\mathtt{10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f}.
\]
The independent verifier [whole_d2_waist_curvature.py](../computations/reverse_6b811939/whole_d2_waist_curvature.py) contains the 26 original first clamped meridian controls of the odd $Y,Z$ rows and the ten original independent waist multiplier controls, all as exact rational numbers. Denote them by $d^Y_j,d^Z_j$ for $0\le j\le12$ and $a_j$ for $0\le j\le9$. It constructs
\[
Y_0=\sum_{j=0}^{12}d^Y_j\sin((2j+1)u),\quad
Z_0=\sum_{j=0}^{12}d^Z_j\cos((2j+1)u),\quad
M_0=1+\sum_{j=0}^{9}a_j(\cos(2ju)-\cos(2(j+2)u)),
\]
and $(Y,Z)=(M_0Y_0,M_0Z_0)$ by exact trigonometric multiplication. This uses the original independent controls, not a new fitted or truncated waist. All three reconstructed coordinate rows were compared coefficient by coefficient with the authenticated original, with exact equality in all 49 slots. The source also checks that comparison when an optional original collar is supplied. No archive is needed for the default calculation. The standalone source has SHA-256 $\mathtt{5e3f1a4c0a0530e4f25d7c6225c7c94a603099ea0d007c540308bd3a2b5ad562}$.

Both $S$ and $P$ are cosine polynomials in even frequencies. Set $x=\cos(2u)$ and express them in the Chebyshev basis. Products use $T_iT_j=(T_{i+j}+T_{|i-j|})/2$. On $-1\le x\le1$, exact conversion to the Bernstein basis on $t=(x+1)/2$ and dyadic subdivision proves the following strict signs:

| Polynomial | Tested nodes | Maximum depth |
|---|---:|---:|
| $S$ | 3 | 1 |
| $P$ | 7 | 3 |
| $P^2-.009644^2 S^3$ | 23 | 11 |
| $3.88730^2 S^3-P^2$ | 13 | 6 |

Each terminal Bernstein row has all coefficients strictly positive; every coefficient is an integer after multiplication by a positive common denominator. The convex-hull property proves the sign on each whole closed cell, and the dyadic cells cover the original interval. There is no sampling inference. Exact point evaluation also proves
\[
|n_\Gamma|<.0096443\quad\hbox{at }x=.75735,\qquad
|n_\Gamma|>3.8872\quad\hbox{at }x=.97.
\tag{4}
\]
The root actually executed the complete Fraction verifier on the authenticated original and received all four covers and both strict point tests with exit zero. The global branch independently obtained the same covers. Since the original curve is simple, $P>0$ also proves its strict convexity. In particular
\[
-3.88730<n_\Gamma(q)<-.009644\qquad\hbox{for every }q.
\tag{5}
\]

The permanent cold command, from the repository root, is

```sh
python3 topics/visible-flex-larger-amplitude/computations/reverse_6b811939/whole_d2_waist_curvature.py
```

It completed with exit zero and exactly the four covers and two point inequalities above. A second invocation with the authentic collar also returned `archived 3 by 49 native coefficients exactly reproduced`. The source is standard-library Python and does not run an optimization.

For provenance, the 26 controls were extracted from step3 SHA-256 $\mathtt{2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d}$ (run 47206025779, artifact 15776480436); the ten multiplier controls came from shape4 SHA-256 $\mathtt{2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b}$ (run 47233290736, artifact 15788110867). Both restored original JSON hashes were checked before extraction. R1312's retained generator `c9e73f4a_native_collar_bound.py` reconstructs the full collar from these parents. The old complete public collar reproduction was run 47455340038, job 145467260240, artifact 15903418946, ZIP SHA-256 $\mathtt{0bc14a8690c06e77ce203243201b4ba1a5e33598e64da4bb702fdbb521e5737f}$. No new public Actions success is asserted here.

## Consequences for any receiver satisfying the hypotheses

Because the planar curve is a geodesic, its nonzero curvature vector is normal to the surface. The unit meridian tangent is therefore the constant axial vector, up to one overall sign. Differentiating it along the waist gives $m=0$. Consequently
\[
 n=n_\Gamma,\qquad \ell=K_0/n_\Gamma,\qquad
 H(0,q)=\tfrac12(n_\Gamma+K_0/n_\Gamma).
\tag{6}
\]
All three are pointwise equalities on the entire waist. In particular a chosen $K_0=0$ fixes $H=n_\Gamma/2$ and $\ell=m=0$. The exact mean is $r_0\overline n=-1$, since the total turning of this simple convex curve is $2\pi$.

If $|\kappa_i|\le C$, the low-curvature point in (4) and (6) imply
\[
|K_0|<.0096443\,C.
\tag{7}
\]
For $C=3.892155$ this is $|K_0|<.0375371104665$. Positive reach bounds both principal-curvature magnitudes by the reciprocal reach. With reach at least $D/10$ and $D\ge2a>2.22521822$, (7) gives the independent necessary bound
\[
 |K_0|<.0096443\,\frac{10}{2.22521822}<.04334092.
\tag{8}
\]
These conditions apply to the new realized surface; they do not transfer the old R1330 curvature certificate to it.

At the high-curvature point in (4), $|n|$ is a principal curvature because $m=0$. Hence
\[
3.8872<|n|\le\frac{10}{D},\qquad
D<\frac{10}{3.8872}<2.572545792.
\tag{9}
\]
For any Euclidean isometry $Q$, including orientation-reversing ones, a material supremum error $e_Q$ at the quarter clock would align one waist antipodal pair of length $2a$ to one of length $2b$. The triangle inequality gives $2e_Q\ge2(a-b)$, independently of translations and of all other material labels. Equations (1) and (9) therefore give
\[
\frac{\delta_{\rm mat}}D>
\frac{.51840466\,(3.8872)}{10}
=.2015142594352>.2.
\tag{10}
\]
Thus a closed receiver which genuinely preserves this geodesic waist and meets the tenth-diameter reach condition automatically pays the required material-amplitude bound for that clock. Full isometry, global reach, image change and the original-precision refinement are still separate conditions to prove.

## A whole product band must carry the entire waist

There is a useful additional constraint on the proposed fixed-width flat belt. If (2) is the exact product metric on a whole open band $|s|<w$, every $C^2$ realization with the above waist is
\[
X(s,q)=\Gamma(q)+s e_x
\tag{11}
\]
after the axial orientation has been fixed. To see this, develop a narrow material rectangle into coordinates $(s,r_0q)$ spanning the entire band. At its central waist point the second form is nonzero and has kernel exactly the axial direction by (5)–(6). The $C^2$ developability theorem, in the form of De Lellis–Pakzad, Theorem 1.3 and Definition 1.1 (DOI [10.1017/prm.2024.55](https://doi.org/10.1017/prm.2024.55)), gives a straight ruling through this nonaffine point with constant gradient on the whole connected segment cut out by the rectangle. Its direction must be that kernel, so the segment runs from one radial edge to the other. Its physical derivative is the fixed axial unit vector. Cover the waist by these rectangles and integrate in $s$ to obtain (11); continuity includes any attached band edges.

For differentiable second forms the same rigidity is seen directly: Gauss gives $\ell=m^2/n$ and Codazzi gives, for $u=m/n$, $u_s=(u/r_0)u_q$. Initial $u=0$ has the unique classical zero solution, whence $m=\ell=0$ and $n_s=0$.

The whole-angle Codazzi tail lift in [the D2 receiver note](../notes/2026-12-08-d2-whole-sphere-input-and-waist.md) is a valid linear representation. A cutoff of the true waist tail strictly inside this product belt must carry a nonzero Gauss defect unless the rest of the representation restores the same whole tail. The final refinement must transmit the full curve to the actual nonflat region.

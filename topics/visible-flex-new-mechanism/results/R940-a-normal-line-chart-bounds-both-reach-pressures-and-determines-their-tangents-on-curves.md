# A normal line chart bounds both reach pressures and determines their tangents on curves

**Proved.** Use the hypotheses, measures and labels of the [two-center identity (2)](./R940-a-convex-potential-and-a-product-bound-for-the-two-reach-pressures-near-a-force-set.md#contact-geometry-and-test-identity). In particular the limiting $C^{1,1}$ sheet $S$ of reach $R$ has no diameter contacts and no nontrivial arcs on empty tangent balls of radius $R$. Write $B=x-Rn$, $C=x+Rn$, $Y_+=B$, $Y_-=C$, $\Lambda_\pm$ for the two directional pressures, $\mu_\pm$ for their position projections, $\mu=\mu_++\mu_-$ and $\pi$ for the signed normal force.

1. There is a finite $D$ such that, for every $y\in S$ and $r>0$,
$$
  \mu(B_r(y))\le Dr,\qquad
  \mu_\sigma\{x:|Y_\sigma(x)-Y_\sigma(y)|<r\}\le Dr.                    \tag{1}
$$
   The second assertion keeps the given sign. The center maps need no Lipschitz inverses.
2. On any Borel set of $\sigma$-finite length, the restriction of $\mu$ is a rectifiable measure. Typical real linear projections in the four-dimensional coordinates below give absolutely continuous measures even before this restriction.
3. On any countably rectifiable curve set, at $\mu$-almost every point, take a local unit speed parametrization with its derivative along the set, and put $m_\pm=d\mu_\pm/d\mu$. Then
$$
  |B'|^2=4m_+,\qquad |C'|^2=4m_-,\qquad B'\cdot C'=0,\qquad R|n'|=1.   \tag{2}
$$
   Where $m_\sigma>0$, the corresponding conditional pressure directions are parallel to $Y_\sigma'$.

We make no assumption that the entire pressure has $\sigma$-finite length support.

## Elimination of the first derivatives

Place an arbitrary base point at the origin with its normal equal to $e_3$. On a small patch $U$ use the point $q$ where the normal line crosses the horizontal plane and the slope $z$ of the line,
$$
          z=n_h/n_3,\qquad q=x_h-x_3 z,\qquad P=(q,z).
$$
Here $h$ denotes the first two components. The map $x\mapsto q$ is bi-Lipschitz on $U$ with open image. Indeed, over a horizontal disk of radius $s$ the graph height is $O(s^2)$ and its gradient and $z$ are $O(s)$. Since $z$ has bounded Lipschitz constant, the perturbation $x_3 z$ has Lipschitz constant $O(s^2)$. Taking this less than $1/2$ proves the claim by the contraction principle locally and the lower distance bound on the whole disk. By compactness and the $C^{1,1}$ graph bounds these radii and constants can be taken uniform in the base point, with $n_3\ge1/2$ and a fixed smaller disk contained in the $q$-image. In particular $P$ itself is bi-Lipschitz on the patch.

For each unit tangent $v$ set
$$
           w=\frac{v_h-v_3 z}{2R n_3},\qquad
           D_\sigma=( (Y_{-\sigma})_3 w,-w).
$$
For every smooth $f$ compactly supported in $q(U)\times\mathbb R^2$,
$$
     \int_U n_3 f(P)\,d\pi
       =4\sum_{\sigma=\pm1}\sigma
          \int_{U} n_3 D^2 f(P)[D_\sigma,D_\sigma]\,d\Lambda_\sigma.     \tag{3}
$$
Restriction on the right is by position. A cutoff in $z$ may always be made outside the bounded slope range.

To verify (3), use $x=(C+B)/2$, $n=(C-B)/(2R)$ as ambient functions, and test with $\Psi=n_3 f(P)$ on the chosen patch. Multiply by a smooth ambient cutoff in $x$ supported over $U$ and equal to one on a neighborhood of the compact preimage in $U$ of the projected $q$-support. Here supported over $U$ means that the intersection of the support with $S$ lies in $U$. Such a cutoff exists by compact separation in the embedded sheet. Use an additional cutoff away from $n_3=0$ if necessary. At all tested points where the first cutoff varies, the other factor and its first two derivatives vanish. Thus coincident projections from distant parts of the sheet never enter the identity.

Hold $Y_{-\sigma}$ fixed, vary $Y_\sigma$, and write $a=n_3$. The five scalar functions
$$
             a,\qquad a q=(C_3 B_h-B_3 C_h)/(2R),\qquad
                       a z=(C_h-B_h)/(2R)
$$
are linear in $Y_\sigma-Y_{-\sigma}$. Thus the test is homogeneous of degree one in that difference. Its derivative in the radial direction $-\sigma 2R n$ equals its value. This cancels the drift and value terms in
$$
      4\sigma\partial^2_{Y_\sigma,vv}\Psi
         +(2/R)n\cdot\nabla_{Y_\sigma}\Psi +\sigma\Psi/R^2,
$$
the integrand of the two-center formula with $\pi$ on the left. The derivative of $P$ is $\sigma D_\sigma$. In the second derivative of $a f(P)$ the terms with $Df$ cancel since $(aP)''=a''=0$ along a straight variation. The remaining term gives (3).

Hence in these coordinates the **double divergence** of the symmetric matrix measure
$$
       T=4\sum_\sigma \sigma P_\#\big(n_3 D_\sigma\otimes D_\sigma
                                  \,\Lambda_\sigma|_U\big)
$$
is the measure $P_\#(n_3\pi|_U)$. The pushforward integrates out the directions. There are no derivatives of force or pressure on the right of this distributional equation. As a useful pointwise check, the potential $f=-q\cdot z$ satisfies
$$
        |D_\sigma|^2-\sigma D^2 f[D_\sigma,D_\sigma]
            =((Y_{-\sigma})_3-\sigma)^2 |w|^2
$$
when the length unit is chosen to give $R=1$. The deficit is $O(s^4)$ on the disk of radius $s$. This is a local identity, with cutoff terms required if the quadratic is used in (3).

## Scalar projections and the two ball bounds

Let $\ell$ be any linear functional on $\mathbb R^4$ and $\chi$ a smooth compactly supported test in the coordinate domain. Testing (3) with $\chi\,g(\ell)$ for $g$ a scalar test function gives
$$
    \int g''\,dM +\int g'\,dN +\int g\,dV=0,\qquad
                 M=\ell_\#(\chi\, T[\ell,\ell]).
$$
The other measures are finite and compactly supported. In detail, $N$ is the pushforward of $2T[\ell,D\chi]$ and $V$ that of $T:D^2\chi-\chi\,\mathrm{div}\,\mathrm{div}\,T$. Thus $M'-N$ has derivative $-V$ and is a bounded density, given by the cumulative integral of $-V$ from the left. Consequently $M'$ is a finite measure and $M$ is a bounded density of bounded variation. Indeed one may integrate $M'$ from the left once more, with constants fixed by compact support. The bound is uniform for bounded $\ell$, fixed bounds on two derivatives of the cutoff, and uniformly bounded supports and input masses.

Fix a nonnegative cutoff equal to one on a smaller patch at the base point, with uniform bounds as above. For $e$ varying on the unit circle take $\ell=e\cdot(q-R z)$. Put $\eta=q-Rz=B_h-(B_3+R)z$. The density bound implies
$$
 \left|\sum_\sigma \sigma\!\int_{|e\cdot\eta|<t}
       4\chi n_3 ((Y_{-\sigma})_3+R)^2(e\cdot w)^2\,d\Lambda_\sigma
        \right|\le D_1t.                                               \tag{4}
$$
Here and below the integration is local to $U$. On this chart
$$
                         |B_3+R|\le D_2|\eta|.                         \tag{5}
$$
In fact $d=B(x)-B(0)$ satisfies
$$
          e_3\cdot d\le |d|^2/(4R),\qquad n(x)\cdot d\ge-|d|^2/(4R)
$$
by the two ordered center distances at least $2R$. Hence $|d_3|\le(|n(x)-e_3|+|d|/(4R))|d|$. Shrinking the chart uniformly ensures $|d_3|\le |d|/4$ and $|z|\le1$, giving (5).

Average (4) over $e$. For any fixed nonzero $\eta$ the fraction of the circle with $|e\cdot\eta|<t$ is at most a constant times $\min(1,t/|\eta|)$. The whole adverse negative contribution is bounded by
$$
       D_3\int |\eta|^2\min(1,t/|\eta|)\,d\mu_- \le D_4 t
$$
using (5), with zero integrand at $\eta=0$. On the inner patch with $|\eta|<t$ every $e$ is included. There $C_3+R$ has a positive lower bound and the average of $(e\cdot w)^2$ is $|w|^2/2$, uniformly positive because $v$ is a unit tangent and $n_3\ge1/2$. Thus the positive pressure on this part is at most $D_5 t$. Both $|B(x)-B(0)|<r$ and $|x|<r$ imply $|\eta|<D_6 r$ locally. Injectivity of $B$ and compactness give uniform continuity of its inverse on its image, so for sufficiently small $r$ the first condition itself places $x$ in the inner patch. Reversing the normal, exchanging the signs and choosing the coordinates anew proves the estimate for the negative pressure. Increasing the constants for the remaining radii gives (1).

## What part is rectifiable

Let $\theta=P_\#(\mu|_U)$ and write $T=G\theta$. The matrix $G$ is nonzero $\theta$-almost everywhere. The two positive semidefinite contributions before taking the difference have ranges in
$$
  V_+=\{(C_3 b,-b):b\in\mathbb R^2\},\qquad
  V_-=\{(B_3 b,-b):b\in\mathbb R^2\}
$$
at the point. These have zero intersection since $C_3-B_3=2Rn_3>0$. At least one contribution has positive trace at almost every point by the lower bound on $|w|$.

For each fixed $\ell$ and each Lebesgue null Borel subset $N$ of the line, the bounded density of $M$ for **every** cutoff gives
$$
       \mathbf 1_{\ell^{-1}(N)}\,G[\ell,\ell]=0\quad\theta\text{-a.e.}
$$
by testing against all such cutoffs. For almost every unit $\ell$ one has $G[\ell,\ell]\ne0$ at $\theta$-almost every point by Fubini and the null zero set of a nonzero quadratic form on the unit sphere. For each such $\ell$ the preceding argument applies to any null set $N$, and $\ell_\#\theta$ is absolutely continuous with respect to length.

For clarity, the projections here act on the **full chart** $P$, not the possibly singular two-coordinate projection $\eta$. The Besicovitch–Federer projection theorem, for example Pertti Mattila, [*Geometry of Sets and Measures in Euclidean Spaces*, 1995, Theorem 18.1](https://www.cambridge.org/core/books/abs/geometry-of-sets-and-measures-in-euclidean-spaces/rectifiability-and-orthogonal-projections/F5D9FC59C9A4E2649CD3D404A7629312), implies that $\theta$ vanishes on every purely 1-unrectifiable Borel subset of finite length. Indeed such a subset projects to a null set for almost every $\ell$. The same holds for countable unions. Decomposing a finite-length set into its countably rectifiable part and purely unrectifiable part proves the second assertion by bi-Lipschitz equivalence and (1). This decomposition can be made by taking countable unions of curves capturing length approaching the supremum captured by such unions. The leftover then meets every Lipschitz curve in zero length.

There is also a statement without a length hypothesis on the set. Apply Emanuele Tasso, [*Besicovitch-Federer projection theorem for measures*, 2025 preprint, Theorem 1.4](https://arxiv.org/pdf/2511.12636), with $n=4$, $m=1$ and every input measure and the common dominating measure equal to $\theta$ on a full-measure Borel set of good projection lines. The restriction of $\theta$ to **any Borel graph over the line** is rectifiable for almost every such line. This extra observation is not needed for (2).

## Derivatives along the rectifiable part

We give the argument on a finite-length part of a curve. At almost every point of its pressure take a unit speed tangent parametrization $x(s)$, differentiating $n,B,C,P$ along the curve. One can use countably many bi-Lipschitz curve fragments in local surface charts, discarding length-null sets. In fact on Lipschitz parametrizations the parameters of zero speed or failed differentiability have length-null image. At a point of nonzero derivative its linear approximation gives a two-sided distance estimate to that point at all small enough scales. Restrict to sets with a uniform radius and speed lower bound and then to short intervals, obtaining such fragments. One can extend horizontal parametrizations across missing parameters and lift into the surface chart. All derivatives here refer to density points of the fragment.

At the point in question the tangent measure of $T$, with lengths divided by the zoom radius, is a positive constant times $G$ times length on the tangent line of the lifted curve in $\mathbb R^4$. This follows from ordinary differentiation on the bi-Lipschitz fragment, with the density of $\theta$ relative to length finite by (1) and positive almost everywhere for $\theta$ on the fragment. The remaining part of $\theta$ outside the fragment is $o(r)$ at those points by differentiation of mutually singular measures. In (3) use a smooth test of the rescaled variable, then multiply by $r$. Its left side vanishes in the limit since the force is locally finite. Thus $G$ contracted with the Hessian integrates to zero on the tangent line. By testing a transverse quadratic times a cutoff along the line and a transverse cutoff equal to one near zero, $G$ restricted to the orthogonal complement of the tangent is zero.

It follows that $\operatorname{rank}G\le2$. The rank equals the sum of the ranks of the two positive contributions because their ranges are in complementary subspaces. With only one sign present positive semidefiniteness up to sign forces rank one and range equal to the tangent line. With both signs present each has rank one. In either case the contributing directions of each present sign are on one line, since $v\mapsto w$ is injective on the tangent plane. Choose representatives $v_\sigma$ of the present unit lines. In the mixed case $v_+\cdot v_-=0$ by [the common-coordinate Hessian test (8)](./R940-a-convex-potential-and-a-product-bound-for-the-two-reach-pressures-near-a-force-set.md#a-potential-on-the-common-coordinate).

The zero restriction to the transverse space says that the two vectors $\sqrt{m_\sigma}D_\sigma(v_\sigma)$ have projections there equal up to a sign, setting absent terms to zero. Their nontrivial signed combination parallel to the tangent cannot vanish since the subspaces are complementary. Therefore
$$
          P'=c_+D_+(v_+)+c_-D_-(v_-),\qquad
             c_\sigma^2=d^2 m_\sigma
$$
for one $d>0$. Write $Jv=v_h-v_3 z$. Direct differentiation gives $q'+x_3 z'=Jx'$ and $n_3z'=Jn'$. Since $J$ is injective on tangents, the displayed linear combination implies
$$
       2x'=c_+v_+-c_-v_-,\qquad
       2R n'=-c_+v_+-c_-v_- .
$$
The orthogonality in the mixed case and $|x'|=1$ give $d=2$, proving (2).

If a nonconstant whole arc carried only one sign with positive density almost everywhere for length along it, (2) would make the opposite center constant on that arc by absolute continuity, contradicting unique contact. In general (2) is an almost-everywhere statement for the pressure. It does not assert the existence of such an arc or eliminate a diffuse part of the pressure.

## Automatic regularity when the pressure is locally on a Lipschitz graph

**Proved.** Assume in a coordinate patch the support of $\mu$ lies on one Lipschitz graph over an open real interval in a linear coordinate of $P$. More precisely there is a Lipschitz arc $x(u)$ in the patch with $\ell(P(x(u)))=u$, where $\ell$ is linear. On a neighborhood of the graph restricted to this interval, the graph contains the whole support there. It can initially have gaps in the support. We assume no extra regularity of $S$. On any such interval with nonzero pressure the following conclusions hold.

* The full open arc belongs to the support. In arclength $s$ its density $\lambda=d\mu/ds$ is locally Lipschitz and strictly positive. Both fractions $m_\pm$ are locally Lipschitz and strictly positive as well.
* The position and the normal along the arc are $C^{1,1}_{\rm loc}$. With $t=x'$, $U=Rn'$ and $\beta=t\cdot U$, there is a locally bounded variation function $k$ satisfying
$$
\begin{split}
 (\lambda t)'&=kU-\lambda\beta n/R,\qquad
 (\lambda U)'=kt-\lambda n/R,\\
 \lambda'&=k\beta,\qquad dk=-\lambda\beta\,ds/R^2-d\pi,\\
 \lambda^2(1-\beta^2)&=\text{a strictly positive constant},\qquad
                   m_\pm=(1\mp\beta)/2 .
\end{split}                                                              \tag{6}
$$
Here the force measure is read on the arc in arclength. The two centers have regular tangent vectors everywhere. As curves in their own arclengths their curvature vectors are $n/(2R)$ for $B$ and $-n/(2R)$ for $C$. In particular both center curves are $C^2$ even at marks.
* In the limiting strain problem of [the normal force proof](./R940-a-closed-pressure-curve-on-a-smooth-reach-limit-must-meet-the-upper-strain-in-positive-length.md), off protected marks the position and normal are $C^2$. On every open subarc without upper strain or protected marks they are real analytic. The normal force off the marks satisfies a more precise density formula below.

This is a local implication from a graph assumption. Neither finite upper linear growth nor the result on rectifiable parts above gives that assumption.

### A vector identity in one variable

The force has no support off $\operatorname{supp}\mu$ by (3) and local injectivity. Write $P$ also for the parametrized graph. By (1), $\mu=\lambda\,ds$ with $\lambda$ locally bounded. Arclength and $u$ are related by a bi-Lipschitz change of variable since $P$ is Lipschitz and $u$ is its linear coordinate. At almost every point for $\mu$ write $P'=A_++A_-$ as in the preceding argument, $A_\sigma=c_\sigma D_\sigma(v_\sigma)$, and $W=A_+-A_-$. At such points (3) has the right side
$$
           \int \lambda n_3 D^2 f(P)[P',W]\,ds
              =\int \frac{d}{du} Df(P(u))\cdot V(u)\,du,
                        \qquad V=\lambda n_3 W .
$$
The first equality with (3) follows from $c_\sigma^2=4m_\sigma$ and symmetry of the Hessian. Set $V=0$ where $\lambda=0$. With subscripts $q,z$ for the two vector blocks we have almost everywhere
$$
                 V_z=-\lambda Jt/R,\qquad
                 V_q+x_3 V_z=-\lambda n_3 JU .                         \tag{7}
$$
These follow by taking the difference, instead of the sum, in the formulas for $P'$ above.

Take $f(p)=\chi(\ell(p))$ and then $f(p)=p_i\chi(\ell(p))$ for each of the four coordinates, where $\chi$ is smooth with compact support in the graph interval. The tests can be cut off around that compact part of the graph without touching any other support. The first test gives
$$
             g=(\ell V)_u,\qquad dg=n_3\,d\pi .
$$
Thus $g$ has locally bounded variation and $\ell V$ has a locally Lipschitz representative. In the second test integrate $(\chi' P_i)_u\ell V$ once. The resulting $-\chi' P_i g$ cancels the corresponding term from integrating $\chi P_i\,dg$. What remains is
$$
                         V_u=gP_u .
$$
This calculation requires only Lipschitz regularity of $P$. Consequently $V$ is locally Lipschitz. The map $J$ on the tangent plane has a Lipschitz inverse depending on $n$, since $n_3$ stays bounded below. By (7) both $\lambda t$ and $\lambda U$ have locally Lipschitz representatives. Taking the norm of the first one gives such a representative for $\lambda$.

### Propagation through the entire graph interval

On any component where $\lambda>0$, the two unit vectors $t,U$ are locally Lipschitz. Returning to arclength gives $V'=g P'$. Differentiate (7), using $z'=JU/(Rn_3)$, $q'+x_3z'=Jt$, $n_3'=U_3/R$ and
$$
                           (Ja)'=Ja'-a_3z'.
$$
The first equation of (7) gives $J(\lambda t)'=k JU$ and the second gives $J(\lambda U)'=k Jt$, where
$$
                       k=(\lambda t_3/R-g)/n_3 .
$$
The normal components of the two derivatives are $-\lambda\beta/R$ and $-\lambda/R$ respectively. This proves the first line of (6). Taking the dot product with $t$ gives $\lambda'=k\beta$. Differentiating $k$ as a function of bounded variation gives the stated equation for $dk$. Also
$$
       \beta'=2k(1-\beta^2)/\lambda,\qquad
                 (\lambda^2(1-\beta^2))'=0 .
$$
The constant cannot vanish. Otherwise $\beta$ would be identically $1$ or identically $-1$ on this connected component and one of $B,C$ would be constant there, contradicting unique contact. Thus $\lambda$ is bounded below by the square root of this constant throughout the component. No interior endpoint is possible by continuity, so the positive component is the whole interval. Formula (2) gives the two fractions since $B'=t-U$ and $C'=t+U$.

In the equation for $B''$ the tangential part is parallel to $B'$ and the normal part is $(1-\beta)n/R$. Divide by $|B'|^2=2(1-\beta)$ to obtain the curvature vector in the center's arclength. The equation for $C$ uses the normal part $-(1+\beta)n/R$. The two curvature vectors initially hold almost everywhere and are continuous, giving the stated $C^2$ regularity.

### Restriction of the strain measure to the arc

Write $\Sigma$ for the tangential matrix measure in (3) of the normal force proof. Away from the protected marks,
$$
              \Sigma|_{\rm arc}=\xi\,t\otimes t\,ds,\qquad
              d\pi=\xi\beta\,ds/R,\qquad \xi\in L^1_{\rm loc}.          \tag{8}
$$
For the first formula, the rows have measure divergence, and $\Sigma$ ignores length-null sets as proved there. In a small chart take a $C^1$ function $a$ that vanishes on the arc. Test a row with $a$ times a fixed spatial test and a cutoff around the arc of width $\delta$, equal to one near the arc with derivative $O(1/\delta)$. For example use graph coordinates over a component of $x$ with nonzero derivative. The test tends uniformly to zero and has bounded gradient converging pointwise to the fixed test times $Da$ on the arc and zero off it. Two independent transverse coordinates as $a$ force all rows tangent to the arc. Symmetry then gives the first formula.

For the second formula use the ambient identity
$$
               \int n\cdot Z\,d\pi=\int DZ:d\Sigma
$$
off the marks. Choose smooth fields $n_j$ converging uniformly to $n$ on the sheet, with bounded derivatives, whose derivatives along the arc tangent converge locally uniformly there to $U/R$. Such fields can be built by taking a Lipschitz extension of the sheet normal and changing it in a $\delta$-neighborhood of the arc to a $C^1$ extension of the arc normal. Use the graph coordinate just described for this extension, and cut it off to agree with the Lipschitz extension outside that neighborhood. Their difference there is $O(\delta)$, so derivatives stay bounded. Mollify at scale $o(\delta)$ on a smaller chart. For $Z=h n_j$ with a fixed smooth scalar test $h$, the term differentiating $h$ tends to zero by tangentiality of $\Sigma$. The measures $Dn_j:d\Sigma$ thus converge weakly to $\pi$. Their restrictions to the arc converge to $\xi\beta\,ds/R$ by the construction. Every weak limit of the complementary parts is bounded in variation by a constant times $|\Sigma|$ restricted to the complement, so contributes nothing on the arc. This proves (8).

It follows that $k$ is locally absolutely continuous off the marks, so the equations give $C^2$ positions and normals. On a subarc also missing the upper strain set the force is zero by the area-null assertion of the normal force proof. Now (6), $x'=t$ and $n'=U/R$ form an autonomous analytic system where $\lambda>0$, proving analyticity there. In particular on each such free subarc $k^2+\lambda^2/R^2$ is constant. The argument leaves open the case with accumulating off-arc pressure, including a diffuse pressure with no such graph neighborhood.

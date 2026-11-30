# R1143. A physical correction restores both conformal equations and the complete held-circle flux on the doubled curved return

A holomorphic change of the material germ at a held cylinder is in general a function of the entire angular variable. In R1139 the cutoff of that change restored the pointwise grip but cost two components of the conformal equations on two transition annuli. Here a true Cartesian change of the surface, supported in those annuli, restores *both* equations, for an actual neighborhood of the original conformal data. The opposite face needs only one free constant shift of its rectangular angular coordinate. Its entire marked angular map is then the one obtained from that same shift, on both sides. The result is nonlinear and leaves only the ratio of the two conformal factors anywhere on this closed torus, while fixing the material grip. The small-data statement applies to a positive interval of the actual R1139 phases starting at zero; a radius covering that construction's entire macroscopic motion is not established.

## 1. Actual collars and the two incoming maps

Use the family of R1139 after (3), with an actual fixed positive negative-curvature parameter \(\epsilon\) and the common rectangular half height \(R_*\). For each phase its positive half has two true central rim circles, their negative counterparts being their pointwise mirrors. The R1139 harmonic chart is \(J_t\), and \(Z_t\) is the actual physical position in that chart. Thus \(Z_t\) is defined on the *same* rectangular torus \((a,b)\bmod(1,2R_*)\); its entire actual pullback metric is \(\Lambda_t I\). This is the unspliced registration. Its angular map on the held-circle plane need not be the original one.

In the open flat product cylinder on the upper face, let \(z=s+ip\) be the complex coordinate formed from its true original arclength of period \(L\) and its vertical height. The true cylinder at phase \(t\) has Cartesian map
\[
                  P_t(s,p)=C_t(s)+p e_z .
\]
The upper central open stationary grip of R1139 is a rectangle inside this cylinder. It contains two interior points at distance more than 2.3 even if its permitted positive height is chosen arbitrarily small. Orient the complex variables consistently so that \(J_t\) is holomorphic in these genuine flat charts (the same conjugation on both phases would give the same construction). For real \(c\) small, define on a common smaller upper cylinder
\[
     D_{t,c}(z)=Z_t\big(J_0(z)+(c,0)\big)
                =P_t\!\left(J_t^{-1}\!\left(J_0(z)+(c,0)\right)\right) . \tag{1}
\]
In the second formula the inverse is expressed in the true product coordinates of the current phase. At \(t=0,c=0\) this is \(P_0\). Both \(P_t,D_{t,c}\) are conformal *in the same* flat \(s,p\) coordinates. The angular shift in (1) extends as a true translation of the full rectangular material torus. In particular the formula extends on the whole other face without fitting another circle or independently selecting another pose.

The variation of the holomorphic germ in (1) with respect to \(c\) at \(t=c=0\), expressed in the cylinder coordinates, is the complex function
\[
                             d(z)=1/J_0'(z).
\]
It is periodic, is real and strictly positive on \(p=0\), and has real part bounded below by a positive constant on a common smaller collar by compactness. Here the two different circumference units of \(s\) and \(a\) are already included in \(J_0'\). Fix \(0<p_1<p_2\) in that collar so that the upper pointwise grip can lie in \(|p|<p_1\). Let \(K=S^1_L\times[p_1,p_2]\). On a neighborhood of \(K\), take a smooth nondecreasing \(\chi(p)\) equal to zero on a neighborhood of \(p_1\) and to one on a neighborhood of \(p_2\). The preliminary Cartesian map is
\[
                    B_t(z,c)=(1-\chi)P_t(z)+\chi D_{t,c}(z).
                                                                    \tag{2}
\]
The eventual physical map on \(K\) is \(B_t(z,c)+w(z)\), where \(w\) is a real three-component Cartesian field supported on \(K\) and flat to all orders at its boundary. Neither its normal component nor the interpolation (2) is restricted to a relabeling. On the grip side use \(P_t\); on the outer side (returning to the rectangular chart) use \(Z_t(a+c,b)\). On the other half use their actual reflection. The shift is the *same* on both halves and has period one in \(a\). Thus the circular period, the second period, and the full spatial jets on all these interfaces will be preserved by any such correction. The only equations to be imposed here are the two conformal equations on \(K\).

## 2. What the full linearized operator costs

In the flat target coordinates write
\[
           {\cal C}(F)=\operatorname{tf}_0((DF)^TDF),\qquad
           \operatorname{tf}_0 A=A-\tfrac12\operatorname{tr}(A)I .
\]
This uses the *fixed* target coordinates even off the conformal locus. At the genuine cylinder \(P_0\), let \(T=C_0'\), let \(N\) be its inward principal normal, and write a displacement \(uT+v e_z+fN\). The mixed equation has derivative \(u_p+v_s\), and half the diagonal difference has derivative \(u_s-v_p-\kappa f\). In particular the normal response has a nonzero denominator at every angular mark, since the fixed smooth strictly convex oval has a positive minimum curvature. Its size may be small on a smoothed transition. No universal lower bound for a different donor is asserted. If one prescribes only a holomorphic far-side germ, \(u=\Phi_s,v=-\Phi_p\) makes the homogeneous mixed equation automatic and the normal displacement can pay \(\Delta\Phi/\kappa\) in the other. The possible angular lift and the near-state equations require the more general right inverse below.

Take any smooth immersion \(F\) near \(P_0\) on \(K\), not assumed conformal, with induced metric \(g\), unit normal \(n\) chosen continuously from the inward \(N\), and \(II_{ij}=n\cdot F_{ij}\). Write \(\delta F=dF(V)+fn\). The exact derivative is
\[
          D{\cal C}(F)\delta F=\operatorname{tf}_0({\cal L}_Vg-2f II).
                                                                    \tag{3}
\]
The trace-free normal coefficient \(S=\operatorname{tf}_0 II\) stays uniformly away from zero in a \(C^2\) neighborhood, since at the cylinder it is \(\operatorname{diag}(\kappa/2,-\kappa/2)\). Define \(C\) to be the trace-free symmetric matrix orthogonal to \(S\) in the fixed Euclidean two-dimensional space of trace-free forms, of constant norm \(1/\sqrt 2\), with sign chosen so that \(C^{sp}=C^{ps}=1/2\) at the whole cylinder. For example rotate \((S_{ss},S_{sp})\) through \(+\pi/2\) and normalize to length \(1/2\). Then \(C\) is a smooth actual coefficient and is invertible at every point. These operations require no choice of local principal coordinates or division by a Gaussian curvature.

Use the Euclidean matrix contraction denoted by a colon. Expanding the Lie derivative, one obtains
\[
 \begin{split}
 C:{\cal L}_Vg&=\partial_i W^i+B_i W^i,\qquad W^i=M^i{}_kV^k,\\
 M^i{}_k&=2C^{ij}g_{jk},\qquad
 B_i=(C^{ab}\partial_k g_{ab}-\partial_jM^j{}_k)(M^{-1})^k{}_i .
 \end{split}                                                         \tag{4}
\]
Summed indices run through \(s,p\). The matrices \(M,M^{-1}\) are uniformly bounded throughout a sufficiently small \(C^2\) neighborhood. At the true cylinder \(M\) interchanges the two components, \(B_i=0\) identically, even for the strongly varying actual \(\kappa(s)\); the chosen *direction* \(C\) is constant there. Near that state the drift is small in \(C^0\) when \(F\) is close in \(C^3\).

Let \(A(z)\) be a desired trace-free tensor flat at the two boundaries of \(K\), and \(H(z)\) the trace-free response to the one allowed far-side angular parameter \(c\), after projecting to this same flat output space as specified in §4. At the base
\[
                         C:H=\chi'(p)\operatorname{Re} d(z).         \tag{5}
\]
Indeed the vector \(\partial_c B_0(z,0)\) is the cylinder tangential field with components \(\chi\operatorname{Re}d,\chi\operatorname{Im}d\). Cauchy–Riemann gives \(\partial_p\operatorname{Re}d+\partial_s\operatorname{Im}d=0\). At this base the trace-free response vanishes near both boundaries, so the support projection in §4 has no effect on (5). No sign is required for the other, diagonal component of the real response \(H\).

Use a scalar correction \(\gamma=\delta c\). Projecting (3) on \(C\) and prescribing the true other coefficient \(H\gamma\) gives the single equation
\[
  \partial_s W^s+\partial_p W^p+B_s W^s+B_p W^p
                              = C:A-\gamma C:H.                      \tag{6}
\]
The remaining algebraic equation is
\[
                  f=\frac{S:(\operatorname{tf}_0{\cal L}_Vg
                                      +\gamma H-A)}{2|S|^2}.
                                                                    \tag{7}
\]
Solving (6) makes (7) satisfy the entire two-dimensional tensor equation, because \(S,C\) span the trace-free tensors and only the \(S\) component of the normal displacement survives. Both equations retain the actual near-state coefficients, including gradients of the actual metric and of \(C\).

## 3. An exact inverse with compact support for all angular modes

Choose one nonnegative smooth \(\eta(p)\) supported in the open interval \((p_1,p_2)\) with integral one. Put
\[
      W^s=\eta(p)k(s),\qquad J(s,p)=\int_{p_1}^{p}B_p(s,v)\,dv .
\]
After integrating (6) from \(p_1\) with zero lower value, one obtains
\[
   W^p=e^{-J(s,p)}\int_{p_1}^{p} e^{J(s,v)}
    [C:A-\gamma C:H-\eta k'-B_s\eta k](s,v)\,dv .                   \tag{8}
\]
The entire function \(W^p(s,p_2)\) will vanish precisely when
\[
 \begin{split}
 D(s)k'(s)+E(s)k(s)&=P(s)-\gamma Q(s),\\
 (D,E,P,Q)&=\int_{p_1}^{p_2}e^{J(s,v)}
                  (\eta,\ B_s\eta,\ C:A,\ C:H)(s,v)\,dv .
 \end{split}                                                         \tag{9}
\]
Here \(D>0\) is uniformly bounded below, and \(Q>\delta>0\) for a sufficiently small *open neighborhood of states*. For at the base \(J=0\), \(\chi'\ge0\) has integral one and the real part in (5) has a uniform lower bound. It is only this integrated transversality that is required; the coefficient \(C:H\) itself vanishes on neighborhoods of the seams at the base.

Let \(I(s)=\int_0^sE(x)/D(x)\,dx\). Set
\[
 \gamma=\frac{\int_0^L e^{I(s)} P(s)/D(s)\,ds}
               {\int_0^L e^{I(s)} Q(s)/D(s)\,ds},\qquad
 k(s)=e^{-I(s)}\int_0^s e^{I(x)}[P(x)-\gamma Q(x)]/D(x)\,dx .       \tag{10}
\]
Then \(k(0)=k(L)=0\). The periodic coefficients and (9) imply equality of its higher derivatives at the period. In particular one real parameter and the circle function \(k\) cancel the *entire* boundary trace in (8); solving for the scalar integral alone would leave the other angular modes. The denominator in (10) has a strictly positive common lower bound in the same neighborhood. Equations (8)–(10) provide both ends of \(W^p\), and its radial ODE differentiates repeatedly at the two endpoints to show that all its derivatives vanish there: \(A,H,\eta\) are flat there and the endpoint values are zero. Thus \(V=M^{-1}W\), (7), and the Cartesian correction \(dF(V)+fn\) have zero extension with all derivatives. They are supported on \(K\).

All the formulas are smooth tame in the state and linear in \(A\). For clarity the state coefficients use derivatives of \(F\) through order three in (4), and \(H\) uses the first derivatives of the background's parameter derivative. Integration in either fixed variable on a compact interval is bounded in the \(C^j\) gradings; \(s\)-derivatives of \(k'\) can be read from (9). Formula (8) costs no additional \(s\)-derivative of \(A\) to produce \(W\). Formula (7) costs up to one more derivative. The multiplications, compositions with the exponential on bounded ranges, and reciprocal denominators bounded away from zero are smooth tame by the elementary product and interpolation estimates. For example, on a bounded low-order neighborhood, the displacement in \(C^j\) is bounded by a constant depending on \(j\) times
\[
 \|A\|_{j+1}+
 (1+\|F\|_{j+4}+\|H\|_{j+1})\|A\|_{b_0}
\]
with a fixed sufficiently large low index \(b_0\) and \(j\ge b_0\). One may enlarge a finite index for parameter evaluation and its variations. Differentiating each explicit operation gives the corresponding smooth tame estimates. Arbitrarily small denominators at high angular frequency are absent. Constants can depend on this fixed donor, the positive physical collar width and the bound for \(1/|S|\). There is no assertion of a radius independent of shrinking this collar.

## 4. The relative nonlinear sewing, with continuous external phase

We describe how to apply the surjective Nash–Moser theorem without assuming that \(t\mapsto d_t\) is smooth, that the nonanalytic seams of R1138 admit a smooth global position, or that compact support follows from solving an unrestricted problem. All smooth-function spaces in this paragraph concern the *genuine open flat cylinder*, where arbitrary finite derivatives of (1) exist. Use \(C^j\) gradings and extend angular variables periodically. Fields and forms on \(K\) flat with all derivatives at its two boundaries form tame spaces: regard them as functions on the double of \(K\) supported on the first half. If \(r\) restricts to the complementary half and \(e\) is its tame extension, \(\Pi=1-er\) is the corresponding tame projection. This is Hamilton II.1.3.7–8; the projection is on the *double*, not asserted to be a projection on unrestricted functions on \(K\). Its extension can use an arbitrarily short exterior neighborhood of the two boundaries for its values on \(K\): use boundary cutoffs before the half-space extension, then cut off inside. On the complementary half it equals the original input.

Treat a general smooth background \(\mathcal B(z,c)\) on a fixed compact doubled cylinder and a small compact \(c\)-interval as an independent parameter. We may extend in \(c\), or use functions smooth up to the ends and evaluate only on its interior. At true data it agrees on a neighborhood of \(K\) with (2), and on the adjacent exterior collars with \(P_t\) and \(D_{t,c}\) as appropriate. Such extensions are obtained by fixed charts and cutoffs, independent of \(t\). Since the fields on the adjacent exterior collars are conformal, the projection of their true trace-free residual causes **no change on \(K\)**. To see this, take the boundary cutoffs of the extension just described supported in those collars. Exterior continuation far from the collars, used only to define the general parameter space, has no effect inside. A zero-extended flat correction \(w\) changes nothing on the complementary half. All exterior residues of this general auxiliary parametrization remain outside the physical problem.

On the product of this tame background space, the one real variable, and the space of flat Cartesian corrections, apply the map
\[
 (\mathcal B,c,w)\longmapsto
          \big(\mathcal B,\ \Pi{\cal C}(\mathcal B(\cdot,c)+w)\big).    \tag{11}
\]
It is smooth tame: evaluation in the finite \(c\) variable is smooth tame by the compact-domain derivative estimates; the rest uses a first-order polynomial differential operator and a fixed tame projection. On \(K\) the term \(H\) used above is exactly
\[
          H=\Pi\big(D{\cal C}(F)\partial_c\mathcal B(\cdot,c)\big),
                   \qquad F=\mathcal B(\cdot,c)+w.
\]
It is a flat tensor. The correction part of the derivative already has flat support, so its projection is unchanged. At \((\mathcal B,c,w)=(B_0,0,0)\) all base coefficients are the genuine ones computed in §§1–3. In a neighborhood in the *whole parameter space* the strict immersion, \(|S|,D,Q\) bounds used in those sections persist. They require only finitely many low norms of the states and the extensions. For a general target variation of the first component of (11) simply set \(\delta\mathcal B\) to that variation and subtract its explicitly differentiated second component from the desired second variation. Apply (7)–(10) to the difference. This gives a smooth tame family of actual right inverses of (11) throughout that neighborhood, not just a solution of its differential on the single cylinder or on the already-conformal locus.

Hamilton III.1.1.3 now gives a smooth tame local right inverse through the base point. The same primary source states the tame support and extension facts used above. See R. S. Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), II.1.3.7–8, pp. 138–139, and III.1.1.3, p. 172 ([author's paper published by AMS](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf)). In particular, for genuine inputs \((B_t,0)\) in the resulting open target neighborhood there is a continuous choice of small \(c_t,w_t\), with \(c_0=0,w_0=0\), for which both trace-free components vanish identically on \(K\).

These genuine target data do approach the base in every required local seminorm for \(t\to0\). On a slightly larger flat cylinder the harmonic charts and inverses are univalent holomorphic maps (with the consistent orientation). R1139 gives continuous phase dependence in \(C^2\). Cauchy interior estimates on successively smaller common collars give continuous dependence in all local derivative orders, including the \(c\)-derivatives in (1). The true \(C_t(s)\) is smooth in its mark, with all its finite derivatives continuous throughout the phase interval. The fixed extensions preserve this convergence. Thus there is an actual \(t_0>0\) for which (11) is solved throughout \(0\le t\le t_0\), with the original \(\epsilon,R_*\), the original incident oval family and the original initial metric held fixed. This procedure uses \(t\) as continuous data into the inverse; there is no differentiation of the resistance root with respect to \(t\). It proves local existence for all sufficiently small genuine perturbations of the end germs as well. Starting at another phase using its *own* conformal cylinder for the common flat reference gives the corresponding local assertion there. A sequence of such re-centered local statements is not a proof for the original reference throughout \([0,\pi/2]\).

## 5. What holds for the actual closed surfaces

For the positive half, insert the corrected Cartesian map into the upper flat collar using its genuine material chart \(J_0\). Use \(P_t\) further inward and \(Z_t(a+c_t,b)\) further outward, including the entire opposite face. Reflect the position on the other half. Both corrections reach the same lower rim with the same real angular translation, and the reflection is smooth near the two central rims. The supports are flat to all orders at their own borders, so position and both Cartesian derivative orders have the required matching even where a correction approaches those borders. Strong \(C^2\) phase continuity follows inside \(K\) from the above right inverse and outside from the actual \(C^2\) closed positions of R1139. No new smoothness across the negative-curvature mouth is needed.

Denote this field on the common rectangular torus by \(\widetilde F_t\). The two equations on \(K\) were solved against the *fixed* \(ds^2+dp^2\), which is conformal to the original \(da^2+db^2\) there by \(J_0\). They therefore give exactly the same conformal class as the exterior. On the entire closed material torus, with both true periods,
\[
            (\widetilde F_t)^*e=\widetilde\Lambda_t(a,b)
                              (da^2+db^2),\qquad \widetilde\Lambda_t>0. \tag{12}
\]
Inside the unclipped grip-side cylinder the full metric in original labels is identically \(ds^2+dp^2\). Its stationary open rectangle is fixed *pointwise* with diameter greater than 2.3. The actual remaining relative Gram operator on the whole surface is exactly
\[
                    \left|\widetilde\Lambda_t(a,b)/\Lambda_0(a,b)-1\right|.
\]
In particular the physical normal freedom used to cancel the shear has not been counted a second time to cancel this trace.

The complete normalized angular flux is now also recovered. On the positive half with (12), \(b/R_*\) is the unique harmonic voltage with true boundary values zero and one, because the Dirichlet integral in dimension two is conformally invariant and this is the linear harmonic function on the actual rectangle. On the held-side cylinder \(z\mapsto(a,b)=J_0(s,p)\) and its physical metric in \((s,p)\) is exactly flat. Consequently the physical normal derivative on the *entire* center circle is
\[
       \partial_p\!\left[\operatorname{Im}J_0(s,p)/R_*\right]_{p=0+},
\]
the initial normalized angular flux function at each original mark (in the voltage convention of R1139). Thus the nonlinear operation genuinely changes the physical collar to pay the functional discrepancy. It does not just declare the two harmonic angle maps identical in a newly chosen labeling of the grip.

Finally, near the initial state the complete surfaces remain \(C^2\)-close to the original. R1139 had a strict normal-product reserve inside its .157 reference interval; at the initial surface its product through .153 was an embedded immersion with a strict extension by a smaller positive margin if the original fixed \(\epsilon\) is chosen sufficiently small, as allowed in that construction. By compact inverse boxes and positive separation for the other pairs the new product remains embedded through .1525 for sufficiently small \(t_0\), which exceeds \(.03D_0\) since \(D_0<5.06\). Equivalently use the .153 product already proved and shrink to .1525. This is a two-sided check on the actual entire closed physical comparison. The original full R1139 phase interval had macroscopic held separation, but the local right-inverse neighborhood obtained here is not shown to contain that entire interval. Its positive \(t_0\) does not give that finite endpoint displacement. Conversely the macroscopic family of R1139 did not solve (12) with a pointwise grip on its transition bands. A full-amplitude continuation of this physical correction and payment of the scalar in (12) are separate remaining tasks.

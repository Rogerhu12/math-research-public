# R24：同一超奇异配对精确读取两原参考坐标

**状态：已证明（中间结论）。** 本文没有证明两原曲线的通常 Tate–Shafarevich 主部有限，也没有给出无穷研究素数上的原通常上界。

本文直接引用已登记的 [R14 同一超奇异检测](R14-supplement-one-supersingular-test-for-all-paired-auxiliaries.md)、[R15 真 angular 根式](R15-the-physical-robert-radical-of-the-integral-angular-kato-class.md)、[R17 实际参考整基](R17-supplement-the-actual-reference-orbit-is-an-integral-basis.md) 与 [R19 实际 ratio 首项](R19-nonzero-leading-angular-coefficients-on-one-or-two-actual-ratio-fields.md)。

Let $d_1=137,d_2=219$, $D_j=5d_j$, and $\mathfrak p\mid p$ a chosen CM axis at a sufficiently large split study prime. Let $z_0$ be the primitive residual angular class of R15, in the original normalization up to a single nonzero residue scalar. Its coefficient is
$$
  \chi=\operatorname{Hom}_{\mathbf F_p}(E_{D_1}[\mathfrak p],E_{D_2}[\bar{\mathfrak p}]).
$$
Indeed the additional two quadratic twists by $5$ cancel. The comparison between this Hom and the corresponding Hom for the original pair uses the same square root of $5$ for both twist maps and is independent of its sign. On the split branch $\chi_{30003}(p)=-1$, the derived weight-zero BF class of R20 gives this same reading after rescaling its nonzero rational $p$-adic multiple into the primitive R15 lattice. No integrality comparison for the unscaled BF class is assumed.

Choose once for this study prime an inert $r$ as in the simultaneous supersingular detector and the two-Robert radical notes, before varying any auxiliary norm $Q$. In particular $r\equiv-1\bmod p$, the fixed tame markings and twist isomorphisms reduce over $k=\mathbf F_{r^2}$, the chosen $p$-axis of each fixed primitive companion generator has nonzero Kummer Frobenius there, and the R15 radical has nonzero Frobenius there. The reference point for each row is torsion plus a fixed nonzero Gaussian multiple of a generator; exclude the finitely many divisors of these multipliers. Put $D_j^+=E_{D_j}[\mathfrak p]$, $D_j^-=E_{D_j}[\bar{\mathfrak p}]$, and
$$
  L_j(P)=\operatorname{pr}_{D_j^+}[(r+1)/p]P \quad(P\in E_{D_j}(k)),
  \qquad M_r=z_0(\mathrm{Fr}_{r^2})\in\operatorname{Hom}(D_1^+,D_2^-).
$$
All the twists are transported by the indicated isomorphisms to $E_1$; arithmetic $r^2$-Frobenius on that curve is $[-r]$, so $E_{D_j}(k)=E_{D_j}[r+1]$. Thus $[(r+1)/p]$ identifies the quotient by $p$ with $p$-torsion even when $p^2\mid r+1$. The coefficient of $z_0$ is fixed by this Frobenius, and the unramified evaluation $M_r$ is independent of the class representative. In the fixed Kummer and twist bases its scalar is determined by the original reduction $\overline{\mathcal W}_1^{(r^2-1)/p}\in\mu_p(k)$, up to the original normalization unit: this is exactly $\mathrm{Fr}_{r^2}(\sqrt[p]{\mathcal W_1})/\sqrt[p]{\mathcal W_1}$. It is nonidentity by the simultaneous choice of $r$. Transported arithmetic $r$-Frobenius $j_r$ on $E_1$ satisfies $j_r i=-i j_r,\ j_r^2=[-r]$; after the two twist identifications its restriction $D_1^+\to D_2^-$ is also an isomorphism. Thus $M_r$ is a nonzero scalar multiple of precisely this special-fiber anti-CM graph, testable on a labeled generator and its actual Kummer value. With one fixed $\zeta\in\mu_p(k)$ primitive, define
$$
 b_r(P,Q)=\log_\zeta e_{p,E_{D_2}}(M_r L_1(P),L_2(Q)).
$$
It is bilinear on the two finite groups. On nonzero selected axis coordinates it is nonzero, by perfectness of the Weil pairing between opposite axes.

Take any two qualifying split norms $Q_1,Q_2\ne r$ of the R17 reference-basis supplement, including $Q_1=Q_2$. Their allowed depths may differ. Let $P_j=\operatorname{Gal}(A_{Q_j}/I)$, let $Y_{F,j},Y_{G,j}\in E_{D_j}(A_{Q_j})$ denote the true cusp-normalized orbit points with the prime-to-$p$ kernel already summed, and let $Y_{F,j}=J_jY_{G,j}$ in the completed Mordell--Weil module. Clear the fixed isogeny or quasi-map denominators as in the source; the equality modulo $p$ is sufficient. These orbits can all be reduced in the same $k$. The ideal of $I$ over $r$ is the rational principal ideal $(r)$, whose Artin symbol in every anticyclotomic ratio field unramified there is one (the two local components of a rational generator have ratio one). Hence its residue degree there is one. Geometrically on the base square $r^2$-Frobenius is a scalar on all of $E_1[Q_j]$, so each cyclic nonhorizontal subgroup, its quotient isogeny and transported fixed tame marking are defined over $k$. This does not require a full $k$-rational basis of $Q_j$-torsion. Reduction of a chosen global place above $r$ and of all the listed conjugate points is thereby defined over $k$. Changes allowed by a simultaneous old marking or Galois translation retain the corresponding group units.

For $X=F,G$, form in $\mathbf F_p[P_1\times P_2]$
$$
 T_X=\sum_{g\in P_1,h\in P_2}
       b_r(\widetilde{gY_{X,1}},\widetilde{hY_{X,2}})[g,h].
$$
Write $\bar J_j$ for reduction at the chosen axis of the Gaussian coefficients of $J_j$, and $\#$ for inversion of every group label. Then
$$
         T_G\in\mathbf F_p[P_1\times P_2]^\times,\qquad
         T_FT_G^{-1}=\bar J_1^\#\otimes\bar J_2^\# .                    \tag{1}
$$
Indeed substituting the true group-ring equality in either argument of $b_r$ and replacing $gk$ by $g'$ replaces the group coefficient $[k]$ by $[k^{-1}]$. Scalars act by the same chosen Gaussian embedding on the two input axes. The conductor-dependent old twist on the selected output axis is already in $M_r$. For the first assertion the augmentation is
$$
 \operatorname{aug}T_G=b_r\big(\widetilde{N_{P_1}Y_{G,1}},\widetilde{N_{P_2}Y_{G,2}}\big).
$$
Each actual trace is the fixed reference point times the R17 $p$-unit Euler coefficient, modulo fixed torsion. The chosen $r$ detects the two fixed input axes. Thus the displayed pairing is nonzero. A group ring of a finite $p$-group in characteristic $p$ is local with augmentation maximal ideal, proving invertibility. Equation (1) can be pushed forward along either product or ratio on coincident groups, with the same unnormalized sums. In the Hilbert-split R16 family each $\bar J_j\in I_j^2$, and a bad original usual group forces $\bar J_j\in I_j^3$. Thus in two independent variables the $(2,2)$-coefficient of (1) is the product of the two actual single-auxiliary second coefficients; both inversions give the same signs in that degree.

The input in (1) is the central $z_0$, unramified at all of these good norms. A nonzero R19 leading vector $z_W$ is genuinely ramified at one of its own norms, by its downstairs valuation. In particular $z_0,z_W$ give independent residual classes of the same one-dimensional character over $I$. Even on $G_{I^{\rm ab}}$ they remain independent: inflation from the abelian quotient has zero $H^1$ on this nontrivial character by the central element argument. After fixing the auxiliaries one may vary the external inert detector $r$ keeping all the same nonzero fixed-point and $z_0$ readings while varying the $z_W$ coordinate, including setting it to zero. For detail, over the prime-to-$p$ frame the two-class Kummer translations of type $\chi$ have dimension two by independence; their complex-conjugate translations have distinct character $\chi^c$. The four companion point characters and the abelian conditions are distinct from these. Prescribe the $\chi$-coordinates of $(1+c)t$ in the inert Frobenius-square construction arbitrarily by choosing $t$ in one of the two conjugate blocks and adding its $c$-image, and prescribe the point coordinates as before. Chebotarev supplies the inert primes; the ratio fields already split there. Consequently a raw $z_W(\mathrm{Fr}_{r^2})/z_0(\mathrm{Fr}_{r^2})$ cannot be the fixed right side of (1) for all these detectors. Identifying the genuine R19 term with the original toric coordinates would require a further auxiliary-modulus correspondence or its marked local correction.

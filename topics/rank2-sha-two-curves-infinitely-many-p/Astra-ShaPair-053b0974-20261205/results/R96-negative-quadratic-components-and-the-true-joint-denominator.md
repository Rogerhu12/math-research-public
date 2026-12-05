# R96 — A nonzero quadratic component of each original negative mother and a common-denominator lower bound

Let $d=137,219$, $K=\mathbf Q(i)$. Use the complete old negative morphism $\Phi_d^-$ to $A_d=E_{311d}$ on the common compact Shimura curve of discriminant $622$, its differential $\Omega^-_d$, and its Gaussian CM parent $x_0$, as in R59/R86/R90. Fix $m$ actual Gaussian directions $g_i$ of R91, with tangent multipliers $\gamma_i=\alpha_i/\bar\alpha_i$ and distinct split prime norms $\ell_i=N\alpha_i$ away from $2,3,73,137,311$, satisfying the fixed old marking. They act by $w\mapsto w^{\gamma_i}$ in the ordinary Serre–Tate frame. Write $\delta_i=g_i^*-1$ on differentials. The coefficient field, center, smooth good parameter $s$, and frame are fixed as in the actual joint-jet construction. The good reduction exclusions in what follows are fixed.

There is a Chebotarev set $\mathcal S$ of density $\delta=2^{-7-m}$ such that, for all its sufficiently large rational primes $p$, each $\gamma_i\bmod p$ is a square and
$$
 \int_{\mathbf Z_p^\times} (y/p)y^{-1}\,d\mu_d(y)\ne0,\qquad
 \Omega^-_d=\left(\int w^y\,d\mu_d(y)\right)d\log w
                                                        \tag{1}
$$
for both $d$. These are actual same-mother quadratic tame values at the same study prime. No assertion of a $p$-unit on the negative side is made. The test in (1) is on a nonprincipal component and does not assert nonvanishing of the principal derivative detecting usual Sha in R94.

For either $d$, suppose an $H$-jet of $\Omega^-_d$ is realized through order $s^{H-1}ds$ by
$$
            \Omega^-_d=\sum_{i\le j}\delta_i\delta_j B_{ij,H}
                                      \pmod {s^Hds}.                  \tag{2}
$$
The inputs may vary with $H$, with no size assumption. If $D_H$ is a positive integer clearing their physical coefficients through that degree at all good places, then
$$
           \liminf_{H\longrightarrow\infty}
                      {\log D_H\over H\log H}\ \ge\ {\delta\over3}.
                                                                    \tag{3}
$$
In particular (3) concerns the actual target in the full joint image problem, not simply the order of its ambient cokernel. The same conclusion holds for a sum of words each containing one of these differences, since the functionals used below annihilate already one difference.

## The two negative twists

 Take precisely the Chebotarev conditions (6) of R81, including its true dyadic spin, and add one sign:
$$
 p\equiv1\bmod8,\quad(137/p)=(73/p)=(-3/p)=-1,\quad
 ((1+i)/p)=-1,\quad(\ell_i/p)=1,\quad(311/p)=-1.
$$
Over $\mathbf Q(\zeta_8)$ the last independent Kummer generator has odd valuation at primes above 311, where the earlier generators are units. The resulting central Frobenius class has the asserted density by the R81 calculation. For $\gamma_i$ the quadratic residue sign at either Gaussian place is $(\ell_i/p)$. R81 proves $L(E_{137p},1)L(E_{219p},1)\ne0$ on this subfamily.

For $n=311\cdot137p$, the field of discriminant $-n$ has prime discriminants $(-311,137,p)$. In the Rédei matrix the two edges incident with $p$ are nonsquares and the remaining pair is square in both directions: $137$ is a square modulo 311, and reciprocity gives the reverse. Its rank is two. For $n=311\cdot219p$, the prime discriminants of $-4n$ are $(-4,-3,73,-311,p)$. With off-diagonal entry the additive Kronecker symbol $[d_i/\ell_j]$ and diagonal chosen for zero column sum, its matrix is
$$
 \begin{pmatrix}
 1&1&0&1&0\\
 1&0&0&1&1\\
 0&0&1&0&1\\
 0&0&0&1&1\\
 0&1&1&1&1
 \end{pmatrix}.
$$
For example $(-3/2)=-1,\ (-311/2)=1,\ (-3/311)=-1,\ (-311/3)=1$, and both symbols between 73 and 311 are positive. The first four rows are independent (the left four columns suffice); the column sums are zero, so the rank is four. Hence in both cases the 4-rank is zero and $g(n)=\#\,2\operatorname{Cl}(\mathbf Q(\sqrt{-n}))$ is odd. The first $n\equiv7\bmod8$ satisfies $B_0$; the second $n\equiv5\bmod8$ satisfies $B_1$, with 3 as the sole prime $\pm3\bmod8$. Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), pp. 722–724, Thm. 1.4 and proof of Cor. 1.6, show their first decomposition sum is $g(n)\bmod2$ under these conditions. Since it is nonzero, their integer $\mathcal L(n)$ cannot be zero. In their definition $\mathcal L(n)=0$ for analytic order greater than one, and here the sign is minus. Therefore
$$
                     L'(E_{311\cdot137p},1)\ L'(E_{311\cdot219p},1)\ne0.
                                                                    \tag{4}
$$
This uses the analytic result in the proof of their corollary and not merely the existence of a rational point from its stated congruent-number conclusion.

## The old test and the genuine elliptic point

 Extend $\chi=(\cdot/p)$ on the split-unit ratio to the quadratic ring-class character $\chi_p\circ N_{K/\mathbf Q}$. Equality follows from $h_K=1$, $\chi(t_+/t_-)=\chi(t_+t_-)$, and triviality on rational ideles. The Gaussian units in the quotient have trivial character since $p\equiv1\bmod8$. In R59 (3) the additional quadratic norm character twists the two Hecke factors to the rational curves $E_{dp}$ and $E_{311dp}$ respectively. The original full test has nonzero toric pairing for this character. At 2, $\chi_p(2)=1$. At the old unramified inert Gaussian primes 3 and 311 the norm character is trivial: its unramified uniformizer value is $\chi_p(\ell^2)=1$. This preserves the actual four-neighbour old 3 test when $d=219$, and the quartic 311 line. At the old ramified split prime 73 or 137 the R59 newvector has diagonal Whittaker function $\mathbf1_{\mathbf Z_\ell^\times}$; the extra unramified value on the uniformizer cannot change its nonzero toric integral. Elsewhere keep the normalized spherical tests. Use the negative conjugate old map and adjoint, with the original fixed isogeny and integral old traces. Complex conjugation or dualizing the quartic swaps the two conjugate Hecke factors and leaves their product unchanged.

At the new split $p$ take exactly the R90 downward neighbour of the spherical vertex, one edge off the apartment. For a ramified nontrivial residue torus character the contribution of every nonzero-valuation shell vanishes, since the spherical matrix coefficient is constant on the unit directions of such a shell. On the zero-valuation shell a proportion $1/(p-1)$ fixes the neighbour; all other unit residues move it distance two. Thus its raw pairing with its adjoint equals $(1-\phi(2))/(p-1)$ in the mass-one unit normalization, where $\phi(2)=(a_p(A_0)^2/(p+1)-1)/p$ by tree adjacency. It is nonzero by $|a_p(A_0)|\le2\sqrt p$. This applies to the negative 622 elliptic representation and not just to the positive definite old form of R81. The infinite component is the unchanged weight-two toric one. The published Gross–Zagier formula (Cai–Shu–Tian, ANT 8 (2014), Thms 1.5–1.6, including local test variations) and (4) give a nonzero height pairing in the true conductor-$p$ elliptic fibre. Projection via the genuine negative old morphism retains it: the complementary elliptic summand corresponds to $E_{dp}$, which has analytic and rational rank zero. Equivalently apply the two CM idempotents before the transports $h_\pm$, as in R59's fixed-curve calculation, now with the derivative on the negative factor. The negative conjugate test has the adjoint nonzero pairing, and an elliptic endomorphism in its old projector acts on the chosen connected CM axis by exactly its prescribed coefficient. Thus the unreduced $\chi$-sum $Z_{d,p}$ of points of $\Phi_d^-$ is nontorsion. It is algebraic over the compositum of a fixed old field with the ring-class quadratic subextension: Galois on the new labels sends the weighted sum to its sign times itself. Hence its absolute degree of definition is bounded independently of $p$. Any fixed old clearing can be restored throughout.

At the ordinary prime the conductor-$p$ children lie in the disk of the inverse-horizontal parent. By the two-neighbour chart comparison, that parent is the translate of $x_0$ by the corresponding old Gaussian unit. Acting on the *whole* old map changes the sum by its one old Gaussian phase. It identifies the children with the primitive coordinates $w=\zeta_p^a$, up to a single unit change of slope, whose $\chi$-phase is a sign. Gaussian-unit quotient repetitions may be left in the sum and introduce a fixed nonzero integer. Write $L_d(w)=\log_{A_d}\Phi_d^-(w)$ in the chosen Néron differential. The elementary primitive Fourier identity of R90, valid for this nontrivial tame character as well, gives
$$
 \sum_{a\in\mathbf F_p^\times}\chi(a)L_d(\zeta_p^a)
       =\mathfrak g(\chi)\int_{\mathbf Z_p^\times}\chi(y)y^{-1}d\mu_d(y)
       =\text{(old unit)}\ \log_{A_d} Z_{d,p}.                        \tag{5}
$$
There is no $p$-normalized trace here. The logarithm of this algebraic nontorsion point is nonzero, proving (1).

For use uniformly in $p$, each individual child on the fixed target has canonical height $O_d(\log(2p))$ by the degree-$p$ Morita isogeny and the fixed moduli-to-elliptic height bound in R59 (the abelian surface isogeny has degree $p^2$; the fixed forgetful map from the compact fine curve onto its QM moduli image is finite, and a fixed positive Hodge/theta power pulls back to an ample line on the curve, so the moduli-height upper bound also bounds the curve height used by the fixed morphism). The old orbit size is fixed. The canonical-height norm triangle inequality for $O_d(p)$ signed terms gives $\hat h(Z_{d,p})\ll_d p^2\log(2p)$. All $p-1$ terms in a given old orbit have the same reduction because their ST parameters reduce to the center, and the nontrivial character has zero sum. Thus $Z_{d,p}$ reduces to the identity. Its local field of definition is at worst unramified times the quadratic tame extension, as is also clear directly from the sign action on the full inertia orbit in (5). Its nonzero formal parameter has valuation at least $1/2$. The logarithm is isometric there since $p>3$ and this exceeds $1/(p-1)$. For a fixed minimal good Weierstrass model one has $-v_p x(Z)=2v_p t(Z)$ at such a point and $h(x(Z))=2\hat h(Z)+O_d(1)$. Nonnegativity of the finite-place terms of that absolute logarithmic height, the bounded field degree, and (5) give
$$
                   v_p\big(\log_{A_d}Z_{d,p}\big)\ll_d p^2.           \tag{6}
$$

## The actual finite-jet denominator

 Choose polynomial representatives of the cleared physical input jets. In the good ordinary ST coordinate they are bounded integral differentials: the smooth parameter and framing changes are integral with unit tangent/constant. For each input choose a centered local primitive. Its series converges throughout $|w-1|_p<1$, since termwise integration costs at most $v_p(n)$ in degree $n$. On any such primitive the sum weighted by $\chi(a)$ at the $p-1$ nodes vanishes after one of the differences: $a\mapsto\gamma_i a$ permutes the roots with $\chi(\gamma_i)=1$, and the constants of integration cancel. This is why (2) must use differential pullbacks, not unweighted substitution of their coefficient functions.

The residual differential after multiplication by $D_H$ is integral and begins in degree $H$ of $w-1$. Its primitive at a nontrivial $p$-th root has valuation at least
$$
 \inf_{n\ge H+1}\left({n\over p-1}-\log_p n\right)
       \ \ge\ {H+1\over p-1}-\log_p(H+1) \qquad(p\le H),
$$
since the expression on the left increases in this range. Apply the root sum to this primitive and use (5) before dividing out the Gauss sum. The result is $D_H\log Z_{d,p}$ times the fixed old unit. By (6),
$$
      v_p D_H\ \ge\ (H+1)/(p-1)-\log_p(H+1)-O_d(p^2).
$$
This applies to the very same integer at every eligible $p$. For fixed $\eta\in(0,1/3)$ sum through $p\le H^{1/3-\eta}$, multiplying by $\log p$. The two error sums are $o(H\log H)$ by elementary prime bounds. Chebotarev and partial summation give $\sum_{p\in\mathcal S,\,p\le x}\log p/(p-1)=(\delta+o(1))\log x$. Let $\eta\downarrow0$ to get (3). This gives a genuine cost from the omitted tame component even under putative failure of the principal finiteness test for all but finitely many primes. It does not move a quadratic value into the principal branch.

Primary sources: [Tian–Yuan–Zhang, Thm 1.4 and Cor. 1.6](https://web.math.princeton.edu/~shouwu/publications/cn.pdf); [Cai–Shu–Tian, Thms. 1.5–1.6 and §3](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). The positive twist/spin theorem and its original Ouyang–Zhang and Burungale–Tian inputs are used exactly as proved in R81.


## Dependencies and review

The positive twist/spin input is [R81](R81-simultaneous-quadratic-tame-units-and-the-true-finite-direction-denominator-lower-bound.md). The actual fixed old elliptic map and every old test are [R59](R59-the-actual-common-quartic-fibres-on-the-two-fixed-curves.md); root reread its complete old-test section and (3), main blob 52cb8685af79aadabdd47a5148b9de45487f6851. The split-prime return to the original marked mother uses [R94's two horizontal arrows](R94-supplement-the-original-horizontal-arrows-and-all-split-annuli.md), commit 8c823ea7672fd40db3c0bc05f0d088d8812ab3f6. The denominator statement concerns the actual image of these operators, as in [R95](R95-the-global-physical-joint-image-lattice.md).

Root and independent global review checked the complete final manuscript d65b6178b2b39f42ee6968257dbd8a1213088a9a. Root read TYZ's published pages 722–724, including the proof of Corollary 1.6, and CST's published Theorem 1.6 with the local-variation proof on page 2553. The two Rédei ranks and fixed Legendre signs were independently computed. At 2 the extra character is unramified and has value one on 2 (equivalently p is a square in Q_2), so it is fully trivial there. The reduction of the actual character sum is zero before taking any multiple by a residue-field group order; this is what permits the uniform p-squared logarithm bound. The quadratic nonprincipal value is not the principal derivative, and this result does not settle the stated usual-Sha goal.

# R3662 — One Poincaré section and one cyclic isogeny norm for the entire first wild Rubin orbit of a fixed rank-two Fermat curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-poincare-section-and-one-cyclic-isogeny-norm-for-the-entire-first-wild-rubin-orbit-of-a-fixed-rank-two-fermat-curve.md)。以下保留全部证明正文。

# One Poincaré section and one cyclic isogeny norm for the entire first wild Rubin orbit of a fixed rank-two Fermat curve

Let $K=\mathbf Q(\omega)$, $O=\mathbf Z[\omega]$, $N=3\cdot19\cdot37$, and fix an algebraic differential and lattice $\Gamma=\Omega O$ on the original CM elliptic curve $E$ of conductor $27$. Fix $q=19$ or $37$, write $\nu=\nu_q$ for the rank-two Fermat marking, and $\eta=\nu^{-1}$ for its rank-zero companion. Use the physical Rubin quotient $\mathcal R=\mu_\nu/\mu_\eta$ with the common old Euler deletions and place of the [supersingular-disc comparison](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md). Let $p$ be sufficiently large and inert. We give a geometric presentation of **all** nontrivial pure wild characters of conductor $p^2$ at once. The tame character is trivial here; the toric group quotient is by rational scalars, exactly as in that Rubin comparison.

Set $P_2=\Omega/p^2$, $P_1=pP_2$, $C=\langle P_1\rangle$ of order $p$ and $\phi:E\to E'=E/C$. There are explicit algebraic meromorphic sections $S_\nu,S_\eta$ of one degree-zero line bundle on $E$, marked by $P_1$ using the multiplier convention below. For one generator $\chi$ of the pure wild character group and all $1\le j<p$,
$$
 \frac{S_\nu(jP_1)}{S_\eta(jP_1)}=c_{q,p}\,\mathcal R(\chi^{-j}).
                                                                    \tag{1}
$$
The left side is evaluated in **one common trivialization at each point**. The factor $c_{q,p}$ is a $p$-unit independent of $j$, allowing the fixed old period normalizations. In particular the denominator is nonzero. At $0$ the sections are regular, $S_\nu(0)=0$ and $S_\eta(0)\ne0$.

Moreover $N_\alpha(W)=\prod_{j=0}^{p-1}S_\alpha(W+jP_1)$ in the coordinates below is a genuine algebraic meromorphic **function** on the single $p$-isogenous CM neighbor $E'$. Define
$$
 B_\alpha=\left.\frac{\phi^*N_\alpha(W)}{S_\alpha(W)}\right|_{W=0}
          =\prod_{j=1}^{p-1}S_\alpha(jP_1).                           \tag{2}
$$
Evaluation in (2) takes the regular quotient before specializing and uses the indicated rigidification. In particular it covers the zero of the original section at $0$. The sections can be chosen nonidentically zero. With the original local normalization,
$$
 v_p(B_\nu/B_\eta)=(p-1)v_p(\mathcal R(\chi^{-1})).                   \tag{3}
$$
If this integer is less than four, the entire usual $p$-primary Tate–Shafarevich group of the fixed rank-two Fermat curve is finite. The formula also permits infinity. The geometric construction is independent of knowing the Rubin coefficients. It does not give the required upper bound in (3).

The [signed definite first-moment comparison](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md) already treats the native inert tower. The [fixed Hecke recurrence](../notes/2026-12-14-one-rational-integer-on-each-pure-wild-layer-recovers-the-original-quadratic-coefficient-through-the-weight-three-cm-hecke-recurrence.md) gives an integral group-ring treatment for the indicated Fermat rows. Here the finite Fourier transform is on the actual $p$-torsion translations of a $p^2$-division point. The dual point and all its different tame conjugates are determined; this places every primitive character on the same meromorphic section and gives the cyclic isogeny norm in (2).

## The exact first wild pairing and its lattice sum

For $u\in(O/p)^\times$ use a representative $\tilde u\in O$ of its Teichmüller lift modulo $p^2$. The wild subgroup consists of $1+px$, $x\in O/p$, and acts on $\tilde uP_2$ by translation by $xuP_1$. Choose the character
$$
       \chi(\tilde u(1+px))= e_p(xP_1,P_1),
$$
where the Weil pairing uses the orientation corresponding to the lattice pairing below. Its kernel on $x$ is precisely $\mathbf F_p$, because $P_1,\omega P_1$ form a basis of $E[p]$ and $e_p$ is perfect. This is therefore a primitive generator of the anticyclotomic pure wild character group, trivial on all rational units. For the fixed root of unity in this definition the correct dual point on the $u$-fiber is
$$
                 Q_u=[\bar u^{-1}]P_1=[(Nu)^{-1}]\,uP_1 .
$$
Indeed the adjoint of $[u]$ for the polarization is $[\bar u]$, whence $e_p(xuP_1,Q_u)=e_p(xP_1,P_1)$. In particular $Q_u$ belongs to the **same cyclic subgroup** as $uP_1$. All of this takes place on the complete tame deck $(O/p)^\times$, before dividing by any small tame subgroup.

For $a\in O/NO$ write $R_a=a\Omega/N$ and let $c_\alpha(a)$ be the old lattice test of the supersingular-disc comparison, extended by zero off units. Thus on ideals its combination with $1/\lambda$ gives $\overline{D\alpha((\lambda))}/N\lambda$; on the six associates the combined summand is unchanged. In particular $c_\alpha(-a)=-c_\alpha(a)$, and on multiplication by a rational integer prime to $N$ it acquires the same quadratic factor on both rows. Write $E_1^*(z)=K_1(z,0,1)$ for the periodically completed Eisenstein kernel on $\Gamma$ and set
$$
                 F_\alpha(Z)=\sum_{a\bmod N}c_\alpha(a)E_1^*(Z+R_a).
$$
The nonholomorphic linear terms cancel by oddness. Its poles are at the fixed old torsion translates and it is a meromorphic elliptic function. Put
$$
 Y_{\alpha,j}=\sum_{v\in(O/p^2)^\times}\chi(v)^j F_\alpha(vP_2).
$$
This last argument uses the point $vP_2$, so it is independent of the representatives. Combining the two congruence classes with the lattice denominator $Np^2$ proves
$$
 Y_{\alpha,j}=\frac{6Np^2}{\Omega}\,c_\alpha(p^{-2})\,\chi(N)^{-j}
           L_{Np}(\overline{D\alpha}\chi^j,1).                        \tag{4}
$$
Here rational old arguments are read modulo $N$ and $\chi(N)=1$. To check (4), write the resulting lattice numerator $\lambda\equiv Nv\bmod p^2$, $\lambda\equiv p^2a\bmod N$. Pull back the two characters, divide by the common complex lattice scale and count six generators of each ideal. Use analytic continuation from the convergent Eisenstein–Kronecker series with factor $|\lambda|^{-2s}$; the common scaling is its value at $s=0$. The old scalar is nonzero and the same for both rows. The even conductor exponent $2$ is in the positive signed interpolation formula; at every $j\ne0$ the same nonzero finite-character local period cancels in the quotient. This gives $Y_{\nu,j}/Y_{\eta,j}=c_{q,p}\mathcal R(\chi^{-j})$, with the sign of the inverse determined by the displayed convention. The reference measure is integral and a unit by the cited disc comparison, so all its character evaluations are nonzero.

## One common horizontal line and cancellation of every lift phase

For the lattice let $A=\operatorname{area}(\Gamma)/\pi$ and use $\langle z,w\rangle=\exp((z\bar w-w\bar z)/A)$. Write $K(z,w)=K_1(z,w,1)$ and let $\Theta(z,w)$ be the reduced Kronecker theta function. We use
$$
 K(z,w)=e^{-z\bar w/A}\Theta(z,w)
       =\langle w,z\rangle\, H(z,w),\qquad
 H(z,w)=e^{-w\bar z/A}\Theta(z,w).                                  \tag{5}
$$
The function $H$ is holomorphic-meromorphic in $w$, periodic in $z$, and has multiplier $\langle z,\gamma\rangle$ under $w\mapsto w+\gamma$ ($\gamma\in\Gamma$). Its expansion at $w=0$ for $z\notin\Gamma$ begins $1/w+E_1^*(z)$. These conventions, the algebraic rigidified theta translate $H(z,w)=\Theta_{z,0}(0,w)$ for torsion $z$, and its algebraic differential normalization are in [Bannai–Kobayashi, Theorems 1.13, 1.17 and 2.9–2.10](https://arxiv.org/pdf/math/0610163).

For each $u$ choose a nonzero $\beta_u\in O$ satisfying
$$
        \beta_u\equiv\overline{\tilde u}^{-1}\pmod {p^2},\qquad
                        \beta_u\equiv0\pmod{N}.                       \tag{6}
$$
Define $z_{u,a}=\tilde u\Omega/p+pR_a$ as a complex representative and set
$$
          S_\alpha(W)=\sum_{u\in(O/p)^\times}\sum_{a\bmod N}
                              c_\alpha(a)H(z_{u,a},\beta_u W).         \tag{7}
$$
All terms have the same multiplier $\langle P_1,\gamma\rangle$ under $W\mapsto W+\gamma$, since $\bar\beta_u z_{u,a}\equiv P_1\bmod\Gamma$ by (6). Hence the bundle is common even as an explicitly rigidified degree-zero bundle. Each summand is the algebraic torsion translate followed by an algebraic CM pullback. For an alternative check of the common algebraic frames, divide each pulled-back summand by one common nonzero section with the same multiplier. The quotients are elliptic, have algebraic divisors by the Kronecker divisor and (6), and have algebraic Laurent expansions at $0$ under the chosen invariant differential. This fixes their possible constants algebraically.

For all $j$ the character pairing in (5) at $(z_{u,a},j\beta_u P_1)$ is precisely one. Indeed for lattice coordinates in the integral basis $(1,\omega)$ the two alternating determinants divided by $p^2$ and $N$ are, up to the common orientation,
$$
       j\det(\beta_u,\tilde u)/p^2,\qquad j\det(\beta_u,a)/N .
$$
Both are integers: $\beta_u\equiv\tilde u/(N_{K/\mathbf Q}\tilde u)\bmod p^2$, and $\beta_u\equiv0\bmod N$. The determinant assertion only requires proportionality of $\beta_u$ and $\tilde u$ modulo $p^2$, together with $\bar\beta_u u=1\bmod p$. A choice of lifts modulo $p$ alone can change the separate summands by different $p$-th roots of unity.

For any nonzero $Q\in E[p]$, collecting lattice cosets in the complete Fourier transform of $E_1^*$ gives
$$
        \sum_{T\in E[p]}e_p(T,Q)E_1^*(X+T)=p\,K(pX,Q).              \tag{8}
$$
On the right use the actual representative $pX$ obtained by multiplying the representative of $X$ by $p$; changing $X$ by a period leaves the expression unchanged because $pQ=0$. For example write $T=b/p$ with $b\in\Gamma/p\Gamma$, and fix $e_p(T,Q)=\langle b,Q\rangle$. After continuation the denominator on the right is $pX+\gamma$ for $\gamma\in\Gamma$, with numerator $\langle\gamma,Q\rangle$, which proves the stated factor and sign. Period changes of the representative of $Q$ have no effect. Applying (8) to $X=\tilde uP_2+R_a$ and $Q=jQ_u$, and using the individually trivial phases in (5), gives $Y_{\alpha,j}=pS_\alpha(jP_1)$ for every $j\ne0$. This proves (1) with the complete old and tame sums in their original order.

At $W=0$ the residue in (7) vanishes for each $u$ since $\sum c_\alpha=0$. The remaining constant is $\sum_{u,a}c_\alpha(a)E_1^*(uP_1+pR_a)$. The distribution relation for the trivial character, removing the zero point, gives the old sum of $pE_1^*(p^2R_a)-E_1^*(pR_a)$. Both terms reduce to fixed multiples of the original untwisted old sum, which gives $L_N(\overline{D\alpha},1)$. Their combined scalar is nonzero since the first has absolute value $p$ and the second absolute value one before subtracting. This proves the assertion at the origin, independently of the higher coefficients.

## Isogeny norm, nonzero sections and size of the presentation

The finite product defining $N_\alpha$ has period lattice $\Gamma+\mathbf ZP_1$. A shift by $\gamma\in\Gamma$ has total multiplier $\langle pP_1,\gamma\rangle=1$. A shift by $P_1$ permutes the factors and its single end multiplier is $\langle P_1,pP_1\rangle=1$. This gives the ordinary meromorphic function on $E'$, with an algebraic trivialization of the norm line. For example its algebraicity also follows by the torsion-translation construction of Bannai–Kobayashi: translating from $W$ to $W+jP_1$ in each pulled-back summand introduces only the pairing $\langle j\beta_uP_1,z_{u,a}\rangle$, which was checked to be one, in its expansion in the common flat frame. Thus the resulting elliptic norm has algebraic divisor and algebraic Laurent coefficients. Equation (2) follows by cancellation in the local meromorphic function field.

For clarity the $\beta_u$ may be chosen to ensure that both sections are nonzero as functions without any assumption on their $p$-torsion values. Fix one auxiliary rational prime $s\nmid Np$ and one index $u_0$. Impose $\beta_{u_0}\equiv0\bmod s$ and $\beta_u\equiv1\bmod s$ for the other $u$. Choose $\gamma\in O$ with nonzero additive Fourier transform of $a\mapsto c_\alpha(a)$ at the frequency specified by $p\gamma\bmod N$ (such a frequency exists by inversion on $O/N$), and ensure $\gamma$ is prime to $s$ by CRT. At $W=\Omega\gamma/\beta_{u_0}$ only the $u_0$ row can have a pole, since this point has nontrivial $s$-part. Its residue is the indicated nonzero Fourier coefficient times a common nonzero phase and $1/\beta_{u_0}$, by the flat multiplier at $\Omega\gamma$. This works separately for each marking with the same choices of $\beta_u$. In particular the quotient in (2) is always defined by a nonzero section germ. Taking the $\beta_u$ in a fixed fundamental box modulo $Np^2s$ shows that the pole degree of each $S_\alpha$ is $O_N(p^6)$: each row has at worst the simple poles of $\ker[\beta_u]$, of cardinality $N_{K/\mathbf Q}\beta_u=O_N(p^4)$. A smaller bound $O_N(p^5\log p)$ is available with the weaker congruences immediately following (6). For a line $C_0\subset O/p$ let $L_{C_0}$ be its inverse image in $O$, an index-$p$ plane lattice. For each $u$ on this line, two solutions to the weaker conditions differ by $pL_{C_0}$: write the difference as $p v$ and reduce its determinant with $\tilde u$ modulo $p^2$. After the fixed old and auxiliary congruences the difference lattice is $pNs L_{C_0}$. Each coset therefore has a representative of size $O_N(p^2/\lambda_1(L_{C_0}))$, by planar lattice reduction and $\lambda_1\lambda_2\asymp p$. The nonzero lower bound modulo $p$ keeps the representative nonzero. Every line has $\lambda_1\ll\sqrt p$, and the number with $\lambda_1\le t$ is $O(t^2)$ on this range: a shortest nonzero lattice vector reduces to one nonzero class on just one line. Dyadic summation gives $\sum_{C_0}\lambda_1^{-2}=O(\log p)$. Summing norms of representatives over the $p-1$ choices on each line proves the improved bound. The pole degree of the isogeny norm is no greater than that of the original section by pushforward of divisors.

Finally the integral measure and the unramified local coefficient normalization imply that all nonzero first wild characters have the same valuation of $\mathcal R$ there: the $p$-th roots of unity are totally ramified and all primitive characters are conjugate. Equivalently work in the maximal unramified coefficient field of the local CM module before adjoining the primitive $p$-th root, as in the common quotient of the disc comparison. This proves (3). If the usual group has positive excess corank, the original Rubin order is at least four in these two rank-two families by the signed comparison. At a first wild character the parameter has valuation $1/(p-1)$ and the remaining bounded power series is integral, so (3) is at least four. Formula (3) is an exact algebraic norm test for that implication. The pole-degree bound concerns the function, and supplies no absolute estimate of the normalized value $B_\nu/B_\eta$.

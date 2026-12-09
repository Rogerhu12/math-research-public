# R1507 — 固定有理导数数列与完整通常Selmer群的非中心临界值上界

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# A fixed derivative sequence and a noncentral critical-value bound for the curve with coefficient 225

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $\omega=dx/(2y)$. Use the uniformization $dz=\omega$, $\Lambda=\Omega\mathcal O_K$, $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi$. Choose $\Omega$ purely imaginary, as is possible for this model. The finite character of the arithmetic Grossencharacter $\psi$ on $(\mathcal O_K/90)^\times$ is $\eta$, so $\psi((c))=c\eta(c)$. The subgroup $\ker\eta$ acts on the point $\Omega/90$ and its full orbit $\mathcal A$ consists of 648 points. We use the same primitive conductor $(90)$ and differential as in [the fixed central-value sequence](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md). Every ideal coprime to this conductor has a unique generator with residue in $\ker\eta$, namely its value under $\psi$.

Here $p>11$ is an inert prime, $q=p^2$, and
$$
 b=(p+1)/6,\qquad a_p=\binom{(p-1)/2}{b}225^b,\qquad
 u=-a_p/(p+1)\in\mathbf Z_p^\times .
$$
The binomial $a_p$ has the normalization of the horizontal coefficient formula. The trace of Frobenius at this prime vanishes. For $j\ge1$ define
$$
 V_{p,j}=\left(\frac p{u A_\Lambda}\right)^j
 \left(\frac{90}{\Omega}\right)^{pj+1}
 \left(\frac{\bar\Omega}{90}\right)^j
 L^{(90)}(\bar\psi^{(p+1)j+1},pj+1). \tag{1}
$$
The normalization in (1) includes the primitive orbit with no sum over the six generators of an ideal. The values belong to $K^\times$. We show
$$
 2a+\log_p\#\Sha(E/\mathbf Q)[p^a]\ \le\ v_p(V_{p,j})
 \quad\text{whenever }a\ge1,\ j\ge1,\ p^{a-1}\mid j .                 \tag{2}
$$
In particular there is a sequence $J_m\in\mathbf Z[1/30]$, indexed by $m\equiv5\bmod6$ and independent of $p$, such that
$$
 v_p(V_{p,1})=v_p(J_p),\qquad
 v_p(J_p)\le3\ \Longrightarrow\ \Sha(E/\mathbf Q)[p^\infty]=0.       \tag{3}
$$
Proof of (2) adapts the argument of Manvir Jaswal, December 9, 2026, §§6.1–6.3. His Theorem 1.6 and §9 cover the finite tame theta element for this field. His Theorem 1.2 and Theorem 1.5(ii) state the nontame critical-value bound for quartic twists with CM by $\mathbf Z[i]$. We supply the parameter, norm and finite-character modifications needed for the sextic curve. [Author's preprint, §§6 and 9](https://hexagonmath.org/pdf/2612.00903v1#page=36).

## The sixfold parameter and the integral singular coefficient

Write $w=x^{-1/2}$ in the branch $w=z+O(z^2)$, so $y=-w^{-3}\sqrt{1+225w^6}$. Its logarithm is
$$
 z(w)=\sum_{k\ge0} b_k w^{6k+1},\qquad
 b_k=\binom{2k}{k}\frac{(-225/4)^k}{6k+1}.                          \tag{4}
$$
The ratio of $w$ to the integral parameter $-x/y$ is a unit series over $\mathbf Z_p$. If $e=v_p(6k+1)$, the low $e$ base-$p$ digits of $k$ are those of $-1/6$, beginning with $(5p-1)/6,(p-5)/6$ and repeating. This follows by multiplying the two-digit integer $(p^2-1)/6$ by $1/(1-p^2)$. Therefore doubling $k$ has at least $\lceil e/2\rceil$ carries, and $v_p(b_k)\ge-\lfloor e/2\rfloor\ge-6k/(q-1)$. Scaling $w$ by an element of valuation $s>1/(q-1)$, inverting a series congruent to the identity and then letting $s$ decrease to $1/(q-1)$ proves that $w(z)/z-1$ has integral Gauss norm at radius parameter $1/(q-1)$. The support consists of strictly positive multiples of six.

Let $\sigma(z)$ be the Weierstrass sigma function of $\Lambda$, normalized by $\sigma'(0)=1$. Set $g(z)=\log(\sigma(z)/w(z))=\sum_{d>0}g_dz^d$. The coefficient of $z^{p-1}$ in $\wp(z)=w(z)^{-2}$ is, by Lagrange inversion,
$$
 -\frac2{p-1}[w^{p+1}](z(w)/w)^{1-p}\equiv 2 b_{(p+1)/6}\equiv a_p\pmod p .
$$
For the first congruence the coefficients below degree $p+2$ are integral and the $p$th power is one through that degree modulo $p$. For the second use $p+2\equiv2$ and $\binom{-1/2}{b}=(-1/4)^b\binom{2b}{b}\equiv\binom{(p-1)/2}{b}$. Twice differentiating $\log(\sigma(z)/z)$ now shows $g_{p+1}-u/p$ integral. The correction $\log(w(z)/z)$ is integral up through degree $p+1$: only products of fewer than $p$ terms occur and (4) is integral in this range.

Here are the other denominator estimates. Only $6\mid d$ can occur. For a real $s$ let the Gauss valuation of $\sum f_dz^d$ be $\inf_d(v_p(f_d)+sd)$. At $s=1/(q-1)$ the series $k=w(z)/z-1$, $zk'$, $z^2k''$ are integral, as are $(1+k)^{-1}$ and
$$
 z^2 g''=1-(1+k)^{-2}
       -\frac{z^2k''(1+k)-(zk')^2}{(1+k)^2}.
$$
Consequently $v_p(g_d)\ge-\lfloor d/(q-1)\rfloor-v_p(d(d-1))$. For $d\ne p+1$ this is at least $-(d-4)/(4(p-1))$. Indeed for $v_p(d(d-1))=0$ the inequality holds as soon as $\lfloor d/(q-1)\rfloor\ge1$, and otherwise $d\ge6$. For valuation one, $6\mid d$, $p\equiv-1\bmod6$ and $d\ne p+1$ imply $d\ge6p$. For valuation two, $d\ge5p^2+1$. If this valuation is $a\ge3$, then $d>p^a$ and $p^a(p-3)\ge4a(p^2-1)+4(p+1)$ for $p>11$, as follows at $a=3$ and by induction. These inequalities also cover the case $\lfloor d/(q-1)\rfloor>0$ in the valuation-one and valuation-two cases: when $d\ge q-1$, it suffices that $d(p-3)\ge4a(p^2-1)+4(p+1)$, which holds for $a=1$ and $p>11$ and for $a=2$, $d\ge5p^2+1$.

For nonzero prime-to-$p$ torsion $Q$ choose a logarithm $z_Q$ over $\mathbf C$, and form
$$
 K_Q(z_1,z_2)=
  \exp(-\bar z_Qz_2/A_\Lambda)
  \frac{\sigma(z_Q+z_1+z_2)}{\sigma(z_Q+z_1)\sigma(z_2)} .
$$
The translation quasi-period of $\zeta$ is $\bar\lambda/A_\Lambda$ for $\lambda\in\Lambda$, by its transformation under $\mu_6$ and the Legendre relation. Thus $E_1^*(z)=\zeta(z)-\bar z/A_\Lambda$. If $NQ=0$, the function $K_Q(0,z)^N$ is rational with divisor $N[-Q]-N[O]$ and leading term $w^{-N}$. At a good place above $p$, the two sections have disjoint reductions. Hence $wK_Q(0,z(w))$ is an integral unit power series with constant one there: take the unique $N$th root, using $p\nmid N$. This proves the integrality of $E_1^*(Q)$ as well. The fixed form and torsion have good models away from $2,3,5$ when $Q\in\mathcal A$.

Put $s=1/(4(p-1))$. The series
$$
 K_Q^\circ=z_2K_Q(z_1,z_2)
 \exp\left(-\frac up (z_1^p z_2+z_1z_2^p)\right)
$$
has nonnegative Gauss valuation at $(s,s)$. To see this, express it as the product of the ratio of the two preceding integral unit series at $w(z_1+z_2)$ and $w(z_1)$, the unit $z_2/w(z_2)$, and the exponential of
$$
 g(z_1+z_2)-g(z_1)-g(z_2)-\frac up(z_1^p z_2+z_1z_2^p).
$$
The preceding estimates give the exponent Gauss valuation at least $1/(p-1)$. In total degree $p+1$, the only binomial coefficients of mixed terms prime to $p$ are at $(p,1)$ and $(1,p)$; at both the polar part has been subtracted. The factorial bound now proves the assertion.

Define for $j\ge0$
$$
 R_j(Q)=j!(p/u)^j[z_1^{pj}z_2^{j+1}]\,z_2K_Q(z_1,z_2).
$$
These values are universal rational polynomials over $\mathbf Q$ in $x(Q),y(Q),E_1^*(Q)$ for fixed $j,p$. This follows by differentiating $\log(\sigma(z_Q+z_1+z_2)/\sigma(z_Q+z_1))$ and using $\zeta'=-\wp$ and the equation of $E$. The polynomial depends on the two invariants $g_2=0$, $g_3=-900$ of this curve. The preceding estimate implies
$$
 R_j(Q)-R_0(Q)\in pj\mathcal O,\qquad R_0(Q)=E_1^*(Q),              \tag{5}
$$
where $\mathcal O$ can be taken to be the integers of the unramified extension above $p$ generated by $Q$. Indeed the expansion after reintroducing the exponential is the sum over $l,h\ge0$, $pl\ge h$, $l+1\ge ph$, of
$$
 (j)_l(p/u)^{l-h}[z_1^{pl-h}z_2^{l-ph+1}]K_Q^\circ/h! .
$$
The $l=h=0$ term gives $R_0$. For $l\ge1$ the coefficient after $(j)_l$ has valuation at least
$(l-h)(1-(p+1)/(4(p-1)))-1/(4(p-1))-v_p(h!)$.
This is positive for $h=0$; for $h>0$ use $l-h\ge(p-1)h-1$. The valuation is integral, and $(j)_l$ is divisible by $j$. This proves (5).

The Eisenstein–Kronecker expansion now gives the unambiguous absolutely convergent series
$$
 R_j(Q)=(p/(u A_\Lambda))^j
 \sum_{\lambda\in\Lambda}
 \frac{(\bar z_Q+\bar\lambda)^j}{(z_Q+\lambda)^{pj+1}},\qquad j\ge1 .
$$
Every primary generator of an ideal prime to 90 occurs once on summing over $\mathcal A$. This yields $\sum_{A\in\mathcal A}R_j(A)=V_{p,j}$ with exactly (1). Absolute convergence of the Hecke Euler product holds, since after making the Hecke character unitary its argument is $((p-1)j+1)/2>1$. Thus $V_{p,j}\ne0$ for every $j\ge1$. Its algebraicity over $K$ follows from the polynomial expression, functoriality of the prime-to-$p$ algebraic markings and their stable orbit. [Bannai and Kobayashi, Theorem 1.17](https://arxiv.org/abs/math/0610163).

## The local functional and the two-variable Euler system

Write $\mathcal O=\mathcal O_{K_p}$, and let $W$ be the completed integers of its maximal unramified extension. Put $\mathcal T=(-p)^{-1}\operatorname{Tr}_{[-p]}$ on $W[[w]]$. It preserves that ring, since $[-p]w=w^q\bmod p$ and the trace for the purely inseparable extension of the residue power-series fields is zero. Its period-$k$ submodule consists of $G$ with $\mathcal T^kG=G$. Unit multiplication $[v]$, $v\in\mathcal O^\times$, commutes with $\mathcal T$. Use the full tame average $e_\Delta=(q-1)^{-1}\sum_{v\in\mu_{q-1}}[v]^*$.

The sixfold average of $E_1^*(z_Q+z)$ in its second argument equals the rational function
$$
 \mathcal Z_Q(P)=E_1^*(Q)-\frac{x(Q)^2 y(Q)}{x(P)^3-x(Q)^3}
   = E_1^*(Q)-\sum_{m\ge1} x(Q)^{3m-1}y(Q)\,w^{6m}.                 \tag{6}
$$
Indeed, the addition law for $\zeta$ applies to $E_1^*$ since their difference is real-linear. Pairing arguments $+v z,-v z$ cancels every $y(P)$ term and the two values of $E_1^*(v z)$. Averaging the remaining three simple fractions gives (6). Distribution on lattices gives $\mathcal T\mathcal Z_Q=\mathcal Z_{[-p]Q}$ and, for an integral $\alpha$ prime to $p$, $\mathcal Z_Q\circ[\alpha]=\alpha^{-1}\sum_{\alpha Q'=Q}\mathcal Z_{Q'}$. The first formula places each $\mathcal Z_Q$ in the periodic submodule.

We give details extending the interpolating functional in Lemma 6.3 of the preprint. Let $\mathcal B$ be the $p$-adic completion of $W[x,y]/(y^2-x^3-225)$, and let $\mathcal B^-$ be its submodule where $[v]^*$ acts by $v^{-1}$ for $v\in\mu_6$. It consists of the sums $\phi=\sum_{m\ge1}d_m x^{3m-1}y$ with $d_m\to0$. This is the character $v^{-1}$ because $x,y$ transform by $v^{-2},v^{-3}$. For $\phi\in\mathcal B^-$ pair it with $G\in W[[w]]$ by
$$
 [\phi,G]=-\sum_{m\ge1}d_m[w^{6m}]G.
$$
In particular $[\phi,\mathcal Z_Q]=\phi(Q)$. Two separation facts follow from (6). First, an element of $\mathcal B[1/p]$ taking integral values at all nonzero prime-to-$p$ torsion points lies in $\mathcal B$. These points reduce to all affine points of the special fiber, which is reduced and supersingular. Second, a linear functional on $W[[w^6]]$ modulo $p^h$ vanishing on a power of $w$, on $1$ and on every $\mathcal Z_Q$ is zero. Otherwise pass to a nonzero linear functional modulo $p$ by dividing by the common power of $p$ in its coefficients; (6) gives a nonzero polynomial in the independent monomials $x^{3m-1}y$ vanishing on all affine points.

For fixed $j$, let $P_j(x,y,Z)$ be the rational polynomial expressing $R_j$, with denominators of valuation bounded by $b_j'$. The elliptic function
$\rho_k(z)=E_1^*((-p)^kz)-(-p)^kE_1^*(z)$ is rational and regular outside $E[p^k]$. Substitute $x\circ[-p]^k,y\circ[-p]^k,\rho_k$ in $P_j$ and project onto character $v^{-1}$ by $\frac16\sum_{v\in\mu_6}v[v]^*$. Denote the result by $\phi_k$. It belongs to $\mathcal B[1/p]$: all its possible nonzero poles reduce to the origin, so their $x$-coordinate denominator polynomials are units times powers of $p$ in the affine completion. On prime-to-$p$ torsion it is congruent to $R_j([-p]^kQ)$ modulo $p^{k-b_j'}$. Indeed, $E_1^*(Q)$ is integral and $R_j(vQ)=v^{-(p+1)j-1}R_j(Q)=v^{-1}R_j(Q)$. Consequently $\phi_k\in\mathcal B^-$ for $k\ge b_j'$. The functionals $\ell_{j,k}=[\phi_k,\cdot]$ satisfy
$\ell_{j,k+1}\equiv\ell_{j,k}\circ\mathcal T\bmod p^{k-b_j'}$. This holds on $1$ and every $\mathcal Z_Q$, by (6) and its distribution formula. It holds on a sufficiently high power of $w$ because
$$
 \mathcal T(w^{qa}W[[w]])\subseteq p^vW[[w]]+w^{a-v+1}W[[w]]
$$
for $a\ge v\ge1$, by expanding $w^{qa}=([-p](w)-ph(w))^a$. Both functionals vanish on the other five tame characters, and separation proves the congruence on the remaining one. Taking $k\to\infty$ along multiples of a period defines a $W$-linear $\ell_j$ on all periodic series, descending to $\mathcal O$ for series over $\mathcal O$. It satisfies
$$
 \ell_j(\mathcal Z_Q)=R_j(Q),\quad
 \ell_j(G\circ[v])=(v^p/\bar v)^j\ell_j(G),\quad
 \ell_j-\ell_0\in pj\,\operatorname{Hom}_W(W[[w]]^{\rm per},W),
 \quad \ell_0(G)=G(0).                                               \tag{7}
$$
For the equivariance first use an integral $\alpha$ prime to $p$. Summing the absolutely convergent series over $[\alpha]Q'=Q$ multiplies $R_j(Q)$ by $\alpha^{pj+1}/\bar\alpha^j$; for $j=0$ use the Eisenstein distribution. The formulas for $\mathcal Z_Q$ and separation thus give equivariance on all periodic series. Approximation of $v$ by such $\alpha$ preserves the formula because $[p^n](w)\in(p,w)^{n+1}$ and the finite approximating functionals see only finitely many coefficients modulo a fixed power of $p$. For $j=0$, the function at finite level is $\rho_k$; its functional equals $G\mapsto(\mathcal T^kG)(0)-(-p)^kG(0)$ by the same separation. Finally (5) at all $[-p]^kQ$ puts $(\phi_k^{(j)}-\phi_k^{(0)})/(pj)$ in $\mathcal B^-$ for $k$ sufficiently large. Passing to limits proves the divisibility in (7). In particular $\ell_j(e_\Delta G)=\ell_j(G)$, since $v^p=\bar v$ for tame $v$.

Use the two-variable principal-unit CM tower $K_\infty/K$, with group $1+p\mathcal O$, and take the inert rational smoothing prime $\beta=11$. Its Grossencharacter value is $\psi((11))=-11$. The exact Robert distribution compares it with the fixed $(7)$ smoothing by the operators $121+11[\tau_{11}]$ and $49-7[\tau_7]$, each of unit augmentation for $p>11$. Thus this change preserves the valuation at every character of the pro-$p$ group. Formula (1) retains its original normalization.

For completeness, in the local Coleman description of Proposition 6.4 use $\kappa(P)=\prod_{A\in\mathcal A}{}_\beta\theta(A-P)^{-1}$. The primitive marks at level $p^{n+1}$ have old component $p^{-n-1}\mathcal A=(-1)^{n+1}\mathcal A$, because $\eta(-p)=1$; evenness of the Robert function gives exactly the displayed Coleman product for the compatible $[-p]$-basis, up to its constant Teichmüller unit. By the CM action and the full old conductor the norm over the old extension runs over the entire orbit $\mathcal A$. In the normalized BKO logarithmic derivative its average over the six global units equals
$$
 S_\beta\!\left(\sum_{A\in\mathcal A}\mathcal Z_A\right),
 \qquad S_\beta G=\beta^2G+\beta\,G\circ[-\beta].
$$
Indeed $D\log{}_\beta\theta=\beta^2 E_1^*(z)-\beta E_1^*(\beta z)$ and $\beta\mathcal A=-\mathcal A$. The map $S_\beta$ is injective on tame-invariant series, since its scalars in the logarithm coordinate are $\beta^2+\beta^{k+1}$ for $q-1\mid k$. They are nonzero in characteristic zero. Corestriction to the principal-unit tower multiplies by $(q-1)e_\Delta$ in this model; the integral Betti/Weil identification multiplies by a unit. A change of Lubin–Tate basis by $b_0\in\mathcal O^\times$ acts on these series by $[b_0^{-1}]$. Formula (7) multiplies the resulting value by the unit $(\bar b_0/b_0^p)^j$. It follows that applying the integral functional to the original global class gives $V_{p,j}$ or its conjugate times a $p$-unit, with valuations in either case equal. Every old sum has used all 648 primary marks. Equivalently the finite-character sum over all units modulo 90 has six times that value; its factor of six is invertible. The direct proof with the smoothed class just retains the unit eigenvalue $\beta^2+\beta((-\beta)^p/(-\beta))^j$ of $S_\beta$ in (7).

We spell out the determinant step. Under the conjugate-linear Tate-module identification of the BKO logarithmic derivative, the character of the global group becomes $\vartheta(v)=\bar v^p/v$. It takes values in $1+p\mathcal O$. If $p^{a-1}\mid j$, its $j$th power is one modulo $p^a$. For any $e\ge a$, let $F$ be the field cut out modulo $p^e$ by $\vartheta^j$, and $R=(\mathcal O/p^e)[\operatorname{Gal}(F/K)]$. The unrestricted local Iwasawa module is free of rank two and specializes isomorphically to the free rank-two local cohomology over $R$, by BKO and local duality as in the proof of Proposition 6.4. Thus the reduction of (7), after the indicated conjugation, lifts to an $R$-linear local row $\varrho$. Its specialization at $\vartheta^j$ sends the localized global class to the above unit times $V_{p,j}$ modulo $p^e$. At the augmentation modulo $p^a$ the row has precisely finite Kummer kernel. In fact (7) identifies it there with the BKO bottom-coordinate map given by constant term; the integral finite line and complementary primitive quotient are those in [the local quadratic derivative](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md). Equivalently the sum of logarithmic derivatives at the nonzero $p$-torsion points equals $-(p+1)$ times the constant term, a unit multiple, since the normalized $[-p]$-trace fixes the Coleman series. This is the weight-zero calculation of Proposition 6.4. The Kummer kernel specializes integrally since $E(K_p)[p]=0$.

We give the integral determinant argument for this particular lattice. Write $T=T_pE$, free of rank one over $\mathcal O$, $k=\mathcal O/p$, and $S=\{\infty,\,v\mid 2\cdot3\cdot5\cdot11\cdot p\}$. Take the compositum $\mathscr K$ of $K_\infty$ and the maximal $p$-parts of the ray fields of each prime conductor $v\notin S$. On its finite subextensions take the norm-compatible Kummer classes of the $(11)$-smoothed elliptic units with full conductor $90$, twisted by $\chi=\bar\psi_p^{-1}$ through $\mathbf Z_p(1)\otimes\mathcal O(\chi)=T$. All the auxiliary moduli are coprime to the smoothing. The norm relation for introducing $v$ has factor $1-\bar\psi(v)^{-1}[\mathrm{Fr}_v]^{-1}$: the untwisted distribution has $1-[\mathrm{Fr}_v]^{-1}$ and moving this group action across the twisting generator introduces $\chi(\mathrm{Fr}_v)$. With arithmetic Frobenius this is the polynomial of $T^*(1)$ evaluated at $[\mathrm{Fr}_v]^{-1}$ in Kataoka–Sano, Definition 2.2. At a prime already in the modulus there is only norm compatibility. Projection to subfields uses corestriction (use the product of the actual new ramified primes in the auxiliary modulus). This gives an integral rank-one Euler system. One can equivalently divide throughout by the smoothing operator, whose augmentation is $132$. The elliptic-unit norm and Shapiro twisting constructions are [Johnson-Leung–Kings, Proposition 3.3, Definition 3.5 and Lemma 3.7](https://arxiv.org/pdf/0804.2828) and [Burungale–Flach, §§3.2 and 4.1](https://arxiv.org/pdf/2206.09874).

We apply [Kataoka–Sano, Theorem 3.20, Definitions 2.2 and 3.18, and (3.4.1)](https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199) with $\Sigma=\varnothing$, basic rank one (one complex place and a rank-one CM lattice), and $p>11$. The auxiliary ray extensions required in Theorem 3.17 are contained in $\mathscr K$ by construction. Theorem 3.20 omits the weak Leopoldt hypothesis 3.1. Here are the other hypotheses at every finite $p$-layer.

* At each prime above $2,3,5$ the finite part of the primitive character of conductor $(90)$ acts nontrivially on inertia by a sixth root of unity. For $p>11$ its difference from $1$ is a unit. At $p$ Lubin–Tate inertia acts on $T/p$ by $k^\times$. At $11$ Frobenius is $-11$, with $-12$ a unit. The Weil dual has the conjugate residual action. These local invariants remain zero over finite Galois $p$-extensions since the original residual image has order prime to $p$. In particular $H^0(F,T/p)=H^0(F,(T/p)^\vee(1))=0$ at every layer $F$, and no nonzero invariant occurs in the dual $p$-divisible module at these finite places. The long exact sequence of multiplication by $p$ makes $H^1(\mathcal O_{F,S(F)},T)$ torsion-free, hence free over the DVR $\mathcal O$. This proves Hypotheses 2.3, 3.12 and 3.13.
* Hypothesis 3.14(i) holds because $T/p$ is a line over $k$. For (ii) take $\tau=1$ on the rank-one induced module $U$ over the finite coefficient group ring. For (iii), at precision $p^m$ and any layer $F'$ of the tower, the field $F'K(E[p^m])$ is abelian over $K$. It contains $\mu_{p^m}$, the $p^m$th roots of the six global units, and the Hilbert $p$-class field (which is $K$). In the induced rank-one coefficient module with inverse group action, the kernel cuts out this compositum: if a scalar times the basis group element $[g]^{-1}$ acts as $1$, then $[g]=1$ and the scalar is $1$. Choose an inertia element at a prime over $2$ acting by a nontrivial $\zeta\in\mu_6$ on $T$. It fixes $F'$ and $\mu_{p^m}$, so is central and acts on $U$ and $U^\vee(1)$ by $\zeta$ and its inverse (up to conjugating the coefficient identification). Its action on the group cohomology is also the identity by inner conjugation. Since $\zeta-1$ is a unit, both groups in 3.14(iii) vanish. Finally $|\psi(v)|=(Nv)^{1/2}>1$ for $v\notin S$. Thus $\mathrm{Fr}_v^{p^k}-1$ is injective on $T$ for all $k\ge0$, as required in 3.16.

Let $F,R,e$ and $\varrho$ be as above and give $U=T\otimes_{\mathcal O}R$ the diagonal action with $g$ acting by $[g|_F]^{-1}$ on the group ring. Put $C_R=R\Gamma(\mathcal O_{K,S},U)$. Theorem 3.20 says that the tower class comes from the inverse determinant, and its finite projection $c_F\bmod p^e$ does also. Indeed inverse determinants and the rank-one determinant map specialize to finite quotients as in [Kataoka, Definitions 3.1–3.2 and Propositions 3.3–3.4](https://doi.org/10.18910/87486). One can first take a layer of $K_\infty$ containing $F$ and then its quotient $R$: the map on the finite free complex specializes its coefficients and its maximal minors, and Shapiro sends the class to the corestriction to $F$. Equivalently take the base layer $L=F$ in the finite-level diagram (3.4.1) of Kataoka–Sano. Only membership in the image of the determinant is needed.

Here is an explicit matrix without auxiliary singular rows. The global and local continuous cochain complexes of these finite free coefficient representations are perfect and commute with derived change of coefficients (the same Shapiro base change as in Kataoka–Sano, §3.4; see also [Nekovář, *Selmer complexes*, §§4.2, 8.4](https://www.numdam.org/item/AST_2006__310__R1_0/)). At the residual field of the local ring $R$, the global complex has cohomology only in degrees one and two, by the verified invariant vanishing and odd-$p$ cohomological dimension two. Its Euler characteristic gives $\dim_k H^1-\dim_k H^2=1$. A minimal finite free representative of $C_R$ is consequently
$$
  R^{d+1}\xrightarrow{D}R^d
$$
in degrees one and two, including the possibility $d=0$. At the study place local duality and the Euler characteristic give only $H^1$, of dimension two over $k$, so the local complex is $R^2[-1]$. A chain representative of restriction has degree-one matrix $L:R^{d+1}\to R^2$. Write $\theta=\varrho L$ and $M=\binom{D}{\theta}$. For $0\le i\le d$ let $D_{\widehat i}$ omit column $i$. By Kataoka, Proposition 3.4, the basic class has coordinates $c_i=b(-1)^i\det D_{\widehat i}$ for a single $b\in R$. Expanding the last row gives
$$
       \varrho(\operatorname{loc}_p c_F)=(-1)^d b\,\det M .
$$
A change of chain lift for $L$ adds a multiple of $D$ to the last row, preserving this identity. In particular there is no division by $b$.

Under $\operatorname{aug}_a:R\to \mathcal O/p^a$, the kernel of $D_a$ is exactly $H^1(\mathcal O_{K,S},E[p^a])$ by the same free complex. The last row on that kernel is the finite Kummer condition proved above. At the other finite places of $S$, both local invariant groups vanish by the residual calculation, devissage and duality, and $H^1$ vanishes by the non-$p$ local Euler characteristic. Outside $S$ the integral Kummer condition for good reduction equals the unramified condition. Thus $\ker M_a=\operatorname{Sel}_{p^a}(E/K)$. As $M_a$ is square over the finite ring, the lengths of its cokernel and kernel agree. Let the elementary divisors have truncated valuations $b_i\in[0,a]$, where a zero has $b_i=a$. At the character evaluation $R\to\mathcal O/p^e$, $M$ reduces to this same $M_a$ modulo $p^a$. Lifting the invertible Smith row and column operations shows the resulting $i$th row is divisible by $p^{b_i}$. Consequently the character value of the determinant, and then of the localized Euler system class, belongs to $p^{\min(e,\sum b_i)}(\mathcal O/p^e)$. The minus-three twist is rationally 3-isogenous to $E$, and restriction/corestriction split the quadratic eigenspaces for $p>3$. The usual Kummer sequence therefore gives
$$
 \operatorname{length}_{\mathcal O}\operatorname{Sel}_{p^a}(E/K)
     =2a+\log_p\#\Sha(E/\mathbf Q)[p^a].
$$
Here the Mordell–Weil group over $K$ has rank two over $\mathcal O_K$ and each finite $\mathcal O$-module of length one has $p^2$ elements. Taking $e$ beyond the finite valuation of (1) proves (2). This argument uses the actual Euler-system determinant before specialization. The analytic congruence (5) alone yields only the one factor $pj$. [Jaswal, Lemma 3.3, Proposition 6.4, §§6.3 and 9.3](https://hexagonmath.org/pdf/2612.00903v1#page=44).

## A sequence with a fixed algebraic recurrence

Work in the rational algebra $\mathbf Q[x,y,Z]/(y^2-x^3-225)$ with derivation
$$
 D x=2y,\qquad D y=3x^2,\qquad D Z=-x .
$$
For positive $m\equiv5\bmod6$ put
$$
 J_m=\frac1\delta\sum_{A\in\mathcal A}
        D^m(Z^2-x)\big|_{(x(A),y(A),E_1^*(A))}.                    \tag{8}
$$
These numbers lie in $\mathbf Z[1/30]$. At all primes away from 30 every mark is nonzero and has prime-to-residue-characteristic order, so its coordinates are integral. For $E_1^*(A)$ this follows from the integral unit series $w K_A(0,z(w))$ above, or from the prime-to-$p$ multiplication formula for $\zeta$. The derivation preserves the algebra over these integers without a factorial denominator. The full orbit and coefficients are invariant over $K$. For a direct verification of equivariance of $E_1^*(A)$, choose an integer $d>1$ congruent to one modulo 90. The elliptic function $E_1^*(dz)-dE_1^*(z)=\zeta(dz)-d\zeta(z)$ is rational over $\mathbf Q$ by the division formula. Its value at $A$ is $(1-d)E_1^*(A)$. Under complex conjugation a point with parameter $c\Omega/90$ goes to $-\bar c\Omega/90$; $\bar c$ is again in the kernel group. The value of $D^m(Z^2-x)$ changes sign under negating the marked point for odd $m$, and $\bar\delta=-\delta$. This proves rationality and the claimed integrality. Rotating the initial purely imaginary generator by $-1$ changes the sign of the whole sequence and has no effect on (3).

To obtain its relation with the actual first value, observe that $z_2/\sigma(z_2)$ has constant term one and no terms of degree one or two. With $X(z)=\wp(A+z)$ and $Z(z)=\zeta(A+z)-\bar A/A_\Lambda$, the coefficient of $z_2^2$ in $z_2K_A(z,z_2)$ is exactly $(Z(z)^2-X(z))/2$. Thus
$$
 V_{p,1}=\frac{\delta J_p}{2u(p-1)!}.                               \tag{9}
$$
The root number of $E$ is positive. By the $p$-parity theorem and the alternating Cassels–Tate pairing, $\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$ is even, including any divisible part. Applying (2) at $a=1$, valuation at most three forces $\Sha[p]=0$. A $p$-primary torsion group with trivial $p$-torsion is zero. This proves (3).

In particular $J_p$ is nonzero and divisible by $p^2$ for every inert $p>11$. The assertion that $p^4$ fails to divide $J_p$ for infinitely many such $p$ would give the desired infinitude. The nonzero Euler product proves only the first assertion and gives no uniform bound on its $p$-adic valuation. Formula (8) fixes the complete torsion and quasilogarithm contribution for studying the latter question.

# R1502 — 固定旧挠点的Cartier微分与实际全权Robert形式函数的非消失

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-fixed-torsion-differentials-after-cartier-descent-and-the-complete-weighted-hamilton-germ-at-an-inert-prime.md)。以下保留全部证明正文。

# Fixed torsion differentials after Cartier descent and the complete weighted Hamilton germ at an inert prime

Let $E:y^2=x^3+225$, $\delta^2=-3$, $K=\mathbf Q(\delta)$ and $\omega=dx/(2y)$. Write $D=d/\omega$. On functions and differentials use the pullback convention $[u]^*$ for an endomorphism. Fix the split smoothing ideal $\mathfrak l=(\lambda)$ from [the fixed Hamilton norm](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md), prime to the full conductor $\mathfrak f=(90)$. Its norm $s$ is greater than one. Write $f={}_{\mathfrak l}\theta_E^{-1}$ for the normalized Robert function with divisor $\sum_{C\in E[\mathfrak l]}[C]-s[O]$. Scalars in $f$ have no effect here. For the fixed Hamilton function the multiplier below is $-d$, where $d\ne0$ is the private valuation in the linked proof.

Let $p>7$ be sufficiently large and inert in $K$. Put $q=p^2$, $Q=q-1$, $k=\overline{\mathbf F}_p$; all reductions are at a chosen good place. The finite old set $\mathcal A$ is the orbit of the primitive $90$-mark under the kernel of the finite character $\eta$ of the CM Grossencharacter of $E$. There are 648 such marks. Its initial point can vary through finitely many possibilities with $p$. Put
$$
 F(P)=\prod_{A\in\mathcal A}f(A+P),\qquad J=D\log F,\qquad
 \alpha=\frac16\sum_{u\in\mu_6}u^{-1}[u]^*d\log F .
 \tag{1}
$$
Use the same letters for good reductions. In the Honda coordinate $T$ with logarithm $\sum_{j\ge0}T^{q^j}/(-p)^j$, the marked differential on the special fiber is $dT$ because all the positive-degree terms of the derivative of this logarithm are divisible by $p$. Thus $\alpha/\omega=\tfrac16\sum_u J([u]P)$ and its coefficients of $T^{kQ}$ agree with those of $J$. This is the projection used in [the quadratic Robert test](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md), (13)–(16).

Its polar set $\Sigma$ consists of the distinct points $B=-A'+C$ with $A'$ in the union of the six rotates of $\mathcal A$ by $\mu_6$ and $C\in E[\mathfrak l]$. Indeed $\eta(u)=u^{-1}$ on global units, so each primitive old mark lies in exactly one such rotate. The old and smoothing annihilators are relatively prime, and their components are recovered separately from $B$. The residue $n_B$ is a sixth root of unity times $1/6$ if $C\ne O$ and times $(1-s)/6$ if $C=O$. They are all nonzero outside finitely many primes. All poles are simple, $O\notin\Sigma$, and $n_{uB}=u n_B$ because $[u]^*\alpha=u\alpha$. Every $B\in\Sigma$ has a primitive old component of order $90$.

The full tame sum keeps (1) if the input is the fixed Hamilton norm. The latter is the product of three Robert terms pulled back by $[\delta]$, the identity and $[2]$, with the signs of the fixed isogeny norm. In (1) put $A'=u^{-1}A$. The weight on $A'$ is $u^{-1}$, where $\eta(A')=u\eta(A)$ with the character evaluated relative to the same initial marking. Varying that primitive index by the kernel of reduction from $\mathfrak f$ to the annihilator of $[2]A'$ or of $[\delta]A'$ leaves each respective function of $P$ unchanged. The character sum over the kernel vanishes by the actual conductor at $2,\delta$. Smoothing functions are invariant up to constants under the sixth roots of unity, so the logarithmic derivatives introduce no scalar error. The two lowered terms vanish as entire projected differentials and the surviving term is $-d\alpha$. This also applies when the full tame set in (13) of the linked quadratic test is grouped into its $\mu_6$-orbits.

## A rational primitive and its values at the old torsion

Write $\mathcal C$ for the ordinary Cartier operator on rational differentials of the special fiber, extended to formal Laurent series. Its local formula over $k$ is
$$
 \mathcal C\!\left(\sum_j b_j T^j\,dT\right)=\sum_i b_{pi+p-1}^{1/p}T^i\,dT .
$$
It kills exact forms, fixes logarithmic differentials and satisfies $\mathcal C(b^p\nu)=b\,\mathcal C(\nu)$. Set
$$
 h=(p-1)/2,\qquad a_p=\binom h{(p-2)/3}225^{(p+1)/6}\ \bmod p .
 \tag{2}
$$
This nonzero element of $\mathbf F_p$ is a Cartier coefficient. Indeed $\mathcal C(\omega)=0$ and $\mathcal C(x\omega)=a_p\omega$: the term at $x^{p-1}$ in $x(x^3+225)^h\,dx/(2y^p)$ is the only one of degree $pi+p-1$. Use, initially in characteristic zero,
$$
 S(P)=\frac{1}{2y^p}\sum_{j=0}^h\binom hj225^{h-j}\frac{x^{3j+1}}{3j+1}.
$$
None of $3j+1$ is divisible by this inert $p$. Differentiating the polynomial numerator gives $dS=\omega-pS\,d\log y$. The expansion at $O$ in the integral Honda chart is integral and regular with zero constant, by the formula and the leading terms of $x,y$. On reduction $S=T+H(T)^p$ for $H\in k[[T]]$, since $dS=dT$. The function $S$ has weight one under $\mu_6$, so $H$ has weight $-1$ and order at least five.

Choose a coefficientwise integral lift of $H$ in a completed unramified extension. Write $S-T=\widetilde H^p+pR$ in formal series there. Applying Cartier to the reduction of $d(S-T)/p$ gives $dH$, by applying it to $H^{p-1}dH+d\bar R$. The derivative of the Honda logarithm gives $(\omega/dT-1)/p=-T^{q-1}\bmod p$. Therefore
$$
 dH+T^{p-1}dT=\varpi,\qquad \varpi=-\mathcal C(S\,d\log y).
$$
Here $S$ on the right is its rational reduction. This form is regular at $O$ with possible double poles only at the three nonzero two-torsion points. Its weight is $-1$. Oddness removes their residues since $[-1]$ fixes each point and a simple residue is invariant in its local parameter. Rotation by $\mu_3$ makes the principal coefficients of their double poles equal in translated parameters: both the differential and $T^{-2}dT$ have weight $-1$. Subtract the corresponding scalar multiple of $\sum_{U\in E[2]\setminus\{O\}}x(P-U)\omega$. The remainder is holomorphic of weight $-1$ and hence zero. The addition formula gives $\sum_{U\ne O}x(P-U)=4x([2]P)-x(P)$, with zero constant since $\sum_{U\ne O}x(U)=0$. Applying Cartier to the equality for $dH$ gives $\mathcal C(\varpi)=\omega$, and each translated $x\omega$ has Cartier coefficient $a_p$. Thus
$$
 \varpi=c_p(4x([2]P)-x(P))\omega,\qquad c_p=(3a_p)^{-1}.
 \tag{3}
$$

Let $L=D\log y=3x^2/y$. At a nonzero two-torsion point $U$ the only possible polar term of $S$ is at order $p$: the pole order is at most $p$ and $dS=\omega$ is regular. Its coefficient is $-c_p$ because the double-pole coefficient of $-\mathcal C(S\,d\log y)$ is $c_p$ by (3), $d\log y$ has residue one, and $c_p\in\mathbf F_p$. Thus $S_0=S+c_pL^p$ has just a pole at $O$ with exact principal part $-3c_p T^{-p}$, using the principal part $-3/T$ of $L$. The rational and formal corrections are
$$
 C_p=-a_p S_0,\qquad Z_p^p=C_p+a_p T,\qquad dZ_p=-x\omega+a_p T^{p-1}dT .
 \tag{4}
$$
Indeed $S_0=T+(H+c_pL)^p$; take $Z_p=-a_p(H+c_pL)$ and use $DL=4x-4x([2]P)$ from the doubling formula. The rational function $C_p$ is uniquely specified by its sole principal part $T^{-p}$ and its weight one. The Laurent series $Z_p$ has principal part $T^{-1}$. The subscript of $C_p$ indicates the pole order.

For $P,Q'$ on the special fiber one has the rational identity
$$
 C_p(P+Q')-C_p(P)-C_p(Q')
       =\left(\frac{y(P)-y(Q')}{x(P)-x(Q')}\right)^p .
 \tag{5}
$$
The differential of the left side is zero in both variables since $dC_p=-a_p\omega$ and $\omega$ is invariant. It is a $p$th power in the function field of $E^2$ over $k$. Its root has the same principal part as the line slope on each of the three divisors $P=O$, $Q'=O$, $P+Q'=O$. At the first two these are $-1/T$ and at the last it is $+1/T$ of the sum, the latter sign following from the addition laws for $x,y$. The slope is regular at the generic point of the ordinary diagonal. Subtracting leaves a function with no polar divisor on a smooth projective surface, hence a constant. Simultaneous negation changes its sign and forces zero.

For a fixed torsion point $B\ne O$ of prime-to-$p$ order dividing $m$, use the division function $\psi_m$ with divisor $[m]^*[O]-m^2[O]$. Then
$$
 C_p(B)=Z(B)^p,\qquad Z(B)=-\frac{D^2\psi_m(B)}{2m^2 D\psi_m(B)} .
 \tag{6}
$$
These values on the right are reduced from fixed algebraic numbers. Induction in (5) and the zeta addition formula give
$$
 C_p([m]P)-mC_p(P)=\bigl(D\log\psi_m(P)/m\bigr)^p .
$$
The rational function $D\log\psi_m/m$ is $\zeta(mz)-m\zeta(z)$ in the characteristic-zero additive coordinate, by the sigma formula for $\psi_m$. Its addition recurrence is precisely the slope recurrence in (5), including doubling by the tangent, so the identity reduces at good $p\nmid m$. Expand at $P=B$ in the translated odd parameter $T$. The first term on the left has no constant because $[m]T$ and $C_p$ are odd. The finite part on the right is $(D^2\psi_m(B)/(2m D\psi_m(B)))^p$, since $B$ is a simple zero, $\omega=dT$ and the characteristic-zero differential has constant one and no linear correction in an odd parameter. This gives (6).

Every $Z(B)$ in $\Sigma$ is nonzero. Write $z=t\Omega_1+r\Omega_2$ for its torsion argument over $\mathbf C$. Expanding $D\log\psi_m/m$ at $mz$ in the lattice and using the quasi-periods $\eta_1,\eta_2$ gives $Z(B)=\zeta(z)-t\eta_1-r\eta_2$. Its zeros are the critical points of the flat Green function. On the equianharmonic torus the exact list consists of the three nonzero half-periods and the two nonzero $\delta$-division points, by [Lin and Wang, Theorem 1.3, Lemma 2.3 and Example 2.6, pp. 919–920](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n2-p03-p.pdf#page=11). The primitive quinary component excludes all five for every $B\in\Sigma$. The reductions of all these finitely many nonzero algebraic numbers are nonzero outside finitely many primes. Moreover $Z(uB)=u^{-1}Z(B)$ by the completed zeta expression.

## Cartier on the first two parameter powers

For $0\le i\le2$ define fixed algebraic differentials by
$$
 \beta_i(P)=\sum_{B\in\Sigma}\overline {n_B}Z(B)^i
                    \frac{y(P)+y(B)}{x(P)-x(B)}\,\omega(P).
 \tag{7}
$$
The bar on the coefficient in $K$ is complex conjugation. In the residue field it is also inverse $p$-Frobenius on these coefficients. The indicated summand differential without its scalar has residue $+1$ at $B$, residue $-1$ at $O$ and no other poles. The weights $\overline{n_{uB}}Z(uB)^i=u^{-(i+1)}\overline {n_B}Z(B)^i$ sum to zero on each orbit for the three indicated $i$. Thus the forms are regular at $O$ and have weights $-(i+1)$. In particular we have the full characteristic-$p$ identities
$$
 \mathcal C(\alpha)=\beta_0,\qquad
 a_p^i\mathcal C(T^i\alpha)=
           \sum_{j=0}^i\binom ij(-1)^j Z_p^{i-j}\beta_j,\qquad 0\le i\le2 .
 \tag{8}
$$
The second formula is an equality of formal differentials at the true point $O$. To prove it, $\mathcal C(S_0^j\alpha)$ has residue $(-a_p)^{-j}\overline {n_B} Z(B)^j$ at $B$ by (6). At $O$ its pole order is at most $j$ because $S_0^j\alpha$ has pole order at most $pj$ and Cartier retains only exponents $pi+p-1$. For $j=1,2$ its weights are respectively $4,3\bmod6$, excluding the possible polar terms $T^{-1}dT,T^{-2}dT$ at $O$. The difference from $(-a_p)^{-j}\beta_j$ has no poles. A holomorphic differential on $E$ has weight one, excluded in all three cases. This also proves the assertion at $j=0$. Now $T=S_0+(Z_p/a_p)^p$ by (4), which proves (8) by the binomial formula.

On each orbit of six actual old labels the three columns of residues in (7) have full rank three even after reduction at every sufficiently large $p$. Indeed they are the powers zero, one and two of the six distinct $u^{-1}Z(B)$, times individual nonzero row scalars. Every choice of three of these rows gives an invertible Vandermonde matrix. In particular the application of Cartier with $S_0$ or its square loses no poles of the original projection.

Here are the remaining coefficient tests after (8). Write $b_j(\nu)$ for the coefficient of $T^j dT$ in the formal differential $\nu$, and $\nu_i=\mathcal C(T^i\alpha)$. Then (16) of the quadratic test is equivalent to nonvanishing of
$$
 b_{3p-1}(\nu_2)-2b_{q+2p-2}(\nu_1)
       +b_{2q+p-3}(\beta_0)+2b_{q+p-2}(\beta_0).
 \tag{9}
$$
This follows termwise by inverse $p$-Frobenius and the defining formula for Cartier. The strict first derivative also gives $b_{2p-1}(\nu_1)=b_{q+p-2}(\beta_0)$. Formula (9) uses indices at most $2p^2+p-3$. For comparison, each separate original coefficient $g_{kQ}$, $k\ge1$, can be read as $-\sum_{B\in\Sigma}n_B C_{kQ+1}(B)$, for the rational function with the single principal part $T^{-(kQ+1)}$ at $O$ and weight $-1$. Indeed the sole obstruction to realizing this principal part on a genus-one curve is its residue against $\omega=dT$, which is zero. The indicated weight removes the additive constant. Applying the residue theorem to $C_{kQ+1}\alpha$ gives the claim.

The correction $Z_p$ in (8) is transcendental over $k(E)$. First consider the Honda parameter $T$. If it were algebraic over $k(E)$ then the formal coordinates of $P(T)$ and $P(uT)$ on $E$ would be algebraic over $k(T)$ for each $u\in\mathbf F_q^\times$. Choose $u$ of order $q-1$. The graph $(P(T),P(uT))$ is a one-dimensional formal subgroup of $E^2$. Its Zariski closure would be an elliptic subgroup, and the two projections onto $E$ would be isogenies. Taking their ratio gives an element of $\operatorname{End}^0_k(E)$ inducing the formal endomorphism with coordinate $uT$. This ratio is taken after allowing isogeny denominators; the first projection can always be inverted in this category, including when inseparable. The restriction of global rational endomorphisms to the formal completion is faithful because a nonzero endomorphism of an elliptic curve is a finite isogeny. Consequently the ratio has order $q-1$. Such an endomorphism would embed $\mathbf Q(\zeta_{q-1})$ in the supersingular quaternion algebra, whose commutative subfields have degree at most two. For these $p$ one has $\varphi(q-1)>2$. This contradiction proves the claim about $T$, and then (4) proves it for $Z_p$. The assertion that a formal subgroup closure is a subgroup can be seen directly: two independent copies of its formal parameter give a dense subset of the product of the two closures, so any relation vanishing on the graph is preserved under addition; negation is similar. The closure is irreducible since the formal coordinate ring maps into a domain.

It follows that the three complete formal differentials $\nu_0,\nu_1,\nu_2$ in (8) are linearly independent over $k(E)$ in the space of formal Laurent differentials. In fact their coefficients after division by $\omega$ are polynomials in the transcendental $Z_p$ of successive degrees zero, one and two with nonzero leading coefficients $a_p^{-i}\beta_0/\omega$. Formula (9) specifies four particular coefficients of these forms.

## A pole of the actual sum over all first wild labels

Consider the complete formal function in characteristic $p$
$$
 \mathscr J_p(T)=
 \sum_{\substack{u\in\mathbf F_q^\times\\ a\in\mathbf F_q}}
        \binom {j(a)}2\ J\big([\,\widetilde u(1+p\widetilde a)\,]P(T)\big),
 \qquad j(a)=\kappa(a-a^p)\in\mathbf F_p,\quad \kappa\ne0 .
 \tag{10}
$$
Here the tilde is the Teichmüller lift, including the lift zero. The full endomorphism is formed in the integral CM formal module and then reduced. In particular the $p\widetilde a$ in its label is retained in that endomorphism. These are the actual wild and tame labels of the first-level derivative in the marked normalization. Replacing $J$ by the fixed Hamilton logarithmic differential as in (1) multiplies the whole sum by $-d$ since its tame factor groups into complete sixth-root orbits.

We prove that $\mathscr J_p$ is a nonzero formal power series for every sufficiently large good inert $p$. Put $r_{u,a}=\widetilde u(1+p\widetilde a)$ and consider the connected abelian subvariety $A_p^\circ$ of the product of the copies of $E$ which is the Zariski closure of the formal graph consisting of the identity coordinate and all $[r_{u,a}]P(T)$. It is a reduced connected subgroup by the independent-parameter argument above. Write $\pi_0$ for the identity projection. A projection with label $r\notin K$ maps this subvariety onto $E^2$ when paired with $\pi_0$. Otherwise the image would be one-dimensional with both projections isogenies, and their ratio would induce $[r]$ on the formal completion. This formal endomorphism commutes with $K$, so the global ratio would belong to the centralizer of $K$ in the supersingular quaternion algebra. That centralizer is exactly $K$, which contradicts $r\notin K$. In these assertions the global $K$ is the fixed embedding in the local endomorphisms defining the study-prime marking.

We give the consequence for each fiber of $\pi_0$ explicitly. Its reduced components are cosets of the connected reduced kernel of $\pi_0$. If some non-$K$ projection sent this kernel to a point, it would send all the finitely many components of the full kernel to a finite set. The dimension of the image of the paired map would be at most one by the group dimension formula, contrary to the preceding surjectivity. Thus each such projection is surjective on each reduced component of every fiber. The inverse image under that projection of any fixed finite polar set, on any such component, is a proper closed subset. This holds for each of the finitely many non-$K$ labels at this prime. In contrast, when $r\in K$ below it is an integral element, and the corresponding projection agrees everywhere with $[r]\pi_0$ by density of the original graph.

The global labels are exactly those with $\widetilde u\in\mu_6$ and $\widetilde a\in\mu_6\cup\{0\}$. For $\widetilde a=0$ this is immediate. Otherwise regard both lifts as algebraic roots of unity via the chosen embedding. If $r_{u,a}$ belongs to $K$, take absolute values under all complex embeddings fixing $K$. Since $\lvert\widetilde u\rvert=1$, these imply that $\widetilde a+\widetilde a^{-1}$ is fixed over $K$. It lies in $K\cap\mathbf R=\mathbf Q$, and is a rational algebraic integer of absolute value at most two. The possibilities are the sixth roots and $\pm i$. For the latter, conjugation of $i$ over $K$ would make $(1+pi)/(1-pi)$ a root of unity, as the quotient of the two images of $\widetilde u$. This element of $\mathbf Q(i)$ is none of $\pm1,\pm i$ for $p>1$. Thus $\widetilde a\in\mu_6$, and then also $\widetilde u\in K\cap\mu_\infty=\mu_6$.

Write $\zeta=(-1+\delta)/2$. Choose $a_0$ equal to the reduction of $\zeta$ or $-\zeta$ so that $w_0=\binom{j(a_0)}2\ne0$. Their $j$-values are nonzero negatives of one another, so at least one avoids $0,1$. Set $r_0=1+p\widetilde a_0$. Its norm $p^2\pm p+1$ grows with $p$ and is prime to $p$. Fix an actual pole $B$ of the sixth-root average $\alpha/\omega$. Its fiber under $[r_0]$ has $\mathrm N r_0$ distinct points. For each other global label with $\widetilde a=\epsilon\ne\widetilde a_0$ and any possible pole $B'$ of $J$, the two conditions
$$
 [r_0]P_0=B,\qquad [\widetilde u(1+p\epsilon)]P_0=B'
$$
allow at most four choices of $P_0$. Indeed the common kernel has order at most $\mathrm N(\widetilde a_0-\epsilon)\le4$: a common ideal divisor of $1+p\widetilde a_0$ and $1+p\epsilon$ is prime to $p$ and divides $p(\widetilde a_0-\epsilon)$. The same bound holds for $\epsilon=0$. The kernels are separable. The number of these conditions is bounded independently of $p$ because the true global labels number at most 42 and the pole set comes from fixed torsion. Hence for all sufficiently large $p$ there exists a $P_0$ in the first fiber avoiding all those other poles.

Along any reduced component of $\pi_0^{-1}(P_0)$, the global labels with $\widetilde a=\widetilde a_0$ contribute exactly
$$
             6w_0\,(\alpha/\omega)([r_0]\pi_0).
$$
This has a pole, including if the pullback multiplies its order. All other global labels are regular there by the choice of $P_0$. For each non-$K$ label the preceding kernel argument gives regularity at the generic point of that component, since the polar set on its target is finite. A finite union of proper closed subsets cannot exhaust an irreducible component. The sum of all these rational functions on $A_p^\circ$ therefore has a genuine polar divisor. Its restriction to the dense formal graph gives the asserted nonzero $\mathscr J_p$; at the origin all summands are regular.

Finally $\mathscr J_p$ has only degrees divisible by $Q$ by the entire tame averaging. In degrees below $e=q(q-1)$ it vanishes by the integral shell and distinct-valuation argument preceding (15) in the quadratic test. Its coefficient at $e$ is a fixed nonzero scale times the combination of (16) there. Thus a zero in that test places the first term of this nonzero series at a degree at least $e+Q$. We have exhibited the actual polar inputs that prevent complete formal vanishing. A bound forcing their first surviving degree to be $e$, or proving a nonpower in a higher true derivative layer for infinitely many study primes, remains open.

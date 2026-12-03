# R6. A single fixed map to the conductor-800 elliptic curve whose secondary value has the original minimum valuation

Write $I=\mathbf Q(i)$, $E_n:y^2=x^3-n^2x$, $A:y^2=x^3-5x$. For $(d,b,\ell)=(137,1,137),(219,3,73)$ use the actual numerator map $F_d$ to $A$ and reference map $G_d$ to $A'_d:y^2=x^3-5bd\,x$ of [the common-target comparison](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), with constants $c_d$ from its (1), and their original cusp and torus normalizations. This result is an intermediate comparison for sufficiently large good primes $p\equiv3\bmod4$.

There exists **one fixed Gaussian integer** $u\ne0$ such that the actual elliptic map
$$
 F=F_{137}+[u]F_{219}
$$
on a common fixed fine curve, with a fixed multiple if needed to clear quasi-map denominators, has the following property. In its original supersingular disk take its based logarithm, the full $p+1$ angular mean $V_F$, and the same secondary integral $K_F(x_*)=\int_0^{x_*}V_F\,d\log\Phi$. For every sufficiently large inert $p$, in the transported original marking,
$$
 v_p K_F(x_*)=\min\{v_p K_{137,p}(x_*),v_p K_{219,p}(x_*)\},
 \qquad v_p(0)=+\infty. \tag{1}
$$
A fixed nonzero integer used to clear denominators has unit valuation at these primes. The choice of $u$ may also be made so that $F$ has exact order four at the marked center. In (1) each $K_{d,p}$ is the original zero-angular **secondary** reading. In particular $K_F(x_*)\ne0$ implies the usual rational Tate–Shafarevich primary group is finite on at least one of the two original curves, by [#17 R16 §§4–6](../../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md). The proof has no requirement that any of the three values be a unit.

### The fixed character of the reference point

Let $R=5bd$, $v=R^{1/4}>0$, and $\phi_v:E_1\to A'_d$, $(x,y)\mapsto(v^2x,v^3y)$. On each target put $\omega=dx/(2y)$; then $\phi_v^*\omega=v^{-1}\omega$. If $\sigma\in G_I$, let $\epsilon(\sigma)=\sigma(v)/v\in\mu_4$. With the specified $[i](x,y)=(-x,iy)$, we have $\phi_v^\sigma=[\epsilon(\sigma)^{-1}]\phi_v$. The quotient character $\theta_R$ is either $\epsilon$ or $\epsilon^{-1}$, depending on the chosen common conjugate CM/Artin convention, and $\epsilon^2=\chi_R|_{G_I}$ by Kummer theory.

The actual point $P'_d=G_d(O_b)$ is nontorsion. More specifically its class in $A'_d(\overline{\mathbf Q})\otimes\mathbf Q$ is in one $G_I$ character with multiplier $[\chi_b(\sigma)\epsilon(\sigma)^{e}]$, for one fixed sign $e\in\{1,-1\}$. Here $\chi_b$ stands for restriction of the rational quadratic character, equivalently its norm pullback in idele notation. To see this without confusing an external scalar with an endomorphism, recall R67's finite-order Heegner integral for the external vector. It equals a nonzero fixed volume times the external marked point and uses exactly $\xi_{G,0}=\chi_b\theta_R^{-1}$. Normalize the finite sum with counting measure. For a term $f(O_b)^{\operatorname{Art}(t)}\xi_{G,0}(t)$ applying $\operatorname{Art}(s)$ on the point and changing $t\mapsto st$ multiplies the sum by $\xi_{G,0}(s)^{-1}$. This uses the CM reciprocity law on the actual marked fiber, as in Cai–Shu–Tian, §1B, p. 2531 and the finite-order point formula (2-5); all the ray components are present in the toric integral. A normalization by its volume does not affect the character. An inverse convention for Artin in the CM identification merely interchanges the two possible exponents above. The contraction of the external $I$-scalar by the true $[i]$ commutes with $G_I$, since $[i]$ is defined over $I$. R67 proves the nonzero contracted point is this selected contraction. It also shows that its cusp/Hodge corrections are torsion. This proves the character claim in the rationalized Mordell–Weil group.

Put $Y=\phi_v^{-1}P'_d$. Then $\sigma Y=[\chi_b(\sigma)\epsilon(\sigma)^{e+1}]Y$. The only two possibilities are $\chi_b$ and $\chi_b\chi_R=\chi_{5d}$; the equality of quadratic characters uses $bR=5b^2d$. For either possible $k=b$ or $5d$, $\phi_{\sqrt k}:E_1\to E_k$ is the quadratic twist isomorphism, and $\phi_{\sqrt k}Y$ is $G_I$-invariant in the rationalized group. It lies in $E_k(I)\otimes\mathbf Q$: take a finite normal field of definition, average over its Galois group, and divide by its order.

For these congruent-number curves,
$$
 E_k(I)\otimes\mathbf Q=(E_k(\mathbf Q)\otimes\mathbf Q)
             \oplus[i](E_k(\mathbf Q)\otimes\mathbf Q).
$$
Indeed conjugation on $I/\mathbf Q$ exchanges $[i]$ and $[-i]$, so multiplication by $i$ interchanges its two rational eigenspaces, and the fixed part descends by averaging. The rational ranks of $E_1,E_3$ are zero; the ranks of $E_{685},E_{1095}$ are at most one. For completeness these upper bounds follow from Monsky's pure 2-Selmer matrix for odd squarefree $k=p_1\cdots p_s$. Its diagonal blocks are $A+D_{-2}$ and $A+D_2$, its two off-diagonal blocks $D_2$, where $A_{ij}=[p_j/p_i]$ for $i\ne j$, $A_{ii}$ is their row sum and $D_j$ has entries $[j/p_i]$ (additive Legendre symbols). The pure 2-Selmer group is the kernel and bounds the rational rank. At $k=1$ the matrix is empty; for $k=3$ its rows are $01,11$. At $k=685$ in the order $5,137$ its rows are $0110,1100,1001,0011$, giving rank three. At $k=1095$ in the order $3,5,73$ they are $110100,111010,011000,100010,010111,000011$, giving rank five. Gaussian elimination over $\mathbf F_2$ gives the respective reduced row lists $1001,0101,0011,0000$ and $100000,010100,001100,000010,000001,000000$. The full rational 2-torsion was already removed in this calculation. See P. Monsky, appendix to D. R. Heath-Brown, *The size of Selmer groups for the congruent number problem II*, Invent. Math. 118 (1994); for this exact matrix and its local derivation see Z. Wang, §2.1.

Consequently the $\chi_b$ case is impossible for $Y\ne0$. The other case gives rank exactly one for $E_{5d}(\mathbf Q)$, by the nontorsion descended class. For a rational nontorsion point $T_d\in E_{5d}(\mathbf Q)$ one has $\phi_{\sqrt{5d}}Y=[\eta_d]T_d$ in the rationalized group with $\eta_d\in I^\times$. The two twist differential factors now give the precise identity at every good inert completion:
$$
 \log_{A'_d}P'_d
 =\eta_d\frac{\sqrt{5d}}{(5bd)^{1/4}}\,\log_{E_{5d}}T_d
 =\eta_d(5\ell)^{1/4}\log_{E_{5d}}T_d. \tag{2}
$$
The last logarithm is in $\mathbf Q_p^\times$: its coefficients, the curve and $T_d$ are rational, and the logarithm on $E_{5d}(\mathbf Q_p)$ has torsion kernel. Fixed denominators in the rationalized points are harmless for this identity. The choice of positive roots fixes the displayed scalar; a change of marking simultaneously transports all constants.

### The zero-angular secondary endpoints on fixed scalar lines

Let $M=p+1$, $a_{0,b},c_{\theta,d}$ be the original R27 constants, and $\beta_d=\bar u_d$ its conjugate Gaussian prime factor of $\ell$. The square in the common-800 comparison (1) and [R27 (1)](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md) give
$$
 \left(c_d[\beta_d^M]\frac{K_{d,p}(x_*)}{V_{G_d}(x_*)}\right)^2
 =
 \left(\lim_{\nu\to\infty}\frac{R^\theta_{Mp^\nu}}{p^\nu}\right)^2. \tag{3}
$$
The signed roots inside the limit are rational by R27, so the limit is in the complete subfield $\mathbf Q_p$. The Teichmüller factor belongs to $\mathbf Q_p^\times$: the residue of $\beta_d^{p+1}$ in the unramified quadratic field is the rational norm $\ell\bmod p$. This is equality to the square of the actual $\mathbf Q_p$ element $r_p=\lim_\nu R^\theta_{Mp^\nu}/p^\nu$, not just containment of a square in $\mathbf Q_p$. If $z_p$ is the left scalar of (3), then $(z_p-r_p)(z_p+r_p)=0$, hence $z_p=\pm r_p\in\mathbf Q_p$, including the zero case; this step does not choose signs coherently across primes. The full $T_p$ identity for the reference gives $V_{G_d}(x_*)=-\log_{A'_d}P'_d\ne0$. Hence (2) and (3) give
$$
 K_{d,p}(x_*)\ \in\ \Lambda_d\mathbf Q_p,\qquad
 \Lambda_d=c_d^{-1}\eta_d(5\ell)^{1/4}\in\overline{\mathbf Q}^{\times}. \tag{4}
$$
Unlike mere equality of two local squared norms, (4) constrains the phases of the two original unsquared secondary periods in a common embedding. If the target is a Frobenius-conjugate marking use the transported value of $\Lambda_d$.

### One integral Gaussian endomorphism for all large inert primes

Take a finite normal extension $L/\mathbf Q$ containing the two scalars and $i$. To allow all transported markings let $\mathcal R$ be the finite set of ratios of a conjugate of $\Lambda_{137}$ to a conjugate of $\Lambda_{219}$. The finitely many ratios $g(r)/r$ with $r\in\mathcal R$ and $g(i)=-i$, and their inverses, form a finite set. As $n=1,2,\ldots$ varies, the values $(1-ni)/(1+ni)$ are pairwise distinct (cross-multiply). Choose a single $u=1+ni$ with $\bar u/u$ outside that finite set. At most one additional $u$ cancels the two fixed fourth-jet coefficients on the common chart, so avoid it too. Then for every $r\in\mathcal R$ and every such $g$,
$$
              g(r)/r\ne\bar u/u,\qquad g(r)/r\ne u/\bar u .
$$
Thus $r/u$ and its $g$-conjugate are distinct; the same holds with $u$ replaced by its transported conjugate. Omit the finitely many rational primes dividing denominators, the differences of those distinct algebraic numbers, the primes dividing the norm of $u$, any nonunit place of the fixed scalars, or ramifying in $L$. For an inert $p$ outside this set, Frobenius at any chosen place of $L$ sends $i$ to $-i$. The residue of $r/u$ therefore lies outside $\mathbf F_p$. This uses the ordinary residue-field Frobenius at an unramified place of a **fixed** field.

For each such $p$, write the two endpoints as $\Lambda_{137}x,\Lambda_{219}y$, $x,y\in\mathbf Q_p$, with the indicated transports. All fixed scalars are units. If the two summands of $\Lambda_{137}x+u\Lambda_{219}y$ have different valuations, its valuation is the smaller. If their common valuation is finite, divide by its rational $p$-power: cancellation in the residue field would put $\Lambda_{137}/(u\Lambda_{219})$ in $\mathbf F_p$, which was excluded. The assertion with a zero component follows directly.

To apply this to **one actual map**, take the joint fine cover through the simultaneously marked centers, pulling back the second family by $(x,y,t)\mapsto(3x,3^{3/2}y,3^3t)$ as in R67. Take the group sum on $A$ of the two genuine numerator maps after applying the CM endomorphism $[u]$ to the second. The based logarithm, the angular mean, and the secondary integral are linear under this sum. The based first mean at $x_*$ is zero since the two first means are zero. The change of chart scales $X$ by $3^3$ and therefore preserves $d\log\Phi$; the first nodes, group averaging, and both endpoint evaluations are transported with it. On a conjugate mark the CM endomorphism is transported too. This proves (1).

This fixed unprojected sum is in the common genus eigenspace for the index-two kernel of $(\chi_{137}\chi_{219})\circ N$, with the two original quadratic-quotient components present. Formula (1) concerns its actual single secondary value already before applying either final projection. There is no proof here that this elliptic secondary value is nonzero at infinitely many primes. In particular the nontorsion *reference* points used to prove (4) do not turn into a nontorsion numerator center.

Primary sources: [Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Algebra Number Theory 8 (2014), §1B and (2-5)](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf); [Monsky/Heath-Brown, 1994](https://scholarworks.brandeis.edu/esploro/outputs/journalArticle/The-size-of-Selmer-groups-for/9924117679301921); [Wang, §2.1, matrix and local conditions](https://arxiv.org/pdf/1511.03810).


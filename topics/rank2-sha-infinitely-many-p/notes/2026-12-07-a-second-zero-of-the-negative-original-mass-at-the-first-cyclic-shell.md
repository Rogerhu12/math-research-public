# A second zero of the negative original mass at the first cyclic shell

Use the [full Honda periods and first-shell root](2026-12-07-the-honda-period-rows-and-an-exact-first-shell-root-of-the-original-normal-mass.md) and the [single unary theta coefficient of each central row](2026-12-07-the-two-original-minus-seven-central-period-rows-as-single-unary-theta-coefficients.md). Take any sufficiently large good inert prime $p$. At every place of the fixed auxiliary field, the Fricke identity in the latter note gives the exact parity used below. Put $\varpi=-p$, $d=p+1$ and use the genuine complete mass of $E_{-506}$ in its Honda frame. Set
$$
 b(X)=\sum_{j\ge0}m_{(j+1)d-1}X^j.
$$
Write $\alpha$ for the common $d$th power of the first-shell target parameter. Then
$$
                  b\in(X-\alpha)^2\mathcal O[[X]].                  \tag{1}
$$
The first factor is true for every local Coleman unit over the physical unramified quadratic field. The second uses the negative twist's *global* characteristic-zero special value identity, including arbitrarily high odd weights. There is no assumption on its primary group in (1).

## An exact residue at unrestricted positive weights

Write $e=A(u)e_0+B(u)e_1$ for the height-two Honda period functions, and $K=A B'-A'B$, where primes here are $u$-derivatives. Put $X=u^d/\varpi$ and use the following functions of $X$:
$$
 \mathcal A(X)=A(u),\qquad \mathcal B(X)=B(u)/u,\qquad
 \mathcal K(X)=K(u),\qquad \beta=\alpha/\varpi,\qquad
 L(X)=\mathcal A(X)/(1-X/\beta).
$$
All four functions $\mathcal A,\mathcal B,\mathcal K,L$ converge on a disk of radius strictly greater than one. Both $\mathcal B$ and $L$ are congruent to $1$ on the closed unit disk and have analytic inverses on a common slightly larger disk. Indeed the alternating singleton expansions of the Honda periods have coefficients of valuation $-r$ at monomials with $2r$ or $2r+1$ singletons and exponents growing at least geometrically in $r$. Substituting $u^d=\varpi X$ gives exponential decay in the $X$-degree even after the $u$-derivative and the indicated removal of one power of $u$. The first nonconstant term of $\mathcal B$ has $X$-degree $p-1$ and coefficient divisible by $\varpi$. The proof of the first-shell root gives $\mathcal A(X)\equiv1+X\bmod\varpi$ and $\beta\equiv-1\bmod\varpi$. Division by its simple linear factor is analytic on a slightly larger disk. Explicitly the coefficients of that division are convergent tails with powers of the unit $\beta$, and so retain exponential decay. Reduction modulo $\varpi$ gives $L\equiv1$. By shrinking the overconvergent disk one can achieve Gauss norms $\|L-1\|,\|\mathcal B-1\|<1$ there. Finally $\mathcal K(\beta)\ne0$ since the Honda determinant is an integral unit and $v(u)>0$.

For integer $a\ge1$, put $n=ad-1$. The full period identity, before any finite-degree truncation, is
$$
 \mathcal R_n=\operatorname{Res}_{u=0}m(u)A(u)^{n-1}
                   K(u)B(u)^{-n-1}\,du.
$$
Apply the exponent support modulo $d$. Only the terms $u^{d-1}b(u^d)$ of the original mass occur. Ordinary power-series coefficient extraction, with no residue Jacobian after selecting that class, gives
$$
 \varpi^{a-1}\mathcal R_n=[X^{a-1}](1-X/\beta)^n H_a(X),\qquad
 H_a(X)=\frac{b(\varpi X)}{\mathcal A(X)}\mathcal K(X)
                       L(X)^n\mathcal B(X)^{-n-1}.                   \tag{2}
$$
The apparent pole of $b(\varpi X)/\mathcal A(X)$ at $\beta$ is removable by the actual full local first-shell trace. Since $b$ is bounded, $b(\varpi X)$ is also overconvergent. The quotient is overconvergent after shrinking the same radius: divide by $1-X/\beta$ using the convergent-tail formula and then multiply by $L^{-1}$.

## Even valuations and a limit of actual central rows

Divide the right and left of (2) by $(-1/\beta)^{a-1}\binom{ad-1}{a-1}$, and denote the resulting scalar by $S_a$. Thus
$$
 S_a=\sum_{j=0}^{a-1}(-\beta)^j
 \frac{(a-1)(a-2)\cdots(a-j)}
      {(pa+1)(pa+2)\cdots(pa+j)}[X^j]H_a(X).                       \tag{3}
$$
For $a=p^h$ the numerator and denominator have identical valuations, since $v(a-i)=v(pa+i)=v(i)$ for $1\le i<a$. For each fixed $j$ the quotient tends to $(-1)^j$ as $h\to\infty$. On a disk of radius $R>1$ as chosen above, $H_a$ is uniformly bounded and converges to
$$
 H_0(X)=\frac{b(\varpi X)}{\mathcal A(X)}\mathcal K(X)L(X)^{-1}.
$$
Indeed $n=dp^h-1\to-1$ in $\mathbf Z_p$, and $L,\mathcal B$ are $1$ plus strictly smaller terms in this disk's Gauss norm. The coefficients in (3) are bounded by a constant times $R^{-j}$. Termwise convergence with this uniform tail proves
$$
                       S_{p^h}\ \longrightarrow\ H_0(\beta).       \tag{4}
$$

For each of these $n$, formula (4) in the unary theta note gives $v_p(n!\mathcal R_n)$ even when the row is nonzero. This uses the equality of the two valuations at the chosen place provided by the Fricke identity (6) in that note, and that the fixed geometric constants are units, uniformly in $n$. The change to a Honda horizontal basis also uses units in every weight. The parity simplifies exactly because
$$
 v_p((pa)!)=a+v_p(a!),\qquad
 \binom{ad-1}{a-1}=\frac{(ad-1)!}{(a-1)!(pa)!}.
$$
Consequently
$$
          v_p(n!\mathcal R_n)\equiv v_p(S_a)+1+v_p(a)\pmod2          \tag{5}
$$
whenever the row is nonzero. If $H_0(\beta)\ne0$, (4) implies that all sufficiently late $S_{p^h}$ are nonzero with the same valuation. Formula (5) then has alternating parity, a contradiction. Hence $H_0(\beta)=0$. The factors $\mathcal K,L$ are nonzero at $\beta$, and $\mathcal A$ has a simple zero there. Thus $b'(\alpha)=0$. Applying bounded integral division by $X-\alpha$ a second time proves (1).

For example, put $\widetilde b(X)=b(X)/(X-\alpha)$. On the global negative source its constant coefficient $-m_p/\alpha$ equals $-\alpha [X^0](b/(X-\alpha)^2)$, so $m_p$ is divisible by $p^2$. Formula (1) is an identity for the complete coefficients, not a second local finite-Kummer annihilation statement for arbitrary units. It does not yield an infinite supply of small nonzero native rows.


## Limits at negative integral weights and their exact scope

The same parity argument has another consequence for every *fixed* integer $m\ge1$. It specifies one congruence class of the center of the transformed expansion. Write $a_h=p^h-m$, with $h$ large enough that $a_h>pm$. In (3) multiply the sum by $a_h+m$. For $j<pm$ the normalized ratio tends to zero. For $j\ge pm$ exactly the factor with $i=pm$ in the denominator equals $p(a_h+m)$. For $i\ne pm$, $1\le i<a_h$, we have
$$
 v_p(pa_h+i)=v_p(i-pm),\qquad v_p(a_h-i)=v_p(m+i).
$$
Indeed both positive integers $m+i$ and $|i-pm|$ are strictly below $p^h$. It follows that for every $pm\le j<a_h$ the valuation of the normalized ratio (before the unit $(-\beta)^j$) is exactly that of
$$
 \frac{(md)!}{p\,m!\,(pm-1)!}\binom{m+j}{md}.
$$
This gives a single bound in $j,h$ when $p,m$ are fixed, including the tail as $j$ approaches $a_h$. For each fixed $j\ge pm$ the limit of the summand's scalar including its sign is this number times $(-1)^{pm-1}\beta^j$. The Gauss-norm argument of (4) also gives $H_{a_h}\to H_{-m}=H_0(\mathcal B/L)^{md}$ on the same disk of radius $R>1$. Consequently
$$
 \lim_h (a_h+m)S_{a_h} =
 \frac{(-1)^{pm-1}(md)!\,\beta^{pm}}{p\,m!\,(pm-1)!}
 [t^{md}](\beta+t)^m H_{-m}(\beta+t).                             \tag{6}
$$
This uses $[t^{md}](\beta+t)^{m+j}=\binom{m+j}{md}\beta^{m+j-md}$. If (6) were nonzero, then $v_p(S_{a_h})$ would be a fixed integer minus $h$ for all sufficiently large $h$. In (5) the quantity $v_p(a_h)=v_p(m)$ is fixed, contradicting the even valuation in alternating $h$. Thus every coefficient on the right of (6) vanishes exactly.

For the resulting single expansion choose a $d$th root of the unit $\beta$, extending the coefficient field if necessary, and put
$$
 C(t)=(\beta+t)^{1/d}(\mathcal B/L)(\beta+t),\qquad
 \eta=t/C(t).
$$
These are convergent germs at zero, $C(0)\ne0$, and there is an inverse germ $t(\eta)$. For any nonnegative $N$, substitution in the residue gives
$$
 [t^N]H_0(\beta+t)C(t)^N =
 [\eta^N]H_0(\beta+t(\eta))
                  \frac{\eta\,t'(\eta)}{t(\eta)}.
$$
The right-hand coefficient vanishes for $N=0,d,2d,\ldots$. The assertion for $N=0$ is the double root and those for $N=md>0$ follow from (6). This says that the average of this analytic germ under $\eta\mapsto\zeta\eta$, $\zeta\in\mu_d$, is identically zero. A nonconstant term of degree prime to $d$ is invisible to this average. In particular this argument does not imply that $b$ vanishes identically or that the root at $\alpha$ has order greater than two.

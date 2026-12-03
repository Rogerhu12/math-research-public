# The actual first-digit Swan polynomial from boundedly many original coefficients, and its quadratic-weight break

We use the true all-inert local character (R37–R38), $p\ge11$ sufficiently large, $k=\mathbf F_q$, $q=p^2$, $N=q-1$. Write $w$ for the canonical strict parameter of #16 R21/R23, $Y=-\bar\lambda x/y$, and $c=Y'(0)=\bar\lambda$ in the fixed frame. Use $\varpi=Y(P_2)$ as the uniformizer in R38 when defining its polynomial $P_D(B)$ for the character of $1-B\varpi$. The variable $B$ below is an algebraic indeterminate; it is unrelated to a depth parameter. Set
$$
 g(n)=[w^{n-1}]f_d(w),\quad f_d=d\log R_d/dw,\qquad
 v_n(B)=[w^{n-1}]\frac d{dw}\log\frac{1-BY(w)}{1+BY(w)}.
$$
These are taken in the special fiber, where the invariant differential is $dw$. Both are logarithmic derivatives, so $g(pn)=g(n)^p$ and $v_{pn}=v_n^p$. For odd $n$ prime to $p$, $v_n$ has exact degree $n$ in $B$ with leading coefficient $-2c^n$, by expanding $-2\sum_{l\ {\rm odd}} B^lY^{l-1}Y'$. All indices below are odd.

For $r,s\ge0$ with $r+s\le2$ and $b\in k$ use the R38 product with weights
$$
 m(\delta(1+p[x]))=\operatorname{Tr}_{k/\mathbf F_p}(b\,\delta^{-p}x^{r+ps}).
$$
These are linear combinations of the actual R37 low weights: in the cyclotomic and anticyclotomic coordinates $x=c_0j_c+a_0j_-$ mod $p$, and the $k$-polynomial in the real coordinates has degree at most two. Expand in their binomial basis, absorbing each coefficient into the linear functional on $\bar u^{-1}=\delta^{-p}\bmod p$. Conversely those binomial weights are linear combinations of these monomials.

Use the rational $W(u,v;t,i,j)$ of #17 R21 (1). For sequences $A,B'$ indexed by positive integers define
$$
 S(A,B';u,v)=\sum_{t=0}^{u+1}\ \sum_{\substack{0\le i\le v+1\\1\le j\le v+2-i}}
 W(u,v;t,i,j)\,
 A\bigl(p+(tp+i)N\bigr)\,B'\bigl(1+((u+1-t)p+j)N\bigr).
$$
Write $\operatorname{red}_{AS}$ for replacing each $a B^{lp^j}$, $p\nmid l$, by $a^{p^{-j}}B^l$ and adding terms. All polynomials below have zero constant coefficient. The **actual** R38 polynomial is
$$
 P_D(B)=-\frac N2\,\operatorname{red}_{AS}\!\left\{
 \kappa_p^p\left(
 \frac{b^p}{s+1}S(g,v;r,s)
 +\frac{(-1)^{q-sp-r-2}b}{r+1}S(v,g;s,r)
 \right)\right\}.                                                        \tag{1}
$$
The finite sums have a number of terms independent of $p$. The original source enters linearly. In particular all degrees in (1) are at most $(3p+4)N+p$. This is a uniform cubic-in-$p$ bound on the actual mod-$p$ Swan polynomial before checking any individual source value.

## Why the source substitution keeps the genuine Hilbert reader

Fix $B\in k_s^\times$ outside the finitely many marked, branch and zero exceptional values. Choose an unramified prime-to-$p$ point $C$ lifting a residue point with $Y(\bar C)=1/B$; a residue extension of degree at most two suffices for the degree-two quotient map. In the integral model set $B_C=1/Y(C)$, and take the rational test $G_C=(1-B_CY)/(1+B_CY)$. Its zero and pole sections are the tame points $C,T_0-C,-C,T_0+C$. Its value at $O$ is one; both negation and translation by $T_0$ invert it. These marks have disjoint reductions from those of $R_d$ on the chosen open. This supplies the rational quotient-line test required by #16 R21, also when a mere formal series in the strict parameter would not give such a test.

Apply the proof of #16 R21 (4), over the field of the marks, with $R_d$ first and $G_C$ second. It computes the finite Hilbert sum at the second division level, without needing this one finite test to be a whole norm system at a fixed $C$. In detail, the CRT representatives may be made congruent to one at all current tame orders, which are prime to $p$. Thus its first tame sum in (6) is independent of $\delta$ and dies under the nontrivial angular weights. The second tame sum has the same original $K_d$ and $B(Y)$ from (1)–(2) there. All possible extra marks in the proof are still unramified prime-to-$p$ points. The fixed $K_d$ has the same $O(q)$ pole bound at its own marks, and the test is regular there, so R21's order $(2p-2-i-j)(q-1)$ still removes those residues uniformly in $C$. Degrees at most two suffice here. Its reduction is the displayed logarithmic derivative with variable $B$.

Use the formal integration by parts, $H_m K_d$ evaluation and absolute Cartier identity of #17 R19 as written. For a real binomial moment polynomial $\sum e_{uv}x^{u+pv}$ of degree at most two, at fixed $\delta$ the unnormalized value before the outer $\lambda$ weight is
$$
 -\operatorname{Tr}_{k_s/\mathbf F_p}
 \sum_{u,v}\frac{\kappa_p e_{uv}}{v+1}
 \left([w^{(u+1)p^3+(v+1)q-1}]
       (H_{q-up-v-2}f_d)(w)\,\delta f_B(\delta w)\right)^p .
$$
Here the index $s$ on $k_s$ includes any auxiliary unramified field used. The absolute Cartier rule remains valid over any such field; $\kappa_p,e_{uv}\in k$. Move the last $p$-power using the absolute trace, putting a $p$-power on $\kappa_p e_{uv}$. For $\lambda(t)=\operatorname{Tr}_{k/\mathbf F_p}(b_0t)$ the exterior multiplier is $b_0\delta^{-p}+b_0^p\delta^{-1}$. The former term selects the test degrees $p-1\bmod N$ and source degrees $0\bmod N$; it gives $(-1)^{q-up-v-2} b_0 S(v,g;u,v)$ by the adjoint Hasse rule in #17 R21. The latter gives $b_0^p S(g,v;u,v)$. Each angular sum gives $N$. In polarizing the binomial weights to $b x^{r+ps}$, the $b_0^p e_{uv}^p$ sums select $(u,v)=(r,s)$ with scalar $b^p$, and $b_0 e_{uv}^p$ select $(s,r)$ with scalar $b$. Indeed the original binomial polynomials are $\mathbf F_p$-valued, so coefficient conjugation interchanges the two residue exponents. This proves the two terms and the placement of the $p$-powers in (1), before reduction of the test polynomial.

R38's folded $D$ kills $1+p\mathcal O_L$ under the Hilbert pairing. Thus the finite test only uses $B_C\bmod p=B$. The action of $-1$ in $\Delta$ inverts $D$ in the Kummer module and sends $Y(P_2)$ to $-Y(P_2)$ while fixing $\mu_p$. Hence $\rho_D(G_C(P_2))$ over the unramified extension equals $2\operatorname{Tr}_{k_s/\mathbf F_p}P_D(B)$. Its finite sum is unnormalized, explaining the $N$ from the angular sum and the factor $1/2$ instead of R20's $N^{-2}$. When the auxiliary extension of degree two was needed, both sides are twice the expression defined over the residue field of $B$, so descent is valid for odd $p$. Equality of traces on the open set of closed points identifies the Artin–Schreier covers; alternatively a nonzero reduced polynomial with no constant has positive prime-to-$p$-degree pole at infinity and cannot be an Artin–Schreier coboundary. This proves (1).

## The top surviving position for the actual quadratic monomial

Take $(r,s)=(2,0)$ and $b\ne0$. The highest possible nonzero position is
$$
                  M=(p+1)N+p,\qquad
      [B^M]P_D=-N\kappa_p^p b\,c^p\,g(1+3N).                              \tag{2}
$$
If $g(1+3N)=0$, the entire degree drops to at most $3N+p$. In particular the Swan conductor is **exactly** $M$ when the scalar on the right of (2) is nonzero.

We first verify the unconditional cancellations for the rank-two original. One has $g(1)=0$. Also $g(1+2N)=0$. Here is an operator calculation of this second cancellation and the first surviving input. In the notation of #17 R23–R26 put $H_1=a^{-1}X^{p-1}F_{d,1}$ with $a=a_p$. Applying #17 R23 (2) to $w f_d\,dw$, then taking degree $2p-1$, gives
$$
 g(1+2N)=\phi\bigl(a^{-1}(H^G_{2p-1}F_{d,1})(O)\bigr)
        =-\phi((YH_1)(O)).
$$
In #17 R25's integral factorization the two terms for $H^G_{2p-1}$ are $e_{2p-1}X^{2p-1}$ and $e_{p-1}YX^{p-1}$. The former vanishes here at $O$ as $D^{p-1} f_d=-f_d^p$ and $f_d(O)=0$; $e_{p-1}=-1$ modulo $p$. The identities $\kappa_*Z_E=Y$, $\iota H_1=-K_d$, $H_q^E=Z_E-e_pD$ and $DK_d(O)=0$ give $g(1+2N)=[w^q]K_d$. Taking the logarithm of its defining ratio divided by $p$ yields this coefficient as $-h_q(R_d)/p\bmod p$: the linear coefficient of $\log R_d$ is zero and the contribution of $(-pw)^q$ after division is zero. The coefficient in the elliptic logarithm coordinate at weight $q$ is the same because the strict logarithm starts with $w+O(w^q)$ and $h_1=0$. The actual critical-value bound at $B=1$ gives $p^2\mid h_q$. This applies to the unsmoothed unit by #16 R20 (2), whose weight-$q$ smoothing and period-change factors are units outside the fixed exceptions. Thus $g(1+2N)=0$ as claimed.

To verify (2), in $S(g,v;2,0)$ every test column with $j=1$ has index $1+(lp+1)N=p(lN+p)$, so its entire polynomial is a $p$-th power and contributes degree at most $3N+p$ after reduction. For $j=2$ the source index is necessarily $p+tpN=p(1+tN)$. At $t=0,1,2$ its value is zero by $g(1)=g(1+2N)=0$ and Cartier. At $t=3$ the test index is only $1+2N$. In $S(v,g;0,2)$ all terms with $t=0$ have test index at most $3N+p$. For $t=1$, the factor $K_1(z)=1$ in #17 R26 (13) requires $i+j=4$. For $i=3,j=1$ the source is $g(q)=g(1)^q=0$. For $i=2,j=2$ the source is $g(1+2N)=0$. For $i=0,j=4$ the test is a $p$-th power of small core. The entry $i=1,j=3$ is the only remaining large term. Its weight is $3$, its source $g(1+3N)$ and its test index $M$. The coefficient preceding it in (1) uses $(-1)^{q-4}=-1$ and the denominator $3$. The leading term $-2c^M=-2c^p$ of the test polynomial proves (2).

The same integral operator reduction yields
$$
         g(1+3N)=-\frac{1}{2a^2}
                    \phi\bigl((Y^2X^{p-1}F_{d,2})(O)\bigr).              \tag{3}
$$
Indeed apply #17 R23 (2) to $w^2f_d\,dw$ at degree $3p-1$. In $H^G_{3p-1}$ the $X^{3p-1}$ term vanishes at $O$ by $X^p=aL$ twice and $f_d(O)=0$; the $YX^{2p-1}$ term vanishes by the preceding computation and $LF_{d,2}=2F_{d,1}$. The last term has $e_2e_{p-1}=-1/2$. This use of #17 R26 retains the actual Cartier section and does not apply its two-source final contraction to an unspecified tester.

For clarity the mother's result [R1082: The value of weight p-squared and the leading digit of the true arithmetic-point second derivative](../../../rank2-sha-infinitely-many-p/results/R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md) identifies the normalized complete-unit digit $a_{1+3N}/2=h_q/p^2\bmod p$. The same equality holds in our unsmoothed fixed frame. To track transport, write the complete smooth function as $((R_d\circ[\theta])^{u^2}/(R_d\circ[\theta u]))^{-6}$ in the local strict LT frames, with $\theta$ the unit tangent of the R20 CM isomorphism. Its weight-$q$ coefficient is $-6\theta^q(u^2-u^q)h_q(R_d)$. In the special fiber $[\theta]$ commutes with $\Delta$, its tangent is $\bar\theta$, and its derivative in strict invariant coordinates is that scalar. Hence in the degree $3N$ differential coefficient it can only mix the coefficients with indices $1,1+N,1+2N,1+3N$. The first three vanish as above, and the last is multiplied by $\bar\theta^{1+3N}=\bar\theta$. The induced factor for the full smoothing is therefore $-6\bar\theta(\bar u^2-\bar u)$, equal to the reduction of its weight-$q$ factor and nonzero. The mother's elementary first-division coefficient proof uses the complete elliptic norm unit, its vanishing weight-one moment and first Mellin derivative, and $p^2\mid h_q$; all are valid for both original twists by the #17 original cofactor comparison. Thus the factor cancels and $g(1+3N)=2h_q(R_d)/p^2\bmod p$ in our fixed strict frame. The threshold in (2) identifies actual large Swan with this original rank-two digit. A zero digit still permits smaller nonzero Swan and nonzero higher-precision arithmetic values. No infinite-prime nonvanishing of this digit is known here.

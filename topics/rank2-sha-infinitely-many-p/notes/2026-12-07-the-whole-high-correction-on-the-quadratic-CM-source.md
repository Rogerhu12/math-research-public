# A length-$O(p)$ computation of the whole $q+p-2$ correction for the quadratic CM source

Use the fixed curve, degree-$300$ polynomial $A$, and notation $(a,b)=(231,13552)$ of [the quadratic CM source](2026-12-07-a-rank-two-quadratic-CM-source-on-the-projective-line.md). In this note $p$ is a sufficiently large inert prime, $q=p^2$, and all algebraic roots and denominators at the fixed tame level have good reduction. Set
$$
 P(t)=1+a t^2+b t^4,\qquad h=P^{-1/2},\qquad I(t)=\int_0^t h,\quad B=I/t,\quad
 J=A'/A+A'(-t)/A(-t).
$$
For the $600$ distinct signed roots $\beta=\alpha,-\alpha$ put $m_\alpha=1,m_{-\alpha}=-1$. Thus $J=-\sum_\beta m_\beta\beta/(1-\beta t)$. In characteristic zero $J(0)=0$. The parent result gives $f_{p-1}\in p^2\mathcal O$ for every sufficiently large inert $p$, where $f_j=[t^j]JB^{-j-1}$.

Write $H=P^{(p-1)/2}$, $\mathscr H=[t^{p-1}]H$, and form the following polynomial over the residue field:
$$
 T(t)=\sum_{\substack{0\le i\le2p-2\\i\ne p-1}}
             \frac{[t^i]H}{i+1}\,t^{i+1}.
$$
Supersingularity gives $\mathscr H=0\bmod p$. Differentiation $\partial_a$ below means formal differentiation in $a$ at fixed $b$ before evaluation. Then $\partial_a\mathscr H\ne0\bmod p$ and the high term in the true third digit is
$$
 f_{q+p-2}\equiv[t^p]\left\{
 -\frac {h(t)}{B(t)}
     \sum_\beta\frac{m_\beta\beta^p T(\beta^{-1})}{1-\beta^p t}
 +\frac {tJ(t)}{\partial_a\mathscr H}\,\frac{\partial_aB(t)}{B(t)}
                   \right\}\pmod p.                              \tag{1}
$$
Only coefficients through degree $2p-2$ of $H$, through degree $p$ of the displayed rational power series, and $600$ fixed marks enter. In the first quotient $B$ retains its genuine coefficient $[t^{p-1}]h/p$; this one coefficient may require reduction modulo $p^2$ before division. Coefficients of $\partial_a B$ through degree $p-3$ suffice since $J=O(t^2)$. No $p^2$-length truncation and no moving pole are used in (1). This length counts coefficient ranges, without asserting a linear bit complexity for polynomial arithmetic.

## Cartier sections and the divided exceptional row

For a series $g$, let $C_r g=\sum_{i\ge0}[t^{pi+r}]g\, t^i$ for $0\le r<p$; this operator leaves coefficients alone. In characteristic $p$ one has $h(t)=H(t)h(t^p)$. In particular $C_{p-1}h=\overline{\mathscr H}\,h=0$. One way to see the vanishing directly is the height-two formal group of the supersingular curve: on the rational parameter $\tau$, the multiplication series $[p](\tau)$ is $-\tau^q\bmod p$; the degree-$p$ coefficient modulo $p$ is $[t^{p-1}]h$ in the logarithm coordinate $I=\int h$. Indeed the coefficients of $I$ in degrees $<p$ are integral, and in its inverse the degree-$p$ coefficient has valuation $\ge-1$, which gives no other surviving term in $I^{-1}(pI)$. It follows that $b_j=[t^j]B=[t^j]h/(j+1)$ is integral through degree $q+p-2$ except possibly at $j=q-1$, where $v_p(b_j)\ge-1$. Write $B^*=B-b_{q-1}t^{q-1}$.

In the coefficient of $JB^{1-p-q}$ of degree $q+p-2$, at most one copy of the removed term occurs. Its contribution is
$$
 (1-p-q)b_{q-1}[t^{p-1}]J(B^*)^{-p-q}.
$$
At this last degree $(B^*)^{-q}\equiv1\bmod p^2$ (the series is integral here and even, so its logarithm truncated at this degree is integral). The remaining coefficient is $f_{p-1}\equiv0\bmod p^2$, giving zero after reduction even with $b_{q-1}$. Frobenius and $B(t^q)=1+O(t^{2q})$ now give
$$
 f_{q+p-2}\equiv[t^p]\,\frac{C_{p-2}(JB^*)}{B(t)}\pmod p.         \tag{2}
$$
For $r\ne p-1$ one has at the necessary indices
$$
 C_r B^*=(H_r+tH_{r+p})\,h/(r+1),\qquad H_i=[t^i]H
$$
by $h=Hh(t^p)$. There is one exceptional product in $C_{p-2}(JB^*)$, namely $t(C_{p-1}J)(C_{p-1}B^*)$. On our coefficient field the $p$-power exchanges the two signed root sets. It follows that $C_{p-1}J=-J$. Only the coefficients of $C_{p-1}B^*$ through degree $p-3$ are therefore needed. They equal those of $t^{-1}\int_0^t R(u)\,du$, with $R=C_{p-1}(h)/p\bmod p$ formed by first taking the integral section in characteristic zero.

We determine $R$. With $Q=(P(t)^p-P(t^p))/p$ one has
$$
 h(t)\equiv H(t) h(t^p)\left(1-\frac{pQ(t)}{2P(t^p)}\right)\pmod{p^2}.
$$
Hence
$$
 R=h\left(\frac{\mathscr H}{p}-\frac{\Lambda(t)}{2P(t)}\right),
 \qquad \Lambda=C_{p-1}(H Q).
$$
The polynomial $\Lambda=\Lambda_0+\Lambda_2 t^2+\Lambda_4 t^4$ has degree at most four. The reciprocity of $1+a t^2+b t^4$ gives
$$
 [t^{5p-1}]P^{(3p-1)/2}=b^p[t^{p-1}]P^{(3p-1)/2}.
$$
The corresponding coefficients of $H P(t^p)$ are $b\mathscr H,\mathscr H$. Subtracting and dividing by $p$ gives $\Lambda_4=b\Lambda_0\bmod p$, since $[t^{p-1}]P^{(3p-1)/2}\equiv\mathscr H\equiv0\bmod p$. Because $\partial_a h=-t^2h^3/2$ this leaves
$$
 R=s h+w\,\partial_a h,\qquad
 s=\mathscr H/p-\Lambda_0/2,\quad w=\Lambda_2-a\Lambda_0.
$$
To identify $w$ without a divided Hasse calculation, compare degrees $p-1$. The left side has coefficient $[t^{q-1}]h/p\equiv-1\bmod p$: below degree $q$ the coefficients of $I$ and its inverse are integral by the preceding supersingularity calculation, and in degree $q$ their valuations are $\ge-1$. In $I^{-1}(pI)$ its degree-$q$ coefficient modulo $p$ is consequently $[t^{q-1}]h/p$. This is $-1$ because $[p](t)=-t^q\bmod p$. On the right the $s$-term is zero in this degree, and $[t^{p-1}]\partial_a h=\partial_a\mathscr H\bmod p$ by $h=Hh(t^p)$. Thus $w\partial_a\mathscr H=-1$. In the required range
$$
 C_{p-1}B^*=sB-\frac{\partial_a B}{\partial_a\mathscr H}.
$$
After division by $B$, the $s$-contribution has coefficient $-s[t^{p-1}]J=0\bmod p$, using $[t^{p-1}]J=-2\sum\alpha^p\equiv0$.

## Summing all the other rows

For $r\le p-2$ use $C_{p-2-r}J=-\sum_\beta m_\beta\beta^{p-1-r}/(1-\beta^p t)$. Summing the nonexceptional sections yields
$$
 -h\sum_\beta m_\beta\frac{U_\beta+t V_\beta}{1-\beta^p t},
 \quad
 (U_\beta,V_\beta)=\sum_{r=0}^{p-2}\frac{\beta^{p-1-r}}{r+1}(H_r,H_{r+p}).
$$
Here $U_\beta+\beta^{-p}V_\beta=\beta^pT(\beta^{-1})$. Replacing each numerator by its evaluation at $\beta^{-p}$ leaves the polynomial constant $\sum_\beta m_\beta V_\beta/\beta^p=0$: whenever $H_{r+p}\ne0$ the index $r$ is odd, so the summand in $\beta^{-r-1}$ cancels under $\beta\mapsto-\beta$. Combining with the exceptional section in (2) proves (1).

To use (1), one still needs its combination with the true low term $f_{p-1}$ in (8) of the parent note. The factor $h/B=1+t(\log B)'$ makes the high contribution at most linear in $\log B$ and $\partial_a\log B$ after coefficient integration by parts. In particular $[t^p](t g'\log B)=-[t^p](t g(\log B)')$ in characteristic $p$ for regular $g$ in the indicated truncation. The low correction $[t^{p-1}]J(\log B)^2$ remains present in the full digit.

An exact independent loop comparing the original long coefficient with the sectional computation for a test differential at $p=13,17,19$ is in [the check script](../scripts/check_minus_seven_quartic_cartier.js). One test uses $(1-\delta t^{21})/(1+\delta t^{21})$. A second combines the degree-three and degree-five test units with integral powers chosen to make the actual low coefficient vanish modulo $p^2$. The exceptional correction contributes $7,4,6$ respectively in these tests, and the original and reduced high coefficients are $10,16,11$. These checks test the reduction itself. The units used in the tests are distinct from the native one.

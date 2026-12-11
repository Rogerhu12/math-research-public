# The first changing coefficient and linear odd-trace matchings above the square height scale

**Proved.** Take one adjacent surface $B_\alpha$ from each of any $m$ different classes of the original [rational fourfolds](R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md). There is no pole assumption. Put $H=h(J)$, the absolute logarithmic height of the invariant of the non-CM exceptional curve at $p$. If
$$
                            H\ge p^{2+\delta}
$$
for any fixed $\delta>0$, and $p$ is sufficiently large, the matching of distinct graph labels, rational primes and CM discriminants with **odd trace** from [the conic unit equation](R2119-a-conic-unit-equation-for-many-odd-trace-contacts-and-local-agreement-of-the-two-sign-fields.md) has size at least $c m-C$ for absolute positive constants. In particular the full family forces $\gg p$ distinct contacts with that theorem's local sign agreement. In fact the multiplicative rank of the ratios below is at least
$$
                    m-1-O\left(\frac{m p^2\log(2p+H)}{H}\right).   \tag{1}
$$
If $H\ge C_0p^3\log p$ for a sufficiently large absolute $C_0$, the $m-1$ ratios are multiplicatively independent.

## 1. Complementary theta sections

Use the notation, transformation formula and period coordinates in [the even-trace height theorem](R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md). Instead of the four diagonal theta characteristics take the six even characteristics $(l,l')$ made of distinct even refinements of the two binary planes. Put
$$
                        T_\alpha=\prod_{l\ne l'}\theta_{(l,l')}^8 ,
$$
where both indices are even on their planes. This is the complementary product among all ten even theta nulls. The rational descent in §1 there works unchanged, since the set is stable under simultaneous change of binary basis and exchange. The interior zeros are exactly the separating products with the two binary planes **not** exchanged by the marked involution. These are the odd-trace contacts by the projector calculation of [the adjacent graphs](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md). All ratios to a fixed base are nonzero rational numbers at the given point.

We show that an integer vector $n\ne0$ of sum zero giving $\prod_\alpha T_\alpha(E)^{n_\alpha}=1$ satisfies
$$
                       H\ll p^2\log(2+\|n\|_1).                    \tag{2}
$$
This improvement in the dependence on the coefficients uses a common leading term followed by an injective additive coefficient.

## 2. The expansion

Write $\Omega=(\tau I+B)/p$ with the even lift of §2 of the even-trace height theorem, and set
$$
 \begin{aligned}
       t&=\exp(2\pi i\tau/p),\qquad \zeta=\exp(2\pi i/p),\\
       A&=\exp(\pi i B_{11}/p),\qquad D=\exp(\pi i B_{22}/p),\\
       x&=B_{12}\bmod p,\qquad y=(B_{11}-B_{22})/2\bmod p,\\
       C_j&=(\zeta^j+\zeta^{-j})/2 .
 \end{aligned}
$$
Then $A/D=\zeta^y$ and $AD$ is independent of the slope in this chart. The expansion has the form
$$
         T_\alpha=16^8 (AD)^4 t^4
             \left(1+8AD\,P_{x,y}t+O(|t|^{3/2})\right),\qquad
            P_{x,y}=8-8C_x-8C_y-4 C_x C_y .                        \tag{3}
$$
To check it, write the elliptic even labels as $00,01,10$ in the half-characteristic convention. First work before taking eighth powers. The two constants with first vector zero and second vector $01$ or $10$ have initial terms $1\pm2(A-D)t^{1/2}-4ADC_x t$. Their product contributes
$$
                        -8ADC_x-4(A-D)^2
$$
to the relative coefficient of $t$. For the first vector $10$, the two choices of the second coordinate in the second vector give opposite relative terms $\pm2D\cos(\pi B_{12}/p)t^{1/2}$, and each gives $A^2t$ from the first coordinates of absolute value $3/2$. Their product contributes $2A^2-4D^2\cos^2(\pi B_{12}/p)$. For first vector $01$ interchange $A,D$. The sum is $AD\,P_{x,y}$ by $A/D+D/A=2C_y$. The product of initial monomials of all six is $16\exp(\pi i\operatorname{tr} B/(2p))t^{1/2}$, proving (3). The error is absolute for sufficiently small $|t|$ by bounding the Gaussian tails. At primes away from $2p$ the expansions after removing the initial monomial are integral in $t^{1/2}$; in particular the ratios have no vertical orders there. Their cusp orders are zero.

## 3. Strict dominance of the axis coefficients

Use a common trace-zero generator $\eta$ of the nonsplit Cartan algebra, $d=\eta^2$ a nonsquare. If $\alpha=u+v\eta$ then
$$
               x=(v\eta_{21})^{-1},\qquad y=-ux,\qquad
                              x^2+y^2=d/\eta_{21}^2 .
$$
The right hand side is a fixed nonsquare. Both $x,y$ are nonzero. Changing cusp multiplies the full list by one common scalar. A surface class corresponds to one choice of the absolute first coordinate (meaning modulo sign). The other adjacent slope $\beta=(\alpha-1)/(\alpha+1)$ interchanges the two coordinates up to signs by the formulas in the adjacent-graphs theorem. More explicitly for $\alpha=(a-\eta^{-1})/b$ we have $(x,y)=(-bd,ad)/\eta_{21}$. Thus our selected list consists of distinct orbits under coordinate signs and interchange.

Suppose $\sum n_\alpha P_{x,y}=0$ at $\zeta$. Regard the sum as a rational polynomial in a formal $p$-th root, with exponents reduced modulo $p$. At the trivial root the sum is also zero since $\sum n_\alpha=0$. Irreducibility of the cyclotomic polynomial implies that every coefficient is zero. Choose a pair with maximal $|n_\alpha|>0$ and look at exponent $x$. The two axis terms $-8C_x,-8C_y$ contribute $-4n_\alpha$ or $-8n_\alpha$ there. No other pair contributes an axis term since the norm and one coordinate determine the other up to sign.

The four mixed exponents in any pair are $\pm x\pm y$, each of coefficient $-1$ before weighting. A specified nonzero exponent $r$ is possible for at most one orbit: after changes of signs the two entries have sum $r$ and a fixed sum of squares, determining the unordered pair. Within that orbit a nonzero mixed exponent occurs at most once since both entries are nonzero. Thus the entire mixed contribution has absolute value at most $\max |n_\alpha|$. This contradicts the axis coefficient. We have proved
$$
              0\ne U=8\sum_\alpha n_\alpha P_{x,y}\in\mathbf Z[\zeta],
       \qquad \max_\sigma|\sigma U|\ll \|n\|_1 .                    \tag{4}
$$
The possible factors $AD$ in (3) are units, and the change of chart merely conjugates $U$.

## 4. Simultaneous pole and archimedean bound

At every true pole $q$ use $v_q(t)=M_q=-v_q(J)/p$. As in the preceding height theorem $q\nmid2p$. The relation with the common initial monomials canceled has coefficient $AD\,U$ at $t$. Dividing the identity minus one by $t$ gives valuation at least $M_q/2$ for a conjugate of $U$. The congruence is valid for negative integer exponents as well by inversion of the integral unit series. Hence
$$
               \log\operatorname{den}(J)\le 2p\log|N( U )|
                              \ll p^2\log(2+\|n\|_1),
$$
using the absolute norm from the cyclotomic field and (4).

At infinity take the usual fundamental-domain parameter and write $L=1+\|n\|_1$. If $L |t|^{1/2}$ is not small, $\operatorname{Im}\tau\ll p\log(2L)$. Otherwise multiplication of the series in (3) has error $O(L^2|t|^{3/2})$ after the linear term. For example expand the convergent logarithms when $L|t|^{1/2}$ is bounded by a sufficiently small absolute constant, then exponentiate. Thus at a suitable embedding $|\sigma U|\ll L^2|t|^{1/2}$. The nonzero integral norm and (4) give $|\sigma U|\ge (C L)^{-(p-2)}$ upon increasing an absolute $C$. This proves $\log^+|J|\ll p^2\log(2L)$ and establishes (2).

## 5. From relations to actual support

For $m\ge2$ take $m-1$ ratios to the last member. The polynomial height bound from §4 of the even-trace height theorem gives $h(T_\alpha/T_{\alpha_0})\ll p^{O(1)}(1+H)$ at the point, the only change being the fixed weight and the number of factors. Write $r$ for the multiplicative rank. For integer exponents in $[0,B]$ the resulting products are determined by their signs and by $r$ independent valuation coordinates, each bounded by $m B p^{O(1)}(1+H)$. For $B=\lfloor\exp(c H/p^2)\rfloor$ with a sufficiently small absolute $c>0$, two distinct exponent vectors cannot give the same product: their difference, completed by the base exponent, has norm at most $2mB$, contradicting (2) since $H/p^2\ge p^\delta$. Counting products therefore gives
$$
                 (m-1)\log(B+1)\le \log 2+
                   r(\log B+O(\log(2p+H))) .
$$
This proves (1), including independence when the error is strictly below one. For $H\ge C_0p^3\log p$ the same proof applies directly by taking $C_0$ sufficiently large.

Finally, if $a$ rational primes and $b$ discriminants cover all incidences of retained graph labels, the rank of their ratios is at most $2+a+b$. This uses §1, absence of cusp and vertical orders away from $2p$ by (3), and the single order vector per CM order on the unmarked normalizer from §5 of the even-trace height theorem. Each incidence has the odd-trace local sign agreement of the conic theorem. Removing the labels of a maximal matching of size $s$ leaves rank at least $m-s-1-o(m)$ and at most $2+2s$, proving the linear claim.

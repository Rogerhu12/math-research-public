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
Only coefficients through degree $2p-2$ of $H$, through degree $p$ of the displayed rational power series, and $600$ fixed marks enter. For a general test source the first quotient retains its genuine coefficient $[t^{p-1}]h/p$. The final section proves that its multiplier vanishes for the full native source. Coefficients of $\partial_a B$ through degree $p-3$ suffice since $J=O(t^2)$. No $p^2$-length truncation and no moving pole are used in (1). This length counts coefficient ranges, without asserting a linear bit complexity for polynomial arithmetic.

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

## The last divided Hasse coefficient vanishes from the native answer

For this particular divisor the coefficient of $t$ in
$$
 g(t)=\sum_\beta\frac{m_\beta\beta^p T(\beta^{-1})}{1-\beta^pt}
$$
is zero for every sufficiently large inert $p$. Thus (1) uses $B$ only through degree $p-3$. In particular its entire right side can be computed in characteristic $p$ without lifting $[t^{p-1}]h$ modulo $p^2$. Here the symmetry in $\beta$ makes $g$ odd, but a separate central $L$-value is needed to eliminate its linear term.

**Recovering the coefficient.** The preceding calculation gives
$$
 g_1=-[t^{2p-2}]JB=-f_{2p-2}\pmod p.
$$
Indeed the left side before the final division by $B$ is $C_{p-2}(JB^*)$, whose linear coefficient has original index $2p-2$. The exceptional term there starts in degree at least three, $h(0)=1$, and $g(0)=0$. Also $B^{2p}\equiv B(t^p)^2=1$ through degree $2p-2$ by the evenness of $B$ and integrality in this range. The asserted identification follows.

**The single-pole reduction.** On the original short Weierstrass model, use the uniformizer $z=\int dx/(2y)$, and $D=d/dz$. It differs from $I(\tau)$ by a factor $\pm2$, a unit at the primes in question; absence of a coefficient in one is equivalent to absence in the other. Write $a_T$ for the completed Weierstrass zeta value at a fixed prime-to-$p$ torsion point. It is algebraic with the correct Galois action: for $m\equiv1$ modulo its order, $m>1$, one has
$$
 a_T=g_m(T)/(1-m),\qquad g_m=(1/m)D\log\psi_m=\zeta(mz)-m\zeta(z),
$$
where $\psi_m$ is the usual division polynomial. Completion adds a real-linear function to $\zeta$, which cancels in this identity. These values are integral after a fixed finite exclusion for the finite set of marks; $m=309$ works for all of them.

The fixed elliptic logarithmic derivative of the full function is
$$
 D\log\Phi(z)=\sum_T\chi(T)a(z-T),
$$
where $\chi(T)$ denotes the actual $\pm1$ multiplicity. Both differentials have the same residues; the right side is meromorphic since the antiholomorphic terms in the completed zeta function cancel by zero degree. Its periods have zero real parts: the completed zeta is the complex derivative of the real, periodized logarithmic norm of the reduced theta function. The left side also has purely imaginary periods. A holomorphic differential with zero real periods on both generators of a complex elliptic lattice is zero. In particular $\sum_T\chi(T)a_T=0$ by $J(0)=0$.

Let $F_n$ be the odd elliptic function with only pole $O$ and principal part $z^{-n}$, for odd $n=2p-1$. It is $D^{n-1}\zeta/(n-1)!$ in characteristic zero. It is integral in reduction here: the formal curve parameter and its inverse are integral through any degree $<q$ by the logarithm calculation above. The meromorphic monomials $x^i y$ have successively odd leading pole orders $2i+3$ and leading coefficient $-1$. Subtract their smaller odd principal parts successively to construct $F_n$ integrally; there is no simple remainder because the residue of a meromorphic differential with a single pole is zero. The reduction still has the prescribed principal part. Only a finite jet of the parameter through degree $<q$ is needed.

In characteristic $p$ define the rational function $S$ by $\bar g_p=-S^p$. To see it exists, the division polynomial $\psi_p$ reduces to a nonzero constant on a supersingular curve: the division-polynomial multiplication formula has denominator $\psi_p^2$, whose zero divisor away from $O$ is the nonzero $p$-torsion, and the coprime multiplication coordinates are valid in good reduction (equivalently use $\operatorname{div}(\psi_p)=[p]^*(O)-p^2(O)$ for the normalized division section). Thus $g_p$ is integral at the generic point of the special fiber and its reduction has only a pole at $O$, of order at most $q$. Also $Dg_p=p(x-[p]^*x)$, so its reduction is a $p$-th power. The negative sign is chosen for the leading coefficient: for a fixed nonzero tame point $R$, put $\rho(P,R)=\zeta(P+R)-\zeta(P)-\zeta(R)$. It is the algebraic chord-slope function, with leading term $-z^{-1}$ at $O$. The identity
$$
 g_p(P+R)-g_p(P)-g_p(R)=\rho(pP,pR)-p\,\rho(P,R)
$$
reduces to $-\rho(P,R)^q$, since $[p]=-\operatorname{Fr}_q$ on the special fiber and the short model is defined over $\mathbf F_p$. This makes the leading term of $S$ equal to $z^{-p}$. The same Frobenius relation and the algebraic formula for $a_T$ give
$$
 S(T)=a_T^p,\qquad \bar g_p(T)=\overline{a_{pT}-p a_T}=-a_T^q
$$
with values on the right read in the residue field.

Finally $dS=-\mathcal C(x\,dz)=c\,dz$, where $\mathcal C$ is Cartier. In fact lift $S$ rationally near the generic point; reduction of $dg_p/p$ followed by Cartier gives $-dS$, since $g_p$ agrees with minus the lift's $p$-th power modulo $p$ and Cartier kills exact differentials. The term $[p]^*x=x^q$ contributes zero as $\mathcal C(dz)=0$. Also $\mathcal C(x\,dz)$ is holomorphic (the only possible pole has order two and residue zero). The constant $c$ is nonzero: otherwise $S$ would be a $p$-th power of a function with a single pole of order one on a genus-one curve.

Using $Dz=1$ to the required jet order, $S=z^{-p}+cz+d_p z^p+O(z^{p+1})$ since its derivative is constant and it is odd. More precisely its next possible nonzero terms after $z^p$ have exponents at least $2p$ in the finite range in question. With $x=z^{-2}+O(z^2)$, $y=-z^{-3}+O(z)$, comparison of all principal parts gives the global identity
$$
 cF_{2p-1}=S x^p+y^p-d_p S.
$$
Both sides are odd, so the possible constant is zero. Taking the complete true tame sum kills the last term by $\sum\chi a_T=0$. Up to a nonzero parameter factor and sign, $f_{2p-2}$ is therefore the reduction of $c^{-1}\big(\sum_T\chi(T)(x(T)a_T+y(T))\big)^p$.

**The fixed central value.** Let $A_\Lambda$ be the fundamental area of the complex lattice divided by $\pi$, and denote the completed zeta by $a(z)=\zeta(z)-s_2 z-\bar z/A_\Lambda$. In the shifted Kronecker theta function $\Theta_{T,0}(z,w)$ the coefficient of $w$ at the moving argument $z$ is
$$
 \frac12\left((\zeta(T+z)-s_2(T+z)-\bar T/A_\Lambda)^2
              -x(T+z)+\text{constant}\right).
$$
This follows by Taylor expansion of the reduced theta quotient. Hence its coefficient of $zw$ is $-a_T(x(T)+s_2)-y(T)$. In the two-argument convention of [Bannai–Kobayashi–Tsuji, Theorem 2.5 and Definition 2.3](https://www.numdam.org/item/10.24033/asens.2119.pdf), the same coefficient equals $K_3^*(T,0,2)/A_\Lambda$. The $s_2$-term sums to zero. Summing over the primitive torsion marks identifies $\sum_T\chi(T)K_3^*(T,0,2)$ with a nonzero period factor times $L(\bar\psi^3,2)$. Indeed use $T=b\Omega/(44\delta)$ and sum the shifted lattice cosets first in the half-plane of absolute convergence, then continue to $s=2$. Their sum is proportional to $\sum_{u\ne0}\chi(u)\bar u^3/|u|^{2s}$, with $\chi$ set to zero away from units of the residue ring. Class number one and $\chi(u)^3=\chi(u)$ give the assertion.

We verify its sign. For $r=1,3$ the primitive finite character is the same $\chi$; consider the theta sum with harmonic polynomial $\bar u^r$ and Gaussian on each class of $u\bmod\mathfrak f$. In Poisson summation on these cosets the transform of the harmonic Gaussian contributes $(-i)^r$ under the real Euclidean character $e^{-2\pi i\operatorname{Re}(x\bar y)}$. The dual lattice is generated over $\mathcal O_K$ by a real scalar since $\mathfrak f=(44\delta)$ and the different is $(\delta)$. The sign of that real scale has identical odd powers for $r=1,3$. The finite transform of $\chi$ is its same Gauss sum times $\chi$ of the dual index: multiplication by a unit permutes the finite sum and the character is real, conjugation invariant and primitive. A nonunit frequency gives zero by primitivity. Positive scale factors account only for the powers of the conductor and the gamma factors in the Mellin transform. Thus the two functional-equation signs have ratio $(-i)^2=-1$. The $r=1$ sign was $+1$, so $L(\bar\psi^3,2)=0$ at the center of the weight-four form. This kills the fixed mixed tame sum and proves $g_1=0$.

As a separate check, at $p=307\equiv-1\bmod308$ the $2400$ actual primitive marks lie in $\mathbf F_{307^2}$. [The exact finite-field certificate](../scripts/check_minus_seven_native_g1.js) constructs the ramified $7$-subgroup and both split characters at $4$ and $11$. It verifies the four-point fibers, both Frobenius and inversion on the signed roots, the literal zero of $M_1$, and the zero of $g_1$. The vanishing of the first usable third or fourth local digit does not follow from this auxiliary coefficient.

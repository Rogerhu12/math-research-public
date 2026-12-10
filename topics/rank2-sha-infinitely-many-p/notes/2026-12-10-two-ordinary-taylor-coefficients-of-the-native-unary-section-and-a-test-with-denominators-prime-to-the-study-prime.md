# Two ordinary Taylor coefficients of the native unary section and a test with denominators prime to the study prime

Let $E:y^2=x^3+225$ and use the actual scalar-five spherical section of $E_{225}$ on $E_1:y^2=x^3+1$. Its fixed degree is $90$. In the notation of [the degree-fourteen calculation, (2)–(4)](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) it is $U=(x\sigma^2)^{45} P(x^{-3})$, where $P(0)=0$, $[t]P=35$, and $P$ includes the original high mark at three, the dyadic low mark and the cubic mark at five. Define fixed rational series in $t=w^6$, $w=x^{-1/2}=z+\cdots$, using the additive Néron parameter $z$ of $E_1$:
$$
 \begin{split}
  D=(1+t)^{-1/2}=\sum_{j\ge0}d_jt^j,\qquad
  V=z/w=\sum_{j\ge0}\frac{d_j}{6j+1}t^j,\\
  H=w\zeta(z)=-\sum_{j\ge0}\frac{d_j}{6j-1}t^j,\qquad
  L=\sigma(z)/w,\qquad 6tL'/L=DH-1,\\
  C=P L^{90}D,\qquad \mathcal F=C-(1+6t\partial_t)(C\log V).
 \end{split}                                                        \tag{1}
$$
In particular $C_0=[t^0]C=0$. All these series, including $\mathcal F$, are independent of the prime. Write $C_i=[t^i]C$. Take any sufficiently large good split prime $p=6k+1$. Put $V_0=V-d_k t^k/p$, and define the following element of the residue field:
$$
 \begin{split}
       l_k&=[t^k]C\log V_0,\\
       y_p&=[t^{2k}]C V_0-d_k l_k\pmod p.                           \tag{2}
 \end{split}
$$
The inputs to (2) have a direct calculation over $\mathbf F_p$. In particular it uses neither a lift of a coefficient modulo $p^2$ nor division by $p$. We prove
$$
 \begin{array}{ll}
 \Sha(E/\mathbf Q)[p^\infty]\text{ infinite}
      &\Longrightarrow\ [t^k]\mathcal F\in p^2\mathbf Z_{(p)}
                           \text{ and }y_p=0,\\[2mm]
 y_p\ne0 &\Longrightarrow\ \Sha(E/\mathbf Q)[p^\infty]\text{ finite}.
 \end{array}                                                       \tag{3}
$$
Moreover on a fixed completely split Chebotarev set of rational primes,
$$
       y_p\ne0\quad\Longleftrightarrow\quad
                    v_p([t^k]\mathcal F)=1.                         \tag{4}
$$
This latter equivalence compares two finite tests. It leaves open the primes at which the ordinary derivative is nonzero and both tests vanish.

## Marked central values and the two integral orders

Write $r=p-1$ and $h_m=m![z^m]U$. The [absolute primitive central-value formula, (1)](2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) gives fixed nonzero algebraic $a,b$ such that the primitive diagonal central value of the original curve is $H_E(m)=a b^m h_m^2$ for all $6\mid m$. The original degree-$360$ chart in that formula differs by a fixed rescaling and $z\mapsto2z$ from (1); these change $a,b$ by fixed factors only. This identity includes the entire positive Hermite factorial and the two weights modulo twelve. We omit primes of the fixed denominators and numerators of these factors.

Let $A(T)$ be the bounded integral anticyclotomic Katz series of $E$ in the Néron marking. With the notation of [the ordinary primitive interpolation, (4)–(5)](2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), for $m=hr$, $h>0$, it gives
$$
 A(v^h-1)=\frac{\Omega_p^{2m+1}N(f)^m}{6} E_p(m) \,a b^m h_m^2,
 \qquad v_p(v-1)=1.                                                \tag{5}
$$
Here $f=(90)$ in the fixed generator convention, $\Omega_p$ is the unit formal CM period, and $E_p(m)=(1-\psi_m(\mathfrak p)/p)(1-\psi_m^{-1}(\bar{\mathfrak p}))$ for $\psi_m=\varphi(\varphi/\bar\varphi)^m$, with the chosen ordinary embedding. Both terms subtracted from one have valuation $m$ at that embedding. Application of this ordinary comparison to the positive pair with target $225$ is made explicitly in [the two positive binary axes](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). The lower bound on $\operatorname{ord}_0 A$ is two for this rank-two curve. If the entire usual primary group is infinite, that order is at least four, by ordinary control and parity. The [mixed-height calculation, (10)](2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) also identifies order exactly two with a finite usual primary group on this curve.

All factors other than $h_m$ on the right of (5) are units here. Hence $h_r,h_{2r}\in p\mathbf Z_{(p)}$ always, and both are in $p^2\mathbf Z_{(p)}$ if the usual primary group is infinite. This gives the two distinct Taylor scales
$$
 \frac{[z^r]U}{p},\qquad [z^{2r}]U \quad\text{integral, and zero modulo $p$
 under the infinite-primary hypothesis}.                          \tag{6}
$$
Indeed $r!$ is a unit and $(2r)!$ has valuation one. It is precisely the extra factorial at the second weight that permits the second test without a divided characteristic-zero coefficient.

## Removing the one singular term in the elliptic logarithm

The formal coefficient residue for $z=wV$ and $dz=D\,dw$ gives
$$
              [z^{6i}]U=[t^i]C V^{-(6i+1)}.                         \tag{7}
$$
Through degree $2k<p$, the series $D,H$ are integral at $p$: no $6j-1$, $1\le j\le2k$, is a positive multiple of $p$. The differential equation in (1), with $L(0)=1$, constructs $L$ in these degrees by divisions by $6j$, all units. Thus $C$ is also integral there. Exactly one coefficient of $V$ in this range can have a $p$ in its denominator, and $V_0$ with that coefficient deleted is integral through degree $2k$. Its logarithm in these degrees involves only integers smaller than $p$ as denominators.

At $i=k$ the factor $C_0=0$ removes the singular term even before reducing. Expanding $V_0^{-p}$ gives
$$
 [z^r]U\equiv C_k-p l_k=[t^k]\mathcal F\pmod {p^2}.                \tag{8}
$$
In particular $C_k\in p\mathbf Z_{(p)}$ by (6); write $x_p=C_k/p-l_k\bmod p$. Notice that the term $l_k$ has survived. Discarding it would replace the physical additive coordinate with $w$ in the divided coefficient.

At $i=2k$ the exponent in (7) is $1-2p$. The square of the deleted monomial is again killed by $C_0=0$. There is an exact identity
$$
 [z^{2r}]U=[t^{2k}]C V_0^{1-2p}
             +(1-2p)\frac{d_k}{p}[t^k]C V_0^{-2p}.                 \tag{9}
$$
The first term reduces to $[t^{2k}]C V_0$. In the second retain $V_0^{-2p}\equiv1-2p\log V_0\bmod p^2$. Since $C_k\equiv0\bmod p$ the result is
$$
          [z^{2r}]U\equiv [t^{2k}]C V_0+d_k(C_k/p-2l_k)
                      = y_p+d_k x_p\pmod p.                         \tag{10}
$$
Equations (6), (8) and (10) prove (3). Pair the indices $i$ and $2k-i$ in the first term of (2). The exceptional middle term has already been removed; $6(2k-i)+1\equiv-(6i+1)\pmod p$, and $d_j\equiv\binom{3k}{j}\pmod p$ for $0\le j\le2k$. The resulting finite formula, preserving the actual old polynomial, is
$$
 y_p=\sum_{i=0}^{k-1}
     \frac{d_i C_{2k-i}-d_{2k-i}C_i}{6i+1}
       -d_k[t^k]C\log\!\left(\sum_{i=0}^{k-1}\frac{d_i}{6i+1}t^i\right)
       \quad\text{in }\mathbf F_p.                                 \tag{11}
$$
The series inside the logarithm has constant one and its omitted degree $k$ term could not affect the product because $C_0=0$.

## The two nonzero directions on a fixed splitting set

Let $M$ be a fixed finite Galois field containing $K$, $a,b$ from (5), and a sixth root of $225$. Use good primes splitting completely in this field outside the preceding fixed exclusions. In particular $b^{p-1}\equiv N(f)^{p-1}\equiv1$ at the chosen reduction. Let $\mathrm{Ha}_E$ be the ordinary Hasse invariant for the Néron differential of $y^2=x^3+225$, as a scalar in $\mathbf F_p^\times$. In the strict local coordinate $w=x^{-1/2}$ at $O$ its value is the coefficient of degree $p$ of the reduced $[p]$ law. It is
$$
         \mathrm{Ha}_E=\binom{(p-1)/2}{k}\,225^k=d_k\,225^k=d_k
                   \quad\bmod p.                                   \tag{12}
$$
The binomial follows either by extracting $x^{p-1}$ in $(x^3+225)^{(p-1)/2}$ or by taking the coefficient of $w^{p-1}$ in the invariant differential. The last equality uses the sixth root in $M$. It follows in particular that $d_k\ne0$. The inverse ordinary formal-group isomorphism from the multiplicative formal group to the marked curve has derivative $\Omega_p$ in the interpolation convention (5). Compare the degree-$p$ terms in $[p]_E(\iota(T))=\iota([p]_{\mathbb G_m}(T))$ modulo $p$: this gives $\mathrm{Ha}_E\bar\Omega_p^p=\bar\Omega_p$, with $\bar\Omega_p$ the residue in the unramified coefficient field. Thus $\bar\Omega_p^{p-1}=\mathrm{Ha}_E^{-1}$. The period convention is explicit in [Bannai–Kobayashi, §3.1, before (36)](https://arxiv.org/pdf/math/0610163), where the isomorphism in the other direction is $\exp(\Omega_p^{-1}\lambda(t))-1$. This determines the relative period at the two weights without setting the individual Igusa period equal to a rational number.

Integrality and $A(T)\in (T)^2$ imply $A(v^2-1)/p^2\equiv4A(v-1)/p^2\bmod p$, since $v^2-1\equiv2(v-1)\bmod p^2$. In (5) each Euler factor is one modulo $p$ at both positive weights. Wilson's congruences in the two factorials here are $r!\equiv-1$ and $(2r)!/p\equiv(p-1)!(p-2)!\equiv-1$. On substituting (8), (10) and (12) in (5), all common factors cancel and one obtains
$$
                     (y_p+d_k x_p)^2=4d_k^2 x_p^2
                          \qquad\text{in }\mathbf F_p.               \tag{13}
$$
Thus $y_p=d_k x_p$ or $y_p=-3d_k x_p$. Both slopes are nonzero for $p>3$, which proves (4). The calculation does not choose a sign of a complex Hermite square as the weight changes. Formula (11) uses only fixed series and residue arithmetic while testing the native ordinary curve. Establishing $y_p\ne0$ for infinitely many study primes is still required.

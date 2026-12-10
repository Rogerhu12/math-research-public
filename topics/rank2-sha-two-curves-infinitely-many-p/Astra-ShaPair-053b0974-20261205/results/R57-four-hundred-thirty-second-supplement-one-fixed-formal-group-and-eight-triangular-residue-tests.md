# R57.432. An intrinsic one-variable reduction and eight triangular residue tests

Keep the fixed field of R431, enlarged by the eightieth roots of unity if necessary. In this note $p$ runs through its sufficiently large completely split rational primes. Put
$$
 c_{4k+1}=4^{-k}\binom{2k}k,\qquad c_n=0\quad(n\not\equiv1\bmod4),
 \qquad \mathcal L(W)=\sum_{n\ge1}c_n^2 W^n/n.
$$
With $C_e$ as in R431 define just **one fixed rational series** for each label
$$
 H_e(W)=\sum_{80\mid j,\ j\ge0} C_e(j/2)\frac{\mathcal L(W)^j}{j!}.
                                                                    \tag{1}
$$
The series is in $\mathbf Z_p[[W]]$ for every such prime, including above the factorial break. Rationality for $j>0$ follows as in R425 §1 with the same auxiliary form, since the higher weight exceeds 9, the lower weight is at the closed critical endpoint and the nebentype is unchanged. At zero the center factors into the two quadratic twists $e,30003/e$ (R428). Rationality there follows from the rational newform modular symbol theorem with real periods, since the periods scale by $1/\sqrt{d}$ up to rational factors. For the original label the constant is zero by the rank-zero implication of the rank-zero theorem and the given ranks.

Use the fixed derivative and its normalized difference
$$
 \partial=(\mathcal L')^{-1}\frac{d}{dW},\qquad
 Q_p=\frac{\partial^p-c_p^2\partial}{p}.
$$
Both preserve $\mathbf Z_p[[W]]$. For $0\le k\le7$ define
$$
        I_{e,k}(p)=(\partial^{p-1-k} Q_p^k H_e)(0)\bmod p.            \tag{2}
$$
These are linear forms on the **modulo $p$** coefficients of (1) of indices at most $(k+1)(p-1)$, with a unit on the last entry. Only indices divisible by four occur. We prove
$$
 I_{137,0}=\cdots= I_{137,3}=0,\qquad I_{1,0},I_{73,0}\ne0.
$$
Under failure of G1 the four further tests $I_{137,4},\ldots,I_{137,7}$ all vanish. More precisely, a nonzero test of index $k$ bounds the **sum** of the dimensions of the two original usual $\mathrm{Sha}[p]$ by $k-4$. Index four certifies vanishing for both. The formulas need no choice of a local period for computation.

## 1. The squared logarithm

Use the parameter $W$ on $E_1$ with $x=W^{-2}$, $y=-W^{-3}\sqrt{1-W^4}$ at infinity. This is an integral coordinate away from two, as $-x/y=W/\sqrt{1-W^4}$. Its normalized logarithm is
$\lambda(W)=\sum c_n W^n/n$, by the invariant differential. At a split ordinary prime use the ordinary formal isomorphism in Bannai–Kobayashi [§3, pp. 35–36](https://arxiv.org/pdf/math/0610163),
$$
        \exp(\lambda(W)/b)-1\in\mathcal O[[W]],\qquad b\in\mathcal O^\times,
$$
where $\mathcal O$ is the completed maximal unramified integer ring and $\sigma$ its Frobenius.

For $f(0)=0$ over its fraction field,
$\exp(f)$ is integral if and only if $p f-f^\sigma(W^p)$ belongs to $p\mathcal O[[W]]$. Indeed for an integral exponential the Frobenius quotient is one modulo $p$ and one takes its logarithm. Conversely exponentiate the given congruence. Induct on degree $n$ by dividing the exponential by its integral truncation below $n$, preserving the quotient congruence. In degree $n$ of the new quotient the coefficient is $p$ times that of the new exponential, proving the induction.

Apply this to $f=\lambda/b$. Comparing degree $pn$ gives
$$
    c_{pn}\equiv (b/b^\sigma)c_n\bmod p^{1+v_p(n)}.
$$
Squaring preserves this congruence. Degrees prime to $p$ introduce no constraint. The converse just proved now gives the integral isomorphism
$$
        g(W)=\exp(\mathcal L(W)/b^2)-1
$$
with unit linear term. In particular the formal law of $\mathcal L$ is integral at **every** odd ordinary prime since this argument used only ordinary reduction. At an inert prime $p\equiv3\bmod4$, if $p^a\mid 4k+1$, then for each odd $r\le a$ the residue of $k$ modulo $p^r$ is $(3p^r-1)/4$. This gives a carry at that place in doubling $k$, so $2v_p(c_{4k+1})\ge a$ by the factorial valuation formula. Thus $\mathcal L$ itself is integral with integral inverse there. The same formal group law is consequently defined over $\mathbf Z[1/2]$.

## 2. The diagonal and its denominator

Average $G_e(\zeta X,Y)$ of R431 over $\zeta^{80}=1$ and call the result $G$. This keeps the desired diagonal and kills its complementary indices. Integrality in elliptic coordinates persists because the roots of unity are $p$-adic integers at these places and act as formal multipliers. Thus
$$
                  G(b\log(1+S), b\log(1+T))
$$
is integral by the inverse of the first isomorphism. Regard this as the power series of a bounded measure $\mu$ on $\mathbf Z_p^2$ via the binomial basis (Bannai–Kobayashi loc. cit.). Then
$$
       \int (xy)^j\,d\mu=b^{2j}(j!)^2[X^jY^j]G .
$$
Pushing forward by multiplication gives an integral series in one variable $V$. Indeed $\binom{xy}m$ is an integral combination of $\binom xa\binom yb$ for $a,b\le m$, by counting $m$-element subsets of a rectangle according to the sizes of their two projections, then using polynomial identity. Substituting $V=g(W)$ in this series yields
$$
 \int(1+g(W))^{xy}\,d\mu
   =\sum_{j\ge0}j![X^jY^j]G\,\mathcal L(W)^j=H_e(W)
$$
coefficientwise by R431. This proves the integrality assertion over $\mathcal O$ and hence over $\mathbf Z_p$ by rationality.

## 3. An integral operator and its last coefficient

In variable $V=g(W)$, $\partial$ is $b^{-2}(1+V)d/dV$. The latter logarithmic derivative without the scalar satisfies $D^p\equiv D\bmod p$ by acting on $(1+V)^n$ and using polynomial density in the power series topology. Also $c_p\equiv b/b^\sigma\equiv b^{1-p}\bmod p$. Hence $\partial^p-c_p^2\partial$ maps integral series to $p$ times integral series. Descent proves the assertion about $Q_p$. In particular one can reduce the operators on integral monomials first, with no division of any unknown series coefficient by $p$.

The degree of differentiation in (2) is at most $N=(k+1)(p-1)$. On $W^N$ the value before reduction is $N!/p^k$, since the leading coefficient of $\partial$ at zero is 1. This is a unit for $k\le7,\ p>8$, as $\lfloor N/p\rfloor=k$ and $N<p^2$. All terms in $\partial$ lower the degree by one modulo four, so that only multiples of four can contribute. This proves the triangular assertion.

## 4. Reading the actual groups

Put $M_i=C_e((i+1)(p-1)/2)$. Since $\partial$ acts as ordinary differentiation in $\mathcal L$, (2) becomes
$$
        I_{e,k}(p)=
       \frac1{p^k}\sum_{i=0}^k\binom ki(-c_p^2)^{k-i}M_i\bmod p.       \tag{3}
$$
For large $p$ each $M_i$ is nonzero by R429. The same trivial Kummer action as in R431 §4 applies for every multiplier $i+1$. Thus $M_i$ is a unit for the two unit labels. For the original label it has valuation at least
$4+\sum_d\dim_{\mathbf F_p}\mathrm{Sha}(E_d/\mathbf Q)[p]$
by the full length equality and the inclusion of the first layer. The asserted bounds follow from (3), including the four extra vanishing conditions under failure of G1 by parity. In particular they are restrictions on genuine coefficients of a single series in characteristic $p$, even though the expression (3) before division would require increasing precision. For a fixed $p$, nonvanishing of a test below eight does not by itself yield unbounded primes.

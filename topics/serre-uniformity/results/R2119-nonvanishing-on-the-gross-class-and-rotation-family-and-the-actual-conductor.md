# Nonvanishing on the simultaneous Gross and rotation family and an external conductor obstruction

**Proved.** Let $K=\mathbf Q(\sqrt{-d})$ be a fixed imaginary quadratic field of class number one in which two is inert, with $d>0$ square-free. Let $p\equiv3\bmod8$ be inert in $K$, $k=\mathbf Q(\sqrt{-p})$, $R=Kk$, $F_0=\mathbf Q(\sqrt{dp})$, and $n=p+1$. Let $\phi$ be the canonical Hecke character for $k$ and let $\mathcal X_1$ be the $2h(k)$ characters of the ring class group of conductor two nontrivial on its cubic kernel over the ordinary class group. Write $f_\lambda$ for the theta series of $\phi\lambda$.

Let $\nu$ be a finite order Hecke character of $K$, trivial on the rational ideles, of order $m\mid n$. Let $\sigma$ be the restriction of a rational quadratic character, possibly trivial. Assume the following, with $C$ fixed.

* At $p$, $\nu$ is tame and its character on $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ has kernel of size at most $C$.
* At all finite places away from $p$, the restriction of $\nu$ to local units has order dividing 24.
* At two, $\nu$ has conductor exponent one and $\sigma$ is unramified.

Put $B=N_{K/\mathbf Q}\mathfrak f^{(2p)}(\nu\sigma)$, the absolute norm of the conductor with the places above $2p$ removed. For all sufficiently large $p$ depending only on $K,C$, if $B\le p^{1/32}$, then
$$
 \boxed{\quad L((f_\lambda)_K,\nu^j\sigma,1)\ne 0
       \quad\text{for at least one }\lambda\in\mathcal X_1,\quad
                           j\in(\mathbf Z/m)^\times .\quad}           \tag{1}
$$
All signs in this family are positive. There is no restriction on the number of distinct primes in $m$ in (1).

**Consequence on the original curve.** Suppose a non-CM rational curve has such an exceptional $p$ with rotation field $K$, projective inertia at two of order three, and binary sign $\delta$ unramified at two. Write $L$ for its projective field and $T=\operatorname{Gal}(L/K)$. For every rotation of bounded index $n/m$ occurring on the binary-twisted Gross system, which is nontrivial on $T[3]$, one must have
$$
                         N\mathfrak f^{(2p)}(\nu\,\delta|_{G_K})
                                                    >p^{1/32}.       \tag{2}
$$
Here $p$ is sufficiently large for the fixed index bound. For a true pole, (2) applies in particular with $m=n$ whenever
$$
                    D_{2^{\omega(n)}-1}+2<p
$$
with the recurrence of [the prescribed-power theorem](R2119-simultaneous-prescribed-prime-powers-in-every-quartic-cuspidal-rotation-support.md), hence along any sequence with bounded $\omega(n)$. In this case
$$
 \prod_{\substack{q\ge5,\ q\ne p\\
      (v_qJ>0,\ 3\nmid v_qJ)\ {\rm or}\ v_q(J-1728)\ {\rm odd}}}
                         q\ \gg_K\ p^{1/64}.                          \tag{3}
$$
The odd valuations include negative ones. In particular this excludes having only triple positive contacts outside $6p$ and an even divisor of $J-1728$ outside $6p$ in the stated range. This implication does not require a bound on the orders of the poles or the size of $J$.

## 1. Common local data

Put $\xi_j=\nu^j\sigma$. Choose odd lifts of the units $j$ modulo $m$. Then $\xi_j=(\nu\sigma)^j$ with $j$ prime to the order of $\nu\sigma$. This gives identical conductors. The quadratic twist is absorbed in this character throughout. Define the algebraic character on $R$
$$
           \Psi_{\lambda,j}
                  =(\phi\lambda)\circ N_{R/k}\ \cdot\
                               \xi_j\circ N_{R/K}.
$$
Induction in stages gives $L((f_\lambda)_K,\xi_j,s)=L_R(\Psi_{\lambda,j},s)$, with center one.

The discriminants of $K,k$ are coprime. Hence $|D_R|=d^2p^2$, $D_{F_0}=dp$, and $R/F_0$ is unramified at every finite place by the discriminant formula for a biquadratic extension. The analytic conductor parameter before archimedean factors is
$$
       Q=|D_R|N\mathfrak f(\Psi_{\lambda,j})=4d^2p^4 B^2 .             \tag{4}
$$
Here are the local checks.

* Outside $2p$ the first character is unramified. The extension $R/K$ is split or unramified locally there and norm pullback preserves unit conductors, giving the factor $B^2$.
* At $p$ the character of $\xi_j$ on units has order at least $n/(2C)>4$ for large $p$. The norm for ramified $R/K$ squares on residue units, so its pullback still has order greater than two. The first character has only quadratic tame inertia there. The product has conductor exponent one at the prime of norm $p^2$.
* At two both quadratic fields are unramified quadratic, so $R$ gives two copies of the unramified quadratic local field. The two conjugate identifications put the two nontrivial cubic residue characters of the first factor against one fixed nontrivial cubic of the second. At exactly one place they cancel. At the other the conductor exponent is one, of norm 4. At the unramified place the algebraic uniformizer value is $-2$: the canonical character has value $2(2/p)=-2$ on $(2)$, the additional ring class character is trivial on the rational local scalar 2, and $\xi_j(2)=1$. Thus the reciprocal of the single Euler factor at two is always
$$
                             P(s)=1+2\cdot4^{-s}.                    \tag{5}
$$

The global sign is positive. Here is a direct verification in the same normalization as [the dyadic test, §§1–2](R2119-the-exact-dyadic-test-for-quadratically-many-even-sign-rankin-zeros-in-an-original-neighbour-field.md). Away from $2,p,\infty$ the sign of $f_\lambda\otimes\operatorname{Ind}_K^{\mathbf Q}\xi_j$ is $\epsilon_{K,v}(-1)$ by inverse-character duality and at infinity it is $+1$, giving baseline global sign minus. At two there is an additional minus by the inert conductor-one calculation. At $p$ the local parameter of $f_\lambda$ is the depth-zero supercuspidal of quartic label by [the class-twist theorem, §2](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md). Over $K_p$ it splits as the unramified quadratic twist of $\eta\oplus\eta^{-1}$ with $\eta$ a quartic residue character trivial on rational scalars. The two characters $\eta^{\pm1}\xi_{j,p}$ both have conductor one since the order above exceeds four. Before the unramified twists the product of root numbers is one by Fröhlich–Queyrut, evaluated on a trace-zero element whose square is rational. The two conductor-one twists contribute two minus signs. Thus there is no further change. This calculation also proves self-duality of the central functional equation together with $\xi_j^c=\xi_j^{-1}$ and trivial central character of $f_\lambda$.

## 2. A common weighted central sum

For clarity we derive the weight. Set $H=Q^{1/4}/(2\pi)$, so $H\gg_d p$ and $H\ll_d p^{1+1/64}$. Put
$$
 V(x)=\frac{1}{2\pi i}\int_{(2)}
           x^{-w}\Gamma(1+w)^2 e^{w^2}P(1-w)\frac{dw}{w}.
$$
It is rapidly decreasing with all logarithmic derivatives at infinity and $V(x)=P(1)+O(x^{1/2})$ near zero by shifting to $-1/2$. Its first logarithmic derivative is $O(x^{1/2})$ there.

The standard functional equation of a primitive algebraic Hecke character of type $(1,0)$ at the two complex places (J. Tate, *Fourier analysis in number fields and Hecke's zeta-functions*, 1950, published 1967) gives the normalized completed function at $1+w$ as
$$
             H^{2w}\Gamma(1+w)^2 L_R(\Psi_{\lambda,j},1+w).
$$
It is entire and even in $w$. Multiply by the even factor $P(1+w)P(1-w)$ and integrate with $e^{w^2}/w$. Shifting from 2 to $-2$ gives
$$
 \frac{P(1)^2}{2}L_R(\Psi_{\lambda,j},1)
    =\sum_{\mathfrak A}
       \frac{\Psi_{\lambda,j}(\mathfrak A)}{N\mathfrak A}
                V(N\mathfrak A/H^2),                                \tag{6}
$$
where the ideals are prime to the rational primes $S$ consisting of $2,p$ and the prime divisors of $B$. Indeed (5) deletes the only unramified place over two. The other primes in $S$ have no unramified factors, using also the conjugation stability of the conductor of $\xi_j$. Absolute values of the ideal coefficients without $V$ are $(N\mathfrak A)^{-1/2}$. The number of ideals of norm $r$ is bounded by $\tau(r)^4$, so the part with $2\sqrt{N\mathfrak A}>p^{1+1/32}$ is $O_A(p^{-A})$ for arbitrary fixed $A>0$.

Average (6) uniformly over both indicated variables. The average over $\lambda$ is zero unless $N_{R/k}\mathfrak A$ is principal, and then equals $1$ on the principal ring class and $-1/2$ on the other two classes above the ordinary identity. Write $\xi=\nu\sigma$, $m'=\operatorname{ord}\xi\mid n$. Averaging over $j$ amounts to a uniform average of $\xi^j$ over the units modulo $m'$, by lifting to the units modulo $\operatorname{lcm}(2,m)$. Thus the averaged value on $\mathfrak b=N_{R/K}\mathfrak A$ is the Ramanujan ratio
$$
          \frac{\mu(t)}{\varphi(t)},\qquad
                  t=\operatorname{ord}\xi(\mathfrak b)\mid m'.
$$
Working with the product character also at the ideal level allows cancellation of the two conductors at primes outside $2p$.

## 3. The contribution with nonreal generator

For any integral ideal $(\beta)$ of $K$ prime to $S$ with $\operatorname{ord}\xi((\beta))=t$, the projective residue class of $\beta$ modulo $p$ lies in a set of at most $48Ct$ directions. Indeed the product formula for $\xi$ on $\beta$ expresses its $p$-component, up to inversion, as the ideal character value times local unit characters at the other ramified places. These have exponent dividing 24, and the kernel on the projective residue group at $p$ has size at most $2C$. The projective group is cyclic. This argument applies to every generator, including the effect of units. For $t=\operatorname{ord}(\xi((\beta))^2)$, meaning the order of the squared value, the bound is $96Ct$ by the same proof.

Write $N_{R/k}\mathfrak A=((x+y\sqrt{-p})/2)$. Every $\mathfrak b$ is principal, by the class number assumption. Apply [the two norm bounds](R2119-two-norm-equations-off-the-real-generator-uniformly-in-the-residual-direction.md) to the part with $y\ne0$. Since $V$ is bounded, the sum of the resulting bounds weighted by the absolute Ramanujan ratio is at most
$$
  O_{d,C,\epsilon}\left(
             p^{-1/16+\epsilon}\sum_{t\mid m'} t/\varphi(t)\right)
                         \ll_{d,C,\epsilon} p^{-1/16+2\epsilon}.        \tag{7}
$$
This is uniform even when the radical of $m'$ is large.

## 4. Exact decomposition of the rational norm part

Suppose $y=0$. Then $N_{R/k}\mathfrak A=(a)$ for a positive rational integer $a$, and $N\mathfrak b=a^2$. There is a unique expression
$$
             \mathfrak b=(b)\mathfrak c^2,\qquad
       b\in\mathbf Z_{>0},\quad (\mathfrak c,\bar{\mathfrak c})=1,
                          \quad a=b N\mathfrak c.                    \tag{8}
$$
At split primes strip off the common valuation, leaving an even difference. At inert primes the ideal is rational locally, and at ramified primes the exponent is even.

In fact one has a bijective parametrization
$$
               \mathfrak A=(\mathfrak c\mathcal O_R)
                              (\mathfrak a\mathcal O_R),
               \quad \mathfrak a\subset\mathcal O_{F_0},\quad
                              N\mathfrak a=b.                        \tag{9}
$$
To prove this divide $\mathfrak A$ by $\mathfrak c\mathcal O_R$ and call the fractional ideal $\mathfrak D$. Both its relative norms to $K,k$ are $(b)$. Thus its products with its transforms under the two respective quadratic involutions coincide. Cancelling $\mathfrak D$ shows that it is fixed by their product, complex conjugation. A negative valuation could occur only over $\mathfrak c$, but its conjugate would also be negative and the two conjugate supports are disjoint by (8). Hence it is integral. The extension $R/F_0$ is unramified at finite places, so every invariant integral ideal descends uniquely, proving (9). Conversely the displayed product has exactly the two required norms, since the involutions over $K$ and $k$ restrict to the nonidentity automorphism of $F_0$. All coprimality conditions in (9) are simply avoidance of $S$ on each factor.

Let $\chi_k,\chi_K$ be the rational quadratic characters of the two imaginary fields. Since $a$ is odd, its ring class is trivial at conductor two. The canonical character value on $(a)$ is $a\chi_k(a)$ and $\xi((b))=1$. It follows that the averaged rational part of (6), restoring any rapidly decreasing tail, is exactly
$$
       \sum_{\mathfrak c}
           \frac{\chi_k(N\mathfrak c)}{N\mathfrak c}
           \frac{\mu(t_{\mathfrak c})}{\varphi(t_{\mathfrak c})}
           M(H/N\mathfrak c),\qquad
 t_{\mathfrak c}=\operatorname{ord}(\xi(\mathfrak c)^2),             \tag{10}
$$
where $\mathfrak c$ ranges over the integral ideals in (8) prime to $S$ and
$$
        M(Y)=\sum_{\mathfrak a\ {\rm prime\ to}\ S}
              \frac{\chi_k(N\mathfrak a)}{N\mathfrak a}
                          V((N\mathfrak a/Y)^2).
$$

## 5. One real quadratic main term at all short scales

For $p^{7/8}\le Y\ll_d p^{1+1/64}$ we have uniformly
$$
       M(Y)=P(1) L^{(S)}(1,\chi_k)L^{(S)}(1,\chi_K)
                                  +O_d(p^{-1/20}).                  \tag{11}
$$
The superscript deletes the indicated rational primes. Before the weight $V$, the Dirichlet coefficients grouped by rational norm are those of $\chi_k*\chi_K$ away from $S$, since $\chi_{F_0}=\chi_k\chi_K$ and $p$ has been removed. For the undeleted convolution the partial sums are $O_{d,\epsilon}(p^{1/4+\epsilon} X^{1/2})$. Indeed for $X\le\sqrt p$ use the divisor bound. Otherwise split the hyperbola at the two cutoffs $\sqrt{X\sqrt p}$ for the $\chi_k$ variable and $\sqrt{X/\sqrt p}$ for the $\chi_K$ variable. The latter character has bounded partial sums and the former has partial sums $O(\sqrt p\log p)$ by Pólya–Vinogradov. The correction rectangle satisfies the same bound. Deletion introduces at worst $\prod_{\ell\in S}(1+\ell^{-1/2})^2=p^{o(1)}$, since $\prod_{\ell\in S}\ell\le2pB$. Thus the tail above $X=p^{3/4}$ in either the constant or weighted sum is $O_{d,\epsilon}(p^{-1/8+\epsilon})$ by partial summation, using bounded total variation of the weight. Up to this cutoff replacement by $P(1)$ costs $O_{d,\epsilon}(p^{-1/8+\epsilon})$ by the estimate at zero. This proves (11).

Write $M_0$ for the positive main term in (11). We have $M_0\gg_{d,\epsilon}p^{-\epsilon}$ by C. L. Siegel, *Über die Classenzahl quadratischer Zahlkörper* (1935), applied to the real character $\chi_k$ and the bound $\prod_{\ell\in S}(1-\ell^{-1})^2\gg_\epsilon p^{-\epsilon}$ with smaller exponents. For all $0<Y\le H$ we have the elementary absolute bound $M(Y)\ll_d\log^2(2p)$, by the divisor estimate and rapid decrease.

## 6. All nonunit directions together

Let $Z$ denote a dyadic scale for $N\mathfrak c$. A generator $\gamma$ of $\mathfrak c$ is a primitive lattice vector in $\mathcal O_K$: divisibility by a rational prime contradicts the coprimality in (8). For any single projective direction modulo $p$, there are $O_d(1+Z/p)$ such vectors of norm at most $2Z$. In fact the inverse image is a lattice of index $p$. If only its shortest line occurs in the disk there are at most two primitive vectors. Otherwise the product of the two successive minima is comparable to $p$ and elementary lattice counting gives the bound. Therefore
$$
 \sum_{N\mathfrak c\asymp Z}
    \frac{|\mu(t_{\mathfrak c})|}{\varphi(t_{\mathfrak c})\,N\mathfrak c}
       \ll_{d,C} (Z^{-1}+p^{-1})
                        \sum_{t\mid m'} t/\varphi(t).                 \tag{12}
$$
Here we used the squared-character estimate of §3. The range $N\mathfrak c>p^{1/16}$ in (10) now costs $O_{d,C,\epsilon}(p^{-1/16+\epsilon})$ by (12) and the elementary bound on $M$, truncating at $p^{1+1/32}$ with a rapidly decreasing tail.

In the remaining range use (11), with total error $O_d(p^{-1/20}\log(2p))$ since $\sum_{N\mathfrak c\le X}1/N\mathfrak c\ll_d\log(2X)$ by quadratic lattice counting. The term $\mathfrak c=(1)$ gives $M_0$. We show the absolute sum of the other multipliers of $M_0$ is $o(1)$.

Put $L_0=\log p$. Orders $t_{\mathfrak c}>L_0^4$ contribute $o(1)$ by $1/\varphi(t)\ll t^{-1/2}$ and the same harmonic bound. For $t_{\mathfrak c}\le L_0^4$ but $N\mathfrak c>L_0^{12}$ use (12) restricted to $t\le L_0^4$ and $\sum_{t\le L_0^4} t/\varphi(t)\ll L_0^8$. This gives $o(1)$ by dyadic summation. Finally if $1<N\mathfrak c\le L_0^{12}$, the order $j_0$ of the projective residue of $\gamma$ is at most $96Ct_{\mathfrak c}$. The algebraic integer $\gamma^{j_0}-\bar\gamma^{j_0}$ is divisible by $p$ and nonzero, since equality of those powers would imply $\mathfrak c=\bar{\mathfrak c}$ in (8). It has complex absolute value at most $2(N\mathfrak c)^{j_0/2}$ and at least $p$. Thus $t_{\mathfrak c}\gg_C \log p/\log\log p$. The reciprocal totient bound and the harmonic sum up to $L_0^{12}$ again give $o(1)$.

Combining (7) and (10)–(12), the average of the left side of (6) is $(1+o(1))M_0$, since the power savings dominate the ineffective lower bound for $M_0$. This proves (1).

## 7. Returning to the actual exceptional point

Take a character in the actual support as in (2). Inertia away from $p$ has projective exponent dividing 24. Indeed at potentially multiplicative places projective inertia is trivial by the prime-to-$p$ normalizer order, while at potentially good places the prime-to-residue torsion action factors on inertia through the automorphisms of the good special fibre. This includes residue characteristics two and three. The rotation quotient of $T$ by inertia at $p$ therefore has exponent dividing 24: the other inertia groups generate that quotient since $K$ has trivial ordinary class group. As $T$ is cyclic, its inertia subgroup at $p$ has index at most 24. A character of index $n/m$ therefore gives the first hypothesis with $C=24n/m$. Indeed wild inertia is trivial and local units at the inert prime modulo rational scalars give the cyclic group of order $n$. The dyadic assumptions hold by the stated nontrivial restriction to $T[3]$. Use $\sigma=\delta|_{G_K}$. By [the common order theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) every value in (1) must be zero. This proves (2), and the [prescribed-power theorem](R2119-simultaneous-prescribed-prime-powers-in-every-quartic-cuspidal-rotation-support.md) gives the primitive order when asserted.

For (3), outside $6p$ a nontrivial projective inertia can occur only at positive nontriple contact with zero or positive odd contact with 1728. This follows from the tame inertia order $12/\gcd(12,v_q\Delta_{\min})$ in potentially good reduction, dividing out the central sign, and $v_qJ\equiv-v_q\Delta_{\min}\bmod3$, $v_q(J-1728)\equiv-v_q\Delta_{\min}\bmod2$. The binary sign contributes only at odd valuations of $J-1728$. All these conductor exponents over $K$ are at most one by tameness. At three the local conductor is bounded since a character of local units of exponent dividing 24 factors through the finite quotient by 24th powers. Consequently $B$ is bounded by a fixed constant times the square of the product in (3). This proves the claim.

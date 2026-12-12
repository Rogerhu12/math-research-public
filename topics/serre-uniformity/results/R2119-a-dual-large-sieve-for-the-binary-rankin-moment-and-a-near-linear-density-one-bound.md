# A dual large sieve for the binary Rankin moment and a near-linear density-one bound

**Theorem (proved).** Keep the two local cases of [the full binary Rankin moment](R2119-a-simultaneous-first-moment-with-the-full-binary-artin-representation.md). For any fixed $\delta_0>0$ and $C\le p^{1-\delta_0}$, the number of failing even characters is
$$
                      \ll_{\epsilon,\delta_0}
                   (pC)^\epsilon C/L(1,\chi)^2 .                    \tag{1}
$$
Thus under the hypotheses of [the original cubic discriminant theorem](R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation.md) for every $\epsilon>0$ we have
$$
               C\gg_\epsilon p^{1/3-\epsilon},\qquad
  2^{\omega(p-1)}\le(\log p)/10\quad\Longrightarrow\quad
               C\gg_\epsilon p^{1-\epsilon}.                        \tag{2}
$$
The respective effective exponents are $1/6-\epsilon$ and $1/2-\epsilon$. The second condition holds for a relative density-one set. In the integral case the near-linear exponent holds effectively for **every** $p$, even without the two specified local cases or an imaginary sign, as long as the binary group is $S_3$.

## 1. Cusp coefficients on the dual side

Use $g,b(n),C,\chi$ of the linked moment proof. For a reduced cusp $a/Q$ put
$$
      q=(Q,C),\qquad l=(q,C/q),\qquad
      H=\operatorname{lcm}(C,q^2,q\operatorname{cond}\chi)/q^2 .
$$
Here $H$ is the width including the character, and
$$
                     q^2H\equiv0\bmod C,\qquad
          H\asymp C/(ql),\qquad l^2 H\ll C.                        \tag{3}
$$
Indeed at odd primes the quadratic character has conductor exponent at most one, and at two at most three. For $q$ fixed there are at most $l$ cusp classes by the usual primitive-column classification of $\Gamma_0(C)$ cusps. Take
$\gamma=\left(\begin{smallmatrix}a&*\\Q&d\end{smallmatrix}\right)$
with determinant one. Write
$$
                 g|_1\gamma=\sum_{n>0} b_\gamma(n)e(nz/H),
                     \qquad e(z)=\exp(2\pi i z).
$$
We use
$$
      \sum_{n\le X} H|b_\gamma(n)|^2
                       \ll_\epsilon (CX)^\epsilon l X\quad(X\ge1).   \tag{4}
$$
This is the weak form of [Assing–Corbett, Voronoï summation via switching cusps, Proposition 4.1 and Corollary 4.4](https://arxiv.org/pdf/1904.02025#page=14) at weight one. We give the details of the specialization to avoid any reliance on a weight parity restriction in the introductory example of that paper. Its §2 includes positive integral holomorphic weights. The archimedean Whittaker factor is $y^{1/2}e^{-2\pi y}$ and $|b(n)|\le\tau(n)$ by the finite-image representation. For $n=uv$, $(u,C)=1$, $v\mid C^\infty$, Proposition 4.1 gives $H|b_\gamma(n)|^2$ equal to $v |b(u)|^2$ times the product of squared local Whittaker values at the bad primes. As in the proof of Corollary 4.4, this product in the unit argument is periodic modulo $l$ and has sum over one period $\ll_\epsilon l(Cv)^\epsilon$ (even the uniform local unit-average bound suffices, without decay in $v$). Thus each product is at most this bound, and summing first over $u$ proves (4) by the divisor bound and $\#\{v\le X:v\mid C^\infty\}\ll_\epsilon (CX)^\epsilon$. For the latter use Rankin's trick and $\prod_{r\mid C}(1-r^{-\epsilon})^{-1}\ll_\epsilon C^\epsilon$.

Within a single cusp class choose the lifts $\gamma_i$ of the reduced fractions by right translation so that $\gamma_i\gamma_j^{-1}\in\Gamma_0(C)$. This is possible by the very definition of cusp equivalence. The coefficients are now identical up to a scalar of modulus one, independent of $n$. For denominators $Q_i\asymp Q_0$, the points
$$
                         -d_i/(H Q_i)\pmod1
$$
have spacing $\gg C/(H Q_0^2)$ for distinct fractions. In fact $C\mid Q_i d_j-Q_jd_i$ by the lower left entry of the transition matrix, and $C\mid H Q_i Q_j$ by (3). Equality modulo one would force $d_i/Q_i=d_j/Q_j\bmod1$, hence equality of the original reduced fractions modulo one. A class with just one point needs no separation. In applying the large sieve one may replace the reciprocal spacing by $1+H Q_0^2/C$.

## 2. A family of additive sums

We detail the estimate which replaces the individual cusp bound in the previous proof. Let $r\asymp R$, take $P=p$ or $1$, let $Q$ equal $Pr$ up to a fixed multiplier from $\{1/2,1,2\}$, and consider reduced fractions $a/Q$ with bounded multiplicity. For fixed $m$ a power of two and $n\asymp N$ the additive sums are
$$
  S_{a,Q}=\sum_n\frac{b(n)}{\sqrt n}e(an/Q)\,
        W(n/N) J_1(4\pi\sqrt{mn}/(pr)).                             \tag{5}
$$
Here $W$ is smooth supported in $[1/2,2]$, with a fixed number of uniformly bounded derivatives (as many as needed in the estimates). Put $Q_0=PR$, $T=\sqrt{mN}/(pR)$, and in each group of fixed $q$ put $X=H Q_0^2/N$. We claim
$$
 \sum_{a,Q}|S_{a,Q}|^2
            \ll_\epsilon p^\epsilon\left(m C + mN/p\right),         \tag{6}
$$
in the polynomial ranges $m\le2p^6,\ N\le p^3,\ r\le p^{24}$.

Use the weight-one Voronoï formula at this cusp. Explicitly the transformed sum up to a constant of modulus $2\pi$ is
$$
   \frac{\sqrt N}{Q\sqrt H}
   \sum_{n>0}\sqrt H b_\gamma(n)e(-nd/(QH))\,I(n,r/R),
$$
$$
 I(n,r/R)=\int_0^\infty W(x)x^{-1/2}
         J_1(4\pi\sqrt{mNx}/(pr))
         J_0(4\pi\sqrt{nNx/H}/Q)\,dx .                              \tag{7}
$$
This follows directly from the transformation law at $a/Q+iy$ and the Laplace transform
$\int_0^\infty e^{-2\pi yx}J_0(4\pi\sqrt{nx/H}/Q)\,dx=(2\pi y)^{-1}\exp(-2\pi n/(HQ^2 y))$,
followed by superposition for compact smooth weights. In particular no assumption that $Q$ is coprime to $C$ is needed.

Write $U=\max(1,T)$, $Z=XU^2$, $b_T=\min(T,1/T)$. For $r/R$ in a fixed compact interval and $Q/(Pr)$ fixed, the integral and its first few derivatives in $r/R$ are
$$
                        \ll_A b_T(1+n/Z)^{-A}.                      \tag{8}
$$
Both Bessel arguments scale as $\sqrt x/(r/R)$, so by integration by parts derivatives in $r/R$ may all be put on the smooth amplitude. When $T\le1$ use $J_1(z)\ll z$ and repeated integration by parts with the order-zero Bessel differential operator for $n/X\gg1$. When $T\ge1$ and $n/X$ is comparable to $T^2$, each factor is $O(T^{-1/2})$. For $n/X$ much larger apply the order-zero Bessel operator repeatedly, gaining $(T^2 X/n)^A$, retaining the two amplitude bounds. For $n/X$ much smaller, use the order-one operator instead, gaining $((1+n/X)/T^2)^A$. With $J_0\ll(1+n/X)^{-1/4}$ this gives $O(1/T)$ as well. These operations are valid on the support bounded away from zero.

On a dual dyadic block $n\asymp Y\ge1$ separate the dependence on $r/R$ by a Fourier series in that variable with a smooth cutoff. By (8) its coefficients are bounded by $O_A((1+|j|)^{-2}b_T(1+Y/Z)^{-A})$. Apply the ordinary additive large sieve within each cusp class using §1. The prefactor squared in (7) is $O(1/X)$. By (4) and at most $l$ classes the contribution to the squared norm for fixed $q$ is bounded, up to divisor losses and the summable Fourier weights, by
$$
        \ll_\epsilon (CY)^\epsilon
       \frac{l^2}{X}(Y+H Q_0^2/C)Y b_T^2(1+Y/Z)^{-2A}.
$$
Sum the square roots dyadically and square again. By increasing the decay exponent this gives, also when $Z<1$,
$$
       \ll_\epsilon p^\epsilon l^2 (Z+H Q_0^2/C)
                               \frac Z X b_T^2
       \ll_\epsilon p^\epsilon l^2 (XU^2+H Q_0^2/C)
                                   \min(T^2,1).
$$
Now $U^2\min(T^2,1)=T^2$ and $Q_0\le pR$. The first term is $\ll l^2 H m\ll Cm$. The second is $\ll l^2 HmN/C\ll mN$. For $P=p$ this last estimate alone is a factor $p$ too large. There is a further spacing factor: in the nonzero-frequency family $Q_i=p r_i'$ all denominators contain $p$. Since $p\nmid C$ the cross difference is divisible by **$pC$**, and $pC\mid H Q_i Q_j$. Thus in this family the term $H Q_0^2/C$ above can and must be replaced throughout by $H Q_0^2/(pC)$. In the $P=1$ family $Q_0=R$ already saves $p^2$ in both terms. This proves (6) on summing the $p^{o(1)}$ possible $q\mid C$. This spacing gain requires the common level prime and holds also after the bounded changes of denominator at two.

## 3. Application to the trace

Use (2)–(6) of the Rankin moment proof, including the deletion of **all** primes of $2pC$ from the auxiliary Dirichlet factor. The diagonal there is $\gg_\epsilon C^{-\epsilon}L(1,\chi)$. All truncations at $2^knd^2\le p^3$, $2^j\le p^3$ and $c\le p^{24}$ there still apply with arbitrary power decay in the first truncation since $M\ll p^{3-\delta_0}$. A fixed smooth cutoff can be used. Its derivatives and those of $V$ make the bounds in (6) gain any fixed negative power of $1+2^kNd^2/M$ by homogeneity, with $d,k$ the indices of (4) in that proof.

For $c=pr$, $p\nmid r$, $r\asymp R$, first open the $r$-part as a sum of additive twists over units modulo $r$. For each choice of $r$ and unit the angular operator (10) in the linked proof bounds the root mean square by $1/(r\sqrt p)$ times the norm of the residue vector of the odd coefficient sum grouped modulo $p$. In this norm we may add the zero residue with its actual coefficient sum, since it was absent. By additive Parseval the squared norm is $1/p$ times the sum of squares of the additive sums with extra phases $e(hn/p)$ for $h\bmod p$. Splitting odd indices by $(1-e(n/2))/2$ gives precisely fractions from (5): before this split the additive frequency is a unit fraction modulo $r$ plus $h/p$. The unit numerator runs bijectively by inversion and multiplication by the inverse of $p$ modulo $r$. For $h\ne0$ the denominator is $pr$, and for $h=0$ it is $r$. Translation by $1/2$ changes a reduced denominator by a factor among $1,2,1/2$ with bounded multiplicity. Thus by the triangle inequality for norms followed by Cauchy over the pairs $(r,\text{unit})$, using $\sum_{r\asymp R}\varphi(r)/r^2=O(1)$, the squared angular norm is bounded by
$$
        \ll p^{-2}\sum_{a,Q}|S_{a,Q}|^2
         \ll_\epsilon p^\epsilon m(C/p^2+N/p^3).                   \tag{9}
$$

For $p^2\mid c$ the twisted Kloosterman sum including the outside character in fact equals the ordinary Kloosterman sum. Translate the summation unit $x$ by multiples of $c/p$. The phase $e_c(mx+n/x)$ sums to zero unless $mx^2=n\bmod p$, and on those classes the factor $\mu(mx^2/n)$ is one. This also leaves the ordinary sum unchanged after the same averaging. Since $m$ is a power of two and $n$ odd the ordinary Weil bound has no gcd cost. With $|J_1(z)|\ll z$ this gives the pointwise block bound
$$
              \ll_\epsilon p^\epsilon \sqrt m\,N/p^3
$$
in the retained ranges, since $\sum_{p^2\mid c}\tau(c)c^{-3/2}\ll p^{-3}$. Here too retain the decay in $2^kNd^2/M$.

Sum square roots in (9), and the last pointwise estimates, with the weights from the previous proof. The factor $\sqrt m$ again cancels the old weights. The dyadic $N$ sum of $N^{1/2}$ with decay costs $O(\sqrt M/(2^{k/2}d))$ and the sum of constants costs at most a logarithm. All other dyadic ranges cost at most logarithms. We obtain total root mean square
$$
             \ll_{\epsilon,\delta_0} p^\epsilon
                   \left(\sqrt{C/p}+ C/p\right).
$$
This is for the off-diagonal, with the diagonal replacement error already negligible compared with the main term, as in the first proof. Counting failures proves (1).

## 4. Original points

For nonintegral points the same cusp and Kummer argument of the cubic discriminant theorem forces $\gg p^{1/3}$ failures, and $p^{1-o(1)}$ under the maximal-order hypothesis. Thus (1) gives (2) by Siegel's theorem, first assuming $C\le p^{1-\delta_0}$ with $\delta_0$ arbitrarily small. The elementary $L(1,\chi)\gg C^{-1/2}$ gives the effective variants. The estimates on the number of prime factors of $p-1$ are only used to state density, not in the effective bound under the explicit condition.

For integral points [the $S$-unit argument](R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation.md) gives $1+h(j)\ll_\kappa C^{3/2+\kappa}$ for any $S_3$ binary field, with no restriction on the signature. The actual Cartan field has discriminant size $d\le8|\operatorname{disc} F|\le8C$ by the odd ramification containment of [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Comparing with [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $p^2\ll_\kappa C^{2+\kappa}\log^2(2C)$ effectively. This proves the integral assertion.

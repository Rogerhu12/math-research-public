# Infinitely many external denominator primes of the actual balanced first-layer CM jets on every arithmetic progression of positive weights

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $G\in K(A)$ be the original conductor-ninety function. Fix any sufficiently large ordinary study prime $p=\pi\bar\pi$, primitive $T\in A[\pi]$, and the compatible Teichmüller lift $\omega:\mathbf F_p^\times\to\mu_{p-1}$ at the marked connected place. In the fixed number field $L=K(A[\pi],\mu_{p-1})$ take the genuine numbers
$$
 Z_r=\sum_{j=1}^{p-1}\omega(j)^r\,\partial^rG([j]T),\qquad
 a_n=\frac{Z_{c+hn}}{(c+hn)!},\qquad
 R_n=\frac{a_{n-1}a_{n+1}}{a_n^2}\quad(n\ge1),                       \tag{1}
$$
for **arbitrary fixed** positive step $h$ and integer $c\ge2$. All $a_n$ are nonzero. Then:

1. At every complex embedding the balanced ratio tends exponentially to one, with $|\tau R_n-1|\ll_{c,h}7^{-(c+hn)/2}$ as $n$ tends to infinity. The bound is uniform in the large study prime. In every arithmetic progression of indices, $R_n\ne1$ on a positive proportion. Along those indices the total logarithmic denominator of $R_n$, normalized by $[L:\mathbf Q]$, is at least $(c+hn)\log(7)/2-O_{c,h}(1)$.
2. For the sequence with **each** pair $c,h$, infinitely many different prime ideals of $L$ occur in the denominators of its genuine $R_n$. Thus no prescribed finite set of primes, including all study, old and selected comparison primes, supports all the denominators. The assertion holds on replacing the whole weight sequence by any finer progression and using the neighbors in that finer progression.
3. Given any finite set of good ordinary rational primes $\ell$ not dividing $90$, including the study prime if desired, one may restrict the middle indices $n$ to a fixed progression on which all their valuations of $R_n$ are bounded. The two neighbors in $R_n$ still use the step $h$ of (1). On a positive proportion of these indices the denominator mass outside those selected places has the same lower bound as in part 1, up to a constant depending on the places.

The ratios use the same first-layer elliptic labels and the actual derivatives from the [cubic-jet formula](2026-12-13-one-logarithmic-height-integer-over-a-fixed-old-field-tests-the-original-four-digits-by-first-layer-tame-jets-and-a-single-trace.md). The phenomenon concerns finite-place denominators of balanced weight ratios even though **all** their archimedean absolute values tend to one.

## All complex embeddings

Write $f=90$, $\Lambda=\Omega\mathcal O_K$, and $t$ for the fixed old character with $t(u)=u$ on $\mu_6$. As in the [absolutely convergent resolvent formula](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md), use the sum of the simple poles $f^{-1}\sum_d t(d) E_1^*(Z+\Omega d/f)$ for $G$. At the complex embedding giving $T=\Omega/\pi$ modulo $\Lambda$, the old and one-sided coordinates combine by the Chinese remainder theorem modulo $f\pi$. For $r\ge2$ this gives
$$
 \frac{Z_r}{r!}=\frac{6t(\pi)^{-1}}{f}
       \left(\frac{f\pi}{\Omega}\right)^{r+1}
       (-1)^r\omega(f)^{-r}
       \sum_{\mathfrak a=(m),\ (m,f\pi)=1}
          \frac{t(m)}{m}\left(\frac{\omega(m\bmod\pi)}{m}\right)^r.    \tag{2}
$$
Here $r$ derivatives of a simple lattice pole give $(-1)^r r!$ times the inverse $(r+1)$st power. A numerator in the combined lattice sum is $\pi d+fj$ modulo $f\pi$. The counts modulo units give six, and each ideal summand is independent of its generator because $\omega(u\bmod\pi)=u$. A different initial primitive $T$ changes only the geometric phase to the power $r$. For embeddings fixing $K$ the same proof uses the embedded finite character, still agreeing on $\mu_6$, and again a possible change of primitive point. For embeddings conjugating $K$, conjugate the entire formula, including the period and the CM type. Consequently all embeddings have the same absolute estimates. The ideal sum is the Euler product of a unitary Hecke character at $(r+1)/2>1$, with finitely many factors omitted, and never vanishes.

In (1), the constant, exponential factor and phase preceding the ideal sum cancel exactly. Its first term is one. Every nontrivial ideal allowed in (2) has norm at least seven, and the tail is $O(7^{-r/2})$ uniformly in the phase and large $p$: bound the corresponding absolutely convergent sum with a fixed exponent $>1$ after removing this exponential factor. This gives the claimed common complex estimate for the ratio. At one embedding, the two norm-seven ideals $(m_1),(m_2)$ give the leading term of $R_n-1$,
$$
   d_1 x_1^{r-h}(1-x_1^h)^2+d_2 x_2^{r-h}(1-x_2^h)^2
                   +O_h(8^{-r/2}),\qquad r=c+hn,                     \tag{3}
$$
with $d_i=t(m_i)/m_i$ and $x_i=\omega(m_i)/m_i$. Both coefficients are nonzero and $|x_i|=7^{-1/2}$. The quotient $x_1/x_2$ is no root of unity, since $m_2/m_1$ has nontrivial ideal divisor. On every index progression the two terms have relative phase equidistributed on the circle. A fixed positive proportion therefore has sum of magnitude $\gg_{p,h}7^{-r/2}$. This proves the claimed nonzero proportion. Whenever $R_n-1\ne0$, the product formula and the common archimedean upper bound give the stated lower bound on its logarithmic denominator. At every nonarchimedean place $R_n$ and $R_n-1$ have exactly the same denominator exponent.

## Distinct denominator primes

At each complex embedding, the ordinary generating series $\sum_{n\ge0}a_n z^n$ continues meromorphically to the whole plane with infinitely many distinct simple poles. In fact (2) writes $a_n=\sum_{\mathfrak a} d_{\mathfrak a}\lambda_{\mathfrak a}^n$, including the displayed old constants in the nonzero $d_{\mathfrak a}$ and a common nonzero exponential factor in $\lambda_{\mathfrak a}$. The $d_{\mathfrak a}$ are absolutely summable since $c\ge2$, and the nonzero $\lambda_{\mathfrak a}$ tend to zero. They are pairwise distinct: equality requires $(\omega(m)/m)/(\omega(m')/m')$ to be a root of unity, hence $m'/m$ to be a root of unity of $K$ and the two ideals to coincide. The series of $d_{\mathfrak a}/(1-\lambda_{\mathfrak a}z)$ converges uniformly on compact sets away from its poles, and each pole has a nonzero residue. In particular the power series is not rational.

At each single finite place $v$ of $L$ one has $v(a_n)\ge-C_{p,v,c,h}(n+1)$. Indeed the elliptic exponential exists on a nonzero local disk in characteristic zero. The meromorphic function $G$ is regular at the finitely many evaluation points $[j]T$, so the formal expansions $G([j]T+\exp_A(\omega(j)z))$ have positive radii. Their $r$th coefficients sum to $Z_r/r!$. The nonarchimedean convergence bound for their coefficients gives the assertion, at bad places as well.

Suppose all ratios $R_n$ have denominators in a finite set $S$. Enlarge $S$ to include the supports of $a_0,a_1$. At each $v\notin S$ the sequence $v(a_n)$ has nonnegative second differences and starts with two zeros. Hence all $a_n$ are $S$-integers. We show that this contradicts the complex poles. Let $D_m=\det(a_{i+j})_{0\le i,j<m}$. At $v\in S$ the above linear coefficient bound costs at most $O_{p,S,c,h}(m^2)$ in the logarithmic denominator of $D_m$, summed over these places, and all other finite places are integral.

Choose an arbitrarily large fixed complex radius $R$ avoiding the poles for every embedding. Subtracting the principal parts of the finitely many poles inside the disk leaves Taylor coefficients bounded by $C_R R^{-n}$. The removed coefficient sequence has bounded Hankel rank $t_R$ and its terms are bounded by $B_R^{n+1}$. Multiply row $i$ and column $j$ by $R^i$ and $R^j$. The rescaled matrix has bounded remainder entries and a rank-$t_R$ matrix of entries bounded by $(1+R B_R)^{O(m)}$. In the multilinear determinant at most $t_R$ columns from the latter can occur; the remaining terms are bounded using the determinant expansion. Thus
$$
             \log|\tau D_m|\le -m(m-1)\log R+O_R(m\log m)
$$
for all embeddings, where constants may depend on the fixed sequence. Large enough $R$ makes these estimates beat the finite-place bound, so all sufficiently large $D_m$ vanish by the product formula.

For completeness, eventual vanishing of these leading Hankel determinants implies rationality. Write $\mathcal L(X^i)=a_i$ and take the last invertible leading matrix, of size $m$ (one exists since $a_0\ne0$). Solve for a monic $Q$ of degree $m$ with $\mathcal L(X^iQ)=0$ for $0\le i<m$. If the first failure is $i=t\ge m$, use the monic triangular basis $1,\ldots,X^{m-1},Q,\ldots,X^{t-m}Q$ in degrees through $t$. Its Gram matrix for $\mathcal L(PP')$ has zero off-diagonal blocks. The final block has zeros before its antidiagonal and constant nonzero antidiagonal $\mathcal L(X^tQ)$. Its determinant and hence $D_{t+1}$ are nonzero, a contradiction. Thus $Q$ gives a full recurrence. This proves rationality, contradicting the infinitely many actual poles and proving part 2.

## Keeping the ordinary places bounded

For one fixed ordinary $\ell$ and a chosen place write $\varpi=\psi_A(\mathfrak l)$ with $v_\ell(\varpi)=1$. Over the completed unramified extension the height-one formal group of $A$ is isomorphic to $\widehat{\mathbf G}_m$, with invariant differentials differing by a unit. The integral translated power series for $G$ at each $jT$ is an Amice transform up to a fixed denominator. The points reduce away from the nonzero old poles since their order divides $p$ and the old orders are prime to $p$. The $r$th multiplicative moment is therefore a common unit to the $r$th power times $\partial^rG(jT)$. Fixing $r$ modulo $p-1$ fixes all the finite weights in (1).

The moment restricted to $\mathbf Z_\ell^\times$ at any fixed weight $r_0\ge2$ is nonzero. In fact deletion of $\ell\mathbf Z_\ell$ subtracts the average over the connected $\ell$-torsion translates. The original distribution gives
$$
     \sum_{V\in A[\varpi]}\partial^{r_0}G(U+V)
                    =\varpi^{r_0+1}\partial^{r_0}G([\varpi]U).
$$
If $\varpi$ acts invertibly on $A[\pi]$, this subtraction multiplies $Z_{r_0}$ by a factor $1-\varpi^{r_0+1}\omega(\varpi\bmod\pi)^{-r_0}/\ell$, a local unit. At the connected study place and for nontrivial weight character the subtracted sum vanishes by finite character orthogonality. For the trivial character one has $Z_{r_0}=(\pi^{r_0+1}-1)\partial^{r_0}G(O)$ and the deleted result is $(\pi^{r_0+1}/p-1)\partial^{r_0}G(O)$. This is nonzero by (2) or the old untwisted Euler product.

On a sufficiently fine weight class about $r_0$ modulo $(\ell-1)\ell^m$, the unit-restricted moments are congruent to this nonzero number to any prescribed finite precision. This follows from uniform congruence of $x^r$ on $\mathbf Z_\ell^\times$. The omitted nonunit moments tend to zero as the positive real weight tends to infinity. Thus the valuations of $Z_r$ stabilize on this class; the period unit does not change them. Begin with any fixed middle weight $r_0=c+hn_0>h+1$, and apply this to the middle and two neighbors at every selected place. For fixed $h$ the rational factorial factor in (1) is a quotient of two products of $h$ linear terms in $r$. They are nonzero at $r_0$, so their valuations also stabilize on a small enough neighborhood. The common congruences define a progression of $n$ through $n_0$, proving part 3 using (3). Part 2 concerns the full sequence with its stated step, while this last mass estimate concerns a progression of middle indices for the original step.

An external denominator here does not prescribe the residue characteristic as a new study place with the original four-digit inequality. Its occurrence is unconditional at every fixed ordinary $p$ in (1), on either side of the original finiteness question.
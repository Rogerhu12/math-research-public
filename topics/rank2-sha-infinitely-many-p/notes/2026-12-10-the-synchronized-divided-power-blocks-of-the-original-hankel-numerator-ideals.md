# Synchronized divided-power blocks and a polynomial bound for the lower capacity of the original Hankel ideals

Let $90\mid L$, and let $J_m(L)$ be the numerator ideal of the physical Hankel minors for $E_{225}$ and the normalized reference for $E_{5625}$, using nonnegative increasing integer node lists, sums at least $2m$, and entries $R_{L(x+y)}/(x+y)^2$. We use the fixed set $S$ of omitted normalization primes from [the common-support theorem](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md). Write
$$
 C_{\rm low}^{S}(L)=\liminf_{m\to\infty}
 \frac{\log\operatorname{Norm}^{S}J_m(L)}{[F:\mathbf Q]m^2}.
$$
Here the norm takes only the places outside $S$. The good unramified valuations below have $v_q(q)=1$. We prove that there is a fixed exponent $B$ such that
$$
 C_{\rm low}^{S}(L)\ \ll\
 (1+\log(2L))\sum_{g\mid L}g^{1+B}\log(2g).                         \tag{1}
$$
In particular the lower capacity grows at most polynomially in $L$. The result treats inert supporting primes much larger than any of the small allowed angular indices without paying their size in the local quadratic coefficient. It does this on **one common sequence of minor sizes**, which may depend on $L$.

Specifically, write $c_0$ for the fixed nonzero $89$-adic Hermite witness multiplier and $\epsilon$ for the absolute constant in [the prescribed first wild layer](2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). At the sufficiently large inert supporting primes $q$ with $(c_0L,q+1)\le q^\epsilon$, the contribution at *every* coefficient place, on this common sequence, satisfies
$$
 \limsup_{j\to\infty}\frac{v_{\mathfrak q}J_{m_j}(L)}{m_j^2}
                    \le 4\left(1+v_q L+\frac1{q-1}\right).          \tag{2}
$$
This includes the case where the denominator of the nontrivial angular branch has several uncancelled poles inside the first wild circle.

## The additive symbol of the innermost poles

Fix such an inert $q$. The [first-wild reference estimate, (1)](2026-12-10-the-average-first-wild-reference-and-the-innermost-circle-of-the-inert-hankel-ratio.md) selects a genuine allowed angle $i$ with ratio $F_i=D_{i,U}/D_{i,V}$. Its denominator has zero Iwasawa $\mu$ and distinguished degree $d_i\le 0.51(q-1)$ for all sufficiently large $q$. This uses the $K$-stable orbit, the unique place of $K$ above $q$, and the original normalized $K$-line; hence we can make the selection at the specified coefficient place. All possible poles of $F_i$ lie strictly inside the first cyclotomic radius. Both sections have nonzero primitive first-wild evaluations. If the order of the ratio at zero is less than two, the negative antidiagonal already gives valuation zero in every size. If there are no poles and the order is at least two, the first-layer Padé estimate gives the all-size bound $1+v_qL$. We treat the remaining case.

Choose a pole $a$ of largest valuation and set $\sigma=\log(1+a)$; since $v_q(a)>1/(q-1)$, $v_q(\sigma)=v_q(a)>0$. Over a finite splitting extension put
$$
   K_0(z)=\frac{F_i(\exp(\sigma z)-1)}{(\sigma z)^2}.
$$
The value at zero is removable. The exponential is an isometry on a strictly larger disk than $|\sigma z|\le|\sigma|$, so every pole on $|z|=1$ comes from an innermost pole of the original ratio, with its multiplicity. There are no poles in $|z|<1$. The sum $b$ of pole orders on $|z|=1$ is at most $d_i$, and there is a positive gap to the next singularity. Subtract the sum of the partial fractions at all these poles. What remains is analytic on a strictly larger disk. Write the sum of the partial fractions as $P/D$, with $D$ monic of degree $b$, all its roots units, and $\deg P<b$. Multiply by a constant so that $P$ has integral coefficients with at least one unit. Then $D(0)$ and the leading coefficient of $D$ are units. In the scaled analytic remainder only finitely many coefficients have valuation at most zero; remove these coefficients by a fixed polynomial. Thus for some nonzero scalar $c$ and a fixed polynomial $P_0$ the power series
$$
                K(z)=c K_0(z)-P_0(z)
$$
has integral coefficients and has as reduction at the origin a nonzero proper rational function $H$ with denominator of degree $d$, $1\le d\le b\le 0.51(q-1)$. Indeed reduction of $P/D$ cannot be a polynomial: its numerator is nonzero of degree less than that of the denominator, whose leading coefficient survives. Cancelling residue-field common factors only reduces $d$. This construction uses all poles at that radius and costs a fixed-rank additive polynomial kernel.

## A divided-power rank estimate

Let $k$ be a residue field of characteristic $q$ and $H(t)=\sum_{n\ge0}h_nt^n$ a proper nonpolynomial rational function over $k$, regular at zero with reduced denominator of degree $1\le d<q$. Put $M=q^h$ and suppose $M\ge d$. Then
$$
 \operatorname{rank}_{k}\big([X^iY^j]H(X+Y)\big)_{0\le i,j<M}
                 \ \ge\ M\left(1-\frac{d-1}{q}\right).              \tag{3}
$$

To prove it, let $\mathcal A=k[u_0,\ldots,u_{h-1}]/(u_0^q,\ldots,u_{h-1}^q)$. If $n=\sum n_jq^j<M$, put $D_n=\prod_j u_j^{n_j}/n_j!$. Lucas's formula gives $D_iD_j=\binom{i+j}{i}D_{i+j}$ when $i+j<M$. This product, and also $\binom{i+j}{i}$, vanishes when $i+j\ge M$ by a carry. Hence the matrix in (3) is the form $\ell(D_iD_j)$ with $\ell(D_n)=h_n$. Taking the coefficient of $u_0^{q-1}\cdots u_{h-1}^{q-1}$ is a perfect pairing on $\mathcal A$. Thus the rank sought is the rank of multiplication by the element $P_H$ representing $\ell$ in that pairing. The coefficient of $\prod u_j^{q-1-n_j}$ in $P_H$ equals $(\prod n_j!)h_n$.

At least one of $h_{M-d},\ldots,h_{M-1}$ is nonzero. Otherwise the denominator recurrence, valid beyond the numerator degree, makes the whole tail zero, contrary to the nonpolynomial hypothesis. Thus $P_H$ has a nonzero monomial $u_0^e$ with $e<d$. Select its lowest nonzero monomial in the sense of first total degree and then lexicographic order, writing this *selected* exponent as $\mathbf b$; its degree is at most $d-1$ even if the selected monomial differs from $u_0^e$. Multiplication by $P_H$ on the monomials $u^{\mathbf j}$ with $0\le j_t<q-b_t$ has pairwise distinct nonzero lowest monomials. They give rank at least
$$
                \prod_t(q-b_t)
 \ \ge\ M\left(1-\frac{\sum_tb_t}{q}\right),
$$
as claimed. This proof does not assume simple poles, separable reduction, or that the numerator is a monomial.

## Recovering a minor on actual integer nodes

Let $\lambda=c_0Le\log_q\gamma$, $e=(q+1)/(c_0L,q+1)$, from the tame CRT comparison; its valuation is $\tau=1+v_qL$ outside the fixed exceptional set. Increase the grid step by $q^v$, with the smallest $v\ge0$ for which $\tau+v>v_q(\sigma)$. Put $\kappa=q^v\lambda/\sigma$. Then $0<v_q(\kappa)\le\tau$: if no shrink is needed this is $\tau-v_q(\sigma)$, and otherwise it is at most one. The retained matrix evaluates $K(\kappa(x+y))$ on integer rows and columns. The term $P_0(\kappa(x+y))$ has rank at most $\deg P_0+1$, a constant independent of $M$. The remaining term is a fixed nonzero scalar times the analytic kernel of the actual ratio. Indeed the angular CRT offset tends to zero $q$-adically and tends to infinity as a real integer, so all positive-weight tails are legal, the angular residue stays $i$, and the divided factor at a sum tends to the factor $(x+y)^{-2}$ up to the fixed scale. At zero the analytic limit is taken after division; the order at least two justifies it. The original interpolation and selection of the nonvanishing reference on these grids are in the last section of the prescribed-angle proof. Shrinking the principal disk puts it strictly before all uncancelled poles. If the two unshortened stems have common roots at selected nonzero evaluation nodes, either use their analytic cancellation in this inert exact comparison or take a further common translation tending to zero that avoids the finite list of roots. No inverse ordinary Euler error is being dropped at this place.

Write $\Delta^i f(0)=\sum_{s=0}^i(-1)^{i-s}\binom is f(s)$. For all $0\le i,j<M$ the normalized entry
$$
 B_{ij}=\frac{\Delta_x^i\Delta_y^j K(\kappa(x+y))|_{x=y=0}}
                 {\kappa^{i+j}i!j!}
$$
is integral and reduces to $[X^iY^j]H(X+Y)$. In fact $\Delta^i x^n|_0/i!$ is the integral Stirling number of the second kind, zero for $n<i$ and one for $n=i$. Every higher term has a positive extra power of $\kappa$. This applies to the convergent series on the shrunken grid even though $K$ can have boundary poles. By (3) every integer $k'\le0.49 M$ occurs as the size of some unit minor of $B$. The corresponding unnormalized difference minor has valuation at most
$$
 \left(v_q(\kappa)+\frac1{q-1}\right)
                \big(2k'M-k'(k'+1)\big),                            \tag{4}
$$
since the sum of any $k'$ distinct indices in $[0,M-1]$ is at most $k'M-k'(k'+1)/2$ and $v_q(i!)\le i/(q-1)$.

For $m$ large take $k'=m+\deg P_0+1$, allowing zero rank if $P_0=0$. When (4) applies and $v_{\mathfrak q}J_m(L)>0$, its right hand side bounds $v_{\mathfrak q}J_m(L)-O_{q,L}(k')$. Indeed the difference operators are integral row and column operations on the entire integer evaluation matrix. Expand their minor by Cauchy–Binet and then expand the sum of the true analytic kernel and the fixed-rank polynomial. Any surviving term uses at least $m$ rows and columns from the true kernel. On the shrunken disk its entries are bounded; scale them once to be integral. Every $m$-subminor before scaling is a limit of actual allowed Hankel minors up to a fixed scalar per entry, and therefore has valuation at least $v_{\mathfrak q}J_m(L)-O_{q,L}(m)$. This holds because positivity of the numerator ideal forces every nonzero admissible determinant to have at least that valuation. Every larger subminor retains this lower bound up to $O_{q,L}(k')$ by integral Laplace expansion including an $m$-subminor. The discarded polynomial entries and the fixed scale factors have bounded denominators per column. This proves the asserted comparison without replacing the original determinantal ideal by the ideal of a transformed angular measure.

## A common subsequence for all the support primes

For fixed $L$ there are only finitely many relevant rational primes. For the set $\mathcal Q$ of inert primes requiring the preceding blocks choose real numbers $T_j\to+\infty$ with
$$
             \operatorname{dist}(T_j/\log q,\mathbf Z)\to0
                         \qquad (q\in\mathcal Q).
$$
For example one can take positive integers $T_j$ by simultaneous homogeneous Dirichlet approximation to the finite list $1/\log q$. If the approximating integers have a bounded subsequence as the precision tends to zero, one of them already supplies an exact simultaneous period and its positive multiples suffice. In all cases the times may be chosen strictly increasing and unbounded. Write $h_j(q)$ for a closest integer and $M_j(q)=q^{h_j(q)}$. Then $M_j(q)/e^{T_j}\to1$ for every $q\in\mathcal Q$. Use the single global integer
$$
                         m_j=\lfloor 2e^{T_j}/5\rfloor .
$$
When $\mathcal Q$ is empty any unbounded sequence suffices. For every place above each prime in the finite set requiring (4), $k'=m_j+O_{q,L}(1)\le0.49 M_j(q)$ eventually. Moreover $(2k'M_j(q)-k'(k'+1))/m_j^2\to4$. This proves (2) on the same $m_j$. No linear independence of logarithm reciprocals, or inhomogeneous simultaneous approximation, is used. The uniform lower fraction in (3) is what allows the same factor $2/5$ for every place.

It remains to bound the terms from the other primes in this same norm. Write $g=(L,q-\chi_K(q))$. For a large split prime with $g\le q^{\epsilon'}$ the [ordinary tame-support theorem, (1)](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) gives zero valuation for every size; here $\epsilon'>0$ is its absolute constant. We used the full ordinary theorem with the two original Euler factors and its estimate on the discarded part of the measure on the inner ball. At any other sufficiently large split prime we have $q<g^{1/\epsilon'}$. At an inert prime where the prescribed-angle size condition fails, $q<(c_0g)^{1/\epsilon}$. For either of these last two classes take the native subgrid with both row and column indices multiplied by $e'=(q-\chi_K(q))/g$. Its entries are $(e')^{-2}$ times those for the native stride $Le'$, with $q\nmid e'$ and $1+v_q(Le')=\tau$. Thus the original ideal has no larger valuation. The [fixed nonzero native layer](2026-12-10-a-fixed-positive-sign-anticyclotomic-layer-as-the-study-prime-varies.md) together with the simultaneous disk bound supplies the all-size quadratic coefficient $O(q^{n_0}(1+v_qL))$ for an absolute $n_0$. The indexing of the inert even layers and the ordinary inner-ball correction are already included in that all-size estimate; increasing $n_0$ is harmless. The finitely many remaining good primes have $O_q(1+v_qL)$ by the same native subgrid and a fixed available character. This proves that on the common sequence every valuation coefficient is bounded by $O((1+v_qL)g^B)$ for an absolute $B$ (enlarging the constant for the fixed $c_0$).

For each divisor $g\mid L$ the common-support proof bounds the sum of $\log q$ of its *actually supporting* primes by $O(g\log(2g))$. The normalized residue degrees over each good $q$ sum to one. Summing the estimates above over this one fixed finite support proves (1). The simultaneous construction is needed only for the lower capacity; the proof does not give (2) at every integer $m$. Bound (1) leaves open the substantially smaller growth required to deduce infinitely many finite whole usual primary groups from the native quadratic lower bounds.

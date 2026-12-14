# The full two-sided primitive denominator of one fixed rational point escapes double wild splitting at every sufficiently deep level of every large ordinary study prime

Fix a nontorsion rational point $P$ on $E:y^2=x^3+225$ and an optional finite abelian extension $J/K$ of $K=\mathbf Q(\sqrt{-3})$, both independent of the study prime. After one fixed choice there is a nonconstant rational function $F\in\mathbf Q(E)^\times$ with $F(0)=1$ and a positive integer $c$ killing its torsion divisor support. For every sufficiently large split study prime $p$, let $\pi=\psi(\mathfrak p)$ at the connected ordinary place of $K$. Write $d=\operatorname{ord}(\bar P)$, $t=v_p(\log_E([d]P))$, and $\varphi=d\log F/\omega_E$.

For $b\ge1$ take **both** primitive slots in the same study division group, and set
$$
         B_b(P)=\prod_{\substack{T\in E[p^b]\\
                  T_\pi,\ T_{\bar\pi}\ {\rm both\ primitive}}}
                                      \frac{F(P+T)}{F(T)}\ \in\mathbf Q^\times .
 \tag{1}
$$
There are no other moving conductors.

**Theorem.** For this fixed $p$ there is an explicitly described periodic sequence of finite integers $h_b\ge0$, with $\max_b h_b\ll_{E,F} p$, for which every sufficiently large $b$ satisfies
$$
          v_p(\log_p B_b(P))=b-1+t+h_b .
 \tag{2}
$$
For each such $b$ there is a good rational prime $\ell$ splitting completely in the normal closure of $J$, having the exact annihilator $(p^b)$ for the reduction of the fixed multiple $[c]P$, and satisfying
$$
 b\le v_p(\ell^{p-1}-1),\qquad
 v_p\bigl(d_\ell([p^b c]P)\bigr)+v_p(\ell^{p-1}-1)
                           \le b-1+t+h_b .
 \tag{3}
$$
Here $d_\ell$ is the positive formal intersection depth. The construction makes $\ell$ split in $K$ and on the full group $E[p^b]$. In particular for every sufficiently large $b$ the same prime fails to split on $E[p^{2b}]$. Supports of different levels are disjoint. This is a statement about a specified fixed rational point, for every large ordinary study prime, including those with positive local logarithm index.

### A single function stable under the actual CM Frobenius

Use the two fixed old columns, a nonconstant rational norm column, and if needed a pair of non-conjugation-invariant torsion supports from [the rational primitive-divisor construction](2026-12-14-primitive-prime-divisors-of-one-fixed-elliptic-point-escape-a-prescribed-teichmuller-neighborhood-with-a-joint-bound-on-multiplicity-at-every-study-prime.md). In that construction the two support annihilators are fixed conjugate and unequal ideals $\mathfrak a,\bar{\mathfrak a}$, each divisible by the conductors of $J$ and its conjugate. The unequal ideals can be used even for $J=K$. Every support point is nonzero. Choose $c$ divisible by their rational exponents. By replacing the function with its pullback by one fixed integer composed of old-conductor primes, arrange that $\varphi(P)\ne0$. Indeed the original nonconstant function has only finitely many zeros of its logarithmic derivative and the multiples of $P$ used here are distinct. The two support ideals acquire the corresponding fixed common factor, still retaining their difference and all prescribed conductor factors. Enlarge $c$ accordingly.

Every good CM Frobenius multiplier $\gamma=\psi(\mathfrak l)$ prime to $c$ preserves this divisor with its multiplicities. In fact Galois preserves the divisor of the rational function and acts on the support torsion by $[\gamma]$. This includes the two separate multipliers $\pi,\bar\pi$ for any sufficiently large split $p$. Hence for every $\beta=\pi^i\bar\pi^j$ the same function, with the same normalization, gives the kernel product
$$
                \prod_{T\in E[\beta]}\frac{F(Z+T)}{F(T)}
                                               =F([\beta]Z).
 \tag{4}
$$
The divisors agree and evaluation at $0$ determines the constant. The earlier [single-slot computation](2026-12-14-a-signed-part-of-the-true-single-slot-primitive-denominator-has-exact-artin-depth-at-every-wild-level-of-the-study-prime.md) also admits this simplification for functions preserved by the CM Frobenius on their old divisor. Formula (4) is used simultaneously on the four divisors of the two-dimensional primitive grid.

### The nonvanishing periodic coefficient

Write $P=P_0+P_f$ locally, with $P_0$ the prime-to-$p$ torsion lift of $\bar P$. Both points are over $\mathbf Q_p$, and $L=\log_E(P_f)$ has valuation $t$, since $p\nmid d$ as in the single-slot result. We have $[\pi]P_0=P_0$ by reduction and uniqueness of the torsion lift. The point $P_0$ is algebraic, so it also determines a point over the global abelian field $K(P_0)$. Let $\tau$ be arithmetic Frobenius over the *opposite* prime $\bar{\mathfrak p}$ on this field. Its action on $P_0$ is $[\bar\pi]P_0$. Set
$$
        f_j=\varphi([\bar\pi^j]P_0)=\tau^j f_0,\qquad
        H_b=(\pi-1)(\bar\pi f_b-f_{b-1}),\qquad h_b=v_{\mathfrak p}(H_b).
 \tag{5}
$$
All $f_j$ are finite and integral here for large $p$. Indeed their arguments reduce to points of exact order $d$, which exceeds the fixed pole orders, since $[\bar\pi]P_0=[p]P_0$ and $d$ is prime to $p$. Also $f_0$ is a unit by $\varphi(P)\ne0$ and deletion of finitely many study primes. The sequence in (5) is periodic as actual algebraic numbers. If $\bar\pi f_b=f_{b-1}$ held for one index, its conjugates by all powers of $\tau$ would give the same relation around the whole orbit. This would imply $\bar\pi^{\operatorname{ord}(\tau)}=1$, since $f_0\ne0$. Its complex absolute value is $\sqrt p$, so this is impossible. Thus every $H_b$ is nonzero, even if a given residual coefficient vanishes modulo $p$.

For a uniform bound on its finite valuation, the $\varphi$-values at torsion points away from poles have bounded absolute height in terms of the fixed function and curve. This follows by the height comparison with a fixed ample divisor on $E$ and the bounded difference between naive and canonical height at torsion points. Further,
$[K(P_0):K]\le |O_K P_0|\le\#E(\mathbf F_p)$: the CM orbit is among the generators of the annihilator of $P_0$, and the whole $O_K P_0$ reduces injectively into $E(\mathbf F_p)$ at a split study prime. The height of $H_b$ is $O_{E,F}(1+\log p)$ by (5). A single positive local order times $\log p$ is bounded by the field degree times the absolute height. The Hasse bound now yields the stated $O_{E,F}(p)$ estimate, without asserting that the residues in (5) are always units.

### Exact same-level expansion

Inclusion and exclusion in (4) give the exact rational number
$$
 B_b(P)=
 \frac{F([p^b]P)\,F([p^{b-1}]P)}
      {F([\pi p^{b-1}]P)\,F([\bar\pi p^{b-1}]P)} .
 \tag{6}
$$
The two denominator arguments are conjugate, which also proves rationality. At $P_0$ the same quotient equals one identically: $[p^b]P_0=[\bar\pi^b]P_0$, while $[\pi p^{b-1}]P_0=[\bar\pi^{b-1}]P_0$. In particular the old torsion constants cancel *before* taking a logarithm.

On each disk of the points $[\bar\pi^j]P_0$, $F$ is an integral unit for large $p$. For an increment with formal logarithm $z$ of valuation at least one, the logarithm of the unit quotient is $\varphi([\bar\pi^j]P_0)z+O(p^{2v_p(z)})$, by the integral parameter expansion used in the single-slot calculation. In the numerator of (6) the two increments have logarithms $p^b L,p^{b-1}L$, and their base disks are indexed by $b,b-1$ respectively. In the denominator the increments are $\pi p^{b-1}L,\bar\pi p^{b-1}L$ and the base disks are indexed by $b-1,b$. Subtraction gives
$$
     \log_p B_b(P)=p^{b-1}L H_b+
                             O\big(p^{\,2(b-1+t)}\big).
 \tag{7}
$$
Thus (2) holds whenever $b-1+t>h_b$, in particular throughout a tail of the entire tower.

### The two-sided primitive prime in the rational factorization

At a good place prime to $cp$, reduction preserves all the relevant torsion. A nonunit factor of (1) occurs at a unique collision $\bar P+\bar T=\bar S$ with a divisor point $S$ of $F$ and a point $T$ primitive on both $p^b$-axes. Uniqueness follows since the difference of two candidates has both old order and $p$-power order. The denominator factors are units. Coprimality gives
$$
           \operatorname{Ann}_{O_K}(\bar P)
                    = (p^b)\mathfrak a\quad\hbox{or}\quad(p^b)\bar{\mathfrak a}.
$$
At an inert good place a rational point has conjugation-invariant annihilator, so every actual exterior prime is split. Its Frobenius fixes the whole kernel of this ideal, generated by $\bar P$ over $O_K$. The CM generator for the split place is consequently one modulo that ideal. This gives full splitting at $J$ and its conjugate and on $E[p^b]$. The same collision shows that $[c]P$ has exactly the asserted annihilator. Its formal intersection depth after multiplication by $p^b$ equals the multiplicity of the collision since $[p^b c]$ is étale at this place. The valuation $v_\ell B_b$ is the latter depth times the fixed signed divisor order of $F$ at $S$. The nonzero divisor orders are units for all large study primes.

At any fixed exceptional residue characteristic other than $p$, including those of $c$ and of bad reduction, pass to a fixed field of potential good reduction and cancel the common vertical scale in each ratio. For all sufficiently large $p$, the reductions of the fixed point and support have order prime to $p$ at all these fixed places, whereas the marked torsion in (1) retains its $p$-power order. At a place over the study prime itself, the connected axis reduces to zero but the opposite primitive axis remains of exact order $p^b$. It cannot meet the old torsion up to translation by the rational point of prime-to-$p$ reduction order. Thus all these places have zero valuation in (1).

Taking the $p$-adic logarithm of the rational factorization gives $\log_p B_b=\sum_\ell v_\ell(B_b)\log_p\ell$. At a factor, $v_p(\log_p\ell)=v_p(\ell^{p-1}-1)\ge b$. At least one summand has valuation at most (2), proving (3). For $b>t+\max_j h_j$ it has $v_p(\ell^{p-1}-1)<2b$, so $\ell$ does not even split on $\mu_{p^{2b}}$.

The [two-sided primitive mark for translates of the actual Heegner numerator](2026-12-13-primitive-reductions-of-one-genuine-heegner-translate-have-a-unique-rational-mark-and-read-the-full-two-sided-cm-division-ray.md) would test finiteness at $p$ if such an escape were obtained for the required moving point. Here the primitive reductions occur for a fixed rational point. There is a concrete distinction in applying (7) after tracing a variable point. In a totally ramified abelian field over $K_{\mathfrak p}$ all conjugates of a point have the same reduced point and the same prime-to-$p$ torsion lift when the reduction order is prime to $p$. The fixed-function linear term after norm is then $H_b$ times the logarithm of the trace of the point, with the common factor $p^{b-1}$. For the previous integral numerator $Y_r=\sum_{u} [u]\sigma_{u^{-1}}X_r$, its trace is $(p^r\varphi_{\rm Euler}(p^r)/2)\operatorname{Tr}X_r$ using the least positive representatives. This built-in divisibility explains why the fixed-point escape does not transfer by taking that norm.

# R4107 — One rational integer on each pure wild layer recovers the original quadratic coefficient through the weight-three CM Hecke recurrence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-rational-integer-on-each-pure-wild-layer-recovers-the-original-quadratic-coefficient-through-the-weight-three-cm-hecke-recurrence.md)。以下保留全部证明正文。

# One rational integer on each pure wild layer recovers the original quadratic coefficient through the weight-three CM Hecke recurrence

Keep the two original Fermat rows $q=19,37$, the common old Euler deletions and the split primary progression of the [translated product formula](../notes/2026-12-14-the-complete-pure-wild-fourier-translates-of-both-original-fermat-products-have-a-depth-independent-denominator.md). Write $p=\pi\bar\pi$, $v(\pi)=1$ at the marked place, $L=p^n$, and $C_L=\langle Y\rangle$. The Hecke character of the passive Fermat curve is $D$. The fixed weight-three CM eigenform $\theta(D^2)$ has at $p$ the roots and rational integral Hecke coefficients
$$
 U=\bar\pi^2,\quad V=\pi^2,\quad a=U+V,\quad UV=p^2,\qquad
 B_d=a_{p^d}=\sum_{i=0}^d U^iV^{d-i}.
$$
In particular $B_0=1$, $B_1=a$, $B_d=a B_{d-1}-p^2B_{d-2}$, and $|B_d|\le(d+1)p^d$ in $\mathbf C$. These expressions are symmetric in the two marked primes.

For the order and usual-primary implications restrict further to the retained primes of the [native four-coefficient comparison](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md), using its exterior reference character. Its nontrivial Frobenius can be imposed while splitting in the old marking ray field: its cyclic tower is ramified at the new prime and disjoint from that old field, by total inertia there. The two excluded anomalous traces remove a density-zero set. On this intersection the original target series has even order at least two, and order two implies finiteness of the entire usual primary. The trace and integral constructions themselves use the old progression.

Let $a_0$ be the passive weight-one value at the original marked CM point in the fixed differential. It is nonzero by its rank-zero central value. Put $\widetilde S_b(j)=S_{q,b}(j)/a_0^2$. There is a fixed integer $D_*>0$ such that, with $s_k(j)=D_*p^2\widetilde S_{k+1}(j)$, the following are integral group rings and rational integers:
$$
 x_n(j)=p^{-n}\sum_{k=1}^n B_{n-k}p^{k-1}s_k(j\bmod p^k),
 \quad X_n(Y)=\sum_{j\bmod L}x_n(j)Y^j\in\mathcal O_K[C_L],
 \quad X_0=0,                                                         \tag{1}
$$
$$
 A_{q,n}=\sum_{j=1}^{(L-1)/2}j^2\,\operatorname{Tr}_{K/\mathbf Q}x_n(j)
 \in\mathbf Z.                                                        \tag{2}
$$
Write $F_{q,p}(X)$ for the actual target Katz series times the inverse-cubic companion at the inverse argument, with its original fixed old Euler deletions. There is a $p$-adic unit $c$, common to both targets and to all depths, for which
$$
 \boxed{\quad (U-V) A_{q,n}
          \equiv 2U^{n+2}\,[X^2]F_{q,p}(X)/c\pmod {p^n}.\quad}       \tag{3}
$$
Thus either all the $A_{q,n}$ are divisible by $p^n$, or their valuations are eventually exactly the finite valuation of the original quadratic coefficient. The first alternative is equivalent to original order at least four, using the even-order result for these targets. The second gives the original rank-two criterion at $p$. The constant $c$ contains a local CM period.

### Descent of the opposite-character product

Choose a $K$-model for the original $j=0$ CM elliptic curve and an invariant differential over $K$. Passing to this model multiplies every weight-one evaluation by the same fixed scalar, which cancels on division by $a_0^2$. A conjugation over $K$ acts on the old full marking by a scalar $h\in(\mathcal O_K/M)^\times$. To verify its action on the form as well as its argument, group the lattice Eisenstein sum by its residue classes modulo $M$. Each nonzero old residue $P$ contributes the torsion Eisenstein value $E_1^*(P)$ in the marked differential, times the old weight $c_\xi(P)$ and a common scalar. This identity follows from the Hecke trick on the finitely many cosets. The nonzero-torsion weight-one Eisenstein section is defined over the field of the marked point: in characteristic zero its value can equally be expressed by the logarithmic derivative of the multiplication function at a lift, or by the algebraic weight-one Eisenstein series on the elliptic curve with its section of order $M$. The finite coefficients $c_\xi$ have values in $K$. On the old units, $c_\xi=c_0\bar\xi$ is a multiplicative character, and the complement is stable under multiplication by $h$. Thus an old relabeling multiplies the two rows together by the same scalar as the square of the passive row. At the varying prime the diagonal CM action translates every slope by a common unit, whose factors cancel between the two opposite variable characters. The permutation of the values of the characters carries along the character on the shift. These facts applied simultaneously at source and quotient prove $\widetilde S_b(j)\in K$.

In the chosen complex embedding each $\ell_\xi(\chi)/a_0$ is real. Indeed, up to the same common period, its Dirichlet series is that of $D\xi\chi$ at the real central argument. The term on the conjugate ideal is the complex conjugate of the term on the original ideal, since $D^c=\bar D$ and the finite characters are anticyclotomic. This carries through analytic continuation and the symmetric old Euler deletions. Complex conjugation in the weighted Fourier sum therefore gives $\overline{\widetilde S_b(j)}=\widetilde S_b(-j)$. In particular both places of $K$ over $p$ can now be checked by one marked-place calculation and inversion of the group generator.

### The two stabilizations of the same integral table

Denote by $m_n(j)$ the masses of the original product $F_{q,p}$. The [primitive ordinary interpolation](../notes/2026-12-14-the-complete-pure-wild-fourier-translates-of-both-original-fermat-products-have-a-depth-independent-denominator.md) gives
$$
  s_k(j)=U^{k+1}\big(p m_k(j)-m_{k-1}(\bar j)\big)/c,\qquad
  c=c_p a_0^2/D_*.
$$
Choose $D_*$ to clear the fixed old denominators of $p^2\widetilde S_b(j)$ and exclude its prime factors. This makes $c$ a local unit. The mass $m_0$ is zero. Write $\operatorname{inf}x$ for the table on the next level taking the parent value at every child, and $\operatorname{pr}$ for summation over children. Subtracting $(V/p)\operatorname{inf}x_{n-1}$ in (1) replaces $B_{n-k}$ there by $U^{n-k}$. The masses telescope:
$$
 x_n-(V/p)\operatorname{inf}x_{n-1}=U^{n+1}m_n/c.                   \tag{4}
$$
Since $v(V/p)=1$, induction gives integrality at the marked place. Reflection gives it at the opposite place, where the local unit root after conjugation is $\pi^2$. Equation (1) introduces no further denominators away from $p$. This proves its claimed global integrality, as well as $\overline{x_n(j)}=x_n(-j)$. Each $X_n$ has augmentation zero by primitivity. From (4) or primitive orthogonality,
$$
 \operatorname{pr}x_n=a x_{n-1}-p\,\operatorname{inf}x_{n-2}\quad(n\ge2).
$$
More explicitly, at every character $\chi$ of exact order $p^k$, $1\le k\le n$, its Fourier value is
$$
 X_n(\chi)=D_* B_{n-k}p^{k+1}
             \ell_\nu(\chi)\ell_{\nu^{-1}}(\chi^{-1})/a_0^2.          \tag{5}
$$
Indeed in (1) all but the $k$th summand have zero Fourier transform there, and the $k$th weighted trace contributes $p^n$ copies of the same product. In particular the lower-conductor multipliers in this global table are the actual Hecke coefficients of the fixed CM form.

### The exact rational coefficient

Let $\iota$ send $Y$ to $Y^{-1}$, and put $Z=Y+Y^{-1}-2$. The symmetric element $X_n+\iota X_n$ has rational integer coefficients. Express it as a polynomial in $Z$ by taking the representatives $0,\pm1,\ldots,\pm(L-1)/2$. Since the linear coefficient of $Y^j+Y^{-j}$ as a polynomial in $Z$ is $j^2$, its linear coefficient is exactly (2). Every other polynomial lift gives the same coefficient modulo $L$. In fact the monic vanishing polynomial for $Z$ on $C_L$ is $Z\prod_{k=1}^n\Psi_k(Z)$ where $\Psi_k$ corresponds to primitive characters of order $p^k$ modulo inversion and $\Psi_k(0)=\pm p$. The last assertion follows from $\prod_{\zeta\ {\rm prim}}(1-\zeta)=p$, grouping the roots in inverse pairs. Equivalently, in the $Y=1+X$ coordinate, reduction modulo $Y^L-1$ preserves the first three Taylor coefficients modulo $L$ for $p>3$.

Symmetrize (4). The inflation of an element of $C_{p^{n-1}}$ is multiplication of a lift by the symmetric norm $\sum_{t=-(p-1)/2}^{(p-1)/2}Y^{t p^{n-1}}$. Its constant value at $Y=1$ is $p$. Since the parent has zero augmentation, the linear coefficient in $Z$ of the symmetric inflation is $p A_{q,n-1}$ modulo $L$. The output of the integral measure on the other side of (4), added to its inverse, has linear coefficient in $Z$ equal modulo $L$ to $2[X^2]F_{q,p}$: both the constant and first derivative of the actual product vanish, inversion preserves the quadratic coefficient, and $Z=X^2/(1+X)$. This proves
$$
 A_{q,n}\equiv V A_{q,n-1}+2U^{n+1}[X^2]F_{q,p}/c\pmod {p^n}.
$$
Upon iteration each earlier error remains zero modulo $p^n$ because $v(V)=2$. The finite geometric sum differs from $U^{n+2}/(U-V)$ by a term divisible by $p^{2n}$. This gives (3).

### A smaller integer with the same test

Replace $j^2$ in (2) by its centered integer residue $w(j)$ modulo $L$ and call the resulting integer $A'_{q,n}$. Its congruence (3) persists. Uniformly,
$$
             |A'_{q,n}|\ll p^{2}L^{5/2}\log(2L)\log(2pL).             \tag{6}
$$
Here are the two estimates that enter. For the centered sawtooth on $\mathbf Z/L$ the normalized additive Fourier coefficient at a nonzero centered frequency $h$ is $O(L/|h|)$, by its first difference or a geometric sum. Its constant term is zero. On composing with $j\mapsto j^2$, the quadratic Gauss sum at any resulting linear frequency has absolute value at most $\sqrt{L\gcd(h,L)}$. This follows by squaring and summing over the difference of the two arguments; $2$ is a unit. Summation over the exact powers of $p$ dividing $h$ consequently bounds the normalized additive transform of $w$ by $O(\sqrt L\log(2L))$, uniformly at every frequency. Reflection and $w(0)=0$ give $A'_{q,n}=\sum_j w(j)x_n(j)$.

Second, the Archimedean Plancherel estimate for the individual weight-one tables gives $\sum_{\operatorname{ord}\chi=p^k}|\ell_\nu(\chi)\ell_{\nu^{-1}}(\chi^{-1})|\ll p^{k+1}\log(2p^{k+1})$ on this tame component. Therefore the sum of $|X_n(\chi)|$ over exact orders in (5) is at most a fixed constant times
$$
 \sum_{k=1}^n (n-k+1)p^{n+k+2}\log(2p^{k+1})
                 \ll p^{2}L^2\log(2pL).
$$
The trivial character contributes zero. Pairing these two Fourier estimates proves (6). The proven archimedean exponent in (6) is $5/2$; the extra central zero gives divisibility by $L$. These estimates leave open the nonvanishing of one of the original quadratic coefficients at infinitely many split primes.

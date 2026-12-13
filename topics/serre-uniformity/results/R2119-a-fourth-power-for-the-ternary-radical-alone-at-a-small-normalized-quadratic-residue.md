# A fourth power for the ternary radical alone at a small normalized quadratic residue

Use any selection of attained nonsplit normalizer levels above 37 of a non-CM rational elliptic curve with noncube $J=j(E)$. Set
$$
              T=\prod_{q\ge5,\ 3\nmid v_q(J)}q,\qquad
              M=\mathbf Q(\sqrt{-3}).
$$
Let $\lambda$ be any product of selected rotation signs other than $1,\chi_M$. Write $D$ for its primitive conductor and
$$
 W=\min_{\substack{g\in G_\mathbf Q\\
                   \chi_M(g)=1,\ \lambda(g)=-1}}
          \prod_{\chi_K(g)=-1}P_K,\qquad
 A=1+\frac{\log D}{\log W},
 \qquad \mathcal R=\frac{L(1,\lambda)}{L(1+1/\log D,\lambda)}.
$$
Here $P_K$ is the product of the selected levels with actual rotation field $K$. In particular $W\ge P_K$ for $\lambda=\chi_K$.

**Theorem (proved).** There are absolute constants $b,c>0$ such that for all sufficiently large $W$
$$
       T\le W^{4+b}\quad\Longrightarrow\quad
        \mathcal R\ge\exp(-c A\log(2A)),\qquad
        (1-\beta)\log D\ge\exp(-c A\log(2A))                       \tag{1}
$$
for every real zero $\beta<1$ of $L(s,\lambda)$.

Consequently, when $\log D=O(\log W)$ and $\mathcal R\to0$ or $(1-\beta)\log D\to0$, we must have $T>W^{4+b}$ eventually. This removes the entire $D$ factor from [the conductor product bound](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) on that branch. In particular it applies to a single actual sign, with arbitrary denominator and no assumption about other fields.

## 1. A set splitting for the product sign

Let $b_0>0$ be the absolute saving in the conductor product bound, and $\eta>0$ the constant in its positive reciprocal mass input. Take
$$
       0<b<\min(1,b_0/2),\qquad (4+b)(1/2-\eta)<2 .
$$
If $T\le W^{4+b}$ then $D\gg W^{b_0-b}$, in particular $D\to\infty$. Use that same positive mass theorem for the nontrivial cubic character of $M(\sqrt[3]J)/M$ with the **fixed** quadratic character $\chi_{-4}$ pulled back by norm, nonprincipal over $M$. Use parameter $X=C\max(T,W^2)$ with $C$ an absolute sufficiently large constant. We obtain primes split in $M$, unramified with nontrivial cubic value, of reciprocal sum $\ge\eta$ in
$$
            W^\eta< X^\eta<q<X^{1/2-\eta}<W^2/4 .
$$
The strict upper inequality holds for large $W$. Remove true poles with negligible loss as in §1 of the conductor product bound, since the total selected product is at least $W$.

For **every** Frobenius lift at any remaining prime, the projective action on the three-torsion lines is a three-cycle. Indeed it is even and its image on the three partitions is a nontrivial three-cycle, independently of inertia. Hence every such lift has a true nonzero integral good-model trace by the same argument as §2 there. In particular it is not a coefficient prime. A lift with $\lambda=-1$ would have trace divisible by a product of negative levels at least $W>2\sqrt q$, impossible. Thus $\lambda$ must be unramified at $q$ and $\lambda(q)=1$. This last conclusion uses all lifts, so we need not estimate the number of prime divisors of a possibly very large $D$.

We have a set of primes in $(W^\eta,W^2)$ with $\lambda(q)=1$ and reciprocal sum $S\ge\eta/2$.

## 2. Allowing unbounded conductor exponent

Set
$$
  k=\left\lceil\frac{\log D}{\eta\log W}\right\rceil,\qquad
  z=\min(D^{1/80},W^\eta),\qquad
  V(y)=\prod_{\ell<y}(1-1/\ell)(1-\lambda(\ell)/\ell).
$$
Ordered products of $k$ of our primes with repetitions have norms between $D$ and $D^{C_1}$ with an absolute $C_1$, since $D\gg W^{b_0-b}$. Each integer obtained has at most $k!$ orderings, is $z$-rough and has $(1*\lambda)(n)\ge1$. Consequently
$$
             S^k/k!\ll L(1,\lambda)V(z)\log D.                    \tag{2}
$$
Indeed sum the upper sieve estimate (2) of [the sieved norm theorem](R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root.md) with reciprocal weights on dyadic blocks. That estimate works with either parity of the primitive quadratic character and with any $z\le D^{1/80}$, since its local densities are unchanged in form, the sieve level $D^{1/12}$ suffices and $V(z)\gg1/\log^2 D$. For blocks above $D^{49}$ the same hyperbola estimate follows at once by periodicity, or by taking any fixed upper exponent in the Burgess argument. The constants are independent of $k$.

Mertens' bounds give
$$
       V(z)/V(D^{1/80})\ll A^2,\qquad
       L(1,\lambda)V(D^{1/80})\log D\asymp\mathcal R
$$
using the Euler comparison in [the zero count, §4](R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power.md). Since $k\ll A$, (2) gives the first assertion.

For the second, if $0<\beta<1$ is a real zero, then for $1<s\le1+1/\log D$,
$$
                  L'(s,\lambda)/L(s,\lambda)
                             \ge (s-\beta)^{-1}-O(\log D).
$$
Use the same paired Hadamard derivative as in [the linear logarithmic profile theorem](R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales.md), retaining this one positive term. Integration gives $\mathcal R\ll(1-\beta)/(1+1/\log D-\beta)$. For $\beta\le0$ the assertion is immediate. This proves (1).

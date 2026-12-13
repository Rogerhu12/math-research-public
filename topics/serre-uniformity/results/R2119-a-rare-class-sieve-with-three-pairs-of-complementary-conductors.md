# A rare-class sieve with three pairs of complementary conductors

Let $B\to\infty$ and consider elementary abelian 2-extensions of rank three with group $G$, nonidentity target $g$ and character conductors $d_\xi\ll B^A$ with $A$ fixed. Suppose for a nontrivial $\psi$ positive on $g$,
$$
                  L(1,\psi)/L(1+1/\log B,\psi)\longrightarrow0 .
$$
Write
$$
 a=\limsup\log_B d_\psi,\qquad
 b=\limsup\max_{\xi\ne1,\psi}\log_B(d_\xi d_{\xi\psi}).
$$

**Theorem (proved).** For each fixed $t>\max(a/2,b/4)$ the unramified primes of class $g$ in $(B^t,2B^t]$ number at least $B^{t-o(1)}$. This is a count in a class of vanishing reciprocal mass, including the case where $\psi$ is real quadratic in the field sense.

**Application.** In [the critical two-determinant sequence](R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold.md) take the uniquely degenerating $\psi$. Then
$$
 \frac{\log d_\psi}{\log B}
                    \ \text{approaches the set }\{0,1\}.           \tag{1}
$$
In the first alternative some pair $\xi,\xi\psi$ outside $\{1,\psi\}$ must have **both** conductors $B^{1-o(1)}$. In the second alternative the least common multiple of $r_1r_2$ and $D$ is $B^{1-o(1)}$ and almost all its logarithmic weight is carried by $d_\psi$.

## 1. Counts with roughness conditions

Put $c=1*\psi$, $L=L(1,\psi)$ and
$$
          V(w)=\prod_{\ell<w}(1-1/\ell)(1-\psi(\ell)/\ell).
$$
Use $X=B^t$. Choose fixed $\gamma>0$ with $t/2>a/4+5\gamma$ and $t>b/4+5\gamma$. For all large $B$ and all $B^{t/2-\gamma}\le Y\le 2X$ one has for $z=B^{\gamma/20}$
$$
        \sum_{\substack{Y<n\le 2Y\\P^-(n)\ge z}} c(n)
                              \asymp Y L V(z),                       \tag{2}
$$
where $P^-$ denotes least prime factor. For $Y=X$ and every $\xi\notin\{1,\psi\}$ one also has
$$
     \left|\sum_{\substack{X<n\le2X\\P^-(n)\ge z}}
                              c(n)\xi(n)\right|
                         \le \tfrac1{10} X L V(z),                  \tag{3}
$$
taking $\gamma$ smaller in the **definition of $z$ only**, if necessary. We detail a positive-sequence justification of this last assertion.

For all $w$ with $B^{a/4+\gamma}\le w\le4X$, one has
$$
                   \sum_{n\le w} c(n)=Lw+O(wB^{-\kappa})
$$
for some fixed $\kappa>0$. For $w\ge B^{b/4+\gamma}$ through $4X$,
$$
                    \sum_{n\le w} c(n)\xi(n)=O(wB^{-\kappa}).
$$
Indeed $c(n)\xi(n)$ is the convolution of the primitive $\xi$ and the pointwise product $\psi\xi$, the latter possibly imprimitive. Removing the extra Euler factors costs a divisor sum over a number $\ll B^{2A}$, with terms of large index negligible by the trivial divisor bound and the reciprocal of the index. For the primitive pair apply Dirichlet's hyperbola method with the two cutoffs exceeding their respective fourth powers of conductors in the sense $d_i^{1/4}B^{\gamma/8}$ or larger, their product the summation limit (reserve $B^{\gamma/4}$ for the Euler factors). In each hyperbola sum a long nonprincipal factor saves a power by Burgess, or by periodicity for $d_i\le B^{\gamma/16}$. For $c$ the principal factor contributes $Lw$ by summing the other factor up to $d_\psi^{1/4}B^{\gamma/8}$, estimating its tail by partial summation and the same power saving. The floor errors save a power by the cutoff. These are the rational character estimates used in [the split-prime sieve](R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root.md), valid for either parity by Burgess for cube-free odd conductor with bounded factor at two. Multiples of squarefree $d\le B^\gamma$ are selected by the Euler multiplier there, with every coefficient of index $m$ multiplied by $\xi(m)$ for a twist. Since $d\mid m\mid d^2$, the size margins above suffice. The local densities in the untwisted sum are
$$
              g_0(\ell)=(1+\psi(\ell))/\ell-\psi(\ell)/\ell^2.
$$
Absolute remainders summed over $d\le B^\gamma$ save a fixed power relative to $Y$ in the stated ranges by $\sum_{d\le B^\gamma}3^{\omega(d)}/d\ll(\log B)^3$.

Apply the dimension-two fundamental lemma to $c$ and at $X$ also to $c(n)(1\pm\xi(n))\ge0$, using the **same** densities and main term for both signs. The interval products of $(1-g_0)^{-1}$ satisfy the required hypothesis by Mertens since $1-g_0(\ell)\ge(1-1/\ell)^2$. Use a sufficiently small fixed exponent of $z$ that all relative sieve errors are at most $1/20$ for large $B$, possible since $LV(z)\ge B^{-o(1)}$ by Siegel and Mertens. See Friedlander and Iwaniec, *Opera de Cribro* (2010), Theorem 11.13 and §11.19 as in the cited sieve. This proves (2) and (3).

## 2. Class projection and composites

Among the rough $n$ with $c(n)>0$ coprime to all field discriminants one has $\psi(n)=1$. The removal of multiples of ramified primes at least $z$ costs $O(XB^{o(1)}/z)$ by the divisor bound and the polynomial discriminant. On this kernel the four characters are represented by one in each pair $\{\xi,\xi\psi\}$. Orthogonality, (2) with the stated relative error and (3) show that the rough $n$ in the prescribed class (product of the prime Frobenius elements with multiplicity) have total $c$-weight $\gg XLV(z)$.

An inert prime divisor for $\psi$ must occur at least twice and all squares of primes at least $z$ cost $O(XB^{o(1)}/z)$. By [the negative-coset theorem](R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) the primes $z\le q\le\sqrt{2X}$ with $\psi(q)=1$ have reciprocal sum $o(1)$. For every such prime use $c(qm)\le2c(m)$ and (2) at $Y=X/q\ge B^{t/2-\gamma}$. Hence the total composite contribution is $o(XLV(z))$. The remaining primes have weight two, proving the count.

## 3. Application

Pass to a subsequence with convergent conductor exponents. Put $J=\operatorname{lcm}(r_1r_2,D)\le B$. All conductors divide $J$ (primitive conductors of products divide the least common multiple), and at every odd prime of $d_\psi$ precisely one member of each pair ramifies. Thus
$$
                    d_\xi d_{\xi\psi}\ll J^2/d_\psi .
$$
In particular $a\le1$ and $b\le2-a$. If $a<1$ and $b<2$ choose $\max(a/2,b/4)<t<1/2$. At most $B^{t-1/4+o(1)}+B^{o(1)}$ primes in the dyadic interval are poles, since the selected product is at least $W\ge B^{1/4-o(1)}$ and divides $q^2-1$ at poles. Here if that product exceeds $4X^2$ there are no poles, and otherwise the number of root classes is $B^{o(1)}$. Removing also the primes of $6B$, the remaining class supplies a prime with $W\le2\sqrt q$ by the two-determinant argument, impossible. Therefore $a=1$ or $b=2$. The latter requires $a=0$ and two conductors $B^{1-o(1)}$ in a pair. The former requires $J\ge d_\psi=B^{1-o(1)}$, as asserted.

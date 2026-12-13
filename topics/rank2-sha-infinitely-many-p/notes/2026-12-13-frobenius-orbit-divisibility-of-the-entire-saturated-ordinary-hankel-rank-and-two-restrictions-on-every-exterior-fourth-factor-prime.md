# Frobenius orbit divisibility of the entire saturated ordinary Hankel rank and two restrictions on every exterior fourth-factor prime

Fix a positive multiple $N$ of six. Form four rows from the actual rational derivatives $J_{N(s+i+j)}$ of the original source, $0\le i<4$, $j\ge0$, where $s$ is a fixed positive integer chosen sufficiently large for the [strict shifted minors](2026-12-13-uniform-exponential-comparison-of-every-sparse-gram-matrix-of-the-original-derivatives-with-its-factorial-matrix-and-strict-positivity-of-all-shifted-minors.md). Clear the fixed old denominators exponentially, for example by replacing $J_n$ by $B^{n+1}J_n$ for one fixed integer $B$, and divide by the content of this infinite integer array. Such a $B$ exists by using the rational invariant derivation in an algebraic parameter over a fixed localized integer ring: Cauchy's estimate at the remaining finitely many nonarchimedean places costs at most a fixed exponential per derivative. The row and column powers of $B$ are units at the ordinary primes considered below. Let $D_4(N)$ be the positive gcd of all $4$-rowed minors of the resulting array. This is a nonzero integer since a fixed initial minor is nonzero. Both integer gcds stabilize on finite sets of columns.

Let $\ell$ be any sufficiently large ordinary prime, regardless of divisibility of $\ell-1$ into $N$. Write $a_\ell$ for the ordinary Frobenius trace and put
$$
      g=\gcd(N,\ell-1),\qquad k=(\ell-1)/g,\qquad
      o_\ell=\operatorname{ord}_{\mathbf F_\ell^\times}(a_\ell^N).
$$
The entire translation rank $r_\ell$ of the primitive residual moment sequence is a positive multiple of $o_\ell$. The four-row residual rank is $\min(4,r_\ell)$. In particular
$$
 \ell\mid D_4(N)\quad\Longrightarrow\quad
     o_\ell\in\{1,2,3\},\qquad
     \ell\mid a_\ell^{6N}-1,\qquad
     \ell\mid\operatorname{num} \det[J_{g(s+i+j)}]_{0\le i,j<4}.      \tag{1}
$$
Consequently $\log\ell\ll g\log(2g)$; this height bound has no dependence on $N/g$. In $[X,2X]$ there are at most $O(N\sqrt X)$ possible ordinary primes from the trace condition alone. The Frobenius restriction retains its force when the entire first angular table vanishes before removing the common content.

When $\ell-1\mid N$ and one samples all the residues, the [native Smith criterion](2026-12-13-ordinary-finiteness-primes-as-actual-divisors-of-a-primitive-positive-hankel-matrix-and-the-exact-first-smith-index-of-every-inner-disk.md) gives the stronger interpretation of a fourth-factor prime as a place of finite whole usual primary group. Formula (1) concerns the potentially extraneous primes.

## A nonzero periodic sequence after primitive normalization

Work at the ordinary marking and use the integral unit-restricted measure $\nu_\ell$ with unit $u_\ell$ in the invariant differential. For $t\ge s$ let
$$
      I_t=\int_{\mathbf Z_\ell^\times}x^{Nt}\,d\nu_\ell(x)
                   =e_{Nt}u_\ell^{-Nt}J_{Nt},
      \qquad e_{Nt}=1-\pi^{Nt+1}/\ell\equiv1\bmod\ell .
$$
All $J_{Nt}$ are nonzero. Put $b_* =v_\ell(J_{Ns})$, $T=k\ell^{b_*}$. The sequence $I_t\bmod\ell^{b_*+1}$ is periodic with period $T$, since $(\ell-1)\mid NT$ and $v_\ell(x^{NT}-1)\ge b_*+1$ on the units. Therefore
$$
          b=\min_{t\ge s}v_\ell(J_{Nt})
              =\min_{s\le t<s+T}v_\ell(I_t)
$$
and $v_t=\overline{\ell^{-b}I_t}$ is a nonzero sequence of period $T$ on $\mathbf Z/T$. The Euler factor multiplying a value of valuation at least $b$ is a unit congruent to one, so reduction **after** dividing by $\ell^b$ gives
$$
                          v_t=\bar u_\ell^{-Nt}
                                           \overline{\ell^{-b}J_{Nt}}. \tag{2}
$$
Its Hankel rows differ from the primitive rational rows by separable units. In particular $T$ consecutive columns suffice to see their stabilized residual rank at this prime.

The marked ordinary differential unit has $\bar u_\ell^{\ell-1}=a_\ell\bmod\ell$. Indeed the invariant derivation is $u_\ell$ times the formal multiplicative logarithmic derivation. The latter satisfies $D^\ell=D$ in characteristic $\ell$, so the $\ell$th power of the invariant derivation is $\bar u_\ell^{\ell-1}$ times itself. Its scalar is the ordinary Hasse invariant, equal to the trace of Frobenius modulo $\ell$ for the Néron differential of the rational curve. Inverting the convention for the marking exchanges the multiplier with its inverse and gives the same orbit lengths. Taking residue Frobenius in (2) now gives
$$
                             v_t^\ell=a_\ell^{-Nt} v_t .               \tag{3}
$$

Let $\tau$ denote cyclic shift of sequences of period $T$. Define $r_\ell$ to be the dimension of the cyclic span of $v$ under $\tau$ in the algebraic closure of the residue field. Its only possible eigenvalues are in $\mu_k\subset\mathbf F_\ell^\times$, since $\tau^{k\ell^{b_*}}=1$. In the cyclic span each generalized eigenspace is one Jordan block. Coefficientwise Frobenius on the left of (3) fixes its eigenvalues and preserves every block length. Multiplication of the $t$th entry by $a_\ell^{-Nt}$ on the right rotates the eigenvalues by $a_\ell^{-N}$, also preserving block lengths. The nonempty support is therefore partitioned into cycles of common size $o_\ell$, with the same block length around each cycle. This proves $o_\ell\mid r_\ell$. The first four shifts have rank $\min(4,r_\ell)$ because a dependence before the cyclic span is exhausted would yield a recurrence of smaller degree. The first two consequences in (1) follow.

## Reduction to a bounded-index genuine minor

In the raw reduction before removing the common content, put
$$
 c_x=\overline{\nu_\ell(x+\ell\mathbf Z_\ell)}\quad (x\in\mathbf F_\ell^\times),
 \qquad
 H_y=\sum_{x^g=y}c_x\quad (y\in\mu_k).
$$
Up to separable marking powers, the positive $N$-step moments reduce to $\sum_y H_y(y^{N/g})^t$. Raising to $N/g$ permutes $\mu_k$. If $\ell\mid D_4(N)$, the **raw** four-row rank is at most three: it is either the primitive rank or zero when $b>0$. The distinct-frequency Vandermonde over a complete period gives $\#\{y:H_y\ne0\}\le3$. The $g$-step raw matrix uses the same $H_y$ and the frequencies $y$ themselves, and therefore also has rank at most three. This proves divisibility of the fixed nonzero rational minor in (1), which is integral at the specified prime. Its nonvanishing follows from strict shifted positivity at the step $g$ since $6\mid g$. The fixed lattice Euler product gives $\log^+|J_n|=O(n\log(2n))$, and the fixed old denominator can be cleared exponentially. The numerator of this minor has logarithm $O_s(g\log(2g))$, as claimed.

Finally $|a_\ell|\le2\sqrt{2X}$ on the interval. For any integer $t$ in that range with $|t|>1$, there are $O(N)$ primes of size at least $X$ dividing $t^{6N}-1$. There are $O(\sqrt X)$ possible $t$. Trace zero does not occur at these ordinary primes. The traces $\pm1$ contribute $O(\sqrt X)$ because $4\ell=1+3v^2$ for an integer $v$, by the CM norm. This gives the asserted count without any conjecture on orders of a fixed base. These restrictions allow exterior factors in strong congruence classes; they do not prove that an unbounded set of fourth-factor primes lies on the native progression.

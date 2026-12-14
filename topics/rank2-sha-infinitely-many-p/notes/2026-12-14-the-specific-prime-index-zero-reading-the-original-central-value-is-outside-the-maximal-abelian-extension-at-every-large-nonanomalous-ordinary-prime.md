# The specific prime-index zero reading the original central value is outside the maximal abelian extension at every large nonanomalous ordinary prime

Let $s_p$ be the [unique Weber zero on the original residue disk](2026-12-14-the-unique-weber-zero-of-the-genuine-critical-derivative-and-one-connected-norm-whose-first-unit-digit-recovers-the-original-central-test.md) of $\Theta_p=\partial^{p-1}G/(p-1)!$ for the fixed $E:y^2=x^3+225$. Put $K=\mathbf Q(\sqrt{-3})$, $M_p=K(s_p)$, $m_p=[M_p:K]$, $d_p=\operatorname{ord}_{\mathbf F_p^\times}(a_p)$ for the ordinary trace $a_p$, and $g_0=\deg(G:\mathbf P^1_u\to\mathbf P^1)$ in the coordinate $u=x^{-3}$. For every sufficiently large nonanomalous ordinary $p$, in either marking,
$$
                    M_p/K\ \text{is not normal},\qquad
                    s_p\notin K^{\mathrm{ab}},\qquad m_p\ge1+d_p.
 \tag{1}
$$
There is a place above the marked prime of local degree one. At the other extreme, at least $m_p-g_0$ conjugates, counted over the local algebraic closure, belong to places having residue degree divisible by $d_p$. In particular
$$
                    m_p\equiv k_p\bmod d_p,\qquad 1\le k_p\le g_0 .
 \tag{2}
$$
On a relative density-one set of split primes, $m_p\gg p^{1/4}/\log p$. These statements single out the particular algebraic input whose one connected division norm reads the critical digit. They apply even though its marked value itself belongs to $\mathbf Q_p$.

## The residual target and the marked place

At all sufficiently large good split primes the entire rational function in the Weber coordinate satisfies
$$
                         \Theta_p\bmod\pi=G^p-a_pG
$$
by [the original Cartier identity](2026-12-14-the-original-moving-critical-derivative-generates-every-connected-weber-ray-layer-integrally-and-its-ratio-with-the-original-source-generates-the-pure-wild-layer.md). The poles in characteristic zero have order $p$ over each simple old pole. They retain that order after reduction, since the pole coefficient of $G^p$ is nonzero. The old support is away from the branch locus of the fixed six-unit quotient and is étale in sufficiently large characteristic. Thus the specialized zero divisor on the Weber line is exactly the zero divisor of the displayed reduced function. This includes the point at infinity in the Weber coordinate.

In the fibers of $G=0$ the full zero multiplicity of $G^p-a_pG$ is precisely $g_0$, since $a_p$ is a unit. At any other residue zero, $v=G(\bar u)\ne0$ satisfies $v^p=a_pv$. Its residue degree over $\mathbf F_p$ is exactly $d_p$ because its $k$th Frobenius iterate is $a_p^k v$. Hence the residue degree of $\bar u$, and of any place of $M_p$ producing it, is a multiple of $d_p$. Each local place contributes its local degree to the number of conjugates. These facts give (2) and its count, since the distinguished zero $s_p$ reduces to zero with $G(0)=0$. The corresponding marked embedding into $K_\pi$ has local degree one.

The [individual degree lower bound](2026-12-14-the-geometric-weber-zero-curve-of-the-original-mellin-function-is-transcendental-and-its-actual-algebraic-samples-have-unbounded-degree.md) gives $m_p\to\infty$. For $m_p>g_0$ there must be at least one of the places of residue degree divisible by $d_p$, besides the marked degree-one place. If $p$ is nonanomalous, $d_p>1$. A normal extension has the same local degree at every place above a fixed prime, so $M_p/K$ is not normal. Every subfield of the abelian closure is normal over $K$. This proves (1).

For completeness the density estimate only uses Hasse's bound. In $X<p\le2X$, the traces $t=a_p$ are integers with $|t|\ll\sqrt X$. The exceptions $t=\pm1$ give $O(\sqrt X)$ split CM primes, since $4p=t^2+3v^2$ for an integer $v$. For the remaining traces, any $p$ with $d_p\le R$ divides one of the nonzero integers $t^j-1$, $1\le j\le R$. At most $O(j)$ primes in the dyadic interval divide each such integer, by its archimedean size. The number of exceptions is $O(\sqrt X R^2+\sqrt X)$. Taking $R=X^{1/4}/\log X$ proves the density-one assertion by the prime number theorem for split primes.

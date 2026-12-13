# The original derivative sums cannot absorb the external denominators of the actual Euler correction through a fixed power of the study prime

Let $0<\delta<1/5$ be fixed. In the [actual marked correction](2026-12-13-a-finite-euler-deletion-preserves-the-exact-native-denominator-and-makes-the-archimedean-height-of-the-primitive-reading-tend-to-zero.md), replace $p/16$ throughout the two Euler products by $Z=p^\delta$. Thus
$$
 B_Z=C^{-6}\left(A(\theta)
     \frac{\prod_{N\mathfrak l<Z}(1-\alpha_h(b)\theta(b)/b^2)}
          {\prod_{N\mathfrak l<Z}(1-\alpha_G(b)\theta(b)/b^2)}\right)^6 ,
                    \qquad \mathfrak l=(b).
$$
In each row omit the prime ideals in that row's old conductor. Put $s=\operatorname{ord}(\alpha_h/\alpha_G)$ on ideals away from both old conductors. Their quotient is trivial on the six units and so defines a finite ray character. Its order is greater than one since the two old characters have different primitive conductors. Write $c=1-1/s$.

At every sufficiently large ordinary $p$ the original valuation is preserved exactly:
$$
 v_{\rm marked}B_Z=-6m .
$$
At the complex embeddings of the actual primitive coefficient field $F=K(\mu_{p-1})$ the root mean square of $\log|B_Z|$ is
$$
 \ll \left(\frac{p/Z+(\log\log p)^2}{\varphi(p-1)}\right)^{1/2}=o(1).   \tag{1}
$$
For a set of relative density one among split study primes, each of the absolute normalized log numerator and log denominator masses of this same $B_Z$ **away from $p$** is
$$
                              (6c+o(1))p^\delta .                         \tag{2}
$$
These masses are sums of the positive or negative parts of the finite valuations, weighted by $\log N\mathfrak P/[F:\mathbf Q]$. For any choice of
$$
                     \max(2\delta,1/3)<\kappa<(1-\delta)/2,               \tag{3}
$$
the density-one assertion (2) still holds when restricted to external places over prime ideals of $K$ of norm at least $p^\kappa$. In particular the original, unmodified derivative sums in $A(\theta)$ cannot cancel the leading external mass of this partial Euler deletion.

## The unmodified two sums have absolute height at most logarithmic

Both fixed rational elliptic functions $\partial h,\partial G_0$ have all poles at a fixed finite set of old torsion points of nontrivial order. There is a fixed integer $D$ for which $D\partial H([a]S)$ is integral at every finite place, uniformly in large $p$, $a\ne0$ and either row. Here $S$ generates the marked line $E[\rho]$. At the finitely many old places work over a fixed local extension giving good reduction, which exists because $j=0$ is integral; also split all old poles there. In a good proper model the divisor of the fixed function has only fixed vertical denominators, cleared by a fixed integer, and its horizontal poles are the closures of the indicated torsion points. Away from finitely many places the original model already has good reduction and no vertical denominator. At residue characteristic different from $p$, $[a]S$ reduces to a point of exact order $p$ and cannot meet an old pole. At residue characteristic $p$, each old pole specializes to the same nontrivial order while $[a]S$ specializes to order dividing $p$. This proves the uniform assertion. Since $\theta(a)$ is integral, the same $D$ clears every finite denominator of each actual sum. In all complex embeddings the two sums have absolute values $O(p\log p)$ by the original unfolded estimate. Thus $h(A(\theta))\le 2\log p+O(\log\log p)$ for the absolute logarithmic Weil height. Multiplying by this number changes either normalized finite mass on any subset of places by $O(\log p)$.

## The estimates for a growing set of Euler factors

Take all the old-unramified prime ideals $(b)$ of norm $<Z$ where $\alpha_h(b)\ne\alpha_G(b)$. The omitted old primes contribute only $O(1)$ height. At primes where the two character values agree the entire relative factor is one. Distinct prime ideals give multiplicatively independent generators, including the inert primes. By the prime ideal theorem in the fixed ray classes,
$$
               \sum_b\log N(b)=(c+o(1))Z .
$$
For the prime ideals of $K$ of norm $<Z$ the number of generators chosen in this sum is $O(Z)$. The proof of the [pairwise common-height estimate](2026-12-13-distinct-fixed-euler-factors-of-the-native-primitive-reading-have-vanishing-common-height-and-all-but-four-keep-their-denominators-at-external-primes.md) is uniform on these generators as follows.

On a density-one set of split primes all these $b$ have order $d_b>p^\kappa$ modulo $\rho$, at both orientations. For $X\le p\le2X$, sum the log norms of $b^n-1$ over $N(b)<(2X)^\delta$ and $n\le(2X)^\kappa$, and divide by $\log X$. This excludes $O(X^{\delta+2\kappa})=o(X/\log X)$ study primes. At such a good study prime the short-relation bound for each distinct pair of factors, away from rational primes dividing their orders, is $O(p^{-\kappa/2+o(1)})$: the two generator log norms are $O(\log p)$, the joint order modulo six units is $\gg p^\kappa$, and $(p-1)/\varphi(p-1)\ll\log\log p$. The exceptional cyclotomic mass at primes dividing $d_b$ is $O(p^{-\kappa+o(1)})$ per factor. In the local proof for $x=b^2/\alpha$, primes $\ell\ge5$ cost at most their first power in $\Phi_{d_b}(x)$ when $\ell\mid d_b$. At $2,3$ the residue order of $x$ is bounded by the fixed residue-field size, so the exceptional first binomial steps cost $O(\log(2N(b)))=O(\log p)$. These estimates are divided by an orbit size at least $\varphi(d_b)/2$. They also handle the intersection of the two different rows at the same $b$, since the difference of the two roots of unity is supported above $2,3$ and the order exceeds both fixed residue group sizes.

Summing over $O(Z^2)$ pairs shows that the entire common numerator and denominator mass is
$$
             O(p^{2\delta-\kappa/2+o(1)})=o(Z).                         \tag{4}
$$
For each integral factor $b^2-\alpha\theta(b)$, its full normalized norm is $\log N(b)+O(1/N(b))$ directly at every complex embedding. These errors sum to $O(\log(2Z))$. The quotient of the two growing products therefore has numerator and denominator masses $(c+o(1))Z$ before restricting places.

At either study place $\mathfrak p$, set $w_b=v_{\mathfrak p}(b^{p-1}-1)$. For any three distinct primes the relation with three exponents $O(p^{1/3})$ gives $\min_{\text{three}} w_b\ll p^{1/3}$, uniformly because $\log N(b)\le\delta\log p$. Choose $1/3<\tau<\kappa$. All but at most two primes at this place have $w_b\le p^\tau$. For them the local mass per factor is $O(w_b\log p/\varphi(d_b))=O(p^{\tau-\kappa+o(1)})$. The exceptional two have total global mass $O(\log p)$. For both study places the entire cost is therefore $o(Z)$. Further, away from the residue characteristics dividing $d_b$, a positive valuation forces a primitive $d_b$-th root to equal $b^2/\alpha$ in the residue field of the underlying prime of $K$. Its norm is consequently $1\bmod d_b$ and exceeds $p^\kappa$. The total complementary cyclotomic mass is $O(Zp^{-\kappa+o(1)})$. Removing the common mass (4), adjoining the actual original quotient of height $O(\log p)$, and normalizing by the fixed sixth power proves (2) also with the extra lower norm restriction.

## The primitive archimedean bound at a shorter deletion

For every unit-matched character the two incomplete Hecke rows now omit primes of norm $<Z$. Use the smoothed logarithmic Euler expansion and the shifted-disc sieve of the marked correction. For each Fourier label modulo the six units, the portion from prime powers of norm $\ge p/16$ contributes $O(\log\log p)$ to the unnormalized coefficient, uniformly. Below $p/16$ there is at most one surviving prime-power ideal per label: after multiplying one generator by a six-unit the two generators would differ by a multiple of $\rho$ of absolute value $<\sqrt p$, so they must coincide. That prime power has norm at least $Z$. Its contribution is $O(N/N\mathfrak a)$ with $N=(p-1)/6$. Different labels here give different ideals. Parseval therefore bounds the sum of squared logarithms on all $N$ labels for either row by
$$
             O\left(N\sum_{N\mathfrak a\ge Z}(N\mathfrak a)^{-2}
                           +(\log\log p)^2\right)
                   =O\big(N/Z+(\log\log p)^2\big).
$$
Restricting to the $\varphi(p-1)/2$ primitive embeddings fixing $K$, and including their complex conjugates, proves (1). The local proof that each deleted Euler factor is a unit at the tautological place uses only $Z<p/16$, giving the stated marked equality.

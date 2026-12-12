# The integral index and the forced ternary row

**Theorem (proved).** With the notation of [the adelic index theorem](R2119-the-exact-adelic-index-up-to-a-finite-list-of-small-factors.md), assume $J=j(E)$ is integral. For a sufficiently large nonsurjective prime there is an absolute bound
$$
       [\mathrm{GL}_2(\widehat{\mathbf Z}):G]= cP\varphi(P),
          \qquad 2\le c\le84.
$$
If $J$ is a cube then $c\in\{12,36,48\}$. In particular the latter holds whenever any nonsurjective prime $s>37$ is $1\bmod3$. No assertion of existence in the retained rows is made.

## Proof

Apply Siegel's theorem to the fixed modular curves in §3 of the adelic index theorem, with the function $j$. Each cusp is a pole and there are no other poles. On a curve of positive genus or with at least three geometric cusps the set of rational points with integral $j$ is finite. Indeed remove the cusps and use finiteness of the map to the affine $j$-line. After inverting finitely many primes, affine generators satisfy monic equations over the base, so the indicated points are integral outside that fixed set. For the finite set of resulting non-CM invariants, Serre's open image theorem bounds the nonsurjective primes uniformly for all quadratic twists, as in the fixed-level argument of [the small residual theorem](R2119-simultaneous-separation-of-the-complete-dyadic-tower-and-every-odd-residual-level.md). There are only finitely many embeddings of these fixed-level groups.

Thus both 11 rows and both three-cusp rows at nine disappear. Among pairs the index table gives genus one in each retained case except $N(4),N(3)$, where the genus is zero. Explicitly, for the other six pairs in their displayed order the triples $(\mu,e_2,c_{\rm cusp})$ are
$$
 (48,12,2),\quad(36,10,1),\quad(20,2,1),\quad
 (15,3,1),\quad(30,6,2),\quad(63,15,3).
$$
The third has $e_3=2$ and all the others have $e_3=0$. The only possible pair therefore gives factor $8\cdot6=48$. The largest remaining single contribution including baseline factors is $2\cdot42=84$.

If $J$ is a cube, the projective residual three-image is in a nonsplit normalizer by [R1320, §1](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md). Equivalently the three-line partition quotient of $S_4$ fixes a partition over $\mathbf Q$, by the cubic resolvent. Transitivity makes the linear normalizer full. Thus the ordinary $N(3)$ case has factor $2\cdot6=12$ in isolation and 48 with $N(4)$. The anti-Cartan plane at 9 permits no further factor and gives $2\cdot18=36$. These exhaust the possibilities. Finally [R15 (1.2)](R15-ramification-splitting-and-cube-numerator.md) makes the integral invariant a cube when $s\equiv1\bmod3$.

The same conclusion holds if arbitrary denominators are allowed on a fixed finite prime set and the threshold is allowed to depend on the set. Indeed the original Tate bound $q\ge2p-1$ at each pole forces integrality in this range.

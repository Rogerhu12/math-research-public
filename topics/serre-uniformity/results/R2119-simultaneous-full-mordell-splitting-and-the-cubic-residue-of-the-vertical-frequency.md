# Simultaneous local splitting and a cubic residue test on the vertical angles

Use the unmodified rational thirds $Q_{0,r}$ on $B_r:y^2=x^3-1728\Delta_r$ of [the companion theorem](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md), the common classes of [the rank theorem](R2119-mordell-rank-over-the-actual-cubic-radicals-and-a-twist-sensitive-residual-bound.md), and the weights of [the pole concentration theorem](R2119-an-eisenstein-norm-condition-on-almost-all-pole-mass-from-small-mordell-rank.md). Thus $d=-v_q(j(E))/p$ at true poles. Restrict to $\mu=1$ in [the odd gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md). There are still $M=p^{1/2+o(1)}$ profiles. Indeed take $2m\equiv-1\bmod f$ in §1 there. The primitive count on this progression is the principal count divided by $\varphi(f)$ up to a power-saving error by the character argument of [the six-mark construction, §1](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md), valid also for prime $f$. This residue has the required quadratic sign. Drop the bounded archimedean exceptions as in the pole concentration theorem.

**Theorem (proved).** Suppose the rank of these points modulo $p$ in the direct sum of the rational Mordell groups is at most $p^{1/2-\epsilon}$ for fixed $\epsilon>0$. There are a set of $M-o(M)$ profiles and a set of true poles of total weight $1-o(1)$ such that **for every pair** of retained profile and pole,
$$
  6\mid d,\qquad B_r\text{ has good reduction at }q,\qquad
                          B_r[p]\subset B_r(\mathbf Q_q).
$$
Here good reduction allows a local change of Weierstrass model. The primes satisfy $q\equiv1\bmod 3p$ and the Eisenstein norm condition of the pole concentration theorem.

At each retained pole take the common Tate basis of [the anharmonic test](R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md), with the rotation of profile $r$ having lower left entry $\gamma_r$. In $\mathbf F_q$ put
$$
         Z_r=\zeta_p^{1/(2f\gamma_r)},\qquad D_j(Z)=Z^j-Z^{-j}.
$$
Then all
$$
                       \frac{D_{f-2}(Z_r)}{D_2(Z_r)}                 \tag{1}
$$
have the **same** class in $\mathbf F_q^\times/\mathbf F_q^{\times3}$ as $r$ runs through the retained set. The squares of the exponents of $Z_r$ modulo $p$ are a common nonzero multiple of $r$, so the angles are distinct. The choice between the two signs at each $r$ is immaterial in (1).

## 1. A single divided point in each retained class

By the rank theorem the pole concentration theorem applies. Retain its poles with $q\equiv1\bmod3p$ and the norm condition, carrying weight $1-o(1)$. Since $g_r=1$ for the selected profiles, these already have $6\mid d$. The formula $v_q(\Delta_r)=(6b_r+1)d$ shows that every $B_r$ then has good reduction. At such a prime either the rational local $p$-torsion is zero or the whole $p$-torsion is rational: Frobenius lies in the Eisenstein order and is diagonalizable modulo $p$ over the algebraic closure, with determinant one. The prime-to-$q$ torsion is unramified. This proves the dichotomy.

In each class $\xi$ let $R_\xi,d_\xi$ denote the ranks from the rank theorem for this restricted list. Remove classes with $d_\xi>R_\xi/\sqrt{\log p}$. Since each class contains at most $C(\log p)^2 R_\xi$ profiles, we have removed at most $O((\log p)^{5/2}p^{1/2-\epsilon})=o(M)$. Fix one remaining class. Select $R=R_\xi$ rationally independent members of canonical height $O(H)$ and make integer combinations with coefficients in $[-B,B]$ for $B=\lceil p^{2/\sqrt{\log p}}\rceil$. At least half the combinations have height $O(R B^2 H)$ by averaging the quadratic form. For large $p$ their number exceeds $p^{d_\xi}$ even for $R=1$. Thus there is a nonzero difference equal to $[p]P$ in the representative's rational group with
$$
                  0<\widehat h(P)\ll R p^{-2+o(1)} H .
$$
The positivity follows by the independence modulo torsion.

Whenever local $p$-torsion is zero, $P$ is in the formal group since its multiple reduces to zero. The original points all have formal depth $\gg\sqrt p\,d$ on their good models by the companion theorem. Isomorphisms between good models preserve this depth, as do multiplication by $p$ here and the change to the fixed curve $y^2=x^3-1728$ over an extension. Hence $P$ has at least this depth there, at every place over the prime. Its scaled $x$-height is $O(\widehat h(P))$ since it is nontorsion of degree at most six on the fixed curve, by the minimum used in the rank theorem. Summing over the offending primes, their weight is at most
$$
                             O(R p^{-3/2+o(1)}).
$$
Summing this estimate over the retained classes costs only $O(p^{-1+o(1)})$ since $\sum R_\xi\le M$. Removing the entire union gives simultaneous full local torsion as claimed.

## 2. The sixth-power comparison

For two retained curves the ratio of their discriminant parameters at such a prime is a sixth power locally. Indeed after scaling by powers of $q$ to good unit coefficients, a sixth root of the ratio identifies the two curves over an unramified extension. Frobenius changes the identifying isomorphism by a sixth-root automorphism. Full rationality on both $p$-torsion spaces implies this automorphism acts trivially there, so it is the identity since $p>3$. Thus the sixth root is rational over $\mathbf Q_q$.

The leading terms of the companion theorem and of the anharmonic test give
$$
 \Delta_r\ \sim\ 16\cdot3^6 C_{o,r}^{\,2} C_{3,r}^{\,4} T^{6b_r+1},
 \quad C_{o,r}=64\zeta_p^{\alpha_r(b_r+1/2)/\gamma_r}D_{-2}(Z_r),
 \quad C_{3,r}=16\zeta_p^{\alpha_r b_r/\gamma_r}D_{f-2}(Z_r),
$$
where $\sim$ means the quotient reduces to one. The same $T=Q^{1/p}$ works throughout. This root is in $\mathbf Q_q$: the projective action on the Tate curve for $q\equiv1\bmod p$ would otherwise have a nontrivial unipotent, impossible in the normalizer. The possible quadratic twist has no effect on this projective action. All $p$-th roots of unity are sixth powers since $p>3$. On taking the ratio of two leading expressions the common constants cancel, and the powers of $T$ differ by a multiple of six. Thus the ratio of $D_2(Z_r)^2 D_{f-2}(Z_r)^4$ at the two angles is a sixth power in $\mathbf F_q^\times$. Reducing exponents modulo three gives (1). Both differences are nonzero, and the exponent assertion follows from the common trace-zero line and $u_r^2=r^{-1}$ modulo $p$.

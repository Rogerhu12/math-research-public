# R3073 — An exact joint density for two whole nonreturn sums separates the first and seventh moments without choosing a Kummer witness

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-exact-joint-density-for-two-whole-nonreturn-sums-separates-the-first-and-seventh-moments-without-choosing-a-kummer-witness.md)。以下保留全部证明正文。

# An exact joint density for two whole nonreturn sums separates the first and seventh moments without choosing a Kummer witness

Fix the original $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large strong split study prime $p=\pi\bar\pi$. Keep
$$
              k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty],
$$
allowing infinity. For each $s\ge1$ use depth $b=12s$ and the *two* markings $B_i=i M p^s$ for $i=1,2$ at the same supersingular CM source, where $M$ is the fixed fine old level of the [six-return calculation](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md). Use the corresponding cyclic degrees
$$
                 m_i=1+10 B_i^2 q .
$$
Use a simultaneous six-return sieve as specified below and $q\equiv-1\bmod M'p^b$ with fixed old divisibility $M'$. At degree $m_i$ let $V_i$ be the complete sum of **all nonreturning** arrows on the original elliptic points with the original inverse input weight, as in the [actual elliptic correspondence](../notes/2026-12-13-the-six-supersingular-returns-and-their-entire-complement-have-maximal-opposite-orders-on-the-actual-elliptic-points.md). Return is to the center with marking $B_i$, and the map to $A$ always forgets back to the original fixed level. Take connected projections of the two sums in $A(\mathbf F_{q^2})/\pi^b$.

For every $0\le n\le b$, the relative natural density in this progression of simultaneous vanishing of $V_1,V_2$ modulo $\pi^n$ is
$$
                  p^{-(n-k_p)_+-(n-6s)_+}.                             \tag{1}
$$
There is no selection of auxiliary primes by a nonzero reduction of a global point. In particular for the simultaneous-zero density $d_s$ at full depth,
$$
 d_s=
 \begin{cases}
   p^{-6s} & k_p=\infty,\\
   p^{k_p-18s} & k_p<\infty,\quad 12s\ge k_p .
 \end{cases}                                                           \tag{2}
$$
The original primary is finite exactly when $p^{6s}d_s<1$ for some $s$. In that case $p^{18s}d_s$ is eventually constant and gives the exact localization-corrected order square root. The two large partial correspondences probe a different statistic from the [one-vertex split density](../notes/2026-12-13-the-density-of-zero-reductions-of-the-original-graph-vertices-detects-the-entire-usual-primary-and-the-exact-central-multiplicity.md); here every complete Hecke correspondence in the test acts by zero on $A$.

## Simultaneous degrees and the zero full operators

For each $i$ and each integer $0\le l<3B_i^2$, impose the sieve at a different inert prime away from $30B_1B_2 M'$, coprime to $3B_i^2-l$, making
$$
                         3+10q(3B_i^2-l)
$$
divisible by that inert prime exactly once. This is one reduced congruence modulo its square. The finite set of choices can depend on $s,p$, and the extra congruence $q\equiv-1\bmod M'p^b$ is independent. The identical norm calculation proves there are exactly six returns preserving the $B_i$ marking, namely $1+B_i\zeta j$, $\zeta\in\mu_6$, with the same $j$ at the source. Although these finer markings involve $p$, each $m_i$ is prime to $p$ and congruent to one modulo $B_i$. The marking at $p^s$ simply requires the source arrow to be the identity modulo $p^s$ before transporting the deeper flags. Both operators on flags and the maps to the fixed quotient are thus defined as before.

The sieve at $l=0$ makes an inert prime divide $m_i$ exactly once. The cyclic Hecke operator at that prime has eigenvalue zero on the CM curve, and the remaining coprime cyclic correspondence commutes with it. Thus the whole cyclic operator at $m_i$ kills the elliptic quotient. Constant terms vanish by the zero total input weight modulo $p^b$. It follows that $V_i=-U_i$ for the six-return sum $U_i$, with no restriction on first-moment reductions. As in the actual elliptic correspondence, the old marking corrections commute with the six-element table as a whole.

## An integral two-variable separation

Use the common original split basis for the flags and let $\kappa$ be the upper-right entry of $j$. Write $d_i=10B_i^2$, $u=\kappa B_i\zeta$ and $w=10 B_i\zeta^{-1}/\kappa$ in the residue ring modulo $p^b$. Since $q\equiv-1\bmod p^b$ the transformation is $x=(t+u)/(1+w t)$, $uw=d_i$. This time $u,w$ both vanish modulo $p$, so the unit chart is preserved exactly. In that chart the weight at the output $x$ is
$$
                \frac{1-wx}{x-u}.
$$
Summing the six geometric expansions gives
$$
            \sum_{\zeta\in\mu_6}\frac{1-wx}{x-u}
                   =6(1-d_i)\sum_{l\ge0}(\kappa B_i)^{6l} x^{-1-6l}.
$$
The series is finite modulo $p^b$. Here the same $\kappa$ works at both markings by starting with a common finer frame and with the fixed generator of the anti-linear lattice. Changing that generator by a sixth root does not affect the formula.

Let $Y_r=\sum_{t\in(\mathbf Z/p^b)^\times}[t^{-r}]X_{b,t}$ modulo $p^b$ for $r=1,7$. These are the ordinary global first and seventh numerators; we also write them for their reductions. Since $b=12s$, all terms with $l\ge2$ disappear. Therefore
$$
   \frac{-V_i}{6(1-d_i)}
              =Y_1+i^6(\kappa M)^6p^{6s}Y_7\pmod{p^b}.                 \tag{3}
$$
This is the actual return calculation for both degrees; compare the [single near-frame translation](../notes/2026-12-13-a-saturated-lattice-of-all-full-level-isogeny-maps-and-detection-of-every-affine-weight-on-the-actual-cm-frames.md). The determinant after putting $p^{6s}$ into the second variable is $63(\kappa M)^6$, a unit for all primes under consideration. Hence the two vanishing tests modulo $\pi^n$ are equivalent to
$$
              Y_1=0\bmod\pi^n,\qquad
              Y_7=0\bmod\pi^{(n-6s)_+}.                                \tag{4}
$$
In particular no assertion about the dependence of the frame scale $\kappa$ on $q$ is needed.

## Independence on the inert Frobenius fibers

Over the projective field $L=L_{p^b}$ the connected global point classes of $Y_1,Y_7$ modulo $p^b$ have orders $p^{(b-k_p)_+},p^b$, respectively. These are the connected orders from the [ordinary numerator](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md) and [seventh-moment theorem](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md). In particular the first has the stated order in this coefficient because the opposite slot on its tame summand has rank zero. Write $t=\min(k_p,b)$.

Fix an abelian Frobenius fiber compatible with the rational congruences and take a lift $\sigma$ in the nontrivial coset over $K$. One can do this in the finite normal extension containing the point field, torsion, division of generators and their conjugates, and the prescribed cyclotomic data, fixing the action on its intersection with $K^{\rm ab}$. At an inert prime $\sigma^2$ acts trivially on $L$ and $A[p^b]$: it has the action of the ideal $(q)$, whose old-normalized generator is $-q\equiv1\bmod p^b$. Vary the lift to $g\sigma$ for $g$ in the absolute group $C$ of $K^{\rm ab}$. The two connected evaluations on its square change by the sum of the evaluations on $g$ and on $\sigma g\sigma^{-1}$, since
$$
             (g\sigma)^2=g(\sigma g\sigma^{-1})\sigma^2.
$$

The two direct evaluation maps on $C$ have respective images $p^t\mathbf Z/p^b$ and $\mathbf Z/p^b$ in a torsion basis. This follows from full Kummer image on the connected lattice as proved in the actual elliptic correspondence. They transform under conjugation by a lift of the pair $(\zeta,1)$ on torsion, for primitive $(p-1)$st root $\zeta$, by exponents $1-r$, $r=1,7$, because the input has tame exponent $r$. The evaluations through $\sigma g\sigma^{-1}$ transform by exponents $r$: indeed the input $\sigma^{-1}Y_r$ has exponent $-r$ and the coefficient line before applying $\sigma$ is the opposite one. Thus the four maps carry distinct exponents
$$
                         0,\quad -6,\quad 1,\quad 7 .
$$
Their joint image is stable under these actions, so integral tame idempotents allow changes in the first two maps independently and with the last two fixed. This argument uses only the images of the maps, and does not require independence of the two full CM lattices in Kummer theory.

The first connected evaluation is always in $p^t\mathbf Z/p^b$, by its global divisibility, also for the initial lift. Consequently the two evaluations of the square are uniform on the full product of the two stated ideals. These are exactly the reduction classes at $\mathfrak q=(q)$ by unramified Kummer. The events (4) are independent of the prime over $\mathfrak q$: the label action on each global numerator is by a scalar unit modulo $p^b$. Since $q$ is inert there is only one prime over $q$ in $K$, and the remaining changes of extension prime can be made over $K$, preserving the coefficient projection. Thus these are conjugacy-invariant order tests, and counting lifts by finite Chebotarev gives (1). Formula (2) follows on taking $n=12s$.

This gives an exact finite-field density for the sums over the other centers alone. A strict saving over $p^{-6s}$ at full depth for infinitely many different $p$ is still needed. The two-point separation does not give such a saving by itself.

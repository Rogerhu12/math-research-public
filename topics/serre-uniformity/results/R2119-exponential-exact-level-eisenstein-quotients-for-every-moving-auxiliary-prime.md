# Removing the auxiliary full-image hypothesis at every moving level

Let $E/\mathbf Q$ be non-CM with actual exceptional prime $p$, and take any distinct prime $r>37$. Put
$$
    M=\mathbf Q(\mathbf P(E[r])),\qquad
    G=\operatorname{Gal}(M/\mathbf Q),\qquad e=(p-1)/2.
$$
On $Y_r$ use the points $P_A$ of [the cuspidal norm construction](R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md) with the original $p$-marking. In the $r$-new quotient apply $1-w_r$ to the actual differences
$$
                   P_A-P_B,\qquad B\in G A .
$$
Take their free good-Hecke span over $M$, and restrict the integral good-Hecke action to the characteristic-zero systems of exact level $rp^2$ there, as in [the old-system removal theorem](R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md).

**Theorem (proved).** Fix $0<\delta<1/7$. For every sufficiently large actual $p$, simultaneously for **every** prime
$$
                      (\log p)^\delta\le r\le 2(\log p)^\delta ,
$$
this integral image has a quotient $\mathbf Z/n_r$ with
$$
       T_q\longmapsto q+1\quad(q\nmid rp),\qquad
       n_r\mid(p-1)/2,\qquad \log n_r\gg_\delta r .
$$
In particular the indicated free support is nonzero for each such $r$. No assumption of full auxiliary image or integrality of the original invariant is needed. The implied lower bound on $(\log n_r)/r$ can be made arbitrarily large by choosing a sufficiently small fixed $\delta$.

## 1. The projective group and the torsion loss

Here $G$ is either $\mathrm{PGL}_2(\mathbf F_r)$ or the full projective nonsplit normalizer, by the known large-prime image reduction used in [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) (L. Furio and D. Lombardo, *Serre's uniformity question and proper subgroups of $C_{ns}^+(p)$*, 2023 preprint). In both cases $G$ is transitive on the lines and its abelianization has exponent at most two. Indeed the first group has perfect projective special linear subgroup of index two. In the second the rotations act regularly, their commutator with a reflection gives the squares, and the remaining quotient is elementary abelian of exponent two.

As in [the thirteen-new proof](R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part.md), the local norm map $\Theta_w$ at any $w\mid p$ descends to the image $C$ of $\operatorname{Jac}(Y_r)(M)$ in the quotient by the two $r$-old degeneracies. This step does not use the auxiliary image. It reads $T_q$ as $q+1$ for $q\nmid rp$ and $w_r$ as $-1$. We claim
$$
          24\,\Theta_w((g-1)x)=0
                  \qquad (x\in C_{\rm tors},\ g\in G).                \tag{1}
$$
Indeed let $a\in(\mathbf Z/e)^\times$ be any cyclotomic residue compatible with $g$ on $M\cap\mathbf Q(\mu_e)$. At least one exists. Every $au^2$ with $u\in(\mathbf Z/e)^\times$ is also compatible, by the abelianization assertion.

Use the Chebotarev and good reduction argument of [the torsion removal theorem](R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md) with Frobenius $g$ and successively the two cyclotomic residues. Choose the good primes away from the order of $x$. The two Eichler–Shimura evaluations give
$$
       (1+a)\Theta_w(x)=\Theta_w(gx)+a\Theta_w(g^{-1}x)
$$
and its analogue for $au^2$, since the target exponent divides $e$. Subtraction shows that $(u^2-1)\Theta_w((g^{-1}-1)x)=0$ for every unit $u$. The greatest common divisor of $e$ and all such differences divides $24$. At primes larger than three choose a residue different from $0,\pm1$. At three use $u=2$ locally and at two use $u=3$ locally, combining choices by the Chinese remainder theorem. This proves (1).

Let $I$ be the integral augmentation ideal of $\mathbf Z[G]$ and let $W$ be the image of the integral line differences in $C$. Then $2W\subset IW$. Indeed fixing one line $A$ gives a surjection $I\to W$ by $g-1\mapsto P_{gA}-P_A$ and $I/I^2$ is killed by two since $g\mapsto g-1\bmod I^2$ is an additive homomorphism from $G$. It follows from (1) that
$$
              x\longmapsto(24\,\Theta_w((g-1)x))_{g,w}
$$
descends through the free quotient. Applying it to $(1-w_r)W$ retains an exponent $B$ satisfying
$$
             B_0\mid 96B ,
$$
where $B_0$ denotes the exponent of the original evaluations of all $Z_A=\sum_{A'}(P_A-P_{A'})$ over the projective field. Indeed evaluation on the negative difference doubles the value, and $2W\subset IW$ accounts for the other factor two. We may equivalently take $B$ on the good-Hecke span as the action is by degree.

## 2. The exact-level quotient

Let $N$ be the joint exponent in the special fiber in [the moving orbit-product bound](R2119-effective-orbit-product-bounds-at-moving-auxiliary-primes.md). Then $N\mid24B_0$ by the local degree and norm calculation of §1 of [the old-system removal theorem](R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md), independent of the global projective group. Apply §§2–3 there to the free image just obtained. The level calculation and the prime-level Eisenstein index do not require the characteristic-zero permutation augmentation to be irreducible. Thus for $h_r=\operatorname{num}((r-1)/12)$ and $n_r=B/\gcd(B,h_r)$ we have
$$
           N\mid 2304 h_r n_r,\qquad n_r\mid e .
$$
The indicated exact-level algebra maps onto $\mathbf Z/n_r$ by good Hecke degree. In the prescribed range of $r$, the moving orbit-product bound gives
$$
                  \frac{\log n_r}{r}\ge
                  c(1/\delta-7)-o_\delta(1)
$$
for an absolute $c>0$ because $\log(2304h_r)=O(\log r)$. This proves the theorem. It imposes all these necessary conditions on one and the same actual curve, including when a moving auxiliary prime is itself exceptional.

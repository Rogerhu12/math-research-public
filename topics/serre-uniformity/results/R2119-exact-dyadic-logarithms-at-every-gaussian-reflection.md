# Exact dyadic logarithms at every Gaussian reflection

Assume $p>73$, $p\equiv1\bmod8$. Use the real quadratic field $M=\mathbf Q(\sqrt p)$, its positive norm-one generator $\varepsilon=\eta_p^2$ with $N\eta_p=-1$, and the anti-invariant unit $V=\Psi^{h_0}/\Psi(Z_0)$ of [the exact calibration](R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test.md). Thus $h_0$ is odd, and at every integral rational source
$$
                      V(P)=\sigma_P\varepsilon^{b_P},
                   \qquad \sigma_P\in\{1,-1\},\quad b_P\in\mathbf Z.
$$
Keep the Gaussian fields $H,H'$ and marked points $Q_D$ of [the 1728 theorem](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md). Set $V_D=V(Q_D)$.

Let $t\ge1$, $m=2^t$. Consider primes
$$
       r\nmid6p,\qquad r\equiv3\bmod4,\qquad (r/p)=-1,\qquad
                              r\equiv-1\bmod m .                         \tag{1}
$$
Fix either orientation $D=b_r$ or $D=-b_r$ in the Gaussian convention. For $\sigma\in\{1,-1\}$ define $B_{r,\sigma}\in\mathbf Z/m$ by
$$
                (V_D/\sigma)^{(r+1)/m}
                           =(\varepsilon^{(r+1)/m})^{B_{r,\sigma}}
                         \quad\text{in }\mathbf F_{r^2}^\times.          \tag{2}
$$
Use the same place for the entries of this comparison. The two entries are reductions of norm-one elements and $\varepsilon^{(r+1)/2}=-1$, so the exponent exists uniquely. It is independent of the place with the indicated orientation. In particular the sign $\sigma$ may be omitted when $r\equiv-1\bmod 2m$.

**Theorem (proved).** The residue (2) is exactly uniform modulo $m$, even on prescribing any compatible Frobenius conjugacy class in $H' A$ with $A/\mathbf Q$ finite abelian. More precisely each of the $m$ residues has relative natural density $1/m$ subject to (1) and that prescription. A fixed orientation is used throughout.

The same holds on fixing arbitrary compatible data through depth $d<t$, conditionally on the previously determined residue modulo $2^d$. Here the additional data can be a Frobenius class in any finite Galois extension of $H'A$ abelian of exponent dividing $2^d$ over $H'A$, Galois also over $\mathbf Q$. Include $\mu_{2m}$ in $A$ if desired. In particular on fixing the two earlier quadratic signs, or all the Kummer data of [the quartic ray theorem](R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md), any compatible residue modulo two lifts **uniformly** through every depth. The relative fraction of passing primes for a specified lift is $2^{1-t}$.

At an oriented Gaussian collision with a given source one necessarily has
$$
                              b_P\equiv B_{r,\sigma_P}\pmod m .          \tag{3}
$$
At a collection of such primes the same $b_P$ is required modulo every indicated modulus. If $p\equiv17\bmod24$ and the dyadic projective inertia has order three, then the sign and the entire residue on the left in (3) are determined by the dyadic coordinate and [the interpolation theorem](R2119-dyadic-interpolation-at-all-depths-by-ring-class-units.md) at any depth $j$ with $k+j-v\ge t$. Here $k$ is the coordinate distance valuation and $v=v_2(\varepsilon-1)$. Thus for each prescribed compatible dyadic residue, exactly $1/m$ of the primes in the first assertion can meet this necessary test. This refers to the test alone, with no assertion of existence of an actual source for any such prescription.

## 1. A simultaneous primitive shift

Let $s_0$ be a lift of a reflection fixing a Gaussian mark and let $T$ lift a generating rotation. The element
$$
                         c=s_0^2 T s_0^{-2}T^{-1}
$$
fixes $H'$ and $\mathbf Q^{\rm ab}$, and negates the two neighboring Gaussian quadratic Kummer radicals simultaneously, by the transfer in §2 of the Gaussian collision theorem. Indeed $s_0^2$ acts in one of the two coordinates of the elementary abelian Kummer group over $H'$, and $T$ exchanges the coordinates. We claim that
$$
                 c(\sqrt{V_D})=-\sqrt{V_D}\quad\text{for every }D.      \tag{4}
$$
Indeed the rational function $R=(1+V)^2/V$ has the same squareclass at $Q_D$ as $V_D$ over $H'$. One may use leading coefficients when necessary. The exact calibration identifies $R$ with the rational two-torsion cover times the product cover $\eta_X$ to the stated parity, up to a rational constant and a rational square. At the Gaussian mark the latter product cover is trivial over $H'$ because $E_i$ has full rational two-torsion and projective $p$-torsion trivial there. The stabilizer $i$ acts trivially on the product. Rational constants and the rational reference class in the Kummer evaluation contribute trivially at the commutator $c$. This proves (4).

Consequently the Kummer multiplier of $c$ on any $m$-th root of $V_D$ is primitive of order $m$. Its multiplier on an $m$-th root of $\varepsilon$ has order dividing $m/2$, since $c$ fixes $\eta_p$. It fixes all roots of $\sigma$. Thus the same primitive assertion holds for
$$
                             V_D/(\sigma\varepsilon^b)
$$
for **every** $b\in\mathbf Z$ and either sign $\sigma$.

## 2. The twisted residue symbol

Choose a lift $g$ of the prescribed Frobenius. It inverts the roots of unity of order $m$, the two selected values $V_D$, and $\varepsilon$ in the sense that $g(V_D)=V_D^{-1}$ and $g(\varepsilon)=\varepsilon^{-1}$. This follows since $g$ fixes the indicated Gaussian marks and is nontrivial on $M$. For
$$
                         z=V_D/(\sigma\varepsilon^b),\qquad x^m=z,
$$
define $L_g(z)=g(x)x\in\mu_m$. The definition is independent of the chosen root, since $g$ acts on $\mu_m$ by inversion. At a Frobenius prime it reduces to $z^{(r+1)/m}$. This uses $g$ itself, retaining the top factor two that would be lost by using $g^2$ and the ordinary symbol in the quadratic residue field. As in [the common-exponent theorem](R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts.md), the vertical coefficient away from $6p$ cancels in the normalization of $V$, so evaluation commutes with specialization at the mark. The necessary comparison (3) is precisely $L_g(z)=1$ for $b=b_P$.

For any integer $j$ one has
$$
                 L_{c^j g}(z)=L_g(z)\left(\frac{c(x)}x\right)^{-j}.
$$
By §1 the multiplier has exact order $m$. Each of the $m$ possible values therefore occurs equally often in the prescribed coset. For the refinement with previous data, use $c^{2^d}$ in place of $c$. It fixes the additional extension, and its multiplier has order $2^{t-d}$. This counts all higher lifts uniformly with each fixed lower residue.

All computations may be made in a finite Galois closure adjoining the relevant radicals and roots of unity to the prescribed field. To pass from a chosen representative to prime densities note that conjugation carries the distinguished mark to the distinguished mark at the new place and likewise for the opposite mark. An element acting nontrivially on $M$ inverts both the function values and the unit. The assertion that $L_g(z)=1$ is therefore invariant under conjugation with the mark transported. The same observations prove the place independence in (2). Chebotarev now proves the density assertions. The extension used for the earlier quadratic Gaussian pair is elementary abelian over $H'$, and the ray data factor through it, as proved in the quartic ray theorem.

## 3. A prescribed exponent at split primes

Suppose instead that $r$ splits completely in $H$ and $r\equiv1\bmod m$, and again fix compatible Frobenius data in $H'A$. For a prescribed sign and residue $b\bmod m$, a collision at any of the $e=(p-1)/2$ Gaussian marks requires
$$
                     (V_D/(\sigma\varepsilon^b))^{(r-1)/m}=1
$$
in the residue field at one such mark. The fraction passing this union of tests is at most $\min(1,e/m)$. Indeed with a fixed Frobenius representative the test for each label is now $g(x)/x=1$. Changing $g$ to $c^j g$ makes this multiplier traverse all of $\mu_m$, by (4). The union is invariant under transport of labels and simultaneous inversion, so the bound follows from the union bound and Chebotarev. In particular this applies with a fixed dyadic prescription and does not require auxiliary splitting in a growing field of radicals of all possible source units.

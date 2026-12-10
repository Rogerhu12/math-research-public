# R1600 — The integral orders at all inert companion places

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-orders-at-all-conjugate-inert-companion-places-and-a-bound-for-their-sum.md)。以下保留全部证明正文。

# The orders at all conjugate inert companion places and a bound for their sum

Let $W$ be either $E_{225}$ or $E_{5625}$. Let $p\equiv-1\bmod360$ be a sufficiently large prime, and put $r=p+1$, $Q=p^2-1$. Take the primitive type-one Hecke character $\psi=\psi_W$ and the physical character $\theta=[\overline{\psi^c/\psi}]$ of [the two-sign companion theorem](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md); the bars inside the brackets mean residue. Write
$$
 I_r=\{1\le j<r:(j,r)=1,\ j\equiv1\bmod3\},\qquad
    \eta_j=\psi\theta^j,\qquad d_j=(p-1)j,\qquad H=|I_r|=\varphi(r)/2.
$$
For each $j$ let $B_j$ be the finite usual Bloch--Kato group at the marked $\mathbf Z_p$-place of the theta newform of $\eta_j$, over $\mathbf Q$. All these forms are conjugates of the physical form: the power $j$ fixes $K$ in $\mathbf Q(\mu_r)$. In particular all their central values are nonzero, by that theorem and critical-value equivariance.

Use the actual 648 old points $\mathcal A_W$ on $W$, with the primitive label $\Omega_W/90$ in the complex lattice $\Omega_W\mathcal O_K$ for the original invariant differential $\omega_W$. For a rational smoothing use $b=91$, $b\equiv1\bmod90$, and let
$$
 J_W(Z)=\sum_{A\in\mathcal A_W}(d\log f_b/\omega_W)(A+Z),\qquad
        \operatorname{div} f_b=W[b]-b^2[O].
$$
This is a fixed algebraic function over $K$, regular at $O$. Over $\Phi=K_p$ choose an integral Lubin--Tate coordinate $T$ for the local formal group in which the $[-p]$-series is $-pT+T^{p^2}$ and $[a]T=aT$ for $a\in\mu_Q$. Its linear term relative to a Néron parameter is a unit. Such a coordinate exists over $\mathcal O=\mathcal O_\Phi$ by the Lubin--Tate isomorphism theorem: $[-p]$ reduces to the $p^2$-power Frobenius for these inert good curves. Write
$$
                  J_W(T)=\sum_{k\ge0} b_k T^k.
$$
The coefficients are integral for all retained $p$. The coordinate may depend on $p$. Then the **individual absolute orders** and their uniform sum bound are
$$
   v_p(\#B_j)=v_p\!\left(\sum_{a\ge0}p^a b_{d_j+aQ}\right),
       \qquad
   \sum_{j\in I_r}v_p(\#B_j)\le (1/4+o(1))\varphi(p+1).           \tag{1}
$$
Here $v_p(p)=1$. In particular a proportion at least $3/4-o(1)$ of the coefficient places of this one finite rank-zero companion have trivial whole $p$-primary group. For $W=E_{225}$, the physical place $j=1$ has $B_1[p]\simeq{\rm Sel}_p(W/\mathbf Q)$ and hence
$$
 \dim_{\mathbf F_p}{\rm Sel}_p(W/\mathbf Q)\le(1/4+o(1))\varphi(p+1),
 \qquad
 \liminf_{p\equiv-1\ (360)}
   \frac{\log\log p}{p}\dim_{\mathbf F_p}{\rm Sel}_p(W/\mathbf Q)
       \le e^{-\gamma}/4 .                                         \tag{2}
$$

## The primitive Fourier value with its old labels

Take a marked primitive $P\in W[p]$ and put
$$
 X_j=\sum_{t\in\mathbf F_{p^2}^\times}[t]^{-d_j}J_W([t]P).
$$
On the torsion point, $[t]$ denotes its CM residue multiplication. The scalar outside is its Teichmüller lift. In the arithmetic complex marking $P=\Omega_W/p$ the same change of lattice as in (1) of [the complete signed operator](../notes/2026-12-09-the-complete-signed-operator-on-the-quasi-canonical-deformation-disk-of-the-coefficient-225-curve.md) gives
$$
          X_j=-p\,\frac{90}{\Omega_W}(b-b^2)L(\eta_j,1).            \tag{3}
$$
To see the orientation, write a shifted lattice point over $A+tP$ with numerator $y=pa+90t\bmod90p$. For every ideal $I$ prime to $90p$ its unique generator in the old class $p\Delta_W$ is $-\psi(I)$, where $\Delta_W$ is the kernel of the old finite character. The $p$-part differs from $t$ only by a rational unit. Thus its Fourier weight is $\theta(I)^{-j}$, and the Eisenstein kernel $1/y$ contributes $\bar\psi(I)/NI$ with the displayed negative sign. Conjugation of ideals identifies $L(\bar\psi\theta^{-j},1)$ with $L(\eta_j,1)$. Distribution over $W[b]$ scales the first term by $b$ and sends $t$ to $bt$, on which the weight does not change. Subtraction contributes $-b^2$. All removed Euler factors are ramified because $j\equiv1\bmod3$ and the old finite character of $\eta_j$ is the inverse of the original primitive one. The Eisenstein sum can first be regularized by a norm power for absolute convergence and then continued; the smoothing annihilates the constant and linear subtractions, exactly as in the [marked central-value formula](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md). No purely $p$-ray character trivial on $\mu_6$ is inserted: the unique primitive old generator is essential here. If the local torsion generator differs from this Betti marking by $v\in\mathbf F_{p^2}^\times$, $X_j$ changes by the root of unity $[v]^{d_j}$.

Write $\pi=T(P)$ at the marked $p$-place, so $\pi^Q=p$ and $\operatorname{Gal}(\Phi(W[p])/\Phi)\simeq\mathbf F_{p^2}^\times$ acts by $\sigma_v\pi=[v]\pi$. Finite Fourier inversion **at this point** gives
$$
                  X_j=Q\,\pi^{d_j}\sum_{a\ge0} p^a b_{d_j+aQ}.      \tag{4}
$$

## The singular integral lattice

We include the lattice computation since a mere nonzero value in (3) does not specify the group order. Use the twist
$$
 T'=\mathcal O(\psi^c\theta^{-j}),\qquad
       (T')^*(1)=\mathcal O(\psi\theta^j).
$$
Inducing to $\mathbf Q$ gives the marked representation after the unramified coefficient extension $\mathbf Z_p\to\mathcal O$. Absolute residual irreducibility holds for every $j$. On inertia the two residual characters are the $1+d_j$ and $p(1+d_j)$ powers of the fundamental character. Equality would force $2j\equiv1\bmod(p+1)$, impossible for even $p+1$. The old residual inertia remains nontrivial. Thus the integral global determinant and Poitou--Tate argument in [the physical companion order](../notes/2026-12-10-the-order-of-the-finite-companion-group-at-the-first-nontorsion-point-of-the-original-signed-ideal.md), (3)--(4), applies verbatim to this finite character component: the prime-to-$p$ projector is integral, the JLK characterwise determinant map is a unit, and the rational smoothing $(11)$ acts by the unit $132$. There is no contribution at the true old conductor. It gives the length $v_p(\#B_j)$ as the index of the projected actual global elliptic unit in $H^1(\Phi,T')/H^1_f(\Phi,T')$.

We compute this index using the finite twist, including the absolute denominator. Put $L=\Phi(W[p])$, a totally tamely ramified extension of degree $Q$ with ring $\mathcal O[\pi]$. At the marked place the old ray field of conductor $90$ splits, since $(p)$ has generator $-p\equiv1\bmod90$. The full ray field of conductor $90p$ has local degree at most $Q$ there, and contains $W[p]$ by the original CM character. Its completion is therefore exactly $L$. When passing to $L$ the character $\theta^j$ becomes trivial locally. Cohomological restriction and projection to its required eigenspace are inverse up to the unit $Q$. A choice of finite character basis is a unit.

For the compact dual local finite condition use the Kummer logarithm of $W$ on $L$ with its actual CM action. Before the twist it is $T_W=\mathcal O(\psi)$. The twist by $\theta^j$ selects the exponent $-d_j$ in the untwisted formal logarithm under the Galois action. The finite reduction group has order $(p+1)^2$, prime to $p$. In $L$, the formal logarithm sends the maximal ideal into the maximal ideal and identifies its square isometrically with itself. For example pass by a strict integral Lubin--Tate coordinate change to the Honda logarithm $\sum_{i\ge0}T^{(p^2)^i}/(-p)^i$. If $v_p(T)\ge1/Q$ all its terms have valuation at least $1/Q$, and at $v_p(T)\ge2/Q$ every nonlinear term has strictly larger valuation than the linear one, giving the inverse there by successive approximation. Changing back to the multiplication-polynomial coordinate preserves both ideals. The exponent $Q-d_j$ is between $p-1$ and $Q-2$; hence its entire eigenspace in the maximal ideal is contained in its square. The finite logarithm lattice in this component is exactly
$$
                        \pi^{Q-d_j}\mathcal O .
$$
There is no $p$-torsion contribution to this component: $W(L)[p]$ is the fundamental character of exponent one and does not have this exponent. De Rham local duality identifies the dual exponential on the singular quotient with the trace-dual lattice of this logarithm lattice. More explicitly, the cup invariant pairs a singular class with a finite class as the trace of its dual exponential times the formal logarithm, in the dual invariant differential. On the two opposite characters the trace from $L$ of the product is multiplication by $Q$; $\Phi/\mathbf Q_p$ is unramified, so its inverse different adds no $p$-power. Integral local Tate duality, saturation and the absence of invariants identify the *whole* dual lattice. Thus the value lattice for $\exp^*$ on the singular quotient in the exponent $d_j$ equals
$$
                          \pi^{d_j}p^{-1}\mathcal O.                 \tag{5}
$$
The unit scalars from a choice of dual Néron differential do not change (5). This is an equality on the selected character: using the full-field different a second time would give an extraneous power.

Kato's finite-character reciprocity (Proposition 15.9) applied to $T'$ evaluates the primitive Robert unit by the algebraic value $L(\bar\psi\theta^{-j},1)/\Omega_W$ in this same eigenline. We use the finite weighted sum over the ray Galois group, then the fixed marked completion. Its unnormalized idempotent differs from the projector by the order of the ray group, a $p$-unit here. The fixed old Betti normalization is primitive for all sufficiently large $p$. The arithmetic smoothing $(11)$ is a unit on all the characters, since their restrictions to positive rational ideals are one. These are all the changes between the normalized dual exponential and (3), so its absolute valuation is $v_p(X_j)-1$. One may equivalently start with Kato's explicit finite sum before character projection: both sides transform under $\sigma_v$ by $[v]^{d_j}$ and use the same primitive division generator. In particular no separate division by a Gauss sum is appropriate in addition to the eigenline lattice (5). [Kato, §15.9](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143). [The CM local exponential and Ray elliptic-unit convention, §3.1](https://doi.org/10.1017/S147474802300021X). Equations (4),(5) give $v_p(\#B_j)=v_p(X_j)-d_j/Q$, proving the first formula in (1).

## All coefficient places and the product bound

The Hecke field is the full real field $\mathbf Q(\mu_r)^+$. It is contained in this field by the explicit Fourier coefficients. Its possible real embeddings are indexed by $I_r$ before identifying conjugates, since exactly one of $j,-j$ fixes $K\subset\mathbf Q(\mu_r)$. Distinct $j,j'$ here give distinct residual traces: their inertia exponents would otherwise give $j'=j$ or $j'\equiv1-j\bmod r$. The latter is excluded by reduction modulo three. Equality of all unramified Hecke traces would imply equality of the residual semisimplifications by Chebotarev, hence would imply equality on inertia. This proves the degree $H$. It also shows that the integral Hecke algebra of the newform at $p$ equals $\prod_{j\in I_r}\mathbf Z_p$: its image mod $p$ separates every pair of coordinates and contains the diagonal scalars, so by the elementary Chinese remainder theorem it contains all coordinate idempotents mod $p$. Nakayama's lemma lifts surjectivity. In particular all the marked groups are the actual separate coefficient factors in the usual primary group, with homothetic stable lattices.

We bound the product without replacing the preferred place by an arithmetic mean in the final use. The values $X_j$ are algebraic. Outside a fixed set of primes and $p$ they are integral, and one fixed nonzero integer clears their denominators at the fixed bad primes for all large $p$. Indeed $J_W$ is a fixed rational function all of whose poles are torsion of order dividing $90b$. At each fixed bad prime pass to a fixed extension of good reduction; multiplying by a fixed local scalar clears the vertical poles there. The specialization of a point of exact order $p$ remains of exact order $p$ in residue characteristic different from $p$, and so misses all reduced horizontal poles. The same reasoning applies to every prime of good reduction away from $p$ and the fixed poles. Teichmüller weights are roots of unity. At $p$ integrality follows from (4).

Over $K$, for each embedding of the field containing the old points, $P$ and the roots of unity, the transform of $X_j$ differs from $X_{jk}$ only by a root of unity, for its induced $k\in I_r$. The complete old orbit is preserved, the curve and rational smoothing are defined over $K$, and $P$ changes by a scalar in $(\mathcal O_K/p)^\times$. Conversely every $k\in I_r$ extends to such embeddings, in equal numbers. This statement over $K$ suffices: the absolute values of the two conjugate complex embeddings have identical multisets, and $p$ has a single place in $K$. Applying the product formula in the full finite field over $K$ to a fixed integer times $X_1$ consequently gives
$$
 \sum_{j\in I_r}v_p(X_j)
     \le \frac1{\log p}\sum_{j\in I_r}\log|X_j|+O(H/\log p).
                                                                    \tag{6}
$$
Here the constant is fixed by the clearing integer. Nonvanishing was proved before taking logarithms.

The central values $L(\eta_j,1)$ are positive real numbers. Indeed these weight-two cuspidal forms have trivial central character and their unitary standard representations are symplectic; the central nonnegativity theorem of Lapid--Rallis applies. Their mean is $p^{o(1)}$ as an upper bound. To verify this last estimate directly, use the positive folded exponential kernel at scale $p$ and average over $j\in I_r$. The normalized weight of an angular value of order $h\mid r$ has absolute value $\ll1/\varphi(h)$, by the Ramanujan sum with the one fixed congruence modulo three. Summed over all values its absolute weights are $\ll\tau(r)$. For primitive ideals of norm $T\le N\mathfrak a<2T$ in one direction there are $O(1+T/p)$ terms by the determinant bound with at most six residue lines. The positive rational scalar factors of such ideals cost at most $O(\log p)$ up to an exponential tail. Thus the absolute mean is
$$
 \ll (\log p)\tau(r)
    \sum_{T=1,2,4,\ldots} (T^{-1/2}+T^{1/2}/p)e^{-cT/p}
       \ll (\log p)\tau(r)=p^{o(1)} .
$$
The harmless change to a smaller fixed $c>0$ covers the scalar tail uniformly. [Lapid--Rallis, Theorem 1](https://annals.math.princeton.edu/2003/157-3/p05). Positivity and the arithmetic--geometric mean inequality give $\sum_j\log L(\eta_j,1)\le o(H\log p)$. Now use (3) in (6), and then (4), to obtain
$$
           \sum_{j\in I_r}v_p(\#B_j)\le H-\sum_{j\in I_r}j/r+o(H).
$$
Möbius inversion of the coprimality condition in a single residue class modulo three gives $\#\{j\in I_r:j\le t r\}=tH+O(\tau(r))$ uniformly in $0\le t\le1$. Hence $\sum_{j\in I_r}j/r=H/2+O(\tau(r))$, with $\tau(r)=o(H)$. This proves (1). Every nonzero finite $B_j$ has length at least two by its self-dual alternating pairing. This gives the asserted proportion of zero groups. At the physical place the integral order formula also agrees with $(Y^2\Delta^2)$ at the nontorsion point of the preceding comparison.

Finally choose a prime $p\equiv-1\bmod \operatorname{lcm}(360,\prod_{\ell\le y}\ell)$ using Linnik's theorem for the least prime in a reduced progression. Then $p$ grows, $\log\log p\le\log y+O(1)$, and $\varphi(p+1)/(p+1)\le(e^{-\gamma}+o(1))/\log y$ by Mertens' theorem. Together with the physical residual comparison this proves (2). This order bound still allows the particular place $j=1$ to have growing length. The vanishing density stated after (1) concerns all coefficient places at each inert prime.


## 补证：The ordinary companion, its logarithm and its finite quotient

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md)。以下保留全部证明正文。

# The split weight-two companion, its Mordell--Weil logarithm and the whole finite quotient on the ordinary Katz axis

Let $W=E_{225}$ or $E_{5625}$, and let $p\equiv1\bmod360$ be sufficiently large, with $a_p(W)\ne1$. Write $(p)=\mathfrak p\bar{\mathfrak p}$ in $K=\mathbf Q(\sqrt{-3})$, taking the CM character $\psi$ to have its formal Tate direction at $\mathfrak p$. Set $T^c=\mathbf Z_p(\psi^c)$, $\theta=[\overline{\psi^c/\psi}]$ and $\rho=\langle\psi^c/\psi\rangle$ in the arithmetic marking. Let $\eta=\psi\theta$. The [two-sign theorem](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md) gives analytic and algebraic rank one over the Hecke field for its theta newform, and a finite usual Tate--Shafarevich group. Let $B$ be its marked Bloch--Kato group over $\mathbf Q$, with $\mathbf Z_p$ coefficients, and put $d=\operatorname{length}(B/B_{\rm div})$.

Use the anticyclotomic Coleman isomorphism of Agboola--Howard with coefficient $T^c$ and localization at $\mathfrak p$. In their notation this is the $q=\mathfrak p^*$ case of Proposition 2.3.4 with the names of the two Tate ideals exchanged: the original $T^c$ is the weight-zero unramified Tate direction at our localization place. Write $\mathcal K_W$ for the resulting ordinary Katz measure on $\Gamma=\operatorname{Gal}(D_\infty/K)$ with the primitive old character and the smoothing $(11)$ divided out. The latter is a unit on this branch, as $(11)$ is rational and $\psi((11))=-11$. The sign-positive original curve uses precisely this nonzero measure by Corollary 2.1.5 of that paper.

Specialization at $\gamma\mapsto \rho(\gamma)$, with the inverse regular action on the coefficient of the Iwasawa complex, replaces $T^c$ by $T'=\mathbf Z_p(\eta)$, since $\psi^c/\rho=\eta$. Let $P$ generate the rank-one compact group $H^1_f(K,T')$ over $\mathbf Z_p$. Its image under Shapiro is the marked Mordell--Weil line; any generator can be used. Define
$$
  t=\operatorname{length}_{\mathbf Z_p}
       H^1_f(K_{\mathfrak p},T')/\mathbf Z_p\,\operatorname{loc}_{\mathfrak p}P .
$$
This is the index of the actual local Kummer class. In a formal logarithm formula the primitive local finite lattice, including its tame character, must be used as denominator. Then
$$
              0\ne\mathcal K_W(\rho),\qquad
                v_p(\mathcal K_W(\rho))=d+2t.                       \tag{1}
$$
This identity holds for the complete finite quotient at the specified coefficient place, not only its residual rank. If $W=E_{5625}$, both $d$ and $t$ are zero. In particular this supplies an actual primitive arithmetic reference on the same ordinary argument. The formula for each curve uses its own integral Coleman isomorphism, so it does not require that five be a local cube. Under the optional additional splitting in $K(\sqrt[3]5)$ the two original local curves are isomorphic by a unit change of differential and the two local bases can also be compared directly.

## The exchanged finite and singular directions

The finite character $\theta$ has nontrivial tame inertia at each prime over $p$. At $\mathfrak p$ the line $T'$ has Hodge weight of the formal Tate direction; at $\bar{\mathfrak p}$ it has Hodge weight of the étale direction. Each local $H^1(T')$ has rank one. The vanishing of the local residual invariants and of the Tate-dual invariants follows from the nonanomalous hypothesis and the residue swap. Hence these groups are free, and the local finite submodules are saturated. After restriction to the tame extension killing $\theta$, de Rham duality for the original good ordinary CM curve gives
$$
 H_f^1(K_{\mathfrak p},T')=H^1(K_{\mathfrak p},T'),\qquad
 H_f^1(K_{\bar{\mathfrak p}},T')=0 .
$$
The dual line $T''=(T')^*(1)=\mathbf Z_p(\eta^c)$ has the other finite place. These statements apply integrally by saturation; the fixed old places have zero local cohomology because their residual inertia is nontrivial.

Shapiro and the integral Kummer sequence identify $H_f^1(K,T')$ with the rank-one compact Mordell--Weil lattice of the marked coefficient place of the modular abelian variety $A_\eta$. There is no Tate module of its finite Tate--Shafarevich group. Absolute irreducibility of the residual representation makes the induced integral lattice homothetic to the marked abelian-variety lattice, and homothetic transport carries both its global and its local integral subgroups together. In particular this statement also fixes the lattice used to measure $t$.

Both this line and the dual line have nonzero localization. For this last point choose a nontorsion $Q\in A_\eta(\mathbf Q)$. Its multiples are Zariski dense: their closure is defined over $\mathbf Q$ and $A_\eta$ is simple over $\mathbf Q$. Take a nonzero algebraic eigendifferential at the marked Hecke embedding. If its pairing with the formal logarithm of $Q$ were zero, the $p$-adic analytic subgroup theorem would place a nonzero multiple of $Q$ in a proper algebraic subgroup (apply it to that differential's Lie kernel). For dimension one the nonvanishing also follows from the formal logarithm. Thus the marked component of $Q$ has nonzero logarithm. Its only finite local summand after induction is the place $\mathfrak p$ just described. Conjugation supplies the dual assertion. As a result the two strict dual groups in rational coefficients are zero. [Fuchs--Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768). [Gross--Zagier and Kolyvagin for this marked companion](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md).

## Descent of the global elliptic unit and the two indices

Let $S$ consist of the old bad places, the two places over $p$ and infinity. Poitou--Tate gives $H^2(G_{K,S},T')[1/p]=0$ by the strict rational vanishing and the local dual invariant vanishing. The Euler characteristic then gives rational dimension one for $H^1(G_{K,S},T')$. It is torsion-free since the global residual invariants vanish; its finite submodule is saturated and already has rank one. Consequently
$$
               H^1(G_{K,S},T')=H^1_f(K,T')=\mathbf Z_p P .
$$

Let $z'$ be the actual two-variable CM Robert unit specialized to $T'$, equivalently the $\rho$-specialization of the original anticyclotomic unit for $T^c$. Both operations use the same finite character of the ray algebra: $\eta/\chi_{\rm cyc}=\theta/\psi^c$ reduces to $1/\bar\psi$. On the principal part specialization multiplies the finite-level twists as usual and commutes with corestriction. Choose the arithmetic smoothing $(11)$, which has value $132$ after removing the Tate normalization, so its local smoothing ideal is the unit ideal. The old ray degree is fixed and prime to $p$ for the primes under consideration. The primitive old inertia excludes any deleted Euler factor.

In this finite-character component Johnson-Leung--Kings Theorem 5.2 identifies the determinant lattices integrally. To check that $z'$ survives even though the complex central value is zero, localize the two-variable algebra at the kernel of this characteristic-zero arithmetic evaluation. The derived fiber has just one-dimensional $H^1$, by the preceding computations, and no other cohomology. A minimal free representative over the local ring therefore has one free generator in degree one. The morphism from the free smoothing line given by the elliptic unit is now a scalar map, with unit determinant by Theorem 5.2. It is an isomorphism there, hence has nonzero fiber. At the integral arithmetic evaluation the cone is rationally acyclic. Specializing the same integral determinant trivialization gives
$$
     \operatorname{length}\bigl(\mathbf Z_pP/\mathbf Z_p z'\bigr)
                 =\operatorname{length}H^2(G_{K,S},T').             \tag{2}
$$
This uses the perfect complex and derived base change, so it retains possible finite cohomology contributions to the specialization. [Johnson-Leung--Kings, Theorem 5.2, Corollary 5.3 and Lemma 6.1](https://arxiv.org/pdf/0804.2828#page=24).

The only nonzero local *singular* quotient for $T'$ is
$Q_{\bar{\mathfrak p}}=H^1(K_{\bar{\mathfrak p}},T')$. The map to it from global $H^1(T')$ vanishes, since the entire global group is finite in the Bloch--Kato sense. The integral Poitou--Tate sequence gives
$$
  0\longrightarrow Q_{\bar{\mathfrak p}}\longrightarrow
     \operatorname{Sel}_f(K,T''\otimes\mathbf Q_p/\mathbf Z_p)^\vee
       \longrightarrow H^2(G_{K,S},T')\longrightarrow 0 .
$$
The middle module is an extension of a free copy of $\mathbf Z_p$ by a finite torsion module of length $d$. Indeed conjugation exchanges the two Tate lines and Shapiro gives the full marked $B$; its finite quotient and divisible summand have the indicated lengths. On the free quotient the injection from $Q_{\bar{\mathfrak p}}$ is dual to localization of the primitive dual Mordell--Weil generator in $H^1_f(K_{\bar{\mathfrak p}},T'')$. Integral local Tate duality pairs this finite lattice perfectly with $Q_{\bar{\mathfrak p}}$, since neither local line has residual invariants. Conjugation of $K$ identifies that localization index with $t$; it carries the two integral Galois character lattices, not just their rationalizations. The injection into the middle module has nonzero projection to its free quotient and therefore misses its torsion. Thus
$$
          \operatorname{length}H^2(G_{K,S},T')=d+t .
$$
Writing $z'=aP$, equation (2) gives $v_p(a)=d+t$. Localization at $\mathfrak p$ introduces the second index $t$. This proves
$$
   \operatorname{length}\bigl(H^1(K_{\mathfrak p},T')/
             \mathbf Z_p\operatorname{loc}_{\mathfrak p}z'\bigr)=d+2t .
                                                                    \tag{3}
$$

## The original ordinary measure

Agboola--Howard's Proposition 2.3.4, over the anticyclotomic extension $F=D_\infty$, sends the original local Robert unit to the Katz power series, with precisely its specified smoothing. Their $R_0$ is the ring of integers of the completed unramified coefficient extension. The integral version applies here since the original ray degree is prime to $p$ and we are on the conjugate place of their Tate line. Alternatively their fixed generator $(11)$ maps to a unit of the smoothing ideal. The proposition gives an isomorphism on this axis. Complex conjugation in their Remark 2.1.3 exchanges their two presentations. [Agboola--Howard, Theorem 2.2.1, Proposition 2.3.4 and Corollary 2.1.5](https://aif.centre-mersenne.org/item/10.5802/aif.2206.pdf#page=23).

Evaluation of the local cohomology module at $\rho$ identifies its integral fiber with $H^1(K_{\mathfrak p},T')$: the local residual $H^0,H^2$ vanish, and a minimal perfect representative has a single free generator in degree one. Consequently the evaluation of the Coleman isomorphism sends a primitive generator of that group to a unit. Extension of unramified coefficients preserves normalized valuation. Formula (3) now proves (1). This argument uses a specialization of the actual cohomological map at an infinite-order point, so it does not infer interpolation there from a formula restricted to finite-order characters.

On the rank-zero reference the original residual group vanishes. By the split local-line switch the companion residual group is one-dimensional and its finite quotient is zero. The relaxed global line must be the companion line, so this one-dimensional residual group has nonzero localization (the common strict group is contained in the zero original group). The primitive companion generator maps to that residual group, proving $t=0$ and the unit reference assertion.

On $C=E_{225}$ the same local switch shows $v_p(\mathcal K_C(\rho))\ge2$. If $t=0$, the original residual dimension is the companion residual dimension *minus* one, because its relaxed local image is the companion line. Therefore $\dim\mathrm{Sha}(C/\mathbf Q)[p]=\dim (B/B_{\rm div})[p]-2$. If $t>0$, the valuation bound follows directly from (1). In particular
$$
                 v_p(\mathcal K_C(\rho))=2
             \quad\Longrightarrow\quad \mathrm{Sha}(C/\mathbf Q)[p]=0.
$$
Indeed $t=0$ then gives $d=2$ and residual rank of the finite quotient exactly two, while $t=1$ gives $d=0$ and the original residual dimension two. A larger value in (1) need not distinguish vanishing from nonvanishing of the original central derivative.


## 补证：The opposite companion and the actual toric derivative

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-opposite-weight-two-companion-and-the-toric-derivative-on-the-original-curve-at-split-and-inert-primes.md)。以下保留全部证明正文。

# The opposite weight-two companion and the toric derivative on the original curve at split and inert primes

Take $W=E_{225}$ or $E_{5625}$ over $\mathbf Q$, written $y^2=x^3+D$, and let $\psi$ be its arithmetic CM character over $K=\mathbf Q(\sqrt{-3})$. For all sufficiently large split study primes $p\equiv1\bmod360$ retained in [the two-sign theorem](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md), put
$$
 h=\psi/\psi^c,\qquad u=[h\bmod p],\qquad b=u^{-1},\qquad r=p-1 .
$$
We use the marking at one of the two split $p$-adic places and the corresponding algebraic finite-order Hecke character. The order of $u$ is $r$. The result is
$$
 \begin{aligned}
 L'(\psi b,1)&\ne0,& L(\psi b,1)&=0,\\
 L(\psi b^{-1},1)&\ne0,&
 \operatorname{Sel}_{\rm BK}\!\left(\mathbf Q,
       (V_{\theta(\psi b^{-1})}/T_{\theta(\psi b^{-1})})_{\mathfrak P}
                              \right)&=0 .                           \tag{1}
 \end{aligned}
$$
Here $\theta(\cdot)$ means automorphic induction to the theta newform and $\mathfrak P$ is the indicated split coefficient place. The second vanishing removes the whole marked usual primary Selmer group of the inverse companion, including its finite part. In particular the **fixed original** $\pi_W$ has
$$
   L'(\pi_{W,K}\otimes b,1)
      =L'(\psi b,1)L(\psi b^{-1},1)\ne0                             \tag{2}
$$
in elliptic normalization. The finite character and its conductor vary with $p$. The angular character $b$ is trivial on rational ideles. Over $K$ the base change of $\pi_W$ has the two characters $\psi,\psi^c$, and changing ideals by conjugation identifies $L(\psi^c b,s)=L(\psi b^{-1},s)$. This proves the factorization used in (2). The nonzero derivative in (1) is the original weight-two theta-series derivative of the two-sign theorem.

## Primitive old conductor and sign of the opposite factor

Write $\psi((z))=\epsilon(z)z$ on generators prime to the old conductor; $\epsilon$ takes values in $\mu_6$. The two curves $W$ are cubic twists of $y^2+y=x^3$, since its short Weierstrass model is $y^2=x^3+16$ and each $D/16$ is a rational square. Thus $\psi^3$ is the same cubic power in both cases, up to the simultaneous CM conjugation convention. Its conductor is $\delta\mathcal O_K$, $\delta^2=-3$, and its newform is
$$
              g(z)=\eta_{\rm Dedekind}(3z)^8\in S_4(\Gamma_0(9)).
$$
For example take the primitive generator $z\equiv1\bmod\delta$: the other such generators differ by $\mu_3$ and have the same cube. Its resulting type-three character is the cubic power just stated. The level-nine space has a single normalized newform. The short model and conductor of that cubic power are given in [Fité--Kedlaya--Sutherland, example of the weight-four CM constituent](https://math.mit.edu/~drew/conm13350.pdf#page=16); the eta-product identification can also be read in [the CM coefficient calculation, §3](https://uva.theopenscholar.com/files/ken-ono/files/117.pdf#page=4). In particular
$$
 H_0=\psi^3/N=\psi h,\qquad L(H_0,1)=L(g,2)>0 .
$$
Indeed $g(iy)>0$ for $y>0$ by its product, and the Mellin integral with weight $y$ converges and is strictly positive. The central sign of $H_0$ is positive.

Let $j\in(\mathbf Z/r)^\times$ satisfy $j\equiv1\bmod12$, and form $\eta_j^+=\psi u^j$. Its old character is $\epsilon^{1+2j}=\epsilon^3$. Thus both old primes $2,5$ become unramified. Its primitive conductor is $\delta(p)$, the two new primes both having exponent one. Compare the local unitary characters with those of $H_0$. At every finite old nonsplit place the quotient is $u^j/h$. On old units it is trivial: the finite part of $h$ there has order dividing six, so Teichmüller lifting preserves it and the fixed congruence on $j$ kills the extra power. At the inert primes the uniformizer is rational. At the ramified prime the square of $\delta$ is rational. The restrictions of these anticyclotomic quotients to uniformizers are therefore trivial as well: for $j=1$ the quotient has principal-unit values and order at most two, while the remaining power $u^{j-1}$ has even exponent. This compares the full local epsilon factors, including the additive different at three. At all other finite places outside $p$ both characters are unramified with unramified additive character. The change of angular infinity type $3$ to $1$ contributes $-1$ to the archimedean sign. At the two split primes over $p$ the new unitary characters are mutual inverses and have conductor one. The product of their normalized Gauss factors equals their first local character at $-1$, which is $-1$ since $j$ is odd and $h$ reduces to the primitive ratio of the two residue units. Their unramified factors cancel. We have proved that $L(\eta_j^+,s)$ has positive sign for every retained $j$.

## A central value with the restored Euler factors

For these $j$, the conductor norm, exponential scale and sign in the central folded approximate functional equation are independent of $j$. For clarity apply the [shifted-prime orbit estimate, equations (3)--(6)](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) with $D=p-1$, $g=1$, $c=12$ as in the [companion proof](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md). On primitive ideals prime to $3p$ the oriented projective character is now $u$ in place of its inverse. This does not change any fiber bound or the inverse relation on conjugate split primes. Every primitive ideal in the scalar/primitive factorization is automatically prime to $(2)$ and $(5)$, since these are inert rational ideals. The value on such ideals is therefore given by the same explicit generator formula as before; a $d$-coset again uses at most $6cd$ projective lines modulo $p$. The fixed Euler factors restored at $2$ and $5$ occur in the *scalar* sum. At a scalar ideal $(k)$ prime to $3p$, the value divided by its norm is $\chi_K(k)/k$, now including prime divisors $2,5$: this follows from the trivial central character, also for the new unramified local factors. The harmonic scalar sum has limiting value $L(1,\chi_K)$ times the Euler factor at $p$, with the prescribed other finite deletions of the mollifier. Both restored factors $(1-\chi_K(\ell)/\ell)^{-1}$, $\ell=2,5$, are fixed positive numbers. Exponential truncation and the divisor bounds for primitive products are unchanged. More explicitly the scalar cutoff sums have the same $O(1/x)$ tail by periodicity of $\chi_K$ after the deletion at $p$, uniformly at the ranges used there. One may keep the mollifier supported away from $2,3,5,p$: those two extra fixed factors merely multiply its main constant by a nonzero positive constant. Its average against the exponentially weighted half of the primitive series is consequently $\gg1/\log((\log p)^{100})$. Positive sign folds that half to the actual central value; at least one $j$ has $L(\psi u^j,1)\ne0$. The powers $j$ under consideration fix $\mu_6$ and are automorphisms of $\mathbf Q(\mu_r)$ over $K$. Equivariance of normalized critical values for the weight-two newform transfers complex nonvanishing to $j=1$. This proves the required second central-value assertion in (1).

## Comparing the whole marked discrete groups

The residual identity for the inverse companion is the actual equality of $G_K$ characters
$$
                     \overline{\psi u}=\overline{\psi^3/N}.
$$
After induction it identifies absolutely irreducible residual representations: their two inertia characters at split $p$ have exponents $2,-1$ and hence are distinct for large $p$. The real coefficient field of the theta newform is contained in $\mathbf Q(\mu_{p-1})^+$, so the marked completion is $\mathbf Q_p$. Absolute irreducibility gives unique homothety of the stable local lattice; changing that homothety transports its residual Selmer structure.

Use the marking in which $\psi$ is formal at $\mathfrak p$. The Hodge weights on its CM lines for $\psi u$ are $1,0$; those for $H_0$ are $2,-1$. In each pair the finite condition is the whole one-dimensional $H^1$ on the positive-weight line and zero on the other line. This follows from the de Rham dimension formula, passing through the finite tame character for the former representation. On each side the absence of residual invariants for both the local line and its Tate dual makes the compact local group free of rank one and its reduction onto the residual cohomology surjective. Saturation therefore gives **identical propagated residual local conditions** at both split places. At three both characters have the same nontrivial quadratic inertia, of prime-to-$p$ order. At $2,5$ both are unramified with the same residual representation; the eigenvalue at the inert prime over $\ell$ is $-\ell$, so neither it nor its Tate dual has local invariants for large $p$. Every other place away from $p$ has the same unramified residual condition. Global residual invariants vanish as well. Comparing through the integral multiplication-by-$p$ sequence proves that the marked $p$-torsion subgroups of the two discrete Bloch--Kato Selmer groups are identical.

Apply [Kato, Theorem 14.2(2)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=121) to the **fixed** weight-four form $g$, over $\mathbf Q$, at its critical central integer $2$. In the usual cohomological convention this is precisely the middle self-dual twist inducing $H_0$ or its dual, which agree after induction. Because $L(g,2)\ne0$, its entire discrete Bloch--Kato group is zero for all but finitely many coefficient places. Consequently the marked residual Selmer group of $\psi u$ vanishes for all sufficiently large split study primes. A nonzero $p$-primary group would contain an element of order $p$, so the entire group in (1) is zero.

## At the inert study primes

For all sufficiently large $p\equiv-1\bmod360$ use the same definitions with $r=p+1$, reducing in $\mathbf F_{p^2}$ and lifting its norm-one roots of unity. Let $B^+$ denote the marked discrete Bloch--Kato group over $\mathbf Q$ of $\psi u$. At these primes the signs interchange, and
$$
 \begin{split}
 &L(\psi b,1)\ne0,\qquad L(\psi u,1)=0,\qquad L'(\psi u,1)\ne0,\\
 &B^+\simeq\mathbf Q_p/\mathbf Z_p,\qquad
 \operatorname{loc}_p H^1_f(\mathbf Q,T_{\theta(\psi u)})
                          =H^1_f(\mathbf Q_p,T_{\theta(\psi u)}),\\
 &L'(\pi_{W,K}\otimes b,1)= L(\psi b,1)L'(\psi u,1)\ne0.           \tag{3}
 \end{split}
$$
As above all integral statements refer to the marked $\mathbf Z_p$ coefficient lattice; the Hecke field lies inside $\mathbf Q(\mu_{p+1})^+$ and $p$ splits completely in it.

Indeed the old and archimedean sign comparison to $H_0$ remains valid. At the inert prime the nontrivial residue character is trivial on $\mathbf F_p^\times$. Its normalized Gauss sum is its value on the line of nonzero trace-zero elements: writing the additive Gauss sum as the sum over the $\mathbf F_p$-lines proves this directly by finite additive orthogonality. The value on that line is $-1$, because the ratio of a generator and its conjugate is $-1$ and $j$ is odd. The conductor-one unramified factor is also $-1$: the unitary character of the rational uniformizer $p$ is $\chi_K(p)=-1$. Thus the new factor at $p$ is positive, and the archimedean change leaves the full sign negative. The common conductor of all $\psi u^j$ is again $\delta(p)$ for $j\equiv1\bmod12$. The nonvanishing of a derivative follows from the negative shifted-prime estimate (7)--(8) of the same orbit proof. To see that the change of old conductor introduces no further term, write the derivative with the kernel $\int_1^\infty e^{-x t}\,dt/t$, multiply by the split-prime shift $1-N\mathfrak l/(\psi u^j)(\mathfrak l)$, and apply the already established positive-kernel estimate for $1\le t\le N\mathfrak l$. The extra rational scalars at $2,5$ restore the same positive constant there. Off the divisible part of the shifted sum, $u(\bar{\mathfrak l})=u(\mathfrak l)^{-1}$ and $\bar{\mathfrak l}\mathfrak b$ is primitive because $\mathfrak l$ was excluded and the mollifier primes are smaller than the shifted prime. The $6cd$ line bound thus applies unchanged after the split-prime average. The main term is the positive constant times $\log X$, with the error of (8). This gives analytic rank one at some conjugate. The weight-two theta newform of level $9p^2$ has trivial central character; [Shouwu Zhang's Theorem A](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9126-Heegner01.pdf#page=2) over $\mathbf Q$ gives finite whole Tate--Shafarevich group and Mordell--Weil rank one over the Hecke field as in the two-sign theorem. The whole conjugacy orbit has the same simple abelian quotient and hence analytic rank one at every conjugate, by the same Gross--Zagier argument there. The known plus-sign value for $\psi b$ proves the complex formula (3).

The integral assertion uses the same fixed $H_0$ as in the split case. On inert inertia the two exponents of $\operatorname{Ind}\overline{\psi u}=\operatorname{Ind}\overline{H_0}$ relative to the fundamental characters of level two are $2-p$ and $2p-1$ modulo $p^2-1$. They are distinct for $p>3$, and neither is trivial nor cyclotomic. In particular the global and local residual representations have no invariants, nor do their Tate duals. Over $\mathbf Q_p$ the residual local cohomology has dimension two. The propagated finite local subgroup of each representation is a line over $\mathbf F_p$. For $H_0$ one sees this by its two distinct Hodge weights $2,-1$; for the companion the two Hodge weights are $1,0$. There are no crystalline Frobenius-fixed vectors contributing to the dimension: the crystalline-invariants term in the fundamental local finite exact sequence cancels under the equality of source and target dimensions, leaving $\dim H_f^1=\dim D_{\rm dR}/{\rm Fil}^0+\dim H^0=1$. In both cases $H_f^1(\mathbf Q_p,T)$ is saturated of this rank; $H^0(A)=H^2(T)=0$ identifies the mod-$p$ finite line with the propagated local condition for the discrete lattice.

All local conditions away from $p$ agree as in the split proof. Kato's cofinite vanishing for $H_0$ thus shows that the global strict-at-$p$ residual subgroup is zero. The companion residual group injects into its own one-dimensional local line. Rank one supplies a nonzero residual Mordell--Weil class, so this injection is an isomorphism of lines. Its finite Bloch--Kato quotient is zero, and the primitive global compact generator maps to a generator of the compact local finite line by Nakayama's lemma. This gives the lattice assertion and the full isomorphism for $B^+$ in (3), without requiring an a priori comparison of the two inert local lines. As a consequence those lines are necessarily distinct: otherwise the residual companion would be zero like the fixed weight-four group.

The inverse companion is exactly common to the two fixed curves. Indeed $\xi=\psi_{225}/\psi_{5625}$ is a character of order three, and
$
   u_{225}/u_{5625}=\xi^2,\quad
   b_{225}/b_{5625}=\xi,\quad
   \psi_{225}u_{225}=\psi_{5625}u_{5625} .
$
These equalities also identify every conjugate indexed by $j\equiv1\bmod3$. At inert primes the ratio of the two toric derivatives is therefore exactly $L(\psi_{225}b_{225},1)/L(\psi_{5625}b_{5625},1)$; the same nonzero derivative cancels before any choice of periods. The rank-one representations over $K$ in both toric products are literally the same character $\psi_{225}^c b_{225}=\psi_{5625}^c b_{5625}$, and the two elliptic curves become isomorphic over the fixed cubic extension $K(\sqrt[3]5)$. At split primes it is instead the nonzero central value of the same inverse companion that cancels from the ratio. These complex identities involve no comparison of integral modular parametrizations.

The actual point furnished by the toric derivative belongs to the $b$-component of the original elliptic curve in its ring class tower. At split primes (1) removes its inverse companion as a finite obstruction. At inert primes (3) supplies a locally primitive rank-one summand, while the opposite finite summand has the residual group of the original elliptic curve by the two-sign theorem. None of these identities gives the index of a designated Heegner point in its rank-one compact Mordell--Weil lattice. Such an index must still be retained when making an integral comparison with the untwisted rank-two usual group.


## 补证：Fixed clean conjugates and angular differentials in each progression

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md)。以下保留全部证明正文。

# Nonzero angular differentials in every progression and fixed clean conjugates of the inert companion

Set $C=E_{225}$, $R=E_{5625}$, $K=\mathbf Q(\sqrt{-3})$, and $\delta=\sqrt{-3}$. Use the actual Gross–Zagier parametrizations and the two orientations of their finite torus projectors in [the first differential comparison](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md). Write $\psi=\psi_C$, $h=\psi/\psi^c$ and $u=[h\bmod p]$ at an inert study prime. There are infinitely many **fixed** integers $m>1$ in each arithmetic progression compatible with $m\equiv1\bmod6$ such that
$$
 L(\psi^{2m+1},m+1)L(\psi^{2m-1},m)\ne0.                         \tag{1}
$$
Both factors concern the original coefficient $225$. One may specify $m\equiv1\bmod30$. For each such fixed $m$, and every sufficiently large $p\equiv-1\bmod360$ with $(m,p+1)=1$, the entire marked discrete Bloch–Kato group of $\theta(\psi u^{-m})$ is zero. This is the *same* weight-two companion as $\theta(\psi u^{-1})$ up to the explicitly fixed coefficient conjugation $u\mapsto u^m$. Its opposite $\theta(\psi u^m)$ has marked discrete group $\mathbf Q_p/\mathbf Z_p$ and a locally primitive Mordell–Weil basis. In particular one may take a single $m>1$ on a positive-density set of study primes. The physical coefficient place is $1$.

## A fixed differential and its first surviving angle

Choose a neat old level normal under the finitely many right translations used below. At each old place $v=2,3,5$ the group $K_v^\times/\mathbf Q_v^\times$ is compact. Choose the rational old test from the first differential comparison and project to the sum of its two inverse full local-torus character types, using the two conjugate projectors on the product of the old tori. This sum is rational, and the two original toric periods are unchanged. Each projector here acts through a finite quotient on this vector; the ramified uniformizer at three is included. Use $\varepsilon$ for the product character in the selected holomorphic orientation. The two component characters are already distinct on old units, since the finite cubic character at five is nontrivial. Consequently the old unit projector of the rational vector now gives, up to a fixed nonzero scalar, its full $\varepsilon$-component. The vector is still spherical outside the old places.

Write $\nu$ for the resulting projected holomorphic differential on the connected geometric component through the chosen maximal-order CM point $x$. It is important here that $\nu$ is nonzero **on this component**. One way to see this from the actual point is as follows. A vanishing differential there would make its old weighted local primitives constant. After finite extension, the components, marks, differentials and maps have good models outside finitely many primes. At a retained sufficiently large inert prime all the fixed conductor-one neighbors, with old labels transported by Frobenius, lie on the component through $\sigma x$ after the old translations have been pulled back. Distinct components remain disjoint in this good smooth compactified model. On that component the $\sigma\varepsilon$-projected differential would vanish as well. Integrating in the common residue disk then gives zero after the nontrivial tame character kills the constant. This is exactly the logarithm of the indicated actual $C$ period, with Frobenius also applied to the old coefficients. In the orientation chosen by the nonzero $R$ differential, that logarithm is nonzero for $C$: the actual $C$ period is a nonzero scalar times the cubic image of the $R$ period in the same positive CM line, and the $R$ logarithm there is nonzero. These facts, including the two coefficient orientations and transport of the old label, were proved in [the point comparison](../notes/2026-12-10-the-index-between-two-actual-heegner-points-on-the-same-cubic-twist-line-at-an-inert-study-prime.md) and the first differential comparison. This proves the required assertion on the component without assuming nonvanishing of $\nu(x)$.

Uniformize that component by an arithmetic lattice $\Gamma\subset G=\mathrm{PSL}_2(\mathbf R)$ and use the canonical complex disk $w=(z-z_0)/(z-\bar z_0)$ centered at the chosen lift of $x$. Let
$$
                    J(w)=\int_0^w\nu=\sum_{m\ge1} J_m w^m.
$$
The rotations from $\omega=(-1+\delta)/2$ and $\delta$ have multipliers of orders three and two. These elements are primes-to-the-level units at all good places except that $\delta$ is a uniformizer at the old place three. Transport by the global elements identifies their disk actions with the old right-torus actions. Since the full old character is the finite component of $h^{\pm1}$ and the original holomorphic tangent matches its infinite component, $J(\zeta w)=\zeta J(w)$ for $\zeta\in\mu_6$. Equivalently, principal ideles act trivially on the product of the angular character and all the finite local components. The use of the full projector at three gives this statement for the order-two rotation as well.

Thus $J_m=0$ unless $m\equiv1\bmod6$. The fixed central vanishing $L(C,1)=0$ gives $J_1=0$ by the first differential comparison. If $m_0$ is the first nonzero index, then $7\le m_0\le2g-1$, where $g$ is the genus of this fixed compactified component: $\nu$ is a nonzero holomorphic differential with a zero of order $m_0-1$ at $x$.

## Every compatible congruence class

Fix $N$ divisible by six and a disk rotation $S$ of order $N$ about its center. A power $S^j$ in the commensurator of $\Gamma$ has multiplier in $\mu_6$. Here is a direct rationality check. A finite-index lift of the norm-one arithmetic group spans its defining rational quaternion algebra $B$ over $\mathbf Q$, by Zariski density. The same is true of the intersection with a commensurable norm-one group. Any real projective element commensurating $\Gamma$ therefore preserves $B$ by conjugation: use the norm-one lift of this common finite-index subgroup, where the two lifts can only differ by signs. Skolem–Noether gives a representative in $B^\times(\mathbf Q)$ up to a real scalar. The stabilizer torus of the CM point has rational centralizer $K$. A rotation commutes with this torus, so its representative belongs to $K^\times$. Its eigenvalue quotient is a root of unity of $K$, hence belongs to $\mu_6$. Conversely all six multipliers are realized by rational elements of $K^\times$ and commensurate the arithmetic lattice.

Put $t=N/6$. The $t$ pullbacks $\nu,S^*\nu,\ldots,(S^{t-1})^*\nu$ are linearly independent. To verify this, apply the unipotent orbit-closure theorem to
$$
    (\Gamma,\Gamma S,\ldots,\Gamma S^{t-1})\operatorname{diag}G
                                 \ \subset\ (\Gamma\backslash G)^t .
$$
The diagonal connected group is generated by real one-parameter unipotents. Its orbit closure is homogeneous of finite volume; one may use [N. A. Shah, Theorem 1.3](https://arxiv.org/pdf/math/0002183#page=2). In the right action description its connected stabilizing group contains the full diagonal. A Lie subalgebra of $\mathfrak g^t$ containing this diagonal is a product of full diagonals on blocks. Indeed every projection is onto the simple Lie algebra $\mathfrak g$; by successively applying the subdirect product lemma, each new factor is independent or the graph of an isomorphism with one existing simple factor. Inclusion of the full diagonal forces each such graph isomorphism to be the identity. In a block joining $i,j$, finite covolume would require a common lattice in $(S^i)^{-1}\Gamma S^i$ and $(S^j)^{-1}\Gamma S^j$. In detail the stabilizer of the point in a product of these diagonals is the product, over blocks, of the intersections of the corresponding conjugate lattices. A finite-covolume discrete subgroup contained in a lattice has finite index. Thus $S^{i-j}$ would commensurate $\Gamma$. The chosen indices rule this out. The orbit is dense in the whole product.

Evaluate the differential along a hyperbolically transported fixed nonzero tangent as a continuous function $F$ on $\Gamma\backslash G$. It is nonconstant since it is nonzero and rotations of the tangent vary its value. A linear identity among the pullbacks gives $\sum c_j F(S^j g)=0$ for every $g\in G$. Density lets one vary each coordinate separately, proving all $c_j=0$.

For $a\equiv1\bmod6$, the projector $\sum_{j<N}\zeta_N^{-aj}(S^j)^*\nu$ is nonzero. Indeed the six terms for each residue modulo $t$ add to six times its representative by the established $\mu_6$ character, and independence applies. Integrating at the center selects exactly the coefficients of $J$ with index $m\equiv a\bmod N$. There must be infinitely many such nonzero coefficients: otherwise refine the progression modulo a sufficiently large multiple of $N$ and choose a subprogression avoiding the proposed finite list. The argument applies to the refined progression too. Taking a least common multiple with six proves the claim for any initial modulus on its compatible classes.

## The two fixed central values

For $m\equiv1\bmod6$, put $\Omega_m=h^{\pm m}$ with the sign chosen to pair its infinite character with the holomorphic angular line of exponent $2m$. Its finite old components equal those of $\Omega_1$, including the uniformizer at three. At good places the spherical vectors have trivial restriction to integral torus units. The archimedean raising operator $m-1$ times on the original weight-two vector selects the $2m$ line in its holomorphic discrete series. Its value at the center equals a nonzero scalar times $m!J_m$: in the disk realization the coefficient of $w^{m-1}dw$ in the pullback is $mJ_m$, and evaluating the iterated holomorphic raising operator at zero differentiates that coefficient $m-1$ times. The connection terms there are multiples of $\bar w$ which holomorphic differentiation does not remove. This calculation takes place in the fixed automorphic representation.

Since $h_K=1$, the finite toric period is the compact old average with these exact marks. Its product with the infinite torus integral is a nonzero scalar times $J_m$. Whenever $J_m\ne0$, the [Cai–Shu–Tian formula (2.1)](https://arxiv.org/pdf/1408.1733#page=17) implies $L(\pi_{C,K}\otimes h^m,1)\ne0$. Conjugating ideals in the second factor gives (1). In particular both fixed primitive characters $\psi h^m$ and $\psi h^{-m}$, after conjugating the latter when necessary, are the central self-dual Tate twists of the holomorphic theta newforms of respective weights $2m+2$ and $2m$. By [Kato, Theorem 14.2(2)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=121), both fixed whole discrete Bloch–Kato Selmer groups over $\mathbf Q$ vanish at every coefficient place above every sufficiently large $p$ depending on $m$.

## A prescribed coefficient conjugate

Choose any such fixed $m>1$ coprime to $30$ with $m\equiv1\bmod6$. For $p\equiv-1\bmod360$ with $(m,p+1)=1$, raising to $m$ is an automorphism of $\mathbf Q(\mu_{p+1})$ fixing $K$. Thus $\theta(\psi u^{-m})$ has analytic rank zero, and $\theta(\psi u^m)$ has analytic rank one, by the two companion theorems and their conjugacy statements. Their abelian varieties have finite Tate–Shafarevich groups. Reduction modulo the marked prime identifies their two residual representations, respectively, with the inductions of $\psi h^{-m}$ and $\psi h^{m}$. On old inertia the finite characters are exactly $\epsilon^{1-2m}=\epsilon^{-1}$ and $\epsilon^{1+2m}=\epsilon^3$ where $\psi((z))=\epsilon(z)z$; their full restrictions agree since the only old nonsplit uniformizer of even order modulo rationals is $\delta$ and $m$ is odd. At two and five when unramified, Frobenius at the inert rational ideal acts by $-\ell$, so away from fixed exceptions the residual invariants of the line and its Tate dual are zero. Good unramified conditions elsewhere agree. The integral residual local conditions away from $p$ are consequently the same on each pair.

At inert $p$ the residual inertia powers are $e_\pm=1\pm m(1-p)$ and $p e_\pm$ modulo $p^2-1$. For $p$ sufficiently large compared to fixed $m>1$ these powers are distinct, and neither representation nor its Tate dual has local invariants. Induction is absolutely irreducible and stable lattices are unique up to homothety. The two-dimensional residual local cohomology at $p$ contains one finite line for each lift: this follows from the de Rham formula for the Hodge pairs $(1,0)$ and $(1\pm m,\mp m)$, saturation of the integral finite condition and the vanishing of the residual invariants of both duals. Both marked real coefficient completions for the weight-two characters are $\mathbf Q_p$ since $p\equiv-1\bmod(p+1)$. The fixed high-weight group on each side has zero residual Selmer, so its strict subgroup at $p$ vanishes. Each weight-two residual Selmer group therefore injects into its own single finite local line. For the rank-zero form the induced principal polarizable, self-dual alternating pairing gives even dimension of its finite marked residual Selmer, hence it is zero. Equivalently apply the alternating Cassels–Tate pairing on the marked factor with Rosati acting trivially, as in [the two-sign companion theorem](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md). In this argument one can use the self-dual rank-two lattice from its unit determinant pairing; its alternating Cassels–Tate pairing is perfect on the finite quotient. For the rank-one form the Mordell–Weil Kummer class fills the residual line, leaving zero finite quotient. Reduction of the compact finite lattice gives local primitivity by Nakayama.

Taking $p\equiv1\bmod m$ together with $p\equiv-1\bmod360$ is possible for $m\equiv1\bmod30$, and Dirichlet gives positive density among all rational primes. This produces a fixed clean conjugate. Repeating the choice finitely often, a single ray works for a prescribed finite set of such clean conjugates. It leaves the original coefficient factor $j=1$, where the fixed central value for $C$ vanishes, outside this argument. In particular taking $m$ to depend on $p$ does not allow the finite exceptional set in Kato's theorem to be held fixed.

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

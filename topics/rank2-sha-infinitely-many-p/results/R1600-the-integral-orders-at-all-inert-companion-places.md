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

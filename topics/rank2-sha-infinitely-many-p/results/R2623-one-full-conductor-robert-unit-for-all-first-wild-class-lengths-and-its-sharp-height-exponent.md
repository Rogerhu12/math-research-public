# R2623 — One full-conductor Robert unit for all first wild class lengths and its sharp height exponent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-full-conductor-robert-unit-for-all-first-wild-class-lengths-and-its-sharp-height-exponent.md)。以下保留全部证明正文。

# One full-conductor Robert unit for all first wild class lengths and its sharp height exponent

Use $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, a good split prime $\ell\ge7$, a CM prime $\lambda\mid\ell$, and the old division field $M=K(A[\lambda])$. Write $H=\operatorname{Gal}(M/K)=\mathbf F_\ell^\times$, with residual character $\theta$ given by its action on the line. Let $p\ne\ell$ be a large split prime, $D/K$ the first anticyclotomic layer of degree $p$, $C=\operatorname{Gal}(D/K)$ and $B=MD$. Put $\mathfrak b=\operatorname{cond}(M/K)$ and $\mathfrak f=\mathfrak b(p^2)$. Write $H_{\mathfrak f}$ for the ray class field. Fix the one smoothing $\mathfrak a=(11)$ and define the actual unit
$$
 u=N_{H_{\mathfrak f}/B}\Psi(1;\mathfrak f,\mathfrak a^{-1}\mathfrak f)
                 \ \in\mathcal O_B^\times .
$$
Here $\Psi$ is Robert's normalization in [Oukhaba and Viguié, Section 4](https://doi.org/10.4153/CMB-2011-173-1). The modulus has at least two prime factors and is prime to $(11)$.

For every nontrivial character $\eta$ of $C$, take the unramified $\ell$-adic character component $\nu$ of $\widetilde\theta\eta$, where $\widetilde\theta$ is the Teichmüller lift. Write $R_\nu=e_\nu\mathbf Z_\ell[H\times C]$ and $U=\mathcal O_B^\times$. In additive tensor notation,
$$
 \operatorname{length}_{R_\nu}
   \frac{e_\nu(\mathbf Z_\ell\otimes U)}{R_\nu e_\nu u}
  =\operatorname{length}_{R_\nu} e_\nu
                               (\mathbf Z_\ell\otimes\operatorname{Cl}(B)).
                                                               \tag{1}
$$
In particular, for a generator $\sigma$ of $C$ and centered integer representatives $a_h$ of $\theta(h)^{-1}$, put $P=(\sigma-1)\sum_{h\in H}a_hh$. Then the **one unit** $u^P$ and its conjugates generate the whole residual space in the [simultaneous supersingular test](../notes/2026-12-12-seventh-powers-of-robert-units-and-independent-supersingular-reduction-tests-for-the-original-first-wild-orbits.md). Under the first-layer class implication (in particular for fixed $\ell$ and all sufficiently large $p>\ell$), a reduction at one place above an admissible $t$ which is not an $\ell$th power proves central nonvanishing of the original first pure wild orbit. First wild vanishing then forces $u^P$ to be an $\ell$th power of a global unit of $B$.

The raw norm has $h(u)\ll p\log p$ for the absolute logarithmic Weil height, with constant independent of the split exterior prime $\ell$. For fixed $\ell$ and every $\epsilon>0$ the actual sizes of both units satisfy
$$
       p^{1-\epsilon}\ll_{\ell,\epsilon} h(u),\ h(u^P)
          \ll_\ell p\log p .                                      \tag{2}
$$
Thus the integral generator of all these components has precisely height exponent one in the study prime.

## Generation at the minimal common conductor

The old inertia at $\lambda$ gives the full group $H$ and the line is unramified at $\bar\lambda$. Every character in (1) has conductor $\mathfrak f$. Its old restriction is faithful on $H$, its study restriction is nontrivial on $C$, and the two conductors are coprime. In particular both factors of $(p^2)$ occur. A modulus $\mathfrak m$ not divisible by $\mathfrak f$ contributes from a ray subfield through which the chosen character cannot factor and has zero $\nu$-projection. For every multiple of $\mathfrak f$ the ray field contains $B$. The exact Robert norm relation, applied one prime at a time down to $\mathfrak f$, writes these contributions as integral group-ring multiples of the corresponding full-conductor unit with the same smoothing. The roots-of-unity stabilizers occurring in this relation are one along these descents, since $\mu(K)$ injects modulo $\mathfrak f$. Different Rubin generators also have factors $\tau-1$ with $\tau\in H\times C$; one can take $\tau=\sigma$, for which this factor is an $R_\nu$-unit.

At conductor $\mathfrak f$, the smoothed elements for any two auxiliary ideals $\mathfrak a,\mathfrak d$ satisfy the exchange relation modulo roots of unity
$$
 (N\mathfrak a-\mathrm{Fr}_{\mathfrak a})u(\mathfrak d)
      =(N\mathfrak d-\mathrm{Fr}_{\mathfrak d})u(\mathfrak a)
$$
in additive notation. This follows at once by raising the two Robert elements to $|\mu(H_{\mathfrak f})|$ and applying their common Stark-unit formula in Section 4 of the cited paper. Roots of unity in $B$ have order prime to $\ell$ since $B$ is unramified at $\bar\lambda$. At the inert rational prime $11$, Frobenius over $K$ acts by $[-11]$ on the CM line: the rational good-reduction Frobenius has trace zero and its square is $[-11]$. Its angular image is trivial since $D/K$ is anticyclotomic of odd degree. Consequently $N(11)-\widetilde\theta\eta(\mathrm{Fr}_{(11)})$ reduces to $121+11$ at $\ell$, a unit at every good split $\ell\ge7$. This proves that the entire elliptic-unit lattice in every indicated component is generated by $e_\nu u$. Rubin's componentwise Gras theorem and the rank-one unit lattice, as in the cited supersingular test, prove (1). The operator $P$ modulo $\ell$ kills the other old characters and the angular trivial character, and is invertible on every desired component. This proves the assertion about the single global unit.

## Absolute height after the rational scalar norm

Work on a fixed $j=0$ CM elliptic curve $E$ with lattice homothetic to $\mathcal O_K$. The twelfth power of the smoothed Robert function is the normalized elliptic function $F=\Theta_{E,(11)}$ in the uniformization, up to the harmless choice of a twelfth root for Robert's normalization. See the [comparison of the normalizations, Section 2.1](https://www.math.lmu.de/~bley/ImagSolRank2.pdf) and [Rubin, Lemma 7.5 and Theorem 7.6](https://swc-math.github.io/notes/files/99RubinCM.pdf). The CRT decomposes a primitive $\mathfrak f$-mark as $S+T$ with $S$ primitive of order ideal $\mathfrak b$, and $T$ a generator of $E[(p^2)]$ as an $\mathcal O_K$-module. CM reciprocity acts on the values through the ray units modulo the diagonal group $\mu_6$. The subgroup with identity old coordinate and equal rational scalar at the two study factors is a copy of $(\mathbf Z/p^2)^\times$ in $\operatorname{Gal}(H_{\mathfrak f}/B)$. The injection uses the faithful reduction of $\mu_6$ at $\lambda$. It fixes $M$, and rational scalars are killed by the ring class quotient. After grouping by this subgroup the norm of the twelfth power is a product of $O(p)$ factors of the form
$$
 \prod_{v\in J\setminus pJ}F(S+v)
    =\frac{(N_{\phi_J}F)(\phi_J S)}
           {(N_{\phi_{pJ}}F)(\phi_{pJ} S)},\qquad J=\langle T\rangle_{\mathbf Z}.
                                                               \tag{3}
$$
For the count, the ordinary residual CM character has conductor $\mathfrak b\mid\mathfrak b_0\lambda$ for a fixed old modulus $\mathfrak b_0$: away from $\ell$ use the conductor of the fixed CM Hecke character, and at $\lambda$ the residual inertia is tame. Thus the old ray unit group has order $O(\ell-1)$ whereas $[M:K]=\ell-1$. There are $[p(p-1)]^2$ study ray units before passing to $D$, which has degree $p$. Dividing also by the size $p(p-1)$ of the scalar subgroup leaves $O(p)$, uniformly in $\ell$. The exact fixed mark $S$ may change between the factors in (3).

Each of the two function norms in (3) evaluated at the indicated torsion point has height $O(1+\log p)$ uniformly in $S,J,\ell$. Here are details covering the normalization constant. On a Legendre model of $E/J$ of parameter $b$, take $g=\Psi_{11}(x,b)^{-12}$ with $\Psi_{11}$ the ordinary eleventh division polynomial. Its divisor is the pushforward of the divisor of $F$, since the isogeny is prime to $11$. Write $N_{\phi_J}F=cg$. The multiplication-by-five norm fixes $F$ by Rubin's distribution relation. Norms commute in the isogeny square, so $N_{[5]}g=c_5g$ gives $c^{24}c_5=1$. Evaluating this last function norm on a point of any fixed order prime to $5\cdot11$, greater than one, bounds $h(c_5)$ by $O(1+h(b))$. Indeed every torsion $x$-coordinate on the Legendre model has height $O(1+h(b))$, by the degree-four duplication formula, its resultant bound, and telescoping along the finite doubling orbit. The same bound applies to $g(\phi_JS)$, since the order at $\lambda$ excludes its divisor. The fixed rational map $b\mapsto j$ gives $h(b)\ll1+h(j(E/J))$. Finally [Pazuki, Theorem 1.1](https://arxiv.org/abs/1611.01094) gives $h(j(E/J))\ll1+\log |J|$ for the isogeny from the fixed curve. This proof also applies with $pJ$ and accounts for each constant of (3). Summing over the $O(p)$ factors and dividing the height by twelve proves the uniform upper bound. For $u^P$ the coefficient cost is fixed once $\ell$ is fixed.

## The primitive Fourier coefficient gives the lower exponent

Fix $\ell$. Choose a complex realization $\xi=\widetilde\theta\eta$ with $|\eta(\sigma)-1|\ge1$. The logarithmic Fourier coefficient of the literal norm $u$ is, up to the fixed convention for the squared complex absolute value,
$$
 \left|\sum_{g\in H\times C}\xi(g)\log|g(u)|\right|
    \asymp |121-\xi^{\pm1}(\mathrm{Fr}_{(11)})|
                    \,|L'_{\mathfrak f}(0,\xi^{\pm1})|.            \tag{4}
$$
Use the Stark logarithm formula and the smoothed-power relation above: the factor $|\mu(H_{\mathfrak f})|$ cancels exactly, and the norm sums all ray characters in the one inflated character calculation. The sign on the character depends only on the Fourier convention. The chosen character is primitive and nonreal. The Hecke functional equation changes the last absolute value into a fixed positive constant times $\sqrt{N\mathfrak f}\,|L(1,\xi^{\mp1})|$. In (4) for $u^P$ one gains in absolute value the factor $|\eta(\sigma)-1|\cdot|\sum_h a_h\widetilde\theta(h)^{\pm1}|$, taking the Fourier coefficient in the orientation that uses the positive exponent in the latter sum. This sum is nonzero: its reduction in the distinguished $\ell$-adic embedding is $|H|$. Its absolute value is bounded below solely in terms of $\ell$.

For completeness, with $q=N\mathfrak f$ and every $\delta>0$, $|L(1,\xi)|\gg_{\delta,K}q^{-\delta}$ uniformly here. Standard convexity in a sufficiently thin strip around $1$, followed by Cauchy's formula, bounds $|L'(s,\xi)|$ and $|L(s,\xi^2)|$ by $O_{\epsilon,K}(q^\epsilon)$ for $1\le s\le 2$, for every $\epsilon>0$. The square is nonprincipal because $\eta$ has odd prime order. Removing imprimitive Euler factors costs $q^{o(1)}$. At $\sigma_0=1+q^{-\delta}$, positivity of $3+4\cos x+\cos(2x)$ in the Euler product gives
$$
 \zeta_K(\sigma_0)^3 |L(\sigma_0,\xi)|^4 |L(\sigma_0,\xi^2)|
       \ge 1
$$
using the common imprimitive Euler factors for the two character terms. Hence $|L(\sigma_0,\xi)|\gg q^{-(3\delta+\epsilon)/4}$, while moving to $1$ costs $O(q^{-\delta+\epsilon})$. Taking $\epsilon<\delta/5$ gives the claimed weaker lower bound.

For any unit $v\in B$, $\sum_{g\in H\times C}|\log|g(v)||=2[B:K]h(v)$ at the chosen complex place of $K$: the complex conjugates give the same absolute values, and the sum of their logarithms is zero. Apply this to (4). Here $\sqrt{N\mathfrak f}\asymp_\ell p^2$ and $[B:K]=(\ell-1)p$. Absorbing the arbitrary small exponent in the $L$-bound proves (2). The lower exponent explains the height cost of the final tame norm even though its individual scalar factors have logarithmic height. It leaves open whether the single projected unit is a nonpower for infinitely many study primes.

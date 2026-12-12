# The full rational height in the branch with a cubic ramified at two, three and the original prime

Use the notation and hypotheses of [the archimedean bound](R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p.md). In particular the actual binary sign is $\chi_{-3}$, $J=1728(1-u^2)$, the chosen fixed direction $\kappa=[u\pm1]$ ramifies at $2,3,p$, and $C$ is its squarefree conductor away from $6p$. Let $p$ be a sufficiently large exceptional prime.

**Theorem (proved).** For each fixed $\delta,\epsilon>0$, if $C\le p^{1-\delta}$, then
$$
       \log\operatorname{den}(J)\ll_{\delta,\epsilon}p^{1+\epsilon}C,
              \qquad 1+h(J)\ll_{\delta,\epsilon}p^{1+\epsilon}C .     \tag{1}
$$
In particular for every $\epsilon>0$ one has $C>p^{1/3-\epsilon}$ for all sufficiently large $p$ in this branch, with no condition on the denominator. The matrix divisibility in §1 is stronger than the use of its trace in (1).

## 1. Every low frequency at every pole

Put $c=3^{a-1}C$ with $a=1$ or $2$ the ring exponent at three. For $0<\gamma<\delta/4$ set $Y=p^{-\gamma}\sqrt{p/c}$. Let $l$ be any pole of $J$. The local conditions of [the small-level theorem, §1](R2119-fixed-small-signs-and-the-shared-ternary-quotient.md) give $l\ge2p-1$ and $p\mid-v_l(J)$. Also $v_l(J)=2v_l(u)<0$ and $l>C$, so $3\mid v_l(u\pm1)=v_l(u)$. Thus in the Tate chart $x=q_E^{1/(6p)}$,
$$
                       v_l(x)=s_l=-v_l(J)/(6p)\ge1.
$$

Write $T=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$, $S=(T^\vee)^{12}$. For each
$$
                  1\le r\le Y/20,\qquad r\equiv1\bmod30,
$$
use the orientation of $\kappa$ seen on the ternary unipotent line of frequency $r$ at this chart. It is the same for all these $r$ since $r\equiv1\bmod3$. As in the archimedean theorem, let $\eta$ denote this oriented local cubic at $p$, take $\lambda\in S$ and put $\nu=\eta\lambda^e$ with the fixed sign $e\in\{\pm1\}$ supplied by the local comparison. Require $\operatorname{ord}\nu>4$. Changing the identification of the residue torus can invert the parameters. Use the normalized torus of [the coupled Fourier theorem](R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime.md), so the physical additive frequency on $V_\nu$ is $a_l r$ for some $a_l\in\mathbf F_p^\times$ independent of $r,\lambda$. Indeed the upper triangular conjugation there only rescales the unipotent parameter, and the eigenvalue of translation in the chart is raised to the $r$th power at index $r$.

Let $u_{a_lr}$ be the projector to that additive line, $e_\lambda$ the projector to the geometric torus weight, in the action on differentials. Choose the character convention on the point average accordingly, using inverse characters in its coefficients. In an integral model at the chosen place over $l$ we have the entrywise assertion
$$
                   u_{a_lr} e_\lambda\equiv0\bmod l^{rs_l}.           \tag{2}
$$
The modulus means valuation at least $rs_l$ with $v_l(l)=1$. In particular it gives that lower bound on the trace $b_\lambda(a_lr)$ in the coupled Fourier theorem. If the $\lambda$-line is absent the assertion is automatic.

Here are details of the point and coefficient argument. On the full projective marking the image over $F=\mathbf Q(\sqrt{-3})$ is contained in the product of the binary rotation group, the ternary alternating group and $T$. The low character is the product of the binary cubic and the character of the ternary three partitions, with their chosen powers, by [the Cardano calculation](R2119-the-two-fixed-cardano-directions-and-their-individual-conductor-bounds.md). Use the product character projector $P$ for these low weights and $\lambda$. The ternary character factors through the quotient by the Klein four group. Thus on the actual orbit the character in the average is precisely $\vartheta=\kappa\psi_\lambda$ or its inverse, with local pair at $p$ as specified. On a full marking based at the actual point the map from the group ring to Abel images, using all translates of the marking and subtracting a cusp on the same component, is equivariant up to cuspidal torsion for left multiplication by the actual Galois group. This follows by acting on the marked basis and then changing it by the indexing matrix on the right. Applying $P$ therefore gives that character in the rationalized Mordell–Weil space after adjoining its values. Cusp differences are torsion by Manin–Drinfeld. The argument applies on each indicated Hecke factor as in [the finite marking calculation](R2119-integrality-from-the-actual-ternary-artin-quotient.md). More explicitly one can compose with every right marking translate of the split-diagonal morphism to $X_0((6p)^2)$ followed by the projection to the newform system and its old copies. These morphisms are defined over $\mathbf Q$ on the full marking and their differential pullbacks span the selected finite type, by the nonzero primitive coefficient and irreducibility. For the inverse character the vanishing is the same by conjugation over $\mathbf Q$ of the marking field, since $\vartheta$ is anticyclotomic.

Take the map $w\mapsto\omega(w)$ of [the isolated coefficient theorem, §§2–3](R2119-integral-toric-differentials-with-a-prescribed-isolated-fourier-coefficient.md) with its integral vector model. The sum defining it uses only non-CM systems with the required character vanishing. Hence the formal integral of $P\omega(w)$ from the cusp to the point is zero for every $w$, by the abelian logarithm applied to the preceding character projection. This holds after any extension needed for the coefficient values: it is an equality of linear combinations of logarithms of points, followed by extension of scalars. No integral projection to a separate characteristic-zero system is required.

For integral $w$ the coefficients of $P\omega(w)$ are integral at $l$ since the group orders are units there. The only possible nonzero coefficient below $2r$ is
$$
                         \mathcal L_r(Pw)
$$
by (3) of the isolated coefficient theorem. All terms of index $j\ge2r$ in its primitive have valuation at least $2rs_l$, since $2r<l-1$, and $j-v_l(j)\ge l-1$ when $j\ge l$. Therefore $v_l(\mathcal L_r(Pw))\ge rs_l$. This primitive functional is a tensor of the three translated primitive unipotent functionals. At three the chosen weight is the very line of that frequency. At two the standard type on the three letters has the nontrivial unipotent functional given by a difference of coordinates, whose value on either nontrivial cubic vector is a unit. Thus the two low inputs may be fixed to make their product a unit, leaving arbitrary integral inputs at $p$. The primitive functional on the $p$-type is a generator of the dual of the rank-one unipotent summand, extended by the additive projector. This proves (2).

## 2. One algebraic norm

For a fixed normalization of the cubic and the torus set
$$
          D(a)=p(p+1)\sum_{\lambda\in S,\ \operatorname{ord}(\eta\lambda^e)>4}
                              b_\lambda(a).
$$
This is an algebraic integer in $\mathbf Q(\zeta_p,\zeta_3)$. Indeed the character formula clears the denominators, and every automorphism fixing those two roots permutes the summands. The coupled Fourier theorem gives $0<|D(a)|\ll p^2$ for every archimedean conjugate and sufficiently large $p$. Varying $a$ corresponds to the different embeddings on $\zeta_p$ even if some of the values coincide. Inverting $\eta$ corresponds to the automorphism inverting $\zeta_3$ and fixing $\zeta_p$: one may extend it to the full field of values and reindex the powers of $\lambda$. Allow both choices of $e$ by using the product of the two nonzero integer norms.

At a given pole use a single place over $l$ and the same primitive roots throughout §1. The indices $r$ give distinct embeddings on $\zeta_p$ since $Y<p$, and each contributes at least $rs_l$ in the norm by (2). Every other factor is integral. As the sum of these $r$ is $\gg Y^2$, we obtain
$$
                 Y^2\sum_{l\ {\rm pole}}s_l\log l\ll p\log(2p).
$$
Consequently $\log\operatorname{den}(J)\ll p^2\log(2p)/Y^2$, proving the first assertion of (1) on taking $\gamma$ sufficiently small.

## 3. Full height

With $H=1+h(J)$ and $H_\infty=1+\log^+|J|$, the denominator bound and the archimedean theorem, first used with arbitrarily small exponents in terms of $\delta$, imply $H=o(p^2)$. Now [R2065 (1), (10)–(11)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) with $F$ of class number one gives
$$
                   H\gg p^{4/3},\qquad H_\infty\ll H^2/p^2=o(H).
$$
Since $H=H_\infty+\log\operatorname{den}(J)$, the first bound of (1) gives the second, and the lower bound excludes $C\le p^{1/3-\epsilon}$ by choosing a smaller exponent in (1). This does not claim that (2) is impossible at an individual prime.

# R2987 — One Eisenstein CM denominator identifies the genuine wild table with the actual Heegner point quotient up to its original augmentation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-eisenstein-cm-denominator-identifies-the-genuine-wild-table-with-the-actual-heegner-point-quotient-up-to-its-original-augmentation.md)。以下保留全部证明正文。

# One Eisenstein CM denominator identifies the genuine wild table with the actual Heegner point quotient up to its original augmentation

Let $K=\mathbf Q(\sqrt{-3})$, and let $A,B,C$ have coefficients $225,2025,25$ respectively. Use $g=\theta(\Omega)$ with $\Omega$ cutting out $K(\sqrt[3]3)$, and write $e=\theta(1)$ for the holomorphic weight-one Eisenstein series of nebentypus $\varepsilon_K$, normalized with first Fourier coefficient one. At a good split $q$, project the first strictly descending CM stratum to its quotient $\Delta$ of prime order $p>3$ dividing $q-1$. Use the fixed real-sign old $\mu_B$-test for $g$, and a fixed real-sign $\mu_C$-test for $e$ constructed below. Write $B_1,C_1$ for the respective **undepleted** first-stratum group sums. The label is the first-edge torus direction in each case, using a real descending edge as origin. Both traces use the weight-one Hecke normalization. Assume $p$ is sufficiently large and $p\nmid\#B(\mathbf F_q)\#C(\mathbf F_q)$.

Let $U=\Theta U'$ be [the actual two-source point quotient on $B$](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md). Write $Z=a[\omega]\Theta\in K[\Delta]$ for its real normalization, with the compatible translate and fixed scalar in [the real point quotient](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md). In particular $Z$ has its natural zero augmentation.

There are a fixed $v\in\{1,\sqrt{-3}\}$, a fixed $d\in\mathbf Q_{>0}$, and for each orbit a sign $\epsilon$ independent of its character, such that
$$
                 v\,B_1/C_1=\epsilon\,d\, Z
                         \qquad\text{in }K[\Delta].                         \tag{1}
$$
In the chosen local CM realizations $C_1$ is a unit at the order prime $p$. The quotient on the left, although initially formed with CM values in a larger algebraic field, descends coefficient by coefficient to $K$.

There is a resulting identity for the genuine wild logarithmic derivative. Additionally take $p$ split in $K$ and $\Omega((z_q))\ne1$ for $q=(z_q)(\bar z_q)$. Let $F_3'(0)$ be the original fully labelled third-stratum first derivative for the $\mu_B$ test, $h_p$ the original wild first reading, and $a'_q$ the nonzero good Hecke logarithm of [the two-conductor comparison](../notes/2026-12-13-a-two-conductor-algebraicity-test-for-the-original-wild-derivative-in-the-fully-labelled-third-cm-layer.md). Let $\mathcal E_B$ be the horizontal Euler deletion at $p$ on $B_1$, specified below, and $\mathcal N=\sum_{\delta\in\Delta}[\delta]$. Then
$$
  \frac{vF_3'(0)}{-2a'_q\mathcal E_BC_1}
      =\epsilon dZ-
        \frac{v(q-1)}{2q p\,\operatorname{aug}(\mathcal E_BC_1)}
                 \frac{h_p}{a'_q}\,\mathcal N.                            \tag{2}
$$
The identity holds over the local coefficient field whenever the denominator is invertible. Its factors $\mathcal E_B,C_1$ are integral units outside an exceptional set of at most $O(\sqrt X)$ split study primes up to $X$, uniformly in $q$ subject to the stated regularity. If also $a'_q$ is a unit the entire quotient is integral. The unique term supported at the trivial Fourier character is displayed with its coefficient.

## A single toric $L$-value from the weight-one Eisenstein series

Use the unitary realization $1\boxplus\varepsilon_K$ of $e$ and the CM Hecke character $\mu_C$ with the matching archimedean type. A toric character $\mu_C\chi$ of angular conductor $q$ has the required central restriction. The toric integral of the Eisenstein series unfolds into one Tate integral for $\mu_C\chi$ at $s=1/2$. In detail, the rational Borel cosets are rational lines in $K$; $K^\times$ acts transitively on them with stabilizer $\mathbf Q^\times$. Unfold first in a half-plane of absolute convergence in the normalized induction parameter, using a Schwartz section in the standard two-dimensional representation. The center integration in the section and the remaining torus variable combine into the ideles of $K$. The determinant of the CM torus is its norm and $\varepsilon_K\circ N_{K/\mathbf Q}=1$. The result, up to the fixed Eisenstein normalization, is the Tate integral of the chosen Schwartz function on $K_{\mathbf A}$ against $\mu_C\chi$ and the norm to the power $s$. Continue to $s=1/2$, where the Eisenstein induction has nontrivial quadratic inducing ratio and is regular. The weight-one Gaussian with its matching linear coordinate at infinity gives a fixed nonzero gamma factor. This is the Hecke torus unfolding; compare [Reznikov, §1.5.1](https://u.math.biu.ac.il/~reznikov/pap/weihai.pdf).

At the finitely many old places choose Schwartz data with nonzero local integral, for example functions on compact multiplicative units with weights inverse to the unit character. The corresponding old vectors are linear combinations of translates of the Eisenstein newvector, by irreducibility of the local principal series. Equivalently one may keep the rational newform fixed and move the old CM test. All unramified data use the standard spherical vector. At the old nonsplit primes the odd-order anticyclotomic $\chi$ is trivial, including on the unramified Frobenius, so all old comparisons are uniform in $\chi$. Since $L(C,1)\ne0$, choose a translated test with nonzero empty integral. Descend a test to $K$ and take a real conjugation sign by the trace-dual-basis argument of [the old rational-line construction](../notes/2026-12-13-a-rational-integer-line-for-the-true-cm-readings-with-one-uniform-denominator-at-all-old-primes.md); the local nonzero factor survives on one such test. Its old CM weights and transported differentials are algebraic.

At the moving split place write $K_q=\mathbf Q_q^2$ in diagonal-torus coordinates. The standard Schwartz lattice translated to a descending neighbor is
$$
                    \{(x,y)\in\mathbf Z_q^2:x\equiv y\bmod q\}
$$
up to torus units and homothety. For the displayed lattice the normalized determinant contributes $\sqrt q$ at the unitary center: translation pulls back the original lattice to an index-$q$ sublattice, so the adelic absolute determinant in the section is $q$. In the primitive local Tate integral the part with $x,y$ both divisible by $q$ is zero by the independent unit-character integrals. The part with both units and the same residue has multiplicative measure $1/(q-1)$ for unit mass one on each factor; the opposite ramified unit characters cancel there. Thus its scalar is $\sqrt q/(q-1)$ up to a phase from the choice of first edge or a fixed unramified normalization of absolute value one. A change of edge by a unit torus translation likewise has absolute value one. The full linear value therefore contributes a fixed normalization times a single $L_K(\psi_C\chi,1)$ in absolute value, with this explicitly common local size and the passage from average to the first-stratum sum. No cuspidal period formula is used for $e$.

## The same local size for the genuine cubic cusp form

For the fixed $g$ with moving test $\mu_B\chi$, base change to $K$ is $\Omega\boxplus\Omega^{-1}$. The two central factors in the [Waldspurger formula](https://www.numdam.org/item/CM_1985__54_2_173_0/) are
$$
                         L_K(\psi_A\chi,1)L_K(\psi_C\chi,1).
$$
Both labels are the same, since it is the toric character which varies. Reversing the common ideal reciprocity convention reverses both labels in all three factors. On the old test the local functional is fixed and nonzero by its construction.

For the normalized spherical matrix coefficient let $\Phi(j)$ denote its value at tree distance $j$, and write $\alpha,\beta$ for the two unitary roots at $q$, with $\alpha\beta=1$ and $a_q=\alpha+\beta$. Double application of the unnormalized adjacency operator gives
$$
                           \Phi(2)=\frac{q a_q^2-q-1}{q(q+1)} .
$$
At a descending neighbor a torus element of nonzero valuation in the ratio of the two coordinates moves the neighbor a distance independent of its unit residue; its integral against the primitive character vanishes. At valuation zero the distance is zero on units congruent to $1$ and two on all other units. The local integral with unit torus mass one is therefore $(1-\Phi(2))/(q-1)$. Multiplication by $L_q(1,\varepsilon_K)L_q(1,\operatorname{ad}g)/\zeta_q(2)$ gives exactly $q/(q-1)^2$. Indeed the two factors $(1-\alpha^2/q)(1-\beta^2/q)$ in $1-\Phi(2)$ cancel the corresponding adjoint factors. The primitive local central $L$-factors are one. This is precisely the absolute square of the Eisenstein scalar. At the other good places both normalized spherical period factors are one. The first-stratum convention relative to the torus average multiplies both linear readings by the same factor: the $q-1$ first edges have equal unit-torus mass and the weight-one edge normalization is the same. The old and archimedean conversions to algebraic CM values are fixed. It follows for every nontrivial $\chi$ that
$$
 \left|\frac{B_1(\chi)}{C_1(\chi)}\right|^2
              =c\,\frac{L_K(\psi_A\chi,1)}{L_K(\psi_C\chi,1)},
                                                                            \tag{3}
$$
with $c>0$ independent of $p,q,\chi$. The denominator central values are nonzero on the stated regular orbits by [the two-source point theorem](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md). The augmentation of $C_1$ is $(2-a_q(C)/q)$ times its nonzero fixed empty CM value, since both spherical roots of $e$ at split $q$ equal one. It is a $p$-unit outside fixed primes: as $q\equiv1\bmod p$, failure would contradict regularity of $C$ at $q$. The finite $p$-group ring is local, so $C_1$ is a unit there. The augmentation of $B_1$ is zero from the original central zero.

## Real edges, descent and the full point quotient

The original and Eisenstein old weighted divisors can each be taken $K$-rational with a fixed complex-conjugation sign, on their respective rational CM base curves. Attach the new edge before the old isogenies. Since complex conjugation exchanges the two horizontal lines at $q$, either of its two eigenlines in the rational $q$-torsion representation is a descending edge fixed under conjugation. Choose one on each base. Conjugation now inverts the torus label and conjugates the character coefficient, so the value of each whole first-stratum table at $\chi$ has a fixed real or purely imaginary sign. Any fixed old Tate-diamond sign is included in this choice. A single $v\in\{1,\sqrt{-3}\}$ makes the ratio real on every character.

For $\sigma\in G_K$ the two translated old divisors are fixed, and on the $q$-torsion of a CM base $\sigma$ acts by a torus scalar. It sends the chosen descending edge to its translate by the torus-unit ratio; the same action on all first edges translates the full table by one label. The representations on the two base curves differ by a sextic-unit twist, by the CM-equivariant isomorphism over a sextic extension of $K$. Their scalar ratios consequently have identical images in $\Delta$ for $p>3$. Thus both tables have the same label translation under $\sigma$, and their quotient belongs to $K[\Delta]$. This argument uses values of undepleted finite-level forms and the algebraically transported differentials.

The real normalization $Z$ of the actual point quotient has a fixed multiple of the same right side of (3) for its square, by [the real point comparison](../notes/2026-12-13-simultaneous-avoidance-of-two-prescribed-residues-by-the-actual-heegner-point-quotient-on-common-empty-conductor-components.md) and the preceding point theorem. The latter applies on every regular prime-order orbit, even when its primitive numerator vanishes. Thus the square of $vB_1(\chi)/C_1(\chi)$ is a fixed positive multiple of $Z(\chi)^2$. The primitive factor of $K[\Delta]$ is the single field $K(\mu_p)$, so on each nonzero orbit one choice of sign suffices for all characters. The fixed positive square root of the multiplier belongs to $\mathbf Q$: there are nonzero comparison orbits for at least two distinct order primes by [the joint central nonvanishing](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md); it belongs to both corresponding $K(\mu_p)$, hence to their intersection $K$, and is real. On a vanishing primitive orbit both sides vanish. At augmentation both sides are zero, the point quotient by its defining norm relation. This proves (1).

## Reinstating the true study-prime deletion and derivative

Write $(\pi)$ for the Lie prime above the split study prime $p$, and $\alpha_p,\beta_p$ for the roots of $g$ there. The horizontal $V_p$ quotient before the old and $q$ isogenies acts on the labelled toric sum as $u_\pi[\tau_\pi]/\bar\pi$, where $u_\pi\in\mu_6$ is the old toric unit and $\tau_\pi\in\Delta$ is the induced translation on first-edge labels (use this action to define its reciprocal convention). The ideal kernel of $[\pi]$ is defined over $K$; no generator of the $p$-torsion is required. Therefore the first-layer constant of the wild family is $\mathcal E_B B_1$, where
$$
         \mathcal E_B=
           (1-\alpha_p u_\pi[\tau_\pi]/\bar\pi)
           (1-\beta_p u_\pi[\tau_\pi]/\bar\pi).
$$
Its characteristic-zero factors are invertible by the complex absolute values of the roots. At augmentation a nonunit factor forces $p$ to be the norm of a trace-one integer of $K$, by the argument in [the two-conductor comparison](../notes/2026-12-13-a-two-conductor-algebraicity-test-for-the-original-wild-derivative-in-the-fully-labelled-third-cm-layer.md). This accounts for at most $O(\sqrt X)$ exceptions through $X$.

Finally the fully labelled third-layer identity is
$$
           F_3'(0)=-2a'_q\mathcal E_B B_1+\frac{q-1}{qp}\,h_p\mathcal N .
$$
Divide by the indicated reference and use $\mathcal N u=\operatorname{aug}(u)\mathcal N$. Equation (1) gives (2), including its sign. Thus the coefficients off the common norm correction are those of the actual point quotient, with one rational scale after the fixed old phase. The relative point-index estimates on primitive characters leave exactly the displayed original augmentation to be determined.

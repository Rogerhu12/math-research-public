# R3995 — A nonzero transverse logarithm after actual study-unit deletion through the full native Mellin line and two independent shell depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-nonzero-transverse-logarithm-after-actual-study-unit-deletion-through-the-full-native-mellin-line-and-two-independent-shell-depths.md)。以下保留全部证明正文。

# A nonzero transverse logarithm after actual study-unit deletion through the full native Mellin line and two independent shell depths

Keep the unshifted source $G(P)=\sum_U a_U E_1^*(P+U)$ on $E:y^2=x^3+225$, with its genuine old primitive $90$-torsion translation row. Let $\pi$ be the connected ordinary generator, $h=\bar\pi$, $e=p-1$, $m=ep^{b-1}$, $b\ge2$. Use the [primitive shell and its Frobenius-normalized Coleman functions](../notes/2026-12-14-a-frobenius-normalized-coleman-connection-for-the-primitive-division-shells-and-exact-unit-deletion-of-the-entire-high-frobenius-remainder.md) $X_b=f_b/f_{b-1}$, $L_b=D\log X_b/m$, $DF=x$, $DJ=F$. Fix the old reference $U_*=(0,15)$.

On the origin formal group consider the analytic deformation
$$
     H_b(k,P)=\sum_U a_U L_b(P+U)
               \left(\frac{X_b(P+U)}{X_b(U_*)}\right)^k,
               \qquad k\in\mathbf Z_p.                                  \tag{1}
$$
The ratios are one modulo $p$ in the integral formal series ring. Indeed each $f_j$ reduces to a nonzero constant on the good affine tube, by division composition from $f_1$; the entire origin disc translated by $U$ lies there. Hence the logarithm and exponential giving (1) converge in the bounded-series norm, uniformly for $k\in\mathbf Z_p$. Take the physically marked ordinary Amice measure of $H_b(k,P)$ at $P=O$, restrict it to $\mathbf Z_p^\times$, and take its trivial tame Mellin transform with wild variable $s$. Denote the result by $\mathscr H_b(k,s)$, using $s=0$ for unit mass. By the linked exact unit-deletion formula, $\mathscr H_b(0,s)$ is the negative of the complete original native Mellin function, to every order. For all sufficiently large ordinary primes the following holds:
$$
                           \partial_k\mathscr H_b(0,0)
                                \text{ is transcendental over }
                                \overline{\mathbf Q}.                    \tag{2}
$$
This includes the actual removal of the study nonunits before taking the derivative. The [older fixed-conductor simple zero](../notes/2026-12-13-the-fixed-old-fermat-term-of-the-original-four-digit-formula-is-transcendental-and-the-complete-division-polynomial-convolution-has-a-simple-zero.md) concerns the complete positive-weight convolution and its old conductor-$90$ term.

## The new primitive component after deletion

For any formal function $A(P)$ regular on a marked disc, the unit mass of its local Amice measure at the center is
$$
          A(0)-\frac1p\sum_{T\in E[\pi]}A(T).
$$
This follows by the finite Fourier projector onto $p\mathbf Z_p$. Apply it to the $k$ derivative of (1). The contribution from the nonzero $T$ has, up to the nonzero factor $-1/p$, the algebraic logarithmic tensor
$$
        \sum_{U,\,T\ne O} a_U L_b(U+T)
                   \otimes \frac{X_b(U+T)}{X_b(U_*)} .                 \tag{3}
$$
Tensor notation means the multiplicative values modulo torsion with rational scalars, extended to $\overline{\mathbf Q}$ on the coefficient side. All these values are units at the study place. The remaining terms are old and are fixed on their multiplicative side by Galois over the old torsion field. The labels $P=U+T$ in (3) are precisely the primitive $(90\pi)$-division labels.

In the complex marks, the algebraic coefficient on a primitive label has the form
$$
                   a_U L_b(U+T)=a_U\big(-E_1^*(U+T)+c_{b,U}\big).
$$
This is the sigma logarithmic derivative of $X_b$; both $[\pi^{b-1}]T$ and $[\pi^b]T$ are zero. The number $c_{b,U}$ depends only on the old component. The absolute logarithm of the multiplicative factor equals
$$
               -m\log|s_{U+T}|+d_{b,U},
$$
with the same independence from $T$ in the second term. Here $s_P$ is the old reduced sigma expression evaluated at the indicated torsion point. This identity follows directly from the sigma quotient; the exponential quadratic factors cancel since $|\pi^j|^2=p^j$.

The coefficient row has a nonzero multiplicative Fourier component at a primitive character of the full ideal $(90\pi)$. We give details because it is the extra study conductor which survives deletion. Normalize the hexagonal lattice to $\mathcal O_K$. At $P_0=1/(90\pi)$ the principal part of $E_1^*$ has absolute value $90\sqrt p$. For each of the three old primes dividing $90$, choose a residue-unit multiplier in its final conductor-reduction kernel, trivial at the other old factors and at $\pi$, which moves $P_0$ nontrivially. Such multipliers exist also at the exponent-one factors, whose residue fields have more than two elements. Each resulting displacement belongs to a fixed old torsion subgroup. All nonempty subset sums are nonzero because the three displacements have coprime rational primary orders $2,3,5$. They therefore stay a fixed positive distance from the lattice, uniformly in the allowed choices.

Finally choose a nonidentity multiplier supported at $\pi$. One may choose its displacement in $E[\pi]$ away from small neighborhoods of the negatives of all eight old subset sums. Indeed this division grid has mesh $O(p^{-1/2})$ on the fixed complex torus, while the complement of the eight sufficiently small discs has nonempty interior. Only the identity and one nonunit multiplier are forbidden when parametrizing displacements on the primitive $\pi$-label. The finite choices of old subset sums permit a uniform bound. For multipliers supported at different local factors the cross products of their increments vanish modulo $90\pi$, so at $P_0$ the joint differences involve the actual subset sums of the displacements. The $\pi$ difference kills $a_U c_{b,U}$ identically. The fifteen moved $E_1^*$ values are uniformly bounded, whereas the remaining value grows as $\sqrt p$. The $|a_U|$ are equal. Hence the four differences do not annihilate the coefficient row. Any surviving Fourier component is primitive at each of the four local factors. The row is invariant under the global six units, because $a_{\epsilon U}=\epsilon a_U$ and $L_b(\epsilon P)=\epsilon^{-1}L_b(P)$.

At every primitive character of this full conductor, the Green function row $\log|s_P|$ has a nonzero coefficient. The proof is the finite Gauss transform of the fixed torus Green function: the primitive finite transform vanishes on nonunits and gives a nonzero Gauss factor times a Hecke $L(1,\chi)$ on the units. Nonvanishing is the usual abelian ray-class nonvanishing at one. This is the same Green argument as in the linked fixed-conductor proof, now applied to $(90\pi)$. The CM image times $\mu_6$ surjects on residue units: the Frobenius of an old-coprime principal ideal has the indicated generator up to a six-unit, and every invertible residue has an ideal representative prime to $90\pi$. Since $X_b$ is defined over $K$, its actual Galois conjugates give the necessary multiplicative translates of the logarithmic row, up to the common reference constant. Alternatively one can use the canonical reduced-sigma ratios modulo roots of unity. All old terms and reference constants have zero projection at a character primitive at $\pi$.

If the full tensor for $\partial_k\mathscr H_b(0,0)$ were zero, pairing its multiplicative side with the archimedean logarithm after every Galois action would annihilate the correlations at this full primitive Fourier support. The two nonzero coefficients just proved contradict this. The same argument shows the full tensor is independent of the span of tensors supported on old numbers. Applying the logarithm at the study place is injective after algebraic scalar extension on any such finite-dimensional rational multiplicative space of algebraic units modulo torsion, by the $p$-adic Baker–Brumer theorem. Independence from algebraic constants follows from the $p$-adic analytic subgroup theorem as in the linked fixed-conductor proof. This proves (2).

## Variation with depth on the old split progression

Suppose $[\pi]$ fixes the original old marks, including $U_*$. Write $S_b=m^{-1}\partial_k\mathscr H_b(0,0)$. Then
$$
                   S_b=S_\infty+h^{\,1-b}S_{\rm old},\qquad
            S_{\rm old}=-\frac{\pi-1}{p}
                          \sum_U a_U E_1^*(U)\log W_U .                  \tag{4}
$$
Here $S_\infty$ denotes the constant coefficient in this affine formula; no limit of $h^{1-b}$ is asserted. To see this, write $\mathcal D A(U)=A(U)-p^{-1}\sum_{T\in E[\pi]}A(U+T)$. The exact formulas for $L_b$ and $\log X_b/m$ at $U+T$ give
$$
    L_b(U+T)=F(U+T)+h^{1-b}\frac{\pi-1}{e}E_1^*(U),\qquad
    m^{-1}\log\frac{X_b(U+T)}{X_b(U_*)}=J(U+T)-J(U_*).
$$
In the latter equality the remaining Frobenius term vanishes because $(\log f_1)/e-J=(J-J\circ\Phi)/e$ is zero at a fixed old point. Thus $S_\infty=\sum_U a_U\mathcal D(F(J-J(U_*)))(U)$. The translated sum of $J$ over $E[\pi]$ differs from $J\circ\Phi$ by a constant. In fact $\sum_T F(P+T)=\pi F(\Phi P)$ by differentiating, the distribution of $x$ up to its constant, or directly from the same $E_1^*$ distribution at torsion and Coleman continuation. More explicitly $\sum_T x(P+T)=\pi^2 x(\Phi P)$ here: the possible constant is zero by the cube-root rotation. Hence the difference in the corresponding $F$ identity is a constant too and vanishes by oddness; $F$ is odd by its Frobenius normalization. Differentiating the $J$ identity now gives zero. It follows that $\mathcal D J(U)=(1-p^{-1})J(U)+\text{constant}$ at the fixed old points. Since $\sum a_U E_1^*(U)=0$ and $J(U)-J(U_*)=-\log W_U$, this gives (4).

On the further fixed splitting progression for the old reduced-sigma field, $S_{\rm old}$ is nonzero by the fixed-conductor Brumer theorem in the linked proof. The primitive $(90\pi)$ component just proved implies $S_\infty$ and $S_{\rm old}$ are linearly independent over $\overline{\mathbf Q}$. Since $h$ has infinite order, the actual transverse derivatives from any two distinct depths are themselves algebraically linearly independent in the sense of linear forms. Their vertical restrictions at $k=0$ still agree identically with the same native Mellin function. These transverse derivatives give no asserted upper bound for the order in that vertical variable.

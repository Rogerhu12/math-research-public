# Growth on the actual thirteen-new negative free part

Retain all the hypotheses and notation of [the level thirteen theorem](R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part.md). Let $\iota$ be the sum of the two degeneracy pullbacks from $X=X_{\rm ns}^+(p)$ and set
$$
             B=J_{13}/\iota(J_X^2),\qquad
             B^-=(1-w_{13})B.
$$
The quotient map followed by $1-w_{13}$ is denoted by $\lambda$. Use the good Hecke algebra away from $13p$. Let $\mathcal W^-$ be the integral Hecke span of the images under $\lambda$ of the actual line differences in $B^-(M)/{\rm tors}$.

**Theorem (proved).** The nonzero free standard part and the growing Eisenstein quotient in the level thirteen theorem persist on $\mathcal W^-$. In particular the integral good-Hecke image on this subgroup of the thirteen-new negative part surjects by $T_q\mapsto q+1$ onto $\mathbf Z/n$ for an $n\mid(p-1)/2$ with
$$
 n\gg\sqrt{\log p},\qquad n\gg\log p\quad\text{if }\bar J=0,1728.
$$
In fact one can keep the entire exponent of the norm map (1) of [the torsion removal theorem](R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md) on the original Hecke span up to at most a factor two. The old subvariety costs no factor.

## 1. Vanishing on all rational points of the old subvariety

The norm of $u_{13}$ along $\alpha$ is constant, being the product over all lines. Moreover
$$
              w_{13}^*u_{13}=13^{12}/u_{13}.
$$
This follows by the discriminant ratio applied to an isogeny and its dual. The involution interchanges the two degeneracy maps since multiplication by thirteen acts by a scalar on the $p$-marking. Thus the norm along $\beta$ is also constant. Evaluation on pullbacks of degree-zero divisors under either map gives the identity by the projection formula, moving supports away from cusps and branch values. Such divisor representatives exist over $M$ since the original point is rational on $X$.

By [the trivial kernel theorem](R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer.md), every $M$-point of the old subvariety has this form as a sum of two pullbacks **over $M$**. Thus $\Theta_w$ descends to the image $C$ of $J_{13}(M)$ in $B(M)$. This conclusion uses no surjectivity onto $B(M)$. On $C$ the resulting character still intertwines good Hecke with degree, and satisfies $\Theta_w(w_{13}x)=-\Theta_w(x)$ by the displayed identity.

## 2. Torsion in the new quotient

The group $C$ is stable under $G$, the good Hecke operators and $w_{13}$. The argument of §1 of the torsion removal theorem applies directly to $C_{\rm tors}$. Indeed the good-prime relation (2) there holds on the quotient abelian variety as well. For all sufficiently large good $q$ the quotient and the Hecke maps have good models and the Frobenius identity descends through the surjective quotient map on geometric special fibers. Reduction on prime-to-$q$ torsion is still injective. Hence, with $H=\mathrm{PSL}_2(\mathbf F_{13})$,
$$
            \Theta_w((g-1)x)=0\qquad(x\in C_{\rm tors},\ g\in H).
$$
This deals even with torsion on $C$ that had no torsion lift in $J_{13}(M)$.

Consequently the maps $y\mapsto(\Theta_w((g-1)y))_{w,g}$ on $(1-w_{13})C$ factor through the image of this group in $B^-(M)/{\rm tors}$. On $y=\lambda(x)$ their values equal twice the original ones because $w_{13}$ commutes with the Galois action. Thus their exponent on $\mathcal W^-$ is the original exponent divided by its greatest common divisor with two. The intertwining with $T_q$ is preserved. Applying §2 of the level thirteen theorem gives the claimed ring quotient and the nonzero isotypic assertion. This step uses only the free Hecke span of the specified original points in $B^-$, without a rational splitting of the old and new integral lattices.

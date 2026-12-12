# Odd class number CM points approximate every good supersingular lift

Let $p>73$ and $\mathcal E/\mathbf Z_p$ be any elliptic curve with supersingular special fibre $x/\mathbf F_p$. Let $\pi$ be Frobenius on $x$. Choose an embedding of $\overline{\mathbf Q}$ into $\mathbf C_p$.

**Theorem (proved).** For each $N\ge1$ there are infinitely many primes $q\equiv3\bmod4$, $q>3$, with $p$ inert in $L=\mathbf Q(\sqrt{-q})$, for which a CM elliptic curve has a good model over the completed maximal unramified base, isomorphic modulo $p^N$ to $\mathcal E$ there with the given special fibre, and has
$$
                j_{\rm CM}\in\mathbf Z_p,\qquad
                j_{\rm CM}\equiv j(\mathcal E)\bmod p^N .
$$
The geometric endomorphism order of the lift has discriminant $-q$ when $\pi$ is nonscalar on $x[2]$, and $-4q$ when $\pi$ is scalar there. In both cases its class number is odd. The lifted normalizer points converge to the normalizer point of the original good curve as $N\to\infty$.

This treats good models over $\mathbf Z_p$. The statement about arbitrarily precise approximation does not assume that every potentially good curve has such a model.

## 1. A local endomorphism in the required direction

Take a formal parameter over $\mathbf Z_p$ on the formal group $\mathcal F$ of $\mathcal E$. The special endomorphism $[-p]$ is $\pi^2$, so that
$$
               [-p]_{\mathcal F}(T)\equiv T^{p^2}\pmod p .
$$
Thus over the unramified quadratic integer ring $\mathbf Z_{p^2}$ this is a Lubin–Tate series for the uniformizer $-p$. By Lubin and Tate, *Formal complex multiplication in local fields* (1965), the group law commuting with this series and having the specified linear terms is the Lubin–Tate law. In particular each $a\in\mathbf Z_{p^2}$ acts by a unique commuting series with derivative $a$. Take a trace-zero unit $a$. The nontrivial unramified automorphism sends this series to the series for $-a$, by uniqueness and definition of $\mathcal F$ over $\mathbf Z_p$.

Write $R=\operatorname{End}_{\overline{\mathbf F}_p}(x)$. The reduced formal endomorphism is an element $u_p$ of $R_p=R\otimes\mathbf Z_p$. Indeed the supersingular $p$-divisible group is connected; its geometric endomorphism ring is the height-two maximal order by Dieudonné theory. The natural action of $R_p$ is faithful and already a maximal order in the same quaternion division algebra, so the rings agree. Equivalently the action extends from $R$ by $p$-adic continuity, and is faithful after inverting $p$ because the quaternion algebra is simple. Here we use the classical description of height-two formal endomorphisms and of supersingular orders (Lubin–Tate, *Formal moduli for one-parameter formal Lie groups* (1966), and J. Voight, *Quaternion Algebras* (2021), Ch. 42). The element is a unit and $\pi u_p=-u_p\pi$ since $\pi$ intertwines an endomorphism with its coefficient Frobenius conjugate.

By [the prime norm theorem](R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius.md) take $u\in R$ of norm $q$ in this same anti-commuting lattice, $u\equiv u_p\bmod p^N R_p$, with the stated conditions at two and $p$. We can exclude any finite list of primes.

## 2. A lift modulo the prescribed precision

Put $W=W(\overline{\mathbf F}_p)$. We claim the special endomorphism $u$ acts on $\mathcal E$ over $W/p^N$. By Serre–Tate deformation theory it suffices to lift its action on the $p$-divisible group, here the formal group. We have the lift of $u_p$ from §1. For the remaining term write $u-u_p=p^N b$ on the special formal group. Lift the coefficients of the series $b$ arbitrarily to $W$ with constant term zero, obtaining $\widetilde b$. The series
$$
                         [p^N]_{\mathcal F}\circ\widetilde b
$$
is a homomorphism modulo $p^N$. Indeed the two series expressing compatibility of $\widetilde b$ with the group law agree modulo $p$. If two series of zero constant term agree modulo $p^i$, $i\ge1$, composing each with $[p]_{\mathcal F}$ makes them agree modulo $p^{i+1}$: the linear coefficient is $p$, and the derivative of the reduction of the $p$-series vanishes. This follows also by Taylor expansion since terms quadratic in the difference lie in $p^{2i}$. Iterate and use that multiplication by $p$ commutes with the group law. Adding the two lifted homomorphisms by the formal group law now proves the claim. The morphism criterion used here is the Serre–Tate equivalence on nilpotent thickenings, e.g. N. Katz, *Serre–Tate local moduli* (1981), Theorem 1.2.1.

## 3. The unique fixed lift

Work with deformations of $x$ with fixed identification of the special fibre, represented over $W$ by a smooth one-dimensional formal disk. The prime-to-$p$ isogeny $u:x\to x$ acts on the disk by lifting its kernel uniquely and quotienting, using the special identification of $x/\ker u$ with $x$ induced by $u$. Its fixed deformations are exactly those admitting a lift of $u$. A lifted isogeny has the indicated kernel and conversely the identification with its quotient gives the required endomorphism.

The derivative on the special tangent line is $-1$. Indeed in first-order deformations the line of invariant differentials varies inside de Rham cohomology, with tangent space the homomorphisms from that line to the quotient. Pullback by $u$ acts on the two graded lines by $\lambda$ and $q/\lambda$, where $\lambda$ is its scalar on invariant differentials and the determinant is its degree. Since $u^2=-q$, $\lambda^2=-q$ and the ratio in either direction is $-1$. This tangent calculation is the Kodaira–Spencer description, equivalently the first-order case of the Hodge filtration lifting criterion in W. Messing, *The crystals associated to Barsotti–Tate groups* (1972), Ch. V. In particular the fixed equation has unit derivative $-2$ modulo $p$. Hensel lifting gives just one fixed deformation over $W$ and one modulo every $p^i$. The one over $W$ agrees modulo $p^N$ with the given curve by §2. These formal deformations give elliptic curves, for instance by an étale Weierstrass deformation chart through the marked special fibre and completeness, and the lifted quotient isomorphism is algebraic by the finite isomorphism scheme.

Coefficient Frobenius on $W$ carries this deformation to the one for $u^{(p)}=-u$. The fixed conditions agree, by the central sign automorphism. Thus the invariant $j$ belongs to $\mathbf Z_p$. In characteristic zero the lift has CM since $u$ lifts and satisfies the same quadratic relation by injectivity of good specialization on endomorphisms. Its $j$ is therefore an algebraic singular modulus. The lift has the maximal order precisely if $1+u$ kills the two-torsion, tested on the special fibre by finite étale specialization. This yields the two discriminants from the prime norm theorem. Genus theory makes $h(-q)$ odd and the conductor-two class number is $(2-(\frac{-q}{2}))h(-q)$, also odd for $q>3$.

Finally the CM marking is the unique inertia-selected nonsplit normalizer marking of a good unramified supersingular lift, since its CM order is maximal at the inert prime $p$. On the marked deformation disk of radius $|t|\le |p|$ this marking varies analytically by the scaled formal-root construction of [the local point theorem](R2119-pairing-arbitrary-local-points-on-the-original-normalizer.md). The agreement modulo arbitrarily high powers of $p$ therefore gives convergence on the modular curve itself, including at an elliptic invariant.

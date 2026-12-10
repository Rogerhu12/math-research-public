# Almost linearly many octic CM zeros and the exact adverse cube classes at three

**Proved.** Suppose $E/\mathbf Q$ is non-CM, $p>37$ is exceptional with $p\equiv1\bmod4$, $J=j(E)$ is a noncube and the actual nonsplit quotient $K$ differs from $M=\mathbf Q(\sqrt{-3})$. Let $k=\mathbf Q(\sqrt{-3p})$, $B=kKM$, $T=\operatorname{Gal}(L/K)$ of order $n=p+1$, and $F=M(\sqrt[3]J)$. Write $\psi$ for any one of the $h(-3p)$ inducing characters of the three-pairing system and $\gamma$ for either nontrivial character of $F/M$. Subscripts on characters indicate norm pullback from their defining field.

For **every** rotation character $\nu$ of $T$, with no restriction on its local conductor, the central sign of
$$
                              L_B(\psi_B\nu_B\gamma_B,s)            \tag{1}
$$
is positive except precisely when
$$
       p\equiv5\bmod12,\qquad
       J\in\mathcal D_3,\qquad
                         \nu|_{T[3]}\ne1.                           \tag{2}
$$
Here $\mathcal D_3$ consists of the following two disjoint cases in $\mathbf Z_3$:
$
 \begin{aligned}
    &J\equiv-81\bmod243,\qquad\text{or}\\
    &e=v_3(J)\ge6,\qquad 3\mid e,\qquad 3^{-e}J\equiv\pm2\bmod9 .
 \end{aligned}
$
In (2) the sign is negative. The original $J$ is integral at three. This eliminates the possible wild matching condition in terms of two auxiliary local Galois representations.

Without any height or conductor hypotheses, at least $p^{1-o(1)}$ rotations, of orders at least $p^{1-o(1)}$, give central vanishing in (1) simultaneously for **all** $\psi$ and both $\gamma$. In particular outside the indicated set of residues and primes this forces at least $p^{3/2-o(1)}$ indices of **even-sign zeros of order at least two**. We count indices, allowing symmetries of the induced series. In the exceptional combination we still have the clean-rotation lower bound of [the prescribed-restriction theorem](R2119-many-rotations-with-each-prescribed-restriction-to-the-six-torsion-with-or-without-a-pole.md) for even-sign zeros.

## 1. Removing the quadratic component and obtaining vanishing

Use §§1–2 of [the clean octic theorem](R2119-even-sign-octic-cm-zeros-from-every-large-clean-rotation-over-an-independent-ternary-field.md), keeping the same $C=KM$, $R=C^+$ and auxiliary prime construction. The rotation group has order twice an odd number. Its quadratic character over $K$ is the restriction of $\chi_p$, the character of $\mathbf Q(\sqrt p)$, by the determinant squareclass. Hence on writing
$$
                  \nu=\lambda(\chi_p|_{G_K})^b,\quad b\in\{0,1\},
                  \qquad \operatorname{ord}(\lambda)\text{ odd},
$$
one can move the quadratic factor to the weight-two form $f=f_\psi$, using $f'=f\otimes\chi_p^b$ and $\theta=\lambda_C\gamma_C$ instead. The Selmer representation over $C$ is identical with this redistribution, also for inverse finite characters. The new inducing character is $\psi(\chi_p|_{G_k})^b$ and the CM field is unchanged. Thus the odd degree argument excluding the CM extension and the two split auxiliary inertia elements used there apply verbatim. At $3$ this twist is unramified quadratic or trivial, so the local type is unchanged. At all other finite places the two-character inverse-pair description is preserved.

By [the complementary minor theorem](R2119-almost-linear-rotation-support-at-any-pole-by-one-complementary-minor.md) the rotation support has size $\ge p^{1-o(1)}$ for a prescribed orientation, simultaneously in the coefficient embeddings. Both orientations occur at the same rotations by $L\cap F=\mathbf Q$ and the ternary transposition, as in [the joint-label theorem, §3](R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md). If this support has size $r$, at least $r/2$ characters have order $\ge r/(2\tau(n))$, by counting small orders. Each indicated joint component gives a finite Selmer class for $f'_R$ over $C$ twisted by $\theta$ up to inversion. The argument applying Nekovář's Theorem A in §1 of the clean octic theorem uses no assumption on the conductor at three. It therefore proves the stated vanishing. Inversion does not affect the result, by simultaneous conjugation over the real field. The sign calculation below and Siegel's class number bound give the multiplicity assertion.

## 2. Local matching

In unitary normalization write
$$
       U=\operatorname{Ind}_K^{\mathbf Q}\lambda,\qquad
       V=\operatorname{Ind}_M^{\mathbf Q}\gamma .
$$
The parameter of (1) over $\mathbf Q$ is that of $f'\otimes U\otimes V$. The finite orthogonal parameter $U\otimes V$ has determinant one. All local signs away from three, including infinity, are positive by the inverse-pair computation of the clean octic theorem. Let $\pi$ denote the local parameter of $f'$ at three. It has trivial determinant and all three nontrivial quadratic self-twists.

When three splits in $K$, the two inverse local characters making up $U_3$ give sign $+1$ by duality applied to $\pi\otimes V_3$, of determinant one. Now suppose $K_3$ is a field. The odd-order characters $\lambda_3$ and $\gamma_3$ on their quadratic local fields are anticyclotomic and kill rational scalars. If unramified they are trivial, since a uniformizer class is fixed modulo units by conjugation. If nontrivial they are wild, since the residue unit groups have orders two or eight.

If $K_3\ne M_3$, put $D=K_3 M_3$. Then $U_3\otimes V_3$ is induction of $\kappa=\lambda_D\gamma_D$ from this biquadratic field. Here $\pi|_D$ is a pair of inverse tame characters: already restriction to $M_3$ splits this way by the quadratic self-twist. For nontrivial $\kappa$ the character is wild, as the residue unit group has order eight and a biquadratic automorphism takes $\kappa$ to $\kappa^{-1}$. The product of local epsilon factors over $D$ is one. Indeed the inverse tame twists cancel on the last unit layer as in §2 of the clean octic theorem, and the remaining square of the factor of $\kappa$ equals $\kappa(-1)=1$ by that automorphism and trace-character invariance. The induction constant squared is the determinant of the biquadratic regular representation evaluated at $-1$, hence one. For trivial $\kappa$ the four quadratic twists (including the trivial one) of $\pi$ coincide, again giving sign one.

If $K_3=M_3$, the tensor decomposes into the two inductions of $\lambda_3\gamma_3$ and $\lambda_3\gamma_3^{-1}$. For a trivial product the sign after tensoring by $\pi$ is one by its quadratic self-twist. For a nontrivial product it is $-1$ by the same tame cancellation, now with squared induction constant $\chi_{M,3}(-1)=-1$. Thus the unique negative case is
$$
                   K_3=M_3,\quad
              \lambda_3=\gamma_3^{\pm1}\ne1 .                       \tag{3}
$$

## 3. The two local cubic characters from the original curve

Write $E:y^2=x^3+A x+B_0$ over $\mathbf Q_3$ with $A B_0\ne0$. Let $D_2$ be the quadratic sign algebra of its two-division cubic. We first explain why the order-three part at issue in (3) is detected by this very cubic.

Potential good reduction follows from $J\in\mathbf Z_3$. Over a finite Galois extension of good reduction the inertia action on prime-to-three torsion comes by reduction from automorphisms fixing zero of the special fibre. Indeed inertia fixes the residue field and acts through descent isomorphisms of the good model, with torsion identified by finite étaleness. The kernel on the three nonzero two-torsion points in the geometric automorphism group is exactly $\{\pm1\}$. On the quotient by negation an automorphism fixing all the branch points is the identity on the projective line, so is a deck transformation. The same kernel occurs on projective $p$-torsion here. To see this, the automorphism group modulo $\{\pm1\}$ injects into $S_3$ as just proved. An automorphism acting by a scalar on $E[p]$ has scalar $\pm1$ by the Weil pairing. Subtracting this sign gives an endomorphism of degree at most four by the degree parallelogram identity, divisible in degree by $p^2$ if nonzero, which is impossible.

Consequently nontrivial wild projective inertia is the same on both markings, with identical kernel and order three. It must be inside $T$, so it requires $3\mid n$, equivalently $p\equiv5\bmod12$ here. Conjugation on that subgroup gives the local Cartan quotient character on the projective side and the local sign character on the binary side. This comparison holds on the **whole** local Galois group since the two maps on wild inertia identify its quotient equivariantly. Thus in this wild case $D_2=K_3$. Conversely nontrivial wild inertia on the binary side forces this same conclusion and the same projective wild inertia.

If (3) holds, wild projective inertia is nontrivial, $D_2=M_3$ and $\nu|_{T[3]}\ne1$. Whenever $D_2=M_3$ and wild inertia is nontrivial, the cubic character of two-division over $M_3$ agrees, up to inversion, with $\lambda_3$ provided $\nu|_{T[3]}\ne1$. They agree up to inversion on wild inertia by the common kernel. The ratio after this choice has odd order prime to the residue unit group, is unramified and anticyclotomic, hence trivial. We have used here that $\lambda$ differs from $\nu$ at most quadratically.

## 4. Cardano comparison in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$

For $D_2=M_3$ the quantity $B_0^2+4(A/3)^3$ is a rational local square, by the discriminant of the cubic. Write
$$
       u,v=\frac{-B_0\pm\sqrt{B_0^2+4(A/3)^3}}{2},\qquad
                    uv=(-A/3)^3,\qquad t=v/u,
$$
ordering the two so that $v_3(t)\ge0$. They are nonzero and distinct. The two-division splitting field over $M_3$ is obtained by adjoining $\sqrt[3]u$: combine this root and $(-A/3)/\sqrt[3]u$ with inverse cubic roots of unity for the three roots, or recover the two radicals by Fourier inversion. In particular the nontrivial wild case here is equivalent to $[u]\ne1$ in the local cube-class group. A nontrivial cubic character given by such a rational radical is anticyclotomic and therefore wild. Restriction from $\mathbf Q_3$ to $M_3$ is injective on cube classes by the norm. The original invariant satisfies
$$
         J=-6912\,uv/(u-v)^2=-6912\,t/(1-t)^2,\qquad
                        [J]=[4(u-v)],\qquad [t]=[u].                \tag{4}
$$
Here brackets denote cube classes. The local field for $\gamma_3$ is given by $[J]$. Thus nontrivial matching is exactly $[J]=[u]^{\pm1}\ne1$.

Suppose first that $v_3(t)=0$ and $[u]\ne1$. Multiplying $u,v$ by the same cube allows us to take both to be units: equal valuations and the cube product imply the common valuation is a multiple of three. If $t\equiv1\bmod3$, we have $v_3(1-t)=1$ since $t$ is a noncube. Then $[J]$ has valuation one modulo three and cannot match the unit class. If $t\equiv-1\bmod3$, the cube $uv$ is $-1\bmod9$. Hence $u-v\equiv u+u^{-1}\equiv\pm2\bmod9$ and $4(u-v)$ is a cube. Here we used that unit cubes are precisely the units congruent to $\pm1\bmod9$, for example by cubing on $1+3\mathbf Z_3$.

Now $v_3(t)>0$ gives $[J]=[u][4(1-t)]$. If $v_3(t)$ is a positive multiple of three, this last unit is $4\bmod9$. In this instance $[u]$ is itself a unit class, and **inverse** matching must also be considered.

In fact for $d=v_3(t)>0$ divisible by three the matching is equivalent to $[u]=[4]$: direct equality is impossible, and $[u][4]=[u]^{-1}$ says $[4]=[u]$. Then $e=v_3(J)=3+d$ and $[3^{-e}J]=[4]^2$, equivalently the unit is $\pm2\bmod9$. Conversely this unit condition forces $[u]=[4]\ne1$.

For $d>0$ not divisible by three, $v_3(u)\equiv d\bmod3$, so only direct matching is possible. It requires $4(1-t)$ to be a cube, precisely $t\equiv3\bmod9$. By (4) this says $J\equiv-81\bmod243$. In this case $d=1$ and $[u]\ne1$ automatically.

Finally, in either displayed case defining $\mathcal D_3$, one has $v_3(J)>3$. Thus $J-1728$ is $-1728$ times a unit congruent to one modulo three, so $D_2=M_3$ by the discriminant identity $[J-1728]=[\Delta_E]$ in square classes. In the Cardano formula $t$ must have positive valuation since a unit would give $v_3(J)\le3$. Consequently both converses just proved apply without assuming the wild hypothesis in advance. They force wild inertia of order three projectively and hence $K_3=M_3$. With the indicated nontrivial restriction of $\nu$ they give (3). This proves both directions of (2).

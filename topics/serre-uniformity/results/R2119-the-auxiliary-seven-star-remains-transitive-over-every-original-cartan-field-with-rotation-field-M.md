# The auxiliary 7-star stays transitive over every original Cartan field with rotation field Q(sqrt(-3))

Let $E/\mathbf Q$ be non-CM and let $p>37$ be an actual exceptional prime. Write $D_p$ for the original projective $p$-division field and $K_p$ for its rotation-fixed quadratic field. Put $M=\mathbf Q(\sqrt{-3})$.

**Theorem.** If $K_p=M$, then the eight cyclic order-$7$ subgroups of the same original $E$ form a single orbit under $G_{D_p}$. The assertion allows integral $j(E)$. Thus there is no proper unweighted auxiliary $7$-orbit trace in the field $D_pM=D_p$ on this entire branch.

There is also a precise field criterion without the hypothesis $K_p=M$. If the auxiliary mod-$7$ image is nonsplit-normalizer, let $D_7$ and $K_7$ be its projective and rotation fields and put

$$
 F=D_pM,\qquad R_7=K_7\mathbf Q(\sqrt{-7}),

$$
where the last expression means the third quadratic field in the biquadratic compositum. Then $R_7$ is real,

$$
 \operatorname{Gal}(D_7\cap F\,/\,\mathbf Q)\in\{1,C_2,C_2^2\},                 \tag{1}

$$
and the eight lines form two orbits of size four over $F$ if and only if $R_7\subseteq F$. Otherwise they form one orbit. Formula (1) is not an assertion that the full linear division fields are disjoint.

In the main theorem the auxiliary image is either full $\mathrm{GL}_2(\mathbf F_7)$ or the full nonsplit normalizer, by [the all-prime star theorem](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md). The full image case is already transitive over every solvable Galois extension, since its perfect subgroup $\mathrm{SL}_2(\mathbf F_7)$ survives. We prove the nonsplit case.

## 1. The actual auxiliary Cartan field is unramified at 3

Set

$$
 Q(t)=2t^4-14t^3+21t^2+28t+7.

$$
Zywina, *On the possible images of the mod $\ell$ representations associated to elliptic curves over $\mathbf Q$*, arXiv:1508.07660, §4.4, pp.23–24, gives the double cover

$$
 X_{\rm ns}(7):\quad y^2=-Q(t)
 \ \longrightarrow\ X_{\rm ns}^+(7)\simeq\mathbf P^1_t                         \tag{2}

$$
and the same $t$-coordinate as in his $J_6(t)$. Consequently, for the actual original curve at $t\in\mathbf P^1(\mathbf Q)$,

$$
                         K_7=\mathbf Q(\sqrt{-Q(t)}).                       \tag{3}

$$
This is the Cartan sign field, not the discriminant field of $E[2]$. The source determines the sign in (2) by the CM specialization $t=1$, $j=-2^{15}$, whose Cartan field is $\mathbf Q(\sqrt{-11})$. See the [primary paper](https://arxiv.org/pdf/1508.07660).

Homogenize:

$$
 Q(a,b)=2a^4-14a^3b+21a^2b^2+28ab^3+7b^4.

$$
Its values at $(a:b)= (1:0),(0:1),(1:1),(-1:1)$ modulo $3$ are respectively $2,1,2,1$. There is no zero on $\mathbf P^1(\mathbf F_3)$. For coprime integers $a,b$, therefore, $3\nmid Q(a,b)$. Since $Q(a/b)=Q(a,b)/b^4$, its $3$-adic valuation is even. The same assertion at $t=\infty$ follows from the leading coefficient $2$. It follows from (3) that

$$
                              K_7/\mathbf Q\text{ is unramified at }3.     \tag{4}

$$
No local reduction assumption at $3$ was used.

## 2. A large own-prime inertia excludes nonabelian intersections with D_7

Write the projective groups as

$$
 \operatorname{Gal}(D_p/\mathbf Q)
 =\langle r,c:r^{p+1}=c^2=1,\ crc=r^{-1}\rangle,\qquad
 \operatorname{Gal}(D_7/\mathbf Q)=D_{16}.

$$
The original $p>37$ local lemma, proved in [the large-Cartan intersection theorem, §1](R2119-only-a-common-cubic-rotation-quotient-can-split-another-large-cartan-star.md), gives potential good supersingular reduction at $p$, rotation inertia

$$
                        \langle r^b\rangle,\qquad b\in\{1,3\},              \tag{5}

$$
and a minimal goodization degree $e_p\in\{1,2,3,4,6\}$. On the auxiliary $7$-torsion, tame inertia has projective order at most

$$
                           e_p/\gcd(e_p,2)\le3.                            \tag{6}

$$
The quadratic field $M$ is unramified at $p$. If $M\not\subset D_p$, then $\operatorname{Gal}(F/\mathbf Q)=D_{2(p+1)}\times C_2$, and the inertia in (5) has trivial extra $C_2$-coordinate. If $M\subset D_p$, the extra factor is absent.

The only nonabelian quotients of $D_{16}$ are $D_8$ and $D_{16}$. In any surjection from $D_{2(p+1)}$, or its product with $C_2$, onto $D_{2d}$ with $d\in\{4,8\}$, the image of $r$ has order $d$. Here is the elementary point concerning the extra factor. The image of $\langle r\rangle$ is a normal cyclic subgroup and must lie in the rotation subgroup of the target: a reflection-generated order-two subgroup is not normal when $d>2$. The additional $C_2$ has central image. Every proper subgroup of the cyclic rotation group of $2$-power order $d$ is contained in its index-two subgroup, which already contains the target center. Hence that central image cannot enlarge a proper rotation image to all rotations. The image of $r$ must generate all $d$ rotations.

Since $b$ in (5) is odd, its inertia image would also have order $d\ge4$, contradicting (6). Thus every common quotient is abelian; the abelianization of $D_{16}$ is $C_2^2$. This proves (1).

For clarity about (6), at residue characteristic $p>37$ the inertia of a potentially good elliptic curve is cyclic of order $e_p$. Its order-two automorphism acts by $-1$ on auxiliary torsion. Passing to projective torsion removes it when $e_p$ is even. This argument is at the large own prime $p$, not at $7$; it does not assume that $E$ has supersingular reduction at $7$.

## 3. Which quadratic quotient can split the eight lines?

Choose $c_7$ to be complex conjugation and identify the lines with $\mathbf Z/8$, so

$$
                  r_7:x\mapsto x+1,\qquad c_7:x\mapsto-x.

$$
Such a labeling exists because complex conjugation fixes two lines. The three index-two subgroups of $D_{16}$ are

$$
 \langle r_7\rangle,\quad
 \langle r_7^2,c_7\rangle,\quad
 \langle r_7^2,r_7c_7\rangle.

$$
Only the middle one has two orbits, the two parity classes. It fixes the unique real quadratic field of $D_7$: its fixed field is real because it contains complex conjugation. The other two subgroups are transitive. Their fixed fields are respectively $K_7$ and the determinant-square field $\mathbf Q(\sqrt{-7})$. Thus the middle subgroup fixes $R_7$.

By (1), $G_F$ has projective auxiliary image containing the commutator subgroup $\langle r_7^2\rangle$, which is transitive on each parity class. The image lies in $\langle r_7^2,c_7\rangle$ precisely when $R_7\subset F$. This proves both the criterion and the exact orbit sizes.

## 4. The real field cannot be shared when K_p=M

The own-prime lemma also shows that $K_p$ is unramified at $p$. The determinant-square field in $D_p$ is
$\mathbf Q(\sqrt{p^*})$, $p^*=(-1)^{(p-1)/2}p$. These two distinct quadratic fields generate all three quadratic subfields of the dihedral $D_p$. Since $K_p=M$ is imaginary, its unique real quadratic subfield is

$$
 R_p=
 \begin{cases}
   \mathbf Q(\sqrt p),&p\equiv1\pmod4,\\
   \mathbf Q(\sqrt{3p}),&p\equiv3\pmod4.
 \end{cases}                                                              \tag{7}

$$

If $p\equiv3\pmod4$ and $R_7=R_p$, then

$$
                     K_7=\mathbf Q(\sqrt{-21p}),

$$
which ramifies at $3$, contrary to (4).

If $p\equiv1\pmod4$ and $R_7=R_p$, then

$$
                     K_7=\mathbf Q(\sqrt{-7p}).

$$
This would ramify at $p$, so the auxiliary Cartan sign is nontrivial on inertia at $p$. Orders $e_p=1,2$ give trivial projective inertia; orders $e_p=3,6$ give odd projective inertia, hence stay in the rotation group. Necessarily $e_p=4$. The stable elliptic curve at $p>3$ then has $j=1728$. Its own-prime reduction is supersingular by the same local lemma, whereas $j=1728$ is supersingular only when $p\equiv3\pmod4$. This is a contradiction.

Thus $R_7\not\subset D_p$ in both cases. Section 3 now gives one eight-element orbit, proving the theorem.

## Scope of the conclusion

This rules out the whole proposed auxiliary $7$ proper-orbit construction in the principal $K_p=M$ branch before any independence assertion. It does not eliminate weighted traces carrying a sixth-root marking character. For $K_p\ne M$, the field criterion in (1) and §3 remains exact, but $D_pM$ can have additional real quadratic subfields, so the main transitivity conclusion is not asserted there. Nor does an available proper orbit at another auxiliary prime, or over a different field, by itself prove a second vector in a fixed high CM character.

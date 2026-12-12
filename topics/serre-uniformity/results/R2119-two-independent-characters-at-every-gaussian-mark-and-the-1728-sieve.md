# Two independent Gaussian marking characters and the sieve above 1728

Take $p>73$, $p\equiv1\bmod8$ and $X=X_{\rm ns}^+(p)$. Let $D_0$ be any rational divisor of degree one on $X$, available by [the CM divisor theorem](R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md). For the unique rational point of order two on the Jacobian write $\psi$ for its Kummer evaluation, as in [the rational collision theorem](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md). Use additive notation for quadratic characters in the proof, and signs for their values in the sieve.

Let $K_i=\mathbf Q(i)$ and $E_i:y^2=x^3-x$. Write $H'$ for its projective $p$-division field over $K_i$, and $H$ for the ring class field of conductor $p$ over $K_i$. In an eigenbasis of the Gaussian automorphism $i$ on $E_i[p]$, use a projective coordinate $z$ with $i:z\mapsto-z$. For nonsquares $D\in\mathbf F_p^\times$ let $Q_D$ be the mark on $E_i$ given by the nonsplit torus with fixed pair $\{\sqrt D,-\sqrt D\}$. Put
$$
                     \lambda_D=\psi(Q_D-D_0)|_{G_H}.
$$

**Theorem (proved).** There are exactly two such characters, according to the parity of the translate in the cyclic $\operatorname{Gal}(H/K_i)$-orbit. They remain linearly independent over $H'$ composed with any finite multiquadratic extension of $\mathbf Q$.

Suppose $P$ is an actual rational non-CM source, $j=j(P)$ and $r\nmid6p$ with $v_r(j-1728)>0$ odd.

* If $r\equiv1\bmod4$, then $r$ splits completely in $H$. The two signs of $\lambda_D$ at a place of $H$ above $r$ cannot both be negative. The latter prohibition removes exactly $1/4$ of these completely split primes, also after specifying compatible Frobenius data in $H'$ and finitely many rational quadratic fields.
* If $r\equiv3\bmod4$, then $(\frac rp)=-1$. Write the projective Frobenius of $E_i$ in the above coordinate as $z\mapsto b_r/z$. The sign
$$
                S_p(r)=\psi(Q_{b_r}-D_0)(\operatorname{Frob}_r)
$$
is well defined since this reflection fixes the mark. Let $K$ be the actual Cartan sign field, put $\eta=\chi_K\chi_{j-1728}$ where the second character is that of the indicated squareclass, and write $\xi=\psi(P-D_0)$. Then $\eta$ is unramified at $r$ and
$$
                  S_p(r)=\xi(r)\eta(r)^{(p-1)/8}.                 \tag{1}
$$
Even after any compatible Frobenius prescription of the same kind as above the two signs of $S_p(r)$ occur equally often. For **fixed** $\xi,\eta$ this removes half the reflection primes, outside their ramification.

For integral $j$ the necessary pattern on all these reflection divisors has the particularly simple form
$$
                    S_p(r)=\epsilon\left(\frac2r\right)^u
                                         \left(\frac3r\right)^v
$$
with one common $\epsilon\in\{\pm1\}$ and $u,v\in\{0,1\}$. Thus two such odd-multiplicity divisors in the same class modulo 24 must have the same sign. For one in each of the four possible classes the product is positive. For $p\equiv1\bmod16$ the pattern is constant.

## 1. The fields and two degree operators

Because $p$ splits in $K_i$, the projective CM action over $K_i$ is diagonal by ratios. It is the full group $\mathbf F_p^\times$: ordinary inertia at a prime above $p$ acts by the mod-$p$ cyclotomic character on one line and trivially on the other. Conjugation interchanges the eigenlines. Thus the projective field is dihedral over $\mathbf Q$ and every element outside the rotations squares to one. The involution $i$ preserves exactly the displayed nonsplit pairs: a stable pair cannot be the split eigenlines, so the two points of the pair are negatives. Gaussian automorphisms identify no two of these marks. A diagonal ratio $a$ takes $D$ to $a^2D$. The kernel of this action is precisely the image of the Gaussian units. The field over $K_i$ of one mark is $H$ by CM reciprocity: the local units modulo scalars and global units have order $(p-1)/2$, with the scalar congruence modulo $p$ giving the order of conductor $p$. Equivalently use the ring class stabilizer in [the full marking proof](R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md). Set $e=(p-1)/2$. The orbit is free transitive for the cyclic group of order $e$. Its central involution $\iota$ takes $D$ to $-D$.

Both $H$ and $H'$ contain $\sqrt p$, by the determinant squareclass on projective torsion, since $-1$ is a square modulo $p$. A reflection $z\mapsto b/z$ fixes $Q_D$ precisely when $D=\pm b$, so a stabilizing reflection negates both $i$ and $\sqrt p$. Write $s_D$ for this reflection in $\operatorname{Gal}(H/\mathbf Q)$ and $L_D=H^{\langle s_D\rangle}$.

For $B_l=T_l-1-l$ we need two rational evaluations. Take $l$ split in $K_i$ with rotation generating $\operatorname{Gal}(H/K_i)$, possible by Chebotarev. Then $l\equiv1\bmod4$ and $l$ is nonsquare modulo $p$. Fix a primitive residue $b\bmod p$ and put $h=\log_b2$ modulo $p-1$, even. We claim
$$
       \psi(B_l D_0)=-1,\qquad
       \psi(B_2 D_0)=(-1)^{h/2}p^{h/2+(p-1)/8}                     \tag{2}
$$
as rational squareclasses.

These values are independent of the rational degree-one divisor by self-adjointness and the degree action on rational two-torsion, including $T_2$ by [the full torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md) and its localized Eisenstein ideal. Every value belongs to $\{1,-1,p,-p\}$ by [the global Kummer calculation](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md). For its real sign restrict to the real cyclotomic field $C=\mathbf Q(\zeta_p)^+$ with generator $\tau$ from $b$, and use a geometric cusp $c$. The character of $D_0-c$ there has length three for $\tau-1$ and second difference $-1$ by [the quartic unit calculation](R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs.md). Indeed one may first use a maximal-order odd class trace $Z$ and $Z-(\deg Z)c$: the commutator proof there uses only the primitive specialization of $B_q Z$ and odd degree, so is unchanged. The difference from $(\deg Z)(D_0-c)$ is rational, with invariant character on $C$. The cusp formula
$$
                    T_l c=\tau^{\log_b l}c+l\tau^{-\log_b l}c
$$
and the degree action on the Kummer pairing show that one applies $\tau^{\log_b l}+l\tau^{-\log_b l}-1-l$ to the length-three character to compute $\psi(B_lD_0)$ over $C$. For odd $l$ of odd logarithm this operator is $(\tau-1)^2$ modulo two and the third power. At two it is $(h/2)(\tau-1)^2$. This proves the sign assertions.

For the exponent of $p$ compare either operator $B_j$ to an odd Mazur generator $B_q$ with $q\equiv3\bmod4$ nonsquare modulo $p$. In the completed prime-level cuspidal Eisenstein order $R$ write $B_j=U B_q$. The same identity holds on the corresponding full Brandt module after lifting $U$ as a good Hecke expression: it holds on degree zero and both sides kill the complementary mass line over characteristic zero. Thus on the odd CM trace, whose degree-corrected difference from $D_0$ does not change the residual component, the component of $B_j Z$ is primitive exactly when $U$ is a unit. Here one uses specialization of individual CM points and their prime-to-$p$ targets, as in [the CM specialization proof](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md). For the degree-zero difference in the Jacobian apply $B_j\in\mathfrak m$ on the geometric component group. The residual component is the ramification bit by the rational collision theorem. By F. Calegari and M. Emerton, [*On the ramification of Hecke algebras at Eisenstein primes* (2005), Proposition 3.18](https://www.math.uchicago.edu/~fcale/papers/Deformation.pdf), $B_l$ does not generate, while $B_2$ generates precisely when $-4$ is not an eighth power modulo $p$. The latter is equivalent to $(p-1)/8+h/2$ odd by taking discrete logarithms. This proves (2).

## 2. Independence, even after fixing all quadratic signs

Let $\alpha$ denote the rotation supplied by $l$. At $Q_D$ the two horizontal $l$-kernels give $\alpha Q_D$ and $\alpha^{-1}Q_D$ by CM reciprocity. The other kernels are exchanged in pairs by $i$, giving identical marked targets in each pair. Hence
$$
           T_l Q_D=\alpha Q_D+\alpha^{-1}Q_D+2V_D
$$
for a divisor $V_D$ over $L_D$ (the horizontal pair is invariant there). Apply the Kummer map to $B_l(Q_D-D_0)$, which has zero character, and use (2). Over $H$ the two horizontal characters are equal because $-1$ becomes a square. Thus there are at most two characters. Over $L_D$ the two horizontal terms are conjugate, and the compatibility of Kummer evaluation with trace gives
$$
        \operatorname{cor}_{H/L_D}\lambda_{\alpha D}
                  =\chi_{-4}|_{G_{L_D}} .                         \tag{3}
$$
Here $\alpha D$ denotes the rotated label. All degree corrections of even multiples in this calculation disappear after subtracting their degrees times $D_0$.

For any lift $S$ of $s_D$ to the absolute Galois group, transfer for the index-two subgroup evaluates the left side at $S$ by evaluating $\lambda_{\alpha D}$ on $S^2$. In additive notation this is one since $S$ negates $i$. On the other hand $\lambda_D(S^2)=0$, since $\lambda_D$ itself extends to $L_D$. The square $S^2$ fixes $H'$ because every projective antidiagonal element squares to a scalar, and it fixes every rational multiquadratic field. Repeating with the stabilizer of the neighboring label reverses the roles. This proves the asserted independence on every indicated subgroup.

At two the unique horizontal isogeny $[1+i]$ changes the label by $-1$, since its eigenvalue ratio is $\pm i$ in $\mathbf F_p$. The other two kernels are exchanged. Therefore $T_2 Q_D=Q_{-D}+2V'_D$ over $L_D$. Applying the same degree correction gives
$$
                   \psi(Q_D-Q_{-D})=\psi(B_2 D_0)|_{G_{L_D}}.       \tag{4}
$$
At a stabilizing reflection the sign in (4) is $(-1)^{(p-1)/8}$ by (2).

## 3. The local orientation

At $r$ as in the theorem, the invariant $1728$ is the potentially good reduction. On a short model $y^2=x^3+Ax+B$ the odd valuation of $j-1728$ implies odd discriminant valuation by $j-1728=c_6^2/\Delta$. Here $j$ is a unit. Thus the inertia character on the good differential has order four, by the scaling argument of [the elliptic collision calculation](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md). The marked reduction is one of the $Q_D$ because its normalizer is preserved by the order-four automorphism. These labels remain distinct: prime-to-$r$ torsion specializes isomorphically on good models and the automorphism group at 1728 remains the same. The marking must be fixed by Frobenius. At a split Gaussian prime the rotation must therefore act trivially on the whole orbit, giving complete splitting in $H$. At a nonsplit Gaussian prime the reflection must have $(\frac rp)=-1$ and fixes the two candidates $Q_{\pm b_r}$.

For the latter case take $\lambda^4=-A$ and scale to good reduction on $E_i$. Indeed $B/\lambda^6$ has positive valuation since $j$ reduces to $1728$ and $c_4$ becomes a unit. For any local Galois element $g$ the transported action differs from that on $E_i[p]$ by the quartic automorphism from $g\lambda/\lambda$. Its projective multiplier is $(g\lambda/\lambda)^2=\chi_{j-1728}(g)$, since
$$
                   (-A)(j-1728)=\frac{27j}{4}(B/A)^2
$$
and $27\cdot1728/4=108^2$ is a unit square at $r$. On inertia the sign is this same character, because $z\mapsto-z$ exchanges the two nonsplit fixed points. Thus $\eta$ is unramified. An antidiagonal map $z\mapsto a/z$ is in the actual Cartan precisely when $a=D$, and in the other coset when $a=-D$. Consequently the true label satisfies $D/b_r=\eta(r)$.

Agreement of good reductions now implies equality of the Kummer signs locally, by divisibility by two of the formal kernel at $r$. The reference divisor cancels. The character $\xi$ restricts trivially to $H$ since $i,\sqrt p\in H$, so at a split prime at least one of the two signs is positive. At a reflection, (4) and the label just found give (1). All signs used on an individual Frobenius are well defined: the corresponding difference has good unramified division at $r$ over its field of definition, and conjugation carries both the Frobenius and its marked label together.

For integral $j$, $\eta$ is unramified outside $2,3,p$. Indeed at $r\nmid6p$ with reduction away from $0,1728$ projective inertia is trivial, and at zero it has order dividing three, hence trivial sign. At 1728 the scaling argument identifies the sign on inertia with that of $j-1728$ regardless of valuation parity. Therefore $\eta$ is a product of squareclass characters of $-1,2,3,p$. The signs of $-1,p$ and $\xi$ are fixed on the reflection classes considered. This gives the stated three-bit condition. The four pairs of values of the characters of $2,3$ on the classes $7,11,19,23\bmod24$ run over all four possibilities, giving the product rule.

Finally apply Chebotarev on the finite Galois extension recording all these characters and their conjugates. In each specified fibre over $H'$ and the auxiliary multiquadratic field, the two bits over $H$ are uniform by §2. At a split prime the two negative values therefore occur with probability $1/4$. In a reflection fibre the value at the fixed label $b_r$ is a translate of a nontrivial bit on the kernel and is uniform. The conditions are conjugacy invariant with the labels transported, so the proportions are relative natural densities of rational primes. They concern the sieve on candidate primes and do not assume that actual divisors of $j-1728$ are distributed randomly.

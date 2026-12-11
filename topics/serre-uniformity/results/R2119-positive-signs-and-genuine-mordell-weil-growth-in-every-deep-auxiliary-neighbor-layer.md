# Positive signs and genuine Mordell–Weil growth in every deep auxiliary neighbor layer

**Proved.** Use the single-discriminant Gross setting of [the first Steinberg layer](R2119-the-single-discriminant-gross-factor-and-the-actual-auxiliary-steinberg-representation.md). Thus $p>37$ is attained, $p\equiv3\bmod4$, $k=\mathbf Q(\sqrt{-p})$, $h=h(k)$, and $\pi$ is any canonical weight-two constituent of conductor $p^2$. Write $C/\mathbf Q$ for the dimension-$h$ Gross CM quotient. Its CM endomorphism field $T$ over $k$ contains $k$ and has degree $2h$ over $\mathbf Q$ (Gross; Miller–Yang, §6). Put $L=k\,\mathbf Q(E[p])$, a solvable extension of $\mathbf Q$. Fix an auxiliary prime $d\ge5,\ d\ne p$.

For $b\ge1$, put $R_b=\mathbf Z/d^b\mathbf Z$, $G_b=\mathrm{PGL}_2(R_b)$, and let $P_b$ be the rational permutation representation on the cyclic direct-summand lines $\mathbf P^1(R_b)$. Put $P_0=1$ and $W_b=P_b-P_{b-1}$, realized as the functions of sum zero in each fiber of reduction. These are old vectors of the unramified local factor of $\pi$: its principal-congruence invariants of depth $b$ give exactly $P_b$, by restricting spherical principal induction to the integral group. Write $D_b$ for the actual projective $d^b$-marking field, $D_0=\mathbf Q$.

**Theorem.** For every $b\ge2$ and every finite-image orthogonal original angle $A$,
$$
                        w(\pi A W_b)=+1.                         \tag{1}
$$
This holds after pullback to any actual auxiliary image. Suppose in addition that $d$ has full projective residual image and $E$ has a pole at $q$. Whenever $d^b<q-1$,
$$
 \operatorname{rank} C(LD_b)-\operatorname{rank} C(LD_{b-1})
       \ \ge\ 2h\,\dim W_b,\qquad
 \dim W_b=\begin{cases}
 d,&b=1,\\
 d^{b-2}(d^2-1),&b\ge2 .
 \end{cases}                                                     \tag{2}
$$
These are Mordell–Weil ranks. The augmentation detected at the pole is taken in the complete original Gross type, before projection to individual original dihedral angles.

## The sign

The sign character of the permutation $P_b$ is $\epsilon_d=\chi_{d^*}$, for every $b\ge1$. Its restriction to the congruence kernel of reduction modulo $d$ is trivial since that kernel is a $d$-group. For a primitive unit $u\bmod d^b$, the action $x\mapsto ux$ on the affine chart has one nontrivial even cycle for each valuation $0,\ldots,b-1$, and the chart at infinity with coordinate in $dR_b$ gives one for each valuation $1,\ldots,b-1$. The two remaining points are fixed, giving odd permutation sign. Thus $W_b$ has even dimension and trivial determinant for $b\ge2$. At an element of order three in $G_b$ its trace is zero. The two distinct residual eigenlines in the split case lift uniquely to eigenlines over every $R_j$, while no eigenline exists in the nonsplit case. The residue element still has order three since $d\ge5$.

At finite $v\ne p$, the inverse unramified pair $\pi_v$ gives $w_v(\pi_v A_v W_b)=\det(A_v W_b)(-1)=1$. At infinity the weight-two parameter occurs with even multiplicity up to sign twist. At $p$, $\tau=\pi_p A_p$ is symplectic and invariant under all quadratic twists. The auxiliary projective inertia still has order at most three, by potential good reduction at $p$, as in the first layer. If the local marking is abelian, the inverse character pairs in $W_b$ contribute one by duality and the quadratic constituents occur in even total number. Otherwise Frobenius inverts order-three inertia. Its centralizing torus is étale at $d$; Frobenius lies in the reflection coset of its normalizer and squares to a scalar, so the local projective image is $S_3$. Since the trace of $W_b$ at a three-cycle is zero, the standard $S_3$-multiplicity is $\dim W_b/3$, an even integer. The other constituents are quadratic in even total number. This proves (1).

## Rational irreducibility over the actual marking

For $G_b$ the permutation action has $b+1$ orbits on ordered pairs of lines. With the first line fixed, the other is either equal or has one of the $b$ possible determinant valuations $0,\ldots,b-1$. Upper triangular matrices act transitively in each stratum, by translation on the affine chart for valuation zero and by unit rescaling in the chart at infinity for positive valuations. Thus the complex commutant of $P_b$ has dimension $b+1$. Its orthogonal filtration already gives $b+1$ nonzero summands $1,W_1,\ldots,W_b$; they are pairwise inequivalent and absolutely irreducible on $G_b$.

Residual projective fullness gives the full $d$-adic marking over $\mathbf Q$. Indeed the commutator of the residual linear image lies in $\mathrm{SL}_2(\mathbf F_d)$ and surjects onto $\mathrm{PSL}_2(\mathbf F_d)$; it must be the full special linear group since an index-two proper subgroup would contradict perfectness. Serre's lifting lemma (IV, §3.4, Lemma 3 of *Abelian $\ell$-adic representations and elliptic curves*) gives full $\mathrm{SL}_2(\mathbf Z_d)$ in the closed commutator image. The cyclotomic determinant is surjective. The subgroup $G_b^+=\operatorname{im}(\mathrm{SL}_2(R_b))$ is perfect, has index two in $G_b$, and is contained in $H=\operatorname {Gal}(LD_b/L)$ since $L/\mathbf Q$ is solvable. Thus $H$ is $G_b$ or $G_b^+$.

For $b=1$ the special projective group is doubly transitive, so $W_1$ remains absolutely irreducible. For $b\ge2$ its restriction to $G_b^+$ is rationally irreducible with rational commutant
$$
                       K_d=\mathbf Q(\sqrt{d^*}).                \tag{3}
$$
To verify (3), the last congruence kernel is the additive space $1+d^{b-1}\mathfrak{sl}_2(\mathbf F_d)$ projectively, using odd $d$. On the $d$ lifts of a line modulo $d^{b-1}$ with first residue line $l$, it acts by translations $X\mapsto (X|_l\bmod l)$ in the one-dimensional tangent space $\operatorname{Hom}(l,\mathbf F_d^2/l)$. Thus the characters on the sum-zero fiber are exactly the nontrivial additive characters parametrized, under the trace pairing, by nonzero nilpotent matrices $N$ with $\ker N=\operatorname{im} N=l$. Every nonzero nilpotent parameter occurs. They form two conjugacy orbits under $\mathrm{PSL}_2(\mathbf F_d)$, distinguished, for a fixed line, by square class of the scalar, and one orbit under the full projective group.

The two orbit supports give disjoint nonzero invariant subspaces for $G_b^+$. Clifford theory for the index-two subgroup and absolute irreducibility on $G_b$ show these are the two distinct irreducible complex constituents, each occurring once. Galois conjugation $\zeta_d\mapsto\zeta_d^u$ scales the nilpotent parameter by $u$. It fixes the two constituents for square $u$ and exchanges them for nonsquare $u$. The constituents therefore constitute one rational orbit, with character field $K_d$. Since the rational permutation difference realizes each once, the rational module is irreducible and its rational commutant is exactly (3).

## Nonvanishing at the pole and its multiplicity

Use the $L$-rational product $\Phi$ of the translates of the modular map $X(p)\to C$ described in the first-layer note. Cyclic $d^b$-quotients, with their transported original marking, give points $x_U$ over $LD_b$, and evaluation $U\mapsto\Phi(x_U)$ gives an $H$-homomorphism from $P_b$ to a finite power of $C(LD_b)\otimes\mathbf Q$. If its restriction to $W_b$ vanishes then any two images over the same line modulo $d^{b-1}$ differ by torsion. For $b=1$ read this as the common fiber over a point.

Choose a Tate period $Q$ at $q$, with $v_q(Q)=m=-v_q(j(E))$. The original nonsplit marking gives $p\mid m$ and $q\ne p$. Among the cyclic quotients are the $d^b$ ordinary branches generated by $\zeta_{d^b}^j Q^{1/d^b}$, whose reductions to depth $b-1$ depend only on $j\bmod d^{b-1}$. Their inherited $p$-bases have a common cusp and cusp parameters $\zeta_{d^b}^j t$, after relabeling, with $v_q(t^{d^b})=m/p$. Indeed taking $d^b$-th powers recovers $Q^{1/p}$ from each compatible cusp parameter. At this cusp one translated coordinate gives a Gross differential with integral coefficients $\sum a_n t^n\,dt/t$, $a_1=1$, up to a common normalization and a root-of-unity change of parameter.

A torsion difference is killed by the local abelian logarithm. Therefore the logarithms at these branches would be constant on the fibers $j\bmod d^{b-1}$. Fourier projection to the primitive mode of exponent one gives
$$
                0=1+\sum_{r\ge1}
                    \frac{a_{1+rd^b}}{1+rd^b}(t^{d^b})^r .
$$
Since $d^b<q-1$, one has $1+rd^b<q^r$. Every nonconstant term lies in the maximal ideal, a contradiction. The $H$-homomorphism is nonzero on $W_b$, hence injective on this rational irreducible module. Consequently $X=C(LD_b)\otimes\mathbf Q$ itself contains $W_b$.

Let $e=\dim_{\mathbf Q}\operatorname {End}_H(W_b)$, equal to one or two. The multiplicity space $\operatorname {Hom}_H(W_b,X)$ has rational dimension $e$ times the multiplicity. On this space $T$ acts by postcomposition and commutes with the commutant acting by precomposition. When $e=1$ its dimension is divisible by $2h$. When $e=2$, $K_d\ne k$ since $d\ne p$. Genus theory gives odd $h$, so $T$, which already contains $k$, cannot also contain $K_d$: a biquadratic subfield would give $4\mid 2h$. Thus $T\otimes_{\mathbf Q}K_d$ is a field of degree $4h$ and acts on the multiplicity space. In both cases the multiplicity of $W_b$ is a positive multiple of $2h$. Its invariants under the last kernel are zero; at depth one its $H$-invariants are zero by transitivity. This proves the rank increment (2). In particular every $B\ge1$ with $d^B<q-1$ gives the telescoped bound
$$
  \operatorname{rank} C(LD_B)-\operatorname{rank} C(L)
             \ \ge\ 2h((d+1)d^{B-1}-1).
$$

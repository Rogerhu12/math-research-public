# A matrix over the projective tower for the second-lift differences on the full fine Selmer group

Use the notation of [the full fine source](R2119-a-regular-source-for-the-full-residual-fine-selmer-group-and-a-sharper-bound-for-simultaneous-lifts.md) with $r>0$. Keep one class $\mathcal T'$ of finite $e$ from §1 of [the all-receivers theorem](R2119-all-admissible-receivers-in-the-single-factor-estimates.md) and fix $u\in\mathcal T'$. Use the fixed field $K_p$ from [the local comparison](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md) for $L$ in (2) of the full fine source. In particular $K_p$ contains $\mathbf Q(M)$.

A matrix $P$ over $R$ with $r$ columns is **split at $i$** if at every level the images of its rows under $\phi_m$ vanish locally over $i$. Such images for $i$ a receiver are actual residual Selmer classes there, since they vanish at $p,i$ and are unramified elsewhere. Use the alternating second-lift pairing $B_{i,m}$ normalized by the common residual Weil form on $M$ as in [the comparison theorem](R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md).

**Theorem.** For $t\ne u$ in $\mathcal T'$ there are skew matrices $\Theta_t\in M_r(D_R)$ in a fixed compact set such that:

1. If $P$ is split at $t,u$, then $P\Theta_t P^*$ is integral. At every level its reduction represents $B_{t,m}-B_{u,m}$ on the rows $x\mapsto\phi_m(xP)$ via the identity coefficient pairing.
2. The distributions of $\Theta_t$ over the primes in $\mathcal T'$ up to a growing bound converge weakly to a probability invariant under the translations
$$
                                  C_* Z C_*^* ,                             \tag{1}
$$
where $C_*$ is the fixed matrix of the composite in (2) of the full fine source and $Z$ runs over the skew matrices of size $r$ over $B$ in $N$-coordinates.

Any fixed finite set of these splitting requirements can be satisfied by $P=b I_r$ for a single nonzero $b\in R$. No splitting in $K_1$ and no condition on the local projective tower at $p$ is required.

## 1. Correcting the primitive over the rational field

Take $S$ as in §1 of the full fine source, with just $p$, infinity and the bad primes of $E$, so the receivers are outside $S$. Use
$$
                 \mathcal D=\operatorname{ad}^0 M,\qquad
                 \mathcal T=\mathcal D^*(1)=\operatorname{Sym}^2 M .
$$
For $v,w\in M$ write $(v\star w)(X)=\langle Xv,w\rangle$ for $X\in\mathcal D$, using the fixed alternating form. For $V_m=B_m\otimes M$ extend this operation on the group-ring coefficients by
$$
                  (z,z')\longmapsto\operatorname{pr}_{\Gamma_m}(z z'^*),
$$
where the projection keeps the coefficients in $\Gamma_m$. This is the row product in $N$-coordinates over $R_m$. The output in $R_m$ has trivial Galois action because the simultaneous right permutation cancels. The identity coefficient gives the usual permutation dot product. Use the compatible column $A$ of $r$ cocycles of (2) of the full fine source.

We claim that on $G_{\mathbf Q,S}$ there is a compatible matrix of cochains $H$ with values in $R\otimes\mathcal T$ such that
$$
                              dH=A\cup_\star A,                             \tag{2}
$$
and at every finite $v\in S$ other than $p$ the primitive is unramified after correcting for the coboundaries used to make the inputs unramified. In detail for two cocycles $a,b$ and their primitive $h$, take $a'=a-dz,\ b'=b-dw$ locally inflated from the unramified quotient, with values in inertia invariants. Require
$$
                         h'=h-z\cup_\star b+a'\cup_\star w                  \tag{3}
$$
to be inflated too. This is possible simultaneously for the full column. The changes making the inputs unramified exist by §1 of the full fine source and may be taken compatible by compactness, since any choice upstairs projects to a choice below.

Here is the needed duality verification. We have
$$
                 \ker\big(H^1(G_{\mathbf Q,\{p,\infty\}},\mathcal D)
                       \to H^1(\mathbf Q_p,\mathcal D)\big)=0 .             \tag{4}
$$
Indeed the lower-left projection to $\mu_p$ is zero by rational Kummer theory, since only powers of $p$ are needed modulo $p$-th powers and localization detects them. Subtract a coboundary to make the cocycle upper triangular. Its diagonal is locally zero at $p$, since a local coboundary with zero lower entry comes from an upper triangular matrix by the absence of local $\mu_p$. Therefore the additive diagonal character is zero by Kronecker–Weber. The upper entry now belongs to the single global $\mathbf F_p(-1)$ line of §3 of [the residual theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), killed by the adjoint coboundary of a trace-zero diagonal matrix as in §4 of [the rigidity theorem](R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md).

The cup in (2) is locally zero in cohomology at every place of $S$, by splitting at $p$ and the unramified representatives elsewhere. By Poitou–Tate the kernel of localization in degree two for $\mathcal T$ is dual to locally zero classes in degree one for $\mathcal D$, which vanish by (4). Thus the primitive exists. Moreover
$$
              H^1(G_{\mathbf Q,S},\mathcal T)\longrightarrow
                 \bigoplus_{v\in S,\ v\nmid p\infty}
               H^1(\mathbf Q_v,\mathcal T)/H^1_{\rm ur}(\mathbf Q_v,\mathcal T)
                                                                            \tag{5}
$$
is surjective. Indeed the dual obstruction comes from global classes for $\mathcal D$ zero at $p$ and unramified at the indicated $v$, by the unramified local annihilators, so again vanishes by (4). We use Poitou–Tate as in Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), Chapter I, §§4–5.

At the places of (5) an inflated primitive of the corrected cup exists by cohomological dimension one. The difference of (3) from that primitive is a cocycle. Subtract global cocycles using (5) so all these differences are unramified. They are then inflated, since inertia acts trivially on $\mathcal T$. This proves the assertion at each finite level. To take compatible primitives, a discrepancy after projection of any higher choice is a global cocycle unramified at the places of (5). It lifts with the same property by a linear section on the group-ring coefficient vector spaces, which have trivial Galois action. This proves the claim.

## 2. Evaluation at the two receivers

For a rational arithmetic Frobenius $\sigma_i$ at $i=t,u$, let $\ell_i:M\to\mathbf F_p$ be the functional equal to one on the fixed generator of the rational line and zero on the other Frobenius eigenline. Write
$$
            b_i=\ell_i A(\sigma_i),\qquad h_i=\ell_i^2 H(\sigma_i),
                 \qquad D_i=\text{right multiplication by }\bar\sigma_i^{-1}-1
                                \text{ on } B .
$$
Here $b_i$ is rectangular in $N$-coordinates and $\ell_i^2$ is projection to the square of the rational line on $\mathcal T$. With the Frobenius residue different from $\pm1$, this is the sole eigenvalue-one direction on $\mathcal T$.

The operator $D_i$ is invertible over $D_R$. Indeed if $f$ is the order of the image of $\sigma_i$ in $N$, the $f$-th power of right multiplication by $\bar\sigma_i^{-1}$ minus the identity is diagonal in $N$-coordinates with nonzero entries, since $\bar\sigma_i^f$ has finite first nonzero digit. Likewise $d\bar\sigma_i^{-1}-1$ gives an invertible operator for $d=i\bmod p$. These are the two coboundary operators in an eigenbasis of $M$. Thus multiplying the rows by a common nonzero left denominator for the two sets of solutions, at any finite list of primes, makes them split there at every level. This uses the common multiple property of $R$. Conversely for any split $P$ a compatible local zero-cochain exists by compactness. On its rational-line coordinate the unique solution over the division ring is
$$
                                   P b_i D_i^{-1}.                          \tag{6}
$$
In particular this is integral for split rows.

With a fixed nonzero normalization $\epsilon$, put
$$
          \lambda_t=\epsilon\,\Lambda_p/q_p(t),\qquad
          \lambda_u=-\epsilon\,\Lambda_p/q_p(u),\qquad
          \Theta_t=\operatorname{skew}\!
                 \sum_{i=t,u}\lambda_i\big(h_i-b_iD_i^{-1}b_i^*\big),      \tag{7}
$$
where $\operatorname{skew}(Y)=(Y-Y^*)/2$ and $\Lambda_p$ is from the rigidity theorem. We verify the formula, including the use of induced coefficients.

At a finite level use the induced modules $B_m\otimes M$ and their height-two analogues with the integral permutation lattice modulo $p^2$. Impose the actual local conditions by Shapiro. By Morgan–Smith, [Field change for the Cassels–Tate pairing](https://doi.org/10.1007/s40993-024-00545-2), Theorem 4.5, the alternating second-lift pairings over $K_m$ are exactly those over $\mathbf Q$ with these induced coefficients, using the permutation dot product for duality. This applies also for $p$ dividing the degree. The lift bases can be chosen with
$$
                     \xi=(\rho_t\rho_u^{-1}-1)/p\bmod p
                             \in Z^1(\mathbf Q,\mathcal D)
$$
zero at $p$, by the local comparison. The difference cocycle on the induced representation acts only on $M$.

For any two split input rows take the corresponding cocycles $a,b$ and the identity coefficient $h$ of the corresponding row contraction of (2). Use local Kummer lifts $L_t,L_u$ of $a$ with the same residual representative. In the notation of §§2,4 of the comparison theorem the local contribution to the difference of pairings is the invariant of
$$
                        \xi\cup h-\langle D\cup b\rangle,\qquad
                              D=(L_t-L_u)/p,\quad dD=-\xi\cup a .          \tag{8}
$$
Indeed the global cochain lift difference cancels against its correcting cochain, as there. This calculation is on the rational group with the induced pairing, so it uses no prime-to-$p$ descent. Under (3) change the two lifts of $a$ by the coboundaries of the same lift of $z$ in the chosen bases. Then $D$ changes to $D-\xi\cup z$. This first change leaves (8) unchanged. The change of $b$ by $-dw$ contributes only the coboundary $-d\langle(D-\xi\cup z)\cup w\rangle$ using the displayed differential. Thus (8) may be computed on the indicated local representatives.

At $p$ use identical lifts of the zero local class after the strict identification. At all finite places away from $p,t,u$ use inflated local representatives, primitive and lifts, giving invariant zero. For the lifts even at a ramified permutation action, the inertia invariants lift surjectively by orbit sums since the coefficient lattices of the receiving varieties are unramified there. Lift the Frobenius value in the invariants to obtain an inflated cocycle. Under local Shapiro this is unramified at the places upstairs, hence Kummer by good reduction. At the places of (5) the primitive condition is exactly (3).

At $i=t,u$ take zero local representatives and lifts. The corrected primitive is $h-z\cup_\star b$ with $a=dz$. It is an unramified cocycle. Its class is read from the $\ell_i^2$ coordinate of its Frobenius value. This coordinate pairs with the lower-left component of $\xi$, which is $\Lambda_p([t]/q_p(t)-[u]/q_p(u))$ by the rigidity theorem. Local reciprocity with an unramified character gives exactly the factors $\lambda_i$ in (7), with a common fixed sign and pairing scalar absorbed into $\epsilon$. The Frobenius correction is the identity coefficient contraction of (6) with the second row of $b_i$, giving the term $b_iD_i^{-1}b_i^*$. This proves assertion 1 by alternation. In particular (7) does not depend on the Frobenius representatives: compare two choices on $P=b I_r$ split at both primes. All finite reductions agree and $b$ is invertible over $D_R$.

## 3. Distribution of the matrix

All the data in (7) range in compact sets, with continuous inversion on the relevant denominators. Indeed $\bar\sigma_t$ lies in the compact set with prescribed $f,e$, and the eigenprojections on $M$ take finitely many values. The weighted valuation topology on integral coefficients is the inverse limit topology as in §1 of the matrix of fractions. Thus weak convergence of the joint Frobenius data follows from finite Chebotarev, averaging over the conjugates of a representative. Each finite set of coefficient projections factors through a finite Galois quotient by continuity, and is unramified at the varying primes. The resulting law of $\Theta_t$ is the law for the primes themselves by the independence just proved.

Fix a finite level $j\ge\max(h,e+1)$ and a rational Frobenius representative $\sigma$. Let $\alpha,\beta$ belong to the subgroup fixing $K_j K_p$. Multiplication of $\sigma$ on the left by $[\alpha,\beta]$ leaves its prescribed class and the level-$j$ values of $\bar\sigma,\rho_M(\sigma),b_t$ unchanged. By (2) the increment of $H(\sigma)$ is
$$
                  - A(\alpha)\star A(\beta)+A(\beta)\star A(\alpha)
$$
with the indicated coefficient contraction and matrix row indices. This follows by evaluating the differential on the subgroup where the coefficients are trivial and noting that $A([\alpha,\beta])=0$ there at this level. Applying $\ell_t^2$ gives the same wedge of $\ell_t$-evaluations. We verify that these evaluations suffice for the **full** $W_j$.

For $a\in W_j$ the map $\alpha\mapsto\ell_t(a(\alpha))$ on this subgroup has kernel in the space of classes exactly the restriction kernel to $K_j K_p$. Here the cocycle becomes an ordinary homomorphism on the subgroup. Its image is stable under $G_{K_j}$ by normality and the cocycle law. The action of $G_{K_j}$ on $M$ contains the nontrivial unipotent subgroup: otherwise $\mathbf Q(M)\subset K_j$ since the image of $G_{K_j}$ is normal and every nontrivial normal subgroup of the full affine group on $\mathbf F_p$ contains the translations. This full affine image follows from the residual theorem. The containment is impossible, since it would give a quotient of $\Delta_j$ cyclic of order $p-1$ via the cyclotomic character, whereas its prime-to-$p$ abelian quotients factor through the dihedral $N$ of abelianization of exponent two. Every nonzero unipotent-stable subspace contains the rational line, on which $\ell_t$ is nonzero. This proves the kernel assertion. Consequently these evaluations realize every functional on the quotient by the restriction kernel, by finite-dimensional linear duality and additivity in $\alpha$.

By (5) of the full fine source, the identity coefficient on two rows of the increment above is the sum over $\Delta_j$ of the wedge on the transported classes. Indeed the coefficients of $A(\alpha)$ are precisely their values with the $M$ action included, and $\ell_t$ tests the same functional on each transported class. Thus products of commutators give all traces of alternating forms on the indicated quotient of $W_j$. The map $j_j$ in (2) of the full fine source kills the restriction kernel. Every invariant alternating form on its target $B_j^r$ is a trace, as in §2 of [the density theorem](R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md), by using a single regular source coordinate in the first argument and antisymmetrizing. Pulling back and absorbing the nonzero scalar $\lambda_t$ therefore realizes every increment $C_{*,j} Z_j C_{*,j}^*$ for the integral numerator $\lambda_t h_t$, with $Z_j$ skew over $B_j$.

For clarity the finite counting is on Frobenius elements, not on a choice of a single representative per conjugacy class. On each fixed fiber of the prescribed finite data, including $\rho_M(\sigma)$, the products needed for any stated translation can be held fixed since the projection $\ell_t$ is fixed. Left multiplication is a bijection preserving those data and the denominator and $b_t$ at this level. Thus the distribution of the projected joint data is invariant under the corresponding translations of the numerator. Passing to the inverse limit gives invariance for the full integral data, and (7) transfers it to (1). This proves assertion 2.

# R3332 — Every fixed dyadic reduction profile of the two original points occurs with trivial halving and Gaussian Frobenius at an exact geometric density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-fixed-dyadic-reduction-profile-of-the-two-original-points-occurs-with-trivial-halving-and-gaussian-frobenius-at-an-exact-geometric-density.md)。以下保留全部证明正文。

# Every fixed dyadic reduction profile of the two original points occurs with trivial halving and Gaussian Frobenius at an exact geometric density

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, and fix two independent rational points $P,Q$. Write $\mathcal O_2=\mathcal O\otimes\mathbf Z_2$, the unramified quadratic integer ring. Fix a finite Galois extension $B/\mathbf Q$ containing $K$, the Gaussian central marking field, the two halving fields and $A[2^s]$, with $s\ge1$. Arbitrary further fixed markings can be included in $B$. For any two independently specified $t_P,t_Q\in A[2^s]$ and all sufficiently large $k$ relative to $B,s,P,Q$, there is an exact density among prime ideals $v$ of $B$ at which the following statements hold:
$$
 \begin{split}
  &\operatorname{ord}_2(\psi_B(v)-1)=k,\\
  &(\bar P)_{(2)}=\bar t_P,\qquad
                (\bar Q)_{(2)}=\bar t_Q .
 \end{split}                                                             \tag{1}
$$
Here the subscript means projection to the full two-primary subgroup of the group of points of the residue field. The comparison uses the actual specified torsion sections. The density is
$$
                              I_B\,4^{-3k},                               \tag{2}
$$
where $I_B$ is the fixed finite index of the joint dyadic affine image over $B$ in $\mathcal O_2^2\rtimes\mathcal O_2^\times$. It is independent of the two targets. More precisely, requiring $(\psi_B(v)-1)/2^k$ to lie in any one fixed unit residue class modulo $2^j$, $j\ge1$, divides (2) by $3\cdot4^{j-1}$. Degree-one prime ideals suffice in (2). Their rational primes are ordinary and split completely in $B$, with trivial halving of both actual rational points and trivial Gaussian central Frobenius.

In particular any compatible finite system of dyadic reductions, exact orders and residual relations on fixed CM combinations of these two points and finitely many dyadic translates can be realized entirely in this split class, provided its chosen two-primary target points and translates are rational over $B$. This includes targets giving independent reductions in $A[2]$ itself: those reductions can nevertheless be divisible by two in $A(\mathbf F_p)$. The [shifted height sieve](../notes/2026-12-13-torsion-translates-couple-the-two-actual-halving-obstructions-to-any-prescribed-depth-of-the-linear-cm-frobenius.md) prescribes the relation between the two genuine halving translations and one dyadic Frobenius digit at primes of primitive rational logarithm. Equation (2) shows which part could still hold with both halving translations zero, even after prescribing all bounded two-primary data on the original points. It imposes no condition on the logarithm at the moving residue characteristic or on the full odd-order part of a reduction.

## The joint affine image is open

The rationally independent points are $\mathcal O$-independent over $K$. A nontrivial $K$-linear relation on the two points in $A(K)\otimes\mathbf Q$ would make one a $K$-multiple of the other. Conjugation fixes both points, hence the multiple would be rational. Work first with a basis $S_1,S_2$ of the saturation of their $\mathcal O$-span in the free part of $A(K)$. This is possible since $\mathcal O$ is a PID. Choose actual lifts in $A(K)$. There is no $K$-rational two-torsion since $225$ is not a cube in $K$ (its valuation at the prime above five is two). In fact the splitting field over $K$ of the two-torsion is cyclic cubic: $K$ contains the cube roots of unity and the roots of $x^3=-225$ give precisely $K(\sqrt[3]{225})$.

Let $K_\infty=K(A[2^\infty])$. Its linear image $G\subset\mathcal O_2^\times$ is open by CM reciprocity. Explicitly, principal ideals with generator one modulo the fixed Hecke conductor act on the dyadic module by that generator, giving an open principal unit subgroup. The residual image is the full group $\mathbf F_4^\times$ by the preceding cubic field. Pick $\eta\in G$ with nontrivial reduction. As $G$ is abelian and $\eta-1$ is invertible on $A[2]$, the central element cohomology identity gives $H^1(G,A[2])=0$. Thus a point of $A(K)$ divisible by two over $K_\infty$ was already divisible over $K$.

Let $H$ be the image of the two simultaneous Kummer translations over $K_\infty$ for $S_1,S_2$, in $\mathcal O_2^2$ after fixing a CM Tate basis. It is a closed $\mathbf Z_2$-module stable under multiplication by $\eta$, by conjugation on Kummer translations of $K$-rational points. Since $\eta\bmod 2$ generates $\mathbf F_4$ over $\mathbf F_2$, one has $\mathbf Z_2[\eta]=\mathcal O_2$ (the two residues $1,\eta$ lift a $\mathbf Z_2$-basis). Hence $H$ is an $\mathcal O_2$-module. If its image modulo two in $\mathbf F_4^2$ were proper, there would be a nonzero linear functional annihilating it. Lifting the two coefficients of that functional to $\mathcal O$ would give a nonzero combination of the basis points modulo two whose Kummer restriction is zero over $K_\infty$. This contradicts the preceding descent and saturation. Thus $H=\mathcal O_2^2$ by Nakayama. Returning to $P,Q$ applies an integral matrix nonsingular over $K$, with additional rational torsion of odd order having a rational compatible dyadic division tower. Their translation image is consequently open as well.

The whole affine image has finite index since both its linear quotient and its translation subgroup have finite index. Restriction from $K$ to the fixed $B$ preserves finite index. Write $\Gamma_B$ for the resulting open subgroup. There is an integer $D$ such that it contains all affine elements $(g,h)$ with $g\in1+2^D\mathcal O_2$ and $h\in(2^D\mathcal O_2)^2$. A change of the compatible division origins conjugates the affine image integrally and leaves its index unchanged.

## Counting the actual residue groups

Use the same Tate basis to write a torsion target $t_i$ as $z_i\bmod\mathcal O_2$ in $K_2/\mathcal O_2$, where $K_2=\mathcal O_2[1/2]$ and $z_i\in2^{-s}\mathcal O_2$. At a good prime away from two, let $(g,h_P,h_Q)$ be an arithmetic Frobenius in the affine tower. If $\operatorname{ord}_2(g-1)=k$, the required two congruences in (1) are exactly
$$
                    h_i\in(g-1)z_i+2^k\mathcal O_2,\qquad i=P,Q.       \tag{3}
$$
Indeed in the Kummer group of the finite residue field the image of a torsion vector $z\bmod\mathcal O_2$ is $(g-1)z\bmod(g-1)\mathcal O_2$. The odd-primary part has zero dyadic Kummer class. Since the nonzero scalar $g-1$ is invertible on $K_2$, the class recovers the entire two-primary projection. Shifting a division origin changes the translation by an element of $(g-1)\mathcal O_2$ and leaves (3) unchanged.

Take $k\ge D+s$. All affine elements satisfying (3) with the required valuation lie inside $\Gamma_B$, since both centers lie in $2^D\mathcal O_2$. The conditions are conjugacy-stable there: a linear change in $\Gamma_B$ fixes the two specified torsion points over $B$, and a change of origin contributes a multiple of $g-1$. They are finite congruence conditions. Haar probability on the full affine group is the product of normalized probability on its scalar unit group and additive probabilities on the two copies of $\mathcal O_2$. The scalar shell has measure $4^{-k}$, since an additive shell of exact valuation $k$ has measure $(1-1/4)4^{-k}$ and the ambient unit group has additive measure $1-1/4$. Each of (3) has measure $4^{-k}$. The product is $4^{-3k}$, multiplied by $I_B$ on normalizing to $\Gamma_B$. Subdivision by the unit residue in the scalar shell gives equal measure to its $3\cdot4^{j-1}$ possibilities. Chebotarev in the finite joint quotient proves both assertions. Rational residue degree greater than one contributes zero prime-ideal density over $B$, so degree-one primes retain this density.

For targets of increasing depth one may enlarge $B$ to contain the desired torsion points and then apply the formula with that field’s index and open-neighborhood bound. Formula (2) alone does not give uniform distribution on the set where the original rational $p$-adic logarithm is primitive.

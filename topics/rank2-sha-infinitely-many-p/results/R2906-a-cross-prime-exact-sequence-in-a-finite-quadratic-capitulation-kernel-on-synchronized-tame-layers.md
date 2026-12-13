# R2906 — A cross-prime exact sequence in a finite quadratic capitulation kernel on synchronized tame layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-cross-prime-exact-sequence-in-a-finite-quadratic-capitulation-kernel-on-synchronized-tame-layers.md)。以下保留全部证明正文。

# A cross-prime exact sequence in a finite quadratic capitulation kernel on synchronized tame layers

Use the rank-two $E:y^2=x^3+5x^2-12x$ and the common prime discriminant $D=-d$ of R2894. Let $H=\mathbf Q(\sqrt D)$. We take the real-connected quotient by the rational two-torsion,
$$
 B:\ y^2=x(x^2-10x+73),\qquad A=B^D .
$$
For the coefficient primes $p$ retained in R2898, $A$ has rank zero on all the pro-$p$ layers allowed there (isogeny of degree two). We construct abelian tame $p$-extensions $K/\mathbf Q$ on which a finite subgroup of $\Sha(A/K)[2^\infty]$ detects the new rank of the **original** curve, and identifies the residual two-torsion of its original usual group.

For any $u,b\ge1$ we can choose $G=\operatorname{Gal}(K/\mathbf Q)\simeq(\mathbf Z/p^b)^u$ with $u$ distinct prime conductors as in R2898, each completely split on $E[p^b]$. Choose any primitive $g\in G$. The four rational primes $2,3,73,d$ are unramified with **the same** Frobenius $g$. Write $C=\langle g\rangle$ and $e=1-|C|^{-1}\sum_{c\in C}c$ in $\mathbf Z_2[G]$. Its image consists of the characters nontrivial on $C$, a proportion $1-p^{-b}$ of all geometric characters. Then the common identification of the two-torsion gives an equality of ordinary Selmer **subspaces** of $H^1(K,B[2])$ and a canonical exact sequence
$$
 \begin{split}
 e\,\mathrm{Sel}_2(A/K)&=e\,\mathrm{Sel}_2(B/K),\\
 0\longrightarrow e(B(K)/2B(K))&\longrightarrow e\,\Sha(A/K)[2]
                   \longrightarrow e\,\Sha(B/K)[2]\longrightarrow0.       \tag{1}
 \end{split}
$$
The first subgroup in the second line is exactly the kernel of restriction on the *entire* projected two-primary group of $A$ to $KH$. Under the quadratic identification of the curves there, one has
$$
 \begin{split}
 e\ker(\Sha(A/K)[2^\infty]\to\Sha(B/KH)[2^\infty])&\simeq e(B(K)/2B(K)),\\
 e\ker(\Sha(B/K)[2^\infty]\to\Sha(B/KH)[2^\infty])&=0,\\
 \operatorname{res}\,e\Sha(A/K)[2]&=\operatorname{res}\,e\Sha(B/K)[2].
                                                                    \tag{2}
 \end{split}
$$
In fact $\Sha(A/K)$ is finite and its $p$-primary part is zero. The group supplying the top middle term of (1) is thus a finite usual group at an independent coefficient prime. These assertions can be realized for a whole finite block of the retained coefficient primes with the *same list of tame primes*, even with specified original affine Frobenius readings above the identity linear part.

## Exact synchronization at the four old primes

For a block of distinct large $p$ and depths $b_p$, set $M=\prod p^{b_p}$ and $F=\mathbf Q(\mu_M)$. Let $U$ consist of the original linear and optional usual Selmer affine fields at these depths. Its maximal solvable subfield is $F$, as shown in R2898 using perfection of the affine commutator; it is unramified at $d$. The field
$$
 W=F(2^{1/M},3^{1/M},73^{1/M},d^{1/M})
$$
has Galois group $(\mathbf Z/M)^4$ over $F$ after a root of unity is chosen. Indeed the four different rational primes are unramified in $F$, so their valuations give independent classes of full order $M$. This is a solvable Galois field over $\mathbf Q$. Thus $U\cap W=F$ and $[UW:U]$ is odd. A quadratic character of $\operatorname{Gal}(UW/\mathbf Q)$ kills the odd normal subgroup over $U$. It follows that $H$ is independent of $UW$, because $H$ ramifies at $d$.

For $j=1,\ldots,u$ take distinct auxiliary primes $q_j$ by Chebotarev. Require splitting in $F$, a prescribed Frobenius in $U$ above the identity on every original division field, and inertia degree two in $H$. In $W/F$ specify the four coordinates to be the **same** scalar, with $p$-part the $j$th coordinate of the desired vector $g_p$. Pick a prime above $q_j$ realizing the chosen representative. The $M$th power residue symbol at this prime defines a surjective cyclic ray character of $(\mathbf Z/q_j)^\times$ to $\mu_M$. Its value on each old rational prime is the Frobenius action on the corresponding radical. Using these characters to choose the coordinate generators of the tame cyclic fields gives the desired four identical Frobenius vectors. The fields of distinct prime conductor have independent cyclic factors. In each $p$-part the chosen primes are allowed for $A$ by R2898: on $A[p]$ their Frobenius is $-I$. The cyclic factors and their compositum are real because their degrees are odd.

By R2898 the companion $E^D$ has zero usual $p$-Selmer groups and rank zero over every such $K$, and so does its prime-to-$p$ isogenous $A$. For all sufficiently large $p$ in the construction $A(K)_{\rm tors}=A(\mathbf Q)_{\rm tors}=\{0,(0,0)\}$. To recall the uniform torsion argument, at large $\ell$ every quadratic twist of the fixed non-CM $B$ retains $\mathrm{SL}_2(\mathbf F_\ell)$, so every nonzero point of order $\ell$ has even degree $\ell^2-1$. At the finitely many remaining $\ell$, avoid coefficient primes dividing $|\mathrm{GL}_2(\mathbf F_\ell)|\ell$. No new $\ell$-primary torsion can then occur over $K$. The fixed $B$ has only finitely many torsion points of degree at most two, so for our increasing prime discriminants its torsion over $H$ is rational. Its rational anti-invariant torsion is precisely $B(\mathbf Q)[2]$, which consists of the origin and $(0,0)$.

For every character of $G$, the weight-two central value of $A$ twisted by that character is nonzero. Apply R2898's integral group-ring unit at the product of the actual prime conductors of the character, including its primitive specialization, or use R2894 at conductor one; isogenous curves have the same $L$-function. The rank-zero Kato theorem for abelian twists now gives finiteness of $\Sha(A/K)$ (in particular its two-primary group), by the character decomposition up to isogeny. One precise statement and references to Kato's Corollary 14.3 occur in W. Stein, [*Shafarevich–Tate groups of nonsquare order*, Theorem 1.1(2) and the proof of Theorem 2.14](https://wstein.org/papers/nonsquaresha/final2.pdf). For full-group finiteness one may also pass through the finite isogeny from the product of the isotypic abelian varieties to the Weil restriction; the kernels and cokernels on usual groups are finite. At coefficient $2$ the character decomposition here uses only division by odd integers.

## Cancellation of the local norm defects

Identify $B[2]=A[2]$ by the quadratic twisting isomorphism. Write $T_v$ and $T'_v$ for their two usual Kummer subspaces at a place of $K$. Kramer's local intersection theorem identifies
$$
 T_v/(T_v\cap T'_v)\ \simeq\
 B(K_v)/N_{(KH)_w/K_v}B((KH)_w).
$$
There is a parallel identification for $A$. These statements are equivariant for the decomposition groups. See B. Mazur and K. Rubin, [*Ranks of twists of elliptic curves and Hilbert's tenth problem*, Lemmas 2.9–2.11](https://arxiv.org/pdf/0904.3709), including the local good unramified and real cases.

At a real place the discriminant of $B$ and of its twist is negative, so both local subspaces are zero. At every place of good reduction unramified in $KH/K$ the subspaces agree. This leaves only places above $2,3,73,d$. At any of the three odd rational primes on this list the local Kummer groups each have dimension at most two, because at odd residue characteristic their dimension is the dimension of the rational two-torsion. The odd cyclic decomposition group of order a power of $p\ge5$ acts trivially on spaces of dimension at most two over $\mathbf F_2$, since $|\mathrm{GL}_2(\mathbf F_2)|=6$.

At a dyadic place $KH/K$ is unramified quadratic or split, and the completion of $K/\mathbf Q$ is itself unramified. The quadratic norm surjects on the identity component subgroup $B_0(K_v)$ of the Néron model. On its successive positive formal filtration quotients this follows from surjectivity of residue-field trace and completeness. On the connected special fiber it follows from Lang's theorem and the norm for the finite cyclic extension of residue fields (on the finite group the two Tate cohomology orders agree). Hensel lifting then gives the claim for the whole identity component subgroup. The same argument holds for $A$. Both curves have potentially good reduction at $2$: for $B$ the short equation gives $v_2(c_4)=4$ and $v_2(\Delta)=10$, and the twist is unramified. A potentially good additive elliptic component group has geometric order at most four, unchanged by unramified base extension; the good case has trivial component group. Therefore each dyadic norm defect has dimension at most two, and again its decomposition group acts trivially. This deals with the defect even though the dyadic Kummer subspace itself can have large dimension.

At all four old rational primes the common decomposition subgroup is $C$, so inducing any of their defect modules up to the abelian group $G$ still has trivial $C$-action. The idempotent $e$ annihilates them. A global class satisfying the projected local conditions for one curve therefore satisfies those for the other, yielding the first equality of (1). Now $e(A(K)/2)=0$ by the rank and torsion calculation. The two Kummer exact sequences give the indicated exact sequence canonically.

## Exact restriction kernels

Use the twisting isomorphism $A_{KH}\simeq B_{KH}$, and denote the nontrivial element of $\operatorname{Gal}(KH/K)$ by $\tau$. Inflation-restriction identifies the kernel on the Weil–Châtelet group of $A$ with
$$
 H^1(\langle\tau\rangle,A(KH))\simeq B(K)/(1+\tau)B(KH),
$$
because the action on the twist becomes $-\tau$. The analogous kernel for $B$ is
$$
 \ker(1+\tau:B(KH)\to B(KH))/(1-\tau)B(KH).
$$
In the latter formula the numerator identifies with $A(K)$, a group of order two with trivial $G$-action, so the whole projected kernel vanishes. Moreover $(1-\tau)B(KH)\subset A(K)$ and hence the quotient $B(KH)/B(K)$ is a trivial $G$-module killed by two. It follows that the $e$-parts of $B(KH)\otimes\mathbf Z_2$ and $B(K)\otimes\mathbf Z_2$ are equal. Norm on that common part is multiplication by two. Thus on the twist side the entire projected Weil–Châtelet kernel identifies with $e(B(K)/2)$ and has exponent two.

This whole kernel is everywhere locally trivial. Indeed the class corresponding to $P$ is locally trivial exactly when $P$ is a local norm; after projection by $e$ all the local norm defects above vanish. Equivalently, in (1) the connecting homomorphism is the image of the usual Kummer cocycle of $P$ for $B$ inside $\Sha(A/K)[2]$. To check this explicitly, for $2Q=P$ the cocycles $h\mapsto hQ-Q\in B[2]$ agree on $G_{KH}$ with the coboundary of $Q$ in $A$. Subtract that twisted coboundary globally; on the nontrivial coset the residual cocycle takes the value $2hQ=P$. This is exactly the class of $P$ in the norm quotient just computed. Finally the two restrictions of any common Kummer cocycle coincide over $KH$, which proves the last equality in (2).

In the cyclic case $u=1$, $e=1-|G|^{-1}\sum_{h\in G}h$ removes only the trivial constituent. The dimension of the kernel in (2) is exactly $\operatorname{rank}E(K)-\operatorname{rank}E(\mathbf Q)$: $B(K)[2]$ is rational of order two since $K$ is real, and the two curves are isogenous. If an original usual class of order $p^a$ capitulates in this cyclic $K$, the norm-polynomial argument of R2902 forces at least $p^a-1$ new dimensions. Hence the actual **finite** group $\Sha(A/K)$ has a specified subgroup in its quadratic restriction kernel of order at least $2^{p^a-1}$, while $\Sha(A/K)[p^\infty]=0$. Formula (1) gives the sharper exact order
$$
 |e\Sha(A/K)[2]|=
 2^{\,\operatorname{rank}E(K)-\operatorname{rank}E(\mathbf Q)}
 \,|e\Sha(B/K)[2]|.
$$
There is no assumption of finiteness for the original $\Sha(B/K)$ in this formula. The construction prescribes many real cyclic fields satisfying the local conditions. Capitulation of a particular original class in one of them is an additional arithmetic condition.

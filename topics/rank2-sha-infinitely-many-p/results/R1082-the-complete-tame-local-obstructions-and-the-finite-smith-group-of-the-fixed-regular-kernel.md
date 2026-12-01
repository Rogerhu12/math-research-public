# The complete tame local obstructions to descending a division and the finite Smith group of the fixed regular norm kernel

**已证明。** 在固定短分裂范数核 $A$ 的同一度 $p$ 强惯混合域上，通常 $\Sha$ 模可除子群的每个类都有真正不变的通常代表，并降为基域上的 Weil–Châtelet 类。基域代表在原强惯标以外局部平凡。全部强惯地方的奇异值满足一条实际点格给出的正交条件；改变不变代表和下降只能再改一条真实横截循环模。这给出整个有限群的分圆初等因子，并准确记录上层 $p^2$ 根在基域缺少的通常条件。

Use the fixed $A/K$, regular degree-$p$ circle $J$, strongly marked $D/K$ of degree $p$, and the finite quotients $S_K,S_D$ of [the exact power of $p$ result](R1082-a-fixed-regular-norm-kernel-gains-one-exact-power-of-p-on-the-same-strong-mixed-fields.md). Write $G=\operatorname{Gal}(D/K)=\langle h\rangle$, $X=h-1$, $z$ for the regular uniformizer, $\mathcal O=\mathbf Z_p[\zeta_p]$ for the regular action, $e=p-1$, and $r$ for the number of strong primes of $K$ in the old conductor and the new strong mark together. Put $R=\ker(N:\operatorname{Res}_{D/K}A\to A)$ and $M_B=B(K)\otimes\mathbf Z_p$ for a variety over $K$. The established fixed regular theorem gives $M_A$ and $M_{A^\vee}$ free of rank one over $\mathcal O$, and $S_K=\Sha(A/K)[p^\infty]$ finite and killed by $p$. The previous result gives $p S_D=\operatorname{res}S_K$, with restriction injective also for the dual.

## The relative group and actual invariant descent

The coefficient $R[X]$ is $A[p]$ in the diagonal. The $z$-socle of $\operatorname{Sel}_X(R/K)$ injects into the original single transverse line $k\beta$ for $E[p]$. In detail its representatives in $H^1(K,A[z])=H^1(K,E[p])$ are unique by the residual filtrations and $H^0(K,E[p])=0$. At a strong mark the regular circle splits and $A$ is a product of good elliptic curves. The degree-$p$ relative $X$-condition there is transverse in every point coordinate: for a residue $T$ of order $p$ in each factor, the actual $X$-division by the array $jT$ has zero value on the chosen Frobenius. The split coefficient inclusion for the regular label therefore reflects transversality to $E[p]$. At the regular conductor all the residual cohomology of $E[p]$ vanishes. At an unramified place the relative $X$-condition is the ordinary $A[p]$ condition; its preimage on $A[z]$ is again finite by the common map to $H^1(K_v,A)$. At $p$ here both field labels are unramified and split over unramified extensions; unramified finite descent for their full integral formal groups applies. Thus the indicated socle has dimension at most one. Since $R[X]$ is killed by $p$, the entire module has order at most $p^e$.

Over $\mathbf Q_p$, the relative variety $R$ has the $e$ mixed factors nontrivial on both circles. Each has compact Selmer rank one over the degree-$e$ cyclotomic order, also in a missing point direction. Thus its entire compact Selmer group has rank $e$ over the strong cyclotomic order with uniformizer $X$. Its reduction at $X$ has order $p^e$ and embeds in the true $X$-Selmer group. The upper bound is an equality, so
$$
 \operatorname{Sel}_X(R/K)=\mathcal S_K(R)/X\mathcal S_K(R)
 \simeq \mathcal O/p,\qquad \Sha(R/K)[p^\infty]_{\rm nd}=0.
$$
The displayed isomorphism on the right concerns the regular $\mathcal O$-module, whose socle was just computed. Multiplication by $h-1$ on $\operatorname{Res}_{D/K} A$ factors integrally through $R$. Consequently $h-1$ kills $S_D$.

Write $\Sigma=\Sha(A/D)[p^\infty]_{\rm div}$. Its rational Tate module has no trivial $G$-part. Indeed the trivial rational projection is the base-change contribution from $A/K$, which has finite $\Sha$; the same follows by rational norm and restriction. Thus $h-1$ is an isogeny on the divisible group $\Sigma$ and is surjective. Cyclic cohomology gives $H^1(G,\Sigma)=0$. Every class of $S_D$ therefore has an actual $G$-invariant representative in the usual $\Sha(A/D)$, even with missing mixed point components.

For such a representative, Hochschild–Serre places the obstruction to global Weil–Châtelet descent in $H^2(G,A(D))$, trivial at every place by local triviality of the representative and naturality. Its $p$-part is $M_A/N_{D/K}(A(D)\otimes\mathbf Z_p)=M_A/pM_A$. Here the norm on compact Selmer lands in $p\mathcal S_K(A)$ and $\mathcal S_K(A)=M_A$; norms of restrictions attain $pM_A$. This quotient injects into the sum of local norm quotients at the strong marks, since the finite point evaluations modulo $p$ detect the whole point group there by strict vanishing, and the local norm reduces to multiplication by $p$. Thus the global obstruction vanishes. Taking $p$-parts in the descent, set
$$
 \mathcal W=\{u\in H^1(K,A)[p^\infty]:\operatorname{res}_D u\in\Sha(A/D)\}.
$$
We have proved that $\mathcal W\to S_D$ is surjective.

## Its kernel is one genuine transverse module

The image of $\operatorname{Sel}_X(R/K)\subset H^1(K,A[p])$ in $H^1(K,A)$ is injective. A class with zero image would come from an $A(K)$-point modulo $p$. Its elliptic-product values at every strong mark would be both finite and transverse, hence zero. Strict vanishing forces the class to be zero. The restriction of its Weil–Châtelet image to $D$ is divisible: represent the $X$-Selmer class by a compact relative lift as above. In the split geometric array its elliptic restriction comes from the compact image of $(p/X)$ times that lift, by the integral transition from $p$ to $X$ in the relative norm kernel. Equivalently the inclusion $R[X]\to R[p]$ is the coefficient inclusion attached to the point map $p/X$.

Conversely let $u\in\mathcal W$ have divisible restriction. Then $p u=\operatorname{cor}\operatorname{res}u=0$ since the base usual group has no divisible subgroup. Lift $u$ to $b\in H^1(K,A[p])$. The restriction of $b$ is finite over $D$ and can be represented by a compact class modulo $p$ by the Kummer sequence. The integral compact splitting from the preceding result lets us subtract $b_0\in M_A/p$ so that $\operatorname{res}(b-b_0)$ comes from $\operatorname{Sel}_p(R/K)$. Its unique lift to $H^1(K,R[p])$ is $\Delta(b-b_0)$, the diagonal under $R[X]\hookrightarrow R[p]$. Its local finiteness for $R[p]$ implies that $b-b_0$ itself satisfies the $R[X]$-Kummer conditions: the two coefficient inclusions into $R$ give the same local Weil–Châtelet class. This proves the kernel assertion without any choice of the missing rational-character set.

## The complete local rows

At a strong mark $v$ the local restriction kernel on $H^1(K_v,A)[p^\infty]$ is $A(k_v)[p]$, via the value of a tame cocycle on an oriented generator of $\operatorname{Gal}(D_w/K_v)$. Good reduction, total ramification and residue characteristic prime to $p$ remove the formal group; on the residue points the local group acts trivially. At an unramified good place this local restriction kernel vanishes: its local dual is the norm cokernel of $A^\vee$, zero by unramified norm surjectivity. At fixed bad places use the prime-to-$p$ component groups; at the conductor of $J$, $H^1(K_v,A)[p]=0$ since the filtration of $A[p]$ by $E[p]$ has vanishing local $H^1$. Hence restriction to $D$ kills the localization of a global $p$-primary Weil–Châtelet class precisely when all of its rows are in
$$
 \mathcal L=\bigoplus_{v\mid mt} A(k_v)[p]\simeq(\mathcal O/p)^{2r}
$$
with zero rows elsewhere. The last isomorphism uses splitting of $J$ at all strong marks and both rational $p$-torsion directions in the residue curve. By local duality each summand pairs perfectly with $A^\vee(K_v)/p$, equivalently with its quotient by the local norm from $D_w$.

The image of $\mathcal W$ in $\mathcal L$ is exactly the annihilator of the finite evaluations of $M_{A^\vee}/p$. One inclusion is reciprocity. For surjectivity apply the $p$-part of the Cassels–Tate dual exact sequence: a family of local classes comes from a global Weil–Châtelet class if it annihilates the completed global dual point group, since the base $p$-primary usual group is finite. Any resulting preimage lies in $\mathcal W$ by the local criterion. [Milne, *Arithmetic Duality Theorems*, second edition, I, Theorem 6.26(b), p. 92](https://www.jmilne.org/math/Books/ADTnot.pdf). The evaluated $M_{A^\vee}/p$ is a primitive copy of $\mathcal O/p$ in the dual local array, because it is an injective map from that cyclic module into a free one. An injection here has a unit coordinate, as is seen on its unique socle. The annihilator is thus free of rank $2r-1$ over $\mathcal O/p$. The local rows of the preceding transverse kernel form another primitive copy of $\mathcal O/p$ in this annihilator. Indeed this transverse module injects into the rows, by trivial intersection with the base usual group. The same socle argument splits it as a direct summand.

Denote the latter module of rows by $B_{\rm tr}$. We have an exact sequence of actual local obstruction classes
$$
0\longrightarrow S_K \xrightarrow{\operatorname{res}} S_D
 \longrightarrow \operatorname{Ann}(M_{A^\vee}/p)/B_{\rm tr}
 \longrightarrow 0,\qquad
 \operatorname{Ann}(M_{A^\vee}/p)/B_{\rm tr}\simeq(\mathcal O/p)^{2r-2}.
$$
Every element in the middle can be read using an actual invariant representative and a genuine global descent. The quotient by $B_{\rm tr}$ accounts for both ambiguities. In particular, for $pY=\operatorname{res}\alpha\ne0$ every descent has $pu=\alpha$, by corestriction of its actual invariant representative. Its row class modulo $B_{\rm tr}$ is nonzero. An everywhere usual descent of this $Y$ is impossible.

Finally write $S_K\simeq\bigoplus_{j=1}^b\mathcal O/(z^{\lambda_j})$. Because $pS_D=\operatorname{res}S_K$ and $p$ is a unit times $z^e$, the exact sequence determines the complete finite Smith group
$$
 S_D\simeq\bigoplus_{j=1}^b\mathcal O/(z^{e+\lambda_j})
 \ \oplus\ (\mathcal O/(z^e))^{2r-2-b}.
$$
Indeed $S_D/pS_D$ is free over $\mathcal O/(z^e)$ of rank $2r-2$; each of its cyclic factors therefore comes from an elementary length at least $e$. The excess lengths are precisely those of $pS_D$. The formula leaves the original elliptic $\Sha(E/K)$ separate from this auxiliary group.
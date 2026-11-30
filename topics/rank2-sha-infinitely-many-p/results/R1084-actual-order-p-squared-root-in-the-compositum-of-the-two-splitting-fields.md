# An actual order-\(p^2\) Weil–Châtelet root over the compositum of the two splitting fields

**已证明（原 bad-prime 假设下）。** 在同一辅助素数的两个分裂域的合成域中，原正号 usual 类在中间域上有一个真正的 $p^2$ 阶 Weil–Châtelet 根。其 $p$ 倍在所有循环子域都成为点。证明使用实际相对范数核的完整点格和 usual Sha 消失；新根本身的 usual 性仍须另证。

Use the original $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, and the finite-depth choices of [the one cyclic splitting field](R1084-one-cyclic-field-capitulating-both-original-protected-usual-directions.md), [the original point lattices](R1084-the-original-one-sided-integrated-axis-and-full-point-lattice.md), and [both old axis fields](R1084-both-original-axis-fields-and-the-exact-total-cyclic-cost.md). All original high-depth and splitting conditions are retained. This argument takes the **degree-$p$ reduction of the two old axes** after the larger precision has been used for constructing the classes.

## The precise compositum and the independent prime prescription

Let $U/K$ be the old elementary abelian $p$-plane with generators $s,t$. Write $C_0$ for the pure first-axis field, $F$ for the old degree-$p$ field in which both generators map to the same generator. The short generator $b=t s^{-1}$ of $U/F$ acts as $s^{-1}$ on $C_0$. The old cyclic kernel on $F$ has both protected coordinates primitive; neither $X_{1,p}$ nor $X_{2,p}$ is killed individually. Write $v_0$ for the genuine compact first-axis class over $C_0$ with $N_s v_0=X_1$ in the original normalization (absorb its fixed unit). Its augmentation multiples are actual completed $C_0$ points. At the later block $R_1$ the whole first-axis point augmentation lattice was frozen, through the required precision.

Choose the actual split-transvection prime $r$ in the reverse orientation, with $\lambda(X_1)=0$, $\lambda(X_2)$ and $\lambda(Z)$ units. Freeze the entire orbit of the true point $a=(b-1)v_0$ at $r$ modulo $p$. This is possible with the stated unit evaluations. Its saturated orbit lies in the norm-zero $C_0$ point lattice. In the full old field $L$, $X_{2,p}$ cannot become congruent modulo $p$ to a $C_0$ point: this would, by injectivity of restriction on $H^1(C_0,E[p])$, make it a point over $C_0$, contradicting the original exact pure-axis kernel. Also $Z$ is independent modulo $p$ from the saturated norm-zero $C_0$ points: a congruence lifts in $C_0$ by point saturation and applying the norm would give $pZ\in pN_{C_0/K}M_{C_0}=p^2M_K$. Here $M_T=E(T)\otimes\mathbf Z_p$. The same two arguments exclude every nontrivial linear combination modulo the frozen lattice, the $Z$ term being in $M_{C_0}$. The finite evaluation of $X_1$ itself can be set to zero together with this lattice: the original norm of $v_0$ is represented on $C_0$ modulo $p$ by the norm-zero point $((N_s-p)/(s-1))(s-1)v_0$. Thus the actual Kummer translations, the high elliptic primitive transvection, the prescribed old splitting and the study/bad ratio radicals can all be imposed exactly as in the [full split construction](R1084-the-full-split-transvection-source-with-prescribed-sha-corestriction.md). At working precisions above $p$, it suffices that $\lambda(X_1)=0\bmod p$ and that the resulting core $W$ is a unit multiple of $X_1$ modulo $p$. Only this residual equality is used below.

Take $D/K$ cyclic of degree $p^2$ with the two old generators mapping to the same long generator and the new $r$ generator to its $p$-th power. Set $M=UD$. Then
$$
 \Gamma=\operatorname{Gal}(M/K)=\langle A,B\rangle\simeq C_{p^2}\times C_p,\quad
 h=A^p,\quad H=\langle h\rangle,\quad M^H=U,
 \qquad G=\operatorname{Gal}(M/F)=\langle h,b\rangle\simeq C_p^2.
$$
Use $b=B$ in these coordinates. The old first, old second and new inertia images can be taken as $A,AB,h$. Define $K_0=M^{\langle A\rangle}$, the pure second degree-$p$ field; this field is separate from the earlier pure first field $C_0$.

All order-$p$ characters of $\Gamma$ are precisely the old characters on $U$. Every order-$p^2$ character has old label numerators $k,k+pj$ modulo $p^2$, $p\nmid k$, and new numerator $k$ modulo $p$. In particular it uses **both** old blocks. There are $p$ order-$p^2$ rational character components, all covered by the same physical transvection proof with the same bottom directions and the same true positive core $W_p$. Each has point multiplicity one and zero faithful $p$-primary Sha. Every degree-$p$ subextension of $M/F$ is either $U$ or one of these $p$ cyclic $p^2$ fields over $K$. Consequently
$$
 \alpha=\operatorname{res}_{F/K}X_{1,p}^{\rm WC}
$$
has order $p$ and is killed in each of them. No uncounted character with an omitted old block and active new prime enters this small compositum.

## The exact relative point lattice and the Hasse norm principle for these points

Put $V=M_M$, $V_0=M_U$ and $I=\ker(N_H:V\to V_0)$. On $\Gamma$ use the complete old integrated labels specialized to $A,AB$ and the new labels $[i]_h$. As in the cyclic proof the Kummer of this actual point over $LK[r]$ descends at high precision to $w'\in H^1(M,E[p^B])$ with core $W_B$. The element $h$ is in inertia at every old or new mark. Thus $(h-1)w'$ is usual everywhere. It kills the whole $U$ part and all remaining faithful components have zero $p$-primary Sha. Integral $p^3 e_\chi$ projectors through the genuine factors therefore make $p^3(h-1)w'$ a point Kummer. Saturation in the full solvable ring field, using absence of elliptic $p$-torsion, gives a true point representative to precision $B-3$. Its $H$-norm is divisible to this precision in $M_U$. Apply $1-N_H/p$ to obtain an actual $z_*\in I$ still representing $(h-1)w'$ modulo $p$ by taking $B>4$ in advance.

There is an integral orbital map $\mathbf Z_p[\Gamma]/(N_H)\to I$ sending $1$ to $z_*$. Modulo $p$ its source is $\mathbf F_p[x,y]/(x^{p^2-p},y^p)$ for $x=A-1$, $y=B-1$. It has the unique one-dimensional socle generated by $x^{p^2-p-1}y^{p-1}$. Acting on $z_*$ this gives
$$
 x^{p^2-1}y^{p-1}w'=N_\Gamma w'
   =\operatorname{res}_{M/K}W_p\ne0
$$
in finite cohomology. This is a nonzero **point Kummer** at this level, by the previous splitting fields and the injection on $E[p]$-cohomology into the solvable field. Every nonzero ideal meets the socle. Both rational ranks are $p^3-p^2$ by the enumerated faithful components, so the integral map is an isomorphism. In particular $I$ is free over $\mathbf Z_p[\langle b\rangle]$, also for any complement of $H$ in $G$; this follows by decomposing the group-ring basis after choosing the complement (it acts freely on $\Gamma/H$).

Let
$$
 \mathcal A=\ker\!\left(\operatorname{Res}_{M/K_0}E\longrightarrow
                              \operatorname{Res}_{U/K_0}E\right),\qquad
 \mathcal B=\ker\!\left(\operatorname{Res}_{M/U}E\longrightarrow E/U\right).
$$
Transitivity of Weil restriction takes the norm map itself to this displayed top norm, so $\mathcal A=\operatorname{Res}_{U/K_0}\mathcal B$ as abelian varieties, not merely up to isogeny. Over $K_0$ the extension $M/K_0$ is cyclic of order $p^2$, and $\mathcal A$ is its true faithful top norm kernel with coefficient ring $\mathcal O=\mathbf Z_p[\zeta_{p^2}]$, $\pi=\zeta_{p^2}-1$ and diagonal residual representation $\mathcal A[\pi]=E[p]$.

At each old or new marked place of $K_0$ the actual upper inertia contains $H$. At an old mark split in $K_0$ its long inertia is full; at an old mark ramified in $K_0$ the remaining inertia has order $p$. The new prime splits in $K_0$ and has inertia $H$. All these local extensions have unchanged residue fields on the indicated branches. As in the partial-inertia computation, to divide a tuple supported by $T$ on a single orbit of the inertia subgroup $\langle A^f\rangle$, take $Q_{k+1}-Q_k=P_k$, $Q_0=0$, indexed by $\mathbf Z/p^2$. Its top-group subsums are zero, its inertia difference across $f$ indices is $T$, and its remaining residue Frobenius fixes the chosen torsion coordinates. At each old place this gives the full two-dimensional transverse plane and at $r$ the one-dimensional transverse line on $E[p]$. At the other places the residual condition is the original usual finite one by the good unramified or prescribed split descent.

Apply Shapiro over $K_0/K$ and filter $k[\operatorname{Gal}(K_0/K)]$, $k=\mathbf F_p$, by its composition ideals. At every old mark the full upper transverse condition is literally zero on a chosen common residue Frobenius: the elliptic matrix is one, the residue Frobenius fixes the short field, and changing upper lifts by tame conjugation adds an exponent divisible by $p$ at the preset depth. In the induced regular module the restriction to every branch is zero on that same Frobenius, giving the identical condition on its subideals and on the successive simple quotients. At $r$ the short field is split. The finite-coordinate coboundaries in a subideal $J'$ are exactly $N E[p]\otimes J'$ since the fixed nontrivial unipotent has $F-1=N$; hence the transverse condition is reflected under inclusions and projects into the original one. At the split study and fixed bad places use the finite Kummer condition tensored over $k$ with the ideal. At good unramified places the original unramified condition is preserved. Each nonzero simple quotient is thus bounded by the original modified Selmer space $H(R+r,p)$, namely the unique positive $W_p$ line computed in the cyclic proof. Global invariants vanish at each step by the full elliptic image. Induction yields
$$
 \dim_k\operatorname{Sel}_\pi(\mathcal A/K_0)\leq p .
$$
On the other hand $\mathcal A(K_0)=\mathcal B(U)$ has the actual $p$-completed lattice $I$, of $\mathcal O$-rank $p$ by the preceding integral description, with no $\pi$-torsion. Its Kummer lower bound reaches $p$. Hence $\Sha(\mathcal A/K_0)[p^\infty]=0$, and the genuine Weil-restriction identity gives $\Sha(\mathcal B/U)[p^\infty]=0$ by Shapiro with **all** local conditions. The connected norm exact sequence over $U$ now gives
$$
 W=N_H V=\{P\in V_0:\ P\text{ is a point norm at every place of }U\}.
$$
Indeed it suffices to test each rational representative modulo $p$ since the norm contains $pV_0$; its connecting class lies in $\Sha(\mathcal B/U)[p]$ if all local norms hold. At a ramified old or new mark the condition is simply divisibility by $p$ in the completed residue point group, by unchanged reduction and unique $p$-divisibility on the good formal kernel. Elsewhere the extension is split at the study and fixed bad places and is good unramified at other finite places, where the point norm is onto.

## Construction of the genuine order-\(p^2\) class

View $v_0$ after restriction to $U$. The true point $a=(b-1)v_0$ has $N_b a=0$. Its finite Kummer at every old $R_0$ place vanishes modulo $p$ since $s$ is inertia on $C_0$, with the high old local depth. At $R_1$ it vanishes by the actual first-axis lattice freezing in the construction of the later block. At all new split $r$ places it vanishes by our prime prescription on the entire $K$-orbit of $a$. Consequently $a\in W$ by the proved norm principle. This is the global norm statement used in the next group-cohomology step.

The $b$-cocycle with value $a$ represents $\alpha$ under inflation from $U/F$. To see its sign, set $P=(N_b-p)v_0=((N_b-p)/(b-1))a\in V_0$. Its Kummer modulo $p$ equals the restriction of $X_{1,p}$ because $N_b v_0$ is the original $X_1$ over this base. We have $(b-1)P=-p a$. Taking a geometric $p$-division of $P$ in the Kummer cocycle identifies the WC descent correction with $-(b-1)P/p=a$. This is unaffected by the fixed common unit chosen for $v_0$.

Choose $u_0\in V$ with $N_hu_0=a$. Now $N_bu_0\in I^b=N_bI$ since $I$ is $b$-free. Subtract an element of $I$ so that $N_bu_0=0$ while keeping $N_hu_0=a$. Then $(h-1)u_0\in\ker(N_b:I\to I)=(b-1)I$, so choose $i_0\in I$ satisfying $(b-1)i_0=(h-1)u_0$. These are exactly the norm and commutator relations for a $G$-cocycle with $\gamma(h)=i_0$, $\gamma(b)=u_0$. Put $V_h=(p-N_h)/(h-1)\in\mathbf Z_p[H]$. Subtracting the coboundary of $V_h i_0$ from $p\gamma$ kills its $h$ value; its $b$ value becomes
$$ pu_0-V_h(h-1)u_0=N_hu_0=a. $$
Thus the actual class in $H^1(G,V)\subset H^1(F,E)$ satisfies $p\gamma=\alpha$. The use of completed lattices gives the same group as the $p$-primary WC kernel by inflation–restriction, no elliptic $p$-torsion and the finiteness of group cohomology of the point lattice. In particular $\gamma$ has exact order $p^2$ and is killed over $M$. Its positive conjugation projection still has these properties.

The local issue for $\gamma$ remains substantive. At every ramified prime of $M/F$ the decomposition group is $H$: in the old blocks the long inertia $A$ or $AB$ meets $G$ in $H$, and $r$ has inertia $H$ and splits in $U$; the full construction has trivial other residue Artins there. Good unramified and split study/bad places offer no obstruction. At a ramified prime, reduction identifies the $p$-primary local group with that of the unchanged residue curve, on which $h$ acts trivially. The class is locally trivial there precisely if the reduction of $i_0=\gamma(h)$ in the local $p$-primary point group vanishes. It lies in $E(k_w)[p]$. All these residues of $i_0$ are $b$-invariant arrays since $(b-1)i_0=(h-1)u_0$. Neither divisibility of the finite Kummer value of $a$ nor the truth that all decomposition groups are cyclic proves this further simultaneous zero. In particular $\gamma$ is established as a WC root; the existence of a usual root in this same restriction kernel remains open.

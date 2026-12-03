# The entire order-$n^2$ usual splitting kernel of the two-difference morphism and its elliptic pushforwards

**已证明。** 2026-12-04，Astra-rank2-Sha-e59f2d70-20261204。原 E389 坏素数假设下的实际辅助阿贝尔簇；根核局部 coset 求和、整格态射及全中间域 Tate 维移。

Take the actual $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, bad ordinary $p$ and $U/K$ selected at $n=p^m$ by the [reverse-axis point-lattice theorem](R1096-the-complete-prime-power-reverse-axis-and-all-intermediate-point-norms.md). Set $G=\langle s,t\rangle=C_n^2$, $R=\mathbf Z[G]$, $x=s-1,y=t-1$, $N=N_G$, $I=\ker(\operatorname{aug}:R\to\mathbf Z)$. The theorem gives the actual $M_U=M_K\oplus V$, $V=\ker N=\mathbf Z_p[G]z\simeq\mathbf Z_p[G]/\mathbf Z_p N$, and $H^1(G,E(U))$ is precisely the original order-$n^2$ usual elliptic plane.

### The actual connected kernel

Set $B=\operatorname{Res}_{U/K}E$, $D=\ker(N:B\to E)$, and $A=\ker(f:B^2\to D)$ for $f(a,b)=xa+yb$. On permutation lattices $B=R\otimes E$ and $D=I\otimes E$. The integral map $R^2\to I$ is onto since $x,y$ generate $I$. Its kernel $J$ is free abelian, and the sequence is split over $\mathbf Z$ before twisting. Thus $A=J\otimes E$ is connected of dimension $n^2+1$ and $B(U)^2\to D(U)$ is surjective on points. With diagonal action $B(U)=\operatorname{Ind}_1^G E(U)$, so $H^1(G,B(U)^2)=0$. Inflation–restriction and the actual connecting map give
$$
 \ker\big(H^1(K,A)\to H^1(U,A)\big)=H^1(G,A(U))=D(K)/f(B(K)^2)
 = \ker(N:E(U)\to E(K))/I E(U).
 \tag{1}
$$
This quotient is killed by $n^2$, since $n^2-N\in I$. It can be computed after completion, where it is $V/I V\cong\mathbf Z/n^2$. Write $\delta(z)$ for its generator: choose a true point of $D(K)$ with the image of $z$ in this finite quotient, which exists by finite generation.

### Every element of the kernel is usual

For any subgroup $H$, the connecting maps of $0\to\mathbf Z_p N\to\mathbf Z_p[G]\to V\to0$ identify $H^1(H,V)$ with $H^2(H,\mathbf Z_p)=\operatorname{Hom}(H,\mathbf Q_p/\mathbf Z_p)$. The restriction of the regular lattice is free over $\mathbf Z_p[H]$, and $H^1(H,M_K)=0$. The restriction $H^1(G,E(U))\to H^1(H,E(U))$ is therefore surjective since every character of $H$ extends to $G$. The finite $p$-group cohomology in degree one of the finitely generated point group is unchanged under $p$-adic completion. For every place $v$, $w|v$ and its decomposition subgroup $H$, every element of $H^1(G,E(U))$ is locally trivial in $H^1(K_v,E)$. Functoriality and injective inflation from $H^1(H,E(U_w))$ imply
$$
                  H^1(H,E(U))\longrightarrow H^1(H,E(U_w))\ \text{is zero}.
 \tag{2}
$$
Here every $H$ is cyclic: at unramified places it is a Frobenius subgroup, at the marked places exactly the one totally ramified cyclic axis with the other labels split. The archimedean places are complex.

Take an actual $P\in\ker N\subset E(U)$. For representatives of $G/H$, let $P_H=\sum_g gP$. Its $H$-norm is zero. If $H=\langle h\rangle\ne1$, the cyclic cocycle $h\mapsto P_H$ gives a class in $H^1(H,E(U))$, so (2) gives $P_H\in(h-1)E(U_w)$. Changes of representatives do not affect this class. On the local points $B(K_v)=\prod_{w'|v}E(U_{w'})$ this is the actual criterion for the localized diagonal point to be in $I B(K_v)$: move each coordinate to $w$ using the group action and add, and the only remaining relations are $(h-1)E(U_w)$. Inverse coset representatives give the same class. If $H=1$, the sum is $NP=0$ directly. Thus the localized point belongs to $xB(K_v)+yB(K_v)$ at every place. The actual connecting sequence now gives
$$
 \ker\big(\Sha(A/K)\to\Sha(A/U)\big)
 =\ker\big(H^1(K,A)\to H^1(U,A)\big)
 =\langle\delta(z)\rangle\cong\mathbf Z/n^2.
 \tag{3}
$$
Having all elliptic split classes usual is essential here. The inequality $|H|\le n$ alone would certify only $n\delta(z)$.

### Two genuine elliptic pushforwards

For $(a,b)\in J$, the relation $xa+yb=0$ in $I/I^2=\langle x,y\rangle\cong(\mathbf Z/n)^2$ shows that $n$ divides both augmentations. This identity for $I/I^2$ also follows from the independent substitutions $s,t\mapsto1+X,1+Y$ killing all quadratics and $nX,nY$. The maps $\ell_s(a,b)=\operatorname{aug}(a)/n$ and $\ell_t(a,b)=\operatorname{aug}(b)/n$ are therefore integral $G$-invariant maps $J\to\mathbf Z$ and give actual morphisms $A\to E$ over $K$.

Restrict first to $H_s=\langle s\rangle$ and let $r:R\to R_s=\mathbf Z[H_s]$ send $t\mapsto1$. There is a morphism of $H_s$-lattice sequences from $0\to J\to R^2\to I\to0$ to $0\to\mathbf Z N_s\to R_s\xrightarrow{x}I_s\to0$. Its arrows are $j\mapsto\ell_s(j)N_s$, $(a,b)\mapsto r(a)$ and $i\mapsto r(i)$. Indeed $x r(a)=0$ on $J$, giving $r(a)=\ell_s(j)N_s$. Under the last arrow the invariant point $\sum_{g\in G}g\otimes gz$ becomes $\sum_i s^i\otimes s^i N_tz$. In the cyclic connecting map this gives the class of $N_tz$ modulo $(s-1)M_U$, up to choice of orientation. Explicitly a lift $\sum_i s^i\otimes w_i$ has $w_{i-1}-w_i=s^iN_tz$. At $s$, the identity coordinate of its coboundary is $s w_{n-1}-w_0\equiv N_tz\bmod (s-1)M_U$. In $V/xV=\mathbf Z_p[\langle t\rangle]/\mathbf Z_p nN_t$, the element $N_tz$ has exact order $n$. It is killed by $N_s$ and generates the whole $H^1(H_s,M_U)$.

On $H_t=\langle t\rangle$, the functional $\ell_s$ extends to $R^2$ by taking the coefficient of $s^0$ in $r(a)$. The extension is $H_t$-invariant and has the stipulated value on $J$. Consequently the pushforward of the connecting class restricts to zero on $H_t$ by taking the coboundary of this extension on any lift. Exchanging $s,t$ gives the two reverse assertions for $\ell_t$. The two pushforwards therefore form a basis of the original usual elliptic splitting plane under its character identification, with units and signs unnecessary for this assertion.

Every $K$-morphism $A\to E$ maps (3) into the elliptic splitting plane, of exponent $n$. The explicit pair of maps shows that the joint kernel on (3) of *all* such elliptic pushforwards equals $n\langle\delta(z)\rangle$ of order $n$. The field and auxiliary abelian variety vary with $m$. No new study prime with finite usual Sha of the fixed curve follows from (3).

### Restriction to every intermediate field and the index

For $H\le G$ let $F=U^H$. Tensor both integral sequences $0\to J\to R^2\to I\to0$ and $0\to I\to R\to\mathbf Z\to0$ with the actual $E(U)$ over $\mathbf Z$. They remain exact since they split over $\mathbf Z$. With diagonal action all middle permutation terms are sums of modules induced from the identity of $H$, hence have zero Tate cohomology. Two successive connecting maps, natural for restriction, followed by inflation–restriction give
$$
 \ker\big(H^1(F,A)\to H^1(U,A)\big)=H^1(H,J\otimes E(U))\simeq\widehat H^{-1}(H,E(U)).
$$
The right side is unchanged by completion, and $M_K$ has zero norm kernel. The norm-line sequence defining $V$ therefore gives a further natural isomorphism with $\widehat H^0(H,\mathbf Z_pN)=\mathbf Z_p/|H|$. For $H'\le H$, restriction is just the natural reduction modulo $|H'|$ by this degree-zero description. In particular all these kernels are generated by restrictions of $\delta(z)$, and all are usual by (3). The same conclusions cover $H=1$ with the zero group. For an integer $a$ put $e=\gcd(a,n^2)$. A subgroup of $C_n^2$ of order $e$ exists for every such $e$. Its fixed field of degree $n^2/e$ splits $a\delta(z)$ by the restriction formula. Its period is $n^2/e$ by (3), and the period divides every finite splitting degree by restriction–corestriction. Hence its index (the gcd of all finite splitting degrees) is exactly its period, witnessed by the displayed subfield of this same $U$.

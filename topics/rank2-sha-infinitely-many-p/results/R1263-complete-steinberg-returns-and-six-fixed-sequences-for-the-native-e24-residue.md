# R1263 — Complete return functions, a ramified first input, and six fixed sequences for the original E24 unit

会话：Astra-rank2-Sha-405cb21f-20261207。日期：2026-12-07。固定曲线仍为 \(E_{24}:y^2=x^3+24\)，与 \(E':y^2=x^3-648\) 通过三同源连接，秩至少二。全部原导子 \(72\)、2592 个有符号标记和 432 点真有理轨道均保留；\(U\) 是 R1257–58 的同一个 \(\mathbf Q\)-有理单位函数。

本条统一登记五份已完成原稿，分别为 541e871、4edb038、1ed141、501f816、5a0f54512a74151360dcbd128875e65c96aba963。每一段的完整证明在下文，没有从 primitive divisor 存在、一个局部非零或一个形式 Jacobi 因子推断横向非零。

- 完整正平移回归有两个真正小母函数：\(\mathcal T h=U^{-2}\)、\(\mathcal T B^*=U^{-3}\)，所有常数均为一。
- 同一原标记的 Steinberg 关系给 \([1-h]=U^5U_R\)，其中 \(R\) 来自秩一曲线 \(E_{108}\) 的点 \((6,18)\)。在固定 tame field 上的两个独立变量允许第一槽成为 \(U_R\)，而第二槽保持原 \(U\)。
- 在 \(L_m=K(E'[p^m])\) 的唯一 \(p\)-位，\(D\log U_R(O)\ne0\) 提供一个固定的深位探针。它通过真实 norm 与 Hilbert 配对读出原单位的 BK 高轴，不要求添加额外 \(p\)-位。
- 所有非 \(p\) 局部余量，包括重数和 Weil 取向，严格化为一个固定数域 \(F=K(72)\) 中六个固定非挠点 \(A_j=R+\epsilon^jT_0\) 的 CM 椭圆整除序列。计算不再要求枚举随 \(p^m\) 增长的 division field。

最后的完整加权和对无限多个不同 \(p\) 非零仍未证明。它不是仅含原始除子的存在命题；每个重数、原 \(U\) 的幂剩余、Teichmüller 权与所有共轭必须一起保留。

## 1. The full positive return from the primitive eighteen-level mother

Let $E':y'^2=x'^3-648$, $K=\mathbf Q(\omega)$, $\epsilon=-\omega^2$, $\delta=\sqrt{-3}$ and $A=E'[72]$. Take the orbit $\mathcal P$, the six classes $S_j=[\epsilon^j]\mathcal P$, the function $W=y'^2/x'^3$ and the original rational unit $U$ of [the rational-unit proof](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Each $S_j$ has $432$ points. The original divisor is $m=\sum_jm_j[S_j]$ with $m_j=(2,1,-1,-2,-1,1)$. For functions use the multiplicative operators
$$
 \mathcal T F(P)=\prod_{T\in\mathcal P}F(P+T),\qquad
 \mathcal M F(P)=\prod_{j=0}^5 F([\epsilon^j]P)^{m_j}.
$$
The plus in the first operator matters. The polynomial $Q$ in the certificate below is monic of degree $27$. Put $x=x'/6$ and
$$
 B_*(P)=Q(\omega x)Q(\omega^2x)/Q(x)^2 .
$$
Its entire divisor is supported on primitive $18$-division points. The unprojected product is $\mathcal T B_*=U^{-3}$. In particular the exact identities are
$$
 \mathcal M\mathcal T B_* =U^{-18},\qquad
 P_a\log U(S)=-\tfrac13 P_a\log\mathcal T B_*(S)
       \quad(a=1,p),                                               \tag{1}
$$
for the primitive strict $p$-division point $S$ and the two original tame projections at every sufficiently large inert $p$. The $432$ factors $B_*(S+T)$ are regular units in the corresponding tubes. The usual $\Sha$ bound in [the all-inert comparison, (3)–(6)](../notes/2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md) therefore applies with this replacement, including its coupled fifth digit. It requires the complete translated product.

### Additive Fourier calculation

Identify $A$ with $\mathcal O_K/(72)$ using the original marked generator. On its units the six classes are the fibres of the primitive character $w$; extend multiplicative characters by zero on nonunits. The function $m=w+w^{-1}$ is independent of reversing the choice of sixth root. Both summands are primitive at the top dyadic and ternary layers. Each other power of $w$ loses at least one top layer: even powers kill the top dyadic sign, and $w^3$ kills the top cubic phase. In fact the dyadic part of $w^2$ factors through $(\mathcal O_K/(2))^\times$, since its order divides three.

Take an additive Fourier transform using any primitive pairing. At primitive frequencies $t$ one has
$$
 \widehat m(t)=g_+ w^{-1}(t)+g_- w(t),\qquad
 \widehat{1_{\mathcal P}}(t)=\widehat m(t)/6,\qquad
 g_+g_-=w(-1)|A|=-5184 .
 \tag{2}
$$
At the other frequencies $\widehat m=0$. These Gauss-sum facts follow by translating by the kernel of a proper conductor; for a primitive character, orthogonality gives its absolute Gauss norm $|A|$, and changing sign in the inverse character supplies $w(-1)=-1$. The indicator of $\mathcal P$ is the average of all six characters on the units. Thus only the two primitive terms survive on the indicated frequencies.

The Fourier transform of $\operatorname{div}(\mathcal T U)$ is $\widehat m(t)\widehat{1_\mathcal P}(-t)=-\widehat m(t)^2/6$ on this support. It is even. Its dyadic frequency coordinate depends only on reduction modulo $2$, including all frequencies vanishing modulo $2$ where it is zero. Fourier inversion then puts the spatial dyadic support in $E'[2]$. Hence all poles and zeros are in $E'[18]$. The rational function $\mathcal T U$ is even: its quotient by its reflection is constant, and at $O$ its order $\sum_{T\in\mathcal P}m_T=864$ is even. In particular the two odd $p$-angle projections of this first product vanish exactly.

The transform for two successive positive-orbit translations is $\widehat m^3/36$. Its characters $w,w^{-1}$ together contribute $(3g_+g_-/36)\widehat m=-432\widehat m$. Its remaining character has order two. The integer operator $\mathcal M$ multiplies the first two characters by $6$ and kills the other. Therefore
$$
 \mathcal M\mathcal T^2 U=U^{-2592}.                               \tag{3}
$$
There is no multiplicative factor: the divisor of $\mathcal T^2 U$ is odd by (2), so this product is regular and nonzero at $O$, where applying $\mathcal M$ gives $1$.

### The rational mother

The [exact JavaScript certificate](../scripts/e24-level-eighteen-positive-return.js) computes the divisor convolution on the $324$ points of $E'[18]$ by good reduction at $71$, using the same marked points as [the six-orbit certificate](../notes/2026-12-07-the-six-primitive-orbits-and-the-steinberg-equation-on-e24.md). Reduction is injective on $A$, so these are characteristic-zero integer multiplicities. An annihilator $(2^i\delta^j)$ signifies exact order as an $\mathcal O_K$-module element. The nonzero rows are
$$
\begin{array}{c|r|r}
(i,j)&\operatorname{ord}(\mathcal T U)&\#\\\hline
(0,0)&864&1\\
(1,0)&-288&3\\
(0,1)&-432&2\\
(1,1)&144&6\\
(1,4)&48&108\\
(1,4)&-96&54
\end{array}
$$
All rows are divisible by $48$. The $54$ negative primitive marks have $27$ distinct $x=x'/6$ coordinates. They are a rational divisor, since $\mathcal T U$ is rational and this order distinguishes them. Their monic polynomial $Q\in\mathbf Z[x]$ is given by its coefficients in increasing order:
$$
 \begin{aligned}
 Q:\quad &-5159780352,\ 46438023168,\ -185752092672,\ 421812043776,\\
 &-611433971712,\ 617238724608,\ -477279682560,\ 315714060288,\\
 &-186074578944,\ 85870927872,\ -21579706368,\ -4743235584,\\
 &8131580928,\ -3867595776,\ 867801600,\ -640680192,\\
 &608767488,\ -121398912,\ -127795968,\ 104011776,\\
 &-41492736,\ 11307600,\ -2210976,\ 323352,\\
 &-37044,\ 2700,\ -108,\ 1
 \end{aligned}
$$
In this normalized $x$ coordinate one can compute multiplication using $y^2=x^3-3$ (a change of $y$ alone after scaling). If $x([k]P)=N_k/D_k$ in this model, the monic polynomial of all $81$ primitive $18$-division $x$-coordinates is
$$
 (N_6^3-12D_6^3)/(N_3^3-12D_3^3).
$$
Indeed the target $x^3=12$ consists of the non-$\delta$ three-division points, and subtracting the $[3]$-preimages removes the trivial dyadic part. This gives $Q$ integral, as the primitive polynomial is monic integral. The coefficients printed above were found by lifting at $71$; the certificate verifies divisibility **in $\mathbf Z[x]$** and vanishing exactly at the specified negative orbit in the reduction. The full primitive polynomial has simple reduction, so this identifies the factor uniquely. The other two $27$-element sets are its $\omega$-rotations. For example $\operatorname{Gal}(\overline K/K)$ acts through $\ker w$ on the $72$-level, and its image at $18$ is $\ker(w^2)$ of index three: the kernel of reduction on the dyadic side has $w$-image exactly $\{\pm1\}$. The three unit rotations permute its three primitive orbits transitively.

Define
$$
 H(P)=\frac{x'^3+5184}{x'^3(x'^3-648)},\qquad B=H^3 B_*.
$$
The divisor in the table is exactly $48\operatorname{div}B$. Indeed $H^3$ supplies the first four rows and the quotient $B_*$ the last two. In the normalized coordinate $H=6^{-3}(x^3+24)/(x^3(x^3-3))$. At $O$ the Néron leading coefficient of $B$ is $1$ and its order is $18$. Thus $\mathcal T U=c B^{48}$ for a rational scalar. The next section gives $c=648^{144}$; knowing the scalar is unnecessary for the return through $\mathcal M$. Equations (3) and the normalization at $O$ yield $\mathcal M\mathcal T B=U^{-54}$. Finally
$$
 H=(9-8W)(1-W)/(648W).
$$
In the notation $[h]=\prod_T h(W(P-T))^{m_T}$, the full Lattès identities [in (9)](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md) give the weighted product for $H$ as $U^{12}$. Since $H$ is rotation invariant, the plus translation in $\mathcal T$ reverses $m$ and gives $\mathcal M\mathcal T H^3=U^{-36}$. Division proves (1).

### The exact forward constants

Let $c_T$ be the leading coefficient of $U$ at $T$ in a translated parameter with Néron tangent $1$. Put $C_j=\prod_{T\in S_j}c_T$. All these products are in $K^\times$ and are integral units away from $2,3$. Indeed the orders of the tame differences are preserved at all other primes and the elementary factors $W$ have unit leading term there. The complete calculation is
$$
 C_j=2^{216m_j}3^{288m_j}=648^{72m_j}.                             \tag{4}
$$
Here are details permitting a reproduction without large number fields. For a complete kernel $E'[2^i\delta^j]$ take the product of the leading coefficients of $W$ over this kernel. Write a norm of $W$ up to a root of unity as $2^a3^b W^n(1-W)^h$. Norms by $2$ and by $\delta$ on $(a,b,n,h)$ respectively give
$$
 (4a-6n-6h,4b+6n,0,n+h),\qquad (3a-6n-6h,3b+3n,n,-n).
$$
These follow directly from the two Lattès maps in [the positive-product calculation](../notes/2026-12-07-the-six-primitive-orbits-and-the-steinberg-equation-on-e24.md). Substitute $[2^i\delta^j]P$ in the target norm. Since $1-W$ has initial term $648 z'^6$ at $O$, the two resulting valuations are $a+(3+6i)h$, $b+(4+3j)h$, normalized by $v_2(2)=v_3(3)=1$. Two ordinary successive differences in the indices recover the valuations for exact annihilator.

For the norm over $S_k$ of the leading terms of the positive product $U_0(P)=\prod_{T\in\mathcal P}W(P-T)$, count the exact annihilators of $T-T_0$, $T\in S_k$, with any fixed $T_0\in\mathcal P$. Multiply each count by $432$ and by the corresponding exact-annihilator valuations divided by the size of that annihilator orbit. This averaging is valid: the pairs are invariant under the Galois group $\ker w$, acting transitively on $\mathcal P$, and adjoining rotations makes the local multiplicities uniform on the full stratum. Rotation changes a leading coefficient only by a root of unity. More explicitly, multiplying the products over all six rotations makes each possible difference in a fixed stratum occur the same number of times. The resulting six valuation pairs are
$$
 \begin{split}
 &(-370224,279648),\quad(-374544,280800),\quad(-375192,278208),\\
 &(-369792,281952),\quad(-375192,278208),\quad(-374544,280800).
 \end{split}
$$
For $U$ take their cyclic convolution with $m$, obtaining $(216m_j,288m_j)$. The remaining ambiguity in $K$ is $\mu_6$. Direct multiplication of all leading terms in the original $71$-model gives residues $(29,10,64,49,64,10)$, equal to $648^{72m_j}\bmod71$ in each case. The Néron rescaling from $E_1$ contributes $a^{432m_j}=(-648)^{72m_j}$ here, $a=\delta24^{1/6}$. Reduction is injective on $\mu_6$, giving (4). This also supplies the constant $\mathcal T U/B^{48}$ from $j=0$.

To relate (4) to the original whole Frobenius quotient write $Y$ for the translated strict Lubin–Tate coordinate, $q=p^2$, $M=q-1$. At a primitive mark $T$ remove from $p^{-1}\log(U([-p]P)/U(P)^q)$ the exact singular term $m_Tp^{-1}\log(1-pY^{-M})$. Its remaining constant is
$$
 p^{-1}\{\log_p c_{[-p]T}-q\log_p c_T\}.
$$
This follows by factoring $U(T+P'(Y))=Y^{m_T}u_T(Y)$ and using $[-p]Y=Y^q-pY$. The sum over $S_j$ is $(1-q)\log_p C_j/p$ since $[-p]$ permutes this orbit at every good inert prime. The labels $j$ carry the original vector $m_j$, while the first translated function is even in its **variable** and its two native odd projections vanish. In the $E_1$ Néron frame the preceding leading-coefficient products are all $1$; the monomial in (4) equals the sextic change of tangent. The second translation in (1) recovers the whole original projections and requires the actual $432$ translated germs of $B_*$. Their nonvanishing to the required depths for infinitely many varying primes remains unresolved.

### The unprojected return and the degree-twelve function

Choose the additive pairing in (2) as $(t,b)\mapsto\exp(2\pi i\,\operatorname{Tr}_{K/\mathbf Q}(tb/(72\delta)))$, which is perfect since $(\delta)$ is the different. Its value at $\bar b$ for $t=1$ equals its value at $-b$. The finite source satisfies $w(\bar b)=w(b)^{-1}$ by [the character calculation](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Substituting $\bar b$ in the defining Gauss sum therefore gives $g_-=-g_+$ and $g_+^2=5184$. For a sixth root $w$ one has $(w^{-1}-w)^3=-3(w^{-1}-w)$. Thus the entire Fourier transform $\widehat m^3/36$ equals $-432\widehat m$. The order-two component vanishes before any projection.

Put $h=648H=(9-8W)(1-W)/W$. Its divisor is the additive convolution
$$
 (4[O]-[E'[2]])*(3[O]-[E'[\delta]]) .
$$
Its transform is $12$ times the indicator of the primitive additive frequencies. This follows by orthogonality to the two kernels; the two subtractions remove exactly frequencies divisible by $2$ or $\delta$. Hence $\operatorname{div}\mathcal T h=-2\operatorname{div}U$. Precisely $N_2h=N_\delta h=1$. For example the Lattès polynomials give $N_2(9-8W)=729$ and $N_\delta(9-8W)=-27W/(1-W)$. Combining with the earlier norms of $W,1-W$ gives the claim. The full primitive set is a union of complete $[2\delta]$ fibres and $h$ is rotation invariant. Therefore $\mathcal T h(O)^6=1$; real conjugation and positivity on real primitive points fix the sign. This proves $\mathcal T h=U^{-2}$.

Since $\mathcal T U=648^{144}B^{48}=h^{144}B_*^{48}$, the full divisor identity for $\mathcal T^2 U$ now gives
$$
 \operatorname{div}\mathcal T B_*=-3\operatorname{div}U .
$$
The certificate also checks this separately by adding all $162\cdot432$ signed translated divisors and comparing every multiplicity. For the constant, $N_2B_*=1$. Indeed for each primitive $9$-division ternary component the three nonzero binary components give the three $w^2$-classes, with orders $1,1,-2$. The dyadic part of $w^2$ is nontrivial on $\mathbf F_4^\times$: equivalently the computed negative primitive orbit projects bijectively onto the $54$ primitive $9$-division points under $[2]$. This can also be checked directly on the $54$ certified points. At $O$ the kernel product equals $1$, because the three nonzero dyadic $x$ coordinates rotate cyclically in the definition of $B_*$ and $B_*(O)=1$. In particular $N_4B_*=1$. The preimage by $[4]$ of $[4]\mathcal P$ is exactly $S_0\cup S_3$: its image has size $54$ by the reduction of $\ker w$ to $\ker w^2$ on level $18$. The set $[4]\mathcal P$ is closed under negation since $w^2(-1)=1$. Evenness of $B_*$ gives $\mathcal T B_*(O)^2=1$. It is positive on real primitive points by its conjugate pair of numerator polynomials; nonreal points occur in conjugate pairs. Thus, before all tame or local projections,
$$
 \boxed{\quad \mathcal T h=U^{-2},\qquad
 \mathcal T B_*=U^{-3},\qquad \mathcal T(B_*^2/h^3)=1.\quad}
$$
The fixed mothers on the left are regular units at every primitive $72$-mark. This exact comparison retains all differences of the marked functions before applying the usual $\Sha$ test. A lower bound for the original angle at infinitely many primes would still require a nonvanishing result for this complete translated product.

## 2. The rank-one Steinberg fibre and primitive valuation bounds

Let $E':y^2=x^3-648$ and use $U,W,h$ and the signed primitive multiplicities $m_T$ of [the level-eighteen return](../notes/2026-12-07-the-positive-return-from-a-primitive-level-eighteen-function-for-e24.md). For any rotation-invariant $F$ write $[F](P)=\prod_T F(P-T)^{m_T}$. This operation keeps all $2592$ primitive marks. Write $U_R(P)=\prod_{\epsilon\in\mu_6}U(P-\epsilon R)$.

### The exact Steinberg fibre

Set $h=(9-8W)(1-W)/W$. For $E_{108}:y^2=x^3+108$, let $R_0=(6,18)$, and transport $R_0$ to $R$ on $E'$ by any fixed scaling of ratio $\eta$, $\eta^6=-6$. The whole orbit $\mu_6R$ is independent of this choice. The two identities of rational functions on the original curve are
$$
 [h]=U^{12},\qquad [1-h]=U^5 U_R.                                  \tag{1}
$$
Indeed $1-h=-(4W-3)(2W-3)/W$. The points with $W=3/4$ are the six points of $E'[3]\setminus E'[\delta]$, and their six translates of $U$ have product $1$ by the $\delta$ norm. The other root $W=3/2$ is $W(R_0)=18^2/6^3$. The poles of $1-h$ consist of the three nonzero binary points with order two and the two nonzero $\delta$-division points with order three. Convolution against $m$ gives $5m$ from these pole terms, by the two small vanishing divisor sums. This proves the second equality up to a scalar, which is $1$ at $O$ because $m_{-T}=-m_T$ and $U(-P)=1/U(P)$. The first follows from the Lattès identities [in (9)](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). The curve carrying $R_0$ has rank one and no rational torsion, as recorded in the rows $432\,b\,1$ for $x^3-4$ and $432\,b\,2$ for $x^3+108$ in [Cremona's curve data](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999).

There is also a fibre with two fixed higher-rank markings. At $A=(9,9)$ on $E'$ one has $W=1/9$, and at $(2,9)$ on $E_{73}$ one has $W=81/8$. The product of these two $W$ values is $9/8$, so their common $h$ value is $584/9$. If $B$ is the transported second point, the same divisor calculation gives
$$
 [h-584/9]= U^5 U_A U_B.                                           \tag{2}
$$
For a self-contained rank lower bound on $E_{73}$, take $P=(2,9)$ and $Q=(-4,3)$. At $5$ and $11$ the roots $r=3,5$ of $x^3+73$ give the usual two-descent characters on the good reductions, evaluating the square class of $x-r$ off the rational two-torsion point. The two sign-bit rows on $(P,Q)$ are $(0,1)$ and $(1,1)$. Thus any integral relation has even coefficients; dividing by two and repeating is valid since $E_{73}(\mathbf Q)[2]=0$. The points are independent. Equation (2) concerns the given marked functions; it does not supply a new usual Selmer inequality on either curve.

### A complete torsion-fibre test

No nonzero finite $c\in K=\mathbf Q(\sqrt{-3})$ has a wholly torsion fibre under $h$. Indeed $h=8W-17+9/W$; its two $W$ values have product $9/8$ and each has degree at most two over $K$. For a torsion point with annihilator ideal $\mathfrak f$, the Weber ray theorem gives $[K(W):K]\ge\varphi(\mathfrak f)/6$ since $K$ has class number one and six units. Here $W$ differs by a rational fractional linear change from the usual Weber coordinate on the sextic twist. See [Bourdon–Clark, Theorem 2.8](https://msp.org/pjm/2020/305-1/pjm-v305-n1-s.pdf#page=53). Consequently $\varphi(\mathfrak f)\le12$. The possible prime factors are $2,\delta$, primes above $7$ and primes above $13$. The allowed powers have binary exponent at most two, $\delta$ exponent at most two, and split exponents at most one. Combining the factors with $\varphi(\mathfrak f)\le12$ gives rational orders dividing at least one of $4,6,7,13,21$.

In the untwisted model $y^2=x^3+1$, remove powers of $x$ and $2y$ from the division polynomials for these five integers and transform the remaining polynomials in $x^3$ by $x^3=1/(W-1)$. Include $W(W-1)$ for the binary values and $O$. The [exact finite-field certificate](../scripts/e24-radial-unit-torsion-fibres.js) gives degree $118$ for the product $D$ modulo $71$ and
$$
 \gcd\big(D(w),w^{118}D(9/(8w))\big)=(w-1)(w-9/8)\quad\bmod71.
$$
Both roots are simple in this gcd. The finite $W$-values in the five division sets have good integral reduction at $71$, as all torsion orders in the computation are prime to $71$ and the $\delta$-poles stay disjoint. The leading coefficients in the substitution are $71$-units (equivalently check them in the division recurrence). A common characteristic-zero root must thus lie in the displayed pair: both already have characteristic-zero lifts $1,9/8$ in the common product, and the gcd has degree at most two in characteristic zero. They lie over $h=0$. In particular a multiplicative positive trace of $1-c h$ with $c\in K^\times$ must retain a non-torsion zero. Its primitive torsion shifts cannot cancel such a zero against a pole.

### Global valuation on the moving factor

For every sufficiently large inert prime $p$, both tame characters $a=1,p$ of the **translated factor** $U_R(S)$ are nondivisible by $p^2$ in the global multiplicative group with the unramified quadratic coefficient ring. Here $S$ is any generator of $E'[p]$ over $\mathcal O_K/(p)$, and $e_a=(p^2-1)^{-1}\sum_\alpha\widetilde\alpha^{-a}\sigma_\alpha$ with $\sigma_\alpha S=[\alpha]S$, $\widetilde\alpha$ the Teichmüller lift. One fixed number field suffices for the entire assertion before adjoining $E'[p]$.

Take $F=K(E'[72],\eta)$. Its elliptic curve $E'$ has integral equation, endomorphism ring $\mathcal O_K$ over $F$ and the point $R\in E'(F)$ is of infinite order. Streng defines $B_\beta$ by $x([\beta]R)\mathcal O_F=A_\beta B_\beta^{-2}$, and the ideal-indexed $B_\mathfrak a$ agrees with this for principal ideals. His Main Theorem supplies a primitive prime ideal $\mathfrak l$ of $F$ for each sufficiently large index $(72p)$: it divides $B_{(72p)}$ and no $B_\mathfrak b$ unless $(72p)$ divides $\mathfrak b$. All these index ideals are invertible in the maximal order. At good reduction this says precisely $\operatorname{Ann}_{\mathcal O_K}(\bar R)=(72p)$. The finite set of bad primes and primes where the marked functions have bad vertical reduction may be excluded, since a fixed prime has at most one primitive index. Also $\mathfrak l\nmid p$: the inert good reduction in characteristic $p$ is supersingular and has no nontrivial geometric $p$-division point. See [Streng, Algebra & Number Theory 2 (2008), pp. 183–184, Main Theorem](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

Use the integral valuation $\nu=v_\mathfrak l(B_{(72p)})>0$. Its bound is normalized in the fixed ground field $F$. The logarithmic height of $x([72p]R)$ is $2(72p)^2\widehat h(R)+O_{E'}(1)$; hence $2\nu\log N\mathfrak l\le [F:\mathbf Q]\, h(x([72p]R))=O_F(p^2)$. All endomorphisms are defined over $F$, so $\mathcal O_K\bar R\subset E'(\mathcal O_F/\mathfrak l)$ has $5184p^2$ elements. The Hasse bound gives $\log N\mathfrak l\ge 2\log p+O(1)$, whence $0<\nu<p^2$ for every sufficiently large $p$.

Write $\bar R=J+\bar S$ in its $72$-primary and $p$-primary components. The former is primitive as an $\mathcal O_K/(72)$-generator; the latter is nonzero. After a choice of place over $\mathfrak l$, lift $\bar S$ to $S$. Changing $S$ only changes either projected coordinate by a unit. The extension $F(E'[p])/F$ is unramified at $\mathfrak l$ and has group $(\mathcal O_K/(p))^\times$: away from a finite set $F$ is unramified above $p$ and the full tame group already acts on $E'[p]$ by inertia. For $\alpha\in(\mathcal O_K/(p))^\times$ the valuation of $U_R([\alpha]S)$ can be nonzero only if $\alpha=\epsilon$ for some $\epsilon\in\mu_6$, by comparing the $p$ components of $[\alpha]\bar S-\epsilon\bar R$. For $\alpha=\epsilon$ exactly one factor meets a primitive mark, namely $-\epsilon J$. Its valuation is $m_{-\epsilon J}\nu$. Indeed $[72p]$ is étale at this place, and multiplying the difference from the marked lift by $[72p]$ gives $-\epsilon[72p]R$ without changing the order of the formal parameter. It follows that
$$
 v_{\mathfrak l}\big(e_a U_R(S)\big)=
 \frac{\nu}{p^2-1}\sum_{\epsilon\in\mu_6}\epsilon^{-a}m_{-\epsilon J}
 \quad(a=1,p).                                                     \tag{3}
$$
Each sum is $6$ times a sixth root of unity, since $m$ consists of the two primitive sixth characters with coefficients one. This proves the asserted global nondivisibility for both characters. The valuations in (3) are also **exactly** the valuations for $e_a[1-h](S)$: in (1) the factor $U(S)^5$ is a unit at this good prime, because a nonzero $p$-division point stays disjoint from the primitive $72$-marks. Thus the new ramified factor occurs on both sides of (1). Detecting $U(S)$ itself at this place would require its power residue, which (3) does not determine.

Finally, for the actual $p$-local Frobenius quotient $\mathcal V_F(P)=p^{-1}\log(F([-p]P)/F(P)^{p^2})$, logarithmic additivity gives
$$
 \mathcal V_{U_R}(P)=\sum_{\epsilon\in\mu_6}\mathcal V_U(P-\epsilon R)
 +p^{-1}\log\frac{U_R([-p]P)}{U_{[-p]R}([-p]P)} .
$$
At the $p$-division point $S$ the last ratio equals $1$, because $U_R(O)=U_{[-p]R}(O)=1$. For all sufficiently large inert $p$, $R$ stays disjoint modulo $p$ from the fixed primitive $72$-marks (exclude the finitely many divisors of the appropriate fixed differences). Consequently the same complete original Frobenius quotient, including every Faber term to the given precision, computes the fixed shifted sum here. The second-order nondivisibility in (3) is at a place away from $p$. Neither this local identity nor (3) proves nondivisibility of the original global unit.

## 3. Two independent marks and the complete native pairing

Let $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, $\delta=1+2\omega$, and $E':y^2=x^3-648$. Use the rational function $W=y^2/x^3$ and the signed divisor $m=\operatorname{div} U$ of [the original unit](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). Its six multiplicities on the $2592$ primitive $72$-marks are $(2,1,-1,-2,-1,1)$. Thus $m_{-T}=-m_T$, $U(O)=1$, $U(-P)=U(P)^{-1}$, and the full translations by either $E'[2]$ or $E'[\delta]$ sum to zero on $m$. Write $[f](P)=\prod_T f(P-T)^{m_T}$. The quotient map $W:E'\to\mathbf P^1$ has group $\mu_6$. Braces are additive Milnor symbols. All equations of symbols below also hold after the norm-residue map, at any finite coefficient depth.

### The same mark and the determinant

Take $z=2W/3$ and $g=(1-2z)/(1-z)$. With $R$ the orbit representative of [the rank-one fibre](../notes/2026-12-07-the-rank-one-steinberg-fibre-and-its-primitive-valuations-for-e24.md), one has
$$
 [z]=U,\qquad [1-2z]=U^3,\qquad [1-z]=U^3\prod_{\epsilon\in\mu_6}U(P-\epsilon R).
$$
The last numerator has its six simple zeros at $W(R)=3/2$. The pole sum contributes $3m$ since $\operatorname{div}_\infty W=3([E'[\delta]]-[O])$. For the middle identity the zeros over $W=3/4$ contribute zero by the $\delta$-trace. Evaluation at $O$, grouping opposite marks, fixes the scalars. Subtracting the two Steinberg relations for $z$ and $2z$, **before** summing the marks, gives
$$
 \sum_T m_T\{z(P-T),g(P-T)\}=-3\{2,U(P)\}.                       \tag{1}
$$
At a good inert $p>7$ and $P$ a primitive $p$-point, $-1$ in local CM inertia fixes the $p$-power roots of unity (its determinant is $1$) and negates this symbol. Its local Hilbert symbol is therefore zero. The same assertion holds on higher CM torsion levels with the order-two Teichmüller action. This includes all depths after adjoining the needed roots of unity. For integral level one can alternatively use local Tate duality on $H^2(L,\mu_{p^k}^{\otimes2})$.

### A second mark and an arbitrary radial zero

Fix $n=7$, an integer prime to $72$ with $[n]_*m=w(n)m$, $w(n)=\pm1$. The same proof works for any such $n$. Choose $Q\in E'[n]$, $a\in72\mathcal O_K$ nonzero, and $c\in\mathcal O_K$ with $c$ and all $c-\epsilon a$ nonzero. Put $X=[c]P-T+B$, $Y=[a]P+Q$, where $B$ ranges over **all** of $E'[n]$. Write $f=W-r$ with $r$ constant. For the identity normalized at $O$ choose $r$ so $f(Q)$, $f(B-T)$ are finite and nonzero. The choices $r=0,3/2$ work for the primitive seven-marks used below. The normalized rational-function identity is
$$
 Z_{a,c}(P):=\prod_{T,B}\left(1-\frac{f(X)}{f(Y)}\right)^{m_T}
 =\left(U([nc]P)^3\prod_{\epsilon\in\mu_6}U([n(c-\epsilon a)]P)\right)^{w(n)}. \tag{2}
$$
In particular the left side is independent of *both* $Q$ and $r$. Indeed $1-f(X)/f(Y)=(W(Y)-W(X))/f(Y)$, and $\sum_Tm_T=0$. The diagonal on $\mathbf P^1\times\mathbf P^1$ pulls back under $W\times W$ to the sum of the six graphs of $\epsilon$ with their intersection multiplicities. The polar divisors are the poles of $W(X)$ and $W(Y)$; every $Y$-only term has zero signed sum. In the graph terms $B\mapsto B-\epsilon Q$ permutes $E'[n]$, and $\sum_{T,B}m_T[T-B]=[n]^*[n]_*m$. The pole of $W(X)$ contributes $+3$ times the same divisor at $[c]P$ by the full $\delta$-trace. At $O$ each pair $(T,B),(-T,-B)$ gives inverse factors, since $W$ is even. There is no diagonal collision there because $nT\ne0$ and $nB=nQ=0$. This proves (2) with scalar one.

For any integer coefficients $d_Q$, put $V_r(P)=\prod_Q f(P+Q)^{d_Q}$. The Steinberg identity for $f(X)/f(Y)$ minus the one for $f(X)$ gives the exact global formula
$$
 \sum_{Q,T,B} d_Qm_T
 \left\{ f(X),\frac{1-f(X)/f(Y)}{1-f(X)}\right\}
 =\{V_r([a]P), Z_{a,c}(P)\}.                                      \tag{3}
$$
One can then extend linearly to the unramified $p$-coefficient ring, reducing the exponents at finite depth. There is no pairing of the two independently *averaged* slots on the left. Both $Q$ and $B$ are necessary in (3).

Let $P_m$ be a generator of $E'[p^m]$, $p\nmid 6n$, and $A_m=\mathcal O_K/p^m$. Take $a$ invertible modulo $p$, and vary $c$ through $A_m$. The exclusions on the characteristic-zero lifts of $a,c$ can always be arranged and do not change their action on $P_m$. All sufficiently large $p$ allow termwise specialization for $r=0,3/2$: a fixed finite divisor can meet a point with nonzero $p$-part only for finitely many $p$, and when $cP_m=0$ the fixed $B-T$ have primitive $72$-part. For $r=0$ the finite $1-f(X)=0$ fibre is $O$; for $r=3/2$ and $cP_m=0$ use the rational torsion-fibre test in the previous note or omit the auxiliary denominator $1-f(X)$ by using the single Steinberg relation for $f(X)/f(Y)$ in (3). In that version the left side is $\sum d_Qm_T\{f(X),1-f(X)/f(Y)\}$ and has the identical right side. A diagonal collision at torsion would imply simultaneously $c=\epsilon a\bmod p^m$ and $B-T=\epsilon Q$, the latter being impossible.

For fixed $a$ the results on the right of (3), as a function of $c$, are the additive convolution
$$
 w(n)\left(3+\sum_{\epsilon\in\mu_6}\tau_{\epsilon a}\right)K_a(c),
 \qquad K_a(c)=\{V_r([a]P_m),U([nc]P_m)\},\quad
 (\tau_bK)(c)=K(c-b).                                              \tag{4}
$$
The operator in parentheses is a unit of $\mathbf Z_p[A_m]$. Its augmentation is $9$ and the augmentation ideal modulo $p$ is nilpotent for the finite $p$-group $A_m$. Thus all $K_a(c)$ are recovered at **the same integral depth**. Varying the two parameters independently allows the two multiplicative Teichmüller idempotents to be imposed separately, including the complementary types $(p,1)$ whose product is the determinant. The specialization $nc=p^{m-1}$ retains the original first-layer unit $U([p^{m-1}]P_m)$ while the first argument stays in the full $m$-th division field. These statements include the zero residue of $c$ via $U(O)=1$.

### What can be detected away from $p$

Let $e_i=(p^2-1)^{-1}\sum_\alpha\widetilde\alpha^{-i}\sigma_\alpha$ on the first layer, $\sigma_\alpha S=[\alpha]S$. The [all-inert comparison, (3)](../notes/2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md) also identifies the projected *global* Kummer units. Indeed, cancel $p/\pi$ from the first local coordinate: the ratio between its two projected logarithms is a nonzero algebraic number, a product of Teichmüller roots and $(25+\langle5\rangle_{\rm T})/2592$ up to sign. This scalar is a $p$-adic unit for $p>7$. Every idempotent coefficient is algebraic as well. All of the underlying algebraic numbers are units at the chosen $p$-place: $U$ is regular and invertible in the $O$-tube. Choose a basis modulo torsion of the finitely generated multiplicative group of these numbers. The corresponding logarithms are independent over $\mathbf Q$, since any product of these local units with zero logarithm is a root of unity. Their logarithms are independent over $\overline{\mathbf Q}$ by [Brumer, On the units of algebraic number fields, Thm. 1](https://doi.org/10.1112/S0025579300003703). Hence the linear identity of logarithms is the same identity in the global multiplicative group tensored with algebraic coefficients. Passing back to the $p$-adic integral character lattice is valid since the displayed coefficients are integral and its torsion-free quotient embeds in its rationalization. The $p$-power roots of unity in the division field carry the determinant, killed by $e_1,e_p$. The corresponding conjugate statement follows by applying coefficient Frobenius to the equality. In particular the [finite Gras bound](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) implies for $i=1,p$ that $e_iU(S)$ is globally $p^3$-divisible whenever the whole usual primary group is infinite. This remains so under scalar extension. Consequently any nonzero $p^3$-Hilbert symbol in (4) of that native argument at a place containing $\mu_{p^3}$ is a sufficient test.

The affine freedom in (2) allows the independent first argument to be genuinely ramified outside $p$. Take $r=3/2$, $\lambda=3+\omega$ of norm $7$, and $Q_0$ a generator of $E'[\lambda]$. Fix the field containing $R$, $E'[72]$ and $E'[7]$. For all sufficiently large inert $p$, Streng's primitive-divisor theorem at the ideal $(\lambda p)$ supplies a good prime $\mathfrak l\nmid 6np$ with $\operatorname{Ann}_{\mathcal O_K}(\bar R)=(\lambda p)$, exactly as in [the valuation proof](../notes/2026-12-07-the-rank-one-steinberg-fibre-and-its-primitive-valuations-for-e24.md). Choose $Q_0,S$ by the decomposition $\bar R=\bar Q_0+\bar S$. Replacing either generator by a unit only reindexes the corresponding labels. With $\nu=v_{\mathfrak l} B_{(\lambda p)}$, heights and $\#\mathcal O_K\bar R=7p^2$ give $0<\nu=O(p^2/\log p)<p^2$. Reduction is étale on both marked groups. Put $d_t=u_\lambda(t)^{-1}$, where $u_\lambda:(\mathcal O_K/\lambda)^\times\to\mu_6$ is the inverse of reduction, and
$$
 V_{3/2}(P)=\prod_{t\ne0}\left(W(P+[t]Q_0)-3/2\right)^{d_t}.
$$
For $\alpha\in\mathbf F_{p^2}^\times$, the simple zero at $\epsilon R$ meets $[\alpha]S+[t]Q_0$ exactly when $\alpha=\epsilon$ and $t=\epsilon\bmod\lambda$. Its order is $\nu$, since $[\lambda p]$ is étale at $\mathfrak l$; poles are disjoint. Thus at the chosen place
$$
 v_{\mathfrak l}(e_pV_{3/2}(S))
 =\frac{\nu}{p^2-1}\sum_{\epsilon\in\mu_6}\epsilon^{-p}\epsilon^{-1}
 =\frac{6\nu}{p^2-1}.                                               \tag{5}
$$
Here the projection and weights are taken in the specified unramified coefficient ring. This is a ramified instance of the first slot of (4); its second slot is **still the unshifted original $U$**, by (2). Both first-layer slots can be used in a field with the requisite roots of unity. At this good prime its extension by $p$-power roots of unity is unramified; its residue degree can reduce the depth actually seen by a residue symbol and must be retained.

For clarity, in any such local field with residue size $N$, the prime-to-residue-characteristic $p^k$-Hilbert symbol of a first argument of valuation $v$ and a unit $u$ is $\bar u^{\pm v(N-1)/p^k}$ under the usual identification of roots of unity, extended bilinearly to the projected coefficients. In (5) this involves the **actual** residue of $e_1U(S)$. A positive valuation of the first argument does not establish nonvanishing of that residue symbol. For $r=0$ the two global-unit arguments may instead have zero local symbols away from $p$. Global reciprocity then imposes the sum of the local invariants at the places over $p$; at a unique such place the invariant is zero. Neither the separation of the two characters in (4) nor the primitive valuation in (5) proves the required horizontal nonvanishing.

## 4. The same conductor and a ramified input over the unique p-place

Fix $K=\mathbf Q(\omega)$, $\delta=1+2\omega$, $E':y^2=x^3-648$, $A=E'[72]$, $W=y^2/x^3$, and $m=\operatorname{div}U$ as in [the two-mark identity](../notes/2026-12-07-two-independent-steinberg-marks-for-the-native-e24-tame-pairing.md). The function $U$ is rational over $\mathbf Q$, $m_{-T}=-m_T$, $U(O)=1$, and the traces of its divisor and the norms of its function by either $E'[2]$ or $E'[\delta]$ vanish additively and equal $1$ multiplicatively. The $432$-point orbit and all six rotations are retained. Write $[f](P)=\prod_T f(P-T)^{m_T}$ and $U_R(P)=\prod_{\epsilon\in\mu_6}U(P-\epsilon R)$ where $R$ is the transform of $(6,18)$ on $E_{108}$ to $E'$. Its six-point fibre has $W=3/2$ and is defined over $\mathbf Q$.

### Return with a second mark of conductor $72$

For two independent elliptic variables there is one rational-function identity
$$
 \prod_T\left(1-\frac{W(X-T)-r}{W(Y)-r}\right)^{m_T}
     =U(X)^3\prod_{\epsilon\in\mu_6}U(X-\epsilon Y).                \tag{1}
$$
The factors depending only on $Y$ cancel. The zero divisor of the difference comes from the six graphs of $\epsilon$ under the quotient map $W$; the $X$-pole contributes $3m$ by the $\delta$-trace. These divisor computations hold on the two-dimensional product, including where the graphs meet. At $X=O$ and generic $Y$, opposite marks on the left and opposite $\epsilon$ on the right give constant one.

Let $p$ be a good inert prime, $q=p^2$, $M=q-1$, and let $P_m$ be a primitive $\mathcal O_K/p^m$-generator. For a primitive $Q\in A$ and fixed $a\in(\mathcal O_K/p^m)^\times$ put $Y=[a]P_m+Q$. Evaluate $X=[c]P_m+d+Z$ with $d\in A$, $c\in\mathcal O_K/p^m$ and independent variable $Z$. For each $c,d$, applying the Steinberg relation term by term gives
$$
 \sum_Tm_T\left\{W(X-T)-r,\;1-\frac{W(X-T)-r}{W(Y)-r}\right\}
 =\left(3+\sum_{\epsilon}\tau_{(\epsilon a,\epsilon Q)}\right) C(c,d), \tag{2}
$$
where $C(c,d)=\{W(Y)-r,U([c]P_m+d+Z)\}$ and translations subtract their index. This identity uses each actual argument before taking the sum.

The operator on the right of (2) is invertible on this **whole native array** integrally at every sufficiently large $p$. To see this, extend coefficients by the prime-to-$p$ roots of unity for $A$. In the additive character $\vartheta$ of $A$, the augmentation on the $p$-group coordinate is
$$
 3+\sum_{\epsilon}\vartheta(\epsilon Q)
     =(1+u+v)(1+u^{-1}+v^{-1}),
 \qquad u=\vartheta(Q),\quad v=\vartheta(-\omega Q).
$$
Indeed the differences of $0,Q,-\omega Q$ give all six rotations. Over the complex numbers the vanishing condition is $\{u,v\}=\{\omega,\omega^2\}$. Since $Q,-\omega Q$ are an integral basis modulo $72$, such a $\vartheta$ has order three. These components are absent: the full sum over translations by $E'[2]$ of $C$ is zero by the exact norm of $U$. Every remaining augmentation is a nonzero fixed algebraic integer, hence a unit for all but finitely many $p$. In the group algebra of the remaining finite additive $p$-group, a unit augmentation gives an integral inverse by reduction modulo $p$ and nilpotence. The sum of the good idempotents and the inverse there descend under Galois. This procedure allows $Q$ on the original primitive conductor where the unrestricted positive average over $E'[72]$ would kill the native divisor.

One may specialize at $Z=O$ after the inversion. If an intermediate entry has a zero or pole, take its leading unit for a single local parameter. This is a multiplicative specialization on symbols: when $h$ has a pole, the resulting Steinberg relation is $\{u,-u\}=0$; otherwise one obtains an ordinary Steinberg relation or a slot $1$. At the desired indices $d=O$ and $c=p^{m-1}$ no regularization of $U$ is needed. Taking the independent sum over primitive $Q$ with coefficients $m_Q$ now gives $\{[W-r]([a]P_m),U([p^{m-1}]P_m)\}$; reversing all the $Q$ in (2) or changing the overall signs implements the convention $P-Q$. The choices $r=3/2$ and $r=0$ have $[W-3/2]=U^3U_R$ and $[W]=U$ by the [rank-one fibre](../notes/2026-12-07-the-rank-one-steinberg-fibre-and-its-primitive-valuations-for-e24.md). Subtraction leaves **precisely**
$$
               \{U_R([a]P_m),U([p^{m-1}]P_m)\}.                    \tag{3}
$$
Both slots in (3) are in $L_m=K(E'[p^m])$. This field has one place over $p$: on inert good CM reduction inertia already supplies the full Lubin–Tate units modulo $p^m$. The intermediate labels are justified over the fixed tame splitting extension. To descend the identities of symbols, restrict and corestrict; the degree of the added tame field divides a fixed integer and is a $p$-unit for the primes in question. At level $m$ choose independent Teichmüller reindexings in $a$ and $c$ to project to $(e_p,e_1)$, where $e_j=M^{-1}\sum_\zeta\widetilde\zeta^{-j}\sigma_\zeta$. In particular there is no extraneous character at an auxiliary split conductor and no sum over extra $p$-places.

### A fixed nonzero first coefficient

The following nonzero algebraic number occurs before any variation of $p$:
$$
                         (D\log U_R)(O)\ne0.                         \tag{4}
$$
Indeed $(D\log U)(O)=0$ by the original $E_{24}$ central mass. On the normalized $E_1$ frame of [R1257](../results/R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md), differentiating $[W-3/2]$ at $O$ and summing the six rotations gives
$$
 (D\log[W-3/2])(O)=72\sum_{T\in\mathcal P}\frac{y_T}{x_T(2-x_T^3)} .
$$
Here $W'= -6y/x^4$, the argument of the logarithmic derivative is $-T$, and $\sum_{j=0}^5m_j\epsilon^{-j}=6$. The original nonzero change of Néron tangent in passing to $E'$ does not affect (4). The [finite certificate](../scripts/e24-rank-one-full-derivative.js) uses the same $432$ points as R1257. At $71$ it finds no vanishing denominator, and the sum **before** multiplication by $72$ is $5+10\omega\ne0$. The fixed fibre calculation and this one reduction prove (4) in characteristic zero.

### What the fixed ramified input sees at every higher layer

Write $\Phi=K_p$, $\Phi_m=(L_m)_p$, use the strict Lubin–Tate parameter $[-p]Y=Y^q-pY$ and choose compatible $\pi_m$ with $[-p]\pi_m=\pi_{m-1}$. At the first layer $\pi_1^M=p$. A different primitive generator acts by a unit on the indicated graded lines; fix the same one in all formulas, using $S=[(-p)^{m-1}]P_m$ if necessary (the sign only changes the odd second slot). At every sufficiently large inert $p$, (4) gives a nonzero grade-one entry of $e_pU_R(P_m)$ after the external unramified scalar extension $\mathcal O=\mathbf Z_{p^2}$. More precisely, in $k\otimes_{\mathbf F_p}\mathbf F_{p^2}$, $k=\mathbf F_q$, the identity evaluation of the external coefficients kills the physical $\pi_m$ term of $e_p$, while their Frobenius evaluation retains it. Its coefficient is the reduction of $(D\log U_R)(O)$ in the chosen strict tangent. This is also immediate from the $e_1$ grade-one reading by applying Frobenius **only to the external coefficients**.

The norm to the first layer preserves this nonzero grade-one term. Indeed a step down has monic equation $Y^q-pY-\pi_{i-1}$. Modulo $\pi_{i-1}^2$ the norm of an integral series $1+cY+\cdots$ is $1+c^q\pi_{i-1}$. This follows by taking its resultant with $Y^q-\pi_{i-1}$ in the characteristic-$p$ quotient: all terms of degree at least two go to zero. Equivalently apply the same computation to the convergent factorization in factors $1+c_jY^j$. Iteration raises coefficients to $q$-powers, preserving $k$ and respecting both external coefficient embeddings.

Consequently, suppose for some $k_0\ge1$ that $e_1U(S)=p^{k_0-1}v$ in the local completed group with coefficients, and that the reduction of $v$ is nonzero in the deep Kummer line of [R1252](../results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md). For every $m\ge k_0$ one then has the **actual nonzero symbol**
$$
           (e_pU_R(P_m),e_1U(S))_{p^{k_0},\Phi_m}\ne1.              \tag{5}
$$
Here $p^{k_0-1}$ denotes a power on units, and the finite symbols are extended bilinearly to $\mathcal O/p^{k_0}$. Indeed the left side reduces to the mod-$p$ symbol of $(e_pU_R(P_m),v)$ by the compatibility of Hilbert symbols. The norm formula just proved reduces this to the first-layer pairing. In the latter the deep line has unit-filtration degree $p(p+1)-1=M+p$ and its Kummer character has break one. Thus it defines a nonzero functional on the grade-one quotient. Local duality and inertia equivariance put its dual on exactly the $e_p$ grade-one line, of dimension one over $k$. In terms of the two embeddings the deep $e_1$ at physical degree $M+p$ is in the Frobenius component (the physical action is $\zeta^p$), as is the grade-one $e_p$ in (4). The two contributing components therefore agree. This proves (5) without asserting that the unextended physical $e_p$ fixes the $\pi_m$ coefficient. The assumption on $v$ is substantive; (5) detects that original digit if present.

For all $m\ge k_0$ the field $L_m$ contains $\mu_{p^{k_0}}$ by the Weil pairing. Global reciprocity therefore equates the local invariant in (5) with minus the sum at non-$p$ places of the **same two global arguments**. One includes all primes dividing the numerator or denominator of $U_R([a]P_m)$, with their multiplicities and projected coefficients. At every good place away from $p$ the original $U(S)$ is a unit: its $p$-primary reduction misses all primitive $72$-marks. At primes over $2,3$ pass to fixed potential good reduction. Supersingularity collapses the whole $8$-part or $9$-part; every fibre of the surviving component has total signed multiplicity zero by the top-conductor primitivity of both $w,w^{-1}$. No mark reduces to $O$, so $U(O)=1$ fixes the constant reduction to one. Hence $U(S)$ there is $p$-divisible at every depth, including before the fixed prime-to-$p$ descent. Finitely many other primes of vertical coefficients may simply be included in the sum. A primitive divisor theorem locates ramification of the first slot; the formula for a tame Hilbert symbol still requires the residue of the original second slot there. Neither (4) nor reciprocity alone proves that this sum is nonzero for infinitely many varying $p$.

## 5. The entire non-p sum as six fixed elliptic divisibility sequences

Let $N=p^m$, $1\le k\le m$, $p$ sufficiently large and inert in $K=\mathbf Q(\omega)$, $M=p^2-1$, and take the rational functions, $P_m$, and rank-one point $R$ of [the single-place pairing](../notes/2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). Write $S=[p^{m-1}]P_m$. Fix the Weil-pairing orientation $e_n(\Omega z/n,\Omega\omega z/n)=\exp(2\pi i\,z\bar z/n)$ on the lattice $\Omega\mathcal O_K$. Reversing the conventional definition of the Hilbert or Weil symbol changes a common sign below. All discrete logarithms are in the explicitly specified finite cyclic group.

Put $F=K(72)$, the ray class field of ideal modulus $(72)$, **independent of $p$**. In $E'[72]$ fix a generator $T_0$ in the original orbit $\mathcal P$. Write $\epsilon=-\omega^2$, $T_j=[\epsilon^j]T_0$, $A_j=R+T_j$, $0\le j<6$. On all primitive marks label the classes by $w([\epsilon]^j\mathcal P)=\epsilon^j$, so $m_T=w(T)+w(T)^{-1}$. All six $A_j$ are nontorsion and defined over $F$. For each $A=A_j$, run over the prime ideals $\mathfrak l$ of $F$ of good reduction with
$$
 \mathfrak l\nmid 6p,\qquad \operatorname{Ann}_{\mathcal O_K}(\bar A)=(N).
$$
This is a finite set of primitive divisors of the CM division sequence of the fixed point $A$. Write $\nu_{\mathfrak l,A}=v_{\mathfrak l}(B_{(N)}(A))$, using $x([N]A)\mathcal O_F=\mathfrak a B_{(N)}(A)^{-2}$. Let $k_{\mathfrak l}$ denote the residue field and define
$$
 \xi_{\mathfrak l,A}=e_N(\bar A,[\omega]\bar A)^{N/p^k},\qquad
 H_{\mathfrak l,A}(\gamma)=
 \log_{\xi_{\mathfrak l,A}}\left(
  U([\gamma p^{m-1}]\bar A)^{(\#k_{\mathfrak l}-1)/p^k}\right).
$$
Inside $[\gamma p^{m-1}]$ any lift in $\mathcal O_K$ of $\gamma\in\mathbf F_{p^2}^\times$ gives the same point. The value of $U$ is finite and nonzero. Only $\widetilde\gamma$ multiplying the discrete logarithm below is the Teichmüller lift to the external unramified coefficient ring.

Up to the common sign, the discrete exponent of the **entire local symbol**
$(e_pU_R(P_m),e_1U(S))_{p^k}$ at the unique $p$-place of $K(E'[N])$, taken in the base $e_N(P_m,[\omega]P_m)^{N/p^k}$, is
$$
 \boxed{\displaystyle
 \frac{6}{M}\sum_{j=0}^5\epsilon^{-j}
 \sum_{\mathfrak l:\,\operatorname{Ann}(\bar A_j)=(N)}
   \nu_{\mathfrak l,A_j}
   \sum_{\gamma\in\mathbf F_{p^2}^\times}
       \widetilde\gamma^{-1}\,H_{\mathfrak l,A_j}(\gamma)
 }\quad \bmod p^k .                                                  \tag{1}
$$
The condition $\mathfrak l\nmid6p$ applies throughout. In particular, no conductor-$p^m$ division field or principal-unit Galois enumeration is needed on the right. All the multiplicities are integral and are retained modulo $p^k$.

### The fixed field and the six orbits

The conductor of the Grössencharacter of $E'$ is $(72)$ by [the original $E_{24}$ conductor computation](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). The conductor of $E_{108}$ over $\mathbf Q$ is $432$ (Cremona $432\,b\,2$). Automorphic induction gives norm $432/3=144$ for its CM Hecke conductor, so that ideal is $(12)$, since $2$ is inert and $3$ ramifies. For either curve the CM torsion field at level $72$ is $F$: on principal ideals prime to $72$ the CM Artin symbol mod $72$ has the form $t\mapsto t/w_E(t)$, with $w_E$ a finite character of conductor dividing $(72)$ whose restriction to $\mu_6$ is the identity. This map on $(\mathcal O_K/72)^\times$ has kernel precisely $\mu_6$, so has the full ray quotient as image of order $2592/6=432$. Inverse Artin convention gives the same field. The ratio of the two CM Hecke characters is the twist character of the scaling $\eta^6=-6$. It has conductor dividing $(72)$ and cuts out $K(\eta)$ because $\mu_6\subset K$. Thus $R$ and all $72$-marks lie in $F$.

For $g\in\operatorname{Gal}(F/K)$ write $gR=[u_g]R$; $u_g\in\mu_6$ comes from the twist. On the $72$-marks the modified action $T\mapsto[u_g^{-1}]gT$ is exactly the action for $E_{108}$ under the same scaling. It is free on primitive marks and has six orbits of size $432$, each represented by one $T_j$: its image has intersection $1$ with $\mu_6$ and index six in the unit group. For the unmodified action one has $w(gT)=w(T)$. This distinction is needed in reducing (1) to six rows.

### Accounting for the places and the orientation

Set $L_m=K(E'[N])$, $F_m=FL_m$. Since $L_m/K$ is totally ramified at $p$ and $F/K$ is unramified there, $[F_m:L_m]=432$ and $\operatorname{Gal}(F_m/F)$ is the entire $\left(\mathcal O_K/N\right)^\times$. Use the global pairing with first slot $e_pU_R(P_m)$ and the unprojected second slot $U(S)$. At the unique $p$-place of $L_m$, equivariance with respect to the Teichmüller subgroup leaves only $e_1$ in the second argument, since the target has determinant $\zeta^{p+1}$. Taking the sum of local invariants after scalar extension to $F_m$ multiplies the invariant over that single $p$-place by $432$. Global reciprocity gives its negative as the sum at non-$p$ places.

At $2,3$ the second slot is uniquely $p$-divisible by the reduction argument in the single-place note. At all other non-$p$ primes it is a unit. The divisor of $U$ has no vertical components at any good $\mathfrak l\nmid6$: all the $72$-torsion sections are distinct, none of its marks meets $O$, and $U(O)=1$. Each translate defining $U_R$ is an automorphism of the good elliptic scheme over $F$, hence also contributes no vertical component. Thus all remaining tame symbols can be computed by taking the valuation of the first slot and the power residue of the second.

For the moment keep $A=T+[\alpha]R$ with $T$ primitive and $\alpha\in\mu_6$. A contribution to $v(U_R([\widetilde\beta]P_m))$ from this horizontal zero or pole requires $[\widetilde\beta]\bar P_m=\bar A$. In particular $\operatorname{Ann}(\bar A)=(N)$. Conversely this annihilator condition implies $\mathcal O_K\bar A=E'[N]$ in the residue field: all endomorphisms are defined over $F$ and $N$ is prime to the residue characteristic. Therefore $\mathfrak l$ splits completely in $F_m/F$. For each $\beta\in\mathbf F_{p^2}^\times$ there is exactly one of its places where $\bar P_m=[\widetilde\beta^{-1}]\bar A$. At this place the contribution to the valuation is $m_T\nu_{\mathfrak l,A}$, since $[N]$ is étale and preserves the valuation of the local parameter of the difference. Multiple colliding branches count with their signed multiplicities.

In this place the chosen global base of roots of unity reduces to $\xi_{\mathfrak l,A}^{\operatorname{Norm}(\widetilde\beta)^{-1}}$. The change of discrete logarithm base multiplies the coefficient by $\operatorname{Norm}(\widetilde\beta)=\widetilde\beta^{p+1}$. Multiplying by the first idempotent weight $\widetilde\beta^{-p}/M$, then setting $\gamma=\beta^{-1}$, gives precisely $\widetilde\gamma^{-1}/M$. No residue-field extension changes the depth here. The displayed Weil pairing is primitive since $\bar A,[\omega]\bar A$ are a $\mathbf Z/N$ basis. Grouping $A=[\alpha](R+T')$ leaves $\xi$ and $\nu$ unchanged, while the inner $\gamma$ sum gains a factor $\alpha$. Summing over the six rotations now gives $\sum_\alpha\alpha m_{\alpha T'}=6w(T')^{-1}$.

Finally replace $T$ by $T'=[u_g^{-1}]gT$ and reindex all primes of $F$ by $g$. The inner $\gamma$ sum gains $u_g^{-1}$, and $w(T')^{-1}=u_gw(T)^{-1}$. Thus all $432$ rows in each modified orbit agree. This cancels the scalar extension degree and proves (1).

### Two adjacent CM division functions supply the orientation

There is a completely algebraic way to read the same residue orientation in $F$. For the equianharmonic sigma function with lattice $\Lambda=\Omega\mathcal O_K$ define
$$
 C_N(z)=\omega^2\frac{\sigma((N-\bar\omega)z)}{\sigma((N-\omega)z)}
       =\omega^2\frac{\Psi_{N-\bar\omega}(z)}{\Psi_{N-\omega}(z)} .  \tag{2}
$$
The two CM indices have equal odd norm $N^2+N+1$; the common power of $\sigma(z)$ in the division functions cancels. The sigma quasi-period exponent cancels by $\eta(\lambda)=\pi\bar\lambda/\operatorname{area}(\Lambda)$, and the parity sign cancels since each index is a unit modulo $2$. This is an elliptic function over $K$, equivalently the function with divisor $[E'[N-\bar\omega]]-[E'[N-\omega]]$ and value $\omega^2(N-\bar\omega)/(N-\omega)$ at $O$.

On a primitive $N$-torsion point $z=\Omega b/N$, use quasi-periodicity to translate by $Nz=\Omega b$. The two residual arguments are $-\bar\omega z$ and $-\omega z$, so that their sigma ratio is $\omega$ and cancels the displayed prefactor. The exponential is $\exp(2\pi i\,b\bar b/N)$. Thus $C_N(z)=e_N(z,[\omega]z)$ with the stated convention. This can be specialized at the primitive primes in (1), even if their residue characteristic divides $N^2+N+1$: the support of the horizontal divisor remains disjoint from the $N$-torsion sections since $N$ and both endomorphism indices are coprime. A possible vertical scalar is a unit there, by evaluating $C_N$ on any nonzero $N$-torsion section after unramified base change, where its exact value is a root of unity. Hence
$$
                 \xi_{\mathfrak l,A}=\overline{C_N(A)}^{N/p^k}.
$$
This retains the orientation of each individual residue group rather than identifying its generators noncanonically.

Streng's theorem guarantees primitive divisors for each of these six points at sufficiently large indices. It does not control the signed sum in (1). In particular a valuation divisible by $p$ loses a digit of sensitivity, one divisible by $p^k$ contributes zero, and other terms can cancel a nonzero term. The stated criterion concerns the complete weighted sum.

## 6. The sufficient all-primary test and what is still needed

Take \(m\ge3\), \(k=3\) in the complete six-row expression of §5. If that expression is nonzero modulo \(p^3\), the actual local Hilbert symbol
\[
 (e_pU_R(P_m),e_1U(S))_{p^3}
\]
is nontrivial. Consequently the same original global class \(e_1U(S)\) is not divisible by \(p^3\) in the completed global unit lattice. The global identification in §3 and the entire-Selmer bound of R1252 and R1258 then give \(s\le3\); parity and the finite Cassels pairing give rank exactly two and \(\Sha(E_{24}/\mathbf Q)[p^\infty]=0\).

The deep-line statement of §4 is useful when isolating the first surviving original digit. The sufficient nonzero-symbol test above does not require assuming in advance that this digit survives. Proving nonzero total residue for infinitely many varying \(p\) would complete the topic on this one fixed curve.

Streng's primitive-divisor theorem alone does not prove this. At level \(m=1\) a height argument bounds the primitive multiplicity below \(p^2\), proving the asserted first-input statement. At level \(m=3\) the available height bound is of order \(p^6/\log p\), not \(p^3\); a multiplicity can vanish modulo \(p^3\). Even a nonzero individual contribution can cancel in the full six-row sum. No such cancellation has been ruled out here.

### Root audit and independent exact checks

The root agent read all five notes in full, checked their divisor and constant identities, and read the cited Streng theorem, the CM Weber-field statement and the rank-one curve data in primary sources. The original primitive eighteen polynomial, the 81-division and 27-factor certificates, the 118-degree fibre gcd and the complete 432-orbit minors were independently rerun and passed. The same-72 first-derivative script was separately rerun: its 432-point sum at \(71\) is \(5+10\omega\), the direct 2592-term derivative is exactly \(72\) times that sum, all original marked points remain distinct, and no displayed denominator vanishes.

For §5 the root also checked the finite-field orientation directly from sigma quasi-periodicity: the two indices \(N-\omega,N-\bar\omega\) have equal norm, the residual sigma ratio is \(\omega\), and the prefactor \(\omega^2\) removes it, leaving \(\exp(2\pi i\,b\bar b/N)\). The tame idempotent weight gains precisely \(\operatorname{Norm}(\widetilde\beta)\) when converting the residue generator, giving \(\widetilde\gamma^{-1}\). The six rotations contribute \(6w(T)^{-1}\), and the 432 modified Galois orbits cancel exactly the fixed scalar-extension degree. These steps retain the entire global symbol.

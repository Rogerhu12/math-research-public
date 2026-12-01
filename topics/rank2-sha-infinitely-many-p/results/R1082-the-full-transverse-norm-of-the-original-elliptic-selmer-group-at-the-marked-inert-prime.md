# The full transverse norm of the original elliptic Selmer group at the marked inert prime

**2026-12-01 加强。** [同一原浅惯性素数的二面体对偶证明](R1082-dihedral-duality-gives-the-full-transverse-finite-norm-even-at-the-original-shallow-inert-prime.md) 已去掉本篇为直接补齐槽数而使用的 $ae-r+1\ge e$ 假设。对原 $p\parallel t+1$ 的短素数，只要原娘类保留至少三槽，实际 Poitou–Tate 图的 $G,c$ 不变性就给整个横截范数 $kv_t$。本篇在较深精度下的证明与有限局部计算仍保持有效。

**已证明。** 在同一个真实最浅正则圆 $J/K$ 和检测两条原始符号线的惯性素数 $t$ 上，普通有限 Selmer 范数的像为父点线 $ku$，把 $t$ 上全部地方改为横截条件后，范数的像为归一化惯性导出类的直线 $kv_t$。两条正号线独立。原椭圆曲线在 $J$ 上的每个负号通常 Tate–Shafarevich 类，都有一个在 $t$ 上全部地方严格为零的有限代表，两组 Selmer 结构可以使用同一批短块代表。

Take the original $E=E_{137}$, $K=\mathbf Q(\sqrt{-7})$, $V=E[p]$ at a common sufficiently large study prime, and a least-depth regular character field $J/K$ with generator $h$. Write $k=\mathbf F_p$, $R=k[\mathrm{Gal}(J/K)]$, $e=p-1$, $z=h^{1/2}-h^{-1/2}$, $N=z^e$, and $J_\ell=R/z^\ell$. Let $S=\mathrm{Sel}_p(E/K)$, $S^-=kZ$ in point Kummer coordinates, $d=\dim S^+$, $u\in S^+$ the genuine primitive residual Heegner class at $J$, and $K_1=\ker B_J(\cdot,Z)$. We use the established whole ordinary calculation
$$
 M=\mathrm{Sel}_p(E/J)=Rg\oplus J_2^{d-2}\oplus k^2,\quad
 g\text{ positive},\quad \mathrm{cor}\,g=u .
$$
For $x\in K_1/ku$ a signed two-slot class over $K$ gives a finite negative representative $b_x\in M$ of the true elliptic class $\beta_x$, with $zb_x=\mathrm{res}\,x$ after choosing its bottom representative. The specified Heegner two-slot lift of $u$ similarly gives $b_u$ with $zb_u=\mathrm{res}\,u$; its elliptic Weil–Châtelet image is zero since the lift is the Kummer of a point of the genuine norm kernel. Thus $b_u$ belongs to the elliptic point Kummer image. [The entire marked negative elliptic group and its finite norm](R1082-the-entire-negative-elliptic-cassels-tate-group-and-full-finite-norm-at-a-least-depth-regular-circle.md)

Choose the strong inert prime of the complete derivative theorem with $u(t)\ne0$ and $Z(t)\ne0$. Here the complete derivative theorem is [the original one-slot inert descent](R1082-an-inert-derivative-of-the-original-marked-point-has-exactly-one-less-slot-at-the-least-depth-regular-circle.md); the extra precision in the next sentence is essential for the full permutation-module conclusion. Use precision $p^a$ with $ae-(r-1)\ge e$, where $r$ is the depth of the complete parent Fourier tensor. The Frobenius prescription, the prime $t$ and the divided daughter are at this one precision. The field $J$ splits at $(t)$, so the $p$ local branches all have the same local base field. At each branch $V$ is constant and the unramified and transverse local planes are complementary self-dual planes for the local Tate pairing: the transverse plane consists of classes coming from the genuine ramified ring digit. Its self-pairing is zero because it factors in both variables through the same character and $p$ is odd. Finite–transverse cross-pairing is perfect. The positive finite $u(t)$ and negative finite $Z(t)$ span the two distinct Frobenius lines. In particular the residual transverse group downstairs is the strict subspace
$$
 S(t)=\{x\in S^+:x(t)=0\},\qquad\dim S(t)=d-1.
$$
This follows from reciprocity against the full finite localization. Write $M^t$ for the group over $J$ with the transverse condition at each branch and the genuine finite condition elsewhere. The intersection $M\cap M^t$ is the strict kernel $M_0$ of localization of $M$ at those branches.

## The complete finite localization

Identify the finite target with $V\otimes R$ by all the branch evaluations. They use the same arithmetic Frobenius after the natural transports to the reference branch. Locally $N\operatorname{loc}(g)=\mathrm{res}\,u(t)$, so at least one component of $\operatorname{loc}(g)$ in a two-component $R$-basis is a unit. It generates a free direct summand. Its invariant line has positive elliptic direction $u(t)$. The negative constant $\mathrm{res}\,Z(t)$ is therefore outside it.

For each $b_x$ first subtract $c_0 b_u$ with $c_0\in k$ chosen so that $x-c_0u$ vanishes at $t$. Its localization is now annihilated by $z$, hence constant on every branch. The class has negative conjugation sign; conjugation on a constant array acts simply on $V$, also if the chosen origin has been translated. A multiple of the point Kummer $\mathrm{res}\,Z$ therefore kills the entire remaining array. Both corrections were point Kummers, so we have produced a strict representative of the same $\beta_x$. Choose a basis $x_i$ of $K_1/ku$ in this way. Their corrected $z$-multiples are the independent restrictions of the vectors in $K_1\cap S(t)$. The remaining one-slot classes in $M$ are restrictions of base classes and have finite arrays in the span of the two indicated constants. This proves
$$
 \operatorname{loc}_t(M)=R\operatorname{loc}(g)\oplus k\,\mathrm{res}\,Z(t),
 \qquad \dim M_0=2d-3 .
$$
The true nonhomogeneous residual class $v_t$ lies in $S(t)$ and has $B_J(v_t,Z)\ne0$ by the full second-slot finite–singular calculation. Its restriction is independent of the socles just constructed. Counting dimensions now gives the full strict module
$$
                 M_0=\bigoplus_{i=1}^{d-2} R b_i^{\,0}
                          \ \oplus k\,\mathrm{res}\,v_t,
                 \qquad R b_i^{\,0}\simeq J_2 .
$$

## The last transverse slot

Divide the actual $t$-derivative by $z^{r-1}$ as in the complete derivative theorem, retaining $e$ slots and the transverse condition. In the norm-kernel lattice this is a class with coefficients $A_J[z^e]=A_J[p]$. Include it into the permutation coefficient $W[p]$ for $W=\mathrm{Res}_{J/K}E$, using the full augmentation ideal $zR\hookrightarrow R$. In the normalized faithful coordinate the inclusion sends $1$ to $z$ up to a unit. Its bottom thus gives a class $b\in M^t$ with
$$
 z^{e-1} b \in k^\times\,\mathrm{res}\,v_t .
$$
At $t$ its value on the transverse generator in the faithful lattice has exactly one factor of $z$: the second slot is the nonzero finite–singular image of $u(t)$, and the first slot is strict. Thus its full permutation array starts at $z^2$ with a nonzero vector coefficient. It has cyclic length exactly $p-2$. The map on global cohomology is injective by vanishing of $H^0$ on the successive $V$-quotients. At every branch of $t$ the label is split, so inclusion preserves the genuine transverse coordinates, including zero finite coordinate. The divided element has length $e$ and its cyclic span meets $M_0$ precisely in its last line $k\,\mathrm{res}\,v_t$.

By global reciprocity the entire transverse local image of $M^t$ belongs to the annihilator of $\operatorname{loc}_t M$ for the perfect cross-pairing on the $p$ branches. That annihilator has dimension $2p-(p+1)=p-1$ and is cyclic over $R$. Indeed the orthogonal complement of the free primitive vector summand in the free rank-two local label is free of rank one by perfect local duality; the additional independent invariant line cuts out its augmentation ideal. This also follows by taking the dual of the explicit quotient $(V\otimes R)/\operatorname{loc}_t M\simeq R/(N)$. The $p-2$ dimensional image already obtained therefore leaves at most one missing dimension.

Both finite and transverse structures are self-dual on the original elliptic $V$ over the number field $J$. The Mazur–Rubin local parity formula gives
$$
 \dim M^t-\dim M\equiv
 \sum_{w\mid t}\dim H^1_f(J_w,V)/(H^1_f\cap H^1_{\rm tr})(J_w,V)
 = 2p\equiv0\pmod2 .
$$
The current lower bound $\dim M_0+(p-2)=p+2d-5$ is even, while $\dim M=p+2d-2$ is odd. The full transverse image consequently has dimension $p-1$, and equals the entire annihilator. [Mazur and Rubin, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf)

Take $g_t\in M^t$ mapping to a generator of this transverse image. It has length $p$: otherwise $z^{p-2}g_t$ would be invariant globally with a nonzero transverse localization. But all invariants descend uniquely to the residual transverse group $S(t)$ since $V(J)=0$, $t$ splits, and the ordinary conditions reflect at the unramified good or regular places; every such localization is strict. Now $z g_t$ and $b$ generate the same $p-2$ dimensional local submodule up to a unit, so their appropriate difference is in $M_0$, killed by $z^2$. Applying $z^{p-2}$ gives
$$
 N g_t\in k^\times\,\mathrm{res}\,v_t .
$$
Scale $g_t$ and take its positive projection. Its cyclic module has the same full norm, meets $M_0$ only in the socle, and supplies the entire local image. Together with the corrected strict two-slot representatives this yields
$$
 M^t= R g_t\oplus\bigoplus_{i=1}^{d-2}R b_i^{\,0},\qquad
               \mathrm{cor}_{J/K} M^t=kv_t,\qquad
               \mathrm{cor}_{J/K} M=ku .
$$
The last two norm statements are in finite Galois cohomology and use injectivity of the residual restriction. Only the strict intersection in this calculation belongs to both local structures. In particular $g_t$ has a nonzero transverse component above the strong place.
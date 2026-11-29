# R1428　原 Fourier 相邻输出的同一 Cartier 多项式旗与全部 Wronskian 非零

2026-11-29。**已证明。** 设 $p=6N+5>37,\ m=(p-1)/2,\ K=\overline{\mathbf F}_p$。沿 R1401、R1403，在 $E_0:t^2=1-u^3$ 取同一
$$
 \tau=utG_N(u^3),\quad D=d/(du/t),\quad D\tau=1,\quad
 Y=\frac{u\mathsf P(u^3)}{\mathsf Q(u^3)}
   =\frac{uP_0(u^3)}{Q_0(u^3)} .
$$
$\mathsf P=x^dP_0,\ \mathsf Q=x^dQ_0$ 是 R1137(T47–52)、R1330 的原对与既约对。记 $q=1+3d,\ s=p-q$；在 $P_\pm=(0,\pm1)$ 有 $\operatorname{ord}(Y\mp\tau)=s$，其中 $m<s<p$，$Y$ 的极除子次数为 $p-1-2q$。令 $W_\ell$ 依次以 $1,\tau,\ldots,\tau^\ell,Y,\tau Y,\ldots,\tau^{\ell-1}Y$ 为列、$D^0,\ldots,D^{2\ell}$ 为行。则
$$
                    W_\ell\ne0 \qquad(1\le\ell\le m).                 \tag{1}
$$
特别 $2m+1=p$ 的整张 Wronskian 也非零。以下在常数函数域上证明，最后还原到整曲线给近顶三个非零尺度。

## 1. 原两条单 Cartier 行各自的指定支持长度

写原 $E:V^2=U^3+v^2$，$Q=(0,v),\ v^2=-108,\ v^p=-v$，取 $c^3=-v^2$，$U=c u,\ V=v t$。记 $F:E\to E'$ 为相对 Frobenius，$L=\mathcal O_E(O),\ L'=\mathcal O_{E'}(O')$，$T_R=\mathcal O_{E'}([R]-[O'])$。用原模型识别两轴坐标；$FQ=-Q$。两个不变导数相差固定非零标量。R1137(T47–51) 的相对、系数线性输出为
$$
 \phi=\Phi(U^m)=c u\,\mathsf Q(u^3),\qquad
 \phi_-=\Phi(U^{m-1})=-a_0 c^2 u^2\mathsf P(u^3),\qquad
 Y=-\frac{\phi_-}{a_0c\phi},\quad a_0=\delta/(2v^2).
$$
对 $f=\phi,\phi_-$ 作原束映射 $C_f:F_*L\to L'$，局部以 $h\mapsto C_{\rm rel}(fh\omega)/\omega'$ 读取。$f$ 是 $L^{p-1}=\mathcal O((p-1)O)$ 的非零截面。每个几何点在正则帧中至多有 $p-1$ 阶零，故该映射满：若局部系数的首阶为 $a<p$，乘适当局部截面消去单位、补至参数的 $p-1$ 次项即可读出 Cartier 单位。在 $L$ 的任意帧上作此核验时，$L^p=F^*L'$；不变微分无零。记两个核为 $B_\phi,B_{\phi_-}$。

对每个 $R$ 扭以 $T_R$，源、靶 $H^0$ 各一维、$H^1=0$，因投影公式下都是属一的度一线。R1061.46–59、R1407 §§1–2 支付的同一 Miller 帧给这两条直线在 $R\ne O'$ 的映射标量为 $\Phi(f)(R)$，无附加的有限零极（沿源 $O$ 刚化的 $t^{p-1}$ 系数恒一）。该直线映射的零除子总次数 $p-1$：源线是 $(F^\vee)^*\widehat L$，靶线是 $\widehat{L'}$，度数分别 $-p,-1$，如 R1407 §2 的对角评价所算。$\Phi^2=[-1]^*$ 而源为偶，故两行在穿孔参数椭圆的输出依次是 $U^m,U^{m-1}$，即在 $Q,-Q$ 各自有准确长度 $m,m-1$。第一行已用完总次数；第二行另有 $O'$ 长二。

说明这些是原束核的不可分解长度。任一 $B_f$ 是秩 $p-1$、度零、半稳定丛：若有正次数子丛，则对每个 $T_R$ 均有非零截面，违背一般点上的行可逆。按 [Atiyah 原文 Part II Theorem 5 及 Corollaries 1–2](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=19) 的属一分类（R1407 §3 已将其用到原束），零点 $R$ 的 $h^0(B_f\otimes T_R)=1$ 给唯一一块 $F_j\otimes T_R^{-1}$，其中 $F_j$ 为秩 $j$、有截面的不可分解幺幂丛。长度 $j$ 就是上述直线映射的零阶。具体地，扭以 Poincaré 族后，$R^1p_{2*}$ 的丛核项是直线映射的余核。$F_1=\mathcal O$ 的对应 $R^1$ 是原点的长一层（由度一线的单零评价），各 $F_j$ 的 $p_{2*}$ 均零（一般无截面且无基底扭），故 $0\to F_{j-1}\to F_j\to\mathcal O\to0$ 的过滤把 $R^1$ 的长度累加至 $j$。扭 $T_R^{-1}$ 将支持平移到 $R$。于是第一核的两块恰为 $F_m\otimes T_{\pm Q}^{-1}$。第二核在同两点各含一块 $F_{m-1}\otimes T_{\pm Q}^{-1}$。下一节确定这些块在同一 $F_*L$ 中的实际像。

## 2. 同一两个 Miller 乘子与原导数旗

对 $1\le j\le p$，取 $\mathcal U_j=\ker(D^j:F_*\mathcal O_E\to F_*\mathcal O_E)$。在基曲线各局部可选正则坐标 $z=\tau-b$，其中 $b$ 为导子常数，且 $dz=du/t$。在 $\tau$ 的唯一 $p$ 阶极处，$d\tau$ 正则使唯一负项为局部参数的 $-p$ 次项，可用有理局部参数的倒数的 $p$ 次幂（乘首系数）消去，在其它点取 $b=0$ 后再减常项即可。$1,z,\ldots,z^{p-1}$ 给局部 $F_*\mathcal O$ 基，因为在每个长 $p$ 的 Frobenius 纤维上 $z-z(P)$ 的线性项是单位。故 $\mathcal U_j$ 由前 $j$ 项生成，有逐级商 $\mathcal O$，且全局 $h^0(\mathcal U_j)=1$（全域正则函数只有常数），是上述 $F_j$ 的这一具体实现。最后的认同也可由度零过滤、Atiyah 分类与截面维数一直接得出。

$F^*\mathcal U_j$ 为平凡秩 $j$ 丛：在 $E\times_{E'}E$ 上，两因子的 $z$ 之差不随所减的 $F^*b'$ 改变，将该差的幂 $0,\ldots,j-1$ 作列，局部相对第二因子的 $z$ 幂是对角全一的三角基变换，得到全局基。这同时支付以下 Hom 的维数。

对 $R=\pm Q$，取 $g_R=K(T,R)$ 为原 Miller 乘子。作为 $L\otimes F^*T_R$ 的截面，它在 $-FR$ 有一个简单零，无其它零。这由 R1407 §1 中核的除子 $(p-1)[O]+[-FR]-F^*[R]$ 直接得出。具体地 $g_Q=U/(V+v)^{2k},\ g_{-Q}=U/(V-v)^{2k}$，$k=N+1$，如 R1419 §1。乘以同一个 $g_R$ 给实际丛内映射
$$
       \mathcal U_j\otimes T_R^{-1}\ \longrightarrow\ F_*L .           \tag{2}
$$
对于 $j\le p-1$ 它逐纤维单射：在简单零取局部参数、除截面单位，可用 $(z-z(P))^i,\ 0\le i<j$ 作基；相乘后的首阶为 $1,\ldots,j<p$，在长 $p$ 纤维内仍独立。其余点乘单位。

该指定同型类的**任何**丛嵌入都有 (2) 的同一个像。由伴随和上面的平凡拉回，
$$
 \dim_K\operatorname{Hom}(\mathcal U_j\otimes T_R^{-1},F_*L)
 =\dim_K H^0\!\left((F^*\mathcal U_j)^\vee\otimes L\otimes F^*T_R\right)=j .
$$
而 (2) 与 $1,D,\ldots,D^{j-1}$ 的预合成已给 $j$ 条线性独立的映射，因为 $D$ 在 $\mathcal U_j$ 的一般纤维上是一个长 $j$ Jordan 块。故任一映射都是 (2) 预合成 $D$ 的常系数多项式。若是嵌入，该多项式的常数项必须非零，所以在整丛可逆。这证明第一核的两块就是 $g_Q\mathcal U_m,g_{-Q}\mathcal U_m$ 带前述扭，且第二核在同两点的块正是将这两条实际旗各缩短一级；这里不单由抽象 Jordan 型认同嵌入。

## 3. 两个原乘子在常数域上的最大连续段

记 $\mathbb L=K(E)^p$，$\mathscr K=K(E)$，$U_a=\langle1,\tau,\ldots,\tau^a\rangle_{\mathbb L}$（此记号不是椭圆横坐标）。将泛纤维的相对 Cartier 泛函按不变微分、基标量固定，等价于取 $\tau^{p-1}$ 坐标 $\lambda$：因为可分坐标 $\tau$ 满足 $d\tau=du/t$，只读第 $p-1$ 槽。乘积配对 $\lambda(ab)$ 非退化，因为 $\mathscr K$ 是域且 $\lambda\ne0$。置
$$
 H_\phi=\ker\lambda(\phi\,\cdot),\qquad
 H=H_\phi\cap\ker\lambda(\phi_-\,\cdot).
$$
$Y$ 非常数且 $D^2Y\ne0$：在 $P_+$ 以 $\tau$ 为参数，首误差阶 $s$ 的二阶导首项乘 $s(s-1)\ne0$。因此 $Y\notin\mathbb L$，两函子独立，$\dim H=p-2$。由 §2，在兼容的有理线帧中有
$$
 H_\phi=g_Q U_{m-1}\ \oplus\ g_{-Q}U_{m-1},\qquad
 H\supset H_0=g_Q U_{m-2}\ \oplus\ g_{-Q}U_{m-2}.                   \tag{3}
$$
改动目标线帧仅将 $g_\pm$ 各自乘 $\mathbb L^\times$，不改旗。$H_0$ 的维数为 $p-3$。于是从 $\langle g_Q,g_{-Q}\rangle_{\mathbb L}$ 选一组基 $a,b$，使
$$
                  H=aU_{m-1}\oplus bU_{m-2},\qquad
                  H_\phi=aU_{m-1}\oplus bU_{m-1}.                   \tag{4}
$$
确实 $H/H_0$ 是两条最高单项 $\tau^{m-1}g_\pm$ 所张二维商中的一条线，取其系数向量为 $a$ 即可。

$\tau H$ 不包含于 $H_\phi$。否则 $\lambda(\tau\phi\,H)=0$，非退化性给 $\tau\phi\in\mathbb L\phi+\mathbb L\phi_-$。除以 $\phi$，由于 $\tau\notin\mathbb L$，$\phi_-$ 的系数非零，故 $Y$ 是 $\tau$ 的一次多项式，违 $D^2Y\ne0$。在 (4) 中乘 $\tau$ 后唯一可能越出 $H_\phi$ 的顶项是 $\tau^m a$，所以它确实在 $H_\phi$ 之外，得到全域的直和
$$
                         \mathscr K=aU_m\oplus bU_{m-1}.              \tag{5}
$$
这给 (4) 中的连续乘 $\tau$ 的段以准确末边界：若 $h,\tau h,\ldots,\tau^j h$ 都在 $H$，则在 $h=aP(\tau)+bQ(\tau)$ 的唯一表示中，$\deg P\le m-1-j,\ \deg Q\le m-2-j$（负次数表示零）。证明逐次使用 (5) 的唯一展开，第一次乘 $\tau$ 仍落 (4) 即要求两个顶系数都零，以后在已经缩短的旗内重复；等价地对段长归纳，同时比较 $h$ 和 $\tau h$。故无非零长度 $m+1$ 的段，非零长度 $m$ 的段首必是 $a$ 的 $\mathbb L$ 倍数，并且其下一次幂不在 $H_\phi$。

## 4. 全部原 Wronskian 及近顶的三个指定单位

若 $W_\ell=0$，普通 Wronskian 的导子常数域判据给 $\mathcal A,\mathcal B\in\mathbb L[T]$ 满足 $Y\mathcal B(\tau)=\mathcal A(\tau),\ \deg\mathcal A\le\ell,\ \deg\mathcal B\le\ell-1,\ \mathcal B\ne0$。该判据可逐阶证明：除以非零第一列的函数，去掉归一成一的首列与首行，得到余下比值各自导数的低一阶 Wronskian；归纳后对常数线性关系取一阶原函数即可。这里导子常数是全部 $\mathbb L$，且次数 $<p$ 的纯 $\tau$ 幂独立，故分母不能为零。

取 $h=\mathcal B(\tau)/\phi\ne0$。则 $h\phi,h\phi_-$ 的 $\tau$ 次数分别至多 $\ell-1,\ell$。在 $0\le i\le p-2-\ell$，两者各乘 $\tau^i$ 仍无 $\tau^{p-1}$ 槽，故 $h,\tau h,\ldots,\tau^{p-2-\ell}h\in H$。若 $\ell<m$，段长 $p-1-\ell\ge m+1$ 已与 §3 矛盾。若 $\ell=m$，段长恰 $m$，所以 $h$ 是 $a$ 的非零常数域倍数。但 $h\phi$ 的次数严格至多 $m-1$，故 $\lambda(\tau^m h\phi)=0$，即 $\tau^m h\in H_\phi$，与 (5) 矛盾。这证明 (1)。

对 $q\le\ell=m-r\le m$ 置 $b_\ell=\ell(p-2q)-q$。R1403.4–5 的两标记零阶及各真实极点界给出
$$
 \Pi_r=W_\ell Q_0(u^3)^{2\ell+1}/u^{b_\ell}\ \in K[u]_{\le r},\qquad
 \Pi_r(\zeta u)=\zeta^{1-\ell^2}\Pi_r(u),\qquad\Pi_r\ne0.           \tag{6}
$$
确实在两个标记各至少有 $b_\ell$ 阶零，在每个 $Y$ 极点阶 $j$ 至多 $(2\ell+1)j$ 阶极。因此分母的所有有限极按整重数被消去，所余 $O$ 极阶至多 $(2\ell+1)\deg D_Y-2b_\ell=2r$。反演的列号和导数行号总是 $(-1)^{\ell(\ell+1)}=1$，故它是只在 $O$ 有极的偶函数，即 $u$ 多项式。三次旋转的列权指数总和为 $\ell(\ell+1)$，导数行去掉 $(2\ell+1)\ell$，而 $b_\ell\equiv-1\bmod3$，即得 (6)。此处 $m-2\ge q$：R1403 §1 已付 $T=\deg Q_0\ge N/2$ 且 $T\le N-d$，故 $N>0$ 时 $d=N$ 不可能；于是 $d\le N-1$ 给 $q\le m-4$。特别 $\Pi_0,\Pi_1,\Pi_2/u$ 的每一个都是 $K^\times$ 中的常数。

在一般点用 $\tau$ 减该点的常值，以局部 Taylor 系数消去首 $\ell+1$ 列并反序最后 $\ell$ 列，亦有
$$
 W_\ell=(-1)^{\ell(\ell-1)/2}\left(\prod_{j=0}^{2\ell}j!\right)
 \det\left(\frac{D^{i+j+2}Y}{(i+j+2)!}\right)_{0\le i,j<\ell}.
$$
行号最高 $2m=p-1$，所有阶乘均可逆。此前的两个标记接触在 $q\le\ell$ 时一般需越过 $p$ 槽；(1) 的非零来自同一原 Fourier 行的指定嵌入与 (5)，不假越界后的任意 Taylor 系数为单位。原 $q\le4$ 仍待证明；三个近顶单位不等于原 $e,K_4$。全文纸证。


**root 核验。** 回读 [R1061 §§16–18](R1061-actual-genus-two-etale-cover-and-original-three-torsion-Petri-point.md) 的全部相对 FM、Miller 帧与 $\Phi^2$，[R1137](R1137-original-Lame-conjugation-with-complete-boundaries.md) 的相对系数线性定义及 T47–49，[R1403](R1403-original-all-pole-Wronskian-and-wrapped-jet-defect-bound.md)、[R1407](R1407-original-Cartier-kernel-Atiyah-lengths-and-etale-towers.md) 全文。亲读 Atiyah Part II 的原定理及正特征适用范围，未使用 Part III 的特征零张量公式。独核 $F^*\mathcal U_j$ 的全局差坐标、实际乘子简单零后的纤维阶、Hom 的完整维数和 $D$ 多项式单位准则，从而确定两个块是同一导数旗中的实际像。常数函数域上的完整 $p$ 维直和、最长段边界、$\ell=m$ 的分母末槽，以及近顶极界、反演和三次字符均逐项纸核。此前只知抽象分解或小 $\ell$ 非零，不能代替这里的实际嵌入；本篇仍不把三个近顶单位认作原 $e,K_4$，主目标未完成。

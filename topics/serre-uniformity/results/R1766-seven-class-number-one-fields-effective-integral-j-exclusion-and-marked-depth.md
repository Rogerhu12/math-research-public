# R1766　七个类数一商域的有效整数 $j$ 排除与给定全局标记的最高同余层

设 $p>37$，$p\equiv1\bmod12$。若有理非 CM 椭圆曲线 $E$ 的非分裂 Cartan 正规化子商域为
$$
 K=\mathbf Q(\sqrt{-d}),\qquad d=2,7,11,19,43,67,163 ,
$$
则 $j(E)$ 必有分母，包括 $(d,p)=(163,181)$。存在本文固定参考 $A_d$ 的一个有理二次扭 $A_d^{(\xi)}$ 和一个全局 $p$ 标记；在 $(d,p)\ne(163,181)$ 时，每个这样的既定标记可相容提升的最高层恰为
$$
 s=\min_{q:\,v_qj(E)<0}v_p(-v_qj(E)).
 \tag{1766.1}
$$
这给最高整层与伴随类群结论的七域共用充分范围 $p>181$；整数 $j$ 排除本身在 $p>37$ 无此例外。不预设 $K$ 属于七域时，R27 关于其他**固定**域的界仍依赖该域。

更一般地，若只设 $p>37$ 在上述 $K$ 中惰性，有同样的单一例外，则对任何给定的全局标记 $i:F[p]\simeq A_d[p]$，最高层亦由 (1) 给出。空集取 $\infty$，这时 $F$ 在 $\mathbf Q$ 上同源于 $A_d$。这里没有对一般 $F$ 预设二挠点、坏素数集或导子。末段才使用 R21 把既定标记的结论应用到原商域。

## 1　三条新增参考曲线与完整 Hecke 导子

对 $d=19,43,67,163$ 沿用 R1765。新增三个模型依次为
$$
 \begin{array}{c|l|r|r|r|c}
 d&A_d&c_4&\Delta&j&\mathfrak f_\psi\\ \hline
 2&y^2=x^3-4x^2+2x&160&512&8000&(\sqrt{-2})^5\\
 7&y^2+xy=x^3-x^2-2x-1&105&-343&-3375&(\sqrt{-7})\\
 11&y^2+y=x^3-x^2-7x+10&352&-1331&-32768&(\sqrt{-11}).
 \end{array}                                                        \tag{1766.2}
$$
由各自的 $j$ 或下引复格表，几何自同态环是 $\mathcal O_K$。记 $\pi=\sqrt{-d}$。后两行只有 $d$ 坏，极小判别式阶三，$d>3$，为加性驯约化，椭圆曲线导子 $d^2$。第一行的极小性直接由 $v_2\Delta=9<12$。模二奇点为 $(0,0)$；在此模型 $a_6=0,b_8=-4$，Tate 算法的 II 测试不成立，下一步 $v_2 b_8=2<3$ 给 III 型（两几何分量）。Ogg 公式给 $v_2N=9+1-2=8$。该行 $x\mapsto x+1$ 即公开极小式 $y^2=x^3-x^2-3x-1$，其曲线标签为 256.d2。CM 的诱导表示导子公式 $N(A/\mathbf Q)=|\operatorname{disc}K|\,N_{K/\mathbf Q}\mathfrak f_\psi$ 给出表中的**完整**有限导子，第一行的范数确为 $32$，$2$ 上只有 $(\pi)$。[256.d2 的原表](https://www.lmfdb.org/EllipticCurve/Q/256/d/2)。

下文在极小微分的短坐标 $x=\wp_\Lambda(z)$ 取除子，$g_2=c_4/12$。Bannai–Kobayashi Fig.1 三行中 $(g_2,e_2^*)$ 依次为 $(30u^2,u/2),(35u^2,u/2),(264u^2,2u)$。故各 $u^2=4/9,1/4,1/9$，准周期的复线性系数 $A_\Lambda=e_2^*$ 在每个 $p>37$ 都是单位。[Bannai–Kobayashi，Fig.1 及表下微分规范](https://arxiv.org/pdf/math/0610163#page=49)。

## 2　非实平滑的实际单位及其两个惯性角色

写 $\mathfrak f=(\pi^h)$，$h=5,1,1$。选 $b\in\mathcal O_K$ 满足 $b\equiv\pi\bmod p,\ b\equiv1\bmod 6\mathfrak f$；记 $N=b\bar b$。因此 $(b,6p\mathfrak f)=1$，$N$ 为奇数。取 Rubin 完整线性域 $L=K(A[p])=\mathbf Q(A[p])$ 及任一 $P\in A[p]\setminus0$。如 R1765 §1，$C=\operatorname{Gal}(L/K)=\mathbf F_{p^2}^{\times}$，$p$ 在 $L$ 上只有一位，$\Delta_L=\operatorname{Gal}(L/\mathbf Q)=C\rtimes\langle\tau\rangle$。定义
$$
 f_b(X)=\prod_{T\in (A[b]\setminus0)/\{\pm1\}}(X-x(T))\in K[X],
 \qquad u_b=\frac{f_b(x([2]P))}{f_b(x(P))}\in L^\times .
$$
一般 $\bar b$ 的核不同，故这里只用 $K$ 有理性。任一 $q\ne p$ 在好扩域上的 $P,[2]P$ 约化保准确 $p$ 阶，而核点的约化阶均整除 $N$，故两评价避开所有水平零、极处。好模型只有一个几何垂直分量，垂直因子的两赋值相同；这也处理 $q\mid 6dN$。在唯一 $p$ 位两评价为同一标量 $\sigma_2$ 的共轭。所以 $u_b\in\mathcal O_L^\times$。

短坐标上的 Vélu 加法公式给
$$
                   \sum_{T\in A[b]\setminus0}x(T)=(b^2-N)A_\Lambda .
                                                              \tag{1766.3}
$$
确切地，以 $b^2x(bz)$ 作归一商坐标；对 $\wp$ 加法公式积分，取任一格周期 $v$ 的准周期，得
$b\,\eta_\Lambda(bv)=N\eta_\Lambda(v)+v\sum_{T\ne0}x(T)$。代 $\eta_\Lambda(v)=A_\Lambda v+B_\Lambda\bar v$，反线性部分因 $b\bar b=N$ 消去，得到 (3)。因此在 R1765 的整 Teich 本位参数 $T$ 上，$T(P)$ 为一致化元，$x(T)=T^{-2}+O(T^2)$；这里 $T$ 是对 $x^{-1/2}$ 做实际 CM 单位作用平均所得，四次以下比较完毕后不用在挠点取形式对数。由核点多项式展开，
$$
 \frac{u_b}{[2]^{\,1-N}}\equiv
 1-\frac{(b^2-N)A_\Lambda}{2}(2^2-1)T(P)^2\pmod {T(P)^3}.
                                                               \tag{1766.4}
$$
$[2]$ 为 Teich 提升。$b^2-N\equiv-2d\bmod p$，故首项非零。

在 $\operatorname{ad}^0=\mathbf F_p(\epsilon_K)\oplus W$ 取反 Cartan 平面 $W$，$V=W^\vee(1)$。$U_2/U_3$ 是 $\mathbf F_{p^2}$ 上实际切向平方，$C$ 角色 $\gamma^2,\gamma^{2p}$ 不同，整个 $\mathbf F_p$ 平面由 (4) 的 $C$ 轨张满。它们由真实反射交换；该 $C$ 模仅有一个延拓到 $\Delta_L$ 的绝对不可约同构类（反射 $x\mapsto a\bar x,\ a\bar a=1$，Hilbert 90 共轭为普通共轭），正是 $V$。Dirichlet 单位表示中 $V$ 的重数为 $\dim V^\tau=1$，根单位 $\mu_p$ 的角色是 $\det$，因此真 $V$-单位模 $p$ 的完整二维分量在该位的浅层检测为单射。这里没有给复共轭强加 $f_b$ 有理或 $u_b$ 不变，反射把该生成元送到其真实 $\bar b$ 共轭。

## 3　两半取遍原本原 $\pi^h$ 挠点，反射回射影类群

取 Rubin Def.8.1 原 $\eta(P)=\prod_{R\in H}\Theta_b(P+R)$，$S=\xi(\Omega/\pi^h)$，$H$ 为 $S$ 的射线轨。有限部分在 $(\mathcal O_K/\pi^h)^\times$ 上取 $\{\pm1\}$，在 $-1$ 上为 $-1$；$-1\not\equiv1\bmod\pi^h$ 在 $d=2,h=5$ 也成立。因此乘上该有限符号把 $(\mathcal O_K/\pi^h)^\times/\{\pm1\}$ 同构到符号核。类数一给这正是 $H$ 的乘子。$H$ 与 $-H$ 不交，其并恰为 $\operatorname{Ann}(R)=(\pi^h)$ 的点，即 $A[\pi^h]\setminus A[\pi^{h-1}]$，在第一行须减掉整个 $A[\pi^4]$。$\Theta_b$ 为偶函数且关于 $K$ 定义；$\eta(-P)=[-1]\eta(P)$。原分布关系给
$$
 \eta(P)\eta(-P)
 =\prod_{R\in A[\pi^h]\setminus A[\pi^{h-1}]}\Theta_b(P+R)
 =\frac{\Theta_b([\pi^h]P)}{\Theta_b([\pi^{h-1}]P)}.              \tag{1766.5}
$$
在 $C$ 上取 $\mathcal O_{K_p}$ 系数的等型 $\chi$（绝对角色 $[\gamma]^2,[\gamma]^{2p}$）。$[-1]+1=2$，$\sigma_2-1$ 的化简为 $3$；(5) 右端的群环乘子 $\sigma_{\pi}^{h-1}(\sigma_{\pi}-1)$ 在两坐标的共同化简为 $(-d)^{h-1}(-d-1)\ne0$。此处 $\sigma_\pi$ 表示在原 $p$ 挠点乘 $\pi\bmod p$，不要求在坏素取 Frobenius。由 $\Theta_b=\text{常数}\, f_b(x)^{-12}$ 的除子恒等式，$\Theta_b(P)^{\sigma_2-1}=u_b^{-12}$。于是 (4) 证明完整的 $\eta^\chi$ 模根单位及 $p$ 次幂非零。Rubin Cor.9.8 在本完整 $L$ 上给 $\mathrm{Cl}(L)[p^\infty]^\chi=0$。[Rubin，Th.7.6、Prop.7.8、Def.8.1、Cor.9.6–9.8](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47)。

令 $M=L^{\mathbf F_p^\times}$。若 $\mathrm{Cl}(M)/p$ 有等变商 $W$，则唯一 $p$ 素理想的类固定且 $W^{\operatorname{Gal}(M/\mathbf Q)}=0$，相应未歧扩张在该处全裂。底换到次数 $p-1$ 的 $L$ 后，Kummer radical 为 $W^\vee(1)=V$，全部有限赋值为 $0\bmod p$。由上段类群消失，虚单位正合列的 $V$ 部分全来自真单位；在 $p$ 局部为 $p$ 次幂违背 (4) 的完整分量单射。另一 $\epsilon_K$ 商由 $h_K=1$ 及 $M/K$ 次数 $p+1$ 的延伸、范数排除。故与 R1765 (6) 完全同一的伴随类群等变同态空间为零。

## 4　应用到既定标记和 R21 的商域

R1765 §§5–6 的逐层论证只用同一个剩余标记、上述伴随消失、$A$ 潜好且在 $p$ 好超奇异。三行均满足全部条件。具体在 $p$ 上原标记在分歧指数至多十二的好扩域作有限平坦下降，迫 $F$ 已好超奇异；给定的模 $p^n$ 局部标记可由两晶体的整数 Tate 模同构校准。$q\ne p$ 潜好处的联合有限惯性阶素于 $p$，Tate 处在下一层可消的条件是 $p^{n+1}\mid -v_qj$。故在 $n<s$ 时首差限制到 $G_M$ 是在 $p$ 严格、处处未歧的 $\operatorname{ad}^0$ 同态，必为零。商群阶素于 $p$，校准全局基逐层相容。在达到有限 $s$ 的地方，Tate 惯性模 $p^{s+1}$ 有非标量单幺部，固定 CM 的有限惯性在真实标量剩余支只能为标量，不能再同构。若 $s=\infty$ 则整数 Tate 模同构，Faltings 的有理同源定理给 $F\sim_{\mathbf Q}A$。这里保留同源结论，特别允许 $d=7$ 有非极大 CM 阶的有理 $2$-同源邻点。

最后用已登记 R21 定理 B 及 (1.4) 后的推论。在七域且 $p\equiv1\bmod12$，原 $\nu^2=1$，已给全局有理二扭 $F=E^{(\xi)}$ 及 $F[p]\simeq A_d[p]$。二扭不改 $j$；把各整层同构再同扭 $\xi$ 即得原 $E$ 相对于 $A_d^{(\xi)}$ 的 (1)。$s=\infty$ 将迫 $E$ 有 CM。结合 R1765 四行即得开头的有效七域范围。此处没有排除原非整 Frey 的 $s=1$、变化的高类数商域，亦未处理 $j=0,1728$ 参考上的 $e_2^*=0$ 平滑情形。

### 整数 $j$ 的旧覆盖与唯一单位例外

固定标记且 $j(F)$ 整时，$F$ 与 $A_d$ 的导子相等：在 $q\ne p$，两者均潜好，联合有限惯性像阶素于 $p$。同一剩余表示的有限 $p'$ 群提升唯一到同构，故每个高分歧子群上的不动维数相同，包含 $q=2,3$ 的 Swan 项；在 $p$，R1765 §5 的有限平坦下降不依赖椭圆单位是否原始，仍使 $F$ 好超奇异。因此 $N_F=N_{A_d}\le163^2=26569$。R1272 §4.1 已引用 Zywina Example 1.3 对全部 $N\le500000$ 的完整已发表覆盖，这已经排除这些固定参考的整数 $j$ 非 CM 标记；不得把此排除再次算作新发现。R1272 主定理另有二挠纠缠假设，这里只调用其已登记来源的完整小导子覆盖。

还可完全不借该有限覆盖而补齐本篇唯一 $(163,181)$：此时 $N_F=163^2$，整数 $j$ 使 $F$ 没有乘法约化。Zywina Th.1.10 给 $c(F)\le\max\{37,\sqrt{N_F}\}=163$，与 $181$ 阶剩余像为 CM 正规化子矛盾。这个已发表界只补整数 $j$ 排除，**不声称** $(163,181)$ 的 $\chi$ 类群消失或非整 $j$ 指定全层已经证明。[Zywina，*On the surjectivity of mod ℓ representations associated to elliptic curves*，Example 1.3、Th.1.10](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf#page=4)。

本文的新量是原完整导子平移单位的原始性、明确的 $\chi$ 类群与指定整层的双向定理。七个固定参考或已固定商域的结论均不替代原全部非 CM 曲线的绝对一致性问题。

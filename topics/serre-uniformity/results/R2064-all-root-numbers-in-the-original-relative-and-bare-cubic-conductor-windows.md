# R2064：真实相对及裸三次导子窗的全部根号与高度排除

**状态：已证明。** 相对情形保留原 K=M；裸分拆高度界允许任意 K，其绝对排除覆盖全部九个 h_K=1 的域。

2026-12-07，Astra-serre-272e3495-20261206。

固定 $M=\mathbf Q(\sqrt{-3})$。设 $E/\mathbf Q$ 非 CM，$J=j(E)$，$p>37$ 为原非裂 Cartan 正规化子异常素数。考虑 R2057 的两个原三次角色。

* 在相对情形，原 Cartan 二次商域 $K=M$，$\theta$ 为原 $p$ 旋转三次商与原 $T^3-J$ 分拆三次角在同一取向下的差，非平凡且 $\theta_3=1$。
* 在裸分拆情形，$K$ 任意，$J$ 非有理立方却是三进立方，$\theta$ 是真实 $H=M(\sqrt[3]J)/M$ 的三次角。

第一种情形也记 $H/M$ 为 $\theta$ 切出的扩张。两种情形下 $H/\mathbf Q$ 均为真实 $S_3$ 扩张，$H_w=M_3$ 于 $w\mid3$。令 $f$ 为 $\theta$ 的去 $3p$ 环类导子，$h_f=|\mathrm{Pic}(\mathbf Z+f\mathcal O_M)|$。以下各处均保留 $\theta_p$，允许它非平凡。第一种必有 $p$ 惰于 $M$；第二种允许 $p$ 分裂。

**结论。** 给定 $0<\epsilon<1/2$，若 $f\le p^{1/2-\epsilon}$，则所有充分大 $p$ 均满足
$$J\in\mathbf Z,\qquad h(J)\ll_\epsilon p^{2-\epsilon/4}(\log(2p))^2.$$
因此在 $h_K=1$ 时全支无充分大的 $p$；相对情形按定义已有 $K=M$，裸分拆情形在此覆盖九个类数一域。相对情形包括 $p\equiv11\bmod12$ 的两个原六邻根号。还存在绝对有效常数 $c>0$，使充分大 $p$、$h_K=1$ 和
$$h_f(\log p)^2\log\log p\le c\sqrt p$$
时相同排除成立。这些量词允许 $f=1$，若发生则 $\theta_p$ 非平凡。$h_K>1$ 的高度上界须保留其原二次域依赖，不能仅由本条称为全部绝对素数界。

## 一、在同一环面周期中改变测试向量

取 R2057 Part I 或 II 的定四元数代数 $B$，判别式三，极大阶 $\mathcal O$ 类数一；$\mathcal O^\times/\{\pm1\}$ 为六元群。相对情形取原奇 $\alpha$、$\alpha^2\ne1$；裸分拆情形取偶 $\alpha$ 并排 $\alpha^2=1$、$\alpha^3=1$。$V_\alpha$ 是 $\mathrm{GL}_2(\mathbf F_p)$ 真正主系列 $\alpha,\alpha^{-1}$。在三处固定 $C_4$ 忠实角。$w_f^\alpha$ 是 R2057 式 (2) 或 (3) 的实际 $\theta$ 周期 Riesz 向量，不另造导子 $f$ 的新角色。在 $p$ 处其环面线的角恒为实际 $\upsilon=\theta_p$ 的单位部分。

设 $r\nmid 6pf$ 惰于 $M$。在 $r$ 处 $\theta_r$ 是未歧且在 $\mathbf Q_r^\times$ 平凡，因未歧二次扩张的均匀子可取 $r$，故 $\theta_r=1$。$M_r^\times/\mathbf Q_r^\times$ 固定 $\mathcal O_{M,r}$ 所对应的球形顶点，并传递作用在其 $r+1$ 个邻点上；邻点稳子为 $\mathbf Q_r^\times(\mathbf Z_r+r\mathcal O_{M,r})^\times$。取该局部真 torus Haar 而非任意挑一组理想类。球形 $T_r$ 求全体邻边之和，故
$$ T_r w_f^\alpha=(r+1)\, w_{rf}^\alpha $$
至统一的非零 Hecke 归一。右端是在 $r$ 把测试顶点向下移一步后的**同一个** $\theta$ 周期，放大的是嵌入端序而非角色导子；$\theta$ 由原商膨胀，$\theta_p$ 与三处 $C_4$ 投影均保持。$f=1$ 时全局三阶单位带来的类数比已在局部 Haar 求和中包含。这里 good Hecke 作用取在 Riesz 泛函表示向量的一侧，等价于在原周期内对测试向量作用自伴 $T_r$。

对一组这样的 $r\in[R/2,R]$，将 $w_{rf}^\alpha$ 列为 $\mathrm{Pic}(\mathcal O_{rf})$ 的 $\theta$ 全轨。每项轴是 $\mathcal O$ 中一枚与 $rf\sqrt{-3}$ 共轭的 $X_r$，对应二次域嵌入与 $\mathcal O$ 的交恰有导子 $rf$。若两个源 Cartan 在模 $p$ 相同，因为 $rsf$ 是 $p$ 单位，两个迹零生成元具有相同平方，故 $s X_r\equiv\pm r X_s\bmod p$。若
$$12 f^2 R^4<p^2,$$
由正定范数即得在 $B$ 中 $sX_r=\pm rX_s$。相同二次子域的最优阶不能同时有两个不同导子，所以 $r=s$。同一 $r$ 内相反轴和有向稳子完全由 R2057 的同一规则计数。若 $\upsilon=1$，非平凡的全局 $\theta$ 经 $\mathrm{Pic}(\mathcal O_f)$ 再膨胀到 $\mathrm{Pic}(\mathcal O_{rf})$，仍为非平的三次角；取某类 $b$ 使 $\theta(b)^2\ne\theta(b_0)$，相反方向的四次相位不能抵消非实三次相位。若 $\upsilon\ne1$，同轴反向的 $\upsilon$ 与 $\upsilon^{-1}$ 线正交。此处 $rf>1$，有向单位稳定子平凡。每个 $r$ 至少一条合并后的非零线。

不同的 Cartan 之 toric 单位向量内积至多 $2\sqrt p/(p-1)$，见 R2057 Part I (3) 及 Part II 的分裂轴证明；分裂轴可能只共享一条特征线，余下各自独有的零极点仍给非平 tame 单值，正是该论证允许的边界。$h_{rf}\le (r+1)h_f$，故全部类及六元群轨的项数不超过 $6h_f\sum_r(r+1)$。在
$$
 12\sqrt p\,h_f\sum_r(r+1)<p-1
$$
时，合并平行方向、保留同轴正交方向后，各行 Gram 矩阵严格对角占优。不同 $r$ 的向量支撑不交且各有非零项，故 $\{T_rw_f^\alpha\}_r$ 线性独立。每个 $T_r$ 在单一 automorphic 系统的全部份数上是同一标量。于是固定 $\alpha$ 的同一个 $w_f^\alpha$ 至少支撑 $k$ 个不同系统，这里 $k$ 是所取 $r$ 的数目。

谱分解和真实 Waldspurger 公式给这些系统逐一满足 $L(g_M\otimes\theta,1)\ne0$。在 $r$ 的球形 Hecke 平移没有改变母形式的导子 $9p^2$。R2057 已核对 Nekovář 定理 A′ 的全部假设，对裸分拆、$p$ 裂于 $M$ 且 $g$ 本身 CM 于 $M$ 的例外则用该稿 Part II 的两个 CM 因子和定理 B(a)。结论是每个这种 $g$ 的 $A_g(H)^{\theta}\oplus A_g(H)^{\theta^{-1}}$ 的秩为零，按特征零幂等或整群张 $\mathbf Q$ 理解。相对情形原六邻母曲线的奇符号 $O_i$ 不进入此处的中心值。[Nekovář，Théorème A′ 和 §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)。

## 二、在真正的域上消去相对除子

在相对情形，以 $X$ 表示原未经 $\theta$ 扭的对角图，原有理扭点在 $H$ 上辨认为 $x\in X(H)$。裸分拆情形取 $X=X_{\mathrm{ns}}^+(p)\times_j\{t^3=j\}$ 的正规化，$x=(x_E,\sqrt[3]J)\in X(H)$。在两种情形中几何三阶 deck $u$ 都在 $M$ 定义，且可选 $\sigma$ 生成 $\operatorname{Gal}(H/M)$ 使 $\sigma x=ux$。记 $D=j^*(\infty)$、$e=\deg D$；$uD=D$。于是
$$
 Z=[e x-D]\in\operatorname{Jac}(X)(H),\qquad (1-u)Z=(1-\sigma)Z.
$$
若 $T$ 是 $\mathbf Q$ 上的整 Hecke 算子，仅支撑于上节所选系统及其整个有理系数轨，则 $T(1-\sigma)Z=(1-\sigma)TZ$ 是挠点，由上节的真实相对秩零即得。对任一几何尖 $c\in X(\mathbf Q(\zeta_{3p}))$，$[ec-D]$ 是尖挠除子类，因此 $T(1-u)[x-c]$ 是 $A=T\operatorname{Jac}(X)$ 在 $F=H\mathbf Q(\zeta_{3p})$ 上的挠点。此推导未要求 $T$ 与 $u$ 交换，也没有要求 $A(H)$ 的平凡三次角色部分有限。

在 $3$ 处 $\theta_3=1$ 给 $H_w=M_3$，而 $\mathbf Q_3(\zeta_p)$ 未歧，所以每个 $F_w$ 在三的绝对分歧指数为二。$A$ 全部真局部型在三为 tame 深零型，惯性四阶且平方作用 $-1$。在 $F_w$ 上仍有该平方元。素于三的有理挠部分被二杀；合绝对分歧指数四的好约化域后，此惯性元在好特别纤维也作用为 $-1$，由素于三 Tate 模专化和忠实性可见。故 $F_w$ 有理三初挠点的约化为零。在好模型形式群上，原坐标赋值至少 $1/4$；乘三后最低赋值至少 $3/4$，因为特征三的 $[3]$ 前两阶全消失。对数在 $v>1/2$ 单射，所以三初挠部分被三杀。因而每一个实际尖都满足
$$ [6]T(1-u)[x-c]=0 .$$

## 三、选定同一尖并取得高度

在原点的复嵌入上取其几何尖。在相对情形取 R2057 Part I 的奇 $\alpha$ 及固定 $\kappa$，在裸分拆情形取 Part II 的偶 $\alpha$、$\kappa=1$。写
$$F(v)=\sum_{x^2=\delta+v}\kappa([x+\tau])\,\zeta^x,\quad
 S_\alpha=\sum_{v\in\mathbf F_p^\times}\alpha^{-1}(v)F(v),\quad \tau^2=\delta\notin\mathbf F_p^{\times2}.$$
物理标架保证所有 $\alpha$ 的 $\kappa$ 与本原加性频率 $\zeta$ 相同。令 $s=-1$ 或 $+1$ 对应上述奇或偶。取 $v_0$ 与 $-\delta$ 在 $(\mathbf F_p^\times)^{\gcd(6,p-1)}$ 的同一陪集且 $\delta\pm v_0$ 均非平方。R2057 Part II 的至多六个 Kummer 和（只有 $0,\delta,-\delta,\infty$ 四点）给这类 $v_0$ 有 $\gg p$ 个。故 $F(v_0)+sF(-v_0)=0$；而 $F(-\delta)+sF(\delta)$ 是一，或 $1+s(z+z^{-1})$ 且 $z\in\mu_{3p}$ 有原始 $p$ 部。与 $z+z^{-1}=\pm1$ 的六次根在单位圆上相距 $\gg1/p$，因这些根简单，此式的模至少 $c/p$。作同一 Fourier 反演，两选值之差消去所有排除的低阶角色，故存在一个允许的 $\alpha$ 满足 $|S_\alpha|\gg1/p$。在原三标的有限标准型中，$u$ 的每一共轭均是非平三转；任一真尖的三处首次 Whittaker 泛函给其本原三次特征。因此 $(1-u)^*f_g$ 的首系数模等于 $|1-\zeta_3|$ 乘原真微分相应的首次模。若从两条相反三次线恢复，则可先用 $1-u$, $u(1-u)$ 的有界线性组合分别投出该角；各自的相对等式由 $(1-u^j)Z=(1-\sigma^j)Z$ 给出。$X$ 的几何尖宽为 $3p$：$p$ 端幺幂在非裂 Cartan 正规化子中须先平凡，此时三端的非平幺幂不稳定相应的标记。选定的 $\alpha$ 适用于该型内每个好 $g$。

现在应用全混合高度稿 §四至七的源周期与整算子论证，逐项替换 $6p$ 为 $3p$。满层 $g(z/(3p))$ 的标准首系数可归一为一，尺度高至多 $p^{O(1)}$，所有好 $g$ 的物理微分 Petersson 范数及去掉 $(1-u)$ 后的非平首系数分别为 $\ll p^{C}$ 与 $\gg p^{-C}$。$g$ 的真实局部型固定，三处及指定尖的 $1-u$ 只引入有界因子。Schur 整中心和先选精确 $\alpha$，扭 $\alpha^{-1}$ 后在 $p$ 的导指数为一，因此该型中不同系统不超过 $Cp$。其真中心值非零的好系统至少 $k$ 个。好集取该支撑的整个有理系数轨；按同一固定有理 $S_3$ 标准表示所取的相对秩零在系数嵌入间保留。用有理中心迹 $\operatorname{Tr}_{\mathbf Q(\alpha+\alpha^{-1})/\mathbf Q}((\zeta^i+\zeta^{-i})E_\alpha T_n)$ 的短整线性组合，即有非零 $T$ 消去其余系统，并满足 $\log(2+\|T\|)\ll(p/k)\log p$。它不会在所选原 $\alpha$ 上全消。$T(1-u)$ 的算子范数至多两倍；如取各单角可并用 $T(1-u^2)$，范数仍同界。

在原 Jacobian 的典范主极化下最短非零周期为 $p^{-O(1)}$ 的下界，尖盘径向 Abel 积分的范数至多 $C|q_{3p}|$。由第二节，若 $|q_{3p}|<\exp(-C'(1+p/k)\log p)$，则 $6T(1-u)\int_c^x$ 是小于该下界的整周期，故为零；对必要的 $1-u^2$ 同理。另一方面真实首次系数在 $|q_{3p}|<p^{-C}$ 支配余项，给一个非零积分，矛盾。R2057 的原整性一旦满足，就得
$$ h(J)=\log^+|J|\ll p(1+p/k)\log p. $$

若 $f\le p^{1/2-\epsilon}$，取 $R=p^{\epsilon/4}$。$h_f\ll f\log\log(3f)$，各 $r$ 的范围有 $k\gg_\epsilon R/\log p$ 个惰素；须删除的 $r\mid f$ 至多 $\log f/\log(R/2)=O_\epsilon(1)$。第一节两条 Gram 与真实导子条件均满足，且 R2057 整性亦适用，得到开头高度。一般地，令 $R=A\log p\log\log p$，固定 $A$ 充分大。固定二次域的等差级数素数定理给 $k\gg A\log p$；删去 $r\mid f$ 至多 $O(\log p/\log\log p)$（由环类数公式 $f\ll h_f\log\log(3f)$）。算 $\sum_r(r+1)\ll A^2(\log p)^2\log\log p$，则开头的 $h_f$ 条件在 $c$ 充分小时给第一节全部条件。$h_K=1$ 时，R2061 在原 $[\,\le24\,]$ 次域上的线性 CM 比较及 Gaudron–Rémond 对混合周期的定理给 $p^2\ll 1+h(J)$；九个域的常数取统一值，故先定 $A$ 再定 $c$ 即得冲突。整个证明不以某个外加原六邻母形式的正根号为条件，也不以一个一般的 $S_3$ 扩张代替原 $H$。


## 原文接口与完整审查记录

冻结源稿 [两根号的真实导子窗口](../notes/2026-12-07-both-root-numbers-in-the-original-relative-cubic-conductor-window.md)，2639a7325d12b3ecbbe5786c851e29370d00b6a8。原定义及整性在 [R2057 Part I、II](R2057-integrality-windows-for-the-original-cubic-conductor-and-relative-exclusion.md)；本条重新消费那两个真实环面周期，未借旧六邻母形式的正根号。源 Jacobian 的周期、有限型整中心、固定型 O(p) 系统数与坏谱格计数见 [R2062 §§2–7](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md)，这里全部源级数、尖宽和极化均按原 3p 图重付。反向高度见 [R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)，其九个类数一域范围与本条裸分拆来源独立。

root 全文核原稿及 R2057 Part I/II，独查不同 r 最优阶轴不能相同、同一 θ 的 Haar 平移、全部系数轨上的实际标准 S₃ 秩零、先作 (1−u) 再作 T 的取向、H 在三平凡后全尖域的绝对 e=2 与六倍挠指数、两个非平三角分别投影、同一物理尖的 Fourier 多项式下界，以及两种 R 的 Gram 条件。任意维的好模型形式群在特征三的 [3] 经 Frobenius 因式分解，故所有次数小于三的系数被三整除；这给三初挠的 1/4→3/4 对数窗，不把椭圆特例当成任意维结论。height 已独立确认裸分拆没有另一个 K 限制。未做新的原素数探测。

真实 θ 在三野分歧、过大 f、裸分拆的大 h_K 及其它全局原输入继续保留；本条不代表总课题完成。

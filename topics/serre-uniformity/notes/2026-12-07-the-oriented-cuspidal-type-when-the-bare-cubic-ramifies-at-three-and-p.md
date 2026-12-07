# 裸三分拆在三和原素都分歧时的有向 Cartan 曲线

令 $E/\mathbf Q$ 非 CM，$J=j(E)$，$p>37$ 为原非裂 Cartan 正规化子异常素数，原二次商域为 $M=\mathbf Q(\sqrt{-3})$。取 $H=M(\sqrt[3]J)$ 和 $\theta:\mathrm{Gal}(H/M)\to\mu_3$ 的任一生成元，假设 $\theta_3,\theta_p$ 均非平。$p$ 惰于 $M$，在 $p$ 的三角为温分歧，在三处为野分歧。记 $f$ 为 $\theta$ 去 $3,p$ 的环类导子。对每个固定 $\epsilon>0$ 有如下两项结论，界只依赖 $\epsilon$。

* 任意有理 $J$，若 $f\le p^{1/6-\epsilon}$，则 $p$ 有上界。
* 已知 $J$ 为整数时，同一结论适用于 $f\le p^{1/2-\epsilon}$。

五模十二的这两个窗口均已由 R2040 的 $p^2\ll A\log^5(3A)$ 得到：这里 $A\le pf$。新内容在十一模十二时独立于 $J-1728$ 的奇赋值支撑，并容许任意分母。R2034 已注明其原 $v_3J=0$ 支为空；R2036 的平方分母符号筛未排一切全负情况。以下采用[单 Steinberg 型多频率检验](2026-12-07-multiple-frequencies-of-the-single-steinberg-type-in-the-wild-cubic-relative-window.md)的 Hecke、尖参数和高度规范，并证明本处改用尖点有限表示所需的各个步骤。

## 一、同一真实有向点与四元数周期

取标准算术曲线 $Z=X_{\rm ns}(p)\times_j\{t^3=j\}$ 的光滑紧化。原 $E$ 的两种 Cartan 取向在 $M$ 上定义，各选一即给 $x=(x_E^{\rm or},\sqrt[3]J)\in Z(H)$。令 $u(t)=\zeta_3t$，在 $M$ 定义。可取 $\sigma\in\mathrm{Gal}(H/M)$ 使 $\sigma x=ux$。该关系在定向层成立。下文使用的 $p$ 处不变线在正规化子的反射下取负号，故要保留这层取向。

在 $B_{p,\infty}$ 的 $p$ 处取 $1+\mathfrak P_D$ 层并除中心。若 $\mathfrak P_D$ 为当地四元数除代数的极大理想，商 $\mathcal O_D^\times/\mathbf Z_p^\times(1+\mathfrak P_D)=C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$。取 $\beta=\theta_p|_C$。$M_p/\mathbf Q_p$ 未歧且有理均匀子 $p$ 的值一，从而 $\beta$ 精确三阶。当地 $D_p^\times$ 的两维型为 $\beta$ 从偶赋值子群诱导，另一条单位角为 $\beta^{-1}$；其余中心定为平凡。取与 $\theta_p$ 配对的真权线。JL 的 $\mathrm{GL}_2(\mathbf Z_p)$ 有限型是 $\mathrm{GL}_2(\mathbf F_p)$ 的尖点表示 $W_\beta$，本原导子指数二。可直接以正规椭圆单位的 JL 特征恒等式校准：在除代数侧的迹为 $\beta(t)+\beta^{-1}(t)$，在分裂群侧取其负。深零参数中可能的未歧规范改变不动单位；这里中心平凡，两个非平角在非分裂侧及 $p$ 型由同一 $\beta$ 标记。[Bushnell–Henniart，level-zero correspondence](https://doi.org/10.1016/j.jnt.2010.09.003)。

三处取 $\mathrm{GL}_2(\mathbf F_3)\to S_3$ 的标准两维型。$\theta_3$ 的环类导子为 $3^c,\ c=1,2$；后三幂范围来自 $1+9\mathcal O_{M,3}\subset(M_3^\times)^3$。在顶点 $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$ 上，稳定子 $\mathbf Q_3^\times\mathcal O_{3^{c-1},3}^\times$ 的最后一层商在三标上是全幺幂三群。标准型含所需非平角一次，非稳定元移开紧诱导支撑。这就是与 $\theta_3$ 同一环面积分的真实三测试；其余 $q\mid f$ 取乘子阶 $\mathcal O_{f,q}$ 的顶点。令 $a=3^{c-1}f$。

所得 Riesz 向量 $w$ 按 $\mathrm{Pic}(\mathcal O_a)$ 展成原有向 CM 点，各系数为三次根乘输运来的三型向量与 $p$ 端本原权线。$a=1$ 时 $\zeta_3$ 也是全局稳定子，此时 $\theta_3(\zeta_3)\theta_p(\zeta_3)=1$，由真全局角色在主 idèle 上平凡；两个标签的乘积相容，六个单位贡献同相。$a>1$ 时阶的单位只有 $\pm1$。在 $p$ 加的坐标是除代数剩余域的乘法单位标记：可在 $\mathbf Z[\zeta_3]$ 上直接用 $\sum_{z\in C}\beta(z)^{-1}[z]$ 而不除 $p+1$。故实际整坐标可选为单位根，或者在规范化选择下只再乘出自 $6p(p^2-1)$ 的因子。所有后用分母素均大于 $p+1$。

若 $12a^2R^2<p$，对 $R/2<r<3R/4$ 内不除 $a$ 的每个 $M$-惰素，取真正的 $r$-下降标记末点及一个线性坐标 $\delta_r$。则
$$
 \langle\delta_r,T_nw\rangle=0\ (1\le n\le R,\ (n,3p)=1,\ n\ne r),\qquad
 \langle\delta_r,T_rw\rangle\ \text{在每个 }q>p+1\text{ 为单位}. \tag{1}
$$
所有 $\mathcal O_a$ 源来自同一个 $j=0$ 的循环 $a$-同源。两个阶至多 $R$ 的邻点几何同构，合回 $j=0$ 给范数至多 $a^2R^2$ 的整端同态，其与 $\zeta_3$ 的交换子若非零，范数至少为 $p$ 而至多 $4a^2R^2$。故它在 $M$ 中；经素于 $p$ 的 Tate 格上好约化专化升回真实特征零同构。真目标的乘子阶导子 $ar$ 强迫 $r\mid n$ 继而 $n=r$，其回到源的上升线唯一。目标的自身单位恰 $\pm1$，添加 $p$ 的剩余乘法标签不产生新的底曲线碰撞。选择该标签的非零权坐标即得 (1)。

$k=\#\{r\}\gg R/\log R$，故 $w$ 的真实谱中至少有 $k$ 个不同系统。Waldspurger 给每个支撑系统 $L(g_M,\theta,1)\ne0$。非 CM 的秩零接口为 Nekovář 定理 A′。若有 CM，因 $H/\mathbf Q$ 为 $S_3$，其唯一二次子域为 $M$；Nekovář A′ 的例外只需处理 CM 域等于 $M$。此时 $g_M$ 分为两个权二 Hecke 角色，和 $\theta$ 相乘的两个中央值皆非零，向 $\mathbf Q$ 作自守诱导给真 CM 权二新形式。Shimura 共轭及 Kato 秩零按照 R2057 Part II 即给 $A_g(H)$ 两个非平三角的秩零；亦可对 $H\supset M$ 的 Weil 限制按两共轭 Hecke 角色逐项分解。由此取 Galois 闭包得到实际有理好谱。[Nekovář，Theorem A′、§0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)；[Kato，Theorem 14.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120)。

## 二、在每个物理尖一致的圆分整数

写 $G=\mathrm{PGL}_2(\mathbf F_p)$，$T_s$ 为分裂对角环面，$C$ 为非裂环面，$U$ 为上幺幂群。$W_\beta$ 的字符 $\chi$ 在恒等、非平幺幂、正则分裂、正则椭圆元上的值分别为 $p-1,-1,0,-\beta(t)-\beta(t)^{-1}$，全是整数。直接求和给
$$
 \dim W_\beta^{T_s}=\dim W_\beta^C=1,\qquad
 W_\beta|_U=\mathrm{Reg}_U-1.
$$
反射在 $W_\beta^C$ 上取负号：外陪集的半数是分裂二阶元，半数为非裂二阶元，后者的 $\beta(t)=1$。相应地真 $W_\beta|_C$ 不含 $\beta,\beta^{-1}$，此定向方法用的是裸三分拆而非对角的非平 $p$ 角。

记 $e_s,e_C$ 为两个平均投影，$e_b=p^{-1}\sum_t\zeta_p^{-bt}[u(t)]$，$b\ne0$。取使表示酉的内积，所有投影为正交投影。$\operatorname{tr}(e_Ce_b)$ 对全体 $b$ 为有理 Galois 共轭，且和为一；故无一为零。$\operatorname{tr}(e_se_b)=1/(p-1)$，因为 $T_s$ 单传递置换非零 $b$。选一个 $k_0\in G$ 使 $e_C[k_0]e_s\ne0$；不可约性保证存在，Schur 平均还允许它的算子范数不小于 $(p-1)^{-1/2}$。定义
$$
 A_b=(p-1)\operatorname{tr}\big(e_s e_b e_C[k_0]e_s\big),\qquad
 S_b=p(p^2-1)A_b . \tag{2}
$$
在秩一的 $e_b$ 空间，$e_bW_\beta^C$ 与 $e_bW_\beta^{T_s}$ 都非零，又 $e_C[k_0]e_s$ 映到第一条线，故 (2) 非零。循环迹可去掉一个 $e_s$。由整数特征表及三投影的分母，$S_b\in\mathbf Z[\zeta_p]$，全部 $S_b$ 是 $S_1$ 的共轭，且 $|S_b|\le p^{O(1)}$。特别
$$
 \log|\mathrm{N}_{\mathbf Q(\zeta_p)/\mathbf Q}S_1|\ll p\log p .
$$

这是规范新向量的真实微分系数。$g(z/(3p))$ 有满 $3p$ 层，$p$ 处为 $T_s$ 固定线：导子 $p^2$ 的新向量经对角共轭后固定 $K(p)$ 及分裂对角单位。把它作用以 $e_C[k_0]$ 并乘 (2) 的共同整数。对于每个非平 $b$，标准向量和所得向量的加性 $b$-分量均在同一条一维线上；相对乘数正是 $\operatorname{tr}(e_s e_b e_C[k_0]e_s)/\operatorname{tr}(e_s e_b)=A_b$。三处以 $1-u,1-u^2$ 的线性组合选择 $n\equiv2\bmod3$ 的频率。于是 $n<p,(n,3)=1$ 的真展开为该同余类上 $a_n(g)S_n$ 乘固定三标单位与尖宽规范，其余频率为零。

$G$ 的 Borel $B_0$ 在全部非裂环面上单传递到一个阶二稳定子：任取一个非实特征点 $s\in\mathbf F_{p^2}\setminus\mathbf F_p$，它的两共轭点集经 $s\mapsto b_0s+c_0$ 给所有这样的点对。故在每一实际尖可取 $h\in B_0$ 使该尖的环面为 $hCh^{-1}$。在这个尖用 $[h]e_C[k_0]$ 而不改变参考向量。对角部固定 $T_s$ 参考线，幺幂部在 $e_n$ 上只添单位根，因而所得频率为 $\zeta_p^{c n}S_{b n}$，$b\in\mathbf F_p^\times$ 在同一尖固定。此换标只作用在有限群系数；不对 Tate 参数用域自同构。每个 $g$ 的可见线仍在原 Galois 取向、原三 deck 中。三标折回几何源时，几何三群为 $Q_8$，其标准型中的两线由 $M$ 上的 deck 区分；所有 Weil 配对分量由相同有理有限群型输运。

## 三、整性、维数与两种窗口

固定第一节的 $r$ 以及 $d_g=\langle\delta_r,\mathrm{pr}_g w\rangle$。普通规范级数 $\sum_g d_g g$ 的标准傅里叶系数在每个 $q>p+1$ 整：当 $(n,3p)=1$ 时系数为 $\langle\delta_r,T_nw\rangle$，当 $3p$ 的任一素数整除 $n$ 时系数为零，因为本处在这两个素数都为导子指数二的深零尖点型。其标准满标平移在各尖保持整性，由素于 $q$ 的整模及固定 Weil 配对分量的 $q$ 展开原则。上节转换只以 $3,p,p-1,p+1$ 为可能分母。特别无需除某个在 $q$ 处可能非单位的 $S_b$，亦不需任何整 Jacquet–Langlands 映射。规范物理微分的 Petersson 范数至多 $p^{O(1)}$，因为上述对应只有多项式多个项且系数有此界。

凡原分母素 $q$ 都有 $q>p+1$ 且 $p\mid v_q(\operatorname{den}J)$（R2）。在所取窗口 $q\nmid f$；因 $\theta$ 正是 $J$ 的 Kummer 角，必 $3\mid v_q(\operatorname{den}J)$。故在相应 Tate 尖、经未歧扩张选全射影标记，$t=q_{3p}$ 满足 $s_q=v_q(t)=v_q(\operatorname{den}J)/(3p)\ge1$。在 $Z$ 取 $D=j^*(\infty)$、$d=\deg D$。$[dx-D]\in\mathrm{Jac}(Z)(H)$，且对 $i=1,2$ 有 $(1-u^i)[dx-D]=(1-\sigma^i)[dx-D]$。故在好系统的相对角上，从真尖到 $x$ 的阿贝尔 $q$ 进对数为零，常数尖项由 Manin–Drinfeld 去除。将上述整级数代入，由 (1)、(2)，对每个 $r$ 有
$$
 v_q(S_{b r})\ge (R-r)s_q.
$$
这里根单位不影响赋值，在同一 $q$ 的所有 $r$ 上固定 $b$。对 $n>R$ 逐项积分所除的 $n$ 由 $v_q(n)\le(n-R)s_q$ 支付。不同 $r$ 给同一 $S_1$ 的不同嵌入，窗中 $R<p$；范数按剩余次数计。因 $S_1$ 整且所有共轭模至多 $p^{O(1)}$，
$$
 \log \operatorname{den}J\ll p^2\log p/(Rk). \tag{3}
$$

固定两地有限型的算术新系统嵌入数 $m\ll p$。下面给不依赖导子 $9p^2$ 全体维数的证明。在满标 $K(p)$ 处取标量子群不变后，Weil 配对分量至多留下两个 $p$ 部（二次剩余陪集）；固定三层也只给有界数。固定每个分量的 $\Gamma(3)$ 后，变化 $p$ 的几何群为 $\mathrm{SL}_2(\mathbf F_p)$，或中心商。$\Gamma(3)$ 的一个固定有限生成集对每个有限 $\Gamma(3)$ 模 $V$ 给 $\dim H^1(\Gamma(3),V)\le C\dim V$，因为一上闭链由各生成元的值决定。对该有限级覆盖在特征零用膨胀限制或 Shapiro，$H^1$ 内某几何有限型 $V$ 的重数即由此式控制，尖点上同调为其子商。取 $V=W_\beta$ 的限制（或其不可约分量），总维为 $p-1$；三标数量固定。全层复谱的每个算术系统在上述表示重数中至少出现一次，特征零比较在包括各 Weil 配对的分量上进行；完整标量在原有限型及原平凡中心系统上均平凡。故得 $m\ll p$。等价地，作为 $G$ 表示，全部有界个稳定分量的固定型重数由 $\mathrm{Hom}(W_\beta,H^1)$ 读出，有限型含有另一中心角的系统可一并计作坏。

$\chi$ 为整数值，按整个角色求和且不除群阶的对应从全算术满层拉推到 $Z$，给有理整型截取。以下使用 R2062 的短 Hecke 对应引理和上述单 Steinberg 稿 §§5–6，将指数写明。若 $\log^+|J|\ge c_0p^2$，真复尖参数满足 $|t|\le e^{-c_1p}$。三处 $F=H\mathbf Q(\zeta_{3p})$ 的绝对分歧指数至多六，二部恰二；三型的驯四惯性在 $I_F$ 仍含 $-1$。从真好化后指数至多十二的模型及 $[3]$ 特征三经相对 Frobenius 分解，得每个好谱等源商的 $F$ 有理挠指数整除 $18$：素于三部分被二杀，三初部分规约为零，两次乘三由深度至少 $1/12$ 达到至少 $3/4$，进入对数单射区。因此 $18T(1-u^i)[x-c]=0$ 对每个支撑在所测好谱的有理整 Hecke 对应 $T$ 成立。$T$ 无须和 $u$ 交换。

当好谱中还有 $s>C_0\log p$ 个未被检出的有理共轭嵌入时，作用于全固定型的整数 Hecke 格、Sturm 界及实代数整数范数分离，给只支撑在这些嵌入且非零的 $T$，其 $\log(2+\|T\|)\ll(p/s)\log p<c_1p/2$。最短原周期至少 $p^{-C}$；$T(1-u^i)$ 的积分是如此短的周期，故确切等于零。依次删除其整个支撑，最后至多 $C_0\log p$ 个好嵌入未检出。每个已检出的纯三频物理微分因此都有确切为零的复积分。

已检出系统上按大小排列所有 $1\le n\le R$、$n\equiv2\bmod3$ 的 Hecke 行 $(a_n(g))_g$，由 (1) 得行秩 $\ge k-C_0\log p$。每一新增线性独立行到此前诸行的距离至少 $\exp(-C R\log p)$：各行的实 Gram 矩阵在 Galois 闭包后有整数条目，非零行列式至少为一，而旧行列式由 Hadamard 控制。由 (2)，任意 $0<\delta<1$，不足 $e^{-p^{1-\delta}}$ 的 $|S_n|$ 只出现 $O(p^\delta\log p)$ 次。若 $k\gg p^\delta\log p$，选一新增独立且 $|S_n|\ge e^{-p^{1-\delta}}$ 的行，以单位复系数组合微分清除前面各项。其第一非零系数模至少 $\exp(-p^{1-\delta}-C R\log p)$，积分除以 $n$ 和固定三标归一均无损于此式的常数。真公用尖盘的 Cauchy 界给余项除以 $|t|^{n+1}$ 后至多 $\exp(CR)p^{O(1)}$。当 $R\log p=o(p)$，主项在上述深盘严格支配，矛盾。

一般有理 $J$ 取 $R=\lfloor p^{1/3+\epsilon/2}\rfloor,\delta=1/6$，可先限 $0<\epsilon<1/6$。$a\le3f$ 使 $12a^2R^2<p$，(3) 给 $\log\operatorname{den}J=o(p^{4/3})$。同一 $K=M$ 的[三维混合周期](2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)给 $h(J)\gg p^{4/3}$，故 $h(J)\sim\log^+|J|$；继而二维混合周期的 $p\sqrt{1+\log^+|J|}\ll 1+h(J)+\log p$ 强迫 $\log^+|J|\gg p^2$。已整子支直接由二维下界得同一深盘。此时取 $R=\lfloor p^{\epsilon/2}\rfloor,\delta=\epsilon/4$（可先限 $0<\epsilon<1/2$），$f\le p^{1/2-\epsilon}$ 足以保证同源唯一性及所需独立行数。由上段的矛盾得两项结论。[Gaudron–Rémond，Théorème 1.3](https://ems.press/content/serial-article-files/43351#page=4)。

同一最后取值也适用于单 Steinberg 稿中已知 $J$ 整的相对野三支：其 $S_\kappa(n)$ 在至多 $2(p-1)$ 次的同一圆分域中，负对数和仍为 $O(p\log p)$，其余步骤与上段相同，故该已整相对支也可取 $f\le p^{1/2-\epsilon}$。

# R1606 原全负分母在 CM 二次域上的完整二 Selmer 模与两个 Shafarevich–Tate 群的维数差

Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿 R1336、R1337、R1572、R1574 的同一原标记。令 $d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$A=A_d$ 为原极小判别式 $-d^3$ 的 CM 参考曲线，$A(\mathbf Q)=\mathbf ZU$。假设充分大的同指标素数 $p\equiv-1\bmod12$ 惰于 $K$，且 $B_p(G_d)=Z^p>1$。取 R1336 用指定辛六标记重建的 $F$，写 $V=A[2]\simeq F[2]$，后者同构记 $\varphi$。以下 $N=\{\ell:\ell\mid Z\}$ **全部为负位**，即各 $\ell\equiv-1\bmod p$，从而各 $\ell$ 在 $K$ 惰。令 $n=\#N$，$\sigma$ 为 $K/\mathbf Q$ 的非平凡自同构。置
$$
 b_\ell=\begin{cases}1&[(\ell+1)/2]\bar U\ne O,\\0&[(\ell+1)/2]\bar U=O,\end{cases}
 \qquad e_2=\begin{cases}1&\text{每个 }b_\ell=0,\\0&\text{其它情形}.\end{cases}
$$
这是 R1574 在同一分母处读取的真实二分点 Frobenius 检测。所有原 $p$ 位标量和调节子的零取值均容许。

## 1. 四个固定三次域与固定有理二 Selmer 群

令 $H=\mathbf Q(A[2])$，$C=\mathbf Q(x(T))$，$T$ 为任一非零二挠点。由 R1336、R1574，$\operatorname{Gal}(H/\mathbf Q)=S_3$，二次子域为 $K$。$C$ 的签名为 $(1,1)$。在 $2$，原好超奇异曲线的二挠惯性含三循环（R1574 §1），$K$ 未分歧，故惯性恰为三循环；$2$ 在 $C$ 全驯分歧，$\mathfrak t^3=(2)$。在 $d$ 惯性为换位（原四阶惯性的模二像非平凡，由判别式平方类知），其它有限位未分歧。由驯分歧判别式，$\operatorname{disc} C=-4d$。又 $H/K$ 是仅可在 $2$ 驯分歧的循环三次扩张。$h(K)=1$，$(\mathcal O_K/2)^\times$ 阶三，而两单位 $\pm1$ 模二相同，故该扩张是唯一的模 $(2)$ 三次射线扩张。

Minkowski 理想代表界为 $16\sqrt d/(9\pi)$，四域依次只需考虑范数不超过 $2,3,4,7$ 的整理想。$\mathfrak t$ 的类在 $\mathrm{Cl}(C)/2$ 中为零。其余可用如下**元素范数**处理：

| $d$ | 三次生成元 $u$ 的首一多项式 | 用到的范数绝对值 |
|---:|---|---|
| 19 | 无需选取生成元 | 界内只有二素理想 |
| 43 | $u^3-u^2-u+3$ | $|N(u)|=3$ |
| 67 | $u^3-u^2-3u+5$ | $|N(u+1)|=6$ |
| 163 | $u^3-u^2+7u+5$ | $|N(u-1)|=12,\ |N(u)|=5,\ |N(u+2)|=21$ |

三式有理根检验均不可约，直接判别式分别 $-172,-268,-2608$。其分裂域的二次子域均为给定 $K$，只可在 $2,d$ 分歧。在 $d$ 多项式判别式赋值一，惯性为换位；在 $2$ 因二次子域未分歧，惯性至多为三循环且驯。故它们在 $K$ 上必给上述唯一循环三次域，各个三次根域彼此共轭于指定 $C$。在用到的 $q=3$（三域）及 $q=5,7$（最后一域），$-d$ 模 $q$ 非平方，Frobenius 为换位，只有一个范数 $q$ 的素理想。表中的 $3,6$，以及最后一行依次 $12,5,21$ 消去全部所需奇素理想类模二；范数四只需处理 $\mathfrak t^2$。故四个 $C$ 都有 $\mathrm{Cl}(C)/2=0$，亦有 $\mathrm{Cl}(C)[2]=0$。

二挠 Weil 配对将 $V$ 识别为三个 $\mu_2$ 坐标范数到 $\mu_2$ 的核，坐标按三个非零二挠点置换。对角线劈开范数，故 $H^1(\mathbf Q,V)$ 就是 $C^\times/C^{\times2}$ 中范数为平方的类。对固定 $A$ 的 Selmer 类，$q\nmid2d$ 的好位未分歧，所有这些素理想的赋值皆偶。二处独一素理想的剩余次数一，范数条件使其赋值亦偶。$d$ 处有两个剩余次数一的素理想，范数条件给两个赋值同奇偶。这仅贡献一个二元参数。此参数为零时主理想是某理想的平方，由刚证的类群无二挠，可取单位代表。$C$ 的单位秩一，挠单位 $\pm1$ 中 $N(-1)=-1$，故正范数单位模平方至多一维。于是固定 $\mathrm{Sel}_2(A/\mathbf Q)$ 至多二维。R1572 §1 的原四曲线有有理秩一、无有理二挠且 $\Sha(A/\mathbf Q)$ 有限；Cassels–Tate 配对在椭圆曲线的有限 $\Sha$ 上非退化交替，故其二挠维数偶。于是
$$
                  \mathrm{Sel}_2(A/\mathbf Q)=\mathbf F_2\,\delta_2 U .
\tag{1606.1}
$$

## 2. 原六标记在 $d$ 位的同一专化

令 $k=\mathbf Q_d$，$k'=K_w=k(\sqrt{-d})$，$L=k(\sqrt[4]{-d})$。$L/k$ 完全驯分歧四次，三域的剩余域都是 $\mathbf F_d$。R1336 §2 证明 $A,F$ 的真惯性均为驯四阶；$I_L$ 在 $I_k$ 的驯商中指数四，恰杀这两个四阶作用，故由 Néron–Ogg–Shafarevich 二者在 $L$ 好约化。$k'$ 上 $M_d:y^2=x^3+27d^3$ 与 $X_A(6):S^2=T^3-d^3$ 均有好模型：以 $\sqrt{-d}$ 的二次、三次幂缩放坐标后分别为 $v^2=u^3-27,\ v^2=u^3+1$。非平凡 $k'/k$ 在前一模型的有理点坐标上取负，故 $G_d$ 约化于二挠（含 $O$）。R1337 允许选生成元 $G_d=P_0$。R1336 §1 的实际模曲线参数为
$$
                  Q=\eta\bigl(-(p+1)G_d/6\bigr)\ \in X_A(6)(k'),
                  \qquad O=(A,\mathrm{id}) .
$$
这里 $-(p+1)/6$ 是偶整数；$\eta$ 是原有理同源，在好模型上延拓。故 $Q$ 与 $O$ 约化于模曲线上同一剩余点。

为说明这一步保留 $\varphi$，在 $L$ 上以 $A[6]$ 的有限 étale 标架作未分歧平凡化。满水平六、固定 Weil 乘子的细模曲线在 $d\nmid6$ 有光滑紧化；非尖部有通用带标记曲线，下降沿该有限 étale 标架。其紧化带 $O$ 截面，因属一且为好模型，正是上述 $X_A(6)$ 好模型（光滑固有带原点属一模型的唯一性）。$O$ 的专化为带恒等标记的好椭圆曲线，是内点。$Q$ 的专化既是同一点，在 $\mathbf F_d$ 上两条特殊纤维有保给定六标记的同构；细模性使该同构唯一并能下降。对每个 $2^j$，好曲线上的 $2^j$ 挠都是有限 étale；用同一特殊纤维同构逐层专化、再作反向专化给出相容的 $G_L$ 同构。这给 $T_2A\simeq T_2F$，其模二约化正好是 $\varphi$。这一步使用了两原截面碰于同一**带标记**剩余点。[Cais–Conrad, *Modular curves and Ramanujan’s continued fraction*, Theorem 2.2, p.4](https://math.stanford.edu/~conrad/papers/J5final.pdf#page=4)

$G_{k'}$ 上剩余惯性同时以同一非平凡驯二次符号乘标量作用在两个 $T_2$ 上，因为原四阶生成元的平方是 $-I$。因此刚构成的同构还交换 $I_{k'}$。$L/k'$ 剩余次数一，$G_L$ 满映剩余域 Galois 群，故 $I_{k'},G_L$ 生成 $G_{k'}$，上述同构已经是 $G_{k'}$ 等变。剩余特征 $d$ 为奇，$A(k')/2,F(k')/2$ 均可由有理二幂挠表示，二除连接由 $T_2\otimes\mathbf Q_2/\mathbf Z_2$ 上除二给出。故 $k'$ 上两个实际 Kummer 子空间在 $\varphi$ 下相同。

此处还可在原 $k$ 上保留指定标记。取包含 $L$ 的有限 Galois 好约化扩域 $M/k$；两条好模型由 Néron 模型唯一性带半线性 $\operatorname{Gal}(M/k)$ 下降。上述特殊纤维的同构记为 $\iota$。对任意下降元素 $g$，$g\iota g^{-1}$ 仍提升原 Galois 不变的六标记；满六细模对象没有非平凡的保标记自同构，故 $g\iota g^{-1}=\iota$。与未分歧特殊纤维 Galois 作用一同使用，得到提升原 $\varphi$ 的整个 $G_k$ 上的 $T_2$ 同构。该加强依赖这个实际 $Q$ 与 $O$ 的碰合；它没有断言任意模六同余的两条曲线在 $d$ 都有同样整提升。下文范数只需上段已经证明的 $G_{k'}$ 版本。

最后 $G_k$ 在 $V$ 上正规化惯性换位，像恰为其二阶中心化子。$G_{k'}$ 像又在 $A_3$，故 $V$ 在 $k'$ 全有理。$I_{k'}$ 在 $T_2$ 含 $-I$，所以 $A(k')[2^\infty]=V$，$A(k)[2^\infty]$ 恰为换位的固定线。换位 $t$ 的 $1+t$ 从 $V$ 满到此线，范数因而满到 $A(k)/2$。这逐一涵盖四域，包括 $d=19,67$ 的原 $U$ 落非恒等分量之可能。

## 3. 拉回条件在每个真实负位恰为全空间

在 $\mathbf Q_v$ 将从 $K$ 拉回的条件记为 $\mathcal R_v=\mathrm{res}^{-1}(\bigoplus_{w\mid v}H^1_f(K_w,F[2]))$，其局部 Tate 正交补为 $\mathcal C_v$。按 Weil 自对偶识别 $V^\vee(1)=V$，限制和核限制互为伴随，局部 Kummer 是自己的正交补，故 $\mathcal C_v$ 是上层 Kummer 的核限制像。相同曲线时核限制正是点的范数。[Morgan–Paterson, *On 2-Selmer groups of twists after quadratic extension*, Theorem 3.4、§4.1–4.2](https://eprints.gla.ac.uk/261997/1/261997.pdf#page=10)

由 §2，$d$ 处 $\mathcal C_v$ 恰为 $A(k)$ Kummer，所以 $\mathcal R_v$ 亦然。在二处 R1574 §1 原指定 $\varphi$ 延拓至两好模型的二挠有限平坦群（原二曲线均超奇异，保该实际标记），基变换到未分歧 $K_w$ 后两有限平坦 Kummer 条件仍相等。其它 $q\nmid 2dZ$ 好的奇位，两 Kummer 都是未分歧条件。对其中的未分歧二次局部扩张（含二处），好曲线范数在点群满：剩余域范数满由 $\mathrm{Fr}+1$ 是同源且 $(\mathrm{Fr}-1)(\mathrm{Fr}+1)=\mathrm{Fr}^2-1$；形式群各连续层由剩余域加性迹满，逐层提升后取极限。分裂位直接取和。故全部这些位两拉回/对偶条件都是 $A$ 的有理 Kummer。在实位复共轭作用于 $V$ 为换位，$\ker(1+\sigma)=\operatorname{im}(1-\sigma)$，本地 $H^1$ 为零。

每个 $\ell\in N$ 是好于 $A$ 的奇素数。$V$ 未分歧而 $\mathrm{Fr}_\ell=t$ 为换位，唯一固定线记为 $C_\ell$。$K_w/\mathbf Q_\ell$ 未分歧二次，$F$ 在 $K_w$ 为分裂 Tate；其 $\mu_2$ 直线是 $C_\ell$（原有理乘法曲线即使非分裂，该直线仍有理且只有这一条）。$V$ 在 $K_w$ 全部有理，因此 Tate 周期是 $K_w$ 的平方。由 $\bar u\mapsto \delta_2u$ 在 Tate 参数上的平方根公式，上层 Kummer 正是 $H^1(K_w,C_\ell)$ 在 $H^1(K_w,V)$ 中的像。对任意 $x\in H^1(\mathbf Q_\ell,V)$ 的代表，取值于惯性的野部为零，驯二部生成元的值 $b$ 满足 $t b=\ell b=b$。$\mathrm{Fr}_\ell^2$ 的值为 $(1+t)x(\mathrm{Fr}_\ell)$，同在 $C_\ell$。这两组值生成限制到 $K_w$ 的像，故
$$
            \mathcal R_\ell=H^1(\mathbf Q_\ell,V),\qquad
            \mathcal C_\ell=0 .
\tag{1606.2}
$$
$\dim H^1(\mathbf Q_\ell,V)=2$（局部 Euler 特征及自对偶），$A$ 的有理未分歧 Kummer 维数为一。

## 4. 模结构、显式余限制原像及与 $p$ 的同域比较

$\mathrm{Sel}_{\mathcal R}$ 是固定 $A$ 在 $N$ 处放宽、在其余各处保留原条件的有理群。$\mathrm{Sel}_{\mathcal C}$ 是相应的严格群。原 $\#A(\mathbf F_\ell)=\ell+1$ 且为循环群（R1572 §2），故 $\mathrm{loc}_\ell\delta_2 U=0$ 当且仅当 $b_\ell=0$。由 (1606.1)，$\dim\mathrm{Sel}_{\mathcal C}=e_2$。Greenberg–Wiles 维数公式与固定自对偶 Kummer 基线作差，在 $N$ 每处增加一，故 $\dim\mathrm{Sel}_{\mathcal R}=n+e_2$。又 $V^{G_K}=0$，因为 $H/K$ 的三循环在三个非零向量上传递。因此膨胀限制给出 $H^1(\mathbf Q,V)\xrightarrow{\sim}H^1(K,V)^{\langle\sigma\rangle}$，其 Selmer 限制像恰为上层 Selmer 不动空间。

核限制像由局部对偶包含在 $\mathrm{Sel}_{\mathcal C}$。当 $e_2=1$，取原真 CM 整元 $\omega=(1+\sqrt{-d})/2\in\operatorname{End}_K(A)$。$\delta_2(\omega U)$ 在全部负位为零，因为 $\delta_2 U$ 已在 $\mathbf Q_\ell$ 为零；在其余各位由 §§2–3，$\varphi$ 将它送入 $F/K$ 的局部 Kummer。因此该转移类属于 $\mathrm{Sel}_2(F/K)$，且
$$
           \operatorname{cor}_{K/\mathbf Q}\varphi_*\delta_2(\omega U)
                =\varphi_*\delta_2((\omega+\bar\omega)U)
                =\varphi_*\delta_2 U\ne0 .
$$
当 $e_2=0$，严格群本身为零。这证明核限制满到指定严格群，给出了非零情形的实际原像。上层 $\sigma-1=\mathrm{res}\,\mathrm{cor}$ 秩为 $e_2$，而不动空间维数为 $n+e_2$。在 $\mathbf F_2[C_2]$ 上平方零的 $\sigma-1$ 的 Jordan 块只有长度一和二，故
$$
 \mathrm{Sel}_2(F/K)\ \simeq\
       \mathbf F_2^{\,n}\oplus \mathbf F_2[\operatorname{Gal}(K/\mathbf Q)]^{\,e_2}.
\tag{1606.3}
$$
第一项群作用平凡，特别维数为 $n+2e_2$。两种情况下原固定 $\delta_2 U$ 的限制都非零，并在上层 Selmer 不动空间内。$e_2=1$ 时正则块可以用转移后的 $\delta_2(\omega U)$ 及其共轭具体生成。

取 R1572 (A),(B) 的同一 $S=\{\ell\in N:F\text{ 分裂乘法}\}$、同一 $r_S,r_{S^c}$ 和 $T_N$。记 $t_C=\operatorname{rank}(T_N|_{W_C^0})$。由 $F[p]\simeq A[p]$，$F(K)[p]=0$：$p$ 在 $K$ 惰且 $K_w/\mathbf Q_p$ 未分歧，而 $A$ 好超奇异，原二级基本惯性两特征 $\omega_2,\omega_2^p$ 在惯性上均非平凡。又 $F(K)[2]=0$ 已由 $V^{G_K}=0$ 给出。两种素数的 Kummer 完全列因而有相同的有理点贡献 $\operatorname{rank}F(K)$。将 (1606.3) 与 R1572 (B) 在 $K$ 的两特征分解比较，得到精确式
$$
 \dim_{\mathbf F_2}\Sha(F/K)[2]-\dim_{\mathbf F_p}\Sha(F/K)[p]
      =2e_2-2+2r_S+2r_{S^c}+t_S+t_{S^c}.
\tag{1606.4}
$$
这不要求变量曲线 $F/K$ 的 $\Sha$ 有限。特别当两组各有一个实际非零 $p$ 检测时，$\dim_{\mathbf F_2}\Sha(F/K)[2]\ge2+2e_2$。若 $n=2$、每组一个且两检测均非零，则 (B) 给 $\operatorname{rank}F(K)=0$ 和 $\Sha(F/K)[p]=0$，此时 (1606.3) 也是实际 $\Sha(F/K)[2]$ 的群模结构。以上二阶结论无需三检测假设。一般支撑或检测为零时的维数仍按 (1606.3)–(1606.4)；这些公式给出同一 $F$ 的必要条件，全负分母的存在性仍开。

## 5. 原来源与独立核查

原参数和同一条 $F$ 见 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) §1–2；实际 $G_d=P_0$ 见 [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md)。固定 $A$ 的有理秩、有限 $\Sha$ 及同一 $F/F^{(-d)}$ 的 $p$-Selmer 精确式见 [R1572](R1572-original-all-negative-denominator-two-Selmer-groups-and-three-Sha-classes.md) §1、(B)。二处指定有限平坦标记和原半点检测见 [R1574](R1574-original-two-cover-Brauer-reciprocity-and-odd-support-mask.md) §2–3。本篇没有重复该文的 Brauer 奇偶式；新增的是二次 CM 底上每个负位的全上同调拉回、完整群模和同一变量曲线两种 $\Sha$ 维数的准确差。

root 独读 Cais–Conrad Theorem 2.2 的素于六光滑细模条件及 Morgan–Paterson Theorem 3.4、§4.1–4.2 的局部对偶、限制/核限制与 Selmer 结构；这些段落尚不假设全有理二挠。独立手核三个多项式判别式与全部元素范数、Minkowski 上界和范数平方类的两个参数，及 $d$ 位同一偶倍参数的专化。负位的惯性与 Frobenius 平方两个 cocycle 值都在原唯一 Tate 线，而非只检查固定 $\delta_2U$。核限制的满射由实际 $\omega U$ 支付，未借任意全局类的存在或统计分布。变量 $\Sha(F/K)$ 有限性从未假定；各原 $p$ 检测为零、$e_2=0/1$ 及任意实际负支撑仍逐支保留。O0–O6 与全部无 CM 曲线的统一目标仍开放，全文纸证，无数学程序。

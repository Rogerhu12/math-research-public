# R150：W/b0 整个 D 正阶排除与 D、sigma、K3 三个 1009 单位

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

## 1. 结论

固定剩余特征1009。在当前正确 W、完整 $b_0=0$ 的原物理图中，已有整个 $\mu$ 极点排除、完整归一 Gram 整性以及 $P_{02}$ 的单位性。新增结论是
$$
\boxed{v(D)=v(\sigma)=v(K_3)=0,}
\tag{1}
$$
其中
$$
D=\ell A_2-T^2,\qquad
K_3=\ell^2B_3-3\ell A_2T+2T^3,\qquad
h_B-h_C=2\rho\sigma,\quad \rho^2=\delta.
$$

证明覆盖整个原 $D$ 剩余为零图，允许归一 Gram 降秩及真实值碰撞。唯一新执行使用原 W 权式的完整11次单变量分子、全部七个模因子、全部允许完整常数域上的同 $f$ 原返回。没有按一个嵌入代点，没有重跑旧特征零物理 $D$ 零结论，也没有用纯 N5 在 $D=0$ 时的自动零代替完整原 NV。

最终三个允许域中，真第一 jet 均值 $E_1$ 与 singleton 偶均值 $E_{Be}$ 已足够给普通原单位1；其他完整原条件均已按定义构造并在十二原坐标中留零乘子。本文只关闭这个整个赋值边界，不宣布整个 W 或普通 Hilbert ISP 完成。

## 2. 原整性与单参数覆盖

使用[整个一般 mu 极点排除](R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)及其准确前置，所有明确归一的原坐标都整，原权
$$
e,k,u,Q,\delta,V_{\rm bar},\ell,M,m,\Phi,A_*,k+2,Q-2,
k+4,T_0,J-Q,2u-1,P_{02}
\tag{2}
$$
都是单位。特别 $D$ 先有非负赋值。

假设 $v(D)>0$，在同一个剩余域中略去横线。原 $M\sigma^2=D$ 使 $\sigma=0$；完整三矩给 $K_3=0$。这一步只针对剩余域中的点，不把非约化理想 $(\sigma^2)$ 改成 $(\sigma)$。

[整个 D 零的单 mu 原参数化](R150-appendix-unit211-W-b0-D-positive-entire-single-mu-original-parameterization.md)已逐项证明：
$$
A_2=\frac{\mu^2+4\mu+5}{2},\quad
B_3=\frac{\mu^3+6\mu^2+12\mu+7}{2},\quad
\mu=2\lambda-3,
$$
$$
\ell=\frac{A_2^3}{B_3^2},\quad
T=\frac{A_2^2}{B_3},\quad
\kappa=\frac{A_2^2}{\mu B_3},\quad
u=-\frac{A_2(2\mu+3)}{\mu B_3}.
\tag{3}
$$
再令
$$
e=u-1,\quad L_D=(4u-\ell)T-u\ell\mu,\quad
Q=-\frac{2ueT}{L_D},\quad k=Q/e,\quad V_{\rm bar}=uk+2,
\tag{4}
$$
其余权按原定义恢复。

这里 $\mu,A_2,B_3,T,2\mu+3,L_D$ 的非零都有完整原来源：
$\mu=0$ 与 $D=5\ell/2$ 矛盾；$D=K_3=0$ 给
$T^2=\ell A_2,T^3=\ell^2B_3$；原普通身份
$$
q_2=-2M\{A_*A_2+\ell Q(2\mu+3)\}+8uQ\delta\ell D
\tag{5}
$$
付 $2\mu+3$；$b_0=0$ 给
$$
Q L_D=-2ueT.
\tag{6}
$$
所以 (3)、(4) 覆盖整个剩余支，没有丢掉任何降头或清分母零图。

原 W 权关系准确变成
$$
W_D(\mu)=\ell kV_{\rm bar}
-u\{(k+2)^2-2ek\}=0.
\tag{7}
$$
令 $W_D=N_W/D_W$ 为源码中的既约普通分子分母。使用完整 $N_W$，不剥任何因子。

## 3. 唯一原单变量分子的完整模覆盖

源码在 QQ[mu] 只构造 (3)–(7) 并实际返回七个新原参数身份：
$D=0,K_3=0,A_*T-uQ\ell\mu=0,q_2=0$、
(6)、$T=\kappa\mu$ 以及 (5) 的零式。
没有重算旧极点、J−Q、P02 或旧 QQ D 零门。

实际 $N_W$ 次数11、12项，$D_W$ 次数14、13项。
模1009的完整 $N_W$ 定义47 B，SHA256为
6c2b30b37fef633083833e319a4222a80edf71716da4f516aa43e92d833a6829。
全部系数分母都为1009单位；模分母非零。

完整模因式分解逐项乘回原11次多项式。按固定次数／系数排序，全部因子与实际处理为：

| 索引 | 完整 mu 常数域次数 | 重数 | 原处理 |
|---|---:|---:|---|
| 0 | 1 | 1 | 原 $\delta,M,m,k+2,T_0,J-Q,2u-1,P_{02}$ 在整域为零，旧单位禁止。 |
| 1 | 1 | 1 | 全部原恢复允许；同 $f$ 真 $E_1,E_{Be}$ 普通返回1。 |
| 2 | 1 | 1 | $A_2=0$，与 $D=0$ 的原强迫单位矛盾。 |
| 3 | 1 | 2 | $2\mu+3=0$，与 (5) 的原强迫单位矛盾；完整双重投影因子保在覆盖中。 |
| 4 | 1 | 1 | $A_2=0$，与原强迫单位矛盾。 |
| 5 | 2 | 1 | 全部原恢复允许；整个二次常数域同 $f$ 真 $E_1,E_{Be}$ 普通返回1。 |
| 6 | 3 | 1 | 全部原恢复允许；整个三次常数域同 $f$ 真 $E_1,E_{Be}$ 普通返回1。 |

对每个完整不可约 $\phi_i$，使用
$$
K_i=\mathbb F_{1009}[\mu]/(\phi_i).
$$
源逐次返回所有 K 逆的乘积1。整域禁止项只由原强迫单位或 (2) 处理，不挑一个 \mu 根；所有允许域再核 (7) 原分母非零及原权关系。不存在未审计的额外 $\mu$ 头。

## 4. 三个允许整域中的原 Gram 与完整十二式

在每个允许 $K_i$ 中，继续[完整单参数图](R150-appendix-unit211-W-b0-D-positive-entire-single-mu-original-parameterization.md)的真实自由 $f$ 恢复：
$$
G=\lambda P_{02}-(1-u)T_0,\quad
P_c=QP_{02}(\ell+T)-GT_0,\quad P_f=T_0(J-Q),
$$
$$
t=-\frac{P_ff+P_c}{bcQ\Phi},\quad
V=\frac{Jf+bcQt-G}{Q},\quad W_1=2uf+T_0/2.
$$
始终是 $1-u$，不使用已撤回的 $1-\ell$ 草稿。

源码保整个二次代数 $\rho^2=\delta$、两个实际 singleton 权 $b,c$ 与原四行 Gram，直接按
$$
(vw)_1=v_0w_1+v_1w_0
$$
构造 dual 乘法。真 E1 中的原二次分量是 $2d_0d_1$，不替换成独立平方。
它完整返回原 $F_2=2f$、全部 $d$ 坐标、$E_0=0$、$P_2(g_0)=P_{02}$、
$N_4(g_0)=2\lambda P_{02}$、原 jet 极化与两组 singleton 共轭身份。

原完整值向量为
$$
V_{\rm val}=(1,w,1+T/\ell,1+T/\ell),\qquad w=\lambda-1-T,
$$
并返回其原迹 $\lambda$ 与完整 $E_2=E_3=0$。
真实值碰撞在此完整保留，不恢复一个独立的 $\sigma$ 根。

固定原顺序为
$$
\mathbf F=(q_2,E_2,E_3,E_1,E_{Be},E_{Bo},
N_1,N_{Be},N_{Bo},P_{Be},P_{Bo},NV).
\tag{8}
$$
$NV$ 是完整 $N_4(V_{\rm val})$。singleton 条件包含完整
$N_4(g_B)-2\lambda P_{02}h_B^2$、
$P_2(g_B)-P_{02}h_B^3$ 及 C 共轭。
全部都在同一个 $K_i[f]$；没有为不同原式选择不同的 $f$。

前三原式在参数图中恒零；四均值／jet 的 f 次数为2、singleton N/P 为3、NV在这些域内为常数。即使最终未用，所有原式仍按真实定义构造并记完整 profile。

## 5. 每个域的完整普通原单位

在 (8) 的固定顺序中，一次联合 Bézout 跳过恒零式。
对三个允许域，源实际在真 $E_1$ 与 $E_{Be}$ 后就得到
$$
\boxed{
\Omega_{i,3}(f)E_1(f)+\Omega_{i,4}(f)E_{Be}(f)=1
\quad\text{于 }K_i[f].}
\tag{9}
$$
两个乘子均为 f 一次，全部短除都普通乘回。
十二坐标中的其他十个乘子准确为零；最终完整核对
$$
\sum_{j=0}^{11}\Omega_{i,j}F_j=1.
\tag{10}
$$

(9)、(10) 不只是某个模商内的数值 rank。
它们是整个 $K_i[f]$ 的普通多项式身份，故经任意常数域嵌入送入任何剩余域、再代原同一个 $f$ 都给矛盾。所有 f 根和重数均被覆盖，不需要挑谱根、取 radical、给 QQ 方案长度或再作第二投影。

整个投影的实际终记录：
$$
\mathrm{absentFields}=[0,2,3,4],\quad
\mathrm{closedFields}=[1,5,6],\quad
\mathrm{retainedFields}=[].
$$

## 6. 唯一实际执行

源：
[完整 D 正阶首次源](../notes/2026-11-29-unit211-W-b0-D-positive-complete-original-mu-fields-8542.py)；
[固定输入](../notes/2026-11-29-unit211-W-b0-D-positive-complete-original-mu-fields-8542-input.md)。

源码19841 B，Git blob d13bb94b36eb0f61e9cdd07824c54889f092bdfc，
SHA256 2f18746c55edcf1b21434ede66d66b4789fdc293cb3d6f1b3c4c4a25c0032cbf。
首次前已提交在 main
1c9d59cb05cae310c1e57e34894f1e79af5ea990。

唯一实际运行在本地 Linux 终端，Python3.12.14、python-flint0.9.0、单线程。
UTC 起止：
2026-11-28 22:09:00.180497 至 22:09:00.548164。
driver 0.3676463740011968秒；数学最后 checkpoint 0.2590442319997237秒；
源退出0；峰值子进程 RSS 27396 KiB。
固定源内120秒、1 GiB，外层135秒，未超时。
这不是 Actions run，没有虚构 run/job。

完整14条小数学记录、stdout19854 B，SHA256
c3aee28c98e0a6d74adfb6b9f5c33a65c8e77e34c821d4e803a3cbef3ce70509。
完整 stdout 已按字节与回执吻合；stderr为0。
累计768次 QQ 精除、7条新原参数身份、1个全因子乘回、
173次整域逆、63条真原恢复、6次同f原标签回返、
3个十二原普通单位。没有重放已成输入。

[完整小执行回执](../notes/2026-11-29-unit211-W-b0-D-positive-complete-original-mu-fields-8542-execution.json)
32145 B，SHA256
08768879e660e98d4c92759520abb1e7ce8035fa211d9dc18b927bce1a93efb8。
只保存源、定义、真实时间／环境／SHA与小profile，不保存可重算系数载荷。
此次执行前真实本地 pull 为2026-11-28 22:08:31 UTC、
77e813ffd75ed2a3ae82a0da0b9dffb0483e8368；两 README 无差异。
执行驱动只读源提交的规则 blob，没有将只读核验冒称另一次 pull。

## 7. 三个赋值单位及后续的准确允许范围

若原点满足 $v(D)>0$，其整坐标剩余落入第2节完整参数图。
(7) 的根必落在第3节某个不可约因子域。
四个禁止域与原单位矛盾；三个允许域由 (10) 把1写成原零式组合，
也矛盾。因此整个 $D$ 正阶支关闭。

因为 $D$ 已整，得到 $v(D)=0$。
由 $M\sigma^2=D$ 及 $M$ 单位，
$$
2v(\sigma)=0,
$$
有序赋值群无挠，故 $v(\sigma)=0$。
再由原 (6) 在解上给
$$
K_3=-2mD\sigma,
$$
得到 $v(K_3)=0$。这完成 (1)。

今后可以在当前 W/b0 的整个1009剩余图使用 $D,\sigma,K_3$ 的单位性，
从而恢复同一个原中心 $\sigma=-K_3/(2mD)$，
并知两个 singleton 原值差 $2\rho\sigma$ 在剩余仍非零。
这不自动支付 $\lambda$、任何未列原 Gram 子式或独立 $U_0$ 的整单位；
它们须按其各自原定义与已付关系继续核对。
整个有限 mu 原系统尚未排空，普通复可分无限维 Hilbert ISP 仍未完成。

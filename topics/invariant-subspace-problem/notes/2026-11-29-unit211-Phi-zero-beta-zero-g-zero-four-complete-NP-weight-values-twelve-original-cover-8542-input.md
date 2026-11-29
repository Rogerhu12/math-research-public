# 正确 Phi / beta 几何头：四个完整 singleton N/P 的新纯权输入、十二原返回与一次支持比较

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

**状态更新：唯一首次已执行并于120.05526006499713秒触及源内120秒截止（退出−14）。四条新权式和十二原返回完成，仅Pe的Q23首一步完成，后续全部冻结；无新cover。详见[实际边界](../results/R150-appendix-unit211-Phi-zero-beta-zero-g-zero-four-complete-NP-original-weight-values-and-joint-boundary.md)。以下保留首次前冻结定义，源未修改或重跑。**
本目标只采用四个新的完整 singleton N/P 误差，经真均值短除和几何头反齐次所得的纯权分子。
四式顺序固定为 P-even、P-odd、N-even、N-odd。
对每个新分子仅剥已付 $W$ 与几何关系所付 $H$ 的支持，每步保其真实 $D_i$ 及全部十二原标签。
随后只做这一组四新式的同 Q 原组合、最终十二乘子的纯 s 清分母和一次新 cover 因式比较。

这不是旧 0b9c58 的六种子联合目标，不进入其两个未完成整域尾，也不再生旧 $C_{126}$ 的系数或乘子。
旧余 16/55 两原因子仅以已刊次数和同规范 profile 身份用于新的支持比较；相同 hash 只保候选，不以碰撞假设证明相同。

## 1. 唯一源、一次资源预算与公开记录范围

源文件：
[2026-11-29-unit211-Phi-zero-beta-zero-g-zero-four-complete-NP-weight-values-twelve-original-cover-8542.py](2026-11-29-unit211-Phi-zero-beta-zero-g-zero-four-complete-NP-weight-values-twelve-original-cover-8542.py)

- 源 Git blob：000c50d7ca49503ad23381db84eef424fb2aa29b。
- 源字节数：31,854 B；783 行。
- 源 SHA256：bff3831cf55647a25e02c88f13c4acb6d210f3394baa5cc39bf77d658a6a2367。
- 零依赖，自含必要原定义；不读取旧数学输出、factor 载荷或旧执行回执。
- 源开始设一次绝对 120 秒截止，导入 flint 前设置 1 GiB 地址空间硬限；外层 135 秒。
- 预定 python-flint 0.9.0；不在失败后改预算、顺序、系数域或算法续做。
- 静态仅做过 Python AST 语法解析，未导入、运行或试算本源。
- 源与本输入在首次真实发布后由根端唯一执行。

原输出只包含 profile、阶段和完整返回的计数，不打印大系数载荷。
后续公开论文只引用真实执行身份、源码、输入和小 metadata；完整可再生记录不作为公开新文件提交。

## 2. 已付旧范围与真正新的四来源

原范围为正确 Phi / beta 零图，沿
[中心三均值](../results/R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)、
[整 Hmix 与几何头精确商](../results/R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)。
本次新纯证明为
[四完整 singleton N/P 的十二原身份](../results/R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-four-complete-singleton-NP-weight-values-and-twelve-original-identities.md)，Git blob c55dfbb5cc35c565e179288bf9fa795839564ee0。

记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
J=Q-4s^2,\quad T_0=-Q-4s,\quad P_{02}=2sL,\quad
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1).
$$
源使用的旧单位支持完全固定为
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)L\,B_M\,(Q+2s-2)\\
&\cdot[Q+4s(s-1)]\,J\,(Q+2s^2)P_\Delta,\\
B_M={}&-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1)=QM .
\end{aligned}
\tag{1}
$$
特别 $u$、$P_\Delta$、$Q+2s^2$ 的正确原支排除已经分别刊出，均不是本源新假设。
不使用 W 分支的额外单位或已撤回的错误 mean(row1) 结论。
物理 $D,t,\lambda$ 以及新 N/P 首项不反演。

完整几何头固定为
$$
\begin{aligned}
H={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q-16s^3(s-1)(s^2+2s-1),\\
\mathsf d={}&2uL^2s^2,\qquad
\mathfrak h=H/\mathsf d,\qquad
g=1-\mathfrak h\zeta,\qquad G=\mathsf d-H\zeta .
\end{aligned}
\tag{2}
$$
$\mathsf d$ 是旧单位；源不把 $H$ 当作系数环单位，也不倒任何 Q 多项式。

七原系统顺序固定为
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).
\tag{3}
$$
本次增加 (2) 的 $G$ 和四个新的完整 singleton 条件。
全部十二个普通原分子顺序是
$$
\boxed{
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o},G,
F_{N,e},F_{N,o},F_{P,e},F_{P,o}).
}
\tag{4}
$$
源内第八个有理代表是 $g=G/\mathsf d$，但普通分子始终精确取 $G$，
普通分母始终精确取 $\mathsf d$；不采用 R 类约分后可能改变的这一对表示。

## 3. 同点真 Gram、真 dual E1 与完整 N/P 定义

以 $\rho^2=\delta$，
$$
b=\ell/2+m\rho/(2\delta),\quad c=\ell/2-m\rho/(2\delta),
\quad p=1+\rho,\ q=1-\rho,\ a=1-\ell,
$$
$$
X=x+\rho y,\quad Y=x-\rho y,\quad
r_B=X-ap-ct,\quad r_C=Y-aq-bt,
$$
取原四行
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
$$
普通 germ 乘法使用
$(vw)_1=v_0w_1+v_1w_0$，其余坐标按原定义相乘，
$\tau(v)=av_0+v_1+bv_B+cv_C$、$DK(v)_i=\tau(g_iv)$、$d=DK\mathbf1$。

源显式写真 dual 交叉均值
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2\tau(d)d_1.
\tag{5}
$$
完整 N4 始终使用
$$
N_4(v)=2\tau(dv^2)-\tau(d)\tau(v^2)-4\tau(v)\tau(dv)
       +2\tau(d)\tau(v)^2+\tau(vDK(v)),
$$
以及
$$
P_2(v)=\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3.
$$
没有把普通 mean(row1) 当成 (5)。

中心恢复为
$$
\begin{aligned}
f&=u-\tfrac12-\frac{Q+2s-2}{2u}\zeta,\\
x&=u-\tfrac12-(2u-3)\zeta+\frac{u-\ell Q}{4\delta}t,\\
y&=\tfrac12+\zeta-\frac{u}{4\delta}t,\\
\lambda&=\frac{J}{4\ell Q}-\frac{J}{4us}\zeta,
\end{aligned}
$$
$$
V=\ell x+my,\quad E=f-V+bct,\quad A_1=2E,\quad
T=T_0E/P_{02}-\ell,\quad
\sigma=\frac{\ell(\lambda-3/2)-T}{m}.
\tag{6}
$$
$f,E,T,\sigma,\lambda$ 与 $t$ 无关；所有量保持同一点的原恢复。
其余三均值和 E2/E3/NV/N1 只作为 (4) 的必要原定义，不计算它们的旧反齐次六种子或旧证明目标。

令 $\alpha=\lambda-\frac12$，$h_B=\alpha-\rho\sigma$、$h_C=\alpha+\rho\sigma$，
$N_B=N_4(g_B)$、$P_B=P_2(g_B)$。
四个新原误差是
$$
\begin{aligned}
F_{N,e}&=(N_B)_e-2\lambda P_{02}(\alpha^2+\delta\sigma^2),\\
F_{N,o}&=(N_B)_o+4\lambda P_{02}\alpha\sigma,\\
F_{P,e}&=(P_B)_e-P_{02}(\alpha^3+3\alpha\delta\sigma^2),\\
F_{P,o}&=(P_B)_o+P_{02}(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{7}
$$
源另从 $g_C$ 真乘法返回共轭两式，实际返回全部四个完整谱误差，不只检查一个奇部。
源还独立返回 $B_2,B_3,D_B,D_{B,2},K_B$ 的五条紧凑真迹，并与完整 N4/P2 比较。
四个 F 的总 $(\zeta,t)$ 次数上界三来自完整原式，实际降次或零式保留。

## 4. 四条新纯权与十二原正反回代

沿已付中心式
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d_E(\zeta),\quad
a_E=-bc\ell Q/(2\delta),\quad
\mathcal M=\zeta t+q(\zeta),
$$
$$
\mathcal M=
-\frac{1+2r_R}{2c_R}E_1+
\frac\ell{2c_R}E_{B,e}+\frac m{2c_R}E_{B,o},
\quad r_R=\frac{2s(2u-3)}{\ell Q},\quad
c_R=-\frac{2bcP_\Delta}{u\ell Q}.
$$
本源不再生旧 $P_h,E_h,(E_2)_h,(a_N)_h,(E_3)_h,(NV)_h$。

对每条新 F 作显示普通短除
$$
F=\mathcal Q_Fq_E+A_F+B_Ft,\qquad
\deg_\zeta A_F\le3,\quad\deg_\zeta B_F\le2 .
$$
按固定容量写 $A_F=\sum_{0}^{3}A_i\zeta^i$、$B_F=\sum_{0}^{2}B_i\zeta^i$，定义
$$
A_h=\sum A_i\mathfrak h^{3-i},\quad
B_h=\sum B_i\mathfrak h^{2-i},\quad
Q_h=q_2+\mathfrak hq_1+\mathfrak h^2q_0,\quad
T_F=A_h-B_hQ_h.
\tag{8}
$$
有限几何和给
$$
T_F=\mathfrak h^3F-\mathfrak h^3\mathcal Q_Fq_E
-\mathfrak h^4B_F\mathcal M+gR_F,
\tag{9}
$$
其全部十二个标签按 (4) 展开后实际返回。
反向也实际核
$$
F=\zeta^3T_F+(\mathfrak h\zeta)^3\mathcal Q_Fq_E
+\mathfrak h(\mathfrak h\zeta)^3B_F\mathcal M
+g\bigl[(1+\mathfrak h\zeta+(\mathfrak h\zeta)^2)F-\zeta^3R_F\bigr].
\tag{10}
$$
没有反演 $\mathfrak h$、$H$ 或新首项。

固定四新种子顺序如下：

1. $T_{P,e}$。
2. $T_{P,o}$。
3. $T_{N,e}$。
4. $T_{N,o}$。

顺序不因新实际次数、运行速度或结果而改变。
源预先构造四条完整原误差及全部标签；若后续 gcd 已为常数，未用条件的最终乘子可以为零，但四原条件仍保留。

## 5. 仅对四个新分子预剥 WH，保真实 Di

设新 $T_i=N_i/d_i$，其十二个有理原式标签为 $\tau_{ij}$。
转普通分子时先逐个计算
$$
d_i\,\tau_{ij}/\operatorname{den}(F_j),
$$
仅取这十二个实际系数的旧权分母 LCM 为 $D_i$，完整返回
$$
D_iN_i=\sum_{j=0}^{11}A_{ij}f_j
\quad\text{于 }\mathbb Q[s,Q,\zeta,t].
\tag{11}
$$
每个 $D_i$ 均明确检查只有旧 W 支持。

现仅对这个新 $N_i$ 反复精除 $\gcd(N_i,WH)$ 的完整非恒定因子。
若共 $k_i$ 次，乘积为 $B_i$，新分子为 $N_i'$，
$$
N_i=B_iN_i',\qquad
B_i\mid(WH)^{k_i},\qquad
C_i=(WH)^{k_i}/B_i.
$$
精确普通运输是
$$
\boxed{
\begin{aligned}
D_i(W\mathsf d)^{k_i}N_i'
={}&C_i\zeta^{k_i}\sum_{j=0}^{11}A_{ij}f_j\\
&+D_iW^{k_i}N_i'G
 \sum_{r=0}^{k_i-1}\mathsf d^{\,k_i-1-r}(H\zeta)^r.
\end{aligned}
}
\tag{12}
$$
它逐项使用
$\mathsf d^{k_i}-(H\zeta)^{k_i}
=G\sum_r\mathsf d^{k_i-1-r}(H\zeta)^r$。
式 (12) 保留实际 $D_i$，绝不把 (11) 当作裸 $N_i$ 的未清分母身份。

实现先在 R 类中约消 (12) 的十二个实际有理系数，再清它们新的共同旧权分母，
返回
$$
D_i'N_i'=\sum_{j=0}^{11}A_{ij}'f_j.
\tag{13}
$$
这些分母只有 $D_i,W,\mathsf d$ 支持；H 从未成为分母。
原 N_i=0 时保持零式，不能把 gcd(0,WH) 的支持误当新的单位关系。

这是新 N/P 原分子的合法单位规范化；没有输入、调用、恢复或比较旧六种子的联合 gcd。
所有实际剥除因子及 (13) 均单独记录，新的未知 Q 因子和纯 s 因子保持。

## 6. 唯一新同 Q 目标与终端十二原返回

只在 $\mathbb Q(s)[Q]$ 中输入 (13) 的四个 $N_i'$。
每步先实际 trim 真正零首项，再以固定顺序求新 gcd，同时运输完整四个种子乘子，逐步返回
$$
d(Q)=\sum_{i=0}^{3}\beta_i(Q)N_i'(Q).
\tag{14}
$$
所有倒数仅为 $\mathbb Q(s)$ 的非零元素，不倒任一 Q 多项式。

若四新式全部为零，保整 Q 纤维及全部纯 s 极点并停止。
若完整 gcd 有非 W/H 支持的非恒定余式，同样记录完整次数/重数并停止，不换目标或顺序。
若 gcd 的完整主分量全在 WH 支持，则对 $r=\deg_Qd$ 实际精除验证
$$
d(Q)\mid(WH)^r,
$$
运输为新四源的正目标。
这一步即使因预剥而通常简化，也仍实际核全 gcd，不靠 reduced 根推断。

令 $D_*=\operatorname{lcm}(D_i')$。合并 (13)、(14) 后得到
$D_*(WH)^r$ 的十二原组合，再用
$\mathsf d^r-(H\zeta)^r=G\sum\mathsf d^{r-1-j}(H\zeta)^j$
完整转成
$$
D_*W^r\mathsf d^r=\sum_{j=0}^{11}\Gamma_j f_j
\quad\text{于 }\mathbb Q(s)[Q,\zeta,t].
\tag{15}
$$
只有在 (15) 的十二个实际乘子已合并之后，才取其纯 s 分母 LCM。
清分母后先普通十二原返回，再把目标与全部十二乘子的共同因子同时约掉，并重新完整返回。
最后仅剥旧 W 支持，得到实际新纯 s 多项式 C：
$$
U_{\rm old}C(s)=\sum_{j=0}^{11}\Omega_jf_j,
\qquad U_{\rm old}\in\mathcal A^\times.
\tag{16}
$$
C 的所有未付零纤维保留。
generic gcd=1 本身不被称为整个原图单位，只有 (16) 完整返回之后才能登记新 cover。

## 7. 一次全 QQ 因式与旧余支持的严格比较

已刊[旧几何头 C126 与两余域](../results/R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-C126-five-whole-fields-and-degree-71-remainder.md)
已经从完成的原身份给当前 I7+G 商中的必要关系
$$
\phi_{16}(s)\phi_{55}(s)=0,
$$
两个 QQ 不可约因子均为重数一。该旧结论也在加四个新 N/P 条件后的商中成立。

本源不构造这两个旧多项式，不重跑旧 factor、gcd 或整域。
仅记录已刊准确识别数据：

| 旧剩余因子 | 已刊比较规范 | SHA256 |
|---|---|---|
| 16 次 | 首一 QQ 多项式，升序非零 $(i,\operatorname{str}(fmpq))$ 列表 | 8f6df86b9136cf741493887f94f585d07ebadd36143106c28d50b9861b7eb7e6 |
| 55 次 | 首一 cover 的 flint 0.9.0 QQ primitive factor，同一升序列表 | f636a1d77f7d12acca7ea96125f0f14f78a20a36239740869d5a0c0ef70badc0 |

只有在 (16) 已完成时，源才对这个新 C 作一次完整 QQ 因式，全部重数正乘回 C。
新因子先以不同次数排除共享；同 16 次者首一化后采用第一行协议，
同 55 次者采用与旧源完全相同的 pinned-flint factor 协议。

相同规范多项式必有相同字节串及 hash，故 **hash 不等** 可以反推因子不相同。
**hash 相等只留下完整候选因子**，不以哈希无碰撞假设证明多项式相等。
相同次数但未能排除者也不会被宣称关闭。

若所有新因子均与这两个旧不可约因子不同，则由 QQ[s] 中两必要式互素，纯代数推出
$$
(I_{11},G)=\mathcal A[\zeta,t].
\tag{17}
$$
这一结论只对加了完整四 N/P 的原图成立；不把它误写为旧 I7+G 已单位，更不直接称整个 beta / Phi 空。
如果存在任一保留候选，源明确记录整个因子，停止这一次新目标；不进入任何旧 16/55 域尾。

## 8. 完成与冻结边界

预期记录的阶段是：新完整五迹/四误差、每个反齐次及十二原正反身份、每个新分子的完整 WH 规范化、
四新种子同 Q 原组合、终端十二原合并/清分母/共同取消、新 cover 因式及严格因子比较。

所有次数、非零、耗时、是否存在 cover、是否排除几何头，都只按唯一实际回执登记。
若绝对截止、内存界或实现断言先触发，只记录最后完整 checkpoint；其后的整体目标冻结。
不把未完成的符号运算计作证书，不以 full rank 或数值样点代替 ordinary 返回。
不按残留因子另开本目标，也不从本次未完成尾换算法、换序或延资源继续。

当前源没有任何数学执行；本输入不含预报结果。新原限制由真实的四完整 singleton 误差提供，既成尾段保持冻结。

# 正确 Phi / beta 几何头：四个完整 N/P 新权式的十二原返回与唯一同 Q 目标的截止边界

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：四个新的完整 singleton N/P 误差、真均值短除、纯权反齐次、十二原普通身份及反向身份均已实际返回；随后唯一同 Q 联合目标触及原定 120 秒截止。**
固定第一种子 P-even 的首一 Q 二十三次表示已返回，P-odd 与其联合的下一步没有完整返回。因此本次没有新的纯 s 覆盖、因式分解、旧 16/55 因子比较或整个几何头排空结论。

本篇将完成的四个新原必要条件与尚未返回的联合目标分开登记。四种子顺序、算法和预算保持首次冻结版本；后续全部尾段冻结，不改序、换算法、扩资源或按残域继续本目标。

## 1. 唯一执行身份与实际终止

本次唯一执行的源码和输入为：

- [完整 N/P 新权式与十二原源](../notes/2026-11-29-unit211-Phi-zero-beta-zero-g-zero-four-complete-NP-weight-values-twelve-original-cover-8542.py)，Git blob 000c50d7ca49503ad23381db84eef424fb2aa29b，31,854 B，SHA256 bff3831cf55647a25e02c88f13c4acb6d210f3394baa5cc39bf77d658a6a2367。
- [首次冻结输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-g-zero-four-complete-NP-weight-values-twelve-original-cover-8542-input.md)，Git blob 1cc8dd33933c8d087836999de1f64e84fddc88ae，13,774 B，SHA256 2c53109587d21520a04eb09e61787660923bf63ec7097ce1e49c29bfd65f756c。
- [本次小执行元数据](../notes/2026-11-29-unit211-Phi-zero-beta-zero-g-zero-four-complete-NP-twelve-originals-and-first-joint-boundary-8542-execution-metadata.json)。

源与实际读取的提交均为 407dd4fb432d14d415c192458a7f44a24c509b97。
这次由根端在本地唯一启动，不是 Actions 数学运行，也没有第二次调用。

| 项目 | 唯一实际记录 |
|---|---|
| 开始 UTC | 2026-11-29T04:57:48.595925+00:00 |
| 结束 UTC | 2026-11-29T04:59:48.651313+00:00 |
| 驱动耗时 | 120.05526006499713 秒 |
| 源退出码 | −14，SIGALRM |
| 原预算 | 源内 120 秒、1 GiB；外层 135 秒 |
| 外层超时 | false |
| 最大子进程 RSS | 193,104 KiB |
| 数学记录 | 7 条完整 JSON 记录，无未解析行 |
| stderr | 0 B |
| python-flint | 0.9.0 |

实际 stdout 为 30,847 B，SHA256 为
173544e1ccbec312730949c4700a9c5f0e30725e17c8e42e813485a3cb3fa2b1。
逐条读取七条记录后，按原规范重组 stdout，所得字节数及 SHA256 完全相同。
原只读完整回执为 56,533 B，SHA256
d66182d5c35ae3d501f96d097a62184189a939d13145a15aa97b2bc661ad245d。
该完整可再生记录仅保留为执行证据，不作为新的公开系数载荷提交。

本次是原定时限终止；没有 stderr 实现异常，也不是内存界触发。
最后一个完整数学 checkpoint 在 3.2213171679977677 秒。
从该 checkpoint 到源截止之间没有后续完整记录，本篇不推断其中未返回算术的进度。

## 2. 同一原图与全部十二来源

沿已刊[中心真均值](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)和[几何头准确商](R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)，取相同的旧权局部化环 $\mathcal A$。记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
J=Q-4s^2,\quad T_0=-Q-4s,\quad P_{02}=2sL,\quad
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1).
\tag{1}
$$
实际旧单位支持固定为
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)L\,B_M\,(Q+2s-2)\\
&\cdot[Q+4s(s-1)]J(Q+2s^2)P_\Delta,\\
B_M={}&-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1)=QM.
\end{aligned}
\tag{2}
$$
其中 $u,P_\Delta,Q+2s^2$ 的整个正确原支排除已另行刊出。
本次没有移用 W 分支的单位，没有反演物理 $D,t,\lambda$，也没有新增纯权首项单位。

几何头为
$$
\begin{aligned}
H={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q-16s^3(s-1)(s^2+2s-1),\\
\mathsf d={}&2uL^2s^2,\qquad
\mathfrak h=H/\mathsf d,\qquad
g=1-\mathfrak h\zeta,\qquad G=\mathsf d-H\zeta.
\end{aligned}
\tag{3}
$$
$\mathsf d$ 为旧单位，$H$ 并未成为系数环单位。
原七式为
$$
I_7=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).
$$
本次十二个来源按以下顺序固定：
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o},G,
F_{N,e},F_{N,o},F_{P,e},F_{P,o}).
\tag{4}
$$
第八个有理代表采用 $g=G/\mathsf d$，转普通分子时仍明确取这一对 $G,\mathsf d$。

源中的 $E_1$ 明确使用真 dual 交叉式
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2\tau(d)d_1.
\tag{5}
$$
所以 ordinary mean(row1) 的已知错误不进入本输入。

## 3. 完整 singleton 误差及其原身份

本次的新数学输入是此前七原理想之外的四个完整 singleton N/P 条件。
沿同一原 Gram，设 $\rho^2=\delta$、$\alpha=\lambda-\frac12$，
$h_B=\alpha-\rho\sigma$、$h_C=\alpha+\rho\sigma$。
完整函数始终为
$$
\begin{aligned}
N_4(v)={}&2\tau(dv^2)-\tau(d)\tau(v^2)
-4\tau(v)\tau(dv)+2\tau(d)\tau(v)^2+\tau(vDK(v)),\\
P_2(v)={}&\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3.
\end{aligned}
\tag{6}
$$
令 $N_B=N_4(g_B)$、$P_B=P_2(g_B)$，偶奇分量对应 $1,\rho$，则
$$
\begin{aligned}
F_{N,e}&=(N_B)_e-2\lambda P_{02}(\alpha^2+\delta\sigma^2),&
F_{N,o}&=(N_B)_o+4\lambda P_{02}\alpha\sigma,\\
F_{P,e}&=(P_B)_e-P_{02}(\alpha^3+3\alpha\delta\sigma^2),&
F_{P,o}&=(P_B)_o+P_{02}(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{7}
$$
实际返回还从 $g_C$ 真乘法核回两个共轭谱误差。
全部四条 $F$ 的 $(\zeta,t)$ 总次数至多三，均保完整 $DK$ 项与 (6) 中两个不同的 $\tau(d)$ 项。

[四权式纯证明](R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-four-complete-singleton-NP-weight-values-and-twelve-original-identities.md)显示以下普通代数步骤。真首一均值和原三均值组合写为
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d_E(\zeta),\qquad
a_E=-bc\ell Q/(2\delta),\qquad
\mathcal M=\zeta t+q_0+q_1\zeta+q_2\zeta^2 .
$$
对每条完整 $F$ 作一次普通短除，
$$
F=\mathcal Q_Fq_E+A_F+B_Ft,\qquad
\deg_\zeta A_F\le3,\quad \deg_\zeta B_F\le2.
\tag{8}
$$
按固定容量 $3/2$ 反齐次：
$$
A_h=\sum_{i=0}^{3}A_i\mathfrak h^{3-i},\qquad
B_h=\sum_{i=0}^{2}B_i\mathfrak h^{2-i},\qquad
Q_h=q_2+\mathfrak hq_1+\mathfrak h^2q_0,
$$
$$
T_F=A_h-B_hQ_h.
\tag{9}
$$
有限几何和给某个明确普通 $R_F$，使
$$
T_F=\mathfrak h^3F-\mathfrak h^3\mathcal Q_Fq_E
-\mathfrak h^4B_F\mathcal M+gR_F.
\tag{10}
$$
反向也为普通身份。记 $\eta=\mathfrak h\zeta$，则
$$
\begin{aligned}
F={}&\zeta^3T_F+\eta^3\mathcal Q_Fq_E
+\mathfrak h\eta^3B_F\mathcal M\\
&+g[(1+\eta+\eta^2)F-\zeta^3R_F].
\end{aligned}
\tag{11}
$$
实际四条 (8)、四条 (10)、四条 (11) 均完整返回，未倒 $H$ 或任何新头。

将 (10) 的十二个实际标签逐一除去相应原有理式分母，随后仅清这些标签的旧权分母，
实际得到
$$
D_iN_i=\sum_{j=0}^{11}A_{ij}\,f_j
\quad\text{于 }\mathbb Q[s,Q,\zeta,t],
\tag{12}
$$
其中 $N_i$ 是实际 $T_i$ 的普通纯权分子，$f_j$ 是 (4) 的实际普通原分子，
$D_i$ 已核只有 (2) 的旧单位支持。
这里 $D_i$ 不能省略；没有将某个裸有理分子当作未经清分母的原理想元素。

## 4. 四个实际新权式：次数、身份与完整返回

预定种子顺序固定为 P-even、P-odd、N-even、N-odd。
下表的次数取普通多项式变量 $(s,Q)$，总次为通常总次数。

| 新权分子 | 返回秒数 | $\deg_s$ | $\deg_Q$ | 总次 | 非零项数 |
|---|---:|---:|---:|---:|---:|
| $N_{P,e}$ | 0.555404882 | 45 | 23 | 47 | 484 |
| $N_{P,o}$ | 0.849212811 | 47 | 24 | 49 | 515 |
| $N_{N,e}$ | 1.003090975 | 41 | 21 | 43 | 403 |
| $N_{N,o}$ | 1.134745690 | 40 | 19 | 41 | 336 |

实际规范 profile 的 SHA256 分别为：

- P-even：9be8a70ce33ce6cabdbec3fb9285bb63ea6fb72f3acdfcd4aede92186de5addd。
- P-odd：8284881a67d5f74b013a57dcd8c2508170b8e827421a58efa789e8e914ca534e。
- N-even：050e7e46ef695f07ab95544619f738c3b425a13c79bb0c746caf5a76e1f24076。
- N-odd：6c16ec379fc9febc0729716c49c1c240f510eea3533040b238abd6fb533cf329。

这些 SHA 标识实际原式定义，不作为多项式系数或新的因子身份假设使用。
每条 (12) 的非零标签恰在真 E1、两个 B 均值、G 及当前完整 F 的五个位置，
其余七个来源的乘子为零；十二位置仍全部返回。

实际旧权分母如下：

| 对应权式 | $\deg_s D_i$ | $\deg_Q D_i$ | 总次 | 项数 |
|---|---:|---:|---:|---:|
| P-even | 9 | 5 | 13 | 30 |
| P-odd | 9 | 5 | 13 | 30 |
| N-even | 9 | 4 | 12 | 24 |
| N-odd | 8 | 5 | 12 | 30 |

P-even 与 P-odd 的 $D_i$ 具有表中相同的次数、项数及规范 profile。
四个 $D_i$ 的实际 LCM 已完整构造，次数为 $(9,5)$、总次 13、30 项，
其 SHA256 为 dc7683be070da9b16323be8a0e91540f643e44fc1dbaa2c28d35c438bccccf5c。
所有整除商与原式乘回已完成。

本源原定允许对每个新分子剥除已付 $WH$ 的完整支持，并把其正幂运输到全部十二原标签。
**实际四条剥除列表均为空，剥除乘积均为 1。**
因此本次并没有执行任何非恒定 $WH$ 因子的精除，
四个规范化后分子、分母与规范化前相同。
程序仍完整返回了四条规范化后的 (12)，不能把这个记录误记成新的非平凡主分量排除。

由 (11)、旧权分母单位及 (12)，在原局部化环中严格有
$$
\boxed{
(I_7,G,F_{N,e},F_{N,o},F_{P,e},F_{P,o})
=(I_7,G,N_{P,e},N_{P,o},N_{N,e},N_{N,o}).
}
\tag{13}
$$
它保全部共同零面、所有非约化纤维及新 Q 首项零。
式 (13) 是四个新必要条件的准确原来源；它本身不声称右侧为单位理想。

## 5. 唯一同 Q 目标实际到达的位置

在 1.1418783369954326 秒，四条输入及全部十二原种子身份已齐。
在 3.2185593719987082 秒，四条新分子均已构造成 $\mathbb Q(s)[Q]$ 中的输入，其 Q 次数依次为
$$
23,\quad24,\quad21,\quad19,
$$
非零 Q 系数数目依次为 $24,25,22,20$。

最后一个完整记录仅为第一种子的首一化：
$$
d_0(Q)=\operatorname{lc}_Q(N_{P,e})^{-1}N_{P,e}(Q),
\qquad\deg_Qd_0=23.
\tag{14}
$$
其 profile 有 24 个非零 Q 项，SHA256 为
1fc8f561ba67e6207715c61031f9297720b1a6d140ec48fa4bcc650c4f2c02ef。
四个种子乘子中只有第一项为常数域元素，后三项均为零。
故这个记录是一个单种子完整返回，不能称为两式或四式的联合 gcd。

最后统计中：

- 四条原误差、四条真首一短除、四条反向身份及四条普通十二原种子返回均完成。
- 九条紧凑真迹 / 完整 N4-P2 / 共轭比较返回完成。
- 旧权分母检查为 80 次。
- 同 Q 种子返回计数为 1；基域逆计数为 1。
- Q 多项式短除、完整主分量精除、正目标返回、最终纯 s LCM、最终共同内容取消及新因式乘回计数均为 0。

记录中的 newOrdinaryTwelveReturns=0 专指尚未到达的联合终端阶段，
不否定已完成的四条种子普通十二原返回。
P-odd 的下一联合步骤没有完整返回，后两条输入也没有联合结果。
不能从源被时钟终止推断联合 gcd 的值、剩余次数或可解性。

## 6. 本次没有完成的目标与保留范围

以下阶段没有实际返回：

1. 两个以上新 N/P 种子的同 Q 联合 Bézout 身份。
2. 完整四种子 gcd 及其全部 $WH$ 主分量处理。
3. 合并后的十二个实际原乘子、最终纯 s 清分母和共同内容取消。
4. 新纯 s 覆盖、其 QQ 因式与原重数乘回。
5. 与旧 16 次、55 次不可约因子的任何比较。

因此本次不付 $g$ 单位，不付加入四个 N/P 后整个 $g=0$ 图为空，
也不付旧 $I_7+G$ 或整个 beta / Phi 排空。

已刊[旧 C126 与两余域](R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-C126-five-whole-fields-and-degree-71-remainder.md)的结论继续保留：
旧原几何头的剩余权支持仍在一个 16 次与一个 55 次因子上，各重数一；
旧 71 次必要关系和规范核心长度至多 781 的界未因本次执行而缩小。
加入四个新原条件只能取该旧商的商，但当前实际结果没有将任何一个旧剩余整域关闭。

旧六种子、旧 C126 证明乘子、旧 16/55 尾均没有再生或执行。
本次也没有把未知因子从模约化中删除，没有把多变量 gcd=1 当成单位理想，
更没有使用一个数值满秩点代替普通原身份。

四个新完整原值和 (13) 已成，是可以引用的原必要条件。
其后的同 Q 联合目标按本次唯一回执整体冻结。

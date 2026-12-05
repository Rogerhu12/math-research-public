# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门与原记录

先固定一条 $E/\mathbf Q$，证明秩至少二，并对无穷多个不同素数证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。允许固定有限族后抽屉。有限样本、相对 Sha、局部深度、条件非零、更多固定 $p$ 的等价判据均不完成。

[至 R1142 的交接原样全文](HANDOFF-before-full-robert-20261205.md) 保留所有旧公式、来源、读点和规则恢复记录；其链接继续通向 [prime-order 前](HANDOFF-before-prime-order-20261205.md)、[自对偶前](HANDOFF-before-self-dual-torsion-20261205.md)、[四位矩阵前](HANDOFF-before-matrices-20261205.md)、[接手原档](HANDOFF-before-R1132-20261205.md)。全部未解分支仍在 [open](open.md) 与其逐字归档；不重做 [results](results.md)、[GAPS](GAPS.md) 已登记结论。

## 当前同一原判据的三个整数实现

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\omega)$，在好分裂 $p=\pi\bar\pi$ 选 $\pi$ 降为 Frobenius。$g\in\mathbf Q(E)^{\mu_6}$ 是原 CLS 的 $Dg=S$、$g(O)=0$ 的 primitive；$U$ 是 R1139 的固定原单位，$e_1d\log U=Mg\varpi$。只需证明任意界以上有 $p$ 使 $v_p\kappa_p<4$，其中 $\kappa_p=D^{p-1}g(O)$。仍没有无穷素数的证明。

**R1143：完整 Robert 子群的实际生成元。** [全文](results/R1143-the-fixed-original-unit-generates-the-full-robert-eigenlattice.md)，提交 1a368443b8989cc884e50ef6d35f898a1cd339e6。在 $F=K(E[\pi])$、$T\in E[\pi]\setminus O$，真实 Teich 特征 $\omega_p$ 给
$$
 e_\omega\overline C_0=\mathbf Z_p\,e_\omega U(T).
$$
这里 $C_0$ 是 Coates–Wiles §3 的整个 Robert 单位群。直接全局微分恒等式、规范化形式单位的整二项幂及固定双理想 smoothing 给等号，比较常数恰 $-M\lambda/12=\epsilon_0/2$，不是未知整指数。根直接读 CW 原 PDF §3 (7)–(10)、$C_n$ 定义、(15)–(17)、(42)，并独核证明。异常素数也适用：令 $V^j=1+\mathfrak m_{F_\pi}^j$，原成功门精确为
$$
 \operatorname{length}_{\mathbf Z_p}(e_\omega V^1/e_\omega\overline C_0)\le3,
 \quad\text{亦即}\quad
 \operatorname{length}_{\mathbf Z_p}(e_\omega V^2/e_\omega\overline C_0)\le2.
$$
$V^1/V^2$ 的此角色恰多一层；可能的局部 $\mu_p$ 没被对数丢掉。全群生成元比较尚未给这个长度的跨 $p$ 上界。

**R1142：形式单层的完整对数和。** [全文](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md)，提交 7cc55514311e9a5337be9878436ad3871f42ef59。令 $\eta^*d\log(1+X)=b\varpi$、$1+\eta(T)=\zeta_p$，则
$$
 \mathcal M(-1)=\frac b{M\tau(\omega_p^{-1})}\mathscr L_p,
 \quad \mathscr L_p=\sum_{a\ne0}\omega_p(a)^{-1}\log_p U(aT),
 \quad \mathcal M(p-1)\equiv(p-1)^2\mathcal M(-1)\pmod{p^4}.
$$
完整 Green/Gauss、单一非平凡有限 Hecke $L(1)$ 及 Brumer 给 $\mathscr L_p\ne0$，所有大普通 $p$ 均成立。$v_p\tau=1/(p-1)$，成功仍须 $v_p\mathscr L_p<4+1/(p-1)$。局部格 $e_\omega\log V^2=p\xi\mathbf Z_p$、$v_p\xi=1/(p-1)$，故等价 $e_\omega U(T)\notin(e_\omega V^2)^{p^3}$。特征零非零未给此上界。

**R1140：相反 étale 单层的完整代数数。** [全文](results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md)，提交 3a66891a8f495a205d0d5381d673be90e082fa12。$Z=E_1^*$、原旧极点/留数为 $A,c_A$，固定
$$
 H_j(z)=\sum_Ac_AZ(A)^jZ(z-A)\in\mathbf Q(E),\quad 0\le j\le3,
 \qquad \ell(u)=-pZ(u)=\frac{D^2\psi_{\bar\pi}(u)}{2D\psi_{\bar\pi}(u)}.
$$
$u\in E[\bar\pi]\setminus O$ 时 $\ell(u)$ 在原普通处为单位，且
$$
 T_p=\sum_{u\ne O}\sum_{j=0}^3\binom{p-1}{j}p^j\ell(u)^{p-1-j}H_j(u)\in K.
$$
全 $p^4$ 层沿 $\bar\pi^3$ 真取迹，全部额外极部/常数由权消去。新 [Weil 配对/整格笔记](notes/2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md)，提交 667e434c52cde0121f7cc14ecdccceb9892cc01e，进一步精确消去原形式周期：
$$
 \ell_m(Q_m/f)\equiv\bar\pi^m b/\bar f\pmod{p^m},
 \qquad \kappa_p\equiv\delta\bar f^{p-1}\bar\pi^{-p}T_p\pmod{p^4}.
$$
两剩余数字的 $T_p/p^2$ 与 $L_p/p^2$（$L_p=[\ell_1(u)\bmod p]\mathscr L_p/\tau\in\mathbf Q_p$）相差明确 $\mathbf Z_p$ 单位；$\sigma b=\bar\pi b$ 与 $b^p$ 分开证明。主门仍为无穷 $p$ 的 $v_{\mathfrak p}T_p<4$。六最近点证明 $T_p\ne0$，另一地方 trace 下界和复高度均已付，仍不足。

## 固定原单位与正在做的输入

R1139 [全文](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md)：本原导子 $(2)(1-\omega)(17)$ 直接给 principal 整除子，无须乘102。$U_0,U_1\in K(E)$ 各576个单极点；$U=U_0^2/U_1\in\mathbf Q(E)$ 总极度1152、864个不同极点、最大极阶2。$U(O)=1$、$U-1$ 接触恰五，两普通轴均有真范数 $\prod_{h\in E[\pi]}U(Z+h)=U(\pi Z)$。不能把总度1152当2。

R1141 [全文](results/R1141-the-sixth-centre-is-a-nontorsion-relative-unit.md)：$U(P_2+P_3)$ 是 $\mathbf Q(\sqrt[6]{17})$ 的无限阶整单位，生成两个实子域的范数一交核的有限指数（秩一无扭）；Green/Gauss 与17惯性证明齐全。小二、三中心 $U_0=U_1=U=1$；原普通第一积分可有整芽，第二 Euler 逆仍不同。固定中心 Fermat quotient 属别的 tame 权。

**R1144：有界极阶的原高接触生成元。** [全文](results/R1144-the-original-elliptic-unit-line-has-high-contact-generators-with-simple-poles.md)，提交 36c137168ce5a5808cc39dccf3cff418344467d3。互素 $a\equiv1\bmod N\mathfrak f$、$c_a=\pm1$ 满足 $\sum c_a a^j=C\delta_{j1}$（$j\le r$）；$\prod U_0([a]Z)^{c_a}$ 的接触大于 $r$，最大极阶1、总度恰 $576\sum(a^2-1)$，原角色比为单位。全批 Prouhet 给显式 $r=\lfloor(\log\log p)^{1/4}\rfloor$，$a_{\max},\deg V_r=p^{o(1)}$，$N=\lfloor(3(p-1)+1)/(r+1)\rfloor$ 的完整对数截断仍保四位，所有复嵌入的对数大小为 $o(p\log p)$。另用 BDG 正式 Th1.1、PNT 与完整碰撞计数将固定 $r$ 的支持降到至多 $r(r+1)$ 个素数；不冒称其对 $r$ 一致。根全审了两个构造、逐点最大值估计及精确驯角色取整。

**固定窗口的真同源迹已付。** [完整笔记](notes/2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md)，提交 d3a1612ca458b49e6f42ab1c0026640a4c7a41a0。$h=-y/x$ 的逆角色核将短对数压进 $K$，固定 $dD_NB_p$ 全球整；两核 Weil 和给不用原 $\kappa_p$ 的模 $p^2$ 单位校准。整个 $(m,2m)$ 有同一 CRT 核、同一 $G_m$，$B_{m,\mathfrak p}=(\operatorname{Tr}_{E[\pi]}G_m)(O)$ 真无权；所有复嵌入仍为 $o(m\log m)$。变特征域成本已消，仍欠此族的跨素数非零/降秩。**正在做：** integral 用原第一原函数 $A/B$ 的线性高度 Taylor 芽，构造仅少量固定挠点极纤的实际有理近似，继续真矩阵降秩与全部高度。单个变 $p$ 的小数值代理不足；最终非零须用 E17 实际内容，不能与同 $j=0$ 秩四的 $p^4$ 校准矛盾。

已付边界：原坏 Sha 四位矩阵有同样的无条件 $\xi_p-t_p$ 重校准；普通 CRT 小代表、只添加旧常数列不能区分。R1136 实际加权旧分母超线性。固定精确递推杀单个旧极点通道时也杀原系数，但未排保全 period 的矩阵。R1135 点深度无限素集及 Actions 47430627927 的 E39/p15289 高度反例不重做。R1132–R1134 平面/cap 全算完且仍容旧正可除余秩；无独立上界时不再添加更多 cap 当矛盾。邻题完整 $C_q$、原 Mellin、高权全群和旧其它方向保留在 open/GAPS。

专职 global_frontier 继续全局缺口、主源与邻题；horizontal_four_digits 继续原单位/$T_p$ 横向估值；integral_gluing 继续实际完整矩阵。均为 gpt-6.2-astra / ultra。子问题结束后接下一未解输入，主门前不停在阶段报告。

## 规则、同步、恢复

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；课题 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每次真实 pull 比较根/题 README，改动只读 diff 并立即执行，至少每小时一次。规则要求公式用美元分隔符；新数学计算仅公开 Actions。单条结论即推，非快进立即 pull/rebase 循环，绝不 force；不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 01:27:06 UTC，已读 2f33f2a00a4253b5d1105185a248523ea8d9815e；根/课题 README 无未读变化。
私库真实 pull：2026-12-05 00:22:01 UTC，已读 d08f10f0547aee6cca5c950c694e69acd62c62b9；根 README 无变，QUEUE 本会话已登记。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记提交 058255bfb14eab444a9486fd2eafb2accffb747a，状态本会话进行中。私库实际路径见 scratch 的 math-research-latest-pull.json，目前 math-research-recovery-20261205-0021（tree:0/depth1/root-cone）；旧 clean clone 保留。公库原生发布由 publish_rank2.py 执行并记录每个真实读点。API 成功不冒充 pull。环境重连会清空 /dev/shm，未发表稿同时存 functions.store 或 workspace；磁盘满/超时继续重试并推导。凭据只临时命令行，不写文件。01:01起私库真实 pull 两次在环境 reset/offline 中丢失会话，回执尚未更新；持续重试。01:07 API 三份 README blobs 无变、QUEUE仍本会话；01:09–01:18 原生502。01:24恢复后公库 pull 成功，私库85秒超时，继续重试。

<!-- NATIVE_PULL_READ_HISTORY -->
之前所有真实读点完整保留于 [高接触生成元前交接](HANDOFF-before-compact-generators-20261205.md)。
- 2026-12-05 01:25:35 UTC：public 6ed084aa550d550e4d4b085a58504620cf679650，两 README diff 空。
- 2026-12-05 01:27:06 UTC：public 2f33f2a00a4253b5d1105185a248523ea8d9815e，两 README diff 空。
<!-- END_NATIVE_PULL_READ_HISTORY -->

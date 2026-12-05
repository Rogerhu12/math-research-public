# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门与完整旧档

先固定一条 $E/\mathbf Q$，证明秩至少二，并对无穷多个不同素数证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。允许固定有限族后抽屉。有限样本、相对 Sha、局部深度、条件非零及更多固定 $p$ 等价判据均不完成。

[第一次积分前的完整交接](HANDOFF-before-first-primitive-20261205.md) 原样保存截至 R1144 的全部公式、来源、规则恢复与读点，并链接所有更早交接。全部未解分支仍在 [open](open.md) 与其逐字归档；[results](results.md)、[GAPS](GAPS.md) 登记已付结论，不重做。

## 同一固定源及三个真实实现

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\omega)$，在好分裂 $p=\pi\bar\pi$ 选 $\pi$ 降为 Frobenius。$g\in\mathbf Q(E)^{\mu_6}$ 是原 CLS 的 $Dg=S$、$g(O)=0$ 的 primitive，$\kappa_p=D^{p-1}g(O)$。秩二给 $p^2\mid\kappa_p$；证明任意界以上有 $p$ 使 $v_p\kappa_p<4$ 足够，仍未完成。

R1139 [全文](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md)：本原导子 $\mathfrak f=(2)(1-\omega)(17)$，$N\mathfrak f=3468$。$U_0,U_1\in K(E)$ 各576个单极点，$U_1=(U_0\circ[\omega])^{-1}$；$U=U_0^2/U_1\in\mathbf Q(E)$ 总极度1152、864个不同极点、最大极阶2。$U_i(O)=U(O)=1$，三者与一接触恰五。原规范化
$$
 A=\log U_0+\omega\log U_1=M\int_O^Zg\varpi,\qquad
 e_1d\log U=Mg\varpi,\qquad D^p\log U=M\kappa_p .
$$
$A$ 接触恰七。两普通轴均有真实单位范数 $\prod_{h\in E[\pi]}U_i(Z+h)=U_i(\pi Z)$，所有非零 $\pi$-torsion 值全球整单位。不能省总极度或引入额外102指数。

**R1142 的完整形式单层。** [全文](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md)，7cc55514311e9a5337be9878436ad3871f42ef59。$\eta^*d\log(1+X)=b\varpi$、$1+\eta(T)=\zeta_p$，真 Teich 特征 $\chi=\omega_p$：
$$
 \mathscr L_p=\sum_{a\ne0}\chi(a)^{-1}\log_p U(aT),\quad
 \mathcal M(-1)=\frac b{M\tau(\chi^{-1})}\mathscr L_p,\quad
 \mathcal M(p-1)\equiv(p-1)^2\mathcal M(-1)\pmod{p^4}.
$$
$v_p\tau=1/(p-1)$。完整 Green/Gauss、有限 Hecke $L(1)$ 及 Brumer 证明每个大普通 $p$ 的 $\mathscr L_p\ne0$；仍欠 $v_p\mathscr L_p<4+1/(p-1)$。若 $V^j=1+\mathfrak m_{K_\mathfrak p(T)}^j$，$e_\chi\log V^2=p\xi\mathbf Z_p$、$v_p\xi=1/(p-1)$；成功等价 $e_\chi U(T)\notin(e_\chi V^2)^{p^3}$。

**R1143 的全 Robert 格。** [全文](results/R1143-the-fixed-original-unit-generates-the-full-robert-eigenlattice.md)，1a368443b8989cc884e50ef6d35f898a1cd339e6：
$$
 e_\chi\overline C_0=\mathbf Z_p e_\chi U(T).
$$
$C_0$ 是 CW §3 的整个 Robert 群，比较常数恰 $\epsilon_0/2$，无未知整指数。全局微分、规范化形式幂及固定双理想 smoothing 给证明；根已直接读 CW 原 §3/(42)。原成功门为 $\operatorname{length}(e_\chi V^1/e_\chi\overline C_0)\le3$，亦即以 $V^2$ 代 $V^1$ 时长度至多2。异常素数也有恰一层之差，局部 $\mu_p$ 未被对数抹去。

**R1140 的相反 étale 单层。** [全文](results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md)，3a66891a8f495a205d0d5381d673be90e082fa12。固定 $H_j(z)=\sum_Ac_AE_1^*(A)^jE_1^*(z-A)\in\mathbf Q(E)$，$j\le3$，$H_0=g$；在 $u\in E[\bar\pi]\setminus O$ 取
$$
 \ell(u)=-pE_1^*(u)=D^2\psi_{\bar\pi}(u)/(2D\psi_{\bar\pi}(u)),\qquad
 T_p=\sum_{u\ne O}\sum_{j=0}^3\binom{p-1}{j}p^j\ell(u)^{p-1-j}H_j(u)\in K.
$$
[Weil 配对/整格笔记](notes/2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md)，667e434c52cde0121f7cc14ecdccceb9892cc01e，付
$\ell_m(Q_m/f)\equiv\bar\pi^m b/\bar f\bmod p^m$ 及
$\kappa_p\equiv\delta\bar f^{p-1}\bar\pi^{-p}T_p\bmod p^4$。
$\sigma b=\bar\pi b$ 与 $b^p$ 已分开核对。六最近点给 $T_p\ne0$，仍欠所选普通处的估值小于四。

## 新的已付高度输入

**R1144 高接触、单极点生成元。** [全文](results/R1144-the-original-elliptic-unit-line-has-high-contact-generators-with-simple-poles.md)，36c137168ce5a5808cc39dccf3cff418344467d3。互素 $a\equiv1\bmod N\mathfrak f$、$c_a=\pm1$ 满足 $\sum c_a a^j=C\delta_{j1}$（$j\le r$）。$V_r=\prod U_0([a]Z)^{c_a}$ 接触大于 $r$，最大极阶1，总度恰 $576\sum(a^2-1)$，原特征比是单位。显式 Prouhet 允许 $r=\lfloor(\log\log p)^{1/4}\rfloor$，总度 $p^{o(1)}$；保完整四位的短对数在各复嵌入对数大小为 $o(p\log p)$。BDG 正式 Th1.1 另给固定 $r$ 时至多 $r(r+1)$ 个素数支持，不冒称其对 $r$ 一致。

**R1145 原第一次积分的精确共同分母。** [全文](results/R1145-the-original-first-primitive-has-denominator-growth-36-over-35.md)，7eb62c20af3c0bbc05233cb81718c6e525ee5bc5。令 $z=17/y^2$、$B=y/x^2$、$F=A/B=\sum f_jz^j$，$d_L$ 是 $f_0,\ldots,f_L$ 的最小共同分母，则
$$
 \log d_L=\frac{36}{35}L+o(L).
$$
充分大 split $q$ 的第一次分母在 $6j+1=7q$，inert $q$ 在 $6j+1=5q$；2/3/17 潜好模型明确排除固定素数的线性损失，高幂只给 $o(L)$。根逐字核全文。可用的是此完整系数向量，不是 R1136 的 beta 加权标量；后者分母超线性，不能混同。

**固定窗口真实同源迹。** [完整笔记](notes/2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md)，d3a1612ca458b49e6f42ab1c0026640a4c7a41a0。$h=-y/x$ 的逆角色核将短对数压至 $K$，固定 $dD_NB_p$ 全球整；双核 Weil 和给不使用未知 $\kappa_p$ 的模 $p^2$ 单位校准。整个 $(m,2m)$ 的同一个 $G_m$ 给 $B_{m,\mathfrak p}=(\operatorname{Tr}_{E[\pi]}G_m)(O)$。变特征域成本已经消去；单个变 $p$ 的小代理仍不足。

## 正在继续的真实缺口

三代理在核固定扭点支撑的整 Riemann–Roch 插值、原第一积分的有理近似及真实矩阵。新候选把同窗核的极点固定，并在固定射线类下将迹写为 $p c_m+\pi A_{1,m}+\pi^2A_{2,m}+\pi^3A_{3,m}\bmod\pi^4$；必须保留独立的 $p c_m$ 项，分布首因子是 $\pi$。其完整证明与非零/高度预算尚在审查，不把“四列”当整矩阵已经降秩。逐素数 CRT 的高度可能恰吃全部整除收益，正在寻找共同形式芽与可证明的行列式因式分离。

原 $A([a]Z)$ 参数矩阵也在继续，须付 Abel 换元与整数值基的真实分母。无条件角色消失不可反复计作坏 Sha 增益。最终非零须用 E17 的实际源，不能与同 $j=0$ 秩四源的全部 $p^4$ 整除校准矛盾。

旧任意校准矩阵、有限平坦第二位误差、固定递推杀源、R1132–R1134 的全平面/cap 仍容可除余秩等边界见完整旧档。R1135 点深度与 Actions 47430627927 的 E39/p15289 高度反例不重做。完整 $C_q$、原 Mellin、高权全群及其它曲线输入均保留在 open/GAPS。专职 global_frontier 保持全局；horizontal_four_digits 和 integral_gluing 继续横向估值/实际矩阵。子问题完成即接下一输入，主门前不停在阶段报告。

## 规则和同步

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；课题 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每次真实 pull 比较根/题 README，有变只读 diff 并立即执行，至少每小时一次。数学公式用美元分隔符；新数学计算只公开 GitHub Actions。单条结论即推，非快进立即 pull/rebase 再推，绝不 force；不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 01:27:06 UTC，已读 2f33f2a00a4253b5d1105185a248523ea8d9815e；根/课题 README diff 空。
私库真实 pull：2026-12-05 01:27:51 UTC，已读 3c08bcf84725b53bcf346aee637d95f59c08942c；根 README diff 空，QUEUE 本会话状态已核。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记提交 058255bfb14eab444a9486fd2eafb2accffb747a。实际私库路径保存在 scratch/math-research-latest-pull.json，目前 math-research-recovery-20261205-0021（tree:0/depth1/root-cone）；公库发布 helper 是 publish_rank2.py。01:01起环境离线/超时未冒记成功，恢复后清理已核无存活进程的空 index.lock，01:27 两库均真实 pull 成功。01:30 再次 offline，继续 API 保存、数学论证和原生恢复重试。/dev/shm 重连会丢失，稿另存 workspace/functions.store；凭据只临时命令行，不写文件。API 成功不冒充 pull。

<!-- NATIVE_PULL_READ_HISTORY -->
此前所有公开/私库读点原样保留于 [第一次积分前交接](HANDOFF-before-first-primitive-20261205.md) 及其旧档链。
- 2026-12-05 01:27:51 UTC：private 3c08bcf84725b53bcf346aee637d95f59c08942c，根 README diff 空，QUEUE 已核。
<!-- END_NATIVE_PULL_READ_HISTORY -->

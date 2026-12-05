# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门和旧档

固定一条 $E/\mathbf Q$，证明秩至少二，并对无穷多个不同素数证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；允许先固定有限族再抽屉。有限样本、相对群、局部深度、条件非零和更多固定 $p$ 等价式均不完成。

[正权迹前的完整交接](HANDOFF-before-positive-traces-20261205.md) 逐字保存至 R1145、固定窗口三输入、所有来源和 pull 读点，连同更早旧档链。[open](open.md)、[GAPS](GAPS.md)、[results](results.md) 及其逐字档保留每个旧分支；已登记结论不重做。

## 同一固定源与已付比较

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\omega)$，$\mathfrak f=(2)(1-\omega)(17)$、$N\mathfrak f=3468$。$\varpi=dx/(2y)$，$D$ 对偶，$g\in\mathbf Q(E)^{\mu_6}$ 是原 CLS 的 $Dg=S$、$g(O)=0$ 的 primitive；$\kappa_p=D^{p-1}g(O)$。秩二给 $p^2\mid\kappa_p$；无穷大 split $p$ 有 $v_p\kappa_p<4$ 即足够，尚未证明。

[R1139](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) 的固定 $U_0,U_1$ 和 $U=U_0^2/U_1\in\mathbf Q(E)$ 与一接触五；原总极度1152不可省。
$$
 A=\log U_0+\omega\log U_1=M\int_O^Zg\varpi=e_1\log U,\qquad D^p\log U=M\kappa_p.
$$
$A$ 接触七，真单位范数与全球整性已付。

[R1142](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md) 取 $\eta^*d\log(1+X)=b\varpi$、$1+\eta(T)=\zeta_p$、$e=p-1$、真 Teich $\chi$：
$$
 \mathscr L_p=\sum_{a\ne0}\chi(a)^{-1}\log U(aT),\quad
 \mathcal M(-1)=\frac b{M\tau(\chi^{-1})}\mathscr L_p,\quad
 \mathcal M(e)\equiv e^2\mathcal M(-1)\pmod{p^4}.
$$
$v_p\tau=1/e$，$\mathcal M(e)=b^{-e}(1-\pi^p/p)\kappa_p$。全 Green/Gauss、有限 Hecke $L(1)$、Brumer 已证每个大普通 $p$ 的 $\mathscr L_p\ne0$；仍欠估值小于 $4+1/e$。

[R1143](results/R1143-the-fixed-original-unit-generates-the-full-robert-eigenlattice.md) 给完整 Robert 格 $e_\chi\overline C_0=\mathbf Z_pe_\chi U(T)$；原门为 $V^1/C_0$ 的 $\chi$ 长度至多3，$V^2$ 时至多2，异常素数也保留 $\mu_p$。R1140 的相反 étale prime-order 表达及无周期比较均在旧档；它们的非零未控制估值。

## 原窗口的精确高度

R1144 的高接触单极点生成元给每复嵌入短对数 $o(p\log p)$，完整总度与域度仍须付，证明见 results/旧档。

令 $z=17/y^2$、$B=y/x^2$、$F=A/B=\sum f_jz^j$。
[R1145](results/R1145-the-original-first-primitive-has-denominator-growth-36-over-35.md) 的完整系数共同分母满足 $\log d_L=(36/35)L+o(L)$；split/inert 首分母分别在 $6j+1=7q,5q$，固定2/3/17潜好模型成本仅对数。

**[R1146](results/R1146-the-original-branch-constant-vector-has-denominator-growth-71-over-35.md)**：令 $\eta_j=(1/6)_j/(1/2)_j$、$W_j=(2j-1)\eta_jf_j$，原 $-P_m/(1-z)$ 的常数
$$
 c_m=\frac34\sum_{j\le m}W_j,\qquad
 \log\operatorname{den}(c_0,\ldots,c_L)=\frac{71}{35}L+o(L).
$$
split 的 $3/7$、inert 的 $1+3/5$ 及3处潜好半径抵消均已证；向量分母不等于个别 $c_m\ne0$ 或净正预算。

[固定域同窗迹](notes/2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md) 消去变特征域；[固定支撑/de Rham](notes/2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md) 由整 Riemann–Roch 给同窗真实四列
$pc_m+\pi A_{1,m}+\pi^2A_{2,m}+\pi^3A_{3,m}\bmod\pi^4$，
各低系数高度 $O(m)$。首因子是 $\pi$，$pc_m$ 独立保留；sigma、权及留数配对已付，BFK 正式章节已核。

[无 CRT 完整参数式](notes/2026-12-05-crt-free-connected-angular-four-digits.md) 用同一个
$P_{m,a}=[A([a]Z)/B]_{z\le m}$ 和 $hB=-1/(1-z)$。
$\chi^{-1}$ 参数投影只留至多六个 $a^{1+\ell e}$，各迹系数估值恰 $\ell$；所有高共振的第四位合成已知 $-p(2+\mathcal H_{J-1})$ 校正，整体仍为原 $\mathcal M(e)$ 乘单位。原 $7p$ 整带和无限尾已付；本输入没有 CRT 成本，但还没有实际跨素数降秩/非零/净高度。

[两中心 beta 窗口](notes/2026-12-05-a-two-centre-rational-beta-window.md) 的 $O,H_3$ 真范数给全 split 同窗 $B_p\equiv2p\,c(P_m)\bmod p^4$，$c(z^j)=\eta_j$。人工正性可付，三位 CRT 恰抵三位收益。新增512948441251be45917b759a9886ca4a3f1d0daa证明真正 $A/w$ 的第一 $\pi$ 层极点不能消：完整系数共同分母增长超线性。勿混成 R1145 的 $A/B$。

## 正权和两个全导数：原四位的新精确入口

[正权四 tame 块](notes/2026-12-05-positive-mellin-weights-and-four-tame-blocks.md)。令 $h=e/6$、$H=w/t$、$J=t^6=z(1-z)^2/17$，$C_n=[w^n]t$。真正权坐标
$$
 W_p(t)=e^{-1}\sum_{u\in\mu_e}u^{-1}[u]_E(t)\in\mathbf Z_p[[t]],\qquad
 W_p/t=\sum_{d\ge0}C_{1+de}J^{dh}H^{1+de}.
$$
至 $z^{<4h}$ 恰四块，截断 $\widetilde W=tP_p(z)$ 保五位迹。对 $B_k=\operatorname{Tr}_\pi(D^kg\,\widetilde W^k)$、$k=1,2$，
$$
 v_\pi\kappa_p<4\quad\Longleftrightarrow\quad v_\pi(12B_1+B_2)<5.
$$
秩二及 $u_1\equiv1,u_2\equiv-2$ 消校准；反形式指数不可代到 $w(T)=0$。

[两个原导子全导数迹](notes/2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md)。取原 $g$ 在 $z$ 的约化分母 $D_0$、$d=\deg D_0>2$、$N=\lceil4h/d\rceil$，以 $D_0^NP_p$ 的前 $4h$ 项构造
$\widehat W=tQ_p/D_0^N$。它保持四块误差，极点全在原导子且 $3N+1<p$。
$$
 C_k=\operatorname{Tr}_\pi D^k(\widehat W^kg),\quad k=2,3,\qquad
 v_\pi\kappa_p<4\ \Longleftrightarrow\ v_\pi(9C_2+4C_3)<5.
$$
组合仅有原支撑 $\pi^3Z_3,\pi^4Z_4$ 两列，无常数和新增射线；误差及阶乘整性已核。移动 $C_{1+de}$ 的共同高度仍须付。

[两 Hermite 中心](notes/2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md)，已把 $C_2/(2\pi^3)$ 模 $\pi^2$ 写为 $-\operatorname{CT}_\infty(gR_2K_\rho)+\pi\chi_2\operatorname{CT}_\infty(gR_2L(1/z))$，$L=\sum(2/3)_n\xi^n/(n!(2n+1))$；$C_3/(6\pi^4)$ 是无 ray 的 $4h$ 系数。$\Psi_\pi=z^h+\pi A_\pi$ 第一 lift 与 $R_2$ 四块余式也由固定 O 中心核给出。剩下带权旧单位 Frobenius 商与实际移动块，未接到单个固定基的非 Wieferich。

## 实际非中央支撑与下一处

[原 Hecke 互反模式](notes/2026-12-05-reciprocal-original-hecke-modes.md)，证明密度一 split 素数至少有 $\gg\log p$ 个有序 $d$ 使相反 étale 轴原 Fourier 值 $F_{6d}F_{-6d}\ne0\bmod\pi$。用 $n=103$ 精确新层的真实 Gram，双极项非零来自原 $C_2\ne0$，同射线行列式和统一高度付异常集 $o(X/\log X)$。根已核全文与 CLS Theorem2.3/(24)；外部归一只用非零比例，不依赖多余精确尺度。此结果未给中央模式非零；继续真实整 Schur 和中央余式。

[真实整 Schur](notes/2026-12-05-an-integral-central-preserving-hecke-schur-complement.md)：对 $h_i=(T_{307}-1)^4g_i$ 的实际 étale Gram 作整正交投影，密度一素数上主元和原源增广行列式皆单位。原中央 Mellin 仅乘 $1+p^4\mathbf Z_p$，原四位保留；残量范数仍单位，不能说非中央全被消去。两个推前方向已分清。

[窗口 Abel 坐标](notes/2026-12-05-window-abel-coordinates-for-the-complete-ramified-test.md)：统一 $s_m=[w(t)]_{\le m}$、$H_m(s)ds=(A/w)\varpi$ 在 $m<p<2m$ 共用。$v^e=p h_p$ 由早期普通系数选定，$N_k=1+ke$、$k=4,\ldots,9$、Lagrange $\lambda_k$ 给
$
 \sum_{k=4}^9\lambda_k(p h_p)^k[s^{ke}]H_m\equiv-v^{-1}\mathscr L_p\pmod{p^4}.
$
真 tame 坐标误差 $>1/2$，六节点消前五阶；半径 $p^{-1/(8e)}$ 的第一层极部与余项已全部核。它是有理系数形式微分，不是 $E$ 上有理微分；$s^6$ 下最高下标 $3e/2$。仍欠共同矩阵分母、非零、净收益。

global_frontier 专职全局与整个 $C_q$，其余代理攻原低列及实际 Schur。旧秩四反例、任意校准、有限平坦第二位、cap 边界保留；无条件非共振消失不可重复计坏 Sha 收益。继续 open 至完成。

## 规则和同步

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。真实 pull 至少每小时；每次比较根/题 README，有变只读 diff 立即执行。新数学计算仅公开 Actions，公式美元分隔符；单条结论即推，非快进 pull/rebase 重推，绝不 force；不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 02:14:44 UTC，已读 fee00b10637bc0bdc58f4a1b7368c251ebe6017d；两 README diff 空。
私库真实 pull：2026-12-05 02:14:38 UTC，已读 6d92b79881e1139167c41b87ae3730ad08570712；根 README diff 空，QUEUE 本会话状态已核。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记058255bfb14eab444a9486fd2eafb2accffb747a。私库路径/receipt 在 scratch/math-research-latest-pull.json；publish_rank2.py 与 pull_private_rank2.py 执行真 pull。/dev/shm 重连会丢，稿保 workspace/store；API 不冒充 pull，离线继续，凭据仅命令行。

<!-- NATIVE_PULL_READ_HISTORY -->
此前读点逐字保留于正权迹前交接及旧档链。
- 2026-12-05 01:40:32 UTC：public 1b1627e1f8b22fa6154d885c98eb30de9395bb6d，两 README diff 空。
- 2026-12-05 01:53:41 UTC：private f1aa1af3265f9d327fbd77655dede9dd633677eb，根 README diff 空，QUEUE 已核。
- 2026-12-05 02:14:38 UTC：private 6d92b79881e1139167c41b87ae3730ad08570712，根 README diff 空，QUEUE 已核。
- 2026-12-05 02:14:44 UTC：public fee00b10637bc0bdc58f4a1b7368c251ebe6017d，两 README diff 空。
<!-- END_NATIVE_PULL_READ_HISTORY -->

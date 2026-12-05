# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，正在持续研究。**

## 完成门与接续

固定一条先于研究素数选择的 \(E/\mathbf Q\)，证明秩至少二，且对无穷多个不同 \(p\) 证明整个通常 \(\Sha(E/\mathbf Q)[p^\infty]\) 有限。允许固定有限族再抽屉。只有限样本、相对 Sha、局部对数、条件非零或更多固定 \(p\) 等价判据均不完成。

[至自对偶扭点公式前的完整交接](HANDOFF-before-self-dual-torsion-20261205.md) 原样保留，继续链接 [至四位矩阵前](HANDOFF-before-matrices-20261205.md)、[接手原档](HANDOFF-before-R1132-20261205.md) 及更早全部归档。全部未解入口仍在 [open](open.md) 和归档；[results](results.md)、[GAPS](GAPS.md) 持续更新，不重做已登记结论。

## 当前最具体的原始输入

**R1138：同一个原有理函数的对偶普通扭点完整和。** 对 \(E:y^2=x^3+17\)，保留 R1136 的原 primitive \(g\in\mathbf Q(E)^{\mu_6}\)，\(Dg=S,\ g(O)=0\)。选择普通分裂 \(p=\pi\bar\pi\)，其中 \(\pi\) 在所选地方降为 Frobenius。固定导子生成元 \(f\)；\(Q_m\) 生成 étale \(E[\bar\pi^m]\)。真正 Amice measure 的每个非平凡 mass 精确为
\[
 \mu(a+p^m\mathbf Z_p)=\delta\,\bar\pi^{-m}g(aQ_m/f),
 \qquad \delta\in\{1,-1\}\text{固定}.
\]
若 formal multiplicative 参数满足 \(d\log(1+T)=b\omega\)，则 \(b\) 为单位，且
\[
 D^{p-2}S(O)\equiv
 \delta\,b^{p-1}\bar\pi^{-4}
 \sum_{a\in(\mathbf Z/p^4)^\times}a^{p-1}g(aQ_4/f)\pmod{p^4}.
\]
这是真正原 CLS 第四位。无穷 \(p\) 的整个和非零模 \(p^4\) 足以完成此固定曲线，但尚未证明。几乎所有 summands 为单位、全频谱非零、有限群 normality、Frobenius eigenline、\(\mu=0\) 均不排加权总和相消。

[完整证明](results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) 已付：归一 \(J_B\) 与同源范数/Weil reciprocity；固定 \(G_*=\sum c_AJ_{-A}\)；原本原导子字符的有限 Gauss 对偶；sigma 常数恰原 \(L(E,1)=0\)；\(G_*=\pm r\,g\circ[r/f]\)；有限 Fourier 与完整模 \(p^4\) 比较。根逐式复核并打开 BK §3.1、Thm 1.17 及 CLS。提交 a628208c5b44be2547e625ce2faa1690735bd614。下一步只攻这个整个原 moment 的跨 \(p\) 约束，不能把它当已证非零。

**R1137：四个真实代数中心。** 同一 \(D^n g\)，\(6\mid n>0\)，在 \(z=0,\infty,1,1/9\) 的实际扭点值分别为原值的 \(1,-1/3,-1/2,1/6\)。由导子 \(\mathfrak f=(2)(1-\omega)(17)\) 的本原性，两个整个平移迹为零。六个双非平凡字符分量各读原值 \(1/6\)，但其 \(\mu_6\) 平均相同，整个 orbit 求和会杀原值。极点、扭线丛次数与缩放的 \(2,3\) 成本已付；单独的新中心不保证非有理 Euler primitive 的全局算术延拓。[全文](results/R1137-four-torsion-centers-carry-the-same-original-cls-value.md)，提交 4de699b9b664632b3ac4f9aa986570c1b42267f3。

**完整 \(C_q\)。** 邻题已扩大到全部好奇研究素数与整个允许级数；原平均 log-order 或分数矩无界也够。c9 的 R18 把完整 E219 原乘积精确成单轴立方，并给真正 Hilbert Eisenstein diagonal/CM Petersson 比值的首留数；仍缺该首留数非零。全局主源核验显示 unfolding 回到原 anticyclotomic L-product，不能用 Eisenstein 常数项或 Artin-adjoint DHRV 替代。

## 已关闭的简化与仍可用的证明

- R1089、R1102–R1104：原权一 \(a_p\ne0\) 当且仅当原整个 usual 主部有限，并读取完整不变因子；跨 \(p\) 非零仍欠。
- R1132–R1134：真实全平面格、整个 WC cap 和例外严格轮廓均已付。严格支一阶系数为零；即使真实可除 \(p^2\)-cap 存在也只给 \(\operatorname{cor}\operatorname{Div}(U)[p]=pH\)，仍容纳原正余秩。不可继续以更多 cap 自己作矛盾。
- R1135 给固定 Gaussian 点真正无穷 ordinary 非整除对数深度及计数；实际 MST 高度仍有未知全局分子。公开 Actions 47430627927 的 E39、p=15289 反例已成功，不需重复有限测试。
- R1136：原 \(g\log U\) 加权系数分母超线性，来自全部固定非中央 Hecke 权。仅排除该标量的线性高度，不给任意 mixed cofactor 下界。
- [四位矩阵与 CRT](notes/2026-12-05-original-four-digit-matrices-and-the-calibration-barrier.md)：真正高接触原值、四个纯 beta 块及顺序 CRT 全部完成。无条件改校准 \(\xi_p\) 为 \(\xi_p-t_p\) 亦给同一 \(P^{4s}\) 整除；通用非零/大小估计必须付 \(P^{3s}\) 系数高度。原校准特有约束仍可研究。
- [四阶扭点种子](notes/2026-12-05-four-torsion-seeds-to-four-digits.md)：显式 4-torsion 的两 seeds 均化为四个固定 algebraic/log-polynomial 系数序列，共同分母线性。完整原 functional 中代数 \(P^{p/6}\) 精确相消而旧 \(V^{-p}\) 留下；不能把 seed 控制扩成整个原值。提交 ad61ba169687de3fc0487a7fae33bb88980972c6。
- [有界放大与原递推通道](notes/2026-12-05-bounded-amplifiers-and-the-original-recurrence-channel.md)：实际 \(w=g^2/(\lambda^2+g^2)\) 的任一个新极点通道，其生成函数在旧 \(w=1\) 处保非零简单极项。固定有理系数、有限移位递推若杀该通道，必也杀 \(1/N\) 的原系数。提交 b865f18bcf74f6d7c71b36e60fb6d6f15651d511。
- [有限平坦取值](notes/2026-12-05-finite-flat-sampling-obstruction.md) 的第二位高秩误差、[形式 Hankel 比较](notes/2026-12-05-formal-log-hankel-determinants.md)、[形式塔失配](notes/2026-12-05-formal-divisible-models-and-the-tower-mismatch.md) 已完整保存。
- 四个真实高权 \(1+k(p-1)\)、k=1,2,3,4 的矩阵正在审查。把 k 外推至零可消 log，但只重现无条件 rank-two 基线零；真正目标在二次系数，仍含原 logarithm 的二次组合，不可报已突破。

专职 global_frontier 继续全局缺口、主文献与邻题；horizontal_four_digits 继续完整自对偶 moment；integral_gluing 继续全四位矩阵和原高权联系。均为 gpt-6.2-astra / ultra。

## 规则、同步和恢复

读过的规则 blob：公库根 b9484a599d60e395cafa7258690df32bca330fc2；课题 36f50420c011fb3fe8778771f7f93e56311d674e；私库根 f91824ac60d4bc6180e9920d249caacfde83f714。每次真实 pull 后比较根/课题 README，变动只读 diff 并立即执行；至少每小时尝试真实同步，失败持续恢复且继续数学。23:40 UTC API 复核三份 README 未变，QUEUE 仍是本会话，API 读取不冒充 pull。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-04 23:18:10 UTC，已读 19256690fda0cff33c36f2b246100b55db41efd8；根/课题 README 无未读变化。
私库真实 pull：2026-12-04 22:49:53 UTC，已读 dcf577170a436e58d48248c13f123dce05ebc81a；根 README 无变，QUEUE 本会话已登记。
<!-- END_NATIVE_RECEIPTS -->

私库 QUEUE 登记提交 058255bfb14eab444a9486fd2eafb2accffb747a。原研究仅写公库，不改根 LOG。23:25 前后执行环境转离线，随后多次真实命令被 exec-server 502 拒绝，尚未生成新的 native receipt；继续小文本 API 顺推，环境恢复后立即补 pull。未提交本地 seed 写入是否发生须先检查，不能盲目覆盖。code-mode store 两次重置，完整已付结论均已推远端。凭据只临时命令行；所有新数学计算只能公开 Actions。逐条结论独立提交，非快进按新 HEAD 重建/重试，从不 force。

# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成。** 仍需一条固定秩至少二的有理椭圆曲线，在无穷多个不同素数处有整个通常 Sha 主部有限。

此前完整交接与每次实际拉取回执逐字保存在 [2026-12-08-handoff-before-R1540-supplement-9228019278cb.md](notes/2026-12-08-handoff-before-R1540-supplement-9228019278cb.md)；沿其归档链读取更早记录。并读 [open](open.md)、[GAPS](GAPS.md) 与 [结果索引](results.md)。

固定曲线 $D:y^2=x^3-648$ 的整个通常 Sha 在 $5,7,11,13$ 的主部已证有限，$D':y^2=x^3-200$ 的 $7,11,13$ 主部亦已证有限；$C:y^2=x^3+225$ 的整个通常 $89$ 主部为零（R1516）。最新已证构造与尚缺的横向非零命题见上述完整交接归档、open、GAPS 和下列本次登记；有限素数及等价判据均未达完成标准。

终端中断时按根规矩保存小文本完整源稿；可用时使用原生部分克隆与正常推送。此前各次恢复、当前工作树和实际同步回执均保存在上述交接归档，后续拉取逐次记在下方。

## 本次继续登记

### R1540补证：原二阶与三阶系数的两个完整概形迹

在原 $E[\bar\pi]\setminus\{O\}$ 的秩 $p-1$ 整 étale 代数上，$K_p=J_{p+1}$ 为单位且 $W_p=(K_p^{p-1}/a_p-1)/p$ 真整。用同一旧除子的四个固定有理函数 $F_s$，原二、三系数模 $p$ 恰由完整迹 $T_j=\operatorname{Tr}\sum_{s\le j}\binom js(-W_p)^{j-s}F_s/K_p^s$ 读取。证明从真正 $p^2$ 层和完整 Teich 轨出发，原 Fermat 商被准确吸收到同一个 $W_p$，全部旧标与低矩都保留。$T_2=T_3=0$ 仅等价 $C_p\in(p,X^4)$，不等价特征零四阶消失；尚待无穷研究素数处至少一迹非零。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:18:40 UTC，Actions run 48322229594 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **9228019278cb2979c9e09815f2545d68ade911f5**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1540补证：线性次数 CM 返回核与真实 Frobenius 差

取 $k=90$ 或 $180$ 使 $\alpha=1+k\bar\pi$ 为单位，原 $K_p/(p+1)$ 在整个目标核和全部旧点上等于 $H=\bar\pi J_\alpha/(k\alpha)=-pZ$，而 $N\alpha=O(p)$。四个原函数满足特征零完整迹递推；乘入 $H^{p-1}/a_p$ 后消掉零除子，原两个迹只剩同一 $E[\alpha]$ 的完整留数，旧极点项准确模 $p$ 消失。$\Phi_\pi=J_\pi/p$ 真整且其约化是 $x\nu$ 的唯一奇 primitive，已给有限递推式。真实 $W_H$ 的 Frobenius 差式保留下一 Witt 位；低阶递推本身未求出含高幂及 $p^{-j}$ 的完整留数，也未证明跨素数非零。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:18:43 UTC，Actions run 48322229594 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ab3a060d6ee364cf9e50b0f160b88055ce48c8a6**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1540补证：原完整迹的两位 Frobenius 与六次商系数式

将全部原旧标经固定 $r^6=900$ 搬到 $Y^2=X^3+1/4$，明确保留 $\sigma(r)/r$ 的半线性、原 CM 素元的六次单位差及 $W$ 的共同常数。以极阶 $p$ 和 $2p-1$ 的唯一奇 primitive 求出 $\Phi=J_\pi/p\bmod p^2$；实际 $X\circ[\pi]=X^p+pP(X)$ 的唯一可能 $X^p$ 修正由二挠取值给出，$c=1/4$ 时 harmonic 项与固定 Fermat 商准确相消。真正 étale 核由 $[a]P=\varphi P$ 的两条坐标等式保留；商 $S=X^3$ 秩为 $(p-1)/6$，原每个完整迹为 $6[S^{b-1}](f_jD'_b\bmod D_b)$。仍须证明这些完整系数在无穷研究素数上不同时为零。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:25:53 UTC，Actions run 48323690911 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **08ddb6ef9f829fd3f8d535ac89334aa71573cddf**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1541补证：固定权四消失与原相对类群的字符位移

$\alpha^2/\bar\alpha=\alpha^3/\chi_{\rm cyc}$ 的原纯三次 twist 被立方消掉；对应固定 $\eta(3z)^8$ 的正中央值。Kato 14.2(2) 的整离散 Selmer 消失经真正 old/p 局部下降，在所有层排掉相对类群中的反槽。剩余 $\alpha\times\alpha$ 是 $x\wedge y$，wild 不半单误差由真实 $c:G_n\to S_n$ 读取，并必给原 strict $x$ 的双数字符提升。纯 anti 位移的阶由原 MW 高度统一控制；$c=0$ 的真 Heisenberg 方向仍保留，其有界性等价原通常主部有限。[完整证明](results/R1541-the-marked-heisenberg-layer-forced-by-an-infinite-usual-primary-group.md)。

实际同步：2026-12-09 14:25:56 UTC，Actions run 48323690911 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **61f64081be0b37ada2ea814ea913f51d25f844e9**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1541补证：零字符位移部分的准确紧支撑 cup 方程

先用 residual 消失与 wild 群环 Nakayama 杀掉基底类群的整个所需 tame 块，再用真交换子 transgression、Ext 的 tame 消失及全部局部 strict 条件证明 $\ker c\simeq\ker(\partial_x:M_n\to S_n)/S_nx$。因此长度恰为 $\ell M_n-n-\ell\operatorname{im}\partial_x$，最后一项至多 $n$。这是一条准确的单行 cup 方程；若原 strict rank 为 $1+b\ge3$，它仍留下至少 $b-1$ 个真方向，不能靠已知 MW 高度或高阶提升障碍把它们排除。继续求独立的跨研究素数上界。[完整证明](results/R1541-the-marked-heisenberg-layer-forced-by-an-infinite-usual-primary-group.md)。

实际同步：2026-12-09 14:25:59 UTC，Actions run 48323690911 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **ecb878c7dbe2f7a834c62e3b043345f9fa714638**；相对前次已读提交，根 README 与本课题 README diff 均为空。

### R1540补证：有限 sigma 截断给出的原两系数完整式

用同一固定模型的超几何积分 $V$、zeta 系数 $U$ 与 $B=\sigma(z(u))/u$，严格恒等式 $t^bD_b(t^{-1})=gB(\beta^6tg^6)B(t)^{-p}$ 计算秩 $b=(p-1)/6$ 的真实 étale 除子多项式。全部两位只需固定级数前 $b$ 项及 $\beta\bmod p^3$，唯一潜在 $p$ 分母由 $(1-\beta^{p-1})/p$ 支付。非零核上 $H=-pZ=D^2\psi_\beta/(2D\psi_\beta)=X^2Y(3D_b''/D_b'+(7S+4c)/(2S(S+c)))$；原两迹遂仅含 $D_b$、其两导数及四个固定旧 $R_s$。除以 $p$ 之前按两位多项式取余，保留全部 carry。还没有证明该完整系数跨研究素数非零。[完整证明](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)。

实际同步：2026-12-09 14:34:38 UTC，Actions run 48325483459 在部分克隆中实际执行 git pull --rebase origin main；本次已读 origin/main **7acc4e6057355405fa8f9422b4b87c48c516c5a4**；相对前次已读提交，根 README 与本课题 README diff 均为空。

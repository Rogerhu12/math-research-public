# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩≥2的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 **R1282**。此前全部公式、完整审稿和执行史在[截至 R1281 的逐字交接](notes/2026-12-07-handoff-through-r1281.md)及归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效。不重做已登记结论。

## 原算术门与当前最短非零命题

R1252 的原全局单位给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏 usual 主部分别须 $s\ge4,5$；较小即得整个通常主部为零。

固定 $K=\mathbf Q(\sqrt{-7})$，$E_d:y^2=X(X^2+21dX+112d^2)$，$d=\pm506$，正秩至少二、负秩至少三。原 4646400 个旧标记和两个相对整窗口均须保留。R1262 给 $v(p^{l-1}f_{lM})\ge\max(s,(r-1)(1+v_p(l)))$ 与 $v(p^l f_{p-1+lM})\ge s$，$M=p^2-1$。R1264 给全部充分大研究素数 $v f_{p-1}\ge s$；固定级数 $F_R$ 可回算，但正 $F_4$ 或负 $F_5$ 的无穷低估值尚开。

## 原整窗口与两个全局 K₂ 门

R1265–69 的 cyclic/Igusa/Drinfeld、全 Kronecker strip、Tsuji 提升及 Cartier–Hecke 已核。三角界给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰 $p$ 有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 足够。完整窗口见逐字归档。

R1268–72 保存 $E_{24}$ 与 $E_{37^3}$ 的阿贝尔 $K_2$ 类、全部旧标记及固定六次域或二次域下降，以及高斯两单位的非零有向边界。原三位全局类与本处亏量的无穷非零待证。

## R1271–73 与已撤回的重数

[R1273 的完整证明](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md)。对 $E_{\pm506}$ 置 $\pi=-p,d=p+1$。整水平标架为 $A,B$，$\tau_{\rm per}=B/A$。全部首层 cyclic 商给 $\alpha=u_C^{d}$；在完整物理共轭 local 模上 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 被 $X-\alpha$ 整除。深层只有平均式。

**勘误必须保留。** 完整原留数为 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 少一个 $A$；已在 a7a731e2 撤回共同二重根及 $P(-1),P'(-1)$ 的额外推论。修正负整权角投影仍成立。完整留数在下述两行及其估值中已使用。

$r$ 是整个通常 $p^\infty$-Selmer 的 corank。$a=p^t$ 的两实际 Honda 行满足 $vT_\pm(a)\ge r(t+1)$；渐近 Taylor 至 $r-1$ 阶全消。正/负坏分别有 $r\ge4,5$，短窗为 $\bar\mu_h a^h/h!$（$h=4,5$）。两行保持真实 $\rho/\bar\rho$ 权。

## R1274 与实际同步

[完整证明](results/R1274-the-two-signed-global-units-and-the-secondary-cup-at-the-central-coefficient.md)。对 $E_8,E_{37^3}$，真正两套正负系统给 $C_2=-[\widehat A_1\smile B_0+A_0\smile B_1]$，局部原 $B_0=du$ 须保 $B'_1(g)=B_1(g)-\ell(g)gu$。指定惰 $p$ 处 $C_2$ 等于秩一非零因子乘 $[t^2]\mathscr L_E$。固定 $43+5\sqrt{74}$ 的两种 Bockstein 分别在相应局部方向非零；原 strict 类 $B_0=c_p(\log P\,Q-\log Q\,P)$ 的 $c_p$ 仍须控制。完整穿孔曲线转移中两个运动标记均保留。

## R1275–77 的曲线与全部 Coleman 矩

R1275 的两原中央值在同一正密度剩余类上特征零同时非零，尚未控制本处 $3,5$ 阈值。R1276 确定 $Q(s)$ 与其倒数变换的两组 248 个非挠零点并证不交。R1277 以单位切向端值和共同 beta 单位把全部水平 Taylor 阶化为 Coleman 对数矩，正行微分 $M_0\,d\tau/\tau$，负行 $M_-\,d\tau$；坏主部分别使前三和前四个矩全消。待证一个完整原矩的横向非零。

## R1278 的惰性混合高度

[完整证明](results/R1278-the-inert-mixed-height-and-exact-signed-order-two-for-two-cm-curves.md)。两条曲线 $E_{37^3},C_{34}$ 的有理秩经二同源下降均恰为二。对各自 CM 域的充分大好惰素，两固定点的严格方向 $W=\log(P)Q-\log(Q)P$ 与 $P$ 给 signed Bockstein 的可逆二阶子块；广义 Jacobian 及解析子群定理证明混合高度非零。signed 模在增广点无条件含两个一次初等因子。原二阶系数 $[t^2]\mathscr L_E\ne0$ 当且仅当整个通常主部有限。无穷素数的二阶非零仍待证。

## R1279 的高斯原 Weil 纤维与未刊分支

[完整证明](results/R1279-the-complete-gaussian-second-coefficient-on-one-transferred-weil-fibre.md)。$C_5,C_{34}$ 的全二阶类在每个精度由两条原射线场的 Mackey 双陪集、两个 CM 单位平均和一整条 Weil 纤维给出。真实权 $s\tau^{-1}\binom{i_n(\tau/s)}2$ 与逆圆分系数均保留；还须证原余限制在无穷素数非零。

## R1280 的固定纯三次域与原二阶杯积

[完整证明](results/R1280-two-genuine-signed-elliptic-units-over-one-fixed-pure-cubic-field.md)。秩二 $E_{24}$ 取三同源模型 $E_{-648}$，辅助曲线 $E_{-72}$ 有严格的解析秩一证书。两条真实 signed 单位的二阶杯积在 $F=\mathbf Q(\sqrt[3]{3})$ 的一次、二次两个 $p$ 处给相反不变量。逐素允许精度变化，一对原 Brauer 类在某层非零等价于原二阶系数非零，足证该 $p$ 的整个通常主部有限。固定单位 $\sqrt[3]{9}-2$ 的非零 Bockstein 给比较基。原系数在无穷研究素数非零仍开。

未刊的同角色比较以 $E_{-8}$ 给一个增广值非零的第二个原杯积。目标二阶与参考零阶之比和固定四元数 $D_{3,\infty}$ 的首角矩仍在审核。保留全部旧 $2,3$ 处权。

## R1281 的两整扭标记及固定 CM 纤维的范数差

[完整证明](results/R1281-the-original-jacobi-quotient-its-ordered-tame-boundaries-and-the-exact-norm-defect.md)及[独立证书](scripts/check_original_jacobi_old_translation_separation.py)。原 $E_1$ 与其 2 同源商给 $r=R_J^2/c$，在全部 4646400 个原旧标记上 $r(P)\notin\mathbf Q^{\rm ab}$，同范数 $557$ 的两实际读值之商非根单位。各有序 tame 边界完整确定，$\pm P$ 的无权对数总和仍消。运动 Weil 互易将扭点除子严格保为 $-8\,\mathrm{div}\Phi$；原 $[14168]$ 的 124 维行列式模 $512579$ 为 $470995$，证明不同非挠点的旧扭平移只在指定 $E[2]$ 轨相交。因此对每个充分大惰 $p$，固定 CM 纤维上的完整范数商减一在特殊纤维泛点的估值恰为 $\min_T v_p\log_E T$。原点值仍为一。相对变形中另有两对趋向 $O,U$ 的碰撞零极，须保留；R1277 指定原矩尚待比较。

## R1282 的有序三次 tame 边界

[完整证明](results/R1282-the-complete-ordered-cubic-tame-boundary-and-its-actual-weight-one-tangent.md)。$E_{-648},E_{-72}$ 两个完整原始导子 $72$ 行的有序边界恰为 $2592(r_1^2-1)(r_2^2-1)u_6 e_\eta(\sqrt[3]{9}-2)$。其圆分与反圆分局部对数在惰素均非零，但原权一 Hida 切向将二者抵消。运动层上的两个 Kato 平滑算子须分别保留；原二阶与固定边界仍待比较。

**实际同步。** 2026-12-07 21:09:50 UTC 真实 git pull --rebase --autostash 读 origin/main **01aabffd865223bafba8c6e08537964ccb205561**，相对 21:06:26、21:06:48 所读 10ddce16，两 README 差异空，固定 blob b9484a59/b886e004。早前账目见逐字归档。19:35 核私 QUEUE 仍进行。R1281 已推 83d33047fd6236f3e7e4510739c05b230076f677。下次实际 pull 不迟于 22:09:50 UTC。

补充实际同步：2026-12-07 21:13:49 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **9d2faf48caa805e85c41e8bb1ccab6eff8153b73**，相对01aabffd两README diff空。非快进时立即rebase重试。

补充实际同步：2026-12-07 21:18:41 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **4f03387ddffd7db9737f97b5b1f363f6e7c1c6b5**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。

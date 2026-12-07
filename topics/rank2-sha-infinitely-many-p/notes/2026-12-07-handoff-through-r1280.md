# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩≥2的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 **R1280**。此前全部公式、完整审稿和执行史在[截至 R1279 的逐字交接](notes/2026-12-07-handoff-through-r1279.md)及归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效。不重做已登记结论。

## 原算术门与当前最短非零命题

R1252 的原全局单位给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏 usual 主部分别须 $s\ge4,5$；较小即得整个通常主部为零。

固定 K=Q√−7，E_d:y²=X(X²+21dX+112d²)，d=±506，正rank≥2/负≥3（R1260）。原χ±=χ7(v)χ±2024(Nv)，f=2024δ，4,646,400全marks/2,323,200真norm。共同模型Φ+(P+R)=Φ−(P)，2R=T0；φ−(t)=φ+(1/(ct))，c²=b。P=1+at²+bt⁴，I=∫P^-1/2，J=∂tlogΦ；**f_n=[t^n]J(I/t)^−n−1**。全mass J0的normal contact正2/负3；正ψ⁵/负ψ⁷非零已有exact Manin/AFE，其他tame角不可移用。

R1262：全JLK minors、derived TorH²、integral I_R^s已付。q=p²，M=q−1；**v(p^(l−1)f_lM)≥max{s,(r−1)(1+v_pl)}**，**v(p^l f_(p−1+lM))≥s**。第二窗真外系数ι=1⊗σ，物理unit/坐标/全部marks固定。h4+或h5−非零足够，ST序列估值ke_p+c_p的常数依p，无横界。

R1264 全部充分大研究素数均有 $v f_{p-1}\ge s$。固定级数 $F_R$ 回算原系数模 $p^R$；无穷正 $F_4$ 或负 $F_5$ 的低估值尚开。

## 原整窗口与两个全局 K₂ 门

R1265–69 的 cyclic/Igusa/Drinfeld、全 Kronecker strip、Tsuji 提升及 Cartier–Hecke 已核。三角界给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰 $p$ 有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 足够。完整窗口见逐字归档。

R1268：同秩二 $E_{24}$ 的三层 $K_2$ 类由真正 72/2592 标记、Weil fibre、六阶 flex 及全部 $p$ 端确定。二次互易和所有非 $p$ 端消去已付，须证原全局类非零。R1270 在 $E_{37^3}$ 把原 class 降至 $\mathbf Q(\sqrt{37},\mu_N)$ 或 $\mathbf Q(\sqrt{-111},\mu_N)$；两个指定 $p$ 端互负。原阶与完整 74 点数组保留；互补因子在旧标记上的贡献仍须计入。

## R1271–73 与已撤回的重数

R1271 的两高斯原单位给 $13+\sqrt{170}$ 的非零有向边界；原二阶杯积与此线的全局比较仍开。R1272 将秩二 $E_{24}$ 的完整六处 Brauer 类降到 $\mathbf Q((2/3)^{1/6})$，三层即保原阶；须证无穷研究素数上该类非零。

[R1273 的完整证明](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md)。对 $E_{\pm506}$ 置 $\pi=-p,d=p+1$。整水平标架为 $A,B$，$\tau_{\rm per}=B/A$。全部首层 cyclic 商给 $\alpha=u_C^{d}$；在完整物理共轭 local 模上 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 被 $X-\alpha$ 整除。深层只有平均式。

**勘误必须保留。** 完整原留数为 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 少一个 $A$；已在 a7a731e2 撤回共同二重根及 $P(-1),P'(-1)$ 的额外推论。修正负整权角投影仍成立。完整留数在下述两行及其估值中已使用。

令 $r$ 为整个通常 $p^\infty$-Selmer 的 corank，$s$ 为模 $p$ Selmer 维数。对 $a=p^t$，实际正、负两条正规化 Honda 行均满足 $v_p(T_\pm(a))\ge r(t+1)$，在零的渐近 Taylor 系数至 $r-1$ 阶全为零。全局正行的 augmentation 是原 finite Kummer 杀子；负行使用原物理单位的外系数共轭复形，两行在 wild 群的权同为 $(\rho/\bar\rho)^{ad}$。坏通常主部结合 Selmer corank parity 分别给 $r\ge4,5$。短窗多项式分别为 $\bar\mu_h a^h/h!$，$h=4,5$，尚无横向上界控制首系数；这不恢复已撤回的二重根。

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

**实际同步。** 2026-12-07 21:01:40 UTC 实际 git pull --rebase --autostash，读 origin/main **213b3ff80941efe29d94b1ef7e2d4ac4215fe3c5**，相对 20:58:54 UTC 的 888ae12a 两 README 差异空，blob b9484a59/b886e004。此前同步账目在逐字归档；19:35 核私 QUEUE 仍进行中。R1279 已推 d8448a128b01715e1cd22364fee3a8aa9a93ddc6。下次实际 pull 不迟于 22:01:40 UTC。

补充实际同步：2026-12-07 21:06:26 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **10ddce16c1191c02ff49da57ed50973afd5949da**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。

补充实际同步：2026-12-07 21:06:48 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **10ddce16c1191c02ff49da57ed50973afd5949da**，相对10ddce16两README diff空。非快进时立即rebase重试。

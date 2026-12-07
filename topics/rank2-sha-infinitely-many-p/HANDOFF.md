# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩≥2的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 **R1278**。此前全部公式、完整审稿和执行史在[截至 R1277 的逐字交接](notes/2026-12-07-handoff-through-r1277.md)及归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效。不重做已登记结论。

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

## R1275–76 的中央平方与固定除子

两真实中央值是常数乘有理平方，并在同一正密度惰素剩余类上特征零同时非零；本处估值 $3,5$ 的阈值仍开。R1276 在 $Y^2=s(s^2-42s-7)$ 上确定原 $Q(s)$ 和倒数变换。Miller gcd、124 个剩余次数的群阶与 Montgomery 梯证明两组 248 个非挠零点不交。两窗保留不同分母、$-p\log H$ 补偿以及正一、负二的 Bol 接触阶。

## R1277 的全部 Coleman 对数矩

[完整证明](results/R1277-the-honda-corank-rows-as-complete-systems-of-coleman-logarithmic-moments.md)。$\tau=B/A$、$\alpha=u_C^{p+1}$。对正确 tame 投影 $M_0=Am^0,M_-=Am^-$，从原点到首壳取 $\log^k(\tau^{p+1}/\alpha)$ 对数矩，正行乘 $M_0\,d\tau/\tau$、负行乘 $M_-\,d\tau$。在 $t=u^{p+1}/\alpha$ 上固定 0、1 的单位切向，以逐阶 Coleman 原函数取端值；其二项式积分递推给一共同形式单位。两实际 $T_\pm(a)$ 的全部有限 Taylor 阶分别为这些矩的指数生成函数乘已明非零因子及 $a$。坏 usual 主部须正行 $k=0,1,2$ 或负行 $k=0,1,2,3$ 在特征零全消。原 Jacobi heat 对角的代数/Honda 换帧已付。还需把其中一个完整矩的非零接到固定算术输入。

## R1278 的惰性混合高度

[完整证明](results/R1278-the-inert-mixed-height-and-exact-signed-order-two-for-two-cm-curves.md)。两条曲线 $E_{37^3},C_{34}$ 的有理秩经二同源下降均恰为二。对各自 CM 域的充分大好惰素，两固定点的严格方向 $W=\log(P)Q-\log(Q)P$ 与 $P$ 给 signed Bockstein 的可逆二阶子块；广义 Jacobian 及解析子群定理证明混合高度非零。signed 模在增广点无条件含两个一次初等因子。原二阶系数 $[t^2]\mathscr L_E\ne0$ 当且仅当整个通常主部有限。无穷素数的二阶非零仍待证。

**实际同步。** 2026-12-07 20:55:08 UTC 重新部分克隆并实际执行 git pull --rebase；20:55:48 UTC 推送前实际执行 git pull --rebase --autostash。两次均已读 origin/main **c9da022a279db7e4351136f3bfde0825bd04bd40**，两份 README 相对固定 blob b9484a59/b886e004 均无差异。20:42:03 UTC 的实际 pull 读取 c92ff22ff120e5e739488120d83f212f72c76aef。更早的 SHA 和逐次执行记录在截至 R1277 的逐字归档链。19:35 已核私 QUEUE 正在进行。R1277 已推 141f2b11d697de9885ce47954498a3787c79072d。下次实际 pull 不迟于 21:55:48 UTC。

补充实际同步：2026-12-07 20:58:54 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **888ae12a875cc193412d30367585e95a203b01c0**，相对c9da022a两README diff空。非快进时立即rebase重试。

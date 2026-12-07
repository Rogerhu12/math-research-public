# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

**主目标未完成，持续研究。** 固定秩≥2的一条曲线或有限族，证明无穷不同研究素数的整个通常 Sha 主部有限。最新正式 **R1277**。此前全部公式、完整审稿和执行史在[截至 R1276 的逐字交接](notes/2026-12-07-handoff-through-r1276.md)及归档链；[open](open.md)、[GAPS](GAPS.md)、[results](results.md)继续有效。不重做已登记结论。

## 原算术门与当前最短非零命题

R1252 的原全局单位给 $s\le\min(v_p y,1+v_p\beta)$，$\beta=(x-(1+p)y)/p^2$。正、负坏 usual 主部分别须 $s\ge4,5$；较小即得整个通常主部为零。

固定 K=Q√−7，E_d:y²=X(X²+21dX+112d²)，d=±506，正rank≥2/负≥3（R1260）。原χ±=χ7(v)χ±2024(Nv)，f=2024δ，4,646,400全marks/2,323,200真norm。共同模型Φ+(P+R)=Φ−(P)，2R=T0；φ−(t)=φ+(1/(ct))，c²=b。P=1+at²+bt⁴，I=∫P^-1/2，J=∂tlogΦ；**f_n=[t^n]J(I/t)^−n−1**。全mass J0的normal contact正2/负3；正ψ⁵/负ψ⁷非零已有exact Manin/AFE，其他tame角不可移用。

R1262：全JLK minors、derived TorH²、integral I_R^s已付。q=p²，M=q−1；**v(p^(l−1)f_lM)≥max{s,(r−1)(1+v_pl)}**，**v(p^l f_(p−1+lM))≥s**。第二窗真外系数ι=1⊗σ，物理unit/坐标/全部marks固定。h4+或h5−非零足够，ST序列估值ke_p+c_p的常数依p，无横界。

R1264 全部充分大研究素数均有 $v f_{p-1}\ge s$。固定级数 $F_R$ 回算原系数模 $p^R$；无穷正 $F_4$ 或负 $F_5$ 的低估值尚开。

## R1265–69 的原整窗口

R1265–67 的 cyclic/Igusa/Drinfeld、四 branch primitive、全 $k$ Kronecker strip 与 heat 均已核。二次端 $D^2A=A_0,D^2B=B_0$ 全补偿。R1266 的 Tsuji 普遍提升给 $v(m!\,\mathrm{GM}^j f_m)\ge s$，$m=l(p-1)$、$j=l-1,l$。别的固定 motive 的 Selmer 维数不可代替原 $s$。R1269 全 local Cartier–Hecke 与周期分母三角最终给 $v m_{j(p+1)}\ge s-j$、$v m_{j(p+1)-1}\ge s-j+1$。无穷惰 $p$ 有正 $m_{p+1}\notin p^3$ 或负 $m_p\notin p^5$ 足够；其余 parity 的中央值恒零。

## E24 和 E37³ 的全局 K₂ 门

R1268：同秩二 $E_{24}$ 的三层 $K_2$ 类由真正 72/2592 标记、Weil fibre、六阶 flex 及全部 $p$ 端确定。二次互易和所有非 $p$ 端消去已付，须证原全局类非零。R1270 在 $E_{37^3}$ 把原 class 降至 $\mathbf Q(\sqrt{37},\mu_N)$ 或 $\mathbf Q(\sqrt{-111},\mu_N)$；两个指定 $p$ 端互负。原阶与完整 74 点数组保留；互补因子在旧标记上的贡献仍须计入。

## R1271–73 与已撤回的重数

R1271 的两高斯原单位给 $13+\sqrt{170}$ 的非零有向边界；原二阶杯积与此线的全局比较仍开。R1272 将秩二 $E_{24}$ 的完整六处 Brauer 类降到 $\mathbf Q((2/3)^{1/6})$，三层即保原阶；须证无穷研究素数上该类非零。

[R1273 的完整证明](results/R1273-the-exact-honda-first-shell-and-true-selmer-corank-in-both-native-rows.md)。对 $E_{\pm506}$ 置 $\pi=-p,d=p+1$。整水平标架为 $A,B$，$\tau_{\rm per}=B/A$。全部首层 cyclic 商给 $\alpha=u_C^{d}$；在完整物理共轭 local 模上 $b_v(X)=\sum_{a\ge1}m_{ad-1,v}X^{a-1}$ 被 $X-\alpha$ 整除。深层只有平均式。

**勘误必须保留。** 完整原留数为 $\operatorname{Res}m A^n(AB'-A'B)/B^{n+1}\,du$。55df1bac 少一个 $A$；已在 a7a731e2 撤回共同二重根及 $P(-1),P'(-1)$ 的额外推论。修正负整权角投影仍成立。完整留数在下述两行及其估值中已使用。

令 $r$ 为整个通常 $p^\infty$-Selmer 的 corank，$s$ 为模 $p$ Selmer 维数。对 $a=p^t$，实际正、负两条正规化 Honda 行均满足 $v_p(T_\pm(a))\ge r(t+1)$，在零的渐近 Taylor 系数至 $r-1$ 阶全为零。全局正行的 augmentation 是原 finite Kummer 杀子；负行使用原物理单位的外系数共轭复形，两行在 wild 群的权同为 $(\rho/\bar\rho)^{ad}$。坏通常主部结合 Selmer corank parity 分别给 $r\ge4,5$。短窗多项式分别为 $\bar\mu_h a^h/h!$，$h=4,5$，尚无横向上界控制首系数；这不恢复已撤回的二重根。

## R1274 与实际同步

[完整证明](results/R1274-the-two-signed-global-units-and-the-secondary-cup-at-the-central-coefficient.md)。对 $E_8,E_{37^3}$，真正两套正负系统给 $C_2=-[\widehat A_1\smile B_0+A_0\smile B_1]$，局部原 $B_0=du$ 须保 $B'_1(g)=B_1(g)-\ell(g)gu$。指定惰 $p$ 处 $C_2$ 等于秩一非零因子乘 $[t^2]\mathscr L_E$。固定 $43+5\sqrt{74}$ 的两种 Bockstein 分别在相应局部方向非零；原 strict 类 $B_0=c_p(\log P\,Q-\log Q\,P)$ 的 $c_p$ 仍须控制。完整穿孔曲线转移中两个运动标记均保留。

## R1275 与研究素数上的估值

[完整证明](results/R1275-the-two-original-rational-square-rows-and-their-simultaneous-characteristic-zero-nonvanishing.md)。固定 $E_{506},E_{-506}$ 的两条正号中央行经 RVY、Fricke 及 CM 下降，给 $n!\mathcal R_n=c e^j h_j^2$，$h_j\in\mathbf Q$。校正后短窗为 $Q_+=\sum\binom aj\bar\mu_j$ 与 $Q_-=a\sum\binom{a-1}j\bar\mu_j$，两者都是标量乘平方。负窗只用一重因子。经两个独立辅助 ordinary 素数，在同一正密度研究素数剩余类上，$m_{p+1,+}$ 与 $m_{p,-}$ 在特征零同时非零；尚须对无穷研究素数证其中之一的本处估值小于 $3,5$ 对应阈值。继续两原 Jacobi 标记、固定除子及整 Coleman 矩比较。

## R1276 的原 Jacobi 除子与本处缺口

[完整证明](results/R1276-the-reciprocal-original-jacobi-sections-and-all-their-nontorsion-zeros.md)及[算术证书](scripts/check_original_jacobi_124_and_its_torsion_support.py)。在 $Y^2=s(s^2-42s-7)$ 上原两标记精确由 $Q(s)$ 及 $s^{124}Q(-7/s)/Q(0)$ 给出。全有限 theta 系数保持 $11,23$ 两个互素 CM 固有方向和 dyadic 相位。固定辅助素 $512579$ 的 Miller 算法给两个真多项式互素且各自无重根。reduced Cartan 限制固定点的潜在挠素因子至 $249$，124 个剩余次数群阶与一次 Montgomery 梯排掉全部挠点。正除子是 $2[O]+3[U]$ 加 248 个不同非挠点；负除子作 $U$ 平移，两族非挠点互不相交。原两条 study-$p$ 读数含不同 $H$、不同截断与 $-p\log H$ 修正。模 $p$ 原 Bol 形式在同一 CM 标记的接触阶正一、负二；尚无跨素估值界。

## R1277 的全部 Coleman 对数矩

[完整证明](results/R1277-the-honda-corank-rows-as-complete-systems-of-coleman-logarithmic-moments.md)。$\tau=B/A$、$\alpha=u_C^{p+1}$。对正确 tame 投影 $M_0=Am^0,M_-=Am^-$，从原点到首壳取 $\log^k(\tau^{p+1}/\alpha)$ 对数矩，正行乘 $M_0\,d\tau/\tau$、负行乘 $M_-\,d\tau$。在 $t=u^{p+1}/\alpha$ 上固定 0、1 的单位切向，以逐阶 Coleman 原函数取端值；其二项式积分递推给一共同形式单位。两实际 $T_\pm(a)$ 的全部有限 Taylor 阶分别为这些矩的指数生成函数乘已明非零因子及 $a$。坏 usual 主部须正行 $k=0,1,2$ 或负行 $k=0,1,2,3$ 在特征零全消。原 Jacobi heat 对角的代数/Honda 换帧已付。还需把其中一个完整矩的非零接到固定算术输入。

**实际同步。** 2026-12-07 20:42:03 UTC 已实际 git pull --rebase --autostash 并读取 origin/main **c92ff22ff120e5e739488120d83f212f72c76aef**。两份 README 相对 32bbf0c3 差异均空；固定 blob 为 b9484a59、b886e004。逐次 20:08:36、20:25:19、20:26:26、20:38:52、20:41:46、20:41:54、20:42:03 的七次真实 pull 与完整 SHA 均逐字保存在截至 R1276 归档。19:35 已核私 QUEUE 为进行中。R1276 两次非快进后实际第三次推为 9cfb1896。下次实际 pull 不迟于 21:42:03 UTC。

补充实际同步：2026-12-07 20:55:08 UTC 执行器恢复后重新blob:none部分克隆并完成实际git pull --rebase；本次已读 origin/main **c9da022a279db7e4351136f3bfde0825bd04bd40**，两README相对已读固定blob b9484a59/b886e004差异均空。待推全文均另备份workspace；该次真实同步将在下一结论一并提交。

补充实际同步：2026-12-07 20:55:48 UTC 推送前实际 git pull --rebase --autostash 完成；本次已读 origin/main **c9da022a279db7e4351136f3bfde0825bd04bd40**，相对c9da022a两README diff空。非快进时立即rebase重试。

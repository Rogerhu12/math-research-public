# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：ca5637a25738cfedd2996cd0b6dc3012530a542e

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。主曲线 $E_{225}:y^2=x^3+225$ 的代数秩与解析秩均二。89 主部为零（R1516），17、29、41 主部有限（R1568）；有限检验不代替无穷命题。[open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)保留完整入口。

## 同一个原标量

R3301–3313 对所有辅助良素数 $q$、$p^a\mid q-1$ 给
$$
 H_q=c_p\mathcal D_{q,p^a}\pmod{p^a},\qquad
 v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty].
$$
$\mathcal D$ 来自固定半阿贝尔一动机，原两点恒等 Frobenius 支可取单位。须证无穷多个 $c_p\ne0$；全深分布、一致速度、MW 高度均未限制额外通常可除类。

## 原中央量现在有固定级数输入

R4011–4039 保留真双重积分、Mellin beta 系列、算术射流和固定单位第 $p$ 个 Witt 坐标；它们均读原 $M_2/p^2$，不能删去素数对角。R4043–4055 的真实首迹与固定旧乘子消掉旧 Fermat 项，第二迹仍可能消掉非零方向。R4059/4063 在固定仿射完成中两次整除，得到
$$
 g_{p-1}=-p^2\sum_U r_U K_p(U),\qquad
 W_p=\frac{(\log L)^2Z}{2p^2},\quad \bar W_p=\bar K_p.
$$
唯一顶极不能孤立：其原旧权会与其他项相消。

R3337 在源端补掉全部旧极，固定核的积分形式为
$$
 -\frac{G(Q)}{6(1-w/w(Q))}\,d\log w,\qquad w=y^2/225.
$$
其第 $p-1$ 正式时间系数是真多项式，一次幂迹读 $-g_{p-1}/6$。相对 Gauss–Manin 模一维，但仍保留移动索引和 $p^2$ 归一。

R4067 给所有旧点全精度算法。R4071/4075 用完成环中的真实自相关将原量写成
$$
 h^2(p-1)^2M_2/p^2\equiv\operatorname{Res}_O A_p\,\delta_pG\,\omega\pmod p.
$$
R4079/4083 用固定旧极局部对数定义唯一源序列 $P_j(w)$，完整留数只需最后约 $p/3$ 个原系数。R4087 将测试换成两条固定普通级数的短截段：
$$
 L(V)=\sum_{j\ge0}\frac{(2/3)_j}{j!(6j+1)}V^j,\quad
 J(V)=L(V)\log\frac{\sigma(z)}z,\quad z=225^{-1/6}uL(u^6).
$$
写 $r=(p-1)/6,\ C=225^r,\ E=(2/3)_r/r!$，
$Y=\sum_{j<r}L_jw^{r-j},\ K=\sum_{j<r}J_jw^{r-j}$，则原测试可换成
$A_p^0=C(K+Y^2/(2E))$。$CE$ 是 Hasse 单位。移动除法同源、旧除点和未知 $p$ 进周期已从此输入去掉；仍须证明完整固定源尾段与它的留数在无穷多处非零。

## 真正 BF 的原混合边界

R4232–4240 的固定 Heegner 源在同一半阿贝尔群上给实际 strict cup；65源有归一读数之比超越。R4244 对 $E_{225}$ 的真实 BF theta 一阶 cochain 给
$$
 d_XU_M=-u_M(X)F(X)(b_M\cup z_M(X)),\quad F=L_p(E_{225},X).
$$
除法主部的最小不可去极点恰为右端 cup 的 $X$-湮灭长度，未给 $F$ 零阶上界。

R4248–4252 在同一整 tame 族恢复原二次项与真正 Rankin 三次项。若秩一伴侣线性项 $DX+eT$，则
$$
 D^3(1-\alpha^{-1})^2H_q
 =D^2c_{12}-De c_{21}+e^2c_{30}\pmod{p^a},
 \quad D=-2L'_p(E^d)\ne0.
$$
R4256 还保 $C=H_q=0$ 时的混合测试：$Dc_{21}-ec_{30}=D^2B$。有限通常主部给可选导子的混合见证，反向仍须原项非零。

R4260 已用真实 $q^2$ 平移、旧层普通 trace 和固定两阶格证明整 norm 商中的全局 BF–Kato 比较。加 $[p]_\Delta=1$ 不妨碍原导子 commutator 选择，无 $q-1$ 分母。原 $AX^2+BXT+CT^2$ 恰乘同一非零 strict cup 出现在完整变形微分的三项边界，须保低阶 cochain 的微分贡献。

R4264 不用 Sha 有限前件，真实纯反圆 BF 等于 germ 单位乘 BDP 与真 Heegner 点列。其全局阶恰 $2k_M+j_M\ge2$；同步修正 cochain 后 $U_M\in XC^1$，故 $(F/X)t_M=0$，首次可能为 $XY$。原曲线导子非平方自由；使用允许全分裂素数幂的 Castella–Hsieh 原文，不能直接套 squarefree 版本。真正首非零及原零阶上界仍待。

## Fermat 原表、比值与完整纯野迹

固定 $x^3+y^3=19,37$。R3590/3594 的同导子秩零反扭比
$$
 A_n(m)=L(D^{2m+1}\nu_n,m+1)/L(D^{2m+1}\nu_n^{-1},m+1)
$$
经固定归一为正有理数；在任意有限普通素集的深权有原 Katz 阶的精确赋值，细权进度有大量实有界项。R3570–3586 的共同全局 Kummer 元素仍随素集和精度增长。

R3598 将四原行和完整表放在同一权一模曲线；共同 cusp 二次关系不能当原 Mellin 乘积。固定代数–超几何级数在第 $(p-4)/3$ 项精确读模 $p^3$ 原量。R3602 证明两行该检验虽复大小 $O(p^{3/2})$，真净分母在正下密度普通 $p$ 同时大于任意 $\exp(Bp)$，含固定相容 Chebotarev 类。高低权的共同惯性 binomial 同余可在实际比值中消去；不能再假设固定指数分母上界。

R4091 的有号径向均值为同一 cusp 质量乘 $\log19,\log37$；R4095 的全部裂素环类包有幂省误差。R4099 的完整 primitive 角乘积迹来自一固定权二 Hecke resolvent，固定 $Dp^2$ 清任意深度分母，复大小 $O((b+1)p^{b/2})$；深度因子 $(1-T)^3$ 不读原角零阶。

R4103 已保原平凡驯分量、全部纯野 primitive Fourier 平移 $S_{q,b}(j)$。它们落在一个固定数域，固定 $Dp^2$ 清全深度全部有限分母，各嵌入 $O(p^b\log p^b)$。真实 Katz epsilon 配对给
$$
 u_p(\pi/\bar\pi)^{n+1}S_{q,n+1}(j)
 =p^n m_{q,n}(j)-p^{n-1}m_{q,n-1}(j),\quad b=n+1.
$$
此处 $u_p$ 是共同局部 period 单位，不当作全局代数数。逐层相加恢复全部原 measure，二阶读数是其 binomial 二矩。须证原矩在无穷多处非零。

## 保留的其他入口

R4180–4220 对 $E_{-39}:y^2=x^3+39x$ 给真正普通测度、全部 tame 迹与固定十二次积分核；24个例外球逐因子删除。Cartan 平移质量全相消，完整解析余项独立未迫原一导非零。旧 $E_{17}$ 不算新家族。

原 $E_{41}$ 的 R3538–3566 包含两种不同惰素数的全部混合项、原全奇迹、真实闭圈三阶矩、全部几何单值群及带原标记等分布；仍须完整有号和模 $p^a$ 非零。Kato 整格、共同参考和 Heegner 入口保留。R3939/3943 只允许未填充有符号行列式，人工补正自带过量整除；R3947 全有限处 content 尚缺严格高度界。

## 执行状态

数学计算只用公开仓库 Actions。每次实际 pull 后核根与课题 README，至少每小时一次；变更只读差异并更新已读提交。每条结论立即独立推送；非快进即 pull --rebase 重推。09:08 UTC 第三次恢复后已浅部分克隆、实际 pull，规则未变；此后每次登记前均已实际拉取。09:33 UTC 运行环境第四次断线，R3606、R4268、R4107 已在断线前逐条推送成功。离线期间继续按最新远端父提交核规则、推送证明；恢复后补实际 pull。恢复记录已备份，保留本会话目录。

## 新增数学结论

### R4103：The complete pure wild Fourier translates of both original Fermat products have a depth-independent denominator

两原 Fermat Katz 乘积的全部平凡驯、纯野 primitive Fourier 平移均属同一固定数域，固定 Dp² 清任意深度全部有限分母，各嵌入 O(N log N)；真实 epsilon 配对精确保 (π/π̄)^b 与共同局部 period，逐层反演读原二阶。非零仍待。[完整证明](results/R4103-the-complete-pure-wild-fourier-translates-of-both-original-fermat-products-have-a-depth-independent-denominator.md)。

### R3606：The factorial-weight Fermat ratio at inert primes and its first coefficient as a trace over the actual CM isogeny neighbors

同一原 Fermat 正有理权比在每个充分大惯性素数趋零，完整消去所有 binomial 进位后有任意定阶渐近；首导精确为全部真实 ℓ 同源 CM 邻居的 Eichler primitive 迹，除 ℓ 首余数读原临界权 ℓ+1。可与普通读数及实有界进度同时兼容；原通常有限仍待。[完整证明](results/R3606-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md)。

### R4268：A one-factor bound for actual anticyclotomic point norms and the exact dichotomy for capitulation of the original usual primary

真反圆点范数模 W⊂S 被单个 squarefree ω_N 补齐；增广处仅 W_R=S_R 或 YS_R。前者有真实底层范数线且全塔通常 capitulation 有限；后者有一条原通常可除线逐层被杀，并迫所有真实点迹近乎 p^n 整除。两型的负号迹均受非零 strict cup 约束；首型尚不排除其余 Sha 方向。[完整证明](results/R4268-a-one-factor-bound-for-actual-anticyclotomic-point-norms-and-the-exact-dichotomy-for-capitulation-of-the-original-usual-primary.md)。

### R4107：One rational integer on each pure wild layer recovers the original quadratic coefficient through the weight-three CM Hecke recurrence

以被动旧非零平方消标记后，全部纯野迹真降 K，权三 CM Hecke 递推产生两处皆整的群环；每层单个有理整数 A 满足 (U−V)A≡2U^{n+2}原二阶/c mod p^n，深层赋值完全相同。真实较小代表仅有 p²L^{5/2}polylog 上界，仍未跨 L 非零阈值。[完整证明](results/R4107-one-rational-integer-on-each-pure-wild-layer-recovers-the-original-quadratic-coefficient-through-the-weight-three-cm-hecke-recurrence.md)。

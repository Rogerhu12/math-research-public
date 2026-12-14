# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：657d32034d44e528f2fd06e6e4b06250a1e40b3a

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

## 真全局 BF 边界与原符号已分清

R4232/4236 从固定经典 Heegner 源族检测原 strict MW 向量，每个大好素数至少 $N-16$ 个实际交叉高度非零，含惰性和超奇。R4240 以一个固定半阿贝尔群上两枚有理点的对数楔积实现全部高度及外位校正；65源中有实际读数之比超越。

R4244 把此检测移到 $E_{225}$ 的真正 Beilinson–Flach 家族。去掉 theta 切向共同 determinant 后，原分量一阶 cochain 满足
$$
 d_XU_M=-u_M(X)L_p(E,X)\,(b_M\cup z_M(X)).
$$
除法主部的边界是 $-b_M\cup z_M$；最小不可去极点等于该类的 $X$-湮灭长度。归一读数平方除 $\log z_M(0)$ 后保留超越比。此式给湮灭子，不给目标函数零阶上界。

R4248 的单个整 determinant-level Rankin–Eisenstein 轨道在原导子的每个非平凡字符给同一 Gauss 单位。R4252 经 Hida 插值已取得真正全球解析比较：设三次系数为 $c_{30},c_{21},c_{12}$，已知秩一源的线性项为 $DX+ET$，则
$$
 D^3(1-\alpha^{-1})^2H_q
 \equiv D^2c_{12}-DEc_{21}+E^2c_{30}\pmod{p^a},
 \quad D=-2L'_p(E^d)\ne0.
$$
仅失固定 $3v_p(D)$ 位，不依赖 $q,a$，无需源的 tame 一导非零。现在须使此指定组合非零，或证明原类为零迫上述实际 BF 边界关系。完整函数非零、某个三次系数非零、另一个 Heegner 塔的可提性都不够。

## Fermat 两目标的同一有理比较

固定 $x^3+y^3=19,37$。R3570–3586 给真范数一全局提升、外位平方根界、两行大量独占外素（赋值 $\pm576$）及一个共同全局元素同时读任意有限素集。全局 Kummer 独立已证，元素仍随素集及精度增长。

R3590 把全部保留素数的原 Katz 阶 $r_{n,p}$ 放到同一有理中央值比序列：
$B_n(tj!)/B_n(j!)\to t^{r_{n,p}}$。$r_{n,p}=2$ 可推出原通常主部有限。
R3594 用同导子的秩零反扭作分母：
$$
 A_n(m)=\frac{L(D^{2m+1}\nu_n,m+1)}
 {L(D^{2m+1}\nu_n^{-1},m+1)}.
$$
其固定归一为正有理数。在任意指定有限裂素集（包括旧素 $n$），深权有原阶的精确赋值且无该处分母。细权进度 $M\le\exp(c\sqrt{\log X})$ 中有 $\gg X/(M^2\log^5X)$ 个真实权满足 $A_n(m)\le1+\epsilon$，因此其简约分母须支付全部已知分子赋值。尚缺余处分母上界／原阶上界。正在查固定 CM 形式与有限曲线族的真实互补，不能把加法卷积误认原 Mellin 乘积。

## 保留的其他入口

R4180–4220 对 $E_{-39}:y^2=x^3+39x$ 给真正普通测度、全部 tame 迹与固定十二次积分核；24个例外球逐因子删除。Cartan 平移质量全相消，完整解析余项独立未迫原一导非零。旧 $E_{17}$ 不算新家族。

原 $E_{41}$ 的 R3538–3566 包含两种不同惰素数的全部混合项、原全奇迹、真实闭圈三阶矩、全部几何单值群及带原标记等分布；仍须完整有号和模 $p^a$ 非零。Kato 整格、共同参考和 Heegner 入口保留。R3939/3943 只允许未填充有符号行列式，人工补正自带过量整除；R3947 全有限处 content 尚缺严格高度界。

## 执行状态

数学计算只用公开仓库 Actions。每次实际 pull 后检查根与课题 README，至少每小时一次；有变只读差异并更新上方提交。每条结论单独立即推送；非快进立刻 pull --rebase 再推。08:55 UTC 运行环境再次断线，期间按最新远端父提交逐条公开保存和检查规则。09:07 UTC 终端恢复后已重新浅部分克隆、实际 pull 并核两份 README，规则未变。恢复记录已备份；可用期间继续每次推送前实际拉取。保留本会话目录及压缩恢复记录，不动其他会话文件。

## 新增数学结论

### R4095：The original Fermat square differences on every split ring class packet have a uniform positive mean already at the first study layer

两原 Fermat 源在每个充分大 p≡1 mod 固定旧层的真实 p^b 环类点表上，有号 Petersson 平方均值为共同正质量乘 log19、log37，统一误差 O((b+1)p^(−25b/64))；原首层已有正比例真实标签分离，primitive Fourier 保留原完整 Hecke 角值。[完整证明](results/R4095-the-original-fermat-square-differences-on-every-split-ring-class-packet-have-a-uniform-positive-mean-already-at-the-first-study-layer.md)。

### R4260：One integral family of twisting correspondences identifies the three original tame–cyclotomic coefficients with boundaries of the genuine Beilinson–Flach tangent

在 p 于原 tame 域全裂的正密度导子上，真实 q² 模曲线平移及固定旧二阶格给 BF 的整 norm 商比较，无 q−1 分母；同一 theta 切向的三个共链边界恰为原 A、B、C 乘实际严格 cup。边界源非零仍须目标二次项非零。[完整证明](results/R4260-one-integral-family-of-twisting-correspondences-identifies-the-three-original-tame-cyclotomic-coefficients-with-boundaries-of-the-genuine-beilinson-flach-tangent.md)。

### R4099：A fixed weight-two Hecke resolvent generates the complete primitive angular product traces of both rank-two Fermat targets

两个原秩二 Fermat 目标的完整 primitive 角角色乘积迹之差，由一固定权二 cusp 形式的 Hecke resolvent 精确生成；固定 Dp² 清全深度分母，各嵌入仅 O((b+1)p^{b/2})。深度三次因子及全驯求和尚未控制原平凡驯分量。[完整证明](results/R4099-a-fixed-weight-two-hecke-resolvent-generates-the-complete-primitive-angular-product-traces-of-both-rank-two-fermat-targets.md)。

### R3602：The inert denominators of the original Fermat coefficient test and a common congruence between high and low central values

两原 Fermat 曲线的同一模 p³ 系数检验复大小 O(p^{3/2})，但任意 B>0 均有正下密度普通 p 使两行真净分母同时超过 exp(Bp)，且可保固定相容 Chebotarev 类；另证实际高低权中央值的共同惯性 binomial 同余与无进位时的比值消去。研究素数处仍未判非零。[完整证明](results/R3602-the-inert-denominators-of-the-original-fermat-coefficient-test-and-a-common-congruence-between-high-and-low-central-values.md)。

### R4264：The genuine Beilinson–Flach tangent vanishes on the pure anticyclotomic axis and its first possible longitudinal term loses one pole

不用 Sha 有限前件，实际反圆 BF 等于 germ 单位乘 BDP 与真 Heegner 点列，其全局阶精确为 2k_M+j_M≥2；同步修正 cochain 得 U_M∈XC¹、(F/X)t_M=0，最小极阶至多 ord_X F−1。已改用允许全分裂导子素数幂的 CH 原文核对局部格和周期阶。[完整证明](results/R4264-the-genuine-beilinson-flach-tangent-vanishes-on-the-pure-anticyclotomic-axis-and-its-first-possible-longitudinal-term-loses-one-pole.md)。

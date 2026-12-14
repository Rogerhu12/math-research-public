# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32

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

数学计算只用公开仓库 Actions。每次实际 pull 后检查根与课题 README，至少每小时一次；有变只读差异并更新上方提交。每条结论单独立即推送；非快进立刻 pull --rebase 再推。运行环境约 08:06 UTC 再次断线；断线期间仍用可用连接按最新父提交逐条提交和检查规则。08:43 UTC 已重新浅部分克隆、实际 pull 并检查两份 README，规则未变。恢复记录已备份；可用期间继续每次推送前实际拉取。保留本会话工作目录及压缩恢复记录；不要动其他会话文件。

## 新增数学结论
### R3590：One rational sequence of central-value ratios converges to the powers of the original Fermat orders at every retained prime

同一列固定驯导子中央 L 值比为真有理数，在每个保留 p 同时收敛到整数底的原 Katz 阶次幂，有限处精确赋值全对角；仍缺真实简约分母控制以迫阶二。[完整证明](results/R3590-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md)。

### R4087：Two fixed ordinary series replace the moving division isogeny in the native test and only one Hasse unit remains

原普通数位的测试可用两条固定级数的短截段及一个显式 Hasse 单位替代真实移动除法同源，配合同一固定源尾段；素数对角的非消失仍待证。[完整证明](results/R4087-two-fixed-ordinary-series-replace-the-moving-division-isogeny-in-the-native-test-and-only-one-hasse-unit-remains.md)。

### R4244：A transverse principal part of the genuine Beilinson–Flach class has the original strict Heegner Bockstein as its boundary

真正 Beilinson–Flach 家族的横向导数除以目标 cyclotomic 函数后，主部的连接边界恰为原曲线严格 Heegner cup；最小不可去极点等于其 X-湮灭长度。65 个固定源给归一读数的超越比，但尚不限制目标零阶。[完整证明](results/R4244-a-transverse-principal-part-of-the-genuine-beilinson-flach-class-has-the-original-strict-heegner-bockstein-as-its-boundary.md)。

### R4248：One integral tame Rankin–Eisenstein orbit has a unit zeta integral at every nontrivial character of the original conductor

构造一个含完整 determinant level 的整 Rankin–Eisenstein 局部轨道；其在原 p^a 导子每个非平凡字符的裸 zeta 积分为同一群环 Gauss 单位，无 q−1 损失。primitive 比较经整代表可保留二阶读数，全球 étale 比较仍须另证。[完整证明](results/R4248-one-integral-tame-rankin-eisenstein-orbit-has-a-unit-zeta-integral-at-every-nontrivial-character-of-the-original-conductor.md)。

### R3594：Bounded classical Fermat ratios with prescribed marked valuations and no denominator at any prescribed split prime

以同导子秩零反扭作分母，得到同一正有理数在任意指定裂素（含旧导子素）的精确原阶赋值及无该处分母；细权进度上两中心值均值相同，给大量实际有界比值和简约分母下界。尚缺余处分母上界或原阶上界。[完整证明](results/R3594-bounded-classical-fermat-ratios-with-prescribed-marked-valuations-and-no-denominator-at-any-prescribed-split-prime.md)。

### R4252：Three cubic coefficients of genuine Hida–Rankin functions recover the original prime-conductor second symbol with bounded loss at arbitrary depth

真正 Hida–Rankin 函数的全部非平凡 tame 谱经一次共同 Gauss／群元校准后有整插值；三个真实三次系数以公式 (9) 恢复原 H_q，仅损失固定 3v_p(−2L′_p(E^d)) 位，不依赖 q、深度或源的 tame 一导。指定组合的非零仍待证。[完整证明](results/R4252-three-cubic-coefficients-of-genuine-hida-rankin-functions-recover-the-original-prime-conductor-second-symbol-with-bounded-loss-at-arbitrary-depth.md)。

# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：8aa26e8f426ed954812e9766e395f9490ea16722

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。主曲线 $E_{225}:y^2=x^3+225$ 的代数秩与解析秩均二。89 主部为零（R1516），17、29、41 主部有限（R1568）。有限检验不代替无穷命题。[open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)保留完整入口。

## 原标量及其第三个数位

R3301–3313 对所有辅助良素数 $q$、$p^a\mid q-1$ 给
$$
H_q=c_p\mathcal D_{q,p^a}\pmod{p^a},\qquad
v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty].
$$
$\mathcal D$ 来自同一固定半阿贝尔一动机，原两点恒等 Frobenius 支可取单位。须证无穷多个 $c_p\ne0$；完整分布和一致速度未限制该标量。

R4011 的第一除法圆盘上，真双重积分在任意非零除法点为 $-pM_2/(2(p-1))$。R4015 用未平移原 $G$ 及第一主因子给 Coleman 积分近似。R4019–4027 给三点 Euler 核、无极点的全部 Mellin beta 系列、单位源整尾严格消失与未删除源的真实 Frobenius 尾因子。都保留完整原中央量。

R4035 的固定 $\alpha=G\omega$、$u_0=t=-x/y$、$u_{i+1}=(\Phi^*u_i-u_i^p)/\pi$ 给
$$
R_j=\operatorname{Res}_O(u_2^j\alpha/u_1^{p(j+1)}),\quad
R_0\equiv\pi R_1-\pi^2R_2\bmod p^3,\quad
M_2/p^2\equiv-2\bar\pi^{-1}R_0/p^2\bmod p .
$$
$R_0\in p^2\mathcal O$，$R_1\in p\mathcal O$；全 $E[\pi]$ 外边界已付。R4039 又以一个固定旧代数单位的第 $p$ 个 big-Witt 分量除 $p$ 读取该数位，真实 Kummer Frobenius 矩阵的移动 $p$ 射流保留。它在 $O$ 的纤维恒零；不能删去移动射流而套固定张量定理。R4031 的整 tame 商最小代数微分阶恰 $\varphi(p-1)/2$，未排除单个数位的较小来源。

## 同一真普通测度上的固定有理核

$E_d:y^2=x^3-dx$ 的 $d=17$ 秩二早已登记，不算新家族。R4176 给其真三重积；R4180–4220 给 $E_{-39}$ 同一32层参照上的完整公式。三处径向表、13处颜色、全部物理列排除和四壳普通投影均已付。

R4212 将原一导写成同一个 $\mu_+$ 上十二项 $\pm1_U(u_j)\ell_p(u_j)$ 的积分；$R_*=\prod u_j^{\pm1}$ 是固定十二次有理函数。24个零极余类球彼此分离，在每球只删对应的唯一因子。R4216 全24条真实 Cartan 返回的对数平移质量严格相消；R4220 所有不同有限字的完整解析余项独立，积分仍可同时为零。须原积分在无穷多个研究素数非零。

R4120–4148 的固定 Fermat 两曲线 $x^3+y^3=19,37$ 和有界指数真有理乘积判据仍可用，完整 Cartan 非齐次项同样相消。R3880–3892 的 Kato 整格原一导理想与 R4112 的共同秩零参考仍未给第三维。真 MW 点线非退化本身未限制额外 $T_p\Sha$。

## 原 $E_{41}$ 全迹及真实解析分支

R3518 的原全链单位可落在 Prym；R3522 的 q-旧/q²-新方向有相反深极。R3538 消去 Bernoulli 行，留下两个不同惰素数的混合项；R3546 给其全部高幂与真实一次辅助层权一乘积。

R3550 的原全奇迹为 $-C_2h/2$，$h=k\otimes\chi_{-8}$；在 $q\equiv5\bmod8,\chi_{41}(q)=-1$ 的原两点支，正确旧投影分母是单位。R3554 的整个迹另有秩零扭曲值之差和 Bernoulli 一阶平方两个槽，均不迫原奇槽非零。固定惰素对的任意局部读数不分离整个和。

R3558 另在 $q\equiv5\bmod8,\chi_{41}(q)=1$ 真两点支，用实二次单位将原二阶符号读为一个绝对闭圈的三阶矩。Fricke 轴奇矩全零，剩余在真实 CM 半路。所有端点在 $q$ 位全深可除；原模符号仍由指定解析除点与局部除点的差读取。该非同余分支不能由端点环类互反替代。

## 保留约束与工作方式

R3333 未取商核的高度下界、R3454 的真 Kronecker 商、R3939/3943 未填充有符号行列式、R3947 全有限处 content 与旧 Heegner/七幂塔入口都在 open/GAPS。人工补正有过量无条件整除；逐项绝对值不控制真实抵消。R3971 的 Cartier 零像在所有普通素数均成立。MW 高度、固定裸 Lie 分离、未投影系数和一个求和项非零均未排除额外通常可除类。

数学计算只用公开仓库 Actions。每次推送前实际 pull 并核根与课题 README，至少每小时一次；有变只读差异，记录上方读过的提交。每条结论单独立即推送；非快进立即 pull --rebase 再推。环境失效时保留内容、用可用连接继续，恢复后补实际拉取。当前自己的浅部分克隆因共享盘满移到 /tmp，持久目录仅保留助手脚本和恢复记录；不要动其他会话文件。

## 新增数学结论

### R3558：A real quadratic unit on the original two-point branch detects the quadratic symbol on one marked loop, and all its CM endpoints are locally divisible

原两点支上真实实二次单位把原二阶符号读成一个标记闭圈的三阶矩；真轴奇矩为零，全部 CM 半路端点在辅助处全深可除，原信息留在解析除点分支。[完整证明](results/R3558-a-real-quadratic-unit-on-the-original-two-point-branch-detects-the-quadratic-symbol-on-one-marked-loop-and-all-its-cm-endpoints-are-locally-divisible.md)。

### R3562：All simultaneous Hecke-neighbor division paths have exactly the ordinary face sums as geometric monodromy relations

固定模曲线上任意有限组全 Hecke 邻居的整深解析除点 monodromy 仅受逐向 Hecke 面和约束；指定 CM 分支的原绕行仍须独立算术信息。[完整证明](results/R3562-all-simultaneous-hecke-neighbor-division-paths-have-exactly-the-ordinary-face-sums-as-geometric-monodromy-relations.md)。

### R4224：The exact common distinguished and separated Hasse densities for the two genuine Gaussian rank-two targets

两固定高斯秩二真目标的共同可用密度为9/64，其中3/32的 Hasse 方向分离；原普通一导不由裸 Lie 分离或 MW 高度定理推出。[完整证明](results/R4224-the-exact-common-distinguished-and-separated-hasse-densities-for-the-two-genuine-gaussian-rank-two-targets.md)。

### R4228：No three of the five fixed rank-two Gaussian point-logarithm slopes are equivalent at any study prime

五条固定秩二高斯曲线的真点对数斜率在任一研究素数下每个 PGL₂(K) 轨道至多含两条；尚缺原 Kato 同时消失对这些斜率的限制。[完整证明](results/R4228-no-three-of-the-five-fixed-rank-two-gaussian-point-logarithm-slopes-are-equivalent-at-any-study-prime.md)。

### R3566：The specified analytic divisions of the CM neighbors equidistribute on the noncongruence cover in every original angular class

由尖点指定的真实 CM 邻居解析除点，在每个原角类及有限角词下于非同余覆盖等分布；双终端的原完整加权和仍可能模 M 精确抵消。[完整证明](results/R3566-the-specified-analytic-divisions-of-the-cm-neighbors-equidistribute-on-the-noncongruence-cover-in-every-original-angular-class.md)。

### R4043：Five true Frobenius traces put the entire unknown ordinary digit on one fixed logarithmic differential after explicit old-unit terms

五次真实 Frobenius 推迹将原中央第三数位减去显式旧单位 Fermat 项后，整齐落在固定 (1/4)dlog(x/y²) 直线；三个2挠点的完整残数保留，标量尚需独立控制。[完整证明](results/R4043-five-true-frobenius-traces-put-the-entire-unknown-ordinary-digit-on-one-fixed-logarithmic-differential-after-explicit-old-unit-terms.md)。

### R3570：Global lifts of the native Fermat products over the Eisenstein field with square-root bounds at every place and on all simultaneous divisor tests

原 Fermat 有理角乘积有全局 Eisenstein 域提升，标记位全深一致；全部外位及无穷位的有号值满足统一平方根界，但尚未控制标记位的近一深度。[完整证明](results/R3570-global-lifts-of-the-native-fermat-products-over-the-eisenstein-field-with-square-root-bounds-at-every-place-and-on-all-simultaneous-divisor-tests.md)。

### R4232：Seventeen fixed rank-one twists detect every marked strict line by an actual global anticyclotomic Bockstein

固定目标 C34 和十七条固定解析秩一扭的真实混合反圆高度在全裂处满列秩；至少一个唯一源 Bockstein 列在原 strict MW 行上非零，额外通常方向仍待排除。[完整证明](results/R4232-seventeen-fixed-rank-one-twists-detect-every-marked-strict-line-by-an-actual-global-anticyclotomic-bockstein.md)。

### R4047：One fixed old multiplier removes every primitive Fermat term from the global Frobenius trace of the untranslated ordinary digit

同一个固定旧有理乘子去掉所有 primitive90 Fermat 项；原中央数位等价于整个过滤后全局微分模 p³ 消失，移动 Frobenius 输入仍须保留。[完整证明](results/R4047-one-fixed-old-multiplier-removes-every-primitive-fermat-term-from-the-global-frobenius-trace-of-the-untranslated-ordinary-digit.md)。

### R4051：Two power-map traces of an integral Laurent polynomial recover the untranslated central digit in characteristic zero

原未平移中央系数由真 Laurent 微分的两次幂迹在特征零精确读取；首迹次数有固定界，完整向量仍带实际阶乘分母。[完整证明](results/R4051-two-power-map-traces-of-an-integral-laurent-polynomial-recover-the-untranslated-central-digit-in-characteristic-zero.md)。

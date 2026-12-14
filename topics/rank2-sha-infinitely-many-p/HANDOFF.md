# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：f7f3f2f36a1bd708fcf0b86c6f85342ee6ecdf52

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

### R3570：Global lifts of the native Fermat products over the Eisenstein field with square-root bounds at every place and on all simultaneous divisor tests

原 Fermat 有理角乘积有全局 Eisenstein 域提升，标记位全深一致；全部外位及无穷位的有号值满足统一平方根界，但尚未控制标记位的近一深度。[完整证明](results/R3570-global-lifts-of-the-native-fermat-products-over-the-eisenstein-field-with-square-root-bounds-at-every-place-and-on-all-simultaneous-divisor-tests.md)。

### R4232：Seventeen fixed rank-one twists detect every marked strict line by an actual global anticyclotomic Bockstein

固定目标 C34 和十七条固定解析秩一扭的真实混合反圆高度在全裂处满列秩；至少一个唯一源 Bockstein 列在原 strict MW 行上非零，额外通常方向仍待排除。[完整证明](results/R4232-seventeen-fixed-rank-one-twists-detect-every-marked-strict-line-by-an-actual-global-anticyclotomic-bockstein.md)。

### R4047：One fixed old multiplier removes every primitive Fermat term from the global Frobenius trace of the untranslated ordinary digit

同一个固定旧有理乘子去掉所有 primitive90 Fermat 项；原中央数位等价于整个过滤后全局微分模 p³ 消失，移动 Frobenius 输入仍须保留。[完整证明](results/R4047-one-fixed-old-multiplier-removes-every-primitive-fermat-term-from-the-global-frobenius-trace-of-the-untranslated-ordinary-digit.md)。

### R4051：Two power-map traces of an integral Laurent polynomial recover the untranslated central digit in characteristic zero

原未平移中央系数由真 Laurent 微分的两次幂迹在特征零精确读取；首迹次数有固定界，完整向量仍带实际阶乘分母。[完整证明](results/R4051-two-power-map-traces-of-an-integral-laurent-polynomial-recover-the-untranslated-central-digit-in-characteristic-zero.md)。

### R4055：The first power-map trace is a fixed old Cartier pencil and is nonzero for all but square-root many ordinary primes

原首次幂迹模 p 是固定旧 Cartier 铅笔，除平方根量级普通素数为零外均非零；第二迹丢掉这些真旧方向，原常数仍深两阶。[完整证明](results/R4055-the-first-power-map-trace-is-a-fixed-old-cartier-pencil-and-is-nonzero-for-all-but-square-root-many-ordinary-primes.md)。

### R3574：A single norm-one lift of each original Fermat derivative on both study primes and only conjugate split exterior divisors

相隔固定深度的原 Fermat 全局乘积比及共轭商给真范数一提升；无穷位和不分裂外位严格为零，只留成对分裂外位及原标记深度。[完整证明](results/R3574-a-single-norm-one-lift-of-each-original-fermat-derivative-on-both-study-primes-and-only-conjugate-split-exterior-divisors.md)。

### R4236：One fixed Heegner map detects the original strict class at every good prime and separates two anticyclotomic lifting directions

同一固定 Heegner 源族在每个充分大研究素数至少 N−16 行检测原 strict MW 类，含惰性和超奇；仍缺额外通常方向迫这些源可提的跨族蕴含。[完整证明](results/R4236-one-fixed-heegner-map-detects-the-original-strict-class-at-every-good-prime-and-separates-two-anticyclotomic-lifting-directions.md)。

### R4059：The first global division of the actual old Eisenstein vector and a nonzero fixed Cartier image on the original CM curve

原旧 Eisenstein 向量可在固定仿射曲线的整完成中作第一次全局整除，真 Cartier 输出恒为 −xω；旧权的下一数位仍须非消失。[完整证明](results/R4059-the-first-global-division-of-the-actual-old-eisenstein-vector-and-a-nonzero-fixed-cartier-image-on-the-original-cm-curve.md)。

### R3578：Private exterior prime divisors with exact exponent 576 for both native norm-one Fermat products at the same positive proportion of study primes

同一正比例研究素数上，两原范数一 Fermat 乘积各有大量独占外素因子，整赋值为 ±576，给全局全深 Kummer 独立；标记位中央极限仍未控制。[完整证明](results/R3578-private-exterior-prime-divisors-with-exact-exponent-576-for-both-native-norm-one-fermat-products-at-the-same-positive-proportion-of-study-primes.md)。

### R4063：The twice-divided genuine ordinary vector is integral on the whole affine curve and has a pole of exact order three p minus two

真普通向量在整个固定仿射曲线上两次整除后仍整，模 p 唯一顶极阶为 3p−2；完整固定旧权读取仍是未闭合的原中央数位。[完整证明](results/R4063-the-twice-divided-genuine-ordinary-vector-is-integral-on-the-whole-affine-curve-and-has-a-pole-of-exact-order-three-p-minus-two.md)。

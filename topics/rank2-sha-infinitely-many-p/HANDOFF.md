# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：a72ee2acf21bb0720b0b138a29f85c5dd2299b9e

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。主曲线 $E_{225}:y^2=x^3+225$ 的代数秩与解析秩均二。89 主部为零（R1516），17、29、41 主部有限（R1568）。有限检验不代替无穷命题。完整入口见 [open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)。

## 原曲线的共同标量

R3301、3305、3309、3313 对所有辅助良素数 $q$、研究素数幂 $p^a\mid q-1$ 给
$$
H_q(g)=c_p\mathcal D_{q,p^a}(g)\pmod{p^a},\qquad
v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty].
$$
$\mathcal D$ 来自同一固定半阿贝尔一动机；在原两点的恒等 Frobenius 单位楔支是单位。无限主部对应 $c_p=0$。须证明无穷多个 $c_p\ne0$，或将其定标成固定非零有理数。R3325、3329 的完整分布和速度对任意这些长度均成立。

## 两条固定 Fermat 曲线的整个乘积

R4120–4148 采用 $F_{19}:x^3+y^3=19$、$F_{37}:x^3+y^3=37$，两者代数秩二，逆三次扭秩零。共同固定模形式为 $\eta(3z)^2\eta(9z)^2$。已付 Hsieh tame 假设所需的固定 Dirichlet 规范、全部旧算子及四个真正 Fourier 系数；不能退回修正前的 raw §3.5 公式。

R4128 的全部 tame 迹在真实范数壳上成为一条射影线的三次颜色。R4132 在同一范数壳保留两条固定对数核；R4136 的两个真项可实现任意局部读数，但它们不是全和。R4140 消掉全部轴项及公共质量，将整个四壳投影压成三个旧色的一父边测度。R4144 换成共同单位对数与两个固定有限四元表。

[R4148 的单个有理乘积](notes/2026-12-14-a-single-rational-product-with-fixed-bounded-integer-exponents-reads-the-original-fermat-derivative-at-every-precision.md)
$$
P_{n,p^s}=\prod_{\substack{1\le z<p^s\\p\nmid z}}
 z^{e_n(t_{(z:1)})},\qquad n=19,37,
$$
的整数指数由固定旧表决定，分别有界于9、20。每一精度的归一对数与原一导差一个已明确的单位；$P_{n,p^s}^{p-1}\not\equiv1\bmod p^s$ 足证整个通常主部有限。须对无穷多个保留 $p$ 各找一条曲线及一层 $s$ 通过检验。所有完整 Cartan 返回的非齐次对数项已按真实旧颜色逐壳抵消。继续研究角向关系，不能用单项自由度或有限模数代替跨素数证明。

## 整全局格中的原始导数

R3880 的真正 tame 三重积同时实现物理极点投影和广义 Kato 类。R3884–3892 在同一秩零参考中给整本原坐标，原家族为 $Q_p(T)U_p(T)\Delta_{0,p}$，原一导理想为 $(Q'_p(0))$。R3896 的共同 adelic Galois 交换子能读取全部研究素数，却不迫这些一导非零。

R4112 将 $E_{-200},E_{-648}$ 放入同一固定参考；真 Hecke–Hankel 秩为 $2+\#\{i:\Delta'_{i,p}(0)\ne0\}$。Brumer 对数无条件给参考的两维，须再给第三维。R4116 的交换不变参考在真正自对偶规范中一导为零；未归一全局类中的规范导数不能冒充原一导。

## 原旧交数与辅助层分量

R3438、3450 的两秩零源给 $K(X-Y)G_{225}(z+Y)$；R3454 的精确 Kronecker 商消除两两极点。R3333 证明未取商原核的一维与平衡 CM 阵分母高分别至少 $m^{3-\varepsilon}$ 与 $m^{5/2-\varepsilon}$。R3474 的全表满秩、R3482 的三新角回收整表及 R3490 的单物理旧行，均仍须指定原二阶非零。

R3494–3514 对 $E_{41}:y^2=x^3-1681x$ 建立真正整闭圈、素于 $p$ 次覆盖、完整 q 框和两线曲线。R3518 的整个原链有单位交数，但该单位可全部在 Prym。R3522 的 q-旧与 q²-新部分出现深度 $v_p(q-1)$ 的相反极点；此处 $\chi_{41}(q)=-1$、$a_q(X_0(32))\equiv-2$，不可沿用旧分裂支的 $W_q=+$ 排除。

[R3526 的整个原旧交](notes/2026-12-14-the-complete-old-tame-intersection-as-one-bernoulli-row-and-three-coefficients-of-products-of-weight-one-divisor-series.md)在 $X_0(32)$ 上直接给一条 Bernoulli 行和 $41q,q,41$ 三个权一乘积系数，使用固定 $\chi_{-8}$ 核。全部 primitivity 包与正确伴随均在式内；小系数的真单位未排除两大系数及边界的抵消。两个旧像为 $(e,-e)$ 的参照在 $q\equiv5\bmod8$ 属于负号方向，不能将清理另一符号当成原值。

## 原椭圆源与未填充行列式

R3959 将原矩放入真 CM 特化和固定四阶参数射流连接；R3963 的整个同源迹只读四个固定 probe，原角可全落在迹零部分。R3967 用短 CM 节点整插值消去全部旧极，保留原中心，未给独立非零。R3971 的真实整差分在原点读中央量，但整个 Cartier 零像在所有普通素数均成立；固定源的高阶读取不等于一个固定周期。

R3903–3923 精确给普通分母指数和首项节省。R3931 缩短精度窗同时强迫公共因子。R3939、3943 给 $24\log2$ 二次坏素预算，**人工补正项本身已有更大无条件整除量**，只能对未填充原行列式的非零子列求严格上界。R3947 消去原/真秩零参考在全部有限处的公共 content；R3955 真扭点射流实现的格商仍等价于截断 Smith 格。R3951 排除逐项绝对值法，不对真实有符号和给下界。须控制剩余垂直因子或建立独立非零。

## 已限定输入与工作约束

R4100 的原 Euler 原函数有无界素分母加性单值群；R4104 的固定六阶曲率项与原临界项分属不同坐标；R4108 在保留原两条平凡分次时已有二阶 Witt 提升障碍。不得把随 $p$ 的构造当作一个固定连接的全部零曲率。MW 高度非退化亦未控制额外 $T_p\Sha$。旧七幂塔、十三端点、Heegner 分母、正 Hankel/Smith 和绕行整数的原问题保留在 open 与 GAPS，不重复已登记结论。

数学计算只用公开仓库 Actions。部分克隆保留；运行环境可用时每次推送前实际 pull 并检查根与课题 README，至少每小时一次。这里只保留上方最近读过提交。每条新结论单独提交并立即推送；非快进先 pull --rebase，再推送。

## 新增数学结论

### R4023：A pole-free beta series on the entire weight disc for the original ordinary Mellin transform and exact missing intervals at positive weights

原全部 Mellin 权有无极点 beta 系列；正整数权上 k<n<pk 项严格消失，首 k 项给线性随 p 增长的完整精度。[完整证明](results/R4023-a-pole-free-beta-series-on-the-entire-weight-disc-for-the-original-ordinary-mellin-transform-and-exact-missing-intervals-at-positive-weights.md)。

### R4027：Exact cancellation of the entire beta tail and the Frobenius eigenvalue of that tail for the undepleted original rational function

单位删除源的整段 n≥pk beta 尾严格为零；未删除的固定 G 则以真实 Frobenius 标度 −π^((p−1)k)/π̄ 乘有限头部。[完整证明](results/R4027-exact-cancellation-of-the-entire-beta-tail-and-the-frobenius-eigenvalue-of-that-tail-for-the-undepleted-original-rational-function.md)。

### R4031：The exact minimum algebraic differential order of the full first tame quotient for the original rational source

原固定 G 及真实单位删除源的完整 tame 商，最小代数微分方程阶均为 φ(p−1)/2，不能由一致有界阶连接承载整列。[完整证明](results/R4031-the-exact-minimum-algebraic-differential-order-of-the-full-first-tame-quotient-for-the-original-rational-source.md)。

### R4035：Two canonical arithmetic jets of the fixed elliptic parameter give the third Witt digit of the original central moment

同一固定微分和真实 CM Frobenius 的两次算术射流精确给原中央数位；保留全除点外边界并证明允许初参数下的不变性，尚非普通晶体张量。[完整证明](results/R4035-two-canonical-arithmetic-jets-of-the-fixed-elliptic-parameter-give-the-third-witt-digit-of-the-original-central-moment.md)。

### R4039：One fixed algebraic unit and its Kummer Frobenius matrix carry the original ordinary central digit in a single Witt coordinate

一个固定旧代数单位的第 p 个 big-Witt 分量精确给原中央数位，真实 Kummer Frobenius 有理矩阵读取其下一位；O 纤维仍为零且保留移动 p 射流。[完整证明](results/R4039-one-fixed-algebraic-unit-and-its-kummer-frobenius-matrix-carry-the-original-ordinary-central-digit-in-a-single-witt-coordinate.md)。

### R4220：The complete unit-logarithm remainders of distinct Cartan words are independent on one ball of the original Gaussian ordinary measure

同一真测度上所有不同有限 Cartan 字的完整单位对数余项在一个球上模局部常数独立；该函数独立性不迫使共同积分非零。[完整证明](results/R4220-the-complete-unit-logarithm-remainders-of-distinct-cartan-words-are-independent-on-one-ball-of-the-original-gaussian-ordinary-measure.md)。

### R3558：A real quadratic unit on the original two-point branch detects the quadratic symbol on one marked loop, and all its CM endpoints are locally divisible

原两点支上真实实二次单位把原二阶符号读成一个标记闭圈的三阶矩；真轴奇矩为零，全部 CM 半路端点在辅助处全深可除，原信息留在解析除点分支。[完整证明](results/R3558-a-real-quadratic-unit-on-the-original-two-point-branch-detects-the-quadratic-symbol-on-one-marked-loop-and-all-its-cm-endpoints-are-locally-divisible.md)。

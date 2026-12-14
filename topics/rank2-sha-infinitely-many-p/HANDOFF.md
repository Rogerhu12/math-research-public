# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：8f9bbe8bcb3907ec62d9b3b927941153e0a2a678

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

### R4168：A fixed split thirteen Hecke equation has a nonzero logarithmic right side on each surviving quartic branch

固定分裂13的真 Hecke 方程在每条四次分支有非零且不依坐标规范的对数右端；十二非水平项完整保留，原平凡角的回合仍抵消。[完整证明](results/R4168-a-fixed-split-thirteen-hecke-equation-has-a-nonzero-logarithmic-right-side-on-each-surviving-quartic-branch.md)。

### R3534：One cuspidal Hecke difference at every two-power level and four reciprocities of the same weight-one autocorrelations

固定 T3−4 在所有两幂层杀掉真实 Eisenstein 边界，单个 Fricke 整隔离原生导子；四组同核互反的最大本原项逐项相同，仍不定原二阶。[完整证明](results/R3534-one-cuspidal-hecke-difference-at-every-two-power-level-and-four-reciprocities-of-the-same-weight-one-autocorrelations.md)。

### R3538：A second weight-one product removes the Bernoulli term and all but two distinct inert primes from each summand of the original quadratic symbol

第二个真实权一源的零奇行消去原 Bernoulli 项及全部非双惰项；指定小标记为零后原二阶成为不同惰素分处两侧的完整有符号双线性和。[完整证明](results/R3538-a-second-weight-one-product-removes-the-bernoulli-term-and-all-but-two-distinct-inert-primes-from-the-original-quadratic-symbol.md)。

### R3995：A nonzero transverse logarithm after actual study-unit deletion through the full native Mellin line and two independent shell depths

经过真正单位删除的横向变形有非零超越导数，纵轴仍是完整原 Mellin 线；两深度的横导独立尚不迫纵轴中央项非零。[完整证明](results/R3995-a-nonzero-transverse-logarithm-after-actual-study-unit-deletion-through-the-full-native-mellin-line-and-two-independent-shell-depths.md)。

### R3999：An exact universal spectral multiplier on the original Amice measure for the entire primitive-shell deformation

完整 primitive 壳变形是同一原 Amice 测度乘一个真正解析谱权；单位上的 Ramanujan 读数与横向 log² 权均精确保留。[完整证明](results/R3999-an-exact-universal-spectral-multiplier-on-the-original-amice-measure-for-the-entire-primitive-shell-deformation.md)。

### R4003：Every logarithmic order of the full trivial-tame primitive-shell spectrum survives even after the old depth term is eliminated

真平凡 tame 谱经任意小 wild 盘局部化后仍有不可去对数项；每阶均非零，删除旧深度项也不把它化为原二阶单项。[完整证明](results/R4003-every-logarithmic-order-of-the-full-trivial-tame-primitive-shell-spectrum-survives-even-after-the-old-depth-term-is-eliminated.md)。

### R4007：The true nonlinear ordinary readings are transcendental over the local algebraic closure at every sufficiently small nonzero scale

充分小非零尺度的真正非线性读数及全部平移导数在局部代数闭包上线性独立，排除直接写成有限代数系数 Baker 对数和；原中央阶仍未定。[完整证明](results/R4007-the-true-nonlinear-ordinary-readings-are-transcendental-over-the-local-algebraic-closure-at-every-sufficiently-small-nonzero-scale.md)。

# 同三商有理原点与唯一分歧 CM 点在 Gross 商上相等

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。设 $p>37$ 且 $p\equiv5\pmod{24}$，且 $3\parallel p+1$。令 $K=\mathbf Q(\zeta_3)$。设非 CM 椭圆曲线 $E/\mathbf Q$ 在 $p$ 的实际非裂正规化子商域为 $K$，$J=j(E)$ 不是有理立方，且 $K(\sqrt[3]J)$ 等于其实际模 $p$ 旋转域的唯一三商。取[有理图曲线](2026-12-07-a-genuine-rank-zero-gross-quotient-on-the-original-diagonal-cubic-curve.md) $X$、有理原点 $x$、在 $K$ 上的相对甲板作用 $u$，以及由三份 $u$ 平移 Gross 商联合给出的有理最佳商 $\pi:J_X\to C$。[歧点计算](2026-12-07-the-original-diagonal-cubic-integrality-from-a-ramified-cusp-class.md)给 $X\to X/\langle u\rangle$ 在尖以外仅有一个歧点 $P_*$，且 $j(P_*)=0$。唯一性及 $u^\sigma=u^{\pm1}$ 说明 $P_*\in X(\mathbf Q)$。则
$$
                         \pi\bigl([x]-[P_*]\bigr)=0.
$$
这里是次数零原始除子的等式，无须先乘尖除子的次数，也无须假定 $3\nmid h(-3p)$。所得特定纤维随 $p$ 变化。

## 两点在同一个带标记超奇异纤维

据 [R2](../results/R2-exact-tate-local-criterion.md)，$J$ 在 $p$ 整。据 [R66 §2](../results/R66-cubic-conductor-nonvanishing-and-tate-primes.md)，射影 $p$ 惯性在旋转群 $C_p$ 中的指数为一或三，后一情形取得好约化的驯分歧指数为 $e=3$ 或 $6$。若指数三，则旋转三商在 $p$ 未歧。$K_p$ 为未歧二次域，含 $\mu_3$，因此 $3\mid v_pJ$。但 $e=12/\gcd(v_p\Delta_{\min},12)$ 使 $3\nmid v_p\Delta_{\min}$，与 $v_pJ=3v_p(c_4)-v_p\Delta_{\min}$ 矛盾。故惯性为全旋转群，其三商在 $p$ 分歧，$3\nmid v_pJ$，从而 $J\bmod p=0$。

在同一几何 Weil 配对分量将 $x$、$P_*$ 提到完整 $3p$ 层。其 $p$ 处朴素 Drinfeld 模型中的几何约化可取为同一超奇异点 $s$。理由是 $p\equiv2\pmod3$，故 $j=0$ 超奇异，其几何点上的完整 $p$ 基只能是零对。两套三标记的行列式已取相同，故相差 $\mathrm{SL}_2(\mathbf F_3)$。图群包含 $(Q_8,1)$，而 $j=0$ 特殊纤维上的三阶自同构在 $E_s[3]$ 给非平凡三幺幂，因为 $\zeta_3-1$ 的范数等于三，不能被三相除。它和 $Q_8$ 生成全部 $\mathrm{SL}_2(\mathbf F_3)$。改选代表并作该几何自同构后，两三标记相同；$p$ 端仍是零对。

## 主系列在横分量上的限制

在固定 $p$ Weil 配对分量应用 [Edixhoven–Parent，§§2.1、2.2.1、2.2.3](https://ems.press/content/serial-article-files/26594?nt=1)，其辅助素于 $p$ 的细结构取完整三标记。经驯基变换，$s$ 上出现 Drinfeld 分量 $D_s$，其光滑射影模型有仿射式
$$
                              X^pY-XY^p=1.
$$
$s$ 的逆像由这一分量及其接点构成；进一步基变换并取正则模型只在这些接点插入射影直线链。这里保留固定的三标记及 $p$ Weil 配对，不将不同超奇异点的横分量混用。

取 $U=\{(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}):a\in\mathbf F_p\}$。其在 $D_s$ 上的作用在合适坐标为 $(X,Y)\mapsto(X+aY,Y)$，不变量函数域为 $\overline{\mathbf F}_p(Y)$：第一式给扩张次数至多 $p$，且已有 $p$ 个不同自同构。所有 $\mathrm{SL}_2(\mathbf F_p)$ 共轭的 $U'$ 因而也有 $D_s/U'\simeq\mathbf P^1$。取一枚 $\ell\ne p$；平均幂等 $e_{U'}$ 在 $H^1(D_s,\mathbf Q_\ell)$ 为零，因为对应的推拉经过该有理曲线。这对野阶 $p$ 的商亦成立，几何商推拉正是群元素求和。

完整层的 Gross 商及其全部 $\mathrm{SL}_2(\mathbf F_p)$ 平移组成的等型目标，在 $p$ 的完整一级型是分裂主系列 $\mathrm{Ind}_B^{\mathrm{GL}_2(\mathbf F_p)}(\alpha,\alpha^{-1})$。$\alpha$ 为分歧四次角，主系列在 $\mathrm{SL}_2$ 上可分裂，以下无需不可约。其全空间由所有 $e_{U'}$ 的像张成：支撑在 $B$ 陪集的基向量被 $U$ 固定，$\mathrm{SL}_2$ 传递置换射影直线的其余支撑；陪集上的对角角取值只改变非零倍数。对任何等型商，此生成性保留。目标具有潜在好约化，因对于 $\ell\ne p$ 原规范 CM 角色在 $I_p$ 上有限，无幺幂部分。经共同有限扩张取好模型，完整层到等型商的映射在半稳定模型光滑处按 Néron 性质延拓，并可延拓过接点：解消图像的基点只加入有理例外曲线，它们到好约化阿贝尔簇全为常值，故在原连接纤维上有同一值。因而在 $D_s$ 上诱导的同态，其 $H^1$ 拉回在上述所有 $U'$ 平均像上均为零，故在全目标上为零。曲线到阿贝尔簇若为非常值，则所生成的非零商给非零的 $\ell$ 进 $H^1$ 拉回。于是该映射在 $D_s$ 及相连有理链上为常值，投到原 $C$ 后亦然。

选同一完整层基点定义 Abel–Jacobi 映射，再取上述两提升的差。基点项消掉，两个实际像在好特纤维上相同，故 $\pi([x]-[P_*])$ 专化为零。此点属于 $C(\mathbf Q)$，前述 Gross 商的 $K$ 秩为零；对任意 $\ell\ne p$，$I_p$ 的一枚平方在该原等型 $T_\ell$ 上为 $-1$，而对 $\ell=p$ 可改用三处的四次 CM 惯性平方。$K$ 在 $p$ 未歧且三处的 $K$-惯性已在原稿单独核过；这里点甚至在 $\mathbf Q$ 上，所以只需全 $I_3$。这证明其阶整除二。好约化专化在素于 $p$ 的挠上为单射，等式成立。

若不同于 $p$ 的素数再给原标记与一个指定 CM 标记相撞，则上述等式可以在该素数代入同一除子。尚缺足以迫使所有实际非 CM 原点不存在的另一处特化或特征零纤维定理。

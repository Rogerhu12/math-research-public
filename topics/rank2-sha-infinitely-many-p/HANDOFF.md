# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：f87277b54fde669563987552dce27a3b3cada178

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。主曲线 $E_{225}:y^2=x^3+225$ 的代数秩与解析秩均二。89 主部为零（R1516），17、29、41 主部有限（R1568）。有限检验不代替无穷命题。完整入口见 [open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)。

## 原曲线的共同标量

R3301、3305、3309、3313 对所有辅助良素数 $q$、研究素数幂 $p^a\mid q-1$ 给
$$
H_q(g)=c_p\mathcal D_{q,p^a}(g)\pmod{p^a},\qquad
v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty].
$$
$\mathcal D$ 来自同一固定半阿贝尔一动机；在原两点的恒等 Frobenius 单位楔支是单位。无限主部对应 $c_p=0$。须证明无穷多个 $c_p\ne0$，或将它们定标成固定非零有理数。R3325、3329 的完整分布和速度对任意这些长度均成立。

## 同一整全局格内的原始导数

R3880 用真正满足 tame 条件的固定三重积同时实现原物理极点投影和广义 Kato 类；两者尚差原未知比例。R3884 在固定秩零 $Y$ 的交叉对角家族实现整个原 CM 点商 $Q_p(T)$。R3888 用同一 Hida 因子的四个非零中心消除变合同周期；R3892 排除零密度异常素后证明局部互反为整同构、参考类本原，原家族为 $Q_p(T)U_p(T)\Delta_{0,p}$，$U_p$ 为整单位。原一导的理想准确是 $(Q'_p(0))$。R3896 可选同一个 adelic Galois 交换子，固定全部原有理点的除点并同时读取所有这些原一导；参考坐标的自由度不迫原一导非零。

[R4112 的两固定曲线](notes/2026-12-14-two-fixed-rational-rank-two-curves-share-one-primitive-diagonal-reference-and-one-good-hecke-operator-measures-both-original-first-derivatives.md)把 $E_{-200},E_{-648}$ 同放进一个固定 $f,X,Y$ 和本原参考，固定 Hecke 观测的真四阶 Hankel 秩为
$$
2+\#\{i=1,2:\Delta'_{i,p}(0)\ne0\}.
$$
其非齐次参考块由 Brumer 对数无条件非零。仍须在无穷多个 $p$ 给第三秩，才能以有限抽屉原理完成；参考的两维不能算第三维。

## 真几何上的指定原分量

R3438、3450 的两个秩零源给 $K(X-Y)G_{225}(z+Y)$。R3454 在精确 Kronecker 行列式商消除两两极点；R3333 证明未取商原核的一维与平衡 CM 矩阵分母高分别至少 $m^{3-\varepsilon}$ 与 $m^{5/2-\varepsilon}$。R3458、3462 给真范数壳和真尖点的非零小子式，仍须保留回到全原符号的求和。

R3466 的原整二阶矩末 Smith 因子为 $\gcd(n,2H_q)$ 和 $n^2/\gcd(n,2H_q)$；R3470 说明全平方自由 Euler 相容仍允许任意原始种子。R3474 真实双素数表和完整 primitive 满秩。R3478 给导出 Euler 面；R3482 三个新一阶角无损回收全部旧表。R3486 证明固定旧空间的二阶标量就是复二阶导数比，秩零单位测试尚不能 Hecke 投到原分量。R3490 使单一物理旧剩余的整个二阶精确为原 $H_q$。

R3494、3498 换到秩二扭 $E_{41}:y^2=x^3-1681x$。在固定属一 $X_0(32)$ 上，保留路径的单旧剩余是整绝对闭圈；其二阶全和读原 $H_q$。真正 q-Hecke 和映射给沿 $\mathbf Q(\sqrt{41})$ 扭下的素于 $p$ 次覆盖，原通常群整分裂注入源 Jacobian。同一个旧直因子内每个预给角箱均有真单位交圈，仍须排除其余全部标签在指定二阶全和中的抵消。

R3856、3860 的真普通 Poincaré 家族保留原两个 Kummer 方向；R3864、3868 的整个秩零 deck 矩阵可逆，但反对角交换子只在核因子，原商相位为一。R3872 的真相对边界可逼近原点，归一幅值仍是原中心；R3876 以固定原点的真倍点上的一个当地 Kummer 类逐位读取原 $H_q$。当地读取尚无独立非零。

## 原整数和有符号行列式

R3903、3907 的单一普通级数共同分母指数精确为原成功中央阶缺额和。R3911 的真正整数兼顾固定复周期与普通精度；R3919 去掉主阶额外成本，R3923 精确得到首个指数节省。R3931 的双零矩将四阶精度窗口减半，却同时强迫对应源系数公共因子。均未给成功素支撑无限。

R3939、3943 的真实 Hankel 行给 $24\log2$ 二次坏素预算。**人工补正项不可用于严格矛盾：它本身已有更大无条件整除量。** 只对未填充原行列式的非零子列求上界。R3947 给原/真秩零参考的全有限处 content 消除；R3955 用真扭点 Hasse 射流得到完整实际格商，目标处仍等价于截断 Smith 格。R3951 的一项真极配置证明逐项绝对值法越过阈值，不对真正签名和给下界。接着研究保留符号的原/参考主子式及余垂直因子。

## 已限定的外部输入和接续

R4100 的原 Euler 原函数具有无界素分母加性单值群，排除所指定有限型平坦 Picard–Vessiot 实现。R4104 的完整普通曲率中固定六阶项与原临界项分属不同坐标。R4108 在保留原两条平凡分次时已有二阶 Witt 提升障碍。不得把这些随 $p$ 的构造当成一个固定连接的全部零曲率。新近 MW 高度非退化论证亦不直接限制额外 $T_p\Sha$。

R3776、3780 已证明固定定标一动机必须容纳两个原有理点方向。R3836、3840 的 Betti/Gersten 类只有相对无穷小实现，绝对有限 Kummer 实现为零。R3867–3899 的 Weber 零及非阿贝尔分歧在原二阶为零时仍成立。旧七幂塔、十三端点、Heegner 分母、正 Hankel/Smith 和绕行整数的原问题保留在 open 与 GAPS；不重复已登记结论。

数学计算只用公开仓库 Actions。终端已恢复；保持部分克隆、每次推送前实际 pull 并检查两个 README，仅保留上方最近读过提交。

## 新增数学结论

### R3514：The original complete cusp cycle on the two-line curve with a fixed rank-zero endpoint and an integral comparison at every good depth

真双线曲面同时给固定秩二和固定秩零端点，原完整圈在一个整退化推前为零，并有惰支上的完整单位参照。[完整证明](results/R3514-the-original-complete-cusp-cycle-on-the-two-line-curve-with-a-fixed-rank-zero-endpoint-and-an-integral-comparison-at-every-good-depth.md)。

### R3518：An independent unit intersection of the entire native tame cycle and its exact elliptic and Prym components on the two-line curve

原完整加权圈有独立 Dirichlet 单位交数，但明确的纯 Prym 圈已可承载该单位；两个旧像及剩余交数分别算出。[完整证明](results/R3518-an-independent-unit-intersection-of-the-entire-native-tame-cycle-and-its-exact-elliptic-and-prym-components-on-the-two-line-curve.md)。

### R3955：An untruncated global lattice quotient with the entire original quadratic unit defect and no exterior good prime from genuine torsion jets of the rank-zero reference

真正秩零参考的同源差分和扭点 Hasse 射流实现完整实际格商，目标坏素的各块为 (Z/p²)^n 且外好素饱和；该目标格与截断 Smith 格相同。[完整证明](results/R3955-an-untruncated-global-lattice-quotient-with-the-entire-original-quadratic-unit-defect-and-no-exterior-good-prime-from-genuine-torsion-jets-of-the-rank-zero-reference.md)。

### R3959：One polynomial family of the original elliptic moments with rational Lattès specializations and a four-digit trace in one unipotent connection

同一原矩多项式的全部非零 CM 特化来自真有理 Lattès 逆支，普通中央四位由同一秩四连接上的三阶参数导迹读取。[完整证明](results/R3959-one-polynomial-family-of-the-original-elliptic-moments-with-rational-lattes-specializations-and-a-four-digit-trace-in-one-unipotent-connection.md)。

### R3963：The full isogeny trace of the original parameter jets reduces to four fixed probes and its trivial component can vanish on the entire tame reading

完整同源迹精确降至固定四个原探针；合法驯提升可使全部平凡分量消失，而其余每个 de Rham 角色仍有单位旧留数。[完整证明](results/R3963-the-full-isogeny-trace-of-the-original-parameter-jets-reduces-to-four-fixed-probes-and-its-trivial-component-can-vanish-on-the-entire-tame-reading.md)。

### R3967：An integral short CM interpolation removes every old pole in characteristic zero and preserves the exact original central moment

线性数量的短 CM 同源及总高线性的整权，在特征零清除全部旧极，保留原中心矩的精确主部及全部其余扭极。[完整证明](results/R3967-an-integral-short-cm-interpolation-removes-every-old-pole-in-characteristic-zero-and-preserves-the-exact-original-central-moment.md)。

### R4112：Two fixed rational rank-two curves share one primitive diagonal reference and one good Hecke operator measures both original first derivatives

两条固定秩二曲线共享同一整本原 Kato 参考和一个固定 Hecke 观测；真实四阶 Hankel 秩恰为二加原非零首导个数，参考二阶块独立非零。[完整证明](results/R4112-two-fixed-rational-rank-two-curves-share-one-primitive-diagonal-reference-and-one-good-hecke-operator-measures-both-original-first-derivatives.md)。

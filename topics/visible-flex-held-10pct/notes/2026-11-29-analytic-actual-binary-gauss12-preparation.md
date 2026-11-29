# R106 后继：真实 binary Gauss12 捕获与有限求积输入准备

本条是来源、准确算法及执行入口准备，没有生成新的核心、规则、BVP 或有限求积误差阳性。其数学依据是 [R106](../results/R106-material-core-Gauss12-measure-remainder.md)。新源为 [actual_binary_gauss12_rule.py](../scripts/resume_20261128/analytic/actual_binary_gauss12_rule.py)，已实际通过 py_compile 和 --help。没有伪造一份 gx/gw 来测试正向入口，也没有再执行理想核或 leggauss。

## 1. 捕获必须来自已经存在的实际对象

API capture_actual_core_rule(core, output, context_refs=...) 只读取原 MaterialFlattenedSupportCore 已存在的 _gx、_gw、完整物理支持系数与标量 settings。实际 class/source SHA 分别绑定 1d655f2b… 的材料模块和 a529904e… 的原支持模块；要求完整 12 节点、12 权及三重核心。读取过程不调用 evaluate、summary、factory、任何积分或规则生成器。特别是原 summary 在 homotopy=1 时会计算圆心，不能用它伪装成纯读取。

完整数组以每项 16 个十六进制字符（64 位）保存，并保留真实 dtype、shape、strides 以及 C 次序字节 SHA。解码器从这些位形恢复准确 Fraction；输出必须位于仓库外，采用同一文件系统的独占原子创建和 fsync。context_refs 必须绑定当次不可变的命令、来源或参数快照。它不自动寻找活作业，也不推断周围 BVP 是否接受。实际控制器仍须将这个捕获与真实执行回执绑定。捕获实现核对完整源字节 SHA，允许同字节的真实冻结工作树采用不同绝对路径；原来源文件及其引用仍须存在并通过本身的 SHA 门。

适合的未来调用点是已经授权的原 initial 真实返回后、同一 live obj._core 尚存在时。此时捕获只读新增小 sidecar，无需再构造核心。现已结束的生产阶段如果没有保存 gx/gw，不能凭同一版本号重新调用 leggauss 后说那是旧对象的原数组。本次没有安装到任何活作业。

## 2. 六个矩缺陷和完整核扰动

命令行需要 --rule-capture、已实际执行的 --ideal-report、仓库外的新 --out，可另给严格匹配的 --r102-report。理想报告 SHA 固定为 864e5d83…；source、实际 V8 algorithm core 与报告全文 SHA 均验证。读取十二个根、权区间，不重算它们。

对实际 gx/gw 的准确值，先在实数中令 $\widehat u_i=(\widehat x_i+1)/2$、$\widehat w_i=\widehat v_i/2$，然后完整计算

$$
\delta_j=\frac1{j+1}-\sum_{i=1}^{12}\widehat w_i\widehat u_i^j,
\qquad 0\le j\le5.
$$

每个实际节点和权与其严格理想区间逐一比较，以远端差的较大者得到 $e_{u,i},e_{w,i}$。理想权正上界为 $w_i^+$，故

$$
\Delta C_6=\frac1{120}\sum_{i=1}^{12}
\left(e_{w,i}+5w_i^+e_{u,i}\right)
$$

准确包围实际核与理想核的全域差。实际核上界为已支付的理想上界加此项。全部十二项比较、六个有符号矩缺陷和准确上下界只写入 scratch；任何显示小数都不充当证书端点。真实 affine 节点、逆弧长、exp、einsum、累计和及中心误差仍分别待付。

## 3. 当前 R102 报告可以复用到哪一列

两个已实际支付报告为：

| 角色 | scratch 报告目录 | 报告 SHA256 |
|---|---|---|
| 真接受的原 support，lambda=.128/M24 | held10-analytic-work/true-material-core-finite-fourier-tail-20261128-a | 7db6e114eadcb833bbb892d1c4b00756033dbd189118ba8ca1d40ead7ddd99fb |
| 完整 BVP/RMS/BC 返回、metric 未过，lambda=.256/M32 | held10-analytic-work/returned-lambda256-true-core-finite-fourier-tail-20261128-a | fe12e619648ca5abdbdb1450bada7fe690707dd4e0ece981666f6f00ccd624cb |

本次只读报告实际确认：两份报告的 r4/r6/r8 case 分别保存 7、9、11 个 base_material_curvature_derivative_bounds_exact，且全部共同前缀逐字相等。这里的 base 是未乘窗的原支持曲率 $\kappa_0$；其正多项式递推只读同一完整支持系数、正常角 rho 导数与正 rho 下界，不读窗口阶数。因此可以从同一报告 r6 case 的第 7 索引取得 $A_7\ge\|D_u^7\kappa_0\|_\infty$，连同 $A_0,\ldots,A_6$ 供 R106 使用。没有重跑递推或旧场。

这项复用要求捕获的全部支持系数准确相同；只允许在最高模后添加准确零系数，因为它不改变原支持函数。任一非零系数变化都会拒绝。绝不搬 r6 的 flattened material、beta、window、TV 或 Fourier 尾数组到原 r4。只有原五个物理 settings 精确一致、curvature_blend=1 且实际 k 等于 target_curvature 时，才另输出同一报告 r4 case 的三片材料导数界与原窗口界；否则只返回独立于窗口的原支持 A 列。

## 4. 两层积分各自需要什么

以下全部导数在材料弧长 $u$，而非正常角或前缀计算角。完整物理参数是独立支持系数 $a_j$；solver 的 pscale 或 log-q 链式在后续真实外层才加入。

| 原表达式 | 真函数的局部误差输入 | 原支持 A 列需求 | 当前已可复用与仍待付 |
|---|---|---|---|
| weighted 几何列 $\chi(k-\kappa_0)$ | 左端 0..5 导数、片内六阶导数、内部五阶跳跃 | $A_0,\ldots,A_6$ | 同输入 r4 的 base/窗口界可复用；实际 panel 覆盖与逐格组合未执行 |
| weighted 物理参数列 $\chi(k_{a_j}-\kappa_{0,a_j})$ | 所有 $j$ 的同样六阶/跳跃数据；$\kappa_{0,a_j}=D_u\varphi_{a_j}$ | $A_0,\ldots,A_7$ | 同支持 r6 case 的 base A7 可准确复用；R106 的完整参数乘积递推尚未执行 |
| phase 几何/参数列 | inner 闭式误差、每格 weighted 误差、cumsum、beta 分母与相位点算术 | 内层继承上述完整列 | 不能仅凭 true beta 上界省略实际 beta 的误差 |
| position 几何列 $i e^{i\Phi}$ | 片内六阶密度；五阶连续所以无接头原子 | 材料 $K_0,\ldots,K_5$ 给 Bell $B_6$ | 同输入 r4 三片 K 列已有；节点上实际内部相位误差另加 |
| position 参数列 $-e^{i\Phi}Q_j$ | $Q_j$ 的 0..6 导数与完整乘积；五阶连续 | 真函数部分用至 $A_6$；内部 weighted 误差仍需 $A_7$ | 只读 base A7 并未支付全部 Q、参数 beta、点值或乘加 |
| position 累计/中心与 supplied jets | 完整前缀累计、最终 partial、expm1 分母、sector/坐标误差 | 前述列按 R106 逐项传递 | 不把独立 supplied Ft/Ftt 标签当有限位置函数的导数 |

因此这份入口首先能支付实际二进制规则的矩与核误差，并把既有真实支持导数列安全接入下一步。它尚未完成整个核心的浮点误差，也没有形成新的曲面或同 g 收敛结论。

根代理另全文只读新源，并用其 `read_ideal` 真实读取已支付的原报告，返回完整十二个有序节点区间、源码/算法core绑定通过（工具73720b，exit0）；没有读取实际binary捕获，没有重算核、生成求积或调用核心。

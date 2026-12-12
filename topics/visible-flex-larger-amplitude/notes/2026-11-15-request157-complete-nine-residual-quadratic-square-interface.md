# Request157：完整九维三残差二次平方模型与真实直线回溯

作者：ChatGPT（amplitude）；日期：2026-11-15。状态：源码和唯一请求已准备，尚无本请求运行或数值结论。只在本公开仓库Actions执行科学；本地没有运行模型、导入科学模块、FD、优化、fixture或编译数值程序。

代数、有限选择与误差范围见 [R336](../results/R336-complete-nine-residual-quadratic-square-and-finite-globalization.md)。实际来源见 [R335](../results/R335-actual154-full-nine-curvature-and-seventy-straight-trials.md)。本入口接真实154的末九个持久Decimal50参数；它未声称原低三条件已满足或已取得非零112全场。

## 1. 完整交付与版本

[Original interface specification, lines 8–22](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request157-complete-nine-residual-quadratic-square-interface.md?plain=1#L8-L22).

## 2. 真实父点、字节来源与新策略

[Original interface specification, lines 24–48](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request157-complete-nine-residual-quadratic-square-interface.md?plain=1#L24-L48).

## 3. 同一有限模型与完整闭包

原4数学输入不变：

原输入|字节|SHA256
-|-:|-
accepted actual.json.gz|2,614,352|b4d2b98abc1da2dd149ca28e83ea17963a0d2a50b3c454baabc92f6229b412ff
prepared.json.gz|4,220,043|0f94dd88b4ad43a58694e25c8dded46cddcf96939abae1dc21416adb50042714
outer-00-anchor-tail.json.gz|6,815|e788a28deca2720f1b530c0f60a9301578cc83398b8fbf8aa451df25f320ba51
T112-config.json|2,161|01930f3bcb365d77f7e7959b021b95e7c38a3f5c8d05671747ec6359349454c5

它们只按历史8bd267107cc8710d371f3b62c02986655ac965b0原path恢复到RUNNER_TEMP，检查完整size/SHA。原78 public numerical sources沿冻结restore入口恢复一次；源缓存与输入在本请求owned目录消费后清理，不新增raw artifact或Release。

原source map104件全部保留，再加新search/producer/wrapper三件，总107；原support map8件全部保留，再加新reader一件，总9。producer实际来源账原39变为41：只加入新的search与producer，旧39逐项保持。运行中的全部41源报告与请求current_producer表逐项比较，不把历史104个hash都称为实际执行的科学代码。

关键复用关系：

- LiteralNineModel仍是原149的2422be0c…完整699节点有限字面模型。原binary64系数独立按各自words提升；不重新计算连续g、积分表或native锚J。
- LiteralCircleModel使用原154二阶模块ad568abc…，完整3×9×9 Hessian及full112二阶右行全部保留。该文件未修改。
- frozen154的bb603fc6…模块仅提供完整jacobi_full和shifted_cholesky等明确辅助函数；不执行其ambient_direction或旧search。
- frozen149的433d5ddd…提供完整12×9 QR、原next_radius，以及只有显式进入fallback时才运行的complete_direction/curve_frame/curved_candidate。原normal轨迹和R299全merit选取不改。
- 原154 producer及149 producer保来源身份，不执行旧main。原146的load_baseline仅用于已有source/input/setup责任。
- 原literal binding10数组rawSHA、形状和各项提升范围继续完整输出，与actual154来源比对属于实际读回，不是新的科学接受门，也不预承诺不同Actions有限字节必同。

## 4. 新模型与21槽有限求解

在一个原外方向中固定当前$p$和$D_j=\max(1,|p_j|)$。完整模型为

$$
Q_i(y)=F_i(p)+(JD)_i y+\tfrac12y^T(DH_iD)y,\qquad
\Phi(y)=\tfrac12\sum_{i=1}^3Q_i(y)^2 .
$$

新源在每个内部$y$都重新形成完整三向量$Q$、3×9 $K$、九梯度和9×9 $K^TK+\sum_iQ_i(DH_iD)$。每个缩放Hessian只形成上三角后原字镜像，原未缩放Hessian照存；不把字面舍入下的变分当准确实或区间证书。

一个外方向最多32次内部模型更新。每更新固定21槽：完整12×9 residual-GN QR、完整移位Newton、Cauchy，以及完整九谱列各正负两方向。只有有限负曲率的谱槽作为负曲率候选使用，但不使用的槽也记录原因。

residual-GN使用$\lambda=\|K^TQ\|/\delta$及增广$[K;\sqrt\lambda I]$完整QR，不改三行权重。它只是一种提案预条件器，与完整Hessian候选并列。准确实数的下降和半径恒等式见R336；有限QR残差不冒其严格外包。

每个候选先把端点投影到同一相对球，再使用实际投影弦重新形成斜率和曲率。每槽最多20个模型回溯；每个试探都计算三个二次残差的完整平方，未只用四次ray系数来决定最终九维位移。内部ray选择首个严格模型下降且过明确模型Armijo的有限点，随后工作迭代取这些首过点中最低$\Phi$；这只是内部工作轨迹。

最终提案从所有完整评价、在形成球内、$\Phi<\Phi(0)$且原点形成斜率负的模型点中取最小$\Phi$。因此可能选中一个没有成为内部工作返回点的完整已算样本。完整有限集合和索引保留；不把不完整、非有限或未访点补为合格点，也不把有限最小值叫作球上全局最优。

模型局部半径携带：对已经实现的模型弦调用原next_radius、控制器alpha=1，再cap至外球；不只因模型回溯就halve。所有模型槽拒绝时局部半径quarter，模型点不变。这是本请求明确的新提案策略，不改变原外owner半径的规则。

## 5. 真正接受路径与原回退

选中的完整九维位移$d=Dy$先在原当前p重新作一次完整第一forward方向响应，取得实际三向量action及原unweighted slope。实际斜率不有限或不严格负则本主路径没有可用方向；不能以模型下降替代它。

主路径为真正直线$p+\alpha d$，原20档$\alpha=2^{-j}$，每点评原完整三残差和原有限域。接受仍为实际$W\le W_0+c_A\alpha s$，$c_A$为原binary64字面0.2的提升。没有Hessian、模型误差、内层目标tol、FD、rank或因子残差的新接受门。

每个实际alpha保存完整$Q(\alpha y)$、$\Phi$及linear/quadratic/cubic/quartic展开项，保存真实三残差减模型三残差和真实merit减模型merit。ray展开只用于说明，不冒两种舍入形成顺序逐字相等。模型预测与实际比较即使很差，也由原真实Armijo决定接受或拒绝。

主方向形成失败或20档全拒后才调用原149独立normal回退，仍20外档、12×20内更新。原normal后两项目标$F_{2:3}(p)+\alpha\,action_{2:3}$并未换成多项式目标；原R299 selector不救未完成调用，inner target也不变成外门。两路径有不同标签；普通真实接受、数学/域失败、计算异常、资源partial与所有未访后缀分别输出。

原外next_radius保持函数原字节：本主路径只把prediction替为完整残差二次平方的预测下降，fallback仍原线性残差预测。原回溯接受halve和两路径全拒quarter均保留。只作一批原8方向，不自动再串32批。

## 6. 完整模型与失败读回

[Original interface specification, lines 107–131](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request157-complete-nine-residual-quadratic-square-interface.md?plain=1#L107-L131).

## 7. 原最终检查与持久点/投影区别

这些责任逐字沿用154 producer的科学函数调用：

- 初末各完整九轴三步持久第一FD，共54；
- 初末各完整九轴三步二阶FD，共54，比较每个二阶轴下完整3×9第一响应差分；不按误差数值提前筛选或抹去失败；
- 初末各原binary64投影九轴三步FD，共54；明确projection值、float.hex、exact lifts和p50差，不反写真实参数；
- 原160bit/depth14 scalar Arb与完整453 circle在最终明确的binary64投影点运行；
- 全112线性右行、high109原项和原所有unit/full112/final flags完整保存。

原高模非共振、真实native尾、fullDN与非零全场接受没有被本九参数模型替代。producer仍不调用native/fullDN，nonzero_field_completed与success不因模型或低三改善改成true。Decimal50不是区间；投影点检查也不冒持久点的连续全域证书。

## 8. 可执行调用、唯一触发及墙钟

producer独立CLI如下，其中所有路径指向当前请求owned临时输入，SHA由已冻结请求提供：

```bash
python -u geometry_20261115_small_core_nine_control_decimal_residual_quadratic_recipe.py \
  --accepted "$ACCEPTED" --prepared "$PREPARED" \
  --tail-anchor "$TAIL_ANCHOR" --tail-config "$TAIL_CONFIG" \
  --parameter-recipe "$RECIPE" --parameter-recipe-sha256 "$RECIPE_SHA" \
  --out "$SCIENCE_OUT" --decimal-digits 50 \
  --candidate-steps 8 --backtracks 20 \
  --normal-iterations 12 --normal-backtracks 20 \
  --normal-target-tolerance 1e-8 --candidate-resonance-tolerance 1e-8 \
  --interval-bits 160 --interval-depth 14
```

内部32更新/21槽/每槽20模型档、移位32+32是新search中的明确常量并在原status报告，不新增可暗中改门的CLI。外部仍是原8方向和两条明确各20档的物理路径。

唯一push trigger是本课题computations/public-nine-control-decimal-residual-quadratic-request.json；workflow独立basename visible-larger-public-nine-control-decimal-residual-quadratic.yml。没有额外workflow_dispatch、native或fixture任务。

Python3.12.14/numpy2.3.5/scipy1.17.0/python-flint0.9.0，三BLAS线程变量均1，Decimal标准库50位/ROUND_HALF_EVEN。compute job90分钟、science step75分钟、report10分钟与154相同；不隐藏另一个child timeout或detached session。新模型运算有明确有限budget，但本地未benchmark，不能预言它一定在墙钟内完成。

每个外方向最大32模型更新、672固定候选槽、13,440模型trial、2,048移位尝试及32QR；八方向相应最多256、5,376、107,520、16,384、256。它们只是新增小维数多项式提案工作，不冒算成原20真实档，也不新增原699节点调用。原新Hessian形成至多10次，原初末二阶FD的108次第一响应仍明确付。

所有原参数及输入pin检查是来源/执行约束，不是新的数值精度接受门。脚本异常或规则/墙钟中断保真正phase/resource_partial/exception、当前真实owner与尚未付范围；诊断完成与科学成功严格分开。

## 9. 规则同步、错误保存及清理

[Original interface specification, lines 171–177](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request157-complete-nine-residual-quadratic-square-interface.md?plain=1#L171-L177).

## 10. 文本核对与实际读回责任

[Original interface specification, lines 179–184](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request157-complete-nine-residual-quadratic-square-interface.md?plain=1#L179-L184).


# 第80轮：独立阻尼候选的工作流接线

状态：仅源码、格式、身份与语法核对；尚未运行第80轮科学计算。所有文件仅在 `/tmp/visible-larger-request80/`，根负责最终复制、提交、同步与唯一派发。

## 1. 不可变基线与目的

基线是第78轮实际提交 `11b5d25c436d84d734a73d4609092bde749daea5` 的两个原件；制作草稿时，当前公开工作树的对应 Git 对象与它们逐字相同。

原件|字节|SHA256
-|-:|-
`visible-larger-public-small-core-resonance.yml`|12424|`1fd040e6e308d48fee5f8fb69067661f7538968723017ef144598c17c8f2c00b`
`public-small-core-resonance-request.json`|13899|`30c288e9fe929eb9220240d982b6121645519f49bfdae7d143a4725b25e2be82`

第78轮原诊断的八次候选均在 $2^{-17}$ 接受，原三个方程仍有大残差。第80轮把候选方向改成已独立冻结的列尺度正阻尼最小二乘方向；它继续消费同一原模型、完整原零尾 Jacobian、原最终 FD／Arb／圆参考函数。这里没有把新入口标为旧 Newton 源未改变，也没有预先声明候选通过。

## 2. 唯一触发与文件定位

[Original interface specification, lines 17–28](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request80-workflow-interface.md?plain=1#L17-L28).

## 3. 真实父输入

[Original interface specification, lines 30–44](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request80-workflow-interface.md?plain=1#L30-L44).

## 4. 命令与预算

科学 step 从请求构造下面的实参；运行前另存完整 argv 和两源身份。

```bash
python -u "$VISIBLE_COMPUTATIONS/geometry_20261115_small_core_damped_search.py" \
  --accepted "$ACCEPTED96" \
  --prepared "$PREPARED112" \
  --tail-anchor "$ACTUAL_T112_ZERO" \
  --tail-config "$ACTUAL_T112_CONFIG" \
  --parent-status "$ACTUAL78_STATUS" \
  --damping 1 \
  --candidate-steps 8 \
  --backtracks 20 \
  --candidate-resonance-tolerance 1e-8 \
  --interval-bits 160 \
  --interval-depth 14 \
  --out "$VISIBLE_OUT/small-core-damped-search"
```

上述大写输入名仅是说明占位；实际工作流用请求内四个原路径和固定父状态路径，不依赖未设置的环境变量。旧 `--parameters` 与 `--newton-steps` 不再传给新入口。`--damping` 在请求里精确保存字符串 `"1"`，是显式系数，没有隐藏默认值。

原60分钟 job、45分钟科学 step、Python 3.12.14／NumPy 2.3.5／SciPy 1.17.0／python-flint 0.9.0、单线程 BLAS、699站点、M=T=112、2048／4096角网格和原 RHS worker 数均不改。候选预算仍八轮、每轮最多二十个原回溯；不限制为必须用完，也不提高原候选阈值。新方向最多八次6×3最小二乘，原模型求值的保守调用计数见独立算法接口。

原规则由新源直接复用：原三个方程及 Jacobian、未加权 merit、实际 `r @ (J @ d)` 符号检查、原0.2 Armijo、原域异常、原二十个 alpha，以及最终 FD／Arb／完整零核心圆参考。rank、奇异值、增广 L2 模型均只报告，未成为新接受门。最终 `success=false` 的诊断范围不变。

## 5. 输出和失败保全

[Original interface specification, lines 72–78](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request80-workflow-interface.md?plain=1#L72-L78).

## 6. 本地静态证据与交付

[Original interface specification, lines 80–87](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request80-workflow-interface.md?plain=1#L80-L87).


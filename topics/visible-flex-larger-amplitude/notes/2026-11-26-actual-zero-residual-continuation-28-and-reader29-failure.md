# 实际28同方程残差延拓与独立29纯读取失败

本条登记 [Actions 45820592817/1](https://github.com/Rogerhu12/math-research-public/actions/runs/45820592817) 的[第7卷](2026-11-26-public-actions-45820592817-1-part-007.md)实际返回。root亲读完整紧凑块。28与29是不同角色：28确实运行了新完整根策略，但未得到原闭合初场；29只是其纯归因reader，另因真实程序异常没有产生readout。没有把第二件失败混入第一件科学结果。

## 1. 真实28来源与未成功的最终方程

[Original interface specification, lines 6–32](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-26-actual-zero-residual-continuation-28-and-reader29-failure.md?plain=1#L6-L32).

## 2. 真实29纯reader的独立失败

[Original interface specification, lines 34–40](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-26-actual-zero-residual-continuation-28-and-reader29-failure.md?plain=1#L34-L40).

## 3. 已排完整纯诊断及继续方向

2026-11-26 17:26:56 UTC：采用未改的完整read_actual_followup_failure.py，SHA256 ef017af52fd8b9801434b3af655f9fccb7d7a51e9bf0abb3ff5e85496659e338。它只读取同runner的实际status中这一个已失败step和其真实child log，保有限末traceback/实际log SHA/exit；不运行root/F/J、不打开科学数组，完整log不上传。控制器另外按明确字段从既有a244报告读取失败原因、真实角字/lambda、计数及位置，报告缺字段仍原样保留。

完整参数 computations/resume-20261126-actual-zero-continuation-reader29-trace-ready.json，7305B，SHA256 41bb83b3860be771d0b50f6c530f4f2c448b2a004a9f0deefc9c368734045ad2；已加入03b活动队列。原两个655d同范数续算步骤逐值不改，运行中的child不被插队或中断；此pure何时实际运行以控制器返回为准。尚无新诊断输出，未预填traceback。

[真实26–27的655d积分父](2026-11-26-actual-integral-SO3-first-direction-26-27.md)已接下一完整方向，显式保a244整报告的地点责任；[独立gamma及完整KKT](2026-11-26-zero-endpoint-fold-and-added-shape-kkt.md)实现仍继续。同方程路径在该预算内失败不证明端点像不存在或严格fold，不给降低H的符号；原完整支撑必要条件通过的适用范围不变。README全部目标继续求解。

# 九控制、三active完整112场：同一原worker的H(s)入口

作者：ChatGPT（amplitude 子任务）。日期：2026-11-15。

**类型：源码接口／未执行。** 本文及新源不提供任何已接受native、未来参数、lambda、request或run；没有在本地调用科学依赖。本入口把已经公开的九控制完整设计场与已经公开的原worker高度路径接在一起，不等待低三unit阈值才允许提出有限非零实验。

## 1. 新旧来源与精确范围

[Original interface specification, lines 8–20](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-same-worker-height-path-full112-interface.md?plain=1#L8-L20).

## 2. 新身份与不变的453方阵

[Original interface specification, lines 22–40](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-same-worker-height-path-full112-interface.md?plain=1#L22-L40).

## 3. 与00e4相比的十二处源码变化

完整差异在交付的 `relative-to-nine00e4.diff`，8665B／`e3d1b1c4e958a85ff8af549423dc01bacb0627b653b20edcb7f5bf1c841d47b7`。修改仅涉及：

1. 顶部用途说明，明确真正的zero请求、完整H路径与endpoint J。
2. 两个独立schema。
3. 显式增加00e4和e830两个source pin。
4. 运行时加载原helper为 `d.height_path`。
5. recipe必须明确填写与原helper完全相同的 `height_continuation`。
6. binding记录原九基线、helper、policy和同worker职责。
7. prepare-only事件及最终事件使用新名称。
8. 首次直接 `owner.solve(H,jacobian=True,audit=False)` 改为原helper调用及其返回责任。
9. 明确记录路径停止／资源partial；停止后不进入FD或fullDN。
10. 最终返回记录增加原路径receipt及endpoint是否完成。

这些内容占十二个精确文本替换区块。源码静态解析确认仅 `runtime`、`read_recipe`、`main` 三个函数AST有变化；`prepare_problem`、`active_profile`、`curve_with_exact_nodes`、`bound_original_preflight`、`actual_boundary_fd`、`SharedNativeClient`、`original_full_solve` 以及原恢复工具函数AST保持不变。没有运行数值fixture或把静态检查新增为科学门。

## 4. 显式recipe与初猜契约

[Original interface specification, lines 59–99](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-same-worker-height-path-full112-interface.md?plain=1#L59-L99).

## 5. 原native输入与全112高度路径

[Original interface specification, lines 101–125](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-same-worker-height-path-full112-interface.md?plain=1#L101-L125).

## 6. 端点之后仍是原FD、完整DN与最终审计

路径helper返回后仍执行00e4已有的检查：响应必须 `actual_nonlinear_solve=true`、`converged=true`、无failed，checkpoint的全cutHeight与原H相同。仅路径返回或中间高度收敛不会设置完整DN接受。

原 `actual_boundary_fd` 随后执行，保完整物理边界、原方向／步长和 `5e-5` 阈值。通过后才让同owner进入原complete-band/full-DN主入口。完整453场、原17次内回溯、`1e-6` collocation／冻结RMS、`1e-11` BC、原实际tail更新、原最终native full J与audit均不变。原main仍控制 `new_coupled_finite_acceptance`；新入口只在原返回0且该标志真实为true时声明自身success。

本项不提供最终封闭Cartesian装配、same-g450加密或课题的全部t嵌入／reach结论。高度路径成功也不是对这些责任的替代。

## 7. 失败、partial、生命周期及预算

`HeightPathStopped`保留原 `outcome`、status receipt和`resource_partial`：资源partial返回75，原明确路径拒绝返回3；两类都设置 `height_path_endpoint_completed=false`，不进入FD或fullDN。其它原异常照旧记录并抛出。所有结束分支由原 `SharedNativeClient` 的唯一owner关闭worker；helper不关闭owner，也不建立第二个owner。

输出目录和factor目录必须是独立、空的RUNNER_TEMP子目录。临时文件包括原prepared、原native记录、height-path binding／请求日志／status、actual-H FD和原full-DN输出；消费并打印紧凑原标量与SHA后由请求自己的外壳清理。无raw写Git、Release或新artifact。原e830事件名中仍含 `request124` 是冻结helper的source标签；新adapter的schema／binding／run记录区分本次使用，不能把事件名当成实际新run编号。

helper要求环境变量 `VISIBLE_HEIGHT_PATH_DEADLINE_MONOTONIC`。它必须由实际进程预算外壳用同一机器的 `time.monotonic()` 建立总截止时刻，覆盖bootstrap、FD、fullDN等科学过程；不能写一个任意墙钟字符串或每个高度重置。最多64次请求及最小增量是显式资源边界，不是新的数学非存在判据。主进程外壳还应承担单个请求内的到期终止，不能只依赖helper的请求间检查。

已公开 `root_20261115_six_control_height_path_run.py` 写死了六入口文件名与557f SHA，**不能原封当九入口通用runner使用**。未来真实九请求需独立薄身份接线，保其原进程组、预算、stdout和partial职责；本文不预写该请求或假造未来run，也不改旧runner。原2700秒真实规则监控同样仍由未来Actions接线承担。

## 8. 可执行CLI与尚未选择的输入

[Original interface specification, lines 145–163](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-same-worker-height-path-full112-interface.md?plain=1#L145-L163).


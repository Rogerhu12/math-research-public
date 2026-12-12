# 九控制H(s)完整112场的独立进程外壳与原字段读回

作者：ChatGPT（amplitude 子任务）。日期：2026-11-15。

**类型：源码接口／未执行。** 本项只接已冻结九H适配器的真实身份，没有选定九参数、lambda、来源末点、request或run。没有运行native、科学模块、进程外壳或reader，也不把旧六控制124或任意失败记录改名成九控制成功。

## 1. 冻结文件与来源

[Original interface specification, lines 8–19](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-height-path-runner-and-readout-interface.md?plain=1#L8-L19).

## 2. 外壳只替换入口身份

[Original interface specification, lines 21–55](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-height-path-runner-and-readout-interface.md?plain=1#L21-L55).

## 3. 总预算、真实规则监控与临时树

外壳在启动子进程前，以同一进程的 `time.monotonic()` 和请求中显式预算建立 `VISIBLE_HEIGHT_PATH_DEADLINE_MONOTONIC`。原helper用此截止检查请求间剩余时间；外壳同时监控整个子进程，覆盖单个native请求内、实际H FD和后续fullDN。未来请求应把所声明的科学预算与helper policy的18000秒口径明确一致；外壳沿原124只验证预算为显式正整数，不暗加一个新的数值阈值比较门。

科学子进程保留原独立进程组；外层规则runner的TERM由本wrapper转发到该组，涵盖native Node后代。到期／外部中断分别保留 `wall-clock-budget-partial`／`external-interruption-partial`，不伪写数学拒绝或accepted。需要KILL时仍沿原8秒等待责任。stdout／stderr边读边写临时日志并原样传到Actions日志；错误标志写入 `stdout_copy_errors`。

原四输入字节和两个ready环境槽必须在启动前真实恢复。科学output和factors分别位于本请求 `out/science`／`out/factors`，不预先创建适配器要求空的新子目录。wrapper自己保留 `process-status.json` 与科学日志的实际SHA。所有运行数据只在RUNNER_TEMP；readback及必要终态标量／SHA进入日志后，未来workflow才清理该请求自己的可重生树，不删其他运行或只读原来源。

2700秒真实pull／README检查仍是未来workflow外层原规则runner责任。两份新源没有新增Git、网络、上传、数据归档或dispatch操作。

## 4. 九控制原字段reader

[Original interface specification, lines 67–92](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-control-height-path-runner-and-readout-interface.md?plain=1#L67-L92).

## 5. 90KB协议及不能混淆的完整性

正常原输出由以下标记包围：

```text
BEGIN_NINE_CONTROL_HEIGHT_PATH_SCALAR_SUMMARY
<一份compact JSON，不含人为补齐的缺失阶段>
END_NINE_CONTROL_HEIGHT_PATH_SCALAR_SUMMARY
```

身份事件为 `nine_height_path_scalar_summary_identity`；SHA范围是compact UTF-8 JSON本身，不含分隔换行。GITHUB_OUTPUT仍为 `scalar_summary`、`scalar_summary_bytes`、`scalar_summary_sha256`。

源沿原124保留90000B上限与显式缩减顺序。过大时先输出各section字节数；保全部bootstrap primary行，细节改为计数／SHA并将 `summary_complete=false`，不会默删后仍声称complete。若继续过大，按照原次序压缩具名sections，最终给小失败对象。该过程不新增科学门，也不把传输缺口算成native失败。

完整bootstrap请求事件仍由未改的e830 helper在compute时原样打印；reader减小report不能使已保留compute事实改名为“独立全文原数组核验”。完整factor未由reader读取时不声称factor审计；已有文件身份只覆盖实际列明的JSON／日志。对于原fullDN日志中未打印的临时raw，摘要只保其来源和hash，不能声称已永久保存。

## 6. 未来真正accepted九H产物与450父合同

0433的原writer将 `prepared.json.gz`、pending、`driver-status.json`、真正的 `actual.json.gz` 绑定到

```text
schema = nine-control-height-path-three-active-nonzero112-complete-physical-DN-v1
source_sha256 = 0433e1014a4d55ca52554ec5b17e9afa1d01a3b8e376d2afda890b26c35aa924
```

顶层 `nine_control_full112_implementation` 保留原input／recipe／全部source闭包／九参数／固定六shape／三active／453行列责任；新增 `original_00e4_adapter_baseline_sha256`、e830 helper SHA及POLICY、同owner职责，只有endpoint真实完成才加入 `completed_height_path_status` 原receipt。原fullDN核心生成的最终response／audit字段不改，只有它实际接受才由adapter声明success。

真正actual还保 `complete_scalar_profile` 的新九族schema、完整冻结九参数，`original_metric_identity.schema=nine-control-material-metric-v1`，原物理cut审计及最终native责任。后继same-g450应显式接受这个新producer及其真实source/binding，不能把字段改回00e4身份去绕旧硬锁。本文未声称当前已经存在这样的accepted文件。

以上三源及两接口可先公开作为无请求的可执行准备。任何未来run仍要单独选择实际九参数、正lambda、预算及来源，执行原完整门；不从本接口、流程exit0或H路径中间收敛推断最终闭曲面完成。

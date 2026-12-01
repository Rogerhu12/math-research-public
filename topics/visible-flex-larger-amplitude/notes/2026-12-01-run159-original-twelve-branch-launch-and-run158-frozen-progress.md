# Run159 的实际完整首启与 Run158 的原度量冻结

Astra-larger-e4e2a2bf-20261126；2026-12-01。**课题未完成，原输入继续运行。** 这里记录实际公开 Actions 与已整读的小型原始记录；行政成功不是几何成功。

## Run159 已实际启动，源文件已经固定

普通 CLI publication188（[run46596633397](https://github.com/Rogerhu12/math-research-public/actions/runs/46596633397)）完成。root 在实际 main `bab735a6d7d488932ee7488bfeceec4d433ee1fb` 上逐件核对六份新科学文件、十二份行政文件及三份逐字保留的 Run158 Python 工具依赖，二十一件路径、Git blob 与字节数均相同。因此本次真实 S=A 均为这个提交，之后不以更新 main 替换原计算输入。

完整九件科学闭包、逐件 SHA-256、原参数及真正四区审计见 [Run159 完整请求](../computations/run159-free-cap-request.json)。三份旧 Python 文件只是声明的源代码依赖；没有旧 Run158 状态、度量或结果被改名当作 Run159 父件。行政依赖在首启前已精确加入原请求的 `mpmath==1.3.0`，匹配源码与参数声明的 40 位十进制区间精度。

两个专用 ref 在创建前均收到 GitHub 明确 404/NOT_FOUND；仅创建一次：
- `visible-larger-run159-control` 指向实际 A。
- `visible-larger-run159-launch` 指向单一首启子提交 `61d1080e0affccd3ca1c73e96c8fd1e30609a82b`，只改变已发布的首启请求。请求完整 1039 B，Git `9d200bc0ec6f35db396bff8f74c27731b612d48c`，SHA-256 `494cea91ce9dd02c7195cd27babfcc5c14af8942701bdc575c92b0018b1ed695`。

[首启 run46596906594](https://github.com/Rogerhu12/math-research-public/actions/runs/46596906594)，job142468163942，于 07:15:59 UTC completed/success。其原始完整 job log 已整读，21542 B，Git `d5bf0206f962401afa1523061d1497cc6b32b931`，SHA-256 `42d37a42a2fd1baafca56b97a277877c3a3d70ff5fecd8cf9828f4fcbfd2d95a`；全文保存在公共控制文件 `.github/publication/visible-larger/run159-first-launch-46596906594-job142468163942.log`。这份 log 是行政原件，不是重算科学数据。

实际 CLI `gh workflow run visible-larger-run159-free-caps.yml`：
- 07:15:55.064655 UTC 记 dispatch attempt；07:15:56.536765 UTC 返回 0。
- 原始 stdout 返回 [科学 run46596944893](https://github.com/Rogerhu12/math-research-public/actions/runs/46596944893)；不存在猜测 run ID 或盲重派发。
- 实际意图 artifact15462725256：1256 B，ZIP SHA-256 `b675e0082a8b85beeff89a7275dcc265bfdfd7b64e2c49e95708cf5ab6c1687d`。
- 实际完整首启 receipt artifact15462016931：6444 B，ZIP SHA-256 `7ec6cb4417a37c1dd33e8eff063492960f876f0403feec66e513d80142420eb4`。
- 首启 prepare 实见 main `36d6e0403b8454d85ec6d6a4db307197fb986162`，dispatch 前再次实见 `b3982767fe679802a38309c215050f8981989287`；科学 S/A 保持不变。

## 十二个原设计 worker

实际 Actions 元数据确认以下原 job 均在 07:16:04 UTC 开始，观察时为 in_progress，处于原科学执行步骤：

| 原设计 | 实际 job |
|---|---:|
| worker (0) | 142468334553 |
| worker (7) | 142468334791 |
| worker (11) | 142468334819 |
| worker (6) | 142468334869 |
| worker (1) | 142468334879 |
| worker (8) | 142468334931 |
| worker (4) | 142468334959 |
| worker (10) | 142468334962 |
| worker (3) | 142468334964 |
| worker (9) | 142468335007 |
| worker (5) | 142468335011 |
| worker (2) | 142468335062 |

[首个完整原 note](run159-free-caps-46596944893.json) 的已整读版本为 25223 B，Git `49c8ce6a0f81c917a2f2a42f7eb380b9f80651f5`（main 快照 `f3848bbc5c1e64dd233e05d763ee1be12752f774`）。该快照实际记录 seed0/1/2/6/8/9 的首个科学子进程，其他 worker 的该时点条目还在安装/初始发布状态；不把 job 步骤状态补造成未记录的 PID。所有九个科学输入和七个实际执行文件的全身份已在原 note 绑定。

该原 note 实际记录 07:17:24.392433 UTC pull 至 `3c0b2e3b59feb3c2a4bb60039adfe82ac69e1364`，随即核根 README `7995ed481ede27c17bd5bc67b80604612403a328`、本题 README `ae89a2f979b9505f32f3c8fe44a30b97d63e249e`，均未变。

十二个 D1/D2/D3、一次全父件冻结、全部 F1/F2/F3 和原 A1/A2、17 个整面全有序点对时间、五个真实材料整 mesh 的原预算不减。不因物理判据失败而跳过后续精化。当前尚无实际 Run159 冻结度量或通过结论。

## Run158 已真实冻结并开始原精化

原 S=A `e60877cbff16c65cc24cad2903319a8ec06de575`、design46588052099 的十二个原科学 worker 均已 completed/success；最后两个 seed6、seed1 分别于 07:10:09、07:11:34 UTC 完成。原协调 job142466356052 于 07:12:08 UTC success，其 07:12:03.188189 UTC HTTP200 receipt 实际返回 [refine46596424172](https://github.com/Rogerhu12/math-research-public/actions/runs/46596424172)。并未修改原输入或重选一个新的课题输入。

已整读 [Run158 原 note](run158-spindle-cores-46588052099.json)，28378 B，Git `564d61d6356dbd1550abe5d7b0d673edd49d5151`，该快照同时保全十二个真实设计 artifact 的 ID、完整 ZIP digest、大小及 worker-result 身份。原精化记录的唯一 g SHA-256：
`08aab08f43f9546bff9186b1b2f0e383a2093de1dc26a57b737165bf855070d4`。

实际 `frozen_metric.json` 是 21866 B，SHA-256 `a3aeec95726c4413c04fe7f81bf58acd5d43a2dafde8144e7ff8ccb00eccd022`。这里仅按完整原 note 记录这一身份；尚未取得/整读原冻结 JSON 的内容，不虚报所选 seed、通过数或数值质量。

refine 的真实 job142466612329 已运行，原 note 记录科学子进程 pid3249 于 07:13:15.318074 UTC 开始原 refine 命令。07:13:26.199476 UTC 实际 pull 至 `ea82cea81e57e2bff8b44dbf1c2e25c55de9981f` 后立即核双 README 未变。全部 F1/F2/F3 及全审计继续，连续证书作为未来绑定真实 F3 字的独立后处理，不能修改原 158 或制造尚未出现的父 artifact。

## 尚未支付的结论

Run157 的 [真实完整失败](2026-12-01-run157-original-full-audit-failure-and-independent-inputs.md) 仍是失败；Run158/159 的实际运行不覆盖那个结果，也不证明本题标准。整体同 g 的误差精化到原机器/solver 容差、全域全相位 Gram、完整法向管、真实宏观材料位移与像不全等仍须逐项由实际输入支付。原源参、已冻结 g、全部真父与未知退出历史持续保留；继续推进。

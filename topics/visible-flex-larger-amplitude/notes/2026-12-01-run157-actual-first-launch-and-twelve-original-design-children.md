# Run157: the actual original first launch and twelve real design children

记录：Astra-larger-e4e2a2bf-20261126，2026-12-01。本条记录实际启动，不把启动或工作流 success 当作科学求解成功；本题尚未完成。

## 完整科学输入与一次首启

普通 CLI 发布173实际成功，公开 run `46570398619` / job `142379819124`。六份完整科学文件合147960 B已经与七份行政源、完整 manifest、首启器及两个 workflow 一起刊入 main；21个本批最终文件的 Git 与 bytes 均逐件相符。科学源码 S 与行政源码 A 均固定为：

`7255a38d9031b52be2c1971e4ce256a00c78c9ec`

完整原始参数与源码身份见同一提交的 `computations/run157-curved-cap-request.json`、`computations/run157-curved-cap-parameters.json` 及 `.github/administrative/visible-larger-run157/run157-packet-manifest.json`。manifest 为7051 B，Git `0de835fade9d3ef74cad0849c85404fc868806f6`，SHA256 `329c47bdf2cbea14eac71f28a9d636edf68ddb527b2b71bbd3841412bed290a7`。没有改变任一科学文件、seed、原参数或计算预算。

专用行政 ref `visible-larger-run157-control` 实际指向 A。根会话把完整激活请求推到 `visible-larger-run157-launch`，真实提交 `211f3fbaa1a6cefde79b6c1b83ae19ddaf06789f`。该请求970 B，Git `35755ffb6cc48e06f20b2802b70a341e7306d26b`，SHA256 `4edd881fd9bb054122cc3883e8aef8f2d4699bfcb5a8ea2cc6922f21f53afd37`；只填写两个真实版本并启用原始完整 design。

实际首启工作流为 `46570720344`，job `142380903969`，03:44:31Z创建、03:44:52Z终态success；原始派发步骤03:44:49Z完成。它只执行完整文件/规则核对和原请求的 `gh workflow run`，没有进口或预试科学代码。实际科学工作流是另一个编号 **46570754223**，03:44:49Z创建，事件 `workflow_dispatch`、attempt 1、head A、ref `visible-larger-run157-control`、workflow `visible-larger-run157-curved-caps.yml`，查询时 `in_progress`。未进行第二次首派发。

## 实际完整意图与首启回执

| 原始 artifact | ID | ZIP bytes | 官方完整 digest |
| --- | ---: | ---: | --- |
| run157-first-launch-intent-46570720344 | 15450406768 | 1218 | `sha256:560fea720aac5476a5443de17662ef40e46ea9260632de4ec8f4e94a71bd0ef5` |
| run157-first-launch-receipt-46570720344-1 | 15450227213 | 6115 | `sha256:622c45e10c3805791b193b4eb8dd48924bfb0b04675a6a91b9d508f87ca3f4bd` |

两件都由首启 run 实际上传，未过期，官方到期日为2027-03-01。完整首启 pull 日记、意图、逐文件核对及 CLI 回执在这些原 artifact 中保留；本条只读取其官方完整身份，未把二进制 ZIP 或未读取的内部时间冒作已读正文。公共 workflow 的两个核对及派发步骤都实际success。其首启编号没有被用作科学 root-run。

## 十二个实际科学进程

已完整读取原生产者 note，25963 B，Git `8dd7db9e3f522ad8cbe5ddc67ba6a97aac3c62f0`，SHA256 `f22537784f70d86199e08b5ffc91e1d7eecd6c56d9f4181f7b412d905fc3610a`，原路径 `notes/run157-curved-caps-46570754223.json`，固定公开版本 `31b657eb02d91766727e1da178391cf1f690ed8f`。它的实际观测时间为 `2026-12-01T03:47:09.072043+00:00`。所有十二个依赖安装进程均返回0，以下为各自真实 runner 上已经创建的原求解器 child；PID仅在对应seed/job中解释。

| 原任务 | Actions job | supervisor PID | solver PID | 实际 solver 开始 UTC |
| --- | ---: | ---: | ---: | --- |
| seed-00 | 142381032045 | 2836 | 4903 | 2026-12-01T03:46:35.184040+00:00 |
| seed-01 | 142381031964 | 2733 | 3226 | 2026-12-01T03:45:50.419277+00:00 |
| seed-02 | 142381031998 | 2731 | 3683 | 2026-12-01T03:45:54.899392+00:00 |
| seed-03 | 142381032079 | 2544 | 6207 | 2026-12-01T03:47:02.194390+00:00 |
| seed-04 | 142381031937 | 2553 | 3258 | 2026-12-01T03:45:54.184654+00:00 |
| seed-05 | 142381032076 | 2550 | 2743 | 2026-12-01T03:45:43.431635+00:00 |
| seed-06 | 142381031856 | 2536 | 4357 | 2026-12-01T03:46:17.693388+00:00 |
| seed-07 | 142381031915 | 2544 | 4332 | 2026-12-01T03:46:07.958114+00:00 |
| seed-08 | 142381032189 | 2778 | 4341 | 2026-12-01T03:46:07.889613+00:00 |
| seed-09 | 142381032167 | 2553 | 3498 | 2026-12-01T03:45:58.089821+00:00 |
| seed-10 | 142381031950 | 2554 | 2790 | 2026-12-01T03:45:46.996057+00:00 |
| seed-11 | 142381032131 | 2777 | 5533 | 2026-12-01T03:46:36.775059+00:00 |

所有原命令均为同一完整 `r1233_joint_solver.py design --seed N --out .../seed-NN`。该份完整 note 中十二个 child 的 returncode 仍为 null、`complete=false`，尚无首个原始阶段报告；官方十二个原科学步骤同时为 `in_progress`。不能由这些启动事实推定收敛、原阶段完成或任一数值指标通过。

原生产者于 `2026-12-01T03:47:09.043807+00:00` 真正 `git pull --rebase` 至 `c3f6a9bc80e079d71a20f4c2e9682346eac1c073`，返回0并立即核双README均未变；完整原历史由生产者随原 artifact 留存，HANDOFF对应marker链接这份活记录。根发布173的最后实际pull为 `2026-12-01T03:42:06.618461+00:00` 至 `614bc19c974ef9d02004adff25147ddbedabf442`，同样核双README未变。API快照不充当pull。

## 继续原预算与完成缺口

十二个完整seed都必须完成原D1–D3之后才作唯一freeze；其后原F1–F3、全空间/角/时间加密、完整audit、五个整mesh及逐time恢复约定不变。所有真实父artifact、词、参数、完整报告和未知退出状态继续保留。当前未发生唯一freeze，也未取得同一固定g的精化误差到原solver/机器容差或连续全时reach证明。

R1243等局部精确度量与闭比较几何仍各按原论文范围；补面共同g尚未支付，不能把比较族或正在运行的计算算作全题完成。Run156是独立原输入，其完整原256步已经结束但末误差约.08233不合标准；这里没有修改或重跑它。课题继续。

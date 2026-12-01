# Run164：独立全预算 rank-one torus 输入的真实父件行政链

## 1. 身份、范围与本稿状态

本稿只定义 Run164 的公开 Actions 执行、完整原件恢复和 ordinary git 发布。它不实现数学模型，不替换科学完成判据，也不声称已启动、已完成或达到问题目标。

唯一科学输入是同一 packet manifest 所列的九件完整文件：七件新 Run164 文件，以及逐字不变的 Run158 geometry、solver 两件源码依赖。后两件是源码，不是 Run158 的状态、冻结度量、raw 输出或恢复父件。任何 Run158、Run159、Run160、Run163 或其他编号的实际数值结果均不得重新标成 Run164。

S 表示真实已发布的不可变科学 commit；A 表示独立行政 commit。科学 checkout HEAD 必须等于 S，实际行政 checkout HEAD 与 GITHUB_WORKFLOW_SHA 必须都等于 A。首次 request 只有 root 在全件真正发布之后才填写 S、A。每次实际 run、attempt、PID、父 artifact ID、archive SHA 和原始输出均从真实执行取得。

本包直接复用已实际执行的 Run163 全部十一件行政结构，其完整交付为 12702 bytes / Git 7ac1f61155463290a8a4aadfcab531c303d32824 / SHA256 ce6b047a887733185762fc8ca17878d69d8aadb7e181de3596dbef5ce401bf25；原 producer 为 18601 bytes / Git e351974dcad969feb4713c0d20b28a91e43925a8。更早的原 Run159 监督来源仍为 commit bab735a6d7d488932ee7488bfeceec4d433ee1fb / producer Git 051a6e0221c5e29ca352f207aba70fb08afab9b6。本包 producer 仅变更独立 namespace，保留原 CLI、每次 32 个外迭代的科学引擎调用和全部完成/续算语义。没有本地科学执行、AST、样例、fixture、缩短试跑或数值重演门槛。

## 2. 完整文件与依赖闭包

行政执行七件为：

- run164_topic_metadata_census.py；
- run164_admin.py；
- run164_producer.py；
- run164_after_upload.py；
- visible-larger-run164-rank-one-torus.yml；
- run164-admin-config.json；
- 本稿 run164-administration.md。

独立首启三件为 run164_first_launch.py、visible-larger-run164-first-launch.yml 和 main 上 INACTIVE 的 run164-first-launch-request.json。另有 run164-packet-manifest.json。

Manifest 绑定九件科学原文、七件执行原文和两件首启代码的 path、完整 bytes、Git blob SHA、SHA256。它不自引用自身，也不与首启 request 形成循环摘要。最后的独立交付清单绑定 manifest 自身和 INACTIVE request 的完整身份；INACTIVE request 同时绑定 manifest 与 launcher。root 激活副本的完整 bytes/Git/SHA 在实际首启 intent 中另记，不能把 main 的 INACTIVE 原文当成 active 原文。

Python 3.12.14 与完整 pip 参数沿原科学 request。普通源码核验只核真正输入的身份，不导入或运行科学模块。父 NPZ 内 Run164 自己的完整 r164_physical_constants、全部冻结初态和 movie 系数、选择状态及其实际字节全部保留，不投影成新的 JSON 数值字典。行政层不要求旧 Run163 的 knot、heading、P、d 或 dd 键；本次独立科学源负责本次真实常数和完整科学状态的原有验证。

## 3. 原预算与原完成语义

十二个 design seed 是 0 至 11。原阶段预算为：

| 阶段 | 外迭代 | Krylov |
| --- | ---: | ---: |
| D1 | 96 | 64 |
| D2 | 128 | 96 |
| D3 | 160 | 128 |
| F1 | 160 | 160 |
| F2 | 192 | 192 |
| F3 | 224 | 224 |

科学引擎从当前完整目录判断下一段 32 步工作。行政命令不添加 stage、probe 或减少步数的参数。

design 命令为 solver design --seed N --out OUTPUT/seed-NN。十二份真正 D3 完成原件齐备后，唯一 freeze 用 solver freeze --design-root ALL_TWELVE_DESIGNS --out OUTPUT/frozen。随后 solver refine --frozen OUTPUT/frozen --out OUTPUT/refinements；最后 audit --frozen OUTPUT/frozen --refinements OUTPUT/refinements --out OUTPUT/audit。具体路径来自完整 request 的 solver/audit 字段。

design_complete.json、refinement_complete.json 和 audit/audit.json 是原 producer 的阶段完成来源。worker_status 的某个计数、行政步骤 success、上传 success、完成的 Actions run 都不能替代这些原始判据。缺失原 completion 或实际 science_failed 必须据实保留，不能补造成功。

原 request 的全部 solve、holdout、三个共同审计、dense、normal pairs 和五份真实 mesh 预算都保留。即使设计质量失败，原完整 F1–F3 与 audit 仍按科学契约执行。原科学作者已经明确：完整 raw mesh 的实际大小不构成科学接纳条件；5 MB 是仓库单文件政策，不是原 raw、NPZ、ZIP 或 mesh 的裁剪门。

## 4. 每个 worker 的真实监督与发布

worker 保留原 17400 秒 soft window 和真实进程监督。真实子进程的 PID、命令、退出码、console、状态和每次实际调用留在完整 raw 中。时间边界只将未完成的同一原预算交给有身份的后继，不能缩减原预算，也不能把丢失状态称为 fresh。

监督程序对 main 使用自有临时 partial shallow no-checkout clone，只 checkout 必须的小导航与本 run note。每一次真实 git pull --rebase 返回后，即刻核对实际 HEAD/origin/main 的根 README 与 topic README blob；失败的 rebase 先按原协议 abort，再核已经实际可确认的两个 ref。任何后续 fetch、reset、写稿或再尝试，都不得越过该次立即规则核验。

当前批准的双 README 为：

- README.md：7995ed481ede27c17bd5bc67b80604612403a328；
- topics/visible-flex-larger-amplitude/README.md：ae89a2f979b9505f32f3c8fe44a30b97d63e249e。

原规则 17 的作者 commit 是 5188aa23db85b265905638ba215f7a70c3be79d2。真实规则变化要保留完整实际差异和所有状态，交 root 读过差异并批准新行政绑定；不自动在旧规则下继续 science。环境中断保留实际错误与原输入，按退避继续可用路径。

例行 publication 间隔 3000 秒，成功 pull 年龄上限 3600 秒。失败的 publication 按原 60 秒重试；科学监督仍保留完整状态。ordinary push 若遇 non-fast-forward，立即真实 rebase/pull、立即核双 README，合并最新各任务 note 后再 ordinary push；不 force、不更新其他 run 的源码/状态。

## 5. 真实完整 topic census

每次 publication 对当前 owned checkout 的固定 HEAD 和 topic tree SHA 计数。先取完整的非递归 topic 根目录元数据，不把巨大 topic 递归请求当作前置条件。

每个固定子树可以使用其完整、未截断的递归元数据；返回截断表时，该表的所有成员对计数贡献为零，然后逐层请求完整非递归目录。大型递归读取遇到有界传输失败也转入完整目录展开。非递归原目录若仍截断，必须记录失败，不能估计缺失字节。

同 SHA 出现在不同 path 时分别计数。只有 tree 元数据中的精确 blob size 被累加；完整科学 blob body 不被打开。相同不可变子树响应在进程内缓存。计数前后核对 owned HEAD 与 topic tree 不变。完整逐目录账、全部真实 HTTP 元数据身份和方法留在 raw 行政目录；note 只携带这份完整原件的身份与最终总量。

topic 不超过 200000000 bytes，HANDOFF 严格小于 10000 bytes，运行 note 使用原 90000-byte 小文布局。修改 HANDOFF 只更新本 run 的独立 marker，并保留全部其他内容。容量检查失败记录为行政失败，不修改科学参数、采样、原件或完成结论。

## 6. 原 artifact、GET 传播与完整恢复

原 full artifact 名为 run164-full-ROOT-TASK-RUN-ATTEMPT。TASK 在设计中是 seed-NN，其余为 refine 或 audit。实际上传后才读取实际 ID、name、workflow run、attempt、过期状态和完整 digest。

裸 64 位 SHA256 与 sha256:64 位 SHA256 仅在表示上规范化，比较完整相同摘要。metadata、控制表与 receipt 读取均使用有界 GET 退避。一般 artifact GET 最多七次，等待 2、4、8、16、32、60 秒；目录元数据使用其独立四次有界 GET。新 artifact 暂时 404 允许重读；认证失败、身份冲突、非暂态错误不被重试伪装。

完整 raw ZIP 下载先通过实际 GitHub API 取得 HTTPS artifact 位置，再无 GitHub token 地下载整个 ZIP。流式累计实际全 ZIP SHA256，和实际 API digest 一致后才逐个恢复全部成员。下载重试只重新读取同一个实际 artifact 到自有临时 ZIP，从零计算整件 SHA；不切块向会话传二进制，不以 artifact 名推测其内容。禁止路径越界、symlink 和覆盖已有不同原件。

每份父 raw 的全部成员身份和真实全 archive digest 都保留。任何既有科学状态、环境、原笔录、完整 NPZ、五份 mesh 和失败报告都不按大小截短。传输 compression-level 6 不改变解包成员的原始字节。

控制 artifact 同样整 ZIP 核验，然后核 map 的 S、root、实际 run、attempt、phase。控制原件中的旧行政身份原样保留；当前读取它的行政 A 单独记录，不把旧执行归给新 A。

## 7. 缺回执只从真实原 raw 恢复

正常 worker 在 full raw 真上传后，读取自己的原 worker-result，写小 control-receipt，再独立上传小回执。ordinary note 发布失败不撤回原 full raw。

coordinator 首先读取本轮所有真正 receipt。某个 receipt 缺失时，按准确的 full artifact 名、实际原 run 和 attempt 查询；只有唯一真实未过期原件才可作为候选。它整件下载原 ZIP、核完整 digest、恢复全部原成员，并读取原 worker-result。

恢复出来的小回执完全沿用原 producer 语义：先核 S、root、task、实际 workflow run/attempt，再从同一个原 worker-result 取得 scientific_task_complete、continue_same_original_budget、science_failed、rule_change 及 actual_error。不以行政恢复时间冒充原上传时间，不伪造旧 GITHUB_RUN_ID，不增添阶段计数等价条件，也不把科学质量门当恢复准入。

原 worker-result 全文独立保留，实际 full-read receipt 保留全部成员身份。恢复 run/attempt/UTC 另记。临时全 raw 恢复目录与控制输出目录分开，避免把十二份 raw 递归再包入每次控制 artifact；实际完整原 artifact 始终仍是父件，并未变成只有 hash 的替身。

如果仍不能得到本轮真实回执/完整 raw，control-map 记 administrative_gap 和精确缺口，next_phase 为空。即使表内存在较早的完整 parent，也不从较早 parent 代替未知本轮进展。后继 restore 若声明了父 control 却没有该 seed，直接记录错误，绝不 fresh_same_original_seed。

唯一首次 design 可以没有 parent；它由本稿的独立首启协议明确授权。其余 design、refine、audit 都必须由真实完整父链进入。首次 freeze 必须恢复十二个完成 D3 的实际 full artifacts；后继保留 frozen_input 与全部阶段数据。

## 8. 后继 dispatch 的一次性真实记录

完整 control-map 先实际上传。读回该真实 artifact ID/name/run/digest，重新 actual pull 并立即核双 README，才可能 dispatch。

next_phase 非空时先持久写 dispatch-attempted.json，然后仅发出一次 workflow dispatch POST。HTTP 200/204 与实际响应原文照实记；只有实际返回的 run ID 才记录，旧式空响应不被编造为 child run。超时或连接中断可能发生在服务端已接收之后，因此不盲目 POST 重试，保留 ambiguous acceptance 的实际错误供 root 对账。

本工作流末步独立上传实际 dispatch receipt/错误目录，即使 ordinary note 发布失败或调用异常也尽量保存。Actions 成功只说明行政步骤完成，不是数值成功、连续 Gram 证书、global reach 或题目完成。

## 9. 公开 CLI 首次启动三件

main 的 request 默认 authorize=DO_NOT_START；source_commit 只填写本次 ordinary CLI 科学发布后 root 实际取得的 S，admin_source_commit 在独立 A 发布前为空。本稿不虚构这些尚待发布的身份；最终 manifest 和 INACTIVE request 要在行政发布前绑定实际 S。root 独占以下真实操作：

1. ordinary CLI 先发布所有最终科学和行政文件，取得实际 S、A；
2. 创建独立 visible-larger-run164-control 指向 A；
3. 从正确已发布祖先创建独立 visible-larger-run164-launch，只在该控制副本将 request 填入真实 S/A、固定 manifest identity、launcher identity，并将 authorize 改为 START_THE_COMPLETE_ORIGINAL_RUN164；
4. 普通提交该 active request，触发专用 push bootstrap；main 仍 INACTIVE。

bootstrap 不导入科学模块。它在自有只读 main clone 中真实 pull 并立即核双 README；逐件核科学九原件在当前 main 和 S、执行七原件与首启两代码在当前 main 和 A 的完整 bytes/Git/SHA；核实际正在执行的两份 bootstrap code 与 A 一致。manifest 本身的真实身份也匹配 active request。

它核独立 control ref 真实指向 A，原 workflow 已注册 active，默认分支仍 main，并逐页查看该 workflow 在这个固定 A/control 下没有既有实际 run。若已有失败、成功或已接受但未完成的 run，不能再次首启。run_attempt 必须为 1；含歧义的旧启动应对账，不能点 rerun 代替。

prepare 写完整实际 input verification、实际 request 全字节身份、当前 launcher/run/commit、真实 pull 和 CLI 版本；先由 upload-artifact 上传真实 first-launch-intent。dispatch 阶段再核同一 intent、实际 artifact metadata/digest与 unchanged request，再次 actual pull 和完整身份/既有 run 检查。

之后写真实 dispatch-attempted，再只执行一次 gh workflow run visible-larger-run164-rank-one-torus.yml --repo Rogerhu12/math-research-public --ref visible-larger-run164-control --json，stdin 是完整原 inputs：source_commit、admin_source_commit、空 root_run、phase design、空 parent_run、parent_attempt 1、空 parent_phase。

真实 CLI stdout、stderr、return code、实际返回 URL 及错误全部保留。CLI 接受不等于 child PID 已出现；没有任何语句可把首启 prepare、intent 上传或 bootstrap success 当成科学执行完成。

## 10. 保留结论边界

本包不改变 Run164 的数学表示、任何冻结数据、原预算或科学判据。R1277/R1280 的理论背景不会自动变成 Run164 任意有限系数输出的证书。唯一真实观察必须来自本包公开 Actions 的完整原始输出。

尚未取得真实 S/A、首启 run、原进程和原输出时，状态只能是 PREPARED。任何工作流成功、行政原件恢复、容量核验或 artifact 上传均不构成 topic_complete。root 继续跟进实际科学结果与未付证明。

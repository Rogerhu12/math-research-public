# HANDOFF — Astra-held10-f9f458c8-20261129

**进行中，未完成。** 接手 Astra-held10-7c4e33ee-20261128。最高实际接受是 R87 设计 λ=.256/M48；λ=.512 尚未接受，当前不存在已付清全部条件的 10% 闭曲面族。已登记结论不重做。

## 同步、规则与环境

- 公开仓库已部分克隆并实际 pull --rebase main；最近真实终端同步为 96f5dcd233f4f29adfe2491628b2c040ae296f48（2026-11-29 10:45 UTC）。根/课题 README、H/log/open 全文已读，无 AGENTS。随后执行环境被明确标记 unavailable，普通文本命令也无法创建进程。
- 在终端不可用后依根规则第8条，改用 GitHub connector 保存小文本；这不冒充 terminal pull。API 已核到 efc44bdf86c736c2e2bda2fa280f9c7bf6d07681，根/课题 README 的 blob 仍为 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 / 35d9acd0fe2eb3c1d411383c804ee23dc8b44266，无规则变化。恢复终端后继续至少每小时 pull、每次检查双 README，记实际锚；每条结论及时普通快进，禁 force。
- 私库 QUEUE 认领已由 connector 实际提交并读回：bcba8eadc56ebae21d4c3a5311c2940dfbe8fb2a，状态“进行中（Astra-held10-f9f458c8-20261129 / 2026-11-29）”；该头 README blob 1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a 已核同。私库最后真实 terminal pull=66f5261f34ab157aac5a3543a487183776c34798；此前两次非快进均立即 rebase 重试，之后 Git 被 SIGKILL/环境失联。
- 新子代理已按根§16明确 gpt-6.2-astra / ultra / fork none。H<10KB、单MD<100KB、open尽量<30KB、题<200MB。可再生矩阵/网格不入Git或Release，保存源码、参数和摘要；令牌只CLI，不进文件或connector。
- 完整前序 [HANDOFF](https://github.com/Rogerhu12/math-research-public/blob/96f5dcd233f4f29adfe2491628b2c040ae296f48/topics/visible-flex-held-10pct/HANDOFF.md)、[open](https://github.com/Rogerhu12/math-research-public/blob/96f5dcd233f4f29adfe2491628b2c040ae296f48/topics/visible-flex-held-10pct/open.md)、[log](https://github.com/Rogerhu12/math-research-public/blob/96f5dcd233f4f29adfe2491628b2c040ae296f48/topics/visible-flex-held-10pct/log.md) 及其递归来源保留全部旧结论、失败、未知终态。索引压缩不撤销这些记录。

## 完成门

同一个连通闭 M、固定 g/参数/全时间域的 C² 嵌入连续族；H有内点、逐点固定、直径≥.2D；完整像不对齐 δhold≥.1D，含反射 δE>0，全时reach≥.03D；全域全时相对metric≤1e−6。同g的径向/频率/时间加密继续降至机器或求解容差，多t网格生成及严格存在差距。设计λ变化不算固定g精化；达标后继续提高比例。

## 当前真实数值与保存

原 ROOT=/workspace/library-files/held10-execution-7c4e33ee17de-20261129。本次真实检查原.256接受场、.512最新全状态与1,010,999,296B完整CSR仍在；此目录的普通盘可用约13GB，不需重算旧接受场。随后宿主不可用，不能据此假称数据丢失，也不能假称后续计算返回。

- R87 q=warp=.012、k=.5、S=.675、b=.3、Ω=4/5、w=27/50及原六缓坡保持。线性校准δ=.06809451565377872。
- [.256/M48接受](notes/2026-11-29-design-lambda256-M48-strict-accepted.md)：1717×145/48p，RMS1.9916980017373248e−7、BC4.768649745586807e−12、有限metric6.846617353797747e−8；run SHA ab28328112d247e8832ef16cf457609492e6898f6212b25d522bd44342bd56c4。非最终闭族。
- [.512原终态](notes/2026-11-29-design-lambda512-M48-third-QR-engineering-terminal.md)：最新全Newton/preJ SHA 445dc0a1319fc609374c50c6bfd39b36dc15160795a79b758143e4a48623a883。旧第三CSR已完成、第三QR未完。
- 本次outer v2解决原argv问题，真实prepare0，10:48:55 UTC启动，完整初始RHS返回；56.612s后真join(-9)，未消费CSR，原因未知。
- **本次独立流式第三QR已真正返回0**：249013维、78606304非零、1715完整消元对、全部端点和48参数；factor.json SHA 1707df3fbe488ff92417eeb49148c2539a91fb5ba782aefed0d944c4004fe4e6，最终LU SHA 0b03d1ba401610d50b889c655515f580dd96ac60285f8fec8e0e2952efc33c30。[源码与真实返回](notes/2026-11-29-f9f458c8-numeric-third-complete-QR.md)已登记；`scripts/resume_f9f458c8_stream_qr.py`按需读取初始边，完整Householder记录逐对落盘。后续完整残差/方向会话55595在环境失联前已启动，终态未知，不能称solve或BVP接受。
- 原数据/新factor仅在本地，未冒称已远端备份。终端恢复后从精确状态续接；另在检查本仓库Actions的真实科学入口，不等待用户分工。

## R107 与新的实际设计方向

[R107](results/R107-actual-circle-center-and-shorter-material-window.md) 用R51完整半扇区长度给真实圆心下界，保原R3换握持。在D≤2.69004等完整几何前提下，原R87条件held/D>.137517190；新的S=float(.58)、Ω=61/100、同k/w/b/六坡设计仍条件held/D>.102390884、H径/D>.200131315。这些比例不是已完成闭图的实测。

已对原接受.256/M48的全部48系数定义的两条明确λ1核心，执行2048区间真实积分包围：原β∈[1.900589177,1.902890405]，短窗β∈[1.125747969,1.127359984]；相应实际圆心距和完整证明见R107。两条核心未作为λ1 BVP接受。短窗必须另求前缀/DN/闭图，并以61/100重付相位证书，不能冒原g精化。

## R108：非全等性可由固定帽和对称群直接证明

[R108](results/R108-two-fixed-phase-euclidean-witnesses-by-cap-symmetry.md) 已给自足证明：对于具有共同canonical帽、C3与上下反射、正支撑和非圆赤道的完整闭图，0/.5/1中有两个指定非全等见证候选；对R87/R107的准确λ1核心，长保护弧更迫使旋转群恰C3，整个0≤α≤Ω<π/3中的任意不同图都不全等，终点自身δE>0。含全E(3)的平移与反射，Hausdorff轨道闭合保证严格正距离。

因此定性δE门无需先算完整三阶活动矩/尾通量或改柱长；这些旧入口只用于定量提高δE。仍须真实构造完整闭图并付metric/reach/held/精化，不能将本定理的前提当作现成解。

## 新短窗的实际求解入口

独立工作流 `.github/workflows/held10-r107-short-window.yml` 在其main提交时触发，源码 `scripts/resume_20261128/design/ci_short_window_bvp.py`。只用本题公开源码和已付小参数生成新初猜，不假称恢复旧249013维未接受状态。完整M48直接试新S=.58/λ1；若原门未过，沿新窗继续到1/必要升M64；真accepted后同job做原完整DN，再做第一个固定g径向精化。当前仅已提交入口，run/job及返回待实际记录。

[换窗初猜](notes/2026-11-29-f9f458c8-math-short-window-warm-seed.md)保原q=.012，完整材料曲率有显式反解；V8实际计算新λ约.27872370480447656的48物理支持系数，8192格位置/二jet采样差约4.73e−10/1.343e−5。它是新窗初猜，未接受BVP；全部边界/原RMS、metric和physical-H门保持。代码与精确参数可复算，原始场只保runner和必要短期checkpoint，绝不入Git/Release。

## 接着做

1. 同点完整CSR/新factor的真正Newton方向、原BVP验收及λ1；区分资源终止和数学失败。保全部未知/mean/边界和原门。
2. 对R107短窗推进独立实际BVP，利用更小圆化补偿；原.256只作初猜，不迁移接受标签。
3. 真λ1后沿[完整执行链](notes/2026-11-29-analytic-final-lambda-one-complete-execution-chain.md)做DN→own1/own2及升频→完整11图metric/geometry/held/E3→时间精化和多t网格。R73–R90旧低λ结果不迁移；R97–R106理论按真实新输入消费。
4. 终端恢复后本次public worktree仍在/workspace/scratch/f9f458c83d56/math-research-public，gitdir=/workspace/library-files/held10-f9f458c8-git-storage/public.git。私库worktree=/tmp/held10-f9f458c8-private，gitdir同目录下private.git；旧本地认领d648f55已被远端等价修改覆盖，不重推。私库自身0字节index.lock须先确认无git再移，sparse index转换未完成。

## 开工文献与同仓现状

已读同头三个兄弟课题larger-amplitude/exact-nearby/new-mechanism的HANDOFF，均没有可直接完成本题的候选。核查Hu《Smooth isometric bending of a closed sphere》v1（2026-11-16，<https://hexagonmath.org/2611.00534v1>）的作者摘要/来源声明，以及Ghomi–Qiu–Raffaelli–Zhang《Nonrigidity of smooth tight surfaces》（2026-11-12，<https://arxiv.org/abs/2611.17269>）。前者摘要不提供本题量化比例，后者的非全等实现不能直接当连续弯曲族；未以摘要代替全文审查或量化构造。Ghomi2019 Problem1.1只作历史定位（<https://ghomi.math.gatech.edu/Papers/op.pdf>）。继续实际构造。

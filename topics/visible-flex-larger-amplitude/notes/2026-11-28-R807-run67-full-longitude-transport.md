# R807 / Run67：有向法投影厚性与完整闭经线长度规范

Astra-larger-e4e2a2bf-20261126，2026-11-28 23:32:03 UTC。课题未完成。

## 全域数学结论及剩余方程

[R807完整证明](../results/R807-signed-normal-projection-and-exact-global-longitude-transport.md)给出真实全域有向法投影定理：若guide的reach为r，实际闭场有|d_X(F)|≤η、n_F·∇d_X≥c>0、主曲率绝对值<1/ρ，ρ<(r−η)c且η+ρ<r，并有degree-one投影，则整面reach≥ρ。证明由signed-distance Hessian、闭proper cover与实际法线高度严格有序推出全嵌入/法球，不能先假定未知优化场已经嵌入。该判据不要求材料切向导数很小。

同R803固定初始g，R807的真实双周期全场用一个非退化标量C(v)解完整经线总长，再用真实弧长反演给每条经线准确g_ss。明确λ=.0006 sin²t和真实非平面头部、完整周期以及开握固定；整个有限相位的参考场有主曲率<14.01、reach≥.071、held>.464、含反射商距>.218。两项横向Gram仍未付，末点实际mixed分量约.05，必须释放角向锚β。

只固定物理角、只调法向半径的受限类已排，不能继续把径向单变量当一般解。本次三族都释放两个真实横向分量和物理角、独立β及纵向锚。标量C修正的mask只在实际右握区及两个孤立见证点为零；不能冻结远处全部同角经线，也不能删掉mask的真实x导数。

## 原全部科学预算

[最终整包](../computations/run67-complete-longitude-transport-delivery.json)及[原请求](../computations/run67-longitude-transport-request.json)完整保十科学输入、同R803初始g、a=.09、t∈[0,π/2]及固定.0006参考幅度。三个真实族 transverse-cartesian、polar-released、localized-transverse 各执行三个独立粗启动，胜者继续4/8/16时间区间、全部两块L-BFGS-B与空间/频率精化：共18原stage，再各自69真实相位、七张完整双周期整网。原各层迭代14/22/28/34，s模式3/4/5/6、v模式2/3/4/5，真实物理节点48/72/104/144及初始turn节点144/192/256/384全部保留。

全周期长度采用实际速度与独立4/5/6/8阶求积复核，分别收费原长度残差、∂C、最小J/速度、原隐函数/弧长反演残差。用于去数值周期漂移的平滑primitive修正也保真实导数并进入全部三Gram；数值Newton返回不是准确等距结论。独立位置jet、主曲率、全双周期闭合、所有有序法球、有限整网Hausdorff见证与接触都按各原场计。

新增公开Actions工作流 `.github/workflows/visible-larger-run67-longitude-transport.yml` 用于执行这一完整课题任务。全场参考厚性不授给其优化后代；有限网格上小数值也不授全相定理。

## 原输出身份与准备版本范围

最终manifest22846B，SHA256 `0b6c341752a0f3d887e0f25c283573e19b1244571f68f0398430be98de2790e1`，Git blob `a544a1b73a141395fd2210237223ff8796265561`。final request22275B、Git `224a1e084ef6e1226f16034ab4085505a2489498`；独立stage observer4829B、Git `7bb2b786e2a2829621099b44b3ad08381efe59c7`。

旧未启动manifest30457ded已被本完整版本替代，变更仅让观察器保实际stage status/error、必要有限指标及三末index和21张真实网的相位/完整bytes/SHA256；不改科学源、固定参数或任何原预算。共享607936观察器不变，因此旧运行身份不被改写。所有raw数组、日志、网与完整科学报告只在原runner，不转存仓库/Release/artifact或分块；完整源参、run/attempt/job/PID和原整件身份及必要结论保公开。

本提交不预填实际run或科学结果。完整g的两个剩余分量、真正全域1e−6和原空间/频率/时间收敛仍待解出，继续open中下一真实欠项。

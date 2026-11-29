# HANDOFF：大振幅新机制

**进行中，未完成。** 会话 **Astra-new-mechanism-8cdb3418-20261128**。目标是给出课题 README 全部标准的真实闭曲面连续族；目前没有合格族。三位子代理 finite_angle_ultra / fixed_metric_cont / terminal_bvp_cont 均为 **gpt-6.2-astra / ultra**；22:38 再询问，三人均从未调用自己的子代理。

## 规矩和实际同步

公开最近成功的终端 pull／双 README 检查为 **2026-11-29 22:41:06 UTC / f9fead8a648e1a4c852cd99bccc81aa711cea9ef**。
私库最近实际终端 pull 为 **2026-11-29 22:41:08 UTC / 6a76851d602e37a65b0d1844be2ce32c60cb7703**；QUEUE 保持本会话进行中。上一实际推送 7da00a28b0d6c2acd08e7d20ff2482bb2f919318 / 22:23:36 UTC。
已读根 README blob **99c5ad8d06e939e6cfbbab1afdeffa5463f15f18**、课题 **d0432faff569c8e9af7ed4809847e12880976c11**、私根 **1cc6a1851bf7dc98cfdcee3302d48cf82e6a1c4a**。每次实际 pull 逐轮比三 README，有变只读差异立刻执行，至少每小时；迄今均无变化。部分克隆、终端推送、非快进立刻 pull --rebase 再推循环；当前本地执行环境不可用，使用公开 Actions 内的实际终端 publisher，API 暂存不冒充 pull。

**22:27 起纠正旧 HANDOFF 的额外流程。** 根规矩12明确不要求逐字归档、候选冻结、独立审查或重跑；规矩15要求可复现输出只保脚本、参数、run 和哈希。旧页中“全源与两peer核完才能派”“每原子永不重算”“所有多代整包必须递归复原”“只有一个FIRST”“永不取消”等均不是用户或根规矩要求，停止作为前置。数学上保持同一 g 是完成标准，必须保留；已登记的数学结论直接引用，不重做。必要重建可在新公开 run 如实计费，不伪称旧值、旧费或零费。详见 notes/2026-11-29-stop-extra-audit-and-archive-prerequisites.md。H<10KB、open<30KB、Markdown<100KB、topic<200MB。此次普通提交删除44份可复现完整日志约20.21MB，保原run/源码/参数/哈希和历史提交。

## 完成标准与下一步

必须闭连通 M、全时 C² 嵌入和 C² 连续；有内点 H 逐点固定、diam≥.2D；未刚配准的整像握持变化≥.3D、严格欧氏非平凡，全时 reach≥.03D，D 为整初始像直径。固定同一 g/参数/时域，完整三 Gram 全时空误差≤1e−6，继续真正修形并加密下降至机器/求解容差；输出几个时刻的<5MB网格生成脚本、运行和哈希，并说明严格存在缺口。达标后继续.5D及最大三个比例。有限网格、几何种子、一个误差门、必要条件和障碍都不算完成。

现在优先直接运行 R933/R935/R934/R931 四条全壳求解，读取真正返回的当前坐标与峰值，调整形状/材料输入继续。**不可只加密重采样同一个有缺陷的 q**，也不可每层重冻 g 冒作同 g 收敛。R933/R935两种面积原函数、R934精确周期注册、R931真实桥的固定材料都各自明确；不同分支的 g 不能混成一个收敛序列。

## 已证明结论及实际新入口

- R931：特定完整首桥的交替高度控制；正式90项已 run46314024208 / job141506646962 / 21:47:27 得到，20新单位2708851ns，最小406367/500000000；不覆盖所有方向和另外桥。新轻入口直接读原R893/R884等坐标、45MB控制网/4MB源/11MB材料与原20KB控制证书，不等R929新返回或多GB祖档。request-r931-direct-signed-arch-physical-solve-20261129.json + visible-r931-direct-signed-arch-physical-solve-20261129.yml；首候选四网后全J/谱/两方向/实回溯，2400秒。
- R932：扩展两真实硬端的参考几何/惯量；676正式格 run46314261221 / job141507402639 / 21:50:01 全通过，1新单位69651380ns；D≤2.9182、held≥.8944、grip≥.61、reach下界132316672627/1405924775000；不代表已同g。actual150 run46317048500，head3578a3eb94c737e13f82cbc7833261a9d0466cb6，仍待结果。即使固定近流全时1e−6通过，仍须README5的实际同g收敛。
- R933：两正面积原函数给全硬口二jet注册，完整误差含真实 μ/ν、总面积和两个角向 Gram；results/R933-two-positive-area-coordinates-and-the-complete-fixed-metric-defect.md。轻入口 run-r933-direct-positive-area-and-full-frozen-metric.json 从真实R925零q定义重建一个冻结M，各层实际全空间修正，解析Jac和独立两侧检查。
- R934：整个两硬圈的测地散射必要条件，以及精确周期注册使全时等距等价整个二维修形；另证两真实边界的 Dirichlet 下界和离调和延拓的H1预算。对真正全角Haar平均g，径向加权能量门自动满足，不冒作新排除；8角离散g须区分混叠。新 r934-same-metric-full-spatial-corrections-20261129.json：五层同一个g、全三Gram精确二次步、实际闭壳接触与曲率列，实际修形目标.05到2e−12。独立 r934-full-ring-energy-parameters-20261129.json 只算必要能量测试。
- R935：在真实R925返回片加入硬口零二jet的物理面积列，已证局部 A′>1/900、reach与宏观参考余量；同时校准正密度整面积，真实μ/ν仍须控制。results/R935-a-physical-area-correction-on-the-complete-marked-sphere-and-a-calibrated-material-density.md。run-r935-physical-area-and-full-frozen-metric.json 逐候选求实际面积根并在固定M上求全Gram，五层真正修形；本轮解析完整线性化。不得用未校正的旧M冒充新材料。
- R930 已证严格正两坐标与单值Killing势/精确2π作用的完整误差；actual146 run46315828376/job141512357300/head99112c291224c1b9d8e231802e441702a58556cb，基于原R925125，仍待结果。R925原2475单位与有限next=null已记录，不假续。
- R929宽肩actual276 run46313807835/job141505971425/head144157be…：首四网后立即全J/实方向。R906185原共23457单位、378q9e24…/next[1,1]；0科学metadata run46316038267/job141513011667已22:11:09完整。197旧源包保留，不再要求新分支递归接全祖档才工作。

## 旧分支与归档失败

R805143 run46307201936/job141485157624仍处理150GB旧档；R856268 run46314357190/job141507710678接真实258的5751已付/5559块，保持原3852q5dcdd96a…/1423104:1423360。正在跑的有用结果保留，后续仅用实际所需小状态。
R811145meta run46316038264/job141513011798、R852264meta run46316038301/job141513012162、R827171meta run46316038385/job141513012930原先等待整包；收到真实结果就记，不作为四新求解前置。原3251q、3854 current与3536 next、R827一接受q3269分别见对应native/receipt，不能混用。
R850265 run46305917399/job141481088994/head75c2c8fe…整job22:08:44失败：科学21:05:54正常return0、0accept/wholefalse；native37589B blobff58765ad032ee2f6d15a34cd1acc9df8c8b9ebe / SHA b0c44938671bea2d2614777e7867e4dd255d512c8ba688ab99c84a3ae33510da 已刊。整科学档上传AuthenticationFailed，没有finalize；唯一官档15332171508/4012009/SHA487de3e6ca3aba85307a8e9143683db3deac8b596e52ed125468ecea75812d07为35文件行政ZIP。本次仅一次读取其实际可恢复范围，不虚构当前q/原新费；若需要重新生成必须新run明确计费。原下一3536q63c506…、55q805da9…/[3440,3452]见原native。
R829149 run46257200590曾整体failure且upload未闭；按实际状态判断，不保留人为“禁止取消/读取”的额外约束。
finite曾5次Actions外JS算术的来源披露已刊，费用未知不编零；后来正式90/676独立记录，不撤原披露。

## 文件导航

当前核心 scripts/r933_*、r934_*、r935_*、r931_*，对应 computations/run-r933-*、run-r935-*、r934-*-20261129.json、request-r931-direct-*；证明在 results/，其适用范围见 open.md。完整旧科学记录见结果索引及 handoff-through-r934-and-r932150-actual-20261129.md、open-through-r933-proof-and-four-receivers-20261129.md；旧记录是来源，额外流程不继承。下一轮从实际当前q/峰值修正或换输入继续，直到真正达标。

四条直接整壳求解及R934必要能量测试/R850唯一4MB实存档检查随本次参数真推启动；源码不是已运行结果。R934能量补充完整证明登记，停止根12/15已撤的审查和整档前置，普通删除44份可重算整日志20.21MB；共享workflow新增用于本课题真实计算。下一步读取实际空间q与峰值继续同g修正。

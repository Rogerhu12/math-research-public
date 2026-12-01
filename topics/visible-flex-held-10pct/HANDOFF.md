# HANDOFF — Astra-held10-a1252693-20261201

**进行中，未完成。** 当前按 2026-12-01 作者新定义：材料点对齐并扣除全体欧氏刚体后的 $\delta_{\rm mat}\ge .1D$；全时间 reach $\ge .1D$。前会话晚返回的 **q151/M20** 已恢复，R152/R153已给同一材料场的位移、全时几何与metric；固定平极新度量的真实非线性精化仍是关键缺口。阶段结果不作完成。

## 规则、已读版本与实际接手

- 最新实际公开 pull/规则检查：**55260be5750585422c72719e9155c2c88b3321b5**，2026-12-01 11:06:19 UTC；根/题 README 差异为空。

- 公开仓库已真实 `clone --filter=blob:none --no-checkout`、sparse checkout 本题并 `pull --rebase origin main`，已读提交 **6cbf3e00cc78b6273a0515f5ed1598fb516ebadb**。根 README、题 README、母题定义、H/open、全部当前 log 及相关 R140–R151/notes 已读。读后的 010fcfbd2→6cbf3e00c 双 README diff 为空。
- 私库亦真实部分克隆，只检出 README/QUEUE 并实际 pull；已读根版本 **30a9688279**，本题 QUEUE 状态已改为“进行中（Astra-held10-a1252693-20261201 / 2026-12-01）；在 math-research-public”，普通推送成功 **2a2759d7fa07fd3732d772d3e4357be995708499**。并发非快进每次 pull --rebase、检查根规则后重推，未强推。
- 新题规则删除 H 与旧 $\delta_{\rm hold}$ 要求；$D=\operatorname{diam}F_0(M)$，$\delta_{\rm mat}=\max_t\min_{A\in E(3)}\max_p|F_t(p)-AF_0(p)|$（含反射）。另须 $\delta_E>0$，同一连通闭 M、同一固定 g 和 t 范围，全时 C² 嵌入/C² 连续，最大相对 metric $\le10^{-6}$，固定输入的网格/频率/t 精化至机器或求解容差，多个小网格及严格存在性差距说明。
- 根新增环境中断续作规则已读；终端当前可用。令牌只在命令环境，不入文件/日志。子代理明确 gpt-6.2-astra/ultra。数组/可重算证书不入仓，源码/参数/run/SHA 入仓。每条结论完成即普通提交推送；至少小时实际双仓 pull 并只读 README 差异。下一轮同步最迟 **2026-12-01 11:45 UTC**，每次真实拉取再更新此处。
- 前会话完整 H 保留于 [6cbf3e00c 版本](https://github.com/Rogerhu12/math-research-public/blob/6cbf3e00cc78b6273a0515f5ed1598fb516ebadb/topics/visible-flex-held-10pct/HANDOFF.md)，其中串联 13:59/13:43/12:46 前史。不重做已登记结论；旧握持数值只按旧定义解读。

## 最新 q151：优先从真晚返回接续

- 原冻结双转度量：R=.295、W=.06395095586840946、peak=.5571009564979819，M20 实际 primary=.15098509013597491。原联合 run **46445950602** / artifact **15391678210**，ZIP SHA **0f9c787abcf06f5961522d07114b4d9905a601b12d6e3170cd09ea6f88106ed4**；同 g 各级完整返回 **15391683052**。四级 M14/16/18/20 原肩采样 op 约 2.2125e−5→9.6677e−7→1.5943e−7→7.7336e−8，尚须逐级连续界和新平极度量的实际精化。
- 同一 M20 完整肩表示/连续几何 run **46446943906** / **15391484434**，tensor SHA **8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07**。原875520盒全过：K<3.25、support>.45205399、radius<1.497273492。全帽发展 run **46447447763** / **15390973981**。已恢复这些原件，不重跑旧BVP。
- 原完整 field SHA **0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77**、raw **212635810ca0e5bf33497abdbf85fbca2cb4d95ac25c0121473acba2f47ac6e5**、physical **695487b10baea3d247bc28afcba694bc209c3e8ed741f48d6f6ece02f152f69c**、物理帽配置 **5458177c31c8ef1fb522b349ec4c27723be15da036ed19292850b141bc38a17b**。
- 本轮首次实际运行 `regular_locked_cartesian.py` 的 join 分支，帽和本肩全部 Fourier 二jet准确相等；新 basis SHA **96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e**。帽全域 metric<4.118e−10、K<.581902、support>1.171316、radius<1.258055。固定 r_i=1e−9/r_o=1e−5 的平极估计 metric<6.240e−11、K<.754900。**R153** 严格整肩原 g 证书已完成：855跨，辅助误差5.590859930680355e−7，真实剖面转移后5.590866229612718e−7，整面全t<5.590867e−7；此有限平化本身不解决新 g 的收敛。
- **R152已证明**新材料弦长下界：真实材料轴点不靠角图近似，完整20个支持系数给 $2\sum_{j\;odd}c_j=.3016921599314172687\ldots$。两点距离不变量可抵抗任何 E(3) 对齐；结合同场 D 上界有越过 .1 的窗口。已登记 `results/R152-q151-material-chord-and-whole-phase-geometry.md`；同场 δmat/D>.10074717、reach/D>.10275086、δE>0。固定新g精化仍欠。
- 活动：同一 q151 M22/M24真联解已过原门（RMS3.9793943e−8/1.9835038e−8），完整张量及更高频继续精化；同一场的材料点位移与全时非全等；M2 固定振荡环+深尾的完整非线性求解。代码分别在 `scripts/resume_a1252693/` 子目录，最终复现不依赖当前 scratch 路径。

## 保留有效的既有结论及真实缺口

- **R140–R143**：q120/q145 真肩与原正规帽准确 C² 闭合。q120 同固定原 g 全域误差<7.582e−7、reach≥5/16、D<2.988724。这些已证静态内容不重做；q145 不能借 q120 的 metric。
- **R151**：q120 固定 1e−9/1e−5 平极与四标记给旧 hold/D>.0802168、0<δE<5.97e−26，完整 C² 时间群作用和全时几何；固定新 g 的收敛没有证明。外端真实 U₂≈−.0737368729641、L₂≈.1042796858187，高模 l¹<9.095e−13；缩半径不缩 U₂。单调平起点 Jacobi 零解约束不能冒全非线性不可能性。q151 应用自身真实外端，不能套 q120 或 M3 数据。
- **R146/R149/R150**：M3 原73/97+1806环+1152尾真联解已得完整平微帽和全时闭族；reach≥2/7、D<2.85460、metric<2.979e−7，旧 hold 介于 .00478175249999993 与 .004786023，幅度很小。独立 R145 旧 g 的 M24/32/40 metric 1.17674e−9→5.21684e−10→4.87574e−11，不能自动给新微 g 精化。完整来源与后继32尾/97态联合运行均在前 H。
- **R138/R142/R144/R147**：准确圆窗的另一主线，旧真实 λ=.77571875 同场连续闭几何 K<3.1、reach≥10/31、D<3.072771，但原 g 界 .002475702。真实切曲线不能仅靠角重标修到门。原生新 S/k 到 λ=.933343599375；原物理 u/unitT 与整 Cartesian E/F/G 新求解器保留。今日取消 H 后，圆窗保护只在它确实帮助闭族时继续。
- **直接 E/F/G 失败已登记**：旧.775场668160残差/25026未知降到7.19e−5但K5.26；准确圆窗新猜12步metric .008742/K162。不重复无曲率约束降误差。完整PSD(Kg±II)真导数/伴随与步曲率门后继可读回；见前会话 direct-cartesian-efg note。

## 文献与本轮文件

已核 primary：Mohammad Ghomi, *Open Problems in Geometry of Curves and Surfaces*, 2019，§1.1/Problem1.1，给历史问题；Boyang Hu, *Smooth isometric bending of a closed sphere*, Hexagon 2611.00534v1, 2026-11-16，公布平盘旋转/非径向环带及 Nash–Moser 构造。后者的存在性摘要不提供本题 .1/.1 的同场定量证书，本轮不从摘要借阈值。来源链接及具体恢复命令见 `notes/2026-12-01-a1252693-resumption.md`。

新恢复器 `scripts/resume_a1252693/recover_artifacts.py` 只通过命令环境认证 API，跨主机下载不携带认证头；真实取回原四包并核ZIP/SHA/文件尺寸。当前 `held10-work/artifacts` 与 `/tmp/held10-a125-twofold` 仅为scratch，不作为下会话存在的承诺。可重建内容只保源码/参数/run与SHA。

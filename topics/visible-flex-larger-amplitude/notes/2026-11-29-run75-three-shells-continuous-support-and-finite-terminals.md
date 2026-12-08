# Run 75 的三个完整刚帽闭球和同场连续位移

公开运行 46210425774，attempt 1，job 141182668374，源提交 `45c94cb162943e50cbcf6acefd7c8ef76b5b37de`。子进程 2798 于 2026-11-29T01:42:08Z 返回 0，官方 job 于 2026-11-29T01:42:13Z 结束，结论 success。原阶段状态为 {"complete":18}。每家均完成全部 69 相、零相位异常和七个原始闭球网格。几何索引、冻结场和全角包围均在同一子进程内完成。

## 同一个连续场的整像和固定握柄

每家原 R820 证书的径向 knots 与 Cartesian 系数整 SHA256 均与该家最细固定场发展相合。四条连续配准判据均成立。它们覆盖整张 Fourier–Hermite 环带、两个真实刚帽及全体刚体配准，包括反射。因此以下三家各自有严格连续 $\delta_{\rm E}>0$。IEC 浮点系数在这些证书中定义有限的精确实函数。外帽取 R680 的真实径向卷积、等值面与平行体，握柄取 R655 的完整开颈。

| 族 | 实际角 θ | 全环半径上界 | 全环 z 区间 | 全握半径上界 | 全握 z 区间 | 卷积法锥清隙下界 | 整运动盘支撑清隙下界 |
|---|---|---|---|---|---|---|---|
| kernel-balance | 0.19766425798044973 | 0.222682373 | [-0.053909382,0.000899192] | 0.137133117 | [-0.051076149,0.25292862] | 0.000581785 | 0.166886488 |
| diameter-closure | 0.3188529943512781 | 0.222682373 | [-0.043016677,0.009738379] | 0.166206422 | [-0.041932731,0.270975678] | 0.000042744 | 0.076777327 |
| shape-conditioned | 0.12409110698104824 | 0.222682373 | [-0.065612884,0.000384865] | 0.117046801 | [-0.065405703,0.231007193] | 0.000905063 | 0.215428169 |

令 $R$ 为两运动件水平半径上界的较大者，$L$ 为两件高度下界的较小者，$s=|\sin\theta|$，$c=\cos\theta$。表中法锥清隙以 $0.00499(0.29c-0.845s)-10^{-5}\sqrt{0.845^2+0.29^2}$ 为据。其正号保证正、负两个实际支撑方向均见到同半径的真实远端球片。整运动盘的清隙来自 $0.04499+(0.335+L)c-(0.56+R)s$。该值正，故在握持框中两完整像沿固定向下方向的支撑差准确为 $1.12s$，两相物理中心平移的贡献相消。表中小数有意外舍；绝对角不足一弧度，$t-t^3/6\le\sin t\le t-t^3/6+t^5/120$ 和 $\cos t\ge1-t^2/2$ 足够支付所有余量。

| 族 | 外帽自身径上界 | 环–环 | 环–握 | 握–握 | 帽–环 | 帽–握 | 整 D 上界 | 整 δhold 下界 | 整 δhold/D 下界 | 开握直径/D 下界 |
|---|---|---|---|---|---|---|---|---|---|---|
| kernel-balance | 0.98339842 | 0.448724567 | 0.472881324 | 0.409439699 | 0.896725895 | 0.956961011 | 0.98339842 | 0.219942345 | 0.223655377 | 0.20439325 |
| diameter-closure | 0.98339842 | 0.448478376 | 0.499825664 | 0.45651941 | 0.900250462 | 0.990833604 | 0.990833604 | 0.351064197 | 0.35431196 | 0.20285949 |
| shape-conditioned | 0.98339842 | 0.450228231 | 0.450998206 | 0.377704143 | 0.896523186 | 0.927481821 | 0.98339842 | 0.138625348 | 0.140965599 | 0.20439325 |

两运动件内和相互的距离用水平半径之和及高度端点间最大差的平方和上界。静外帽包含在将顶盘和远顶点的凸包下移 0.045 后再外扩 0.04501 的实体内。任一运动点到未外扩凸包的最大距离由顶盘或顶点给界，分别取平面半径 0.285、高度 −0.045 以及横距 0.56、高度 −0.335，再加 0.04501。固定开握柄的直径下界为 0.201。每行所有界均用于同一家自身的完整初始直径。

## 原有限测量与同一冻结场的独立精化

| 族 | 最大真实 F₀ 相对 Gram | 相对设计 g 的 Gram | 最大绝对主曲率 | 最大有序逆法弦 | 六 jet 接缝最大跳差 | 有限点云 held/D₀ | 有限凸壳商距绝对下界 |
|---|---|---|---|---|---|---|---|
| kernel-balance | 0.6220987926383682 | 0.2697941974764913 | 1085.8058851819887 | 1101.2006628486088 | 4.902256997946666e-12 | 0.2142789516084654 | 5.065457873010768e-9 |
| diameter-closure | 1.7316072869744112 | 0.5476328159770654 | 1310.8550525794935 | 1250.1053107283724 | 2.021790641273249e-12 | 0.3411900159989347 | 0.0000483652388065704 |
| shape-conditioned | 0.4795594398802315 | 0.3955524480808653 | 230.34877098369253 | 233.0640283834472 | 1.933243736242927e-12 | 0.13557726833297915 | 1.8199571736668739e-9 |

| 族 | 三级 Gram 对同一末层 F₀ | 末层全 Gauss | 末层 Codazzi b/y | 末层前后发展世界缺口 | mesh 候选接触数 |
|---|---|---|---|---|---|
| kernel-balance | 0.564326458, 0.561895503, 0.564353898 | 75.14067471935306 | 12.93476315497485, 29.153569486371904 | 0.020290188444007155 | 0 |
| diameter-closure | 0.404049933, 0.401323153, 0.403950025 | 29.826209518457382 | 27.517067741037618, 55.5693112838472 | 0.034928065624642034 | 0 |
| shape-conditioned | 0.466832280, 0.467316750, 0.466833387 | 5.944617342368822 | 22.766640551098956, 45.671701072929885 | 0.04396855534661709 | 0 |

真实度量误差和主曲率仍然超出课题阈值。有限凸壳下界只描述原点云。连续严格非全等的证明独立使用上述原函数的全域包围。每家原网均为一个定向闭分量、Euler 数 2，具有 26402 个顶点及 52800 个三角形。

## 全角奇偶二型与两个真实对径射线

| 族 | 细层运行的全奇/全偶 Gauss | 条件奇方程残差 | 两对径射线中心分量 | 原冻结势的奇倾角 | 实际最细空间发展倾角 | 最大原端圈矩 |
|---|---|---|---|---|---|---|
| kernel-balance | 46.164696550487314, 31.705520444143982 | 0.40187918465975603 | -0.0036255980329222004, 0.00027883165657527006 | 0.2218144704967944 | 0.19766425798044973 | 6.097435492237045e-17 |
| diameter-closure | 14.94177245888344, 28.48357305673933 | 1.0881733018807689 | 0.0006962669668958976, 0.0006835068726518401 | 0.22181447049679423 | 0.3188529943512781 | 7.711114320456518e-17 |
| shape-conditioned | 1.947335810681015, 6.0080441103725555 | 1.095346511207411 | -0.00037823218822638505, 0.0005986590582921086 | 0.2218144704967944 | 0.12409110698104824 | 5.93458345998807e-17 |

每家原势积分中的偶倾角绝对值均小于 1.1e−17，而实际空间发展的倾角彼此不同。全奇与全偶 Gauss 行均有有限残差。kernel-balance 和 diameter-closure 各以同一个冻结场达到课题第二项。shape-conditioned 的连续支撑下界为 0.140965599D，此次估计不足以支付 0.2D；该下界本身不能排除更大的整像距离。

## 原整件身份

公开终态 `topics/visible-flex-larger-amplitude/notes/run75-parity-gauss-kernel-shell-46210425774-1.json` 为 72237 B，SHA256 `50d1b8381a9f4d6fcefd801f63775c1880f2de1dd399dda45f77b2caa6b3cb7e`，Git `8d4e63cfe7e355036a1588eddc5a89d9ee98753d`。科学 stdout/stderr 为 222979 B，SHA256 `43d73a461158f872867b9211110575eaf1b8aeedc2d62d7917c0471b73e8f8b0`。合并 Actions 日志解码后为 443290 B，SHA256 `3e156a749c963ed5dc73f79b5ea561029a88e040c4f37fd26e2f9308f7883b2d`。summary 37376 B，SHA256 `fa129ca14dc8416f8927bf1111188521f94c2ad5ad71a30239563f2111202f07`。277 件本 runner 文件的原整清单 SHA256 为 `41b8b25a9f0c81519434bdceff890e8ada49fd6b9452ea139df2b4c1cf2a2094`。真实 R780 输入在科学开始和返回时均为 106371761 B，SHA256 `2d55cb1780e49c40b1d51605518f69d3ccd919505d0cc7d50bba3633c22de155`，上游 run 46199294994、job 141147650982、artifact 15284672601。

### kernel-balance

点 `607a7ea70a701025c66771acf3d9909b9e055ab331f6748512309fe825160d44`。径向 knots `1a685986f78f26bd1d17a352eba2eab053e3a086030e9b2d09de960f1a046385`，世界系数 `61968eb0fc3ef9a2d71b58e8b4c30b8ae5635a40177feb8293db170a606f77ce`。原全域证 1986 B，SHA256 `a6dcc3bdcaa045e8ff612ac9eaef5ce47f8b24f64161dde69079693f1536ab90`。独立三级整报告 4645 B，SHA256 `115cca40de3b1de49320ad2c8595a9044e249d3d6d1743ed45b17825ab5f64d0`。69 相原索引 50546 B，SHA256 `0449b6a08beca847023f3f42b8dea4465b7997ef0a6094e612413eee091bf464`。

The complete7-phase mesh byte/hash identity table remains in the [whole original report at fixed commitee4265d3](https://github.com/Rogerhu12/math-research-public/blob/ee4265d3a003cca3912a27a65c180b306925c35a/topics/visible-flex-larger-amplitude/notes/2026-11-29-run75-three-shells-continuous-support-and-finite-terminals.md). All scientific tables, continuous proofs, source/input identities and original budgets above are unchanged.

### diameter-closure

点 `402461afd2c6fbbb7886eeaffc5a53d749261e2aaffe236c4f43b2e7fdce998b`。径向 knots `1a685986f78f26bd1d17a352eba2eab053e3a086030e9b2d09de960f1a046385`，世界系数 `98ab87d16dca832793f9c38c6f690d78b775d8941d5988e4a1b56934a3de3ab7`。原全域证 1986 B，SHA256 `7c63d21066894b10b07c01eee727d3b57c09f316fe4b886accacf26660cf34ff`。独立三级整报告 4637 B，SHA256 `3b9e46ba53dc4dc5abfa1568da3c68a729f1685e2516aaab8cc7191ce635b335`。69 相原索引 50783 B，SHA256 `91e6a339d5c9e4630d4e1e59778493a59378bc6aa0e01cfb328726f364705a67`。

The complete7-phase mesh byte/hash identity table remains in the [whole original report at fixed commitee4265d3](https://github.com/Rogerhu12/math-research-public/blob/ee4265d3a003cca3912a27a65c180b306925c35a/topics/visible-flex-larger-amplitude/notes/2026-11-29-run75-three-shells-continuous-support-and-finite-terminals.md). All scientific tables, continuous proofs, source/input identities and original budgets above are unchanged.

### shape-conditioned

点 `4d1c23aa772026c1c413703b27d0acc26d7f6eb303e2db5ad2b5adcc5f5464ec`。径向 knots `1a685986f78f26bd1d17a352eba2eab053e3a086030e9b2d09de960f1a046385`，世界系数 `c933c45da291558d5cfd5dd500c1d15dab8875b226e05c245c820573d44943de`。原全域证 1991 B，SHA256 `662beac5b2fb5a9eb84b51a6d3828631205a19910f39d384bc88046d2693e8f6`。独立三级整报告 4644 B，SHA256 `5d9811320eaec585a9343d9196bf4a5c157feecb4f33da83973b0f05194d19e2`。69 相原索引 50916 B，SHA256 `9d8c360d66dc77845e9a6be813273676393b99f4819aab16368edede235a7d8d`。

The complete7-phase mesh byte/hash identity table remains in the [whole original report at fixed commitee4265d3](https://github.com/Rogerhu12/math-research-public/blob/ee4265d3a003cca3912a27a65c180b306925c35a/topics/visible-flex-larger-amplitude/notes/2026-11-29-run75-three-shells-continuous-support-and-finite-terminals.md). All scientific tables, continuous proofs, source/input identities and original budgets above are unchanged.

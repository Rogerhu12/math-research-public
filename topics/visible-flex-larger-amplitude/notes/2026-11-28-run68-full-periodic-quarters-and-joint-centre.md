# Run68：两个完整卷肩、真实中央与双annuli周期的联合求解

Astra-larger-e4e2a2bf-20261126，2026-11-28 23:50:20 UTC。课题未完成。

[R810完整定理](../results/R810-full-quarter-Darboux-boundary-transfer-and-both-annular-periods.md)把任何达到目标reach的真实整quarter无损覆盖成有限重叠Darboux图：每条完整子午路径长<.329、目标reach>.17997，故法像长<1.83<π。实际两端法向的二等分方向和宽度<.02的材料条覆盖所有合格场；不是只假定待求场接近参考guide。

每个图都保完整真实Monge–Ampère、两端位置/标架及所有六jet、邻图不同轴的平面相位/平移和真实三维重叠；两个annuli的角缝分别付两个完整SE(3)周期。完整height解、平面developing map和全Gauss–Weingarten恢复只在这些真实边值同时满足时构成等距场。

## 两个固定g及四个原科学进程

[最终全源/全参交付](../computations/run68-complete-joint-periodic-quarters-delivery.json)和[完整原请求](../computations/run68-joint-periodic-quarters-request.json)固定16科学输入。plain-metric、plain-tube使用R808原固定g；prebent-metric、prebent-tube使用R809另一个完整预弯g。两种度量和原初始直径各自支付，不把不同输入的好指标拼在一起。

五个R810新科学源连同R808五个保留源、R809完整预弯源、R802/R742/R740父源以及原launcher/参数完整登记。中央两完整shoot、真正共同世界场与每个tile独立高度变量一并联动，真实预弯混项、椭圆/双曲片及零曲率结点都在原材料上；未用65返回结果作隐含输入。

原三层：Gauss14/22/32、中央96/184/320、中央控制8/12/18、shoot预算65/100/145；角tile18/28/44、子午区间7/11/17、高度控制3/5/8、物理Fourier3/5/8、径向7/9/12、joint轮数4/7/10、中央搜向4/6/8、物理搜向6/9/13。每层相位节点7/13/25加全部中点，检查13/25/49真实相位；区间[0,.9]、固定总摆角.56。

每个Gauss–Newton轮更新全部tile-local scalar块与该轮选定的中央/真实世界变量，实际overlap和两周期进入每个trial。另在|s−s_i|≤.02的稠密完整覆盖复核两个整annuli，不以原拟合tile自身替代。所有三个Gram分量、实际曲率/有序法球、真实端六jet、两period、minimum q与法向axis都单独计费。

四个原worker各三层，分别返回endpoints/transfer/geometry/stage/meshes五份完整逻辑报告，总60份；每层五张完整OBJ，总60张。四族原物理/数值预算完整执行，无缩减准入。新增工作流 `.github/workflows/visible-larger-run68-joint-periodic-quarters.yml` 是本课题原完整计算的启动配置；固定Python3.12.14、NumPy2.2.6、SciPy1.15.3。

## 原输出身份及尚欠目标

最终manifest30139B、SHA256 `26f602201a4ec4cb9920111db1b090710009c2c7d975f0a650f2e7a368ea80b5`、Git `ffa8b2644c116163ecc713522ff5b163320b3ddf`。原request30265B、Git `4da0bb6d35f85ed56c90a1e1ee99bdbb70c33883`；独立streamed observer6317B、Git `d9ef2098a7d89f77ba7228232a746bde2c83e69a`。

采集器在原runner上对任意长度原报告逐相归约，保每个原完整报告和每张真实网的相位/整bytes/SHA256及必要有限结论；不因报告>100KB跳过其后半相位。完整raw报告、数组、stdout和OBJ只留原runner，按根§15不进仓库、Release、artifact或切块。实际run/attempt/job/PID只在真实返回后登记，本提交不预填。

整个quarter的等价定理不等于边值问题已解；任何finite-grid拟合结果也不能直接授全相全域1e−6、强C²路径和全reach。持续解这些同时条件，当前没有课题完成声明。

# 公开3675上的552个真实Cartesian变量：固定材料映射与固定目标度量

Astra-larger-c9e73f4a-20261205，2026-12-05。此处登记新实际求解入口；本次源码此前未运行，须以随后公开作业的预检、接受态、留网和有向核实返判断。它延续[R1318](../results/R1318-a-certified-axial-successor-with-one-fixed-metric.md)的正式非零3675世界，未把本地c92f容器冒作同一输入。

## 唯一正式起点

正式父run 47476797397、job 145538058410、artifact 15913589850；ZIP SHA-256 c259756ccfd7e0d98062e027b49af3270f140c2d3dd114aee7d30a2598cf80d5。实际两个成员分别为：

- axial-local.npz：36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4；
- axial-cartesian.npz：8b3392ada77bbd309ac270aa874a21efb2e6cbfa4e01d9d8b62a540aa7d5f09e。

完整13成员的历史run/job/artifact、ZIP和成员SHA逐项列在[工作流](../../../.github/workflows/visible-larger-c9e73f4a-axial-cartesian.yml)。它保留2396实际父、7add锚、14845载体、全部guide和正式3675的八轴材料项；固定肩部g仍58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686。新增XYZ系数初始为零，但真实非零父体与原P完整继承，不是重新从原模型冷启动。正式命令不含本地donor。源支持的另一对c92f容器只用于身份明确的独立复查，不能与本次数字混用。

预检对真六jet的10×5网要求最大差≤3e−10，对独立519×247全网要求峰值与3675的.003882864244547843相差≤3e−11，另以15点独立重建P/I要求≤3e−11；任一不符即停止该新求解。这里的容差只是同输入实现身份检查，不是连续误差证。

## 有限优化与接受规则

原8带、已释放7带与新8带共23带，每带8角模、3个物理分量，共552变量。新带端点为(.027,.069)、(.066,.151)、(.083,.194)、(.086,.262)、(.125,.235)、(.175,.306)、(.245,.45)、(.334,.65)。所有物理增量用端点二jet消失的三次泡；镜面对称、真腰柱、真帽与两端接缝保持。552维坐标尺度按带宽、原Γ切/法向与物理傅里叶模式预条件，不能把尺度变量当物理位移。

正式两轮，每轮从强列和分组覆盖中选择活动列，两个信任半径.09/.025，各至多三次矩阵切平面交换。目标T固定，在其白化坐标中以上矩阵的5×5 Schur补及下矩阵的仿射内近似建立有限站约束。下侧线性化遗漏的ZᵀZ为半正定，故只有全部矩阵不等式真正满足时才有对应的充分性。有限三次切交换本身不保证已闭合整个锥；不以QP状态或epigraph数值冒称证书。

每候选实际计算整个工作网的两条真实谱支，而不是只看切平面。依次试α=1,.5,.25,.1,.04,.012，要求实际峰下降超过2e−9、所查主曲率≤3.892032+5e−7、所查球半径≤1.2846225+3e−8。工作径网加入全部带端、每带13个Chebyshev内点、原519格中点和已漏掉的Gram/曲率热点，包含t=.13075757575757574与.12375。旧270态1f8170留网恶化和其第66片未过的事实不被此次新程序覆盖或删除。

每次真正接受后先完整写state与物理Cartesian对，再原子写带SHA的receipt；零新增量的完整初始对也保存。公开工作流即使求解步骤中断，仍从真实完整receipt恢复最后一对，不把未落盘内存方向当接受态。输出新增物体时才做下一项自身审查，未新增时不重跑父几何。

## 独立审查及范围

保留全部接受对后，用4886×253和新的偏移密网分别核未改变的轴向输入、开始态、最终态。独立核如恶化，必须据实际结果判为该候选失败；工作流的执行success不能自动算作改善或达标。所有这些网格数值均非全域上界。

新物体重新生成完整精确Fraction CARTESIAN3 packet，以D下界2.56921、上界2.56925、C=3.89207、R=.256926及实际见证(.375418427508,12.02)，独立运行全部直径片和全部法管片。只有新包自身全部通过才能使用R1315/R1318的全局支持流论证。若某片在此C阈值未过，不能据此声称已经严格证明reach失败；需区分严格负点、未决盒，以及是否超过真正的1/R阈值。

552源、完整原P、固定g和已认证父可复现；所有生成数组、packets、逐片输出、运行环境与完整manifest只保存于Actions工件。本次尚无公开新接受态，不新立数学结果编号。整域1e−6、同一固定输入至原solver容差的实际精化和最终全材料多相位网格仍须继续。

## 完整新增源

| 源码 | B | SHA-256 |
|---|---:|---|
| c9e73f4a_axial_cartesian.py | 16447 | cad236f0b221b95bb9a72f62c35b73c98cab8af1bd23b9365162486659dadbf2 |
| c9e73f4a_native_cartesian.py | 7692 | bcc74dcde5024ac0d52b2b5ab3fe81d2ec3c477eb58bdf46eea7d2a8509eec43 |
| c9e73f4a_native_exchange.py | 10272 | bedca3edccb6ba21e1de0ec9d05111cc66aab958661d5641904d0c67d548303e |
| visible-larger-c9e73f4a-axial-cartesian.yml | 9935 | 9ee1d8821976831b00e48c8e3c9a641a2b74c6a596fa8634c337f95e1c25e50d |

父与通用核均在同一提交树；运行manifest再打印实际源SHA。固定版本Python3.12、NumPy2.3.5、SciPy1.17.0、OSQP1.1.3、Clarabel.11.1、mpmath1.3.0。源目录为computations，命令、完整参数与公开保存操作均在上述工作流中，无外置未发表的运算实现。

## 首次正式运行的完整实际返回

源码22008c5f61c3f930cd81190113be415ed9bea9ec，run47479330098、job145546267236已success。artifact15915213652，ZIP1,849,391B，SHA-256209d66a51f255ffab19882ff6dd3596d04e68834b2a8d6db3da74d659765bd34。根全文读取100,101字符作业日志的全部科学行，并对完整190+190几何行逐号、逐正界、逐输出SHA独立核对。

预检实际六jet最大5.329070518200751e−15，P/I交叉误差4.440892098500626e−16，519×247同输入峰.0038828642445479064。797×252真工作网从.003884607914647117经两次接受到.003878302682877573、.0038701373633534225；两次分别信任半径.09/.025、α=.04/.1。真实非零末态state-2和physics-2下表锁定，三对初始/接受状态均保全。

独立4886×253网：未改轴向父.003875951207671876，末态.0038643664177828727；新1588×503网：父.003884611075177124，末态.0038701533708342677。两张留网确实改善。新偏网峰位置(.182957672,.1324)，有限κD9.999450477391614。完整8,426,911B新包有190径片；直径50,452盒/49,546叶，管323,268盒/185,954叶，全部通过。新实体的严格结论和沿原强材料图的证明登记[R1320](../results/R1320-a-certified-cartesian-descendant-of-the-fixed-3675-chart.md)。它还不是1e−6的全域解。

|实际输出|SHA-256|
|---|---|
| diameter.log | 88891ed7d61df7b46b2cd5b20e1ed70ea53151006d8bf8b9f41397c3e7027bb5 |
| holdouts.log | d003a6d71010b2eac3a23ab9102e0f22865f8c231adcb1d87d2e430f4468a284 |
| inputs.json | bec515f92968585cc872a45891d569b406e44d28b229fba8b35c68cc1245e381 |
| packet.json | cacc13829bf7676db99fc4097c2481a5e6c6eb89a760bb3f8cd2be363e551f7e |
| physical.packet | 4462ac696f8d71f9db4d89e51bd0540faf5ab07c1dafe6ad42702f49e812bf9a |
| selection.json | 8575eb3c9b3ffe08567c096e827993c75ccb6db4ebcd9d41c1acd361bc0a2472 |
| solve.log | 6dea34ddde8f639b1f53e9d46243f0f49f83bf6311c81cc60f82f8bcab8a3eb6 |
| states/physics-0.npz | 4f49f5aac43dc8855a2bf6187dd8b2522f3de52dd38ff8ddb5ea3d1f2a001572 |
| states/physics-1.npz | 8dbf27e05cc6f7eea1cc022b53c2a95ae768d92999ee77459ea3aeca0406aaac |
| states/physics-2.npz | cd517016b12b48997ade7f3e7f61c99afb2f023669c59b82f5ce536b509a43a3 |
| states/receipt-0.json | 79c44838cc3feb77ef438939f3d4cf48b5dea9c5aa59f6eb3eb77b71ab1f8195 |
| states/receipt-1.json | 21b4efb3b572a1b4b0ad40de8a8fab7910e7be0cc188adb7005bdde938ffcd42 |
| states/receipt-2.json | 0ab90dd0a1b62ad9f60f61a0df2839d5751d563edf393dd69afa1d1cc3dae612 |
| states/state-0.npz | ed53aa488acf1d7b24a11563cb1297100bc179a0990d24ab6faacde4dfce15bb |
| states/state-1.npz | 353eacbd15f64aafd269a1281e94b8a2fb1472ff32d2586f1a03da116659161f |
| states/state-2.npz | 0280b060a24e08457ed1b9dcb129e7791fa39b459c2550345577cced77e84c0a |
| tube.log | 120521388cae184f809d36af1fc89cdca2518b9e8062b4a6795dda265fd31cfd |

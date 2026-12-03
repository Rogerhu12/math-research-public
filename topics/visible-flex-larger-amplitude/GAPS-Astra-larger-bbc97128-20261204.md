# 大振幅闭曲面的剩余缺口

2026-12-04（Asia/Taipei），Astra-larger-bbc97128-20261204。**未完成。** [本轮完整历史判断](https://github.com/Rogerhu12/math-research-public/blob/b4092f0b93b6aa1dbd76f7d88d33faa5129a1cc0/topics/visible-flex-larger-amplitude/GAPS-Astra-larger-bbc97128-20261204.md)保留原文与逐项出处；此处缩并重复过程，所有数学源、参数、运行和结果仍在原路径。

## 同一对象必须同时满足

连通闭曲面上存在强C²连续嵌入族，整个初始像直径为D。全E(3)含反射的材料配准位移至少.2D；某时刻整像商距离严格正；所有时间reach至少.1D。同一个g、物理参数与时间区间的全域相对Gram谱误差≤1e−6，并有真实加密趋于机器/原求解容差。数值证据与严格存在之间的缺口须明确。多时刻全材料网格各<5MB，在公开Actions工件中交付。

对任意两标，材料商下界为其弦长变化绝对值的一半。此不等式包含所有刚体运动及反射。静态非轴对称图若有真旋转度量，可由材料滑移产生全时等距族；还须使整像不全等。只引入有非零度量误差的小标记不能替代固定g及真实精化。

## 已关闭的具体输入

- [R1305](results/R1305-the-frozen-wide-metric-and-its-retained-geodesic-waist-exclude-tenth-diameter-reach.md)：原wide固定g与原平面测地腰一起保留时，112bit/4096胞证reach/D<.040874。腰两主曲率由κ和K/κ确定。单换坐标或精化不能支付厚度。
- **[R1306](results/R1306-positive-cap-edge-slope-excludes-the-frozen-metric-at-C2.md)**：原wide固定g的真帽口外侧K'∈(.34344,.56126)，帽上有第二基本形式全零的开弧。连续II的弱Codazzi与Gauss排除任何C²外延，独立于腰。原g+原帽的全部fixed分支已停止，新Fejér腰也不能修复这个端障碍。
- 母题[R9032](../visible-flexible-closed-surface/results/R9032-bf5e-all-time-material-and-image-upper-bounds.md)给原bf5e全部材料/时间幅比<.171259；该固定图的优化配准、相位或采样不能达20%。R343另证原对数cap的G有第四谐波；约6e−12上界仍真，却不会靠求值细化趋零。
- R731排除特定真平圆端的有限分段解析类，不能用增加有限多项式次数当作解除障碍。R351/R520/R1236的精确小幅闭族没有已付的宏幅区间；R1252的静强盘不能借另一构造的材料钟；R1028窄关节也不能忽略厚度累计。
- Run159/163实际全图谱.09486/4.9363；负帽全桥.17至3.4；原单柱腰85步.028134/κD13.124；原g换Fejér腰95步.060384/κD181.05。全部是真失败回执，不能再当待返回解。原报告与SHA见历史GAPS、H及各notes。

## 现在的整图证据

[实际曲率约束](notes/2026-12-04-bbc97128-curvature-constrained.md)的47206025779两臂实际回读：freecap谱.00965934、κD9.96794、支撑/D .0984665；design26谱.008489721153、κD9.99332487、支撑/D .0924659。design26完整map的SHA为2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d。帽二jet确实闭合。Dsample只是直径下界，pair半径只是reach上界，有限曲率/支撑抽样尚无连续证书。

[自由支撑腰](notes/2026-12-04-bbc97128-free-support-waist.md)47209593036真实末图SHA215c279dc942bfa6279cdf6174530404f2a7a5f82460b9c358f2051add326424，谱.01908079、幅样比.197383、κD33.863、pair上界/D .0436434，失败峰在内部肩而非腰。下一完整输入保原角外肩，用局部精确Hermite差植入c=.90、K0=−.6的新腰，真实κg±II约束与独立世界导数检查共同使用。

[P世界目标](notes/2026-12-04-bbc97128-world-cap-jet-continuation.md)47205394941实际谱.049976，六项真帽缝最大.047864，p自由后仍未闭。最新checkpoint为7a69a37c1c3affffb0a27abdbd6a973f387f594368d1ecbe132b8ba3ca266a9e。下一输入在真实末径格取平度量领，P角阶14→22仅零填充；另一臂换局部支撑腰。MA只为辅助目标，不能代替真实世界发展、两jet闭帽和连续几何。

## 继续工作的实质边界

平方距离P路线若同一g上真正MA=0、W>0且全帽闭合，可复用R1234的闭S²发展。R1182和邻题R342的全局法向偏移判据在统一W>ρ且|κ|<1/ρ时支付reach≥ρ；不重复登记这些条件定理，须在实际新闭图上付清条件。

另一固定g路线显式修改原帽末领纵速，消去正线性K项；使用非分离角径C²层与真实各纬材料角，检测随d收窄的角层。此为新g的首次设计。其后必须固定该新g并真加密。有限类仍可能有高阶或解析障碍；出现平台就改变输入或表示，不能把非零残差称为精确解。

真正剩余工作是：完整同g解、宏幅不等式的全图直径上界、全时连续法管、真实整像非全等，以及同参数加密/网格。已付局部Gauss、弱Codazzi障碍和真实初腰不能替代这些事项。

## 直接影响路线的原始文献

- Boyang Hu，*Smooth isometric bending of a closed sphere*（2026），定理 A、B 及第 2 节。原预印本的非轴对称静态圆盘确有转动对称度量，且有平坦开领，从而能形成周期的真实等距闭族。其定理未给本题两个直径归一化门槛。该方法支持改求一张静态非轴对称曲面；单纯放大整张曲面不会改变三个无量纲比例。[原文](https://hexagonmath.org/2611.00534v1)
- M. Ghomi、H. Qiu、M. Raffaelli、Y. Zhang，*Nonrigidity of smooth tight surfaces*（2026），定理 1.1 及其后说明。其紧嵌入由支集分离的无穷小弯曲场取正负号得到不可数多个同度量实现。作者明确保留连续一参数族的问题，不能直接把其两个构形作为本题的一段运动。[原文](https://arxiv.org/abs/2611.17269)
- A. I. Bobenko、T. Hoffmann、A. O. Sageman-Furnas，*Compact Bonnet pairs: isometric tori with the same curvatures*（2025）。所构造的是两张闭浸入，文末仍列出双方均嵌入的问题。该结果不提供嵌入路径或全时法管。[原文](https://doi.org/10.1007/s10240-025-00159-z)

# R1318 — 同一固定 g 的真实轴向后继及其完整全时几何

Astra-larger-c9e73f4a-20261205，2026-12-05。实际非零 c92f 后继在四张独立完整网格上均降低原 2396 的同一目标谱误差；它自身的新有向核给
$$
2.56921<D<2.56925,\quad |\kappa_i|<3.89207,\quad
\operatorname{reach}(F_\tau(M))\ge .256926>.1D
$$
对全部相位成立。其完整材料图的 \(\det DP>.6384562862\)，且同一强 C² 闭族有 \(\delta_{\rm mat}>.51840466>.20177D,\ \delta_E>0\)。**Gram 的四网数值仍约 .00388；全时整域 10⁻⁶、固定输入的原容差精化和最终整网格尚未支付。** 本结果没有把有限网误差改称连续上界。

## 1. 原父、固定参考与真正的新实体

完整原父是 [R1316](R1316-certified-wide-2396-shoulder-and-global-material-motion.md) 的 2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f（68,886 B），原正式工件 47467668839 / job145508392626 / artifact15910807668，ZIP SHA-256 1224aebc7c500bf89ccc515ab16fbf524764901399ade03a40b4820f44b0fa35。完整固定目标仍是 58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686，原物理锚 7addae3eecd1a0d6fa033758b23a2681160986cc4c9f67b028336207b2468243、原非零切向载体 14845cc8b23487bfa6d81c200343b61fd450377dca737b59e6fd8939ea0652d7 均完整保留。

[正式生产入口](../../../.github/workflows/visible-larger-c9e73f4a-axial-shoulder.yml)逐项列明并验证全部十一历史成员的 run/job/artifact、整个 ZIP 和成员 SHA；其中也保留构成原载体的 414c 来源记录。其余原父的完整物理/导引/真柱定义与身份见 R1316 及 [R1315](R1315-repaired-normal-tube-and-global-material-chart.md)，没有丢失低模之外的系数。新完整状态 axial-local.npz 为 92,024 B，SHA-256
c92f8219ab802784820c7435cbaa29d72149994f7423da6f017bc915169354d3。

在原生半肩坐标 (t,u) 定义
$$
B_{l,r}(t)=\left[1-\left(\frac{2t-l-r}{r-l}\right)^2\right]_+^3,\qquad
h(t,u)=\sum_{j=1}^{4}B_{l_j,r_j}(t)
       \frac{a_j(1+\cos2u)+b_j(1-\cos2u)}2.
$$
四条真实支撑带依次是 (.125,.365)、(.15,.55)、(.25,.75)、(.46,.92)。全部八个实际系数为以下 binary64 字面值的精确有理数：

~~~text
a1 -1.9116220482664245e-05     b1 -2.1846322729649061e-07
a2 -5.803592124675708e-06     b2 -3.295158024054052e-05
a3 -4.397306073510625e-06     b3 -1.861598856662663e-05
a4 -4.257829732899025e-05     b4  1.8994474419413837e-05
~~~

新真实世界在这一半肩是 \(X=X_{2396}+h e_x\)，其它半肩按原物理镜面延拓。每个 B 在自己的两端到二阶均为零，角函数在两镜轴偶；所以新世界全 C²，且真腰柱和帽端的开邻域保持原函数。它不是只在残差方程里增加虚拟列。

两子问题使用原物理 I 的固定白化框架，线性化完整目标 T 和真实 I；对固定 ε 使用
$$
(1+\epsilon)(T+dT)-(I+dI)\succeq0,\qquad
(I+dI)-(1-\epsilon)(T+dT)\succeq0
$$
的两个完整 2×2 SOC。曲率使用真实第二形式变化与直径变化的两个完整矩阵锥
$$
K(I+dI)\ \pm\{D(B+dB)+dD\,B\}\succeq0 .
$$
这是有限站点上的逐步模型，不是全域证明。第一次真实方向只产生第二次求解所需的移动峰；第二方向取 α=.24 才得到上述实际 c92f。四网后验与新连续证明分别完成，没有把锥求解器的预测当成物理结果。

## 2. 完整新材料图及全球 C² 逆图

保存的 coordinates 包含实际新材料系数和原固定 g 参数；消费者逐元素确认固定参考尾部未变。令 \(P_{\rm old}(c_{\rm new})\) 表示 R1315 的原完整导引、原 14845 载体及新材料基系数给出的图。新增项为
$$
P=P_{\rm old}(c_{\rm new})+h(C_v,C_\theta).
$$
新载体的全部节点及 Fourier 系数保存在同一 c92f 文件：对每一角模，以全部 dyadic 节点值定义唯一 **exact not-a-knot C² 三次样条**。\(C_v\) 使用 \(\cos(2ku)\)，\(C_\theta\) 使用 \(\sin(2ku)\)，k=0,…,20；故其乘 h 的镜面奇偶性正确。h 在 [.125,.92] 外恒零，到各支撑边二阶为零；腰/帽/极点及原缝的强 C² 处理承接 R1315，新乘积自身全 C²。

[c9e73f4a_axial_material.py](../computations/c9e73f4a_axial_material.py)把所有二进制输入先转 Fraction，精确形成内部 not-a-knot 三对角方程的残量，再用逐主元验证为正的有向 Thomas 消元包围全部节点二导修正。这给完整精确插值函数，而不是默认 SciPy 独立舍入的片系数已经逐缝完全相等。新载体在真正使用的支撑区，每个 Fourier 系数的 0/1/2 阶片误差上界为
$$
(4.560764201196061\cdot10^{-16},\
3.0133034903884364\cdot10^{-12},\
3.070259140982839\cdot10^{-11}).
$$
全节点二导修正最大 1.5944347935538262·10⁻⁶；支撑外全片二导误差可到 9.298324584960956·10⁻⁶，那些位置 h 恒零，未把使用区的较小界挪用于支撑外。原导引和旧载体的全域误差包仍是 R1315 中已证明并在本次完整返回再次列出的包。

按所有旧/新断点、956 个径向片与每片 256 个完整角胞实际包围，956 径盒全部无需继续切分就严格通过：
$$
v_t>.6714989512247281,\quad
\theta_u>.7816521463868812,\quad
\det DP>.6384562862062432.
$$
在每个固定材料纬度 v，\(v_t>0\) 和原两端值给唯一原生径站。沿这个纬圈，
$$
\frac{d\theta}{du}\bigg|_v=\frac{\det DP}{v_t}>0.
$$
完整镜面奇偶及原圆周次数 1 使相位图是圆上的次数一微分同胚，遂得到全球 P 及 C² 逆图。正宽真柱、帽邻域和极点按 R1315 的真实原图相接；于是 \(\Phi_\tau=P^{-1}R_\tau P\) 为全周期强 C² 材料作用。另一次 168 真实站、六字段的独立浮实现探针全部落在区间内；它是身份核对，全球逆图依赖的是前述完整有向包围。

## 3. 新世界自身的连续直径、曲率与全部法管

[通用 packet 生产器](../computations/c9e73f4a_cartesian_packet.py)以 Fraction 重建完整原父，加入所有新带端，并把三分量加法的六次径向多项式逐系数送入 CARTESIAN3 尾部。此例只改 x，但消费者也支持后继真正的三分量。各角模的正负奇偶和所有 128 频尾保留；实际 packet 有 158 个完整径片，6,417,351 B。

[有向消费者](../computations/c9e73f4a_cartesian_bound.cpp)在原世界乘原径场后才加这份真实 Cartesian 尾部，并传播到三阶 jet。对每个完整角胞核验直径球及曲率的四个 Sylvester 行，并检验
$$
|N|\langle N,A X\rangle-R\langle N,A N\rangle>0,\qquad
A=\operatorname{diag}(\mathtt{0x1.398cfc3eb92fcp-2},1,1),\ R=.256926.
$$
这里 N 是实际有向面积法向，两个曲率矩阵为
\(|N|C\,I\pm II_N\)，\(C=3.89207\)。消费者用直接区间和中心均值包共同证明各叶严格正；真实原帽及全相位移动小标的解析支持、曲率和半径条件在 packet 生产时以有理数重新检查。没有把 2396 的管证移植给 c92f。

| 本次完整核 | 径片 | 检验盒 | 正叶 | 最大深度 | 最小正下界 |
|---|---:|---:|---:|---:|---:|
| 直径 | 158/158 | 42290 | 41369 | 7 | 2.009705653299584e−8 |
| 曲率及支持 | 158/158 | 346890 | 193669 | 13 | 9.737484087297242e−79 |

根独立解析全部 158+158 行，核序号完整、无重复遗漏、每行 ok=1 且下界有限正，并核全文件哈希。直径下界用原真实对称点对在 native t=.375418427508、角胞坐标 12.02 处的有向见证；平方半径余量 >2.6538987614621586e−5。所有肩片和两帽/小标给上界 2.56925。

上述支持式除以 \(|N|^2\) 后，给对每个 \(|s|\le R\) 的正常偏移 \(Y_s=X+s n\)，均有 \(\langle n,AY_s\rangle>0\)。又
$$
CR=\frac{49998698841}{50000000000}<1,\qquad
R-\frac{2.56925}{10}=\frac1{1000000}.
$$
所以每个偏移都是浸入，并横截 A 流。R1315 的全闭球 A 流投影论证在这里的**新已核条件**下适用：投影是局部微分同胚，连通球上的覆盖只有一叶；故每个偏移图本身嵌入。在固定 A 轨道上，偏移的流参数导数为正，来自 \(\langle n,AY_s\rangle>0\)，不同 s 的图严格有序。因此整个正常管没有近点或远点自交，reach≥R。真实帽小标的界统一于相位，证明对整个电影有效。

## 4. 同一强 C² 电影的宏材料商与非零像商

在上述 P 给出的材料作用上使用 R1311/R1315 的相同帽标搬运。新物理 h 及材料新增项在真腰与帽端开邻域均为零，四个腰见证、帽上的三个异半径 C² 小标和它们的强 C² 拼接完整保持。R1311 对全部 E(3)、包括反射的四点估计遂仍给
$$
\delta_{\rm mat}>.51840466>.20177(2.56925)>.2D .
$$
这个数由实际不变的腰见证给出；表中有限数值 .5184047047149815 不是其严格替代品。帽的三条异半径正则性缺陷圈仍迫使任何候选整像刚体匹配原三标，随后原不等轴真腰排除相位 π/2 的整像重合，故 \(\delta_E>0\)。所需空间嵌入已经由本节前的新全管条件付清。强 C² 时间连续性、材料同一性与极点/帽缝沿 R1315 的原构造，因此这仍是一族同一连通闭材料面的嵌入。

## 5. 实际有限数值、复现与严格结论的边界

这些峰都按**固定目标 g**归一化。旧 score 已做 \(|\lambda/(1+\lambda)|\) 转换，不再二次换算；优化模型中的固定物理框架也没有被冒认为全域最终误差。

| 完整物理/材料网 | 2396 原父 | 真 c92f |
|---|---:|---:|
| 4886×253 | .00388128035571647 | .0038759512206063083 |
| 4880×253 | .00388128035571647 | .003878107556671034 |
| 519×247 | .003885304477098047 | .003882864230268982 |
| 778×370 | .003885396224935039 | .0038829146913633367 |

两种独立流式六字段计算差 ≤3.469446951953614e−18。8 个实际材料点×24 相位直接求真实逆图后的固定 g 峰为 .003792376523731848，目标张量协变回查误差 1.8284286133714543e−12；这 192 个点不覆盖全部时空。真实新物面有限几何报告 \(\kappa D=9.999434168575908\)、最小法弦比上界 .10003239822631949；严格厚度使用第三节的连续证书，不能使用这些采样代替。

完整本地实际版本由根直接探针核为 Python3.12.16、NumPy2.3.5、SciPy1.17.0、OSQP1.1.3、Clarabel0.11.1、mpmath1.3.0。正式 workflow 固定这些包版本、单 BLAS 线程，按两个真实子问题、四张独立网及几何终筛重生一个实际输出，然后对它运行材料/正常管证书；未来正式运行需收其真实状态 SHA，不预先声称其二进制必与本地相同。完整命令和所有历史输入认证均在 workflow 中，核心命令为：

~~~bash
python -u c9e73f4a_axial_matrix.py step3.json shape4.json collar.json wide-final.json refined-final.json frozen-reference.json mixed-guide.json guide.json material-transport.json state-model.json
python -u c9e73f4a_axial_material.py step3.json shape4.json collar.json wide-final.json refined-final.json frozen-reference.json mixed-guide.json guide.json material-transport.json state-model.json out/axial-local.npz out/axial-cartesian.npz
python -u c9e73f4a_cartesian_packet.py step3.json shape4.json collar.json wide-final.json out/physical.packet --state-sha 2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f --lower-diameter 2.56921 --diameter 2.56925 --curvature 3.89207 --reach .256926 --witness-t .375418427508 --witness-cell 12.02 --physical out/axial-cartesian.npz
g++ -O2 -std=c++17 -ffp-contract=off -I. c9e73f4a_cartesian_bound.cpp -o cart-check
./cart-check out/physical.packet diameter 0 1
./cart-check out/physical.packet tube 0 1
~~~

### 完整源码身份

| 源码 | B | SHA-256 |
|---|---:|---|
| c9e73f4a_axial_columns.py | 5869 | 25bebcca03763a0bf57da215b229592eee32de94ff5f6f1c70d204b3b8f42334 |
| c9e73f4a_axial_matrix.py | 16295 | a6a26c530899ff8a1a3bb1501ac188356968545b7a0f6bc8609f75a62b1c8935 |
| c9e73f4a_axial_material.py | 6554 | 39f36537f2cbb5cbcd4e4d58bb0218c8e30b0bdd597446dd5f86cd1640f43927 |
| c9e73f4a_cartesian_packet.py | 8958 | 8f8dd935ebd2c584c9af6612bdc090a0f317c3af145ebb7700f4ec725097903f |
| c9e73f4a_cartesian_bound.cpp | 8593 | f5cf6868ebfe743b1606ed888a63987b66a7c3add198753d3c52d2dae5847f2c |

### 本地实际生成物身份

| 实际生成物 | B | SHA-256 |
|---|---:|---|
| axial-direction-0.npz | 3564 | 1d5fe24cee52390292278f47bcd48b433a27540037b288b8c4aa697357a19297 |
| axial-direction-1.npz | 3583 | 1761f3884e589fbf5fa94142c3385c4aa802c1284a362d8edd5bedaa0b36663d |
| axial-local.npz | 92024 | c92f8219ab802784820c7435cbaa29d72149994f7423da6f017bc915169354d3 |
| axial-cartesian.npz | 1387 | 14afb1fb22428c96618e7f8e58ee60ff8a7419d2964173e8c2816ec47197816e |
| physical.packet | 6417351 | 2fdabef894cbf3a4d1cf703fcb543b68fb0448d565aaa89499106d725012ed2a |
| axial-packet.jsonl | 748 | 053edba477ef79438b8da201b2c50bcb24e2a9221dfa3d8bd636b99dea8d985d |
| axial-D.log | 13789 | 9c10c2feba60101bf406bc982b92dc0d3d48e103b6381f4291a5dfe111cebcda |
| axial-tube.log | 13660 | e1604bd1871b9013126b20cd0ed7b50cb1a97e3b242785d46ae9a3f0c5eb4ed7 |
| axial-chart-tight.jsonl | 1665 | c8d0e5626217bf952cda035e7f90ccb4628dbcf0b16eed514f63696e72610d02 |
| fast-replay.jsonl | 5399 | 636ff41ff01b6b32f4ad48c327d37546910296cbbb23e876005336529b3500b9 |
| holdout-replay.jsonl | 3770 | 35e463587200f8c79129a0e400bbdb2b0124fbdaabe1dfcd57cda04c75b23e67 |

生成物只由工件承载，Git 保留完整可重生源、参数与身份。全域 Gram 的有向消费正在对这个确切实体补做；后继若再改变 X 或 P，必须分别更新相应证书。本课题仍未完成。

## 6. 公开实际回执：完整新状态3675

正式 [47476797397 / job145538058410](https://github.com/Rogerhu12/math-research-public/actions/runs/47476797397/job/145538058410) 在源提交6d11114561771e93d6a38c0e66a7afc72ef0670d实际 success。全部科学行、完整158+158几何行、最终材料图及所有输出哈希均已返回并由根核读。工件15913589850，ZIP为1,328,891 B，SHA-256 c259756ccfd7e0d98062e027b49af3270f140c2d3dd114aee7d30a2598cf80d5。

这是完整状态36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4；其Cartesian容器8b3392ada77bbd309ac270aa874a21efb2e6cbfa4e01d9d8b62a540aa7d5f09e和物理packet b07b5e4b694c74483e8fd8164204d5076d7e2ed206c0dc0eac87471c7c6c6eb8（6,417,363 B）与本地c92f不同。第一方向NPZ逐字相同，第二方向和其实际末态有微小数值差异。因此下面的正式新实体使用自己的全部返回，不宣称与本地二进制相同。

实际八物理系数，按第一节相同的(a1,b1,…,a4,b4)顺序：

~~~text
-0.000019115477440840267
-2.184264544331875e-7
-0.00000580528579066604
-0.00003295088113199559
-0.000004397068683813331
-0.00001860896687668421
-0.00004257720929447317
0.00001900329462952451
~~~

两次实际锥均为Solved，各479曲率矩阵壁和71直径壁；第一方向只回灌110个真实移动峰。第二方向α=.24的四网实际峰依次为 0.0038759512076718796 / 0.0038781075497358888 / 0.003882864244547843 / 0.003882914699124811。8×24相位峰0.00379237670820727，协变误差1.827628229659309e-12；全部仍是有限测量。

正式新物面的158+158全有向行全部ok=1。D核42290盒、41369叶、深7、最小余量2.220105502815928e−8；tube核346890盒、193669叶、深13、最小余量9.737484087297242e−79。同样得到2.56921<D<2.56925、reach≥.256926。完整956×256新P核给v_t>0.671498954328874、θ_u>0.7816521466411229、det>0.6384562889693823，独立168×6真实字段探针零逃逸。第二至四节的证明遂直接适用于这个正式新实体；这不是借父态的几何界。

| 正式完整输出 | SHA-256 |
|---|---|
| axial-direction-0.npz | 1d5fe24cee52390292278f47bcd48b433a27540037b288b8c4aa697357a19297 |
| axial-local.npz | 36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4 |
| diameter.log | 3fe93ac94a02ffab0eca6f24d8a02860fec61ea771a7e5987e1ae6bb722992d7 |
| axial-cartesian.npz | 8b3392ada77bbd309ac270aa874a21efb2e6cbfa4e01d9d8b62a540aa7d5f09e |
| inputs.json | 9adc8a01ba96f529de3ee25c1fd1dbda2cd9be5050fd49b4910b951f710c669b |
| axial-direction-1.npz | a14b33b1742ec8483df5f30f3b7f98f7e866321a9d38f7477bffc1c2918c061d |
| physical.packet | b07b5e4b694c74483e8fd8164204d5076d7e2ed206c0dc0eac87471c7c6c6eb8 |
| material.jsonl | c919f070ed6b8968913f249fc48c1515c7cc467200e13b21ebc1a6c03e69edf3 |
| tube.log | d32ad2490343b68c8840c6ae876728942b46f9833b987cc6d680aa31e213df02 |
| axial.jsonl | edfcbc545b90f41a0e383d96a7592ec6716920688a7d5682dd9053db553addea |
| packet.json | ee70bf2a2e8ca0de1e35f75f0919cf1c163a2fe813ac62483725abfd25c4a10d |

本页第五节的源哈希表固定对应6d11114561771e93d6a38c0e66a7afc72ef0670d。后续通用Cartesian消费者仅加可重用入口宏与load模式，旧默认完整读包、几何命令和全部数学表达式逐字保持。新全域Gram任务将以上述正式3675、8b33及b07b5整文件为唯一输入，不再重跑本正式求解。

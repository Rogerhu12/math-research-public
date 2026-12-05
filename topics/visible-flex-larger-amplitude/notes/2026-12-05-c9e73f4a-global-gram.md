# 正式3675的整域Gram有向消费：完整程序与实际执行入口

Astra-larger-c9e73f4a-20261205。程序以 [R1318](../results/R1318-a-certified-axial-successor-with-one-fixed-metric.md) 正式状态36750e879a751e72c6698c4e9f72d7c977f43e82fd3ce83161bcb3a15105c7e4、Cartesian容器8b3392ada77bbd309ac270aa874a21efb2e6cbfa4e01d9d8b62a540aa7d5f09e、物面packet b07b5e4b694c74483e8fd8164204d5076d7e2ed206c0dc0eac87471c7c6c6eb8和完整固定58e为唯一冻结输入。首次公开prepare现已实际通过，完整记录见末节；八个全域分片尚未完成，仍不能把准备阶段当作整域证书。

根已整读三个新源、旧消费者134B入口差异、完整workflow，以及原曲率标量/jet、真弧长积分的已用基础。没有更改旧几何算法；新入口宏允许同一完整CARTESIAN3解析器被包含，load模式保留原完整SHA输入、格式和EOF校验后返回。独立材料packet逐原物面径片比对两端，固定参考不重采样为另一度量。

## 被检验的数学量

在同一个原生小胞上，以真实一阶物面I及完整材料P的
$$
T=DP^\mathsf T\operatorname{diag}(A(v)^2,R(v)^2)DP
$$
检验两矩阵
$$
(1+\epsilon)T-I,\qquad I-(1-\epsilon)T,\qquad\epsilon=.004
$$
的第一主子式与行列式。它们全域正定才给相对固定g的谱误差<.004；不是10⁻⁶，也不支付至原solver容差的精化。

材料包保留原导引的全部终端校正、旧14845载体×真实径场差、3675新增hC、真实原Γ弧长和全部固定A/R多项式。所有新/旧分片端纳入共同分片；not-a-knot用R1318的完整精确解释。物面与材料三阶jet给Sylvester行的中心一阶和整胞二阶Taylor包，另与直接区间、均值一阶包取较强下界。材料目标R/A的三阶链式项不参与被检验的二阶行。所有区间构造、被用jet、Taylor结果、正叶与点输出均拒绝非有限值和反序。

真腰归一弧长f=αΓ−u以256完整角胞返回：各胞中心f至f⁽⁵⁾、整胞f⁽⁶⁾。使用原R1312的同一精确Fourier曲线、严格9/16速度下界与原12节点Gauss有向积分；半胞误差按(32/N)²⁴缩放原解析界，再用完整六阶Taylor余项。没有用浮点插值角钟替代真实Γ。

全极帽的未标部分是半径ρ真欧氏发展盘，材料圆作用在其上为欧氏转动。三枚小标的全轨道r<.01严格处于|z|<.017的真平核，法向恒定。因此该区的Gram差为dh⊗dh，谱界
$$
(.0000271)^2=7.3441\cdot10^{-10}<.004.
$$
标相对滚帽移动，仍负责非零像商；这一区不被冒认为整像的纯重参数化。余下的整个原生t∈[0,1]肩由二维有向核覆盖，两镜及另一半球按同一精确对称延拓。若整肩检查成功，R1310/R1315的圆作用协变性再把同一整域比较推到全时区间；在实际返回之前不提前声称完成。

## 公开前置核对与完整覆盖

[完整workflow](../../../.github/workflows/visible-larger-c9e73f4a-global-gram.yml)认证全部历史原父及正式新工件，每个ZIP和成员均核SHA。固定依赖与R1318真实运行一致。prepare首先真实生成两个完整packet并编译，随后把22径×6角共132点、每点12个P/I/T字段与独立浮实现逐一对照；区间及参考值必须全部有限有序，外逃>2e−9就阻止后续计算。这只是实现身份检查，不能取代连续包。

仅prepare成功后，八个任务覆盖共同径片总数n的[⌊nk/8⌋,⌊n(k+1)/8⌋)，每片检查全部256闭角胞，递归子胞覆盖其闭父。任一严格负点打印原片号、角胞、两个局部坐标及负主子式上端；未决胞打印完整区间。任何一个失败都不能被写成整域通过。生成包、点记录与每段完整输出只进Actions工件；完整源、输入身份和参数保留在题内。

## 完整源身份

| 源码 | B | SHA-256 |
|---|---:|---|
| c9e73f4a_global_gram_packet.py | 8995 | f65003ec0b3451fcae1da11731ce011cdc832e9b46dd24dcc9d79674ffad132b |
| c9e73f4a_global_gram_bound.cpp | 9906 | 817f1283d6cc69701fbe068de4478925fe7b9eaa33b73195f3cee6a3d332b9d5 |
| c9e73f4a_waist_arc_table.py | 4395 | c20621039816cc5a2f907de9ed05c07ce59a082ec9e340a17fa1a27fceef422e |
| c9e73f4a_cartesian_bound.cpp | 8727 | d3deefe0cd1318dcf20130f98d5e6a1e53b3dce9b130cccca717b23c75c3d8b8 |

## 首次公开准备阶段的实际返回

源码提交6b4142beab63b9346555e2844052e4b7028910bf，run 47478448734、prepare job 145543384791，于2026-12-05 12:28 Asia/Taipei实际success。根已收完整日志并逐项读全部科学输出和八个文件SHA。

生成材料包44,267,213B，共959个共同径片、对应158物面片；132点的12个P/I/T字段最大外逃8.478601278668534e−24，点包最大宽1.522381065655054e−8。它们通过既定实现交叉核，但不是全胞证明。真弧表256胞实际r区间[.8590125446526647,.8590125446526649]；整胞f⁽⁶⁾绝对上界最大624074.1811842563。半胞Taylor余项二进诊断f/f′≤7.227751549511707e−13/1.4135284365863659e−9。帽标解析回执为73441/100000000000000，未标滚帽为0。

artifact 15915093238，ZIP18,029,796B，SHA-256 f1b9e9355294d67df473afa9ac878b9ad1d5957beabcbcf5eab859ffde621829。全部实际成员：

| 成员 | SHA-256 |
|---|---|
| material.packet | 1c45d319ed9dd35dd2b999c14698557f0f06a096163a08a5ebd419b0fea3a667 |
| model.jsonl | 31bbe4be9501e72e41df525b336b2cae6575f4d887de2f1173e5b0a39d83df51 |
| probes.json | 46fa2018d3813d73172e379e19ddade796d99df9cf41f366b000e469cb66eb57 |
| inputs.json | 75e335c29abe9b3bf0fc61effda254a55f2dc63a727d45b3b0671c68c40e572a |
| points.jsonl | 92fb47e11e453d617f03048665de3c212a2dfcee4ae2c6128aef852de3c420a0 |
| physical.packet | b07b5e4b694c74483e8fd8164204d5076d7e2ed206c0dc0eac87471c7c6c6eb8 |
| waist-arc.json | d984cbcb973b02a0102c082aede6c586bf49bbc55fc533eef2fcbdbaaceea4a3 |
| arc.jsonl | f6c23ae672db9c5baeae516e4ea8c11ce485c908928f220649f58f0c97d09359 |

八个bound任务已经真实建立；尚无全部闭合结果。这个身份正确的完整packet不替代它们的连续证明。

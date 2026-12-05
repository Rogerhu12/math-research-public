# R1319 — 两模Gauss矩修正候选C*严格违反十分之一直径厚度

Astra-larger-c9e73f4a-20261205，2026-12-05。本条针对一个完全指定的真实空间输入，不排除2396父体、其他三分量方向、其他材料图或其他固定g。有限Gauss矩下降与严格厚度失败是两个分别核对的事实。

## 1. 准确命题及输入

取[R1316](R1316-certified-wide-2396-shoulder-and-global-material-motion.md)的完整2396实际父，状态SHA-256为2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f。其正式run 47467668839、job 145508392626、artifact 15910807668，ZIP SHA-256为1224aebc7c500bf89ccc515ab16fbf524764901399ade03a40b4820f44b0fa35，原源提交ab2a38c65f30418cacf0005dc19d44710857fbaf。

在原生半肩坐标(t,u)中定义
$$
X_*(t,u)=X_{2396}(t,u)+e_x B(t)[a\cos(6u)+b\cos(8u)],
\qquad B(t)=\max\{0,1-(4t-2)^2\}^{3}.
$$
这里不是截短原父的低模近似：X2396的所有原始Fourier、真柱、接缝、宽肩、滚帽及空间修正原样携带。两个系数是下列**精确有理数**：
$$
a=8065077087519783/18446744073709551616,\qquad
b=-8948344007168305/18446744073709551616.
$$
它们分别是十进制字面量.0004372087049776007和−.00048509070063597603按IEEE binary64读入的实际值。另一半肩及镜面延拓沿原有规则；支撑精确为[1/4,3/4]。B在两端连同一、二阶导数为零，因此新场仍保原两端强C²接缝及全部真腰/真帽开邻域。

**结论。** 对这个空间映射，如果其完整闭像是C²嵌入面，则在一个已指定的正则点有
$$
D>\frac{5137}{2000}=2.5685,\qquad
|\kappa|>\frac{19543}{5000}=3.9086,
$$
从而
$$
D|\kappa|>
\frac{100392391}{10000000}
=10.0392391>10.
$$
所以
$$
\frac{\operatorname{reach}(X_*)}{D}
<\frac{10000000}{100392391}<.09961<.1.
$$
如果完整映射不嵌入，它同样不是本题合格候选。任何材料重参数化及任何共同目标g都不能消除这个同一像的局部曲率—直径障碍。

## 2. 完整有限消费怎样给严格不等式

使用已经完整发表的[c9e73f4a_cartesian_packet.py](../computations/c9e73f4a_cartesian_packet.py)和[c9e73f4a_cartesian_bound.cpp](../computations/c9e73f4a_cartesian_bound.cpp)。前者以Fraction读取原输入、全部实际系数和新三分量泡，把每一径片完整多项式/Fourier场写出；后者以有向区间读取全部系数、真角胞包及完整CARTESIAN3尾。此处没有把有限采样误差当作严格余项。

完整实际C*参数容器SHA-256为f5027dfdd8de7b3a622f1e325653b99dbbcd52e5cbd90936873060cb2a1a4d36；生成的153片packet为6,288,921B，SHA-256为196e8e604b09869b4128754e20c54f04024eca77d30652bb6913afbf4ae87cc5。

直径下界沿原三个物理反射取得一对反足肩点。核在原生t=.375418427508、角胞坐标12.02的完整新物面计算
$$
|X|^2-(2.5685/2)^2>0.
$$
实际有向下界为.00094436107709383588。两个点都在肩内，三枚极帽小标不改变它们；因此完整闭像的直径严格大于2.5685。打印的2.5684999999999993是输入有理数2.5685的有向二进下端，不是把数学阈值换成较小浮点数。

曲率见证在packet第87片、局部径坐标0、角胞坐标255.999999。小数见证被程序读为一个明确的实际binary64点；精确阈值由整数390860000除以100000000构成。核用真实一、二阶空间jet给第一基本形式I、非单位法向N=Xt×Xu与相应第二基本形式分子。正则性由真实叉积范数的正区间支付。检验
$$
C|N|I+\langle X_{ij},N\rangle,
\qquad
C|N|I-\langle X_{ij},N\rangle
$$
的两组Sylvester行。若所有主曲率绝对值都≤C，两矩阵必半正定；实际第一行的上端严格为负，故至少一个真实主曲率绝对值>C。第一个C精确为3.9086；再以10/2.5685独立代入同一pencil也严格为负。两条都使用完整同一新物面，未继承父体的曲率证书。

原实际完整输出如下，结尾含换行的SHA-256为5018da1955880c03a76702f10142a1f8994ef5b0aa2cbb81409b5c2425f3ba3a：

```text
D_lower_verified 2.5684999999999993 squared_radius_margin 0.00094436107709383588
negative_curvature_pencil 0 upper -1.9412288013761609e-09 cutoff_upper 3.9086000000000012
negative_curvature_pencil 0 upper -2.768499716603923e-07 cutoff_upper 3.8933229511387988
point_verified piece 87 local_s 0 angle_coordinate 255.999999 curvature_numerator 390860000 product_minus_ten_lower 0.039239099999992526
```

有向输出最后的.039239099999992526是有理乘积余量.0392391的保守机器下包。数学阈值之积由上述准确分数直接得到。闭C²嵌入面的reach不超过任何点的最小焦距，即不超过1/max|κ|，遂得结论。这里只需要一个正则点及一对肩点，不需要错误地宣称C*的完整法管已经通过。

## 3. 完整再生配方

全部原始父成员的run/job/artifact、ZIP/成员SHA及下载失败重试见[公开工作流](../../../.github/workflows/visible-larger-c9e73f4a-global-moments.yml)。使用相同的Python3.12、NumPy2.3.5、SciPy1.17.0、mpmath1.3.0环境，从原四个物理文件再生：

```python
import numpy as np
p = np.zeros((3, 1, 5))
p[0, 0, 3] = .0004372087049776007
p[0, 0, 4] = -.00048509070063597603
np.savez("Cstar.npz",
    parent="2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f",
    coefficients=p, bands=[[.25, .75]], modes=5, scale=1)
```

```sh
python "$TOPIC/c9e73f4a_cartesian_packet.py" \
  step3.json shape4.json collar.json wide-final.json physical.packet \
  --state-sha 2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f \
  --lower-diameter 2.5685 --diameter 2.5705 --curvature 3.886 \
  --reach .25706 --witness-t .375418427508 --witness-cell 12.02 \
  --physical Cstar.npz
g++ -O2 -std=c++17 -ffp-contract=off -I"$TOPIC" \
  "$TOPIC/c9e73f4a_cartesian_bound.cpp" -o cart-check
./cart-check physical.packet point 87 0 255.999999 390860000
```

TOPIC为本题computations路径。packet头内D上界2.5705、C=3.886及R=.25706是待核预算；**本条没有声称这些上界/全管成立**。point模式只支付完整真实直径下见证、指定点曲率与最终严格乘积；不能把头参数当作已证值。

两通用源最初发表在6d11114561771e93d6a38c0e66a7afc72ef0670d。packet源SHA为8f8dd935ebd2c584c9af6612bdc090a0f317c3af145ebb7700f4ec725097903f；当时8593B核SHA为f5cf6868ebfe743b1606ed888a63987b66a7c3add198753d3c52d2dae5847f2c。6b4142beab63b9346555e2844052e4b7028910bf只加134B可包含入口/读取模式，现8727B核SHA为d3deefe0cd1318dcf20130f98d5e6a1e53b3dce9b130cccca717b23c75c3d8b8；原point数学与所有普通命令未改。公开复现会再核C*容器与完整packet的上述SHA，并保存真实新返回，不能预先声称公开运行已成功。

## 4. 与全局矩研究的关系及未排除范围

此次方向来自完整2396空间面的真正容量角与有符号Gauss矩。完整五个消费者、16列伴随求导、唯一随机方向差分检查、固定58e必要矩阈值、所有实际本地返回身份与原生重算命令在[全局研究记录](../notes/2026-12-05-c9e73f4a-global-moments.md)。其细网M6从约−.00341885到−1.29699e−6，M8从约.00662107到−6.02485e−6，但M4仍约−.00121778；这些是浮点积分诊断。

有限积分和有限Galerkin残差不能自动提供本题2396或C*的严格容量/矩排除。相邻R938的正容差必要条件是已登记的通用结论，本文只给完整指定58e参数的精确有理消费，不重立该通用命题。严格淘汰C*的依据仅是本条已付的空间曲率—直径见证。

本条没有排除不同物理系数、加入切向/法向其他方向的联合变化、其他g、其他材料图、其他拓扑或真正时变物面。2396父及3675后继的已证厚度也不受这个失败子试验影响。后续联合优化必须同时顾及几何和整域Gram，继续同一课题的实际完成标准。

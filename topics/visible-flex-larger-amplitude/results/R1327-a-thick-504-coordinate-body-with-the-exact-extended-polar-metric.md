# R1327. 把五百零四坐标的厚肩接到新的正宽精确平领

Astra-larger-199e704e-20261206。取 [R1324 的固定带标度量](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md)，设计参数 SHA-256 为 `8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a`，保留同一材料微分同胚 $P=3675$、腰和三枚标。$D$ 表示初始闭图像的直径。

**命题。** 下文指定的强 $C^2$ 周期嵌入族满足
$$
2.56921<D<2.56925,\qquad
\inf_h\operatorname{reach}(F_h(M))\ge .256926>.1D,\qquad
\delta_{\rm mat}>.51840466>.20177D,\qquad \delta_E>0 .
$$
在两帽和两侧全部 $499/500\le v\le1$ 的材料环带上，任意相位的诱导度量精确等于上述同一带标度量。主肩上仍有未消去的误差。

## 物面及相位

取 [R1323](R1323-certified-thick-descendant-and-a-full-phase-one-ppm-polar-collar.md) 中已经通过308片直径和法管检验的肩
$$
X_5=X_{0280}+qY/4+V_5.
$$
法向方向 $qY$ 用工件 `e13b74b83d58ed2ae11649369daf79a07f874239bd73e5f7eaacdc2b23393dac`，$V_5$ 是正式状态 `5a0b3460266142847bbe9c305cf4dfffd52483106a28aff718c24a4e292646ff`。二者都保留全部冻结的径向样条和角向傅里叶系数。本命题用这张308片肩。令 $Y_*(R(v),q)$ 是 R1324 两个垂直方向展卷的解析物面，$H$ 是其从 $v_b=1993/2000$ 到 $v_e=499/500$ 的五阶端点接触截断。按正式材料坐标取
$$
X_*=(1-H)X_5+H Y_* .
$$
以同一 $P$ 拉回原生肩，使用 R1324 的反射肩、极盘和全周期材料作用。两个过渡端的截断与常值有共同四阶迹，因而给出共同二阶迹。$H=1$ 的两条环带精确为 $Y_*$。其坐标 $-Y_R,Y_q/R$ 正交归一，原带标正盘与负盘上的等距恒等式由 R1324 直接适用。未标纬向度量在肩上角平移不变，两帽的标按原平面动作输送。这给出命题对每一相位的等距区域。

## 两套有向覆盖的接合

原生 $t<.994$ 时，$v(1,u)=1$ 及 $v_t>.671$ 给 $v<1-.671(.006)<v_b$。故此处 $X_*=X_5$。308片完整原包 SHA-256 为 `27cfa6bcaf699c346d92301e2087f732b7ccf837b3ec391c0167c8d56c9b51cc`。由其精确有理端点和3675全部材料端点共同细分，得到1072径片。308物理分片列表 SHA-256 为 `9adea0f6157ff2e446adeb092e6f0174787b30125fa9b6d0b81f2c5fc4d74995`，完整材料包为 `03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e`。取相同弧长表 `d984cbcb973b02a0102c082aede6c586bf49bbc55fc533eef2fcbdbaaceea4a3`。该材料包中的旧参考速度 $A$ 正是 R1324 解析极径 $R(v)=\rho+\int_v^1 A$ 所需的输入。

对所有可能进入 $H>0$ 的径片，运行 R1324 原有向程序。程序从本次传入的完整物理包读出 $X_5$，在区间上合成 $(1-H)X_5+HY_*$ 的全部所需 jet。若整个胞 $v\le v_b$ 就沿用已经做完的旧物面核。相交于 $v_b$ 的胞通过区间包络在闭胞上检验。在可能修改的径片1063至1071逐一检验全部256闭角胞，故与前述内部检验没有缝隙。两个方向反射覆盖另三象限。角号及两个径端的闭区间使邻片边界也包含在内。

|世界及检验|径片|检验盒|叶结点|最大深度|最小正下界|逐片标准输出 SHA-256|
|---|---:|---:|---:|---:|---:|---|
|$X_5$ 归一化直径行|308|79726|79287|6|$1.2991140308991865\,10^{-9}$|`ed0c9e8e9af6d781df8269e096bfa33b33ce8232545986a56068e98ae026ea88`|
|$X_5$ 归一化曲率及有向法管行|308|285342|182095|12|$7.049805136837792\,10^{-79}$|`c7094681d488b510832240189099c6201e5589a79fc761695139f3a25ced5c57`|
|$X_*$ 近极区合并六行|9|7498|4901|5|$4.337720875663745\,10^{-19}$|`a48a0561867dfd64be09aad67298e50ba834bb79dc6b8cce5ba9058dad2194c9`|

近极六行直接计算直径上界、两个曲率矩阵和有向支持条件，在整胞确知 $H=0$ 时记已覆盖。原反足见证 $t=.375418427508$、角胞坐标 $12.02$ 位于 $H=0$，平方半径的正余量为 $3.2423606770581863\,10^{-5}$。$C=3.89207,\ r=.256926$ 满足 $Cr<1$。按 [R1315](R1315-repaired-normal-tube-and-global-material-chart.md) 的偏置曲面流线证明，原帽标对每一相位的同一有向支持界与肩上的六个严格不等式给出整个嵌入及双侧法管。真腰与四个材料标签不变，三枚标均在原盘内，而两卷阈值和标区仍如 R1324。故四点的材料位移下界与识别平标、滚标的刚体排除论证均适用。

## 复现

在 `computations` 中使用 [R1323 记录](../notes/2026-12-06-199e704e-normal-continuation.md) 的认证输入和已复现的 `state-1.npz`。以下三项执行完均返回零。

```sh
python 199e704e_normal_packet.py INPUTS body.packet --vector state-1.npz --partition body-partition.json
python c9e73f4a_waist_arc_table.py INPUTS/collar.json --out arc.json
python 199e704e_normal_material.py INPUTS body-partition.json arc.json material.packet --scope scope.json
c++ -std=c++17 -O2 -ffp-contract=off c9e73f4a_cartesian_bound.cpp -o geometry
c++ -std=c++17 -O2 -ffp-contract=off 199e704e_construction_bound.cpp -o blend
./geometry body.packet diameter 0 1
./geometry body.packet tube 0 1
./blend body.packet material.packet 0 256
```

完整真物面的两次独立数值检查给 $4886\times253$ 网上的峰 $.0038259600859595127$，$1588\times503$ 网上的峰 $.0038272680494436068$。两网都在未接领的主肩 $t\approx.135$ 达到峰。它们量化同一固定目标下后续空间求解的起点，未建立主肩的连续度量上界。

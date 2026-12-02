# 自然 A 壳的自由瓣幅、原跨度回读与稳定性范围

本说明配合 [本工程复现说明](../REPRODUCE.md)。长度用 mm，力用 N，力矩用 N·mm，能量用 J，表中应变已乘 100，单位为 %。

## 恢复计算与绘图

从工程目录执行。原几何的三份 NPZ 与原报告相同，运行前按工程复现说明核验 SHA-256。每个正式运行的参数文件、源码提交、实际网格和系数哈希见该次 run 的回执。下面以 H150、0.6 mm 的 L12x16 为例。用相应参数文件中登记的 case、level 和 mode 可复现其他工况。[运行入口](../scripts/run_amplitude.py)

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python scripts/check_amplitude_readback.py
    python scripts/run_amplitude.py \
      --cache "$Q151_CACHE" --parameters parameters/amplitude_request_c813950b.json \
      --case H150-h060 --level L12x16 --mode all \
      --out "$Q151_OUT/H150-h060-L12x16" --states "$Q151_OUT/states/H150-h060-L12x16"

收集时指定一次参数一致的网格加密序列，同一物理点只选一个版本的原回执。下面的 run 编号指第一批 H150、0.6 mm 的全壳面积规范试算。正式手持结果另选极帽规范，各规范使用单独的输出目录。大于 1 MB 的表自动压缩为可顺序读取的 CSV.GZ。完整系数场留在运行目录。

    raw=results/amplitude_c813950b/runs/46917640095
    python scripts/amplitude_collect.py --frame area_eckart --runs "$raw"/*/*.json --out "$Q151_OUT/summary"
    records="$Q151_OUT/summary/amplitude_records.csv"
    test -f "$records" || records="$records.gz"
    python scripts/amplitude_plots.py --records "$records" --out "$Q151_OUT/figures"

生产批次改传 `--frame polar_caps` 及相应运行目录，完整材料环坐标和极帽平均约束随该 frame 确定。`area_eckart` 与 `polar_caps` 的平移、转动规范不同，固定同名观测时不混作相邻网格。每份记录还注明形变基的 `family_order`。

汇总清单记录每份原 JSON、几何输入、求解器源码、参数、制表脚本与结果表的哈希，并核对正式 finish 回执中的对应哈希。完整的数值证据在每点表和逐量门槛表。两种起点的固定角续算分别保留，图中选取同约束下较低的已测截面稳定候选。若没有截面稳定候选，则将该点标为待核实。绘图范围按实测端点确定，未接受或只有单级的结果用空心记号和虚线表示。[收集器](../scripts/amplitude_collect.py) · [绘图脚本](../scripts/amplitude_plots.py)

## 零瓣幅附近的三个力学问题

记二次谐波分量为 $q=(q_x,q_y)$，$e=(\cos 2\alpha,\sin 2\alpha)$，$s=(-\sin 2\alpha,\cos 2\alpha)$。$C=e\cdot q$，$S=s\cdot q$。令 $G$ 表示去掉整体刚体运动的六条规范，$A$ 表示 $q_x,q_y$ 对系数的线性观测。两极的材料点均可相对移动。

| 约束 | 回读与分类 |
|---|---|
| 固定 $C,S$ | 在 $\ker(G,A)$ 核余力和切向 Hessian。在此截面得到的极小，仍可在改变瓣幅或方位后下降。 |
| 固定 $\alpha$，释放 $C\ge 0$ | 在 $C>0$ 处用 $\ker(G,s^TA)$ 复核原跨度梯度。在 $C=0$ 用固定截面的余力及向正瓣幅的单边广义力 $e\cdot\partial U/\partial q$。负力超出容差时存在沿该射线的下降方向。力接近零时，稳定性另取临界锥上的二阶证据。 |
| 同时释放两个谐波分量 | 在 $\ker G$ 核原跨度余力。超过 $2\times10^{-5}$ 的状态标为“按所用容差非全自由驻点”。通过一阶门后，局部极小或鞍点还需该切空间的二阶检查和网格加密。只有固定截面的 Hessian 可用时，全自由稳定类型待定。 |

余力采用自然参考刚度的对偶范数，单位为 $\sqrt{\mathrm{N\,mm}}$。若方位射线上的径向柔度为 $d>0$，单边力容差取 $2\times10^{-5}/\sqrt d$ N。回执分别保存该力、固定截面余力、自由射线或端点的余力、可行性和互补检查。在 $C=0$ 处名义角度指定驱动方向，此时材料环上相应的二瓣方位没有定义。[原跨度回读](../scripts/amplitude_readback.py) · [方位约束](../scripts/amplitude_orientation.py)

## 与自然 B 的比较

使用与自然 A 相同的材料参数网格，将每个材料点与旋转参考壳 B 上的同名材料点对应。对选定自由壳形态 $X$，定义

$$
d_B(X)=\min_{R\in SO(3),\,t\in\mathbb R^3}
  \sqrt{\frac{\int \lVert X-(B R+t)\rVert^2\,dA_A}{\int dA_A}}.
$$

上式采用行向量坐标。$dA_A$ 是自然 A 中面的物理面积元。B 取原尺度下的精确旋转参考补模。脚本累积 B 和 $X-B$ 的加权均值、二阶矩及交叉矩，用行列式为 $+1$ 的 Kabsch 转动消除刚体运动，保留材料对应。原肩节点和额外帽部搜索点的面积权重为零。输出包括配准 RMS、未配准 RMS、转动行列式、积分参考面积及近零消减的舍入尺度。[确定性检查](../scripts/check_amplitude_readback.py)

$C=0$ 只约束两个材料环矩，其他谐波和纬度的形变仍可能存在。$d_B$ 衡量整个壳在物质对应下与 B 的接近程度。较小的平均距离不能独立推出处处相同、曲率相同、应力消失或状态稳定；本次弯曲能始终使用自然 A 的曲率。早期运行缺少后来加入的回读字段时，相应表格留空并说明证据待补。


## H150、0.6 mm、30° 的一个零幅值保存场

运行 `46938303361` 从满幅向零延拓，在 `P-F24-L12x16-S32` 的末态得到 $C=-8.9\times10^{-16}$ mm。该角指定释放射线。冻结系数 SHA-256 为 `25c6df9172d083430b6c85e5f1ede83d4fd02aebf38e7cddd029b1de23cf30d4`。以下判断只针对这一离散空间。[原态及谱](../results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery-first/first_native.json)

| 允许变化 | 原跨度 G4 读数 | 该场的判断 |
|---|---:|---|
| 固定两个谐波分量与六个刚体规范 | 对偶余力 $9.206\times10^{-6}\sqrt{\mathrm{N\,mm}}$；容许切线 566 正、0 零、0 负 | 通过 $2\times10^{-5}$ 驻点门，固定幅值截面为离散局部极小 |
| 固定 $30^\circ$，释放 $C\ge0$ | $\partial U/\partial C=-4.64000$ N | 从零沿正幅值方向有一阶下降 |
| 只留六个刚体规范 | 对偶余力 $6.55244\sqrt{\mathrm{N\,mm}}$ | 同时放开两个谐波分量时，该场未通过驻点门 |

同场 G4→G6 的径向力相对差为 $1.80\times10^{-10}$，两级固定截面余力均低于驻点阈值。配准的自然 A 面积为 $85842.52356$ mm²，到旋转参照 B 的 RMS 为 **0.00688812 mm**，到名义 $30^\circ$ 完整规定族 $F_{30^\circ}$ 的 RMS 为 **3.67885 mm**。空间相邻级和独立峰值搜索加密仍待核对。两套积分共用峰值搜索网格。[同场 G4/G6](../results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery-G4G6/first_G4_G6.json) · [两种配准的原读回](../results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_ba75_saved_readback_c813950b_phase_and_B.json)

保持以上几何和位移系数，在 0.1、0.2、0.4、0.6、0.8 mm 各自调用 Koiter 本构后积分，得 $U_m/h=0.0002350824709440243$ J/mm、$U_b/h^3=0.21714936870184617$ J/mm³。相对 0.6 mm 的最大归一差分别为 $1.15\times10^{-16}$ 和 0。CSV 中 `source_h_mm` 标记产生这一个场的壁厚，`evaluation_h_mm` 标记重读本构用的壁厚。各厚度重新松弛后的能量须另查对应平衡支。[五厚度 CSV](../results/amplitude_c813950b/fixed_geometry_h060_alpha30_zero_amplitude_thickness.csv) · [独立原读回](../results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_ba75_saved_readback_c813950b_five_thicknesses.json) · [读器自检](../results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_ba75_saved_readback_c813950b_selfcheck.json)

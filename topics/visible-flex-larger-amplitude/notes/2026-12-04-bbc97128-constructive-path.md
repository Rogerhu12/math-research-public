# 一个双轴差 0.64 的闭合对照族及五个同材料网格

本对照族的赤道轴差约为 0.64。新肩的固定角平均度量在 745 个径站、每个四分之一圆 153 个角节点上的最大相对谱差为 **0.01367261**。这个数超过题目要求的百万分之一。下面的闭合构造和网格给出一组可以复算的强幅度边值问题初猜。曲率、支撑、直径尚未在整条新肩上作向外包围。

## 固定图

取邻题 R298 §4–5 的真实未标记北半面为 $W(s,u)$，其中 $s$ 是赤道起算的正弧长，$u$ 是物理材料角。保留 R300 的四个固定材料标记。程序和参数文件分别为 [固定图求值器](../computations/bbc97128_constructive_candidate.py) 与 [保存的最终系数](../computations/bbc97128_constructive_static.json)。将参数文件的有限小数按 Python 的 IEEE binary64 往返规则读成精确二进分数。取 $S=1.59$ 的保存字，$t=s/S$，$h=1-10t^3+15t^4-6t^5$。当 $0\le s\le S$ 时取

$$
Y=W+(1-h)(\sigma W+b e_z)+h\Delta\gamma+V.
$$

参数给出 $\sigma=0.042$ 的保存字、$b\approx-0.06192809$ 及全部控制点。$\Delta\gamma_x+i\Delta\gamma_y=\sum_{n=-191,-189,\ldots,191}d_n e^{inu}$，其中各 $d_n$ 为实数，$\Delta\gamma_z=0$。设 $B_i$ 为保存结点上的五次 B 样条。水平复分量 $V_x+iV_y=\sum_{i,j}B_i(s)p_{ij}e^{i(1+2j)u}$，$-10\le j\le10$。竖直分量 $V_z=\sum_{i,j}B_i(s)q_{ij}\cos(2ju)$，$0\le j\le10$。两端各三行控制点取零。

当 $s\ge S$ 时取 $(1+\sigma)W+b e_z$，覆盖原末肩、原六宽桥、圆锥和整帽。$S$ 处 $h=h'=h''=0$，且 $V$ 的前两阶径 jet 为零，故两边的完整二 jet 一致。腰上 $h=1,h'=h''=0$。$V$ 及其前两阶径 jet 为零。于是 $Y(0,u)$ 水平、$Y_s(0,u)=e_z$、$Y_{ss}(0,u)$ 水平，南半球的 $J_zY(-s,u)$ 在赤道精确 $C^2$ 粘合。这里的 $W$ 是来源定义的真图。代码在抽检中使用原 Cartesian trial 和原已拟合的径向标架。

按 R294 的 $\alpha=\pi t/2$，先取未标记的 $R_\alpha Y(s,u-\alpha)$，再在固定材料圆盘加上已统一放大 $1+\sigma$ 倍的原标记。两片真平 cuff 都服从原材料旋转与空间旋转相互抵消的恒等式。原标记中心按北三南一放置。赤道的一对相反材料点在两个端时刻的弦长之差给出材料误差下界 $|Y_x(0,0)-Y_y(0,\pi/2)|$，已经扣除全部刚体。五个网格共用同一套面和材料序号。

## 固定比较度量与几何数字

未标记旋转区取 $g_{ss}=\langle|Y_s|^2\rangle_u, g_{uu}=\langle|Y_u|^2\rangle_u, g_{su}=0$。完整的定义在所有正常角圈上均取静态图角均值，故 $S$ 处度量没有切换。在极帽的原 $r,u$ 图按张量变换，在平 cuff 加上固定标记高度的 $db_j\otimes db_j$ 项。反射使 $g_{su}$ 的角平均为零。未标记区的范数误差对材料相位平移协变，故检查一张静态图就能找出全时共同的违反点。半权端点四分之一圆求积使用了两条反射对称。

项目|新肩抽检值|$s$|$u$
-|-:|-:|-:
相对 Gram 谱差最大|0.01367261072736|0.10118182|0
原点半径最大|1.55494966373|0.98652273|0
支撑最小|0.32242009463|0.57818182|1.49845702
主曲率绝对值最大|3.14141339527|1.34065909|0.25835466
高斯曲率最大|2.49367746530|0.84920455|0
Gram 行列式最小|0.20363129824|1.42738636|0.80606654

腰极差抽检为 0.6399999999999995。用 $2\max|Y|$ 归一，材料下界代理为 20.58%。原 R300 整帽最大主曲率上界缩放为 $3.283270/1.042$。在新肩把表中三个几何极值当作近似量时，原 R23 的支撑、曲率法给出 reach 比值代理 10.21%。确认新峰仍由四个帽心独占，以及新肩正支撑、直径和曲率的全域界，均需另付证明。提高同一固定公式的空间采样密度只能解析其现有峰值，不能使真实 Gram 差趋零。

## 复算与五份 PLY

在公开仓库根执行下列命令，使用 Python 3.11+、NumPy 和 SciPy。取邻题 `visible-flexible-closed-surface` 的 Actions run `47052684562`、artifact `15697753376` 的解包目录为 `TRIAL`（含 `cartesian.trial` 和 `cartesian.trial.context.json.gz`）。前者的 SHA256 为 `79354b1f1695e20359c6386f6d3e3e82f09d0ccee8bd5b8912ad32cb49ddb92b`，后者压缩文件 SHA256 为 `54076f1d2168b7425acc9612103be3f520953220b92d2987bf9ab1df6f4a2d3a`。另取 run `47092546465`、artifact `15712980003` 的 `bundle/mesh` 为 `OLD_MESH`。该整份 ZIP 的 SHA256 为 `24c4611515715582cc79535423abffc743d64ad3d6f12d4c8b9d349bf9103abf`。脚本亦逐一核对五份原 PLY SHA。参数文件已带原物理角变换的保存系数。

```sh
OPENBLAS_NUM_THREADS=1 python topics/visible-flex-larger-amplitude/computations/bbc97128_constructive_candidate.py audit "$TRIAL" --nx 441 --nu 153
OPENBLAS_NUM_THREADS=1 python topics/visible-flex-larger-amplitude/computations/bbc97128_constructive_candidate.py mesh "$OLD_MESH" /tmp/bbc97128-closed-comparison
```

按保存的原材料角、侧别、径站、相位变换原顶点，再加入新肩修正。每个 PLY 有 14,018 顶点、28,032 三角面，保留 `z_base` 和 `marker_z_offset` 以表示极帽处远小于坐标浮点精度的标记高度。面索引和材料序号已检。以下是当前 NumPy/SciPy 数值环境实际生成的字节哈希，其他 BLAS/libm 实现的坐标末位可有差异。

$t$|字节|SHA256
-|-:|-
0|2152212|`d84334b7d9d7886405d2bdf5b31677d22a0e430947649a4843425e8570d43aae`
1/4|2153044|`d94915d39a35660630b6b8821258eb2c39f0eecfb05d5b1ecddf8e319d0c537d`
1/2|2153035|`b68caf438afafd4200cf3f2ffccf53e113c5c5a329bba0c48a1c1bd519666cc5`
3/4|2152916|`2583d8819c9327a844c25ac76fe2f37688e970369f390f06e05967e70e078c8b`
1|2152942|`2bc0f1df070682abc76e38b2ef87df7926435da59f7290f37683f44375310667`

本固定图仅供下一轮求解使用。已有真实点的Gram违例足以确定它尚不满足题目标准，不为此图再支付全域区间证书；后续改正必须实际改变闭图并重新冻结输入。

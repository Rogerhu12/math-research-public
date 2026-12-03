# 同一连续经向度量的九个正盘边值与五张重新夹紧的闭图

**数值证据；尚未完成整体闭族。**

[正式 run 47200105569](https://github.com/Rogerhu12/math-research-public/actions/runs/47200105569) 的 [ARM job 144589071154](https://github.com/Rogerhu12/math-research-public/actions/runs/47200105569/job/144589071154) 完成九个相位在两个空间阶数的十八次新 Dirichlet 内部求解、八个中点的独立读取，以及每阶五个完整盘的径向发展和接桥。主线触发 `9b10ad979c78d67c7d009f24f49175ebababf9c1`。总外时 20,932,347,922 ns，含程序内时 20,141,106,014 ns。四个原工件按字节和 SHA256 验证，沿用原三个真实边值和已接受的物理位移。上次的十八次全桥线性模型、经向钟拟合及边值优化均未重做。

## 固定度量

真实腰取 $R=2.56/\pi$，球面尺度 $S=.35$，接口半径 $P=.21$。用经向钟原有的 1162 个内部值和两个解析端值建立分段正函数，选同一个积分归一根。10/16 阶积分给出 $z=-2.15229515\,10^{-5}$、$s(1)=1.3701848856973782$、$p(1)=.21000000000000008$。持出站上两阶 $p,s$ 差各不超过 $2.23\,10^{-16}$。对照原来的离散表，最大差分别为 $1.431\,10^{-6}$、$1.108\,10^{-5}$，钟密度差 $.001227$。新参考逐点曲率的采样区间为 $[-8.26491,10.59592]$；全域区间算术界仍待计算。[连续参考的定义](../results/a-continuous-reference-from-the-released-material-clock-with-the-exact-spherical-and-waist-seams.md)

## 完整盘与桥面的实际结果

保留 $q=0,1/2,1$ 的边界势三个谐模。其余相位通过对应半区间的五次光滑函数插值这些边界数据。每个 $q=j/8$ 独立用 12、20 阶零边界 Jacobi 谐模求正椭圆解。两级九站持出空间最大相对 Monge–Ampère 残差分别为 $1.780\,10^{-6}$、$2.688\,10^{-10}$；细级九个盘的 Hessian 最小特征值在持出点均超过 $.404$。独立幂式 Hessian 与 Jacobi 式的最大分量差为 $2.23\,10^{-16}$。

| 相位 | 20阶盘实体 Gram | 桥面 Gram | 去旧高频混合后的桥面 Gram | 桥面最大绝对主曲率 | 固定初始两极时的末极高上门 |
|---:|---:|---:|---:|---:|---:|
| 0 | 8.2503328e-11 | 0.62365926 | 0.62366112 | 5.293790 | 1.26479678 |
| 0.25 | 7.5555071e-11 | 0.50466236 | 0.50469577 | 3.641940 | 1.37346872 |
| 0.5 | 6.9161129e-11 | 0.50781929 | 0.50787272 | 3.665897 | 1.41716534 |
| 0.75 | 6.3958134e-11 | 0.63947826 | 0.63952715 | 5.064387 | 1.30795467 |
| 1 | 6.7269215e-11 | 0.58027050 | 0.58028542 | 6.594978 | 1.23858979 |

两个阶数使用同一物料标号、同一个归一长度。桥保留既有双端齐二阶位移，按物理长度比换导，重新贴合新盘的完整位置与导数。五个细盘实体的采样 Gram 均小于 $10^{-10}$，两阶独立盘在终相的六导差上限依 $X,X_r,X_u,X_{rr},X_{ru},X_{uu}$ 次序为 $(6.14\,10^{-9},3.03\,10^{-8},1.10\,10^{-8},6.64\,10^{-7},1.16\,10^{-7},4.23\,10^{-8})$。桥面仍有约 $.5$ 到 $.64$ 的真实度量误差。旧法场图混合造成的最大 $X_{ss}$ 分量范数依相位为 4.31、2.98、2.50、2.72、3.38。将其整个置零只改变真桥 Gram 不足 $6\,10^{-5}$。全桥仍需要新的物理位移。

对 $q=(2j+1)/16$，本次只对归档零边界系数作五次参数插值，原边界输入保持精确。八个持出相位上 20 阶空间残差为 $.0002262$ 到 $.0035173$，与 12 阶接近，最大在 $q=15/16$。这定位了有限族的参数插值误差。九个求解站或五个实体上的精度均不能外推到整个运动区间。每一相位的精确正 Dirichlet 解同时存在，近似这族解时可以对同一边值问题作参数微分。[整盘与单个强残差的连续估计](../results/a-fixed-positive-Dirichlet-disk-can-be-refined-on-the-same-spherical-metric-with-a-scalar-whole-disk-error-bound.md)

初始两极高固定为 $\pm1.24$ 时，$D_0\ge2.48$，厚度要求给全部子午测地线曲率上限 $B=10/2.48$。在各真实原标上，用两端切向和该上限对位移各方向积分。在最后一相的 $u=0$，给出的已采样上门是 $H_1\le1.23858979265$，而选定姿态是 $H_1=1.24$，有向投影超 $.0009615050$。两阶所见一致。此门以真实有限端迹及归一化的端单位切向读得；对精确 Dirichlet 极限或全类的严格排除尚须将端迹及该见证有向包围。若初始极高下放至 $1.03$，同一组方向读出的松上门变为 $1.2440761$。该上门并非对任意可调初始高度和任意刚性配准的排除。

## 工件

[工件 15772815714](https://github.com/Rogerhu12/math-research-public/actions/runs/47200105569/artifacts/15772815714)，32,026,621 bytes，ZIP SHA256 `6b782e88e9a9b1875ec74ed936eb036ed1f6cf289f54c378c2cab24d5095d72a`。摘要 `summary.json` 43,957 bytes，SHA256 `efe43d3801ba7c6da86c702561b1bc477ef9ff6e56356bf1761fd2a7aebc94ae`。两个完整参数族、五张细盘和精确参考求值输入如下。各粗盘和逐步计时附在同一工件的 receipt.json 中。

- `degree-12-continuous-phase-Dirichlet-family.npz`，12687 bytes，SHA256 `c3e90897de658a458dcbd1c855268e89ead8d58b85c8f781e62f8081c754b87b`。
- `degree-20-continuous-phase-Dirichlet-family.npz`，27588 bytes，SHA256 `24e26d9d695851cce4bfddf36ef1815c92ffa8f6206ce5ae9c6bd70203c36ef0`。
- `degree-20-phase-0-clamped-physical-disk.npz`，4681621 bytes，SHA256 `893e17165d7bd62110708dfe23ad25085c72f666a11a3a17283453e9c57c1056`。
- `degree-20-phase-1-clamped-physical-disk.npz`，4683704 bytes，SHA256 `33aa99d3e2a6f7cbba86be3e8d83bda537c54194c436672c8feb33651d032122`。
- `degree-20-phase-2-clamped-physical-disk.npz`，4682642 bytes，SHA256 `c925cd577627a56877a215cfc37404841648404cf9dcb327b5ea504d3ada328d`。
- `degree-20-phase-3-clamped-physical-disk.npz`，4682714 bytes，SHA256 `c6dcd7f7c9e1b80862e5a9ef1f08479248b37ef2ad7e9a99f4ffe066518b6fb3`。
- `degree-20-phase-4-clamped-physical-disk.npz`，4683338 bytes，SHA256 `aabff8f7f184b07e675ef066c652c6230c87c7ba56d8fd54f49681f6ffbe8bd6`。
- `fixed-material-evaluations.npz`，118521 bytes，SHA256 `9c1bbc932e94434bc8edc736c8148365b2dc315518a9e952c5bcf6ff395aa77b`。

[固定输入及四个父工件](../computations/fixed-continuous-meridian-and-nine-registered-Dirichlet-data-20261203.json) · [五球夹紧与端切向读取](../scripts/r938_develop_one_fixed_dirichlet_family_and_reclamp_the_five_returned_spheres.py)

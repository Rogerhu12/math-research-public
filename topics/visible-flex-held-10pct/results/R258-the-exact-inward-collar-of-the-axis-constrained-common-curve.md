# R258. 988d 的原共边向内至 $7/25$ 有准确的嵌入等距环领

取 R255 真正共同使用的闭空间曲线，八字段 SHA-256 为 `988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278`。在 $7/25\le r\le R=\mathrm{fl}(.295)$，原材料度量 $g_*$ 有一个从该实际曲线及其指定 Frenet 横向二阶数据出发的光滑周期等距浸入。它在此整个环领嵌入，主曲率绝对值小于 $.472476$，向上单位法向的竖直分量大于 $.97699085$，原点支撑大于 $1.10739833$，原点半径小于 $1.27477234$。

## 实际初值及全角径的界

原曲线的三坐标使用自己的奇偶 Fourier 有理词。把 $P=|G'|^2$、$H=|G'\times G''|^2$、$\mu=\langle\sqrt P\rangle$、$Q=(1+W^2)\mu^2H-P^3$ 代入 R232 的原有号初值，按 R249 的验证法重算。$.075$ 复带上 $P,H,Q$ 的实部严格下界分别超过 $.08702477,.00755369,9.77473\,10^{-7}$。2048 个定向角值结合混叠界、显式频率 640 以外的整个解析尾，给出初始 $.035$ Wiener 带的
$$
 (\|f\|,\|\partial_\psi f\|,\|v\|,\|\partial_\psi v\|)
 <(.413786,.939909,.201410,.488733).
$$
其中 $f=\log(-16n)$、$v=m/n$。包括所有尾项后的原弧长速度乘子范数小于 $1.000001353$。

从真实 $R$ 至 $7/25$ 的 1500 个闭径盒，以 $2^{160}$ 为固定分母，按原 13 宏窗逐盒对 $E=1+w^2$、$q=rww'/E$ 有向包络，无跨原窗未分割的径盒。逐格原 Codazzi 自映射及条带损失满足 R232 的存在估计，走完后剩余条带大于 $.00437622157$，累计有号方程的控制范数上界为 $.030682980$，单位法向累计变动小于 $.001654330$。应用同一个逐模 Galerkin 紧性和缩带唯一性论证，得到无穷模的实际 Gauss–Codazzi 解。径向 Gauss–Weingarten 方程从本曲线真实空间位置、标架出发，角相容差因 Gauss 和 Codazzi 及原零初迹而恒为零。因此原第一基本形式等于 $E\,dr^2+r^2d\theta^2$；此环与标记支撑不交，所用度量正是 R212 固定的 $g_*$。

将这条曲线相对水平半径 $R$ 圆的第零至二阶 Wiener 误差代入 R249 的原 Frenet 几何界，再扣本次累计的角切向、法向和径位移，得开头的主曲率、法向、支撑及半径不等式。每一投影圈的水平极角行列式严格大于 $.27806705$，绕数为一。水平面积 Jacobian 为 $r\sqrt E\,\nu_z>0$，故固定水平极角时，投影半径随 $r$ 严格递增；各投影圈互不相交，整领取得嵌入。

## 固定度量上的剩余连接

此结果只到 $r=.280$。R257 的同材料词准确闭周期正曲率环止于 $.2566$，两者之间有 $.0234$ 的真实材料径向间隔。R255 的有限原 Cauchy 延拓及其两端非零空间残差给数值诊断；仍需覆盖此间隔并使两端位置、切平面及二阶导相容，才可把两张准确等距图接成一张。

[完整有向验证源](../scripts/resume_980f70e5/shared_rim_exact_collar.cjs) · [988d 三坐标原词](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/joint-cbb-free-equator-axes.json) · [同一个帽控制与固定度量标识](../scripts/resume_980f70e5/parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json) · [初始原方程与缩带存在证明](R232-changed-rim-exact-inward-collar-through-0280.md) · [全环几何估计](R249-two-exact-inward-collars-and-one-material-frequency-cutoff.md) · [988d 的有限双侧回代](R255-two-material-axis-constraints-on-the-same-original-cap-and-shoulder.md)

~~~sh
node shared_rim_exact_collar.cjs parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json collar.json
~~~

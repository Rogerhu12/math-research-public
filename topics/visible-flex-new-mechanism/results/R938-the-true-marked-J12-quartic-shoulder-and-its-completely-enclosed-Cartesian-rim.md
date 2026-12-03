# J12 四次肩的整个真实 Cauchy 位置和有向出口

对同一条半径曲率密度为 $\rho(\theta)=.36+.64J_{12}(2\theta-\pi)$ 的标记腰线，取 $p=1+t^4/64$。[真解与法管定理](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md)给出这段 $g=dt^2+p^2du^2$ 的光滑真肩，并给腰柱及上下肩法管 $r=.30$。本次计算把该解与既存的 384 谐波有限参考严谨地登记在同一初始弧长 $u$，直至真实旧档末端
$$
 T=5882007452315891/18014398509481984=0.326517005228893\ldots .
$$
444 个闭时间格覆盖 $[0,T]$，角上覆盖整圈。两个标量的质量角比较给出的 $U,V,|\log(J/\bar J)|$ 末界分别小于 $1.554\cdot10^{-8},1.656\cdot10^{-8},6.050\cdot10^{-9}$。

| 真物料量 | 全 $[0,T]\times S^1$ 相对参考框及其二形表达的绝对误差 | 出口 256 个同标点相对独立 Cartesian 档的欧氏误差 |
|---|---:|---:|
| $X$ | $1.814\cdot10^{-7}$ | $3.180\cdot10^{-7}$ |
| $X_t$ | $9.305\cdot10^{-8}$ | $1.622\cdot10^{-7}$ |
| $X_u$ | $9.306\cdot10^{-8}$ | $1.637\cdot10^{-7}$ |
| $X_{tt}$ | $1.667\cdot10^{-7}$ | $2.881\cdot10^{-7}$ |
| $X_{tu}$ | $1.724\cdot10^{-6}$ | $2.972\cdot10^{-6}$ |
| $X_{uu}$ | $4.076\cdot10^{-5}$ | $7.053\cdot10^{-5}$ |

各列数值均向上显示。第二列前三项依据参考的镜轴锚和纬圈运输，后三项对照用该参考二形形成的 Gauss–Weingarten 表达式；左侧六项都是同一真解的位置导数。第三列另取先前由同一个有限 Cartesian 位置独立微分所得的六项，只在指定出口标记上比较。真实肩由精确等距方程给出；误差表度量其外在登记精度。两列的来源及用途见[整圈标架登记证明](R938-registering-an-entire-true-material-rim-from-one-mirror-meridian-and-the-two-periodic-mass-fields.md)。

计算独立积分真实长镜轴的初锚，再用 224 位区间、七阶局部 $SE(3)$ 级数和余项控制每个纬线子段。四分之一圆 129 个点以有向算术核原始弧长逆。两镜与半转延拓全圈。工件保存 $u=i\pi/256$（$0\le i<256$）的 $X,T,X_u,X_{tt},X_{tu},X_{uu},e,N$ 分量盒和真实 $\ell,m,n$ 三个二形系数盒。余半周由绕 $z$ 轴的半转得到。这为中桥提供了统一的真实入口；中桥的 Gauss 方程、正帽缝、整个闭体的直径和法管、连续非刚性像族仍需另解。

## 官方可复核记录

- 原有限质量场来自 [47082671684/144170398008](https://github.com/Rogerhu12/math-research-public/actions/runs/47082671684/job/144170398008)。文件 `J12-turning-mass-384.npz` 为 4,422,224 字节，SHA-256 为 `bf81bf18e54ae081cd6a32d317a5183782c7135a82cbb9f9eb5b9759795ebf8b`。同标比较来自 [47085835382/144181514262](https://github.com/Rogerhu12/math-research-public/actions/runs/47085835382/job/144181514262)，有限出口 `6d491f7fe356f9bb53107c4a08f6da169e05d62d61d165d8e39428877a62bd13`。
- 首次 [47092077848/144203359202](https://github.com/Rogerhu12/math-research-public/actions/runs/47092077848/job/144203359202) 在腰处两个因子同时消零的有向范数上停下。没有归档通过的时间格。外层 506,111,231 ns 包含内层 296,738,937 ns。摘要 1,507 字节，SHA-256 为 `5b729b0bbee03d858156ccdec7bd1360695b40c91a697999e5f7e5e261ddc987`；工件 `15712560277`，1,409 字节，ZIP SHA-256 为 `ada38aaf9960c9eb1170843aed0decc620b5df52d4cd96f57a3bf41a224328f9`。
- 取 $|pq|,|p'|$ 的有向上端再作欧氏范数，冻结参考和目标未改。成功的 [47093433624/144208048525](https://github.com/Rogerhu12/math-research-public/actions/runs/47093433624/job/144208048525) 外层 14,348,903,015 ns，内含实际有向求值 14,138,877,702 ns。443 个后续格及首格全过，远端文件 `J12-quartic-true-fixed-original-material-rim-boxes.npz` 为 89,194 字节，SHA-256 为 `cad00f14f9c2502ddcbd69b753790932831b3cf8c5ef2db26be15a4e755255ae`。
- 实际入口源码 SHA-256 为 `8a622660c5f9c6b779e7aabe7543574f89a357f303d90b04d44b754c546fadfe`。成功摘要 93,118 字节，SHA-256 为 `c48e6743d5f056a21876a88d7f19b9de7a58f8590247612b44546d74e26aef07`；[工件 15712153453](https://github.com/Rogerhu12/math-research-public/actions/runs/47093433624/artifacts/15712153453)，483,099 字节，ZIP SHA-256 为 `8c9fa8dd270e1cd2b6a44b1b3c7e1c36ee5e6668949739c6bb745e01c7c0901d`。新计算复用两父工件，旧 Cauchy 方程与旧 Cartesian 场积分开销均为零。

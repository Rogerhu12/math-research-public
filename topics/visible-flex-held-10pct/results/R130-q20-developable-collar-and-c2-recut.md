# R130. q20 原前缀在真正物理角下的可展延拓、准确 C² 换切口与全环定量几何

2026-11-30，Astra-held10-605683e0-20261130。取 R11 的实际 q20 张量，在原桥的平台截取，再按空间直母线延长。替换后的初态有限上半前缀可以一直延至材料半径 $.21$，包括一个准确 $C^2$ 的连接带。在全部角度和半径上，连接带相对于固定平台物理度量的误差小于 $2.446\,10^{-7}$，新锥环小于 $4.696\,10^{-8}$。全片的绝对主曲率小于 $8.930$，外向支撑大于 $.3489993$。原中心、赤道和 R128 的可插柱二 jet 保留。这个结果提供三个能交给非线性闭尾求解器的完整 Cartesian Cauchy 端口。活动前缀仍有边界。

## 原物理坐标和新的参数图

原认证十字段张量 SHA-256 为 `e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315`，原物理角的 65 节点 clamped spline 与前缀物理参数来自 `fixed.json.gz`，SHA-256 为 `8281b52b7fb6e6ee690a71421c0da92e4a575ffec6d5c96e0131bee32eac5252`。取第 1591 个零基径向节点 $s_0=1.8800397071658088$。它在原 R126 的平直桥平台内，离原端口的 $.04$ 图修补之外。原物理角 $\theta_0(\psi)=\psi-E_0\sin(2\psi)/2$，$E_0=7.742954150297656\,10^{-6}$。真半径 $r_0\simeq.3466928448863825$，$w_*=\cot(\text{peak})\simeq.06395095586840946$。沿原平台有 $r_s=-\lambda/\sqrt{1+w_*^2}$，$r_{ss}=0$。程序用 R126 的真积分和有理 spline 重新计算这些量。

写 $q=F(s_0,\psi)$，$V=F_s(s_0,\psi)$，$T=q'/|q'|$，$n=(q'\times V)/|q'\times V|$，$m=n\times T$；撇表示 $\psi$ 导数。沿 $d=\pm(n\times n')/|n\times n'|$ 取 $c=d\cdot m>0$ 的方向，记 $t=d\cdot T$。新空间图为 $X=q+v d$。因为 $d\cdot n=d\cdot n'=0$，切平面的法向沿母线为原 $n$。

固定 $g_*=(1+w_*^2)dr^2+r^2d\theta^2$。设 $S=\sqrt{1+w_*^2}$，$R_0=Sr_0$，$A=\theta_0/S$，$e,e_\perp$ 是角度 $A$ 的平面极坐标基。平面展开图为
$$
P=R_0e+v d_*,\qquad d_*=-c e+t e_\perp .
$$
当 $R=Sr$ 时，取靠近初始边界的交点
$$
v=R_0c-\sqrt{R^2-(R_0t)^2},\quad
\theta=\theta_0+S\operatorname{atan2}(vt,R_0-vc).
$$
完整有向区间计算付清判别式与两个参数图的 Jacobian 正性。固定 $r$ 时 $\theta(\psi)$ 严格增加且一周增 $2\pi$；这由展开图的正有向面积与母线的负径向导数得到。按 $2\pi/S$ 的展开转角粘接，$X$ 在物理角 $\theta$ 下准确周期。此处使用 R126 的冻结材料角，没有把截面测得的空间弧长另作材料角。

## 整环度量与曲率

令 $l=|q'|$，$a=R_0 A'$，$k=q''\cdot m/l$，$\omega=ct'-tc'$。在以母线作第一向量的正交标架中，两个参数图的 $\psi$ 列沿母线的分量为 $lt,at$，其横向分量分别是
$$B_X=lc+v(\omega-k),\qquad B_P=ac+v(\omega-A').$$
从 $P$ 到 $X$ 的微分相对于两套标架是单位阵加一个单列，增量列为 $((l-a)t,B_X-B_P)/B_P$。若其长度至多 $b$，相对度量谱范数至多 $2b+b^2$。新面两个绝对主曲率的最大值恰为 $|n'|/|B_X|$；支撑 $X\cdot n=q\cdot n$。

为支付微小差值，令 $L=q'\cdot q'$、$C=|q'\times V|^2$、$N=L(q''\cdot V)-(q''\cdot q')(V\cdot q')$、$\rho=1-E_0\cos2\psi$，则 $k=N/(\sqrt C L)$。源向量全为已认证的有限 Fourier 和。整数精确卷积得到 $L-r_0^2\rho^2$ 的 Fourier $\ell^1$ 小于 $6.240\,10^{-11}$，$S^2N^2-\rho^2CL^2$ 小于 $1.550\,10^{-12}$（后者数值指双精度物理常数的有理中心）。真物理常数的区间误差也进入最终差界。区间分母正，得到
$$
 |l-a|<9.187\,10^{-11},\qquad |k-A'|<8.975\,10^{-10}.
$$
其余运算用第一象限 16384 个闭角盒、反射对称、50 位 mpmath 三角端点及向外 binary64 运算。每个角盒在母线参数中一次覆盖从零到最深交点的整段。固定 $g_*$ 的全环结果如下。

| 内半径 | $B_P$ 的下界 | 相对度量误差上界 | 绝对主曲率上界 |
| ---: | ---: | ---: | ---: |
| $.24$ | $.08347750$ | $5.020\,10^{-9}$ | $.540$ |
| $.22$ | $.03447236$ | $1.311\,10^{-8}$ | $1.164$ |
| $.21$ | $.00996913$ | $4.696\,10^{-8}$ | $4.024$ |

整环 $X\cdot n>1.28752$、$n_z>.99505$。外接口的实际投影半径 $|q_{xy}|>.34646$，高度 $1.26694<q_z<1.27452$，可用作 R128 广窗口的外接口。若闭尾本体后来通过同场的长度、高度梯度、曲率和其余门，R128 会从该处计算整盘。

## 准确的 C² 接缝

原张量在母线外接口的二阶导数并不自动相接。把右侧 $X$ 在 $(r(s),\theta(s,\psi))$ 下拉回原 $(s,\psi)$ 坐标，记其与原张量一、二阶 $s$ 导数之差为 $D_1,D_2$。两边的位置均为 $q$。取 $h=2^{-20}$，$x=(s-s_0+h)/h$，在旧侧 $s_0-h\le s\le s_0$ 加
$$
 h(-4x^3+7x^4-3x^5) D_1(\psi)
 + \tfrac12h^2(x^3-2x^4+x^5) D_2(\psi).
$$
两端取导核对可知笛卡尔所有二 jet 准确相接，包括角向与混合导数。该式中的端口函数由连续原 Fourier 和及射线公式定义；采样 FFT 用于导出求解器输入。

对 $D_1$，在 $(T,m)$ 系内的切向差为 $r_0\theta_s-(q'\cdot V)/l+(l-a)\psi_s$，横向差为 $\lambda-\sqrt C/l$。整数卷积包住 $q'\cdot V-r_0\theta_s a$ 以及 $C-\lambda^2 L$ ，得到 $|D_1|<6.625\,10^{-10}$。其余 $D_i$ 对角的一、二导数用角 Taylor 二 jet 加区间反函数直接包住。修补值的范数小于 $1.206\,10^{-14}$。对补偿五次式求 Bernstein 导数界，再用原真 $g$ 的单位标架，微分算子范数变化小于 $9.902\,10^{-8}$。R126 的原场相对度量误差与此增量合并给整带 $<2.446\,10^{-7}$。原张量在此单一跨度的 Cartesian Hessian 直接由原系数的 Bernstein 包围；以原 $|\kappa|<8$ 的 R11 证书计入新旧单位法向差和补偿 Hessian，得到新 $|\kappa|<8.930$、外支撑 $>.3489993$。

因此这个小修补给 R128 的旧前缀位置预算至多 $1.206\,10^{-14}$。新增锥环从 $q$ 起应按新尾侧计算所需的全盘包围。外接口的 $c_{\pm}$ 与 $l$ 已给出。补偿带和锥环在上下镜像和转动相位时保持同一几何上界。若保持 $g$ 的精化要趋零，原有限张量、补偿带及物理闭尾须在同一固定问题中继续精化。

## 复算与完整端口

在本题目录执行以下命令，其中 `tensor.npz`、`fixed.json.gz` 使用上列两个原件。文件 `annulus.json` 的 SHA-256 为 `0a46dd0419097b7d9efbc8b8b78ecfadee09453ce8f73e4425b819dc9115ee2e`。所用环境 NumPy 2.3.5、mpmath 1.3.0。

```sh
python scripts/geometry_605683e0_cone/annulus.py --tensor /path/to/tensor.npz --fixed /path/to/fixed.json.gz --scripts scripts --output /tmp/annulus.json
OPENBLAS_NUM_THREADS=1 python scripts/geometry_605683e0_cone/cauchy.py --tensor /path/to/tensor.npz --fixed /path/to/fixed.json.gz --scripts scripts --output /tmp/cone-port --N 4096
```

[全角区间与修补](../scripts/geometry_605683e0_cone/annulus.py)、[整数 Laurent 运算](../scripts/geometry_605683e0_cone/laurent.py)、[Cartesian 二 jet 导出](../scripts/geometry_605683e0_cone/cauchy.py)。4096 角导出的完整统计 `cauchy.json` SHA-256 为 `aad7d0b46c99465598016867e6c7aa85ca4ef33dc58243bdd4779ff986a1a1d7`。文件分别给 $X,X_r,X_\theta,X_{rr},X_{r\theta},X_{\theta\theta}$；对剖面求解器的高度、斜率及二阶输入使用竖直分量的负号。

[新物理尾与实际返回](../notes/2026-11-30-605683e0-geometry-developable-tail.md)单独记录了 $r=.24$ 的完整高度切口诊断。有限 24 项高度迹尚有高阶 Fourier 尾，非线性截断解尚缺公共径向二 jet。这个 R130 的定量结论只使用上述准确几何与接缝；整闭场、固定帽、全部径向角频精化和正刚体取商距离仍须在最终同场验证。

复算入口的 SHA-256 依次为 `annulus.py` 的 `61124fbc76bc48283bb7d93104c8b763aeef5cb2b74d97b85ad8efefa4be1d05`，`laurent.py` 的 `06214405997216271378e714be8eaf6be91e2292ec370e586e9773ab637b8348`，`cauchy.py` 的 `2e58457af6c062f885015c19e754527e7a6ba7a55e2808ab84ea7d3d98bb94fd`。新的 [尾剖面生成器](../scripts/geometry_605683e0_cone/physical_worker.py) SHA-256 为 `59668f4318fb3048db63095e5517bf1cdd7a02da362cef9891de9f92c89d8435`。

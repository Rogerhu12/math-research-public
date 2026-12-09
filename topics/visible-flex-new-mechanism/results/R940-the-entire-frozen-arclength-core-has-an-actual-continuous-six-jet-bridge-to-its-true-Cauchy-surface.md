# R940：真实非圆腰的整个固定芯已有连续物理六喷误差桥

**已证明（引用下列实际有向运算回执）。** 在同一真实腰弧长圆周乘 $[0,\operatorname{binary64}(.02)]$ 上，冻结的全频 Fourier–Hermite 位置 $\widetilde X$ 与同一 Cauchy 数据的真实 Gauss–Codazzi 曲面 $X$ 满足下表；本条不涉及自由外帽或闭曲面族。

## 1. 对象、坐标和结论

真实腰为工件中定义 SHA-256 **06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98**。试探位置为唯一不变的 **3e8d96dc3007e2d62d22ef9b7bdf3409668c31f6aea6c960c9c75e8211491d80**：81个共享深度结点，8193个原频槽，全频保留，深度采用同一位置的五次共享二喷插值。入口修正及其前两阶深度导数恒为零。

令 $x$ 是真实腰弧长、$z$ 是保存的深度，$\lambda=3/25$，
$$J^2=1+\lambda^2z^4/6,\qquad g_C=J^2dx^2+J^{-2}dz^2.$$
$X$ 是[已有经典 Cauchy 续延定理](R940-a-common-gradient-weight-gives-explicit-classical-continuation-of-the-true-radial-Gauss-Codazzi-shoulder.md)的唯一指定初值曲面，以入口的同一刚体位置对齐；$\widetilde X$ 是上述实际位置函数。

| 全域量 | 严格上界（向外取宽） |
|---|---:|
| $\|X-\widetilde X\|$ | $6.907393\times10^{-11}$ |
| $\|X_x-\widetilde X_x\|$ | $3.547949\times10^{-8}$ |
| $\|X_z-\widetilde X_z\|$ | $3.547946\times10^{-8}$ |
| $\|X_{xx}-\widetilde X_{xx}\|$ | $1.756077\times10^{-4}$ |
| $\|X_{xz}-\widetilde X_{xz}\|$ | $1.223169\times10^{-5}$ |
| $\|X_{zz}-\widetilde X_{zz}\|$ | $2.787130\times10^{-6}$ |
| 正交框架 Frobenius 差 | $3.547945\times10^{-8}$ |
| 由两列一喷差推出的相对 Gram 转移 | $1.003511\times10^{-7}$ |

表中向量范数是 Euclidean，Gram 是 $g_C$ 归一后的算子范数。对原角坐标 $u=x/R$，一阶 $u$、二阶 $uu$、混阶 $uz$ 上界分别为 $1.066163\times10^{-7}$、$1.585755\times10^{-3}$、$3.675637\times10^{-5}$。这些换算与物理弧长界分开登记。

## 2. 已付连续输入的完整覆盖

首胞的[精确 $z^3$ 去奇异](../notes/2026-12-09-the-actual-first-core-cell-has-a-complete-desingularized-continuous-certificate.md)覆盖32768个矩形；[六组78个内部胞](../notes/2026-12-09-the-remaining-thirty-nine-cells-complete-the-continuous-core-cover.md)每胞65536个；[末胞](../notes/2026-12-09-the-actual-terminal-core-bounds-close-the-depth-moment-loss.md)覆盖65536个。合计 **318个深度子层×16384个角胞＝5210112个连续矩形**。

全部胞的 proof mask 为真、没有未决批次；保存的二进深度端点精确相接，没有以邻胞或中心采样填缝。每胞独立包围同一位置的全部所需三喷；先取精确 Fourier 深度差分、再求绝对矩。各阶导数各有自身余项，没有求未知余项的导数。天然 $m$ 是 $II_{xz}$；$k=II_{xx}/J^2$，Gauss兼容的 $n=(m^2-d^2)/k$，其中 $d=\lambda z$。

首胞生产源9b9b6af81fb49512eb7e859ceaf14310932d0505搭配公共源16c0fc4cdebbbca345ee24818018a13090ab0512；内部源aa1284193018255bb72f22eddb97d5f3426e5b1f和末胞源d6a8bb63f01084f83b1633ac0841a479f7e7a12f共用公共源be916b6c676c0edf33928f664e8184ac442a4f33。三处均从相同位置六喷取同向法向、同一真实弧长角编号和自然混合量 $\widetilde m=\widetilde N\cdot\widetilde X_{xz}$；没有在接缝切换到旧 $\widetilde m/J$ 代理量。位置的共享二喷使这些近似 $r,s$ 连续，三喷允许分片但无值跳项。

每个胞供给 $\kappa_\Gamma^2\max(|\rho_r|,|\rho_s|)$、近似角导数 $B$、正倒曲率、局部 $p$、真实正交框架缺陷、位置及三个二阶恒等式缺陷。实际恢复器逐项核父run/attempt/source/config、位置SHA、每胞bounds SHA、全mask及精确接缝；80胞全齐之后才运行本积分。

## 3. 加权残差确实控制同一真实解

直接应用[可达区间权定理](R940-reachable-interval-weights-control-the-local-Gauss-Codazzi-and-physical-twojet-error-without-a-weight-gradient-penalty.md)。取 $W_0=\kappa_\Gamma^{-2}$ 和 $\chi(z)=M\lambda z^2/2$，固定 $M=303$。已有精确续延界与各胞实际近似最大值同时小于303；因此两类真实特征的速度都由 $\chi'$ 控制。

$W(x,z)$ 为可达圆周区间内 $W_0$ 的最大值，沿两类特征非减。实际角胞的整胞曲率下界给出 $W_0$ 上界，扩张至 $\lceil\chi N/P\rceil+1$ 个相邻角胞，包含整个可达区间。由于 $W\ge\kappa_\Gamma^{-2}$，每胞供给的源 $S$ 直接满足 $\max|\rho|/W\le S$；绝不以一个权的上界去除残差。

对每个深度子层 $[a,b]$，取
$$C=\lambda b B+\frac{\lambda^2b^3}{3}\{1+3(\lambda b)^2M^2\},\qquad h=b-a.$$
192bit Arb 运算执行
$$F_{\rm next}=(F+Sh)\exp(Ch),\qquad F(0)=0.$$
因 $C,S\ge0$，此式包围精确标量比较解。原方程的奇异交换正耦合与负对角共同消去，未引入 $1/z$ 增长项。所有子层后得到 $F<2.656224\times10^{-6}$。

逐胞恢复 $e=W F$，并实际检查 $\widetilde p-e>0$，没有裁负或跳过失败点；318层全部通过。随后使用
$$K_e=\frac e{\widetilde p(\widetilde p-e)},\qquad
M_e=\frac{de}{\widetilde p-e},\qquad N_e=2d^2e$$
包围 $k,m,n$ 的差。全过程保留各角胞的局部分母和局部可达权。

## 4. 真正六喷与归一化 Gram

真实框架沿固定 $x$ 由反对称矩阵传播，故其误差只累积
$$\int_0^z\left[\frac{\sqrt2}{J}\sqrt{M_e^2+N_e^2}+b_U\right]dv,$$
没有人为的框架指数。各胞用 $J\ge1$ 取宽，再以全子层末端上界积出位置误差。实际二阶导数差逐项来自
$$X_{xx}=J^2kN-JjV,\quad X_{xz}=J_zT+mN,\quad
X_{zz}=nN/J^2-jV/J^3,$$
及独立包围的试探位置恒等式缺陷；这里 $j=JJ_z$。所以表中的二喷界不是从位置小量擅自推导出来的。

若归一化一喷差两列为 $\Delta X_x/J$ 与 $J\Delta X_z$，其 Frobenius 范数上界是 $\theta$。真实两列正交，故
$$\|g_C^{-1/2}(\widetilde X^*\langle\cdot,\cdot\rangle-g_C)g_C^{-1/2}\|_{\rm op}
\le2\theta+\theta^2.$$
积分源逐胞有向评价上述右侧即得表中转移界。此前对同一试探位置的直接Gram包围还可更小；本条新增的是它与指定真实Cauchy曲面的完整六喷距离。

## 5. 实际回执及严格适用范围

[实际运行48236524701](https://github.com/Rogerhu12/math-research-public/actions/runs/48236524701)，job148072879488，触发 **c57969535f6cb99acf89cea5f26deea8cebf30b7**。积分源 blob **6b601b20dc16802ec8797651b71829c6c3b6c9e1**，收集器 **8bdf7961b14c6d3f1df8f4323ad929393f0fc192**；有效配置SHA-256 **de38faeb7b2f5b9649b9b5b2c49363a7cfdef260f9ab6ff754439b0f33cf63a8**。完整[实际报告](../computations/20261209-actual-complete-continuous-core-GC-error-bridge.json)保留原配置、所有输入run、未取宽的输出值和回执。

工件 **16253134754**，295896字节，SHA-256 **0e9015274e9fc7a5647b77251d53aa52bfbeaca79aa985e66953cec45be2ff79**；深度profiles SHA **cccd348181af542841562737012dcf334b460695d34c11494d4b9293d22c1e71**，终端角胞包络 SHA **67f1097c48c18e1494f14f87927af6290b0c1a6fb9c334a43af93b0bdc35ca1b**。真实科学积分6.463947641999766秒，导入及外壳7.226594442秒；等待父件、下载、验证时间与科学积分时间分开。

源码保存的 certified_depth_upper=0.020000000000000004 是原 binary(.02) 端点的向外上界，不额外宣称更深的一层。全部输出属于此唯一冻结位置与此唯一真实GC曲面；不自动转给另一个舍入PDE场、当前51物/84比较层、外帽混接、闭曲面整管或全部时间。冻结参数后的实际求解/机器精度精化、闭帽共同g与完整完成标准仍在继续。

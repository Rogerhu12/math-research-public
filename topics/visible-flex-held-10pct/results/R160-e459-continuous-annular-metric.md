# R160. 固定 e459 微环上经完整有理复算的连续相对度量界
**结论。** 对下述源场与六组精确二进制物理结点数据定义的有限 C² 高度，按圆形内框做连续水平发展，整个闭微环、所有材料角及其旋转相位的相对度量算子范数严格小于 $4.795829\cdot10^{-8}$。这是一项新平极目标度量上的局部连续证书；正半径内框与真实深尾的共同框、外肩接缝、整面曲率以及频率极限均不由此结论支付。

会话：Astra-held10-a1252693-20261201；2026-12-01。根代理已独立逐式审查下述初框常数、Gauss 恒等式、完整多项式分子和 dyadic 球算法，再以实际源字段重跑全部 1328 跨；输出 SHA 与原回执逐位相同。

沿用 [R137](R137-regular-pole-disk-continuous-metric.md) 的径向发展、共框和 Gauss 恒等式。这里保留正半径起始的两个初值项，将点态余差逐个材料跨加权，并对一个新的 e459 微环给出连续证书。

令 \(g=E(r)dr^2+r^2d\theta^2\)，\(E=1+w^2\)，\(f\) 为给定高度，\(D=1-f_r^2/E-f_\theta^2/r^2>0\)。写 \(h=g-df^2=(a\,dr+b\,d\theta)^2+c^2d\theta^2\)，其中
\[
a=\sqrt{E-f_r^2},\quad b=-f_rf_\theta/a,\qquad c=r\sqrt{ED}/a.
\]
取 \(\omega_r=(b_r-a_\theta)/c\)，\(\omega_\theta=(c_r+b\omega_r)/a\)。在内边 \(r_0\) 给定真实初值 \((u,\psi)\)，沿径向积分 \(\psi_r=\omega_r,\ u_r=a e^{i\psi}\)，定义空间场 \(X=(\Re u,\Im u,f)\)。令
\[
V=u_\theta-e^{i\psi}(b+ic),\qquad \chi=\psi_\theta-\omega_\theta,\qquad
\mathcal D=\det_g\nabla^2_g f-K_gD.
\]
两次直接求导及 Cartan 结构方程给出
\[
V_r=i a e^{i\psi}\chi,\qquad |\chi_r|=|K_h|ac=\frac{r\sqrt E}{D^{3/2}}|\mathcal D|.
\]
后一等式也可由 Lorentz 直积 \((M,g)\times(\mathbb R,-dz^2)\) 中图 \(z=f\) 的 Gauss 方程得 \(K_h=(K_g D-\det_g\nabla^2_g f)/D^2\)，再用 \(ac=r\sqrt{ED}\)。在 C² 逐跨光滑高度上可分片积分。\(\omega\) 和两个初值差仅含二阶高度导数，跨结点连续。

设 \(A=\sup a\)，外半径为 \(R\)。对整个角圈及 \(r_0\le r\le R\)，交换两层积分的次序得到
\[
\sup |V|/r \le \eta=\frac{\sup|V(r_0)|}{r_0}+A\sup|\chi(r_0)|
 + A\!\int_{r_0}^R\!\rho(1-\rho/R)
 \sup_\theta\frac{\sqrt{E(\rho)}|\mathcal D(\rho,\theta)|}{D(\rho,\theta)^{3/2}}\,d\rho.
\]
相对一基本形式误差矩阵的 \(rr\) 元精确为零，混合元绝对值 \(\le\eta\)，其间 \(a/\sqrt E\le1\)；角角元绝对值 \(\le2\eta+\eta^2\)，其间 \(\sqrt{b^2+c^2}\le r\)。矩阵算子范数从而 \(\le(5/2)\eta+2\eta^2\)。这一定量不等式同时适用于微小曲率残差和位于很小物理半径的较大残差。单独从截断微环起算时，两个初值项均须支付。整帽旋转圆盘开始的规范发展中，两项依逐角初始几何直接给出。

## 圆形内框的初差

取 \(u(r_0,\theta)=r_0e^{i\theta},\ \psi(r_0,\theta)=\theta\)。记 \(q=f_\theta/r,b_0=b/r,c_0=c/r\)。在 \(r=r_0<10^{-30}\)，若 \(|w|<3r, |w'|<6, |f_r|<15r, |q|<15r, |f_{rr}|<20, |q_r|<20\)，则 \(a,c_0>.99\)。由 \(b_0=-f_rq/a\)、\(c_0^2=1-q^2-b_0^2\)，有 \(|a-1|<118r^2, |b_0|<228r^2, |c_0-1|<114r^2\)。径向微分给 \(|a_r|<322r,|(b_0)_r|<607r,|(c_0)_r|<304r\)。又 \(f_{r\theta}=q+r q_r\)，所以 \(|a_\theta|<531r^2,|b_r|<835r^2,|\omega_r|<1380r\)，继而 \(|c_r-1|<418r^2\)。前两项相加在 \(A\le1.01\) 时小于 \(3000r_0^2\)。

## 可验证的物理微环

以记录的浮点材料半径和高度两阶结点导数为精确有理输入，逐跨定义唯一 C² Hermite 多项式。定义物理高度的实数多项式消除了展开系数分别圆整造成的接点争议；输入圆整误差由实际初值及两端后续全局粘接单独处理。原目标为冻结 e459 正则外段及对数内段。令 \(P=f_r,T=f_\theta,L=E f_{rr}-ww'P,C=Ef_{\theta\theta}+rP,B=r f_{r\theta}-T\)，则整个正则外段有
\[
r^4 E^3\mathcal D=r^2LC-E^2 B^2-r^3Eww'+rEww'T^2+r^3ww'P^2.
\]
正则 \(w=K r[1-2(r/R)^2/3+(r/R)^4/5]\) 及其导数均为有理多项式，右边的径向次数至多 31，角向最高频率为高度最高频率的两倍。对每一材料跨在归一化径向幂基上、角向复 Laurent 基上做精确大整数卷积，转成有理径向 Bernstein 控制数组。每个完整角控制多项式的 Fourier 系数绝对值之和控制该整圈上界，取所有径向控制的最大值、除以左端 \(r^4\) 给全连续跨的 \(|\mathcal D|\) 上界。内侧以有理 Bernstein 同法包住高度导数、首尾 \(a,|w'|\)，减掉纯旋转的 Gauss 恒等项，故无需逐角或径向取样。最后用每跨的 \(\int r(1-r/R)\,dr\) 精确有理权重求和。

## e459，1329 结点、32 谐波

源场 SHA-256 为 `606351b9cd13a44b5c479b2a30d0577380f7845a0e4d8d518012cd22ad45115c`，冻结度量 `e4591df0fd113d235ea9f5f8cefab4a5aed3b6e2ebdc5048b73f3e230963ca6e`。令 \(x_j,U_n,P_n,\dot P_n\) 为源场给定数，\(A=rw'/w\)。按现有真实 Cartesian 重建的相同顺序，物理输入依次是结点 \(r_j\)、每个角模三组结点导数 \((r_jw_jU_n,\ w_jP_n,\ (w_j/r_j)(\dot P_n+A_jP_n))\)，再加上均值修正斜率的两个结点导数 \((w_jP_0,(w_j/r_j)(\dot P_0+A_jP_0))\)。末半径取原常数 R。六个数组依次按 C 连续 little-endian binary64 拼接，SHA-256 为 `885e00a63e4055c1afc0f2b10abdfdc1a8e7cdec7e52d7bbf8a84a36bae9f0d0`。将这六组已指明的 bit pattern 解为精确有理数，然后用 Hermite 端条件精确定义连续高度。真实基本度量的规则是 $E=1+w^2$，$R$ 及 $K=15W/(8R)$ 取已登记代码中相同的有理输入，正则外区的截取半径为精确 (1/10^5)。内框为该表第一个材料结点处的圆形水平框；与更内原深场的共同框须另付。

全微环 \(D>0.9817920311808879\)。首圈的 \((|f_r|/r, |q|/r, |f_{rr}|, |q_r|)\) 分别小于 2.67424、1.030e−7、5.53578、1.857e−7，\(|w|/r<2.44423, |w'|<5.53578\)。因此前述两个初差总计小于 \(5.066\cdot10^{-65}\)。精确内段原几何与可能落于正则段开头的头 1210 跨以统一的 \(|w/r|,|w'|\) 上界处理。其 \(\int r(1-r/R)\sup_\theta|\mathcal D|\,dr\) 小于 \(7.991729\cdot10^{-11}\)。正则外段剩余 118 跨小于 \(1.7682410\cdot10^{-8}\)。程序还核 \(\sqrt E<1.01,\ A\sqrt E/D^{3/2}<1.08\)。代入得到 \(\eta<1.918332\cdot10^{-8}\)，故这一明确给定的连续有限场在整个微环上的相对度量误差小于 **\(4.795829\cdot10^{-8}\)**。在旋转材料角下此上界逐相位相同。它不提供整球关于缝、主曲率、非全等或角频率趋于无限时的结论。

宏段可完全使用有理数，也可使用 224 位的向外 dyadic 系数球。后一版以半径 \(\epsilon\) 界张量系数整体的 \(\ell^1\) 误差。每次乘法在整系数卷积后朝下取到 dyadic 网格，向半径加上每个输出系数一格，并累加 \(\|A\|_1\epsilon_B+\|B\|_1\epsilon_A+\epsilon_A\epsilon_B\)。径向求导使系数误差最多增至径次除跨宽，角向求导的因子为最大真实角频率。最终全角 Bernstein 控制最大值加上误差半径后，所有界及径跨积分以精确分数累计。仅回执中显示的十进制上下界向外舍入到 binary64。

把本目录的 G 设为 `scripts/resume_a1252693/geometry`，F 取该定义场，GH 取 `geometry-004.json`（文件 SHA `1749a4b36acc0b59d8527f3cd98dfec7ed00d9cc302fdb2560586221c7f49ace`）。其旁应有真实记录此 F 的 history。本次证书回执 SHA 为 `c01b5688274a5e4c5acebf3669c37c426e5c0bb0d13e3f0700cf9d39f28cd87b`。

```bash
OPENBLAS_NUM_THREADS=1 python "$G/cartan_exact.py" --field "$F" --geometry "$GH" --fixed-bits 224 --out cartan-certified-balls.json
```

|源码|SHA-256|
|---|---|
|cartan_exact.py|a68ebf15133e19579a38a641a9f4f597f5cf21677913be0b1e8eab5cdea57dc5|
|bernstein_laurent.py|3ab62f48b873aaad5b546bb78ac74d4789c06e489095e3f467fbb52692875860|
|fixed_laurent.py|947145ee60a6fb60956cf8e3eae6ec24f496c2281f711fcd22d193aedd9a2d1f|

## 严格性与独立复核范围

这里的高度常数可任选；均值部分取所给分段三次斜率的连续原函数，非恒定角模取所给两端二阶 jet 的精确五次 Hermite 多项式。有限个 Fourier 模保证角向各阶导数存在，所给物理结点 jet 使各跨的高度及前两阶径向导数一致，径向发展因而定义 C² 场。证明中的相对算子范数是对固定目标 $g$ 归一化后的对称 $2\times2$ 误差矩阵算子范数，不是单个分量或离散角上的最大值。

根复算实际命令仅将输出名改为 `cartan-root-recheck.json`；输出仍为 `c01b5688274a5e4c5acebf3669c37c426e5c0bb0d13e3f0700cf9d39f28cd87b`。上表三份审算源码与其依赖的已登记 `annulus_lobatto.py` 均随本结果保留；数组和可重算回执不入仓。该输入的同目标度量、同边界高度三层真实径向求解来源见 [三层记录](../notes/2026-12-01-e459-fixed-metric-three-radial-levels.md)。本证书针对其中 1329 结点的明确连续表示，不将粗层、细层或整面证书混用。

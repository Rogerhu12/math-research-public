# R264. 988d 的同一空间二阶边界精确延拓到整个恒斜率肩锥

使用 988d 自己的原始三维周期曲线，R263 的修正帽领在 $R$ 外有一张显式、嵌入且准确保度量的延拓。它覆盖原固定物理剖面上的全部恒斜率区 $R\le r\le r_c$，其中 $.6190173221336064<r_c<.6190173221336066$。两侧在 $R$ 的位置和一、二阶空间导数作为整圈函数相等。合起来，从 R260 的左端直到 $r_c$ 是一张 $C^2$ 图册，相对于固定目标的连续度量谱误差小于 $8.8870\,10^{-13}$。这个区间不含四个材料标记的支撑。R212 的固定标记度量在这里恰为原物理度量。

### 同一材料角的构造

R263 的 988d 边界使用原物理半径 $R$ 和斜率 $W$。令 $E=1+W^2$，以归一弧长角 $\theta$ 表示真边界，$T=X_\theta/R,\ A=V/\sqrt E,\ V=X_r$，取其已付定向法线 $n$。记 $C=X_{\theta\theta}\cdot n<0,\ M=V_\theta\cdot n,\ b=-RM/(\sqrt E C)$。R218 给出恒斜率段位置及一般直纹公式。本次重新从 988d 的全部有号 Fourier 字重建上述函数。

给定 $r$ 与生成线初角 $\theta$，令
$$
t=\frac{r^2-R^2}{R+\sqrt{R^2+(1+b^2)(r^2-R^2)}},\qquad
\delta=\arctan b-\arcsin\frac{Rb}{r\sqrt{1+b^2}},\qquad \phi=\theta+\sqrt E\,\delta .
$$
令 $Y=X+t\sqrt E(A+bT)$。在展平面的初角 $\theta/\sqrt E$，把 $(e_r,e_\beta)$ 送到 $(A,T)$ 的正交映射为 $Q$。由初边的准确 Christoffel 与二基本形式，
$$
 A_\theta=T/\sqrt E+Mn/\sqrt E,\qquad T_\theta=-A/\sqrt E+(C/R)n.
$$
所以沿生成线方向的角导数，其法向项 $M/\sqrt E+bC/R$ 消去。空间的两条导矢就是平面 $y=\sqrt E R e_r+t\sqrt E(e_r+b e_\beta)$ 对应两条导矢在 $Q$ 下的像。由此 $Y$ 的原度量严格等于 $E\,dr^2+r^2d\phi^2$，且 $n$ 沿每条生成线恒定。$X,A,T,b$ 的 $2\pi$ 周期给出全圆单值空间位置。

### 可直接在原肩截面取用的全部二阶导数

记 $a=R/r$，$J=\partial_\theta\phi=1+\sqrt E b_\theta(1-a/\sqrt{1+(1-a^2)b^2})/(1+b^2)$。在固定物理坐标 $(r,\phi)$，
$$
 Y_r=\sqrt E(\cos\delta\, A+\sin\delta\, T),\qquad
 Y_\phi=r(\cos\delta\, T-\sin\delta\, A).
$$
由 $n_\phi=-(C/R)(T-bA)/J$，令
$$
 c=\frac{Cr}{RJ}(\cos\delta+b\sin\delta),\quad
 m=\frac{C\sqrt E}{RJ}(\sin\delta-b\cos\delta),\quad l=m^2/c.
$$
此处 $c\ne0$，且 $l$ 由零 Gauss 曲率确定。全部二阶导是
$$
 Y_{rr}=l n,\qquad Y_{r\phi}=Y_\phi/r+m n,\qquad
 Y_{\phi\phi}=-(r/E)Y_r+c n .
$$
取 $r=R$ 即得 $c=C,\ m=M,\ l=M^2/C$。两侧固定目标在此有同样的 $E$ 和 $E'=0$，故与 R263 的真实二阶端口逐项一致。肩求解器的固定截面是 $s_m=$ binary64 数 $1.5949426040405668$，这里原图册 $\phi=u$。在准确物理半径 $r(s_m)$ 上有 $Y_s=r'Y_r,\ Y_{ss}=r'^2Y_{rr}+r''Y_r,\ Y_{s\phi}=r'Y_{r\phi}$。原肩的端余长为 $L-s_m$，且 $r_s=-1/\sqrt E,\ r_{ss}=0$。取 R218 中 $L$ 的原有向包络并向外放宽至 $[1.9162102857354484,1.9162102857354492]$，对 $r(s_m)=R+(L-s_m)/\sqrt E$ 作 180 位整数向上开方，得到
$
 .6156127417091887414<r(s_m)<.6156127417091895398,\qquad
 .99796138851490545302602<-r_s<.99796138851490545302603 .
$
因此准确截面在验证区间内部。16 点求积显示值与准确半径相差小于 $5.1\,10^{-16}$；由 $|Y_r|=\sqrt E$，以此数值半径取位置造成的误差在全角上小于 $5.2\,10^{-16}$。

### 对 988d 自身的全域有理包络

验证使用 R263 的 150 位 dyadic 加权 Wiener 代数，保留 $|k|\le512$ 的中心及全部其余系数的范数余量。原材料角有 $\partial_\theta=(\mu/|\gamma_\psi|)\partial_\psi$。把向量先转到 $(e_\psi,e_{\psi+\pi/2},e_z)$，再逐项用中心常数和剩余 Wiener 范数作有向包络。对 $R\le r\le31/50$ 一次覆盖，利用 $0\le t\le r-R$，$|\delta|\le |b|$，$b\sin\delta\ge0$。有理平方根上界由整数向上开方给出。下表的十进制数字朝安全方向截取。

| 原几何量 | 整域界 |
| --- | ---: |
| $\sup|b|,\ \sup|b_\theta|$ | $.184969,\ .433454$ |
| $J$ | $>.76887523$ |
| $n_z$ | $>.99682562$ |
| $Y\cdot e_\psi$ | $>.29484365$ |
| $(Y\times(Y_\phi/r))_z$ | $>.27851779$ |
| 支撑 $Y\cdot n=X\cdot n$ | $>1.23494102$ |
| 原点半径 $|Y|$ | $<1.37116903$ |
| 最大主曲率绝对值 | $<.40088650$ |

第一主曲率为零，另一主曲率的绝对值为
$$
 \frac{|C|}{R}\frac{1+b^2}{rJ(\cos\delta+b\sin\delta)}.
$$
这里 $|C|/R<.08641630$，$\cos\delta\ge1-\sup|b|^2/2$。水平径向分量为正给水平极角连续绕行一次；正的角导数使每圈为单值极图。$n_z>0$ 给 $(r,\phi)$ 至平面投影的正行列式，固定水平极角时水平半径随 $r$ 严格增大。因而整环嵌入。R263 也有同向的正角导及正水平 Jacobian，两侧共用完整边界，合图的内外投影沿各条水平射线只在该边界相交。接到 $s_m$ 另一侧的非恒剖面仍须对同一输入比较整圈位置和两个阶次的原导数。

### 输入、复现及有号截面

在会话脚本目录运行

~~~sh
node common_finite_outer_cone.cjs \
  parameters/keep-shared-cap/raw-100.json \
  parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json \
  cone.json
~~~

入口检查原始曲线、共享实际 Cartesian 字及其全八行 SHA-256。曲线身份为 *988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278*。全域有理量的紧凑 JSON 加换行 SHA-256 为 *7d32b57c251287239486b83a05cb18885852f7cc7d00d95b442920e48916f40b*。原肩的 16 点求积返回 $r(s_m)\simeq .6156127417091892,\ r'\simeq-.9979613885149055,\ r''=0$。以这三个机器值作数值取样，$\phi=0,\pi/4,\pi/2$ 的 $Y$ 分别约为 $(.6159329498173,0,1.204541046466)$、$(.4354102356706,.4351159260548,1.197643457602)$、$(0,.6151086237550,1.190980912928)$。输出包含每点的全部六个物理 jet 和换成 $s$ 后的六个 jet，可传入其它 $r,r',r''$。这些数值取 Wiener 中心；整域定理和准确物理截面由上面的有理界与解析公式给出。

[全域验证与有号端口](../scripts/resume_980f70e5/common_finite_outer_cone.cjs) · [R263 的原 Frenet 数据](R263-the-complete-finite-collar-meets-its-unprojected-frenet-two-jet.md) · [原恒斜率剖面的区间](R218-the-exact-spatial-rim-extends-over-the-whole-outer-shoulder-cone.md)

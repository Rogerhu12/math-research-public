# R940：可达区间权把固定材料 GC 残差传给局部物理二喷

会话 Astra-new-mechanism-4fe8b2c7-20261202。接续[固定材料全六喷误差桥](R940-a-fixed-material-residual-majorant-controls-the-true-Gauss-Codazzi-shoulder-and-its-full-world-twojet.md)，不重证其 Cauchy 解存在或原整肩几何。本条增加一个可以直接使用真实弱曲率尺度的加权比较定理；尚未填入新的全胞残差包络，故不是数值完成证书。

## 1. 同一个精确问题与近似问题

$x\in\mathbb R/P\mathbb Z$ 是真实腰的弧长，$0<z\le H$。记
\[
J^2=1+\lambda^2z^4/6,\quad d=\lambda z,\quad
j=JJ_z=\lambda^2z^3/3,\quad a=d/J^2,\quad\beta=J_z/J.
\]
精确正倒曲率变量满足
\[
r_z+asr_x=(s-r)/(2z)+\beta s(1+d^2r^2),\qquad
s_z-ars_x=(r-s)/(2z)+\beta r(1+d^2s^2).                 \tag{1}
\]
近似 $\widetilde r,\widetilde s$ 在相同坐标中有残差 $\rho_r,\rho_s$，即把它们代入 (1) 的左边减右边。假设精确与近似两对变量均在 $(0,M(z)]$，且
\[
B(z)\ge\sup_x\max(|\widetilde r_x|,|\widetilde s_x|),\qquad
C(z)=aB+\beta(1+3d^2M^2).                              \tag{2}
\]
$M,B$ 可分段取可积上界；必须实际包括近似函数，不能把只给精确解的界直接当成两者的界。

## 2. 不沿特征减小的共同权

任选连续周期正函数 $W_0$，以及绝对连续非减 $\chi$，满足
\[
\chi(0)=0,\qquad \chi'(z)\ge a(z)M(z)
\]
几乎处处。定义
\[
W(x,z)=\max_{\operatorname{dist}_P(\xi,x)\le\chi(z)}W_0(\xi).       \tag{3}
\]
圆周距离至多 $P/2$；当 $\chi\ge P/2$ 时权自然等于全周期最大值。它连续、有正下界，允许尖点，不需要对最大值函数强行作经典微分。

若 $\gamma$ 是任一满足 $|\gamma'|\le aM$ 的特征路径，则对 $z_1\le z_2$，
\[
\operatorname{dist}_P(\gamma(z_1),\gamma(z_2))
 \le\chi(z_2)-\chi(z_1).
\]
因此早时的整个闭球包含在晚时闭球内，严格给出
\[
W(\gamma(z_1),z_1)\le W(\gamma(z_2),z_2).                \tag{4}
\]
这包括两个真实运输速度 $as$ 与 $-ar$，也包括有限次在它们之间切换的路径。关键是两个误差在同一点用**同一个**权。

## 3. 加权比较定理

设
\[
E(z)=\sup_x\frac{\max(|r-\widetilde r|,|s-\widetilde s|)}{W(x,z)},
\quad
R_W(z)\ge\sup_x\frac{\max(|\rho_r|,|\rho_s|)}{W(x,z)}.
\]
令 $A(z)=\int_0^zC(t)\,dt$。若 $C,R_W$ 可积且入口的加权差为 $E_0$，则
\[
E(z)\le F(z):=
 e^{A(z)}\left(E_0+\int_0^ze^{-A(t)}R_W(t)\,dt\right).   \tag{5}
\]
**没有额外的 $\sup|\partial_x\log W|$ 或 $\sup|\partial_zW|$ 因子。**

证明先在 $[\delta,H]$ 上进行。写 $u=r-\widetilde r$、$v=s-\widetilde s$，第一方程的差为
\[
u_z+as u_x=(v-u)/(2z)
+\beta\{s(1+d^2r^2)-\widetilde s(1+d^2\widetilde r^2)\}
-av\widetilde r_x-\rho_r.                              \tag{6}
\]
非交换部分的绝对值至多
$C(z)\max(|u|,|v|)+|\rho_r|$：两个非线性行的导数绝对值和在正方形 $(0,M]^2$ 上至多 $1+3d^2M^2$。第二方程同理。

沿第一真实特征，对 $|u|$ 用交换项的积分因子。任 $t\ge\delta$，
\[
|u(t)|\le(\delta/t)^{1/2}|u(\delta)|
 +\int_\delta^t(\tau/t)^{1/2}
 \left\{\frac{|v(\tau)|}{2\tau}
 +C(\tau)W(\gamma(\tau),\tau)E(\tau)
 +W(\gamma(\tau),\tau)R_W(\tau)\right\}d\tau.
\]
除以晚时 $W(\gamma(t),t)$，由 (4) 每个早时权之比均不超过一，再对两类特征及终点取上确界，得到
\[
E(t)\le(\delta/t)^{1/2}E(\delta)
+\int_\delta^t(\tau/t)^{1/2}
\{[1/(2\tau)+C(\tau)]E(\tau)+R_W(\tau)\}\,d\tau.         \tag{7}
\]
非负核的 Volterra 比较给出 $E\le F_\delta$，其中
$F_\delta'=CF_\delta+R_W$、$F_\delta(\delta)=E(\delta)$；这个标量解恰好满足 (7) 的等式。最后由入口连续、$W\to W_0$ 一致及可积性令 $\delta\downarrow0$，得到 (5)。奇异交换没有产生增长项；其正耦合和负对角共同消掉。证毕。

这不是假定 $W$ 可微后的形式计算。若精确或近似变量在有限条深度分界仅分片光滑，沿各段应用积分式并传递连续迹即可。

## 4. 局部恢复 k、m、n，避免最小 p 的全局替代

记
\[
p=(r+s)/2,\quad
k=1/p,\quad m=d(r-s)/(r+s),\quad
n=-2d^2rs/(r+s)
\]
及其近似量。由 (5)，每点可取
\[
e(x,z)=W(x,z)F(z).
\]
在欲认证的每一胞中，必须先实际验证
\[
\widetilde p-e>0.                                    \tag{8}
\]
然后有
\[
|k-\widetilde k|\le K_e:=
 \frac{e}{\widetilde p(\widetilde p-e)},\qquad
|m-\widetilde m|\le M_e:=\frac{de}{\widetilde p-e},
\qquad
|n-\widetilde n|\le N_e:=2d^2e.                       \tag{9}
\]
第一式是倒数的精确差式。第二式沿 $(r,s)$ 与近似对之间的正线段积分：$m$ 对两变量的绝对偏导之和为 $d/p$，且线段上 $p\ge\widetilde p-e$。第三式用
\[
|\partial_r n|+|\partial_s n|
 =2d^2(r^2+s^2)/(r+s)^2\le2d^2.
\]
这些是局部量，不能先把所有分母替成整个圆周最小值而仍宣称保持了局部条件数收益。若 (8) 未过，定理并不允许继续除法或截断负分母。

## 5. 一个自然可执行的权

取入口平面腰的正曲率 $\kappa_\Gamma(x)$，定义
\[
W_0(x)=\kappa_\Gamma(x)^{-2}.                         \tag{10}
\]
入口 $p_0=1/\kappa_\Gamma$，所以 $W_0=p_0^2$。在短深度、可达区间尚窄且 $\widetilde p$ 仍接近 $p_0$ 的区间，$e\sim p_0^2F$，于是 (9) 的 $k$ 差主尺度为 $F$，$m$ 差主尺度为 $dp_0F$，$n$ 差主尺度为 $d^2p_0^2F$。这只是解释权的用途；具体“接近”及区间膨胀代价仍须逐胞付实际界。

该选择不要求在真实 GC 特征上求最大值。只需已证速度包络 $aM$ 的一维积分和原固定 $\kappa_\Gamma$ 在周期区间上的最大逆平方；可通过保存的真实腰定义作定向区间评价。有限网格最大值不能冒充 (3) 的整个区间最大值。可达区间扩张也不能省略，否则 (4) 可能失败。

## 6. 从局部代数差到真正六喷

设精确与近似正交框架 $U=(T,V,N)$、$\widetilde U$ 满足同一法向约定。框架方程为
\[
U_z=U\Omega(m,n),\quad
\Omega(m,n)=J^{-1}
\begin{pmatrix}0&0&-m\\0&0&-n\\m&n&0\end{pmatrix}.
\]
令近似框架缺陷
$b_U=\|\widetilde U_z-\widetilde U\Omega(\widetilde m,\widetilde n)\|_F$。
由于精确生成元反对称、近似框架正交，固定 x 的真实框架差满足
\[
\|U-\widetilde U\|_F\le f(x,z):=
 f(x,0)+\int_0^z
 \left[\frac{\sqrt2}{J}\sqrt{M_e^2+N_e^2}+b_U\right](x,t)\,dt. \tag{11}
\]
这是保范数的变分常数估计，不引入由 $\|\Omega\|$ 造成的虚假指数。若近似框架并非正交，必须另保其算子范数因子，不能照抄 (11)。

定义近似位置对于以下精确恒等式的实际缺陷
$b_x,b_z,b_{xx},b_{xz},b_{zz}$：
\[
X_x=JT,\quad X_z=V/J,\quad
X_{xx}=J^2kN-JjV,\quad
X_{xz}=J_zT+mN,\quad
X_{zz}=nN/J^2-jV/J^3.
\]
则
\[
\begin{aligned}
|X_x-\widetilde X_x|&\le Jf+b_x,\\
|X_z-\widetilde X_z|&\le f/J+b_z,\\
|X-\widetilde X|(x,z)&\le |X-\widetilde X|(x,0)+
 \int_0^z(f/J+b_z)(x,t)\,dt,\\
|X_{xx}-\widetilde X_{xx}|&\le
 b_{xx}+J^2K_e+(J^2|\widetilde k|+J|j|)f,\\
|X_{xz}-\widetilde X_{xz}|&\le
 b_{xz}+M_e+(|J_z|+|\widetilde m|)f,\\
|X_{zz}-\widetilde X_{zz}|&\le
 b_{zz}+N_e/J^2+(|\widetilde n|/J^2+|j|/J^3)f.
\end{aligned}                                                    \tag{12}
\]
这里没有从加权 C⁰ 差擅自推空间导数差：真正二喷来自 GC 代数恒等式、实际框架和独立计价的近似位置缺陷。

## 7. 本条的边界

(3)–(12) 是完整条件式定理，适用于既有真实 GC 解与同一固定材料坐标中的近似。把 $W_0=1$ 可退回原不加权桥，但本条新增的是可达区间膨胀权及局部分母恢复。它不证明当前新 Fourier 芯已具足够小的全胞残差，不重演已付 PDE，也没有把有限点价当连续证书。下一真正输入仍是完整近似三喷残差、原腰区间权、正分母及框架/位置缺陷的定向包络；不满足时继续换近似数据。

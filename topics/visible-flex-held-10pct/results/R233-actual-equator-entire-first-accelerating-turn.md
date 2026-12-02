# R233 原材料赤道整个首加速弧的精确等距嵌入

2026-12-02。已证明。取 R205 的实际非线性赤道、R222 的同一条支撑曲线和 R212 的固定目标。以赤道为零点、以向上真经线弧长 $\ell$ 为参数。固定剖面的第一段持续

$$
 \ell_1=\frac{\eta p}{k(1-\eta)}
       =0.03174364424489925\ldots .
$$

这里 $p,k,\eta$ 分别是原文件的峰值、第一转弯曲率帽、binary64 的 $0.1$ 所代表的精确有理数。存在整圆上的精确等距嵌入，覆盖 $-\ell_1\le\ell\le\ell_1$，穿过真实赤道并按原法向反射接成 $C^2$。所有点的主曲率绝对值小于 $3.185197$，正径向支撑大于 $.667595$。原 Gauss–Codazzi 方程的全角 Fourier–Galerkin 近似在这段固定区域上收敛，重建的空间图在 $C^2$ 中收敛。向内肩后续各段与外帽的完整闭合仍待建立。

## 实际初值和方程

以平面向外单位法向的角 $\varphi$ 标记原赤道，置 $n_0=(\cos\varphi,\sin\varphi,0)$，$t=(-\sin\varphi,\cos\varphi,0)$。原 32 个偶频支撑系数决定

$$
 h=1+\sum c_m\cos m\varphi,\quad \rho=h+h'',\quad
 \gamma=h n_0+h't,\qquad
 u=\varphi+\sum\frac{1-m^2}{m}c_m\sin m\varphi .
$$

$du/d\varphi=\rho>0$，且 $\gamma_u=t$。本文用 `c434b3847df3e85efb1a36351c296c80722e58f62e8da78f21e72754f36dce83` 中的支撑字。R211 到 R222 各径向拟合保留这些字。其两轴半弦差为 $379928727087035074680815062251/1267650600228229401496703205376$，即 R205 已给出的非线性赤道值。R212 的固定标记支撑在两极，这段的原目标为 $d\ell^2+r(\ell)^2du^2$。在此前已给定的计算图册中，$\ell=x(s)$，$u=\psi-e(s)\sin(2\psi)/2$。这些是固定正则坐标变换。[实际赤道输入](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/equator-support.json) · [固定经线](../scripts/resume_980f70e5/parameters/keep-shoulder/fixed-target.json) · [R205](R205-single-chart-family-on-one-fixed-physical-metric.md)

记 $A=X_\ell,T=X_u/r,n=T\times A$。令 $L,M,N$ 为 $(\ell,u)$ 坐标的三项第二基本形式。记 $q=rr''$ 和 $\lambda=r'/r$。真首段满足 $r(0)=1$，$r'=\sin(a\ell^2/2)$，$a=k/\ell_1$。原 Gauss–Codazzi 方程为

$$
 LN=M^2-q,\qquad M_\ell=L_u-\lambda M,\qquad
 N_\ell=M_u+rr'L+\lambda N .
$$

初值为 $M=0,N=-1/\rho$。令 $v=1+\rho N$，使用 $\partial_u=\rho^{-1}\partial_\varphi$，得到零初值系统

$$
\begin{aligned}
 M_\ell&=-\frac{2M}{1-v}M_\varphi+
 \frac{q-M^2}{(1-v)^2}v_\varphi+
 \frac{\rho_\varphi}{\rho}\frac{q-M^2}{1-v}-\lambda M,\\
 v_\ell&=M_\varphi+\rho^2rr'\frac{q-M^2}{1-v}+\lambda(v-1).
\end{aligned}
$$

只要 $|v|<1$，便可逆向恢复 $N=(v-1)/\rho$ 和 $L=\rho(q-M^2)/(1-v)$。[原 Gauss–Codazzi 符号和初始法向](R5-degenerate-inlet-local-arc-uniqueness.md)

## 有理整圆估计

以 $\|f\|_\sigma=\sum_j|\widehat f_j|e^{\sigma|j|}$ 度量角向解析函数。这是乘法代数，频率投影 $P_K$ 是收缩。取

$$
 T_0=4/125,\quad B=23/100,\quad
 \sigma(\ell)=3/20-(69/20)\ell,\quad
 \sigma(T_0)=99/2500.
$$

在 $0\le\ell\le\ell_1<T_0$，真值满足 $1\le r\le r_*:=1+aT_0^3/6$，$0\le r'\le31\ell^2$，$0\le q\le61.6\ell$。在 $\sigma(0)$ 记 $\xi=\|\rho-1\|_{\sigma(0)}$ 的有理上界。32 项绝对值直接求和给 $\xi<.667740$、$\|\rho_\varphi/\rho\|_{\sigma(0)}<4.544634$。实轴无权和给 $\|\rho-1\|_0<.479685$。有理程序以 96 次指数 Taylor 多项式和几何控制的正尾逐项上界 $e^{m\sigma(0)}$，再以 $1/(1-\xi)$ 控制逆元。[有理计算源码](../scripts/resume_980f70e5/equator_first_turn_majorant.py)

投影以上两式的整个右端，以 $E=\|M\|_{\sigma(\ell)}+\|v\|_{\sigma(\ell)}$ 作一致估计。设暂时 $E\le B$。两列导数项的最大系数和至多

$$
 \max\left(1+\frac{2B}{1-B},
          \frac{61.6T_0+B^2}{(1-B)^2}\right)<3.413899 <69/20 .
$$

逐 Fourier 项的上右导数中，下降的指数权恰产生 $-(69/20)(\||D|M\|_\sigma+\||D|v\|_\sigma)$。故导数项全部吸收。置 $H=\|\rho_\varphi/\rho\|_{\sigma(0)}^{\rm upper}+(1+\xi)^2r_*31T_0^2$，余项积分给出

$$
 E(\ell)\le A_2\ell^2+A_1\ell,\quad
 A_2=\frac{61.6H}{2(1-B)}<185.319,\quad
 A_1=\frac{HB^2}{1-B}+31T_0^2(1+B)<.357336.
$$

在 $T_0$ 代入得到 $E<.201201<B$。连续延拓因而覆盖真实第一段，Galerkin 阶数任意。每个投影系统在该球内都是有限维局部 Lipschitz 方程。对 $v$ 的实轴估计更紧。用 $|j|e^{-\sigma|j|}\le1/(e\sigma)$、$e>27/10$，在第二式中积分，得到

$$
 \|v\|_0\le
 \frac{A_2T_0^3/3+A_1T_0^2/2}{(27/10)\sigma(T_0)}
 +\frac{(1+\|\rho-1\|_0^{\rm upper})^2r_*31}{1-B}
       \left(\frac{61.6T_0^4}{4}+\frac{B^2T_0^3}{3}\right)
 +\frac{31(1+B)T_0^3}{3}<.022535 .
$$

## 去投影与空间重建

统一正解析条宽给出较小条上的一致 Fourier 尾及时间导数界。有限阶解由紧性抽取子列，在较小条上连同角导数一致收敛。乘法、求逆和积分在这些界下通过极限，极限解满足原未投影方程。同一初值的解析解唯一。具体地，固定 $0<\epsilon<\sigma(T_0)/3$，在 $\sigma(\ell)-2\epsilon$ 上比较投影解与 $P_K$ 作用后的极限解。让高阶解与投影极限的差为 $w_K$。两者的一阶差分主项仍受 $3.413899$ 的列和控制。系数差乘极限解的角导数，其范数至多 $C_\epsilon\|w_K\|+C_\epsilon e^{-\epsilon K}$，因为逆分母有统一余量，且在损失 $\epsilon$ 条宽后角导数有界。被删的极限尾连同一阶导数至多 $C_\epsilon e^{-\epsilon K}$。因而上右导数满足 $D^+\|w_K\|\le C_\epsilon\|w_K\|+C_\epsilon e^{-\epsilon K}$，初值为零。Gronwall 给全序列在该较小条以 $O_\epsilon(e^{-\epsilon K})$ 收敛，同样不加投影的差分式给唯一性。再损失任意较小条宽，可取所需有限阶角导数。

沿 $\ell$ 从 $(A,T,n)=(e_z,t,n_0)$ 解正交框方程

$$
 X_\ell=A,\qquad A_\ell=Ln,\quad T_\ell=(M/r)n,\quad
 n_\ell=-LA-(M/r)T,\qquad X(0)=\gamma .
$$

系数矩阵反对称，故框保持定向正交。角向相容式是 $X_u=rT$、$A_u=r'T+Mn$、$T_u=-r'A+(N/r)n$、$n_u=-MA-(N/r)T$。从初值这四式成立。对它们沿 $\ell$ 求导，Gauss 和两条 Codazzi 方程正好消去非齐次部分，因此线性零初值残差处处为零。这同时给周期空间图及三项准确诱导度量。用每个有限阶框做相同径向积分，较小条上的系数和角导数收敛，故空间图连同两阶导数一致收敛。

## 曲率与嵌入

实轴上 $q\ge0$，因而 $|q-M^2|\le\max(q,M^2)$。上述实 $v$ 界给 $|L|<2.983997$、$|N|<1.965221$。单位材料框的形算子是对称矩阵，其对角为 $L,N/r^2$，非对角为 $M/r$。由 $r\ge1$，其算子范数小于 $3.185197$。

初始 $h\ge 1-\sum|c_m|$，$|\gamma|\le 1+\sum(1+m)|c_m|$。由框方程，$|A-e_z|\le T_0\sup|L|$、$|T-t|\le T_0\sup|M|$，水平位置改变量至多 $T_0^2\sup|L|$。有理代入给 $(X_h\times T_h)_z>.835848$。令 $\beta$ 为平面极角，在每条纬线上 $\beta_u>0$，度数沿 $\ell$ 保持为一。映射 $(u,\ell)\mapsto(\beta,X_z)$ 的面积因子除去正数 $r/|X_h|^2$ 后为

$$
 (X_h\times T_h)_z A_z-(X_h\times A_h)_zT_z >.831138 .
$$

这里用 $A_z=1-|A-e_z|^2/2$。在固定极角上高度严格增加，所以这个整个圆领是嵌入。框方程又给 $|n-n_0|\le T_0(\sup|L|+\sup|M|)$，于是 $X\cdot n>.667595$。$\ell=0$ 时 $L=M=0$、$A=e_z$，$X$ 及 $X_{uu}$ 在水平面。下侧以水平镜像及 $\ell\mapsto-\ell$ 定义，两侧空间二 jet 相合，两个开半领高度异号，因此镜像并仍嵌入。材料角的任何固定相移保持此处原 $g$，上述空间结论随全部相位成立。

复算以 `equator_first_turn_majorant.py --definition equator-support.json --fixed fixed-target.json --out /tmp/r233.json` 执行。输入应采用上列原签支撑和经线文件。更后方的负曲率段、正曲率肩、其另一端与已证解析锥的接合，均各有自己的条件。
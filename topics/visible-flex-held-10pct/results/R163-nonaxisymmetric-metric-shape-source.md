# R163：全非轴 Darboux 度量形变的准确源项与有限场弱响应

**已证明。** 会话 Astra-held10-a1252693-20261201，2026-12-01。

本结果给 R162 的全非轴宏观形变源项，不假设高度只含一个模，也不把投影残差当成零。它解释真实13个宏轮廓方向的固定物理高度校核，以及为什么原归一化状态的右端必须额外微分运动学行。本文不证明新的有限候选已经闭合或已经角收敛。

## 1. 原方程与固定物理高度的度量导数

在 $0<a<r<b$ 上令

$$
g=E(r)\,dr^2+r^2\,d\theta^2,\qquad E>0,
$$

并取实高度 $f$。记

$$
p=f_r,\quad t=f_\theta,\quad u=f_{rr},\quad v=f_{\theta\theta},
\quad \kappa=\frac{E'}{2E},\quad
D=1-\frac{p^2}{E}-\frac{t^2}{r^2}.
$$

高度 Hessian 的协变分量为

$$
A_{rr}=u-\kappa p,\qquad
A_{\theta\theta}=v+\frac{rp}{E},\qquad
A_{r\theta}=f_{r\theta}-\frac tr.
$$

因此未除去任何特征系数的 Darboux 残差为

$$
F:=Er^2(\det_g\nabla^2f-K_gD)
 =A_{rr}A_{\theta\theta}-A_{r\theta}^2-r\kappa D. \tag{1}
$$

这里 $K_g=E'/(2rE^2)$。设度量的方向导数为 $\delta E=E\xi$，微分时保持物理函数 $f(r,\theta)$ 和材料坐标不变。则

$$
\boxed{\;
\delta_gF
=-\frac12\left(r+f_rf_{\theta\theta}
                    -\frac{f_\theta^2}{r}\right)\xi'
-\frac{r f_r f_{rr}}{E}\,\xi .
\;} \tag{2}
$$

**证明。** $\delta\kappa=\xi'/2$，而

$$
\delta A_{rr}=-\frac p2\xi',\qquad
\delta A_{\theta\theta}=-\frac{rp}{E}\xi,\qquad
\delta A_{r\theta}=0,\qquad
\delta D=\frac{p^2}{E}\xi .
$$

代入 (1)，$\xi'$ 的系数是

$$
-\frac12(pA_{\theta\theta}+rD)
=-\frac12\left(r+pv-\frac{t^2}{r}\right).
$$

$\xi$ 的系数是

$$
-\frac{rp}{E}(u-\kappa p)-\frac{r\kappa p^2}{E}
=-\frac{rpu}{E}.
$$

这证明 (2)。所用恒等式允许 $E'$ 变号，且没有除以 $A_{\theta\theta}$ 或任何 Fourier 投影的首项。$\square$

若 $E=1+w^2$ 且 $\eta=\delta w$，对应的是

$$
\xi=\frac{2w\eta}{E},\qquad
\xi'=\frac{2(w'\eta+w\eta')}{E}
       -\frac{E'}{E}\xi. \tag{3}
$$

每个 $\eta$ 都相对于同一个已经固定的 $w$ 求导。若某个设计方向定义为 $-w_0B$，则 $\eta=-w_0B$ 中的 $w_0$ 是该方向声明的固定基准，不能随其他窗口依次更新。

## 2. 非零原场残差与非零切向残差必须保留

设

$$
e=\det_g\nabla^2f-K_gD,\qquad
C=\operatorname{cof}_g(\nabla^2f),\qquad
L_fz=C:\nabla^2z+2K_g\langle df,dz\rangle_g.
$$

考虑任意可微有限场族 $(E_\epsilon,f_\epsilon)$，令 $z=\partial_\epsilon f_\epsilon|_0$，并把**完整未投影**导数记为

$$
\sigma=\partial_\epsilon
        \left(E_\epsilon r^2e_\epsilon\right)\big|_0 .
$$

则准确地有

$$
L_fz=Q_\xi+\frac{\sigma}{Er^2},\qquad
Q_\xi=\frac{T\xi'/2+r f_rf_{rr}\xi/E}{Er^2},
\quad T=r+f_rf_{\theta\theta}-f_\theta^2/r. \tag{4}
$$

**证明。** 物理高度变化在固定 $g$ 下的导数为 $L_fz$，故
$\sigma=Er^2L_fz+\delta_gF$。使用 (2) 即得。$\square$

特别地，有限模数或有限角网格上的投影方程及其切向方程为零，不推出 $e=0$ 或 $\sigma=0$。本文所有后续式均在这两个量未消失时成立。

## 3. 保留内端与全部余项的弱宏观响应

假设 $D>0$，令 $\mu=D^{-3/2}$。由 R162 的完整散度恒等式，对任意实测试场 $h$，

$$
\begin{aligned}
\int_{\partial\Omega}\mu
  (hC\nabla z-zC\nabla h)\cdot\nu_g\,dS_g
={}&\int_\Omega\mu(hL_fz-zL_fh)\,dA_g\\
 &+3\int_\Omega eD^{-5/2}
       \langle df,h\,dz-z\,dh\rangle_g\,dA_g .
\end{aligned} \tag{5}
$$

把 (4) 代入，若外边界是 $r=b$ 且 $z(b,\theta)=0$，得到

$$
\begin{aligned}
\int_0^{2\pi}h(b,\theta)\,\mathcal W(\theta)\,
                      z_r(b,\theta)\,d\theta
={}&
\int_a^b\!\!\int_0^{2\pi}
 \frac{h}{\sqrt E D^{3/2}}
 \left(\frac{T}{2r}\xi'
             +\frac{f_rf_{rr}}{E}\xi\right)\,d\theta\,dr\\
&+\int_\Omega\mu
 \left(\frac{h\sigma}{Er^2}-zL_fh\right)\,dA_g\\
&+3\int_\Omega eD^{-5/2}
 \langle df,h\,dz-z\,dh\rangle_g\,dA_g
-I_{\rm in}, \tag{6}
\end{aligned}
$$

其中

$$
\mathcal W(\theta)
=\frac{A_{\theta\theta}(b,\theta)}
 {b\sqrt{E(b)}D(b,\theta)^{3/2}},\qquad
I_{\rm in}=\int_{r=a}\mu
 (hC\nabla z-zC\nabla h)\cdot\nu_g\,dS_g. \tag{7}
$$

**证明。** R162 的外圆共法向为
$(A_{\theta\theta}z_r-A_{r\theta}z_\theta)/
(r\sqrt E D^{3/2})$。$z=0$ 在整个外圆成立时也有 $z_\theta=0$；其余边界项为 (7)。又 $dA_g=r\sqrt E\,dr\,d\theta$，所以 $\mu hQ_\xi dA_g$ 正是 (6) 第一行。$\square$

若只固定非零 Fourier 高度，允许选择随参数变化的**单一垂直平移**，使平均边界高度也固定，因而 $z(b,\theta)=0$。该平移不改变任何首阶或二阶 jet。未作此规范时应保留 (5) 的整个外圆边界项，不能直接使用 (6)。

即使 $\eta$ 紧支于外环内部，也不能仅凭支集条件删掉 $I_{\rm in}$：内侧 Dirichlet 值仍可能随着整体解而变化。只有实际内片的相应完整恒等式完成通量抵消，或独立边界条件已严格证明该项为零，才可删除。若 $e=\sigma=L_fh=0$ 且内端确实抵消，(6) 才化为只有第一行的准确弱形状响应。

有限计算中，把外通量减去第一行所得到的差包含上述明确余项以及数值积分误差。将这项差作为独立诊断是合法的；把它强制置零再倒求一个“导数”则没有本结果的支持。

## 4. 非特征外圆的正定 Fourier 权重

在外圆令 $E=1+w^2$、$w>0$，并用

$$
f_r=w(1+P),\qquad f_\theta=rwU_\theta,\qquad
S=1+P+E U_{\theta\theta}.
$$

于是 $A_{\theta\theta}=rwS/E$，所以

$$
\mathcal W=\frac{wS}{E^{3/2}D^{3/2}}. \tag{8}
$$

若 $S\ge s_*>0$，$S\le s^*$ 且 $D\ge d_*>0$，则由 $D\le1$，

$$
\frac{ws_*}{E^{3/2}}\le\mathcal W
 \le\frac{ws^*}{E^{3/2}d_*^{3/2}}. \tag{9}
$$

对标准归一化基
$\psi_0=1,\ \psi_j=\sqrt2\cos(m_j\theta)$，其中 $m_j$ 是互异的正整数，矩阵

$$
B_{ij}=\frac1{2\pi}\int_0^{2\pi}
                 \psi_i\mathcal W\psi_j\,d\theta
$$

是实对称正定的，所有特征值位于 (9) 的同一上下界内。证明只需对任意向量 $q$ 积分
$\mathcal W(\sum q_i\psi_i)^2$，并使用这组基的正交归一性。

若实际 Fourier 投影取 $\phi_0=1,\phi_j=\cos(m_j\theta)$，并使用平均行权1、其余行权2，则记
$N=\operatorname{diag}(1,2,\ldots,2)$、
$C_{ij}=\langle\phi_i\mathcal W\phi_j\rangle$，实际权重矩阵为 $NC$。它满足

$$
N^{-1/2}(NC)N^{1/2}=N^{1/2}CN^{1/2}=B>0.
$$

因此行归一化的不对称本身并非错误；该结论也**不**把普通未加共法向权重的坡度 DN 矩阵认作对称。

## 5. 转回原归一化状态时的额外项

令 $x=\log(r/r_i)$、$a=w/r$、$A=rw'/w$，原非恒定归一化高度为 $f_{\ne0}=rwU$，径向导为 $(f_r)_{\ne0}=wP_{\ne0}$。两者相容的运动学方程是

$$
U_x+(1+A)U-P_{\ne0}=0. \tag{10}
$$

改变 $w$ 后，

$$
\delta A=\frac{r\eta'}w-\frac{A\eta}w,\qquad
\delta E=2w\eta, \tag{11}
$$

并且 (10) 的完整方向方程为

$$
(\delta U)_x+(1+A)\delta U-\delta P_{\ne0}
                  +(\delta A)U=0. \tag{12}
$$

同一物理扰动同时满足

$$
\delta f_{\ne0}=r\eta U+rw\,\delta U,\qquad
\delta(f_r)_{\ne0}=\eta P_{\ne0}+w\,\delta P_{\ne0}.
$$

后一式由前一式和 (10)、(12) 直接微分验证。平均扰动则由
$\delta(f_r)_0=\eta(1+P_0)+w\,\delta P_0$ 确定，积分常数按上一节的垂直平移固定。

因此 (2) 是“固定物理 $f$”的度量源；原 Lobatto 方程若保持 $(U,P)$ 不变求度量导数，必须同时使用 (11)、(12) 和原未除系数的行。当前13宏+32H入口对原节点、中点、完整边界重新代回，正是验证这一原坐标方向，而独立物理 Green 公式检验的是 (2)、(6) 的另一表示。两者的差异只有在所列有限场余项均已支付后才可要求消失。

上述证明先在光滑分段成立；对 C² 高度与 C² 径向度量、正 $D$ 的相同匹配拼接，利用 R162 的弱散度式和连续通量可按分片积分取极限，没有新增接口通量。实际全谱收敛、完整闭合、直径和 reach 均未由本代数结论替代。

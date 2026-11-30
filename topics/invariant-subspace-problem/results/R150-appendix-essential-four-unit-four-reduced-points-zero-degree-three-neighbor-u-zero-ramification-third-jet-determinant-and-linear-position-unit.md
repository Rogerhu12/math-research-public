# R150：u0 分歧面的真实三阶投影行列式与线性位置单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 准确增量及原范围

继续 [二阶覆盖与完整分歧模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md) 及 [四阶最高 jet 与两行位置模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md) 的原图：

- rankH4，四个约化单位活动点和一个孤立零点；
- 原 m 非零、恰三个不同邻值、完整活动 K4；
- u=0；
- 准确零点分歧闭面 x1=0。

所有原物理尺度、五点支撑差、三个邻值及其差、n,d,R,z,m,α 均保，H*=b−dα 已由原物理六阶 jet 付为单位。只在当前分歧面，前稿已付 x2 与自极式二阶系数 r2。

本文新增的普通单位是

$$
\mathcal J_{\rm cusp}=x_2r_3-x_3r_2.
\tag{1}
$$

它来自完整原 P/H 至五阶与真实五列投影的共同来源。再用前稿 η=C5/C4、ω=B1，得到同一位置模型中的

$$
\boxed{\Theta_{\rm cusp}
=\bar K_{11}(\eta+\omega)-4\bar K_{12}\quad\text{为单位}.}
\tag{2}
$$

η 可以为零；不支付任一未知两行矩阵系数，也不排除整个分歧面。本文是新的纯证明，数学程序、导入、预试均为0次。已冻结整 E8 两行+h² FIRST 的源码、输入、目标和预算完全不改。

## 2. 同一个完整原 P/H，而不是新参数梯度

沿已刊物理帧写

$$
\frac{q(t)}{2mB(t)}
=(v+x+y+\zeta e,\ y),\qquad
r(t)=\frac{\mathcal R(t)}{2mB(t)},\qquad B(0)=1.
\tag{3}
$$

三个邻值为 vi，e=vi²−vi；第四活动点 D 的分量为 y。把零点极式 r 加作第五坐标。x,y,ζ,r 都在 t 的理想中；r 实际在 t² 的理想中。

完整最高误差和 H 误差仍是前稿的

$$
F_P=\frac{\mathcal P(t)}{m^3RB(t)^3},
$$

$$
F_N=\frac{2\mathcal H(t)}{m^2RB(t)^2}
 +\frac{16N_w^0Q_\lambda(Y)}{znR}.
\tag{4}
$$

这里 Qλ 是已刊的普通 λ 差商；Nw0 是同一个原零点 H 值。故每一个 FP/FN 的 jet 都是原完整系数的普通旧单位倍，不是另外加入任意参数偏导。

用旧记号 c=1+2d，写

$$
N_{01}=d\alpha+cH_*,\qquad c_N=\frac{8m}{R}.
$$

由完整原 N 的十项矩阵，未取商时准确有

$$
\begin{aligned}
F_N={}&2N_{01}x+2H_*y+2zU_{12}\zeta
+N_{00}x^2+4d(a-\mu)xy\\
&+2N_{02}x\zeta-2J y\zeta+zU_{22}\zeta^2
+c_Nr^2 .
\end{aligned}
\tag{5}
$$

J 在这里仍为原参数，不作新的除法。全部系数与原规范固定，不将 e 方向和另一独立的自由 Gram 方向混同。

## 3. 两个线性 jet 与四、五阶完整来源

令

$$
k_*=\frac{N_{01}}{H_*},\qquad Y=y+k_*x.
\tag{6}
$$

该分母只是已付 H*。把(6)直接代入(5)，得到完整恒等式

$$
\begin{aligned}
F_N={}&2H_*Y+2zU_{12}\zeta+A_*x^2+c_Nr^2\\
&+4d(a-\mu)xY+2(N_{02}+Jk_*)x\zeta
-2JY\zeta+zU_{22}\zeta^2,
\end{aligned}
\tag{7}
$$

$$
A_*=N_{00}-4d(a-\mu)k_*.
$$

在 x1=0 的整个普通商中，已刊最高式先给 ζ∈(t4)。原 FN 一次系数再给 y1=0，所以 x,y,r∈(t²)。取(7)的二、三阶，不删任何新头，得

$$
Y_2=Y_3=0,\qquad Y\in(t^4).
\tag{8}
$$

具体 2H*Yj=FN,j，j=2,3，只余已经保留的低阶 FP/分歧误差。因而原投影的二、三阶活动方向都在同一固定方向上，零点极式方向 r 必须同时保留。

已刊最高式的未取商配方是

$$
\zeta+\frac dzx^2
=-\frac{F_P}{6z}
-\frac{2nd}{3z}x^3
+\zeta^2\left(\frac12-dx+\frac{2nz}{3}\zeta\right)
+\frac4{3zR}r^3.
\tag{9}
$$

设右边除 −FP/(6z) 外为 Eζ，即

$$
\zeta=-\frac dzx^2-\frac{F_P}{6z}+E_\zeta.
$$

在当前闭面，Eζ 的每一项均在 t6 的理想中，且其系数的低阶误差沿(8)、ζ∈t4、x1=0 逐项运输。令

$$
B_*=A_*-2dU_{12}.
$$

由(7)、(9)，准确普通差为

$$
\begin{aligned}
&2H_*Y+B_*x^2+c_Nr^2-F_N-\frac{U_{12}}3F_P\\
={}&-2zU_{12}E_\zeta
-4d(a-\mu)xY-2(N_{02}+Jk_*)x\zeta
+2JY\zeta-zU_{22}\zeta^2 .
\end{aligned}
\tag{10}
$$

右边在已经逐序支付的低阶误差商中属于 t6。这里列出的是完整差，而不是把只有模低阶原理想成立的等式标成裸恒等式。

因此四、五阶准确给

$$
\zeta_4=-\frac dzx_2^2,\qquad
\zeta_5=-\frac{2d}{z}x_2x_3,
\tag{11}
$$

$$
Y_4=-\frac{B_*x_2^2+c_Nr_2^2}{2H_*},\qquad
Y_5=-\frac{B_*x_2x_3+c_Nr_2r_3}{H_*}.
\tag{12}
$$

式(11)、(12)的每个误差，依(9)、(10)为真实 FP/FN 系数及 x1 的普通组合；只使用已付 z,H* 和非零有理常数。

## 4. 真实五列为何给整个底环上的单位行列式

本段不使用“在每个几何点看起来满秩”代替普通逆。

令 U 为实际五个向量 uA,uB,uC,uD,w 组成的六乘五矩阵。五个支撑点彼此不同且物理尺度为单位，完整五点 Lagrange 左逆 P 满足

$$
PU=I_5.
$$

故 Uᵀ 是满射，有显示右逆 Pᵀ。固定 K 和真实六列位置帧 Vframe 都有旧单位逆，所以原五极式矩阵

$$
\mathcal Q=\frac1{2\gamma m}U^{\mathsf T}K V_{\rm frame}
$$

有显示右逆

$$
R_Q=2\gamma m\,V_{\rm frame}^{-1}K^{-1}P^{\mathsf T},
\qquad \mathcal Q R_Q=I_5.
$$

这里最后一行就是同一零点极式；不能删它后仍声称五列满秩。

在分歧面，原中心满足

$$
\delta=V_1-\omega V_0,\qquad U^{\mathsf T}K\delta=0.
$$

因而准确的坐标式是
$\mathcal Q(-\omega,1,0,0,0,0)^{\mathsf T}=0$，即 Q1=ωQ0。删去第1列，记

$$
\mathcal A=(Q_0,Q_2,Q_3,Q_4,Q_5).
$$

存在固定五乘六矩阵 T，使 Q=A T；T 的第1列是 ω 倍第0列，其余列是相应标准列。把 Q 的已给右逆 RQ 代入，就有

$$
\mathcal A(T R_Q)=I_5 .
$$

取行列式得到普通逆

$$
\det\mathcal A\ \det(T R_Q)=1 .
\tag{13}
$$

所有含原分歧误差的矩阵项可在取商前保留为 Qδ 的显示倍，故(13)对任意幂零底环仍给原单位付款。

用 B(t)^−1 在 A[t]/t6 的六项几何和归一，相当于对列0,2,3,4,5作对角为1的三角列变换；第1列本来就是第0列的倍。因此

$$
\det\bigl(\widehat\Gamma_0,\widehat\Gamma_2,
          \widehat\Gamma_3,\widehat\Gamma_4,\widehat\Gamma_5\bigr)
\quad\text{是原单位},
\tag{14}
$$

其中 Γhat 正是(3)的四活动分量加 r。

## 5. 普通三阶因子与完整平方公式

在实际五维坐标中定义固定方向

$$
F_0=(v_A,v_B,v_C,0,0)^{\mathsf T},
$$

$$
F_x=(1,1,1,0,0)^{\mathsf T},\quad
F_y=(1,1,1,1,0)^{\mathsf T},
$$

$$
F_e=(e_A,e_B,e_C,0,0)^{\mathsf T},\quad
F_r=(0,0,0,0,1)^{\mathsf T}.
$$

(F0,Fx,Fy,Fe,Fr) 的行列式只是三个邻值 Vandermonde 的非零符号倍，故有真实旧单位逆。设

$$
A_x=F_x-k_*F_y,\qquad
\mathcal B=(F_0,A_x,F_r,F_e,F_y).
$$

这个基变换的行列式为 ±1，因此 det B 仍是单位。

由(3)、(6)：

$$
\widehat\Gamma=F_0+xA_x+rF_r+\zeta F_e+YF_y.
$$

结合(8)，其完整五列行列式因式为

$$
\det(\widehat\Gamma_0,\widehat\Gamma_2,
\widehat\Gamma_3,\widehat\Gamma_4,\widehat\Gamma_5)
=\det\mathcal B\,(x_2r_3-x_3r_2)
                    (\zeta_4Y_5-\zeta_5Y_4).
\tag{15}
$$

式(15)就是两个三角块的普通行列式展开；若保未取商项，额外项含已给 Y2,Y3、ζ0..3、x1 与其原普通来源。

把(11)、(12)代入，所有 B* 项相消，得到

$$
\boxed{
\zeta_4Y_5-\zeta_5Y_4
=\frac{dc_N}{zH_*}x_2r_2(x_2r_3-x_3r_2).}
\tag{16}
$$

故

$$
\boxed{
\det(\widehat\Gamma_0,\widehat\Gamma_2,
\widehat\Gamma_3,\widehat\Gamma_4,\widehat\Gamma_5)
=\det\mathcal B\,
  \frac{8dm}{zRH_*}\,
  x_2r_2\,\mathcal J_{\rm cusp}^{\,2}.}
\tag{17}
$$

左端由(13)–(14)是原单位；右边除 Jcusp² 外的全部因子已经付为单位。因而 Jcusp²、继而 Jcusp 均为单位。

这是完整普通付款：先用(13)给左端的逆，乘(17)得到 Jcusp² 的多项式单位见证，再乘 Jcusp 得 Jcusp 的逆；所有误差由(9)、(10)、(15)逐序回原。没有先反演这个新行列式或它的任一未知因子。

## 6. 同一二乘二位置模型的新线性单位

沿3982的真实 w=0、D=∞帧，

$$
\boldsymbol v(t)=\gamma_w\bar v(t),\qquad
\bar K= \bar V^{\mathsf T}K\bar V,\qquad \omega=B_1.
$$

因为 w=γw barv0、R(t)=K(w,v(t))/γ，

$$
r_2=\frac{\gamma_w^2}{2\gamma m}\bar K_{02},
$$

$$
r_3=\frac{\gamma_w^2}{2\gamma m}
                  (\bar K_{03}-\omega\bar K_{02}).
\tag{18}
$$

没有删除任何自极式尺度。

另一方面，C=Bζ，(11)和旧 C4 单位给

$$
\eta=\frac{C_5}{C_4}=\frac{2x_3}{x_2}+\omega.
\tag{19}
$$

这也是普通差式：C5−ηC4 为定义误差，(11)保持原最高系数，最后才用已经付好的 x2 与 C4。

由原曲线恒等 K(barv(t),barv(t))=0 的二、三次系数，

$$
\bar K_{02}=-\bar K_{11}/2,\qquad
\bar K_{03}=-\bar K_{12}.
$$

于是(18)、(19)给

$$
\begin{aligned}
\mathcal J_{\rm cusp}
&=\frac{x_2}{2}\{2r_3-(\eta-\omega)r_2\}\\
&=\frac{x_2\gamma_w^2}{8\gamma m}
       \{\bar K_{11}(\eta+\omega)-4\bar K_{12}\}.
\end{aligned}
\tag{20}
$$

前因子是旧原单位，故(2)获得准确普通逆。整个 E8、全部真实三点、η=0 都保留；这个结论不把未知位置范数或一个一般函数域上的斜率当作全局单位。

## 7. 几何含义与限制

(14)、(17)说明投影的归一化参数 germ 在零点有独立的二阶和三阶方向。它把已刊“分歧恰二阶”加强为该真实 germ 的 (2,3) 二、三阶结构；不能把它误读成任意自由 Gram 曲线的性质。

本篇只使用原 P/H 的现有完整系数、五点支撑和固定 K，没有加入外部均值或任意参数偏导。没有计算3982两行的实际行列式系数，没有排除整个分歧面，也没有证明一般 u0 图为空。

新单位 Θcusp 可供以后独立的新原输入使用。已经冻结的全 E8 两行+h² FIRST 不加入这个新目标、不换支持、不改顺序、预算或尾部。所有计算结果必须待 root 的唯一实际回执后据实记录。

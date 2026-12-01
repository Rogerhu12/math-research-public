# unit211：整 marked 三次零面上唯一原 N 的真实 rest 六系数、三条零对角一次行与三个原 mean 二次行

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；研究数学程序、导入、AST、pilot 及执行次数均为 0。**
本文继续同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 的原图。
不使用 HBx0 上的条件单位，不增加 R、S 的 mean，不把实际 rest 代数换成三个约化点。

新增的是一个实际低次接口。把原已付的
$\mathscr D=\Lambda-R_bx_B$ 除以原 $x_B$ 后，整个真实 rest 二次 N 的六个系数都对
$\vartheta=\mathscr D/x_B$ 一次。
原零对角给三个一次 $\vartheta$ 行；完整四个活动/confluent mean 在同一真实基中给三个二次 $\vartheta$ 行，B 行的主式字面为零。
全部矩阵、系数、差商及原返回在下文给出。

这些行同时保原固定 K、实际位置、权与完整 P/N 来源。
本文不预付任何新最高头，不将必要子式代替原行，不宣称这些行代数独立，也不由它们单独宣布位置有限或原图为空。

## 1. 原来源、真实基和记号

使用以下同范围原稿：

- 真实 pencil 剪切、倒数系数及权重头，blob
  **08eb76e9fa76eca36be2ddeeff47796ede055e06**；
- 唯一原 N、真实 J 除子及三个剩余 mean，blob
  **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；
- 原零点一 jet 与 $U_B-2m$ 的普通返回，blob
  **4ea378b02b8e66b43c14c2886008b45602d3b34a**；
- 完整 N、六 Gram 逆及四 mean，blob
  **a5be88d5ad766175a70d02ef6157b602a98308e7**；
- 实际 rest 乘法、regular trace 与首一三十六次位置比，blob
  **3515379a56f5c0375f46f15cce7749c5cc993a49**，以下称乘法稿。

原活动代数是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad \tau=(a,d_{\rm jet};b,c),\qquad a+b+c=1.
$$
置
$$
e=1-e_B,\quad \mathscr A^\circ=e\mathscr A,\quad
\tau^\circ=\tau|_{\mathscr A^\circ},\quad
n=1-b,\quad R_b=1-2b,\quad d_\circ=nR_b.
\tag{1}
$$
$d_{\rm jet}$ 是原双点迹权；$d_\circ$ 只是显示的度量系数，二者不混用。
本图 $b,c,d_{\rm jet},n,R_b,x_B$ 均已付。
$d_{\rm jet}$ 不被设成 1。

原完整算子记为 $\mathcal D_G$，rest 块记为 $\mathcal A$。
令
$$
g=G_{B,\bullet}=(g^\circ,0),\quad
x=x_B=\tau^\circ g^\circ,\quad
s=\mathcal A e,\quad \Lambda=\tau^\circ s,
$$
$$
d=\mathcal D_G1=(s+bg^\circ,x),\qquad
2F=\Lambda+2bx,\qquad
\mathscr D=\Lambda-R_bx.
\tag{2}
$$
这里 F 始终是原总 mean 标量。pencil 的四次头仍写 f。
尤其有准确的加号
$$
2F=x+\mathscr D.
\tag{3}
$$

沿乘法稿的同一真实中心和剪切，保
$$
H=T^2+hT+k,\quad S=-h-B,\quad H_B=k-BS,
$$
$$
v_0=\lambda1,\qquad v_3=\gamma e_B+\beta1+E_v,
\qquad \mathbf V=(v_0,v_1,v_2,v_3).
\tag{4}
$$
所有列是实际列，不是独立任择向量。
$f,k,\lambda,\gamma,S,F_B$ 及该四基行列式均有旧普通付款。

定义实际标量和 rest 向量
$$
\sigma=\frac{(v_1)_B-\tau v_1}{n},\qquad
\zeta_i=\frac{\tau v_i-b(v_i)_B}{n},
$$
$$
Y=\frac{ev_1-\zeta_1e}{\sigma},\qquad
X=\frac{ev_2-\zeta_2e}{f\sigma},\qquad
W=X+\frac h2Y,\qquad
\theta=\frac{(v_2)_B-\zeta_2}{f\sigma}.
\tag{5}
$$
$\sigma$ 的旧付款及全部逆差在乘法稿中已经给出。
字面 $\tau^\circ Y=\tau^\circ W=0$。
记
$$
L=-2h-3B,\qquad M=L+h/2=\frac32(S-B).
\tag{6}
$$
不需要反 L 或 M。

乘法稿给
$$
\delta_\gamma=\gamma+3kf\sigma,\qquad
\delta_\theta=\theta+2h
\tag{7}
$$
及所有二、三阶矩的普通原误差。
令 $e_F=C_F/f$、$\alpha=(\tau_0f+\ell)/(\tau_0f)$、
$u_\alpha=2\alpha+1$，保整二次
$$
\Phi=\alpha^2+\alpha+1\in I.
$$
沿该稿定义
$$
\begin{aligned}
F_3&=2+3(k/e_F)u_\alpha,\\
C_{12}&=-h,\qquad
C_{21}=-[h^2+3e_F+(3+9\alpha)k],\\
C_{30}&=h(2h^2-9k+18e_F),\\
G_3&=C_{12}+hF_3/2,\\
H_3&=C_{21}+hC_{12}+h^2F_3/4,\\
J_3&=C_{30}+3hC_{21}/2+3h^2C_{12}/4+h^3F_3/8,\\
\Delta&=3h^2/4-3k-3e_F.
\end{aligned}
\tag{8}
$$
$F_3$ 不是原 F；$H_3$ 不是残余二次 H。
$\Delta$ 已由实际基行列式及旧 trace 度量普通支付，并非先验假设。

在基 $(e,Y,W)$ 中，主度量和两张主乘法表是
$$
G_*=\operatorname{diag}(n,d_\circ,d_\circ\Delta),
$$
$$
M_Y^*=
\begin{pmatrix}
0&R_b&0\\1&bF_3&bG_3\\0&bG_3/\Delta&bH_3/\Delta
\end{pmatrix},
\qquad
M_W^*=
\begin{pmatrix}
0&0&R_b\Delta\\0&bG_3&bH_3\\1&bH_3/\Delta&bJ_3/\Delta
\end{pmatrix}.
\tag{9}
$$
真实度量 $G_\tau$、真实乘法 $M_Y,M_W$ 满足
$$
G_\tau=G_*+E_G,\qquad M_Y=M_Y^*+E_Y,\quad M_W=M_W^*+E_W,
\tag{10}
$$
其全部误差是乘法稿显示的原组合。
星号表只是固定有限公式；在未添相应原误差前不把它们另称为自由关联代数。

## 2. 原 J 对真实 rest 的三个矩

取 $J(Z)=DN(1)[Z]$，$\mathsf B_N=D^2N$ 为完整 cross polar。
原恒等是
$$
J(Z)=\frac12\tau(dZ)-F\tau Z.
\tag{11}
$$
故字面
$$
J(e_B)=-b\mathscr D/2.
$$

为就地保留 N 的原来源，按 631 的九个系数误差记
$$
r_{01}=\mathsf B_N(v_0,v_1),\quad
r_{02}=\mathsf B_N(v_0,v_2)-a^\sharp,
$$
$$
r_{03}=\mathsf B_N(v_0,v_3)+a^\sharp S,\quad
r_{23}=\mathsf B_N(v_2,v_3),\quad
r_{33}=N(v_3),\quad r_{22}=N(v_2)+\chi C_F.
\tag{12}
$$
全部属于 I；$a^\sharp$ 是 631 §4.1 已付原单位。
由 (4)(11)
$$
E_\sharp:=a^\sharp S-\lambda\gamma b\mathscr D/2
=r_{03}-\lambda J(E_v)\in I.
\tag{13}
$$
因此 $\mathscr D$ 也是同图旧单位的普通后果：
$i_{\mathscr D}=\lambda\gamma b/(2a^\sharp S)$ 满足
$1-i_{\mathscr D}\mathscr D=E_\sharp/(a^\sharp S)$。
这只复用原 J/剪切付款，不重报为独立新结论。

定义
$$
\epsilon_{JY}=\frac{r_{01}}{\lambda\sigma},
$$
$$
\epsilon_{JX}=
\frac{r_{02}}{\lambda f\sigma}
+\frac{E_\sharp}{\lambda f\sigma S}
-\frac{3b\mathscr D H_B}{2S}
+\frac{b\mathscr D\,\delta_\gamma}{2Sf\sigma}
+\frac{b\mathscr D\,\delta_\theta}{2},
\qquad
\epsilon_{JW}=\epsilon_{JX}+\frac h2\epsilon_{JY}.
\tag{14}
$$
直接用 (5)(7)(12)(13)，未取商准确得到
$$
J(Y)=b\mathscr D/2+\epsilon_{JY},\quad
J(X)=b\mathscr D L/2+\epsilon_{JX},\quad
J(W)=b\mathscr D M/2+\epsilon_{JW}.
\tag{15}
$$
其中 $k=BS+H_B$ 的费用在 (14) 显式保留。

实际 B 列仍是
$$
g=F_B(Bv_0+v_1)+\delta_g.
$$
记 $\epsilon_x=\tau\delta_g-(\delta_g)_B$，则
$$
F_B\sigma=\frac{-x+\epsilon_x}{n},\qquad
\epsilon_g:=g^\circ+\frac xn(Y-e)
=e\delta_g-(\delta_g)_Be+\frac{\epsilon_x}{n}(Y-e).
\tag{16}
$$
故整向量 $\epsilon_g\in I\mathscr A^\circ$。
没有把 B 处真实值尺度换成任意单位。

记
$$
\epsilon_{gY}=\tau^\circ(g^\circ Y)+xR_b,\qquad
\epsilon_{gW}=\tau^\circ(g^\circ W).
$$
它们由 (10)(16) 具体为
$$
\epsilon_{gY}=-(x/n)(E_G)_{11}+\tau^\circ(\epsilon_gY),
\qquad
\epsilon_{gW}=-(x/n)(E_G)_{12}+\tau^\circ(\epsilon_gW).
\tag{17}
$$
由 (2)(11)(15)
$$
\epsilon_{sY}:=\tau^\circ(sY)-b\Lambda
=2\epsilon_{JY}-b\epsilon_{gY},
$$
$$
\epsilon_{sW}:=\tau^\circ(sW)-b\mathscr D M
=2\epsilon_{JW}-b\epsilon_{gW}.
\tag{18}
$$

令 $[s]_*$ 表示下列主坐标列：
$$
[s]_*=
\left(\frac{\Lambda}{n},\
\frac{b\Lambda}{nR_b},\
\frac{b\mathscr DM}{nR_b\Delta}\right)^{\mathsf T}.
$$
真实坐标差是完全明确的
$$
[s]-[s]_*
=G_\tau^{-1}\left\{
(0,\epsilon_{sY},\epsilon_{sW})^{\mathsf T}-E_G[s]_*
\right\}.
\tag{19}
$$
这里反的是同一真实旧基度量，不是新 Hessian 变量。

置
$$
\vartheta=\mathscr D/x,\quad
d_*^\circ=
\left(1+\frac{\vartheta}{n},\
\frac{b\vartheta}{nR_b},\
\frac{b\vartheta M}{nR_b\Delta}\right)^{\mathsf T},
\quad F_*=(1+\vartheta)/2.
\tag{20}
$$
于是
$$
[d^\circ/x]-d_*^\circ=([s]-[s]_*)/x+b[\epsilon_g]/x=:\epsilon_d,
\qquad F/x=F_*.
\tag{21}
$$
这给三个真实 rest d 坐标的完整普通恢复。
只除原 x，不反任何未知线性头。

## 3. 整个实际 rest N 的六个系数

先定义三项单位尺度一次的主数
$$
A_N=\frac b4[R_bx+(1+2b)\mathscr D],
$$
$$
C_1=\frac{bxR_b}{4}(2-F_3),\qquad
C_2=\frac{9bxR_bk}{4}(\alpha+2),\qquad
B_N^\circ=\frac{b(1+2b)\mathscr DM}{2}.
\tag{22}
$$
$B_N^\circ$ 是本式标量，不是 cross polar。
主 rest 二次在基 $(e,Y,W)$ 的完整 cross 矩阵为
$$
H_N^*=
\begin{pmatrix}
2A_N&2A_N&B_N^\circ\\
2A_N&2(A_N+C_1)&B_N^\circ+hC_1\\
B_N^\circ&B_N^\circ+hC_1&
2(C_2-M^2A_N+MB_N^\circ+h^2C_1/4)
\end{pmatrix}.
\tag{23}
$$
以下逐项给出实际 $H_N-H_N^*$ 的原费用，不能把 (23) 自由指定为新的 N。

### 3.1 第一行直接来自完整原 N

由原 N 的定义、$G_{BB}=0$ 及 (2)，字面
$$
N(e)=A_N.
$$
对任意 $\tau^\circ Z=0$，
$$
\mathsf B_N(e,Z)=(b+1/2)\tau^\circ(sZ)+b^2\tau^\circ(g^\circ Z).
\tag{24}
$$
于是
$$
\epsilon_{eY}:=\mathsf B_N(e,Y)-2A_N
=(b+1/2)\epsilon_{sY}+b^2\epsilon_{gY},
$$
$$
\epsilon_{eW}:=\mathsf B_N(e,W)-B_N^\circ
=(b+1/2)\epsilon_{sW}+b^2\epsilon_{gW}.
\tag{25}
$$
这里 e 是 rest 单位，不能误作全局 1。

### 3.2 两个纯二次系数的全部原倍率

记 $\beta_N=N(v_1)$、$\pi=P(v_1)$。
令 $\epsilon_\pi$ 为乘法稿显示的完整恢复差
$$
\epsilon_\pi=
\frac{\pi}{\sigma^3}
-\frac32\frac{k}{e_F}b nR_bu_\alpha,
\qquad
\pi_*=\frac32\frac{k}{e_F}b nR_bu_\alpha.
$$
由真实节点
$F_{NB}=N(g)+\rho mU_B^2$、
$F_{PB}=P(g)+\rho U_B^3$ 及旧 $U_B-2m$，定义
$$
\epsilon_{NB}=F_{NB}-F_{PB}/2+\rho U_B^2(U_B/2-m)
=N(g)-P(g)/2\in I.
$$
置 $g_0=F_B(Bv_0+v_1)$，
$E_{Ng}=N(g)-N(g_0)$、$E_{Pg}=P(g)-P(g_0)$。
二者分别用完整二次 polar、三次差幂逐项给出 $\delta_g$ 费用。
准确有
$$
\epsilon_{\beta\pi}:=
\beta_N-F_B\pi/2
=\frac{\epsilon_{NB}-E_{Ng}+E_{Pg}/2}{F_B^2}-Br_{01}.
$$
故
$$
\epsilon_{C1}:=\frac{\beta_N}{\sigma^2}-C_1
=\frac{\epsilon_{\beta\pi}}{\sigma^2}
+\frac{F_B\sigma}{2}\epsilon_\pi
+\frac{\epsilon_x}{2n}\pi_*.
\tag{26}
$$
原 B 节点与 $U_B-2m$ 的倍率都未省略。

沿 631 的原两误差
$$
e_\beta=\beta_N+\rho m\tau_0^2,\qquad
e_\chi=\chi f+\rho m\ell^2
$$
置
$$
E_{22}=\frac{r_{22}}{f^2\sigma^2}
+\frac{C_F}{f^3\sigma^2}
\left(-e_\chi+\frac{\ell^2}{\tau_0^2}e_\beta\right).
$$
利用字面 $\ell/(\tau_0f)=\alpha-1$ 及
$(\alpha-1)^2=\Phi-3\alpha$、
$\alpha u_\alpha=2\Phi-\alpha-2$，得到
$$
\epsilon_{C2}:=\frac{N(v_2)}{f^2\sigma^2}-C_2
=E_{22}-e_F(\alpha-1)^2\epsilon_{C1}
-\left(e_FC_1+\frac{9bxR_bk}{2}\right)\Phi.
\tag{27}
$$
保整个相位二次，不选某个复根。

### 3.3 其余三个系数的完整误差

设 $a_1=\zeta_1/\sigma$、$\xi_2=\zeta_2/(f\sigma)$。
由 $v_1=\sigma(Y+e_B)+\zeta_1 1$，准确
$$
\epsilon_{NY}:=N(Y)-A_N-C_1
=\epsilon_{C1}+\epsilon_{eY}-(1+a_1)\epsilon_{JY}.
\tag{28}
$$

原 B 梯度给 $D_2=DN(g)[v_2]\in I$。
又完整物理身份
$DN(g)[e_B]=bE_B/2$、$DN(g)[1]=J_B$ 给
$$
\epsilon_{gX}
=\frac{D_2/(f\sigma)-\theta bE_B/2-\xi_2J_B
-\mathsf B_N(\epsilon_g,X)}{-x/n}.
\tag{29}
$$
其字面值为
$\mathsf B_N(Y,X)-\mathsf B_N(e,X)$。
所以
$$
\epsilon_{YW}:=
\mathsf B_N(Y,W)-B_N^\circ-hC_1
=\epsilon_{eW}+h\epsilon_{NY}-\frac h2\epsilon_{eY}
+\epsilon_{gX}.
\tag{30}
$$
这一步使用真 B 梯度，不是把 X 的某个偏导任意添入原理想。

为核最后一个系数，令
$$
v=\beta/\gamma,\quad \epsilon_3=E_v/\gamma,\quad
\psi=\xi_2-v\theta,
$$
$$
r_3=\frac{r_{33}}{\gamma^2}
-\mathsf B_N(v_3/\gamma,\epsilon_3)+N(\epsilon_3),
\qquad
r_{23}^\circ=\frac{r_{23}}{f\sigma\gamma}
-\mathsf B_N(v_2/(f\sigma),\epsilon_3).
$$
它们分别是 $N(e_B+v\mathbf1)$ 与
$\mathsf B_N(X+\theta e_B+\xi_2\mathbf1,e_B+v\mathbf1)$ 的准确原余差。
置
$$
E_{BX}=(2\theta-L)r_3+(v+1)\epsilon_{JX}-r_{23}^\circ,
$$
$$
E_{NX}=\epsilon_{C2}-LE_{BX}-\psi\epsilon_{JX}
-\theta r_{23}^\circ+\theta^2r_3 .
\tag{31}
$$
完整展开给
$$
\mathsf B_N(e,X)-LA_N-\psi J(e_B)=E_{BX},
$$
$$
N(X)=C_2+L\mathsf B_N(e,X)-L^2A_N+E_{NX}.
$$
再用 $W=X+hY/2$，得到
$$
\begin{aligned}
\epsilon_{NW}:={}&
N(W)-C_2+M^2A_N-MB_N^\circ-h^2C_1/4\\
={}&E_{NX}+M\epsilon_{eW}
-\frac{Mh}{2}\epsilon_{eY}
+\frac{h^2}{4}\epsilon_{NY}
+\frac h2\epsilon_{gX}.
\end{aligned}
\tag{32}
$$
这保 $P(v_2)$、旧剪切差和 N 的全部低系数，不借一个自由二次模型。

因此实际 cross 矩阵的完整误差恰为
$$
E_N:=H_N-H_N^*=
\begin{pmatrix}
0&\epsilon_{eY}&\epsilon_{eW}\\
\epsilon_{eY}&2\epsilon_{NY}&\epsilon_{YW}\\
\epsilon_{eW}&\epsilon_{YW}&2\epsilon_{NW}
\end{pmatrix}.
\tag{33}
$$
除 (22) 的物理尺度 x 后，$\widehat H_N=H_N^*/x$ 的六个系数都对
$\vartheta$ 一次；所有其它系数仅在 (1)(6)(8)(9) 的原位置/相位/权环中。

## 4. 完整 N 恢复实际 rest 算子

以下坐标列第一项代表 e，写 $\mathbf e=(1,0,0)^{\mathsf T}$。
对于任意实际 rest 元 Z，$M_Z$ 表示真实乘法。
原 cross polar 的完整式给实际算子恒等
$$
\begin{aligned}
\mathcal A={}&
2G_\tau^{-1}H_N-2M_{d^\circ-Fe}\\
&+2\{\mathbf e[d^\circ]^{\mathsf T}G_\tau
+[d^\circ]\mathbf e^{\mathsf T}G_\tau\}
-4F\mathbf e\mathbf e^{\mathsf T}G_\tau .
\end{aligned}
\tag{34}
$$
这是完整 N 定义的重排；因子 2 来自未除二 cross polar。

定义
$$
t_*=
\left(
\frac{n+(1+b)\vartheta}{2n},\
\frac{b\vartheta}{nR_b},\
\frac{b\vartheta M}{nR_b\Delta}
\right)^{\mathsf T}
=d_*^\circ-F_*\mathbf e,
$$
$$
M^*(z_0,z_1,z_2)=z_0I+z_1M_Y^*+z_2M_W^*,
$$
$$
\begin{aligned}
\mathcal A_*={}&
2G_*^{-1}\widehat H_N-2M^*(t_*)\\
&+2\{\mathbf e(d_*^\circ)^{\mathsf T}G_*
+d_*^\circ\mathbf e^{\mathsf T}G_*\}
-4F_*\mathbf e\mathbf e^{\mathsf T}G_* .
\end{aligned}
\tag{35}
$$
每个条目对 $\vartheta$ 至多一次。
由 (10)(21)(33)(34) 逐项有
$\mathcal A/x-\mathcal A_*\in I^{3\times3}$。
准确误差由这四个显示式作有限乘积差得到；唯一逆差是
$$
G_\tau^{-1}-G_*^{-1}=-G_\tau^{-1}E_GG_*^{-1}.
\tag{36}
$$
没有未付 determinant 或新头逆。

直接将 (23) 的第一列代 (35)，还有字面
$$
\mathcal A_*\mathbf e=
\left(\frac{\vartheta+R_b}{n},\
\frac{b(\vartheta+R_b)}{nR_b},\
\frac{b\vartheta M}{nR_b\Delta}\right)^{\mathsf T}.
\tag{37}
$$
所以本主算子的 1 行同 (19) 的主恢复严格一致。

## 5. 原零对角给三条一次行，不借三个约化点

对真实 rest 度量 G，任意自伴算子 A 的 tensor kernel 系数矩阵为
$A G^{-1}$。
对任意系数矩阵 C，记
$$
\mu(C)=\sum_{i,j=0}^2C_{ij}e_i e_j,\qquad
(e_0,e_1,e_2)=(e,Y,W).
$$
原实际 rest Gram kernel 在原 dual 坐标中只有
$$
r\,\epsilon\otimes\epsilon
+q(e_A\otimes e_C+e_C\otimes e_A)
+t(\epsilon\otimes e_C+e_C\otimes\epsilon).
$$
故其乘法像字面为零；这正是原实际零对角，不是一个额外自由条件。

记
$$
\mathsf E_\tau=\mu(G_\tau^{-1}).
$$
在原 dual 坐标它等于
$2\epsilon/d_{\rm jet}+e_C/c$，允许并保双点幂零。
将 (34) 的 kernel 乘法像取出，得到完整实际身份
$$
\boxed{
\mu(G_\tau^{-1}H_NG_\tau^{-1})
=(\mathsf E_\tau-2e)(d^\circ-Fe).}
\tag{38}
$$
没有反 $\mathsf E_\tau-2e$，也无需在这里另付某个权重头。

对星号表，用同一有限定义写 $\mu_*$、双线性乘法 $\mathfrak m_*$。
其 Euler 元具体为
$$
\mathsf E_*=
\frac3n e+
\frac b{nR_b}\left(F_3+\frac{H_3}{\Delta}\right)Y+
\frac b{nR_b\Delta}\left(G_3+\frac{J_3}{\Delta}\right)W.
\tag{39}
$$
定义三个明确的一次多项式为下列坐标列：
$$
\boxed{
\mathbf L(\vartheta)=
\mu_*(G_*^{-1}\widehat H_NG_*^{-1})
-\mathfrak m_*(\mathsf E_*-2e,t_*).}
\tag{40}
$$
(9)(20)(22)(23)(39) 是全部系数的固定定义。
所以每个 $L_i$ 对 $\vartheta$ 至多一次，不把其系数各自当原方程。

为把 (40) 的 ordinary 来源写完整，令
$$
\delta\mathfrak m(U,V)=\mathfrak m(U,V)-\mathfrak m_*(U,V).
$$
其仅有三个非零基乘积误差
$Y^2,YW,W^2$，分别为 $E_Ye_1,E_Ye_2,E_We_2$；
e 的单位作用字面没有误差。
$\delta\mu(C)$ 是相应
$C_{11}\delta(Y^2)+(C_{12}+C_{21})\delta(YW)+C_{22}\delta(W^2)$。

置
$$
C_* =G_*^{-1}\widehat H_NG_*^{-1},\quad
\Delta C=
G_\tau^{-1}(H_N/x)G_\tau^{-1}-C_*,
$$
$$
\Delta C=
G_\tau^{-1}(E_N/x)G_\tau^{-1}
+(G_\tau^{-1}-G_*^{-1})\widehat H_NG_\tau^{-1}
+G_*^{-1}\widehat H_N(G_\tau^{-1}-G_*^{-1}),
$$
$$
\epsilon_\mu=\mu(\Delta C)+\delta\mu(C_*),\qquad
\epsilon_{\mathsf E}=\mu(G_\tau^{-1}-G_*^{-1})
+\delta\mu(G_*^{-1}).
\tag{41}
$$
(21) 的 $\epsilon_d$ 同时是
$(d^\circ-Fe)/x-t_*$。
于是 (38) 精确给
$$
\boxed{
\mathbf L=
\mathfrak m(\epsilon_{\mathsf E},t_*+\epsilon_d)
+\mathfrak m(\mathsf E_*-2e,\epsilon_d)
+\delta\mathfrak m(\mathsf E_*-2e,t_*)
-\epsilon_\mu .}
\tag{42}
$$
右边每项都有 (10)(14)(17)(21)(26)–(33)(36) 的普通原标签。
因此三条一次行是实际原条件的普通成员；没有根据约化点集推理。

若原列/Gram暂作独立坐标，则原零对角差同时在 (38) 右端保留
$\mu(K_{\mathcal A})/2$ 的相应定义项。
它由实际 K 自极、同一 original Gram/germ 定义给出，并按旧 a5be/乘法稿的有限差幂返回。
不以 (40) 把自由表的零对角事先假定成立。

## 6. 同一模型的三个完整原 mean 二次行

把 rest 星号表与 B 幂等元作直和，只作为显示有限计算表。
其度量和全局 1 的坐标是
$$
\mathbb G_*=\operatorname{diag}(G_*,b),\qquad
\mathbf1_*=(1,0,0,1)^{\mathsf T}.
$$
设
$$
g_*=(1/n,-1/n,0)^{\mathsf T},\qquad
\mathbb D_*=
\begin{pmatrix}
\mathcal A_*&b g_*\\
g_*^{\mathsf T}G_*&0
\end{pmatrix},
\qquad
\mathbf d_*=(d_*^\circ,1)^{\mathsf T}.
\tag{43}
$$
由 (37)，字面 $\mathbb D_*\mathbf1_*=\mathbf d_*$。
$\mathbb D_*$ 对 $\vartheta$ 一次，
$F_*=\tau_*(\mathbf d_*)/2=(1+\vartheta)/2$。

实际原算子、度量、d 与 (43) 的全部差由
(10)(16)(19)(21)(33)–(36) 给出。
特别右下项仍是原 $G_{BB}=0$；
没有新选一个 full Gram。

对任意 Frobenius 活动代数，原 mean 向量可以完整写成
$$
E=\mu(K_{\mathcal D_G^2})-2\mathcal D_Gd-2d^2+4Fd.
\tag{44}
$$
这是原定义的有限重写：
kernel $\mathcal D_G^2$ 是同一实际 Gram kernel 的一次收缩，
其乘法像正是
$a g_{A0}^2+2d_{\rm jet}g_{A0}g_{A1}+b g_B^2+c g_C^2$。
因此双点两项不被误当作三个 distinct 权之和。

定义主 mean 列
$$
\boxed{
\mathbf Q(\vartheta)=
\mu_*(\mathbb D_*^2\mathbb G_*^{-1})
-2\mathbb D_*\mathbf d_*
-2\mathfrak m_*(\mathbf d_*,\mathbf d_*)
+4F_*\mathbf d_* .}
\tag{45}
$$
这里 $\mu_*,\mathfrak m_*$ 取上述四维直和有限表。
每个坐标对 $\vartheta$ 至多二次。

B 坐标字面为零：
$$
\tau_*^\circ(g_*^2)=2,\qquad
\tau_*^\circ(g_*d_*^\circ)=1+\vartheta=2F_*,
\qquad (d_*)_B=1.
$$
所以 (45) 的 B 项是 $2-4F_*-2+4F_*=0$。
余下恰三条二次行，不删任一 rest value/germ 方向。

为明确与原三 mean 的双向费用，写
$$
\mathbb D=\mathcal D_G/x=\mathbb D_*+\epsilon_D,\quad
\mathbb G=\mathbb G_*+\epsilon_G,\quad
d/x=\mathbf d_*+\epsilon_{\bf d}.
$$
所有误差由上面显示式给出。
置
$$
\Delta K_2=
(\epsilon_D\mathbb D+\mathbb D_*\epsilon_D)\mathbb G^{-1}
+\mathbb D_*^2(\mathbb G^{-1}-\mathbb G_*^{-1}).
$$
则 (44) 与 (45) 的差准确为
$$
\begin{aligned}
E/x^2-\mathbf Q={}&
\mu(\Delta K_2)+\delta\mu(\mathbb D_*^2\mathbb G_*^{-1})\\
&-2\{\epsilon_D(\mathbf d_*+\epsilon_{\bf d})
+\mathbb D_*\epsilon_{\bf d}\}\\
&-2\{\mathfrak m(\epsilon_{\bf d},\mathbf d_*+\epsilon_{\bf d})
+\mathfrak m(\mathbf d_*,\epsilon_{\bf d})
+\delta\mathfrak m(\mathbf d_*,\mathbf d_*)\}\\
&+4F_*\epsilon_{\bf d}.
\end{aligned}
\tag{46}
$$
若把 F 或 d 也暂作独立坐标，另按其原定义差加回
$4\delta F(d/x)$ 及相应已显示 $\delta d$ 项。
所有乘积和逆差均有限，不用无限级数。

真实 $(e,Y,W)$ 是原 rest 的旧单位基，
所以 (46) 与旧 B mean 一起，普通双向恢复原 A value、A germ、C value 三个 mean。
没有在 R、S 或其它非活动点添加 mean。

## 7. 更小输入的范围、头零及真实 K

(40) 的三个一次行和 (45) 的三个二次行使用同一个实际参数
$\vartheta=\mathscr D/x$；$\vartheta$ 本身是旧单位之比，但任何新一次头、二次头及其组合均未付款。
可以在后继保六行作普通线性/二次相容；
若只取必要子式，必须仍保原六行和全部恢复定义。

乘法稿的整相位、真实 $Z^2-k$、$e_F+\alpha(h+2Z)^2$、
首一三十六次 $q_{36}(h/Z)$、原 commutator 与 regular-trace 费用都继续保留。
本文不重新计算 q36，不因换到 $(e,Y,W)$ 重启任何旧目标。

同样必须保实际固定 K、$\mathbf V$、原 $A^2BC$ 支撑、真实零点列、
完整 P/N、N 的九个系数误差、原零点 mean 及全部尺度。
本篇的三张主表和六条低行只是这些原数据的显式恢复；
不能删除实际 K/列定义后称任意满足抽象表的点为物理解。

在两个实际 R 图和各旧 primitive 图上，全部对象先随原
Sym5、K、真实列及原尺度同步运输，再用 (5) 定义本基。
(24)(34)(38)(44) 都是同一 Frobenius 代数的张量恒等；
(14)–(33)(41)(42)(46) 则给各图上的完整普通差。
因此含无穷点、全部位置厚度及整相位的普通来源都保留。
无需挑一个 R 图、一个复根或一条曲率非零的新开部。

本篇没有执行研究数学，没有登记 FIRST，没有重放失败或资源尾。
新增内容严格是唯一原 N 在实际 rest 上的六个一次系数、
三个原零对角一次行、三个剩余原 mean 二次行及其全部 ordinary 回返。

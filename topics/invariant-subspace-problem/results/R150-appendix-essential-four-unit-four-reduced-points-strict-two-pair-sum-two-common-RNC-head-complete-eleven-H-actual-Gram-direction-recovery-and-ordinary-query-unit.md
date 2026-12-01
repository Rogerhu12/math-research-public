# R150：严格总和二共同 RNC 头层的完整十一 H、真实 Gram 方向普通恢复与四均值同点模型

AI-assisted research note — 2026-12-01 UTC.

性质：完整纯推导；本篇不执行、导入、AST、pilot 或重播数学程序。

## 1. 原范围与新结论

仍在严格总和二、唯一二加二、指定活动点 i 的 Ui=2m 补面，
取准确 p=0 和十个真实 RNC 线性头共同零：
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 含全部原 P/H、四 mean、K/Gamma/查询、自项、幅度及定义。
原 28 条真实余式的第 28 条 FbarZ 继续保留。

直接来源：

- 4244 完整 rest pencil、原共同尺度与未取商费用，
  blob a02e6861c63883f962f72029da60f17d1b73de73。
- 4248 准确第一平移零面的完整位置/物理恢复，
  blob 0b194b04e817516b93cac9265ffe626e4698aa9f。
- 4252 第一平移平方零及 Artin 范围，
  canonical blob a04814f3f62612dbd27ae180a7ce540923036901。
- 4268 整个 J0 零面排空与全 J 的普通逆，
  正式正文 blob 9fae74671de22a3741acd6f8394f89d8a4f8522d
  （旧 464 行数学正文 87840df3b59be3b349f8318dc715bac7f4e0830c）。

最后一篇使用唯一成功的三纯源 S15 FIRST；
这里不重播该入口。其原结论是
$$
j:=J_0=C_N(\mathbf1,U),\qquad
jj^\#=1-\epsilon_j,\qquad \epsilon_j\in\mathfrak J.
\tag{2}
$$
CN 为未除二的交叉项。
工作时可在原环添 j 的逆；(2) 给出原 J 商与该局部化的普通双向回返。
下文每个 j 分母最后都以此有限见证还原。

本篇新增：
原第一平移 a1 普通为零；
完整低六 H 恢复整个平移多项式；
四条真实高 H 的同一个 Gram 参数头生成单位理想，
从而该参数由完整 H 普通一次恢复。
这不是挑某个高 H 单头倒入。

四 mean、所有 P 和真实 RNC/Gram/尺度定义在同一点全部保留。
另给一个真实二头 cover 和两个原 weighted mean 的共同首一二次。
其它 I0=J+(J0) 的条件头不迁到本篇。

## 2. 同一实际权、基与配对

沿原权记 alpha=ai、s=1-2alpha=2ab，
$$
\omega=\alpha/s,\quad\lambda=1+\omega,\quad
v_\omega=1-2\omega,\quad t=U_b=\frac{v_\omega}{2\lambda},
$$
$$
B=t^2(t+1)=\frac{3v_\omega^2}{8\lambda^3}.
\tag{3}
$$
omega、lambda、vomega、1+2omega、B 都由原权和 U 差付款。
vomega 不是父稿的另一权参数 v；标记位置 w 也不改名为 omega。

设
$$
E=U^2-2U,\qquad W=(e_i-\alpha U)/s,\qquad
\mathscr B=(\mathbf1,U,E,W).
\tag{4}
$$
先在准确 Ev=0 及原权定义商中展示主式。
原矩为 tau1=tauU=1、tauU²=2、tauU³=4；
第 11 节返回全部 Ev、独立坐标和尺度误差。

配对 Gram 为
$$
H_{\mathscr B}=
\begin{pmatrix}1&1&0&0\\1&2&0&0\\0&0&2B&0\\0&0&0&\omega\end{pmatrix}.
\tag{5}
$$
实际点值乘法为
$$
\begin{aligned}
U^2&=E+2U,& UE&=2B(U-1-W),& UW&=2W-\omega E,\\
E^2&=4B-2BU+2B\lambda E,&
EW&=2\omega B(1-U+W),\\
W^2&=\omega U+\omega^2E+(1-2\omega)W.
\end{aligned}
\tag{6}
$$
这张表仅使用原权/矩关系；不增加外部 mean。

真实 G 对称，D=G diag(a)，d=D1、F=tau(d)/2。
全文采用原式
$$
\begin{aligned}
N_G(V)={}&\tfrac12\tau(dV^2)-\tfrac F2\tau V^2
-(\tau V)\tau(dV)+F(\tau V)^2+\tfrac14\tau(VDV),\\
E_j(G)={}&\sum_l a_lG_{jl}^2-2(Dd)_j-2d_j^2+4Fd_j.
\end{aligned}
\tag{7}
$$
有 N(1)=0 和
CN(1,V)=tau(dV)/2-F tauV。
所有矩阵随后都来自这个相同 D。

## 3. a1 普通零以及低查询

同一个真实五次反向查询是
$$
\widehat q(z)=a(z)\mathbf1+b(z)U+I(z)e_i+\mathcal B_q(z)e_b,
$$
$$
a_0=0,\quad b_0=1,\quad
I=j_2z^2+j_3z^3+j_4z^4+j_5z^5,\quad
\mathcal B_q=f_4z^4(1+\rho z).
\tag{8}
$$
原 p=0 图已付
$$
j_2=q/\beta,\qquad
f_4=-\frac{q^2}{4\beta\ell},
\tag{9}
$$
因此 j2、f4 真正为单位。没有再次把已用于恢复的 P2 计作独立二次。

原 Hhat=N_G(qhat)+chi khat²，khat 从 z² 开始。
令 Hnu=[z^nu]Hhat，则
$$
H_1=2b_1H_0+a_1j.
\tag{10}
$$
保全查询/尺度误差后，(2)(10) 直接给 a1∈J：
a1=j#(H1-2b1H0)+a1 epsilonj，加上原定义差。

因此本篇使用准确 a1=0，并保这条普通来源。
这是整个 J 的结论，不把 a1²=0 自行改写成 a1=0。

## 4. 真正的五个 Gram 参数与完整 self 费用

为避免与原 p 混记，定义
$$
M=d_i,\quad z_i=-(DU)_i,\quad r_i=(DE)_i/2,\quad
\mathfrak p=\tau(dE)/2,\quad j=C_N(1,U).
\tag{11}
$$
z_i 不是查询变量 z，r_i 也不是父稿权参数 2u-1。
这些定义全部保原误差；不反 M、zi、ri、pfrak 或 F。

令
$$
\mathfrak F=\frac{\omega}{1+2\omega}
\left(M+\frac{z_i-r_i}{B\lambda}\right),\qquad
h_*=M-2\mathfrak F-2j.
\tag{12}
$$
在 H0=0 及真实四个零对角条件下，
D 在基 (4) 中恰为
$$
\mathcal D=\mathcal D_0+\mathfrak p\,\mathcal D_1,
\tag{13}
$$
$$
\mathcal D_0=
\begin{pmatrix}
2\mathfrak F-2j&4\mathfrak F+4j&
-2\omega(r_i-z_i)/\lambda&\omega(2h_*+z_i)\\
2j&-2\mathfrak F-2j&
2\omega(r_i-z_i)/\lambda&-\omega(h_*+z_i)\\
0&\omega(r_i-z_i)/(B\lambda)&4j-2\omega z_i&
\omega(r_i+\omega z_i)/(B\lambda)\\
h_*&-z_i&2(r_i+\omega z_i)/\lambda&2\omega z_i
\end{pmatrix},
$$
$$
\mathcal D_1=
\begin{pmatrix}
0&4&0&-4\omega\\
0&-4&2&4\omega\\
1/B&2/B&4\lambda&-2\omega/B\\
0&4&-4&-4\omega
\end{pmatrix}.
\tag{14}
$$
没有使用 F 逆或 I0 上的 C0/Psi/Theta 逆。

以下显示独立 self 尚未归零时的完整线性费用，
仍暂在准确 Ev/权定义商中。
对 X=1,U,E,W 令
$$
T_X=\operatorname{Tr}(M_XD)=\sum_j a_jX_jG_{jj},\qquad n=N_G(U).
$$
MX 是实际点值乘 X 的矩阵。
这些均为原四个 self 定义的普通线性组合，且
$$
G_{ii}=T_U+T_W/\omega.
\tag{15}
$$
置 epsilonF=F-Ffrak。逐项原式给
$$
\begin{aligned}
B\lambda(1+2\omega)\epsilon F={}&(1+2\omega)n
+\frac{B\lambda^2}{2}T_1-\frac\lambda4T_E\\
&+\left[\frac{\omega(1-B\lambda)}2-\frac14\right]T_U
+\frac{1-B\lambda}{2}T_W.
\end{aligned}
\tag{16}
$$
记
$$
c_\epsilon=-(1+2\omega)\epsilon F
-\frac\omega2G_{ii}+\frac\lambda2T_1-\frac{T_E}{4B}.
$$
则实际 D 与 (13) 的完整差是
$$
\epsilon D=
\begin{pmatrix}
2\epsilon F&4\epsilon F-4n&-2Bc_\epsilon&4\omega(n-\epsilon F)\\
0&4n-2\epsilon F&2Bc_\epsilon&2\omega\epsilon F-4\omega n\\
0&c_\epsilon&T_1-4\lambda n-\omega G_{ii}&-\omega c_\epsilon\\
-2\epsilon F&-4n&-2Bc_\epsilon&\omega G_{ii}+4\omega n
\end{pmatrix}.
\tag{17}
$$
这不是把自由矩阵的对角项预先删去。
恢复 Ev 后，(15)–(17) 再加第 11 节明确的矩/基差。

为复核 (16)(17)，可先依次恢复
D11=4n-4pfrak-2F-2j、D31=4pfrak-zi-4n，
再用 TE 求 D21，用 T1 求 D22。
所有其它条目由配对自伴随及 (11) 返回。
每一步分母仅 (3) 的原单位。

## 5. 这个 Gram 方向的完整 N 二次

D1 的 d 为 E/B，F 为零。
对基坐标 V=a·1+bU+cE+dW，直接代完整 (7) 得
$$
\boxed{N_{\mathcal D_1}(V)=c(a-2\omega d+4B\lambda c).}
\tag{18}
$$
这里 a,b,c,d 仅是四个坐标，不是四个权。

完整核算可用
$$
\begin{aligned}
\tau(EV^2)={}&4Bac+2Bb^2+4B^2\lambda c^2
+2B\omega^2d^2-4B\omega bd,\\
\tau(d_1V)&=2c,\qquad \tau V=a+b,\\
\tfrac14\tau(V\mathcal D_1V)={}&-b^2+2B\lambda c^2-\omega^2d^2
+ac+2bc+2\omega bd-2\omega cd.
\end{aligned}
$$
三项完整相加给 (18)，未遗漏 N 的矩阵项。

由 (5)(6)
$$
e_i=\alpha U+sW,
$$
$$
e_b=a_b\left[(2-t)1+(t-1)U+
\frac{t(t-2)}{2B}E-tW\right].
\tag{19}
$$
因此 E 坐标泛函及另一线性泛函
$$
\mathcal L(a1+bU+cE+dW)=a-2\omega d+4B\lambda c
$$
满足
$$
[e_b]_E=\kappa_E=\frac{a_bt(t-2)}{2B}
=-\frac{\lambda}{2v_\omega},
$$
$$
\mathcal L(1)=1,\quad\mathcal L(U)=0,\quad
\mathcal L(e_i)=-2\alpha,\quad\mathcal L(e_b)=2\alpha.
\tag{20}
$$
kappaE 是原单位；未反任何单高 H 头。

于是对 (8) 的完整实际多项式，
$$
N_{\mathcal D_1}(\widehat q)
=\kappa_E\mathcal B_q(z)\,\mathcal T(z),
$$
$$
\mathcal T(z)=a(z)-2\alpha I(z)+2\alpha\mathcal B_q(z).
\tag{21}
$$
a1=0 后 T 从 z² 开始，次数至多五。

## 6. 四真实点的普通五次对偶，含无穷端

这里直接保原四列，不假定四个点都在同一固定有限仿射图。

本节 Q 专指 4244 §3(6) 的同一归一、同一当前 primitive 帧：
qj(T)=Kw(Zj,v(T))、Zj=Gammaj v(xj)，
再取 qhat(z)=z5q(1/z) 的系数。
所以 (23) 在这个定义下是字面矩阵式；不是未归一的 raw 系数。

具体地，若从旧帧正向 raw 系数矩阵 Qraw 出发，
设 S=Sym5(M) 满足 v5,old∘M=S v5,new，
Jrev 是同一六坐标反序，当前 sact=m/gamma_w。
4244 §11.5(56a) 的完整归一/运输差准确写成
$$
s_{\rm act}^{-1}Q_{\rm raw}S J_{\rm rev}
=\mathcal Q+\mathcal E_q.
\tag{22a}
$$
Kw、Gamma 和 gamma_w 已随同一个 M 运输；
(23) 的 Q 定义不再重复乘 S。
若 (23) 给 R，则同步
$$
\mathcal R_{\rm raw}
=s_{\rm act}^{-1}S J_{\rm rev}\mathcal R,\qquad
Q_{\rm raw}\mathcal R_{\rm raw}
=I_4+\mathcal E_q\mathcal R.
\tag{22b}
$$
独立 S/K/Gamma 的定义差同样进入 Eq 的有限乘积。
因此 raw common 单位与实际 Sym5 费用都在 (22a)(22b) 中保留；
当前归一矩阵仍恰为下面 (23)。

在同一个真实 primitive 帧中写
Z_j=Gamma_j v5(xj,yj)，
其中 v5(X,Y)=(Y^5,XY^4,...,X^5)^t，系数始终按有限 T 升幂。
所有 Gammaj、原点差
Delta_jk=xj yk-yj xk 和 K 的实际行列式均已有本图旧逆。
对每个 j 固定一个 k0≠j，定义完整齐次五次
$$
F_j(X,Y)=
\prod_{k\ne j}\frac{Xy_k-Yx_k}{\Delta_{jk}}\,
\left(\frac{Xy_{k_0}-Yx_{k_0}}{\Delta_{jk_0}}\right)^2.
\tag{22}
$$
它字面满足 Fj(xl,yl)=delta_jl。
这在任意交换底环成立，不需约化、选根或反某个坐标 xj/yj。
每个分母只有原真实点差。

令 V 的四列为 v5(xj,yj)，
F 的四列为 (22) 的六个升幂系数；
则 V^tF=I4。
Jrev 为六坐标反序矩阵。
真实反向查询的 4×6 系数矩阵及右逆为
$$
\mathcal Q=\operatorname{diag}(\Gamma)V^tKJ_{\rm rev},
$$
$$
\mathcal R=J_{\rm rev}K^{-1}F
\operatorname{diag}(\Gamma^{-1}),\qquad
\mathcal Q\mathcal R=I_4.
\tag{23}
$$
K 在两 primitive 图中按原 Sym5 同时运输。
因此 (22)(23) 不漏 i 或其它活动点位于无穷的图。

设 theta=R·1，theta0,...,theta5 为其六个分量。
由 L(1)=1 得
$$
\sum_{\nu=0}^5\theta_\nu[z^\nu]\mathcal T(z)=1.
\tag{24}
$$
命名查询的 T0=0；T1=a1 有 (10) 的原来源。
所以准确 a1=0 时 T2,...,T5 的系数理想为单位理想。

若 Z/Gamma/K/query 暂独立呈示，
令 Q R=I+epsilonR；(24) 右边变为
1+L(epsilonR·1)。
epsilonR 是各原定义差的有限乘积，
不是在自由四列上预付满秩。
原四 RNC 和 actual Gamma 的定义仍需保留。

## 7. 完整低六 H 先恢复平移，不含新的 Gram 参数

先用 (13) 的 D0，令
$$
J_i^0=C_{N,\mathcal D_0}(1,e_i),\quad
J_b^0=C_{N,\mathcal D_0}(1,e_b),\quad
L_0=bj+I J_i^0+\mathcal B_qJ_b^0,
$$
$$
Q_0=N_{\mathcal D_0}(bU+Ie_i+\mathcal B_qe_b)
+\chi\widehat k^2.
\tag{25}
$$
由完整矩阵 (14)，N_D0(U)=0、CN_D0(1,U)=j。
故 L0 常数为 j，Q0 从 z² 开始。

在 R[z]/(z6) 中定义有限逆及恢复
$$
L_0^{[-1]}=j^{-1}\sum_{k=0}^5
\left[-\frac{L_0-j}{j}\right]^k,\qquad
a_*=-[Q_0L_0^{[-1]}]_{<6}.
\tag{26}
$$
a*0=a*1=0，次数至多五。没有反任何导数或其它系数。

完整 H 的模型式为
$$
\mathcal H=aL_0+Q_0+
\mathfrak p\,\kappa_E\mathcal B_q
(a-2\alpha I+2\alpha\mathcal B_q).
\tag{27}
$$
在 a0=a1=0 后，最后一项从 z6 开始。
因此四个 a2,...,a5 的差 a-a* 是 H2,...,H5 的有限普通组合，
加上已保 H0、H1、(17) 和原定义差。

反向也精确：设
qhat*=a*1+bU+Iei+Bq eb，
则 N(qhat)-N(qhat*)=(a-a*)CN(1,qhat*)，
因为 N(1)=0。所以完整十一 H 的低段
与 a1=0、a2...a5 的恢复完全等价；
H0 仍是 (17) 使用的原来源。

a* 的恢复不含 pfrak。
不能把 Q0/L0 的一个新高阶逆作为额外单位；
(26) 只是六项截断的有限几何和。

## 8. 四个高 H 的共同头付 1，真实 pfrak 一次恢复

定义
$$
\mathcal T_*(z)=a_*(z)-2\alpha I(z)+2\alpha\mathcal B_q(z)
=\sum_{\nu=2}^5t_\nu z^\nu,
$$
$$
A_\nu=[z^\nu]\{N_{\mathcal D_0}(\widehat q_*)+
\chi\widehat k^2\},\quad
d_\nu=[z^\nu]\kappa_E\mathcal B_q\mathcal T_*.
$$
于是五个高 H 是同一个参数的完整五行
$$
H_\nu^*=A_\nu+\mathfrak p\,d_\nu,\qquad6\le\nu\le10.
\tag{28}
$$
不拆成 Aν=dν=0。

令 c4=kappaE f4，其旧逆已由 (9)(20) 支付。
完整四行头是
$$
\begin{aligned}
d_6&=c_4t_2,&
d_7&=c_4(t_3+\rho t_2),\\
d_8&=c_4(t_4+\rho t_3),&
d_9&=c_4(t_5+\rho t_4),\qquad d_{10}=c_4\rho t_5.
\end{aligned}
\tag{29}
$$
这张三角卷积的对角全是同一个 c4 真单位。

由 (24) 及 a-a* 的原来源，记
epsilonT=1-sum(nu=2..5)thetaν tν；
它在已经恢复的低 H/查询定义理想中。
在独立列呈示中其完整表达是
$$
\epsilon_T=-\mathcal L(\epsilon R\,1)+\theta_1a_1+
\sum_{\nu=2}^5\theta_\nu(a-a_*)_\nu,
\tag{30}
$$
并加命名 U/权/查询系数的既有定义差。

明确取
$$
\begin{aligned}
\xi_6&=(\theta_2-\rho\theta_3+\rho^2\theta_4-\rho^3\theta_5)/c_4,\\
\xi_7&=(\theta_3-\rho\theta_4+\rho^2\theta_5)/c_4,\\
\xi_8&=(\theta_4-\rho\theta_5)/c_4,\qquad
\xi_9=\theta_5/c_4.
\end{aligned}
\tag{31}
$$
则字面
$$
\sum_{\nu=6}^9\xi_\nu d_\nu=1-\epsilon_T.
\tag{32}
$$
因此四个实际高头的完整理想付款覆盖它们所有零头/nil。
既未选一条头，也未借 I0 的 ell1/C0/Theta。

定义实际恢复值
$$
\mathfrak p_*=-\sum_{\nu=6}^9\xi_\nu A_\nu.
\tag{33}
$$
完整 ordinary 返回是
$$
\mathfrak p-\mathfrak p_*=
\sum_{\nu=6}^9\xi_\nu H_\nu^*+\mathfrak p\,\epsilon_T.
\tag{34}
$$
所有逆仅 j、c4、Gamma、K 和原点差；
j 又按 (2) 有全 J 的原误差。

反向把 pfrak 换成 pfrak*，令
Rν=Aν+pfrak* dν。
则 Hν*=Rν+dν(pfrak-pfrak*)。
故完整十一 H 与低段恢复、(34)、五个 R6...R10
是普通双向同点呈示。
五个 R 继续完整保留，且有
sum(nu=6..9)xiν Rν=-pfrak* epsilonT；
不声称五行独立，也不删任一未经解释的原 H。

## 9. 两个原 weighted mean 的共同首一二次

这一步使用完整四 mean，不添加外部均值。
在固定 M、zi、ri、j、权及同一点其它坐标下，
G 的 pfrak 方向正是 (14) 的 D1。

完整 mean 给
$$
[\mathfrak p^2]\tau(Emean)
=\frac{16}{B}(2B\lambda^2+\omega),
$$
$$
[\mathfrak p^2]\tau(U Emean)
=\frac{16}{B}[B\lambda(1+2\omega)+\omega].
\tag{35}
$$
可直接核：
Tr(D1²)=32lambda²+8(1+2omega)/B，
tau(d1²)=2/B；
Tr(MU D1²)=16lambda(1+2omega)+8(1+2omega)/B，
tau(U D1d1)=4/B，tau(Ud1²)=0。

两头差恰为 16lambda，故
$$
Q_{\mathfrak p}=
\frac{\tau(Emean)-\tau(U Emean)}{16\lambda}
\tag{36}
$$
是完整首一二次。
不需反任何一个单 mean 头，整个 C0=0 或 F=0 层均保留。

以 (34) 代入后，Qp(pfrak*) 仍是原 mean 的普通后果。
所有四个实际 Ej 同时施加；(36) 不替代其它三条，也不预报空性。

## 10. 原 i 节点给完整二头 cover

真实 i 行的基表达（self0、Ev0）为
$$
g_i=(2M+z_i)1-(M+z_i)U+(r_i/B)E+z_iW.
\tag{37}
$$
若 Gii 暂独立，末项改为 (zi+Gii)W；
这项不能免费删掉。

完整原 P 展开给
$$
P(g_i)=r_iA_r-\frac\omega2z_i^2(3M+2\lambda z_i),
\tag{38}
$$
$$
A_r=3(M+z_i)^2+\frac{3r_i(M+z_i)}B
+6\omega z_i(M+z_i)+\frac{2\lambda r_i^2}B
+3\omega^2z_i^2.
$$
同一个原 i 节点的实际 P 行带真实 Gamma_i³ 倍率。
明确记 FP,i=P(gi)+8chi+epsilonP,i；
epsilonP,i 包含 self、Ui³、K/Gamma/查询及原尺度的完整差。
chi=eta³ 是原实际单位。
所以明确有
$$
1=\frac{F_{P,i}}{8\chi}
-\frac{A_r}{8\chi}r_i
+\frac{\omega z_i(3M+2\lambda z_i)}{16\chi}z_i
-\frac{\epsilon_{P,i}}{8\chi}.
\tag{39}
$$
因此 1 属于 J+(ri,zi)。
这是二头 ordinary cover；不把 ri、zi 任一个称作全局单位。

(37) 也可直接由四配对核验：
<1,gi>=M、<U,gi>=-zi、<E,gi>=2ri，
以及 Dei=alpha DU+sDW 与 Gii 的原关系。
不迁其它图的同名字头。

## 11. 全部未取商费用与原尺度

### 11.1 权矩、基、self 与 (13) 的误差

原权参数仍为父稿的 u、v、r-old=2u-1，
e=Ev/r-old²。实际 tauU²=2+2e、tauU³=4+6e。
所有更高矩按同一个实际三次关系递推，
保完整 e²/e³。

令 Vact 的四列为原实际 1,U,E,W，
Hact=Vact^t diag(a)Vact。
其行列式由原四权和相应 U 点差支付。
Mact_X=Vact^-1 diag(X)Vact；
Dact=Vact^-1 G diag(a)Vact。
实际 (5)(6) 与比较矩阵之差是上述矩/权定义的有限余商。
对 v 的首一关系 Ev 逐次正除即可定义每个确切商，
不选某个平方根，不把 e² 丢弃。

先应用这些差，再应用完整 (15)–(17)。
因此 epsilonD 的原标签只有 H0、四 self、Ev、
独立 M/zi/ri/pfrak/j 与基/权定义。
没有因比较矩阵满足某项而新增一个原方程。

Gnatural 与 Gflat 的差仍包括真正 i 自项 K(Zi,Zi)；
i 的四个 RNC 残差继续原回返。
其它三列的自项只在其真实 RNC 定义恢复后为零。

### 11.2 H、P 和 mean 的全部有限差

令 qact=qcal+Deltaq、Gact=Gcal+DeltaG。
完整 N 差是
$$
C_{N,Gcal}(qcal,\Delta q)+N_{Gcal}(\Delta q)
+N_{\Delta G}(qcal+\Delta q).
\tag{40}
$$
这包括 a-a*、pfrak-pfrak*、(17)、真实对偶与列定义的全部费用。
P 的完整差是
3TP(qcal,qcal,Deltaq)+3TP(qcal,Deltaq,Deltaq)+P(Deltaq)。
P 的平移不变只消实际 a·1；不删实际 Gamma/K 定义。

对四 mean，令 DeltaD=DeltaG diag(a)、
Deltad=DeltaD·1、DeltaF=tau(Deltad)/2。
完整固定权差逐项为
$$
\begin{aligned}
E_j(G)-E_j(G_0)={}&
2\sum_l a_l(G_0)_{jl}\Delta G_{jl}
+\sum_l a_l(\Delta G_{jl})^2\\
&-2(D_0\Delta d+\Delta Dd_0+\Delta D\Delta d)_j\\
&-4(d_0)_j\Delta d_j-2(\Delta d_j)^2\\
&+4F_0\Delta d_j+4\Delta F(d_0)_j+4\Delta F\Delta d_j.
\end{aligned}
\tag{41}
$$
权本身的定义差再用固定变量顺序有限差商加入。
全部平方和交叉项保留。

原尺度始终为
tau0=gamma_w、eta³=chi、m=tau0²/eta、
sact=m/gamma_w=tau0/eta、gamma_j=sact Gamma_j。
原 P 与 H 分别以 sact³、sact⁴ 正规化。
它们的 R 项仍保 chi_phys 的完整立方/平方差和
chi_phys-chi；绝不把 raw 低阶 R 费用丢弃。
原 m 的定义误差沿 4244 同一实际桥返回。

### 11.3 逆、两帧与完整余源

(22) 只有原齐次点差；(23) 只有实际 Gamma、K 与 Sym5；
(26) 只有现已付 j；(31) 只有旧 c4。
每个逆的实际误差均用
x^-1-(x*)^-1=(x*-x)/(xx*)
及固定有限乘积展开。
j# 由 (2) 替入，不在零代数里把 0 当单位。

两 primitive 图同时运输 K、Gamma、query 和公共尺度；
齐次五次 (22) 直接涵盖无穷点，没有额外首坐标逆。
所有均值/P/H 节点仍用同一点恢复的 a*、pfrak*。

原 28 条真实余式、FbarZ、
原 P8...P15、十一 H、四 mean 与四 i-RNC 仍完整保留。
本篇给 H 的普通双向重写，不把剩余曲线或 Gram 定义当作免费相容。

## 12. 全 J 的准确有限纤维后果与尚未关闭范围

由 (2)(10)，J+(a1)=J 是普通理想等式，含全部原误差。
所以 4248 的准确 a1=0 模型现在适用于整个 J。

在 4248 同一明列的实际位置、比值、Gram、幅度坐标商中，
固定原公共 tau0，任意 Artin 底 T 上仍保所有实际支持和余源，
有
$$
\operatorname{length}(A)\le17496\,\operatorname{length}(T).
\tag{42}
$$
其它矩阵轨道及未列尺度不计。
这不声称原商自由 17496 元，也不把 tau0 自身变成有限。

新恢复 (26)(34)、首一原 mean (36) 和真实二头 cover (39)
可进一步同点施加于这个完整有限模型。
没有把共同高头付款或必要有限界叫作整个 J 已空。
后继仍须使用全部真实 P/H、四 mean、K/RNC 与原支撑相容；
旧冻结目标不因此重开。

## 13. 同一恢复的更短原付款：H4/H5 与真实 chi/j 比例

本节增强上述共同头来源，不另报一个重复的 pfrak 恢复结论。
它给一个真正的查询头 Da 的原逆，
并以四个显式短系数替代 (31) 的插值系数。
前文的全齐次对偶与无穷端证明保持成立。

### 13.1 低 H 的两条原消项，保全部低误差

先按 (10) 返回 a1，暂在准确 a1=0 的多项式中展开。
若 a1 尚独立，令 q0hat=qhat-a1 z·1，则完整差恰为
Hhat-Hhat0=a1 z CN(1,q0hat)；每一系数均有原 a1 标签。
本节 Hnu 指该同点比较多项式的系数；若原实际归一源为
mathsfHnu=Hnu+epsilonHnu，epsilonHnu 包含这条 a1 差与第 11 节完整费用。
回原时始终用 Hnu=mathsfHnu-epsilonHnu，尤其 H5-kappa H4
的误差是 -epsilonH5+kappa epsilonH4。

以下 c=a2/j2，记
$$
\delta_3=a_3-cj_3,\qquad
\delta_4=a_4-cj_4,\qquad
\delta_5=a_5-cj_5,\qquad \kappa=\rho+b_1.
$$
设
$$
\begin{gathered}
V_e=e_i+c1,\quad L_i=C_N(U,e_i),\quad L_b=C_N(U,e_b),\\
e_L=C_N(U,V_e)=L_i+cj,\quad N_e=N_G(V_e),\\
J_i=C_N(1,e_i),\quad n=H_0.
\end{gathered}
$$
完整原 H2/H3 给
$$
e_L=\frac{H_2-(2b_2+b_1^2)n}{j_2},
$$
$$
\delta_3=
\frac{H_3-(2b_3+2b_1b_2)n-(j_3+b_1j_2)e_L}{j}.
\tag{43}
$$
所以 a3 j2-a2 j3 属于原 J。
这是一条实际查询相容，不把一个自由系数关系当成新原条件。

另记
$$
e_3=2j_3-\kappa j_2,\qquad e_f=f_5-\rho f_4.
$$
父稿原 P4/P5 的完整差为
$$
e_3=\frac4{\beta j_2}
\{P_5-(\rho+2b_1)P_4-\ell e_f\},
\tag{44}
$$
加上同一原尺度/权/查询定义费。
这里 P4=ell f4+beta j2²/4；
没有重新消费 P2，所有分母均为原旧单位。

### 13.2 逐项完整 H4/H5

写
$$
\begin{aligned}
B_4&=2b_4+2b_1b_3+b_2^2,&
B_5&=2b_5+2b_1b_4+2b_2b_3,\\
C_4&=j_4+b_1j_3+b_2j_2,&
C_5&=j_5+b_1j_4+b_2j_3+b_3j_2.
\end{aligned}
$$
B4/B5 在这里是 b(z)² 的系数，不是查询 Bq。
直接从完整 N 多项式得到
$$
H_4=nB_4+e_LC_4+j(\delta_4+b_1\delta_3)
+f_4L_b+j_2^2N_e+\chi k_3^2,
$$
$$
\begin{aligned}
H_5={}&nB_5+e_LC_5+j(\delta_5+b_1\delta_4+b_2\delta_3)\\
&+f_4\kappa L_b+2j_2j_3N_e+j_2\delta_3J_i
+2\chi k_3k_2.
\end{aligned}
\tag{45}
$$
独立 ef 的额外项为 ef Lb，按 (44) 的同一个定义标签保留。
它在下列恢复表达式中计入原误差。

令
$$
D_a=\delta_5-\rho\delta_4
=a_5-\rho a_4-\frac{j_5-\rho j_4}{j_2}a_2.
\tag{46}
$$
则不删 eL、delta3、e3 的完整消项式为
$$
\begin{aligned}
jD_a+\chi k_3(2k_2-\kappa k_3)
={}&H_5-\kappa H_4-n(B_5-\kappa B_4)\\
&-e_L(C_5-\kappa C_4)
-\delta_3[j(b_2-\kappa b_1)+j_2J_i]
-j_2e_3N_e.
\end{aligned}
\tag{47}
$$
若 ef 暂独立，右边另减 ef Lb。
其它 a1、raw查询/chi/k 费用按第 11 节同点加入。

### 13.3 原 k2/k3、rho/nu 差和全 Da 单位

在 4248 同一已经付 w、bw、k3 的 primitive 帧中，
$$
k_2=w a_w,\quad k_3=w b_w,\quad
a_w=12-6w-2w^2,\quad b_w=w(w-2)(w+6).
$$
这里 w 恢复其真正 marked 位置含义，不是 omega。
原方向定义给
$$
E_\rho=\rho+3b_1-\frac{6a_w}{b_w}+2\nu,\qquad
e_{k2}=k_2-(a_w/b_w)k_3.
\tag{48}
$$
4248 的完整 q/t/d0/d1、第一查询与位置运输给 Erho 的原标签；
ek2 是同一真实 K/Sym5 的有限定义差。

原 rho-nu 已由完整 detHrho-detHnu 差商和真实三点 Vandermonde
给出普通逆；包括其全部零厚层。
本篇不把这个付款迁到另一个 p=0 图或自由 nu 环。

由 (48)，字面
$$
2k_2-\kappa k_3
=-\frac23k_3(\rho-\nu)+2e_{k2}-\frac{k_3}3E_\rho.
\tag{49}
$$
把 (49) 代 (47)，记其完整右侧费用为 RDa，得到
$$
\boxed{jD_a=U_D+R_{Da},\qquad
U_D=\frac23\chi k_3^2(\rho-\nu),\quad R_{Da}\in\mathfrak J.}
\tag{50}
$$
RDa 精确定义为 (47) 的右侧，
再减 ef Lb 和 chi k3[2ek2-k3 Erho/3]。
其中每个 Hnu 按本节开头的确切符号返回 mathsfHnu-epsilonHnu，
所以 a1/raw 费用没有被省略或另取约化商。

UD 只有原 chi、k3、rho-nu 三个已付单位及 QQ 常数。
令 UD UD#=1-epsilonUD，明确取
$$
D_a^\#=jU_D^\#,\qquad
1-D_aD_a^\#=\epsilon_{UD}-R_{Da}U_D^\#.
\tag{51}
$$
因此 Da 在整个 J 普通付款。
这不是把 Da 的系数非零误当作单位。

同一个完整物理比例式为
$$
j=\frac{2\chi k_3^2(\rho-\nu)}{3D_a}
+\frac{R_{Da}}{D_a}.
\tag{52}
$$
Da 完全由原查询系数给出，不依赖把 Gram 另行任意归一。
原 eta³=chi、m/tau0 及全部实际 Gamma 仍照第 11 节保留。

### 13.4 恢复后的 Da 与四个短头乘子

用 (26) 得 a* 后，设
$$
K_q=(j_5-\rho j_4)/j_2,\qquad
D_a^*=a_5^*-\rho a_4^*-K_q a_2^*.
$$
完整定义差是
$$
D_a-D_a^*=(a-a_*)_5-\rho(a-a_*)_4-K_q(a-a_*)_2.
\tag{53}
$$
所以 (51) 同时给 Da* 的普通逆，误差再加
(Da-Da*)Da#。
不能只在低 H 零商中声称两个 Da 完全相同。

由 (29)，完整字面恒等式为
$$
\boxed{c_4D_a^*
=d_9-2\rho d_8+2\rho^2d_7-(2\rho^3+K_q)d_6.}
\tag{54}
$$
于是 (31) 可替换为
$$
(\xi_6,\xi_7,\xi_8,\xi_9)
=\frac{(-(2\rho^3+K_q),\,2\rho^2,\,-2\rho,\,1)}
{c_4D_a^*}.
\tag{55}
$$
两个分母分别由 (9)(20) 和 (43)–(53) 付费。
保其完整逆误差后，(32)–(34) 原样给同一真实 pfrak 的普通一次恢复。

本节不增加第二次 H 方程，也不替换同点 P/mean/RNC。
它给已有四高头付款的更短原来源、真正 Da 单位和实际 chi/j 比例；
五个高 H 残行及全部原二十八行仍完整保留。

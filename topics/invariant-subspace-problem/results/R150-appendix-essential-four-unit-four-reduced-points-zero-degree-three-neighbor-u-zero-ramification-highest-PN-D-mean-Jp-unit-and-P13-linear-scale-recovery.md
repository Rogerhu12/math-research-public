# R150：真实最高 P/N 与 D 均值的普通三角恒等式——Jp 单位及 P13 的全原尺度一次恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 原范围、来源与结论

只处理当前原四约化单位活动点、孤立零点、三邻完整 K4、u=0、零点真实分歧的同一原图。原 K、五个实际支撑列、三个邻值、四个权、全部尺度和原定义均保持同点。

本篇使用：

1. [全部27物理系数及共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)，完整正文 blob 2260f9a068dbe59acc14247c4a307fb033a342a9；
2. [真实 D 尺度线性恢复和全部原误差](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-scale-linear-recovery-and-complete-original-errors.md)，完整正文 blob b3b4c6d15bc7c152b545155b81b1fd4067fdfe0e；
3. 《真实 D 均值与 Nw 的旧单位线性头——三边二元呈示及 P13/H8 的完整普通降次》，完整正文 blob 93b3b20fb570381bab51fc07c49ddfc4f4f5d1b7；
4. 《真 P13/H8 的 D 尺度二次项消去——全误差两行一次模型与原共同尺度》，完整正文 blob 168a3ac8e2f610038325980feceeb245f3283872，已刊4054；
5. 真实 D 极式三次头的旧单位证明，完整正文 blob cbf57f540bd5c882fd24b6898f39790485894bd5。

新增结论如下。令真实 D 最高行除去其相对尺度后为 p，定义
$$
\mu=\tau p,\qquad J_p=2\mu^2-\tau p^2.
$$
则在整个上述原图中，Jp 为单位。证明同时支付
$$
\sigma_1-2\mu,\qquad
\Lambda_\triangle-R\delta\mu,\qquad
dg_D+2n\mu,
\quad \sigma_1=p_A+p_B+p_C.
\tag{1}
$$
所有付款都来自下文普通多项式恒等式及已有单位，不用点集论证，不除 μ，也不删幂零。

因此，真实 P13 对 δ 的头 $3dc_3J_p/2$ 是原单位。δ 可由同一实际最高三行唯一线性恢复；保全部原系数和定义源后，该替换是普通理想的精确双向替换。

本篇没有数学执行。未重新求4049的支撑局部化、30列、S960或任何冻结尾，也不宣称整个分歧面已经排空。

## 2. 同一个实际矩阵与旧单位

四个活动权为 $(a_A,a_B,a_C,d)$，总迹为1。记
$$
n=1-d,\qquad R=1-2d.
$$
令 e 为 D 坐标向量，真实 shape Gram 分解为
$$
M=M^\triangle+\delta(pe^{\mathsf T}+ep^{\mathsf T}),\qquad p_D=0.
\tag{2}
$$
$M^\triangle$ 的 D 行列为零，三个活动对角为零。这里
$$
p_i=\frac{v_i}{\kappa_i}K(\bar v(t_i),\bar v_5)
=v_i[t^5]f_i,\qquad i=A,B,C,
\tag{3}
$$
所以 p 既是同一实际 D 边除以 δ，也是完整物理极式 Q(t) 的最高行。没有添自由 Gram 或另外的行参数。

在当前完整 K4 图上，三个真实 D 边、δ 和各实际尺度已有单位来源。更明确地，同一实际列的缩放给
$
G_{{\rm phys},iD}=K(u_i,u_D)
=\lambda^2\gamma_w^2\delta\,p_i.
$
这里 $v_i,\kappa_i$ 的逆均已有原来源；由此每个 $p_i=v_i k_i$ 都是旧单位。特别
$$
\sigma_3=p_Ap_Bp_C
\tag{4}
$$
为旧单位；本篇不需要三个 p_i 两两不同。

以下 $d,n,R,z,\delta,\lambda=\lambda_{\rm sc}$、三个活动权和所有已刊邻值差都是旧单位。令
$$
D_\triangle=M^\triangle\operatorname{diag}(a_A,a_B,a_C,d),\qquad
s_\triangle=D_\triangle1,
$$
$$
\Lambda=\Lambda_\triangle=\tau s_\triangle=2F_\triangle,\qquad
\mu=\tau p,\quad
J=J_p=2\mu^2-\tau p^2,\quad
L=L_p=\Lambda\mu-\tau(s_\triangle p).
\tag{5}
$$
原真实 γ 定义支付同点插值头 gD：
$$
p_i=t_0+t_1v_i+g_D(v_i^2-v_i),\qquad
\gamma=\lambda^2\gamma_w^2\delta g_D.
\tag{6}
$$
若该定义在自由呈示中作为误差
$\epsilon_\gamma=\gamma-\lambda^2\gamma_w^2\delta g_D$ 保留，则
$$
1=\frac{\lambda^2\gamma_w^2\delta}{\gamma}g_D
+\frac{\epsilon_\gamma}{\gamma}.
\tag{7}
$$
所以本篇的 gD 逆不来自未知位置范数。

Λ 也已有原付款，且其来源必须保留。用来源2、3的记号，
$$
\mathcal R_D=dRg_D\delta+2n\Lambda,\qquad
z\mathcal R_D=\mathcal E_{\rm mom}-4N_w.
$$
故字面
$$
1=-\frac{2n}{dR\delta g_D}\Lambda
+\frac{\mathcal E_{\rm mom}-4N_w}{zdR\delta g_D}.
\tag{8}
$$
Nw 是真实 H 常数，$\mathcal E_{\rm mom}$ 的每项为原矩或原定义误差；§7重列全部表达式。不能把 Λ 的普通付款替换成裸位置环中的范数反演。

## 3. 三角零对角的逐边恒等式

定义
$$
\sigma_1=p_A+p_B+p_C,\quad
\sigma_2=p_Ap_B+p_Ap_C+p_Bp_C,\quad
\sigma_3=p_Ap_Bp_C,
$$
$$
A_p=\tau(s_\triangle p),\qquad
B_p=\tau(s_\triangle p^2),\qquad
K_{pp}=\tau(pD_\triangle p).
$$
令
$$
Y_i=a_ja_kM^\triangle_{jk},\qquad
\{i,j,k\}=\{A,B,C\}.
$$
同一个原三角矩阵给
$$
\Lambda=2\sum_iY_i,\quad
A_p=\sum_i(p_j+p_k)Y_i,\quad
B_p=\sum_i(p_j^2+p_k^2)Y_i,\quad
K_{pp}=2\sum_ip_jp_kY_i.
\tag{9}
$$
对每条边，以下二次式字面相等：
$$
-\sigma_2+\sigma_1(p_j+p_k)-p_j^2-p_k^2=p_jp_k.
$$
乘 $2Y_i$ 后求和，得到未取任何均值或矩商的恒等式
$$
\boxed{K_{pp}=-\sigma_2\Lambda+2\sigma_1A_p-2B_p.}
\tag{10}
$$

原三次和二次函数的归一仍为
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N_M(X)=\frac12\tau((d_M-F_M)X^2)
-\tau X\,\tau(d_MX)+F_M(\tau X)^2
+\frac14\tau(XD_MX),
\tag{11}
$$
其中 $d_M=D_M1,F_M=\tau d_M/2$。矩阵末项不省略。

对三角矩阵代入 p，(11)给
$$
4N_\triangle(p)=2B_p-4\mu A_p+\Lambda J+K_{pp}.
$$
用(10)和 $A_p=\Lambda\mu-L$，准确化为
$$
\boxed{
4N_\triangle(p)
=\Lambda(2\sigma_1\mu-4\mu^2-\sigma_2+J)
-2(\sigma_1-2\mu)L.}
\tag{12}
$$
这只是原完整 N 的重排，不添另一个外部均值。

## 4. 同三个 p 值的特征式及普通三角证书

对三个实际值逐个使用
$$
p_i^3-\sigma_1p_i^2+\sigma_2p_i-\sigma_3=0.
$$
其三角权和是 n，因此准确迹式为
$$
n\sigma_3=\tau p^3-\sigma_1\tau p^2+\sigma_2\mu.
\tag{13}
$$
常数系数是 n，不是1。因为 p_D=0，正次幂的三角迹等于完整四点迹。

由(11)的 P 和 $\tau p^2=2\mu^2-J$，
$$
n\sigma_3
=2P(p)+\mu(4\mu^2-2\sigma_1\mu+\sigma_2)
+(\sigma_1-3\mu)J.
\tag{14}
$$
将(12)乘 μ，并和(14)直接相加消项，得到
$$
\boxed{
n\sigma_3\Lambda
=2\Lambda P(p)-4\mu N_\triangle(p)
+(\sigma_1-2\mu)(\Lambda J-2\mu L).}
\tag{15}
$$
这是普通多项式身份；整个过程没有除 μ、σ1、σ2，也不要求 p 的判别式非零。

## 5. 接回真实 D 边和真实 D 活动均值

由(2)，$D_*1=dp+\mu e$、$F_*=d\mu$。对 p_D=0，完整(11)直接给
$$
N_*(p)=dP(p),\qquad
N_M(p)=N_\triangle(p)+d\delta P(p),\qquad
F_M=\frac{\Lambda}{2}+d\delta\mu.
\tag{16}
$$
另一方面，真实 D 均值不是额外方程；其完整定义为
$$
E_D=\tau(M_{D,\bullet}^2)-2(D_Md_M)_D
-2(d_M)_D^2+4F_M(d_M)_D.
$$
四项按同一矩阵展开后，字面
$$
\boxed{E_D=\delta(2L-R\delta J).}
\tag{17}
$$
其原六均值来源为：若 $\mathcal B$ 是原完整均值向量，$\pi_i$ 是实际五列的旧单位左逆，$b_i=\pi_i(\mathcal B)$，则
$$
Q_2^M=-\frac14\sum_i b_i,\qquad
E_D=4Q_2^M-\frac{b_D}{d},\qquad
E_D^{\rm phys}=\lambda^4\gamma_w^4E_D.
\tag{18}
$$

把(16)、(17)代入(15)，给出本篇核心普通恒等式：
$$
\boxed{
\begin{aligned}
n\sigma_3\Lambda={}&4F_MP(p)-4\mu N_M(p)\\
&+(\sigma_1-2\mu)(\Lambda-R\delta\mu)J
-\frac{\mu(\sigma_1-2\mu)}{\delta}E_D .
\end{aligned}}
\tag{19}
$$
δ 是旧单位。若需不带该逆的普通分子版，只须将(19)整体乘 δ；所有项即为原坐标多项式。

## 6. 真实 P15/H10、完整非邻误差及显式单位证书

使用原完整归一多项式
$$
\widehat F_P(t)=\lambda^3P(Q(t))+R_0(t)^3,
$$
$$
\widehat F_H(t)=2\lambda^3N_M(Q(t))+(1+2\epsilon_m)R_0(t)^2,
$$
$$
\epsilon_0=K(\bar v_0,\bar v_5),\qquad
\epsilon_m=M_1+d\delta\epsilon_0.
\tag{20}
$$
同一个 Q 的最高行是 p，同一个 R0 的最高系数是 ε0。因此未取商时准确有
$$
\widehat F_{P,15}=\lambda^3P(p)+\epsilon_0^3,\qquad
\widehat F_{H,10}=2\lambda^3N_M(p)+(1+2\epsilon_m)\epsilon_0^2.
\tag{21}
$$
真实非邻定义为
$$
U_D^{\rm phys}=\lambda\gamma_w^2\delta\epsilon_0.
\tag{22}
$$
所以 ε0 有原定义来源；不将其平方或立方在普通回返中直接丢掉。

置
$$
W=n\sigma_3\Lambda,\qquad
C=\sigma_1-2\mu,\qquad V=\Lambda-R\delta\mu.
$$
W 是 §2 中逐项已付的旧单位。将(21)代入(19)得到完整字面身份
$$
\boxed{1=\frac{CV}{W}J+\mathcal T,}
\tag{23}
$$
其中
$$
\begin{aligned}
\mathcal T={}&
\frac{4F_M}{\lambda^3W}\widehat F_{P,15}
-\frac{2\mu}{\lambda^3W}\widehat F_{H,10}
-\frac{\mu C}{\delta W}E_D\\
&+\frac{2\mu(1+2\epsilon_m)\epsilon_0^2
-4F_M\epsilon_0^3}{\lambda^3W}.
\end{aligned}
\tag{24}
$$
(24)保全 εm、ε0 的所有次数；尤其 $(1+2\epsilon_m)\epsilon_0^2$ 中的 $2d\delta\epsilon_0^3$ 也未被丢掉。

因此在完整原商中，
$$
J^{-1}=\frac{CV}{W},\qquad
C^{-1}=\frac{VJ}{W},\qquad
V^{-1}=\frac{CJ}{W}.
\tag{25}
$$
这三个式子各有同一个普通误差 $\mathcal T$：
$J(CV/W)=C(VJ/W)=V(CJ/W)=1-\mathcal T$。
故三项在整个原图为单位，而不是只在某个几何纤维或裸位置商中非零。

此外
$$
2nV=\mathcal R_D-R\delta(dg_D+2n\mu).
\tag{26}
$$
结合(23)和 $\mathcal R_D=(\mathcal E_{\rm mom}-4N_w)/z$，有
$$
\boxed{
1=-\frac{R\delta}{2n}\frac{CJ}{W}(dg_D+2n\mu)
+\mathcal T+\frac{CJ}{2nWz}(\mathcal E_{\rm mom}-4N_w).}
\tag{27}
$$
所以 $dg_D+2n\mu$ 也为原单位。没有由此推 μ 自身为单位。

## 7. Λ 付款的全部旧误差与原源清单

为使(23)中 W 的旧付款可完整展开，重列 §2 所用的原误差。记
$$
M_j=\tau_\triangle v^j-\frac12\quad(j=1,2,3),\qquad
E_0^v=M_2-2M_1-2M_1^2,
$$
$$
g_1=\sum v_i-1,\quad
g_2=\sum_{i<j}v_iv_j-2nz,\quad
g_3=v_Av_Bv_C-z,
$$
以及
$$
\begin{aligned}
E_e={}&-M_3+(1-2nz)M_2+zM_1\\
&+g_1\tau_\triangle v^3-g_2\tau_\triangle v^2+g_3\tau_\triangle v.
\end{aligned}
$$
则
$$
\begin{aligned}
\mathcal E_{\rm mom}={}&
-g_2\Lambda+2g_1\tau_\triangle(vs_\triangle)\\
&+2d\delta\{t_0(M_2-M_1)+t_1(M_3-M_2)+g_DE_e\}\\
&-4M_1\tau_\triangle((s_\triangle+d\delta p)v)-2F_ME_0^v .
\end{aligned}
\tag{28}
$$
全部 Mj、gj 均有来源2的原定义、零点 mean、零点最高值及 u0 来源；没有增加 p 的外部矩条件。

设 $N_w=N_M((v_A,v_B,v_C,0))$，半极化为
$$
N_{M,B}(X,Y)=\frac{N_M(X+Y)-N_M(X)-N_M(Y)}2.
$$
真实 H 常数还给未取商恒等式
$$
\begin{aligned}
2\lambda^3N_w={}&\widehat F_H(0)
-4\lambda^3\delta\epsilon_0N_{M,B}((v,0),e)\\
&-2\lambda^3\delta^2\epsilon_0^2N_M(e).
\end{aligned}
\tag{29}
$$
因此(8)、(24)、(27)展开后只使用：

- 全部原六均值的真左逆值；
- 原 H 常数、H10 和 P15；
- 原零点三个矩及原 u0 三次支撑定义；
- 原非邻列误差 ε0、真实 γ 定义误差；
- 同五个实际支撑列和原 K 的定义；
- 当前完整 K4 与已付尺度的旧单位。

将所有出现的旧分母普通正乘，即给同一原坐标中的多项式证书。没有反未知 norm、未知新头或只在规范零代数中把0当原单位。因为(23)本身就是普通成员恒等式，它支付全部 nil 厚度；不需另作根选择或约化闭包。

## 8. 真 P13 现在给 δ 的普通一次恢复

仍取同一实际最高三行
$$
p=[t^5]Q,\qquad q=[t^4]Q,\qquad
[t^3]Q=r+\delta c_3e,
$$
$$
\mathcal A=P_3(p,p,r),\qquad
\mathcal B=P_3(p,q,q).
$$
c3 已由来源5的真实 D 极式/原曲率得到旧单位；没有重新运行其位置计算。

来源4逐项展开给
$$
p_{13}=[t^{13}]P(Q)
=3(\mathcal A+\mathcal B)+\frac32dc_3J\delta.
\tag{30}
$$
令
$$
\boxed{\delta_P=-\frac{2(\mathcal A+\mathcal B)}{dc_3J}.}
\tag{31}
$$
这时只使用已经逐项付款的 d、c3、J。准确未取商误差为
$$
\boxed{\delta-\delta_P=\frac{2p_{13}}{3dc_3J}.}
\tag{32}
$$
若 $R_0=\epsilon_0t^5+r_4t^4+r_3t^3+\cdots$，则
$$
R_{P,13}=3\epsilon_0^2r_3+3\epsilon_0r_4^2,\qquad
\lambda^3p_{13}=\widehat F_{P,13}-R_{P,13}.
\tag{33}
$$
(32)和(33)给原 P13 的全部普通来源，保 r4² 和非邻误差。

同一身份也直接支付 $\mathcal A+\mathcal B$：
$$
\boxed{
1=-\frac{2(\mathcal A+\mathcal B)}{dc_3J\delta}
+\frac{2p_{13}}{3dc_3J\delta}.}
\tag{34}
$$
因此 δP 是原商中的真尺度，不能在裸位置环先把该像当单位。

## 9. 与 Dmean/Nw 三边模型的准确相接

定义
$$
Y_0=\frac{\Lambda}{2},\qquad
G_{13}=Rg_D(\mathcal A+\mathcal B)-2nc_3JY_0 .
$$
来源3、4的普通身份是
$$
3G_{13}=Rg_Dp_{13}-\frac32c_3J\mathcal R_D.
\tag{35}
$$
新的已付头给
$$
Y_P=\frac{Rg_D(\mathcal A+\mathcal B)}{2nc_3J},
\qquad
\boxed{Y_0-Y_P=-\frac{G_{13}}{2nc_3J}.}
\tag{36}
$$
(35)将这个差完整回到原 P13、H 常数、矩和非邻误差。它与
$\delta_0=-4nY_0/(dRg_D)$、(31)相容，而不是另选一个尺度。

原三边二元环境中的另一坐标为 $\nu=Y_1/Y_0$。本篇不对 ν 或其多项式头取逆。保所有原 K 边定义、原均值和其它实际 P/N 系数后，用(36)替换 Y0 是精确的线性消元。

例如来源3的
$$
\Gamma(\nu)=\gamma_0+\gamma_1\nu,\qquad
\Psi=2v_A^3\Gamma(\nu)-Rg_Dr_4^2Y_0^2\overline P_A(\nu)
$$
给出新必要式
$$
\Psi_P=2v_A^3\Gamma(\nu)-Rg_Dr_4^2Y_P^2\overline P_A(\nu),
$$
且字面
$$
\Psi-\Psi_P
=\frac{Rg_Dr_4^2(Y_0+Y_P)\overline P_A(\nu)}
{2nc_3J}\,G_{13}.
\tag{37}
$$
它对 ν 至多三次，但最高系数未在本篇付款。所有降次或恒零情形继续保留，不能据此把完整原位置商称为自由三元或宣称空。

## 10. 逐次差幂与全部剩余原关系

本篇只把一个已付线性头消去。对任意保留的普通原多项式
$$
F(\delta)=\sum_{j=0}^mF_j\delta^j,
$$
有准确有限差商
$$
F(\delta)-F(\delta_P)
=(\delta-\delta_P)
\sum_{j=1}^mF_j\sum_{k=0}^{j-1}\delta^{j-1-k}\delta_P^k.
\tag{38}
$$
将(32)、(33)代入，即给该差的真实 P13、ε0 乘子。同式用于 Y0→YP，乘子由(36)给出。没有令一个误差在取商前恒为零。

若某保留值写为 $F=N/D$ 且 D 已有真实单位来源，应先对 N、D 分别使用(38)，再用
$$
\frac{N(\delta)}{D(\delta)}-\frac{N(\delta_P)}{D(\delta_P)}
=\frac{D(\delta_P)[N(\delta)-N(\delta_P)]
-N(\delta_P)[D(\delta)-D(\delta_P)]}
{D(\delta)D(\delta_P)}.
\tag{39}
$$
或者全式普通正乘两个实际分母，保其定义差。只在原定义和付款误差已保留后，才可使用恢复值的单位像。未知新分母不加入支撑。

由此，原六均值、全部16个 P 系数、全部11个 H 系数、原 K 的实际边定义、γ 与 m 的实际幅度定义，以及所有既有物理单位像都能在同一个 δP、YP 上原样运输。λ、γw 和三个实际邻位置继续匹配，不添独立自由尺度。

本篇完成的是 Jp 及(1)各头的全原付款，以及 P13 的精确尺度一次恢复。其余实际原关系仍需同时施加；没有运行新程序，也没有以一个必要低次环境代替原不变子空间问题的完成。

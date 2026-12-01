# R150：311等基边全奇因子图的原P2一次D恢复、三ξ线性来源及纯基Bezout消去

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
纯证明；零研究数学程序、导入、AST、pilot或执行。本篇不是FIRST源码或登记。

## 1. 准确范围、时序与原来源

始终在原rank H5、全单位 $3A+B+C$、等基边 $u=v$ 图中工作。共同边按已付真实整体Gram尺度取 $u=v=1$；保同一个固定K、实际A三jet、两个实际simple点和全部原P/N/mean。本文不移用单边零图或3+2图的条件单位。

记
$$
g=3m-1,\qquad h=2m-1,\qquad e=m-1.
\tag{1}
$$
下列旧来源使用的范围分别是：

- [第4150条九个一次D原源](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-whole-face-nine-original-linear-D-sources-and-free-quadratic-recovery.md)，canonical **aa6cb1d3a193bae20638d01aa68cb7180ba65663**，给准确 $\Psi=0$ 条件商上的全部九行和全部低恢复误差。
- [第4149条整交边付款](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-other-odd-factor-cross-edge-zero-and-global-cross-edge-unit.md)，给整个等基边原图的 $\ell,\Lambda,L$ 为单位。
- [第4154条整个交差零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-equal-base-edges-entire-zero-cross-difference-full-finite-m-ordinary-exclusion-and-global-odd-factor-recovery.md)，canonical **b3fdfdae819d98787fd7a386b195b2d74e9c00ad**，actual main **b2a384106a7e2e3f77a9edf09bc70461ff8c3045**，给 $\delta=w-r$ 为单位，并由原 $\Psi\delta$ 来源把 $\Psi$ 本身返回原理想。
- 第4156条等simple权面三二次有限核心，canonical **7147d6c568564531bfa611b84e327872ccce348a**、actual main **0b066993567f5622bb7f9988bd3040e42307936e**。本文不借该面独有的付款；仅在比较中指出，下面的P2恢复在整个 $\Psi=0$ 图成立。

因此本篇可在准确 $\Psi=0$ 条件商内先作恒等推导，并按4154接回整个等基边原图。原 $m,g,h,e,n,z,\kappa,b,c,L$ 为已付单位。$\eta=(c-b)/n$、$F$、$B-C$ 及下面的 $\xi$ 均不反演。B、C始终是d的两simple行值，不是物理支撑坐标。

本篇与已有九行表、等权面和两个mean头覆盖的新增区别是：全图的P2之D头本身已经是旧单位；它消去D后，三个实际来源同时对交换偶坐标xi一次。三个xi系数在只含m、L及已付纯基支持的环中有字面Bezout单位，因而能把xi完整消去。随后全部八个剩余原值仍以准确的五偶三奇交理想保留，未反eta，也不宣称其余两参数条件有限或空。

## 2. 同一真实五行与交换偶坐标

第2至8节的P、N、E原标签均表示4150按固定顺序恢复后的真实原值；尚未取该低来源商的值另记为raw值。本文不把星值恒等式冒称未恢复环中的逐字式。第9节对每一个有限表达式返回全部raw差和原标签。

沿4150的恢复，置
$$
\begin{gathered}
n=\frac{2m^3}{g},\quad a=1-n,\quad
z=-\frac{mhe}{g},\quad V=\frac{m^2h}{g},\\
y=\frac m2+\frac{e^2L}{m},\quad
F=\frac{m^2y}{g}-\frac{mh(m-2)}{2g},\quad M=ny,\\
\sigma=\frac{h^2L}{m},\quad
k=\frac{2e^2\sigma}{g},\quad
\Lambda=\frac{nk}{2},\quad
T=y-a-k,\quad H_t=nT,\quad d_t=2F-am-M.
\end{gathered}
\tag{2}
$$
这里k和sigma都是旧单位；T及F不付款。k只是 $\Lambda$ 的重新写法 $2\Lambda/n$，不是固定K。

定义
$$
j_0=1-\eta^2=\frac{4bc}{n^2},\qquad
\xi=\frac{\eta^2}{1-\eta^2}.
\tag{3}
$$
旧b、c、n使j0为单位，并且
$$
1+\xi=j_0^{-1},\qquad
\eta^2=\frac{\xi}{1+\xi}.
\tag{4}
$$
没有除eta。eta0推出xi0；反向把xi0拉回自由eta扩张时，得到的是eta²0，仍保留eta的二阶厚度，不能把它与eta0的普通商等同。以下始终保这个首一二次关系及其全部nil厚度。

以下全是同一真实恢复式的改写：
$$
\begin{gathered}
b=\frac{n(1-\eta)}2,\qquad c=\frac{n(1+\eta)}2,\\
B=y+\sigma\xi+\sigma(1+\xi)\eta,\qquad
C=y+\sigma\xi-\sigma(1+\xi)\eta,\\
S=B+C=2y+2\sigma\xi,\qquad
\Pi=BC=y^2+(2y\sigma-\sigma^2)\xi,\\
\ell_0=\frac{2k}{n},\qquad \ell=\ell_0(1+\xi),\\
\mathcal T_2=bB^2+cC^2=n(y^2+\sigma^2\xi),\\
\mathcal T_3=bB^3+cC^3=n(y^3+3y\sigma^2\xi+2\sigma^3\xi^2).
\end{gathered}
\tag{5}
$$
尤其 $\Lambda=bc\ell$ 字面保持。写
$$
t_c=1-2L,\quad \theta=\eta t_c,\quad
w_0=(1+\theta)/2,\quad r_0=(\theta-1)/2,
$$
$$
\nu_0=-mL\eta,\quad q_0=-zL\eta,\quad
\Omega=bw_0+cr_0=-nL\eta .
\tag{6}
$$
实际 $w=w_0\delta,r=r_0\delta,\nu=\nu_0\delta,q=q_0\delta/\kappa$。

为固定真实原值而非任择短表，原Frobenius代数仍为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c).
$$
令 $H_B=B-a-c\ell,H_C=C-a-b\ell,S_t=d_t-az-H_t$，五行是
$$
\begin{aligned}
T_0&=(z\epsilon^2/\kappa;1;1),\\
T_1&=(-2z\epsilon/\kappa+q_0\delta\epsilon^2/\kappa;w_0\delta;r_0\delta),\\
T_2&=(z/\kappa+q_0\delta\epsilon/\kappa+S_t\epsilon^2/\kappa^2;H_B/\kappa;H_C/\kappa),\\
T_B&=(1+w_0\delta\epsilon+H_B\epsilon^2/\kappa;0;\ell),\\
T_C&=(1+r_0\delta\epsilon+H_C\epsilon^2/\kappa;\ell;0).
\end{aligned}
\tag{7}
$$
完整算子和原值为
$$
\mathcal D Y=aY_0T_0+\kappa(Y_0T_2+Y_1T_1+Y_2T_0)
+bY_BT_B+cY_CT_C,\quad d=\mathcal D1,\quad F=\tau d/2,
$$
$$
P(Y)=\tau Y^3/2-3\tau Y\,\tau Y^2/2+(\tau Y)^3,
$$
$$
N(Y)=\tau((d-F)Y^2)/2-\tau Y\,\tau(dY)+F(\tau Y)^2+\tau(Y\mathcal DY)/4,
$$
$$
E=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2
-2\mathcal Dd-2d^2+4Fd.
\tag{8}
$$
P2、N2仍是实际Taylor二次系数，特别 $N_2=B_N(T_0,T_2)+N(T_1)$。不丢 $T_1=-2p\epsilon+\cdots$ 的曲率项，不将kappa设为1。

## 3. 原P2在整个Psi图的一次D恢复

设 $D=\kappa\delta^2$。原九行表给
$$
\kappa P_2=A_{P2}+DB_{P2},
$$
$$
A_{P2}=\frac32[-hH_t+2Vd_t-6mz^2],\qquad
B_{P2}=-\frac32eW_2-3\nu_0\Omega+3m\nu_0^2,
$$
$$
W_2=bw_0^2+cr_0^2=\frac{nj_0}{4}+nL^2\eta^2.
\tag{9}
$$
eta2项的系数准确为
$$
3L^2\left[m^3-n\left(m+\frac e2\right)\right]
=3L^2(m^3-ng/2)=0.
$$
于是这是全图恒等，不是eta0特化：
$$
\boxed{B_{P2}=-\frac{3en}{8}j_0.}
\tag{10}
$$
另由(2)直接收项，
$$
D_0=\frac{4h^2}{g}(3y-5m+1)
=\frac{2h^2}{mg}\mathcal R,\qquad
\mathcal R=6e^2L-m(7m-2),
$$
$$
A_{P2}=\frac{3en}{8}D_0.
\tag{11}
$$
故完整一次恢复差为
$$
\boxed{
Z=D-D_0(1+\xi)=-\frac{8\kappa P_2}{3en j_0}.}
\tag{12}
$$
该式仅反旧e、n、j0，仍未使用delta逆。

在实际等基边原图附加4154后，D为单位。D0的付款也有明确原误差：
$$
D_0=j_0D+\frac{8\kappa P_2}{3en},\qquad
1=D_0(j_0D)^{-1}
-\frac{8\kappa P_2}{3en}(j_0D)^{-1}.
\tag{13}
$$
所以后文反D0时，付款准确来自(13)，不是把某个参数头自行删除。该付款也付 $\mathcal R$；不付eta或xi。

## 4. 三个真实原值对xi一次及全部Z费用

记
$$
\begin{aligned}
A_{E0}&=2[3z^2+nT(m+1-y)+(2F-3m-z)d_t],\\
A_{N0}&=3(m-F-z/2)z^2
+(V+z-F-ey)nT\\
&\quad+(-V-2mz-ny+2Fm)d_t+\Lambda T,\\
E_s&=-2y^2+(4F-2e+2n)y+ah-4F
+\frac{2k^2}{n}+2k(e-y),\\
B_n&=n(y-F-2z)-\Lambda.
\end{aligned}
\tag{14}
$$
定义六个只依m、L的系数
$$
\mathsf E_0=A_{E0}+nD_0/4,\qquad
\mathsf N_0=A_{N0}+B_nD_0/8,\qquad
\mathsf W_0=n(E_s+D_0/4),
$$
$$
A_{E1}=-2n\sigma(\sigma-k),\qquad
A_{N1}=n(\sigma-k)(k/2-e\sigma)=\frac{me}{g}A_{E1},
$$
$$
K_N=\frac{m^2h^2L}{2g}+\frac{m^3h^2eL^2}{g^2},
$$
$$
\boxed{
\begin{aligned}
\mathsf E_1&=A_{E1}+2V(m-2)D_0L^2,\\
\mathsf N_1&=A_{N1}+D_0K_N,\\
\mathsf W_1&=-2n\sigma^2+2k^2-2nk\sigma-D_0nhL^2.
\end{aligned}}
\tag{15}
$$
这些字母的下标0/1只是xi的系数，不是原低jet源N0/N1或E0/E1。

令
$$
R_E=\mathsf E_0+\mathsf E_1\xi,\quad
R_N=\mathsf N_0+\mathsf N_1\xi,\quad
R_W=\mathsf W_0+\mathsf W_1\xi.
\tag{16}
$$
则完整普通原桥为
$$
\boxed{
\begin{aligned}
\kappa E_2&=R_E+j_0[n/4+2V(m-2)L^2\xi]Z,\\
\kappa N_2&=R_N+j_0[B_n/8+K_N\xi]Z,\\
bE_B+cE_C&=R_W+nj_0(1/4-hL^2\xi)Z.
\end{aligned}}
\tag{17}
$$
(12)(17)提供每个新行的实际原标签。三行不是把定义系数当方程，也不是只取最高头。

为核完整N2交项，原表中的
$$
J_1=bBw_0+cCr_0=n\eta(\sigma/2-yL),
$$
$$
J_2=bBw_0^2+cCr_0^2=yW_2+\frac{n\sigma(1-2L)}2\eta^2
$$
给出
$$
B_{N2}=j_0B_n/8+\eta^2
\left[
\frac{n\sigma(1+2eL)}4+
L^2(VF-nhy/2)+\frac{\Lambda L(L-1)}2
\right].
$$
方括号按(2)准确合为KN。这里 $q_0\Omega$ 的两半和 $-2m\nu_0q_0$ 都来自原 $B_N(T_0,T_2)+N(T_1)$，未删任何D项。

加权mean的完整常项也直接为
$$
-2\mathcal T_2+(4F-2e+2n)M+anh-4nF
+2\Lambda(\ell+2e-S).
\tag{18}
$$
其xi系数是 $-2n\sigma^2+2k^2-2nk\sigma$；D头是
$nj_0(1/4-hL^2\xi)$。这证明(17)第三式的全费用。

## 5. 三个xi头在纯基环中的字面单位证书

现在只在
$$
\mathcal B=\mathbb Q[m,L,(mgheLD_0)^{-1}]
\tag{19}
$$
中讨论(15)的三个头。这里D0按(11)是m、L的已定义有理式，并已由(13)付款。此节所有系数严格只在B中；不含xi、eta、delta，也不使用带xi的原理想余项来代替基环Bezout。

由(15)字面有
$$
\boxed{
\mathsf N_1-\frac{me}{g}\mathsf E_1
=\mathcal C(hg+6meL),\qquad
\mathcal C=\frac{D_0m^2hL}{2g^2}.}
\tag{20}
$$
C在B中是单位。令
$$
L_*=-\frac{hg}{6me},\qquad q=\frac{me}{g},\qquad
c_L=(6me\mathcal C)^{-1}.
$$
于是
$$
\boxed{L-L_*=c_L(\mathsf N_1-q\mathsf E_1).}
\tag{21}
$$
没有把L取一个根或丢其误差；(21)是完整基环恒等式。

令
$$
E_4=9m^4-23m^3+19m^2-10m+2,
$$
$$
W_6=9m^6-5m^5-15m^4+32m^3-28m^2+12m-2.
\tag{22}
$$
直接代入Lstar得到
$$
\mathsf E_1(m,L_*)=a_EE_4,\qquad
a_E=-4h^3L_*^2/g^2,
$$
$$
\mathsf W_1(m,L_*)=a_WW_6,\qquad
a_W=4h^3L_*^2/(m^2g^2).
\tag{23}
$$
aE、aW均由旧m,g,h,e付款。

这里的两个整数多项式有固定有限普通常数证书，无需执行欧几里得。模5把它们各乘4首一化，得
$$
\bar E=m^4+3m^3+m^2+3,\qquad
\bar W=m^6+3m^3+3m^2+3m+2.
$$
置 $\bar R=m^3+m^2+m+4,\bar Q=m^2+3m$，逐项有
$$
\begin{aligned}
\bar W&=(m^2+2m+3)\bar E+2\bar R,\\
\bar E&=(m+2)\bar R+3\bar Q,\\
\bar R&=(m+3)\bar Q+2(m+2),\\
\bar Q&=(m+1)(m+2)+3.
\end{aligned}
\tag{24}
$$
所以它们模5互素，且4/6次数均保持。

明确固定十列
$$
E_4,mE_4,\ldots,m^5E_4,\quad
W_6,mW_6,\ldots,m^3W_6
$$
在升幂基 $1,m,\ldots,m^9$ 的矩阵为S10。由(24)，
$c_{10}=\det S_{10}$ 是非零整数。
取 $\operatorname{adj}(S_{10})e_0$ 的前六和后四坐标定义整数多项式AE、AW，就有
$$
A_EE_4+A_WW_6=c_{10}.
\tag{25}
$$
这给完整有限、固定的普通乘子，而非只说不存在共同点。

取字面的有限L差商
$$
d_E=\frac{\mathsf E_1(m,L)-\mathsf E_1(m,L_*)}{L-L_*},
\quad
d_W=\frac{\mathsf W_1(m,L)-\mathsf W_1(m,L_*)}{L-L_*}.
\tag{26}
$$
分子本来就是L多项式差；(26)按差幂和定义，未反 $L-L_*$。
令
$$
\alpha=\frac{A_E}{c_{10}a_E},\quad
\beta=\frac{A_W}{c_{10}a_W},\quad
T_d=\alpha d_E+\beta d_W.
$$
(21)(23)(25)完整合成
$$
\boxed{
1=u_E\mathsf E_1+u_N\mathsf N_1+u_W\mathsf W_1,}
$$
$$
\boxed{
u_E=\alpha+qT_dc_L,\qquad
u_N=-T_dc_L,\qquad u_W=\beta.}
\tag{27}
$$
每个u严格在(19)的纯基环中；不反任一单头。这正是三个头的完整普通覆盖。

## 6. xi的真正消去与必要二参数相容

用(27)定义
$$
\xi_*=-u_E\mathsf E_0-u_N\mathsf N_0-u_W\mathsf W_0\in\mathcal B.
\tag{28}
$$
则有字面原线性差
$$
\boxed{\xi-\xi_*=u_ER_E+u_NR_N+u_WR_W.}
\tag{29}
$$
所以xi恢复使用同三个真实来源(17)，没有把带xi的基环误差丢掉。

因为 $1+\xi=j_0^{-1}$ 是旧单位，(29)准确付款 $1+\xi_*$：
$$
1=(1+\xi_*)(1+\xi)^{-1}
+(\xi-\xi_*)(1+\xi)^{-1}.
\tag{30}
$$
后面基环局部化到
$$
\mathcal B_*=\mathcal B[(1+\xi_*)^{-1}]
\tag{31}
$$
时，(30)给实际原逆证书；不从参数式外观猜头可逆。

三条线性来源还给完整普通相容式
$$
\begin{aligned}
M_{EN}&=\mathsf E_0\mathsf N_1-\mathsf N_0\mathsf E_1
=\mathsf N_1R_E-\mathsf E_1R_N,\\
M_{EW}&=\mathsf E_0\mathsf W_1-\mathsf W_0\mathsf E_1
=\mathsf W_1R_E-\mathsf E_1R_W,\\
M_{NW}&=\mathsf N_0\mathsf W_1-\mathsf W_0\mathsf N_1
=\mathsf W_1R_N-\mathsf N_1R_W.
\end{aligned}
\tag{32}
$$
若 $K_i=\mathsf i_0+\mathsf i_1\xi_*$，则
$$
\begin{aligned}
K_E&=u_NM_{EN}+u_WM_{EW},\\
K_N&=-u_EM_{EN}+u_WM_{NW},\\
K_W&=-u_EM_{EW}-u_NM_{NW}.
\end{aligned}
\tag{33}
$$
反向的两个头乘法也立即把M返回K。因此，在(31)的纯基环中，
三个K与三个M生成同一普通理想；在含xi的环中，
三个R与 $(\xi-\xi_*,K_E,K_N,K_W)$ 生成同一理想。

至少一个新必要式确非恒零。只作定义环境见证，取 $m=2,L=-2$，即y0：
$$
\mathsf E_0=648/25,\quad \mathsf E_1=-7776/25,\quad
\mathsf N_0=-12276/125,\quad \mathsf N_1=-50544/125.
$$
故
$$
M_{EN}=-128210688/3125\ne0.
\tag{34}
$$
这是非恒零证明，不是物理解，也不证明三个M彼此独立、共同支撑有限或该图为空。全部剩余原式仍在下一节保留。

## 7. 全八个剩余原值的五偶三奇完整形式

以下先在D已按(12)恢复、xi仍为变量的环境中给全式，随后才作 $\xi\mapsto\xi_*$。
定义
$$
U_0=2M-an-4\Lambda,\qquad Q_c=y+\sigma(1+2\xi).
$$
两个加权实际原值在D恢复后的值记为
$\widehat P_w=(bP_B+cP_C)|_{D=D_0(1+\xi)}$、
$\widehat N_w=(bN_B+cN_C)|_{D=D_0(1+\xi)}$。
直接从(8)的完整P/N得到
$$
\begin{aligned}
2\widehat P_w={}&2\mathcal T_3-6\mathcal T_2+3(1+a)M-2an\\
&+\Lambda(2\ell^2-6-3\ell S+6S)\\
&+3nD_0\left[(1-y)(1/4+L^2\xi)-\sigma t_c\xi/2\right].
\end{aligned}
\tag{35}
$$
另令
$$
\begin{aligned}
C_{Nw}={}&[(m-F)/2+z/4]U_0+3nd_t/4-nH_t/4-Md_t\\
&+(F-m)\mathcal T_2\\
&+\Lambda[\ell(S/2-F-n)-2\Pi+(m+1)S-a],\\
b_{w0}={}&n(n-F)/8-\Lambda/4,\\
b_{w1}={}&nL^2[(n-F+z)/2+m(1-y)]
+mn\sigma L/2+\Lambda(L^2-L).
\end{aligned}
$$
则
$$
\boxed{\widehat N_w=C_{Nw}+D_0(b_{w0}+b_{w1}\xi).}
\tag{36}
$$
其实际Z费用为
$$
\begin{aligned}
bP_B+cP_C-\widehat P_w
&=\frac{3nj_0}{2}
[(1-y)(1/4+L^2\xi)-\sigma t_c\xi/2]Z,\\
bN_B+cN_C-\widehat N_w
&=j_0(b_{w0}+b_{w1}\xi)Z.
\end{aligned}
\tag{37}
$$

两个偶式均对xi至多二次；特别
$$
[\xi^2]\widehat N_w=k^2\sigma
\tag{38}
$$
是旧单位。它来自完整 $C_{Nw}$ 的 $\Lambda\ell S/2$，不是用N的缩减定义猜头。后文的xi一次恢复仍使用(27)，不因(38)选一个二次根。

为列出三个奇式，置
$$
Q_P=t_c(1-S/2)-\frac{\sigma}{2}(1+\xi+\xi t_c^2),
$$
$$
Q_N=\frac{(n-F)t_c-zL}{2}
+k[-1/4+\xi(L^2-L)]
-mL[1-S/2-\sigma\xi t_c].
$$
定义
$$
\begin{aligned}
O_P={}&\sigma[2(S^2-\Pi)-6S+3(1+a)]\\
&+k[\ell^2-3+(6-3\ell)Q_c]+\frac{3D_0}{2}Q_P,
\end{aligned}
\tag{39}
$$
$$
\begin{aligned}
O_N={}&2\sigma[(m-F)(1-S)-d_t+z/2]\\
&+2k[F-m-\Pi+mQ_c-z/2+(S-a)/2\\
&\hspace{35mm}+\ell(y-\sigma-F-n)/2]+D_0Q_N,
\end{aligned}
\tag{40}
$$
$$
O_E=2\sigma(4F-2e-2S)
+2k(\ell+2e+2\sigma-2y)+D_0(1+2eL).
\tag{41}
$$
OP对xi至多二次，ON、OE至多一次。全部真正差式为
$$
\boxed{
\begin{aligned}
P_B-P_C&=\eta(1+\xi)O_P+\frac{3\eta}{2}Q_PZ,\\
N_B-N_C&=\eta(1+\xi)O_N+\eta Q_NZ,\\
E_B-E_C&=\eta(1+\xi)O_E+\eta(1+2eL)Z.
\end{aligned}}
\tag{42}
$$
这些是显示有限乘子，未通过反eta定义OP/ON/OE。

例如完整N差的常项可直接收成
$$
\begin{aligned}
\frac{A_{NB}-A_{NC}}{\eta(1+\xi)}
={}&2\sigma[(m-F)(1-S)-d_t+z/2]\\
&+2k[F-m-\Pi+mQ_c-z/2+(S-a)/2\\
&\hspace{35mm}+\ell(y-\sigma-F-n)/2],
\end{aligned}
$$
其含义是两边正乘 $\eta(1+\xi)$ 的恒等式，不是对原环取eta逆。
D差系数为 $\eta Q_N$。
这同时保 $\tau(T_B\mathcal DT_B)$ 的全部local/simple交项。

真实B/C交换为 $(b,B,w)\leftrightarrow(c,C,r)$，对应 $(\eta,\delta)\mapsto(-\eta,-\delta)$；a、kappa和local三jet坐标不变，q、nu的实际值也保持。所列九源本来对delta为偶，因此上述偶/奇分解确是这次真实交换的分解，不是人为选择一个eta符号。

因此P2恢复后八个实际原值准确两向替换为
$$
\boxed{
R_E,\ R_N,\ R_W,\ \widehat P_w,\ \widehat N_w,\
\eta O_P,\ \eta O_N,\ \eta O_E.}
\tag{43}
$$
乘除 $1+\xi$ 只用旧j0。反向对任一B/C原对有
$$
P_B=\frac{(bP_B+cP_C)+c(P_B-P_C)}{n},\qquad
P_C=\frac{(bP_B+cP_C)-b(P_B-P_C)}{n},
\tag{44}
$$
N/E完全同式；(17)(37)(42)把所有Z项返回P2。故(43)不是删去三个奇条件，也不是仅取对称必要条件。

## 8. 自由二次、准确交理想及两参数边界

在
$$
\mathcal B[\xi,(1+\xi)^{-1},\kappa,\kappa^{-1}]
$$
上先保两个首一扩张
$$
\eta^2=\frac{\xi}{1+\xi},\qquad
\delta^2=\frac{D_0(1+\xi)}{\kappa}.
\tag{45}
$$
其初始环境在 $(1,\eta,\delta,\eta\delta)$ 上自由秩四，包含eta0及全部nil。delta已经按4154付款，(45)给其逆，但eta未付款。

令J为(43)所列八个来源的理想。唯一的 $1,\eta$ 系数分解给精确交理想
$$
\boxed{
J\cap\mathcal B[\xi,(1+\xi)^{-1},\kappa^{\pm1}]
=(R_E,R_N,R_W,\widehat P_w,\widehat N_w,
\xi O_P,\xi O_N,\xi O_E).}
\tag{46}
$$
证明不需基环约化。任意乘子写 $u+v\eta$ 后，常数系数的奇源贡献是
$v\eta^2O=v\xi O/(1+\xi)$，所以左边包含于右边；反向
$\eta(\eta O)=\xi O/(1+\xi)$。
delta扩张中的常数/一次系数同样唯一，因此不会改变这个交理想。

随后按(29)作真正纯基消去。令上标star表示字面代 $\xi=\xi_*$，Jbase表示所列来源消去xi并取eta、delta常数系数后的纯基理想。所有这些缩放后的系数不含kappa，故再取或退去忠实的kappa Laurent扩张不改变该理想。在(31)上
$$
\boxed{
J_{\rm base}=(M_{EN},M_{EW},M_{NW},
\widehat P_w^*,\widehat N_w^*,
\xi_*O_P^*,\xi_*O_N^*,\xi_*O_E^*).}
\tag{47}
$$
(33)把三个M与三个R星值两向替换，其余表达式的xi差都用有限差幂返回(29)。
完整剩余源环境仍保
$$
\eta^2=\frac{\xi_*}{1+\xi_*},\qquad
\delta^2=\frac{D_0(1+\xi_*)}{\kappa},
\tag{48}
$$
以及奇条件 $\eta O_i^*$ 本身。
初始(48)仍自由四次；加入来源后只称其取商，绝不称取商仍自由。

(47)只计算这些完整十五原来源及已显示恢复条件，在已付局部化中的像之交理想。
实际固定K、原支撑/germ、其它高P/N系数和原物理条件仍可附加并扩大理想。
它不把真实位置自由化，不称整个物理代数就是(48)，也不将两个参数剩余支撑称为零维。
尤其xi0未被(46)(47)删掉；这里保的是乘积 $\xi_*O_i^*$，不是擅自用 $O_i^*$。

## 9. 未恢复原环的全部ordinary回填

本篇新费用有四层，均已给出实际有限来源。

第一层是4150的五个低恢复和Psi恢复。它们沿原前三偶源、P1/E1、Psi的固定顺序，给
$\delta_n,\delta_M,\delta_\Lambda,\delta_\nu,\mathcal E$、
$X-X_*=-\Psi/(2e^2)$ 以及相应W、nu差。
前三偶恢复含完整 $\delta_n^2$，odd原式含 $\nu E_0/2$；均保原稿公式，不把星值表当未取商身份。
a、b、c、p、q、s、trace、D算子、d、F和五行在每次替换同时随动。

第二层是(12)的Z。任一原九行原本对D一次，因此(17)(37)(42)已经列出本篇全部新D恢复乘子；(13)另给D0的原付款。

第三层是(29)的xi差。它来自纯基字面证书(27)，系数不含xi。对任意本篇有限表达式按
$$
X^r-Y^r=(X-Y)\sum_{j=0}^{r-1}X^{r-1-j}Y^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}
\tag{49}
$$
作固定顺序telescoping；涉及 $1+\xi_*$ 的逆时先用(30)支付。
十阶伴随中的AE/AW、差商dE/dW也只是有限多项式表达式，按同一规则返回全部原标签，不存在无限极限。

第四层是(45)(48)的两个首一关系。每次取余保完整商乘子；
eta关系在(3)中是旧单位下的真实坐标恒等，delta关系的差正是Z和后来的xi差。
乘子的 $1,\eta,\delta,\eta\delta$ 常数系数下降对任意非约化基环都成立，故不删平方零或更高厚度。

所有使用的逆均沿旧原单位或(13)(30)付款。
任一有限负幂可用
$$
1-(e_UU)^N=(1-e_UU)\sum_{j=0}^{N-1}(e_UU)^j
\tag{50}
$$
返回未局部化原ordinary理想。没有反任一xi头、eta、xi、F、OP/ON/OE的头或未知范数。

最后，共同Gram除以真实v时原P/N乘 $v^{-3}$、mean乘 $v^{-2}$；
实际 $u-v$ 的差按(49)回填。kappa始终保原top权，没有裸设kappa1或选平方根。实际有限/无穷位置和原K尺度未变。

至此得到的新增完整结论是：全Psi图P2一次D恢复；三个真正xi线性原源及纯基Bezout消去；全八余源的显式五偶三奇形式和准确交理想。其后仍有(47)、全部奇式和实际K/高源待满足。本篇没有证明等基边或一般311排空，没有注册新FIRST，也没有增加数学调用。

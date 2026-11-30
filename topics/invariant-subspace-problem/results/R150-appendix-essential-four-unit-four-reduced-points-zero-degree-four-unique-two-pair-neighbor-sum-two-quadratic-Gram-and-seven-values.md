# R150：唯一 2+2 四邻值总和二整面的真二次 Gram 约束与七个两参数原值

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明；仅文本读写及身份哈希，没有数学程序、导入、AST、预试或执行。

## 1. 准确原范围与新增闭面

原图为 essential-four、rank H=4、四个约化活动点和一个孤立零点，孤立零点有四条非零邻边，m 非零，活动权只有一个 2+2 半权分拆。沿用

$$
a+b=c+d_{\rm wt}=\frac12,\qquad
A=ab,\quad B=cd_{\rm wt},\quad h=b-a,\quad k=d_{\rm wt}-c.
\tag{1}
$$

四权、A、B、A−B、h、k 及下文的 g、M、T_N 均依既刊原付款使用。完整同块零差排除已经支付 Xi 与 Y0；不使用仅在等内边 U0 分量成立的旧 3830 单位。

基本来源是：

- [完整两同块零差普通排除](R150-appendix-essential-four-unit-four-unique-two-pair-entire-two-within-block-zero-differences-ordinary-exclusion.md)，blob 0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b；
- [全非零差 H 线性恢复与七个三参数原值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-nonzero-differences-original-H-linear-recovery-and-seven-three-parameter-values.md)，现正文 blob 3d5abba20337ae9128e0a995d44d42207e92c39e；
- [一般 weighted trace 与倒数二次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)；
- [原 conic 的完整两图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-original-conic-two-chart-rational-model.md)。

本篇新增的准确原闭面为

$$
\mathcal T_{\rm phys}:=U_A+U_B+U_C+U_D-4m=0.
\tag{2}
$$

这里 U_i 是同一孤立零点的实际四邻值，m 是实际加权均值。本文不将(2)当作原全图恒等式。它与原三邻 u0 图、已执行并冻结的 K0 PID 输入不相同。

取原尺度

$$
g=\frac{A G^{\rm phys}_{AB}-B G^{\rm phys}_{CD}}2,\qquad
\widehat G=G^{\rm phys}/g,\qquad
u_i=U_i/g,\qquad M=m/g.
$$

暂添独立 M 时保 J0=τu−M；令

$$
v_i=\frac{u_i}{2M},\qquad
\mathcal T=\sum_i u_i-4M=\mathcal T_{\rm phys}/g.
\tag{3}
$$

本篇证明三项新结论：

1. 在整面(2)上，原零点 P/N/第二矩给出一个明确的二次 Gram 必要式；不反它的任意新头；
2. 两块真实 H 奇差以已付系数 T_N 线性恢复同一零点坐标，并将该面准确呈示为七个两参数原值及同一立方尺度；
3. 二次 Gram 必要式在已刊完整 mean/trace 参数曲面上非恒零。因此它给一个真正的曲线约束；不宣称该面为空、整个物理位置空间有限，或原 ISP 完成。

## 2. 同一个原 P/N 与全部定义误差

记 τZ=Σ_i a_i Z_i、Dop=widehat G diag(a_i)、dvec=Dop 1、f=τdvec/2。使用完整原型

$$
P(Z)=\frac{\tau Z^3}{2}
-\frac{3\,\tau Z\,\tau Z^2}{2}+(\tau Z)^3,
$$

$$
N(Z)=\frac{\tau[(dvec-f)Z^2]}2
-\tau Z\,\tau(dvec Z)+f(\tau Z)^2+\frac{\tau(ZDop Z)}4.
\tag{4}
$$

真实节点为

$$
p_i=P(\widehat G_{i\bullet}),\qquad
n_i=N(\widehat G_{i\bullet}),\qquad T_N=\tau n_i.
$$

全部原值定义为

$$
H_i=n_i+Mu_i^2,\qquad C_i=p_i+u_i^3,
$$

$$
E_w=\tau u^2-2M^2,\quad
P_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3,\quad
N_w=N(u).
\tag{5}
$$

保留

$$
q_M=M^3+\frac{T_N}{2}=\frac{\tau H-ME_w}{2},
$$

$$
E_{\rm tr}=\tau p_i-2T_N
=\tau C-2\tau H-2P_w-ME_w.
\tag{6}
$$

它们都来自原值，没有添加外部均值。下文的 mean/trace 参数基环已施完整四 mean 与 Etr，其普通原乘子沿既刊来源保留。

令

$$
\mathcal H_i=n_i-2T_Nv_i^2,\quad
\mathcal C_i=p_i-4T_Nv_i^3.
$$

未取 qM 商仍有

$$
H_i=\mathcal H_i+4q_Mv_i^2,\qquad
C_i=\mathcal C_i+8q_Mv_i^3,
$$

$$
C_i-2v_iH_i=p_i-2v_in_i.
\tag{7}
$$

同时

$$
P(v)=\frac{P_w+J_0\mathcal J_P}{8M^3},\qquad
\mathcal J_P=(\tau u)^2+M\tau u+M^2-\frac32\tau u^2.
\tag{8}
$$

T_N 的使用属于已付原局部化；其未商普通付款也可直接由
\(-T_N/(2M^3)=1-q_M/M^3\) 读出。

## 3. 原总和闭面与 μ 的完整一次恢复

使用四个真实基

$$
1=(1,1,1,1),\quad q=(1,1,-1,-1),\quad
e_A=(b,-a,0,0),\quad e_B=(0,0,d_{\rm wt},-c)
$$

写

$$
v=\lambda_0\,1+\mu q+\xi e_A+y e_B,\qquad
\epsilon_\lambda=\lambda_0-\frac12=\frac{J_0}{2M}.
$$

置

$$
\omega=ky,\quad r=\frac{h\xi}{ky},\qquad
c_A=\frac A{h^2},\quad c_B=\frac B{k^2},\quad \epsilon_r=r+1.
\tag{9}
$$

ω、r 已由全同块差付款。由各基四个坐标的普通和，字面得到

$$
\boxed{\mathcal T=4J_0+2M\omega\epsilon_r.}
\tag{10}
$$

所以 \((J_0,\mathcal T)=(J_0,\epsilon_r)\)，转换系数仅为旧单位。这里没有取根理想；r+1 的全部厚度都保。

设

$$
E=c_A-c_B=\frac{A-B}{4h^2k^2}\in R^\times.
\tag{11}
$$

完整 P 给

$$
4P(v)=\omega^2 L_P,\qquad
L_P=3(c_Ar^2-c_B)\mu+\omega(c_Ar^3+c_B).
$$

定义

$$
\epsilon_\mu=\mu-\frac{\omega}{3},\quad
B_P=3(r-1)\mu+\omega(r^2-r+1).
$$

则完整未商恒等式为

$$
\boxed{3E\epsilon_\mu=L_P-c_A\epsilon_r B_P,\qquad
L_P=\frac{P_w+J_0\mathcal J_P}{2M^3\omega^2}.}
\tag{12}
$$

只使用 E、M、ω 的原单位；没有反 r±1 或其它新头。

## 4. 原第二矩与整二次厚度

置

$$
J_*=4+18(c_A+c_B),\qquad q_*=J_*\omega^2-9.
\tag{13}
$$

原完整第二矩先给

$$
Q_0:=\mu^2+\frac{\omega^2(c_Ar^2+c_B)}2-\frac14
=\frac{E_w}{4M^2}-\epsilon_\lambda\left(\lambda_0+\frac12\right).
$$

因此

$$
\boxed{
q_*=36Q_0-36\epsilon_\mu\left(\mu+\frac{\omega}{3}\right)
-18c_A\omega^2\epsilon_r(r-1).
}
\tag{14}
$$

这是普通源恒等式，故 J* 在本原闭面商中被 q* 支付为单位：

$$
J_*\frac{\omega^2}{9}=1+\frac{q_*}{9}.
\tag{15}
$$

以下不依赖在裸参数环先倒 J*。两根、重根及与其它原条件的全部非约化交均由 q* 本身保留。

## 5. 完整 N 的新两个低系数

令

$$
v^\circ=\frac12\,1+\frac{\omega}{3}q-\frac{\omega}{h}e_A
+\frac{\omega}{k}e_B.
\tag{16}
$$

写原归一 Gram 的块坐标为

$$
\widehat G_{AB}=(t+1)/A,\quad
\widehat G_{CD}=(t-1)/B,
$$

$$
\widehat G_{\rm cross}
=\mathcal P+\mathcal Qe_A+\mathcal Re_B+16z_Ge_Ae_B,\qquad
H_G=hkz_G.
\tag{17}
$$

这些是原 G 的实际坐标，保持同一 g。完整(4)在四基中的矩阵为

$$
\begin{pmatrix}
0&1&a_N&b_N\\
1&2t&c_N&d_N\\
a_N&c_N&e_N&f_N\\
b_N&d_N&f_N&g_N
\end{pmatrix},
$$

$$
\begin{aligned}
a_N&=(t+1)h/4+A\mathcal Q/16,&
b_N&=(t-1)k/4+B\mathcal R/16,\\
c_N&=a_N+(t+1)h/2,&
d_N&=-b_N-(t-1)k/2,\\
e_N&=A(\mathcal P+8)/16+2ha_N,&
g_N&=B(\mathcal P-8)/16+2kb_N,\\
f_N&=ABz_G.
\end{aligned}
\tag{18}
$$

(18)可从(4)、τeA=τeB=0、τeA²=A/2、τeB²=B/2 直接逐项展开；它是同一实际 Gram 的完整二次型。

代(16)得

$$
\boxed{N(v^\circ)=\omega L_*+\omega^2Q_*,}
\tag{19}
$$

$$
\boxed{L_*=-\frac16+
\frac{B\mathcal R/k-A\mathcal Q/h}{16},}
$$

$$
\boxed{
Q_*=\frac{2t}{9}
+\frac{A\mathcal Q/h+B\mathcal R/k}{12}
+\frac{\mathcal P(c_A+c_B)}{16}
+\frac{c_A-c_B}{2}-2c_Ac_BH_G.
}
\tag{20}
$$

核对 Q* 的收项如下：原矩阵的 t 项与 cN/dN 项先给
\(-4t/9-\frac23(a_N/h+b_N/k)\)；eN/gN 再给
\(2(a_N/h+b_N/k)+\mathcal P(c_A+c_B)/16+(c_A-c_B)/2\)。
使用 \(a_N/h+b_N/k=t/2+(A\mathcal Q/h+B\mathcal R/k)/16\)，即得(20)。

令 \(B_N(X,Y)=[N(X+Y)-N(X)-N(Y)]/2\)。原定义差

$$
v-v^\circ=\epsilon_\lambda1+\epsilon_\mu q+
\frac{\omega\epsilon_r}{h}e_A
$$

给完整普通误差

$$
\mathcal E_N=
\epsilon_\lambda B_N(1,v+v^\circ)
+\epsilon_\mu B_N(q,v+v^\circ)
+\frac{\omega\epsilon_r}{h}B_N(e_A,v+v^\circ),
$$

$$
\boxed{L_*+\omega Q_*=\frac{N_w}{4M^2\omega}
-\frac{\mathcal E_N}{\omega}.}
\tag{21}
$$

这里 N 的半极化次数与系数均保；没有将原 N_w 换成一个不带定义误差的代理值。

## 6. 新二次 Gram 普通必要式

由(13)及(21)，字面恒等式

$$
\boxed{
J_*L_*^2-9Q_*^2
=J_*(L_*-\omega Q_*)(L_*+\omega Q_*)+Q_*^2q_*
}
\tag{22}
$$

把左端普通送回
\((\mathcal T,J_0,P_w,E_w,N_w)\)；所有乘子由(10)、(12)、(14)、(21)明确给出。没有倒 L*、Q* 或 J* 的未知裸参数分子。

可完全避免这一式的有理记号。定义

$$
\begin{aligned}
\mathscr L={}&-8hk+3(hB\mathcal R-kA\mathcal Q),\\
\mathscr Q={}&32t h^2k^2
+12A\mathcal Q\,hk^2+12B\mathcal R\,h^2k\\
&+9\mathcal P(Ak^2+Bh^2)+72(Ak^2-Bh^2)-288ABH_G,\\
\mathscr J={}&4h^2k^2+18(Ak^2+Bh^2).
\end{aligned}
\tag{23}
$$

则

$$
L_*=\frac{\mathscr L}{48hk},\qquad
Q_*=\frac{\mathscr Q}{144h^2k^2},\qquad
J_*=\frac{\mathscr J}{h^2k^2},
$$

$$
\boxed{
\mathscr T_N:=\mathscr J\mathscr L^2-\mathscr Q^2
=2304h^4k^4(J_*L_*^2-9Q_*^2).
}
\tag{24}
$$

(24)是旧单位正乘，故为原普通必要式。\(\mathscr L,\mathscr Q\)对归一 Gram 坐标一次；g·mathscrL 与 g·mathscrQ 对实际 G 及其实际线性尺度 g 一次。所以 \(g^2\mathscr T_N\) 是真实 Gram 的二次条件，具有上述完整原源。

## 7. 非恒零的完整 mean/trace 见证

这里仅做纸面有理代入，未运行任何数学程序，也不称该见证满足全部节点。

取完整原 mean/trace 参数曲面上的点

$$
(D,t,\rho)=(-1,2,1/2),\qquad \eta=t^2-D=5.
\tag{25}
$$

原 conic

$$
D\rho^2-2t\rho+1+\eta D^2/4=0
$$

的四项为 \(-1/4,-2,1,5/4\)，总和零。令 L=t²−1=3、X=1/A、Y=1/B。已刊真实恢复给

$$
X=8/3,\quad Y=16/3,\quad
r_G=X+Y-32=-24,\quad d_G=Y-X=8/3,\quad H_G=-10/3,
$$

$$
A=3/8,\quad B=3/16,\quad h^2=-5/4,\quad k^2=-1/2.
\tag{26}
$$

剩余原 mean 为

$$
8D^2+L(t^2+\eta)r_G-32tLH_G=8-648+640=0.
$$

倒数模型的 q=64/3，线性 trace 差
\(d_G-D^2q/(4t)\) 为零，完整 Qq 的三项为 \(1024,-8192/9,-1024/9\)，亦和零。

原块恢复中的 \(\ell_G=(t^2+\eta)/D=-9\)、\(j_G=2t/D=-4\)，因此

$$
\mathcal P=4,\qquad \mathcal Q/h=-32/3,\qquad
\mathcal R/k=-32.
\tag{27}
$$

所有列出的 mean/trace 旧分母在此非零；h、k 的全部两个平方根由 H_G=hkz_G 同点保留，不选权嵌入。两个权判别式、A−B、D、D−2、t、L、η、rho、F_c=D³−4 都非零。

由(20)和(26)–(27)逐项得

$$
c_A=-3/10,\quad c_B=-3/8,\quad
J_*=-163/20,\quad L_*=-7/24,\quad Q_*=331/1440,
$$

$$
\boxed{J_*L_*^2-9Q_*^2=-89767/76800\ne0,}
$$

$$
\boxed{\mathscr T_N=-269301/256\ne0.}
\tag{28}
$$

若需要核原 T_N 旧支撑，完整已刊 N-trace 公式（正文 blob a8cecef26631ed85299e03c104ac014e9e7c7ab7，(3)–(4)）给
\(A_4=-30,B_3=45,\Psi_N=15/2,T_N=-60\)，也非零。

因此(24)在 mean/trace 参数曲面上不是零有理函数。两完整 conic 图是同一非退化 conic 的有理开图；在 F_c 单位范围，齐次 conic 的行列式为 \(-F_c^2/16\)，故其泛曲线不可约。两图的共同有理函数非零，清全部旧分母后便给非零必要曲线。

该维数陈述只关于已刊两个 mean 参数。没有把任意自由 Gram 当成真实固定 K，也没有从这个见证推任何物理点存在。

## 8. 两个真 H 奇差恢复共同坐标

记

$$
n_{0A}=(n_A+n_B)/2,\quad n_{0B}=(n_C+n_D)/2,
$$

$$
n_{1A}=(n_A-n_B)/(2h),\quad n_{1B}=(n_C-n_D)/(2k),
$$

$$
\Sigma_N=h^2n_{1A}+k^2n_{1B},\qquad
\Delta_N=k^2n_{1B}-h^2n_{1A}.
\tag{29}
$$

在(16)的同一点，四个坐标为

$$
v_A^\circ=\frac12+\omega\left(-\frac16-\frac1{4h}\right),\quad
v_B^\circ=\frac12+\omega\left(-\frac16+\frac1{4h}\right),
$$

$$
v_C^\circ=\frac12+\omega\left(\frac16+\frac1{4k}\right),\quad
v_D^\circ=\frac12+\omega\left(\frac16-\frac1{4k}\right).
\tag{30}
$$

令 \(\mathcal H_i^\circ=n_i-2T_N(v_i^\circ)^2\)，并取 HoddA、HoddB 为其各块差除以2h、2k。则

$$
HoddA=n_{1A}+\frac{T_N\omega}{2h^2}
-\frac{T_N\omega^2}{6h^2},
$$

$$
HoddB=n_{1B}-\frac{T_N\omega}{2k^2}
-\frac{T_N\omega^2}{6k^2}.
$$

因此

$$
\boxed{
E_\Sigma:=\Sigma_N-T_N\omega^2/3=h^2HoddA+k^2HoddB,
}
$$

$$
\boxed{
E_\Delta:=\Delta_N-T_N\omega=k^2HoddB-h^2HoddA.
}
\tag{31}
$$

恢复值是

$$
\boxed{\omega_*=\Delta_N/T_N,\qquad \omega-\omega_*=-E_\Delta/T_N.}
\tag{32}
$$

没有倒新奇差头。全部未恢复误差为

$$
\boxed{
\mathcal H_i^\circ
=H_i-4q_Mv_i^2+
2T_N(v_i-v_i^\circ)(v_i+v_i^\circ),
}
\tag{33}
$$

其中 \(v-v^\circ\) 已在(21)前给出。(31)–(33)因而有全原普通来源，而非仅在一个矩零商中的声明。

## 9. 三个低 H/矩值，其中两条对 Ni 线性

定义

$$
F_1=\Delta_N^2-3T_N\Sigma_N,\qquad
F_2=J_*\Sigma_N-3T_N,
$$

$$
F_3=n_{0A}-T_N/2+\Delta_N/3
-\left(\frac16+\frac3{8h^2}\right)\Sigma_N.
\tag{34}
$$

F2、F3对同一个真实四节点向量 \((n_i)\) 都只有一次。F1保平方厚度。

设 \(a_H=1/6+3/(8h^2)\)、\(H0A^\circ=(\mathcal H_A^\circ+\mathcal H_B^\circ)/2\)。完整身份是

$$
F_1=E_\Delta(\Delta_N+T_N\omega)-3T_NE_\Sigma,
$$

$$
F_2=J_*E_\Sigma+\frac{T_N}{3}q_*,
$$

$$
F_3=H0A^\circ+E_\Delta/3-a_HE_\Sigma.
\tag{35}
$$

反向在同一点 \(\omega=\omega_*\) 上：

$$
E_\Sigma^*=-F_1/(3T_N),\quad E_\Delta^*=0,
$$

$$
HoddA^*=-F_1/(6T_Nh^2),\quad
HoddB^*=-F_1/(6T_Nk^2),\quad
H0A^*=F_3-a_HF_1/(3T_N),
$$

$$
\boxed{q_*^*=\frac{J_*F_1+3T_NF_2}{T_N^2}.}
\tag{36}
$$

另有 \(\tau v^*=1/2\)、
\(\tau(v^*)^2=1/2+q_*^*/36\)、
\(\tau(v^*)^3=1/2+q_*^*/24\)，故

$$
\tau\mathcal H^*=-T_Nq_*^*/18,
$$

$$
H0B^*=2\tau\mathcal H^*-H0A^*
+2h^2HoddA^*+2k^2HoddB^*.
\tag{37}
$$

这返回全部四个 H。且

$$
\Delta_N\frac{J_*\Delta_N}{9T_N^2}
=1+\frac{J_*F_1+3T_NF_2}{9T_N^2}.
\tag{38}
$$

所以反向模型中的 omega* 为单位，具有显示普通证书；不另删其零像。

## 10. 三条 PN、完整 Nzero 与全部 P 节点

令 \(p_{0A},p_{1A},p_{1B}\) 与(29)同样由真实 p 节点取平均、归一奇差。定义

$$
F_4=T_N(p_{0A}-n_{0A})
+\Delta_N(n_{0A}/3+n_{1A}/2),
$$

$$
F_5=T_N(p_{1A}-n_{1A})
+\Delta_N\left(n_{1A}/3+n_{0A}/(2h^2)\right),
$$

$$
F_6=T_N(p_{1B}-n_{1B})
-\Delta_N\left(n_{1B}/3+n_{0B}/(2k^2)\right),
$$

$$
\boxed{F_7=T_NL_*+\Delta_NQ_*.}
\tag{39}
$$

记 \(R_i^*=p_i-2v_i^*n_i\)。直接乘开得

$$
F_4=T_N(R_A^*+R_B^*)/2,\quad
F_5=T_N(R_A^*-R_B^*)/(2h),\quad
F_6=T_N(R_C^*-R_D^*)/(2k).
\tag{40}
$$

全部在同一点 omega*，未分别选根。最后一个块平均由

$$
\tau R^*=E_{\rm tr}-2\tau(v^*\mathcal H^*)-T_Nq_*^*/6,
$$

$$
(R_C^*+R_D^*)/2
=2\tau R^*-F_4/T_N+2h^2F_5/T_N+2k^2F_6/T_N
\tag{41}
$$

返回。于是 \(\mathcal C_i^*=R_i^*+2v_i^*\mathcal H_i^*\) 给全部四个 P 节点；(7)再返回真 Ci。

同时

$$
\boxed{N(v^*)=\frac{\omega_*}{T_N}F_7.}
\tag{42}
$$

正向来源保(21)及一次差：

$$
N(v^\circ(\omega))-N(v^\circ(\omega_*))
=(\omega-\omega_*)[L_*+(\omega+\omega_*)Q_*].
\tag{43}
$$

没有反 L*、Q*、Pi 或 Ni 的新裸参数头。

## 11. 完整七值模型与原尺度

固定七个纯两参数原值为 \(F_1,\ldots,F_7\)。其基础是同一实际 mean/trace 环、全部旧物理单位像及(17)真实 Gram 恢复。没有新数学 FIRST，也不执行或改造任何已冻结 gcd/PID 尾。

这里纯性有实际标签来源：A/B 交换使 h 变号且 nA/nB、pA/pB 交换，所以 n0A、n1A、p0A、p1A 均不变；另一块同理。L*、Q* 中的 A·Qcross/h、B·Rcross/k、H_G 和 h²、k² 也是同一原标签不变量。完整 mean 恢复将它们直接写在(D,s)基环；没有把一个非纯权坐标强行丢弃。两个首一二次权环境的全部根仍保留。

正向由(10)–(14)、(21)、(31)–(35)、(40)–(43)给出。反向在全部七值商中保首一三次

$$
M^3+T_N/2=0
$$

的全部根，按(30)取 omega=DeltaN/TN 并恢复 \(u_i=2Mv_i^*\)。于是

$$
J_0=0,\quad \mathcal T=0,\quad P_w=0,\qquad
E_w=M^2q_*^*/9,
$$

$$
N_w=4M^2\omega_*F_7/T_N.
\tag{44}
$$

(36)–(41)给全部四 Hi/Ci，原立方尺度误差由(7)回填。其余实际四邻 Ui、原 K 边、位置与尺度单位像仍按原图保留；七值不替代完整十一 H 或十六最高系数。

暂不消坐标时，所加定义关系为
\(J_0,\mathcal T,\epsilon_\mu,\omega-\omega_*,q_M\)，所有正反转换都有上面的旧单位乘子。因此整个闭面及其与其它条件的 nil 厚度均被保留。

## 12. 回全部未商 mean/位置及结论边界

本篇(17)–(24)、(31)–(43)均在同一个实际 Gram 上定义。若以已刊 conic 的纯(D,s)恢复替换 Gram，须保原三个线性 mean 恢复差、第四 mean 和 Etr 的普通来源。每次实际坐标替换保有限差

$$
F(x_1,\ldots,x_m)-F(x_1^*,\ldots,x_m^*)
=\sum_i(x_i-x_i^*)\,\Delta_iF,
$$

其中 ΔiF 是按固定次序逐变量替换的有限多项式差商；幂差使用
\(x^j-y^j=(x-y)\sum_{r=0}^{j-1}x^{j-1-r}y^r\)。实际有理叶用

$$
\frac{A}{d}-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*}.
\tag{45}
$$

原分母只用已列 g、M、h、k、A−B、T_N 及旧 conic 恢复单位；没有未知位置 norm、任择权根或后续待算逆。固定 K/实际点的定义差也同样保留，不能把自由 Gram 点当作物理点。

新增(24)是一个非恒零的真实二次 Gram 必要式；(34)、(39)是整个新总和闭面的完整七值两参数呈示。它们没有排除整面(2)，也不为整个唯一2+2图支付 r+1。若后继需要计算，须就这些新原来源另行明确登记；本篇数学程序次数为零。

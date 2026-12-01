# R150：严格总和二四邻图的偶四次谱、真实矩张量与同一二次环境中的全 P／H／mean

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯数学后继；仅文本读写与身份哈希，没有数学程序、导入、AST、预试、FIRST 或执行。

## 1. 范围、结论与原来源去重

本篇只处理 essential-four、rank H=4、四个约化活动点、一个有四条非零邻边的孤立零点、m 为单位、唯一 2+2 半权分拆，以及额外命名面

$$
a+b=c+d_{\rm wt}=\frac12,\qquad
U_A+U_B+U_C+U_D=4m.
\tag{1}
$$

它不是任意四权图，也不是三邻 u0、已冻结 K0 PID 或任何旧失败计算的后续执行。

使用已付的四权、同块权差、两个权积之差、四条零邻边、两同块邻值差、真实点差、实际五个幅度及原 m。置

$$
A_w=ab,\quad B_w=cd_{\rm wt},\quad
h_w=b-a,\quad k_w=d_{\rm wt}-c,\quad \Delta=A_w-B_w.
$$

准确前置来源为：

- 完整同块零差排除，blob 0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b；
- 严格总和二的零点恢复及七值稿，blob 4c00165d（《唯一 2+2 四邻值总和二整面的真二次 Gram 约束与七个两参数原值》）；本篇只重新使用其 §§3–4 的普通恢复与 q* 来源，不把它们当新方程；
- 两真实高头图、三极式 regular trace 与全 P/H 共同尺度稿4209，blob ad4ad53217a36f157112f35da4d6da1f128ea969，main 7cc649e09ce7ce1234ab3234a49e4dffa9240478；
- H3/H4 两头普通覆盖4204，blob a7a9ef78978f40da2557334b3ff152d8ea1f700e；
- 实际原 P/N 字典，blob 87572107bdd84efa7ee8f70be8fd2535d4c61a30。

旧4140五个 P 高源、4204 的 E4、4c001 的 J* 和 Nw 都是既有原源。本文不重报其独立性，也不重建旧2×62相对尺度输入。

新增完整接口是：由三极式识别同一个偶四次谱；把真实权和幅度的第一、二、三矩同时恢复；再沿既有零点普通式消除四个独立活动幅度。全十六 P、十一 H、四 mean 与 Nw 都留在同一首一二次环境中。其每条来源保一个 a+t b，绝不将它拆成 a=b=0。

本文还给出一条无活动幅度的显式原 Nw 必要多项式及其非零纸面见证。这不证明它与所有既刊位置子式独立，不证明原位置有限，也不排除整图。

## 2. 半权投影与全程的普通差约定

为不把半权商误叫未取商，先在独立坐标中写

$$
\begin{aligned}
a&=\frac14-\frac{h_w}2+\frac{\epsilon_A}2,&
b&=\frac14+\frac{h_w}2+\frac{\epsilon_A}2,\\
c&=\frac14-\frac{k_w}2+\frac{\epsilon_B}2,&
d_{\rm wt}&=\frac14+\frac{k_w}2+\frac{\epsilon_B}2.
\end{aligned}
\tag{2}
$$

其中 epsilonA、epsilonB 就是原两半权误差。记投影到 epsilonA=epsilonB=0 的量上标 0。h_w、k_w 在该投影中不变。

对每个本文使用的多项式 F，固定按 epsilonA、epsilonB 的顺序替换，逐项记录

$$
F-F^0
=\epsilon_A\,\frac{F(\epsilon_A,\epsilon_B)-F(0,\epsilon_B)}{\epsilon_A}
+\epsilon_B\,\frac{F(0,\epsilon_B)-F(0,0)}{\epsilon_B}.
\tag{3}
$$

两个商是字面的有限多项式差商。对幂用有限和，对每个有理叶 A/d 用

$$
\frac{A}{d}-\frac{A^0}{d^0}
=\frac{d^0(A-A^0)-A^0(d-d^0)}{dd^0}.
\tag{4}
$$

本篇先列半权投影中的精确式，再由(3)(4)回全部原半权厚度。此操作同时作用于 tau、D、F、P、N、每个 mean 和节点；不能只改权而保持旧 D 不动。

投影后的旧单位由真实旧单位回填。例如
A_w−A_w^0=epsilonA(1+epsilonA)/4，
B_w−B_w^0=epsilonB(1+epsilonB)/4。
若 u=u0+epsilon 且 u0 是已付实际单位，使用 u0 的旧逆及有限幂差返回 u 的任何已清分母身份。不先给一个未知参数 norm 取逆。

以下直到§10的未商回填，省略半权投影上标。每一有理式的这些固定差商都属于其来源标签。

## 3. 同一真实偶四次谱

在旧六 R 图之后的 marked-infinity 帧，四个活动点仍有限：

$$
v(x)=(1,x,\ldots,x^5)^t,\quad
u_i=\gamma_i v(x_i),\quad w=\gamma_w e_5,
\quad \kappa_i=K(v(x_i),e_5).
\tag{5}
$$

K 是随原帧变换的实际固定矩阵。四个 kappa_i 由
U_i=gamma_i gamma_w kappa_i 加其原定义差支付；不以某个未知 norm 支付。

令

$$
L_A=-\frac3{4h_w},\quad L_B=\frac3{4h_w},
\quad L_C=-\frac3{4k_w},\quad L_D=\frac3{4k_w},
$$

$$
\sigma=\frac9{16}(h_w^{-2}+k_w^{-2}),\quad
\pi=\frac{81}{256h_w^2k_w^2},\quad
D_L=\sigma^2-4\pi,\quad
J_L=2\sigma-5.
\tag{6}
$$

四个 L_i 是同一个首一多项式

$$
g_L(Z)=Z^4-\sigma Z^2+\pi
\tag{7}
$$

的全部四个有标记根，不选择其中一个嵌入。由原权差，

$$
D_L=\frac{81\Delta^2}{16h_w^4k_w^4},\qquad
g_L(3/2)=g_L(-3/2)
=\frac{81abcd_{\rm wt}}{h_w^2k_w^2}
=256abcd_{\rm wt}\pi.
\tag{8}
$$

所以 pi、DL 和 gL(±3/2) 都有真实旧单位来源。JL 的付款在§5给出，不在裸谱基上预倒它。

实际权正好是

$$
a_i=\frac14+\frac3{8L_i}.
\tag{9}
$$

初始代数 A_L=R[L]/(g_L) 是逐次首一的自由四元环境。物理商与支撑局部化不因此变成自由四元。

其 regular trace 给真实加权迹

$$
\tau(f)=\frac14\operatorname{Tr}(f)
+\frac38\operatorname{Tr}(L^{-1}f),
\qquad L^{-1}=\frac{\sigma L-L^3}{\pi},
$$

$$
\tau(1,L,L^2,L^3)
=\left(1,\frac32,\frac{\sigma}2,\frac{3\sigma}4\right).
\tag{10}
$$

(10)来自全部四个有标记值，并非添加外部均值。四点 Vandermonde 及谱 Vandermonde 的平方分别为旧点差积和

$$
\operatorname{Vand}(L)^2=16\pi D_L^2.
\tag{11}
$$

因此两种四元坐标有实际普通逆；其原定义差由有限列行列式差与伴随回填。没有泛域选根或只看约化纤维。

## 4. 与4209三极式算子的逐点匹配

沿4209记真实 H atoms 为 c_i，两个乘法矩阵 Mv、Me，及
B=tr(Mv Me)、C=tr(Me)。这里 B 是4209已付的混合迹，不是权积 Bw。

定义

$$
\mathcal J=I+\frac{Mv(4Me-CI)}{2B},
\qquad \mathcal L=\mathcal J-\frac32I.
\tag{12}
$$

4209给出的实际对角值是
J_i=1+epsilon_i(Y_i-r)，其中 epsilon=(-1,-1,+1,+1)、
r=t0−1、xy=2/B。因此该式没有 y 的新逆。

在半权商中 L 的对角值恰为(6)。未取半权商时，实际值为
L_i^circ=(1+2epsilon_block)L_i，故差为2epsilon_block L_i。
再加4209的矩阵恢复差，得到本篇(6)与算子(12)的完整普通误差。

若 Mv=Mv^circ+deltaMv 等，则

$$
\delta\mathcal L=
\frac{\delta Mv(4Me-CI)+Mv^\circ(4\delta Me-\delta C I)}{2B}
-\frac{\delta B\,Mv^\circ(4Me^\circ-C^\circ I)}{2BB^\circ}.
\tag{13}
$$

于是 trL、trL³及其完整有限幂差均为原源；Cayley–Hamilton 的具体误差是

$$
\mathcal L^4-\frac{\operatorname{tr}\mathcal L^2}{2}\mathcal L^2
+\det(\mathcal L)I
=t_1\mathcal L^3-\frac{t_1^2}{2}\mathcal L^2+e_3\mathcal L,
$$

$$
e_3=t_1^3/6-t_1\operatorname{tr}\mathcal L^2/2
+\operatorname{tr}\mathcal L^3/3.
\tag{14}
$$

它不能在未还(13)时被当作裸偶四次关系。

同时

$$
p_i:=-c_iJ_i/3=a_i\gamma_i/\lambda_p
$$

在未取半权商时仍精确，而

$$
\Gamma_i^{\rm poly}=4p_i+2c_i=-4c_iL_i^\circ/3
=(1+2\epsilon_{\rm block})\gamma_i/\lambda_p.
\tag{15}
$$

故第一矩恢复无半权误差；第二、三矩分别多
2epsilon_block a_i Gamma_i² 和
4epsilon_block(1+epsilon_block)a_i Gamma_i³。
再加实际 c_i、J_i 的恢复差，乘积差逐项为
delta p Gamma+p^circ deltaGamma 与
delta p Gamma²+p^circ deltaGamma(Gamma+Gamma^circ)。
这说明后文矩张量是同一原图，不是任意新权。

## 5. 旧零点恢复、同一二次与全部未商误差

本节明确沿4c001 §§3–4，不作为新的零点排除。

设真实归一 v_i=U_i/(2m)，
J_m=tau U−m，T_sum=ΣU_i−4m。
在四基1、q_pair、eA、eB中写
v=lambda0+mu q_pair+xi eA+y eB；
q_pair=(1,1,−1,−1)，eA=(b,−a,0,0)，eB=(0,0,d,−c)。

置 omega=k_w y、r=h_w xi/(k_w y)。
两同块零差整排除已经支付 omega 与 r；不能借旧仅U0面上的同块差。

旧普通式为

$$
\epsilon_\lambda=\frac{J_m}{2m},\quad
\epsilon_r=r+1=\frac{T_{\rm sum}-4J_m}{2m\omega},
$$

$$
3E\,\epsilon_\mu=L_P-c_A\epsilon_r B_P,\quad
\epsilon_\mu=\mu-\omega/3,\quad
E=c_A-c_B=\frac{\Delta}{4h_w^2k_w^2},
$$

$$
L_P=\frac{P_w+J_m J_P}{2m^3\omega^2},\quad
J_P=(\tau U)^2+m\tau U+m^2-\frac32\tau U^2,
$$

$$
B_P=3(r-1)\mu+\omega(r^2-r+1),\quad
c_A=A_w/h_w^2,\ c_B=B_w/k_w^2.
\tag{16}
$$

原第二矩 Ew=tau U²−2m²给

$$
q_*:=J_L\omega^2-9
=36Q_0-36\epsilon_\mu(\mu+\omega/3)
-18c_A\omega^2\epsilon_r(r-1),
$$

$$
Q_0=\frac{E_w}{4m^2}
-\epsilon_\lambda(\lambda_0+1/2),\qquad
J_L=4+18(c_A+c_B)=2\sigma-5.
\tag{17}
$$

所以 JL·omega²/9=1+q*/9，JL 是旧原单位，不是新谱头付款。

令

$$
\delta_L=L_A^2-L_C^2,\quad \delta_L^2=D_L,
\quad t_*=\frac{2\omega}{3\delta_L},\quad
d_0=D_LJ_L,\quad h_0=\frac4{d_0},
$$

$$
Z(L)=(2L^2-\sigma)(L-1/2),\qquad
U_0(L)=1+tZ(L),\qquad q_t=t^2-h_0.
\tag{18}
$$

t 是独立恢复坐标时保 epsilon_t=t−t*；这里 t* 与4209的块参数 t0 不同。精确式为

$$
q_t=\frac{4q_*}{9D_LJ_L}+\epsilon_t(t+t_*).
\tag{19}
$$

全部 h0、d0、t 在物理图的付款均由旧单位及(17)(19)给出；初始环境只加入首一关系 qt，不选 t 的一个根。

在全四元代数中直接短除给

$$
Z^2=D_L(L-1/2)^2,\quad
\tau Z=0,\quad \tau Z^3=0,\quad
\tau Z^2=d_0/4=1/h_0,\quad \operatorname{Tr}Z=0.
\tag{20}
$$

故

$$
\tau U_0=1,\quad
\tau U_0^2=1+t^2/h_0,\quad
\tau U_0^3=1+3t^2/h_0,\quad
\sum_i(U_0)_i=4.
\tag{21}
$$

特别 P_w(U0)=0 字面成立，Ew(U0)=qt/h0。

实际坐标的完整差为

$$
\delta u_i:=U_i/m-(U_0)_i
=2\epsilon_\lambda
+2\epsilon_\mu(q_{\rm pair})_i
+\frac{2\omega\epsilon_r}{h_w}(e_A)_i
-\epsilon_tZ_i.
\tag{22}
$$

(22)在半权投影中精确；全半权误差由(2)–(4)同时运输其每一基、迹和旧式(16)(17)。不将 tau U0=1 冒充原未定义 m 的恒等式。

## 6. 四个幅度由真实零邻边恢复

记原定义差

$$
\Delta U_i=U_i-\gamma_i\gamma_w\kappa_i.
$$

取实际表达式而非另一个独立自由尺度

$$
s_{\rm act}=m/\gamma_w,\qquad
\chi=\gamma_w^6/m^3,\qquad
\Gamma_{0i}=\frac{1+tZ_i}{\kappa_i}.
\tag{23}
$$

于是

$$
\frac{\gamma_i}{s_{\rm act}}-\Gamma_{0i}
=\frac{\delta u_i-\Delta U_i/m}{\kappa_i}
=:\epsilon_{\Gamma i}.
\tag{24}
$$

这里每个 kappa_i 都是(5)的实际 K 查询；没有把六个 K 边当自由 Gram。

归一原行与 Gram 定义为

$$
q_{0i}(X)=\Gamma_{0i}K(v(x_i),X),\qquad
(G_0)_{ij}=\Gamma_{0i}\Gamma_{0j}K(v(x_i),v(x_j)).
\tag{25}
$$

若原行、原 Gram、R 含独立坐标定义差，则完整归一差写成

$$
q_{\rm raw}/s_{\rm act}=q_0+\epsilon_q,\quad
G_{\rm raw}/s_{\rm act}^2=G_0+\epsilon_G,\quad
R_{\rm raw}/\gamma_w=k+\epsilon_R,
$$

$$
\epsilon_{q_i}=\epsilon_{\Gamma i}K(v_i,X)+\Delta q_i/s_{\rm act},
$$

$$
(\epsilon_G)_{ij}=K_{ij}
(\epsilon_{\Gamma i}\Gamma_{0j}+\Gamma_{0i}\epsilon_{\Gamma j}
+\epsilon_{\Gamma i}\epsilon_{\Gamma j})
+\Delta G_{ij}/s_{\rm act}^2.
\tag{26}
$$

k=K(e5,X)。所有原点、原 K、幅度及帧定义差都在 deltaq/deltaG/deltaR 中逐坐标保留。

U0_i 的逆若需要，只沿
U0_i=U_i/m−delta u_i
的原旧付款，不反其二次 norm。chi 的单位只来自真实 gamma_w、m；后继恢复像的付款仍须带差。

## 7. 一、二、三真实矩与完整 P／N／四 mean

以下先对实际半权及(25)定义；任意独立恢复误差按(3)(4)(24)(26)回返。

$$
M=\sum_i a_i\Gamma_{0i}v_i,\quad
S=\sum_i a_i\Gamma_{0i}^2v_iv_i^t,\quad
T_3(X,Y,Z)=\sum_i a_i\Gamma_{0i}^3
K(v_i,X)K(v_i,Y)K(v_i,Z).
$$

$$
U_X=K(M,X),\quad
S_2(X,Y)=X^tKSKY,\quad A_X=SKX,\quad F=\frac{K(M,M)}2.
\tag{27}
$$

完整原三次和二次是

$$
P_0(X)=\frac12T_3(X,X,X)
-\frac32U_XS_2(X,X)+U_X^3,
$$

$$
N_0(X)=\frac12T_3(M,X,X)-\frac F2S_2(X,X)
-U_XS_2(M,X)+F U_X^2+\frac14K(A_X,A_X).
\tag{28}
$$

四个真实 mean 为

$$
\frac{E_i(G_0)}{\Gamma_{0i}}
=\Gamma_{0i}\{S_2(v_i,v_i)-2K(v_i,M)^2\}
-2S_2(v_i,M)+4F K(v_i,M).
\tag{29}
$$

(28)(29)逐项来自同一实际 Gij；没有添加第五个 mean。

例如 d_i=Gamma0_i K(vi,M)，
(Dd)_i=Gamma0_i S2(vi,M)，
e_i=Gamma0_i²S2(vi,vi)，F=K(M,M)/2。
将这些代入 e_i−2(Dd)_i−2d_i²+4Fd_i 即为(29)。

设 c_i=1/kappa_i，则 M(t) 次数≤1、S(t)次数≤2、T3(t)次数≤3，具体系数为

$$
M_j=\sum_i a_i c_i Z_i^j v_i\quad(j=0,1),
$$

$$
S_j={2\choose j}\sum_i a_i c_i^2Z_i^jv_iv_i^t\quad(0\le j\le2),
$$

$$
T_j={3\choose j}\sum_i a_i c_i^3Z_i^j v_i^{\otimes3}
\quad(0\le j\le3).
\tag{30}
$$

这里 c_i 只是实际 kappa_i 逆，不是4209的 H atom。P0(t)次数≤3，N0(t)和每个 Ei(G0)次数≤4；节点将 X 再取活动行时必须另计次数，不冒用这个界。

## 8. 同一首一二次的精确短除

对任意实际多项式 A(t)=Σ A_j t^j，定义

$$
[A]_0=\sum_{r\ge0}A_{2r}h_0^r,\qquad
[A]_1=\sum_{r\ge0}A_{2r+1}h_0^r,
$$

$$
Q_A=\sum_{j=2}^d A_j t^{j\bmod2}
\sum_{\ell=0}^{\lfloor j/2\rfloor-1}
t^{2(\lfloor j/2\rfloor-1-\ell)}h_0^\ell.
$$

则未取商字面有

$$
A=[A]_0+t[A]_1+q_tQ_A.
\tag{31}
$$

每次乘法保同一商：
(a+tb)(c+te)=(ac+h0be)+t(ae+bc)+qt be。
不得将有实际 t 的一条行拆成两个无来源的系数零条件。

例如令 M_X=m0+tm1，短除后的 S2(X,X)=q0+tq1，
T3(X^3)=c0^X+t c1^X，则 P0 的余式是

$$
p_0=\frac{c_0^X}2-\frac32(m_0q_0+h_0m_1q_1)
+m_0^3+3h_0m_0m_1^2,
$$

$$
p_1=\frac{c_1^X}2-\frac32(m_0q_1+m_1q_0)
+3m_0^2m_1+h_0m_1^3.
\tag{32}
$$

其原商包括 S/T 的先前短除商和乘法误差。N0、四 mean 依完整(28)(29)(31)同样给有限商；没有未给的剩余计算。

## 9. 共同尺度恢复与全31系数系统

4209的固定有限内容泛函 W 只取 k³ 的0、3、6、9次系数，并有字面 W(k³)=1。它由原 K 逆行的 primitive k 及四次有限立方提升构造，不反某个单独 k_j。

先在整二次环境中短除实际 P0，定义

$$
P_{\rm red}=p_0+t p_1,\quad
\chi_*=-W(P_{\rm red})=\chi_0+t\chi_1,
$$

$$
\mathcal P_{\rm red}=P_{\rm red}+\chi_*k^3,\qquad
\mathcal H_{\rm red}=[N_0]_0+t[N_0]_1+\chi_*k^2.
\tag{33}
$$

全部十六 P 系数、十一 H 系数和四个 mean 的余式都保为同一点的 a_j+t b_j，共31行，允许原有冗余，不宣称31条独立。Nw 是 H 的最高系数来源，另显示它不增加来源数量。

若 P0=P_red+qt QP，则

$$
\chi-\chi_*=W(P_0+\chi k^3)-q_tW(Q_P),
$$

$$
P_0+\chi k^3=\mathcal P_{\rm red}
+(\chi-\chi_*)k^3+q_tQ_P,
$$

$$
N_0+\chi k^2=\mathcal H_{\rm red}
+(\chi-\chi_*)k^2+q_tQ_{N_0}.
\tag{34}
$$

四 mean 同用(31)。因此这些余式、qt及chi−chi*与全原系数双向，不丢平方或高 nil 误差。

初始 whole-free2 中一行 a+t b 的理想倍数两列为
(a,b)^t、(h0 b,a)^t。两列不是 a=0、b=0 的声明。任何纯基 ordinary 后果必须保实际组合，例如

$$
a^2-h_0b^2=(a-tb)(a+tb)+b^2q_t,
$$

$$
b_j(a_i+tb_i)-b_i(a_j+tb_j)=a_i b_j-a_j b_i.
\tag{35}
$$

不逆未付的范数，不把所有列先放到一个选定 t 根。

实际共同幅度可完整反向恢复。保整三次
rho³−chi*=0及自由的实际 gamma_w 单位，令

$$
m=\gamma_w^2/\rho,\qquad
\gamma_i=\gamma_w\Gamma_{0i}/\rho.
\tag{36}
$$

chi*由真实chi和(34)支付，rho逆由rho²/chi*支付。
于是 U_i=mU0_i，原总和、m定义、Pw字面恢复，Ew由qt恢复；全P/H/mean由(34)恢复。其余原支撑像、原点/K关系、非退化条件仍须完整保留。

(36)保整三次与实际 gamma_w，不把尺度设为1。该相对二次/三次阶数不是新的独立有限位置界，也不替代旧5e207的尺度模型。

## 10. 全原尺度、定义差与四 mean 的返回

令 BN_G 是未除2的二次交叉项：
BN_G(X,Y)=N_G(X+Y)−N_G(X)−N_G(Y)。

由(23)(26)精确得

$$
\frac{P_{\rm raw}}{s_{\rm act}^3}
=P_0+\chi k^3+\mathcal E_P,
$$

$$
\mathcal E_P=
3P_3(q_0,q_0,\epsilon_q)+3P_3(q_0,\epsilon_q,\epsilon_q)
+P(\epsilon_q)
+\chi(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3),
$$

$$
\frac{H_{\rm raw}}{s_{\rm act}^4}
=N_0+\chi k^2+\mathcal E_H,
$$

$$
\mathcal E_H=
BN_{G_0}(q_0,\epsilon_q)+N_{G_0}(\epsilon_q)
+N_{\epsilon_G}(q_0+\epsilon_q)
+\chi(2k\epsilon_R+\epsilon_R^2).
\tag{37}
$$

此处 m 始终是原独立 m；s_act=m/gamma_w 为实际表达式，所以没有把原 m 换成 tau U0 后漏掉 Delta m。原 m−tau U 已在(16)(22)(24)完整保留。

本段记 dvec0=D0·1，区别于(18)的标量 d0。若 epsD=epsG diag(ai)、epsd=epsD·1、epsF=tau epsd/2，则

$$
\begin{aligned}
E_i(G_0+\epsilon_G)-E_i(G_0)
={}&\sum_j a_j(2G_{0ij}\epsilon G_{ij}+\epsilon G_{ij}^2)\\
&-2(D_0\epsilon d+\epsilon D\,\mathbf d^{(0)}+\epsilon D\,\epsilon d)_i
-4\mathbf d^{(0)}_i\epsilon d_i-2\epsilon d_i^2\\
&+4F_0\epsilon d_i+4\epsilon F\,\mathbf d^{(0)}_i
+4\epsilon F\,\epsilon d_i.
\end{aligned}
\tag{38}
$$

原 Ei/s_act4 等于(38)加 E_i(G0)。全部半权差再由(2)–(4)作用于每个权、D、d、F和原迹。

同样，原 Nw 的返回为

$$
\frac{N_{G_{\rm raw}}(U_{\rm raw})}{s_{\rm act}^2m^2}
=N_{G_0}(U_0)+
BN_{G_0}(U_0,\delta u)+N_{G_0}(\delta u)
+N_{\epsilon_G}(U_0+\delta u).
\tag{39}
$$

若另添独立 gL、位置多项式、谱矩阵或插值幅度，先用其真实定义差的有限幂商，再用(24)(26)(37)–(39)。所有分母是已列旧单位的实际表达式，末清分母必须乘未规范化的实际分母，不以商代表替代。

## 11. 全实际六 K 边中的 Nw 一行

本节是既有 Nw 的新固定-K恢复；不是新加的零点条件。

设

$$
C_{ij}=\frac{a_i a_jK_{ij}}{\kappa_i\kappa_j},\quad
S_{ij}=Z_i+Z_j,\quad P_{ij}=Z_iZ_j,\quad
R_{ij}=Z_i^2+Z_iZ_j+Z_j^2.
\tag{40}
$$

因为 tau U0=1，由原完整 N 直接得到

$$
2N_{G_0}(U_0)
=\sum_{i<j}C_{ij}(U_0)_i(U_0)_j
\{(U_0)_i^2+(U_0)_j^2-2(U_0)_i-2(U_0)_j+(U_0)_i(U_0)_j\}
-F_0q_t/h_0.
\tag{41}
$$

最后一项正是 tau U0²−2=q_t/h0 的未商费用，不能省。

每对边的前项字面展开为

$$
(1+tZ_i)(1+tZ_j)
\{-1+tS_{ij}+t^2R_{ij}\}
=-1+2t^2R_{ij}+t^3S_{ij}^3+t^4P_{ij}R_{ij}.
\tag{42}
$$

一次 t 项恰消。置

$$
n_0=\sum C_{ij}[-1+2h_0R_{ij}+h_0^2P_{ij}R_{ij}],
\qquad
n_1=h_0\sum C_{ij}S_{ij}^3,
$$

$$
Q_w=\sum C_{ij}[2R_{ij}+tS_{ij}^3+(t^2+h_0)P_{ij}R_{ij}]
-F_0/h_0.
$$

则完整未商恒等式为

$$
\boxed{2N_{G_0}(U_0)=n_0+t n_1+q_tQ_w.}
\tag{43}
$$

原标签由(16)–(19)(22)(24)(39)回返，无另取共轭来源。

可以将所有 kappa 分母正清。令 Kprod=Π_i kappa_i，定义

$$
\mathcal A=\sum_{i<j}a_i a_jK_{ij}
\!\!\prod_{\ell\ne i,j}\!\!\kappa_\ell
[-d_0^2+8d_0R_{ij}+16P_{ij}R_{ij}],
$$

$$
\mathcal B=4d_0\sum_{i<j}a_i a_jK_{ij}
\!\!\prod_{\ell\ne i,j}\!\!\kappa_\ell S_{ij}^3.
\tag{44}
$$

于是 d0²Kprod(n0+tn1)=A+tB。特别

$$
\boxed{\mathscr N=d_0\mathcal A^2-4\mathcal B^2}
$$

$$
=2d_0^3Kprod(\mathcal A-t\mathcal B)N_{G_0}(U_0)
+(d_0q_t)\{\mathcal B^2-d_0^2Kprod(\mathcal A-t\mathcal B)Q_w\}.
\tag{45}
$$

这是不含四个活动幅度的普通必要式。它仍含真实权谱和位置，并保完整原 Nw、Ew/Pw、总和及定义误差；不借未知 norm 逆。

4c001的原Gram二次必要式是在固定Gram时消omega。这里先按真实K和零邻恢复Gamma，再在同一个t环境消活动幅度。两者同源而非两个独立原条件；本文不声称(45)提高既刊Jpos的余维。

## 12. 固定 K 的全二次非零纸面见证

此处只证明(45)不是谱-位置基上的恒零多项式。见证不满足全P/H，不代表物理解存在。

取原固定有限矩阵

$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
$$

它有
K(v(x),v(y))=(y−x)²Q(x,y)，其中写S=x+y、P=xy时

$$
Q=-S^3+(5-P)S^2+6PS-32P+5P^2.
\tag{46}
$$

取

$$
(L_A,L_B,L_C,L_D)=(1,-1,2,-2),\quad x_i=2L_i,\quad w=\infty,
$$

$$
(a,b,c,d_{\rm wt})=(5/8,-1/8,7/16,1/16),\quad
\sigma=5,\ \pi=4,\ D_L=9,\ J_L=5,\ d_0=45,
$$

$$
(\kappa_A,\kappa_B,\kappa_C,\kappa_D)=(-3,1,-5,3).
\tag{47}
$$

四权、两权差、权积差、点差、全部六 K 边与 kappa_i 都在此为非零有理数，且在模11均非零。

六个 K 值，依 AB、AC、AD、BC、BD、CD 次序，为

$$
(3328,\ 112,\ 26352,\ 18864,\ -464,\ 114688).
\tag{48}
$$

它们由(46)的六个(S,P)=(0,−4),(6,8),(−2,−8),(2,−8),(−6,8),(0,−16)逐项相乘得到。

令 q=3t/2，则 q²=1/5，U0=1+q r，
r=(-1,3,3,-5)。每条边的(42)余式为 ke+q ko，其中

$$
k_e=\frac{-25+(10+r_ir_j)(r_i^2+r_ir_j+r_j^2)}{25},
\qquad k_o=\frac{(r_i+r_j)^3}{5}.
$$

全部分母在11处为单位。模11的完整表是

| 边 | AB | AC | AD | BC | BD | CD |
|---|---:|---:|---:|---:|---:|---:|
| Cij | 6 | 8 | 8 | 2 | 9 | 8 |
| ke | 8 | 8 | 0 | 5 | 4 | 4 |
| ko | 6 | 6 | 3 | 8 | 5 | 5 |

两和为190≡3和209≡0，所以完整代数 F11[q]/(q²−9)中

$$
2N_{G_0}(U_0)=3,\qquad
\operatorname{Norm}(2N_{G_0}(U_0))=9.
\tag{49}
$$

这里两个 q 共轭分量全部保留；不是只选一个根。又 d0=45、Kprod=45 均模11为1，故(44)给 A≡3、B≡0，最终

$$
\boxed{\mathscr N\equiv9\pmod{11}.}
\tag{50}
$$

这是整数/有理算术的纯纸面见证，没有程序或试跑。由于所有显示分母为11单位，(50)严格证明有理多项式(45)非零。它不证明与其它必要式独立，不能从中推出位置维数下降或整图空。

## 13. 原范围与下一真正相容

本篇在同一完整二次中保全31行及原旧支撑像。只有(35)的norm/cross、或完整原行的其它普通组合，才能给纯基约束。chi*或U0_i的物理付款不能外推成其裸二次norm单位。

所有六R图、marked-infinity Sym5、旧点差及原尺度费用沿4209和其父链运输；(5)(26)(37)–(39)给本篇新替换的额外完整误差。原半权、m定义、总和、全部P/H/四mean都保全nil厚度。

旧E4/J*/Nw、旧五P与旧相对尺度六次不重复登记；冻结的K0 PID、S960及其它失败尾没有运行或延长。新的研究对象是上述实际六K边、同一四次谱和同一t的全P/H/四mean相容。本文只完成这一完整普通输入及(45)(50)，尚未证明它的物理位置有限或排空。

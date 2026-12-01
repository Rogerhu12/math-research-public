# R150：严格总和二共同 RNC 头层的真实 r 行旧单位恢复、两 Gram 方向与四条实际 K 相容

AI-assisted research note — 2026-12-01 UTC.

性质：完整纯推导；没有执行、导入、AST、pilot 或重播数学程序。

## 1. 原范围、已付单位与本篇结论

全文仍在严格总和二、唯一二加二、指定活动点 i 的 Ui=2m 补面。
取准确 p=0 和十个真实 RNC 线性头共同零：
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 保全部实际 P/H、四 mean、K/Gamma/查询、自项与幅度定义。
若用原二十八余式呈示，第 28 条 FbarZ 始终保留。
不把这个命名面迁到一般四权、一般 p=0 或 unit311。

直接来源如下。

- 4244 完整 rest pencil 与原共同尺度，正文
  a02e6861c63883f962f72029da60f17d1b73de73。
- 4248 准确第一平移零面的完整实际位置恢复，正文
  0b194b04e817516b93cac9265ffe626e4698aa9f。
- 4268 原 J0 零面普通排空，正式正文
  9fae74671de22a3741acd6f8394f89d8a4f8522d。
- 4270 完整十一 H、原 Gram 方向与 Da 付款，最终正文
  a56fa8f4bc463491185bfe721d441c932c3670dd。

最后两篇已给
$$
j=C_N(1,U)\text{ 为全 }\mathfrak J\text{ 的普通单位},
\qquad a_1\in\mathfrak J,\qquad D_a\text{ 为普通单位}.
\tag{2}
$$
CN 是 N 的未除二交叉项。
这里使用的是各原有限单位见证，不重播 4268 的唯一 FIRST。

本篇新增的实际恢复是：

1. 原 H4 对 ri 的系数恰为旧单位
   alpha·s·omega/(B·lambda)，无需反 ri、zi 或单 mean 头。
2. 原 H5/Da 与四条高 H 将真实 Gram 压成两个明确方向。
3. 两个真实 K 收缩给这两个方向的系数；六 K 边可普通缩为四边，
   两个枢轴只用原权和原 U 值。
4. 同点 P6 给一个明确的纯位置正乘源；
   全十一 H 等价地保一个低查询相容和四个高 H，
   四 mean 仍全部保留。

不声称这些四条 K 行独立、非零、或已将原图排空。
不把新的坐标呈示计成额外位置有限性。

## 2. 同一个权基、P/N 与真实查询

记
$$
\alpha=a_i,\quad s=1-2\alpha=2a_b,\quad
\omega=\alpha/s,\quad\lambda=1+\omega,\quad v_\omega=1-2\omega,
$$
$$
t=U_b=\frac{v_\omega}{2\lambda},\qquad
B=t^2(t+1)=\frac{3v_\omega^2}{8\lambda^3}.
\tag{3}
$$
alpha、s、omega、lambda、vomega、1+2omega、B 均由同图旧支持付款。
vomega 不是 4248 的另一权根 v；marked 位置仍记 w。

在准确 Ev/权定义商中展示主式；第 12 节返回全部未取商费用。
有
$$
\tau1=\tau U=1,\quad\tau U^2=2,\quad\tau U^3=4,
\quad E=U^2-2U,\quad W=(e_i-\alpha U)/s.
$$
令 mathcalV 的四列为 (1,U,E,W)。配对为
$$
\mathcal V^t\operatorname{diag}(a)\mathcal V
=\begin{pmatrix}1&1\\1&2\end{pmatrix}\oplus(2B)\oplus(\omega).
\tag{4}
$$
全部乘法沿 4270(6)，特别
$$
e_i=\alpha U+sW,\qquad
e_b=a_b\left[(2-t)1+(t-1)U+\frac{t(t-2)}{2B}E-tW\right].
\tag{5}
$$
这里 ei 没有额外的 1 坐标。

对真正对称 G，置 D=G diag(a)、d=D1、F=tau(d)/2。
完整原式为
$$
P(V)=\frac12\tau V^3-\frac32(\tau V)\tau V^2+(\tau V)^3,
$$
$$
N_G(V)=\frac12\tau(dV^2)-\frac F2\tau V^2
-(\tau V)\tau(dV)+F(\tau V)^2+\frac14\tau(VDV),
$$
$$
E_l(G)=\sum_m a_mG_{lm}^2-2(Dd)_l-2d_l^2+4Fd_l.
\tag{6}
$$
所有后续 N/mean 都用同一个 G；没有增添外部 mean。

真实五次反向查询为
$$
\widehat q=a(z)1+b(z)U+I(z)e_i+\mathcal B_q(z)e_b,
$$
$$
a_0=a_1=0,\quad b_0=1,\quad
I=j_2z^2+j_3z^3+j_4z^4+j_5z^5,\quad
\mathcal B_q=f_4z^4(1+\rho z).
\tag{7}
$$
a1=0 使用 (2) 的原来源。
独立 f5 时另保 ef=f5-rho f4，不免费删去。
原 P2/P4 已付
$$
\beta=6\alpha s,\quad
\kappa_E=-\frac{\lambda}{2v_\omega},\quad
\ell=3B\kappa_E,\quad
j_2=q/\beta,\quad f_4=-q^2/(4\beta\ell).
\tag{8}
$$
所以 j2、f4、kappaE、ell 都是实际旧单位。
这里不再次把已用的 P2 计作另一二次。

沿 4270 记
$$
M=d_i,\quad z_i=-(DU)_i,\quad r_i=(DE)_i/2,\quad
\mathfrak p=\tau(dE)/2,\quad j=C_N(1,U).
\tag{9}
$$
ri、zi 是真实收缩；不能与原 r=2u-1 或查询 z 混同。
原 Hnu 是
$$
H_\nu=[z^\nu]\{N_G(\widehat q)+\chi\widehat k^2\},\qquad
\widehat k=z^2(k_3+k_2z+k_1z^2+k_0z^3).
\tag{10}
$$
Hnu 与未归一原源的差，始终按 4270(40)(41) 和共同尺度返回。

## 3. H2 之后的三个真实 Gram 标量

为避免与 simple c 权混记，设
$$
\mathfrak c=a_2/j_2,\quad \kappa_c=2-\mathfrak c/\alpha,\quad
\mu=\lambda+\mathfrak c/s,
$$
$$
\delta_3=a_3-\mathfrak c j_3,\quad
\delta_4=a_4-\mathfrak c j_4,\quad
\delta_5=a_5-\mathfrak c j_5.
\tag{11}
$$
以下 c 下标只是这个查询标量，不是另一个活动点。

完整 CN 直接给
$$
L_i=C_N(U,e_i)=\alpha(h-z_i/2),\qquad
h=M-2F-2j,
$$
$$
e_L=L_i+\mathfrak c j
=\frac{H_2-(2b_2+b_1^2)H_0}{j_2}.
\tag{12}
$$
故在 eL=0 主式中，
$$
h=z_i/2-j\mathfrak c/\alpha,
$$
$$
F=\frac{\omega z_i}{2}
+\frac{\omega(z_i-r_i)}{B\lambda}+\omega j\kappa_c,\qquad
M=2F+z_i/2+j\kappa_c.
\tag{13}
$$
H3 的完整恢复仍为
$$
j\delta_3=H_3-(2b_3+2b_1b_2)H_0
-(j_3+b_1j_2)e_L.
\tag{14}
$$
因此 delta3 是实际低 H 相容，未被当作自由新方程。

未取商的费用可就地写出。
令 epsilonF=F-alpha[M+(zi-ri)/(B lambda)]，
它正是 4270(16) 的 H0/self 组合。
把 (13) 的右侧记 Fstar、Mstar、hstar，则
$$
F-F_{\rm star}=\frac{e_L+\epsilon F}{s},\qquad
M-M_{\rm star}=2(F-F_{\rm star})+\frac{e_L}{\alpha},\qquad
h-h_{\rm star}=\frac{e_L}{\alpha}.
\tag{15}
$$
仍在准确权/矩呈示中，这三个等式是字面式；
所有其余定义差在第 12 节以固定有限差商加入。

## 4. 从实际 Lb 和 Ne 得到 ri 的旧单位头

设
$$
L_b=C_N(U,e_b),\qquad N_e=N_G(e_i+\mathfrak c1),\qquad
\vartheta=\frac{\alpha s v_\omega}{B\lambda}=-\frac{\beta}{4\ell}.
$$
实际 f4 比例尚未替换时，完整保
$$
\epsilon_\vartheta=\frac{f_4}{j_2^2}-\vartheta
=\frac{P_4}{\ell j_2^2},\qquad
P_4=\ell f_4+\beta j_2^2/4.
\tag{16}
$$
此处 P4 是同一归一原系数；raw 倍率/ell/β 定义差另按第 12 节返回。
真实原式逐项给
$$
\frac{L_b}{a_b}=(t-1)d_b-tF-2j+\frac{(DU)_b}{2},
$$
$$
N_e=\frac{\alpha s}{2}(M-F)
+\frac{\mathfrak c\alpha}{2}(M-2F)+\frac{\alpha^2}{4}G_{ii}.
\tag{17}
$$
第二式最后的 self 项不能在独立 Gii 呈示中删去。

先把 (13) 与真实零 self 放入 (17)。
记
$$
L_c=a_b[2t^2-5t+2+(1+2\omega)t(t-1)\mathfrak c],
$$
$$
K_c=\vartheta L_c+\frac{\alpha}{2}(s\lambda+\mathfrak c)\kappa_c,
$$
$$
\mathcal h_r=\frac{\alpha s\omega}{B\lambda},\qquad
R_z=\mathcal h_r+\frac{\alpha}{4}[s(1+3\omega)+\mathfrak c].
\tag{18}
$$
则完整收项为
$$
L_b=jL_c+\frac{\omega}{2v_\omega}
[(1+B\lambda)z_i-r_i],
$$
$$
N_e=\frac{\alpha}{4}(s\lambda+\mathfrak c)z_i
+\frac{\alpha s\omega}{2B\lambda}(z_i-r_i)
+\frac{\alpha}{2}(s\lambda+\mathfrak c)j\kappa_c,
$$
$$
\boxed{\vartheta L_b+N_e=R_z z_i-\mathcal h_r r_i+jK_c.}
\tag{19}
$$
hr 只含原 alpha,s,omega,B,lambda；它是真正已付单位。

为直接校验第一行，可用
$$
d_b=2F+2j(t-1)+\frac{\mathfrak p}{B}t(t-2)-\omega th,
$$
$$
(DU)_b\big|_{\mathfrak p=0}
=2(2-t)(F+j)-\frac{2\omega(1+2\omega)}{v_\omega}(r_i-z_i)
+\omega tz_i.
\tag{20}
$$
pfrak 项在 Lb 中字面相消；
其系数等于 ab t[3/(t+1)-2lambda]=0。
这不借某个自由 Gram 参数已经为零。

置
$$
B_4=2b_4+2b_1b_3+b_2^2,\qquad
C_4=j_4+b_1j_3+b_2j_2.
$$
由原完整 H4，定义
$$
\mathcal E_4=H_4-B_4H_0-C_4e_L-jb_1\delta_3.
$$
其真实字面式是
$$
\mathcal E_4=j\delta_4+j_2^2(\vartheta L_b+N_e)
+\chi k_3^2+j_2^2\epsilon_\vartheta L_b.
$$
定义实际原源组合
$$
\mathcal E_4^\circ=\mathcal E_4-j_2^2\epsilon_\vartheta L_b.
\tag{21}
$$
这一步完整保 P4 的普通费用，不能把实际 f4 比例免费替换。
在主式中令
$$
r_1=\frac{R_z}{\mathcal h_r}
=1+\frac{B\lambda}{4\omega}(\mu+2\omega),
$$
$$
r_0=\frac{jK_c+(j\delta_4+\chi k_3^2)/j_2^2}{\mathcal h_r}.
\tag{22}
$$
则
$$
\boxed{r_i-r_1z_i-r_0=-\frac{\mathcal E_4^\circ}{j_2^2\mathcal h_r}.}
\tag{23}
$$
特别负号固定；没有反任何一个单 mean 头。

若在 (19) 前保完整差
epsilonLb=Lb-Lb,star、epsilonNe=Ne-Ne,star，则 (23) 精确改为
$$
r_i-r_1z_i-r_0
=-\frac{\mathcal E_4^\circ-j_2^2(\vartheta\epsilon L_b+\epsilon N_e)}
{j_2^2\mathcal h_r}.
\tag{24}
$$
这两个差由 (15)(17)、4270 全 epsilonD 和 self 项逐项定义；
第 12 节给完整组合，不以一个零商等式冒充未取商身份。

## 5. Da 比例使整个 Gram 只剩 chi、zi、pfrak

原位置付款给 k3、rho-nu 普通单位。沿 4270(46)–(52)，
$$
D_a=\delta_5-\rho\delta_4
=a_5-\rho a_4-\frac{j_5-\rho j_4}{j_2}a_2,
$$
$$
jD_a=\frac23\chi k_3^2(\rho-\nu)+R_{Da},\qquad R_{Da}\in\mathfrak J.
\tag{25}
$$
RDa 是该篇完整 H5/H4、eL、delta3、e3、ef、
Erho、ek2 与原尺度费用的指定普通组合。

定义
$$
j_Q=\frac{2k_3^2(\rho-\nu)}{3D_a},\qquad
r_\chi=\frac{j_QK_c+(j_Q\delta_4+k_3^2)/j_2^2}{\mathcal h_r}.
\tag{26}
$$
jQ 也只是原单位的乘除。
准确误差首先是 j-chi jQ=RDa/Da。
依 (24)，其次为 ri-r1 zi-chi rchi 的原有限组合。

令
$$
F_\chi=-\frac{\omega r_\chi}{B\lambda}+\omega j_Q\kappa_c,\quad
M_\chi=2F_\chi+j_Q\kappa_c,\quad
h_\chi=-j_Q\mathfrak c/\alpha.
\tag{27}
$$
于是主式成为
$$
j=\chi j_Q,\quad r_i=r_1z_i+\chi r_\chi,\quad
F=-\frac{\mu}{4}z_i+\chi F_\chi,
$$
$$
M=\frac{1-\mu}{2}z_i+\chi M_\chi,\qquad
h=z_i/2+\chi h_\chi.
\tag{28}
$$
每个差均由 (15)(24)(25) 普通返回，不倒 F、M、ri 或 zi。

真实 D 在基 (4) 中为
$$
\mathcal D=\chi\mathcal D_\chi+z_i\mathcal D_z
+\mathfrak p\mathcal D_1+\epsilon\mathcal D.
\tag{29}
$$
这里 epsilonD 包含 4270(17) 与本节全部新的线性替换差。
三个方向完整为
$$
\mathcal D_\chi=
\begin{pmatrix}
2F_\chi-2j_Q&4F_\chi+4j_Q&-2\omega r_\chi/\lambda&2\omega h_\chi\\
2j_Q&-2F_\chi-2j_Q&2\omega r_\chi/\lambda&-\omega h_\chi\\
0&\omega r_\chi/(B\lambda)&4j_Q&\omega r_\chi/(B\lambda)\\
h_\chi&0&2r_\chi/\lambda&0
\end{pmatrix},
$$
$$
\mathcal D_z=
\begin{pmatrix}
-\mu/2&-\mu&-B(\mu+2\omega)/2&2\omega\\
0&\mu/2&B(\mu+2\omega)/2&-3\omega/2\\
0&(\mu+2\omega)/4&-2\omega&\omega/B+(\mu+2\omega)/4\\
1/2&-1&2+B(\mu+2\omega)/(2\omega)&2\omega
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
\tag{30}
$$
这些有限矩阵保全部六真实边；没有先取任一边零。

可用两个方向的完整二次式独立核查：
对 V=x0·1+x1U+x2E+x3W，
$$
N_{\mathcal D_1}(V)=x_2(x_0-2\omega x_3+4B\lambda x_2),
$$
$$
\begin{aligned}
N_{\mathcal D_z}(V)={}&\frac\omega4x_0x_3
+\frac{B(\mu-2\omega)}4x_1x_2
-\frac{B(\mu+4\omega)}4x_2^2\\
&+\left[\omega+\frac B4(\mu+2\omega+4\omega^2)\right]x_2x_3
+\frac{\omega(2-\mu)}8x_3^2.
\end{aligned}
\tag{31}
$$
N_Dchi 则直接由完整 (6)(30) 定义；没有省去 trace 项。

式 (30) 每个方向均 H 配对自伴随，转回点值坐标的 G 对称且零对角。
它们还字面满足
$$
\begin{array}{c|ccc}
 &\mathcal D_\chi&\mathcal D_z&\mathcal D_1\\ \hline
N(U)&0&0&0\\
C_N(1,U)&j_Q&0&0\\
-(DU)_i&0&1&0
\end{array}.
\tag{32}
$$
这些是直接矩阵身份，不是给自由 G 附加的假设。

## 6. 四高 H 的短组合恢复最后的 pfrak

定义真实有限系数
$$
A^\chi_\nu=[z^\nu]\{N_{\mathcal D_\chi}(\widehat q)+\widehat k^2\},
\quad A^z_\nu=[z^\nu]N_{\mathcal D_z}(\widehat q),
\quad d_\nu=[z^\nu]N_{\mathcal D_1}(\widehat q).
\tag{33}
$$
它们是 (6)(7)(30) 的实际多项式系数，不引入新抽象 N。

为逐项形成它们，qhat 在基 (4) 的坐标恰为
$$
\begin{aligned}
x_0&=a+a_b(2-t)\mathcal B_q,\\
x_1&=b+\alpha I+a_b(t-1)\mathcal B_q,\\
x_2&=\kappa_E\mathcal B_q,\qquad
x_3=sI-a_bt\mathcal B_q.
\end{aligned}
\tag{34}
$$
特别不能把 alpha I 再放进 x0。
式 (31)(34) 已给 Dz 和 D1 的全部实际 N 系数；
Dchi 同样用完整 (6)，不会删除某个自项或 trace 项。

设
$$
c_4=\kappa_Ef_4,\qquad K_q=(j_5-\rho j_4)/j_2.
$$
令 T=a-2alpha I+2alpha Bq，Tnu 为其系数。
则
$$
\begin{aligned}
d_6&=c_4T_2,&d_7&=c_4(T_3+\rho T_2),\\
d_8&=c_4(T_4+\rho T_3),&
d_9&=c_4(T_5+\rho T_4),\quad d_{10}=c_4\rho T_5.
\end{aligned}
$$
因此
$$
d_9-2\rho d_8+2\rho^2d_7-(2\rho^3+K_q)d_6=c_4D_a.
\tag{35}
$$
此处使用原实际 a，而不是免费替成某个低 H 零商的 a*。
独立 ef、a1 或 inverse 误差沿 (7)(8)(25) 保留。

取
$$
(\xi_6,\xi_7,\xi_8,\xi_9)
=\frac{(-(2\rho^3+K_q),\,2\rho^2,\,-2\rho,\,1)}
{c_4D_a}.
\tag{36}
$$
两个分母由原 (8) 与 4270 Da 付款；没有反 d6、d7、d8 或 d9。

定义
$$
p_\chi=-\sum_{\nu=6}^9\xi_\nu A^\chi_\nu,\qquad
p_z=-\sum_{\nu=6}^9\xi_\nu A^z_\nu.
\tag{37}
$$
由 N 对 G 的线性，
$$
\mathfrak p=\chi p_\chi+z_i p_z+\epsilon p.
\tag{38}
$$
确切地，若 Hnu=chi Achi_nu+zi Az_nu+pfrak dnu+epsilonHnu，
并令 epsilonrec=1-sum xi_nu dnu，则
$$
\epsilon p=
\sum_{\nu=6}^9\xi_\nu(H_\nu-\epsilon H_\nu)
+\mathfrak p\,\epsilon_{\rm rec}.
\tag{39}
$$
epsilonHnu 和 epsilonrec 都有第 12 节的指定原标签。
这是一次真正的普通恢复，而不是只说该四头在域上不全零。

置
$$
\overline{\mathcal D}_\chi=\mathcal D_\chi+p_\chi\mathcal D_1,\qquad
\overline{\mathcal D}_z=\mathcal D_z+p_z\mathcal D_1.
\tag{40}
$$
则全部真实 Gram 为
$$
\mathcal D=\chi\overline{\mathcal D}_\chi
+z_i\overline{\mathcal D}_z+\epsilon\mathcal D_{\rm tot},
$$
$$
\epsilon\mathcal D_{\rm tot}=\epsilon\mathcal D+\epsilon p\,\mathcal D_1.
\tag{41}
$$
pchi、pz 只依赖实际查询、权、固定 K 与原已付比例；
不再含待恢复的 Gram 坐标。

在准确比较模型中，转回点值矩阵
$$
G_\chi=\mathcal V\overline{\mathcal D}_\chi
\mathcal V^{-1}\operatorname{diag}(a)^{-1},\qquad
G_z=\mathcal V\overline{\mathcal D}_z
\mathcal V^{-1}\operatorname{diag}(a)^{-1}.
\tag{42}
$$
它们对称且零对角。
实际基逆与定义差不免费使用，见第 12 节。

## 7. 六边模上的两个真实收缩与 split 投影

在对称零对角六边模 mathcalE=R^6 上定义
$$
\mathcal J(G)=\frac12\sum_{a<b}a_aa_b(U_a+U_b-2)G_{ab},
$$
$$
\mathcal Z(G)=-\sum_{l\ne i}a_lU_lG_{il}.
\tag{43}
$$
前式正是 CN(1,U)，后式正是 -(DU)i；
不是另取无权 trace。
若 self 暂独立，其补项分别为
sum_l a_l²(U_l-1)Gll/2 和 -alpha Ui Gii。

由 (32)(40)，字面
$$
\mathcal J(G_\chi)=j_Q,\quad \mathcal Z(G_\chi)=0,\qquad
\mathcal J(G_z)=0,\quad\mathcal Z(G_z)=1.
\tag{44}
$$
令
$$
A_G=G_\chi/j_Q,\qquad B_G=G_z,\qquad
\Pi G=A_G\mathcal J(G)+B_G\mathcal Z(G).
\tag{45}
$$
所以
$$
\Pi^2=\Pi,\qquad
\mathcal E=RA_G\oplus RB_G\oplus
\ker(\mathcal J,\mathcal Z).
\tag{46}
$$
这是原系数环上的明确 split 关系，两个方向的右逆已由 (44) 给出；
不只是分式域秩为二。

其适用系数环保原查询、权关系及已有普通单位。
实际权/基尚独立时，(44) 的差按第 12 节返回，
不会把在自由无约束权环中不成立的式子预称字面。

## 8. 真实 K 给两系数，六边普通缩成四边

令
$$
Z_l=\Gamma_l v_5(x_l,y_l),\qquad
G^K_{ab}=K(Z_a,Z_b)\quad(a\ne b).
\tag{47}
$$
以 G^K 表示将这六条实际边放入对称零对角矩阵。
原自然矩阵的四个自项 K(Zl,Zl) 单独保为真实定义/RNC 费用，
而不是从原环免费删除。

定义
$$
j_K=\mathcal J(G^K),\qquad z_K=\mathcal Z(G^K),\qquad
\chi_K=j_K/j_Q,
$$
$$
G_{\rm pos}=A_Gj_K+B_Gz_K
=\chi_KG_\chi+z_KG_z.
\tag{48}
$$
这些是同一实际位置、Gamma、权与 K 的确定表达式。
没有选根、裸位置 norm 逆或新增单边逆。

若 epsilonjK=j-jK，(25) 给
$$
\chi-\chi_K=\frac{\epsilon j_K-R_{Da}/D_a}{j_Q}.
\tag{49}
$$
同时 zi-zK 是真实 K 定义与 i-self 的原差。
因此
$$
G-G_{\rm pos}\in\mathfrak J
\tag{50}
$$
逐项具有 (15)(24)(25)(39)(49) 和真实 K 定义的有限乘子。
(50) 本身不把 G^K=Gpos 自动当作已满足；下面正保这些实际相容。

令六条残差
$$
\mathcal K_{ab}=G^K_{ab}-(G_{\rm pos})_{ab}.
\tag{51}
$$
由 (45)(48)，两个真实收缩字面为零：
mathcalJ(mathcalK)=mathcalZ(mathcalK)=0。
故这些六残差位于明确的 rank4 直和项。

沿父稿原坐标
$$
r=2u-1,\quad
U_i=2,\ U_b=-2/r,\ U_c=2(u-v)/r,\ U_d=2(u+v)/r.
\tag{52}
$$
它们满足
$$
U_c+U_d-2=2/r,\quad
U_b+U_c-2=-U_d,\quad
U_b+U_d-2=-U_c.
\tag{53}
$$
因此完整普通恢复是
$$
\boxed{\mathcal K_{ib}
=-\frac{a_cU_c\mathcal K_{ic}+a_dU_d\mathcal K_{id}}{a_bU_b},}
$$
$$
\boxed{\mathcal K_{cd}
=\frac{ra_b}{2}\left(
\frac{U_d}{a_d}\mathcal K_{bc}
+\frac{U_c}{a_c}\mathcal K_{bd}\right).}
\tag{54}
$$
只用原 a_b,a_c,a_d、r、Ub 逆。
两个对应枢轴为 -ab Ub 和 ac ad/r，均是实际旧单位。

于是六条实际 K 相容与以下四条普通等价：
$$
\boxed{\mathcal K_{ic},\quad\mathcal K_{id},\quad
\mathcal K_{bc},\quad\mathcal K_{bd}.}
\tag{55}
$$
这四条作为原位置源全部保留。
rank4 指六边模中的直和项秩，不表示四个实际位置函数独立。

如果基/坐标尚未匹配，置
thetaJ=mathcalJ(mathcalK)、thetaZ=mathcalZ(mathcalK)。
精确的未取商修正式为
$$
\mathcal K_{ib}
=-\frac{a_cU_c\mathcal K_{ic}+a_dU_d\mathcal K_{id}
+\theta_Z}{a_bU_b},
$$
$$
\mathcal K_{cd}
=\frac{ra_b}{2}\left(
\frac{U_d}{a_d}\mathcal K_{bc}
+\frac{U_c}{a_c}\mathcal K_{bd}\right)
+\frac{r}{a_ca_d}\left(\theta_J+\frac\alpha2\theta_Z\right).
\tag{56}
$$
thetaJ/thetaZ 是 (44)(47)(48) 的有限定义差；
不得以“六边秩只有四”省掉它们。

## 9. 同一实际 P6、四个高 H 和四 mean

记 C6=[z6]P(qhat)，原 FP6=C6+chi k3³。
同一真实位置源为
$$
\boxed{\mathcal P_6^{\rm pos}
=2(\rho-\nu)C_6+3D_a k_3 j_K.}
\tag{57}
$$
完整普通来源字面为
$$
\mathcal P_6^{\rm pos}
=2(\rho-\nu)F_{P6}+3k_3R_{Da}
+3D_a k_3(j_K-j).
\tag{58}
$$
所以不是从必要有限核猜出的新消元行。
未证明它在其它原位置关系商中非零；也没有把它称作额外独立方程。

用 (48) 同点定义全部模型残差
$$
\mathcal P_\nu=[z^\nu]\{P(\widehat q)+\chi_K\widehat k^3\},
\quad 0\le\nu\le15,
$$
$$
\mathcal H_\nu=[z^\nu]\{N_{G_{\rm pos}}(\widehat q)
+\chi_K\widehat k^2\},\quad 0\le\nu\le10,
$$
$$
\mathcal M_l=E_l(G_{\rm pos}),\quad l=i,b,c,d.
\tag{59}
$$
所有这些式子用同一 qhat、chiK、Gpos 和实际权。
式 (57) 是 2(rho-nu)Pcal6，故与这唯一原 P6 相同；
不把它重复计成第二个来源。

原 (7)(11)(22)(26) 的构造给
$$
\mathcal H_0=\mathcal H_1=\mathcal H_2=0,\qquad
\mathcal H_3=\chi_K j_Q\delta_3.
\tag{60}
$$
Hcal4 是 chiK jQ b1 delta3 加上 (16) 的
j2² epsilonvartheta·Lb 完整 P4 费用；
Hcal5 用 4270(47)(49) 返回 delta3、e3、ef、Erho、ek2 及 Hcal4。
这里 e3=2j3-(rho+b1)j2 仍由原 P4/P5 返回，
不是新增一个裸矩条件。
若任一实际定义暂独立，(60) 的相应差照第 12 节保留。

高五行由 (35)–(40) 还满足字面式
$$
\boxed{\mathcal H_9
=(2\rho^3+K_q)\mathcal H_6
-2\rho^2\mathcal H_7+2\rho\mathcal H_8.}
\tag{61}
$$
因此高五 H 与
$$
\mathcal H_6,\quad\mathcal H_7,\quad
\mathcal H_8,\quad\mathcal H_{10}
\tag{62}
$$
普通等价。
此处用的是完整短组合，不是把某一个 dnu 宣为单位。
未取商时还保 (39) 的 epsilonrec/epsilonH 与 (49) 的替换差。

四 mean 在 (59) 中一个也不删除。
若暂用中间两个真实变量 chi、zi，它们完整齐次二次为
$$
E_l(\chi G_\chi+z_iG_z)
=\chi^2E_l(G_\chi)+\chi z_i\,
\mathcal B_{E,l}(G_\chi,G_z)+z_i^2E_l(G_z),
\tag{63}
$$
其中 BE 是 (6) 的未除二对称交叉项。
具体完整交叉系数为
$$
\begin{aligned}
\mathcal B_{E,l}(A,B)={}&2\sum_m a_mA_{lm}B_{lm}
-2(D_A d_B+D_B d_A)_l\\
&-4(d_A)_l(d_B)_l
+4F_A(d_B)_l+4F_B(d_A)_l.
\end{aligned}
\tag{64}
$$
这只是保真计算公式，不反任一二次头。
把 chi、zi 换成实际 chiK、zK 后才得到 (59) 的同点四 mean。

## 10. 完整普通双向，不把恢复后的相容当作免费成立

本节说明新呈示的精确使用方式。
所有 ring 仍保真实查询和实际 K/Gamma、权、position、尺度的原定义；
只添已经具有原普通逆的单位。
不是在任意自由六边上丢掉原几何定义。

从原 J 到新模型的有限顺序是：

1. 用 4268 原 j 见证及 H1 返回 a1。
2. 用 H2/H3 的 (12)(14)、完整 H0/self 表得到 (13)(15)。
3. 用实际 P4 费用 (16) 与完整 H4 得 (24)，返回 ri。
4. 用完整 Da/H5 身份 (25) 返回 j-chi jQ。
5. 用 (35)(39) 返回 pfrak。
6. 用真实 K 定义返回 zi-zK、j-jK；
   由 (49) 返回 chi-chiK，再返回全部 (50)。
7. 对每个其余源作同点有限代入。

每一步都是前一步原生成元的普通线性组合；
没有取根、取 radical 或把一个幂零元素直接置零。

反向也完整。先保原位置/查询/尺度/权/RNC 的定义，
令 chi=chiK、G=Gpos，M、zi、ri、pfrak、j 按其真实收缩定义。
保留：

- delta3；
- 四高 H (62)；
- 四 mean (59)；
- 四条 K 残差 (55)；
- 全部真实 P 系数及其余原源，包括 FbarZ。

四 K 用 (54) 返回全部六边定义；
(60) 和完整 H4/H5 身份返回低六 H；
(61) 返回 H9。
因此全部原 P/H/fourmean 在同一点返回。
所有 self、Ev、ef、e3、Erho、ek2 或 raw 定义仍独立时，
必须同时加入第 12 节所列的原费用；没有先删它们再称双向。

特别 chi 的原实际尺度仍由
$$
\eta^3=\chi_K,\qquad
m=\tau_0^2/\eta,\quad s_{\rm act}=\tau_0/\eta,\quad
\gamma_l=s_{\rm act}\Gamma_l
\tag{65}
$$
完整恢复。
这是整个首一三次，不选择一个立方根；
不把 tau0 任意归一。
所有三根、nil 与两个 primitive 帧都保留。

如果旧二十八行以 Z 与 FbarZ 呈示，
同时保 Z 的原定义和代入 chiK 后的 FbarZ。
不能只保原二十七个 P/H 系数后声称输入完整。

## 11. 真实单位见证、全 primitive 帧和准确有限范围

jQ 的逆明确由原 Da、k3、rho-nu 返回：
$$
j_Q^{-1}=\frac{3D_a}{2k_3^2(\rho-\nu)}
\tag{66}
$$
在已添原单位逆的环中为字面。
在原环中，每个乘积以原逆及其有限误差实现。

令 jj#=1-epsilonj，epsilonjK=j-jK。
在准确 jQ 比例呈示中，可取
$$
\chi_K^\#=j_Qj^\#,\qquad
1-\chi_K\chi_K^\#=\epsilon_j+\epsilon j_K\,j^\#.
\tag{67}
$$
独立 jQ inverse 误差再正乘加入。
所以 chiK 的单位来自原 j 与实际 K 定义；
没有反某个未知位置 norm。
实际 eta 逆也可由 eta² chiK# 与原 eta³-chiK 返回。

本篇额外出现的全部分母可按下列来源逐项核对：

- (12)(14)：原 j2、j；
- (15)(18)(22)：原 alpha,s,omega,B,lambda；
- (16)：原 ell,j2；
- (25)(26)(36)：原 Da,k3,rho-nu,c4；
- (42)：实际四基、四权；
- (48)(49)：已有 jQ；
- (54)(56)：原 ab,ac,ad,r、Ub；
- 原 Gamma、K、Sym5 和实际点差：沿 4244/4248/4270 的同一付款。

未使用 F、ri、zi、单 mean 头、单高 H 头或新的 Gram minor 逆。

当前 qhat 专指 4244§3(6) 的同一当前 primitive 帧与归一：
$$
\mathcal Q=\operatorname{diag}(\Gamma)V^tKJ_{\rm rev}.
\tag{68}
$$
若从旧正向 raw 系数 Qraw 出发，4270(22a)(22b) 保
$$
s_{\rm act}^{-1}Q_{\rm raw}S J_{\rm rev}
=\mathcal Q+\mathcal E_q,\qquad
\mathcal R_{\rm raw}=s_{\rm act}^{-1}S J_{\rm rev}\mathcal R.
\tag{69}
$$
S=Sym5(M)，K/Gamma 已在同一个当前帧；
不得在 (68) 中又乘一次 S。
同一四列 primitive 对偶和实际 Gamma 给 QR=I 的原误差。
因此旧 i 在无穷的端也不遗漏。

位置有限界仍严格是 4248 已明列的坐标商。
它先保完整 (w,nu) Artin 支持、实际 i 二次及完整有序三 rest 根，
位置部分至多 2916；
再保整个 v 二次和 eta 三次。
在固定实际 tau0 的同一 Artin 底纤维上，完整列出的位置、
比值、Gram 和幅度坐标仍至多
$$
2916\cdot2\cdot3=17496
\tag{70}
$$
生成，或长度至多 17496 乘底环长度。
本篇把 Gram 和 chi 明确恢复为实际位置表达式，没有增加新的代数次数。
它不重算这个界，不称支持局部化后仍全局自由，
不计未列出的矩阵轨道或任意外部尺度。

(57)(55)(62)(59) 是继续施加的真实相容。
上述必要有限环境本身不因此成为原物理解集，也不因此为空。

## 12. 全部未取商误差与有限原乘子

### 12.1 固定有限差商规则

为使每个“差”具有确定原标签，先固定变量顺序：
原权/矩，实际四基及其逆，K/Sym5/Gamma/query，
chi/k 和尺度，四 self，M/zi/ri/pfrak/j，
a1、ef、eL、delta3、epsilonvartheta，
然后 j、ri、pfrak、chi、G 的本篇恢复。

对任一多项式 f，沿此顺序逐坐标替换 x_l→x_l*。
每个差精确取
$$
f(\ldots,x_l,\ldots)-f(\ldots,x_l^*,\ldots)
=(x_l-x_l^*)\sum_{n\ge1}f_n
\sum_{h=0}^{n-1}x_l^{\,n-1-h}(x_l^*)^h.
\tag{71}
$$
它是有限多项式。
每个已付逆用
$$
x^{-1}-(x^*)^{-1}=(x^*-x)/(xx^*)
\tag{72}
$$
及各自原逆误差返回。
有限矩阵乘积按固定因子顺序用相同 telescoping。
这是完整普通乘子定义；没有无限级数。

原矩误差 e=Ev/r² 满足
tauU²=2+2e、tauU³=4+6e。
更高矩按同一实际三次关系递推；
先对原 v 首一关系做有限正除，保全部 e²/e³。
本篇的 (3)–(6)、(32)(44) 均如此从实际权/基回填。
不能因为最后在 Ev=0 展示，就删掉原 Ev 标签。

### 12.2 原 H0/self 的完整输入

令 TX=Tr(MX D)=sum_l al X_l Gll，X=1,U,E,W，n=H0。
在准确矩/权呈示中，4270(16) 是
$$
\begin{aligned}
B\lambda(1+2\omega)\epsilon F={}&(1+2\omega)n
+\frac{B\lambda^2}{2}T_1-\frac\lambda4T_E\\
&+\left[\frac{\omega(1-B\lambda)}2-\frac14\right]T_U
+\frac{1-B\lambda}{2}T_W.
\end{aligned}
\tag{73}
$$
T_U+T_W/omega=Gii。
相应完整 epsilonD 就是该篇 (17) 的十六项，
由 n、epsilonF、四 TX、Gii 返回。
先加本篇 (15) 的 F/M/h 线性差，再以 (30) 的有限矩阵替换，
才得到 (29) 的 epsilonD。

在 (24) 中，准确取
$$
\epsilon L_b=a_b\left[(t-1)\epsilon d_b-t\epsilon F_\star
+\frac12(\epsilon DU)_b\right],
$$
$$
\epsilon N_e=
\frac{\alpha s}{2}(\epsilon M_\star-\epsilon F_\star)
+\frac{\mathfrak c\alpha}{2}(\epsilon M_\star-2\epsilon F_\star)
+\frac{\alpha^2}{4}G_{ii}.
\tag{74}
$$
这里 epsilonFstar=F-Fstar、epsilonMstar=M-Mstar；
epsilondb、epsilonDUb 取实际 D 减本篇同一星值比较矩阵。
因此 (74) 的每项由 (15)(73) 和原 self 返回。
权/Ui/独立 c 定义差继续用 (71) 加入。

epsilonvartheta 单独按 (16) 返回 P4，
不得把它吸收为没有来源的“矩误差”。
若 q、beta、ell 或归一 P4 暂独立，
同一条 (71) 再保它们的原低 jet 定义。

### 12.3 Da 的完整原回返

令 kappa=rho+b1，
B5=2b5+2b1b4+2b2b3、
C5=j5+b1j4+b2j3+b3j2。
记 Ji=CN(1,ei)，e3=2j3-kappa j2。
完整 RDa 精确为
$$
\begin{aligned}
R_{Da}={}&H_5-\kappa H_4-n(B_5-\kappa B_4)
-e_L(C_5-\kappa C_4)\\
&-\delta_3[j(b_2-\kappa b_1)+j_2J_i]
-j_2e_3N_e-e_fL_b\\
&-\chi k_3(2e_{k2}-k_3E_\rho/3),
\end{aligned}
\tag{75}
$$
再加同一 a1/raw 定义费用。
其中
$$
e_3=\frac4{\beta j_2}
[P_5-(\rho+2b_1)P_4-\ell e_f],
$$
$$
E_\rho=\rho+3b_1-6a_w/b_w+2\nu,\qquad
e_{k2}=k_2-(a_w/b_w)k_3,
$$
$$
a_w=12-6w-2w^2,\qquad b_w=w(w-2)(w+6).
\tag{76}
$$
这些是 4248 原方向/实际 K 与 P4/P5 的确切来源。
rho-nu 的逆沿原 Hankel 差行列式和真实三 rest 点付款；
不把它迁到自由 nu 环。

所有 Hnu 在 (75) 中先以“原归一源减完整定义误差”替入。
这固定了 (25)(49)(58) 的正负号和 raw 标签。

### 12.4 N/P/mean、真实 K 与 self 的完整差

若 Gact=Gcal+DeltaG、qact=qcal+Deltaq，
N 的完整差是
$$
C_{N,Gcal}(qcal,\Delta q)+N_{Gcal}(\Delta q)
+N_{\Delta G}(qcal+\Delta q).
\tag{77}
$$
P 的完整差为
$$
3T_P(qcal,qcal,\Delta q)+3T_P(qcal,\Delta q,\Delta q)+P(\Delta q).
\tag{78}
$$
chi khat²/chi khat³ 再用同一有限差商，
所以 chi 的实际平方/立方定义误差不丢失。

对 mean 置 DeltaD=DeltaG diag(a)、Deltad=DeltaD1、
DeltaF=tau(Deltad)/2，则固定权的全部差是
$$
\begin{aligned}
E_l(Gcal+\Delta G)-E_l(Gcal)={}&
2\sum_m a_mGcal_{lm}\Delta G_{lm}
+\sum_m a_m(\Delta G_{lm})^2\\
&-2(Dcal\Delta d+\Delta Ddcal+\Delta D\Delta d)_l\\
&-4dcal_l\Delta d_l-2(\Delta d_l)^2\\
&+4Fcal\Delta d_l+4\Delta Fdcal_l+4\Delta F\Delta d_l.
\end{aligned}
\tag{79}
$$
权差再用 (71)。
没有删掉平方、交叉项或把 comparison D 的性质当作原 raw 关系。

真实边若各自独立，准确写
$$
\epsilon^K_{ab}=G_{ab}-\Gamma_a\Gamma_bK(v_a,v_b),
\quad
\epsilon^K_{aa}=G_{aa}-K(Z_a,Z_a).
\tag{80}
$$
Gii、其它三 self 各有同点 RNC/定义来源；
将自然 K 矩阵改成 (47) 的零对角矩阵时，完整保
$$
j-j_K=\sum_l\frac{a_l^2(U_l-1)}2G_{ll}
+\mathcal J(\epsilon^K_{\rm off}),
$$
$$
z_i-z_K=-\alpha U_iG_{ii}
-\sum_{l\ne i}a_lU_l\epsilon^K_{il},
\tag{81}
$$
另加原 j、zi、Ui 的独立定义差。
所以 (49)(50)(56) 真正回原边与 self 标签。

原 chi=eta³、m=tau0²/eta、sact=m/gammaw 的全部费用
沿 4244§11.5(56a) 与 4270§11 同点运输。
P/H 分别保实际 sact³/sact⁴ 倍率；
原 m、原 R 项及所有 raw 定义差不因本篇消去 Gram 坐标而消失。

最后，把 (15)(24)(39)(49)(81) 逐条代回 (71)–(80)，
即得到原与新每个生成元的有限 ordinary 线性组合。
没有仅在约化零集、自由矩阵、选定根或裸必要商上结束论证。

## 13. 当前结果的边界

本篇实际增加了：

- ri 的明确旧单位系数恢复，含原 P4 比例费用；
- 全 G 的两个实际方向和六边模上的 split 投影；
- 四条实际 K 相容与六边的普通等价；
- 同点纯位置 P6、四高 H 和四 mean 的完整输入。

未证明四条位置行独立，未证明某个新 norm 非零，
未付款单 ri/zi 或单 mean 头，也未关闭整个 J。
所有 17496 范围仅指 (70) 明列的固定 tau0 物理坐标纤维。
此前唯一 FIRST 的成功与失败尾都不在这里重新执行。

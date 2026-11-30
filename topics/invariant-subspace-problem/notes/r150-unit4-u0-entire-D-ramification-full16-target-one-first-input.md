# R150：整 E8 的真实 D 分歧 Q1/Q2——自由16元固定 ordinary 1 首次输入

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 冻结身份、唯一目标与当前执行状态

源 Git blob：84b407b7f48cdd0ae040a7b2fb471ab1a76821ed。  
源字节：50769 B，1178行。  
源 SHA256：e011cd3a4e1b17ad50768db7f0a8c108bf418822e2c7d311f6d8b67820d16b06。

这是一个尚未登记、未执行的新 FIRST。编写和静审只处理文本；没有数学程序、导入、AST、接口试探或 pilot。root 完整审读后才统一真实登记并唯一执行。编号由 root 最终确定；本文不把拟定编号当执行事实。

固定目标只有：
$$
1\ \in\ (Q_2)\subset
\mathcal B_{16}
=\bigl(\mathbb Q[s]/(E/5)\bigr)[\omega]/(q_\omega).
\tag{I1}
$$
先完整形成真 Q2 的全部16个乘法列，再作一次完整 QQ 线性消元。不给 a、eta、h 或其它支持正幂添第二目标，也不因结果改变列序、算法或资源。

若1返回，必须完成实际 E/rho 余商、同三个原根、真实 D 分歧及原 P/H 低阶系数的普通回返后，才声称当前命名 D 分歧整面排除。若1不返回，保全并描述整个有限必要商；不从行列式零推断物理解。

本输入不是4049支撑局部化/S960的后尾，也不是3988旧 hω²、3971旧98列或其它冻结输入的续算。新原条件是实际 D 投影一jet分歧，来源是同一固定 K 的第二个切向极式。

## 2. 精确原范围和已经完成的纯来源

仅在原 rankH4、四个约化单位活动点 A/B/C/D、孤立零点 w、恰三邻、活动 K4、u=0、w 已真实分歧的命名图中，再施 D 的真实投影分歧理想。其它支撑分拆、非 w 分歧面、以及 κjet=0 的另一整面不随本输入自动排除。

主纯证明：

- 《真实 D 投影分歧的固定 K 三根条件——全 E8 两二次式与自由十六元原环境》，final blob f0216de0e3937f5cfdddf085c48a637a02054cf3；14687 B，SHA256 54eb254189236429e2bbe39403257e1e6e12b98e8ba955d1aefd359393106e66，已由 root 4069 发表。
- 真 P14/H9、单位法向头及 D 二三阶 jet，blob 6facc853c51258e17b8316bf981cec938e7bc54f。
- 完整 E8、原 w 二jet分歧与真实中心，blob e6f87be876a60d00f26d2f7e44ad52284d4d6f63。
- 整 E8 上位置差的完整原付款，最终 blob c50469771a6b7aa1779fc2a477a2641d0de692a1。
- 同三根完整 polar/权/实际尺度，blob b4954d04e2df89114e9d7e68d28e647fc5cbd0a8。
- 原 H 平移头 h* 与全部有限 P/H 误差，最终 blob cf942d2daccb8a6a79b1449eb179bf752cba5121。

只重新构造本新目标所需的成功定义和普通来源，不将这种自含运输记作旧目标的新结果。

## 3. 固定 K、全 E8 与 rho 的原来源

使用升幂基0到5，固定原矩阵
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{I2}
$$
程序按完整系数身份检查
$$
K(v(s),v(\rho))=-(\rho-s)^2Q(s,\rho),
$$
其中
$$
Q(s,T)=(s+1)T^3-(3s^2+3s+5)T^2
 +(s^3-3s^2+22s)T+s^3-5s^2.
$$
不把 Q 本身的系数矩阵误作 K。

固定
$$
E=5s^8+50s^7+153s^6-936s^5-2888s^4
 +15936s^3-3392s^2-25472s+9600.
$$
全常数代数为 K8=QQ[s]/(E/5)，不分因子、不选实根或复根。

置
$$
a_0=s+1,\ b_0=-3s^2-3s-5,\ c_0=s^3-3s^2+22s,\ d_0=s^3-5s^2,
$$
$$
D_0=2(b_0^2-3a_0c_0),\qquad L_0=9a_0d_0-b_0c_0,\qquad
R_\rho=D_0\rho-L_0,
$$
$$
U=Q_T(s,\rho),\quad V=Q(s,\rho),\quad W=b_0+3a_0\rho.
$$
完整原恒等式是
$$
R_\rho=WU-9a_0V,
$$
$$
s^2E=C_UU+C_VV,
$$
$$
C_U=W^2U-4a_0U^2+18a_0WV,\qquad
C_V=-4W^3-27a_0^2V.
\tag{I3}
$$
U、V来自原非邻值和真实 w jet，不是新添参数偏导。源把这些身份完整乘回后才作 rho=L0/D0。

每个多项式 F 的实际 rho 次数记 dF。源实际形成
$$
N_F=D_0^{d_F}F(s,L_0/D_0,\omega),\qquad
D_0^{d_F}F-N_F=R_\rho T_F,
\tag{I4}
$$
其中逐项正幂公式
$$
T_F=\sum_j F_j(s,\omega)
 \sum_{r=0}^{j-1}D_0^{d_F-1-r}\rho^{j-1-r}L_0^r
$$
被完整检查。没有以规范代表当实际分母，也没有遗漏 rho 余商。

## 4. 新的实际两行，先全成原来源

实际位置帧
$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st),\qquad
\bar K_{ij}=K(\bar v_i,\bar v_j).
$$
源直接从(I2)和二项系数构造所有 $\bar K_{ij}$，不拟合数值点。

记
$$
A=\bar K_{11},\ B=\bar K_{04},\ C=\bar K_{44},\ T=\bar K_{14},
$$
$$
\epsilon_0=\bar K_{05},\quad
\epsilon_{15}=\bar K_{15},\quad
\epsilon_D=\epsilon_{15}-\omega\epsilon_0,
$$
$$
b_2=\bar K_{12}-\omega\bar K_{02},\quad
b_3=\bar K_{13}-\omega\bar K_{03},\quad H=T-\omega B.
$$
A、B、C在本篇是位置二次型值，不是原活动权。

完整原 w polar：
$$
F_\omega(t)=K(\bar v_1-\omega\bar v_0,\bar v(t))
=t(A+b_2t+b_3t^2+Ht^3)+\epsilon_Dt^5.
\tag{I5}
$$
令 g=A+b2 t+b3 t²+H t³。

固定真实幅度 a=qC/pC，不先倒a。原
$$
p_i=v_i k_i,\quad q_i=v_i l_i,\quad
k_i=[t^5]f_i,\quad l_i=[t^4]f_i,
$$
$$
R_i=p_Cq_i-p_iq_C\quad(i=A,B),\qquad R_C=0.
$$
(RA,RB)正是已刊的真实 D 投影分歧理想，包含相邻 P/H 与全部低项误差的原运输。

真实第二极式
$$
F_a(t)=K(\bar v_4-a\bar v_5,\bar v(t)),
$$
$$
F_a(t_i)=\frac{\kappa_i}{v_ip_C}R_i,\quad
\kappa_i=K(\bar v_0,\bar v(t_i)).
\tag{I6}
$$
三个 ti 全取；ti=1所代表的旧齐次无穷远仍在。ti、两两差、vi、pC、κi均有旧原单位来源。

只加原误差：
$$
\widetilde F_a=F_a+a\epsilon_0+a\epsilon_{15}t.
$$
置 M=AT−Bb2。程序先形成完整多项式
$$
\begin{aligned}
Z_2&=A^2(\bar K_{24}-a\bar K_{25})-Mb_2-ABb_3,\\
Z_3&=A^2(\bar K_{34}-a\bar K_{35})-Mb_3-ABH,\\
Z_4&=A^2C-MH.
\end{aligned}
$$
全部六个系数的精确式是
$$
A^2\widetilde F_a-(Mt+AB)g=t^2(Z_2+Z_3t+Z_4t^2).
\tag{I7}
$$
再定义新源
$$
Q_1=HM-CA^2=-Z_4,
$$
$$
\begin{aligned}
Q_2={}&AH(\bar K_{35}\bar K_{24}-\bar K_{25}\bar K_{34})
       -CA\bar K_{35}b_2\\
&+(CA\bar K_{25}-BH\bar K_{35})b_3+BH^2\bar K_{25}.
\end{aligned}
\tag{I8}
$$
保未取商标签
$$
A Q_2=H(\bar K_{35}Z_2-\bar K_{25}Z_3)
-(\bar K_{35}b_2-\bar K_{25}b_3)Z_4.
\tag{I9}
$$
源检查(I7)–(I9)的全普通系数。没有先施Q1删除其误差，也没有倒未知H或a。

## 5. 全 K8 的付款及真实自由16环境

由自极身份 $\bar K_{02}=-A/2,\bar K_{35}=-C/2$，Q1的omega²头为 AB²/2。主纯稿已在整个 K8支付A/B/C，而非只在物理点集付：

- s、s−2、s+6分别由E的三个非零值9600、13888、1673280；
- rho−s用原Q(s,s)差商；
- B用原E/E′及完整U/V差；
- A的rho=0、2、−6三整面分别有显示常数32、1098、52974及有限rho−a差商。

FIRST依这些已证明单位，固定顺序实际返回 QQ[s] 的完整单位证书：s、s−2、s+6、D0、L0−sD0、A/B/C的实际rho清分母分子，再Q1实际二次头与Q2的实际D0幂分母。每条均保存
$$
u_{\rm actual}\,v+E e=1.
\tag{I10}
$$
不存在未知参数范数求逆或据规范零元删纤维；若这种已证旧付款不能返回，立即记录具体执行错误，不能静默删块。

设(I4)给
$$
N_1=D_0^{d_1}Q_1(s,L_0/D_0,\omega),\quad
N_2=D_0^{d_2}Q_2(s,L_0/D_0,\omega).
$$
用全K8的实际头逆α形成
$$
q_\omega=\operatorname{rem}_E(\alpha N_1)
=\alpha N_1+E V_1,
\tag{I11}
$$
其中ω²头字面为1，s次数小于8；V1完整保存。它与纯稿的2Q1/(AB²)是同一个规范首一式。

又实际保存
$$
D_0^{d_2}\beta+E\beta_E=1.
\tag{I12}
$$
矩阵乘数用 $\beta N_2$，故确是真Q2的类，不是未经说明换成另一个目标。

基底固定为
$$
1,s,\ldots,s^7,\quad\omega,s\omega,\ldots,s^7\omega.
$$
全部8个E分量、omega的所有根及双根厚度在同一自由16元环中。没有先选三根嵌入、没有theta、eta或幅度的新增局部化。

## 6. 唯一线性目标、完整列及精确回乘

按以上顺序一次形成16列
$$
c_j=\operatorname{NF}_{E,q_\omega}(b_j\beta N_2),\quad 0\le j<16.
$$
每列同时保存两个普通商
$$
b_j\beta N_2=W_jq_\omega+E V_j+c_j.
\tag{I13}
$$
先ω首一二次短除，再E/5首一八次短除。第二个商除5才成为E的乘子，源明确处理此常数。

全16列成后才按列0到15、每列首个非零剩余QQ行作固定Gaussian消元。所有枢轴都是非零有理常数，不是底环参数。完整保行变换及逆矩阵，检查其乘回、全部原列和字面目标e0。

若1返回，解向量仍含全部16个基坐标。设
$$
V_{\!Q}=\sum_j x_jb_j,\quad W_1=\sum_jx_jW_j,\quad W_E=\sum_jx_jV_j.
$$
完整返回
$$
V_{\!Q}\beta N_2-1=W_1q_\omega+EW_E.
$$
继(I11)给
$$
1=\mu_1N_1+\mu_2N_2+\mu_EE,
\quad
\mu_1=-W_1\alpha,\ 
\mu_2=V_{\!Q}\beta,\ 
\mu_E=-W_E-W_1V_1.
\tag{I14}
$$
该QQ[s,omega]普通恒等式必须实际全系数为零。不能仅因矩阵显示满秩宣布原图已排。

若1在这个单生成理想，乘Q2必可逆，所以实际秩应16；源把这一一致性也检查。没有第二次搜索或替代目标。

## 7. rho 与 E 的完整反向正乘

令 $T_*=\mu_1T_1+\mu_2T_2$。由(I4)、(I14)精确有
$$
1=\mu_1D_0^{d_1}Q_1+\mu_2D_0^{d_2}Q_2+\mu_EE-R_\rho T_*.
$$
乘s²并用(I3)，再乘Delta³，Delta=rho−s。完整原极式误差为
$$
\epsilon_0=\Delta^2V,\qquad
\epsilon_D=\Delta^3U-(3+\omega)\epsilon_0.
$$
所以得到
$$
\Delta^3s^2=uQ_1+vQ_2+e_D\epsilon_D+e_0\epsilon_0,
\tag{I15}
$$
其中
$$
u=\Delta^3s^2\mu_1D_0^{d_1},\quad
v=\Delta^3s^2\mu_2D_0^{d_2},
$$
$$
e_D=\mu_EC_U-s^2T_*W,\quad
e_0=(3+\omega)e_D+\Delta(\mu_EC_V+9s^2a_0T_*).
$$
各局部恒等式已实际全系数检查；合成长乘子保有限普通DAG，不为存可再生巨大展开再执行别的目标。所有真实多项式叶在运行内完整保存，DAG叶不是只有名称或规范哈希；持久输出只给其hash和profile。

## 8. 同三个实际根，正乘回真实 D 两误差

用(I9)把(I15)乘A。置
$$
C_2=vH\bar K_{35},\quad
C_3=-vH\bar K_{25},\quad
C_4=-Au-v(\bar K_{35}b_2-\bar K_{25}b_3).
$$
得到
$$
A\Delta^3s^2=C_2Z_2+C_3Z_3+C_4Z_4
 +Ae_D\epsilon_D+Ae_0\epsilon_0.
$$

令
$$
Z_{\rm root}=(t_At_Bt_C)^3
 \bigl((t_A-t_B)(t_A-t_C)(t_B-t_C)\bigr)^2.
$$
源实际验证完整3×3 Lagrange矩阵的9条普通乘回。令
$$
d_i=(t_i-t_j)(t_i-t_k),\quad
n_i=C_2t_jt_k-C_3(t_j+t_k)+C_4,\quad
W_i=Z_{\rm root}n_i/d_i .
$$
这里Wi及Wi/ti、Wi/ti²、Wi/ti³全是实际构造的普通多项式余商；没有在未知参数上求逆。公式(I7)与同三个实际值给：
$$
\begin{aligned}
A Z_{\rm root}\Delta^3s^2={}&
 \sum_i A^2\frac{W_i}{t_i^2}F_a(t_i)
-\sum_i(Mt_i+AB)\frac{W_i}{t_i^3}F_\omega(t_i)\\
&+\left(AZ_{\rm root}e_0+
 A^2a\sum_i\frac{W_i}{t_i^2}(1+\omega t_i)\right)\epsilon_0\\
&+\left(AZ_{\rm root}e_D+
 A^2a\sum_i\frac{W_i}{t_i}
 +\sum_i(Mt_i+AB)W_it_i^2\right)\epsilon_D .
\end{aligned}
\tag{I16}
$$
再乘 $p_Cv_Av_Bv_C$，代真实(I6)与a=qC/pC。所得字面目标
$$
W_{\rm pos}=A p_Cv_Av_Bv_C Z_{\rm root}\Delta^3s^2
\tag{I17}
$$
普通返回RA/RB、全部3条Fw及eps0/epsD。RC=0是字面定义pCqC−pCqC；没有删掉C的Fw或其根厚度。

## 9. Fw 的完整原低 jet：实际坐标、矩误差与 lambda 费用

本节修正首次执行前发现的普通来源缺口。旧暂存稿 b3ac709/420d86 的八标签尾仅写了矩商中的一次式；本版保留其字节，不把它记成执行失败。本版增加 Ew/Cw/u0 的有限普通乘子，补全原定义差；K8、Q1/Q2、全部16列、唯一目标1及资源均不改变。

### 9.1 同一物理帧与实际三点坐标

取同一实际物理帧
$$
\boldsymbol v(t)=\gamma_w\bar v(t),\quad
u_i=\gamma_i'\bar v(t_i),\quad
u_D=\gamma_D'\bar v_5.
$$
这里 $\gamma_i'$ 是真实列尺度；已刊共同尺度规范给
$\gamma_i'=\lambda_{\rm sc}\gamma_wv_i/\kappa_i$、
$\gamma_D'=\lambda_{\rm sc}\gamma_w\delta$。
$\lambda_{\rm sc}$ 与下面的内部 $\lambda_{\rm op}$ 不同。
$\kappa_i$ 的逆来自原非零邻边及实际列尺度，不是未知位置范数。

仍按已刊实际 $\gamma$ 规范
$G=G_{\rm phys}/\gamma$、$q_i=K(u_i,\boldsymbol v)/\gamma$。
三邻值是实际 $v_i=U_i/(2m)$，其中 $m=\tau U$ 为定义；
当前命名非邻图上 $U_D=0$，所以
$\tau_\triangle v=1/2$ 精确成立。
非邻值的原标签 $K(w,u_D)$ 仍在终端，不以独立拟合列替换它。

置 $e_i=v_i^2-v_i$。对任意实际三点值 $Z_i$，同一基
$(1,v,e)$ 的准确坐标为
$$
[Z]_0=\sum_i\frac{v_jv_kZ_i}{d_i^v},\qquad
[Z]_1=\sum_i\frac{(1-v_j-v_k)Z_i}{d_i^v},\qquad
[Z]_2=\sum_i\frac{Z_i}{d_i^v},
\quad d_i^v=(v_i-v_j)(v_i-v_k).
\tag{J1}
$$
只除已付原邻值差。源以
$V_v=\prod_{i<j}(v_i-v_j)^2$ 正乘，完整验证九条 cofactor 矩阵身份，保留所有三个根及厚度。

令 $\mathsf A$ 为实际三角内部算子，
$$
s_{\rm op}=\mathsf A1=s_0+s_1v+h_{\rm coef}e,
\qquad T_i=G_{iD}=\alpha+\beta v_i+e_i.
\tag{J2}
$$
$s_0,s_1,h_{\rm coef}$ 是将实际内部度数
$s_{{\rm op},i}=\sum_{j=A,B,C}a_jG_{ij}$ 代入(J1)的三个坐标。
$\alpha,\beta,1$ 是实际 D 列在同一基中的坐标；最后系数1来自旧已付 $\gamma$ 规范，不是新增头的反演。

定义实际内部迹
$$
\lambda_{\rm op}=\tau_\triangle s_{\rm op},\qquad
\eta_{\rm op}=2\tau_\triangle(vs_{\rm op})-\lambda_{\rm op},\qquad
b=\eta_{\rm op}/R,\qquad h_*=b-d\alpha.
\tag{J3}
$$
源中的 lambda_internal、eta_internal、sop0/sop1/hcoef 都是(J1)–(J3)的实际拉回，不是自由辅助参数。

同一真实极式唯一写成
$$
q/(2m)=(A_0+Bv+Ce,D_0),\qquad
x=(A_0-D_0)/B,\quad \zeta=C/B,\quad y=D_0/B.
$$
在0点 $A_0=C=D_0=0,B=1$。
将真实 $q_i'(0)/(2m)$ 代入(J1)，得
$$
(A_0'(0),B'(0),C'(0))=(x_1+y_1,\omega,\zeta_1),
\quad y_1=q_D'(0)/(2m).
\tag{J4}
$$
因此没有随意选取 $x_1,y_1,\zeta_1$，也没有把非原参数偏导添入理想。

**定义误差的普通形式。** 若用独立坐标 $\widehat c$ 书写，
令 $\mathcal E_i=Z_i-\sum_k\widehat c_k(1,v_i,e_i)_k$，
则(J1)正乘给
$$
V_v(\widehat c-c)
=-\,\operatorname{Cof}_v(\mathcal E_A,\mathcal E_B,\mathcal E_C)^{\mathsf T}.
\tag{J5}
$$
任一有限多项式 $f$ 的变化逐坐标用
$f(X)-f(Y)=\sum_k(X_k-Y_k)\mathcal D_kf(X,Y)$ 返回；
$\mathcal D_k$ 是有限差商多项式，不除 $X_k-Y_k$。
本源直接采用实际拉回 $c$，故这些是定义身份而非新的独立方程；
DAG仍保(J5)的全部 cofactor、lambda/eta 定义差及实际值表达式。
若还保独立物理尺度，则其已刊定义差也按同一有限公式运输。
这里的 ordinary 系数环始终是已付旧单位的局部化；不会将坐标里的旧邻值差逆称作新的常数范数逆。

### 9.2 不先施加的矩与 u 误差

以下保留
$$
u=v_A+v_B+v_C-1,\quad z=v_Av_Bv_C,\quad
r_2=\tau_\triangle v^2-\frac12,\quad
r_3=\tau_\triangle v^3-\frac12.
$$
只有 $\tau_\triangle v=1/2$ 是 $m=\tau U$ 的实际定义。
原零点 mean/最高值给精确式
$$
r_2=\frac{E_w}{4m^2},\qquad
r_3=\frac{2\mathcal C_w+3mE_w}{8m^3}.
\tag{J6}
$$
这里 $\mathcal C_w=P(U)=P_0$，因为真实自极式
$\mathcal R(0)=0$；独立保 $\mathcal C_w$ 标签只是明确其原来源，不把它算作额外独立原条件。

令 $\sigma=\sum_{i<j}v_iv_j$。真实三根多项式给
$$
v^3=(1+u)v^2-\sigma v+z,\qquad
\sigma=2nz+u+2(1+u)r_2-2r_3.
\tag{J7}
$$
这由对第一式取实际迹得到，不是只在矩商中使用的乘法表。
(J2)–(J3)特别给完整恢复
$$
\lambda_{\rm op}=ns_0+s_1/2+h_{\rm coef}r_2,
$$
$$
\eta_{\rm op}=ds_0+s_1/2+(2s_1-3h_{\rm coef})r_2+2h_{\rm coef}r_3,
$$
$$
\tau_\triangle T=n\alpha+\beta/2+r_2.
\tag{J8}
$$
因此旧 $\mu=n\alpha+\beta/2$ 与实际 $\tau T$ 的差是 $r_2$，不能漏掉。

### 9.3 完整原 N 的三个实际方向

以下 $\lambda=\lambda_{\rm op},\eta=\eta_{\rm op}$，并置
$$
\xi=-zR/2,\quad
\mu_T=n\alpha+\beta/2+r_2,\quad
T_v=(\alpha+\beta)/2+(\beta-1)r_2+r_3,
$$
$$
E_e=\tau e^2=\xi-(u+\sigma)r_2+ur_3,
$$
$$
T_e=\tau(Te)=\xi+(\alpha-\beta-u-\sigma)r_2+(\beta+u)r_3,
$$
$$
E_s=\tau(e\,s_{\rm op})
=h_{\rm coef}\xi+
[s_0-s_1-h_{\rm coef}(u+\sigma)]r_2+
(s_1+h_{\rm coef}u)r_3,
$$
$$
F=\lambda/2+d\mu_T,\qquad
X_d=\tau_\triangle(vd_{\rm vec})=(\lambda+\eta)/2+dT_v.
\tag{J9}
$$
每式直接由(J2)、(J7)和实际迹得到。

内部零对角算子的两次配对准确为
$$
K_{vv}=\tau(v\mathsf Av)
=-\lambda\sigma+u(\lambda+\eta)-2E_s,\qquad
X_{ev}=\tau(e\mathsf Av)=\frac{(u-1)K_{vv}-z\lambda}{2}.
\tag{J10}
$$
例如对每条真实边 $(i,j)$，使用
$\sigma=v_iv_j+v_k(v_i+v_j)$、
$1+u=v_i+v_j+v_k$，
第一式对应 $2v_iv_j$，第二式对应
$v_iv_j(v_i+v_j-2)=(u-1)v_iv_j-z$。
所以(J10)是逐边原恒等，不是自由 Gram 替代。

将(J9)–(J10)代入完整原
$$
N(Y)=\frac12\tau((d_{\rm vec}-F)Y^2)
-\tau Y\,\tau(d_{\rm vec}Y)+F(\tau Y)^2
+\frac14\tau(Y\mathsf D Y)
$$
的导数，记 $\mathbf v=(v,0)$、$e=(v^2-v,0)$、
$e_\triangle=(1,1,1,0)$，得
$$
DN(\mathbf v)1=\frac{X_d-F}{2}
=\frac{Rh_*}{4}+\frac d2Q_m,\qquad Q_m=(\beta-2)r_2+r_3,
$$
$$
DN(\mathbf v)e_\triangle=\frac{R\mathcal N_{01}}4+d^2Q_m,\qquad
\mathcal N_{01}=cb-2d^2\alpha,
$$
$$
\begin{aligned}
N_e:=DN(\mathbf v)e={}&z(\lambda+d\mu_T)+(u-\sigma)X_d
 +(u-\tfrac12)(E_s+dT_e)\\
&-F(r_3-r_2)-r_2(X_d-F)+X_{ev}/2.
\end{aligned}
\tag{J11}
$$
第二式可直接用
$DN(\mathbf v)e_D=d[-X_d-\mu_T/2+F+T_v/2]$
从第一式减得。
第三式保全部真实三角及第四点交项。

$N_e$ 的零矩常数部准确是
$$
N_{e0}=\frac{zc\lambda}{4}-nz\eta-\frac{dRz\beta}{2}+\frac{dRz}{4},
\qquad M_e=N_e-N_{e0}\in(u,r_2,r_3).
\tag{J12}
$$
源不仅检查这一常数，还完整形成(J9)–(J11)及后面的各个多项式身份。

### 9.4 lambda 的实际恢复与 H0 比较项

原 $N_w=N(\mathbf v)$ 满足
$$
4N_w=2E_s+2dT_e-2Fr_2+K_{vv}
=-2nz(\lambda-\lambda_0)+M_\lambda,\qquad
\lambda_0=-\frac{dR}{2n},
$$
$$
\begin{aligned}
M_\lambda={}&u\eta+[2\lambda+2d(\beta+u)]r_3\\
&+[-2\lambda(1+u)+2d(\alpha-\beta-u-\sigma)-2F]r_2.
\end{aligned}
\tag{J13}
$$
因此
$$
2nz(\lambda-\lambda_0)=-4N_w+M_\lambda.
$$
所有 u 与矩费用都明确；不把旧 $\lambda-\lambda_0=-2N_w/(nz)$ 当未取商恒等。

令
$$
U_{12}=(4d-1)\left(-\frac d{2n}\right)-4nb-2d\beta.
$$
由(J12)–(J13)得完整、可逐项乘回的
$$
\frac{8N_e}{R}
=2zU_{12}+\frac{cM_\lambda-4cN_w+8nM_e}{nR}.
\tag{J14}
$$
这是新一次 H 组合所需的实际 lambda 恢复，不是只验零常数。

记真实 $\mathcal P=P(q)+\mathcal R^3$、
$\mathcal H=N(q)+m\mathcal R^2$ 的系数为 Pj、Hj；
$\mathcal R\in(t^2)$，所以
$H_0=4m^2N_w$ 精确。
定义
$$
F_{P,1}=(P_1-3\omega P_0)/(m^3R),
$$
$$
F_{Nj}=\frac{2(H_1-2\omega H_0)}{m^2R}
+\frac{c\zeta_1H_0}{nm^2R}.
\tag{J15}
$$
若旧表达式记为
$$
F_{N1}^{\rm old}=
\frac{2(H_1-2\omega H_0)}{m^2R}
+\frac{4H_0Q_{\lambda,1}}{m^2znR},
$$
则全原差是
$$
\boxed{
F_{Nj}-F_{N1}^{\rm old}
=\frac{H_0(cz\zeta_1-4Q_{\lambda,1})}{m^2znR}.}
\tag{J16}
$$
$Q_{\lambda,1}$ 是既刊有限差商本身，包含它的实际矩偏差；
不能以其矩商常数替代。
本源在 H0 乘子中先保旧 $4Q_{\lambda,1}$ 项，再完整加入(J16)，只作字面抵消。
新 $F_{Nj}$ 的来源是(J11)–(J15)，没有使用旧稀疏 FN 值作为未取商身份。

### 9.5 P/N 一jet 的完整费用和有限差商

从完整 P 梯度直接有
$$
DP(\mathbf v)e_\triangle=\frac{3d}{2}r_2,\qquad
DP(\mathbf v)e=-\frac{3Rz}{4}
+\frac32[ur_3-(u+\sigma)r_2-r_2^2],\qquad DP(\mathbf v)1=0.
$$
故实际
$$
F_{P,1}=-6z\zeta_1+C_P,
$$
$$
C_P=\frac{12}{R}
\{r_2[d x_1-(u+\sigma+r_2)\zeta_1]+ur_3\zeta_1\}.
\tag{J17}
$$
同(J11)–(J15)给
$$
F_{Nj}=2\mathcal N_{01}x_1+2h_*y_1+2zU_{12}\zeta_1+C_N,
$$
$$
C_N=\frac{
n(8d^2x_1+4dy_1)Q_m+
\zeta_1(cM_\lambda+8nM_e)}{nR}.
\tag{J18}
$$
所有式均保 u0、Ew、Cw；没有加新外部均值。

源用十五个形式变量
$n,z,\lambda,\eta,\alpha,\beta,s_0,s_1,h_{\rm coef},u,r_2,r_3,x_1,y_1,\zeta_1$
形成这两个完整分子，检查其普通身份，再按固定 u、r2、r3 次序作有限多项式分解：
$$
RC_P=uP_u+r_2P_2+r_3P_3,\qquad
nRC_N=uN_u+r_2N_2+r_3N_3.
\tag{J19}
$$
例如第一余商为 $[T(u,r_2,r_3)-T(0,r_2,r_3)]/u$，
随后 r2、r3 同理；这些是多项式短除，绝不反演 u/r2/r3。
代码按每项首个正指数分配，并完整乘回。
上述十五变量只是普遍系数身份的有限计算环；其系数最终经(J1)–(J5)拉回同一实际原坐标，不代表给物理图添加自由度。

### 9.6 完整 Fw 回返和最终原标签

由真实帧与实际(J4)，保完整
$$
F_\omega(t_i)=
\frac{2\gamma m}{\gamma_w\gamma_i'}
(x_1+y_1+e_i\zeta_1),\quad
\epsilon_D=\frac{2\gamma m}{\gamma_w\gamma_D'}y_1,\quad
\epsilon_0=\frac{K(w,u_D)}{\gamma_w\gamma_D'}.
\tag{I19}
$$
代入的准确一次恢复现在是
$$
\zeta_1=-\frac{F_{P,1}-C_P}{6z},\qquad
2h_*y_1=F_{Nj}-C_N-2\mathcal N_{01}x_1-2zU_{12}\zeta_1.
\tag{I18}
$$
所以旧线性系数 $c_P,c_N$ 乘的是
$c_P(F_{P,1}-C_P)+c_N(F_{Nj}-C_N)$，两费用的符号均为负。

(J19)逐项接(J6)，得到 Ew/Cw/u0 的实际普通乘子。
新增显式分母只有 R、nR、4m²、4m³、8m²；
原正乘
$$
D_{\rm phys}=6znh_*m^3R\,
\gamma_w\gamma_D'\gamma_A'\gamma_B'\gamma_C'
\tag{I21}
$$
仍覆盖这些尺度费用，源码逐项检查其 Laurent 幂非负。
(J1)坐标的旧邻值差付款和(J3)的旧 R/n 局部化另由显示 cofactor 与既刊证书解释；没有把隐含的实际坐标当自由多项式变量，亦没有倒新头。

最终明确保十一标签
$$
R_A,\ R_B,\ K(w,u_D),\ x_1,\ P_0,\ P_1,\ H_0,\ H_1,\ E_w,\ \mathcal C_w,\ u.
\tag{I22}
$$
其中 $\mathcal C_w=P_0$ 是实际重复来源；若合并成一个原最高标签，直接将两个乘子相加，不更换方程。
最终普通恒等式为
$$
D_{\rm phys}W_{\rm pos}
=\sum_{\text{上述原标签}}M_j\,{\rm RAW}_j.
\tag{I23}
$$
所有 $M_j$ 保完整有限 DAG、实际坐标定义和实际旧尺度费用。
没有将矩商式直接当全原字面式，也没有遗漏 lambda 的 $M_\lambda$ 或旧 $Q_{\lambda,1}$ 费用。

## 10. 目标确为旧单位，不能借规范零代数

K8和首一二次先给字面自由16元非零QQ环境，本次没有把零代数中的0=1冒充原证据。

(I23)每个因子均有真原付款：n,z,h*,m,R、实际尺度、vi、pC、ti、支撑差由现有命名图；s、Delta由完整原E8来源。A另保本次实际(I10)、其正rho桥：
$$
1=D_0^{d_A}A\,A_{\rm inv}+E E_A-R_\rho T_A A_{\rm inv}.
\tag{I24}
$$
(I3)把最后两项回U/V，再回eps0/epsD。这是A真实原付款，不把A的规范代表直接叫全原单位。

因而(I23)在原已付局部化中普通返1；它不是未局部化多项式环中的字面常数1。新必要环内目标(I1)是字面1，这两个层次明确区分。其它原低节点、全P/H系数和权条件全部保在原理想；使用其一个真子理想返单位已经足够。

## 11. 若1不返回：完整有限必要商的预定结果

若矩阵秩r<16，源码返回一个完整QQ对偶向量l：
$$
lM=0,\qquad l e_0=1,
$$
实际逐列乘回。这是本有限理想内1非成员的准确结论，不是物理解。

同一次行变换及其逆给商
$$
\mathcal B_{16}/(Q_2)
$$
的16−r维完整QQ基底；源保全部原矩阵列，并形成s、omega在该商上的完整乘法矩阵。两生成元对理想的闭合、代表分解及交换逐项检查。输出其维数、profile/hash与全部原呈示，所有E8分量、omega厚度和降头都保留。

这只是原位置的必要有限商。未加入的真实三根支撑、权、尺度、所有P/H条件可能继续缩小它；不得据此声称原图非空，亦不得把16−r当完整临界图长度。

不会临时测试a幂、h幂、eta模块、其它root支持或更大幂。源到此结束。

## 12. 固定阶段、资源、持久输出与未返边界

固定顺序：

1. 从(I2)形成完整Kbar、两实际极式、Q1/Q2、Z2/Z3/Z4以及所有普通来源；
2. 全rho正乘桥、完整旧单位逆与E余商、首一Q1/真实Q2；
3. 基底固定次序形成所有16列及两首一普通商；
4. 一次全QQ固定Gaussian，唯一字面1；
5. 成功时完成(I14)–(I24)、(J1)–(J19)全普通DAG；失败成员时完成§11有限商；
6. 一个FINAL，不因中间结果追加目标。

唯一时钟120秒，内存1 GiB，root外层135秒。从第一个time导入后立即计时，所有后续标准库/FLINT导入、定义、原源、所有商、线性代数、回返都在同一预算。外层另记录完整进程起止，不能只报最后算法耗时。运行依赖Python3.12及已知python-flint0.9.0；本源只使用已知fmpq基本运算，没有接口探测。

stdout仅小metadata、degrees/termcounts、SHA、rank/dimension、DAG和检查计数，不打印可再生系数表或巨大乘子。源码运行内保实际多项式叶和全部有限DAG；仓库只保存冻结代码/输入、真实run/pin/hash与小回执。任何报错或资源未返阶段按真实最后完整checkpoint登记，不推测内部进度。

若只得到参数域普通1而原rho/尺度回返未完，不登记原图排除；若16列未齐，不登记秩或成员结果。所有未返尾保持，不换素数、算法、排序或资源续跑。若有已知具体实现错误，只能由root按现行根规明确登记修订身份和实际次数；本作者不会自行修后执行。纯数学新来源与已冻资源尾严格分开。

本输入提交时数学执行次数仍为0；没有证明预告Q2是单位，也不将整个ISP宣为完成。

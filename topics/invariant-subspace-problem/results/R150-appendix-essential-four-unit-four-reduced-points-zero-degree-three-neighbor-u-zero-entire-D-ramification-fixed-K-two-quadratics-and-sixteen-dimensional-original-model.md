# R150：真实 D 投影分歧的固定 K 三根条件——全 E8 两二次式与自由十六元原环境

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 范围、已有来源与本篇增量

仍只在原三邻完整 K4、u=0、零点 w 已分歧的四约化单位活动点加孤立零点图中工作。本篇另外施真实 D 投影分歧理想；不把它移到 κjet=0 的另一整面。

来源：

1. [完整 E8 与零点分歧中心](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)，blob e6f87be876a60d00f26d2f7e44ad52284d4d6f63；
2. 全 E8 上的原四阶 jet 两行模型，最终完整正文 blob c50469771a6b7aa1779fc2a477a2641d0de692a1；
3. 《分歧原图的完整三 polar、权与 D 尺度——全二十七系数的一参数普通回填》，完整正文 blob b4954d04e2df89114e9d7e68d28e647fc5cbd0a8；
4. 《真 P14/H9 的单位法向头、完整分支乘积与 D 处原二三阶分歧》，blob 6facc853c51258e17b8316bf981cec938e7bc54f；
5. 真实 R0 四次头 r4 的全原付款，blob 495c524ce055a76b707e6cad81f26e82382ff9ca，已刊4061。

本篇把真实 D 分歧直接接固定 K 和同三个实际邻点。所得是全 E8 常数代数上的两个新 ω 二次式 Q1、Q2；Q1 的二次头在整个该常数代数中为单位，因而给真实自由16元必要环境。所有三根评价、旧支撑差、ρ恢复及非邻/分歧误差都有普通乘子。

尚未证明 Q1、Q2 互素，也未排除真实 D 分歧面。没有程序、导入、AST、接口试探、pilot或 FIRST 执行；不重开4049的支撑局部化/S960尾、3988旧 h²目标或其它冻结输入。

## 2. 固定核和完整八次常数代数

原 affine 曲线为 $v(x)=(1,x,\ldots,x^5)^{\mathsf T}$。固定核由
$$
k(s,T)=K(v(s),v(T))=-(T-s)^2Q(s,T)
$$
给定，其中
$$
Q(s,T)=(s+1)T^3-(3s^2+3s+5)T^2
+(s^3-3s^2+22s)T+s^3-5s^2.
\tag{1}
$$
Q 对 s、T 对称。等价地，K 是 $-(T-s)^2Q(s,T)$ 在 $1,s,\ldots,s^5$ 及 $1,T,\ldots,T^5$ 升幂基下的 $6\times6$ 系数矩阵；始终使用这个原 K。

已刊整八次式为
$$
\begin{aligned}
E(s)={}&5s^8+50s^7+153s^6-936s^5-2888s^4\\
&+15936s^3-3392s^2-25472s+9600.
\end{aligned}
\tag{2}
$$
记
$$
\mathcal K_8=\mathbb Q[s]/(E/5).
$$
这是完整八维 étale 代数，不选根、不选一个 QQ 因子。

为恢复同一个零点位置，置
$$
a_0=s+1,\quad b_0=-3s^2-3s-5,\quad
c_0=s^3-3s^2+22s,\quad d_0=s^3-5s^2,
$$
$$
\Delta_0=b_0^2-3a_0c_0,\quad
L_0=9a_0d_0-b_0c_0,\qquad
\rho=L_0/(2\Delta_0).
\tag{3}
$$
Δ0 在整个 K8 的已刊普通逆来源仍保留。更准确地，在尚未消除 rho 的环中，令
$$
U=Q_T(s,\rho),\quad V=Q(s,\rho),\quad W=b_0+3a_0\rho.
$$
旧恒等式是
$$
2\Delta_0\rho-L_0=WU-9a_0V,
\tag{4}
$$
$$
s^2E=U(W^2U-4a_0U^2+18a_0WV)
+V(-4W^3-27a_0^2V).
\tag{5}
$$
U、V 是原非邻值与真实 w 分歧 jet 的旧单位倍；没有增加任意参数导数为原条件。旧平方自由伴随返回与(5)的普通微分系数又支付 $W,Q_s(s,\rho)$，所以(3)在全 K8 中成立，且 U=V=0。

每次以(3)替 rho，差幂仍用
$$
(2\Delta_0)^m\rho^j-(2\Delta_0)^{m-j}L_0^j
=(2\Delta_0\rho-L_0)
\sum_{r=0}^{j-1}(2\Delta_0)^{m-1-r}\rho^{j-1-r}L_0^r
\tag{6}
$$
（m≥j）普通返回；(4)再回原 U、V。所有后续 K8 计算均须保 E 与该 rho 差商，不能把规范代表当未取商原式。

## 3. 真位置帧、旧 w 极式与三根误差

使用
$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st)
=\sum_{j=0}^5\bar v_jt^j,\qquad
\bar K_{ij}=K(\bar v_i,\bar v_j).
\tag{7}
$$
w 对应0，D对应无穷远。三个真实邻点 $t_A,t_B,t_C$ 有限、非零、两两差为旧单位；原坐标无穷远可以是这里的 $t_i=1$，从未删掉。

真实分歧中心为 $\bar v_1-\omega\bar v_0$。记
$$
\epsilon_0=\bar K_{05},\qquad
\epsilon_{15}=\bar K_{15},\qquad
\epsilon_D=\epsilon_{15}-\omega\epsilon_0.
\tag{8}
$$
这些依次是原非邻及真实 w 分歧误差，不在未取商时强置零。

令
$$
A=\bar K_{11},\quad B=\bar K_{04},\quad C=\bar K_{44},\quad T=\bar K_{14},
$$
$$
b_2=\bar K_{12}-\omega\bar K_{02},\quad
b_3=\bar K_{13}-\omega\bar K_{03},\quad H=T-\omega B.
\tag{9}
$$
真实 w 极式准确为
$$
F_\omega(t)=K(\bar v_1-\omega\bar v_0,\bar v(t))
=t\,g(t)+\epsilon_Dt^5,
$$
$$
g(t)=A+b_2t+b_3t^2+Ht^3.
\tag{10}
$$
在原 w 分歧商中，
$g(t)=H\prod_i(t-t_i)$。H 的原单位来源是五点支撑及中心比例；后文会另外在新的必要16元环中直接支付 H，二者不可混淆。

对未取商来源，定义
$$
e_i^w=\frac{F_\omega(t_i)}{t_i}-\epsilon_Dt_i^4=g(t_i).
\tag{11}
$$
$F_\omega(t_i)=K(\bar v_1-\omega\bar v_0,u_i)/\gamma_i'$；
它由原 P/H 一jet与真实分歧定义返回。除 t_i、γi' 都只除旧单位。

令 $g_{\rm act}(t)=\prod_i(t-t_i)$，并用同三个根的 Lagrange 基
$$
L_i(t)=\prod_{j\ne i}\frac{t-t_j}{t_i-t_j}.
$$
则有完整普通 identity
$$
g(t)-H g_{\rm act}(t)=\sum_i e_i^w L_i(t).
\tag{12}
$$
全部三根和参数厚度保留，未选一个嵌入。

## 4. 真实 D 分歧与完整四次极式

用原完整 polar 的两个最高系数
$$
k_i=[t^5]f_i,\quad l_i=[t^4]f_i,\quad
p_i=v_i k_i,\quad q_i=v_i l_i.
$$
原 K4 支付各 p_i、vi、ki。固定
$$
a=\frac{q_C}{p_C}=\frac{l_C}{k_C},
$$
$$
R_i=p_Cq_i-p_iq_C\quad(i=A,B),\qquad R_C=0.
\tag{13}
$$
来源4给 $(R_A,R_B)$ 正是真实 D 投影一jet分歧理想；全部相邻 P/H 与非邻误差已在那里逐项保留。

定义实际 D 切向极式
$$
F_a(t)=K(\bar v_4-a\bar v_5,\bar v(t)).
$$
原自极多项式恒零给
$$
\bar K_{45}=\bar K_{55}=0,\qquad
\bar K_{02}=-A/2,\qquad
\bar K_{35}=-C/2.
\tag{14}
$$
故完整 F_a 及其只加原误差的修正版是
$$
F_a(t)=(B-a\epsilon_0)+(T-a\epsilon_{15})t
+(\bar K_{24}-a\bar K_{25})t^2
+(\bar K_{34}-a\bar K_{35})t^3+Ct^4,
$$
$$
\widetilde F_a(t)=F_a(t)+a\epsilon_0+a\epsilon_{15}t.
\tag{15}
$$
各根的准确原评价为
$$
F_a(t_i)=\kappa_i(l_i-a k_i)
=\frac{\kappa_i}{v_ip_C}R_i.
\tag{16}
$$
(16)对 C 为字面0。它是同 K、同三根的实际式，不是自由新增的四次多项式。

## 5. 三个有限余系数的完整普通来源

只使用 A 的已付逆，置
$$
n_0=\frac BA,\qquad m_0=\frac{AT-Bb_2}{A^2}.
\tag{17}
$$
（A 在整个 K8 的明确付款见§7，不仅在物理图上有逆。）

按常数和一次系数直接相减：
$$
\widetilde F_a(t)-(m_0t+n_0)g(t)
=r_2t^2+r_3t^3+r_4^{\,D}t^4,
\tag{18}
$$
其中
$$
\begin{aligned}
r_2&=\bar K_{24}-a\bar K_{25}-m_0b_2-n_0b_3,\\
r_3&=\bar K_{34}-a\bar K_{35}-m_0b_3-n_0H,\\
r_4^{\,D}&=C-m_0H.
\end{aligned}
\tag{19}
$$
这里 $r_4^{\,D}$ 是本篇四次除法余系数，和旧 R0 四次头 B 绝不混用。

在三个实际根上的全误差为
$$
\begin{aligned}
E_i^D={}&\frac{\kappa_i}{v_ip_C}R_i
+a(\epsilon_0+\epsilon_{15}t_i)\\
&-(m_0t_i+n_0)
\left(\frac{F_\omega(t_i)}{t_i}-\epsilon_Dt_i^4\right).
\end{aligned}
\tag{20}
$$
于是准确有
$$
\boxed{
r_2+r_3t+r_4^{\,D}t^2
=\sum_i\frac{E_i^D}{t_i^2}L_i(t).}
\tag{21}
$$
这三个余系数都已普通回到真实 D 分歧、w 分歧、非邻定义和旧实际尺度。全部分母只是 ti、原根差、vi、pC、κi 等旧单位。没有只因三个不同点消失就忽略 nil；(21)是整环的 Vandermonde 逆身份。

## 6. 两个新二次式、H 与导数比例恢复

定义
$$
\boxed{Q_1=H(AT-Bb_2)-CA^2.}
\tag{22}
$$
则
$$
\boxed{Q_1=-A^2r_4^{\,D}.}
\tag{23}
$$
由(14)，$b_2=\bar K_{12}+A\omega/2$，所以 Q1 的 ω² 系数准确为 $AB^2/2$；这个头与未知 H 无关。

另置
$$
\mathcal R_2=AH(\bar K_{24}-a\bar K_{25})-CA b_2-BH b_3,
$$
$$
\mathcal R_3=AH(\bar K_{34}-a\bar K_{35})-CA b_3-BH^2.
$$
完整未取商乘回是
$$
\mathcal R_2=AHr_2+(Q_1/A)b_2,\qquad
\mathcal R_3=AHr_3+(Q_1/A)b_3.
\tag{24}
$$
定义
$$
\boxed{
\begin{aligned}
Q_2={}&AH(\bar K_{35}\bar K_{24}-\bar K_{25}\bar K_{34})
-CA\bar K_{35}b_2\\
&+(CA\bar K_{25}-BH\bar K_{35})b_3
+BH^2\bar K_{25}.
\end{aligned}}
\tag{25}
$$
它对 ω 至多二次，且
$$
\boxed{
Q_2=\bar K_{35}\mathcal R_2-\bar K_{25}\mathcal R_3
=AH(\bar K_{35}r_2-\bar K_{25}r_3)
+\frac{Q_1}{A}(\bar K_{35}b_2-\bar K_{25}b_3).}
\tag{26}
$$
a 项字面消去，(21)、(23)、(26)是两二次式的完整普通原标签。

Q1 自身给 H 的准确逆：
$$
\boxed{1=\frac{m_0}{C}H-\frac{Q_1}{CA^2}.}
\tag{27}
$$
所以在 Q1 商中，H 在整个基底为单位，不靠未知范数或选根。

令
$$
N_a=CA b_3+BH^2-AH\bar K_{34},\qquad
a_*=\frac{2N_a}{AHC}.
\tag{28}
$$
因 $\bar K_{35}=-C/2$，
$$
\boxed{\mathcal R_3=\frac{AHC}{2}(a-a_*).}
\tag{29}
$$
因此真实 a 被一次恢复，未付头或 a=0 面没有在这一步删去。

完整反向来源也可写出。将 a 换成 a* 后，直接有
$$
\boxed{
AH\widetilde F_{a_*}(t)-(CA t+BH)g(t)
=Q_1t+\frac{Q_2}{\bar K_{35}}t^2.}
\tag{30}
$$
在 ti 处用(11)，右侧全部回到 Q1、Q2、原 w 分歧误差；再减 $a_*(\epsilon_0+\epsilon_{15}t_i)$ 回真实 F。
因为 $k_C$ 为旧单位，
$$
a-a_*=\frac{F_{a_*}(t_C)}{\kappa_Ck_C}.
\tag{31}
$$
对 A、B 再用
$$
l_i-a k_i=\frac{F_{a_*}(t_i)}{\kappa_i}-k_i(a-a_*),
\tag{32}
$$
即回原 R_i。故保全部旧 w 位置/支撑误差后，两个新纯位置源 Q1、Q2 与真实 D 分歧理想是普通双向的；不是仅得到一个遗漏比例或未匹配三根的必要点集。

## 7. A、B、C 在整个 K8 上的普通付款

这一节区分物理单位与整个有限基底单位，避免不当地缩掉常数分量。

令 $\Delta=\rho-s$。原帧的实际系数给
$$
A=-2\Delta^2\rho^2(\rho-2)(\rho+6),\qquad
C=-2\Delta^2s^2(s-2)(s+6),
$$
$$
B=-\Delta^3Q_s(s,\rho)-3\Delta^2V.
\tag{33}
$$
Δ 的整个 K8 逆已由来源2的 $Q(s,s)$ 差商支付；
$s,s-2,s+6$ 则由
$$
E(0)=9600,\quad E(2)=13888,\quad E(-6)=1673280
$$
及普通 E 差商给显示逆。故 C 为全 K8 单位。
B 由(5)、旧 E/E′ 伴随及普通参数差商支付 $Q_s(s,\rho)$ 后，在整个 K8 也为单位；(33)保了 V 的完整误差。

为支付 A，以下逐个给 rho 三个因子的全普通证书。所有式只作有限多项式乘回，未进行数学程序。

首先在 rho=0 的评价式中，
$$
V_0=s^2(s-5),\qquad U_0=s(s^2-3s+22),
$$
$$
\boxed{U_0/s-(s+2)V_0/s^2=32.}
\tag{34}
$$

在 rho=2，令
$$
F_+=3s^2-17s+6,\qquad H_+=s^3-15s^2+22s-8.
$$
则
$$
V_2=(s-2)F_+,\qquad U_2=H_+,
$$
$$
9H_+-(3s-28)F_+=-8(37s-12),
$$
$$
\boxed{1369F_+-(111s-593)(37s-12)=1098.}
\tag{35}
$$

在 rho=−6，令
$$
F_-=5s^2+65s+66,\qquad H_-=s^3+33s^2+166s+168.
$$
则
$$
V_{-6}=-(s+6)F_-,\qquad U_{-6}=H_-,
$$
$$
5H_--(s+20)F_-=-8(67s+60),
$$
$$
\boxed{4489F_--(335s+4055)(67s+60)=52974.}
\tag{36}
$$
1098、52974 均为非零有理常数。

这些显示式各自给固定有理系数 $A_a(s),B_a(s)$，满足
$A_aV_a+B_aU_a=1$，a=0,2,−6。为使付款完全明确，可以取
$$
A_0=-(s+2)/(32s^2),\qquad B_0=1/(32s),
$$
$$
A_2=\frac{1369-(111s-593)(3s-28)/8}{1098(s-2)},\qquad
B_2=\frac{9(111s-593)}{8\cdot1098},
$$
$$
A_{-6}=-\frac{4489-(335s+4055)(s+20)/8}{52974(s+6)},\qquad
B_{-6}=\frac{5(335s+4055)}{8\cdot52974}.
\tag{37}
$$
所有分母已付。

定义有限差商
$$
D_{V,a}=\frac{V(s,\rho)-V(s,a)}{\rho-a},\qquad
D_{U,a}=\frac{U(s,\rho)-U(s,a)}{\rho-a}.
$$
它们是普通多项式，不反 rho−a。则准确
$$
\boxed{
1=A_aV+B_aU-(\rho-a)(A_aD_{V,a}+B_aD_{U,a}).}
\tag{38}
$$
所以每个 rho−a 在全 K8 为单位，显示逆为
$-(A_aD_{V,a}+B_aD_{U,a})$；未取商时保(38)的 U、V。
结合(33)，A 在整个 K8 的付款完成。

## 8. 新自由16元环境与 a 的条件原单位

置
$$
q_\omega=\frac{2Q_1}{AB^2},\qquad
\mathcal B_{16}=\mathcal K_8[\omega]/(q_\omega).
\tag{39}
$$
由§7，qω 为真首一二次。因此 B16 是整个 K8 上自由二元、整个 QQ 上自由十六元，基可固定为
$$
1,s,\ldots,s^7,\quad \omega,s\omega,\ldots,s^7\omega.
\tag{40}
$$
qω 的重根、判别式零和其它参数幂零都保留。不要求它 étale。
这与4049的全 η 支撑局部化、三根六基或30列目标是不同的原输入。

由(27)，在整个 B16 内
$H^{-1}=m_0/C$。因此 a* 有不带 H 逆的确定代表
$$
a_\flat=\frac{2m_0N_a}{AC^2}.
$$
其未取商差准确为
$$
\boxed{a_\flat-a_*=\frac{2N_a}{A^3C^2H}\,Q_1.}
\tag{41}
$$
在裸 B16 中，不先声称 a_flat 为单位。

它的实际原单位来源来自尚保留的 E*，不是某个位置 norm。记来源3的完整匹配误差
$$
E_*(t)=\sum_i\ell_i f_i(t)-(t^4+\eta t^5).
$$
令 $E_{*,4},E_{*,5}$ 为其两个最高系数。它们均由真实 E*/H4 向量匹配及原低 P/H 来源返回。于是字面
$$
\boxed{
a\eta-1=E_{*,4}-aE_{*,5}
-\sum_i\ell_i(l_i-a k_i).}
\tag{42}
$$
末项按(16)回真实 D 分歧；原 η 不另选尺度。
故 a 在真实 D 分歧原图为单位，但这不允许在裸 B16 提前反 $a_\flat$。
(29)、(41)、(42)给 $a_\flat\eta-1$ 的全部普通标签。

## 9. 后继有限输入的准确范围

新增原模型现在可固定为整个 B16 内的 Q2，不含所选根、不反任何 qω 新头或判别式。root 已选择的唯一后继有限目标是
$$
1\in(Q_2)\subset\mathcal B_{16}.
\tag{43}
$$
本篇未声称它已成立，也没有进行成员测试。固定形成 Q2 乘全部16个基元素的完整乘法矩阵，再求同一个字面目标1，保实际秩及全部精确回乘；不添加 a 的幂次目标或其它试探。

若返回 ordinary1，必须先把完整系数及 qω、E、rho 的全部余商返回，再按§5–6普通接回真实 D 分歧及原 w/位置误差。所有实际分母分别保存原表达式并正乘；它们的付款依§2、§7及旧真实支撑，不能以规范代表或未知范数代替。故末端得到的是同一个原图的普通单位证书。

若1不在该理想，则完整乘法矩阵仍精确呈示有限必要商
$$
\mathcal B_{16}/(Q_2),\qquad
\dim_{\mathbb Q}\bigl(\mathcal B_{16}/(Q_2)\bigr)
=16-\operatorname{rank}_{\mathbb Q}(m_{Q_2}).
\tag{44}
$$
其全部参数幂零保留；这只是必要位置商，不是原完整物理图的非空证明。不得仅凭 determinant 为0猜测真实物理解。实际未返回的范围必须据实冻结，不更换素数、算法或目标补算。

本篇§8的 a 条件付款是原模型的一部分，未把它加入这一次成员目标，也不在裸 B16 中反 a_flat。另一 κjet=0 面同样不因本篇删除。

本篇完成的是两个严格新的固定 K 二次源、其双向三根来源、整个常数基底的真实单位付款和全十六元必要环境。后继源码与完整输入须先交 root 静审、登记，再在统一120秒/1GiB预算内唯一执行；本篇数学执行仍为0。

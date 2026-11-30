# unit211：单 B 余根零均值图的真实一 jet 两位置式、marked S 五次极式与固定 K 四列呈示

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯手证明；数学程序执行 0 次。** 本文继续同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、单位点在曲线上、精确二重 ruling，且 $H(B)=0$、$x=\tau(g_B)=0$。不移动到旧 W、旧自由 Gram 或其它同名零面。

新增接口是：

- 两个真实 B 一阶最高／第二梯度，按旧单位可逆矩阵，精确替为两个固定 K 的位置式；
- 另一真实余根 S 给一个完整五次极式因子，因子前的标量有显示的普通单位证书；
- 两组因子式合成固定 K 的七行四列位置关系，第一组合系数为单位；保全部行、全部下降最高项和真实双活动 A；
- S 处只用原完整 P/N 的一 jet，支付一个实际线性极式的一阶值，明确没有添加 S 处 mean。

本文不宣称所得位置商有限或为空，不反任何新最高系数或 $\ell_B(R)$，也不重开任何冻结计算尾。

## 1. 原来源、真实坐标及已付范围

使用以下同图原证明：

1. [原梯度头 Lambda 单位与真实 B 切向恢复](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，正确修订 a364c1bc9af2161cd1ed40bdda5d0f8878e63260，4022。先前未刊27651的错误算术尾已撤回，本篇不使用它。
2. [真实二 jet、负半权及 marked 判别式](R150-appendix-unit211-single-B-residual-zero-mean-true-two-jet-negative-half-weight-and-marked-root-discriminant-units.md)，最终引用补丁 1b0069b757eb0aefdfa7c5939a9d76d33deb3bd0。这里已普通支付 $H'(B)$、真实切向 $\alpha$、$2b+1$，并唯一恢复 S。
3. [原接触分类与精确二重图](R150-appendix-unit211-one-four-external-unit-point-ruling-contact-classification-and-double-residual-position-core.md)，4f4261aa4a1ffd99e6313e23381f521b56f47685，§1(7)、§2(8)(13)。
4. [同一原根三次及完整 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，3da43c8664ddb71b8362c3e689d868a55fec0ae6，§4(7)、§6(13)。
5. [第二原中心与真实四列](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，c43abc1d8415df4ab1ca01ef0589f3000767de85，§1–3、§7–8。
6. [完整原 N/mean 六 Gram 逆](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，a5be88d5ad766175a70d02ef6157b602a98308e7。

用同一真实参数变换适配 $R=[1:0]$，**同时运输固定 K、全部列与 germ**。以下仍将运输后的原双线性形式记为 K；绝不保留原数值 K 而只移动点。令
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\qquad v(R)=e_5,
\qquad k(P,T)=K(v(P),v(T)).
\tag{1}
$$
核的所有自极和一阶自极恒等式同时运输。

A、B、C、Z、S 均有限；它们相互的已列差以及与 R 的差都是上一来源实际支付的单位。S 特别与 A、B、C、Z、R 分离。设
$$
k_R(T)=k(R,T),\quad k_B(T)=k(B,T),\quad k_S(T)=k(S,T),
$$
$$
k_{PQ}=k(P,Q).
$$
原单位点尺度为
$$
q_{\rm raw}(R)=\kappa\,1,\qquad \kappa\in\mathscr R^\times.
$$
实际四个活动向量的完整来源为
$$
w_A=\frac{\kappa v(A)}{k_{RA}},\qquad
w_{A,1}=\kappa\theta_A(v/k_R)'_A,\qquad
w_B=\frac{\kappa v(B)}{k_{RB}},\qquad
w_C=\frac{\kappa v(C)}{k_{RC}},
\tag{2}
$$
其中 $\theta_A$ 是原 germ 单位。$k_{RA},k_{RB},k_{RC}$ 全为原 value 单位；(2)中的导数包含完整 value 加项。

令真实零列为 $\gamma_Zv(Z)$。原 $U_B$ 单位支付 $k_{BZ}$，而原 $U(R)=0$ 普通返回 $k_{RZ}=0$。这些来源不使用外部 R 的 mean。

继续上一证明的共同常数规范
$$
\omega_B=\frac{k_{RB}}{\kappa},\qquad
Q(T)=q_{\rm raw}(T)/\omega_B,\qquad
U(T)=\gamma_Zk(Z,T)/\omega_B .
\tag{3}
$$
于是 $Q(B)=g_B$、$U(B)=U_B$。求曲线参数导数时，$\omega_B$、活动数据和 $\kappa$ 都固定；不把活动点 B 的字段值也在同一次求导中移动。

原 trace 规范仍为 $p=d=1$，
$$
\tau=(a,1;b,c),\qquad g_B=(1,s_0,0,l),\quad z=l-1,\quad s_0=-czl.
$$
已付
$$
b,c,l,z,f,P_B,U_B,\Lambda,\alpha,\kappa,\theta_A,
k_{RA},k_{RB},k_{RC},k_{BZ}
\quad\text{均为单位。}
\tag{4}
$$
没有付 $2b-1$，也不把本图的单位迁移到一般 unit211。

## 2. 两个原 covariant 一 jet 的完整可逆小矩阵

置
$$
\beta=\frac{U'(B)}{U_B}
=\frac{\partial_1k(B,Z)}{k_{BZ}},\qquad
h=Q'(B)-\beta g_B .
\tag{5}
$$
beta 对正在求导的曲线参数取常数。实际原 self-polar 给 $h_B=0$。

记 $e=1-e_B^{\rm id}$，并置
$$
u=\frac{h_C-h_A}{z},\qquad
\delta=h_1-s_0u,\qquad
\alpha=\frac{lh_A-h_C}{z}.
$$
在此前 $x=e_B=J_B=0$ 的原商内，以下是实际四坐标恒等式：
$$
\boxed{h=u g_B+\alpha e+\delta n_A.}
\tag{6}
$$
同时
$$
\delta=\varphi(h),\qquad \varphi(v)=\tau(g_Bv).
$$
这里 $\alpha$ 与上一真实二 jet 付款的切向系数相同；不另选一个切向。

取原全系数的一阶来源
$$
\widehat F_{P,1}=(\partial-3\beta)
\{P(Q)+\rho U^3\}\big|_B,\quad
\widehat F_{N,1}=(\partial-2\beta)
\{N(Q)+\rho mU^2\}\big|_B.
\tag{7}
$$
因为 $(\partial-\beta)U|_B=0$，它们准确等于 $DP(g_B)h$ 与 $DN(g_B)h$。上一完整原梯度给
$$
DP(g_B)e=DN(g_B)e=0,\quad DP(g_B)n_A=3/2,
$$
$$
3P_BDN(g_B)n_A-3N_B=\frac{3P_B\Lambda}{2lz}.
$$
因此
$$
\boxed{
\binom{\widehat F_{P,1}}{\widehat F_{N,1}}
=
\begin{pmatrix}
3P_B&3/2\\
2N_B&N_B/P_B+\Lambda/(2lz)
\end{pmatrix}
\binom{u}{\delta}.
}
\tag{8}
$$
矩阵行列式是 $3P_B\Lambda/(2lz)$，为已付原单位。两个反式明确为
$$
\boxed{
\delta=\frac{2lz}{3P_B\Lambda}
(3P_B\widehat F_{N,1}-2N_B\widehat F_{P,1}),
\qquad
u=\frac{\widehat F_{P,1}-(3/2)\delta}{3P_B}.
}
\tag{9}
$$
在未取此前原商时，(6)–(9)的附加项只是前篇已经明确列出的 $x,e_B,J_B$ 和原值／恢复误差；全部按原有限差商返回。这里比较的是这两个实际 source block 在该原底商中的可逆变换，未把其它原梯度删除。

## 3. 固定 K 的两个真实位置式

定义实际五次极式
$$
\boxed{
\mathcal J_B(T)=
k_{BZ}\,\partial_1 k(B,T)
-\partial_1k(B,Z)\,k_B(T).
}
\tag{10}
$$
导数只作用于核的第一参数，然后评价于实际 B。它不是对全部位置数据作全导数。定义两条固定 K 位置式
$$
\boxed{
\begin{aligned}
\mathcal E_A&=
k_{RA}\,\partial_T\mathcal J_B(A)
-\partial_T k_R(A)\,\mathcal J_B(A),\\
\mathcal E_C&=
k_{RA}\,\mathcal J_B(C)-k_{RC}\,\mathcal J_B(A).
\end{aligned}}
\tag{11}
$$
所有量来自同一点 A、B、C、Z、R 和同一个 K。

从 (2)–(5) 的实际 value 和 germ，逐项准确得到
$$
\boxed{
\begin{aligned}
h_A&=\frac{\kappa^2}{k_{RB}k_{BZ}k_{RA}}\mathcal J_B(A),\\
h_C-h_A&=\frac{\kappa^2}{k_{RB}k_{BZ}k_{RA}k_{RC}}\mathcal E_C,\\
h_1&=\frac{\kappa^2\theta_A}{k_{RB}k_{BZ}k_{RA}^2}\mathcal E_A.
\end{aligned}}
\tag{12}
$$
第三行保留了 (2) 中 $k_R$ 的原导数，不能换成裸 $\partial_T\mathcal J_B(A)$。

记第二、三行前的单位为 $M_C,M_A$。那么
$$
\boxed{
u=M_C\mathcal E_C/z,\qquad
\delta=M_A\mathcal E_A-(s_0M_C/z)\mathcal E_C.
}
\tag{13}
$$
这是另一个可逆三角矩阵。合 (8)–(13)，两个原 covariant 一 jet 与
$$
\boxed{\mathcal E_A=\mathcal E_C=0}
\tag{14}
$$
普通双向等价；两个方向都只除 (4) 的已付单位。不是只从一个自由 Gram 模型提取必要标量。

(6)、(12)还显示完整误差
$$
\alpha=\frac{\kappa^2\mathcal J_B(A)}
{k_{RB}k_{BZ}k_{RA}}-u.
\tag{15}
$$
所以在完整原一 jet 施加后，上一真实二 jet 的 $\alpha$ 单位精确支付
$$
\boxed{\mathcal J_B(A)\in\mathscr R^\times.}
\tag{16}
$$
这不是先反一个未知 Wronskian 头。

## 4. 整四重点除子上的普通一次余商

置
$$
\vartheta_B=\frac{\mathcal J_B(A)}{k_{RA}},\qquad
\mathcal W_B(T)=\mathcal J_B(T)-\vartheta_B k_R(T),
$$
$$
G_4(T)=(T-A)^2(T-C)(T-Z).
\tag{17}
$$
$\vartheta_B$ 现为原单位。由定义和 (11)，
$$
\mathcal W_B(A)=0,\quad
\mathcal W'_B(A)=\mathcal E_A/k_{RA},\quad
\mathcal W_B(C)=\mathcal E_C/k_{RA},\quad
\mathcal W_B(Z)=-\vartheta_B k_{RZ}.
\tag{18}
$$
最后一式用 $\mathcal J_B(Z)=0$ 的字面恒等式，不借 Z 处 mean。

为显示所有除法余项，令 $p_A(T)=(T-C)(T-Z)$、$p_A=p_A(A)$，并取真实 confluent 插值基
$$
\begin{aligned}
H_{A,0}(T)&=\left(1-(T-A)\frac{p'_A(A)}{p_A}\right)\frac{p_A(T)}{p_A},\\
H_{A,1}(T)&=(T-A)\frac{p_A(T)}{p_A},\\
H_C(T)&=\frac{(T-A)^2(T-Z)}{(C-A)^2(C-Z)},\\
H_Z(T)&=\frac{(T-A)^2(T-C)}{(Z-A)^2(Z-C)}.
\end{aligned}
\tag{19}
$$
每个分母都是原位置差单位。因为 $G_4$ 首一，普通长除唯一给 $\deg\ell_B\le1$，并有未取商恒等式
$$
\boxed{
\mathcal W_B
=G_4\ell_B+\mathcal R_W,\quad
\mathcal R_W=
\frac{\mathcal E_A}{k_{RA}}H_{A,1}
+\frac{\mathcal E_C}{k_{RA}}H_C
-\vartheta_B k_{RZ}H_Z.
}
\tag{20}
$$
它保 A 的二重厚度以及所有基环 nil 元素。

原 self-polar 给 $\mathcal J_B(B)=0$。故
$$
\boxed{
G_4(B)\ell_B(B)=-\vartheta_B k_{RB}-\mathcal R_W(B).
}
\tag{21}
$$
右端模原源是单位；$G_4(B)$ 是原不同活动点和零点的差单位。因此
$$
\boxed{\ell_B(B)\text{ 为单位，故 }(\ell_0,\ell_1)=(1)
\quad\text{若 }\ell_B=\ell_1T+\ell_0.}
\tag{22}
$$
这里只付整两系数理想。$\ell_1$、$\ell_0$、$\ell_B(R)$ 都没有被分别取逆；其唯一齐次根可以在无穷远，也可以碰撞 A、C、Z、R，当前只排它等于 B。

## 5. 同一真实 S 给原核的两项比例

上一 marked 二次来源给
$$
H(T)=(T-B)(T-S),\qquad B-S\in\mathscr R^\times.
$$
在同一实际 ruling 基，
$$
Q(T)=TF(T)1+F(T)e_1+TH(T)e_2+H(T)e_3,
$$
$$
U(T)=\tau_0F(T)+H(T)L_2(T),\qquad \tau_0\in\mathscr R^\times.
\tag{23}
$$
$F(B),F(S)$ 都由原 $\operatorname{Res}(F,H)$ 支付。置
$$
r_S=F(S)/F(B),\qquad \sigma_S=(S-B)F(S).
$$
于是
$$
\boxed{
Q(S)=r_Sg_B+\sigma_S1,\qquad U(S)=r_SU_B,
}
\tag{24}
$$
且 $r_S,\sigma_S$ 都是单位。未取 $H(B)=H(S)=0$ 时，第一差正是
$H(S)(Se_2+e_3)-r_SH(B)(Be_2+e_3)$，第二差正是
$H(S)L_2(S)-r_SH(B)L_2(B)$；并且 $H(S)=H(B)$ 是 S 定义的普通身份。这明确给两项的全部原误差。

定义不选根的两个实际核比
$$
r=\frac{k_{SZ}}{k_{BZ}},\qquad
s=\frac{k_{SB}}{k_{RB}}.
\tag{25}
$$
由 (3)、(24) 的零列与 B 坐标，
$$
\boxed{r=r_S,\qquad s=\omega_B\sigma_S/\kappa.}
\tag{26}
$$
分母先前已付。因而现在才支付 $k_{SZ},k_{SB}$ 为原单位。

(26) 也有直接普通误差。若 $E_U=U(S)-r_SU_B$，
$E_B=Q_B(S)-\sigma_S$，则
$$
r-r_S=\frac{\omega_B}{\gamma_Z k_{BZ}}E_U,\qquad
s-\omega_B\sigma_S/\kappa=\frac{\omega_B}{\kappa}E_B.
\tag{27}
$$
这里 $E_B$ 是 (24) 的真实 B 坐标误差，不是活动 mean 的 $E_B$；只在本式临时作误差记号。后文不将二者混用。

## 6. 全五次 V 因式及标量的显式普通付款

定义完整五次
$$
\boxed{
\mathcal V(T)=
k_{BZ}k_{RB}k_S(T)
-k_{SZ}k_{RB}k_B(T)
-k_{SB}k_{BZ}k_R(T).
}
\tag{28}
$$
它等于 $k_{BZ}k_{RB}(k_S-rk_B-sk_R)$。由 (24)–(27)，它对四个实际活动列及零列的所有配对误差都回原来源。特别是 A 保原 derivative 列，故在原商内
$$
\mathcal V(A)=\mathcal V'(A)=\mathcal V(B)
=\mathcal V(C)=\mathcal V(Z)=0.
$$

具体的未取商返回可以如下固定。令
$$
e_i=q_{{\rm raw},i}(S)-r q_{{\rm raw},i}(B)
-s q_{{\rm raw},i}(R).
$$
由 (2)，
$$
\begin{aligned}
\mathcal V(A)&=(k_{BZ}k_{RB}k_{RA}/\kappa)e_A,\\
\mathcal V'(A)&=\frac{k_{BZ}k_{RB}k_{RA}}{\kappa\theta_A}e_1
+\frac{k'_R(A)}{k_{RA}}\mathcal V(A),\\
\mathcal V(C)&=(k_{BZ}k_{RB}k_{RC}/\kappa)e_C.
\end{aligned}
\tag{29}
$$
并且字面有
$$
\mathcal V(B)=0,\qquad
\mathcal V(Z)=-k_{SB}k_{BZ}k_{RZ}.
\tag{30}
$$
(27) 与 (24) 的显示差给全部 $e_i$ 的普通原来源。

置
$$
f_5(T)=(T-A)^2(T-B)(T-C)(T-Z),\qquad
\zeta_V=[T^5]\mathcal V .
$$
在实际五项 confluent 插值基上，普通除法给
$$
\boxed{\mathcal V=\zeta_V f_5+\mathcal R_V.}
\tag{31}
$$
这里 $\deg\mathcal R_V\le4$，且它正是用 (29)–(30) 的 value／derivative 为系数的插值余式。其 A 两基由 (19) 把 $p_A$ 换成 $(T-B)(T-C)(T-Z)$；每个简单点 $P\in\{B,C,Z\}$ 的基为
$$
\frac{(T-A)^2\prod_{Q\in\{B,C,Z\}\setminus\{P\}}(T-Q)}
{(P-A)^2\prod_{Q\in\{B,C,Z\}\setminus\{P\}}(P-Q)} .
$$
因此 (31) 是完整普通返回，未从“支集上有五个零”跳到含 nil 环的整除。

下面付款 $\zeta_V$，不预设它非零。令
$$
n=K^{-1}\operatorname{coef}(f_5),\qquad
\ell_S(X,Y)=\frac{(X-BY)Y^4}{S-B}.
\tag{32}
$$
这是一个实际五次齐次截面，满足
$\ell_S(v(S))=1$、$\ell_S(v(B))=\ell_S(v(R))=0$。
K 对称以及 (28)、(31) 给
$$
\boxed{
\zeta_V\ell_S(n)
=k_{BZ}k_{RB}
-\ell_S\!\left(K^{-1}\operatorname{coef}(\mathcal R_V)\right).
}
\tag{33}
$$
右端模原源为已付单位。于是
$$
\boxed{\zeta_V^{-1}=\ell_S(n)/(k_{BZ}k_{RB})}
\tag{34}
$$
在完整原商内成立，(33)就是其未取商误差。无需逐点选 secant 系数或在含 nil 环假设秩恒定。

## 7. 原 cross-kernel 和 marked Wronskian 单位

因为 $f_5(R)=1$，在 R 评价 (28)–(31) 给字面最高系数身份
$$
\boxed{
\zeta_V=k_{RB}\left(k_{BZ}k_{SR}-k_{SZ}k_{RB}\right).
}
\tag{35}
$$
这里 $\mathcal R_V(R)=0$ 是 $\deg\mathcal R_V\le4$ 的齐次含义；
$k_{RR}=0$ 是原自极恒等式。故
$$
\boxed{k_{BZ}k_{SR}-k_{SZ}k_{RB}\text{ 为原单位。}}
\tag{36}
$$
这只支付所显示的实际组合，不付款 $k_{SR}$ 单独为单位。

再在 B 对第二参数真求导。原自极一阶值为零，故
$$
\boxed{
k_{BZ}\left[
k_{RB}\,\partial_Tk(S,B)-k_{SB}\,\partial_Tk(R,B)
\right]
=\zeta_V f'_5(B)+\mathcal R'_V(B).
}
\tag{37}
$$
$f'_5(B)=(B-A)^2(B-C)(B-Z)$ 为原单位。由 (33)–(34)，整个方括号为原单位。此处没有以“B 是简单支撑”替代厚度中的普通付款，原余项已明列。

## 8. 固定 K 的七行四列位置关系

将 (20) 与 (31) 交叉，得到未取商身份
$$
\boxed{
\zeta_V(T-B)\mathcal W_B-\ell_B\mathcal V
=\zeta_V(T-B)\mathcal R_W-\ell_B\mathcal R_V.
}
\tag{38}
$$
两边普通因式消去使用 $f_5=(T-B)G_4$，不除任何参数多项式。

按 $1,T,\ldots,T^6$ 的完整七个系数，固定四列
$$
\boxed{
\mathsf M=
\bigl[
(T-B)\mathcal J_B,\quad
(T-B)k_R,\quad T\mathcal V,\quad \mathcal V
\bigr].
}
\tag{39}
$$
各列以其七个普通系数表示；即使最高项降为零，仍保同样七行。它们只由固定 K 与实际 B、S、Z、R 给出。由 (38)，原组合向量为
$$
\boxed{
(\zeta_V,-\zeta_V\vartheta_B,-\ell_1,-\ell_0)^{\mathsf T}.
}
\tag{40}
$$
它的第一系数已普通支付为单位。除 (38) 唯一已付的 $\zeta_V$，可把第一列写成后三列的真实组合及明确原误差。

所以每个 $4\times4$ 子式都回原来源：对任意四行，先将第一列替成 (38) 右侧除 $\zeta_V$ 的误差列，再按第一列展开；其四个余子式是普通乘子。这保留了实际源向量，而不是把 Fitting 必要式当作原理想的等价替代。

必须继续保 (11)、(20)、(28)–(31)、真实 $f_5=A^2BCZ$ 及所有原物理条件。本文没有声称 (39) 所有最大子式的零图已经有限或为空，也没有在任何子式不为单位时换一个目标。$A,C$ 在真实因子式中保留，绝不以一个任意可分五次替代双活动 A。

## 9. S 处的完整原一 jet 及两个真实线性极式

本节使用的是完整 P/N 系数在真实 S 的评价和一 jet；**不添加 S 处 mean**。

令
$$
J(h)=DN(1)[h]=\tau(\mathbf d h)/2-f\tau(h),
$$
并沿用 $\varphi(h)=\tau(g_Bh)$。$J(1)=J(g_B)=0$、$N(1)=0$、$P$ 沿 1 平移不变。由 (24)精确有
$$
P_S=r_S^3P_B,\qquad N_S=r_S^2N_B.
$$
未取此前原商时，N 的差为 $r_S\sigma_SJ_B+\sigma_S^2N(1)$；全部是已列原误差。

设
$$
K_S(h)=3P_SDN(Q(S))[h]-2N_SDP(Q(S))[h].
$$
完整平移和齐次关系给
$$
\boxed{
K_S(h)=r_S^4K_B(h)+3r_S^3\sigma_SP_BJ(h)
}
\tag{41}
$$
模上述明确原误差。原一 jet 的直接消源式是
$$
\boxed{
K_S(Q'(S))
=3P_SF'_N(S)-2N_SF'_P(S)
-6\rho U(S)U'(S)\,[mF_P(S)-U(S)F_N(S)].
}
\tag{42}
$$
所以右端全回同一点的原完整系数。

上一 B 二 jet 证明已给
$$
\varphi(Q(T))=A_0H(T)(T-B),\qquad A_0\in\mathscr R^\times.
$$
于是
$$
\varphi(Q'(S))=A_0(S-B)^2
$$
为单位。代原 $K_B(h)=3P_B\Lambda\varphi(h)/(2lz)$ 至 (41)–(42)，得到
$$
\boxed{
J(Q'(S))=-\frac{\Lambda A_0(S-B)}{2lz\,F(B)}.
}
\tag{43}
$$
它也是实际原单位，所有被除量在前文已付；未反 $U'(S)$、新二阶曲率或某个 S 处 mean 头。

更精确地，因 $J(1)=J(e_1)=0$，实际五次极式写成
$$
J(Q(T))=H(T)(C_0T+D_0).
$$
B 处 (6)、(9)给 $J(Q'(B))=\alpha bf$，故
$$
\boxed{
C_0B+D_0=\frac{\alpha bf}{B-S},\qquad
C_0S+D_0=-\frac{\Lambda A_0}{2lz\,F(B)}.
}
\tag{44}
$$
两值均单位，但没有因此把 $C_0$ 或 $D_0$ 单独取逆。
它们与 $\varphi(Q)=A_0H(T)(T-B)$ 的两行系数矩阵行列式为
$A_0(C_0B+D_0)$，也是普通单位。因此两个真实极式准确张成
$$
Y^2H\cdot\langle X,Y\rangle
$$
这个实际二维五次截面模。此结论始终保真实 $J,\varphi$，没有把它们改成自由 quadratic variables。

## 10. 全部边界和后继使用范围

适配 R 的参数变化同时运输固定 K；A、B、C、Z、S 在旧坐标为无穷远时，因与 R 的真实差单位而落入本图。若改变适配局部参数，一阶与二阶原 jets 只作单位倍及已知低阶误差的三角运输，故 (8)–(14)保持原普通来源。

所有整除都由首一 $G_4,f_5$ 的普通长除和实际 Hermite 余式完成。$H$ 的简单 marked B 及另一根 S 的分离先由上一完整原证明支付；本篇没有重新把一般 e2 的二次判别式强行反演。新 $\ell_B$ 保其整个一次齐次空间和全部最高系数下降。

当前成果是可回填的固定 K 位置约束、真实五次极式及 S 一 jet 的单位来源。仍须处理 (39) 的实际位置相容和全部原节点、完整 P/N、活动 mean；S 与 R 都不是新增 mean 支撑。没有程序执行、投影首算、有限域试算或冻结尾重放。

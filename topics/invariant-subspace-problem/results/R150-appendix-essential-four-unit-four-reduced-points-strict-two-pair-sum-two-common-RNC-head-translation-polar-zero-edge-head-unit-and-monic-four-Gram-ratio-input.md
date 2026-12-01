# R150：严格总和二共同线性头层的平移 polar 零面、真实边头单位与首一四次 Gram 比值输入

性质：完整纯推导；数学程序、导入、AST、pilot、FIRST 均为零。

## 1. 准确分支与目标

本篇继续严格总和二、指定活动点 i 的 Ui=2m 补面、准确 p=0，
以及十个真实 RNC 线性头共同为零的原理想 J。
它和一般四权图、一般311图均不同。

前稿为
[4252：第一平移平方零与完整物理 Artin 纤维界](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-common-RNC-head-first-translation-square-nil-and-complete-physical-Artin-fiber.md)，
最终范围澄清版 blob a04814f3f62612dbd27ae180a7ce540923036901，
21854 B /809 换行，SHA256
db2da4a858e3ab4ebcdbad52c18a5bdb61e496714ca5410f31f9ac98867229d9。
其结论是 a1² 属于 J，并给固定 tau0、同一明列位置/比值/Gram/幅度
坐标商的 Artin 纤维界；不计未列矩阵轨道。
本篇不重作该结论，也不把 J 判为空。

仍记未除二的交叉项
$$
C_N(V,W)=N_G(V+W)-N_G(V)-N_G(W),
$$
以及
$$
J_0=C_N(\mathbf1,U),\quad
L_i=C_N(U,e_i),\quad J_i=C_N(\mathbf1,e_i).
\tag{1}
$$
前稿给完整 ordinary 见证
$$
1\in J+(J_0,L_i,J_i).
$$
原 H2 的旧 j2 头又给 Li 属于 J+(J0)，故
$$
\boxed{1\in J+(J_0,J_i).}
\tag{2}
$$
这是两头理想付款；不能把 J0 或 Ji 单独当作全 J 上的单位。

本篇研究准确闭面
$$
J^{(0)}=J+(J_0).
\tag{3}
$$
(2) 在该面支付 Ji，原 H2/H3 随即普通返回
Li=0、a1=0，含原零面的全部 nil。
另一 J0 开图保留，不迁本篇单位。

本篇新增：

- 在 (3) 上支付一个实际三边恢复头 k；
- 全部六条 normalized Gram 边由真正两个比值参数 t、f 恢复；
- 同一个原 i 节点 P/H 和四 mean 给一个真首一 f 四次；
- 所有实际 K/查询/幅度、28 条真余式、FbarZ、支持和 nil 仍保留。

这只是完整必要输入与双向恢复，不称 (3) 空或原几何为自由四点。

## 2. 原公式与实际尺度比值

沿前稿
$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r),\quad r=2u-1,
$$
$$
\alpha=a_i=\frac{2u+3}{8u},\quad
a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad a_d=\frac{2v-3}{8v}.
$$
四权、u/v/r、三个 rest U 差与原实际位置差均已在本图付款。
Ev=v²-(u-1)²-2，e=Ev/r² 是原费用。

原 P、N、mean 全部仍是
$$
P(V)=\frac12\tau_a(V^3)-\frac32\tau_a(V)\tau_a(V^2)+\tau_a(V)^3,
$$
$$
N_G(V)=\frac12\tau_a(dV^2)-\frac F2\tau_a(V^2)
-\tau_a(V)\tau_a(dV)+F\tau_a(V)^2+\frac14\tau_a(VDV),
$$
$$
D=G\operatorname{diag}(a),\quad d=Ga,\quad F=\tau_a(d)/2,
$$
$$
E_j=\sum_l a_lG_{jl}^2-2(Dd)_j-2d_j^2+4Fd_j.
\tag{4}
$$

由 (2) 的实际系数，Ji 有 ordinary 逆。
定义真实单位
$$
\delta=\frac{2J_i}{\alpha}=d_i-2F
$$
及比值
$$
\widetilde G=G/\delta,\quad f=F/\delta,\quad
\widetilde\chi=\chi/\delta^3,\quad z=f+1.
\tag{5}
$$
delta 的逆由 Ji 的原见证乘 alpha/2 给出。
这里没有将 delta 归一为一个任意尺度常数。

Gtilde 是实际 G 的代数比值；原物理矩阵始终是 delta Gtilde。
原 K、Gamma、查询与公共 m/gamma_w 仍保原定义。
尤其不把 Gamma 同时任意缩放并声称仍自动得到同一 K 边。

所有 (5) 的独立呈示差
delta-2Ji/alpha、G-delta Gtilde、F-delta f、
chi-delta³ chitilde 都保留为实际来源。
N 与 mean 的缩放分别是
$$
N_{\delta\widetilde G}(\delta V)=\delta^3N_{\widetilde G}(V),
\qquad E_j(\delta\widetilde G)=\delta^2E_j(\widetilde G).
\tag{6}
$$
故完整原节点 P/H/mean 可以按旧 delta 单位返回，不改原目标。

## 3. 纯权底环与整个二次

置
$$
t=U_b,\quad d_t=2t-1,\quad h=t-2,\quad
B=t^2(t+1),\quad s=1-2\alpha=-\frac{t+1}{h}.
$$
于是
$$
\alpha=\frac{d_t}{2h},\quad a_b=s/2,\quad
u=\frac h{2t},\quad r=-2/t.
\tag{7}
$$
t、h、dt、t+1、s、B 均只用原已付单位。

为说明纯基系数，不选择 Uc、Ud 的一个根。
置
$$
\Delta_U=U_c-U_d,\qquad D_t=9t^2+4t+4.
$$
在原 Ev 商中使用整个二次
$$
\Delta_U^2=D_t,\qquad
U_c=\frac{2-t+\Delta_U}{2},\quad
U_d=\frac{2-t-\Delta_U}{2},
$$
$$
a_c=\frac14+\frac{3t}{4\Delta_U},\qquad
a_d=\frac14-\frac{3t}{4\Delta_U}.
\tag{8}
$$
DeltaU 是原差单位。
Dt 的付款恰是 DeltaU²-Dt=16e 的有限原误差，不是未知 norm 的新逆。

因此可取纯权系数环
$$
R=\mathbf Q[t,(t\,h\,d_t\,(t+1)\,D_t)^{-1}]
$$
和完整自由二次 R[DeltaU]/(DeltaU²-Dt)。
实际两根都保，所有底环 nil 亦保。
交换 DeltaU 符号恰交换真实 c,d 两个标签和权，不改变对称 trace。

未取 Ev 商时，完整关系为
$$
U_c+U_d=2-t,\quad U_cU_d=-2t(t+1)-4e,
$$
$$
\Delta_U^2=D_t+16e,\quad
a_cU_c+a_dU_d=(t+1)/2,
$$
$$
a_cU_c^2+a_dU_d^2=(t+1)(t+2)/2+2e.
\tag{9}
$$
每次使用 (8) 都携带 (9) 的有限差，不先删除 Ev。

## 4. 真实 i 行的完整恢复

在 (3) 上，归一后的三个 polar 是
$$
N_{\widetilde G}(U)=0,\quad
C_{N_{\widetilde G}}(\mathbf1,U)=0,\quad
C_{N_{\widetilde G}}(U,e_i)=0,\quad
C_{N_{\widetilde G}}(\mathbf1,e_i)=\alpha/2.
\tag{10}
$$
每个零或常数均有第 1–2 节的原普通误差，不是自由 Gram 假设。

设 gi 是 Gtilde 的 i 行，以下记为 g。
由完整原 N 的三矩式，保 self 与 Ev 费用后，有
$$
g_i=0,\quad
\sum_{\rm rest}a_jg_j=2f+1,\quad
\sum_{\rm rest}a_jU_jg_j=-2,
$$
$$
\sum_{\rm rest}a_jU_j^2g_j
=f\,\sigma_2s/\alpha-\sigma_2,
\qquad \sigma_2=-3t^2.
\tag{11}
$$
其未商版本直接来自前稿 (18)：
Rd/delta=1、RU/delta=-2，
sigma2 的真实值为 -3t²-4e，
并保 Eself、H0 与所有 Gjj。

定义
$$
R(X)=(2-X)\left(2-\frac{3X}{d_t}\right),
$$
$$
T(X)=(X-2)\left[-1+\frac{3t^2+4}{2B}X-\frac{X^2}{B}\right].
\tag{12}
$$
由原四矩及特征递推，T 的三矩为 (1,-2,3t²)，
R 的三矩为 (2,0,6B/dt)，且两者在 Ui=2 处为零。
因此旧三点加权 Vandermonde 给
$$
g_j=fR(U_j)+T(U_j)
\tag{13}
$$
模第 (11) 节列明的全部原误差。
反向也由同一个 Vandermonde 返回，未付新头。

设
$$
\boxed{k=\frac{3f}{d_t}+\frac{3t^2+4}{2B}.}
\tag{14}
$$
目前不假定 k 是单位。
用三个 rest U 的完整三次，在 Ev 商内有
$$
g=g_0+k\,E,\qquad E=U^2-2U,
$$
$$
g_0=4z\,\mathbf1-(2z+1/s)U+(2/s)e_i.
\tag{15}
$$
在未取 Ev 商的四坐标中，(13) 与 (15) 的额外差明确为
$$
(0,0,4e(t-U_c)/B,4e(t-U_d)/B).
\tag{16}
$$
这给原行恢复的所有 Ev 费用，而不是只验 e=0。

## 5. 只用两矩、先保一个真实边参数

以被省略的点标号，定义三条真实加权 rest 边
$$
C_b=a_ca_d\widetilde G_{cd},\quad
C_c=a_ba_d\widetilde G_{bd},\quad
C_d=a_ba_c\widetilde G_{bc}.
$$
原 F 定义、J0 和 (11) 给
$$
\sum C_j=S_0:=sf-\alpha=sz-(1-\alpha),
\qquad
\sum U_jC_j=-2\alpha.
\tag{17}
$$
若 self 暂独立，在同一 normalized G 上两矩差明确为
$$
\sum C_j-S_0=
\frac12\left(\alpha^2\widetilde G_{ii}
-\sum_{\rm rest}a_j^2\widetilde G_{jj}\right),
$$
$$
\sum U_jC_j+2\alpha=
2L_i-2sJ_0-\alpha^2\widetilde G_{ii}
+\sum_{\rm rest}a_j^2\widetilde G_{jj}(U_j-1).
\tag{17a}
$$
这里 polar 也取 normalized G，另保 delta 定义差及 Ui-2。
没有把对角或两 polar 免费置零。

先取 Cb=Z0 为原未恢复的实际边参数。
其余两边由旧 Uc-Ud 单位恢复：
$$
C_c=\frac{-2\alpha-tZ_0-U_d(S_0-Z_0)}{U_c-U_d},
\qquad
C_d=\frac{U_c(S_0-Z_0)+2\alpha+tZ_0}{U_c-U_d}.
\tag{18}
$$
与 (15) 的 i 行及零对角一起，定义比较矩阵 Gdagger(f,Z0)。
原 Gtilde-Gdagger 的每一条目由 (11)、(16)、
(17) 两矩误差和所有 self 来源给出。
这里尚未使用 k 逆或 Ei。

在 e=0，Gdagger 的 F 确为 f；
其 N(U)、J0、Li 为零，Ji=alpha/2。
这些都由同一 Gdagger 的 D/d/F 逐项计算，
而非附加独立矩阵条件。
未取商的偏差按 (9)、(11)、(16) 逐项返回。

## 6. 原 i mean 与节点 H 支付整个 k

置
$$
T_2=\sum_{\rm rest}U_j^2C_j,\qquad
Q_E=T_2-6t^2S_0+4\alpha+sBk.
\tag{19}
$$
用 (15) 及原四矩，在 e=0 有
$$
m_1:=\tau_a(g)=2z-1,\qquad
m_2:=\tau_a(g^2)=8z^2+2/s+2Bk^2,
$$
$$
S_g:=\sum_{\rm rest}g_j=8z-2/s+6t^2k.
\tag{20}
$$
直接代完整 i mean，得到
$$
\boxed{E_i(Gdagger)=8z+2kQ_E.}
\tag{21}
$$
因此在 k=0 上 Ei 会付 z=0，但本篇使用下述未分支恒等，
不先约化或删去 k 的 nil。

由真实 (10) 及
$$
N_{Gdagger}(e_i)=\beta z/12,\qquad \beta=12\alpha a_b=6\alpha s,
$$
有
$$
N_{Gdagger}(g_0)=6\alpha z/s.
$$
于是
$$
\begin{aligned}
&N_{Gdagger}(g)+4\widetilde\chi
-\frac{3\alpha}{4s}E_i(Gdagger)\\
&\quad=4\widetilde\chi+k\,Q_k,\\
Q_k&=C_{N_{Gdagger}}(g_0,E)+kN_{Gdagger}(E)
-\frac{3\alpha}{2s}Q_E.
\end{aligned}
\tag{22}
$$
N(E) 与交叉项只作为实际普通乘子，未把它们另设为零。

左端第一项是同一原 i 节点 H：
原 Gamma_i²H(xi) 按 delta³ 缩放，
并带完整节点、row、自项和 Ui-2 差。
第二项仅是原 i mean。
因为 chitilde=chi/delta³ 是旧单位，
(22) 给完整普通逆
$$
\boxed{k^\#=-Q_k/(4\widetilde\chi),\qquad
kk^\#-1=-S_k/(4\widetilde\chi),}
\tag{23}
$$
其中 Sk 是 (22) 左端扣除全部实际误差后的原成员。
第 (11) 节给这些误差的明确有限构造。

因此整个 k=0 面及其任意厚层在 (3) 上普通排除。
没有 F 逆、导数逆、任一单 mean 头或新权 norm 逆。
(23) 只在准确 J0=0 面成立，不搬到另一 polar 图。

## 7. 全三边和同一个 Gram 两参恢复

现在可以沿 (21) 的实际来源恢复
$$
T_2^*=6t^2S_0-4\alpha-sBk-\frac{4z}{k}.
\tag{24}
$$
其真实差满足
$$
T_2-T_2^*=\frac{E_i(Gdagger)}{2k}
$$
并保 (21) 的所有原误差。
这里使用的 k 逆恰是 (23)。

对 {j,l,m}={b,c,d}，三点 Vandermonde 给
$$
C_j^*=
\frac{T_2^*+2\alpha(U_l+U_m)+U_lU_mS_0}
{(U_j-U_l)(U_j-U_m)}.
\tag{25}
$$
用实际 (17) 的三矩差给其完整反向。
定义 Gstar(t,f)：
i 行为 (15)，对角零，三 rest 边是 Cj*/相应两权。
于是
$$
\widetilde G-Gstar(t,f)
$$
的全部六边、四 self 和 d/D/F 变化都有原 ordinary 来源。

所有条目只在旧系数环和已付 k 中，
且 k Gstar 的每个条目是 f 次数至多二的多项式。
不反某个 Cj、F、z 或后面的最高系数。

反向恢复必须使用实际 delta：
G=delta Gstar，加回上述实际误差，
并保 F-delta f、delta-2Ji/alpha、
原 K 边、Gamma、四 RNC 列和完整尺度。
不能把 Gstar 的任意一个比值点当作已满足真实 K 的物理解。

## 8. 同节点 P/H 消去 chi 的完整纯三次

原 i 节点 P/H 经 delta³ 缩放分别给
$$
P(g)+8\widetilde\chi,\qquad
N_{\widetilde G}(g)+4\widetilde\chi
\tag{26}
$$
的原成员式。
两倍 H 减 P，得到 2N(g)-P(g)，无新的幅度条件。
实际原标签分别是
delta^-3 Gamma_i³ Pfull(xi) 与 delta^-3 Gamma_i² Hfull(xi)，
再加完整节点、row、self 和 Ui-2 差。
这里没有把 P/H 两个 Gamma 次数混同。

令 P2g=sum_rest_pairs gjgl。
在 (17) 的同一个矩阵中，直接展开两节点与 Ei，
消去 Tg=sum gjCj，得到纯基表达
$$
\begin{aligned}
\Phi_N={}&-sP(g)+S_0(2m_1^2-m_2-P_{2g})\\
&+(2m_1-S_g)(m_1-sm_2/2).
\end{aligned}
\tag{27}
$$
它的实际普通来源是
$$
\Phi_N=
[2N_{\widetilde G}(g)-P(g)]
-\frac{2m_1-S_g}{2}E_i(\widetilde G)
\tag{28}
$$
加回完整 row、self、Ev、(17) 两矩及原归一误差。
这不是把两个系数分拆成无来源的额外零条件。

为使 (27) 成为完全固定输入，下列式均由 (15) 与原四矩给出：
$$
m_1=2z-1,\quad m_2=8z^2+2/s+2Bk^2,\quad
S_g=8z-2/s+6t^2k,
$$
$$
\begin{aligned}
P_{2g}={}&(16-12t^2)z^2-(16+12t^2)z/s-3t^2/s^2\\
&+12t^2(2-t)zk-6t^2(t+2)k/s\\
&+t^2(9t^2-4t-4)k^2,
\end{aligned}
\tag{29}
$$
$$
\begin{aligned}
P(g)={}&-\frac{2\beta z}{s^2}+\frac{\beta(s-2)}{3s^3}\\
&+3B\bigl[(2z+1/s)^2k+(2z+1)k^2+t^2k^3\bigr].
\end{aligned}
\tag{30}
$$
因此 PhiN 属于 R[f]，次数至多三，未作选根。

其最高系数可直接由 g=fR+T 取齐次最高层：
$$
[f^3]\Phi_N=
\frac{3s\,t^2h}{d_t^3}\,C(t),
\qquad C(t)=5t^2-32t+8.
\tag{31}
$$
这只是明确多项式的系数恒等，不是另开 f 非零图。
定义实际原源
$$
F_3=\frac{d_t^3}{3s\,t^2h}\Phi_N\in R[f].
\tag{32}
$$
它的 f³ 系数是 C(t)，C 的零面仍完整保留。

## 9. 同四 mean 的完整四次

用同一个 Gstar(t,f)，定义
$$
\Phi_E=k^2\sum_j a_jE_j(Gstar).
\tag{33}
$$
由于 kGstar 的条目 f 度至多二，mean 对 G 齐次二次，
PhiE 是 f 度至多四的多项式。

该表达先在完整 (8) 的自由二次中形成。
交换 DeltaU 符号同时交换 c,d 的真实节点、权和边，
所以 (33) 不变。
写成 A(f)+DeltaU B(f) 后，不变性给 2DeltaU B=0；
旧 DeltaU 单位及 char0 因而给 B=0。
故 PhiE 确属于 R[f]，不是选择某个 Uc/Ud 根之后的值。

完整剩余 source 为原四 mean，
以及 (24)、(25) 的实际恢复和全部同 G 的二次误差。
乘 k²只正清，不丢 k=0，因为它已经有 (23) 的原 ordinary 单位见证。

最高层同样可直接固定。
由 (24)、(25)，Gstar/f 的 f 最高层是前平方零稿的明确矩阵 Gflat：
i 行为 R；
三边的互补矩为
sum C=s、sum U C=0、sum U²C=9st²(t-1)/dt。
此说法是对 kGstar 的有限最高系数运算，不要求实际 f 可逆。

前稿已逐项展开
$$
\sum a_jE_j(Gflat)=\frac{6t^2}{d_t^2}D(t),
\qquad D(t)=35t^2-2t-1.
$$
又 [f]k=3/dt，故
$$
[f^4]\Phi_E=\frac{54t^2}{d_t^4}D(t).
\tag{34}
$$
定义
$$
G_4=\frac{d_t^4}{54t^2}\Phi_E\in R[f].
\tag{35}
$$
它是完整真实原 mean 来源，f⁴ 系数为 D(t)。

## 10. 真首一四次与全剩余输入

固定 QQ 恒等
$$
(2590t+517)C(t)+(2273-370t)D(t)=1863
$$
在全部 t 上成立。
所以
$$
\boxed{
M_4(f)=\frac{(2590t+517)fF_3+(2273-370t)G_4}{1863}
}
\tag{36}
$$
是字面首一 f 四次，且有完整原 ordinary 成员式。
没有倒 C、D 或任一未知最高系数，两个零头的全部厚度都在 (36) 内。

初始 R[f]/(M4) 真为自由四元模，基 1,f,f²,f³。
之后仍须施加完整 F3、G4、所有其它 P/H/mean、真实 K/列/幅度匹配、
以及全部原支持和父稿 28 条真余式（含 FbarZ）。

支持局部化以后，不把该物理商自动称为全 R 上自由四元或有限四元。
只在给定 Artin 底环及完整原支持上，
Fitting 直和因子与取商给至多四倍的该比值环境长度。
t、原位置、delta、Gamma 和公共 tau0 均未由这个四次计数。

这是原两参 Gram 比值的必要首一输入。
反向仍按 (25)、(5) 恢复同一个 G，并施完整原物理来源；
单独一个 M4 根不构成物理解。

## 11. 全部未商费用与两向普通返回

这里列出前文每个简写等式的有限错误来源。
没有一步以约化点上的成立代替 nil 上的 ordinary 成员。

首先，原四低 H 的三角式和前稿常数证书给 (2) 的实际乘子。
H2 的 j2 逆返回 Li；H3 的 j2 Ji 逆返回 a1；
所有查询、khat 和原尺度差沿父稿完整保存。
Ji 的逆来自 (2)，不是根据“Ji 非零”作域上判断。

其次，完整 (11) 使用三个实际矩。
保 self 时，直接以原式
$$
\alpha M_2=F\sigma_2s+2Fe+2H_0-\alpha\sigma_2R_d-E_{\rm self}
$$
和 M0/M1 同点归一。
sigma2=-3t²-4e，Eself 保全部四个独立 Gjj。
差向量经原加权 Vandermonde 的完整逆给每个 i 行误差。
(16) 另显式给原立方递推的 Ev 差。

若采用 Gdagger，原第一、二 rest 矩的差经 (18) 的同一线性逆返回。
所有对角和 i 行差同时保存。
因此 Gtilde-Gdagger 的每个条目都有原标签。

为核 (21) 的完整 Ev，令
b0=-2z-1/s，m1=2z-1，m2=8z²+2/s+2Bk²，
Sg=8z-2/s+6t²k。
对 g=g0+kE 的实际矩偏差为
$$
\Delta m_1=2ek,\qquad \Delta S_g=8ek,
$$
$$
\Delta m_2=
2eb0^2+4ek(2z-1/s)
+k^2[(6t^2+4t)e+8e^2].
\tag{37}
$$
设 m1a=m1+Deltam1 等。
完整 Ei 比较式的 Ev 误差是
$$
E_{E,v}=
s\Delta m_2-2S_0\Delta S_g
-2s(m_{1a}^2-m_1^2)+4S_0\Delta m_1.
\tag{38}
$$
其中所有平方项完整保留。
若 G 与比较矩阵另有差，再加同点 mean 二次差，不冻结 D/d/F。

同样，N(g0)-6alpha z/s 的完整误差可直接按三 polar 写出。
令 A0=4z、B0=-2z-1/s、C0=2/s，则
$$
\begin{aligned}
E_{N,0}={}&B0^2H_0+A0B0J_0+B0C0L_i\\
&+A0C0(J_i-\alpha/2)
+C0^2\bigl(N(e_i)-\beta z/12\bigr),
\end{aligned}
\tag{39}
$$
全部 N、polar 取同一当前比较矩阵。
最后一项用完整恒等
$$
N(e_i)-\beta z/12=
\frac{\beta}{12}(F_{\rm current}-f)
+\frac{\beta}{6\alpha}(J_i-\alpha/2)+\frac{\alpha^2}{4}G_{ii}
\tag{40}
$$
返回；不漏独立 self 或 F 变化。

所以 (22) 的完整额外误差是
EN0-(3alpha/(4s))EEv，
再加原节点、i 行与全部 G 的实际定义差。
扣回它后，Sk=4chitilde+kQk 是真正原来源，
(23) 的 unit 见证在未约化底环成立。

为固定 (20)、(27)–(35) 所有权矩替换的未商费用，
置 m0(e)=m1(e)=1、m2(e)=2+2e、m3(e)=4+6e，
并对 j=4,5,6 使用字面递推
$$
m_j=4m_{j-1}-(4-3t^2-4e)m_{j-2}
-[2t^2(t+4)+4(t+2)e]m_{j-3}
+(4B+8te)m_{j-4}.
\tag{40a}
$$
三个 rest 的非加权矩 p0=3、p1=2、
p2=4+6t²+8e 则按
$$
p_j=2p_{j-1}+(3t^2+4e)p_{j-2}-(2B+4te)p_{j-3}
\tag{40b}
$$
递推至四次。

令 c1=-2z-2k-1/s、qg(X)=4z+c1 X+kX²。
其在 Ui=2 的值为 -2/s，而真实 gi=0。
所以 r=1,2,3 的完整加权矩就是
$$
M_r(e)=
\sum_{a_0+a_1+a_2=r}
\frac{r!}{a_0!a_1!a_2!}(4z)^{a_0}c1^{a_1}k^{a_2}
m_{a_1+2a_2}(e)-\alpha(-2/s)^r.
\tag{40c}
$$
实际 P(g)=M3/2-3M1M2/2+M1³。
实际 P2g 则是
[(sum_rest qg(Uj))²-sum_rest qg(Uj)²]/2，
各项由 (40b) 明确给出。
(29)、(30) 正是这两个有限多项式在 e=0 的值。

因此每一权矩误差 F(e)-F(0) 都以字面有限商
sum_{j>=1}[e^j]F(e) e^(j-1) 乘 e 返回。
不除 e，不选根，所有 e²/e³ 项保留。
若式内有已付单位分母，先正乘其完整幂，施同一有限商，
最后用其实际 ordinary 逆和逆定义差返回。
这也覆盖 (8) 自由二次的系数投影与 (33) 的纯基下降。

对 (27)–(35)，完整 P 三次差用
$$
P(V+\epsilon)-P(V)=
3T_P(V,V,\epsilon)+3T_P(V,\epsilon,\epsilon)+P(\epsilon).
$$
完整 N 二次差用 CN(V,epsilon)+N(epsilon)；
实际 G 变化另加 N_DeltaG(V+epsilon)。
P 的 Ui³ 与 H 的 Ui² 节点费分别保
12delta_i+6delta_i²+delta_i³ 和 4delta_i+delta_i²。

所有 mean 差使用完整
$$
\begin{aligned}
\Delta E={}&\Delta evec-2D\Delta d-2(\Delta D)d
-2(\Delta D)(\Delta d)\\
&-4d\Delta d-2(\Delta d)^2
+4F\Delta d+4(\Delta F)d+4(\Delta F)(\Delta d).
\end{aligned}
\tag{41}
$$
D、d、F 均随实际 G/权变化。
(24)、(25) 的每个线性误差、原曲线列的完整 self 平方，
均经 (41) 返回全部四 mean。

若 (5)、(7)、(8)、Gamma 或原 K 暂独立，
按固定顺序施有限差
X^n-Y^n=(X-Y)sum X^(n-1-r)Y^r。
旧单位与本篇 Ji、delta、k 的每次逆都使用其明确 ordinary 见证；
不能省略逆定义的误差。

最后仍保实际 chi=eta³、tau0=gamma_w、
m=tau0²/eta、sact=tau0/eta 和全部 Gamma/K 原匹配。
delta 是一个真实 Gram/polar 比值单位，不取代这些原幅度。
两 primitive 图沿父稿实际 Sym5 运输，完整无穷端不删。

## 12. 准确后继边界

本篇只完成 J0=0 分支的真实 k 单位、同点两参 Gram 恢复及首一 f 四次。
J0 开图、全部真实位置相容、未使用的 P/H/mean 和共同尺度仍保留。
既有 28/56 原输入继续共同施加；没有新增无来源的偶/奇零条件。

所有证明是有限 ordinary 运算，保持原重数和 nil。
没有运行任何数学程序、导入、AST、pilot 或新的 FIRST，
也没有重开任何冻结尾。

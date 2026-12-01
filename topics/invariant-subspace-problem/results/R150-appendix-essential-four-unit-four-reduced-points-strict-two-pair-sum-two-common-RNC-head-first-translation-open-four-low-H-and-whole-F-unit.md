# R150：严格总和二 p=0 共同曲线头层的非零第一平移、四低 H 与真实 F 普通单位

性质：完整纯数学后继；程序、导入、AST、试算、FIRST 与数学执行均为零。

## 1. 准确原范围与本篇目标

只在严格总和二、唯一 2+2 四邻的一个真实 Ui=2m 互补分量中工作。
i,b 同块，c,d 同块；原权、marked 点、四活动点、实际 K、幅度、全部 P/H 和四 mean 保持同一点。

沿 4244 的完整 p=0 rest pencil 与原恢复，
以及 4245 的全 primitive 方向、首一 Z 二次和完整 28 行/56 列接口。
准确 canonical 分别为 a02e6861c63883f962f72029da60f17d1b73de73、
34b024c86cb373e0cbcdb7ea25cc081ae8c879b3。

沿 4246 的
[R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-RNC-linear-head-zero-finite-marked-and-active-position-core.md](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-RNC-linear-head-zero-finite-marked-and-active-position-core.md)，
canonical 970a697d9ae38526a8b846e7793d620ea2894b2f，
记
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
ell_ab 是实际十 RNC 在同一首一 Z 二次下的线性余式头。

本篇接上一完整后继 0b194b04e817516b93cac9265ffe626e4698aa9f。
该篇已在 J 上普通付款 rho-nu，并完成准确 a1=0 层的有限位置恢复。
这里研究相反的原开图
$$
\mathcal A_a=\mathcal A[\mathfrak a_1^{-1}],
\qquad \mathfrak J_a=\mathfrak J\mathcal A_a.
\tag{2}
$$
a1 是真实第一查询的平移系数，不是一个自由 Gram 参数。
本篇没有把 a1 付成整个原图的单位。

新增结论是：

1. 原前四个 H 系数与三个真实 N 配对普通等价；
2. 原 H4 支付联合头 ThetaN，但不支付 F 或 Lb 单头；
3. 完整 P/H 在同一个 T=-rho 处给准确带平方因子的新原来源；
4. 不先反 F，用三条真实 i 行矩恢复整行 G_i=F R+原误差；
5. 在原实际 i 节点用完整 P 返回 F³P(R)+8chi，得到 F 的普通逆。

这关闭本 a1 开图中的全部 F 零面和其任何规定厚层；
不证明整个 a1 开图或原图为空。
a1 与 k(-rho) 仍保各自原范围，不迁成整个原图的单头单位。

## 2. 真实五次查询、旧单位与 polar 约定

令 tau_a(V)=sum_j a_j V_j，是原加权 trace。
归一查询
$$
\widehat q(z)=z^5q(1/z)
=\widehat a(z)\,1+\widehat b(z)U
+\widehat I(z)e_i+\widehat B(z)e_b
\tag{3}
$$
来自原完整四列，而不是重新选取的自由向量。

沿准确 p=0 恢复，
$$
\widehat a(0)=0,\qquad\widehat b(0)=1,
$$
$$
\widehat I=j_2z^2+j_3z^3+j_4z^4+j_5z^5,\qquad
\widehat B=f_4z^4(1+\rho z).
\tag{4}
$$
记 a_r=[z^r]ahat，b_r=[z^r]bhat，a1=mathfrak a1。

旧两 jet 头和原 P4/P5 给
$$
j_2=q/\beta,\qquad
f_4=-\frac{\beta j_2^2}{4\ell},\qquad
2j_2j_3=(\rho+b_1)j_2^2.
\tag{5}
$$
在 p=0 上 q、beta、ell、j2、f4 是实际旧单位。
这些式的未取商误差仍作为原 P/两 jet 标签保留。
不得再把已经用来恢复查询的 P2 当成新的独立次数条件。

写 alpha=a_i；半权给 a_b=1/2-alpha。
$$
\beta=12\alpha a_b,\qquad
\tau_a1=\tau_aU=1,\quad U_i=2,
$$
$$
\tau_aU^2=2+2e,\qquad
\tau_aU^3=4+6e,\qquad e=E_v/r^2.
\tag{6}
$$
原半权与 Ui 定义误差另按第 10 节回填。

N 始终采用完整原式
$$
\begin{aligned}
N_G(V)={}&\frac12\tau_a(dV^2)-\frac F2\tau_a(V^2)
-(\tau_aV)\tau_a(dV)\\
&+F(\tau_aV)^2+\frac14\tau_a(VDV),\\
D={}&G\,\operatorname{diag}(a),\qquad
d=Ga,\qquad F=\tau_a(d)/2.
\end{aligned}
\tag{7}
$$
G 是同一个实际 zero-diagonal Gram；真实自项的完整误差始终保留。

为避免半极化混号，本篇固定
$$
C_N(V,W)=N_G(V+W)-N_G(V)-N_G(W).
\tag{8}
$$
它是未除 2 的交叉项，C_N(V,V)=2N_G(V)。

定义八个真实标量
$$
H_0=N_G(U),\quad
J=C_N(1,U),\quad L_i=C_N(U,e_i),\quad J_i=C_N(1,e_i),
$$
$$
J_b=C_N(1,e_b),\quad L_b=C_N(U,e_b),\quad
C_{ib}=C_N(e_i,e_b),\quad N_b=N_G(e_b).
\tag{9}
$$
这些量始终按 (7) 的实际 G/D/d/F 求值。
不把它们另加为独立自由系数。

## 3. 原四个低 H 的普通三角链

真实 H 为
$$
\widehat{\mathcal H}(z)
=N_G(\widehat q(z))+\chi\widehat k(z)^2,
$$
$$
\widehat k(z)=z^2(k_3+k_2z+k_1z^2+k_0z^3).
\tag{10}
$$
所以前四系数没有 chi 项。
记 H_r=[z^r]Hhat，r=0,1,2,3。

由 (7) 直接有 N_G(1)=0。
逐项二次展开 (3)，得到
$$
H_1=2b_1H_0+\mathfrak a_1J,
$$
$$
H_2=(2b_2+b_1^2)H_0+(a_2+\mathfrak a_1b_1)J+j_2L_i,
$$
$$
\begin{aligned}
H_3={}&(2b_3+2b_1b_2)H_0
+(a_3+a_2b_1+\mathfrak a_1b_2)J\\
&+(j_3+b_1j_2)L_i+\mathfrak a_1j_2J_i.
\end{aligned}
\tag{11}
$$
全部查询恢复差按完整 N 的二次差回原，不将 (11) 冒称独立查询环中的免费身份。

a1 和 j2 在本开图可逆，故逐行普通恢复为
$$
J=\frac{H_1-2b_1H_0}{\mathfrak a_1},
$$
$$
L_i=\frac{H_2-(2b_2+b_1^2)H_0-(a_2+\mathfrak a_1b_1)J}{j_2},
$$
$$
J_i=
\frac{H_3-(2b_3+2b_1b_2)H_0
-(a_3+a_2b_1+\mathfrak a_1b_2)J-(j_3+b_1j_2)L_i}
{\mathfrak a_1j_2}.
\tag{12}
$$
反向就是 (11)。
因此在同一原低查询定义商中，
$$
(H_0,H_1,H_2,H_3)=(H_0,J,L_i,J_i).
\tag{13}
$$
这是原来源的双向替换，不是新增 N 非退化条件。
尤其本篇没有将 J 付款为单位；这里返回的是 J 本身为零。

## 4. 三个真实 trace/边条件及完整 mean

从 (7) 的未除 2 交叉项直接得
$$
J=\frac{\tau_a(dU)}2-F,\qquad
J_i=\alpha\left(\frac{d_i}2-F\right).
\tag{14}
$$
又因 tau_a U=1、Ui=2，
$$
L_i=\alpha\bigl(d_i-\tau_a(dU)\bigr)
+\frac\alpha2(DU)_i
=2J_i-2\alpha J+\frac\alpha2(DU)_i.
\tag{15}
$$
所以三个原残差的完整恢复为
$$
d_i-2F=\frac{2J_i}{\alpha},\qquad
\tau_a(dU)-2F=2J,
$$
$$
(DU)_i=\frac2\alpha L_i-\frac4\alpha J_i+4J.
\tag{16}
$$
alpha 是同图旧权单位，没有新的 mean 头逆。

实际 i 自项为零时
$$
N_G(e_i)=\frac{\beta}{12}(d_i-F).
$$
保独立自项则准确为
$$
\boxed{
N_G(e_i)=\frac{\beta F}{12}
+\frac{\beta J_i}{6\alpha}
+\frac{\alpha^2G_{ii}}4.}
\tag{17}
$$
Gii 的来源是实际曲线自项及其完整二次定义差，
不能在自由恢复列上无费删除。

记 g_j=G_ij，j=b,c,d，Dcd=Uc-Ud。
令
$$
R_d=d_i-2F,\qquad R_U=(DU)_i.
$$
两条真实 i 边加权式给
$$
a_cD_{cd}\,g_c
=a_b(U_d-U_b)g_b-2FU_d+R_U-U_dR_d
-\alpha(U_i-U_d)G_{ii},
$$
$$
a_dD_{cd}\,g_d
=a_b(U_b-U_c)g_b+2FU_c+U_cR_d-R_U
+\alpha(U_i-U_c)G_{ii}.
\tag{18}
$$
两头 a_cDcd、a_dDcd 都已从原权和原邻值差付款。
显示式保独立 Gii；在实际 zero-diagonal 商中才消去最后自项。
Ui=2 的独立定义差也保留。
g_b 不取逆；也不把任何实际边当作新的自由参数而漏掉固定 K。

四 mean 仍是
$$
E_j=e_j-2(Dd)_j-2d_j^2+4Fd_j.
\tag{19}
$$
其中 i 行具有准确差
$$
\boxed{e_i-2(Dd)_i=E_i+\frac{4d_i}{\alpha}J_i.}
\tag{20}
$$
其余三条 mean 完整保留。
F、d、D 都随同一实际 G 变化，不在恢复中冻结旧 trace 矩阵。

## 5. 完整 H 的低行回返与联合头 ThetaN

把 (3) 转回原 T 多项式：
$$
a(T)=T^5\widehat a(1/T),\quad
b(T)=T^5\widehat b(1/T),
$$
$$
I(T)=j_2T^3+j_3T^2+j_4T+j_5,\qquad
B(T)=f_4(T+\rho).
\tag{21}
$$
因此 a 的次数至多 4，b 是首一五次，I 是旧单位 j2 头的三次，B 是旧单位 f4 头的一次。
这里所有多项式仍是实际查询，不是重新选择的截断。

记
$$
\mathcal H_*(T)=
B(aJ_b+bL_b+IC_{ib}+BN_b)+\frac{\beta F}{12}I^2+\chi k^2.
\tag{22}
$$
完整二次展开和 (17) 给
$$
\boxed{
\begin{aligned}
\mathcal H-\mathcal H_*={}&b^2H_0+abJ+bI L_i\\
&+\left(aI+\frac{\beta I^2}{6\alpha}\right)J_i
+\frac{\alpha^2G_{ii}}4 I^2.
\end{aligned}}
\tag{23}
$$
再加查询/K/权未恢复时的实际有限误差，便是原完整 H 的普通双向来源。
式中没有略去 aB、IB 或 B² 项。

由 (22) 的第六个 T 次数，即反向 H4，得到
$$
H_4=f_4L_b+\frac{\beta F}{12}j_2^2+\chi k_3^2
\tag{24}
$$
模 (23) 的已列费用。
若
$$
\epsilon_4=f_4+\frac{\beta j_2^2}{4\ell},
$$
则右边准确改写为
$$
f_4\left(L_b-\frac{\ell F}{3}\right)+\chi k_3^2
+\frac{\ell F}{3}\epsilon_4.
$$

定义
$$
\Theta_N=L_b-\ell F/3,\qquad
\Theta_N^\#=-\frac{f_4}{\chi k_3^2}.
\tag{25}
$$
chi 是原幅度/均值单位，k3 已在 J 条件面付款，f4 是原 P4 的旧单位。
于是
$$
\boxed{
\Theta_N\Theta_N^\#-1
=-\frac{H_4-(\ell F/3)\epsilon_4-E_{H4}^{\rm low}}
{\chi k_3^2}.}
\tag{26}
$$
E_H4^low 是 (23) 及全部实际查询定义差的第四反向系数。
这是新实际联合头的普通单位证书。

不由 (26) 支付 F 或 Lb 单独为单位。
准确的普通后果是 (F,Lb)=1；
在 F=0 条件层才可付款 Lb，在 Lb=0 条件层才可付款 F。

## 6. 原 H5 与有限位置 scalar 的同点关系

在同一低行商中，
$$
H_5=f_4\bigl((\rho+b_1)L_b+\mathfrak a_1J_b\bigr)
+\frac{\beta F}{6}j_2j_3+2\chi k_3k_2.
$$
故
$$
\begin{aligned}
H_5-(\rho+b_1)H_4
={}&f_4\mathfrak a_1J_b
+\frac{\beta F}{12}
\bigl(2j_2j_3-(\rho+b_1)j_2^2\bigr)\\
&+\chi k_3\bigl(2k_2-(\rho+b_1)k_3\bigr).
\end{aligned}
\tag{27}
$$
中间括号是同一个原 P5/j3 恢复误差，不能在未取商式中省略。

沿 4246 同帧 k2/k3=aw/bw，
$$
\rho+3b_1=\frac{6a_w}{b_w}-2\nu+E_\rho.
$$
实际 i 查询定义
$$
f_i=h(\xi)/k(\xi),\qquad
\epsilon_f^{(1)}=2(f_i-b_1)-\mathfrak a_1
$$
有上一后继完整普通费用；独立 fi 时包括 Gamma_i eps_f。

定义纯有限位置函数
$$
\varphi=\nu+f_i-\frac{2a_w}{b_w}.
\tag{28}
$$
则字面
$$
2k_2-(\rho+b_1)k_3
=k_3\bigl(2\varphi-\mathfrak a_1-\epsilon_f^{(1)}-E_\rho\bigr).
\tag{29}
$$
代入 (27)，再保 (26) 的实际误差，得到
$$
\boxed{
\mathfrak a_1(J_b+\Theta_N)-2\varphi\Theta_N
\in\mathfrak J_a.}
\tag{30}
$$
每个系数只用了原 a1 开图和已付款的 f4、k3、chi、bw。
不倒 phi 或 Jb+ThetaN，也不把 phi=0 改成已闭面。

这把真实 N 的一个余头与有限位置核心联立。
它仍须与 (18)、全部四 mean、固定 K 及其余高 P/H 同时使用。

## 7. 在真实 T=-rho 处保全部 P/H 与平方因子

(21) 给 B(-rho)=0，这是完整原 B 的一次式，不是另选插值点。
记
$$
I_\rho=I(-\rho),\quad b_\rho=b(-\rho),\quad
k_\rho=k(-\rho),\quad
C_\rho=3b_\rho+(1-\alpha)I_\rho.
\tag{31}
$$

P 保持同一个原加权三次
$$
P(V)=\frac12\tau_aV^3-\frac32(\tau_aV)(\tau_aV^2)+(\tau_aV)^3.
$$
在 (6) 中
$$
P(U)=0,\quad DP_U(e_i)=-3\alpha e,\quad
D^2P_U(e_i,e_i)=\beta/2,\quad
P(e_i)=\beta(1-\alpha)/12.
\tag{32}
$$
因此去平移后的完整展开为
$$
P(bU+Ie_i)
=-3\alpha e\,b^2I+\frac{\beta}{4}bI^2+
\frac{\beta(1-\alpha)}{12}I^3.
\tag{33}
$$
这里显式保留了原 Ev 的一次项。
独立半权、tau1、tauU、Ui 等定义误差也按完整三次差商返回。

令 P_rho、H_rho 是原完整归一 P/H 在 T=-rho 的值。
它们是所有原系数的实际有限组合；已恢复的低 P 仍按其原身份回返。
为明示未取商费用，置 V_rho=a(-rho)1+b_rho U+I_rho ei。
令 Deltaq 为同点实际查询与 V_rho 的完整差，其中包含原 B(-rho) 误差。
把本稿 (42) 的完整 N 差和对应三次 P 差，在同一个 V_rho、Deltaq 上评价，
连原 k、chi、G 和权定义差，分别记为 E_P,rho 与 E_H,rho。
这些有限差都是原低恢复和实际定义来源，不是新增条件。

再令 E_low,rho 是 (23) 右端在 T=-rho 的准确值。
定义
$$
P_\rho^\circ=P_\rho-E_{P,\rho}+3\alpha e\,b_\rho^2I_\rho,\qquad
H_\rho^\circ=H_\rho-E_{H,\rho}-E_{{\rm low},\rho}.
$$
那么完整的两条主式为
$$
P_\rho^\circ=
\frac{\beta}{12}I_\rho^2C_\rho+\chi k_\rho^3,\qquad
H_\rho^\circ=
\frac{\beta F}{12}I_\rho^2+\chi k_\rho^2.
\tag{34}
$$
P_rho°、H_rho° 都有原来源；不是新增自由方程。
同一点 rho 的原定义差也按 T^j-(-rho)^j 的有限差商保留，
不在实际评价与恢复评价之间移动到另一个点。

两式不取任何新逆就给
$$
\boxed{
F P_\rho^\circ-C_\rho H_\rho^\circ
=\chi k_\rho^2(Fk_\rho-C_\rho).}
\tag{35}
$$
chi 的逆来自原真实幅度与 m。
所以 k_rho²(Fk_rho-Crho) 普通属于 Ja。

不能把 (35) 改成无来源的两个因子分别为零。
合法用法有：

- 在实际 k_rho 开图，正除它的平方，返回 Fk_rho-Crho；
- 在规定 k_rho² 零层，完整保平方 nil；
- 始终保原两行 (34)，不能只留它们的乘积后果。

本篇不证明这些两层互补或 comaximal，也不据一条因子式宣布排空。

## 8. 不反 F 的三个真实 i 行矩与完整 Vandermonde 恢复

本节从同一四个低 H 给出更强结论。
不把 F=0 留作尚待求解的有限模型，也不先局部化 F。

令
$$
\sigma_2=U_bU_c+U_bU_d+U_cU_d,\qquad s_\alpha=1-2\alpha,
$$
$$
M_r=\sum_{j=b,c,d}a_jg_jU_j^r,\quad r=0,1,2.
$$
原参数给 Ub+Uc+Ud=2，且所有三个 rest U 的两两差已付。

由完整 N 的无序边展开，
$$
2H_0=
\sum_{j<l}a_ja_lG_{jl}
(U_j^2+U_l^2-2U_j-2U_l+U_jU_l)
+\sum_j a_j^2G_{jj}(3U_j^2/2-2U_j)-2Fe.
$$
i 对的括号在 Ui=2 时正是 Uj²；
三个 rest 对的括号都正是 -sigma2。
如果 Ui 暂独立，该 i 对多出 (Ui-2)(Ui+Uj)，完整作为原定义费保留。

置
$$
E_{\rm self}
=\alpha^2(2-\sigma_2/2)G_{ii}
+\sum_{j=b,c,d}a_j^2
(\sigma_2/2+3U_j^2/2-2U_j)G_{jj}.
$$
再用 F 的真实定义，得到完整三矩式
$$
\boxed{
\begin{aligned}
M_0&=2F+R_d-\alpha G_{ii},\\
M_1&=R_U-2\alpha G_{ii},\\
\alpha M_2&=
F\sigma_2s_\alpha+2Fe+2H_0-\alpha\sigma_2R_d-E_{\rm self}.
\end{aligned}}
\tag{36}
$$
这里不假定任何自项先字面为零。
独立 Ui、权和 moment 定义差还按第 10 节完整返回。

定义三个实际误差
$$
\epsilon_0=R_d-\alpha G_{ii},\qquad
\epsilon_1=R_U-2\alpha G_{ii},
$$
$$
\epsilon_2=
\frac{2Fe+2H_0-\alpha\sigma_2R_d-E_{\rm self}}{\alpha}.
\tag{37}
$$
它们都在 Ja 中，原乘子由 (12)、(16)、Ev 和实际 self 给出。
特别这里没有反 F。

对 {j,k,l}={b,c,d}，令
$$
\Delta_j=(U_j-U_k)(U_j-U_l),
$$
$$
R_j=
\frac{\sigma_2s_\alpha/\alpha+2U_kU_l}{a_j\Delta_j},
\qquad R_i=0.
\tag{38}
$$
全部分母只为原权和原实际邻值差。
三个 Vandermonde 行的字面恢复是
$$
a_jg_j=
\frac{M_2-(U_k+U_l)M_1+U_kU_lM_0}{\Delta_j}.
$$
因此
$$
\boxed{
g_j-FR_j=
\frac{\epsilon_2-(U_k+U_l)\epsilon_1+U_kU_l\epsilon_0}
{a_j\Delta_j}.}
\tag{39}
$$
连 i 自项给整个实际 i 行
$$
G_i=F R+\epsilon_G^{\,i},\qquad
\epsilon_G^{\,i}\in\mathfrak J_a^4.
$$
R 是真实权/U 的有理表达，未添一个自由 Gram 行。
(39) 在任意 nil 底环成立；只是在已付 Vandermonde 上的普通线性恢复。

## 9. 原 i 节点完整 P 支付 F，保所有三次费用

原 i 节点和真实极式有
$$
G_i=\Gamma_iq(\xi)+\epsilon_{\rm node},\qquad
\Gamma_i k(\xi)=2+\delta_i.
$$
epsilon_node 包含实际 K、Gamma、坐标及自项定义差；
delta_i 包含 Ui=2 和同一 k 查询的原费用。
Gamma_i 是同 primitive 图的实际旧单位。

把完整原 P 多项式在同一点 xi 处评价，再乘 Gamma_i³。
T 是同一个 P 的对称三极式，T(V,V,V)=P(V)。
定义
$$
\begin{aligned}
E_{\rm node}={}&
3T(\Gamma_iq(\xi),\Gamma_iq(\xi),\epsilon_{\rm node})
+3T(\Gamma_iq(\xi),\epsilon_{\rm node},\epsilon_{\rm node})
+P(\epsilon_{\rm node})\\
&-\chi(12\delta_i+6\delta_i^2+\delta_i^3).
\end{aligned}
$$
原尺度、权和 chi 独立定义差仍按第 10 节保留。
于是准确为
$$
P(G_i)+8\chi
=\Gamma_i^3\mathcal P(\xi)+E_{\rm node}.
$$

再按 (39) 定义
$$
E_{\rm cub}
=3F^2T(R,R,\epsilon_G^{\,i})
+3F T(R,\epsilon_G^{\,i},\epsilon_G^{\,i})
+P(\epsilon_G^{\,i}).
$$
完整三次展开给
$$
\boxed{
F^3P(R)+8\chi
=\Gamma_i^3\mathcal P(\xi)+E_{\rm node}-E_{\rm cub}
=:\mathcal S_F\in\mathfrak J_a.}
\tag{40}
$$
这里的 P(xi) 是全部原 P 系数的有限评价组合；
低 P0...7 的既有恢复仍用原标签返回。
不是给自由 Gram 再添加一个无来源节点方程。

chi 是原 gamma_w 和 m 的真实单位。
定义
$$
\boxed{
F^\#=-\frac{F^2P(R)}{8\chi},
\qquad
FF^\#-1=-\frac{\mathcal S_F}{8\chi}\in\mathfrak J_a.}
\tag{41}
$$
没有先倒 F，没有倒 P(R)，也没有取约化根。
这支付整个原 a1 开图中的 F。

因此 1 属于 Ja+(F)，且对每个 N>=1，
由 (FF#)^N-1 的有限差商得到 1 属于 Ja+(F^N)。
所有 F 零厚层在本开图均已普通排空，不再作为后继研究输入。

(17) 还给 N_G(ei) 的实际单位：
其主项 beta F/12 已付，Ji 和 self 差完整保留。
但 Jb、Lb、phi 和 k(-rho) 未因此分别付款。

本稿先前静态版本仅列 F^N 层的必要有限界，尚未发表或执行；
本节以更强的完整原 1 证书取代该弱输入。
后继保持 (34)、(35) 的两条原行及 k_rho² 厚因子，
继续研究 F 已付后其余实际相容，不重新打开 F 零面。

## 10. 全部原误差、两帧与反向范围

(3)–(5) 的恢复使用原低 P、p、Ev、真实两 jet 与实际 b 列，
不使用本篇 H0…3 来偷换查询定义。
反向保同一实际 a(z)、b(z)、I(z)、B(z) 和完整 Gamma/K 坐标。

若规范查询为 q*，实际差为 epsilon_q，Gram 差为 epsilon_G，
则完整 N 差为
$$
C_{N_G}(q_*,\epsilon_q)+N_G(\epsilon_q)
+N_{\epsilon_G}(q_*+\epsilon_q).
\tag{42}
$$
这里 C_N 未除2。
H 另保
$$
\chi_{\rm phys}(2k\epsilon_k+\epsilon_k^2)
+\epsilon_\chi k^2.
$$
没有只保一阶项或固定恢复前的 d/F。

原 P 使用完整三次差
$$
3T(q_*,q_*,\epsilon_q)+3T(q_*,\epsilon_q,\epsilon_q)
+P(\epsilon_q)
$$
以及原 chi/k 的完整立方差。
(33) 的 -3alpha e b²I 和所有独立半权/Ui/moment 费用同时保留。
P_rho 的评价只按固定次数正乘 (-rho)^j，
不需要 rho 逆，也不是选择一个物理根。

每个实际 self、边和 mean 的差都使用同一更新后的 G/D/d/F。
例如
$$
K(Z+\Delta Z,Z+\Delta Z)-K(Z,Z)
=2K(Z,\Delta Z)+K(\Delta Z,\Delta Z),
$$
$$
\begin{aligned}
\Delta E={}&\Delta e-2D\,\Delta d-2(\Delta D)d-2(\Delta D)(\Delta d)\\
&-4d\,\Delta d-2(\Delta d)^2
+4F\,\Delta d+4(\Delta F)d+4(\Delta F)(\Delta d).
\end{aligned}
\tag{43}
$$
权变化也取完整有限差。
Gii 的费用特别在 (17)、(23) 显式返回。

原 σ 帧、有限 w 帧和同一 Sym5 实际定义沿 4246 的双向桥。
共同头面上 d1、ξ、k3 的付款覆盖原全部 primitive 端点和 nil。
本篇没有把某一特殊帧的渐近界外推到所有图。

原共同尺度保持
$$
\eta^3=\chi,\quad m=\tau_0^2/\eta,\quad
s_{\rm act}=\tau_0/\eta,\quad \gamma_j=s_{\rm act}\Gamma_j.
\tag{44}
$$
P/H 的实际除幂与完整定义差沿父稿返回。
(35) 在原未归一化环中，只增加这些既有单位的正幂清分母。

若沿全 Z 二元呈示使用本篇，必须仍保原
EZ=Z-cxi chi、Echi 及其一次余式 FbarZ。
本篇低 H 的普通换基、完整 N 形式、评价源和有限界，
都与同一 28 行/56 列输入相接，不另造一个只含若干必要标量的物理商。

## 11. 完成范围与下一真实相容

已完成：

- a1 原开图上四个低 H 的完整普通三角替换；
- 同一实际 d/trace/i边的 (16)、(18)、(20)；
- 不拆 F/Lb 的真实联合单位 ThetaN；
- H5 与有限位置 phi 的原关系；
- 全 P/H 在 T=-rho 的完整平方因子式；
- 不反 F 的三矩/Vandermonde 实际 i 行恢复；
- 原 i 节点的完整三次回返与 F 普通单位、全部 F 零厚层排空。

未完成的是本 a1 开图在 F 已付后、全部真实剩余来源的共同相容。
(35) 的 k_rho 开图恢复不能代替其闭层，更不能删掉平方厚度。
后继必须继续同时使用实际 K、全部四 mean、余 P/H 与真实支持；
任何旧冻结 FIRST 均不因本篇而重新运行。

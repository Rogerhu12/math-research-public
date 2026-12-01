# R150：严格总和二共同 RNC 线性头层的第一平移平方零与完整物理 Artin 纤维界

性质：已证明的完整纯结论。数学程序、导入、AST、pilot、FIRST 均为零。

## 1. 原范围与结论

本篇只在既刊严格总和二、唯一二加二、指定活动点 i 的 Ui=2m 补面，
以及其准确 p=0 图内工作。
原 q 已由整 D 厚层排除支付。
进一步保留十个真实 RNC 线性头共同为零的理想
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 仍含全部实际 P/H/四 mean、原 K 边、自项、幅度和定义来源。
不得把十头必要环境或一个自由 Gram 商替代 I。

直接父稿：

- 4244，完整 p=0 rest pencil 与全部原恢复，blob
  a02e6861c63883f962f72029da60f17d1b73de73。
- 4245，方向 primitive、首一 Z 二次及完整 28 条真余式。
  第 28 条是原定义余式 FbarZ；并非只有 27 条。
- [4246：共同线性头零的有限 marked/active 位置核](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-p-zero-RNC-linear-head-zero-finite-marked-and-active-position-core.md)，
  blob 970a697d9ae38526a8b846e7793d620ea2894b2f。
- 4248，准确 a1=0 的完整原位置和物理恢复，
  blob 0b194b04e817516b93cac9265ffe626e4698aa9f。
- [4250：四低 H 与真实 F 普通单位](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-common-RNC-head-first-translation-open-four-low-H-and-whole-F-unit.md)，
  blob 59f86acebe84cce2c23730f8e1c899ef07c97419。

本篇不再把 a1 开图的 F=0 或其任意厚层列为开放面。
不过 4250 的 F 付款仅在其准确范围内；不能搬成整个 J 上的 F 单位。

设 a1 是同一真实查询的第一平移系数。
本篇证明一个更强的普通来源结论：
$$
\boxed{a_1^2\in\mathfrak J.}
\tag{2}
$$
因此 a1 非零开图整个普通排除，a1=0 的平方厚度完整保留。
这不声称 J 是单位理想，也不把 a1²=0 改写成 a1=0。

在给定公共原尺度 tau0=gamma_w 的任意 Artin 底环 T 上，
保全部实际支持、原 P/H/四 mean 和第 28 条 FbarZ 后，
同一原物理商 A 满足
$$
\boxed{\operatorname{length}(A)\le34992\,\operatorname{length}(T).}
\tag{3}
$$
tau0 仍自由；本界不是整个原问题的空性或自由模声明。

这里的 A 和长度严格指 4248 同一明列位置、比值、Gram 与幅度坐标商，在固定 tau0 的物理纤维内计数；不计未列的物理矩阵轨道。

## 2. 真实权、查询与三个未付 polar

沿父稿写
$$
r=2u-1,\qquad
E_v=v^2-(u-1)^2-2,\qquad e=E_v/r^2,
$$
$$
U=\left(2,-2/r,2(u-v)/r,2(u+v)/r\right),
$$
$$
a_i=\alpha=\frac{2u+3}{8u},\quad
a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad
a_d=\frac{2v-3}{8v}.
\tag{4}
$$
u,v,r、四权、三个 rest U 的所有差以及原实际位置差均为本图已付单位。
所有以独立坐标呈示的 (4) 定义差仍是原来源。

记 tau_a 为这四个真实权的配对，
$$
P(V)=\frac12\tau_a(V^3)
-\frac32\tau_a(V)\tau_a(V^2)+\tau_a(V)^3.
$$
T_P 是对称三极化，满足 T_P(V,V,V)=P(V)。
真实 G 对称，D=G diag(a)，dvec=G a，F=tau_a(dvec)/2，且
$$
N_G(V)=\frac12\tau_a(dvec\,V^2)-\frac F2\tau_a(V^2)
-\tau_a(V)\tau_a(dvec\,V)+F\tau_a(V)^2
+\frac14\tau_a(VDV).
\tag{5}
$$
C_N(V,W)=N_G(V+W)-N_G(V)-N_G(W) 是未除二的交叉项。
四个原 mean 的完整定义是
$$
evec_j=\sum_l a_lG_{jl}^2,\qquad
E_j=evec_j-2(Ddvec)_j-2dvec_j^2+4Fdvec_j.
\tag{5a}
$$

同一原反向查询为
$$
\widehat q=a(z)\mathbf1+b(z)U+I(z)e_i+B(z)e_b,
$$
$$
a(0)=0,\quad b(0)=1,\quad
I=j_2z^2+j_3z^3+j_4z^4+j_5z^5,\quad
B=f_4z^4(1+\rho z).
\tag{6}
$$
j2、f4、beta、ell 都是原 p=0 图已付单位。
实际 H 是 N_G(qhat)+chi khat²，没有额外因子二。
正向查询 q(T)=T^5 qhat(1/T) 与实际 k(T) 给
$$
\mathcal P(T)=P(q(T))+\chi k(T)^3,\qquad
\mathcal H(T)=N_G(q(T))+\chi k(T)^2,\qquad \chi=\eta^3.
\tag{6a}
$$
chi 是本命名图原已付单位；两条都是实际原系数来源。

设
$$
J_0=C_N(\mathbf1,U),\quad L_i=C_N(U,e_i),\quad
J_i=C_N(\mathbf1,e_i),\quad H_0=N_G(U).
\tag{7}
$$
这些不是新外部均值，也不预先付款任何一个 polar。
暂设辅助理想
$$
\mathfrak K=\mathfrak J+(J_0,L_i,J_i).
\tag{8}
$$
本篇先给 1 属于 K 的普通证明，再正乘下降到 (2)。

## 3. 四低 H 给精确平方厚度

写 a(z)=sum a_j z^j、b(z)=1+sum b_j z^j。
原前四 H 系数，在保父稿全部查询及原尺度差后给
$$
H_1=2b_1H_0+a_1J_0,
$$
$$
H_2=(2b_2+b_1^2)H_0+(a_2+a_1b_1)J_0+j_2L_i,
$$
$$
H_3=(2b_3+2b_1b_2)H_0+
(a_3+a_2b_1+a_1b_2)J_0+(j_3+b_1j_2)L_i+a_1j_2J_i.
\tag{9}
$$
每一式的原误差仍沿 4250 的有限系数差返回原 P/H/定义标签。
这里 khat 从 z² 开始，故 chi khat² 不进入 H0 至 H3。

先用第一式付 a1 J0；
将第二式乘 a1，付 a1 Li；
将第三式乘 a1，付 a1² Ji。
全程只除旧 j2，未除 a1。于是
$$
a_1J_0,\quad a_1L_i,\quad a_1^2J_i\in\mathfrak J,
\qquad
\boxed{a_1^2\mathfrak K\subseteq\mathfrak J.}
\tag{10}
$$
因此只要以下普通链给 1 属于 K，就得到原 a1² 来源。
不能用只在域上的 a1 非零论证代替 (10)。

## 4. 纯权坐标及所有旧逆

置
$$
t=U_b=-2/r,\quad d=2t-1,\quad h=t-2,\quad
B_t=t^2(t+1),\quad s=1-2\alpha.
$$
则
$$
u=\frac h{2t},\quad
\alpha=\frac d{2h},\quad a_b=-\frac{t+1}{2h},
\quad s=-\frac{t+1}{h}=2a_b.
\tag{11}
$$
t、h、d、t+1、s 都只由旧 r、u、alpha、a_b 支付。
没有新权头逆。

令 x=Uc、y=Ud，则未取 Ev 商的真实恒等为
$$
x+y=2-t,\quad xy=-2t(t+1)-4e,
$$
$$
a_c+a_d=\frac12,\quad a_cx+a_dy=\frac{t+1}{2},
$$
$$
a_cx^2+a_dy^2=\frac{(t+1)(t+2)}2+2e.
\tag{12}
$$
记 D_t=9t²+4t+4，则
$$
(x-y)^2=D_t+16e,\qquad
a_ca_d(D_t+16e)=\frac{t+1}{4}+e.
\tag{13}
$$
本篇没有倒 Dt；它在稍后的 Gram 表中只作分子。
所有 Vandermonde 逆均使用原实际 U 差，而非 Dt 的未知 norm。

设 m_j=tau_a(U^j)。原四矩是
$$
m_0=m_1=1,\quad m_2=2+2e,\quad m_3=4+6e.
$$
每个真实 Ui 都满足
$$
(X-2)\bigl(X^3-2X^2-(3t^2+4e)X+2B_t+4te\bigr).
$$
故 m4 至 m6 的完整误差由固定递推给出：
$$
m_j=4m_{j-1}-(4-3t^2-4e)m_{j-2}
-\bigl(2t^2(t+4)+4(t+2)e\bigr)m_{j-3}
+(4B_t+8te)m_{j-4}.
\tag{14}
$$
在 e=0 的模型，其值为
$$
m_4=8+2B_t,\quad m_5=16+8B_t,\quad
m_6=32+6B_t(t^2+4).
\tag{15}
$$
(14) 减去 (15) 是 e 的字面有限多项式倍数，未删除 e² 或更高项。

## 5. 三真实边矩恢复与 F 的普通逆

定义实际四向量
$$
R_j=R(U_j),\qquad
R(X)=(2-X)\left(2-\frac{3X}{d}\right)
=4-\frac{4(t+1)}dX+\frac3dX^2.
\tag{16}
$$
Ri=0。先不倒 F。

沿 4250 的完整 N 展开，有
$$
R_d=dvec_i-2F=\frac{2J_i}{\alpha},\qquad
R_U=(DU)_i=\frac{2L_i}{\alpha}-\frac{4J_i}{\alpha}+4J_0.
\tag{17}
$$
若自项暂独立，设 sigma2 是三个真实 rest U 的第二对称式，
$$
E_{\rm self}=\alpha^2(2-\sigma_2/2)G_{ii}
+\sum_{j\ne i}a_j^2(\sigma_2/2+3U_j^2/2-2U_j)G_{jj}.
$$
对 M_r=sum_rest a_j Gij Uj^r，有完整三矩
$$
M_0=2F+R_d-\alpha G_{ii},\qquad M_1=R_U-2\alpha G_{ii},
$$
$$
\alpha M_2=F\sigma_2s+2Fe+2H_0-\alpha\sigma_2R_d-E_{\rm self}.
\tag{18}
$$
Ui 暂独立时，另保 Ui-2 的同点有限差；不将其免费置零。

令
$$
\epsilon_0=R_d-\alpha G_{ii}-F\left(\sum_{\rm rest}a_jR_j-2\right),
$$
$$
\epsilon_1=R_U-2\alpha G_{ii}-F\sum_{\rm rest}a_jU_jR_j,
$$
$$
\epsilon_2=\frac{F\sigma_2s+2Fe+2H_0-\alpha\sigma_2R_d-E_{\rm self}}{\alpha}
-F\sum_{\rm rest}a_jU_j^2R_j.
\tag{19}
$$
具体的完整矩偏差是
$$
\sum_{\rm rest}a_jR_j-2=6e/d,\qquad
\sum_{\rm rest}a_jU_jR_j=(10-8t)e/d,
$$
$$
\sum_{\rm rest}a_jU_j^2R_j-\sigma_2s/\alpha
=\frac{e(18t^2-4t+8)+24e^2}{d}.
\tag{19a}
$$
故 (19) 的每项都有显式 K 来源；
特别没有以零点或约化代替 ordinary 来源。

若 {j,k,l}={b,c,d}，原 Vandermonde 左逆给
$$
G_{ij}-FR_j=
\frac{\epsilon_2-(U_k+U_l)\epsilon_1+U_kU_l\epsilon_0}
{a_j(U_j-U_k)(U_j-U_l)}.
\tag{20}
$$
加第 i 分量 Gii，记整个行误差为 epsilon_G：
Gi=F R+epsilon_G。它的各分量在 K，且所有分母都是旧单位。

原节点的实际查询满足
Gi=Gamma_i q(xi)+epsilon_node、Gamma_i k(xi)=2+delta_i。
因此
$$
P(G_i)+8\chi=\Gamma_i^3\mathcal P(x_i)+E_{P,\rm node},
$$
$$
E_{P,\rm node}=
3T_P(\Gamma_iq,\Gamma_iq,\epsilon_{\rm node})
+3T_P(\Gamma_iq,\epsilon_{\rm node},\epsilon_{\rm node})
+P(\epsilon_{\rm node})
-\chi(12\delta_i+6\delta_i^2+\delta_i^3).
\tag{21}
$$
保全部平方、立方定义差。再令
$$
E_{P,\rm row}=3F^2T_P(R,R,\epsilon_G)
+3F T_P(R,\epsilon_G,\epsilon_G)+P(\epsilon_G).
$$
得到
$$
S_F:=\Gamma_i^3\mathcal P(x_i)+E_{P,\rm node}-E_{P,\rm row}
=F^3P(R)+8\chi\in\mathfrak K.
\tag{22}
$$
于是多项式普通逆
$$
F^\#=-\frac{F^2P(R)}{8\chi},\qquad
FF^\#-1=-\frac{S_F}{8\chi}.
\tag{23}
$$
这里只用旧 chi 逆，没有 a1 逆。
(23) 是 K 内的付款，不迁成整个 J 上的 F 单位。

后文可在添 Ff=1 的有限呈示内记 f=F^-1；
每次回填以 f=F# 及 (23) 的有限幂差返回。
这不是倒未知头或另添一个数学目标。

## 6. 真实 i 节点 H 的额外来源

同一节点的 H 缩放是 Gamma_i²，而非 Gamma_i³：
$$
N_G(G_i)+4\chi=\Gamma_i^2\mathcal H(x_i)+E_{N,\rm node},
$$
$$
E_{N,\rm node}=
C_N(\Gamma_iq,\epsilon_{\rm node})+N_G(\epsilon_{\rm node})
-\chi(4\delta_i+\delta_i^2).
\tag{24}
$$
令
$$
E_{N,\rm row}=F C_N(R,\epsilon_G)+N_G(\epsilon_G).
$$
将 (24) 乘二再减 (21)，有
$$
F^2\{2N_G(R)-FP(R)\}
=2\Gamma_i^2\mathcal H(x_i)-\Gamma_i^3\mathcal P(x_i)
+2E_{N,\rm node}-E_{P,\rm node}-2E_{N,\rm row}+E_{P,\rm row}.
\tag{25}
$$
(23) 普通返回后，定义
$$
\overline G=G/F,\qquad
S_N=2N_{\overline G}(R)-P(R)\in\mathfrak K.
\tag{26}
$$
因此 (25) 的右端等于 F³SN；反向使用 (F#)³ 与 (23) 的完整幂差。
N 对同一个 G 线性，故这里所有 dvec、D、F 均一起变化。
不能只换 G 的边而冻结旧 N 或旧 mean。

## 7. 两个实际来源给第一条权二次

以下目标标量只写 e=0 的值，完整 e 费用在本节末给出：
$$
\mu_2=\left.\tau_a(R^2)\right|_{e=0}=8+\frac{18B_t}{d^2},
$$
$$
P_R=\left.P(R)\right|_{e=0}=\frac{9B_t(25t^2-4t-2)}{d^3},
$$
$$
S=\left.\sum_{\rm rest}R_j\right|_{e=0}=\frac{18t^2+16t-8}{d},
$$
$$
P_2=\left.\sum_{\rm rest\ pairs}R_jR_k\right|_{e=0}
=\frac{-39t^4+192t^3-56t^2-64t+16}{d^2}.
\tag{27}
$$
这些由 (14)–(16) 逐项得到，未添新的均值。

记三条 normalized rest 边，以被省略的点标号：
$$
C_b=a_ca_d\overline G_{cd},\quad
C_c=a_ba_d\overline G_{bd},\quad
C_d=a_ba_c\overline G_{bc},\qquad T_R=\sum_{\rm rest}R_jC_j.
\tag{28}
$$
F 的定义及 J0 原来源给
$$
\sum C_j=s+\epsilon_S,\qquad
\sum U_jC_j=\epsilon_T,
$$
$$
\epsilon_S=\frac{-\alpha R_d+\alpha^2G_{ii}/2
-\sum_{\rm rest}a_j^2G_{jj}/2}{F},
$$
$$
\epsilon_T=\frac{\alpha R_U-\alpha^2G_{ii}-2J_0+
\sum_{\rm rest}a_j^2G_{jj}(U_j-1)}F.
\tag{29}
$$
所有 self 项都保留。

令 G0 将 normalized i 行替成 R、所有对角替成零，其余三边不变。
Gbar-G0 的全部条目由 (20) 与原 self 来源给出。
完整 mean 二次差将 Ei(Gbar)-Ei(G0) 回这些来源。

在上述原误差之外，两个实际来源恰为
$$
E_i(\overline G)=s(\mu_2-2S)+2T_R+E_i^{\rm err},
$$
$$
S_N=sC_0+(4-S)(T_R-sS)+E_N^{\rm err},
\qquad C_0=8-P_2-\mu_2-P_R.
\tag{30}
$$
第一行只取原 i mean；第二行只取 (25) 的同节点原 H/P。
没有付任一单 mean 头。

这里两误差可完全显式构造。
置 m1a=tau_a(R)、m2a=tau_a(R²)、Sa=sum_rest Rj，
P2a=sum_rest_pairs RjRk，并置
$$
A_a=S_a^2-P_{2a}-2m_{1a}S_a+2m_{1a}^2-m_{2a},
\quad A_0=S^2-P_2-4S+8-\mu_2.
$$
则可取
$$
E_i^{\rm err}=
E_i(\overline G)-E_i(G0)
+s[(m_{2a}-\mu_2)-2(S_a-S)]
+(4m_{1a}-2S_a)\epsilon_S-2s\,m_{1a}(m_{1a}-2),
$$
$$
E_N^{\rm err}=
2N_{\overline G-G0}(R)
+s[(A_a-A_0)-(P(R)-P_R)]
+(2m_{1a}-S_a-4+S)T_R+A_a\epsilon_S.
\tag{31}
$$
(31) 是未取商恒等，所有项都有 (14)、(19)、(20)、(29) 的原费用。
特别 P(R) 的真实权仍在式内，未把它直接改成 PR。

相减 (30) 两行的固定组合：
$$
S_N-E_N^{\rm err}-\frac{4-S}{2}
\{E_i(\overline G)-E_i^{\rm err}\}
=s\left(C_0-\frac{4-S}{2}\mu_2\right).
\tag{32}
$$
唯一消去头是非零有理数二，不需要 9t²+4t-2 的逆。

直接展开：
$$
d^3C_0=-147t^5-648t^4+340t^3+108t^2-96t+16,
$$
$$
4-S=-\frac{2(9t^2+4t-2)}d,\qquad
d^2\mu_2=18t^3+50t^2-32t+8,
$$
$$
d^3\left(C_0-\frac{4-S}{2}\mu_2\right)
=3t^2h(5t^2-32t+8).
\tag{33}
$$
由旧 t、h、d、s 单位，得到普通原成员
$$
\boxed{C(t)=5t^2-32t+8\in\mathfrak K.}
\tag{34}
$$

## 8. 同一个 G 的三剩余边全恢复

(30) 第一行直接恢复
$$
T_R=s(S-\mu_2/2)+\frac{E_i(\overline G)-E_i^{\rm err}}2.
\tag{35}
$$
(16) 的 U² 系数是旧单位 3/d。
因此 (29)、(35) 在同一个三点 Vandermonde 上恢复所有 Cj；
没有未知行列式或位置 norm 的逆。

具体令
$$
L_t=\frac{9t^2(t-1)}d.
$$
对 {j,k,l}={b,c,d}，目标边为
$$
C_j^*=\frac{s(L_t+U_kU_l)}{(U_j-U_k)(U_j-U_l)}.
\tag{36}
$$
实际矩差
$$
\epsilon_2'=\sum U_j^2C_j-sL_t
=\frac d3\left[
T_R-s(S-\mu_2/2)-4\epsilon_S+\frac{4(t+1)}d\epsilon_T
\right]
$$
使用 $S-\mu_2/2-4=27t^2(t-1)/d^2$。
于是
$$
C_j-C_j^*=
\frac{\epsilon_2'-(U_k+U_l)\epsilon_T+U_kU_l\epsilon_S}
{(U_j-U_k)(U_j-U_l)}.
\tag{37}
$$
这给全部真实 rest 边的普通来源，仍不反单边。

为展开四 mean，定义一个明确的比较矩阵 Gflat。
置
$$
M_t=5t^2-3t-2,\quad Q_t=15t^3-22t^2+t+2,\quad
L=5t-1,
$$
$$
q_1=-\frac{Q_t}{(t+1)d},\qquad
q_0=\frac{M_t+Q_t}{d},\qquad Q(X)=q_0+q_1X.
\tag{38}
$$
它的对角为零，六边为
$$
Gflat_{ij}=R(U_j)\quad(j=b,c,d),
$$
$$
Gflat_{bc}=Q(U_c),\quad Gflat_{bd}=Q(U_d),\quad
Gflat_{cd}=\frac{D_tL}{d}.
\tag{39}
$$
全表只倒旧 t、h、d、t+1，未倒 Dt。

(39) 与 (36) 的差仍显式回 Ev。
若 Cflat_j 是 (39) 的三加权边，令
omega_r=sum Uj^r Cflat_j-(s,0,sLt)_r。
由完整 (12)、(13) 直接有
$$
\omega_0=\frac{e(1-16a_ca_d)L}{d},
$$
$$
\omega_1=t\omega_0-2a_beq_1,\qquad
\omega_2=t^2\omega_0+2a_be(q_0+dq_1).
\tag{40}
$$
所以
$$
C_j^*-Cflat_j=
-\frac{\omega_2-(U_k+U_l)\omega_1+U_kU_l\omega_0}
{(U_j-U_k)(U_j-U_l)}.
\tag{41}
$$
(20)、(37)、(41) 合起来给每个 Gbar-Gflat 条目的实际 K 来源。
这一步没有把自由 Gram 当作原几何矩阵。

## 9. 全四 mean 的真实 trace 给第二条权二次

令 Dflat=Gflat diag(a)、dflat=Gflat a、Fflat=tau_a(dflat)/2。
在 e=0 的模型，(39) 逐行给
$$
dflat_j=2+\frac{3}{2d}(U_j^2-2U_j).
\tag{42}
$$
因此 (14)、(15) 给
$$
\tau_a(dflat^2)=4+\frac{9B_t}{2d^2}.
\tag{43}
$$

这不是添入外部 trace。
对任意真实对称 G，包括暂独立对角的呈示，四个原 mean 恒满足
$$
\sum_j a_j E_j(G)=\operatorname{Tr}(D^2)
-4\tau_a(dvec^2)+8F^2.
\tag{44}
$$
因为 tau_a(evec)=Tr(D²)、tau_a(Ddvec)=tau_a(dvec²)，
且 tau_a(dvec)=2F。
原 D、dvec、F 都同点随动。

从 (39) 的六条边直接展开，在 e=0 有
$$
\operatorname{Tr}(Dflat^2)=
\frac{16d^3+36B_td-(t+1)M_t^2-Q_t^2+
h(t+1)D_tL^2}{2h d^2}.
\tag{45}
$$
可逐块核对：
i 行的贡献为 2alpha mu2；
b 与 c,d 的贡献为
a_b[(Mt/d)²+(t+1)q1²]；
c,d 边贡献为 (t+1)Dt L²/(2d²)。
这里使用 q0+(t+1)q1=Mt/d。

相应的完整多项式收项是
$$
(t+1)\{16d^2+36B_t-M_t^2+hD_tL^2\}-Q_t^2
=12t^2h(35t^2-2t-1).
\tag{46}
$$
故
$$
\sum a_jE_j(Gflat)=\frac{6t^2}{d^2}(35t^2-2t-1)
\quad\bmod(E_v).
\tag{47}
$$

以下给 (42)–(47) 全部未商费用，避免只验 e=0。
设 dpol_j=2+3(Uj²-2Uj)/(2d)。
实际 delta=dflat-dpol 为
$$
\delta_i=6e/d,\quad \delta_b=0,
$$
$$
\delta_c=\frac e d[12\alpha-6+4L(1-4a_d)],\quad
\delta_d=\frac e d[12\alpha-6+4L(1-4a_c)].
\tag{48}
$$
因此
$$
Fflat-1=\frac e d[6\alpha+L(1-16a_ca_d)].
\tag{49}
$$
没有把实际 Fflat 免费置一。

从 (14) 得
$$
m_{2a}-\mu_2=\frac{e(86t^2+52t-16)+72e^2}{d^2},
$$
$$
\tau_a(dpol^2)-\left(4+\frac{9B_t}{2d^2}\right)
=\left[\frac{12}d+\frac{9(6t^2+4t)}{4d^2}\right]e
+\frac{18e^2}{d^2}.
\tag{50}
$$
再添 2tau_a(dpol delta)+tau_a(delta²)，
即是 (43) 的全平方误差。

(45) 的 trace 误差为
$$
E_{\rm tr}=
2\alpha(m_{2a}-\mu_2)+4a_beq_1^2
+\frac{2eD_t(1-16a_ca_d)L^2}{d^2}.
\tag{51}
$$
设 E_d 是 (43) 的上述完整误差，epsilon_F=Fflat-1。
则 (47) 的完整 Ev 费用是
$$
E_{\rm ev}=E_{\rm tr}-4E_d+8(2\epsilon_F+\epsilon_F^2).
\tag{52}
$$
每项明确是 Ev 的有限普通倍数，保全部平方项。

最后用 (20)、(37)、(41) 的实际 deltaG=Gbar-Gflat。
任意同点矩阵变化的 mean 差恰为
$$
\begin{aligned}
\Delta E={}&\Delta evec-2D\,\Delta dvec-2(\Delta D)dvec
-2(\Delta D)(\Delta dvec)\\
&-4dvec\,\Delta dvec-2(\Delta dvec)^2
+4F\,\Delta dvec+4(\Delta F)dvec+4(\Delta F)(\Delta dvec),
\end{aligned}
\tag{53}
$$
其中
Deltae_j=sum_l a_l(2Gjl DeltaGjl+DeltaGjl²)。
所有 D/dvec/F 的变化取实际定义，不冻结旧值。

于是用全部四条原 mean 得到第二条普通成员
$$
\boxed{
D(t)=35t^2-2t-1
=\frac{d^2}{6t^2}
\left\{\sum a_jE_j(\overline G)
-\sum a_j[E_j(\overline G)-E_j(Gflat)]-E_{\rm ev}\right\}
\in\mathfrak K.}
\tag{54}
$$
这里只倒旧 t、d 与有理数；没有新的 trace 条件。

## 10. 显式常数、原 a1² 与全厚度

两条权二次的字面恒等为
$$
\boxed{
(2590t+517)(5t^2-32t+8)
+(2273-370t)(35t^2-2t-1)=1863.}
\tag{55}
$$
可先见 D-7C=3(74t-19)，以及
5476C-(370t-2273)(74t-19)=621。
这些是 QQ 上的固定多项式恒等，不需要选根或任何有限域试算。

将 (34)、(54) 的全部实际乘子代入 (55)，除非零有理常数 1863，
得到
$$
1\in\mathfrak K.
\tag{56}
$$
本篇每一步都是有限 ordinary 运算。
F 逆以 (23) 的实际表达替换；出现其幂时用
(FF#)^n-1=(FF#-1)sum_{j=0}^{n-1}(FF#)^j。
故 (56) 的乘子属于原已付系数环，不含 a1^-1。

把 (56) 整体乘 a1²，再用 (10) 对三个 polar 的实际原来源正乘返回：
$$
a_1^2\in\mathfrak J.
\tag{57}
$$
这保整个平方 nil，不以几何点上 a1=0 代替。
也不把 (56) 所付的 F 或中间权头搬到未加 polar 的整个 J。

## 11. 完整物理纤维的有限长度

令 A 为同一真实 J 商，在给定 tau0 的任意 Artin 底环 T 上，
已保全部实际支持、原 K、自项、幅度、全 P/H/四 mean，
以及父稿完整 28 条真余式和 FbarZ。

由 (57)，a1²=0 在 A 中字面成立。
4248 的完整正反恢复给
$$
\operatorname{length}\bigl(A/(a_1)\bigr)
\le17496\,\operatorname{length}(T).
\tag{58}
$$
该父界保 2916 的完整有序位置环境、整个 v 二次与 eta 三次，
j2 已是实际查询系数，未再加一次二次根。
它还保所有余源与实际幅度，tau0 没有被归一。

存在普通 T 模正合列
$$
0\longrightarrow a_1A\longrightarrow A
\longrightarrow A/(a_1)\longrightarrow0.
$$
因 a1²=0，乘 a1 给出满射
$$
A/(a_1)\longrightarrow a_1A,\qquad \bar x\longmapsto a_1x.
\tag{59}
$$
所以 a1A 的长度不大于同一 A/(a1) 的长度，
(3) 随即成立。
这不是假定 A 原先有限：两端先有限，由正合列推出 A 有限。

完整支持局部化在相应 Artin 有限模上取 Fitting 直和因子，
长度不增加；所有零头、不可约因子原重数和平方 nil 都保留。
不把本必要有限环境的点数当作原物理解的数目。

## 12. 原坐标、K、尺度与未取商返回

上述 normalized 查询始终由同一真实 K_w 与实际四列形成：
Zj=Gamma_j v(xj)、qj(T)=K_w(Zj,vT)。
不添自由 Gram 或外部 mean。
原 Γ、各实际点差和三点 Vandermonde 的支付沿准确父图，
不借其它权重类型或一般311的单位。

若查询、K、权、Ui、Gamma、原坐标暂独立，按固定顺序逐项替换。
每个有限单项式差使用
$$
X^n-Y^n=(X-Y)\sum_{j=0}^{n-1}X^{n-1-j}Y^j.
\tag{60}
$$
线性边、(18)–(20) 的矩、(37)/(41) 的 Vandermonde、
以及 (53) 的完整二次随动，因此逐项返回其原定义标签。
改变权时同样保 tau_a 的每个权差，不把半权先免费置零。

实际自项平方费用为
2K(Zj,DeltaZj)+K(DeltaZj,DeltaZj)，
另有 DeltaK 时再保其在完整 Zj+DeltaZj 上的二次值。
所有四个自项和六条真实边都用同一替换。

若
qraw/sact=q+epsilon_q，
Rraw/gamma_w=k+epsilon_R，
Graw/sact²=G+epsilon_G，
则原 P 的误差为
$$
3T_P(q,q,\epsilon_q)+3T_P(q,\epsilon_q,\epsilon_q)+P(\epsilon_q)
+\chi_{\rm phys}(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3)
+(\chi_{\rm phys}-\chi)k^3,
$$
原 H 的误差为
$$
C_{N_G}(q,\epsilon_q)+N_G(\epsilon_q)
+N_{\epsilon_G}(q+\epsilon_q)
+\chi_{\rm phys}(2k\epsilon_R+\epsilon_R^2)
+(\chi_{\rm phys}-\chi)k^2.
\tag{61}
$$
N 对 G 线性，所以后式包含真实 dvec/F 的全部变化。

原尺度仍是
tau0=gamma_w、eta=gamma_w²/m、chi=eta³、
sact=m/gamma_w=tau0/eta；
不取倒数相反的错误归一。
完整公共三次、gamma 和同一个 m 的定义仍回原。

两 primitive 帧沿 4244–4248 的实际 Sym5 和 query 变换；
本篇所有新操作只用这些同点查询与旧支持。
共同线性头层已经支付的 finite-frame 支持仍保普通见证，
不是省略原无穷端。
任一暂独立帧/自项/尺度差，都先进入 (60)、(61)，再进入 (53)。

## 13. 本篇准确新增内容

新增的是三 polar 理想的完整普通常数：
真实 i 节点 P/H、i mean 与全四 mean 给两个不相容的权二次。
原四低 H 再把该常数正乘回 a1²，
所以整个共同曲线线性头层只剩完整平方 nil 的 a1=0 厚度。

在同一给定 tau0 的 Artin 物理纤维上，
已刊 a1=0 完整模型加主平方零正合列给 34992 的长度上界。
全部 28 条真实余式、56 列界面和其余原相容继续同点保留。
没有证明 J 空，也没有把 tau0 或整个原图强行计成有限。

本篇纯手推完成，没有运行数学程序、导入、AST、pilot、
新的 FIRST，或任何已冻结旧尾。

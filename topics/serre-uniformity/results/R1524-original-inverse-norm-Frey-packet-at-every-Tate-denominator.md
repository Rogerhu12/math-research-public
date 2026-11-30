# R1524　原 Frey 六标记逆范数包在全部同一分母处的精确值

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明（全部原分母处的精确必要条件）**。全文纸证。

取 R1336、R1437、R1452、R1518、R1522 相同的四个固定 $d$、充分大素数 $p\equiv11\bmod12$ 惰于 $\mathbf Q(\sqrt{-d})$、原同指标 $B_p(G_d)=Z^p>1$。记 $H=\mathbf Q(A_d[2]),\ K_0=\mathbf Q(\sqrt{-3}),\ L=HK_0,\ L'=L(\zeta_p)$，固定同一 Weil 根 $\zeta_p$。$\mathsf F=F^*,\ \mathsf A=A_d^*$ 是原模六同构的短模型；运输 R1452 的二点 $T_i$ 与四条三线 $b$，沿其原定向取 $\sigma_b=\pm1$。$Q_i=Q+iT,\ T=(0,1)$ 是 R1437 的 Mordell 三原像，$a_i=X(Q_i)$。对 $J=\mathsf F,\mathsf A$，$z^J_{ib}=X_J(T_i+S_b)$，$S_b$ 取线 $b$ 的任一非零元。本文幂类加法记号，取
$$
 \mathscr J_{ij}=\sum_b\sigma_b\sum_{v\ne0}N(v)^{-1}
       \left[\frac{z^J_{ib}-X_J(V_v)}{z^J_{jb}-X_J(V_v)}\right],
 \qquad C_2=\sum_{a\in\mathbf F_p^\times}a^{-2}[1-\zeta_p^a].
$$
$N(v)=v^{p+1}$。R1452 (SX.3) 的 $C_{-2}$ 用 $a^2$ 权，本篇 $C_2$ 用 $a^{-2}$ 权。

对每个 $\ell\mid Z$ 及其上每个 $L'$ 位 $w$，令 $c$ 为真正连通二标记、$b_0$ 为真正连通三线，$v_0$ 是 $\zeta_p$ 所定高连通标记，$\nu=N(v_0)$。则
$$
 \mathscr F_{cj}|_w=24\,\sigma_{b_0}\nu^{-1} C_2|_w\quad(j\ne c),
 \qquad \mathscr F_{ij}|_w=0\quad(i,j\ne c).                         \tag{IT.1}
$$
$\mathscr F_{ij}$ 全域是 $p$ 虚单位，三标记列差属于 R1522 的同一 $\mathcal V=\operatorname{Std}_{S_3}\otimes\epsilon_0\omega$。特别，R1518 的三原像调节子 $\mathcal D=0$ 时，同一 $Z$ 上的所有素位都在固定圆分 Kummer 扩张 $\mathbf Q(\zeta_p,C_2^{1/p})/\mathbf Q(\zeta_p)$ 全裂。这里的扩张确有次数 $p$。$\mathcal D\ne0$ 时仍有 §3 的带同一全局比例的约束，涵盖 $\tau_P=0$。

## 1　全部 Tate 深度与有向权

由 R1336、R1433，$\ell\mid Z$ 总满足 $\ell\nmid6dp$。在素于 $p$ 次的共同标记扩域使用分裂 Tate 模型，必要时再用局部范数下降。横坐标的共同尺度及平移在每个差比中恰相消。记 $q_T$ 为原 Tate 参数。R1436 §1 的实际半单 Tate 表示给 $q_T\in\mathbf Q_\ell^{\times p}$。所以一切低端的 $\mu_6$ 倍 $q_T^{s/6}$ 在这个局部域给零幂类：乘六后是零、六可逆。取实际 $Q$ 满足 $Q^p=q_T$，不假 $Q$ 自身是 $p$ 次幂；高标记 $v_1$ 可取其 Tate 类，$\theta=v_1/v_0\notin\mathbf F_p$。高点 $a v_0+b v_1$ 的 Tate 参数为 $\zeta_p^a Q^b$。一个正深度横坐标的首单位由 Tate 级数的一阶项给出，较深的误差是当地 $p$ 次幂主单位。

低六点依 $(i,b')$ 分四种：$(c,b_0)$ 深度零、剩余 $-1$；$(i\ne c,b_0)$ 深度 $1/2$；$(c,b'\ne b_0)$ 深度 $1/3$；$(i\ne c,b'\ne b_0)$ 深度 $1/6$。深度以 $v(q_T)$ 为一。R1452 §2 给出在 $1/2$ 处两首项相加的系数为 $\pm1$，另两种正深度的单首项系数属于 $\mu_6$。对 $b\ne0$ 写 $j=\min(b,p-b)$（用 $1,\ldots,p-1$ 代表 $b$）。高深度 $j/p$ 与上述四个低深度严格不等，首项在 $b=j$ 时是 $\zeta_p^aQ^j$，在 $b=p-j$ 时是 $\zeta_p^{-a}Q^j$。每个差因此精确读到较浅的一端。若两个二下标均非连通，同一三线下两低端的深度相同，首项相差至多 $\mu_6$，故各个差比已给零类。

以下取连通下标在前。$b_0$ 一列，低连通项为 $-1$，非连通项均由高端主导；故高端指数为 $-\sigma_{b_0}$。非连通三线在 $j/p<1/6$ 或 $j/p>1/3$ 时给零；在 $1/6<j/p<1/3$ 时其高端在分子，指数之和是 $\sum_{b'\ne b_0}\sigma_{b'}=-\sigma_{b_0}$。令 $h=(p+1)/6,\ m=(p-1)/2$。本权在一个 $b\ne0$ 行上的两项需真正求和。写 $h_{ab}=N(av_0+bv_1)^{-1}$，则
$$
 \sum_a h_{ab}=\frac{-2}{\nu b^2(\theta^p-\theta)^2},\qquad
 \sum_a a h_{ab}=-\frac{b(\theta+\theta^p)}2\sum_a h_{ab}.
$$
第一式由 $\sum_{a\in\mathbf F_p}1/(a+x)=-1/(x^p-x)$ 对两极分式相减；第二式由 $a\mapsto-a-b(\theta+\theta^p)$。在 $b=p-j$ 同时令 $a\mapsto-a$，两半贡献相同。故 $[Q]$ 及 $[\zeta_p]$ 的总系数均为固定标量乘
$$
                         H_m+\sum_{j=h}^{2h-1}1/j .
$$
这和在 $\mathbf F_p$ 是零：$j\mapsto|3j|_p$ 置换 $1,\ldots,m$，其中 $|u|_p$ 表示 $\{\pm u\}$ 的半系代表，恰在上述中间区间取负号。故 $3H_m=H_m-2\sum_{h}^{2h-1}1/j$。此处须先保每行两项，倒范数权不容逐行删去。

$b=0$ 且 $a\ne0$ 时，高横坐标剩余 $\zeta_p^a/(1-\zeta_p^a)^2$，仅 $(c,b_0)$ 与非连通之比有贡献，值为 $\Phi_6(\zeta_p^a)/\zeta_p^a$。$\sum a^{-1}=0$ 消后一个因子。由 $\Phi_6(z)=(1-z^6)(1-z)/((1-z^2)(1-z^3))$，$a\mapsto ka$ 后得到 $(6^2+1-2^2-3^2)\sigma_{b_0}/\nu=24\sigma_{b_0}/\nu$，证 (IT.1)。更换 $\zeta_p\mapsto\zeta_p^u$ 时 $C_2$、$\nu$ 同乘 $u^2$，其比不变。

各 $\ell\mid Z$ 上 (IT.1) 是单位。在其余 $\ell\ne p$，$\mathsf F$ 潜在好，过素于 $p$ 次扩张取好模型；任一低六点在 $\ell=2,3$ 仍分别保留阶三、阶二的非零约化，$\ell\ne2,3$ 时保留阶六，均不与非零 $p$ 挠相遇。各差比为单位；回到原模型其坐标尺度相消。在 $p$ 低标记是整有限点，高标记约至 $O$，差比是单位。故全域虚单位成立；其 $\omega\epsilon_0$ 乘差标记的作用及至 $L'$ 的忠实下降由 R1452 (SX.1) 的标记公式取 $t=1$。本节不对 $\mathsf F$ 用复乘单位指数定理。

## 2　同一特纤维的原积分列

沿 R1522 (RE.2) 记 $P_J(i)=2\sum_b\sigma_b\Lambda_J(z^J_{ib})$，其中 $\Lambda_J(X)$ 是 $\partial_J^{p-1}X$ 于整短式消常数再除 $p$ 的模 $p$ 多项式。两曲线的 $\Gamma_J=\overline{(\zeta_p-1)/\varpi_J^{p+1}}$ 分别使用自己的实际高标记。该有限 Taylor 计算只用好超奇异模型、原高惯性标记；于 $\mathsf F$ 同样给出 $(p^2-1)(P_{\mathsf F}(i)-P_{\mathsf F}(j))/\Gamma_{\mathsf F}$。由 R1522 §3 的同一 $\omega$ 下降及临界迹对偶，本位列为常数等价于全部 $\mathscr F_{ij}$ 全域为零。确切地说，非 $p$ 位由上节未分歧，所有 $p$ 位惯性由临界系数读出，一处全部差零经 $S_3$ 运输给其余位。固定 $\zeta_p$ 的加性角色为 $\Delta$ 不变，下降至固定 $L$ 后用 $p\nmid h_L$；允许原各处尚有未分歧角色，再作这一全局步骤。

在共同特纤短式上，原三线定向之间的唯一符号 $\delta_3=\pm1$ 是 R1452 §5 的真实 Frobenius 所定。由 R1441 §4，两个模型各自的 $B_J=\partial_J^p/p\bmod p$ 行使 $B_{\mathsf F}-B_{\mathsf A}=\kappa\partial$。对 $\Lambda_J$ 先于整模型施 $\partial_J$、再约化，给 $\partial\Lambda_J=B_JX$。故差 $\Lambda_{\mathsf F}-\Lambda_{\mathsf A}-\kappa X$ 被 $\partial$ 杀。它只含 $X$、次数 $(p+1)/2<p$ 以下（含等号），因 $\partial X=2Y$，唯有常数能被杀，常项同为零。于是
$$
 \delta_3 P_{\mathsf F}(i)=P_{\mathsf A}(i)+2\kappa Z_i,\qquad
                 Z_i=\sum_b\sigma_b X_{\mathsf A}(T_i+S_b).           \tag{IT.2}
$$
短式的尺度及微分归一依 R1441 §4；没有使两套 $\Gamma$ 相等。该节原模型已证明 $\kappa=0\iff\tau_P=0$。

$Z$ 的固定三列在模常数的空间非零（指标同名的整分母仍记 $Z$，上标列以 $Z_i$ 区别）。按 R1452 (SX.7) 取短式 $y^2=x^3+a_4 x+b_6$，$e_i=X(T_i),\ g_i=3e_i^2+a_4$；三除法首一四次按真符号分为 $f_\pm=x^2\pm Ux+a_4+U^2/2\mp2b_6/U$。由 $f(e_i)=-g_i^2/3,\ f'(e_i)=0$ 及 $X(T_i+S_b)=e_i+g_i/(X(S_b)-e_i)$，
$$
 Z_i=-2g_i f_+'(e_i)/f_+(e_i)
     =6\{-Ue_i^2+(4b_6/U)e_i+U(a_4+U^2/2)\}/g_i .
$$
若常数列，分子与某常数倍 $g_i$ 于三不同 $e_i$ 相等，两个至多二次多项式必相等；但 $4b_6/U\ne0$，因原固定 $j\ne1728$。排固定有限素数即保持。

## 3　调节子分支与同一原分母上的 Mordell 读数

若 $\mathcal D=0$，R1518 给 $\tau_P=0$，R1522 给 $P_{\mathsf A}$ 常数。故 (IT.2) 给 $P_{\mathsf F}$ 常数，$\mathscr F_{ij}=0$。由 (IT.1) 得每一 $w\mid Z$ 的 $C_2|_w=0$。向下到 $\mathbf Q(\zeta_p)$ 的各位用素于 $p$ 的局部次数；所有共轭位皆保此结论。此处的圆分扩张非平凡：在 $\mathbf Q_p(\zeta_p)$ 取 $\lambda=\zeta_p-1$，用整权 $h_a\equiv a^{-2}$ 且 $\sum h_a=0$。对 $(1-\zeta_p^a)/(-a\lambda)$ 的截断形式对数，$\lambda,\lambda^2$ 系数分别 $(a-1)/2,(a^2-6a+5)/24$；求权和后模 $p$ 分别为 $0,-1/24$。有理常数 $\prod a^{h_a}$ 的单位除 Teichmüller 部分后深度至少 $p-1$。所以 $C_2$ 的二阶主单位非零；任何主单位的 $p$ 次幂深度至少 $p$。故该类非零，确给次数 $p$ 的 Kummer 扩张。在 $\ell\equiv-1\bmod p$ 的位，$a\mapsto-a$ 固定 $C_2$，而 $\mathbf F_{\ell^2}^\times/\mathbf F_{\ell^2}^{\times p}$ 上算术 Frobenius 为负，故当地自动零；正一位的全裂仍须由原条件支付。此处不按素数的自然密度界定 $Z$。

若 $\mathcal D\ne0$，R1522 的 $\mathcal V$ 型虚单位 Hom 恰一维。对 R1437 的 $W_{ij}$ 及本篇 $\mathscr F_{ij}$ 存在同一标记下的两个素域标量
$$
 W_{ij}=b_M\mathscr A_{ij},\qquad \mathscr F_{ij}=b_F\mathscr A_{ij}.
$$
$P_{\mathsf A}$ 非常数，且
$$
 \frac{\delta_3(P_{\mathsf A}+2\kappa Z)}{\Gamma_{\mathsf F}}
       =b_F\frac{P_{\mathsf A}}{\Gamma_{\mathsf A}}
                    \pmod{\text{共同常数列}}.                          \tag{IT.3}
$$
若 $\tau_P\ne0$，得 $P_{\mathsf A}\wedge Z=0$ 于模常数三列的外积；由 (RE.4)，$\big(\Lambda(a_i^3)\big)_i\wedge Z=0$。这里不主张后一正交式与所有既有混合迹独立。若 $\tau_P=0$，则 $b_F=\delta_3\Gamma_{\mathsf A}/\Gamma_{\mathsf F}\in\mathbf F_p^\times$，来自原全球标量的非零性；不由两参数的任取缩放设为一。

对任一上述 $w$，两包的同位比较在全分支 $\mathcal D\ne0$ 给
$$
 b_F W_{cj}|_w=24 b_M\,\sigma_{b_0}\nu^{-1} C_2|_w,\qquad
 b_F W_{c+1,c-1}|_w=0.                                                \tag{IT.4}
$$
例如在 $\tau_P=0,\ \mathcal D\ne0$ 时，第二式无须未知标量即可陈述为一条原有向三标记卷积。设 $V_u=\bar Q_c$，由 R1448 §1 的同尖定向 $\bar Q_{c\pm1}=V_u\pm T$。令 $f_3=(Y-1)/(Y+1)$，$f_3(O)=1$。在固定 $V\in E_0[p]\setminus O$ 时有特征零函数恒等
$$
 \left(\frac{X(V)-X(U+T)}{X(V)-X(U-T)}\right)^3
                  =\frac{f_3(U)^2}{f_3(U+V)f_3(U-V)} .
$$
由 $\operatorname{div}f_3=3(T)-3(-T)$ 与横坐标差的除子相同，常数取 $U=O$ 得一。原分母素于 $6p$，在 $V_u\pm T$ 横坐标不与任何 $p$ 挠相遇，右端遇 $O$ 的槽亦由指定值一求值。因此该恒等式可在同一 $w$ 约化，应用 $\sum_{v\ne0}N(v)^{-1}=0$ 及 $v\mapsto-v$，得到
$$
       3 W_{c+1,c-1}|_w
          =-2\sum_{v\ne0}N(v)^{-1}[f_3(V_{u+v})]|_w .               \tag{IT.5}
$$
这在固定 $w$ 仅使用该处实际 $u$。若 $b_F=0$，(IT.1) 仍迫 $C_2|_w=0$；若 $b_M=0$，则 $W$ 全域零，均不作反除。本篇没有排除所有分母位同时满足所列条件的可能。

## 取值与量词

这里先对每个 $b\ne0$ 高标记行保留倒范数的零次及一次矩，再将两半区间合并；只有总调和恒等式才消去真正 $Q=q_T^{1/p}$ 与 $\zeta_p$ 的相位。低六点因子为当地 $p$ 次幂的理由是其六次幂与 $q_T$ 的关系，未把 $Q$ 自身误设为 $p$ 次幂。$b=0$ 行使用本篇 $a^{-2}$ 权，系数是 $24$，不是旧 $a^2$ 权的 $2/3$。$\kappa\Longleftrightarrow\tau_P$ 沿 R1441 §4 的实际模型读取；新增 (IT.2) 是先在整模型对 $\Lambda_J$ 求导、再用次数小于 $p$ 与消常数锁定的全多项式式。$C_2$ 的全域非零由指定二阶单位项证明，它在某个原分母位仍可为零。本文仅在原 $B_p(G_d)=Z^p$ 四分支内给同一 $Z$ 的所有位条件，未证明这样的完全分裂支不能发生。

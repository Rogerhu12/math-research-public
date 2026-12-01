# R150：曲率零且q非零图的整个N2一次头零面、二次参数域与完整七原源一变量输入

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
**已证明：以下纯手推的完整原输入归约。** 末节的精确七源计算尚未执行，
不预先声称这个原面为空或其余原图有限。

## 1. 原范围及新增问题

只在原全单位、rank H5、支撑 $3A+B+C$ 的同一物理模型中工作。
沿用[整个p零且q开图的六低源恢复与完整N2](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-curvature-zero-nonzero-first-cross-three-source-affine-line-six-source-recovery-and-complete-N2-linear-mean.md)，
blob **3059c924480e37d53948674d68b7824ea7d46cdb**，以下简称仿射稿。
该稿已全保真实 $D,d,F$、全部十五原源、原高系数、位置及旧单位误差。

仍以同Gram旧单位缩放 $u=1,v=t$。
取命名开图 $p=0,\ q$ 可逆，而不向一般311迁任何条件单位。
已有普通单位为
$$
b,c,\kappa,t,t-1,m,V,L,\delta,\qquad
m=b+ct,\quad V=m^2-\frac{b+ct^2}{2},\quad L=2m-t-1,
$$
$$
\delta=r-tw,\qquad \mathcal D=\kappa\delta^2.
\tag{1}
$$
$\delta$ 的付款是仿射稿(5)，$m,V,L$ 来自完整p零原理想，
不是只凭低源方程数。
记
$$
Q=2V+t^2-2mt,\qquad q_*=-\frac{cQ}{2V},\qquad \alpha=c+q_*.
\tag{2}
$$
仿射稿(24)给 $q_*$ 在 $P_0$ 商中的旧单位见证。

完整 $N_2$ 经六低源普通恢复后为
$$
\kappa\widehat N_2=\mathcal D(J_0-JF),
$$
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\qquad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2.
\tag{3}
$$
本篇处理此前未排除的**整个 $J=0$ 原面**，含全部原理想厚度。
没有预设 $J$ 非零，没有选一个参数点作代替。

目标是把该整面的七条未用真实余源准确放到
$$
\mathbb K[F,F^{-1}],\qquad
\mathbb K=\mathbb Q[m]/(4m^2+m+2),
\tag{4}
$$
并给回原普通标签的完整费用。
(4)不计 $\kappa$、真实位置、germ、物理幅度或曲线高源的长度。
全部这些条件仍必须同点成立。

除仿射稿外，只用[九条真实一次D余式](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-distinct-nonzero-base-edges-three-minor-cover-six-low-source-recovery-and-nine-affine-original-rows.md)，
blob **1a017ad5a62b261bcbdd01492a5f1ed74cc11035** 的§7。
此次不续任何旧失败尾，不重播任何旧成功源。

## 2. 原N2先付V等于m平方

(3)有字面关系
$$
J_0-\frac VmJ=\frac{q_*^2}{m}(m^2-V).
\tag{5}
$$
所以在原六低恢复误差一并保留时，
$$
\boxed{
m^2-V=\frac m{q_*^2}
\left\{(J_0-JF)+\left(F-\frac Vm\right)J\right\}.}
\tag{6}
$$
第一括号是完整 $\kappa\widehat N_2/\mathcal D$，
两个分母都已经付款。
因此 $m^2-V$ 有原普通来源，不是取根理想或只取约化点。

记 $S_2=b+ct^2$、$S_3=b+ct^3$。
实际定义给
$$
S_2=2(m^2-V),\quad
S_3=(t+1)S_2-tm.
\tag{7}
$$
原 $P_0=m^3-3mS_2/2+S_3/2$ 因而有完整身份
$$
2P_0=m(2m^2-t)+(t+1-3m)S_2.
\tag{8}
$$
由已付 $m$ 得
$$
\boxed{t-2m^2=-\frac{2P_0}{m}+\frac{t+1-3m}{m}S_2.}
\tag{9}
$$
在未恢复值中，原 $m=b+ct$ 又给
$$
\boxed{b=\frac{mt-S_2}{t-1},\qquad
c=\frac{S_2-m}{t(t-1)}.}
\tag{10}
$$
(6)(9)(10)明确指定所有这一步的原差及其分母。

故在这个整面上，设 $s=t-1$，可准确恢复为
$$
V=m^2,\qquad t=2m^2,\qquad
b=\frac{mt}{s},\qquad c=-\frac1{2ms},\qquad
a=\frac L{2m},\quad L=2m-2m^2-1.
\tag{11}
$$
这里的 $s$ 是基边差，不是原Gram中名为 $s$ 的二阶自配对。
后者继续以 $\kappa^2s_{\rm Gram}$ 或 $S_A$ 表示，避免混用。

## 3. J的全部次数精确降成一个二次，不丢重数

将(11)代入(2)，得到
$$
q_*=-\frac{L}{2ms},\qquad \alpha=\frac{m-1}{s}.
\tag{12}
$$
把(11)(12)代入完整 $J$，保持全部分母，字面为
$$
J=-\frac{
16m^6-28m^5+32m^4-24m^3+16m^2-7m+2
}{4m^2s^2L}.
\tag{13}
$$
分子有完整多项式身份
$$
16m^6-28m^5+32m^4-24m^3+16m^2-7m+2
=L^2(4m^2+m+2).
\tag{14}
$$
因此
$$
\boxed{J=-\frac{L\phi(m)}{4m^2s^2},\qquad
\phi(m)=4m^2+m+2.}
\tag{15}
$$
$L$ 是此前完整p零原面上已经付款的单位。
这里约去的是这个有普通逆来源的因子；不是把某个未付因子的平方厚度删除。
反向 $\phi=-4m^2s^2J/L$ 连(6)–(10)的恢复误差给出原普通来源。

$\phi$ 的判别式为 $-31$，在 $\mathbb Q$ 上不可约。
保整个二次域(4)，不选一个复根。
两个共轭都在同一个有理系数计算中。
相应纯权等式是
$$
a=\frac54,\qquad L=\frac{5m}{2},\qquad
b+c=-\frac14,\qquad bc=\frac4{31}.
\tag{16}
$$
这些只适用于本 $J=0$ 命名面，不迁一般 $p=0$ 或一般311。

## 4. 同一实际mean与Gram的恢复

仿射稿的三纯权常数在(11)中精确化为
$$
B_\bullet=-m-1,\qquad
C_\bullet=-m(2m+1),\qquad
\ell_\bullet=\frac{2s^2}{m}.
\tag{17}
$$
这些等式在(11)后、尚未取 $\phi$ 商时已经成立。
例如 $L(-m-1)=2m^3-m+1$；
另外两式由相同的实际 $C_\bullet,\ell_\bullet$ 展开给出。

令
$$
Y=1-\frac Fm,\qquad
B=F-(m+1)Y,\quad C=F-m(2m+1)Y,\quad
\ell=\frac{2s^2}{m}Y,
$$
$$
\beta=\frac{(2F-3m)\alpha+c(t-C+m)}{m^2},\qquad
w_0=\beta,\quad r_0=1+t\beta,\quad n_0=\alpha+m\beta.
\tag{18}
$$
于是实际 $w=w_0\delta,r=r_0\delta,\nu=n_0\delta,q=q_*\delta/\kappa$。
定义
$$
H_B=B-a-c\ell,\quad H_C=C-at-b\ell,
$$
$$
M_2=2F-am-bB-cC,\quad S_A=M_2-bH_B-cH_C.
\tag{19}
$$
原五行仍准确是
$$
\begin{aligned}
T_0&=(0;1;t),\\
T_1&=(q_*\delta\epsilon^2/\kappa;w_0\delta;r_0\delta),\\
T_2&=(q_*\delta\epsilon/\kappa+S_A\epsilon^2/\kappa^2;
H_B/\kappa;H_C/\kappa),\\
T_B&=(1+w_0\delta\epsilon+H_B\epsilon^2/\kappa;0;\ell),\\
T_C&=(t+r_0\delta\epsilon+H_C\epsilon^2/\kappa;\ell;0).
\end{aligned}
\tag{20}
$$
$D,d,F$ 用仿射稿(7)–(12)全部重新形成。
没有把 $\kappa$ 设为1，也没有为 $\delta$ 选择平方根。

## 5. 完整P2恢复D，并付F为单位

仿射稿的两个完整二阶系数是
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,
$$
$$
A_P=3VM_2+\frac32b(1-2m)H_B+\frac32ct(t-2m)H_C.
\tag{21}
$$
在(11)(17)–(19)中直接展开，精确得到
$$
\boxed{
d_P=\frac{3L}{4s^2},\qquad
A_P=3L\left\{(t+m+1)F-\frac{m(m+2t+2)}2\right\}.}
\tag{22}
$$
第一式只用纯权，第二式保同一个真实 $F$。
其一个可核对的中间恒等式为
$$
S_A=L(2F/m-1).
\tag{23}
$$
$d_P$ 的分子 $L$ 和分母 $s$ 都已付款。

完整原恒等式仍保
$$
\kappa P_2-3\mathcal D\beta^2P_0=A_P+\mathcal Dd_P.
\tag{24}
$$
使用(22)，先得到整个(11)模型中的
$$
\mathcal D=
2s^2\{m(m+2t+2)-2(t+m+1)F\}
\tag{25}
$$
连同(24)的完整原费用。
再用 $\phi=0$，
$$
m+2t+2=\phi,\qquad
t+m+1=m/2+\phi/2,
$$
于是
$$
\boxed{\mathcal D=-2ms^2F.}
\tag{26}
$$
(25)减(26)的额外费用恰为
$2s^2(m-F)\phi$，没有遗漏参数代换的交项。

$\mathcal D=\kappa\delta^2$ 在此命名开图已付，
故(26)给 $F$ 的普通单位见证。
若 $e_{\mathcal D}$ 为原见证，则取
$e_F=-2ms^2e_{\mathcal D}$，有
$$
1-Fe_F=(1-\mathcal D e_{\mathcal D})
+e_{\mathcal D}(\mathcal D+2ms^2F).
\tag{27}
$$
没有把 $\nu$、$Y$ 或任何未付多项式当单位。

## 6. 七条剩余原源全部定义

剩余源固定顺序为
$$
(P_B,P_C,N_B,N_C,\kappa E_2,E_B,E_C).
\tag{28}
$$
它们的整体 $\kappa$ 权来自既刊九余式，不是数值设置 $\kappa=1$。
全部定义如下，足以逐项形成同一七行。

对B侧设
$$
\begin{aligned}
T_{B2}&=a+2H_B+c\ell^2,&T_{B3}&=a+3H_B+c\ell^3,\\
L_{B1}&=am+mH_B+M_2+cC\ell,&
L_{B2}&=am+2mH_B+M_2+cC\ell^2,\\
K_B&=S_A+2c\ell(at+H_C+tH_B).
\end{aligned}
$$
则
$$
P_B=T_{B3}/2-3BT_{B2}/2+B^3+
\mathcal D\,3(1-B)w_0^2/2,
$$
$$
\begin{aligned}
N_B={}&(L_{B2}-FT_{B2})/2-BL_{B1}+FB^2+K_B/4\\
&+\mathcal D\{(m-F)w_0^2/2+(1-B)n_0w_0
+(q_*w_0+c\ell w_0r_0)/2\},
\end{aligned}
$$
$$
E_B=T_{B2}-2L_{B1}-2B^2+4FB+
\mathcal D(w_0^2-2n_0w_0).
\tag{29}
$$
完整C侧明确为
$
T_{C2}=at^2+2tH_C+b\ell^2,\quad
T_{C3}=at^3+3t^2H_C+b\ell^3,
$
$
L_{C1}=amt+mH_C+tM_2+bB\ell,\quad
L_{C2}=amt^2+2mtH_C+t^2M_2+bB\ell^2,
$
$
K_C=t^2S_A+2b\ell(at+tH_B+H_C),
$
$
P_C=T_{C3}/2-3CT_{C2}/2+C^3+
\mathcal D\,3(t-C)r_0^2/2,
$
$
\begin{aligned}
N_C={}&(L_{C2}-FT_{C2})/2-CL_{C1}+FC^2+K_C/4\\
&+\mathcal D\{(m-F)r_0^2/2+(t-C)n_0r_0
+(tq_*r_0+b\ell r_0w_0)/2\},
\end{aligned}
$
$
E_C=T_{C2}-2L_{C1}-2C^2+4FC+
\mathcal D(r_0^2-2n_0r_0).
\tag{30}
$
这保了真实交换中的全部 $u,v$ 次数；
执行源的simple_rows函数也逐项保有 $u^2,u^3,uv,uH_C,vH_B$。

最后令
$$
W_2=bw_0^2+cr_0^2,\qquad Z_2=mS_A+bBH_B+cCH_C.
$$
完整原二阶mean是
$$
\boxed{
\kappa E_2=2bH_B+2ctH_C-2Z_2-4mM_2+4FM_2
+\mathcal D(W_2-2n_0q_*-2n_0^2).}
\tag{31}
$$
特别 (29)保原 $N_B$ 的所有交边和odd费用，
(31)保 $D d$ 及完整mean平方费用。
$N_2$ 的完整两个原项并没有被拿来替代(31)。

将(11)(12)(18)(19)(26)代入(28)–(31)，得到七个
$\mathbb K[F]$ 的真实多项式，每个 $F$ 次数不超过4。
七行同时保留；没有以某一对gcd或某个子集替代它们。
全部原高 $P,N$/mean 及实际 $K$ 条件仍可继续加在这七行上。

## 7. 不选共轭、完整普通φ返回的多项式输入

在 $\mathbb Q[m,F]$ 中取明确的多项式
$$
e_m=-2m-\frac12,\qquad e_s=\frac{4m-15}{31}.
$$
有未取商的字面恒等式
$$
\boxed{
1-me_m=\frac{\phi}{2},\qquad
1-se_s=\frac{(8-2m)\phi}{31},\quad s=2m^2-1.}
\tag{32}
$$
(11)(12)(18)(19)(26)的所有分母只需 $m,s$ 和有理数。
用(32)替换它们的每个逆，形成七个**未约化**
$$
R_i^{\rm raw}(m,F)\in\mathbb Q[m,F].
\tag{33}
$$
其与真实(28)的差依(32)及有限乘积/幂差全部为 $\phi$ 的普通倍；
原 $m,s$ 的逆已付款，不出现新的参数逆。

每个(33)对 $\phi$ 按 $m$ 作完整长除，
$$
R_i^{\rm raw}=r_i+\phi Q_i,\qquad \deg_m r_i<2.
\tag{34}
$$
保实际 $Q_i$，不只记录余数或某个共轭的值。
这正给(4)中的同一个七行输入。

系数域中任意非零 $x=A+Bm$ 的逆都用
$$
n=A^2-\frac{AB}{4}+\frac{B^2}{2}
=(A-B/8)^2+\frac{31B^2}{64}\ne0,
$$
$$
x^\#=\frac{A-B/4-Bm}{n},\qquad
\boxed{1-xx^\#=\frac{B^2}{4n}\phi.}
\tag{35}
$$
$A,B$ 为有理数，故非零 $x$ 的 $n$ 是非零有理数。
每次Euclid的系数逆都保(35)的实际 $A,B,n$，
不把某个未付 $F$ 多项式头当作单位。

## 8. 预先固定的唯一完整计算

唯一调用名为
**ISP-8542-20261201-unit311-pzero-qopen-Jzero-seven-full-original-F4-first**。
完整源和输入分别为同一stem的 .py 与 -input.md；
stem为
**r150-unit311-pzero-qopen-Jzero-seven-original-F4-first-8542**。

唯一源先在 $\mathbb Q[m,F]$ 形成全部七个(33)，
然后核对同一profile的完整旧低源恒等式及(32)；
这是同一次计算内部的实际原输入核对，没有预试、预导入或预因式。
再对全部七行作(34)，严格按(28)顺序完成七次扩展Euclid，
即使某一步gcd已经是1也不提前跳过余下行。

完整RAM证书必须包括以下项目；标准输出只给其SHA、完整验证结果与小元数据：

1. 全七行的monic gcd $g$、七个真实cofactor与 $\phi$ 费用，
   以及 $g$ 对每一条 $r_i$ 的整除商。
2. 固定目标 **$F^4$** 对 $g$ 的完整商及余数。
3. 若余数为零，给全部七个原(33)的目标cofactor与真实 $\phi$ 倍数，
   并在未约化 $\mathbb Q[m,F]$ 中字面验证
   $F^4=\sum U_iR_i^{\rm raw}+U_\phi\phi$。
4. 无论成员与否，都给 $g=\sum V_iR_i^{\rm raw}+V_\phi\phi$
   的完整未约化身份；所有(34)(35)的实际费用均入完整RAM证书与SHA-256。

目标在执行前就固定为 $F^4$。
次数界4来自全部(28)–(31)；若gcd是纯 $F$ 幂，固定目标足以覆盖其完整重数。
若目标不是成员，准确记完整余数与七源gcd的范围，
不把计算失败或非成员说成原图存在解。
若未完整返回，全部未返尾按该准确唯一输入登记，不能从中间gcd续算。

预算为单进程总120秒、地址空间1GiB、外135秒。
Python3.12.14；现有runner安装python-flint0.9.0，但本源只用标准库Fraction，
不导入flint作任何隐藏预运算。
全部系数和计算证书只留运行RAM/临时输出，
本仓库只保完整源、输入、run/耗时/状态及SHA-256。
执行前没有程序、import、AST或pilot。

本篇证明到完整输入及所有普通返回止。
只有唯一实际返回给出了固定目标成员，
才能把(27)的 $F$ 单位接回，推出整个 $J=0$ 原面的普通排除。

## 9. 全原标签、p和尺度的有限返回

外层来源顺序完全指定：

- 仿射稿(16)(17)(25)的五个恢复差，保全部原十五源当前矩阵；
- 本篇(6)的 $V-m^2$、(7)的 $S_2$、(9)的 $t-2m^2$、
  (10)的实际 $b,c$ 差；
- (15)的 $\phi$ 与原 $J$ 及全部前项费用；
- (24)(25)(26)的实际 $\mathcal D$ 差及 $P_0,\phi$ 费用；
- (32)的每个实际 $m,s$ 逆替换及(34)(35)的完整域费用。

每一步都对同一当前 $D,d,F$ 及(20)重新形成所有原源。
对实际两操作数使用
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^k-A_*^k=(A-A_*)\sum_{j=0}^{k-1}A^{k-1-j}A_*^j,
\qquad
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{36}
$$
若当前十五源为 $T_jR^{(0)}$、本步差为 $d_jR^{(0)}$，
则新源矩阵是 $(T_j-Q_jd_j)R^{(0)}$；
本篇上述各式给出每个实际 $d_j$，
(20)(28)–(31)及仿射稿完整定义给出每个实际有限 $Q_j$。
既有单位的恢复像保
$1-U_*e_U=(1-Ue_U)+(U-U_*)e_U$，
积与正幂保所有有限误差。

仿射稿已给未商 $p$ 的
$m-m_*=\kappa p,d_2-d_{2*}=-ap,s_{\rm Gram}-s_{{\rm Gram},*}=-2ap/\kappa$。
同一原 $u$ 缩放的 $P,N$ 权3、mean权2继续保留，
不改 $\kappa$，不选平方根，不把物理三重点 $A=2,-6$ 或两simple位置删去。

所以任何完成的(33)(34)普通身份都能回原
$I_{311}+(p,J)$ 在命名 $D(q)$ 上的普通来源。
当前尚未给该输入的计算结果，更未给一般 $p=0$、一般311或ISP的完成结论。

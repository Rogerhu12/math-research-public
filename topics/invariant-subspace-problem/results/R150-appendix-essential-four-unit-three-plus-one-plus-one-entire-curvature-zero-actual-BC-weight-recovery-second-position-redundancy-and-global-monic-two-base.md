# R150：311 整曲率零图的真实 BC 权恢复、二阶位置依赖与全首一二次底环

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root（AI-assisted）。
日期：2026-12-01（UTC）。
性质：完整纯手证明；数学程序、导入、AST、pilot 与 FIRST 次数均为零。

## 1. 原范围与新增作用

在整个原 essential-four、rank H5、单位支撑 3A+B+C 的 $p=0$ 图，
记完整普通理想为 $J_p=I+(p)$。
只沿已经付款的原基边作 $u=1,v=t$，保全部三 jet、两个真实 simple、
权、幅度、固定 K、P16/N11/五 mean 及 essential/rank 定义。

直接接以下原来源：

- 一般十五低源：1a017ad5a62b261bcbdd01492a5f1ed74cc11035；
- 同 p0 低恢复：3059c924480e37d53948674d68b7824ea7d46cdb；
- 4212 实际 germ/N3 及其全部普通费用：
  b88b5c59d67fe56b6a19c07b4d8f59f9e99a7bcd；
- 4225 完整高源与两实际节点：
  2f1d33613d8310ab8d0e2b2ec33a6a767f69a763；
- 4228 全位置支持：
  41bd73baad1e0ae21531f8472adc2e853e61c39b；
- 4247 五Gram/Phi及全部同尺度费用：
  9413797175cdfbafde1db3a5acb1710a89ddfb60；
- 4254 的923行完整有序差/27原行稿：
  7869d43e2e564e0b6aecda45c10f222ffa1487f5。
  本篇只接其已全文核准的数学公式；该定稿仅改显示符与署名。

本篇不重报原27条均可能有代数依赖这一事实，而给出一条具体完整依赖：
原 $R_{2C}$ 在全非约化环中已经属于 $(Q_{\rm pair},R_\ell)$。
随后把真 BC 行化为一个对原 trace 权 $a$ 的旧单位头一次式，
恢复 $a$ 为纯位置有理式。
原 $P_0$ 遂成为全首一 $t$ 二次，保两根及所有厚度。

在这个初始自由秩2环境中，原系统由25条显示余行表达；
若仍写在未取二次商的多项式环中，则连同二次父行共26条。
所有物理支持局部化及额外原条件继续保留。
这里不称最后商自由、有限或为空。

冻结的4215七源尾与4233二十位置子式/S81尾均未使用或触碰。
没有新计算入口。

## 2. 记号与已付范围

沿4254的全部定义，记
$$
m=b+ct,\quad V=m^2-\frac{b+ct^2}{2},\quad
L=2m-t-1,\quad \mathfrak A=t+1-3m .
$$
$V$ 始终是旧 moment，物理列另用粗体 $\mathbf v$。

同原纯低恢复为
$$
c=-\frac{m(m-1)(2m-1)}{t(t-1)\mathfrak A},\qquad
b=\frac{m(t-m)(t-2m)}{(t-1)\mathfrak A},\qquad a=1-b-c,
$$
$$
q_*=-\frac{c(2V+t^2-2mt)}{2V},\qquad
\alpha=c+q_*,\qquad l=b-tq_*,
$$
$$
J_N=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,\qquad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2,\qquad F=J_0/J_N,
$$
$$
Y_F=1-mF/V,\quad
\mathsf B=F+B_\bullet Y_F,\quad
\mathsf C=F+C_\bullet Y_F,\quad \ell=\ell_\bullet Y_F.
\tag{1}
$$
$B_\bullet,C_\bullet,\ell_\bullet,D,\beta,H_B,H_C,H_\Delta,S_A$
全部照4254(3)(4)，不另设自由 Gram。
特别
$$
S_A=2(F-b\mathsf B-c\mathsf C+bc\ell),\qquad
H_\Delta=\mathsf C-t\mathsf B+(ct-b)\ell.
\tag{2}
$$

以下使用旧单位
$$
b,c,m,V,L,t,t-1,q_*,J_N,D,\mathfrak A,Y_F,
\quad a,\ m-1,\ 2m-1 .
\tag{3}
$$
其中 $a$ 的付款已在4212明确给出
$a+(t-1)q_*=-P_0/V$；
$m-1,2m-1$ 沿4247的原 $P_0$ 与 $c$ 支持付款。
本篇不以任何新点值代替这些证书。

两个 A 分量仍为 $A=2,-6$，其固定
$(q_0,s_0,r_0,b_3)$ 分别是
$(-16,-42,3,16)$、$(144,-234,-5,112)$。
$K_A$、$d,e,f_2,D_d,W_A,\Phi$ 与4254逐字同定义。
为简写，以下写 $W=W_A$。

同一个原有序位置环中
$$
s=x+y,\qquad \pi=xy,\qquad r=y-x,
$$
$$
D_d=d(x)d(y),\qquad
\delta=\frac{trW}{D_d},\qquad
s^2-4\pi,\ D_d,\ W,\ \Phi\quad\hbox{均为已付单位}.
\tag{4}
$$
simple 无穷远由 $x=0$ 或 $y=0$ 保留，不反 $\pi$。

## 3. 固定 K 的完整 BC 三次多项式

定义
$$
\boxed{
\mathcal Q_A(s,\pi)
=(b_3-q_0s)\pi^2+(5s^2+6r_0s+5)\pi-r_0s^3-s^2.}
\tag{5}
$$
原矩阵(8)逐项给字面身份
$$
\boxed{
K_A(\mathbf v_{\rm hom}(x,1),\mathbf v_{\rm hom}(y,1))
=(x-y)^2\mathcal Q_A(s,\pi).}
\tag{6}
$$

下面给完整收项，避免把它当一个未经展开的 kernel 名称。
原双变量和中的 $q_0$ 部分为
$-q_0s\pi^2(s^2-4\pi)$；
$r_0$ 部分为
$-r_0s(s^2-4\pi)(s^2-6\pi)$。
由 $s_0=-10-2b_3$，
其余高次部分为
$(s^2-4\pi)(5s^2\pi+b_3\pi^2)$，
余下部分为
$-(s^2-4\pi)(s^2-5\pi)$。
四项除去同一多项式因子正是(5)。
这是 QQ 多项式恒等，故任意含 nil 底环基变后仍成立。

两表分别为
$$
\mathcal Q_+=(16+16s)\pi^2+(5s^2+18s+5)\pi-3s^3-s^2,
$$
$$
\mathcal Q_-=(112-144s)\pi^2+(5s^2-30s+5)\pi+5s^3-s^2.
\tag{7}
$$
本节不把 $\mathcal Q_A$ 的某个系数当单位。

另定义完整二阶差商
$$
W_f(s,\pi)=
\frac{f_2(y)d(x)-f_2(x)d(y)}{y-x}.
\tag{8}
$$
这也是多项式。一个完全展开的表为
$$
\begin{aligned}
W_f={}&-q_0^2s\pi^2-q_0(s_0+5)\pi^2+5q_0s^2\pi\\
&+(2q_0r_0+5s_0)s\pi
 +(5q_0+r_0s_0-20r_0)\pi\\
&-q_0r_0s^3-r_0s_0s^2+4r_0^2s-5r_0.
\end{aligned}
\tag{9}
$$

## 4. 一条固定多项式身份说明两位置条件的依赖

在 QQ 的通用 $x,y$ 多项式环中，临时构造辅助五列
$$
[E_0,E_1,E_2,\mathbf v_{\rm hom}(x,1)/d(x),
t\mathbf v_{\rm hom}(y,1)/d(y)].
$$
这是证明固定 K 多项式身份的辅助矩阵，
不是对原物理 $G,\gamma,\omega$ 作新的规范。

其 Gram 的 Schur 身份与 Cauchy--Binet 分别给
$$
\det G_{\rm aux}
=\frac{t^2r^2}{D_d^2}
\{s_0W^2-2q_0WW_f-2q_0^2D_d\mathcal Q_A\},
$$
$$
\det G_{\rm aux}
=\frac{t^2r^2}{D_d^2}\det K_A\,\Phi .
$$
在这个 QQ 通用多项式恒等中取消公共非零多项式，得到
$$
\boxed{
\det K_A\,\Phi
=s_0W^2-2q_0WW_f-2q_0^2D_d\mathcal Q_A .}
\tag{10}
$$
取消发生于证明固定 QQ 系数身份的阶段。
随后是该多项式恒等向任意原底环的基变；
没有在非约化原商中取消一个未知非零因子。

因此由两条 C/BC 行得到的两个表面上不同的纯位置式不能当成独立约束。
下面先保全费用再具体消去这一依赖。

## 5. 旧低行的两个准确系数收项

写 $e_m=m-1,\ h_m=2m-1$。
在原 $P_0$ 恢复像，
$$
q_*=\frac{e_m(t-m)(t-h_m)}
 {t(t-1)\mathfrak A},\qquad
a=-(t-1)q_*,
$$
$$
\ell_\bullet=
\frac{h_m(t-1)^2(t-2m)}
 {m e_m(t-m)},\qquad
V=\frac{m h_m(t-2m)}{2\mathfrak A}.
$$
直接乘回得
$$
\boxed{q_*^2\ell_\bullet t m^2=2aVL.}
\tag{11}
$$
本式不含 $F$，也不反 $F$ 或某个新头。

4247还已逐项给
$$
lB_\bullet+\alpha C_\bullet=-2V/m,\qquad
l\alpha\ell_\bullet=2\mathfrak A V/m^2.
$$
利用 $q_*(1-t)=a$，从(2)准确有
$$
\begin{aligned}
S_A-2q_*H_\Delta
={}&2Y_F\{
-lB_\bullet-\alpha C_\bullet+
(l\alpha+tq_*^2)\ell_\bullet\}\\
={}&\frac{4VY_F}{m^2}
\{m+\mathfrak A+aL\}.
\end{aligned}
$$
而 $m+\mathfrak A=-L$，所以
$$
\boxed{S_A-2q_*H_\Delta
=\frac{4VLY_F(a-1)}{m^2}.}
\tag{12}
$$
第一行中所有 $F$ 项正好由 $a-q_*(1-t)=0$ 消去。
原未取 $P_0$ 商时，(11)(12)用同一原 $c,b,a,V$ 有费替换返回；
乘子是这些显示有理式的有限差商，不删 $P_0$ 或 trace 费用。

## 6. 真 BC 行给纯位置的 a 恢复

沿4254已恢复
$$
\delta_*=
-\frac{\det K_A\,q_*D m^2\Phi}{4q_0VLY_FW^2},
\qquad d_*=\frac{\delta_*D_d}{tW},
$$
$$
x_*=(s-d_*)/2,\quad y_*=(s+d_*)/2,\quad
Q_{\rm pair}=d_*^2-s^2+4\pi.
\tag{13}
$$
并取同一 $\kappa=D/\delta_*^2$、
$G=q_*\delta_*^3/(q_0D)$ 与实际 germ。
本节简写 $\delta=\delta_*$；实际查询首差仍是
$\delta_{\rm query}=\delta+\varepsilon_Q$，费用不能省略。

定义新的纯位置父行
$$
\boxed{
\mathfrak B=D_d\mathcal Q_A+
\frac{\det K_A\,a}{2q_0^2}\Phi .}
\tag{14}
$$
它在两 A 分量准确分别为
$D_d\mathcal Q_+-50a\Phi_+$、
$D_d\mathcal Q_--(50/81)a\Phi_-$。

先在 $Q_{\rm pair}=0$ 的字面商中，由(6)(11)(13)
$$
R_\ell=G\ell-\frac{t d_*^2\mathcal Q_A}{D_d}
=-\frac{\delta^2}{tW^2}\mathfrak B .
$$
下面补全部 $Q_{\rm pair}$ 费用，使这不是先约化的结论。

置 $\pi_*=\pi-Q_{\rm pair}/4$，对任意当前多项式 $H(s,\pi)$ 定义
$$
r_H=-\frac14\,\frac{H(s,\pi_*)-H(s,\pi)}{\pi_*-\pi}.
\tag{15}
$$
它表示有限差幂和，不反 $\pi_*-\pi$。
于是
$$
D_d^*=D_d+Q_{\rm pair}r_d,\quad
\mathcal Q_A^*=\mathcal Q_A+Q_{\rm pair}r_{\mathcal Q},\quad
\Phi^*=\Phi+Q_{\rm pair}r_\Phi .
$$
所有带星值的节点分母按4254(33)有普通逆见证。
实际 BC 定义为
$R_\ell=G\ell-t d_*^2\mathcal Q_A^*/D_d^*$，
所以完整字面式是
$$
\boxed{
\mathfrak B=
-\frac{tW^2}{\delta^2}R_\ell
-Q_{\rm pair}\,
 \frac{D_d(r_{\mathcal Q}D_d-\mathcal Q_A r_d)}{D_d^*}.}
\tag{16}
$$
其反向同样只需旧单位 $-\delta^2/(tW^2)$。
因此
$(Q_{\rm pair},R_\ell)=(Q_{\rm pair},\mathfrak B)$
是普通理想等号。

令
$$
\boxed{
a_{\rm pos}=-\frac{2q_0^2D_d\mathcal Q_A}{\det K_A\,\Phi}.}
\tag{17}
$$
则
$$
a-a_{\rm pos}=\frac{2q_0^2}{\det K_A\,\Phi}\mathfrak B.
\tag{18}
$$
这是对实际 trace 权 $a$ 的唯一有理恢复，分母均旧付。
由旧 $a$ 单位及(18)，$a_{\rm pos}$ 单位可普通运输；
继而 $\mathcal Q_A$ 也付为单位。
本篇不根据某个位置点的非零值支付它。

## 7. 全未商的 R2C 普通冗余

沿4254，
$$
G_{\rm geom}-G_{\rm low}
=\varepsilon_Q(E_{1C}+E_{C1})
+R_{2C}(E_{2C}+E_{C2})
-(R_\ell/G)(E_{BC}+E_{CB}),
$$
$$
\varepsilon_Q
=Q_{\rm pair}\frac{t d_*(r_wD_d-Wr_d)}{D_d^*D_d}.
\tag{19}
$$
记 $q=q_*\delta/\kappa$、$s_A=S_A/\kappa^2$。
实际 Schur identity 逐项给
$$
\begin{aligned}
\det G_{\rm geom}-\det G_{\rm low}
={}&s_A\varepsilon_Q(2\delta+\varepsilon_Q)\\
&-2q\{\varepsilon_QH_\Delta/\kappa
 +(\delta+\varepsilon_Q)R_{2C}\}
 +2tq^2R_\ell/G .
\end{aligned}
\tag{20}
$$

另由同一实际 cofactor、(13)(15)，这个差的全部操作数可直接写成
$$
\boxed{
\Delta_{\det}=Q_{\rm pair}\,
\frac{\det K_A\,G\delta^2}
 {W^2(D_d^*)^2}
\{D_d^2r_\Phi-\Phi r_d(D_d^*+D_d)\}.}
\tag{21}
$$
这里规范行列式
$-4\delta^2VLY_F/(\kappa^2m^2)
=\det K_A G\delta^2\Phi/W^2$
正是(13)的定义后果。
原低恢复尚未替换时仍先加4254(27)的完整父费。

从(20)(21)得到
$$
\boxed{
\begin{aligned}
2q\delta R_{2C}={}&
s_A\varepsilon_Q(2\delta+\varepsilon_Q)
-2q\varepsilon_Q(H_\Delta/\kappa+R_{2C})\\
&+2tq^2R_\ell/G-\Delta_{\det}.
\end{aligned}}
\tag{22}
$$
$2q\delta$ 是原旧单位。
右侧第一、二、四项都含明确的 $Q_{\rm pair}$ 因子，
第三项是 $R_\ell$ 的原倍数。
乘子可以含当前 $R_{2C}$ 表达式；这不影响其作为普通理想乘子。
没有倒 $1+\varepsilon_Q/\delta$，更没有删 $\varepsilon_Q^2$。

因此
$$
\boxed{
(Q_{\rm pair},R_\ell,R_{2C})
=(Q_{\rm pair},R_\ell)
=(Q_{\rm pair},a-a_{\rm pos}).}
\tag{23}
$$
(10)(12)在 $Q_{\rm pair}=0$ 时也直接验证这条依赖，
但全厚度结论依靠(16)(19)--(22)，不是只靠 reduced 计算。

## 8. 原 P0 的首一 t 二次与完整 a 费用

令 $e_m=m-1,\ h_m=2m-1$。
未取 $P_0$ 商、只用
$a+b+c=1,\ m=b+ct$ 时，字面有
$$
\boxed{
2P_0=(a+e_m)\{t^2-(3m-1)t\}+m e_mh_m.}
\tag{24}
$$
并且
$$
a+e_m=c(t-1)
\tag{25}
$$
是原旧单位。

置
$$
a_0=a_{\rm pos},\qquad A_0=a_0+e_m,\qquad
B_0=\frac{m e_mh_m}{A_0},
$$
$$
\boxed{Q_t=t^2-(3m-1)t+B_0.}
\tag{26}
$$
若 $e_{\Lambda}$ 是原 $c(t-1)$ 的逆代表，
$$
1-e_{\Lambda}A_0=
1-e_{\Lambda}(a+e_m)+e_{\Lambda}(a-a_0).
\tag{27}
$$
所以 $A_0$ 的付款有实际旧父证书，未倒一个未知新头。
完整原二次父式为
$$
\boxed{
A_0Q_t=2P_0-(a-a_0)t(t+1-3m).}
\tag{28}
$$

从新坐标反向取
$$
c_0=\frac{A_0}{t-1},\qquad
b_0=m-tc_0,\qquad a_0=1-b_0-c_0.
\tag{29}
$$
记旧 $P_0$ 有理恢复为 $c^\circ,b^\circ,a^\circ,V^\circ$，
新(29)下的 $V_0=m^2-(b_0+c_0t^2)/2$。
则未取二次商时
$$
\begin{aligned}
c^\circ-c_0&=-\frac{A_0Q_t}{t(t-1)\mathfrak A},&
b^\circ-b_0&=-t(c^\circ-c_0),\\
a^\circ-a_0&=-\frac{A_0Q_t}{t\mathfrak A},&
V^\circ-V_0&=\frac{A_0Q_t}{2\mathfrak A}.
\end{aligned}
\tag{30}
$$
这些实际操作数再用有限差同步运输 F、D、trace、全部 N 与 mean。
不能只替换 b/c 却把原 F 或 $D_{\rm op}$ 固定。

在 $Q_t$ 商中还可简写
$$
V_0=\frac{m h_m-A_0t}{2},\qquad
q_*=-\frac{a_0}{t-1},\qquad \alpha=\frac{e_m}{t-1}.
\tag{31}
$$
例如未商的 q 费用由旧字面
$a_0+(t-1)q_*=-P_0/V_0$ 给出，准确为
$$
q_*+\frac{a_0}{t-1}
=-\frac{A_0Q_t}{2V_0(t-1)}.
\tag{32}
$$
所以采用(31)时仍保完整 $Q_t$ 来源。

## 9. 初始自由二次与物理局部化边界

令纯基 $\mathcal B$ 从 $\mathbb Q[m,s,\pi]$ 出发，
按已经逐项付款的实际纯基分母局部化。
特别保
$$
m,\ e_m,\ h_m,\ a_0,\ A_0,\ \Phi,\ D_d,\ W,\ s^2-4\pi,\ \mathcal Q_A.
$$
(17)的分母本来就是 $\Phi$ 与非零有理常数；
(18)(27)给所用纯基像的普通付款。

在尚未加其它行及依赖 t 的局部化前，
$$
\mathcal B[t]/(Q_t)
\tag{33}
$$
准确是基 $1,t$ 的自由秩2代数，保两根及其所有重合厚度。
不选择一个 t 根，也不先作平方自由化。

对于任意纯基 $r$，有字面
$$
(t-r)\{3m-1-t-r\}=Q_t(r)-Q_t(t).
\tag{34}
$$
因而以下单位已经在(33)内直接付清：
$$
Q_t(0)=B_0,\quad Q_t(m)=Q_t(h_m)
=-\frac{a_0m h_m}{A_0},\quad Q_t(3m-1)=B_0.
\tag{35}
$$
这保 t、t-m、L=h_m-t、$\mathfrak A=t-(3m-1)$ 的实际逆，
不需要反一个未付 Norm。

原 $t-1$、$V$、$J_N$、$d_P$ 等其它支持仍按各自已刊证书
在同一物理商中保留。
它们可以依赖 t；不能从(33)自由秩2就无条件宣称任意后续局部化
仍为自由秩2或对尚非 Artin 的纯基有限。

特别一个明确边界是
$$
\operatorname{Norm}_{(33)/\mathcal B}(V_0)
=\frac{m^2h_m(1-2a_0)}4.
\tag{36}
$$
这由(31)和两根的和、积直接给出。
本篇没有付款 $1-2a_0$，所以不反(36)来清理物理分母。
一个实际分支上的 $V$ 单位不等于整初始二次代数的该 Norm 单位。
所有原支持先按普通证书保留；若以后纯基成为 Artin，
再按那个实际范围讨论有限长度。

## 10. 全25行的准确普通两向

把4254原27行沿(17)(26)(29)同态运输。
用(23)删除冗余的 $R_{2C}$；
用(16)(18)(28)把 $R_\ell$ 与 a 的差吸收到初始 $Q_t$ 父式。
在(33)及同一原物理支持/定义范围内，固定显示余源为：

1. 七个原低余源
   $P_B,P_C,N_B,N_C,\kappa E_2,E_B,E_C$；
2. 一个实际 $Q_{\rm pair}$；
3. 十一个实际 $\widehat p_j,\ j=3,\ldots,13$；
4. 六个实际 $\widehat n_j,\ j=3,\ldots,8$。

共25行。
若不预取(33)，再加入 $Q_t$ 为第26行。
这不是4225旧 theta 三参数25行的重复程序入口：
这里不反任何 theta 单头，原有序两点由4254全图有理恢复，
并且保(33)的两根和(23)的整 ordinary 依赖。

所有 source profile、实际
$G_{\rm geom}-G_{\rm low}$、$D,\boldsymbol d,F$、
原低系数、节点误差和未列最高四项，仍使用4254(37)--(56)。
其中删除 $R_{2C}$ 时不是将它设成字面0，
而是把(22)逐次代入那些有限表达式。
任何出现的 $R_{2C}^n$ 或混合项都由实际有限差幂接回
$Q_{\rm pair},R_\ell$，再用(16)(18)(28)运输。

正向每一行都仍有原低/高系数和同 K 定义的普通父式。
反向先用(30)--(32)回原低表，再用(22)恢复原 C 二阶行，
用4254的两个真实节点返回
$\widehat p_{14},\widehat p_{15},\widehat n_9,\widehat n_{10}$。
所有15低及P16/N11/五mean因此全部保留。

原幅度关系 $G=\sigma\gamma^2$ 仍作为同一物理定义，
没有把 $G$ 自由归一，也没有通过选择平方根确定 $\gamma$。
所有其余 essential/rank/支撑像继续取商或局部化。
本篇不把这25行视为脱离这些原范围的任意自由代数。

## 11. 一个真正高 N3 的全对称位置行

为使新的底环不仅停于源数目，明确给出完整 N3 在这里的纯位置形式。
其余高 P/N 保第10节实际定义，不将它们换成无父标签的“相容”。

置
$$
\zeta_A=-\frac{b_3+5}{q_0},\quad
\lambda_1=4r_0-5\zeta_A,\quad
\lambda_0=-1+r_0\zeta_A .
$$
固定除法是
$$
e(X)=(-X+\zeta_A)d(X)+\lambda_1X+\lambda_0 .
$$
因此定义三次多项式
$$
\boxed{
T_\Sigma=(-s+2\zeta_A)D_d
+\lambda_1(2A_d\pi+B_ds)
+\lambda_0(A_ds+2B_d),}
\tag{37}
$$
字面有
$$
\frac{e(x)}{d(x)}+\frac{e(y)}{d(y)}
=\frac{T_\Sigma}{D_d}.
\tag{38}
$$
这只用同一个固定 d/e 短除，不用 R6 或旧冻结位置子式。

沿4212同一原 N normal form定义
$$
c_A=(b_3-s_0)/q_0,\quad
\chi=-V\beta+ct/2-m\alpha,\quad
B_\beta=V\beta^2-(\alpha^2-c/2),\quad
\Gamma=V/2+DB_\beta.
$$
完整 N3 的旧父行是
$$
\mathcal E_N=D\chi(c_A+2u)+\delta(\Gamma-\chi H_\Delta),
\qquad u=e(x)/d(x),
\tag{39}
$$
其原实际乘子为 $q_*\delta^2/D$。
4212(12)还保
$e_k,e_w,R_N$、实际 C-B 差及 Gram/trace 的全部费用；
本篇不删这些父项。

令
$$
K_\delta=-\frac{\det K_A\,q_*D m^2}{4q_0VLY_F},
\qquad \delta_*=\frac{K_\delta\Phi}{W^2},
$$
$$
\boxed{
\mathcal H_3=
D\chi W^2(c_AD_d+T_\Sigma)
+K_\delta\Phi D_d(\Gamma-\chi H_\Delta-D\chi/t).}
\tag{40}
$$
在尚未将权系数 a 替为 $a_{\rm pos}$ 的系数环中，
它对 $(s,\pi)$ 的总次数至多7；
替换(17)后保全部实际有理分母，不沿用这个次数上界作为新结论。

下面给全 $Q_{\rm pair}$ 差，防止只在对称点集上成立。
以(15)定义 $r_{T_\Sigma}$，则
$$
T_\Sigma^*=T_\Sigma+Q_{\rm pair}r_{T_\Sigma},\qquad
D_d^*=D_d+Q_{\rm pair}r_d .
$$
用4254实际 $\varepsilon_Q$，
$$
\boxed{
\begin{aligned}
\mathcal E_N
={}&\frac{\mathcal H_3}{D_dW^2}
+D\chi Q_{\rm pair}
 \frac{r_{T_\Sigma}D_d-T_\Sigma r_d}{D_d^*D_d}
-\frac{D\chi}{t}\varepsilon_Q .
\end{aligned}}
\tag{41}
$$
本式把当前 $u=e(x_*)/d(x_*)$、当前 $\delta=\delta_*$ 代入(39)；
真正未恢复 N3 仍先按其已列 $e_k,e_w,R_N$ 和(22)费用返回。

因为 $D_dW^2$ 与 $q_*\delta^2/D$ 都是旧单位，
(41)允许在第10节列表中用 $\mathcal H_3$ 取代实际 $\widehat n_3$，
但必须同时保全部前述父项。
这是一条真实高 N 的 ordinary 两向替换，不是对其值求根，
也没有把 $\mathcal H_3$ 的某个系数倒掉。

其余 $\widehat n_4,\ldots,\widehat n_8$ 与十一条高 P 仍完全保留，
不能由这一个纯位置行称整个共同理想为单位。

## 12. 有限回填、尺度和剩余边界

本篇每条新式的普通返回有固定顺序：

先按4254(50)--(55)回同一原十五低源及 actual D/trace，
再用(15)(16)(19)--(22)处理 $Q_{\rm pair},R_\ell,R_{2C}$，
随后(18)(27)(28)(30)--(32)运输 a、b、c、V 与全部系数。
最后用(41)与4212完整 N3 父式返回实际高系数。

多项式逐项使用
$$
AB-A^*B^*=(A-A^*)B+A^*(B-B^*),\qquad
z^n-(z^*)^n=(z-z^*)\sum_{j=0}^{n-1}z^{n-1-j}(z^*)^j.
$$
逆元两个实际操作数同时保
$$
d^{-1}-(d^*)^{-1}=-d^{-1}(d-d^*)(d^*)^{-1}.
$$
如果 $1-e_dd=\epsilon_d$ 是普通旧见证，
中间有限分母幂的下降用
$$
1-(e_dd)^N=\epsilon_d\sum_{j=0}^{N-1}(e_dd)^j.
$$
每次父证书的参数像随同实际同态运输，
不把依赖被替换变量的证书冻结为常数。

所有 $u,\lambda,\gamma,\sigma,\omega$ 尺度与原 actual curve
沿4254§4、§12保持；
P/N与mean的准确旧齐次倍率、二个simple齐次节点和所有∞点费用不变。
本篇不另引平方根，也不迁一般 Dcal0 或其它 trace 型的条件单位。

本篇已经把原27的一个真实依赖、a 的纯位置恢复与整首一 t 二次
接成完整全源模型。它仍保全部未闭的实际高 P/N 与原七低相容。
没有新 FIRST，没有程序回执；所有成功和冻结尾保持原范围。

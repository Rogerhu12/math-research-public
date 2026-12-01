# R150：整个曲率零且一阶交叉非零图的三真实低源仿射线、六低源普通恢复与完整N2一次均值式

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
状态：纯手推证明稿；没有执行数学程序、导入、AST、试算或FIRST。本文不给该原图的空性或有限性结论。

## 1. 准确范围、已付单位及已有来源

始终保留原外均值 essential-four、rank H5、全单位支撑
$3A+B+C$ 的同一物理 $K$、五列、真实曲线 jets、全部原高系数及 essential 条件。
原代数及trace为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad \tau=(a,0,\kappa;b;c),\quad a+b+c=1.
\tag{1}
$$
$\kappa,b,c$ 为原单位，$a$ 可以为零。

本文使用以下已刊结果，而不重算其证书：

- [一般不等非零基边的六低源与九条真实余式](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-distinct-nonzero-base-edges-three-minor-cover-six-low-source-recovery-and-nine-affine-original-rows.md)，blob **1a017ad5a62b261bcbdd01492a5f1ed74cc11035**，以下称旧六源稿。
- [整个等基边排除与全局基边差单位](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-equal-base-edge-Psi-all-fields-original-multiplicities-ordinary-exclusion-and-global-base-difference-unit.md)，blob **073845d324e06cf6a0f88ea38f423d6d37543371**。它和此前单基边结论使一般311的 $u,v,u-v$ 都为原普通单位。
- [首均值与曲率共同零面排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-joint-first-mean-and-curvature-zero-ordinary-exclusion.md)，blob **8a9c6343c202399aaa9ced157dbe74827ca84d4a**。
- [曲率零上的中点头排除、交差理想及首Gram行](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-curvature-zero-midpoint-mean-head-exclusion-cross-ideal-and-first-Gram-row.md)，blob **71cc4f1646cbe11362ee788d0e79c35b0b72230c**，以下称p零稿。
- [真实曲率全射影公式及三jet共同覆盖](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**，只用其§2及§4.1不依赖单基边零的实际几何公式。
- [固定原核与长度三曲线jet](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob **303ee02c675847995792a0c174d2312b88bd181c**。

本文精确取
$$
p=0,\qquad q\ \text{可逆}.
\tag{2}
$$
它是原曲率零面中的命名开图；不将 $q$ 或下文的交差迁为全图单位。
先以整个Gram的旧单位倍数 $u^{-1}$ 规范 $u=1$，写 $v=t$。
同一 $D,d,F$ 随动，原 $P,N$ 来源乘 $u^{-3}$、mean来源乘 $u^{-2}$。
不选 $u$ 的根。

记
$$
m=b+ct,\quad V=m^2-\frac{b+ct^2}{2},\quad
L=2m-t-1,\quad Q=2V+t^2-2mt.
\tag{3}
$$
p零稿已在整个原 $p=0$ 商中付 $m,V,L$；
$t,t-1,\kappa,b,c$ 为上述旧单位。
这些单位来自完整原理想，本文不声称它们只由六条低源付款。

取实际线性坐标
$$
\delta=r-tw,\qquad \eta=\kappa q+c\delta=\nu-mw.
\tag{4}
$$
p零稿的完整恒等式在 $p=0$ 为
$$
V\kappa q-\frac{bc(t-1)L}{2m}\delta
=\frac{P_1}{3}-P_0\left(w+\frac{c\delta}{m}\right).
\tag{5}
$$
因此在(2)的原商中，$\delta$ 有已指定的普通逆来源。
例如令 $K_\delta=bc(t-1)L/(2m)$，
则 $\delta K_\delta/(V\kappa q)$ 与1之差就是(5)右侧的负倍。
后文只在这个已付开图使用 $\delta^{-1}$；也保所有旧单位见证误差。

去重范围是上述六源稿与p零稿全文、当前open的311段，以及限定本仓库
“three-plus-one-plus-one / curvature-zero / nonzero”的检索。
旧的三minor恢复、全射影曲率公式和九条一次$\mathcal D$余式不作为新结果。
新增内容是本命名开图的三低源仿射线、六低源显式三角双向式、
完整 $N_2$ 的一次 $F$ 条件，以及 $P_2$ 的纯权二阶系数。

## 2. 同一真实五行和所有定义

在(2)中，原五行准确为
$$
\begin{aligned}
T_0&=(0;1;t),\\
T_1&=(q\epsilon^2;w;r),\\
T_2&=(q\epsilon+s\epsilon^2;h;j),\\
T_B&=(1+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(t+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{6}
$$
对 $X=(X_0,X_1,X_2;Y_B;Y_C)$，
$$
\mathsf DX=aX_0T_0+\kappa(X_0T_2+X_1T_1+X_2T_0)
+bY_BT_B+cY_CT_C.
\tag{7}
$$
其真实mean是
$$
d=(m+\nu\epsilon+d_2\epsilon^2;B;C),\quad F=\tau d/2,
$$
$$
\nu=\kappa q+bw+cr,\quad
B=a+\kappa h+c\ell,\quad C=at+\kappa j+b\ell,
$$
$$
d_2=\kappa s+bh+cj,\qquad 2F=am+\kappa d_2+bB+cC.
\tag{8}
$$
原三次、二次和mean向量定义全部保留：
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((d-F1)X^2)-\tau X\,\tau(dX)
+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
B_N(X,Y)=\tau((d-F1)XY)-\tau X\,\tau(dY)-\tau Y\,\tau(dX)
+2F\tau X\,\tau Y+\frac12\tau(X\mathsf DY),
\tag{9}
$$
$$
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\qquad E=e-2\mathsf Dd-2d^2+4Fd.
\tag{10}
$$
十五源仍是
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{11}
$$
特别
$$
P_2=DP(T_0)[T_2]+\tfrac12D^2P(T_0)[T_1,T_1],
\qquad N_2=B_N(T_0,T_2)+N(T_1).
\tag{12}
$$
没有删去任何一项。

## 3. 三条原低源给出完整仿射线

定义纯权常数及仿射参数
$$
B_\bullet=\frac{Vt(1-2c)}{bL},\qquad
C_\bullet=\frac{V(1-2b)}{ctL},\qquad
\ell_\bullet=-\frac{2\{V+(t-m)C_\bullet\}}b,
$$
$$
Y=1-\frac{mF}{V},\qquad
B_*=F+B_\bullet Y,\quad C_*=F+C_\bullet Y,\quad
\ell_*=\ell_\bullet Y.
\tag{13}
$$
这些分母全部已经列入(3)的单位。
$Y,B_\bullet,C_\bullet,\ell_\bullet$ 都不设为单位。

设
$$
g=(t-m)C-Ft+V+\frac b2\ell.
\tag{14}
$$
从原(9)直接得到
$$
B_N(T_0,\epsilon^2)=\frac{\kappa E_0}{2},
\qquad B_N(T_0,e_C)=cg+\frac{cE_0}{2}.
\tag{15}
$$
用实际 $T_1=wT_0+\delta e_C+q\epsilon^2$，不是作新的物理列选择，遂有
$$
\boxed{c\delta g=N_1-2wN_0-\frac{\eta E_0}{2}.}
\tag{16}
$$
这保了原 $bc\ell/2$ 交项和 $\eta E_0/2$，没有用错误的裸odd式。

记实际差
$$
\Delta_C=C-C_*,\quad \Delta_B=B-B_*,\quad
\Delta_\ell=\ell-\ell_*.
$$
完整线性消元给
$$
\boxed{
ctL\,\Delta_C=2N_0-2ctg+\frac{1-2m}{2}E_0,}
$$
$$
\boxed{
b\Delta_B=-\frac{E_0}{2}-ct\Delta_C,\qquad
b\Delta_\ell=2g-2(t-m)\Delta_C.}
\tag{17}
$$
为核对每个系数，使用的两原式是
$$
E_0=b+ct^2-2bB-2ctC-2m^2+4Fm,
$$
$$
2N_0=b(1-2m)B+ct(t-2m)C+2FV+bct\ell.
\tag{18}
$$
以(14)代入(18)第二式，再以第一式消 $bB$，
$C$ 的头准确为 $ctL$。
纯常数部分为 $V(1-2b)$，$F$ 系数为
$m(2m-1)-ct(t+1)$；
它们恰给(13)中的 $C_*$，因为
$$
C_*-F=\frac{1-2b}{ctL}(V-mF).
\tag{19}
$$
再回第一式及(14)，就是其余两式(17)。

反向并不依赖方程数：
$$
E_0=-2b\Delta_B-2ct\Delta_C,\qquad
g=(t-m)\Delta_C+\frac b2\Delta_\ell,
$$
$$
2N_0=ctL\Delta_C+2ctg-\frac{1-2m}{2}E_0,
$$
$$
N_1=c\delta g+2wN_0+\frac{\eta E_0}{2}.
\tag{20}
$$
故在明确的单位环中有普通理想等式
$$
\boxed{(E_0,N_0,N_1)=(\Delta_B,\Delta_C,\Delta_\ell).}
\tag{21}
$$
(17)–(20)没有用 $P_0=0$，只用了实际 $p=0$ 及(3)的定义。

## 4. 另外两原odd行的完整恢复

设纯权量
$$
q_*=-\frac{cQ}{2V},\qquad \alpha=c+q_*,
\qquad A_0=2F-3m,
$$
$$
\beta=\frac{A_0\alpha+c(t-C_*+m)}V.
\tag{22}
$$
$\beta$ 是实际 $F$ 的仿射式，不是新参数。
$P_0$ 的原moment身份是
$$
2P_0=mQ+b(t-1)L,
\tag{23}
$$
所以
$$
q_*=\frac{bc(t-1)L}{2mV}-\frac{cP_0}{mV}.
\tag{24}
$$
这说明 $q_*$ 在 $P_0$ 商中由同一旧单位给逆；并不把其未商值裸当单位。

定义两实际恢复差
$$
\varepsilon_q=\kappa q-q_*\delta,\qquad
\varepsilon_w=w-\beta\delta.
$$
由完整原 $P_1,E_1$ 得到
$$
\boxed{
\varepsilon_q=\frac{P_1}{3V}-\frac{P_0w}{V},}
$$
$$
\boxed{
\varepsilon_w=
\frac{A_0\varepsilon_q-c\delta\Delta_C-E_1/2+wE_0/2}{V}.}
\tag{25}
$$
第二式可直接按未恢复的实际值检查：
$$
\frac{E_1}{2}-\frac{wE_0}{2}
=A_0\eta-Vw+c(t-C+m)\delta.
\tag{26}
$$
反向为
$$
P_1=3V\varepsilon_q+3P_0w,
$$
$$
E_1=2A_0\varepsilon_q-2c\delta\Delta_C
-2V\varepsilon_w+wE_0.
\tag{27}
$$
将(21)与(25)–(27)合并，六低源准确满足
$$
\boxed{
(P_0,E_0,N_0,N_1,P_1,E_1)=
(P_0,\Delta_B,\Delta_C,\Delta_\ell,\varepsilon_q,\varepsilon_w).}
\tag{28}
$$
本式在(2)对应的已付单位环中成立。
回原未局部化环的全部单位误差见§8；
不声称只靠六低源就可以在原环中支付 $m,V,L,\delta$。

## 5. 恢复后的真实五行及剩余原源

保持 $\delta$ 为真实交差，恢复后
$$
w=\beta\delta,\quad r=(1+t\beta)\delta,\quad
q=q_*\delta/\kappa,\quad
\nu=(\alpha+m\beta)\delta.
\tag{29}
$$
置
$$
H_B=B_*-a-c\ell_*,\quad H_C=C_*-at-b\ell_*,
$$
$$
M_2=2F-am-bB_*-cC_*,\quad S_A=M_2-bH_B-cH_C,
\qquad \mathcal D=\kappa\delta^2.
\tag{30}
$$
于是同一实际五行是
$$
\begin{aligned}
\widehat T_0&=(0;1;t),\\
\widehat T_1&=(q_*\delta\epsilon^2/\kappa;\beta\delta;(1+t\beta)\delta),\\
\widehat T_2&=(q_*\delta\epsilon/\kappa+S_A\epsilon^2/\kappa^2;
H_B/\kappa;H_C/\kappa),\\
\widehat T_B&=(1+\beta\delta\epsilon+H_B\epsilon^2/\kappa;0;\ell_*),\\
\widehat T_C&=(t+(1+t\beta)\delta\epsilon+H_C\epsilon^2/\kappa;\ell_*;0).
\end{aligned}
\tag{31}
$$
仍按(7)形成 $\widehat{\mathsf D}$，不是另挑一个自由 $D$。
它给
$$
\widehat d=(m+(\alpha+m\beta)\delta\epsilon+
M_2\epsilon^2/\kappa;B_*;C_*),\qquad \widehat F=F.
\tag{32}
$$
剩余九源 $P_2,P_B,P_C,N_2,N_B,N_C,E_2,E_B,E_C$
一律用(9)–(12)和(31)–(32)的完整表达式。
这特别保留 $\kappa\widehat T_1^2$、
$\tau(\widehat T_B\widehat{\mathsf D}\widehat T_B)$、
$N(\widehat T_1)$、$\mathsf Dd$ 和所有mean平方项。
旧六源稿§7给这些九源的全展开，本文不删除其中任何一条。

## 6. 完整N2恰给一次F式，头可能为零

在恢复模型中写
$$
U=e_C+\frac{q_*}{\kappa}\epsilon^2,\qquad
\widehat T_1=\delta(\beta T_0+U).
\tag{33}
$$
这是代数内的线性分解，不是物理曲线的更换。
(15)、(21)给
$$
B_N(T_0,e_C)=B_N(T_0,\epsilon^2)=0.
$$
又 $B_N(T_0,T_0)=2N_0=0$，故
$B_N(T_0,e_B)=0$。
直接保留 $d$ 的odd项得到
$$
B_N(T_0,\epsilon)
=\kappa\delta\left\{-V\beta+\frac{ct}{2}-m\alpha\right\}.
\tag{34}
$$
因此(12)的第一项准确为
$$
B_N(T_0,\widehat T_2)
=\delta^2q_*\left\{-V\beta+\frac{ct}{2}-m\alpha\right\}.
\tag{35}
$$
另一方面 $N_0=B_N(T_0,U)=0$，所以
$N(\widehat T_1)=\delta^2N(U)$，其中完整(9)给
$$
N(U)=c(1/2-\alpha)C_*+
F(\alpha^2-c/2)-m\alpha q_*+\frac{ctq_*}{2}.
\tag{36}
$$
这里最后一项来自真实
$\tau(U\mathsf DU)/4=ctq_*/2$，不能略去。

把(35)(36)相加，并使用
$V\beta=A_0\alpha+c(t-C_*+m)$、
$\alpha=c+q_*$，所有 $\beta$ 项正好抵消：
$$
\boxed{
\kappa\widehat N_2=
\mathcal D\left\{c(1/2-c)(C_*-F)+q_*^2(m-F)\right\}.}
\tag{37}
$$
没有先删去 $N(\widehat T_1)$。

记两个纯权量
$$
J=\frac{m(1-2b)(1-2c)}{2tL}+q_*^2,
\qquad
J_0=\frac{V(1-2b)(1-2c)}{2tL}+mq_*^2.
\tag{38}
$$
由(19)，(37)即
$$
\boxed{\kappa\widehat N_2=\mathcal D(J_0-JF).}
\tag{39}
$$
本命名开图的 $\mathcal D=\kappa\delta^2$ 是已付单位，
故完整 $N_2$ 可普通双向换成 $J_0-JF$。
**没有反 $J$ 或 $J_0$。**
特别 $J=0$ 的整个厚面仍保，而不是用一般头非零取消它。
(39)只是原来源的精确一次条件，不给 $F$ 唯一性、有限性或空性。

## 7. 完整P2的二阶项只依纯权

设
$$
d_P=\frac32c(t-m)-3ct\alpha+3m\alpha^2,
$$
$$
A_P(F)=3VM_2+\frac32b(1-2m)H_B+
\frac32ct(t-2m)H_C.
\tag{40}
$$
$A_P(F)$ 为一次 $F$ 多项式，$d_P$ 只依 $b,c,t$。
所有参数都由(3)(13)(22)(30)固定。

由完整三次(9)，有
$$
DP(T_0)[U]=3Vq_*+\frac32cQ=0,
$$
$$
\tfrac12D^2P(T_0)[U,U]=d_P,\qquad
\tfrac12D^2P(T_0)[T_0,T_0]=3P_0.
\tag{41}
$$
齐次性给 $D^2P(T_0)[T_0,U]=2DP(T_0)[U]=0$。
因而(12)的二阶项，连同(33)中的全部 $\beta$，准确为
$$
\tfrac12D^2P(T_0)[\widehat T_1,\widehat T_1]
=\delta^2d_P+3\beta^2\delta^2P_0.
\tag{42}
$$
第一项 $\kappa DP(T_0)[\widehat T_2]=A_P(F)$，
故完整普通身份为
$$
\boxed{
\kappa\widehat P_2-3\mathcal D\beta^2P_0
=A_P(F)+\mathcal Dd_P.}
\tag{43}
$$
它保原 $P_0$ 费用，不是在未商环中声称 $\beta$ 项裸消失。
这里也不反 $d_P$ 或 $A_P$ 的 $F$ 头。

所以新的真实余输入可取
$$
P_0,\quad J_0-JF,\quad A_P(F)+\mathcal Dd_P,
$$
$$
\widehat P_B,\widehat P_C,\widehat N_B,\widehat N_C,
\widehat E_2,\widehat E_B,\widehat E_C,
\tag{44}
$$
并保(28)的五个恢复差以及原完整高系数、位置和essential条件。
(44)没有只挑两个方便的多项式后丢掉七个剩余原源。

## 8. 全部原普通误差及同一尺度返回

先明确从未商 $p$ 到(2)的实际坐标运输。
在旧六源稿的三角坐标
$(p,q,t,w,r,B,C,\ell,F)$ 中，$F$ 始终为真实trace半值；
$h,j,s$ 由原(8)及其含 $p$ 版本恢复。
置 $p_*=0$、保持这些其余坐标时，准确有
$$
m-m_*=\kappa p,\qquad h-h_*=j-j_*=0,\qquad
s-s_*=-2ap/\kappa.
\tag{45}
$$
由(6)未商版
$T_0=(p\epsilon^2;1;t)$、
$T_1=(-2p\epsilon+q\epsilon^2;w;r)$、
$T_2=(p+q\epsilon+s\epsilon^2;h;j)$，
(45)指定每个实际操作数的差。
$d_2-d_{2*}=-ap$，所以 $F$ 不变而 $d,D$ 全随动；
不是冻结 $D$ 的非物理代换。

接下来依次使用(17)中的 $C,B,\ell$ 恢复和(25)中的 $q,w$ 恢复。
线性坐标 $\delta$ 保持，故 $r=tw+\delta$、$\nu=\kappa q+bw+cr$
每步都重新形成；$h,j,s,d,\mathsf D,F$ 仍由当前完整定义形成。
这些五步的实际差及其原来源，已经逐一明确给在(16)(17)(25)，
不需要新的存在性证书。

对每一个(7)–(12)、(13)、(22)、(30)、(38)、(40)中的实际有限表达式，
按当前两操作数作
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
A^n-A_*^n=(A-A_*)\sum_{i=0}^{n-1}A^{n-1-i}A_*^i,
$$
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}.
\tag{46}
$$
这里仅出现已经明列的旧单位及本图的 $q,\delta$；
不出现 $J,d_P,Y,B_\bullet,C_\bullet,\ell_\bullet$ 的逆。
如果当前十五源为 $R^{(j)}=T_jR^{(0)}$，
该步实际差是 $d_jR^{(0)}$，
则用上述全部实际有限表达式的差商列 $Q_j$ 得
$$
R^{(j+1)}=(T_j-Q_jd_j)R^{(0)}.
\tag{47}
$$
(16)(17)(25)具体指定了每个 $d_j$，
(7)–(12)具体指定了所有待运输的原来源，
所以(47)是本篇有限原标签返回，非只引用一个未指定输入的规则。

对于只在原商中付款的单位 $U$，
保完整 $1-Ue_U=E_U\in I+(p)$。
恢复像的逆不免费重假设：
$$
1-U_*e_U=E_U+(U-U_*)e_U.
\tag{48}
$$
积及正整数幂的误差按
$$
1-UV e_Ue_V=(1-Ue_U)+Ue_U(1-Ve_V)
\tag{49}
$$
和有限几何和返回。
$\delta$ 的见证来自(5)，$q_*$ 的见证来自(24)；
因此由(39)除 $\mathcal D$ 时，(48)(49)给出所有额外原来源。
任何只在坐标有理环写下的表达式都可正乘一个实际有限旧单位幂，
再用上述见证返回原普通理想。

最后回未规范 $u$，仍只用原已付 $u$ 幂：
$m=m_{\rm raw}/u$、$t=v/u$、
$V=V_{\rm raw}/u^2$、
$L=(2m_{\rm raw}-u-v)/u$，
$\delta=(ur_{\rm raw}-vw_{\rm raw})/u^2$。
整个Gram的同倍缩放使 $P,N$ 权3、mean权2。
没有另改 $\kappa$、没有选择平方根、也没有更换物理 $K$。

## 9. 本命名开图的实际位置只余2与负6，原高源仍须检验

这里应用已有真实几何公式，不把它单独作为新的纯几何分类。
在有限 $A=\xi$ 图，原参数单位给
$$
p=\sigma\gamma^2\lambda^2 f(\xi),\qquad
q=\sigma\gamma^2\lambda^3[-f'(\xi)/2]-\theta_qp,
$$
$$
f(\xi)=\xi^2(\xi-2)(\xi+6).
\tag{50}
$$
无穷远参数 $\omega$ 的对应曲率为
$$
f_\infty(\omega)=\omega^2(1-2\omega)(1+6\omega),
\qquad -f_\infty'(\omega)/2=-\omega(1+6\omega-24\omega^2).
\tag{51}
$$
在 $p=0,q$ 可逆商中，(51)实际给 $\omega$ 的逆来源，
所以无穷远图转入有限图；没有把双厚度按约化点丢掉。
有限图 $-f'/2=-2\xi(\xi^2+3\xi-6)$ 又实际付 $\xi$，
由(50)得到
$$
(\xi-2)(\xi+6)=0.
\tag{52}
$$
两个因子相差8，故普通CRT的两个幂等元可取
$(\xi+6)/8$ 与 $(2-\xi)/8$。
其平方差及乘积都是(52)的明确 $1/64$ 倍，
没有新增位置头或根选择。
两面中的裸 $q_{\rm b}$ 分别为 $-16$ 与 $144$，与原 $q$ 的已付性质一致。

这只把当前 $p=0,q$ 开图的真实三重点位置固定到两类。
两simple位置、所有germ/尺度及(44)的七条剩余行、
全部原高阶 $P,N$/mean 和真实 $K$ 相容条件仍在。
本文既不证明两类为空，也不把(44)的一次头当作已付逆。

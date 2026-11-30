# R150：311相等基边整面中零首均值头的普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-30（UTC）。  
**纯证明；零数学程序、零导入、零AST、零pilot。**

本篇只在原 rank H5、全单位支撑 $3A+B+C$ 的准确整面 $u=v$ 工作。
已经刊出的整个 $u=v=0$ 排除在这里支付共同边；随后用完整原
$P_0,N_0,P_1,E_0,E_1,E_2$，排除该面内的整个零首均值头。
不使用4134单边零图的计算闭合；共同边付款所用旧证书仅为4117双零面。
也不把单边图的 $p,w,m,F$ 等条件单位迁到这里。

设原首行均值为
$$
m_{\rm raw}=\kappa p+bu+cv.
$$
新结论准确是
$$
\boxed{1\in(I_{311},u-v,m_{\rm raw}).}
\tag{1}
$$
因此在整个 $u=v$ 原商中，$m_{\rm raw}$ 为普通单位。
进一步 $b+c$ 及 $3m_{\rm raw}-v$ 也是该整面上的单位。
本篇没有排空整个 $u=v$，没有给这些量的一般311单位。

## 1. 已有来源与去重范围

使用以下已经完整刊出的原来源：

1. [原十五源和完整Frobenius矩阵](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，
   blob **e75f291baea3e8b5fa317966a8672289845d81d4**，
   尤其(3)–(10)、(16)–(18)、完整odd行(23)。
2. [整个双基边零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，
   blob **ac18a09944ce377b2019d92b484e5db966293bff**。
   这里只使用准确的 $(I_{311},u,v)=(1)$。
3. [单基边曲率零面原证明](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，
   blob **f7283f7f35985b62532ef9126d1a6f0af9806025**。
   这里只引用其§2(8)的未取 $p,u$ 商三角jet身份，
   以及§4.1(16)–(17)对整个实际射影三jet所给
   $(p,q,s)=(1)$；不使用该文的 $u=0$ 条件曲率结论或任何 $w$ 付款。

去重已经定向查看本题results/notes中
“three-plus-one-plus-one equal-base”与“three-plus-one-plus-one u=v”
的来源及上述原字典范围。
相等基边旧命中为不同 rank H4 的unit211，或rank-one
mean-divisor分类；本题当前311命中为 $u=v=0$ 和单边零诸稿。
未把这些不同原图的结论转为本篇新结论。
本篇新增的是等非零基边上的 $m_{\rm raw}=0$ 整厚面排除，
不是重新证明旧全射影三jet理想。

## 2. 共同基边的原逆及完整尺度

由第2来源存在原ordinary身份
$$
1=J+A u+Bv,\qquad J\in I_{311}.
$$
字面改写
$$
1=J+A(u-v)+(A+B)v
\tag{2}
$$
支付整个 $(I_{311},u-v)$ 商中 $v$ 的逆。
这一步包括nil，不只是说共同边在约化点非零。

以这个旧原单位将Gram整体正乘 $v^{-1}$。
以下规范记 $u=v=1$，并把 $m=m_{\rm raw}/v$ 仍写为m。
trace和原局部参数不变；原算子及均值相应按真实定义运输：
$$
G_{\rm new}=v^{-1}G_{\rm raw},\quad
D_{\rm new}=v^{-1}D_{\rm raw},\quad
d_{\rm new}=v^{-1}d_{\rm raw},\quad
F_{\rm new}=v^{-1}F_{\rm raw}.
$$
每条P/N原值乘 $v^{-3}$，每条mean原值乘 $v^{-2}$。
同一个实际K只是用这个单位倍数表达，没有选 $\sqrt v$、
没有自由改变物理曲线或三个支撑点。
$m=0$ 与 $m_{\rm raw}=0$ 在此旧单位图上完全等价。

规范有限代数和trace仍为
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R\times\mathscr R,
\qquad
\tau Z=aZ_0+\kappa Z_2+bZ_B+cZ_C,
$$
$$
a+b+c=1,\qquad \kappa,b,c\in\mathscr R^\times.
\tag{3}
$$
$a$ 不反演。两个simple点始终是真正不同的B、C，
不合并为一个双点。

## 3. 原完整低式在共同边图上的准确形式

记
$$
n=b+c,\quad z=\kappa p=m-n,\quad
M=bB_0+cC_0,\quad
\mathcal V=m^2-n/2.
$$
真实五行是
$$
\begin{aligned}
T_0&=(p\epsilon^2;1;1),\\
T_1&=(-2p\epsilon+q\epsilon^2;w;r),\\
T_2&=(p+q\epsilon+s\epsilon^2;h;j),\\
T_B&=(1+w\epsilon+h\epsilon^2;0;\ell),\\
T_C&=(1+r\epsilon+j\epsilon^2;\ell;0).
\end{aligned}
\tag{4}
$$
完整trace均值按原定义满足
$$
\begin{aligned}
B_0&=a+\kappa h+c\ell,&
C_0&=a+\kappa j+b\ell,\\
\nu&=\kappa q+bw+cr,&
d_2&=ap+\kappa s+bh+cj,\\
2F&=am+\kappa d_2+M.
\end{aligned}
\tag{5}
$$

由原一般三条偶源及原第一Pjet直接得到
$$
P_0=m^3-\frac{3m-1}{2}n,
\tag{6}
$$
$$
E_0=n+2mn-4m^2-2M+4mF,
\tag{7}
$$
$$
N_0=\frac{1-2m}{2}M+(F-z)\mathcal V+\frac12bc\ell,
\tag{8}
$$
$$
\frac23P_1=2\mathcal V\nu+(1-2m)(bw+cr).
\tag{9}
$$
这些式全部是实际 $T_0,T_1,D$ 上的同源原式。
特别(8)保留两个simple点的 $bc\ell/2$ 项；
(9)保原 $-2p\epsilon$ 行，不将T1擅自变成二阶nil行。

## 4. m=0内的完整三角原恢复

现在只为证明(1)，在准确商 $m=0$ 工作。
由(6)先给
$$
n=2P_0,\qquad p=-n/\kappa,\qquad
c+b=n,\qquad a-1=-n.
\tag{10}
$$
因此可依原ordinary来源取 $n=p=0,c=-b,a=1$；
所有替换差都已显示，未反m、n或任何新头。

在这个前一步商内，
$$
E_0=-2M,\qquad
2N_0+\frac12E_0=bc\ell,\qquad M=b(B_0-C_0).
\tag{11}
$$
由于旧b、c皆单位，得到完整原差
$$
C_0-B_0=\frac{E_0}{2b},\qquad
\ell=\frac{2N_0+E_0/2}{bc}.
\tag{12}
$$
再由(5)保
$$
j-h=\frac{(C_0-B_0)-(b-c)\ell}{\kappa}.
\tag{13}
$$

在 $n=p=0$ 的同一前置商内，(9)是
$$
\frac23P_1=b(w-r).
$$
所以
$$
r-w=-\frac{2P_1}{3b},\qquad
\nu-\kappa q=b(w-r)=\frac23P_1.
\tag{14}
$$
最后
$$
d_2-\kappa s=b(h-j),\qquad
F-\frac{\kappa^2s}{2}
=\frac{\kappa b(h-j)+M}{2}.
\tag{15}
$$
(10)–(15)仅用原 $P_0,E_0,N_0,P_1$、
旧 $\kappa,b,c$ 和真实定义。
它们没有使用任何单边零图的条件付款。

先用旧 $\kappa$ 取 $m$ 代 $p$ 的可逆原坐标，
$p=(m-b-c)/\kappa$。在 $m=0$ 内，令 $\sigma$ 的真正独立替换顺序为
$c\mapsto-b$、$\ell\mapsto0$、$j\mapsto h$、$r\mapsto w$。
n、p、a、B0、C0、ν、d2、F始终按其真实定义随动，
不把这些相关量另当独立变量同时替换。
q、s、h、w与原物理位置均不替换。
因此在商中
$$
c=-b,\ a=1,\ p=\ell=0,\quad
r=w,\ j=h,\quad
B_0=C_0=H:=1+\kappa h,
$$
$$
\nu=\kappa q,\quad d_2=\kappa s,\quad F=\kappa^2s/2.
\tag{16}
$$
这里两个真实B/C行相同只是此特殊商的结果；
没有据此删除任何原物理列或改变rank假设。

## 5. 两条完整mean准确给(q,s)的三次nil理想

在(16)下，完整原算子矩阵为
$$
D_\sigma=
\begin{pmatrix}
0&0&0&b&-b\\
\kappa q&0&0&bw&-bw\\
\kappa s&\kappa q&0&bh&-bh\\
H&\kappa w&\kappa&0&0\\
H&\kappa w&\kappa&0&0
\end{pmatrix}.
\tag{17}
$$
不是只使用其五个活动pairings来猜非退化结论。

完整行平方、均值、算子作用和平方依次是
$$
e_\sigma=(0;\ 1+2\kappa h+\kappa w^2;\
                 1+2\kappa h+\kappa w^2),
$$
$$
d_\sigma=(\kappa q\epsilon+\kappa s\epsilon^2;\ H;\ H),
\qquad F_\sigma=\kappa^2s/2,
$$
$$
D_\sigma d_\sigma
=(\kappa^2q^2\epsilon^2;\
  \kappa^2(wq+s);\
  \kappa^2(wq+s)),
$$
$$
d_\sigma^2=(\kappa^2q^2\epsilon^2;\ H^2;\ H^2).
\tag{18}
$$
第一式的local整块是0；没有丢掉任何ε或ε²项。

由全mean $E=e-2Dd-2d^2+4Fd$，
$$
\boxed{
\sigma E_1=2\kappa^3sq,\qquad
\sigma E_2=2\kappa^2(\kappa s^2-2q^2).}
\tag{19}
$$
另外E0为0，两simple mean同为
$$
1+2\kappa h+\kappa w^2-2\kappa^2(wq+s)
-2H^2+2\kappa^2sH.
$$
它们继续作为原来源保留，证明(1)无需把其值假定为新的单位。

令
$$
A_1=\frac{\sigma E_1}{2\kappa^3}=sq,\qquad
A_2=\frac{\sigma E_2}{2\kappa^2}=\kappa s^2-2q^2.
$$
字面普通身份
$$
q^3=\frac{\kappa sA_1-qA_2}{2},\qquad
s^3=\frac{sA_2+2qA_1}{\kappa}
\tag{20}
$$
以及 $q^2s=qA_1,\ qs^2=sA_1$ 给
$$
\boxed{(q,s)^3\subset(\sigma E_1,\sigma E_2).}
\tag{21}
$$
这保留全部nil；没有从 $sq=0$ 选择q或s的一个分支。

## 6. 旧真实全射影三jet理想的准确适用范围

这里需用的旧几何来源正是f728的§2(8)与§4.1(16)–(17)，
不是其在 $u=0,p=0$ 后支付w的条件结论。

在有限A图，真实germ
$$
X_A(\epsilon)=
(\gamma+\gamma_1\epsilon+\gamma_2\epsilon^2+\cdots)
V(\alpha+\lambda\epsilon+\mu\epsilon^2+\cdots)
$$
保 $\gamma,\lambda$ 及原统一尺度 $\sigma_0$ 为旧单位。
其未取 $p,u$ 商的三角式为
$$
\begin{aligned}
p&=\sigma_0\gamma^2\lambda^2 f(\alpha),\\
q&=\sigma_0\gamma^2\lambda^3q_{\rm b}(\alpha)-\theta_qp,\\
s&=\sigma_0\gamma^2\lambda^4s_{\rm b}(\alpha)
+2\beta_Aq+\theta_sp,
\end{aligned}
\tag{22}
$$
其中
$$
f=\alpha^2(\alpha-2)(\alpha+6),\quad
q_{\rm b}=-f'/2,\quad
s_{\rm b}=54-24\alpha-12\alpha^2.
$$
旧完整整数身份为
$$
864=16s_{\rm b}
+(\alpha+2)(16-14\alpha-3\alpha^2)q_{\rm b}
-2(\alpha+2)(3\alpha+11)f.
\tag{23}
$$
所以(22)仅以旧单位逆给 $(p,q,s)=(1)$。

在无穷远图，旧原第二jet自配对为 $K(e_3,e_3)=-8$。
连同有限图(23)，旧文已按完整射影图及有限幂提升拼成同一
原ordinary理想身份
$$
\boxed{1=A_p p+A_q q+A_s s.}
\tag{24}
$$
(22)的三行没有 $u=0$、$v=0$ 或权n的假设，
故(24)准确可用于当前等非零基边面。
局部参数为Frobenius所选的三角调整也已由(22)保留。

## 7. 普通单位终端与未取商误差

设 $J=(I_{311},u-v,m_{\rm raw})$。
(10)–(15)使所有σ替换差进入J，
且旧单位的逆可由已刊原证书在J商中替代。

对任一实际原表达式U，固定逐坐标定义
$$
\mathcal E_\sigma(U)=U-\sigma U
$$
并用有限恒等式
$$
X^k-Y^k=(X-Y)\sum_{j=0}^{k-1}X^{k-1-j}Y^j,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}
\tag{25}
$$
记录完整原乘子。
这些恢复差的逆仅为原v、κ、b、c及其替换后的−b等旧单位。
整个D、trace、d、F随实际替换，故(19)未取商的版本准确是
$$
E_1-\mathcal E_\sigma(E_1)=2\kappa^3sq,\qquad
E_2-\mathcal E_\sigma(E_2)=2\kappa^2(\kappa s^2-2q^2).
\tag{26}
$$
误差由(10)–(15)、原u−v与m的有限差返回，
不能仅将两条专门化式当作原式。

因此(20)–(21)实际给 $(q,s)^3\subset J$，同时p已在J。
令 $X=A_q q+A_s s$。由(24)有 $1-X=A_p p\in J$。
于是
$$
1=(1-X)(1+X+X^2)+X^3.
\tag{27}
$$
其中完整立方
$$
X^3=A_q^3q^3+3A_q^2A_sq^2s+
3A_qA_s^2qs^2+A_s^3s^3
$$
逐项由(20)–(21)进入J。
这给(1)的完整ordinary终端，不取约化商、不选择零分支。

最后以第2节的真实v尺度返回所有P/N/mean原值，
把v逆替换为(2)的原ordinary逆。
m的变化 $m_{\rm raw}=vm$ 同样只用已付款v。
因此(1)是在未规范原图上的身份，而不只是在某个自由Gram模型中成立。

## 8. 后继单位与仍然保留的整面

一般原变量上有字面
$$
\begin{aligned}
2m_{\rm raw}^3={}&2P_0+
v^2(3m_{\rm raw}-v)(b+c)\\
&-b(u-v)\bigl[u^2+uv+v^2-3m_{\rm raw}(u+v)\bigr].
\end{aligned}
\tag{28}
$$
这是从完整原P0的两simple值展开，未取等边商的误差也显示。

在 $(I_{311},u-v)$ 商中，(1)支付 $m_{\rm raw}$，
(2)支付v，所以(28)支付两个因子
$$
\boxed{b+c,\qquad 3m_{\rm raw}-v.}
\tag{29}
$$
规范v=1后相应为n和 $g=3m-1$。
不倒 $2m-1$、$m-1$、p、F、w、r、ell或B0−C0，
这些余头仍需真实原来源。

本篇只是为一般311的等基边整面增加准确原单位与低源入口。
整个 $u=v$ 的其余mean/P/N、高系数和实际K位置条件仍保留；
一般311及普通ISP未完成。
本纯证明未改变4134既登记来源、支持或目标，亦未增加数学调用。

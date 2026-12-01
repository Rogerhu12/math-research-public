# R150：一般311零首均值平方零面真实B梯度头的整面普通排除

日期：2026-12-01（UTC）。会话 Astra-ISP-8542378f-20261127。  
作者：stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。

本篇是完整原恒等式和纸面普通理想证明。
数学程序、import、AST、pilot、FIRST及旧目标重放均为0。
末尾常数证书由固定六行十二列矩阵及其伴随定义；不调用数值行列式、因式或字段计算。
模7表只证明这个明确有理常数矩阵行满秩，不替代原环证书。

## 1. 原范围、旧来源和新增结论

$I$ 是 essential-four、rank $H_5$、实际支撑 $3A+B+C$ 的完整普通理想。
固定 $K$、三jet、两个simple点、trace、germ、全部尺度、十五低源、其余高源及rank条件均保留。

本篇的原来源为：

- 原十五源与Frobenius环境：**e75f291baea3e8b5fa317966a8672289845d81d4**。
- 一般不等非零基边的实际恢复：**1a017ad5a62b261bcbdd01492a5f1ed74cc11035**。
- 零首均值完整恢复及真首一nu三次：**994263f4d08b47b2a48acc3e1e13472f66a1d5e1**。
- 三even源的必要两参数曲线：**445b7c41bb3f334603234c3c7ffae0ff5ffd5885**，第4182条。
- $X=0$ 四个真实最高头、首一y三次和二十列pure-t普通来源：
  **de31d3dbd7bed98085edb8e23c46de5a0e5333cb**。
- 共同 $(m_{\rm raw},p_{\rm raw})$ 面普通排除：
  **8a9c6343c202399aaa9ced157dbe74827ca84d4a**。

本篇不重做前述两个必要行列式，也不使用其未知因子。
新输入是实际 $N_2,E_2,bE_B+cE_C,bP_B+cP_C$ 在一条真实梯度头零面上的完整相容。

令
$$
J_m=I+(m_{\rm raw}).
$$
只把同一原Gram整体除以旧单位u，写 $u=1,v=t$。
trace权 $(a,0,\kappa;b;c)$ 不变。
本面已普通支付
$$
\kappa,\ c,\ t,\ s=t-1,\ h=t+1,\ z=\kappa p,\ V.
\tag{1}
$$
其中p的付款只来自共同 $(m_{\rm raw},p_{\rm raw})$ 普通证书。
不迁移旧单边或等边的其它条件单位。

置
$$
X=\kappa\nu^2,\qquad J_X=J_m+(X).
\tag{2}
$$
这里保整个 $\nu^2=0$ 厚面，绝不把它改成 $\nu=0$ 普通商。

在第2节精确恢复像中定义
$$
k_B=y-F+V+\frac z2+\frac{ct\ell}{2}.
\tag{3}
$$
本篇证明
$$
\boxed{1\in J_X+(k_B).}
\tag{4}
$$
所以(3)在整个 $m_{\rm raw}=0,X=0$ 原商中有普通逆。
这不支付一般 $X\ne0$ 的同名头，也不排空整个 $X=0$ 或一般311图。

## 2. 完整五步恢复，保F和nu为原变量

沿994263的前五步，保F不先作P2恢复。
准确像为
$$
b=-ct^3,\quad a=1+c(t^3-1),\quad
z=ctsh,\quad V=\frac{ct^2s}{2},\quad y=B,
$$
$$
C=t^2y-\frac{ts}{2},\qquad
\ell=\frac{s}{ct^2}(F-z+ty-t/2).
\tag{5}
$$
置
$$
M=by+cC,\quad M_2=2F-M,\quad
H_B=y-a-c\ell,\quad H_C=C-at-b\ell,
$$
$$
S_A=M_2-az-bH_B-cH_C.
\tag{6}
$$
这些始终来自同一实际 $D,d,F,\tau$，而不是自由替代矩阵。

原odd恢复为
$$
w=\omega\nu,\quad r_{\rm G}=(t\omega-s)\nu,\quad
q=\frac{1-b\omega-c(t\omega-s)}{\kappa}\nu,
$$
$$
\omega=\frac{2F+3z/2+2Vy}{V}.
\tag{7}
$$
原 $T_1$ 的曲率项 $-2p\epsilon$ 完整保留。
在 $X=0$ 中，(7)产生的二次odd项是X的普通倍数；
$\nu$ 本身仍可非零幂零。

原P2一次身份为
$$
\kappa P_2=\frac{3zh}{2}(F-F_0)+\frac{3z}{2}X,
$$
$$
F_0=
\frac{t(t^2+t+1)+\alpha(2t^3+2t^2+t+2)
-2t(t^2+t+1+\alpha t)y}{2h^2},
\qquad \alpha=cts.
\tag{8}
$$
(8)的真平方系数为 $3z/2$；不采用已撤回的旧错误三次头。

以下所有表先在(5)–(7)、$X=0$ 的准确像中书写。
第10节逐步将其回到未恢复原环，保全部低源、X、m及逆元费用。

## 3. 真N2与梯度头：两次旧单位恢复

定义
$$
T=H_B-H_C/t-zs/t.
$$
完整 $N(T_1)+B_N(T_0,T_2)$ 在(5)–(7)、$X=0$ 中给
$$
\boxed{
\kappa N_2=-2z^2(F+z)-\frac{zV}{2}+b k_BT.}
\tag{9}
$$
一个不省曲率项的直接来源是
$$
\begin{aligned}
\kappa N_2={}&-(3F+2z)z^2
+b(y-F)H_B+ct(C-F)H_C+VM_2\\
&-V(az+S_A)+\frac{z^3}{2}
+z(bH_B+ctH_C)+\frac{bc\ell}{2}(tH_B+H_C).
\end{aligned}
\tag{10}
$$
用(5)–(6)收项正得(9)。
两式中的 $S_A$ 均为实际 $\kappa^2s_A$，不是忽略原二jet后的新量。

(3)还有真实梯度解释。
未先取E0商时，完整原极式给
$$
D N(T_0)[e_B]=b k_B+\frac b2E_0.
\tag{11}
$$
所以本篇支付的是实际B方向N梯度的头，而不是任意选择的系数。

令
$$
F_*=-z-\frac{V}{4z}=-z-\frac{t}{8h}.
$$
由(9)得到字面差
$$
F-F_*=\frac{b k_BT-\kappa N_2}{2z^2}.
\tag{12}
$$
分母只用(1)，没有反F或T。

由(3)、(5)字面有
$$
2t k_B=th\,y-hF+z+2tV-ts/2.
$$
故置
$$
y_*=-\frac{\alpha(2t^2+3t+2)}{th}
+\frac{4t-5}{8h},
$$
便有
$$
y-y_*=\frac{2t k_B+h(F-F_*)}{th}.
\tag{13}
$$
(12)–(13)是连续的普通恢复。
后一步使用前一步的当前像；未恢复的差全部保留。
没有选择任何根，也不反 $\alpha$ 以外的新未知参数。

## 4. 同一实际两mean的完整三次表

为避免与原算子D混用，以下用小写d记纯参数
$$
r=t+t^{-1},\qquad d=2r+3.
\tag{14}
$$
$d$ 此时尚未付款。
$\alpha=cts$ 已是旧单位，但下面多项式表不需要反它。

在(12)–(13)的准确像中，P2给
$$
Q(d,\alpha)=8d\alpha^2+(8d^2-6d+3)\alpha+5d-4.
\tag{15}
$$
其准确原比例是
$$
Q=\frac{8h^3}{t^2}(F_0-F_*)
=-\frac{16h^2}{3zt^2}\,\kappa P_2.
\tag{16}
$$
P2前的X费用由(8)保留；(16)只在本篇 $X=0$ 的恢复像中使用。

置 $E_w=bE_B+cE_C$，定义
$$
E=\frac{32h^2}{t^2}\,\kappa E_2,\qquad
H=\frac{32h^2}{t^2}\,E_w.
\tag{17}
$$
完整展开为
$$
\begin{aligned}
E={}&-64d(d^2-3d-3)\alpha^3\\
&+8(-2d^2+59d+39)\alpha^2+(96-21d)\alpha+4,
\end{aligned}
\tag{18}
$$
$$
\begin{aligned}
H={}&64d(d^2-5d-3)\alpha^3\\
&+(-128d^3+784d^2+136d-56)\alpha^2\\
&+(-160d^2+1029d+270)\alpha+350-50d.
\end{aligned}
\tag{19}
$$

下面把(18)–(19)的原mean来源逐项固定。
令 $T_2=by^2+cC^2$；注意它是标量短记，不是原Gram第二jet。
未取E0商时，在m0、odd平方项已归X后有
$$
bH_B+ctH_C=(2a-1)V-bc\,h\ell-E_0/2,
$$
$$
zM_2+byH_B+cCH_C=zM_2+T_2+aV-bc\ell(y+C)+aE_0/2.
$$
因此两完整mean为
$$
\begin{aligned}
\kappa E_2={}&6z^2+2(a-1)V-2T_2
+(4F-2z)M_2\\
&+2bc\ell(y+C-h)-(1+a)E_0,
\end{aligned}
\tag{20}
$$
$$
\begin{aligned}
E_w/2={}&(a-1)V+2zF-zM-T_2+2FM\\
&+bc\{\ell^2-(y+C+h)\ell\}-E_0/2.
\end{aligned}
\tag{21}
$$
(20)中的 $6z^2$ 包含 $2\kappa T_0T_2+\kappa T_1^2$ 的全部曲率贡献。

给出可逐项复核的同参数表。
对F、z、M、ell及y+C分别乘h/t；对V和T2分别乘h²/t²，记上标hat。
在(12)–(13)像中，
$$
\begin{aligned}
\widehat F&=-\alpha(r+2)-1/8,&
\widehat z&=\alpha(r+2),&
\widehat V&=\alpha(r+2)/2,\\
\widehat M&=\alpha^2d-\alpha(4r-1)/8,\\
\widehat T_2&=\alpha^3d^2+9\alpha^2d/4+\alpha(49-16r)/64,\\
\widehat\ell&=-(r-2)(4r+7+5/(4\alpha)),\\
\widehat{y+C}&=1-r(5+8\alpha d)/8,\\
a&=1+\alpha(r+1),&
bc&=-\alpha^2/(r-2).
\end{aligned}
\tag{22}
$$
这里 $r-2=s^2/t$ 为旧单位。
把(22)直接代入(20)–(21)，再取E0准确像，即得(18)–(19)。
表中 $1/\alpha$ 与 $1/(r-2)$ 相乘后消去，最终(18)–(19)是整多项式。
没有把某次特化的度数搬回一般参数。

## 5. d的完整普通付款和两条线性alpha来源

在d0有
$$
Q_0=3\alpha-4,\qquad E_0^{\rm pol}=312\alpha^2+96\alpha+4,
$$
且字面
$$
3E_0^{\rm pol}-(312\alpha+512)Q_0=2060.
$$
定义整多项式差商
$$
Q_d=(Q-Q_0)/d,\qquad E_d=(E-E_0^{\rm pol})/d.
$$
于是未取d商的完整身份是
$$
\boxed{
2060=3E-(312\alpha+512)Q
-d\{3E_d-(312\alpha+512)Q_d\}.}
\tag{23}
$$
这只在当前 $J_X+(k_B)$ 中支付d。
不从它迁出一般d单位；也不只检查d0的约化点。

置
$$
B_d=8d^2-6d+3,\quad C_d=5d-4,\quad
A_h=42d^2+41d+16,
$$
$$
E_4=8d^4-30d^3-5d^2+68d+30.
$$
从完整Q、E、H定义
$$
Q_h=(H+E+16d\alpha Q)/2,\qquad
Q_E=E+8(d^2-3d-3)\alpha Q.
$$
字面有
$$
Q_h=8A_h\alpha^2+(-40d^2+472d+183)\alpha+177-25d,
$$
$$
Q_E=8E_4\alpha^2+(40d^3-152d^2-45d+192)\alpha+4.
\tag{24}
$$
只用正乘，消去二次得到
$$
L_h=dQ_h-A_hQ=\mathfrak l\alpha+\mathfrak m,
\qquad
L_E=dQ_E-E_4Q=\mathfrak e\alpha+\mathfrak n,
\tag{25}
$$
其中全部四个实际系数为
$$
\begin{aligned}
\mathfrak l={}&-336d^4-116d^3+464d^2+156d-48,\\
\mathfrak m={}&-210d^3-62d^2+261d+64,\\
\mathfrak e={}&-64d^6+288d^5-124d^4-636d^3+138d^2+168d-90,\\
\mathfrak n={}&-40d^5+182d^4-95d^3-360d^2+126d+120.
\end{aligned}
\tag{26}
$$
本篇从不反 $\mathfrak l$ 或 $\mathfrak e$；其零面和共同零面都保留。

## 6. 两条pure-d普通来源，不反线性头

定义
$$
C_6=\frac{\mathfrak l\mathfrak n-\mathfrak e\mathfrak m}{d},
$$
$$
R_8=\frac{8d\mathfrak m^2-B_d\mathfrak m\mathfrak l+C_d\mathfrak l^2}{d}.
\tag{27}
$$
两个分子的常数项都严格为0，故它们是 $\mathbb Z[d]$ 多项式。
有 $\deg R_8\le8$。
第一个分子的d9、d8系数分别同为13440和−56512而抵消；
d7两项是−7752与−8520。
因此
$$
\deg C_6=6,\qquad {\rm lc}(C_6)=768.
\tag{28}
$$
768是非零有理常数，不是未知参数头。

(27)的完整来源为
$$
dC_6=\mathfrak l L_E-\mathfrak e L_h,
$$
$$
dR_8=\mathfrak l^2Q-
L_h\{8d(\mathfrak l\alpha-\mathfrak m)+B_d\mathfrak l\}.
\tag{29}
$$
结合(23)，C6、R8都普通返回Q、E、H。
这一步没有用 $\alpha=-\mathfrak m/\mathfrak l$，也没有选择线性头非零图。

## 7. 真weighted-P来源及无逆投影

令
$$
L=5+8\alpha d,\qquad
q=4\alpha(4r+7)+5,\qquad
S=1-rL/8.
$$
定义以下完整标量多项式：
$$
M_{02}^\wedge=-\alpha(r+2)(\alpha d+9/8),
$$
$$
U_{22}^\wedge=\alpha(r+2)(L^2-16)/64,
$$
$$
T_3^\wedge=-\frac{\alpha(L+4)}{512}
\{(r+1)(L^2+16)-4(r+4)L\}.
$$
这里三个hat分别是
$$
\frac{h^3}{t^3}(by+ct^2C),\qquad
\frac{h^3}{t^3}(by^2+ctC^2),\qquad
\frac{h^3}{t^3}(by^3+cC^3)
$$
在(12)–(13)的准确像，不能与(22)中的 $\widehat M,\widehat T_2$ 混淆。

置
$$
\begin{aligned}
W(r,\alpha)={}&
\alpha\{3(1+a)M_{02}^\wedge-6U_{22}^\wedge+2T_3^\wedge\}\\
&+(r-2)^2q^3/32+3\alpha(r-2)Sq^2/16\\
&-3\alpha^2(r+2)(r-1)(L+4)q/16,
\qquad a=1+\alpha(r+1).
\end{aligned}
\tag{30}
$$
这是 $\mathbb Q[r,\alpha]$ 中 $\alpha$ 次数不超过5的实际多项式；
有理分母只有2的幂。

其准确原来源为
$$
\boxed{W=2\alpha\frac{h^3}{t^3}(bP_B+cP_C).}
\tag{31}
$$
为核实全部交项，完整实际simple两式先给
$$
\begin{aligned}
2(bP_B+cP_C)={}&
3(1+a)(by+ct^2C)-6(by^2+ctC^2)+2(by^3+cC^3)\\
&+bc\{2\ell^3-3(y+C)\ell^2+
[6(y+tC)-3(1+t^2)]\ell\}.
\end{aligned}
\tag{32}
$$
(32)只用了 $b+ct^3=0$，其未取商费用为 $-2a(b+ct^3)$。
在当前准确像中，
$$
y=\frac{4t-L}{8h},\qquad C=\frac{t(4-tL)}{8h},
$$
$$
\frac{h\ell}{t}=-\frac{(r-2)q}{4\alpha},\qquad
6(y+tC)-3(1+t^2)=-\frac34t(r-1)(L+4).
$$
逐项代入(32)就是(30)–(31)，没有漏掉 $\ell^3$ 或simple交边。
所有低源及两次新恢复的费用在第10节按字面差商保留。

唯一地写
$$
W(r,\alpha)=\sum_{j=0}^5w_j(r)\alpha^j.
$$
定义pure-d多项式
$$
W_*(d)=\sum_{j=0}^5
w_j((d-3)/2)(-\mathfrak m)^j\mathfrak l^{5-j}.
\tag{33}
$$
这不是代入 $\alpha=-\mathfrak m/\mathfrak l$ 后忽略分母。
字面有
$$
\mathfrak l^5W-W_*=L_h\,\Theta_W,
$$
$$
\Theta_W=
\sum_{j=1}^5w_j((d-3)/2)\mathfrak l^{5-j}
\sum_{i=0}^{j-1}(\mathfrak l\alpha)^{j-1-i}(-\mathfrak m)^i.
\tag{34}
$$
所以 $W_*$ 由实际weighted-P及Q/E/H正乘返回，包含 $\mathfrak l=0$ 全部厚度。

## 8. 模7完整六次商：不是只看七个点

(26)在模7变为
$$
\begin{aligned}
\bar{\mathfrak l}&=1+2d+2d^2+3d^3,&
\bar{\mathfrak m}&=(d+1)^2,\\
\bar{\mathfrak e}&=1+5d^2+d^3+2d^4+d^5+6d^6,&
\bar{\mathfrak n}&=1+4d^2+3d^3+2d^5.
\end{aligned}
$$
由这些完整多项式相乘，
$$
\boxed{
\bar C_6
=d^2(5d+3)(d+1)(d^2-d+1)
=5d^2(d-5)^2(d+1)(d-3).}
\tag{35}
$$
其六次头为5，与768模7一致，整次数保持。

同一字面R8在所有不同根处的值为
$$
\begin{array}{c|rrrr}
d&0&5&6&3\\ \hline
\bar R_8(d)&5&6&1&0.
\end{array}
\tag{36}
$$
例如 $R_8(0)=93392$，其模7值为5；
这个常数是(27)分子的一阶系数，不是把d逆后在d0代值。
(35)–(36)说明 $\bar C_6,\bar R_8$ 的共同因子只能是d−3。
d0、d5的二重厚度均被非零R8值整块排除。

在d3，$r=0$ 且 $(\mathfrak l,\mathfrak m)=(1,2)$，
故(33)的值是 $W(0,5)$。
为把最后值接回真实PB/PC而不是猜W余式，
在完整 $\mathbb F_7[t]/(t^2+1)$ 中写 $\alpha=5$，得到
$$
\begin{gathered}
a=6,\ b=1+t,\ c=1-t,\ z=5+5t,\ V=-t,\\
F=5+5t,\ y=6+5t,\ C=5+6t,\ \ell=2+2t,\\
H_B=3+5t,\quad H_C=5+3t.
\end{gathered}
$$
这里 $t,s,h,\alpha$ 都在整个二次代数中为单位；
没有选择其中一根。

实际三个迹给
$$
T_{B2}=6+4t,\quad T_{B3}=1+5t,\quad P_B=5+4t,
$$
$$
T_{C2}=1+4t,\quad T_{C3}=2+6t,\quad P_C=3+2t.
$$
所以
$$
bP_B+cP_C=6+t,\qquad h^3/t^3=5(1+t),
$$
$$
\boxed{\bar W_*(3)=W(0,5)=5.}
\tag{37}
$$
由(35)–(37)，
$$
(\bar C_6,\bar R_8,\bar W_*)=(1)\quad\hbox{于 }\mathbb F_7[d].
\tag{38}
$$
(38)保(35)所有指数；它不是只检查七个有限域点后推断任意扩域无根。

## 9. 固定六行十二列的完整ordinary常数证书

令
$$
q_6=C_6/768
$$
为完整首一六次。
固定有理代数 $\mathbb Q[d]/(q_6)$，基为 $(1,d,\ldots,d^5)$。
依次取十二列
$$
d^iR_8,\quad i=0,\ldots,5;\qquad
d^iW_*,\quad i=0,\ldots,5.
\tag{39}
$$
对每一列 $p_j$，按首一q6做唯一普通除法
$$
p_j=q_6h_j+r_j,\qquad \deg r_j<6.
\tag{40}
$$
记全部六个余式系数为矩阵
$$
\mathsf M\in{\rm Mat}_{6\times12}(\mathbb Q).
$$
这里的 $h_j,r_j$ 是(39)所给实际多项式的完整有限除法定义，
不是哈希、抽样或未绑定的“存在某个余商”。

因为768及(30)的全部有理分母在7下非零，
(40)可整体模7。
(38)恰说明十二列在完整六维商中张成1，因同时保所有d倍数，
它们张成该商全部六维；于是 $\bar{\mathsf M}$ 行秩6。
因此 $\mathsf M$ 在Q上行秩6。

定义辅助常数矩阵及明确列
$$
\mathsf G=\mathsf M\mathsf M^t,\qquad
\Delta=\det\mathsf G,\qquad
v=\mathsf M^t\operatorname{adj}(\mathsf G)e_0.
\tag{41}
$$
这是常数系数矩阵，不是原物理Gram。
由Cauchy–Binet，$\Delta$ 是所有六阶子式平方之和；
至少一项为非零有理数，故 $\Delta>0$，尤其 $\Delta\in\mathbb Q^\times$。
没有挑一个未知参数子式作逆。

字面 $\mathsf Mv=\Delta e_0$。
用(40)的所有实际余商返回，得到完整普通恒等式
$$
\boxed{
\Delta=\sum_{j=1}^{12}v_jp_j
-q_6\sum_{j=1}^{12}v_jh_j.}
\tag{42}
$$
(42)的全部乘子由固定有限对象(26)–(41)明确给出。
唯一新除数是已经证明非零的有理常数Delta。

将(29)、(34)和(23)代入(42)，再接(16)–(17)、(31)，
便得1是
$$
P_2,\ N_2,\ E_2,\ E_B,\ E_C,\ P_B,\ P_C,\ k_B
$$
及此前五个实际恢复源、X、m的普通组合。
未用的 $N_B,N_C,N_1$ 仍是原理想的原标签；其本证书乘子可为零，
并不声称那些物理条件自动成立。

## 10. 所有未规范原费用、nu厚度与尺度下降

首先固定前五个原有理恢复，且每一步同步更新实际
$p,q,s_A,h_A,j_A,d,\mathsf D,\tau,F$：
$$
b\to-ct^3,\quad C\to t^2y-ts/2,\quad
\ell\to s(F-z+ty-t/2)/(ct^2),
$$
$$
r_{\rm G}\to tw-s\nu,\qquad
w\to(2F+3z/2+2Vy)\nu/V.
\tag{43}
$$
在各步之前的当前像中，差的实际原标签为
$$
\begin{aligned}
b+ct^3&=2P_0,\\
C-C_*&=((1-2y)(b+ct^3)-E_0)/(2ct),\\
\ell-\ell_*&=-2\,\sigma_2(N_0)/(c^2t^4),\\
r_{\rm G}-tw+s\nu&=2\,\sigma_3(P_1)/(3ct^2),\\
w-\omega\nu&=-\sigma_3(E_1)/(2V)
+c(t-C)(r_{\rm G}-tw+s\nu)/V.
\end{aligned}
\tag{44}
$$
$\sigma_i$ 是此前实际恢复同态；不得把终值与当前值混用。

然后施加 $X=\kappa\nu^2$，而非 $\nu=0$。
原八even在(43)后都是 $A_i+XB_i$；
(9)、(17)、(31)取的是这个准确A部分，原B部分保为字面X乘子。
原odd源及 $G\nu=0$ 可继续保留，证书没有约去nu。

再依次用(12)及(13)作 $F\to F_*,y\to y_*$。
每个有理函数的完整差按以下固定有限规则返回：
$$
R(q)-R(q_*)=(q-q_*)\Delta_qR,
$$
$$
(ab)-(a_*b_*)=(a-a_*)b+a_*(b-b_*),
$$
$$
a^{-1}-a_*^{-1}=-(a-a_*)a^{-1}a_*^{-1}.
\tag{45}
$$
这里 $\Delta_q$ 对实际多项式是字面幂差和；
倒数只出现(1)的旧支持以及(23)明确支付的d。
(45)适用于(42)中实际有限多项式乘子，也适用于其全部前置定义。
因此(12)–(13)中的kB/N2误差、(44)的五低源误差、
(20)–(21)明列的E0误差和(32)的P0误差都有确定普通原乘子。
不以“模恢复成立”的一句话代替未取商的回填。

d逆用(23)的明确见证
$$
d^{-1}\equiv\frac{(312\alpha+512)Q_d-3E_d}{2060}
\pmod{(Q,E)}.
$$
把它代入(29)及后继所有有限表达式，
每次逆误差仍由(23)、(45)普通返回。
旧单位同样代入既有普通逆见证；不增加任何假设性局部化。

同一Gram除u使P/N乘 $u^{-3}$、mean乘 $u^{-2}$；
$\kappa$ 不变，$\nu=\nu_{\rm raw}/u$，
$X=\kappa\nu_{\rm raw}^2/u^2$。
置原标量
$$
V_{\rm raw}=m_{\rm raw}^2-\frac{bu^2+cv^2}{2},
$$
$$
K_{B,\rm raw}
=2u(B_{\rm raw}-F_{\rm raw})+2V_{\rm raw}
+\kappa p_{\rm raw}u+cv\ell_{\rm raw}.
\tag{46}
$$
在 $m_{\rm raw}=0$ 的同尺度像中，准确
$$
K_{B,\rm raw}=2u^2k_B.
$$
m商的所有差也按(45)保为 $m_{\rm raw}$ 标签。
所以本篇最终结论可写成未规范原环的完整式
$$
\boxed{
1\in(I,\ m_{\rm raw},\ \nu_{\rm raw}^2,\ K_{B,\rm raw}).}
\tag{47}
$$
(47)保全部 $\nu^2=0$、参数重数、原位置和尺度厚度，
没有把平方零面压成约化点集。
它只支付该面上的真实B梯度头；整个m0和整个311仍未排空。

本篇与de31分别是不同的新原来源结论：
de31给必要pure-t及三个整参数面排除；
本篇给实际梯度头的整个零面普通排除。
de31、4182及所有既登记/冻结输入均保持原字节，没有新增数学调用。

# R150：严格总和二互补分量的整 b 列五个 P-jet 恢复、完整原相容与全分量 mean 首一二次

性质：完整纯数学推导。
数学程序、导入、AST、试算、FIRST 和执行均为零。

## 1. 命名原图与结论范围

固定严格总和二、唯一 2+2 四邻原图的一个互补分量，
选中标签 i，并把同块另一个标签记为 b，另一块记为 c,d。
原关系是 Ui=2m。
它不是一般四权图，也不是已经证明 Ui−2m 全局为单位的情形。

本篇使用：

- 4213 的真实权矩、五个实际幅度、全 P/H 和四个 mean，
  blob adcded4238736cb23fde50559befcd435be4def8；
- 4216 的四互补分量普通 CRT 及实际权、邻值恢复，
  已刊 blob 4452575f3baf410fbf44bd6fd1652479b514a6d7；
- 4219 的真实五个 P-jet 极化、完整 Gram/mean 自项费用，
  blob ca3968fb298c350ef870089f2fcc5f08dbbf859b。

本篇不使用4219的 Djet 逆，也不另选判别式的一支。
所做的是保留 i,c,d 三个真实活动点，
从原 P1 至 P5 依次恢复另一真实活动列 b 的五个极式系数。

恢复之后保四个真实曲线方程、余下十个 P 系数、
全部十一个 H 系数和四个原 mean，共二十九行。
原权、位置支撑、定义关系及公共幅度仍同时保留。

五条 P-jet 已用于这次恢复。
尤其 P2 已用于恢复第二个 b 系数，
不能再把它计作一个独立的 rho_i 首一二次。

这给一条真实活动列及其位置的有理恢复。
第11.1–11.4节进一步用恢复列不含最后查询的事实，
把真实 mean 共同首一二次接到整个互补分量，保两个曲线自项。
这不是整个剩余位置空间有限或原图为空的结论。

## 2. 尚未取 Ev 商的真实权与邻值

沿4216置

$$
r=2u-1,\qquad E_v=v^2-(u-1)^2-2,
\tag{1}
$$

$$
a_i=\frac{2u+3}{8u},\qquad
a_b=\frac{2u-3}{8u},\qquad
a_c=\frac{2v+3}{8v},\qquad
a_d=\frac{2v-3}{8v},
$$

$$
U_i=2,\qquad U_b=-\frac2r,\qquad
U_c=\frac{2(u-v)}r,\qquad U_d=\frac{2(u+v)}r.
\tag{2}
$$

这里 U 是原邻值除以同一个实际 m 后的量。
u、v、r、2u−3、四个权、原幅度及相应真实位置支撑，
均沿4216的普通付款使用。
整个 v 二次保留，不选择其一个根。

记 tau X=Σ a_j X_j。尚未令 Ev=0 时，已经有字面式

$$
\tau U=1,\qquad
\tau U^2=2+\frac{2E_v}{r^2},\qquad
\tau U^3=4+\frac{6E_v}{r^2}.
\tag{3}
$$

使用原三次

$$
P(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3,
\tag{4}
$$

故 P(U)=0 字面成立。

若原半权、Ui、m 及其余恢复坐标尚独立，
本节只是明确的投影表达式。
其全部差由第12节回填；
没有先在原未取商环中宣称这些定义差已经为零。

## 3. 同一个 K、三个保留点和缺失的完整极式

沿父稿已覆盖的 marked-infinity 实际帧写

$$
v(x)=(1,x,\ldots,x^5)^t,\qquad
w=\gamma_w e_5,
$$

$$
s_{\rm act}=\frac m{\gamma_w},\qquad
\chi=\frac{\gamma_w^6}{m^3},\qquad
\kappa_j=K(v(x_j),e_5).
\tag{5}
$$

K 是该帧中的真实配对矩阵。
K55=K54=0，故

$$
k(T)=K(e_5,v(T)),\qquad \deg k\le3.
$$

定义归一真实活动列

$$
Z_j=\Gamma_jv(x_j),\qquad
\Gamma_j=\frac{U_j}{\kappa_j},
\qquad q_j(T)=K(Z_j,v(T)).
\tag{6}
$$

各 Gamma_j 与 kappa_j 的逆都来自原非零邻值和真实幅度。
没有对一个位置多项式的范数取逆。

反向多项式为

$$
\widehat q(z)=z^5q(1/z)
=U+\sum_{j=1}^5V_jz^j,\qquad
\widehat k(z)=z^5k(1/z)\in z^2\mathcal B[z].
\tag{7}
$$

保留 i,c,d 三个真实行。
本篇把 Vj 的第 b 项记为 Bj，且令 Rj 是同一 Vj 的第 b 项置零：

$$
V_j=R_j+B_je_b.
\tag{8}
$$

这与4219把第 i 项置零的 Rj 不同。
本篇所有 Rj 均按(8)定义。

由(6)(7)，实际

$$
B_j=\Gamma_bK(v(x_b),e_{5-j}),
$$

$$
KZ_b=(B_5,B_4,B_3,B_2,B_1,U_b)^t.
\tag{9}
$$

所以五个 Bj 是同一条真实 b 极式的五个系数，
不是五个不相关的自由点。

原归一 P 多项式为

$$
\widehat{\mathcal P}(z)
=P(\widehat q(z))+\chi\widehat k(z)^3.
\tag{10}
$$

由于 k-hat³ 从 z6 开始，
(10)的前五个非恒定系数恰来自 P(q-hat)。
这个次数事实只用于模型中的真实 k；
raw R 的定义误差仍完整保留，见第12节。

## 4. b 方向的真实旧单位头

记原 P 的对称三线性极化为

$$
\begin{aligned}
\mathcal T(X,Y,Z)
={}&\frac12\tau(XYZ)
-\frac12\{\tau X\,\tau(YZ)+\tau Y\,\tau(XZ)+\tau Z\,\tau(XY)\}\\
&+\tau X\,\tau Y\,\tau Z.
\end{aligned}
\tag{11}
$$

于是 P(X)=T(X,X,X)。
由(3)直接得到

$$
DP_U(V)=\frac32\tau[U(U-2)V]
-\frac{3E_v}{r^2}\tau V,
\tag{12}
$$

$$
\begin{aligned}
D^2P_U(V,W)
={}&3\tau[(U-1)VW]\\
&-3(\tau V)\tau[(U-1)W]
-3(\tau W)\tau[(U-1)V].
\end{aligned}
\tag{13}
$$

定义

$$
\ell_b:=\frac32a_bU_b(U_b-2)
=\frac{3(2u-3)}{2r^2}.
\tag{14}
$$

这里 Ub−2=−4u/r。
因此 ell_b 是同图旧单位，其实际逆为

$$
\ell_b^{-1}=\frac{2r^2}{3(2u-3)}.
\tag{15}
$$

它也等于4216的 Lambda/Ub。
没有倒 Djet、其判别式、某个 K 查询头或某个未知 norm。

注意未取 Ev 商时

$$
DP_U(e_b)=\ell_b-\frac{3a_bE_v}{r^2}.
\tag{16}
$$

本篇不直接反演(16)的右边。
而是显式保留它与已付 ell_b 的原 Ev 费用。

## 5. 修正的完整截断方程

在自由截断环境 B[z]/(z6) 中记

$$
Z(z)=\sum_{j=1}^5B_jz^j,\qquad
q_b^{\rm hat}=U_b+Z(z),
$$

并令其它三个分量仍为(7)的真实保留行。
定义

$$
\mathcal F(Z,z)
=P(\widehat q(z))+\frac{3E_v}{r^2}\tau(\widehat q(z)-U).
\tag{17}
$$

则在未取 Ev 商的原系数环中，

$$
\mathcal F(0,0)=0,\qquad
\frac{\partial\mathcal F}{\partial Z}(0,0)=\ell_b.
\tag{18}
$$

令

$$
F_j=[z^j]\mathcal F
=P_j+\frac{3E_v}{r^2}\tau V_j
\quad(1\le j\le5),
\tag{19}
$$

其中 Pj 是(10)的真实第 j 系数。
因此

$$
(E_v,P_1,\ldots,P_5)=(E_v,F_1,\ldots,F_5).
\tag{20}
$$

(19)是未商的普通来源式。
不以“取 Ev=0 后头为单位”代替该式。

令

$$
L_j=\frac32\tau[U(U-2)R_j].
$$

三次 Taylor 展开给五条完整身份：

$$
F_1=\ell_bB_1+L_1,
$$

$$
F_2=\ell_bB_2+L_2+\frac12D^2P_U(V_1,V_1),
$$

$$
F_3=\ell_bB_3+L_3+D^2P_U(V_1,V_2)+P(V_1),
$$

$$
F_4=\ell_bB_4+L_4+D^2P_U(V_1,V_3)
+\frac12D^2P_U(V_2,V_2)
+3\mathcal T(V_1,V_1,V_2),
$$

$$
\begin{aligned}
F_5={}&\ell_bB_5+L_5+D^2P_U(V_1,V_4)+D^2P_U(V_2,V_3)\\
&+3\mathcal T(V_1,V_1,V_3)+3\mathcal T(V_1,V_2,V_2).
\end{aligned}
\tag{21}
$$

每条右边除 ell_b Bj 以外，只含 B1,…,B(j−1)。
所有 Rj 仍取自同三个实际保留行。

## 6. 五次依序恢复及完整有限逆

把(21)写成

$$
F_j=\ell_bB_j+S_j(B_1,\ldots,B_{j-1}).
$$

固定按 j=1,2,3,4,5 定义

$$
B_j^*=-\ell_b^{-1}S_j(B_1^*,\ldots,B_{j-1}^*).
\tag{22}
$$

例如 B1*=−L1/ell_b；
随后每次只替换已经恢复的较低 jet。

置 Vj*=Rj+Bj* eb。
完整正反差是

$$
\ell_b(B_j-B_j^*)=
F_j-\{S_j(B_{<j})-S_j(B_{<j}^*)\}.
\tag{23}
$$

对方括号按 B1,…,B(j−1) 的固定顺序作有限差商。
每一个差商都是明确有限多项式，
故归纳得到全部 Bj−Bj* 的原 Fj 乘子；
反向(23)给每条 Fj 的同一恢复误差乘子。

因此在原旧单位环中，

$$
(F_1,\ldots,F_5)
=(B_1-B_1^*,\ldots,B_5-B_5^*).
\tag{24}
$$

结合(20)，得到全厚度的普通理想相等。
这不是仅在约化点上的隐函数论证。

也可把全部标签一次写成有限逆。
令 Z*=Σ Bj* zj，则 F(Z*,z)=0 mod z6，且字面差商为

$$
\mathcal F(Z,z)-\mathcal F(Z^*,z)
=(Z-Z^*)(\ell_b+G),
\qquad G\in(z).
\tag{25}
$$

由 z6=0，直接有

$$
(\ell_b+G)^{-1}
=\ell_b^{-1}\sum_{k=0}^{5}(-G/\ell_b)^k.
\tag{26}
$$

把(25)乘(26)，取五个非恒定系数，
就是(24)的一组同时普通乘子。
(26)使用一个显式有限几何和，
不借分析收敛、选择根或约化底环。

### 6.1 明确的分母界

给 Rj 和 Bj 赋 jet 权 j。
Sj 的每一单项总 jet 权为 j，次数至多三次。

由(22)归纳，除已列旧系数分母外，

$$
B_j^*\in\ell_b^{-(2j-1)}\mathcal B
\quad(1\le j\le5).
\tag{27}
$$

线性旧项只加一次 ell_b 逆；
二次项的最坏指数为
(2r−1)+(2s−1)+1=2j−1；
三次项的最坏指数为2j−2。
所以最大只需 ell_b9。

所有这些分母的真实表达式由(15)给定。
这里没有把某个规范代表当成原旧单位。

## 7. 从五个系数返回完整真实活动列

定义六维恢复列

$$
Z_b^*=
K^{-1}(B_5^*,B_4^*,B_3^*,B_2^*,B_1^*,U_b)^t.
\tag{28}
$$

其余三个列仍为(6)的实际 Zj。
特别

$$
K(Z_b^*,e_5)=U_b
\tag{29}
$$

字面成立。

若先保原实际列 Zb，且(9)全部定义准确，
则

$$
Z_b-Z_b^*
=K^{-1}(B_5-B_5^*,\ldots,B_1-B_1^*,0)^t.
\tag{30}
$$

若原六个系数或 U 恢复尚独立，
把它们的六个实际定义差同时加进(30)右边。
K、帧或幅度的定义差也按第12节回填。
不把在一个矩商成立的(30)宣称为未商零误差。

记

$$
\Gamma_b^*=(Z_b^*)_0.
$$

原 Gamma_b 是真实旧单位。
由(30)有普通单位运输

$$
1=\Gamma_b^{-1}\Gamma_b^*
+\Gamma_b^{-1}(\Gamma_b-\Gamma_b^*).
\tag{31}
$$

因此在恢复商中，Gamma_b* 是原单位的实际像。
如果该像规范为零，(31)直接返回原1；
不能在零代数中仅把0=1当作原证据。

在相应支撑上令

$$
x_b^*=\frac{(Z_b^*)_1}{\Gamma_b^*}.
\tag{32}
$$

完整位置差为

$$
\Gamma_b^*(x_b-x_b^*)
=(Z_b-Z_b^*)_1-x_b(\Gamma_b-\Gamma_b^*).
\tag{33}
$$

原 Gamma_b 逆向 Gamma_b* 逆的运输，
可用独立 inverse iota* 明写：

$$
\Gamma_b^{-1}-\iota^*
=\Gamma_b^{-1}(1-\Gamma_b^*\iota^*)
-\Gamma_b^{-1}\iota^*(\Gamma_b-\Gamma_b^*).
\tag{34}
$$

所以这里只使用恢复像的普通旧支撑付款，
并未对一个纯参数范数取逆。

## 8. 四条真实曲线关系及不能删除的自项

对 Z=Zb* 保四个方程

$$
C_j=Z_0Z_j-Z_1Z_{j-1}\quad(j=2,3,4,5).
\tag{35}
$$

令 y=Z1/Z0，DeltaZ=Z−Z0v(y)。
逐次有限恢复给

$$
\Delta Z_0=\Delta Z_1=0,\qquad
\Delta Z_j=\sum_{\ell=2}^{j}y^{j-\ell}\frac{C_\ell}{Z_0}
\quad(j=2,3,4,5).
\tag{36}
$$

因此(35)在已支付的 Z0 支撑上，
与同一个实际点及幅度的完整恢复双向：

$$
Z_b^*=\Gamma_b^*v(x_b^*),\qquad
\Gamma_b^*K(v(x_b^*),e_5)=U_b.
\tag{37}
$$

第二式在未取(35)商时的差为

$$
U_b-\Gamma_b^*K(v(x_b^*),e_5)
=K(\Delta Z,e_5).
\tag{38}
$$

故 kappa_b 的恢复像为 Ub/Gamma_b*，
其实际 K 定义费正由(36)(38)给出。

由于 K(v(y),v(y))=0 是整条曲线的多项式身份，

$$
\epsilon_{\rm self}:=K(Z_b^*,Z_b^*)
=2\Gamma_b^*K(v(x_b^*),\Delta Z)+K(\Delta Z,\Delta Z).
\tag{39}
$$

二次误差不省。
这里 Zb* 是完整 Gamma_b vb 列；
(39)前面没有4219的归一 vi/kappa_i 模型中的因子4。

反向原曲线标签同样明确。
若 Delta=Zb−Zb*，原 Zb 是真实曲线列，则

$$
\begin{aligned}
C_j(Z_b^*)={}&
-Z_{b,0}\Delta_j-Z_{b,j}\Delta_0+\Delta_0\Delta_j\\
&+Z_{b,1}\Delta_{j-1}
+Z_{b,j-1}\Delta_1-\Delta_1\Delta_{j-1}.
\end{aligned}
\tag{40}
$$

如果原曲线列也先保独立定义，则在(40)右边再加其原 Cj(Zb)。
这显示四条新位置关系来自原五个 P-jet、
原真实曲线定义及其全部平方费用。

它们不是免费附加给一个自由六维列的关系。

## 9. 同一真实 Gram、N 和四个 mean

由四个列 Zj* 构造

$$
G^\natural_{jl}=K(Z_j^*,Z_l^*).
$$

i,c,d 三列原来就是真实曲线列。
令 Gflat 保全部实际非对角边，只把 b 自项置零。
则

$$
G^\natural=G^\flat+\epsilon_{\rm self}e_be_b^t.
\tag{41}
$$

原 N 使用

$$
D_G=G\operatorname{diag}(a),\quad
d_G=G a,\quad F_G=\tau d_G/2,
$$

$$
\begin{aligned}
N_G(X)={}&\frac12\tau(d_GX^2)-\frac{F_G}{2}\tau X^2
-(\tau X)\tau(d_GX)\\
&+F_G(\tau X)^2+\frac14\tau(XD_GX).
\end{aligned}
\tag{42}
$$

它对 G 一次、对 X 二次。
四个原 mean 为

$$
E_j(G)=\sum_l a_lG_{jl}^2
-2(D_Gd_G)_j-2(d_G)_j^2+4F_G(d_G)_j.
\tag{43}
$$

由(41)(42)，

$$
N_{G^\natural}(X)-N_{G^\flat}(X)
=\epsilon_{\rm self}N_{e_be_b^t}(X),
$$

$$
N_{e_be_b^t}(X)
=a_b^2\left[
\frac34X_b^2-(\tau X)X_b
+\frac12(\tau X)^2-\frac14\tau X^2
\right].
\tag{44}
$$

完整 mean 差令 DeltaG=Gnatural−Gflat、
Deltad=DeltaG a、DeltaD=DeltaGdiag(a)、DeltaF=tauDeltad/2：

$$
\begin{aligned}
E_j(G+\Delta G)-E_j(G)
={}&\sum_l a_l[2G_{jl}\Delta G_{jl}+(\Delta G_{jl})^2]\\
&-2(D_G\Delta d+\Delta Dd_G+\Delta D\Delta d)_j\\
&-4(d_G)_j\Delta d_j-2(\Delta d_j)^2\\
&+4F_G\Delta d_j+4\Delta F(d_G)_j+4\Delta F\Delta d_j.
\end{aligned}
\tag{45}
$$

D、d、F 都同时随动。
不能先令 b 自项为零，再把相应 N/mean 误差略去。

由(36)(39)(44)(45)，flat 与 natural 的全 N/mean
在原曲线理想中普通双向相等。

## 10. 完整二十九行与同一实际公共尺度

以四个 Zj* 定义 q*(T)，并保同一个真实 k(T)。
全部式子先按 Gflat 表示；
与真实 natural Gram 的差已由第9节给出。

记

$$
\widehat{\mathcal P}^*(z)
=P(\widehat q^*(z))+\chi\widehat k(z)^3,
$$

$$
\widehat{\mathcal H}^*(z)
=N_{G^\flat}(\widehat q^*(z))+\chi\widehat k(z)^2.
\tag{46}
$$

恢复保证 F1*至F5*字面为零。
由(19)，有精确式

$$
\widehat{\mathcal P}^*(z)
+\frac{3E_v}{r^2}\sum_{j=1}^5\tau V_j^*z^j
=z^6\mathcal P_{\rm high}^*(z),
\qquad\deg\mathcal P_{\rm high}^*\le9.
\tag{47}
$$

P0*由(3)(4)字面为零。
(47)只是按固定单项式 z6 分离系数，
没有反演任何新高头。

本篇的完整剩余列表为

$$
[z^j]\widehat{\mathcal P}^*\quad(6\le j\le15);
$$

$$
[z^j]\widehat{\mathcal H}^*\quad(0\le j\le10);
$$

$$
E_i(G^\flat),E_b(G^\flat),E_c(G^\flat),E_d(G^\flat);
\qquad C_2,C_3,C_4,C_5.
\tag{48}
$$

它们共10+11+4+4=29行。
另外始终保 Ev、原半权、参数与坐标定义、
原支撑像及实际尺度定义。
“29行”不包括这些基础关系，也不声称各行独立。

尤其 H0=N_Gflat(U) 是同一点的真实 Nw；
它已包含在十一 H 系数内，不另算一条新增来源。

chi 可以保为原实际表达式 gamma_w6/m3。
也可沿4209/4213原有有限内容泛函 W(k3)=1，
对同一个 q* 定义 chi*=−W(P(q*))。
完整返回为

$$
\chi-\chi^*=W(P(q^*)+\chi k^3).
\tag{49}
$$

W 只依固定实际 k 的 primitive 内容证书，
不需要反演 k 的某个头。
(47)保证被消去的前六 P 系数只需已保 Ev 费用；
余下十个 P 系数和 Ev 足以承担(49)。

若用 chi* 替换，保整个实际三次

$$
\rho_{\rm sc}^3=\chi_*,
\qquad
m=\gamma_w^2/\rho_{\rm sc},\qquad
\gamma_j=\gamma_w\Gamma_j^*/\rho_{\rm sc}.
\tag{50}
$$

chi* 的付款来自(49)与真实 chi。
rho_sc 的逆由 rho_sc²/chi* 给出，
并保其普通定义差。
gamma_w 仍是实际自由单位。
没有任意把公共尺度置一或选择一个三次根。

## 11. 普通呈示的正反等价与 nil 范围

先在原旧单位环中，把 Bj 视作同一实际极式的独立恢复坐标。
由(20)(24)，令它们等于 Bj* 与加入原 P1…P5、Ev 完全等价。

对任何其它有限多项式 F，
固定按 B1…B5 的顺序有

$$
F(B)-F(B^*)=\sum_{j=1}^5(B_j-B_j^*)\,D_jF,
\tag{51}
$$

其中 DjF 是实际有限差商。
有理叶按第12节真实分母式回填。

因此原四曲线及全部 P/H/mean
可以全部替换成(48)，同时保五个恢复差和 Ev。
反向用(22)恢复五条 P-jet，
用(35)–(38)恢复 b 的同一原点/幅度，
再用(41)–(47)恢复全部 P/H/四 mean。

这给已付支撑上的明确环呈示同构。
所有消元均是旧单位线性头和有限差商，
故对任意非约化底环仍成立。

本篇没有把实际的一条二次环境行拆成偶、奇两个零条件，
没有删去 Djet=0 或 Djet²=0 的层，
也没有把已经消费的 P2 再作为独立条件使用。

对于原已付的 b 与其余点差、kappa、幅度及其它支撑，
由(30)(33)(38)逐项运输到其恢复像。
如某个恢复像为零，用其原单位证书和这些差返回原1；
不能通过删除该纤维来冒充等价。

投影保留的实际权、位置变量可以取 u,v,xi,xc,xd,w，
另保公共幅度及全部旧支持。
xb 与 Gamma_b 被上面的有理式唯一恢复。
这不意味着 xi、xc、xd、w 或权参数已被消掉，
也不自动给整个保留基有限性或整图空性。

### 11.1 不含最后查询的阶梯结构

上一节把 i 也保为真实点。
还可以保它的四个低查询，单独留出最后一个查询 X。
这个辅助呈示将4219的共同 mean 头推广到整个当前互补分量。

具体令

$$
W_i(X)=K^{-1}(X,c_1,c_2,c_3,\rho,1)^t,
\qquad Z_i(X)=2W_i(X).
\tag{51a}
$$

i 的反向行系数依次为
2、2rho、2c3、2c2、2c1、2X。
c,d 两列仍为同一真实点。
b 的全部系数仍由(21)(22)恢复。

因为 Ui=2，Lj 的第 i 项系数 Ui(Ui−2)字面为零。
而第 j 个非线性 Taylor 项只含 V1,…,V(j−1)。
故依序有：

- B1* 不含 rho,c3,c2,c1,X；
- B2* 只可能新增 rho；
- B3* 只可能再新增 c3；
- B4* 只可能再新增 c2；
- B5* 只可能再新增 c1。

因此

$$
\boxed{Z_b^*\text{ 完全不含 }X.}
\tag{51b}
$$

这里必须先保(17)的 Ev 修正。
未修正 P5 的第 i 线性项还含
−6ai Ev X/r²，不能在未商身份中将它删去。

也可与旧导数头逐项核对。
在这个已经恢复 B1* 的模型中令

$$
\mathcal D_*=D^2P_U(e_i,V_1^*).
$$

直接对(21)的实际多项式取所列坐标系数，得到

$$
\frac{\partial B_2^*}{\partial\rho}
=\frac{\partial B_3^*}{\partial c_3}
=\frac{\partial B_4^*}{\partial c_2}
=\frac{\partial B_5^*}{\partial c_1}
=-\frac{2\mathcal D_*}{\ell_b}.
\tag{51c}
$$

每次左侧只对这一条中首次出现的最高查询求偏导，
其余较低查询固定。
例如 B1* 与 rho 无关，
故第二条 Taylor 式对 rho 的导数是2D*。
其余三式同样只在 D²P_U(V1,V(j−1))中出现该最高查询。

(51c)只是一组普通系数身份，
没有付款 D*。
因此 D*=0、D*²=0及任意更高 nil 厚度全保。

### 11.2 两个真实自项与整面共同 mean 头

此辅助呈示保 i 的四条曲线式

$$
C_j^{(i)}=(W_i)_0(W_i)_j-(W_i)_1(W_i)_{j-1},
\qquad j=2,3,4,5,
\tag{51d}
$$

以及 b 的四条(35)。
i 的实际 (Wi)0=1/kappa_i 是旧单位像，
其普通付款沿(30)–(34)的同类定义差。

令

$$
B_0=K^{-1}e_0,\qquad
W_i(X)=W_i(0)+XB_0,
$$

$$
g_i=0,\qquad
g_b=(Z_b^*)_0,\qquad g_c=\Gamma_c,\qquad g_d=\Gamma_d.
$$

这些 gj 都与 X 无关；
gb 的旧单位付款由(31)，gc、gd来自真实旧幅度。
K(B0,Zj*)=e0^tZj*=gj。

以 i,b,c,d 四列的真实 K 边构造零对角 Gflat，得到

$$
G^\flat(X)=G^{(0)}+2XH,\qquad H=e_ig^t+ge_i^t.
\tag{51e}
$$

此处 b 尚未取曲线商也不影响(51e)。
但完整 natural Gram 必须同时保两个自项：

$$
G^\natural-G^\flat
=\epsilon_i e_ie_i^t+\epsilon_b e_be_b^t,
$$

$$
\epsilon_i=4K(W_i,W_i),\qquad
\epsilon_b=K(Z_b^*,Z_b^*).
\tag{51f}
$$

epsilon_i 用(36)(39)的 i 版本乘4回原，
epsilon_b 用原(39)。
mean 的交叉平方项用(45)对完整 DeltaG 一次展开，
不能分别做两次一次近似而漏 epsilon_i epsilon_b。

记 alpha=ai、s=1−2alpha=2ab，
mu=Σ(j≠i) ajgj，nu=Σ(j≠i) ajgj²。
沿真实(43)直接收项，

$$
E_i(H)=s(\nu-2\mu^2),\qquad
E_j(H)=\alpha s g_j(g_j-2\mu)\quad(j\ne i).
\tag{51g}
$$

这正是4219的同一原 mean 恒等式，
现在(51b)使它适用于全互补分量，
不必先恢复 c1,c2,c3或取 Djet 逆。

固定一个 rest 标签 k，例如 k=c，定义

$$
Q_X=
\frac{E_k(G^\flat)}{4\alpha s g_k^2}
-\sum_{j\ne i}
\frac{a_jE_j(G^\flat)}{2\alpha s^2g_kg_j}.
\tag{51h}
$$

由于Σ(j≠i)aj(gj−2mu)=−s mu，
并有

$$
1=\frac{g_k-2\mu}{g_k}
-\frac2{s g_k}\sum_{j\ne i}a_j(g_j-2\mu),
$$

而 E 关于 G 齐次二次，故

$$
\boxed{Q_X=X^2+\mathfrak aX+\mathfrak b.}
\tag{51i}
$$

这是三条真实 rest mean 的普通组合，
加(51f)(45)及原列定义费用后回原。
没有新付 mu、某一单 mean 头或 gb 的未知范数。

### 11.3 同一点 Nw 的完整一次来源

在(51e)中，由原(3)(42)直接有

$$
N_H(U)=\frac{\alpha}{2}
\sum_{j\ne i}a_jg_jU_j^2
-\frac{\alpha\mu E_v}{r^2}.
\tag{51j}
$$

因此

$$
N_{G^\flat}(U)=\ell_0+\ell_1X,
$$

$$
\ell_0=N_{G^{(0)}}(U),\qquad
\ell_1=\alpha\sum_{j\ne i}a_jg_jU_j^2
-\frac{2\alpha\mu E_v}{r^2}.
\tag{51k}
$$

这里 ell1 不付款。
Nw 是全 H0 原来源，
从 natural Gram 到 flat 的差为
epsilon_i N_{ei ei^t}(U)+epsilon_b N_{eb eb^t}(U)，
再还(55)全部 raw 费用。

与(51i)相合有字面式

$$
\begin{aligned}
\ell_0^2-\mathfrak a\ell_0\ell_1+\mathfrak b\ell_1^2
={}&(\ell_0+\ell_1X)
[\ell_0-\ell_1(X+\mathfrak a)]\\
&+\ell_1^2Q_X.
\end{aligned}
\tag{51l}
$$

保整 ell0=ell1=0 面。
本篇不声称其左边非零或与其它来源独立。

### 11.4 同一初始自由二元呈示和准确保留变量

在保留 u,v,c1,c2,c3,rho,xc,xd,w及原支持的系数环上，
QX 给一个真正首一的初始自由二元环境。
chi 和实际公共尺度照第10节保留。

这时 i 不再预设为真实点，
所以剩余系统在(48)之外还要加入四条(51d)。
于是为

$$
10\ P+11\ H+4\ {\rm mean}
+4\ C^{(b)}+4\ C^{(i)}=33\text{ 条实际行}.
\tag{51m}
$$

P/H 在 X 中次数至多3，mean及 i 曲线至多2，
b 曲线与 X 无关。
每条实际 F 都有固定首一短除

$$
F=A_F+XB_F+Q_XQ_F.
\tag{51n}
$$

因为 QX 本来就是(51h)的原 mean 组合，
这些完整余式与全部原行双向等价。
必须保 A_F+XB_F，不能把它拆成 A_F=B_F=0。

这是同一本文模型的辅助有限呈示，
没有增加来源，也不是对已冻目标换算法重算。
恢复 i 曲线与其真实 (Wi)0 支撑后，
它返回第10节的二十九行呈示。

物理商还要取(51d)(35)(48)及全部旧支撑像，
所以不称为自由二元。
若上述保留基是 Artin 环，初始长度为其2倍，
商与支撑局部化不增加长度；
但 c1,c2,c3,rho 及保留位置都还在基中。
这个相对二倍界不是整个位置图的有限性，
也不能再套用已消费 P2 的旧 rho 二次次数。

## 12. 原 raw 坐标、半权与全部反向正乘

### 12.1 原互补、权和邻值费用

4216的普通 CRT 将原互补乘积零面分成四个实际 Ui=2m 分量。
本篇固定其中一个，用同一标签恢复(1)(2)；
其它分量只按真实块/标签交换运输，不选择新的几何嵌入。

原半权差、m定义、总和、qt、互补 fi、
t−t*以及各权/邻值恢复差均先保留。
它们沿4213/4216的具体普通式返回。

对原半权的投影，
每个 tau、D、d、F、P、N 和 mean 同时使用对应权。
若函数为有限多项式，
按固定权变量顺序作(51)；
有理叶 A/d 使用

$$
\frac A d-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{52}
$$

所有分母最后都乘其未规范化的实际表达式。
不能只乘商中余式或未知 norm。

(12)(16)(19)(47)中的 Ev 项已显式列出，
不由“半权商”这个名字免除。

### 12.2 五个 P-jet 的 raw 来源

令实际归一差为

$$
q_{\rm raw}/s_{\rm act}=q^*+\epsilon_q,\qquad
R_{\rm raw}/\gamma_w=k+\epsilon_R,\qquad
G_{\rm raw}/s_{\rm act}^2=G^\flat+\epsilon_G.
\tag{53}
$$

这里 epsilonq 包括：

- 原行、真实帧与 K 的定义差；
- 原 Gamma_j 到 Uj/kappa_j 的完整差；
- b 的五个系数恢复差(23)和常数 Ub 的原定义差。

epsilong 包括同样的真实列差产生的两线性项与二次项，
以及(41)的完整 self 残差和原 Gram 定义差。
epsilonR 保原零列、帧及极式的定义差。

用实际 m、gamma_w 的(5)，原 P 差是

$$
\begin{aligned}
\frac{P_{\rm raw}}{s_{\rm act}^3}
={}&P(q^*)+\chi k^3+\mathcal E_P,\\
\mathcal E_P={}&
3\mathcal T(q^*,q^*,\epsilon_q)
+3\mathcal T(q^*,\epsilon_q,\epsilon_q)
+P(\epsilon_q)\\
&+\chi(3k^2\epsilon_R+3k\epsilon_R^2+\epsilon_R^3).
\end{aligned}
\tag{54}
$$

再加12.1所列权差。
取 z15 EP(1/z) 的真实前五个系数，
就是(19)(23)从原 P16 回来的全部 raw 费用。

raw R 的低 jet 定义误差可能出现在这些项中。
本篇只对已定义的真实 k 使用 order(k-hat)≥2；
没有因此丢掉(54)的任何 epsilonR 项。

### 12.3 完整 H、原 m 与四 mean

记未除2的二次交叉项

$$
B_{N,G}(X,Y)=N_G(X+Y)-N_G(X)-N_G(Y).
$$

原 H 的完整差为

$$
\begin{aligned}
\frac{H_{\rm raw}}{s_{\rm act}^4}
={}&N_{G^\flat}(q^*)+\chi k^2+\mathcal E_H,\\
\mathcal E_H={}&
B_{N,G^\flat}(q^*,\epsilon_q)
+N_{G^\flat}(\epsilon_q)
+N_{\epsilon_G}(q^*+\epsilon_q)\\
&+\chi(2k\epsilon_R+\epsilon_R^2).
\end{aligned}
\tag{55}
$$

s_act=m/gamma_w 一直取原实际 m。
没有把原独立 m 换成另一个 tauU 而漏掉其定义差。
原 m 与零点矩的恢复费用已在12.1和4213的原桥中保留。

对四 mean，原 Ej/s_act4 等于 Ej(Gflat)
加(45)取 DeltaG=epsilonG 的完整差，
再加12.1的全部权差。
其中原 d、D、F 同时随动。

对所有归一真实列，记 Zraw_j=gamma_j v(xj)，
若 DeltaZj=Zraw_j/s_act−Zj*，Gram差逐项为

$$
K(\Delta Z_j,Z_l^*)+K(Z_j^*,\Delta Z_l)
+K(\Delta Z_j,\Delta Z_l)
$$

加原 K/帧/Gram 定义差及(41)的自项费。
因此(55)与(45)不是在自由 Gram 假设下重建的另一系统。

活动节点由同一完整 P/H 在真实 v(xj) 评价，
再按实际 Gamma_j 的二、三次尺度返回。
零点 Nw 是 H0。
这些操作使用(33)(36)(38)(51)(52)的同点误差，
没有额外外部均值或遗漏某个真实节点。

### 12.4 有限性、正乘和覆盖

五次恢复只有旧 ell_b 的至多九次分母。
所有后续多项式差都由(51)的有限和给出；
每个新用的 Gamma_b* 逆及支撑像由(31)(34)返回原旧单位。
原有分母全部沿(52)清到真实表达式。

例如

$$
X^j-Y^j=(X-Y)\sum_{k=0}^{j-1}X^{j-1-k}Y^k
$$

给每个幂差的明确有限乘子；
平方自项、立方 P 差及 H 的 epsilonR² 均保留。
本篇没有无限幂级数步骤。

六个原 R 图、marked-infinity 的 Sym5 及原幅度费用沿父稿；
本篇的(28)(30)(38)(53)给新的列恢复费用。
各图保同一个实际原 m、gamma_w 和完整公共三次。

最终的二十九行只是同一原系统在这些明确旧支撑上的重写。
剩余真实位置相容、全部高 P/H 与四 mean 是否排空仍待研究；
未登记任何新的计算入口。

局部交叉核：
stable 只核了(25)–(27)的通用有限几何逆和 ell_b 分母界，
前提为(18)及给定的三次结构。
该记录不扩大为其已核本篇真实 K、原 Ev、全尺度或所有二十九行。

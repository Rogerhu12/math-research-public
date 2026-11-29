# 唯一单点半权四邻图：两个原零点插值系数为单位及首一六次—四次同点模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 范围与新增结论

本文只在既刊四约化活动点、零点邻全部四点、唯一单点半权
$(b_1,b_2,b_3,1/2)$ 的完整原图内工作。所有原 $U_i,U_D,m=\tau U$、
$m$ 的既刊补量 $2m-U_D$、原三根及根差仍保留。本文不作程序计算，
不使用待运行的 $A_\chi=0$ 目标，也不假定真 D 四次的头为单位。

采用[修正后的全三根恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-weighted-node-sextic-and-two-parameter-original-model.md)、
[原六式模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-six-pure-parameter-original-node-and-zero-moment-model.md)及
[恢复符号更正](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-rho-zero-recovery-sign-correction.md)。

新增结论是：将三个原零点邻值 $U_i/m$ 在同一个三根代数中写成

$$
W=\alpha+\beta X+\gamma Y,\qquad Y=X^2-\frac n2X,\qquad d=\frac{U_D}{m},
\tag{1}
$$

则两个实际插值系数 $\beta,\gamma$ 都是完整原商中的单位。
其付款只使用原 $E_w$ 及既刊单位，不使用任何新范数或头。
在此真正付款之后，原零点 $E_w,P_w,N_w$ 精确变为同一个
$\beta$ 的首一六次 $Q_6$ 和一条四次 $R_4$。$R_4$ 的头、
$Q_6$ 的常数及所有原 $U_i$ 像均完整保留。

这个模型在准确的原参数/尺度基环上给出相对六生成的归一化
邻值核心；完整原 $H_i$ 使其余邻值单位像也自动恢复。
若只取零点三式后另作未知像局部化，则仅保固定纤维长度至多六。
不宣称整个权参数图有限，也不以三个零点条件替代全部原节点、
十一 $H$ 或物理最高恒等式。

## 2. 同三根的各向同性基与普通乘法来源

沿用

$$
f_3(X)=X^3-nX^2+qX-c,\qquad
q=\frac{k+n^2-1}{4},\qquad c=\frac{nk-z}{8}.
\tag{2}
$$

记 $\langle\cdot\rangle$ 为原 $\sigma=2\tau_B$；在
$\mathcal E=A[X]/(f_3)$ 中它恰为普通首一余式的常数系数。
因此

$$
\langle1\rangle=1,\quad
\langle X\rangle=\langle Y\rangle
=\langle X^2\rangle=\langle Y^2\rangle=0,\quad
\langle XY\rangle=c .
\tag{3}
$$

设

$$
h_*=\frac{1-k}{4},\qquad j_*=\frac{n-z}{8}.
$$

完整乘法表为

$$
X^2=\frac n2X+Y,\quad
XY=c+h_*X+\frac n2Y,\quad
Y^2=j_*X+h_*Y.
\tag{4}
$$

这三式不是只在选定一根成立。第一式为定义；第二式左减右
恰为 $f_3(X)$；第三式左减右恰为 $Xf_3(X)$。
所以任何乘法、迹与以下差商都有普通 $f_3$ 标签。

特别地，

$$
\begin{aligned}
\langle(\beta X+\gamma Y)^2\rangle&=2c\beta\gamma,\\
\langle(\beta X+\gamma Y)^3\rangle
&=c\left[
\beta^3+\frac{3n}{2}\beta^2\gamma
+3h_*\beta\gamma^2+j_*\gamma^3
\right].
\end{aligned}
\tag{5}
$$

原三根仍全部取用；(1) 的系数是唯一 Lagrange 插值系数，
其普通分母只有已刊根差。不另作三次因式或选嵌入。

还须准确记录一个已付原单位。记另外两根为 $w_j,w_k$，
原 Lagrange 权满足普通恒等式

$$
1-\sigma_i
=\frac{w_i(2w_i-n)}{(w_i-w_j)(w_i-w_k)},\qquad
\prod_{i=1}^3(2w_i-n)=-8f_3(n/2)=n-z=8j_*.
\tag{5a}
$$

当前唯一单点半权图中，$\sigma_i$ 和 $1-\sigma_i$
已由[七半权分离](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-reducible-center-exclusion-and-seven-half-partition-separation.md)
支付为单位，原 $w_i$ 与全部差也已支付。因此每个
$2w_i-n$ 以及 $j_*$ 都是原旧单位。这是整个原环中的普通
单位来源，不是另行删除 $n=z$ 的一条未经处理的零面。

## 3. 完整原二次型在该基下的明确式

记

$$
L=n-1,\quad \epsilon=k/z-1,\quad
h_1=-\frac{L+k}{4},\quad h_2=\frac L2,
$$

$$
r_0=\frac{-L^2+(k+L)\epsilon}{4},\qquad
R=r_0+h_2X+\epsilon Y,\qquad
\overline F=\frac c2+\frac{r_0}{4}.
\tag{6}
$$

这里 $r_0$ 使用已刊更正后的负号。
对两个根变量的真外围核，原六式模型给

$$
\frac{g(X,X')}{2}
=2c+h_1(X+X')+h_2(Y+Y')+XX'-XY'-YX'.
\tag{7}
$$

故真实外围算子 $\mathcal B$ 在基 $(1,X,Y)$ 上为

$$
\mathcal B(A+BX+CY)
=(2cA+ch_2B+ch_1C)
 +(h_1A-cB+cC)X+(h_2A-cC)Y.
\tag{8}
$$

它的 $H=\mathcal B1=2c+h_1X+h_2Y$ 与 $R$ 正是原完整
Gram 的两个块。对任意完整行 $(A+BX+CY,Z)$，定义

$$
\begin{aligned}
n_{20}&=2h_1+(n+1)h_2+\frac{n\epsilon}{2},\\
n_{11}&=4c+r_0+2nh_1+(4h_*+n)h_2+2h_*\epsilon,\\
n_{02}&=2h_*h_1+(2j_*+h_*)h_2+j_*\epsilon+c .
\end{aligned}
\tag{9}
$$

完整原 $\overline N$ 恰为

$$
\boxed{
\begin{aligned}
\frac8c\overline N(A+BX+CY,Z)
={}&2A^2+(4h_2+\epsilon)AB+(4h_1+h_2)AC\\
&+n_{20}B^2+n_{11}BC+n_{02}C^2\\
&-2Z(A+h_2B+h_1C).
\end{aligned}}
\tag{10}
$$

这是完整二次型，不是某个节点值或最高项。
例如由 (4)(8) 直接得到

$$
\begin{aligned}
\langle (A+BX+CY)\mathcal B(A+BX+CY)\rangle
={}&2cA^2+2ch_2AB+2ch_1AC\\
&-2c^2BC+c^2C^2.
\end{aligned}
\tag{11}
$$

把 (11)、$\langle H(A+BX+CY)^2\rangle$、
$\langle R(A+BX+CY)^2\rangle$ 及
$\langle H(A+BX+CY)\rangle$ 代回原六式模型的完整
$\overline N$，逐项就给 (9)(10)。其中
$-2Z(A+h_2B+h_1C)$ 来自完整
$Z[cA-\langle H(A+BX+CY)\rangle]/4$，没有删除混合项。

对应原 $\overline P$ 是

$$
\overline P(A+BX+CY,Z)
=\frac c4\left[
3(A-Z)BC+B^3+\frac{3n}{2}B^2C
+3h_*BC^2+j_*C^3
\right].
\tag{12}
$$

两式只用普通 (4)，故不依赖 $\beta,\gamma$ 单位结论。

## 4. 两个实际插值系数的原单位证书

以下恒等式在原定义环 $m=\tau U$ 内成立，未施
$E_w=P_w=N_w=0$。由 (1) 的第一矩定义，

$$
\alpha+d=2.
\tag{13}
$$

令

$$
A_0=2-d,\qquad V=d(2-d)=\frac{U_D(2m-U_D)}{m^2}.
\tag{14}
$$

$V$ 是既刊原单位。完整零点 mean 为

$$
\boxed{\quad c\beta\gamma-V=\frac{E_w}{m^2}.\quad}
\tag{15}
$$

因此有真正普通原单位返回

$$
1=\frac{c\gamma}{V}\,\beta-\frac{E_w}{U_D(2m-U_D)},\qquad
1=\frac{c\beta}{V}\,\gamma-\frac{E_w}{U_D(2m-U_D)}.
\tag{16}
$$

分母全部来自原旧单位。特别地，这不是因为某个新乘法行列式
在泛点非零而声称两个系数可逆。

如果暂把 $m$ 当独立记号，则必须保留第一矩误差。设

$$
L_0=\alpha+d-2,\qquad
Q_0=\alpha^2+2c\beta\gamma+d^2-4.
$$

准确普通身份是

$$
2(c\beta\gamma-V)
=Q_0-L_0(\alpha-d+2).
\tag{17}
$$

本文 (15) 只在已明确的原定义商 (13) 中使用，
不把它误称为独立 $m$ 多项式环中的无误差恒等式。

## 5. 三次原零矩与首一六次的完整差商

现由 (16) 在完整原商中局部化 $\beta$。令

$$
\gamma_*=\frac{V}{c\beta},\qquad
\mathcal J=
\frac{3n}{2}\beta^2+
3h_*\beta(\gamma+\gamma_*)+
j_*(\gamma^2+\gamma\gamma_*+\gamma_*^2).
\tag{18}
$$

原 $P_w=P(U)$ 使用真实 $m=\tau U$。
由 (5)(13)，三次中心矩给完整普通身份

$$
\begin{aligned}
&c\left[\beta^3+\frac{3n}{2}\beta^2\gamma
       +3h_*\beta\gamma^2+j_*\gamma^3\right]
 -6(d-1)V\\
&\hspace{22mm}
=\frac{4P_w}{m^3}
 +6(d-1)\frac{E_w}{m^2}.
\end{aligned}
\tag{19}
$$

又有

$$
\gamma-\gamma_*=\frac{E_w}{m^2c\beta}.
\tag{20}
$$

因此固定首一六次

$$
\boxed{
Q_6(\beta)=
\beta^6+\frac{3nV}{2c}\beta^4
-\frac{6(d-1)V}{c}\beta^3
+\frac{3h_*V^2}{c^2}\beta^2
+\frac{j_*V^3}{c^3}}
\tag{21}
$$

具有以下全部原来源：

$$
\boxed{
Q_6(\beta)=
\frac{4\beta^3}{cm^3}P_w+
\frac{\beta^2}{cm^2}
\left[6(d-1)\beta-\mathcal J\right]E_w.}
\tag{22}
$$

证明只是将 (19) 中 $\gamma$ 换为 $\gamma_*$，其完整
差商为 $c\mathcal J$，然后乘 $\beta^3/c$。
式 (22) 只倒原旧单位；特别地，(5a) 已给 $j_*$ 的准确
原单位来源，故 (21) 的常数 $j_*V^3/c^3$ 也是真单位。

## 6. 原 N(w) 给同一个 beta 的四次，头零全保

定义

$$
\begin{aligned}
\ell_\beta&=(4h_2+\epsilon)(2-d)-2dh_2,\\
\ell_\gamma&=(4h_1+h_2)(2-d)-2dh_1,\\
\mathcal T&=\ell_\gamma+n_{11}\beta
                   +n_{02}(\gamma+\gamma_*).
\end{aligned}
\tag{23}
$$

令 $s_G=2\varphi/c$ 为原 Gram 尺度。真实
$N(U)=s_Gm^2\overline N(W,d)$，故同点四次为

$$
\boxed{
\begin{aligned}
R_4(\beta)={}&n_{20}\beta^4+\ell_\beta\beta^3\\
&+\left[4(2-d)(1-d)+\frac{n_{11}V}{c}\right]\beta^2\\
&+\frac{\ell_\gamma V}{c}\beta+\frac{n_{02}V^2}{c^2}.
\end{aligned}}
\tag{24}
$$

其完整普通原身份是

$$
\boxed{
R_4(\beta)
=\frac{8\beta^2}{cs_Gm^2}N_w
-\frac{\beta}{cm^2}\,\mathcal T E_w.}
\tag{25}
$$

因为 (10) 对 $\gamma$ 的准确差商是 $c\mathcal T/8$，
(20) 便直接给 (25)。$N_w$ 是同一个原二次型在零点
邻值行 $U$ 上的值，不是三个活动节点值的替代。

四次头可以简写为

$$
n_{20}=\frac{n(L+\epsilon)-k}{2}
       =\frac{L^2+4\epsilon+3\epsilon^2}{2}.
\tag{26}
$$

本文未付 (26) 为单位。其全零面、$n_{02}=0$、
任何尚未支付的原边或多项式头相消均完整保留；
$j_*$ 的付款仅使用 (5a) 已列的原单位。

## 7. 准确双向模型与长度范围

先固定既刊原参数、完整三根代数和已经付清的旧单位，
再加 $d$ 与 $\beta$。取

$$
\alpha=2-d,\qquad
\gamma=\gamma_*=\frac{d(2-d)}{c\beta}.
\tag{27}
$$

则 $m=\tau U$ 的定义和 $E_w=0$ 恒成立。由同一普通式，

$$
P_w=\frac{cm^3}{4\beta^3}Q_6,\qquad
N_w=\frac{cs_Gm^2}{8\beta^2}R_4.
\tag{28}
$$

所以在这些准确已付单位的原坐标环内，三个零点条件与
同点 $(Q_6,R_4)$ 双向等价，未删除任何 $\beta$ 或
$\gamma$ 零面：它们已经由 (16) 作为完整原理想的单位支付。

若同时施完整 D 节点条件，$d$ 也没有新自由度。
以原六式稿的归一化 $p_D,n_D,c_D,h_D$ 记号，

$$
p_D-dn_D=c_D-dh_D,\qquad
d=\frac{p_D}{n_D}
\quad\text{mod }(c_D,h_D).
\tag{29}
$$

这里 $n_D$ 是已刊原单位，且
$p_D-2n_D=c^2\Theta/4$，所以 (14) 的单位性与此恢复一致。
该式只在原节点商内使用，不把 $d$ 的任意数值提前代入。

$Q_6$ 首一，故必要环境 $A[\beta]/(Q_6)$ 是自由六元。
准确记

$$
a_4=\frac{3nV}{2c},\quad a_3=-\frac{6(d-1)V}{c},\quad
a_2=\frac{3h_*V^2}{c^2},\quad a_0=\frac{j_*V^3}{c^3}.
$$

(5a) 付 $a_0$ 为单位，而普通恒等式

$$
1=-\frac{\beta}{a_0}
 [\beta^5+a_4\beta^3+a_3\beta^2+a_2\beta]
 +\frac{Q_6}{a_0}
\tag{30}
$$

在这个六元环境内直接恢复 $\beta^{-1}$。
$\gamma_*=V/(c\beta)$ 也随之恢复。因此只就
$\beta,\gamma$ 两个新插值坐标而言，所需局部化没有扩大
这个自由六元环境。

这里 $A$ 可明确取为既刊的原三根/权参数环，局部化所有旧
权单位及原纯参数 $p_i,n_i,p_D,n_D$ 的单位像，再保留已刊
尺度 $\lambda_G=m/s_G$。该尺度本身为单位；若从纯权环
另恢复尺度，则仍是既刊的完整三次尺度环境，不混入六这个数。
(29) 使 $d=p_D/n_D$ 落在这个准确基环上。

在加完整活动节点 $H_i$ 后，其余邻值单位像也不会造成
未知局部化问题。确实，令 $W_i=W(w_i)$，则

$$
h_i=n_i+\lambda_G^3W_i^2,\qquad
1=-\frac{\lambda_G^3W_i}{n_i}\,W_i+\frac{h_i}{n_i}.
\tag{31}
$$

所以各 $U_i/m=W_i$ 的逆由原 $H_i$ 和旧 $n_i$ 单位
普通恢复；$d$ 的逆已在 (14)(29) 保留。
于是加全部原活动节点及 $R_4$ 后的归一化邻值核心，确是
上述六元环境的商，作为准确参数/尺度基环的模至多六生成。
其余十一 $H$、最高物理恒等式和 rank 条件仍须施加；
此处不把仅六个模生成元误作六维自由代数。

若只保留零点 $(Q_6,R_4)$ 而又另沿其它尚未付清的像
局部化，就不能据一般局部化自动有限；在那个较弱范围只保
固定参数几何纤维的长度至多六。原三根标签与尺度分开计数，
不宣称整个参数图或完整物理 critical 代数已有限。

本文给出的是新增单位和一个精确的原零点低次接口，
没有执行新程序，没有恢复任何冻结计算，也没有宣称
整个唯一单点半权分支或 ISP 已完成。

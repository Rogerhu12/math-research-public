# unit211 的 Z=2、−6：活动简单零根的真实分歧排除另一活动零值

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。  
作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。

**状态：完整纯证明；零数学程序执行。** 在当前真实支撑 $2A+B+C+Z$ 上，设 $Z=2$ 或 $-6$，一个简单活动点 $B=T$ 是 $U$ 的简单零根，并且真实四坐标在 $T$ 分歧。本篇证明另一个简单活动点 $C$ 不能是另一个零根 $S$，并以普通原身份支付
$$
\boxed{U(C)\text{ 为单位}.}
\tag{1}
$$
该结论保持一般双点迹系数 $a_{\rm tr}$。它不是将旧 $a=h=0$ 模型、旧 W 图或旧四阶零点 $4Z+B$ 的 $k$ 单位迁入新的三阶零点图。

这里不假设四坐标在 $S$ 分歧，也不需要五坐标光滑、节点或 cusp 的额外类型条件。全部原 $P/N$、均值及物理尺度继续保留；本篇只付 (1)，不宣称整个关联图为空。

## 1. 同一点原坐标与固定二次域

沿用原 U-atlas、真实固定六维核、原四列及真实双点导数列。规范来源为：

- [原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [全局左核与真实五次图](R150-appendix-unit211-global-bidegree-nine-six-and-all-kernel-finite-zero-support.md)，blob ac97bf50bfa4477633098ea31c2e4bbc44620897；
- [两个简单根的完整分歧排除](R150-appendix-unit211-Z-two-minus-six-both-simple-zero-roots-cannot-ramify-and-smooth-five-coordinate-genus-two-exclusion.md)，blob 65f4f85462793176b192430edde6be95d50b44c9；
- [五坐标 cusp 与活动简单零根的完整原排除](R150-appendix-unit211-Z-two-minus-six-five-coordinate-cusp-active-simple-zero-and-entire-genus-two-exclusion.md)，blob bf79160aab8b004f59bc5379f4f573d442847b71。

后两篇的整图结论不作为本篇所需假设；本篇仅使用同一固定核与真实列来源。

固定
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},\qquad
v(x)=(1,x,\ldots,x^5)^{\mathsf T}.
\tag{2}
$$
记
$$
k_t(x)=v(t)^{\mathsf T}Kv(x)=(x-t)^2h_t(x),
$$
$$
h_t(x)=-(1+t)x^3+(5+3t+3t^2)x^2
+(-22t+3t^2-t^3)x+5t^2-t^3.
\tag{3}
$$
两个原零值极式为
$$
k_2(x)=(x-2)^3(-3x^2+17x-6),\qquad
k_{-6}(x)=(x+6)^3(5x^2+65x+66).
$$
在完整二次常数代数中写为
$$
\begin{array}{c|c|c|c}
Z&q_Z(T)&S&\ell_Z\\ \hline
2&3T^2-17T+6&17/3-T&-3\\
-6&5T^2+65T+66&-13-T&5
\end{array}
$$
$$
\mathcal K_Z=\mathbb Q[T]/(q_Z),\qquad
k_Z(x)=\ell_Z(x-Z)^3(x-T)(x-S).
\tag{4}
$$
判别式 $217,2905$ 非平方，故 $\mathcal K_Z$ 是真正的 QQ 二次域。它包含两个共轭根，后文不挑选特征零嵌入。$T-S,T-Z,S-Z$ 为整个域中的单位。

当前真实四坐标 $q$ 来自支撑 $2A+T+C$；其核为 $g,xg$，其中
$$
g(x)=a_A(x)^2(x-T)a_C(x).
$$
$a_A,a_C$ 是齐次一次式。原支撑差、$U(A)$、$U_0$ 和全部真实列尺度按既刊原图局部化。$A,C=\infty$ 仍按齐次容量处理。

## 2. 真实活动 T 分歧及完整一次因子

在同一点加入真实分歧
$$
q'(T)-\beta q(T)=0.
\tag{5}
$$
对应完整极式为
$$
F_T(x)=k_T^{(1)}(x)-\beta k_T(x)
=(x-T)\{\mathcal H_T(x)-\beta\mathcal B_T(x)\},
$$
$$
\mathcal B_T=(x-T)h_T,\qquad
\mathcal H_T=-2h_T+(x-T)\dot h_T.
\tag{6}
$$
$\dot h_T$ 总是先对普遍参数求导再代 $T$。

原核表示是
$$
F_T=l(x)g,\qquad
\mathcal H_T-\beta\mathcal B_T
=l(x)a_A^2a_C.
\tag{7}
$$
这里完整保留一次式 $l$。不能把 $\mathcal H_T-\beta\mathcal B_T$ 擅自认作 $g$，也不能预先假定 $l$ 的头或根为单位。

式 (5) 在真实 $A$ 两列和 $C$ 列上的普通读数给
$$
(\mathcal H_T-\beta\mathcal B_T)(A)=0,\qquad
(\mathcal H_T-\beta\mathcal B_T)'(A)=0,\qquad
(\mathcal H_T-\beta\mathcal B_T)(C)=0.
\tag{8}
$$
从 $F_T$ 去掉 $x-T$ 只用 $A-T,C-T$ 的旧支撑单位和乘积差商。$A=\infty$ 时，前两式正是二元四次极式的最高两系数；无穷远不是提前删去的图。

## 3. C=S 整面固定真实斜率

现在只为证明 (1)，在同一原环中加入 $C=S$。它是一个精确闭面，允许原厚度；不把 $C-S$ 当作预先可逆。

令
$$
b_T=\mathcal B_T(S),\qquad
\beta_0=\frac{\mathcal H_T(S)}{b_T}.
\tag{9}
$$
$b_T$ 是整个 $\mathcal K_Z$ 的非零元素，因而为单位。第 5 节在合法剩余映射下分别给 $b_T=4,12$，已足以证明它在 QQ 二次域中非零；也可由
$(S-T)b_T=k_T(S)$ 及固定原配对常数直接支付。

由 (8) 的最后一个值，
$$
b_T(\beta-\beta_0)
=-(\mathcal H_T-\beta\mathcal B_T)(S).
\tag{10}
$$
所以这里的 $\beta_0$ 来自同一原分歧读数，没有另选一个不相容的斜率。

定义固定四次式
$$
F_0(x)=\mathcal H_T(x)-\beta_0\mathcal B_T(x).
$$
其 $S$ 值恒零；普通首一长除给真实三次
$$
F_0(x)=(x-S)Q_T(x),\qquad \deg Q_T\le3.
\tag{11}
$$
完整原误差是
$$
F_0=(\mathcal H_T-\beta\mathcal B_T)
+(\beta-\beta_0)\mathcal B_T.
\tag{12}
$$
因此原 $A$ 两 jet 给
$$
Q_T(A)=0,\qquad Q'_T(A)=0.
\tag{13}
$$
准确返回为
$$
(A-S)Q_T(A)=F_0(A),
$$
$$
(A-S)^2Q'_T(A)=(A-S)F'_0(A)-F_0(A).
\tag{14}
$$
在该闭面上 $A-S=A-C$ 是原支撑单位。两个右端再由 (10)、(12) 返回 (8) 的三个原读数。

式 (13) 没有仅按几何解释“$A$ 是一个重根”；它是完整普通理想中的两条值等式，故保留临界和位置的所有幂零厚度。

## 4. 整二次域中的真实三次无重根

下面证明
$$
\boxed{(Q_T,Q'_T)=\mathcal K_Z[x].}
\tag{15}
$$
同时支付 $Q_T$ 的三次头，故 (11) 的四次头是整个常数域的单位。

设 $d_Z(T)$ 为实际容量 $3+2$ 的 Sylvester 行列式。第 5 节的两条纸面短除分别在一个有定义的模十七剩余映射下给其非零像。所以 $d_Z(T)$ 不可能是 QQ 二次域中的零元素。因为 $\mathcal K_Z$ 是域，它在整个域上是单位。

取固定五阶 Sylvester 矩阵的伴随，有
$$
A(T,x)Q_T+B(T,x)Q'_T=d_Z(T).
$$
再取在 $\mathbb Q$ 基 $1,T$ 上乘 $d_Z(T)$ 的二阶矩阵伴随，并作 $q_Z$ 余商，得到
$$
a(T)d_Z(T)+b(T)q_Z(T)=c,\qquad c\in\mathbb Q^\times.
\tag{16}
$$
合成后即是整个 QQ 二次域、全 $x$ 上的普通单位身份 (15)。$c$ 的模十七像不必非零；其非零来自 QQ 二次域中的乘法单射。

这一步没有执行矩阵或结式，也没有把某一个模十七根当成原根。单个剩余映射只用来证明已定义的代数数不等于零；随后所有特征零共轭根、所有三次根及原重数都由 (16) 同时支付。

## 5. 两个显示的完整短除证书

普遍四次的系数为
$$
\begin{aligned}
\mathcal H_T(x)&=-x^4+(5+9T)x^3
+(-32-3T-15T^2)x^2\\
&\quad+T(76-15T+5T^2)x+5T^2(T-4),\\
\mathcal B_T(x)&=-(1+T)x^4+(5+4T+4T^2)x^3
+(-27T-4T^3)x^2\\
&\quad+T^2(T^2-4T+27)x+T^3(T-5).
\end{aligned}
\tag{17}
$$
下列全由 (17) 普通代入与纸面短除给出。

### 5.1 Z=2，模十七 T=7、S=10

此剩余映射中
$$
\mathcal H=-x^4+11x^2-x+4,\qquad
\mathcal B=9x^4+8x^3+3x^2+6x+6.
$$
真实读数为
$$
\mathcal H(10)=2,\qquad \mathcal B(10)=4,\qquad \beta_0=9.
$$
完整普通因式是
$$
\mathcal H-9\mathcal B
=(x-10)(3x^3+9x^2+6x+5).
\tag{18}
$$
三次头 $3$ 和导数头 $9$ 都是模十七单位。正规化为
$$
q=x^3+3x^2+2x+13,\qquad q'/3=x^2+2x+12=:d.
$$
普通短除给
$$
q=(x+1)d+(5x+1),\qquad d(10)=13.
\tag{19}
$$
$10$ 是 $5x+1$ 的根，所以 (19) 是完整多项式互素证书，不是只检验有限个原根。

### 5.2 Z=−6，模十七 T=1、S=3

此时
$$
\mathcal H=-x^4+14x^3+x^2+15x+2,
$$
$$
\mathcal B=15x^4+13x^3+3x^2+7x+13.
$$
真实读数为
$$
\mathcal H(3)=13,\qquad \mathcal B(3)=12,\qquad \beta_0=11.
$$
完整因式是
$$
\mathcal H-11\mathcal B
=(x-3)(4x^3+2x^2+8x+13).
\tag{20}
$$
三次及导数头 $4,12$ 均保度。正规化为
$$
q=x^3+9x^2+2x+16,\qquad q'/3=x^2+6x+12=:d.
$$
普通短除为
$$
q=(x+3)d+(6x+14),\qquad d(9)=11.
\tag{21}
$$
$9$ 是该一次余式的根，因此整个模十七多项式理想为单位。

两次短除的最高次数完全保持，(18)、(20) 的四次头也非零。所以本节同时验证了第 3–4 节所有固定常数域分母有定义，以及固定 $3+2$ 行列式非零的严格来源。

## 6. 无穷远与从闭面到单位的普通回升

若 $A=\infty$，原 (8) 要求 $F_0$ 的最高两系数为零；但第 4–5 节已经支付其四次头为整个常数域单位。因此该面直接有普通单位返回。这个论证不反可变的 $A$ 坐标，也保留四次降头是否可能的原判断。

在有限 $A$ 图，把 (16) 的普通 (15) 代入 (13)，再用 (10)、(12)、(14)，立即得到
$$
1\in(I_{\rm orig},C-S).
\tag{22}
$$
所有分母仅有固定 QQ 二次域单位、旧支撑单位及该闭面上等于旧支撑的 $A-S$。后一项的全环回升可完全普通处理：先将 (14) 的分母正乘清除，返回 $(A-S)^N$；再用
$$
A-S=(A-C)+(C-S)
$$
的二项式差商，把它替为旧单位 $(A-C)^N$ 模 $(C-S)$。这给 (22) 的真实原环身份，不是先在一个额外开图证明再忘记其补面。

有限与无穷远两个 $A$ 图使用实际齐次坐标开覆盖。各图的普通证书在原射影单位坐标对上合成，因而没有遗漏跨图或非约化厚度。

还可将 $C-S$ 的原回代直接写成
$$
F_0(S)
=(\mathcal H_T-\beta\mathcal B_T)(C)
-(C-S)\frac{(\mathcal H_T-\beta\mathcal B_T)(C)
-(\mathcal H_T-\beta\mathcal B_T)(S)}{C-S}
+(\beta-\beta_0)b_T,
$$
其中差商本来就是普通多项式；左端恒零。故 (10) 与全部后续乘子均来自同一实际 $C$ 值及 $C-S$，不是取约化支集后另造关系。

在原商中，(22) 精确表示 $C-S$ 有普通逆。结合 $C-T,C-Z$ 的旧支撑单位与 (4)，得到 $k_Z(C)$，因而真实 $U(C)=\gamma_Zk_Z(C)$ 为单位。若 $C=\infty$，二元五次 $k_Z$ 的最高系数分别是 $-3,5$，本来就是常数单位；这一边界也已完整覆盖。

## 7. 对原物理模型的准确加强

在 U-atlas 的一般迹代数
$$
\tau(z)=a_{\rm tr}z_0+z_1+bz_B+cz_C,\qquad
V=U/U_0=(1,w,h,k),
$$
本篇同一点的 $B=T$ 真实活动分歧图现在严格支付
$$
h=0,\qquad k\in R^\times.
\tag{23}
$$
(23) 的 $k$ 来源是新三阶零图的普通位置排除，不是旧 $4Z+B$ 图的支撑读数。

$a_{\rm tr},b,c,\lambda,w$ 仍须满足同一原三矩和完整 $P/N$/mean；本文没有把 $a_{\rm tr}$ 设为零，没有反 $k-1$、$k-2\lambda$ 或任何新的物理头。它也不将原矩的约化 $h=k=0$ 层当作全部临界厚度；该完整闭面已经通过 (22) 一并被排除。

因此尚开节点类型可以在真正同一点的 $h=0,k\ne0$ 原模型中继续处理，保一般迹、真实尺度和全部原梯度。所有固定常数检验、差商、伴随和厚度回升均为纯证明；没有数学执行，也没有重启任何冻结尾。

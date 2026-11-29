# R12 后续：规范首半值域中的显式外部来源、严格非闭表示像与原图核心

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：本文全部断言均已证明。** 从已经构造的同一原 dyadic 来源 $W,Z$ 出发，本稿将其真一次除商实现为一个有界外部交换子，给出规范表示像之外的明确算子及真实半值域图核心。旧 $W$ 的非整除、$W^2=C^2Z$ 与最大闭域不作为新结论重复登记。这里的有界外部平方根针对 $\rho_C(Z)$，不是 $\rho_C(C)$；原平方根仍未构造。

依赖[规范极分解模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)、[完整外部交换子](R12-appendix-polar-half-range-full-commutant-and-bounded-strong-transport.md)、[原 dyadic 平方整除及闭稳定域](R12-appendix-explicit-dyadic-square-divisibility-and-new-closed-stable-commuting-domain.md)。原权与 ruler 幂范数使用 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md)。

## 1. 固定 $P=C$ 的真实规范模型

固定原 Haar 尾 $C=A^{(m_0)}$，记
$$
w(y)=a_{v_2(y)},\qquad a_j=\alpha_{m_0+j},\qquad c=a_0,
\qquad (Uf)(y)=f(y-1).
$$
$y=0$ 的权值取零，只影响零测集。于是
$$
C=M_wU,\qquad |C^*|=M_w.
$$
在规范构造中实际选定分母 $P=C$，得到
$$
X=|C^*|^{1/2}=M_{\sqrt w},\qquad
CX=XT.
$$
$X$ 单射且稠密像。直接作用于原函数给出有界算子
$$
\boxed{(Tf)(y)=\sqrt{w(y)w(y-1)}\,f(y-1).}
\tag{1}
$$
这就是同一个 $T_C=\rho_C(C)$，不是删去 carry 的近似。原矩形转置还给
$$
X^\top=XU,\qquad XX^\top=C,\qquad X^\top X=T.
\tag{2}
$$
原完全收缩单射表示与来源映射记为
$$
\rho=\rho_C:\{C\}'\to\{T\}',\qquad
FX=X\rho(F),\qquad
\Xi(R)=XRX^\top.
\tag{3}
$$
已经付费的同源身份包括
$$
\Xi(\rho(F))=CF,\qquad \|\,\rho(F)\,\|\le\|F\|.
\tag{4}
$$

## 2. 相邻两个原路径的精确幂范数

置
$$
\beta_n=\|C^n\|=\prod_{s=1}^n a_{v_2(s)},\qquad \beta_0=1.
$$
由 (1)，若
$$
W_n(y)=\prod_{r=0}^{n-1}w(y-r),
$$
则
$$
(T^nf)(y)=\sqrt{W_n(y)W_n(y-1)}\,f(y-n).
\tag{5}
$$
因此其范数是 (5) 中实际乘子系数的本质上确界。

**引理 2.1。** 对每个 $j\ge1$、$D=2^j$，
$$
\boxed{\|T^{D-1}\|=\beta_{D-1}\sqrt{\frac{a_j}{c}}.}
\tag{6}
$$

证明：考虑两个长度 $D-1$ 的相邻路径
$y,y-1,\ldots,y-D+2$ 与 $y-1,\ldots,y-D+1$。其并集是 $D$ 个连续二进整数，模 $D$ 恰各出现一次。设其中唯一的 $D$ 倍数具有赋值 $t\ge j$；除零测点外 $t$ 有限。并集上的权积为
$$
W_D(y)=\beta_{D-1}a_t.
$$
两条路径的共同部分各计两次，两个端点只计一次，所以
$$
\sqrt{W_{D-1}(y)W_{D-1}(y-1)}
=
\frac{\beta_{D-1}a_t}
{\sqrt{w(y)w(y-D+1)}}.
\tag{7}
$$
两端点相差奇数 $D-1$，其中一个为奇数，权为 $c$。

若 $D$ 倍数是一个端点，(7) 等于
$\beta_{D-1}\sqrt{a_t/c}\le
\beta_{D-1}\sqrt{a_j/c}$。
若它位于内部，另一偶端点的赋值 $k<j$，其权为 $a_k\ge a_j\ge a_t$。于是
$$
\frac{a_t}{\sqrt{ca_k}}
\le\sqrt{\frac{a_j}{c}}.
$$
这证明统一上界。选择 $D$ 倍数在端点且其赋值恰为 $j$ 的原柱集合，测度为正，并在其上达到该上界，得到等号。证毕。

特别地，原范数为一的同源序列满足
$$
\left\|\frac{C^{2^j-1}}{\beta_{2^j-1}}\right\|=1,
\qquad
\left\|\rho\!\left(\frac{C^{2^j-1}}{\beta_{2^j-1}}\right)\right\|
=\sqrt{\frac{a_j}{c}}\longrightarrow0.
\tag{8}
$$
这里没有把正相似换成酉相似；(6) 正是实际几何平均权的范数。

## 3. 旧同源除商在新模型里绝对收敛

沿用旧平方整除稿的原符号
$$
b_j=\frac{2^{-j}}{\beta_{2^j-1}\sqrt{a_j}}\quad(j\ge1),
\qquad
W=\sum_{j\ge1}b_jC^{2^j}.
\tag{9}
$$
该稿已经完整证明：$W\ne0$，(9) 在原范数中绝对收敛，
$$
W\notin C\{C\}',\qquad W^2=C^2Z,
\tag{10}
$$
其中同一个 $Z$ 是全部对角项与全部交叉项
$$
Z=\sum_j b_j^2C^{2^{j+1}-2}
 +2\sum_{i<j}b_ib_jC^{2^i+2^j-2}
\tag{11}
$$
的绝对范数和。本稿不更改这些参数或来源。

现在定义外部真实算子
$$
\boxed{R=\sum_{j\ge1}b_jT^{2^j-1}.}
\tag{12}
$$
由 (6)，每项范数恰为 $2^{-j}/\sqrt c$，故
$$
R\in\overline{\mathbb C[T]}^{\|\cdot\|}\subset\{T\}',
\qquad \|R\|\le c^{-1/2}.
\tag{13}
$$
$R$ 是有界算子，(12) 不再是未经支付的形式一次除法。

对每个有限和，(2)--(4) 给
$$
X T^{2^j-1}X^\top=C^{2^j}.
$$
利用 (9)、(12) 的范数收敛，得到
$$
\boxed{\Xi(R)=XRX^\top=W.}
\tag{14}
$$
再将 (12) 的同一个有限和平方，恰等于 $\rho$ 作用于 (11) 的相应有限双和。原全部交叉项已绝对收敛，$\rho$ 收缩，因此
$$
\boxed{R^2=\rho(Z).}
\tag{15}
$$
(14) 也证明 $R\ne0$。

$R$ 仍拟幂零。事实上，$T$ 拟幂零，而其范数闭的有单位多项式代数的每个字符都在 $T$ 取值零；(12) 的每个有限和常数项为零。因此该代数内 $R$ 的谱为 $\{0\}$，其原有界算子谱同样为 $\{0\}$。这里不宣称 $R$ 或 $Z$ 单射、稠密像。

## 4. 原表示像确实严格且不范数闭

**定理 4.1。** 对固定的实际 $P=C$，$\rho_C(\{C\}')$ 在 $\{T_C\}'$ 中不是范数闭的，并且 (12) 是其范数闭包内、其像外的明确元素。

证明：(12) 的每个有限和都是原有限多项式
$\sum_{j\le M}b_jC^{2^j-1}$ 的 $\rho$ 像。若 $R=\rho(F)$ 对某个真实有界 $F\in\{C\}'$ 成立，则 (4)、(14) 给
$$
W=CF,
$$
违反旧 (10)。故 $R$ 不在像中。证毕。

因此完整外部交换子中的新来源不是只有抽象强闭包存在性；(12) 确给了同一原参数的有界非局部来源。(8) 同时给该表示不可能有统一有界逆的具体范数见证。

还有一个直接的原正向来源。对每个固定 $\lambda\ne0$，
$$
P_\lambda=\lambda C+W
=X(\lambda I+R)X^\top.
\tag{16}
$$
由于 $R$ 拟幂零，$\lambda I+R$ 是实际有界单位。$X,X^\top$ 准亲和，故 $P_\lambda$ 准亲和，并且
$$
P_\lambda\notin C\{C\}'.
\tag{17}
$$
否则减去 $\lambda C$ 就违反 (10)。(16) 的半值域费用不超过
$|\lambda|+c^{-1/2}$。这给出每个 $\lambda\ne0$ 的实际非整除准亲和分子；不把 $\lambda\to0$ 的范数极限据此称为准亲和。

## 5. 实际半值域是旧闭算子的图核心

沿用旧稿真正的最大自然闭域
$$
\mathcal D=\{h:Wh\in\operatorname{Ran}C\},\qquad
Lh=C^{-1}Wh.
\tag{18}
$$
旧稿已经证明：$L$ 闭、稠密定义，
$\operatorname{Dom}L^2=\mathcal D$、$L^2=Z|_{\mathcal D}$，
且 $\operatorname{Ran}C$ 是其图核心。

(2)、(14) 与 $RT=TR$ 给全域有界等式
$$
WX=XRX^\top X=XRT=XTR=CXR.
$$
因此
$$
\boxed{\operatorname{Ran}X\subset\mathcal D,\qquad LX=XR.}
\tag{19}
$$
这是实际值域包含，不是闭包包含。又由 $C=XX^\top$，
$$
\operatorname{Ran}C\subset\operatorname{Ran}X\subset\mathcal D.
$$
原 $\operatorname{Ran}C$ 的图核心性质立即使 $\operatorname{Ran}X$ 也是 $L$ 的图核心。

在旧实际图 Hilbert 空间
$E=(\mathcal D,\|h\|_E^2=\|h\|^2+\|Lh\|^2)$ 上，映射
$$
\mathcal J:H\to E,\qquad \mathcal Ju=Xu
$$
因 (19) 真有界，且
$$
\|\mathcal J\|\le\sqrt{1+c},\qquad
\mathcal JT=C_E\mathcal J,\qquad
\mathcal JR=L_E\mathcal J.
\tag{20}
$$
它单射并有稠密像，因为 (19) 的像是图核心。故 (20) 是完整同源的准亲和运输，而不是先假定共同域。

## 6. 新来源与原目标的准确区别

本文付清了一个有界外部算子 $R$、原来源 $\Xi(R)=W$、
严格非闭的表示像，以及真实半值域图核心。平方目标始终为同一个 $\rho_C(Z)$。
旧 $W^2=C^2Z$ 没有被改写成 $W^2=C^3$，(15) 也没有被改写成 $R^2=T_C$。

尤其 (18) 仍含 $\operatorname{Ran}C$，旧兼容喷射论证已经排除把该域作为原 $C$ 的稳定平方根域。本稿不重新开放这一已排域。实际原目标仍是适当平坦分母的同源 $Y^2=CP^2$，或其它真正的普通不变格来源。

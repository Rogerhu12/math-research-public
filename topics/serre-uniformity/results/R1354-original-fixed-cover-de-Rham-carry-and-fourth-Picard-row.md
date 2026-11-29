# R1354　原固定三挠盖的有界 de Rham 余项、准确迹及第四槽的 carry

2026-11-29。**已证明。** 本文继续 R1344、R1348 的同一个固定盖及原 Picard 方向。新增的是：原 $e=0$ 时，$F_2\omega_1$ 的有界原函数之外那条 $\omega_4$ 余项不仅必须保留，其系数还是一个准确的全素数单位。证明使用原三挠盖的函数迹，不用有限点计算或一般纤维配对的非退化性。最后将此余项完整送入原 $K_4$；两个剩余系数的相消尚未排除。

## 1. 原坐标与指定两个基类

保持
$$
p=6N+5>37,\qquad m=3N+2,\qquad T=X^3,
$$
$$
D:\ Y^2=X^3+4,\quad Z^2=X^3+16,\qquad W=YZ.
$$
令
$$
C':\quad W^2=(X^3+4)(X^3+16),\qquad
\omega_3=\frac{dX}{W},\quad\omega_4=\frac{X\,dX}{W}.
$$
$C'$ 是 R1344 的实际亏格二商，且已由该篇的素于 $p$ 分解证明 superspecial。沿 R1348，
$$
F_1=\frac{XYA(T)}4,\qquad F_2=\frac{XZP(T)}{16},
\qquad dF_1=\omega_1=\frac{dX}{Y},\quad dF_2=\omega_2=\frac{dX}{Z}.
$$
这里 $A(T)=P(4T)$，且
$$
P(T)=\sum_{i=0}^N p_iT^i,\quad p_0=1,\qquad
p_i/p_{i-1}=-\frac{6i-1}{16(6i+2)}.
\tag{1354.1}
$$
特别 $p_N$ 是单位。

指定实际微分及两个固定代表
$$
\alpha=F_2\omega_1
=\frac{X(T+16)P(T)}{16W}\,dX,\qquad
\eta_0=\omega_4,\qquad \eta_1=\frac{X^4\,dX}{W}.
\tag{1354.2}
$$
本文的 $a,b$ 始终是相对于这两个代表的系数；不更换 gap 基后保留旧数值。

## 2. 完整有界空间与唯一分解

考虑
$$
\mathcal V=\left\{\frac{XQ(T)}W\,dX:\deg Q\le N+1\right\}.
$$
在 $C'$ 的两个无穷点，这些微分只含极阶为 $3j$ 的项，最大为
$3N+3=m+1<p$，没有留数。其负次主部的原函数均只需除以小于 $p$ 的非零整数，因此给出同一 de Rham 类，没有隐含的 $p$ 阶主部选择。

直接微分得到
$$
d\!\left(X^2W R_b(T)\right)
=\frac XW\,\mathcal L_bR_b(T)\,dX,
$$
$$
\mathcal L_b=
3T(T+4)(T+16)\partial_T+(5T^2+70T+128).
\tag{1354.3}
$$
当 $\deg R_b\le N-1$ 时，最高项从次数 $j$ 到次数 $j+2$ 的系数为
$3j+5$，$0\le j\le N-1$；这些数均为单位，最大为 $m$。
从最高次向下消元，得到准确直和
$$
\mathcal V=
d\!\left(X^2W\,\mathbf F_p[T]_{\le N-1}\right)
\oplus \mathbf F_p\eta_0\oplus\mathbf F_p\eta_1.
\tag{1354.4}
$$
故存在唯一的 $R_b,a,b$ 使
$$
\boxed{\quad
\alpha=dH_b+a\eta_0+b\eta_1,\qquad
H_b=X^2W R_b(T),\quad\deg R_b\le N-1.
\quad}
\tag{1354.5}
$$
所有系数都在 $\mathbf F_p$。等价的有限多项式式为
$$
\mathcal L_bR_b+a+bT=(T+16)P/16.
\tag{1354.6}
$$
比较最高次还给
$$
[T^{N-1}]R_b=\frac{p_N}{16m}=-\frac{p_N}{8}.
\tag{1354.7}
$$

还须说明原 Cartier 条件确实杀 $b$，而非杀掉整个余项。$\eta_0$ 是全纯形式。
$\eta_1$ 在两个无穷点 $W\sim\pm X^3$ 的主原函数为
$\pm X^2/2$；与 $\omega_3$ 的总主部留数准确为
$$
\sum_{\infty_\pm}\operatorname{Res}\left(\frac{\pm X^2}{2}\omega_3\right)
=-1.
\tag{1354.8}
$$
所以 $\eta_1$ 的 de Rham 类不在 Hodge 子空间。具体地，光滑曲线的局部 étale 参数 $t$ 给 $\ker d=\mathcal O^p$，且 $\Omega^1/d\mathcal O$ 在 Frobenius 底环上由 $t^{p-1}dt$ 生成，故局部 Cartier 将其认作 $\Omega^1_{C'^{(p)}}$。[共轭谱序列的一次正合列](https://stacks.math.columbia.edu/tag/0FM6) 与曲线的 $H^2(\mathcal O)=0$ 因而给
$
0\longrightarrow H^1(C'^{(p)},\mathcal O)\longrightarrow H^1_{\rm dR}(C')\xrightarrow{\mathcal C}H^0(C'^{(p)},\Omega^1)\longrightarrow0.
$
其 Cartier 核维数为二；$C'$ superspecial 意味着其整个二维 Hodge 子空间都在该核内，故核准确等于 Hodge 子空间。因此
$$
\mathcal C(\eta_0)=0,\qquad \mathcal C(\eta_1)\ne0.
\tag{1354.9}
$$
这里也可从指数直接看到 $\mathcal C(\mathcal V)\subset\mathbf F_p\omega_3'$：提出 $W^{-p}$ 后，分子次数小于 $4p-1$，且指数均为 $1\bmod3$，只可能读 $p-1$ 槽。上面的留数证明支付该槽不是零泛函。

此 gap 与原 $e$ 还有准确的比例，而非只有零性。置
$
\kappa_{\rm gap}
=[T^{2N}]\big((T+4)(T+16)\big)^m\in\mathbf F_p^\times,
\qquad
\mathcal C(\eta_1)=\kappa_{\rm gap}\omega_3'.
$
其单位性由 (1354.8)–(1354.9) 已证明。R1322 (1322.2) 在原 $\mu=0,j=1$，
用 $t_0=0,t_1=e$，准确给
$\mathcal C(H\nu)=eu'$、$\mathcal C(Hu)=-e\nu'$。
原 $u=-(\omega_2+2s\omega_3)/2$、
$\nu=-(\omega_2-2s\omega_3)/2$ 满足
$u+\nu=-\omega_2$，而目标上
$u'-\nu'=-2s^p\omega_3'=2s\omega_3'$。
所以
$\mathcal C(H\omega_2)=-2se\,\omega_3'$。
再用 R1348 的完整 $H=(\delta/2)F_1+(2Y/X)^p$、
$\mathcal C(\omega_2)=0$ 及 $d(F_1F_2)$，得到
$
\boxed{\quad
\mathcal C(\alpha)=\frac{4se}{\delta}\omega_3',
\qquad
b=\frac{4se}{\delta\kappa_{\rm gap}},
\qquad
e=0\Longleftrightarrow b=0.
\quad}
\tag{1354.10}
$
其中 $s^2=-3,s^p=-s$ 是原规范；$se\in\mathbf F_p$，
与 (1354.5) 的 $\mathbf F_p$ 系数一致。
这一步仍保留 $a\omega_4$，没有把 Cartier 为零当作有界全局恰当性。

## 3. 原三挠盖的完整函数迹

使用 R1344 的实际 étale 三次映射
$$
\pi:D\longrightarrow C_0,\qquad
R=Z/X,\quad
V=Y(X^3-32)/X^3,\qquad V^2=R^6-108.
\tag{1354.11}
$$
这里 $R$ 是原亏格二曲线的坐标，不能与 (1348.6) 的条件多项式混淆。
同一映射上
$$
\omega_1=2R\,dR/V,\qquad
\omega_4=2\,dR/V,\qquad
\omega_3=2\,dR/(VX).
\tag{1354.12}
$$
$X$ 满足
$$
X^3-R^2X^2+16=0.
$$
因此
$$
\operatorname{Tr}_\pi\omega_2
=\frac1R\,d\log\operatorname{Nm}_\pi X=0.
$$
又 $F_2=R X^2P(X^3)/16$，故其迹是次数至多 $p$ 的奇多项式，导数为零。
Newton 递推表明 $\operatorname{Tr}X^j$ 的最高项为 $R^{2j}$（$j\ge1$）；
最高项只来自 $p_NX^{3N+2}$。从而完整地得到
$$
\boxed{\quad \operatorname{Tr}_\pi F_2=\frac{p_N}{16}R^p.\quad}
\tag{1354.13}
$$
这不是只比较最高 Laurent 系数：导数为零及次数界已排除所有其余项。

函数 $H_b$ 在 $\pi$ 上方的所有有限点正则，故迹属于
$\mathbf F_p[R,V]/(V^2-R^6+108)$。反转 $Y$ 使其关于 $V$ 为奇，反转 $Z$ 使其关于 $R$ 为奇；
$X\mapsto\zeta X$ 又使它的 $R$ 指数为 $1\bmod3$。因此
$$
\operatorname{Tr}_\pi H_b=RV\,K(R^6).
\tag{1354.14}
$$
其无穷极阶至多 $6N+4=p-1$，所以 $\deg K\le N$。
所有有限点和两个无穷分支都已纳入这一极界。

Newton 的第三幂给 $\operatorname{Tr}X^3=R^6-48$，于是
$$
\operatorname{Tr}_\pi\eta_0=6\,dR/V,
$$
$$
\operatorname{Tr}_\pi\eta_1
=2(R^6-48)\,dR/V
=\frac12d(RV)-42\,dR/V.
\tag{1354.15}
$$
此处 $42$ 不能删掉；它确定下面的 $a-7b$，且在 $p>37$ 范围无需反除它。

## 4. 准确的 carry 单位

对 (1354.5) 取实际函数/微分迹，置
$$
s=R^6,\qquad \widetilde K=K+b/2.
$$
由 (1354.12)–(1354.15) 得
$$
(4s-108)\widetilde K+6s(s-108)\widetilde K'
=\frac{p_N}{8}s^{N+1}-6(a-7b).
\tag{1354.16}
$$
写 $\widetilde K=\sum_{j=0}^N k_js^j$。逐系数为
$$
k_N=-p_N/8,\qquad
(6j-2)k_{j-1}=108(6j+1)k_j\quad(1\le j\le N),
\qquad a-7b=18k_0.
\tag{1354.17}
$$
第一式使用 $6N+4=-1\bmod p$。所有 $6j-2,6j+1$ 及 $108$ 都是单位。
因而不带任何非零假设的完整源身份为
$$
\boxed{\quad
a-7b
=-\frac94\,p_N108^N\,\frac{(7/6)_N}{(2/3)_N}
=-\frac94\,\frac{(-27/4)^N}{\binom mN}
\ \in\mathbf F_p^\times .
\quad}
\tag{1354.18}
$$
末式用两个准确反序：
$$
(7/6)_N/(2/3)_N=(-1)^N,\qquad
(5/6)_N/(4/3)_N=(-1)^N/\binom mN,
$$
以及 (1354.1)。分子分母的所有项都在已显示的非零范围内。

特别，在原 $e=0$ 分支，(1354.10) 给
$$
\boxed{\quad
F_2\omega_1=dH_b+a\omega_4,\qquad
a=-\frac94\,\frac{(-27/4)^N}{\binom mN}\ne0.
\quad}
\tag{1354.19}
$$
因此 $F_2\omega_1$ 在指定有界空间内绝不等于 $dH_b$。
该结论把先前必须保留的 Hodge carry 读成单位；没有把它解释为另一个任意同源模型上的系数。

## 5. 将真实 carry 保留到原第四 Picard 槽

继续使用 R1348 的
$$
F_1^2=\kappa_1X^p+X^2B(T),\qquad
B_i=a_i/[2(3i+2)],\qquad \kappa_1=a_N^2/16.
$$
由该篇的规范第二原函数，
$\mathcal C(X^2B\omega_2)=0$，且 $\mathcal C(\omega_2)=0$。
因此整个 $p$ 次幂部分按乘法规则消去后
$$
\mathcal C(F_1^4\omega_2)
=\mathcal J\,\omega_2',\qquad
\mathcal J=[T^{2N}](T+16)^m B(T)^2.
\tag{1354.20}
$$
这与 (1348.15) 是同一输出，未换第四槽。

在 $e=0$ 时，直接在原函数域分部，避免另选 $\omega_4$ 的原函数：
$$
\begin{aligned}
\mathcal C(F_1^4\omega_2)
&=-4\mathcal C(F_1^3F_2\omega_1)\\
&=12\mathcal C(F_1^2H_b\omega_1)
  -4a\mathcal C(F_1^3\omega_4).
\end{aligned}
\tag{1354.21}
$$
两个输入都必须保留。它们的完整输出分别为
$$
\mathcal C(F_1^2H_b\omega_1)
=[T^{2N}](T+16)^{m+1}B R_b\,\omega_2',
$$
$$
\mathcal C(F_1^3\omega_4)
=\frac14[T^{2N}](T+16)^m A B\,\omega_2'.
\tag{1354.22}
$$
第一式中 $\kappa_1X^p$ 所乘的 $X^2ZR_b\,dX$ 只含指数 $2\bmod3$，
而分子次数小于 $3p-1$，故其 Cartier 为零；其余部分只有 $p-1$ 槽。
第二式先用
$(T+4)A^2=a_N^2T^{2N+1}+16B$，
前一项的最低 $T$ 次数已超过所需 $2N$；全输入又未到下一可用槽 $4p-1$。
所以两式没有遗漏额外目标函数项。

结合 R1348 的原尺度，得到实际第四读数的另一准确式
$$
\boxed{\quad
e=0\ \Longrightarrow\
K_4=\frac{\delta^2}{64}
[T^{2N}](T+16)^m
B\left(12(T+16)R_b-aA\right),
\quad
a=-\frac94\,\frac{(-27/4)^N}{\binom mN}.
\quad}
\tag{1354.23}
$$
这条式子的 $-aA$ 是实际三挠迹强迫的单位 carry，不能以低极或 Cartier 为零删除。

若同时保留 R1348 (1348.6) 的另一个原多项式 $R_{\rm P}$，则原两向原函数之间还有
$$
\mathcal L_b(R_b-R_{\rm P})
=-a-\frac32T(T+4)R_{\rm P}.
\tag{1354.24}
$$
这是将 (1348.6) 乘以 $(T+16)/2$ 后与 (1354.6) 比较所得；两边使用同一 $P$。
它没有将 $R_b$ 与 $R_{\rm P}$ 混成一个函数。

## 6. 范围

(1354.18) 是完整源的精确迹约束，(1354.19) 是原 $e=0$ 分支的真实 carry 单位，
(1354.23) 将其送入原第四 Picard 读取。
本文没有证明 (1354.23) 非零：第一项仍可能与已定 carry 项发生指定相消。
原 superspecial 性、两个椭圆规范原函数的最高系数以及 carry 本身为单位，
均不单独完成原 $K_4$ 的非零门。

## 原来源与核验

- R1344 §§1–4：实际三挠盖、$\eta$、$D\to C_0$、两原微分和 $C'$ 的 superspecial 性。
- R1348 §§1、3–5：规范 $F_1,F_2$、完整 $X^p$ 项、原 Picard 四行与 $K_4$ 的绝对尺度。
- R1061 原 $Q,L$ 与 R1322 两实际角色保持不变；本文没有移动固定三挠盖来代替任意 Picard twist。
- O2 独立纸核 (1354.13)–(1354.18) 的迹、有限点/无穷界、递推和 $-9/4$ 尺度通过；有界 de Rham 空间及最后两个 Cartier 输入已在正文逐项证明。
- 全文为纸面证明，未运行数学程序。

## root 独立核验

root 已独算 (1354.3) 的导数、全部无穷极阶、gap 两点各 −1/2 的主部配对，以及原 u/ν 相对 Frobenius 的 s^p=−s 正号。亲读上述 Stacks 共轭谱序列一次正合列，局部 Cartier 与曲线维数在正文给出；所用 Hodge 核等式只在已付 superspecial 的同一 C′ 上成立。

三盖有限点及两无穷分支、函数迹的导数/次数/奇性、Newton 首项与 a−7b 的每一步递推和反序均重新纸核。第四行的三个 p 次幂项分别由真实 Cartier 零或指数界消去：未以低极笼统删项。最后相对尺度由原 C(H⁴ω₂)=4δ²K₄ω₂′ 和 H=(δ/2)F₁+(2Y/X)^p 核为 δ²/64；R_b−R_P 的非齐次式亦逐系数核对。两项实际相消仍 OPEN。

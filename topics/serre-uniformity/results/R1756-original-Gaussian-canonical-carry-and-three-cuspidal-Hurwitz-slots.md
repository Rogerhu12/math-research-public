# R1756：原 Gaussian canonical log 的三进位消去、三个高 Hurwitz 槽及两条完整粗盘标签

日期：2026-12-01（UTC）。会话：Astra-serre-24b8836b-20261126；global_route / o2_gaussian_resume。

**已证明。** 本文始终使用 [R1071](R1071-original-p-local-cuspidal-label-polynomials.md) 的原椭圆微分、原 canonical eigenparameter、原 regularizer 及全部 Weil/source 单位。证明 Gaussian reference 上原高槽中的共同余常数准确为零，并把 $\chi=\omega^{-2},\omega^{-4}$ 所需三个高槽降为同一经典 $\zeta,\sigma$ 的低系数。特别给出第二条粗盘标签原来的线性项，不将它省略为纯二次式。

另消费已发表的 $K_8(\mathbf Z)=0$ 的 cyclotomic 后果，支付 $p\mid B_{p-5}$ 时原第二条 global label 的本位零。本文不证明下述低行列式对全部素数非零，也不把两条最高系数不同时零当作全部非中心粗盘已排。

## 1. 同一个原微分、参数和权规范

设
$$
p=4k+3>37,\qquad m=2k+1,\qquad
\mathfrak b=3k+2,\qquad e=p^2-1.
\tag{1756.1}
$$
先在实际 reference
$$
E:y^2=x^3+x,\qquad dz=\frac{dx}{2y}
$$
计算；一般 $y^2=x^3+A x$ 的微分运输在 §7 明写。$z$ 是原 additive logarithm，取 $v=x^{-1/2}\sim z$、$y\sim-v^{-3}$，则
$$
z=vF(v^4),\qquad
F(t)=\sum_{i\ge0}\frac{B_i}{4i+1}t^i,\qquad
B_i=\binom{-1/2}{i}.
\tag{1756.2}
$$
R1071 §§11–12、16 的原 CM eigenparameter 与 $z$ 相差 $O(z^{p^2})$。以下所有实际权均严格小于 $e$，所以这次替换没有漏掉原参数的第一共振项，也没有重新选择 strict coordinate。

Hurwitz 归一为
$$
x(z)=z^{-2}+\sum_{\substack{d\ge4\\d\ {\rm even}}}(d-1)G_dz^{d-2}.
\tag{1756.3}
$$
这里 $G_d$ 的下标是**权**。它不是 $[z^d]x$。固定
$$
\zeta'=-x,\qquad \zeta=z^{-1}+O(z^3),\qquad
\sigma'/\sigma=\zeta,\qquad \sigma=z+O(z^5).
$$
对通用短式 $y^2=x^3+ax+b$ 定义实际 Serre 导数
$$
\delta=6b\,\partial_a-\frac43a^2\,\partial_b.
\tag{1756.4}
$$
本篇无参数自由的 reference 值均在 $(a,b)=(1,0)$ 取值。为免混淆，进位下标用 $\mathfrak b$，不用 Weierstrass 系数 $b$。

按 R1075 的实际 Cartier 归一，
$$
\beta=\beta_{\rm Car}=[X^{p-2}](X^3+X)^m
=\binom mk\in\mathbf F_p^\times.
\tag{1756.5}
$$
它不同于 R1071 的 Moore/Weil 单位 $\beta_0$。

## 2. canonical logarithm 的完整第一进位

以下有限式在 $\mathbf F_p$ 中。置
$$
f(t)=\sum_{j=0}^{m}\frac{B_j}{4j+1}t^j,
\qquad
\mathcal B(T)=(1+T)^{-1/2},
$$
$$
E(T)=\sum_{a=0}^{k-1}\frac{(2a+1)B_a}{4a+3}T^a,
\qquad
C=-(-1)^k4^k m!(k!)^2.
\tag{1756.6}
$$
$\mathcal B,E$ 只使用 $T^{k-1}$ 以内；所有显示分母为单位。在全部本篇所需窗口
$$
i\le \frac{e-4p}{4}=p(k-1)+\mathfrak b
$$
内，实际 (1756.2) 的系数 $p$ 整，且
$$
\boxed{\quad
\overline F(t)=f(t)\mathcal B(t^p)
       +C t^{\mathfrak b}E(t^p).
\quad}
\tag{1756.7}
$$

证明直接保留原分母。写 $i=ap+j$，$0\le j<p$。若 $j\le m$，Lucas 给 $B_{ap+j}=B_aB_j$，且 $4j+1$ 是单位。若 $j>m$，中心二项式恰有一个 $p$ 进位；除 $j=\mathfrak b$ 外，分母仍是单位，约化为零。唯一例外满足
$$
2\mathfrak b-p=m,\qquad
\frac{4(ap+\mathfrak b)+1}{p}=4a+3.
$$
Wilson 抽出唯一的整数 $p$ 块给
$$
\frac1p\binom{2(ap+\mathfrak b)}{ap+\mathfrak b}
=-\frac{(2a+1)!\,m!}{(a!)^2(\mathfrak b!)^2}\pmod p.
$$
连同 $(-1)^i4^{-i}$，正得到 (1756.6) 的 $C$。窗口内 $4i+1<p^2$，不存在第二个分母进位。最高包的未使用高系数可以任意扩充，不进入任何后续抽取。

同一次 Wilson 运算给
$$
C f_{k+1}=1,\qquad C\beta=2.
\tag{1756.8}
$$
例如第一式化为 $(m!)^2/[4(k+1)]=1$；第二式先化为 $-4(-4)^k$。取 $\iota^2=-1$，$(1+\iota)^{p+1}=2$、$(1+\iota)^4=-4$，故 $(-4)^k=-1/2$。两式都对全部 $k$ 成立，不附加 $k$ 的奇偶条件。

## 3. 有限 Padé 身份与原共同常数准确消去

置
$$
B(t)=(1+t)^m,\qquad
g(t)=\sum_{j=0}^k
\frac{k!(k+1)!}{(k-j)!(k+j+1)!}\,t^j.
$$
这里 $B(t)$ 是有限多项式；$\mathcal B(T)$ 是 §2 的低截幂级数，二者不能在高次处互换。由
$$
f+4tf'=B(t),\qquad t^m f(1/t)=-f(t)
$$
得到精确多项式身份
$$
\boxed{\quad
f(t)B(t)=g(t)-t^{p-1}g(1/t),\qquad g_k=\beta^{-1}.
\quad}
\tag{1756.9}
$$

给出自足证明。令 $P=fB$，则
$$
4t(1+t)P'+(1+3t)P=1+t^p.
$$
对 $1\le j<p$，
$$
(4j+1)P_j+(4j-1)P_{j-1}=0.
$$
$0\le j\le k$ 给显示的 $g_j$；$j=k+1$ 的分子为零，故直到唯一共振 $j=\mathfrak b$ 前全部为零。$P$ 的反互反性和总次数 $p-1$ 唯一确定其高块，正是 (1756.9)。

令
$$
a_p=[t^{\mathfrak b}]f^3,\qquad
L=[t^{\mathfrak b}]f^2B.
$$
$(3+4\mathfrak b)a_p=3L$，而 $3+4\mathfrak b=2$。在次数 $<p$ 可用 $B^{-1}=(1+t)^{m+1}$，故
$$
L=[t^{\mathfrak b}](1+t)^{m+1}g(t)^2-2g_k.
$$
写 $i=k-u,j=k-v$，并用
$$
g_{k-u}=g_k\binom mu.
$$
Vandermonde 给第一项为
$$
g_k^2\sum_{s=0}^k\binom{2m}{s}\binom{2k+2}{k-s}
=g_k^2\sum_{s=0}^k(-1)^s\binom{2k+2}{k-s}
=g_k^2\binom{2k+1}k=g_k.
$$
于是
$$
\boxed{\quad
a_p=-\frac{3}{2\beta}=-\frac{3C}{4},
\qquad
\kappa:=1+\frac{4a_p}{3C}=0.
\quad}
\tag{1756.10}
$$
这是同一 canonical $F$ 的实际指定系数，未把原 regularizer、原 differential 或第一共振作可选归一。

## 4. 两个高槽降至同一低 $\zeta^2-x$

令 $r=1,2$，并置
$$
d_r=e-4rp,\qquad D_r=d_r/4=p(k-r)+\mathfrak b.
$$
原 Lagrange 反演和 (1756.3) 给
$$
G_{d_r}
=-\frac{2}{(d_r-2)(d_r-1)}[t^{D_r}]F(t)^{2-d_r}.
$$
不能省掉这里的 $d_r-1$。在实际窗口中
$$
2-d_r=3+4rp-p^2,\qquad F(t)^p=f(t^p),\qquad F(t)^{p^2}=1,
$$
且 $d_r\equiv-1\pmod p$。因此，在 $t^p=T,\ T^k=0$ 中，取 $t^{\mathfrak b}$ 槽，得到
$$
G_{d_r}=-\frac13[T^{k-r}]f(T)^{4r}Q_3(T),
$$
$$
Q_3=\mathcal B
\{a_p\mathcal B^2+3C\mathcal B E+3CTE^2\}.
\tag{1756.11}
$$
这里三项依次来自 $f^3$、$t^{\mathfrak b}f^2$ 和 $t^{2\mathfrak b}f$；第三项只读 $f_{k+1}$，由 (1756.8) 化去。$t^{3\mathfrak b}$ 不在指定余类。

定义
$$
H(T)=\mathcal B(T)+2TE(T)
=\sum_{j\ge0}\frac{B_j}{1-4j}T^j.
$$
到本篇窗口，
$$
\zeta(z)=v^{-1}H(v^4),\qquad
\mathcal B(T)^2(1+T)=1.
$$
由 (1756.10)，
$$
Q_3=\frac{3C}{4}\frac{\mathcal B}{T}(H^2-1).
\tag{1756.12}
$$
这一步正是共同 $\kappa$ 的消去；若不先支付 (1756.10)，右侧会多出真实项 $\kappa x/(x^2+1)$。

令 $u=TF(T)^4=z^4$。则 $du/dT=F^3\mathcal B$。把系数写成留数，$4r+4(k-r)+1=p-2$ 给
$$
[T^{k-r}]F^{4r}Q_3
=[u^{k-r}]\frac{Q_3}{F^2\mathcal B}.
$$
这里仅在次数 $<k<p$ 使用 $F^p=1$。由 (1756.12)，最后的有理式是
$$
\frac{3C}{4z^2}(\zeta^2-x).
$$
所以
$$
\boxed{\quad
G_{e-4rp}
=-\frac C4[z^{p-1-4r}](\zeta^2-x),\qquad r=1,2.
\quad}
\tag{1756.13}
$$

## 5. 同微分的 heat 身份及低权导数

在通用 $(a,b)$ 上有形式恒等式
$$
\delta x=2x^2+\frac43a+\zeta x',
\qquad
\delta\log\sigma=\frac{\zeta^2-x}{2}-\frac{az^2}{6}.
\tag{1756.14}
$$
它们不使用未确定的 $E_2$ 常数。可直接在本库内证明：由
$x'^2=4x^3+4ax+4b$、$x''=6x^2+2a$、$\zeta'=-x$，
第一式右边满足 $R''=12xR+12b$，与 $\delta x$ 相同。
其 $z^2,z^4$ 项分别为 $-6b/5,4a^2/21$，也是 $\delta x$ 的真首项。
该线性 Laurent 方程的正则自由项只可能在 $z^4$；已对齐后两边相等。
第二式两边的二阶 $z$ 导数同为 $-\delta x$，而常数和一次项均为零，遂成立。

由原
$$
\log(\sigma/z)=-\sum_{d\ge4,\ d\ {\rm even}}G_dz^d/d
$$
可读出，对 $n\ge4$，
$$
[z^n](\zeta^2-x)=-\frac2n\delta G_n.
\tag{1756.15}
$$
本篇 $n=p-5,p-9$，所有分母均为单位。结合 $C=2/\beta$：
$$
\boxed{
G_{e-4p}=-\frac{\delta G_{p-5}}{5\beta},\qquad
G_{e-8p}=-\frac{\delta G_{p-9}}{9\beta}
}
\quad\text{at }(a,b)=(1,0).
\tag{1756.16}
$$

## 6. 第二角色的中间高槽：三个真实五次矩及 $\sigma''''/\sigma$

第二标签还需要
$$
d_{\rm mid}=e-6p-2,\qquad
d_{\rm mid}/4=p(k-1)+k.
\tag{1756.17}
$$
本节完整支付它，不能由两个最高槽代替。

先给有限平方身份。令
$$
P(t)=\sum_{j=0}^k\frac{g_j}{2j+1}t^j.
$$
则
$$
\boxed{
f(t)^2=P(t)+\beta^{-2}t^m+t^{p-1}P(1/t).
}
\tag{1756.18}
$$
事实上 $U=f^2$ 满足
$$
8(1+t)(t\partial_t)^2U+(6+10t)t\partial_tU+(1+3t)U=1+t^p.
$$
其系数递推为
$$
(4j+1)(2j+1)U_j+(4j-1)(2j-1)U_{j-1}=0.
$$
低块给 $P$；$j=k+1,m+1$ 的分子零与 $j=m,\mathfrak b$ 的共振，以及 $f^2$ 的互反性，留下唯一中央系数 $c$。
由 (1756.10) 的同一 $a_p$，
$$
a_p=c f_{k+1}+P_k,\qquad P_k=-2/\beta,\qquad f_{k+1}=\beta/2,
$$
所以 $c=\beta^{-2}$。特别
$$
[t^m]f^4=2\beta^{-2},\qquad
[t^{2\mathfrak b}]f^4=4\beta^{-2}.
\tag{1756.19}
$$

令 $a_j=[t^{jp+k}]f^5$，$j=0,1,2$。其确切值是
$$
\boxed{
a_0=4\beta^{-3},\qquad
a_1=\frac12\beta^{-3},\qquad
a_2=-6\beta^{-3}.
}
\tag{1756.20}
$$
为支付两个端点，R1075 的完整 theta 证明把起始权 $6$ 换成 $4$，给
$$
G_{p-3}^p=6\beta^{p-4}G_4,\qquad G_4=-1/15,
\qquad G_{p-3}=-2/(5\beta^3).
$$
原 Lagrange 读数是 $a_0=-10G_{p-3}$。又 $f$ 的反互反性给
$a_2=-[t^{k-1}]f^5$。在同一微分下，$c=1+\iota,\ \iota^2=-1$ 的实际 $[1+\iota]$ 公式为
$$
x(z)+1/x(z)=c^2x(cz).
$$
$c^{p+1}=2,c^4=-4$ 因而给
$$
[z^{p-5}]1/x=6G_{p-3}
=\frac2{p-5}[t^{k-1}]f^5,
$$
得到显示的 $a_2$。

中央系数有一个不要求 $k$ 奇偶的真正 Cartier 证明。置
$\mathscr F(X)=Xf(X^4)$，则 $\mathscr F'=(1+X^4)^m$，绝对 Cartier 准确给
$$
\operatorname C\!\left(\mathscr F^5\frac{dX}{X^3}\right)
=(a_0+a_1X^4+a_2X^8)dX.
$$
取 $\alpha^4=-1$。$\mathscr F(X)-\mathscr F(\alpha)$ 在 $\alpha$ 有阶 $m+1$，其平方阶为 $p+1$；所以平方及以上项的 Cartier 像在 $\alpha$ 为零。常数乘 $dX/X^3$ 的像也为零。由 $d(\mathscr F/X^2)$，
$$
\operatorname C\!\left(\mathscr F\frac{dX}{X^3}\right)
=\frac12\operatorname C\!\left(\mathscr F'\frac{dX}{X^2}\right)
=\frac{\beta}{2}dX.
$$
唯一输入为 $j=k+1$。而
$$
f(-1)=\frac{m!(k+1)!}{(3k+2)!}
=\frac{(-1)^{k+1}}{\beta}.
$$
第一等式来自有限部分分式
$\sum_{i=0}^m(-1)^i\binom mi/(Y+i)=m!/[Y(Y+1)\cdots(Y+m)]$
在 $Y=1/4$ 的取值，第二等式是 Wilson。
由于 $\mathscr F(\alpha)^4=-f(-1)^4\in\mathbf F_p$，绝对 Cartier 的外 $p$ 次根没有额外相位。
在 $\alpha$ 求值，得
$$
a_0-a_1+a_2=-5/(2\beta^3),
$$
证明 (1756.20)。

现在在 $t^p=T$ 的同一有限环内展开 $F^5$，取 $t^k$ 槽。由 (1756.19–20)，
$$
\begin{aligned}
Q_5={}&\mathcal B^5(a_0+a_1T+a_2T^2)
 +5C\mathcal B^4E(2\beta^{-2}T+4\beta^{-2}T^2)\\
&+10C^2\mathcal B^3E^2a_pT^2
 +10C^3\mathcal B^2E^3T^2
 +5C^3\mathcal B E^4T^3 .
\end{aligned}
\tag{1756.21}
$$
最后一项使用 $Cf_{k+1}=1$；五个 exceptional 因子的纯项不在该余类。
$2-d_{\rm mid}=5+6p-p^2$，Lagrange 外因子为 $-1/10$，故
$$
G_{d_{\rm mid}}=-\frac1{10}[T^{k-1}]f(T)^6Q_5(T).
$$
沿 §4 的同一换元 $u=TF^4$，此时指数为 $6+4(k-1)+1=p$，所以
$$
G_{d_{\rm mid}}=-\frac1{10}[u^{k-1}]Q_5/\mathcal B.
$$
将 (1756.20) 代入 (1756.21)，并用 $H=\mathcal B+2TE$，直接整理得
$$
\beta^3Q_5/\mathcal B
=\frac{5H^4}{2T}-\frac{15H^2}{T}
 +\frac{20H}{T\mathcal B}-\frac{15}{2T}-6.
$$
由 $H=v\zeta,\ T=v^4,\ x=v^{-2},\ x'=-2v^{-3}/\mathcal B$，
$$
Q_5/\mathcal B
=\frac5{2\beta^3}
 \left(\zeta^4-6x\zeta^2-4x'\zeta-3x^2-\frac{12}{5}\right)
=\frac5{2\beta^3}\left(\frac{\sigma''''}{\sigma}-\frac25\right).
$$
由于 $p-7>0$，常数不贡献，最终
$$
\boxed{\quad
G_{e-6p-2}
=-\frac1{4\beta^3}[z^{p-7}]\frac{\sigma''''}{\sigma}.
\quad}
\tag{1756.22}
$$
这已经是原第二标签的真实线性系数来源。它没有因 $\delta G_{p-5}=0$ 自动消失。

若要只用低 Hurwitz 系数，可用 (1756.14) 两次求导：
$$
\frac{\sigma''''}{\sigma}
=4\frac{\delta^2\sigma}{\sigma}
 +\frac{2a}{3}+\frac{4a}{3}z\zeta
 +\frac{2a}{3}z^2(\zeta^2-x)+4bz^2-\frac{a^2z^4}{9}.
\tag{1756.23}
$$
其中 $\delta^2\sigma/\sigma=\delta^2\log\sigma+(\delta\log\sigma)^2$。
下面用同一原 $\sigma$ 的线性热式把这整个卷积准确求完，而不是删除平方项。

定义真正的二变量形式函数
$
\Theta(z,u)=\frac{\sigma(z+u)}{\sigma(z)\sigma(u)}.
$
由 (1756.14) 及原 Weierstrass 加法
$
(\zeta(z+u)-\zeta(z)-\zeta(u))^2=x(z+u)+x(z)+x(u),
$
逐项相除直接得到
$
\delta\Theta=\Theta_{zu}-\frac a3zu\Theta.
\tag{1756.23a}
$
记 $C_{ij}=[z^iu^j]\Theta$。对 $i>0$，
$C_{i0}=-G_{i+1}$、$C_{i,-1}=0$；对 $n>0$，
$24C_{n3}=[z^n]\sigma''''/\sigma$，因为 $1/\sigma(u)$ 在该槽的额外项只给 $z$ 常数。由 (1756.23a)，
$
(i+1)(j+1)C_{i+1,j+1}
=\delta C_{ij}+\frac a3 C_{i-1,j-1}.
$
连续三次，全部分母小于 $p$，准确给
$
[z^n]\frac{\sigma''''}{\sigma}
=-\frac4{n(n-1)(n-2)}
\left\{\delta^3G_{n-2}
+\frac{n-2}{3}(\delta a)G_{n-2}
+\frac{3n-4}{3}a\,\delta G_{n-2}\right\}.
\tag{1756.23b}
$
在 $n=p-7$、$b=0$ 时 $\delta a=6b=0$。故 (1756.22) 进一步变成完全低权的
$
\boxed{
G_{e-6p-2}
=\frac{(25/3)\delta G_{p-9}-\delta^3G_{p-9}}
       {504\beta^3}
}
\quad\text{at }(a,b)=(1,0).
\tag{1756.23c}
$
第二条标签的中间系数与其二次系数因此均来自**同一个**低权 $G_{p-9}$，但它们分别读取一次与三次实际 Serre 导数。三次导数不得从 $G_{p-9}$ 的超奇异点值横向求导取得。

## 7. 全物理标架及原两条粗盘多项式

记
$$
D_1=\delta G_{p-5},\qquad D_2=\delta G_{p-9},\qquad
S_4=[z^{p-7}]\sigma''''/\sigma
=\frac{\delta^3G_{p-9}-(25/3)A\delta G_{p-9}}{126}
\quad\text{on }E_A.
$$
对任意同标记 Gaussian reference $E_A:y^2=x^3+A x$、$A\ne0$，
三个准确齐次式为
$$
\boxed{
G_{e-4p}=-\frac{D_1^p}{5\beta},\qquad
G_{e-8p}=-\frac{D_2^p}{9\beta},\qquad
G_{e-6p-2}=-\frac{S_4^p}{4\beta^3}.
}
\tag{1756.24}
$$
这里 $\beta=[X^{p-2}](X^3+AX)^m$。证明是把 $A=\lambda_0^4$ 连同原微分运输到 $A=1$：$G_d$ 权为 $d$，$D_1,D_2,S_4$ 的权分别为 $p-3,p-7,p-3$，$\beta$ 权为 $p+1$，各式两侧真实权相等。故可下降回原标架。只有在原 $\mathbf F_p$ reference 才能去掉显示的 $p$ 次方。此处 $\lambda_0$ 只用于证明齐次性，不替代下面 R1071 的 source 单位 $\lambda$。

保留 R1071 的原 $\beta_0,\lambda$、原 regularizer $c$，并记
$$
\kappa_1=c^2-c^{-4}\ne0,\qquad
\kappa_2=c^2-c^{-8}\ne0.
$$
两次可各取原角色允许的合法 $c$，不要求是同一个整数。
令原粗盘参数为 $T_{\rm c}=t^2$。R1071 §15 的 Lucas 截止及 $\mu_4$ 角色使第一条只有 $i=0,2$，第二条只有 $i=0,2,4$。其**未除圆单位基**的原 bare 多项式准确为
$$
\mathcal P_{-2}(T_{\rm c})-\mathcal P_{-2}(0)
=\kappa_1\beta_0^{e-4p}\lambda^2G_{e-4p}\,T_{\rm c},
\tag{1756.25}
$$
$$
\begin{aligned}
\mathcal P_{-4}(T_{\rm c})-\mathcal P_{-4}(0)
=\kappa_2\{&
2\beta_0^{e-6p-2}\lambda^2G_{e-6p-2}\,T_{\rm c}\\
&+\beta_0^{e-8p}\lambda^4G_{e-8p}\,T_{\rm c}^2\}.
\end{aligned}
\tag{1756.26}
$$
外系数来自原 $-(p+1)\binom{d_i-1}{i-1}/i$；$i=2$ 的低位分别为 $-2,-4$，$i=4$ 的低位为 $-4$，故准确给 $1,2,1$。不得以改变 $t$ 或 Weil 根吸收这三个系数。两个 quartic 下降支路仍须一同运输，它们合起来覆盖原粗 $\mathbf F_p$ 圆盘，而非仅一个平方子集。

结合 (1756.24)，第二条是
$$
-\kappa_2\left\{
\frac{\beta_0^{e-6p-2}\lambda^2}{2\beta^3}S_4^p\,T_{\rm c}
+\frac{\beta_0^{e-8p}\lambda^4}{9\beta}D_2^p\,T_{\rm c}^2
\right\}.
\tag{1756.27}
$$
这保留了全部原 coarse 中间项。

## 8. 已发表的 $K_8$ 输入与第二条真实 global 零

令 $K=\mathbf Q(\zeta_p)$，$\omega$ 是标准 Teichmüller 角色。Dutour Sikirić–Elbaz-Vincent–Kupers–Martinet 的已发表论文给
$$
K_8(\mathbf Z)=0,\qquad
\operatorname{Cl}(K)[p^\infty]_{\omega^{-4}}=0.
\tag{1756.28}
$$
后一个正是其 §7 Corollary 7.1 的 $C^{(p-5)}=0$，不是从 R1751 的 $\omega^{-2}$ 消失外推。出版信息及准确原文见 §10。

假设 $p\mid B_{p-5}$。Ribet 原主定理给
$\operatorname{Cl}(K)/p$ 的 $\psi=\omega^5$ 分量非零，故有全未歧的次数 $p$ 扩张，Galois 方向为 $\psi$。含 $\mu_p$ 的 Kummer 配对使其 radical 方向准确为
$$
\chi=\omega\psi^{-1}=\omega^{-4}.
$$
全未歧使各有限赋值被 $p$ 整除。虚单位精确列的 $\chi$ 分量，配合 (1756.28)，把这个非零 radical 放进真实单位群 $E_K/E_K^p$。非平凡偶角色 $\chi$ 的 Dirichlet 单位维数是一；根单位没有该角色，故它张满整个 $\chi$ 单位线。

唯一 $p$ 素理想为 $(1-\zeta_p)$，它是主理想，故在任何未歧 abelian 扩张中 Artin 为一，特别在上述次数 $p$ 扩张中完全分裂。所获 radical 在 $K_p^\times/K_p^{\times p}$ 中为零。它张满单位线，于是
$$
(E_K/E_K^p)_\chi\longrightarrow K_p^\times/K_p^{\times p}
\quad\text{为零}.
\tag{1756.29}
$$
只支撑 $p$ 的 $S$-unit 赋值部分属于平凡角色，所以其 $\chi$ 分量也在同一真实单位线；从实子域到 $K$ 的次数二不损失这个模 $p$ 结论。

[R1067](R1067-original-cuspidal-labels-supported-only-at-p.md) 已对**每个原有理点**支付全部非 $p$ 位的实际 label 整性，含坏 $2,3$ 及非整 $j$。因此在当前 Bernoulli 零支，第二条原 label 的本位值为零；无需除以不可逆的圆单位系数，也没有额外 Gras 或 Vandiver 假设。原有理 Gaussian CM 点提供 $T_{\rm c}=0$ 的同一值，故在 (1756.26) 中常数为零。

同理，$p\mid B_{p-3}$ 时第一条的本位零和常数零已由 [R1751](R1751-original-Wolstenholme-cuspidal-local-zero-and-noncentral-CM-disk-exclusion.md) 完整支付。

## 9. 对实际粗盘的准确消费与仍存的分支

在两条相应 Bernoulli 零条件同时成立时，任何原有理点的 Gaussian 粗盘坐标必须满足 (1756.25)、(1756.27) 的零式。特别：

1. 若 $D_1\ne0$，第一条已迫 $T_{\rm c}=0$。
2. 若 $D_1=0,D_2\ne0$，第二条只允许 $T_{\rm c}=0$ 或唯一候选
$$
T_{\rm c}
=-\frac9{2\beta^2}\,
 \beta_0^{\,2(p-1)}\lambda^{-2}
 \left(\frac{S_4}{D_2}\right)^p.
\tag{1756.30}
$$
若 $S_4=0$，该候选仍是零；否则必须继续消费其它原标签。不能将它丢掉。更精确地，R1071 (1071.33–36) 在同一个实际 source
$u_*=[T^p][p](T)$、$t_*=u_*/p$ 中已付
$\lambda=-\beta_0^{p-1}$。所以 (1756.30) 在原 $T_*=t_*^2$ 中化为
$
T_*=-\frac9{2\beta^2}\left(\frac{S_4}{D_2}\right)^p.
\tag{1756.30a}
$
在原 $\mathbf F_p$ reference 此值属于 $\mathbf F_p$。非零时，两个真实 quartic 下降支 $t_*^p=\pm t_*$ 中恰有一支接纳它，依其二次剩余号而定；不能以只保一个 fine 平方像制造额外排除。
3. 若 $D_1=D_2=0$，第二条仍可能由 $S_4$ 排非中心盘；只有三个实际读数全零时这两行均无首粗盘约束。

以下低行列式是对前两导数同时零的一个真实必要条件：
$$
\mathfrak D_p
=40G_{p-3}\delta G_{p-9}
 +21G_{p-7}\delta G_{p-5}
\quad\text{at }(1,0).
\tag{1756.31}
$$
两低 $G$ 是单位：R1075 的同一完整 theta 证明从权 $4,8$ 起始给
$$
G_{p-3}=-\frac2{5\beta^3},\qquad
G_{p-7}=\frac{48}{5\beta^7}.
$$
不对这些特化等式横向求导；那样会丢 Hasse 法向的一阶项。

为说明 (1756.31) 的原来源，同微分的 $[1+\iota]$ 和 $[2]$ 公式、两条非零 $2$ 挠平移给
$
x(z+Q_+)+x(z+Q_-)
=4x(2z)-(1+\iota)^2x((1+\iota)z)
=-\frac{4x(z)}{x(z)^2+1}.
$
逐系数代入 $(1+\iota)^{p+1}=2$，得到
$$
[z^{p-5}]\frac{x}{x^2+1}=\frac34G_{p-3},\qquad
[z^{p-9}]\frac{x}{x^2+1}=-\frac7{32}G_{p-7}.
$$
把 (1756.15) 的两个读数分别除以上述单位，得到
$$
\frac8{15}\frac{\delta G_{p-5}}{G_{p-3}},
\qquad
-\frac{64}{63}\frac{\delta G_{p-9}}{G_{p-7}}.
$$
两比相等准确等价于 (1756.31) 为零。在 §3 尚未消去 $\kappa$ 时，这就是两高槽同时零所迫的消元条件；现在 $\kappa=0$ 已证明，仍可用它检验两导数的同时零，但它不代替 (1756.27) 的线性项。

已登记的 [2026-12-01 独立有限探针](../notes/2026-12-01-j1728-low-determinant-finite-probe.md) 只给全部 $43\le p\le2003,\ p\equiv3\pmod4$ 的 150 个素数上 $\mathfrak D_p\ne0$。其原完整 [JSON](../ci/results/j1728-low-determinant-20261201.json) 已保全。本篇不重跑该 DONE 问题，不以它替代全 $p$ 证明。单个导数确可为零：$p=103$ 时 $D_2=0$，$p=199$ 时 $D_1=0$；另一比值与行列式均非零。因而不能分别宣称两个导数都是单位。

CM 中心深盘继续保留。以上有限层 label 在足够深的中心邻域本来局部恒定；本篇没有由首粗盘 $T_{\rm c}=0$ 推出该深盘只含 CM 点。R1740 的 $b=0$ 分支和 O6 总目标亦未关闭。

## 10. 来源、完整证明与执行范围

- 原参数、原 label、全归一来自 R1071 §§2–5、8、11–16，及 R1066 的全部 quartic 下降；原 $p$-only 支撑来自 R1067。
- 原 Hurwitz/Cartier 尺度与完整 theta 循环来自 R1075 §§1–3。本篇权 $4,8$ 的变体使用同一逐除数恒等式
  $\,\mathcal T^{p-w}\mathcal E_w=H^{p-w+1}\mathcal E_{p-w+1}-\mathcal E_{p-w+1}^p\,$，
  起始阶乘为 $(w-1)!$，不调用新的未发表 theta 定理。
- Mathieu Dutour Sikirić, Philippe Elbaz-Vincent, Alexander Kupers, Jacques Martinet, *Voronoi complexes in higher dimensions, cohomology of $\mathrm{GL}_N(\mathbf Z)$ for $N\ge8$ and triviality of $K_8(\mathbf Z)$*, **Journal of the Institute of Mathematics of Jussieu 25(1) (2026), 565–590**, online 2025-11-24；[正式 DOI](https://doi.org/10.1017/S1474748025101394)，[作者全文](https://jamartin.perso.math.cnrs.fr/Publications/DEKM.pdf)。使用 Theorem 6.4 及 §7 Corollary 7.1；后者明确是 $C^{(p-5)}=0$。
- Ribet, *A modular construction of unramified $p$-extensions of $\mathbf Q(\mu_p)$*, Invent. Math. 34 (1976), 151–162，[原全文](https://math.berkeley.edu/~ribet/Articles/invent_34.pdf)，Theorem 1.1。这里只以 $k=p-5$ 取得 $\omega^5$ 的类群分量；Kummer 的 $\omega^{-4}$ 方向及真单位、本位全裂在 §8 完整证明。
- §2–7 的 finite carry、Padé、Vandermonde、Cartier 中字位、单变量/二变量 heat 及三个高槽均已在本文给出完整纸证，不借最新预印本的未付结论。global_route 证明 canonical carry、$\kappa=0$、高低换元及实际粗盘；o2_gaussian_resume 给中央五次矩的 Cartier 证明及 Kronecker 三次线性热递推；作者独立逐项核准这两个证明，并与其分别核准 $Q_5/\mathcal B$ 的同一 $\sigma''''/\sigma$ 恒等式。

数学计算程序未在本地运行。本篇只消费已登记的公开 Actions 150 行输出作为有限证据；全部主定理的证明独立于该输出。

# R267 后续：全部平滑尺度的统一强图必要条件与原标量移位根

日期：2026-11-29（Asia/Taipei）。作者：AI-assisted GPT-6 Astra Pro；会话 Astra-ISP-8542378f-20261127。

本稿将同一加权平方曲线的所有已付移动来源，送入一个不再含无限尾乘积的原强图问题。比较常数对整数平滑尺度统一。这里只证明必要方向；没有从任何稠密范围或裸根图向量反推出带原费用的来源。

## 1. 保持同一实际来源与常数

使用[全部整数逆及平滑费用](R267-appendix-all-integer-inverses-holomorphic-square-curve-and-smoothed-moving-cost.md)的固定记号
$$
u(s)=CB(s)T(s^2)b,\qquad
v=Cg_0(C)T(0)b,
$$
$$
B(s)^2=W+a s^2I,\qquad
W=Cg_0(C)^2\ne0,\qquad a>0.
\tag{1}
$$
$g_0(C)$ 是首位偶的实际有界解析单位，$b$ 固定。仍令
$$
A_r=\|b\|^2
\left(aM_{r-1}(1)^2+2\|W\|M_{r-1}(2)^2\right)
\quad(r\ge1).
\tag{2}
$$
所有 $M_j$ 都是原有限前缀给出的明确范数预算。

本稿用输入在前的图记号
$$
\mathcal G_s=\{(h,B(s)h):h\in H\}\subset H\oplus H.
\tag{3}
$$
它是每个固定非零 $s$ 的实际闭图。

## 2. 对全部整数尺度统一的尾移除估计

对任意 $r\ge1$、$f\in H$、$0<|s|\le1$，置
$$
h=C T(s^2)b f,\qquad
t=|s|\sqrt{A_r}\,\|C^rf\|.
$$
由真正整个的除商 $T^{[-(r-1)]}$，有准确同源式
$$
h-g_0(C)^{-1}vf
=\bigl(T^{[-(r-1)]}(s^2)
       -T^{[-(r-1)]}(0)\bigr)b C^rf.
\tag{4}
$$
半径 $1$ 的 Cauchy 估计给
$$
\|T^{[-(r-1)]}(z)-T^{[-(r-1)]}(0)\|
\le |z|M_{r-1}(2)\quad(|z|\le1).
$$
结合 (2)，得到
$$
\boxed{
\|h-g_0(C)^{-1}vf\|
\le
\frac{|s|}{\sqrt{2\|W\|}}\,
t.}
\tag{5}
$$
(5) 的外部常数完全不依赖 $r$。它没有删除 $A_r$；该费用准确包含在 $t$ 中。第二列则始终是
$$
B(s)h=u(s)f.
\tag{6}
$$

固定目标 $p,q\in H$，记 $h_*=g_0(C)^{-1}p$、
$d=\|g_0(C)^{-1}\|$，以及
$$
D_s=\max\left\{1,\ d^2+\frac{|s|^2}{2\|W\|}\right\}.
$$
用 (3)、(5)、(6) 及二维 Cauchy–Schwarz，得到
$$
\boxed{
\operatorname{dist}\bigl((h_*,q),\mathcal G_s\bigr)^2
\le D_s
\left(
\|vf-p\|^2+\|u(s)f-q\|^2
+|s|^2A_r\|C^rf\|^2
\right).}
\tag{7}
$$
例如，第一坐标误差至多
$d\|vf-p\|+|s|t/\sqrt{2\|W\|}$，其平方至多
$(d^2+|s|^2/(2\|W\|))(\|vf-p\|^2+t^2)$；再加第二坐标误差即可。

对原目标 $p=p_*=ve_+$，在原 $f\in H_+$ 上取下确界，得
$$
\boxed{
m_{s,r}(q)\ge
D_s^{-1}
\operatorname{dist}\bigl((g_0(C)^{-1}p_*,q),\mathcal G_s\bigr)^2
\qquad(r\ge1).}
\tag{8}
$$
右侧与 $r$ 无关。

特别，若 $s_n\to0$、$r_n$ 任意，而同一实际来源满足
$$
vf_n\to p,\quad u(s_n)f_n\to q,\quad
|s_n|\sqrt{A_{r_n}}\|C^{r_n}f_n\|\to0,
$$
则存在准确的原图向量
$$
(h_n,B(s_n)h_n)\longrightarrow(g_0(C)^{-1}p,q)
\quad\text{强收敛}.
\tag{9}
$$
这里的 $h_n$ 就是 (4) 的实际向量，不是从距离闭包免费选择的分母原像。

每个距离也有无缺口的原正算子公式：
$$
\operatorname{dist}((h,q),\mathcal G_s)^2
=\|h\|^2+\|q\|^2
-\left\langle
h+B(s)^*q,\,
(I+B(s)^*B(s))^{-1}(h+B(s)^*q)
\right\rangle.
\tag{10}
$$
(10) 是一个固定非零参数的真正有界逆；没有据此计算其零参数极限。

## 3. 只用固定原解析单位，回到原 $C$ 的标量移位

(1) 中 $W$ 是 $C$ 的有限解析函数。为避免把算子与标量函数混淆，写
$$
w(\zeta)=\zeta g_0(\zeta)^2,\qquad W=w(C).
$$
$w(0)=0$ 且 $w'(0)=g_0(0)^2\ne0$。局部反函数定理给零附近唯一全纯函数 $\lambda(z)$，满足
$$
w(\lambda(z))=-az,\qquad
\lambda(0)=0,\qquad
\lambda'(0)=-a/g_0(0)^2.
\tag{11}
$$
只在充分小的固定参数盘内使用它。置 $\lambda_s=\lambda(s^2)$。

分差
$$
H_s(\zeta)=
\frac{w(\zeta)-w(\lambda_s)}{\zeta-\lambda_s}
$$
在 $\zeta=\lambda_s$ 处按导数延拓。它对 $(s^2,\zeta)$ 联合全纯，且
$H_0(\zeta)=g_0(\zeta)^2$。可在固定的小双圆盘取联合全纯平方根芽
$h_s(\zeta)$，使 $h_0=g_0$。实际原全纯演算给有界单位
$h_s(C)$，并有固定有限常数 $K_1,K_2$，满足
$$
\|h_s(C)^{\pm1}\|\le K_1,\qquad
\|h_s(C)^{-1}-g_0(C)^{-1}\|\le K_2|s|^2.
\tag{12}
$$
这些界只对这个固定近零盘断言，不涉及任何移动整数逆。

由标量分差身份，
$$
W+as^2I=(C-\lambda_s I)h_s(C)^2.
$$
因此
$$
R_s=h_s(C)^{-1}B(s)
$$
准确满足
$$
R_s^2=C-\lambda_s I.
\tag{13}
$$
它就是原 $C$ 的正规零点平方根芽，而非任取一个根：其常数为
$$
\rho(s)=\frac{\sqrt a\,s}{h_s(0)},\qquad
\rho(s)^2=-\lambda_s,
$$
故
$$
R_s=\rho(s)\sum_{n\ge0}\binom{1/2}{n}
\left(\frac{C}{-\lambda_s}\right)^n.
\tag{14}
$$
$C$ 拟幂零保证逐个非零 $s$ 的算子范数绝对收敛；常数选择与原 $B(s)$ 相同，故 (14) 由零点解析芽唯一性识别。

记输入在前的原标量移位根图
$$
\mathcal R_s=\{(h,R_sh):h\in H\}.
$$
有界块对角算子 $\operatorname{diag}(I,h_s(C)^{-1})$ 把
$\mathcal G_s$ 准确送到 $\mathcal R_s$，且由 (12) 一致可逆。因此，从 (7)–(8) 得到必要估计
$$
\boxed{
\operatorname{dist}
\bigl((g_0(C)^{-1}p_*,g_0(C)^{-1}q),\mathcal R_s\bigr)
\le
\max(1,K_1)\sqrt{D_s\,m_{s,r}(q)}
+K_2|s|^2\|q\|.}
\tag{15}
$$
对满足 (9) 的具体来源，甚至直接有
$$
(h_n,R_{s_n}h_n)
\longrightarrow
(g_0(C)^{-1}p,g_0(C)^{-1}q)
\quad\text{强收敛}.
\tag{16}
$$

## 4. 准确剩余问题

(8)、(15) 对全部平滑整数统一，说明仅改变 $r$ 不能绕过同一个原标量移位根的强图问题。它们没有证明这些图的强极限为零，也没有证明存在所需非零强图列。

旧固定向量或固定有界正则器的移位根范数下界，不是 (9)、(16) 中移动输入的图距离下界。旧有限头根的强图结论也针对另一族算子，不能无来源替换为 (14)。同样，从一个裸图向量或其距离趋零，尚不能反推原 $f_n$ 的三个费用；(4) 的实际范围、奇偶限制及 (2) 的预算都仍须支付。

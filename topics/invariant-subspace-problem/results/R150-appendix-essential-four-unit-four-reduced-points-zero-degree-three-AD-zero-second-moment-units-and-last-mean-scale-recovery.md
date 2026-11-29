# R150：整 AD 零面上的原二阶矩单位、第四均值消元与完整行和恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 在零点恰邻 $A,B,C$、$m\ne0$ 的完整原分支中，施加 $G_{AD}=0$。由原节点来源及原第四均值，整个闭面上均有

$$
t-1,\quad b+c,\quad b+c-1,\quad
Q=\Lambda(X_B+tX_C)^2,\quad p_2-\mu^2
\quad\text{为单位}.
\tag{1}
$$

这里先用已支付的 $G_{BD}$ 归一化，$t=G_{CD}/G_{BD}$，$\mu=b+ct$，$p_2=b+ct^2$。进一步，第四个原 mean 精确消去活动三角的共同尺度，且给

$$
\boxed{F=\frac{\mu}{2},\qquad d_D=\mu=2F.}
\tag{2}
$$

这是对原 $AD=0$ 恢复图的增量，不是该图的排除。其余三个 mean、全部未使用节点方程和原物理 $H$/最高多项式仍须成立。所有证明均为普通理想组合，没有数学程序执行。

## 1. 同一完整原图及已经支付的分母

沿用[三邻非零矩完整图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)的单位权 $a,b,c,d$，权和为 $1$，且 $U_D=0$。全图插值已经支付 $d-\tfrac12$ 为单位。

[原活动叶的整 AD 图返回](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-full-chart-by-original-active-leaf-return.md)支付 $G_{BD},G_{CD}$；相对零边原证书支付 $G_{BC}$。用 $G_{BD}$ 同时归一化原 $G,U$，得到

$$
G=
\begin{pmatrix}
0&x&y&0\\
x&0&e&1\\
y&e&0&t\\
0&1&t&0
\end{pmatrix},
\qquad e,t\ \text{为单位}.
\tag{3}
$$

$x,y$ 在以下推导中不取逆。

记 $\beta(z)=z(z-\tfrac12)$、$\gamma(z)=z(z-\tfrac12)(z-1)$，并定义同一个原二节点矩：

$$
\begin{aligned}
\mathscr P(t)
&=\gamma(b)+3\beta(b)ct+3b\beta(c)t^2+\gamma(c)t^3,\\
\mathscr B(t)
&=c\gamma(b)+2\beta(b)\beta(c)t+b\gamma(c)t^2.
\end{aligned}
\tag{4}
$$

原 $D$ 节点的三次来源是 $\mathscr P=0$。其原二次来源，先在独立普通矩中求导，再代权，恰为

$$
a\left[x\mathscr P+(y-xt)\frac{\mathscr P'}3\right]+e\mathscr B=0.
\tag{5}
$$

[原二节点横截与来源恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-binary-transversality-and-source-recovery.md)已在 (3) 的整个原商支付 $\mathscr P'$ 和 $\mathscr B$ 为单位。因此可用同一

$$
r=-\frac{3\mathscr B}{\mathscr P'},\qquad
\alpha=\frac{x}{e},
\qquad
x=e\alpha,\quad y=e\left(t\alpha+\frac r a\right).
\tag{6}
$$

$r$ 是单位；$\alpha$ 不是新自由来源，而是同一原边比值。此前恢复还给 $\alpha$ 的完整权参数式，本篇不需要重新展开它。

原 mean 记为

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,\quad
\mathsf D=G\operatorname{diag}(a,b,c,d),\quad
d=\mathsf D1,\quad F=\frac12\tau d.
\tag{7}
$$

下标 $d_i$ 与独立的第四权 $d$ 保持区别。

## 2. t=1 闭面的原单位返回

令 $s=b+c$。在 $t=1$ 上，直接使用原矩多项式 (4)：

$$
\mathscr P(1)=\gamma(s),\qquad
\mathscr P'(1)=3c(s-1)(s-\tfrac12).
\tag{8}
$$

$\mathscr P'$ 已为单位，所以 $(s-1)(s-\tfrac12)$ 在该闭面上为单位。由 $\mathscr P=0$ 得 $s=0$，即 $c=-b$。并且

$$
\mathscr B(1)=bc(s-1)(s-\tfrac32)=\frac32bc.
$$

故原 (5) 准确变为

$$
a(y-x)=-3eb.
\tag{9}
$$

此时 $d_D=b+c=0$、$e_D=b+c=0$，而

$$
d_B=ax+ce+d,\qquad d_C=ay+be+d.
$$

所以同一个第四原 mean 为

$$
E_D=-2b(d_B-d_C)
=-2\left[ab(x-y)-2eb^2\right]
=-2eb^2.
\tag{10}
$$

$e,b$ 都是旧单位；(10) 普通返还 $1$。因此

$$
\boxed{t-1\ \text{在整个原 }AD=0\text{ 商中为单位}.}
\tag{11}
$$

这一结论来自 $t=1$ 整闭面上的普通单位证书，保留所有幂零厚度。

## 3. 两个原二阶矩同时成为单位

置

$$
\mu=b+ct,\quad p_2=b+ct^2,\quad p_3=b+ct^3,\qquad
Q=\mu^2-\frac{p_2}{2}.
\tag{12}
$$

$Q$ 就是 $\Lambda(X_B+tX_C)^2$，而

$$
\mathscr P=\mu^3-\frac32\mu p_2+\frac12p_3.
$$

有未取商的完整多项式身份

$$
\boxed{
bc\,t(1-t)^2
=\mu p_3-p_2^2
=2\mu\mathscr P+2Q(p_2-\mu^2).
}
\tag{13}
$$

左侧的每个因子均已在原商支付。取 $\mathscr P=0$ 后，(13) 同时给出

$$
\boxed{Q,\quad p_2-\mu^2\quad\text{为单位}.}
\tag{14}
$$

例如 $Q^{-1}=2(p_2-\mu^2)/[bc\,t(1-t)^2]$ 是同一原商中的显式逆。不需要先判断 $\mu$ 是否为零。

另一个直接原身份是

$$
\boxed{
(1-t)\mathscr B+\frac{t(b+c)}3\mathscr P'=c\mathscr P.
}
\tag{15}
$$

以已付的 $\mathscr P'$ 取商并使用 (6)，得到

$$
(1-t)r=t(b+c).
\tag{16}
$$

$t,1-t,r$ 均为单位，所以 $b+c$ 为单位。

最后，在 $b+c=1$ 的闭面，

$$
\mathscr P(t)=\gamma(b)(1-t)^3,\qquad
\mathscr P'(t)=-3\gamma(b)(1-t)^2.
$$

由 (11) 和 $\mathscr P=0$ 得 $\gamma(b)=0$，与 $\mathscr P'$ 单位矛盾。于是 $b+c-1$ 也是整个原商中的单位。

## 4. 原 E_D 的尺度消元

令

$$
R=1-2d.
$$

$R$ 已由全图插值支付。用 (3)、(6) 计算真实行和：

$$
\begin{aligned}
d_D&=\mu,\\
d_B&=e(a\alpha+c)+d,\\
d_C&=e(at\alpha+r+b)+dt,\\
F&=e(a\alpha\mu+cr+bc)+d\mu.
\end{aligned}
\tag{17}
$$

将 (17) 代入原 (7)，得到未删项的第四 mean：

$$
\boxed{
E_D=-2RQ+
2e\left[2a\alpha Q+cr(2\mu-t)
+bc(2\mu-1-t)\right].
}
\tag{18}
$$

式 (16) 另外给

$$
\begin{aligned}
&(1-t)\left[cr(2\mu-t)+bc(2\mu-1-t)\right]\\
&\qquad
=c\left[t(b+c)(2\mu-t)+b(1-t)(2\mu-1-t)\right]
=2cQ.
\end{aligned}
\tag{19}
$$

所以在原 $\mathscr P,(5)$ 商中，(18) 的准确等价形式为

$$
\boxed{
(1-t)E_D
=2Q\left[-R(1-t)+2e(a\alpha(1-t)+c)\right].
}
\tag{20}
$$

由于 $1-t,Q$ 都是已经支付的单位，$E_D=0$ 恰给

$$
2e(a\alpha(1-t)+c)=R(1-t).
\tag{21}
$$

右端和 $e$ 都是旧单位，因此 $a\alpha(1-t)+c$ 成为单位，且

$$
\boxed{
e=\frac{R(1-t)}{2[a\alpha(1-t)+c]}.
}
\tag{22}
$$

这是同一个原第四均值的双向消元，不是对原尺度作数值选择。

## 5. 完整原行和及仍未闭合的方程

令

$$
u=\frac{e}{1-t},\qquad \rho=\frac R2.
$$

由 (6)、(16)、(21)，有

$$
\boxed{
ax=\rho-cu,\qquad
ay=t(\rho+bu),\qquad e=(1-t)u.
}
\tag{23}
$$

因此原行和及 $F$ 全部成为

$$
\boxed{
\begin{aligned}
d_A&=\frac{\rho\mu-bc(1-t)u}{a},\\
d_B&=\frac12-ctu,\\
d_C&=\frac t2+bu,\\
d_D&=\mu,\qquad F=\frac{\mu}{2}.
\end{aligned}}
\tag{24}
$$

最后一个身份直接由
$F=ad_A+bce+d\mu$ 和 $\rho+d=\tfrac12$ 得到，故是原权和及原均值的普通后果。

式 (23)–(24) 没有宣布 $E_A,E_B,E_C$ 自动为零，也没有删去原 $D$ 一次来源或此前恢复中的三次常数条件。其余活动节点、零节点、全部原物理 $H$ 和最高多项式继续保留。$\mu$ 可能为零，未从 (14) 错误推出 $\mu$ 为单位；$u$ 是原 $e/(1-t)$，并非新的任意外部参数。

本篇只把整个 $AD=0$ 原分支进一步压成有完整来源的同一恢复式。它尚未排空该单缺边分支，也未处理另一轨道 $AB=0$ 或完整 $K_4$，普通 Hilbert 不变子空间问题仍未完成。

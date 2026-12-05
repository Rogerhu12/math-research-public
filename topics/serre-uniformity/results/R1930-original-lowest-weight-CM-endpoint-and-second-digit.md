# R1930：原第二交叉系数的最低权 CM 端点与准确第二位

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。结论为**已证明**；使用原 R1913 六分点、严格 Lubin–Tate 参数和指定 $p$ 嵌入。这里证明若干真实非中央值的整性及准确赋值等价，没有证明所需系数对全大素数非零。

## 1. 陈述与归一

令 $p>37$ 为 $11\bmod12$ 的素数，$m=(p-1)/2$，$e=p^2-1$，$n=h'=e/2+2p-1$。使用 [R1913](R1913-original-six-p-crossed-Robert-coefficients.md) 的
$E_0:y^2=x^3+1$、$s^2=-3$、$\zeta=(-1+s)/2$、$\alpha^3=4$、
$K=\mathbf Q(s)$、$\Lambda=\Omega_E\mathcal O_K$ 和原六分点
$Q_i=(-1,0)+(-\alpha\zeta^i,s)$。取 $x=\wp_\Lambda$，$y=\wp'_\Lambda/2$。原有理系数的完整定义是
$$
B_{n,2}=[X^{(n-3)/6}]S(X)^{1-n}(1+3X\partial_X)
\frac{1-34X-8X^2}{1+228X+48X^2+64X^3},\quad
S(X)=\sum_{a\ge0}\frac{(-1)^a\binom{2a}a}{4^a(6a+1)}X^a .
$$
记 $C_2=-6s\alpha^2$、$b_{n,2}=B_{n,2}\bmod p$。R1913 的特征零加法律给
$$
[z^{n-2}]\sum_i\zeta^{-2i}\wp(Q_i+z)=C_2B_{n,2}.
\tag{1}
$$
因 $n-2<p^2$，原严格对数在此前等于参数，且 $C_2$ 为 $p$ 单位，所以此 $B_{n,2}$ 在指定处整。

对 $1\le k\le m+1$，设
$$
w=k(p+1)-3,\qquad t=m+2-k,\qquad \ell=n-w=(p+1)t.
$$
保留 R1913 的算术 Hecke 角色 $\psi_0((a))=u(a)a$ 及三次角色 $\kappa_4$。选定同一复及 $p$ 进嵌入，令 $\nu$ 为 Dirichlet 角色，在指定 $p$ 位取值 $\nu(a)=[a]^t$，其中方括号表示 Teichmüller 代表。因 $1\le t\le m+1<p-1$，$\nu$ 非平凡且导子为 $p$。定义
$$
\lambda_w=\psi_0^w\kappa_4^{-1},\quad
g(\nu)=\sum_{a=1}^{p-1}\nu(a)\zeta_p^a,\quad
J_{p,k}=\frac{g(\nu)}{ep}
\left(\frac{6p}{\Omega_E}\right)^w
L_K\bigl(\lambda_w(\nu^{-1}\circ N),w\bigr).
\tag{2}
$$
$L_K$ 沿素于 $6p$ 的理想定义。因 $w\equiv3\pmod6$，$2,3$ 处的有限角色与原负三次标记相同。这也可解释为相应权 $w+1$ 的 CM 形式的扭值，以下只用理想级数。赋值归一为 $v_p(p)=1$。

**定理。** 全部 $J_{p,k}$ 是非零代数数，在指定 $p$ 位的赋值为非负整数，并且
$$
\begin{aligned}
1\le k\le3:\quad&
 b_{h',2}\ne0\ \Longleftrightarrow\ v_p(J_{p,k})=1,\\
&b_{h',2}=0\ \Longleftrightarrow\ v_p(J_{p,k})\ge2;\\
4\le k\le m+1:\quad&
 b_{h',2}\ne0\ \Longleftrightarrow\ v_p(J_{p,k})=0.
\end{aligned}
\tag{3}
$$
所以最低权 $p-1$ 的 $k=1$ 端点在除去一次 $p$ 后已读取同一原系数；不必把权提高到 $4p+2$ 才读取其第一位。换到另一个 $p$ 位不能代替 (3) 的指定嵌入。

## 2. 三次标记与全整性

令
$$
E_w(z)=\sum_{\lambda\in\Lambda}(z+\lambda)^{-w}
=\frac{(-1)^{w-2}}{(w-1)!}\wp^{(w-2)}(z).
$$
$w>2$，级数绝对收敛。取 R1913 的严格整 Lubin–Tate 同构 $\gamma$，写
$L(T)=z(\gamma(T))=T+O(T^{p^2})$，并令
$$
Y_w(T)=\sum_{i=0}^2\zeta^{-2i}E_w(Q_i+\gamma(T))
=\sum_{a\ge0}y_aT^a.
$$
含阶乘的导数表示本身不足以给 $y_a$ 整。为证明全部整性，取独立参数 $V$、$Z_i=Q_i+\gamma(T)$。Weierstrass zeta 加法式给
$$
\zeta_\Lambda(Z_i+L(V))
=\zeta_\Lambda(Z_i)+\zeta_\Lambda(L(V))
+\frac{y(Z_i)-y(\gamma(V))}{x(Z_i)-x(\gamma(V))}.
\tag{4}
$$
也可由两边的极、留数及 $V=0$ 常数项证明此式。非平凡三次加权和消去共同的 $\zeta_\Lambda(L(V))$。$Q_i$ 的好约化不是无穷远点，故 $x(Z_i),y(Z_i)$ 为 $T$ 的整幂级数；而
$x(\gamma(V))=V^{-2}u_x(V)$、$y(\gamma(V))=V^{-3}u_y(V)$，两个 $u$ 均为整幂级数单位。于是 (4) 分式属于
$V^{-1}\mathcal O[[T,V]]$，其所有正次系数整。这里 $\mathcal O$ 取包含原六分点的未分歧局部整数环即可。

因 $w$ 奇，$[z^{w-1}]\zeta_\Lambda(Z_i+z)=E_w(Z_i)$；又 $w-1<p^2$，代入 $z=L(V)$ 不改变此正次系数。因此 (4) 三次和的 $[V^{w-1}]$ 恰为 $Y_w(T)$，证明每个 $y_a$ 整，特别也涵盖 $p\mid w-1$ 的 $k=4$。

## 3. 真非中央值与同一惯性 Fourier 槽

类数一及六单位重数给
$$
L_K(\lambda_w(\nu^{-1}\circ N),w)
=\frac16\sum_{(a,6p)=1}
\frac{u(a)^w\kappa_4((a))^{-1}\nu^{-1}(Na)}{\bar a^w},
$$
和取非零 $\mathcal O_K$ 元。绝对收敛允许按模 $6p$ 分组。令 $R=\Omega_E/(6p)$，则
$6(6p/\Omega_E)^wL_K$ 等于同样权重乘
$E_w([\bar a]R)$ 的有限和。$E_w$ 是 $x,y$ 的有理函数，故这些都是代数数；这证明 (2) 的代数性。Euler 乘积在此处绝对收敛且非零，因为除去 CM 角色的大小后指数为 $w/2>1$。

写 $b=\bar a$，分开 $R$ 的六部及 $p$ 部。由
$u(\bar b)=u(b)^{-1}$、
$\kappa_4((\bar b))=\kappa_4((b))^{-1}$，
原六部的 Artin 标量 $u(b)b_6$ 使 $Q_i$ 循环移动。
$E_w([c]Z)=c^{-w}E_w(Z)$ 对 $c\in\mu_6$ 成立，所以六部改标恰消去源权 $u(\bar b)^w$；$Nu(b)=1$ 保持范数扭。三次权成为 $\zeta^i=\zeta^{-2i}$，六部映射的核 $\mu_6$ 给六个相同项。同步六分点、源单位或 $p$ 部生成元的变化只使完整和乘一个局部单位，不能将指定嵌入换掉。

以 $\tau^e=p$ 为同一 $p$ 部的 Lubin–Tate 坐标。惯性标量
$a\in\mathbf F_{p^2}^{\times}$ 作用为 $[a]\tau$，而
$\nu^{-1}(Na)=[a]^{-\ell}$。完整 Fourier 求和选出全部而不只是第一返回：
$$
J_{p,k}
=\xi_{p,k}\frac{g(\nu)\tau^\ell}{p}
\sum_{d\ge0}p^dy_{\ell+de},\qquad v_p(\xi_{p,k})=0 .
\tag{5}
$$
这里 $0<\ell<e$，$e$ 个惯性项的求和因子已与 (2) 的 $e$ 相消。

设 $\varpi=\zeta_p-1$。展开
$g(\nu)=\sum_a[a]^t(1+\varpi)^a$。
对 $0\le d<p-1-t$，$a^t\binom ad$ 模 $p$ 的所有次数都介于 $1$ 与 $p-2$，故求和为零；在 $d=p-1-t$ 处，和为 $-1/d!\bmod p$。较早系数被 $p$ 整除而首非零项的 $\varpi$ 阶小于 $p-1$，所以
$$
v_p(g(\nu))=\frac{p-1-t}{p-1},\qquad
v_p(\tau^\ell)=\frac{t}{p-1}.
$$
(5) 的前因子因此为单位；后面的整和收敛，模 $p$ 等于 $y_\ell$，其赋值为非负整数。

## 4. 全部第一返回的准确二项式

因 $\ell<p^2$，$[T^\ell]Y_w(T)$ 也可用严格对数 $z$ 读取。令
$M=n-2=(m+2)p+(m-3)$，由 (1) 得
$$
y_\ell
=(-1)^{w-2}\frac{\binom M{w-2}}{w-1}C_2B_{n,2}
=-\frac{\binom M{w-1}}{\ell}C_2B_{n,2}.
\tag{6}
$$
$\ell\equiv t\ne0\pmod p$，最后的写法避免未付清的 $(w-1)^{-1}$。
由 $(1+X)^M\equiv(1+X)^{m-3}(1+X^p)^{m+2}\pmod p$，
当 $k=1,2,3$ 时，$w-1=kp+k-4$ 的低位依次为
$p-3,p-2,p-1$，均大于 $m-3$，故 $y_\ell\equiv0$。
当 $4\le k\le m+1$ 时，
$$
y_\ell\equiv-\frac1t
\binom{m+2}{k}\binom{m-3}{k-4}C_2b_{n,2}\pmod p.
\tag{7}
$$
两个二项式上下标均在 $0,\ldots,p-1$ 的合法范围，都是单位。
特别 $k=4$ 时，$\binom{m+2}4\equiv3/128$、$t\equiv-5/2$，所以首系数为
$(3/320)C_2b_{n,2}$。这证明 (3) 的后一行，及前三个端点的第一位恒零。

## 5. 被进位遮去的前三个端点的第二位

现在固定 $k=1,2,3$。对 $a=n,n+e$ 定义
$$
D_k(a)=-\binom{a-2}{w-1}/(a-w),\qquad B_a=B_{a,2}.
$$
$B_{n+e}$ 是由 (1) 同样定义的特征零有理系数，暂不假设它整。
置 $j=w-1$，于是 $M-j=\ell-1$。三种 $j<p^2$ 的低位均超过
$M$ 的低位，相减恰一次借位，故
$v_p\binom Mj=1$。$\ell,\ell-1,M$ 皆为单位。令
$a_k=D_k(n)/p\in\mathbf Z_p^\times$。

在二项式卷积中
$$
\binom{M-1+p^2}{j}\equiv\binom{M-1}{j}\pmod{p^2}.
$$
确实，对 $1\le v\le j$，
$v_p\binom{p^2}{v}=2-v_p(v)$。
若 $p\nmid v$，卷积项自带 $p^2$；若 $p\mid v$，$j-v$ 的低位仍超过
$M-1$ 的低位 $m-4$，故 $\binom{M-1}{j-v}$ 被 $p$ 整除（超范围时本来为零）。
再用
$\binom{M-1}j=(\ell-1)\binom Mj/M$、
$\ell+e\equiv\ell-1\pmod p$，得到
$$
D_k(n+e)/p\equiv(\ell/M)a_k\pmod p.
\tag{8}
$$

在同一 Lubin–Tate 参数，
$L(T)=T+cT^{e+1}+O(T^{2e+1})$。
由 $L(-pT+T^{p^2})=-pL(T)$ 得
$pc=-1/(1-p^e)\equiv-1\pmod p$。
中间无其它次数，因为
$L([a]T)=[a]L(T)$ 对所有 Teichmüller 单位成立。
原整三次和
$X(T)=\sum_i\zeta^{-2i}x(Q_i+\gamma(T))$
的 $T^{M+e}$ 系数准确为
$C_2(B_{n+e}+McB_n)$，故
$$
pB_{n+e}\in\mathbf Z_p,\qquad
pB_{n+e}\equiv M B_n\pmod p.
\tag{9}
$$
这是横坐标自身的首返回，无须任何类群可除性。

原整 $Y_w(T)$ 的前两返回为
$$
\begin{aligned}
y_\ell&=C_2D_k(n)B_n,\\
y_{\ell+e}&=C_2\bigl(D_k(n+e)B_{n+e}
+\ell cD_k(n)B_n\bigr).
\end{aligned}
$$
后续 $p^dy_{\ell+de}$（$d\ge2$）都被 $p^2$ 整除，所以
$$
\begin{aligned}
\frac{\sum_{d\ge0}p^dy_{\ell+de}}{pC_2}
&\equiv(1-\ell)a_kb_{n,2}
+\frac{D_k(n+e)}p\,(pB_{n+e})\\
&\equiv a_kb_{n,2}\pmod p.
\end{aligned}
\tag{10}
$$
最后用 (8)–(9)。真实第二返回恰消去多出的 $\ell$ 项；不能截掉该返回，也不能误设 $B_{n+e}$ 已整。由 $a_k$ 与 (5) 外因子均为单位，(10) 给 (3) 的前两行，证明完毕。

## 来源与尚缺输入

- [R1913](R1913-original-six-p-crossed-Robert-coefficients.md)，(1913.7)、(1913.12)、(1913.14)、(1913.16–18)：原六分点、严格参数、三次 Artin 标记及有理系数。
- [R1924](R1924-original-CM-endpoint-and-Robert-two-layer-integral-elimination.md)：原端点及指定素位必须同步。
- NIST Digital Library of Mathematical Functions，§23.10(i)，式 23.10.2，Weierstrass zeta 加法公式；[原式](https://dlmf.nist.gov/23.10.E2)。本文另由极和常数项说明所用形式。

Euler 乘积保证 $J_{p,k}$ 在特征零非零，不能保证其在指定 $p$ 位为单位，也不能保证 $J_{p,1}/p$ 为单位。原正标签余支仍需排除 $v_p(J_{p,1})\ge2$；全部异常曲线的覆盖也仍是独立缺口。此结论未达课题 README 的完成标准。

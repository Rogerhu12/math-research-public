# R1294　原两个 Fourier jet 的同一条闭式 Catalan 行

日期为 2026-11-29。**已证明。** 取 R1286、R1289 的原 $p=6N+5>37$、$k=N+1$、$\ell=2N+1=2k-1$、$v^2=-108$、$v^p=-v$、$\delta\in\mathbf F_p^\times$。保持 $\alpha^3=-1/4$、$u_*^3=-v^2$ 的原 $\mathbf F_p^\times$ 根与 $a_0=S(0)=\delta/(2v^2)$。记
$$
G(x)=S(-v^2x)/a_0=\sum_{r=0}^N g_rx^r,\qquad
g_r=(5/6)_r/(4/3)_r,\qquad b_r=(1/2)_r/r!,\quad \kappa=\delta^3/(12v).
$$
下文 $\operatorname{rev}_N V(X)=X^N V(1/X)$，即使 $\deg V<N$ 也使用同一个 $N$。原第一端 $e$ 和在 $e=0$ 分支的原第四端 $K_4$ 由同一个长 $N+1$ 的行读出，其两个输入一个是原 $G$，另一个只需以 $g_{N-r}/g_N$ 为源作一次一阶递推。

## 1. 三个相同留数与一条对所有输入成立的反射公式

在 R1289 的第二商上设 $t=u/u_*$、$x=t^3$、$z=1-x$、$y=xz$。原 $w^2=z$。实际微分与其 Frobenius 乘子为
$$
\theta_A=\frac{u_*^2a_0}{2}\frac{tG(x)}{z^k}\,dt,\qquad
t^{-p}\theta_A=\frac{u_*^2a_0}{6}\frac{G(x)}{x^{2k}z^k}\,dx .
$$
这里 $3(2k)=p+1$。在 $t=1$，$t^{-p}-1$ 有至少 $p$ 阶零，$\theta_A$ 至多 $k$ 阶极；乘任何在该点正则的函数，留数不受影响。$x=t^3$ 在此不分歧。由 R1286.3 的第一条相对 Cartier 式，$C\theta_A=-\alpha e\,\omega'_2/w'=\alpha e\,du'/(2v z')$。取 $du'/dz'=v^2/(3u_*^2)$，得
$$
\operatorname{Res}_{t=1}\theta_A=\frac{\alpha v}{6u_*^2}e.
\tag{1294.1}
$$
这是 $u$ 直线上的留数。若在二次覆盖的 $w=0$ 处取留数，还会有分歧指数二。

对任意次数至多 $N$ 的 $V(y)$ 写 $n_V(x)=(1-2x)V(y)$，并定义
$$
Q(y)=\frac{z^kG(x)-x^kG(z)}{1-2x},\qquad
Q^*=\operatorname{rev}_N Q,\qquad V^*=\operatorname{rev}_N V.
$$
分子被 $z-x$ 整除，商关于 $x,z$ 对称，故是 $y$ 的次数至多 $N$ 的多项式；也可直接见 §3 的有限式。令 $\Omega=G(x)n_V(x)\,dx/(x^{2k}z^k)$。在 $x=0,1$ 外无有限极，无穷远有 $\Omega=O(x^{-2})dx$，因为分子次数至多 $N+\ell=3k-2$。故其 $0,1$ 留数互负。在对合 $\iota(x)=1-x$ 下
$$
\Omega-\iota^*\Omega
=\frac{(1-4y)Q(y)V(y)}{y^{2k}}dx.
$$
在 $x=0$ 有 $dx=dy/\sqrt{1-4y}$，平方根常数为一。又 $n_V(1-x)=-n_V(x)$。于是同一标记处取留数精确给
$$
\operatorname{Res}_{t=1}\big(n_V(1-x)\theta_A\big)
=\frac{u_*^2a_0}{6}\operatorname{Res}_{x=0}\Omega
=\frac{u_*^2a_0}{12}[y^\ell]\sqrt{1-4y}\,Q(y)V(y).
$$
以 $c_j=\binom{2j}{j}/(j+1)$ 定义 Catalan 矩泛函 $\mathfrak c(X^j)=c_j$，并记 $\langle f,g\rangle=\mathfrak c(fg)$。由于 $\deg(QV)\le2N<\ell$，从 $\sqrt{1-4y}=1-2\sum_{j\ge0}c_jy^{j+1}$ 有无条件公式
$$
\boxed{\quad
\operatorname{Res}_{t=1}\big(n_V(1-x)\theta_A\big)
=-\frac{u_*^2a_0}{6}\langle Q^*,V^*\rangle .
\quad} \tag{1294.2}
$$
所用 $c_j$ 的最大指标为 $2N$，$4N<p$。反射正是在两个实际极之间进行。

## 2. 原第一、第四端在这一行上的输入

对于 $n_V$ 有 $n_V'=(1-4y)V'-2V$，其中左侧对 $x$ 求导，右侧的 $V'$ 对 $y$ 求导。反序后的算子为
$$
\mathcal L=X(4-X)\partial_X+NX-4N-2,\qquad
\mathcal L V^*=\operatorname{rev}_N\{(1-4y)V'-2V\}.
$$
先取 $V_H^*(X)=G(X/4)$。R1137(T47–48) 的实际方程 $6s(1-s)G'(s)+(2-5s)G(s)=2$ 与 $N=-5/6$ 给 $\mathcal L V_H^*=4/3$。所以 $n_{V_H}'=(4/3)y^N$，而 $n_{V_H}(0)=g_N/4^N$ 为单位。在原标记 $x=1$ 有 $n_{V_H}(1-x)-g_N/4^N=O(z^{N+1})$；这里 $N+1<p$。结合 (1294.1–2) 及 $u_*^3=-v^2$ 得
$$
\boxed{\quad e=\frac{v u_*a_0\,4^N}{\alpha g_N}\,
                \langle Q^*,G(X/4)\rangle.\quad} \tag{1294.3}
$$

真实第二输入来自 R1289.1 的 $n(x)=v(1-2x)B_0(-4v^2y)=(1-2x)W(y)$。其全次数导数为
$$
n'(x)=\kappa D_N(4y),\qquad
D_N(s)=\sum_{j=0}^N\frac{2g_j}{3j+2}s^j .
$$
确实 R1076 的 $\mathscr H(x)=(1-2x)G(4y)$，由 $\Psi=UVS(U^3)=\delta U\mathscr H/(2v)$ 可逐函数核对。R1137(T52) 因此给 $\mathscr H^2=D_N(4y)-g_N^2(4y)^\ell$。最后这一个项在 $x=0$ 有 $\ell$ 阶零。R1289.1 已给 $n'=\kappa[\mathscr H^2]_{\le\ell-1}$，而 $\deg_xD_N(4y)\le2N=\ell-1$，得到所示全多项式等式。由 R1289.2，在 $e=0$ 时，$\operatorname{Res}_{t=1}(n(1-x)\theta_A)=-\alpha\delta^2vK_4/(36u_*^2)$。所以
$$
\boxed{\quad e=0\ \Longrightarrow\
K_4=-\frac{6vu_*a_0}{\alpha\delta^2}\,\langle Q^*,W^*\rangle .
\quad} \tag{1294.4}
$$
这里对真实旁列的 Cartier 识别保留其第一端前提。(1294.2) 本身适用于所有 $V$。

也可从原唯一 $C_A$ 验证这一步降极。在 $e=0$ 时令 $A^\sharp(x)=C_A(-x)/(x^\ell z^N)$；这是 $t^{-p}A(u)/u_*^2$，且 $3(A^\sharp)'=a_0G(x)/(2x^{2k}z^k)$。于是 $A^\sharp(x)+A^\sharp(z)=P(y)/y^\ell$，其中 $P(y)=z^k C_A(-x)+x^k C_A(-z)$ 次数至多 $N$。取导数得 $3(y\partial_y-\ell)P=a_0Q/2$，每个 $j-\ell$ 在 $0\le j\le N$ 都可逆。反射后的 $A^\sharp n'dx$ 在无穷远正则，两个有限留数互负。分部所得原第四端为 $-\frac{3\delta u_*}{2\alpha}\,[y^{2N}]\left(\frac{D_N(4y)P(y)}{\sqrt{1-4y}}\right)$。逐系数将 $1/(j-\ell)=-1/(2N-j+1)$ 转给 $D_N(4y)/\sqrt{1-4y}$ 的普通积分；该积分在所用次数内正是 $(n(x(y))-n(0))/\kappa$，所有积分分母至多 $\ell<p$。$\deg Q<\ell$ 使常数项无贡献。这再次给 (1294.4) 的同一 $\sqrt{1-4y}$ 配对。

## 3. 这条 Catalan 行的全部槽

写 $h_0=h_1=1$、$h_d=h_{d-1}-y h_{d-2}$，即 $h_d(y)=(z^{d+1}-x^{d+1})/(z-x)$。逐项分出 $x^iz^i$ 得
$$
Q(y)=\sum_{i=0}^Ng_i y^ih_{N-i}(y).
$$
令 $U_d$ 为第二类 Chebyshev 多项式，$U_0(t/2)=1$、$U_1(t/2)=t$、$U_{d+1}(t/2)=tU_d(t/2)-U_{d-1}(t/2)$。有 $t^{2d}h_d(1/t^2)=t^d U_d(t/2)$。反序 $g_{N-d}=g_N b_d$ 可由相邻项及 $N=-5/6$ 直接核定。记 $\pi_j(t^2)=U_{2j}(t/2)$，于是
$$
Q^*(t^2)=g_N\sum_{d=0}^N b_d t^d U_d(t/2).
$$
从 $U_d$ 连续乘 $t$ 共 $d$ 次，全程不会越过零指标，故 $t^d U_d(t/2)=\sum_{j=0}^d\binom dj\pi_j(t^2)$。而
$$
\sum_{d=j}^N b_d\binom dj
=\frac{(1/2)_j}{j!}\frac{(j+3/2)_{N-j}}{(N-j)!}
=(2N+1)b_N\,\frac{\binom Nj}{2j+1}.
$$
由 $g_N b_N=g_0=1$，置 $C=g_N(2N+1)b_N=\ell\ne0$，得 $Q^*=C\sum_{j=0}^N\binom Nj\pi_j/(2j+1)$。

为核矩及全行，可先在整数上取 $t=Z+Z^{-1}$。$\mathfrak c(f(t^2))$ 的意思是将变量 $X=t^2$ 代入后读 $\operatorname{CT}_Z(1-Z^2)f((Z+Z^{-1})^2)$，因为单项给 $\binom{2r}r-\binom{2r}{r-1}=c_r$。由 $(1-Z^2)\pi_j=Z^{-2j}-Z^{2j+2}$ 得
$$
\langle\pi_j,X^r\rangle
=\binom{2r}{r-j}-\binom{2r}{r-j-1}
=\frac{2j+1}{2r+1}\binom{2r+1}{r-j}.
$$
外界二项式取零。这也表明 $\pi_j$ 与次数小于 $j$ 的多项式正交，且它首一、范数一；故该 $N+1$ 阶 Catalan 矩阵行列式为一。上式恰消 $Q^*$ 中的 $2j+1$；整数 Vandermonde 给真正需要的指定行
$$
\boxed{\quad
\langle Q^*,(X/4)^r\rangle=C\mu_r,\qquad
\mu_r=\frac{\binom{N+2r+1}{r}}{4^r(2r+1)}\qquad(0\le r\le N).
\quad} \tag{1294.5}
$$
各分母是单位，二项式最高上标 $3N+1<p$。

## 4. 一个平衡终止和及其原反序所迫的一阶输入

由 $\mathcal L W^*=\kappa\,\operatorname{rev}_N D_N(4y)$ 及 $g_{N-r}=g_Nb_r$，
$$
\operatorname{rev}_N D_N(4y)
=-4^{N+1}g_N \sum_{r=0}^N\frac{b_r}{6r+1}(X/4)^r.
$$
令 $W^*=\kappa4^N g_N\sum_{r=0}^N H_r(X/4)^r$。在 $s=X/4$ 上，$\mathcal L=4s(1-s)\partial_s+4Ns-4N-2$。逐系数给
$$
\boxed{\quad H_{-1}=0,\qquad
(r+1/3)H_r-(r-1/6)H_{r-1}=-\frac{b_r}{6r+1}
\quad(0\le r\le N).\quad} \tag{1294.6}
$$
特别 $H_0=-3$，在顶端不会生 $N+1$ 次项。所用 $r+1/3$、$6r+1$ 都是单位。故 (1294.3–5) 完整写作
$$
\boxed{\begin{aligned}
e&=\frac{vu_*a_0 4^N C}{\alpha g_N}\sum_{r=0}^N\mu_r g_r,\\
e=0\ \Longrightarrow\quad K_4
&=-\frac{6vu_*a_0\kappa 4^N g_N C}{\alpha\delta^2}\sum_{r=0}^N\mu_r H_r .
\end{aligned}} \tag{1294.7}
$$
第一个和由二倍参数的阶乘恒等式及 $1/(2r+1)=(1/2)_r/(3/2)_r$，准确是
$$
\sum_{r=0}^N
\frac{(7/12)_r(13/12)_r(1/2)_r(5/6)_r}
     {(7/6)_r(3/2)_r(4/3)_r r!}.
$$
模 $p$ 的 $5/6=-N$，上下参数和相差一；只使用所示有限和。第二输入保留全部 $b_r=g_{N-r}/g_N$，它的齐次相邻比恰为 $g_r/g_{r-1}$。同一 Catalan 行及其行列式均已计算。其在这两个实际输入上的同时消失尚未排除。全文为纸面证明。

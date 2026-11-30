# R1534　原椭圆对数深度的有向生成元界与两、三个半点根的定量上界

**已证明：在所列原标量分支上的定量深度上界及全塔自然商推论。**

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。沿 R1336–37、R1368、R1531 的同指标原分支，$d=19,43,67,163$，$p\equiv11\bmod12$ 在 $\mathbf Q(\sqrt{-d})$ 惰，$B_p(G_d)=Z^p>1$，$p$ 充分大。下文的常数可以在四个 $d$ 上取最大。写 $D_0=\mathbf Q(\sqrt{3d})$，$E_0:Y^2=X^3+1$，$[2]R=P$，$g_i=Y/(X+\zeta^i)$，$r_0=t=3,9,21,231$ 依次取值，$r_j^2=A+\zeta^j$，$A=t^2-1$，$r_0r_1r_2=Y(P)$。使用 R1368、R1531 选定的同一个 $H=\mathbf Q(\zeta,r_1,r_2)$ 的 $p$ 位 $w$，$v_w(p)=1$，剩余域 $\mathbf F_{p^2}$，其 Frobenius 互换 $r_1,r_2$ 并固定 $R$。设
$$
s=v_w\big(\log_{E_0}([p+1]P)\big)=v_w\big(\log_{E_0}([p+1]R)\big).
$$
$[-p]$ 是平方 Frobenius，故上述点落在第一形式球；乘二不改 $p$ 深度，非挠性与第一球对数的单射性使 $s$ 为有限正整数。R1368 的椭圆第二位 $\tau_P=0$ 对应 $s\ge2$，在此范围 R1531 的 $\tau_2=0$ 对应 $s\ge3$。

对实际两个标量 $c_0,c_{12}$ 有
$$
\begin{array}{ll}
c_0=1:&p^{s-1}\sqrt{3d}\ \le (2+o_d(1))\sqrt Z,\\
c_{12}=1:&s\ll_d (p/\log p)^{2/3},\\
c_0=c_{12}=1:&s\ll_d(p/\log p)^{3/5}.
\end{array}                                                        \tag{1}
$$
第一行的 $Z$ 是同一个原分母的正 $p$ 次根。后两行只以 R1531 的真实 $H$ 中 $p$ 次根为输入，保留首调节子为零及 $\tau_2=0$。未推出 $s\le2$ 或原完幂不存在。

## 1　原定向生成元读取整条深度

若 $c_0=1$，R1531 §4 给实际 $\eta\in\mathcal O_{D_0}$，$|N\eta|=Z$，$z_0=-\eta/\bar\eta$，$z_0^p=g_0([p]R)/g_0(R)$。$D_0$ 的两个 $p$ 位分裂且 $\eta$ 均为单位，$\eta/\bar\eta\equiv1$。在 $S=-R$ 正规化 $F_0(U)=g_0(U)/g_0(S)$。沿 $E_0$ 的不变时间，用 $\partial=2Y\partial_X+3X^2\partial_Y$ 及 R1531 (8)，有 $(\partial\log g_0)(S)=-2t$，为 $p$ 单位。正规化单位的对数在第一球有这个可逆线性系数，故
$$
 v_w\log F_0([p]R)=s,\qquad
 v_w(\eta-\bar\eta)=v_w\log(\eta/\bar\eta)=s-1.                    \tag{2}
$$
第一式也直接由整局参上的单位展开及形式对数均在第一球等距得到；第二式用 $F_0([p]R)=(\eta/\bar\eta)^p$。$\eta-\bar\eta\ne0$，否则原定向理想等于其互素的共轭，而 $Z>1$。因 $3d$ 是基本判别式，$\eta-\bar\eta=b\sqrt{3d}$、$b\in\mathbf Z$，遂 $p^{s-1}\mid b$。R1531 (4) 在 $a_0=0$ 给 $|\log|\eta/\bar\eta||=o_d(1)$，同时 $|\eta\bar\eta|=Z$，故两个实绝对值各为 $(1+o_d(1))\sqrt Z$。无论它们的符号是否相同都得第一行，特别
$$
 s\le 1+\frac{\log Z}{2\log p}+O_d(1/\log p)
   =1+\frac{p\,\widehat h(G_d)}{2\log p}+O_d(1/\log p)
$$
（R1396 §4 的同一个 David 高度估计）。$v_p(b)=s-1$ 精确，故 $s\ge3$ 时照样使用该同一整数。R1388 §1 的 $W([p]\widehat\phi R)/W(\widehat\phi R)$ 正是 $g_0([p]R)^2/g_0(R)^2$；其两个平方因子仍是该文的 (DF.1)。

## 2　真正小高度根和整数导数矩阵

$c_{12}=1$ 时取 $I=\{1,2\}$；若另有 $c_0=1$ 也可取 $I=\{0,1,2\}$。记 $b=|I|$。对每个 $i\in I$，R1531 (1) 的 $a_i=0$，给全球数 $u_i=-z_i\in H^\times$，满足
$$
        u_i^p=F_i([p]R),\quad F_i(U)=g_i(U)/g_i(S),\quad F_i(S)=1.
$$
因为 $[p]R\equiv S$ 且 $H_w$ 未分歧，存在的 $p$ 次根 $u_i$ 约为一，$F_i([p]R)\in1+p^2\mathcal O_w$；$\partial\log F_i(S)=-2r_i$ 全是单位（避掉仅依 $d$ 的有限素数），故 $s\ge2$。在这一个位 $\log u_i=\log F_i([p]R)/p$。固定有理函数高度或 R1531 的精确估值和实复界给
$$h(u_i)=h(F_i([p]R))/p\ll_d p .                                  \tag{3}$$
例如 $g_i^2=(X-e_j)(X-e_k)/(X-e_i)$，$e_i=-\zeta^i$，而 $h(X([p]R))=2p^2\widehat h(R)+O_d(1)$。

取整数 $K\ge1$、$N=(K+1)^b<p/2$，以所有 $0\le m_i\le K$ 的多指标 $\mathbf m$ 编列。置
$$
 L_{\mathbf m}(U)=\sum_i m_i\,\partial g_i(U)/g_i(U),\qquad
 H_{0,\mathbf m}=1,\quad
 H_{j+1,\mathbf m}=p\,\partial H_{j,\mathbf m}+L_{\mathbf m}H_{j,\mathbf m}.
                                                                    \tag{4}
$$
每一行在 $S$ 正则且 $p$ 整。更具体地选同一个 $H$ 上整系数二元多项式 $W(X,Y)$ 清掉所有 $\partial g_i/g_i$ 的分母，在有限例外外 $W(S)$ 是 $p$ 单位。于是 $L_{\mathbf m}=V_{\mathbf m}/W$，各 $V_{\mathbf m}$ 的系数是固定代数整数的 $\mathbf m$-线性组合。写 $H_{j,\mathbf m}=A_{j,\mathbf m}/W^j$，未约简二变量多项式的递推为
$$
 A_{j+1,\mathbf m}=p\left(W\partial A_{j,\mathbf m}
               -j(\partial W) A_{j,\mathbf m}\right)+V_{\mathbf m}A_{j,\mathbf m}.
$$
每步总次数仅增加固定常数，$\deg A_{j,\mathbf m}=O_d(j)$。在每一复嵌入以系数绝对值之和计，乘法次可乘，$\partial$ 的范数损失至多固定常数乘当前次数；故
$\|A_{j,\mathbf m}\|_1\le (C_d p(j+K+1))^{j}$（增大固定 $C_d$）。取固定整数清 $S$ 的两个坐标分母。对每个 $j$，乘所有同一行 $H_{j,\mathbf m}(S)$ 以同一个 $p$ 单位 $b_j\in H^\times$，例如 $W(S)^j$ 乘上述固定整数的 $O_d(j)$ 次幂，可使全行是代数整数，且各复嵌入的系数对数上界为 $O_d(j\log(p(j+K+1)))$。此正规化对所有阶只需避固定例外。

模 $w$，(4) 在 *函数层* 约为 $L_{\mathbf m}^j$，故前 $N$ 行的矩阵约为节点
$\lambda_{\mathbf m}=-2\sum_i m_i\bar r_i$ 的 Vandermonde 矩阵再乘行单位。两变量时，$\bar r_1/\bar r_2$ 的 $p$ 次幂是其倒数；若属 $\mathbf F_p$ 就为 $\pm1$，而 $r_1^2-r_2^2=\zeta-\zeta^2$ 在此非零。故 $K<p$ 时节点皆不同。三变量时 $t,r_1,r_2$ 在 $\mathbf Q$ 上独立（固定 $\zeta$ 的两个独立变号，再用 $t\ne0$）。每个非零差 $\alpha=\sum_i(m_i-n_i)r_i$ 是非零整代数数，$|N_{H/\mathbf Q}\alpha|\le C_d K^8$。若 $\alpha\equiv0\bmod w$，则因 $f(w/p)=2$ 有 $p^2\mid N\alpha$。因此 $C_dK^8<p^2$ 已足排尽所有节点碰撞。

## 3　同一个非零全球值的上、下界

取上述整矩阵前 $N-1$ 行的有符号极大子式为 $c_{\mathbf m}$（按固定列序）。这组数全是代数整数，每个复绝对值至多 $\exp(C_d N^2\log p)$，由上一节行界及排列的 $(N-1)!$ 得到。它们准确杀掉 $0,\ldots,N-2$ 行，而配原第 $N-1$ 行（阶数 $N-1$）给一个 $w$ 单位，这是完整 Vandermonde 行列式与行单位之比。用这些同一全球系数形成
$$
             A_p=\sum_{\mathbf m}c_{\mathbf m}\prod_{i\in I}u_i^{m_i}
                               \in H.                                 \tag{5}
$$

在 $S$ 的不变时间坐标 $\operatorname{Exp}(p x)$ 上，正规化芽
$\prod_i F_i(S+\operatorname{Exp}(p x))^{m_i/p}$ 取常数为一的支，其第 $j$ 阶普通导数为 $H_{j,\mathbf m}(S)$：链式法给 (4)，在特征零形式幂级数中逐阶唯一。对 $x\in p\mathcal O_w$，$p$ 进对数和指数实际收敛并给同支；也可由 $w$ 整的 $H_j(S)$ 和 $\sum_j H_j(S)x^j/j!$ 的收敛验证。代 $x=\log_{E_0}([p+1]R)/p$，$\operatorname{Exp}(p x)=[p+1]R$，故 (5) 恰是上述芽的和在真点的值。其第一非零系数在阶 $N-1$ 且为单位，因 $N<p/2$。对 $N\le j<p$ 后项均严格更深；对 $j\ge p$，$v_p(j!)\le(j-1)/(p-1)$，因 $v_w(x)=s-1\ge1$，亦有 $j(s-1)-v_p(j!)>(N-1)(s-1)$。故这个具体代数数非零，且
$$
                    v_w(A_p)=(N-1)(s-1).                             \tag{6}
$$
此处不存在需要另找一条大系数向量以避开实际评价点的问题；同一实际点的下一阶单位已经给非零。

上界在每个有限位或复嵌入用
$\max_{\mathbf m}\prod|u_i|^{m_i}\le\prod_i\max(1,|u_i|)^K$，系数的有限位无分母，复位加 $\log N$。由 (3) 得
$$
 h(A_p)\ll_d N^2\log p+Kp .
$$
另一方面 $h(A_p)=h(A_p^{-1})$、$[H:\mathbf Q]=8$ 和 $f(w/p)=2$ 使其至少为 $(N-1)(s-1)\log p/4$。因而
$$
 s\ll_d 1+N+\frac{Kp}{N\log p}.
$$
两、三变量分别取 $K=\lfloor(p/\log p)^{1/3}\rfloor,\ \lfloor(p/\log p)^{1/5}\rfloor$。前者 $N<p/2$，后者同时有 $N<p/2$ 及 $C_dK^8<p^2$，对充分大 $p$ 全部成立。这就给 (1) 的后两行。若 $\tau_P=0$ 而共轭固定单位的首调节子非零，则 R1368 (HU.3) 强制 $c_{12}=1$，也可用两变量界；若固定单位调节子模 $p$ 为零且 $c_{12}\ne1$，对应全球根的中心值需另行处理，本篇未将其纳入此二变量证明。全篇未运行数学程序。

## 4　同一特征素数的全扭塔与 Rubin 读数

在 R1369 (HS.1–2) 取 $M=M_d,\ G=G_d$, $q=p$，$L=\mathbf Q(\sqrt{-3})$，其上 $\mathfrak q=(p)$ 惰。这里 $p\nmid B_p$，用的是 R1369 §3 末单列的**同指标本征素数**入口。R1361 §1、R1336 §1 的固定变换是 $x=(3d)X,\ y=(3d)^{3/2}Y$，故 $dx/(2y)=(3d)^{-1/2}dX/(2Y)$，在所选 $p$ 位是单位倍。真点取负亦只乘单位。$\log_\omega$ 延拓至局部点群，乘 $p+1$ 为单位。因此该文的 $h_p=v_p(\log_\omega G)-1$ 恰为 $s-1$。对每个 $k\ge1$，以 $V_k=M[p^k], F_k=L(V_k),\Delta_k=\mathrm{Gal}(F_k/L)$，(HS.1)、(HS.3–4) 给普通类群到原自然模的等变 Hom（亦即原严格 Selmer 核）为 $\mathcal O_{L,p}/p^{\min(k,s-1)}$，可见最大商为 $M[p^{\min(k,s-1)}]$。全塔最大长度因此满足 (1) 相应的上界；第一支还给 $p^{s-1}\le(2+o_d(1))\sqrt{Z/(3d)}$。R1369 §4 原归一的非零反圆分 Rubin 值满足 $v_p(\mathscr L_{M,p}(1))=2(s-1)$，从而有同样的三条上界乘二（第一行对数化后使用）。这没有混入真正分母素数 $\ell\mid Z$ 上的另一深度 $h_\ell=p\,v_\ell Z-1$；也未界定同一扭域类群的其他表示型。
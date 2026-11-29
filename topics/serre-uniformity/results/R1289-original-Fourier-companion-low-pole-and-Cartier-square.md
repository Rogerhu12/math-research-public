# R1289：实际 Fourier 旁列消去三倍高极与原第四端的单平方读数

日期：2026-11-29。**已证明。** 保持 R1286 的 $p=6N+5>37$、$k=N+1$、$\ell=2N+1$、$v^2=-108$、$v^p=-v$、$\delta\in\mathbf F_p^\times$，以及原 $\Psi=UVS(U^3)$、$\deg S=N$、$[X^N]S=-1$。在第二份原椭圆 $E_2$ 令 $u=U_2$、$X=u^3/v^2$、$w=V_2/v$、$z=w^2=1+X$。$\alpha\in\mathbf F_p^\times$ 是 R1286 的 $\alpha^3=-1/4$，$u_*^3=-v^2$、$u_*\in\mathbf F_p^\times$。以下全部降极以原第一端 **$e=0$** 为前提。

## 1. 原旁列与平移后的完整多项式

在第一份椭圆上，R1137(T40) 前的实际 $\Phi(V)$ 给
$$
 n_0=\Phi(V),\qquad \Psi^3=2V^p+3U^p\Psi-6n_0 .
$$
这里同时使用原 $\Psi^2=U^p+2\delta\mathcal R$。R1137 的纯极基给 $q_3=-V$、$\Phi(q_3)=a_3 q_{p-2}$、$a_3\ne0$。所以 $n_0$ 的唯一极点为 $O$、准确极阶 $p-2$。它在 $[-1]$ 下奇、在 $U\mapsto\zeta U$（$\zeta^3=1$）下不变，故 $n_0=V B_0(U^3)$，$\deg B_0=N$。

在原 genus 四的第一商记 $T=\pi_1-Q$。R1286 的 $b(\pi_1)=1/(1-z)$、$b=(v-V)/(2v)$ 及 $b(T+Q)=1/(1-b(T))$ 明确给 $b(T)=z$。所以
$$
 n(z)=n_0(T)=v(1-2z)B_0(-4v^2z(1-z)),\qquad \deg n=\ell.
$$
用 R1076 的 $\Psi(T)^3=-\delta^3\mathscr T(z)/(2v)$、$\Psi(T)=\delta\,U(T)\mathscr H(z)/(2v)$ 展开旁列，则 $U(T)^p\Psi(T)$ 为常数乘 $[z(1-z)]^{2k}\mathscr H(z)$，从 $\ell+1$ 次才开始。$V(T)^p=-v(1-2z^p)$。因已付 $\deg n=\ell$，
$$
 \boxed{\quad n(z)=-v/3+\frac{\delta^3}{12v}\,[\mathscr T(z)]_{\le\ell},
 \qquad n'(z)=\frac{\delta^3}{12v}\,[\mathscr H(z)^2]_{\le\ell-1}. \quad}       \tag{1289.1}
$$
特别 $n(0)=-v/3$、$n'(0)=\delta^3/(12v)$ 均非零。这是同一个 Fourier 旁列，在此标记处的截断由其实际极阶保证。

## 2. 原第四端可用这一低极旁列替换

设 $\theta_0=w^{-2k}\Psi_2\omega_2$，它在 genus 四上是 $\alpha\eta^p\Psi_2h$。原 R1061 §§19、21 在 $e=0$ 时给 $C_{\rm rel}(F_Q\Psi^j h)=0$，$j=1,2,3$。由 $dH_+=F_Qh$ 及 R1286 的 $H_+=(\delta\alpha)^{-1}\eta^{-p}\Psi_2$，取 $d(H_+\Psi^j)$ 的 Cartier 得
$$
 C_{\rm rel}(\theta_0\Psi^i)=0\qquad (i=0,1,2).
$$
这里 $\Psi=\Psi(\pi_1)$。R1061 的实际平移给 $\Psi(\pi_1)-\Psi(T)=h_Q(T)^p$，$h_Q=(V-v)/U$。用二项式和 Cartier 的 Frobenius 乘法规则，三条零式在 $\Psi(T)$ 上也成立，且两者三次幂之差乘 $\theta_0$ 的 Cartier 为零。现在用 §1 的原旁列式，$V(T)^p$ 与 $U(T)^p\Psi(T)$ 两项在乘 $\theta_0$ 后的 Cartier 也为零。从而
$$
 C_{\rm rel}(\theta_0\Psi(\pi_1)^3)=-6C_{\rm rel}(\theta_0 n(z)).
$$
旧左边在 R1286.3 已严格下降到第二椭圆，右边的 $n(z)$ 也是其函数；两次可分拉回均可消去。$w'=V_2'/v^p=-V_2'/v$，故在 $u$ 直线上，得到
$$
 \boxed{\quad C_{\rm rel}(\theta_0)=0,\qquad
 C_{\rm rel}\big(n(z)\theta_0\big)
 =-\frac{\alpha\delta^2K_4}{12v(1+X')}\,du'.\quad}                          \tag{1289.2}
$$
确实 $\theta_0=uS(v^2X)du/(2(1+X)^k)$，且 $\omega_2'/w'=-du'/(2v(1+X'))$。所以 $\theta_0$ 和 $n(z)\theta_0$ 都是 $u$ 直线上的真微分。此替换依赖全部三条低插入零式，未在 $e\ne0$ 时删除高极。

## 3. 两个有界原函数与唯一共振以下的多项式部

记 $F_A(X)=S(v^2X)/2$、$F_B(X)=n(1+X)F_A(X)$。两源分别是
$$
 \theta_A=\frac{uF_A(X)}{(1+X)^k}du,\qquad
 \theta_B=\frac{uF_B(X)}{(1+X)^k}du .
$$
第一源在三个 $u^3=-v^2$ 处极阶为 $k$，在无穷远正则。它在当前 $e=0$ 下有唯一形如
$$
 A(u)=\frac{u^2 C_A(X)}{(1+X)^N},\qquad \deg C_A\le N-1,\qquad dA=\theta_A        \tag{1289.3}
$$
的原函数。证明时在几何底域将 proper 分式微分逐极分解。每极阶 $k<p$，Cartier 为零使每个简单极系数为零，逐项积分后的极阶至多 $N$，可取在无穷远值为零。将其投影到 $u\mapsto\zeta u$ 作用的 $\zeta^2$ 角色，得到 (1289.3)；分母可取 $(1+X)^N$，分子次数上界来自无穷远值零。所选空间上的导数单射，因为可能的非恒定 $p$ 次幂必有至少一个 $p$ 重极；常数不在该角色。这也给系数下降。

具体令
$$
 J C=(2+(2-3N)X)C+3X(1+X)C'.
$$
由 $JC_A=F_A$，在 $X=0,-1$ 和最高次分别得
$$
 \boxed{\quad C_A(0)=a_0/4,\quad C_A(-1)=S(-v^2)/(6N),\quad
          [X^{N-1}]C_A=v^{2N}/2 .\quad}                                      \tag{1289.4}
$$
三者都是单位，且 $\deg C_A=N-1$。最高单项系数用 $2-3N+3(N-1)=-1$，以及 $S$ 的原最高系数 $-1$。

第二源用唯一欧除
$$
 F_B=(1+X)^k D_B+R_B,\qquad \deg R_B\le N,\qquad \deg D_B=N+\ell-k=2N.
$$
对多项式原函数 $u^2 E(X)$，导数为 $u(2+3X\partial_X)E\,du$。$0\le j\le2N$ 的 $2+3j$ 全是单位；其首个零指标 $\ell$ 在整个 $D_B$ 的次数以外。因此多项式部无条件有唯一的同次原函数，其中 $[X^j]E_B=[X^j]D_B/(2+3j)$。proper 部只有前三个有限极，没有无穷远极。由 (1289.2)，在 $e=0$ 下，$K_4=0$ 当且仅当这些极的留数为零；它们因 $\mu_3$ 作用按单位相互运输。因此此时且仅此时有完整规范原函数
$$
 B(u)=u^2 E_B(X)+\frac{u^2 C_B(X)}{(1+X)^N},\qquad
 JC_B=R_B,\qquad \deg C_B\le N-1,\qquad dB=n(z)dA.                           \tag{1289.5}
$$
存在性和唯一性的 proper 部证明与 (1289.3) 相同。此处 $n(0)\ne0$，所以 $C_B(-1)=n(0)C_A(-1)$；减去 $n(0)A$ 后由于 $n'(0)\ne0$，若原函数存在，源在每个有限极的极阶准确降一。没有把该非零首极系数当作同一微分的留数。

## 4. 原第四端的一个平方系数

在 $u=u_*$ 用 $z=1+u^3/v^2$ 作参数；$u=u_*(1-z)^{1/3}$，在相对 twist 的同一点 $du'/dz'=v^2/(3u_*^2)$。由 (1289.2) 的简单极
$$
 \operatorname{Res}_{u_*}\theta_B=-\frac{\alpha\delta^2 v}{36u_*^2}\,K_4 .
$$
另一方面 $\theta_B=n\,dA$；取 $d(nA)$ 的留数为零，得到
$$
 \operatorname{Res}_{u_*}\theta_B
 =-u_*^2[z^{N-1}](1-z)^{2/3}C_A(z-1)n'(z).
$$
(1289.1) 在这个系数中可用整个 $\mathscr H(z)^2$，因为 $N-1<\ell$。再用 $u_*^3=-v^2$，准确成为
$$
 \boxed{\quad e=0\ \Longrightarrow\
 K_4=-\frac{3\delta u_*}{\alpha}\,[z^{N-1}]
                 (1-z)^{2/3}C_A(z-1)\mathscr H(z)^2.\quad}                     \tag{1289.6}
$$
权中的 $C_A$ 由原第一端的唯一有界 primitive 决定。以上将原三倍高极源置换为次数 $p-2$ 的真 Fourier 旁列在 $u$ 直线上的多项式，把整个多项式商降到第一个 Euler 共振以下，并给出剩余 proper 留数的确切平方系数。权的端值与最高系数为单位，(1289.6) 的指定系数非零仍待证。全文为纸面证明。

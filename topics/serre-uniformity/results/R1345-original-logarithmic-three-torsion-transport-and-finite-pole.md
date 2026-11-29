# R1345　原对数补项的完整三挠移位、两个全参数端和唯一有限极

2026-11-29。**已证明。** 取 $p=6k-1>37,\ m=3k-1,\ N=k-1,\ \ell=2k-1$，原 $E:V^2=U^3+v^2$、$Q=(0,v)$、$\omega=dU/(2V)=dV/(3U^2)$、$D=d/\omega$。$J$ 是相对 Picard 参数，$\mu$ 是外部谱参数。[R1339](R1339-original-three-torsion-Fourier-cycles-and-terminal-boundary.md) 的 $g_{\pm Q}=U/(V\mp v)^{2k}$、$W_+f(T)=g_Q(T+Q)f(T+Q)$、$\Phi$ 是原线性相对变换。$F,S_\Psi,a_0,c,\kappa=v^2/c^2$ 用 [R1341](R1341-original-logarithmic-second-Pade-and-full-Gauss-matrices.md) 的规范，特别 $\Psi=UV S_\Psi(U^3)$、$\deg S_\Psi=N$、$S_\Psi(0)=a_0$。以下保留 R1333 的 $R=-[G L]_{\mathrm{pol},\mu}$ 在两个实际源上的变化。

## 1. 两个全谱固定端

令 $f_\mu=(U-\mu)^m-(-\mu)^m$、$G^\circ(\mu,J)=\Phi(W_+f_\mu)(J)$。减项保证 $f_\mu(Q)=0$。设 $H_\pm=G^\circ(\mu,\pm Q)$。有
$$
\begin{split}
H_+(\mu)&=2^{1-4k}\sum_{j=0}^N\binom m{3j}(-\mu)^{3j}\binom m{k+j}(v^2)^{-j},\\
H_-(\mu)&=\sum_{j=0}^N\binom m{3j}(-\mu)^{3j}\binom{m-j}{k+j}(2v)^{-2j}.
\end{split}\tag{1345.1}
$$
$\mu^m$ 的源系数已减去；$i<m$ 时 $[\mu^i]f_\mu=(-1)^i\binom mi U^{m-i}$。源的 $\mu_3$ 角色是 $m-i$，$W_+$ 加一、$\Phi$ 反号，故 $[\mu^i]G^\circ$ 的目标角色是 $i\bmod3$。两个标记固定，只留 $i=3j$。

在 $J=Q$，乘 $g_{-Q}$ 后在源取 $T\mapsto T-Q$。由 R1339.1、8 及原加法，源准确为 $(2v)^{1-4k}(V+v)f_\mu/U$。相对 Cartier 输出被 $F(-Q)$ 平移，所得标量保持原值。$V\omega=dU/2$ 的部分是恰当微分，因 $f_\mu/U$ 的次数小于 $p-1$。$U^{m-1-i}\omega$ 的读数等于 $[U^{p-1}]U^{m-1-i}(U^3+v^2)^m$，总次数至多 $4m-1<2p-1$，只取 $k+j$ 个 $U^3$。乘前述常数和 $v(-1)^i\binom mi$ 即得第一式。

在 $J=-Q$，用 $\prod_{a=0}^2g_Q(T+aQ)=1$ 作同一平移，源为
$$
 f_\mu/g_Q(T+Q)=(-2v)^{4k-1}(f_\mu/U)/(V+v)^\ell.
$$
代 $1/(V+v)^\ell=U^2(V-v)^\ell/U^p$。在 $i=3j$ 项有 $U^{m-1-3j}=U(V^2-v^2)^{k-j-1}$，再代 $U=(V^2-v^2)^{2k}/U^p$。在 $V-v$ 坐标须读 $(V-v)^{5k-j-2}(V+v)^{3k-j-1}$ 的 $p-1$ 槽，总次数 $8k-2j-3<2p-1$，故唯一的系数是 $\binom{3k-j-1}{k+j}(2v)^{2k-2j-1}$。两个抽出的 $U^p$ 将 $dV'/3$ 带回 $\omega'$；乘上 $(-2v)^{4k-1}$ 并用 $(2v)^{p-1}=-1$，得第二式。各二项上标小于 $p$。

在真的二挠端 $a^3=-v^2$，还有 $H_+(a)=2^{1-4k}(1-3^m)$。此时所余和等于 $[t^{p-2}](1+t)^m(1+t^3)^m$。用 $(1+t)^{2m}=(1+t^p)/(1+t)$ 及 $(t^2-t+1)^m$ 的次数 $p-1$、最高系数一和 $t=-1$ 处值 $3^m$，即得。此端允许为零。

## 2. 第一导的全部实际系数

目标导数在 $J=Q$ 只保留 $i=3j+1,\ 0\le j\le N$，并有
$$
 [\mu^i](D_J G^\circ)(\mu,Q)=
 (2v)^{1-4k}(-1)^i\binom mi\,
 a_0(v^2)^{2k-j}\frac{\binom m{k+j}}{3(k+j)+1}.
 \tag{1345.2}
$$
这些值逐个为单位。角色断言由 $DU(Q)=2v$ 给出。对这样的 $i$，$[\mu^i]G^\circ(Q)=0$，R1061.66 的第三类乘项 $h_Z(Q)[\mu^i]G^\circ(Q)$ 因此消失。平移源 $T\mapsto T-Q$ 后，$\Psi(T-Q)=\Psi(T)+((V+v)/U)^p$，额外 $p$ 次斜率乘的也是同一零阶 Cartier 输出。故只需对 $(V+v)\Psi U^{m-i-1}\omega$ 施 Cartier，并保留原 $(2v)^{1-4k}(-1)^i\binom mi$。单个 $V\omega$ 项是 $v U^{m-i} S_\Psi(U^3)dU/2$，次数至多 $m-1+3N=p-4$，为恰当微分。剩下 $U^{m-i}(U^3+v^2)S_\Psi(U^3)\omega$ 的读数是
$$
 [Y^{k+j}](Y+v^2)^{m+1} S_\Psi(Y).
$$
在 $U$ 坐标该分子次数小于 $3p-1$，所有指数均 $\equiv m-i\equiv1\bmod3$；$p-1$ 属此余类而 $2p-1$ 不属。令 $x=-Y/v^2$，$0\le k+j\le\ell<p$，$(1-x)^{m+1}\equiv\sqrt{1-x}\bmod x^p$。上述值遂为 $(-1)^{k+j}(v^2)^{m+1-k-j}a_0[x^{k+j}]F(x)$。代 R1137 的 $[x^n]F=(-1)^n\binom mn/(3n+1)$ 于此安全段，即得 (1345.2)。令 $\theta=\mu\partial_\mu$，比较 (1345.1) 第一行的系数还得
$$
 \theta(\theta+1/2)(D_JG^\circ)(\mu,Q)
    =v a_0\,\mu(\theta+1/2)H_+(\mu).
 \tag{1345.3}
$$
因为系数比为 $v a_0(3j+1/2)/((3j+1)(3j+3/2))$，且 $H_+$ 次数 $3N$，不产生越界行。

## 3. 对数源的完整运输

在 R1333.5 写 $L(\xi,w)=L_0(\xi)+wL_1(\xi)$，保留足以读取多项式部分的 $1,\ldots,2m$ 次负幂。对 $\nu=0,1$ 定义
$$
 F_\nu(U,\mu)=-[(U-\xi)^m L_\nu(\xi)]_{\mathrm{pol},\xi}\big|_{\xi=\mu}.
$$
$F_\nu(0,\mu)$ 是源标记 $U(Q)=0$ 的值。两源分别减掉该值后才作 $W_+$，于是全谱有
$$
 \Phi\big(W_+(F_\nu-F_\nu(0,\mu))\big)(J)
 =-[G^\circ(\xi,J)L_\nu(\xi)]_{\mathrm{pol},\xi}\big|_{\xi=\mu}.
 \tag{1345.4}
$$
这是 R1339.6 的合法线性输入和逐系数读取。完整移位 $R^\circ(\mu,J)$ 定义为右边 $\nu=0$ 项加上 $w(J-Q)=U(J-Q)$ 乘 $\nu=1$ 项；此 $w$ 在 $J=Q$ 有二阶极，不能把它移入 Fourier 源。

在 $\mu=0$，$F_0(U,0)=f_R(U)$ 是 R1341 的实际对数源，另有
$$
 F_1(U,0)=\kappa\sum_{j=0}^N
 \frac{(-v^2)^j(-1)^{3j+1}}{3j+1}\binom m{3j+1}U^{m-(3j+1)}
$$
在 $U=0$ 消失。置 $A=\Phi(W_+(f_R-f_R(0)))$、$B=\Phi(W_+F_1(\cdot,0))$。按角色唯一写作 $A=U^2 A_V(V)$、$B=U B_V(V)$，两多项式次数均至多 $\ell-1$。则
$$
 \boxed{\quad C_R=(DB)(Q)=2v B_V(v)=
 2\kappa(2v)^{1-4k}a_0(v^2)^{2k}\binom mk
 \frac{(5/6)_N(1)_N}{(4/3)_N(1/2)_N}\ne0.\quad} \tag{1345.5}
$$
由 (1345.2)，其左边为
$$
 -\kappa(2v)^{1-4k}a_0(v^2)^{2k}
 \sum_{j=0}^N\frac{u_j}{r(r-m)},\qquad
 r=3j+1,\quad u_j=\binom mr\binom m{k+j}.
$$
两个实际分母分别为 $3j+1$ 与 $3k+3j+1=r-m\bmod p$。反射 $j\mapsto N-j$ 同时使 $r\mapsto m-r,\ k+j\mapsto m-(k+j)$，故保留 $u_j$；两端无 $r=0,m$。部分分式遂给该和为 $-2\sum_j u_j/r\,/m$。在 $0\le j<N$ 展开两二项相邻比，通过 $m=-1/2,\ k=1/6$ 得
$$
 u_{j+1}/u_j=\frac{(j+1/2)(j+5/6)}{(j+1)(j+4/3)}.
$$
所约去的 $(j+2/3),(j+7/6)$ 在这个区间均为单位。于是 $u_0=m\binom mk$，且 $\sum_j u_j/r$ 是它乘终止和 $\mathop{{}_3F_2}(1/2,1/3,-N;4/3,4/3;1)$。有限 [Pfaff–Saalschütz 恒等式（DLMF 16.4.3）](https://dlmf.nist.gov/16.4.E3) 的另一底 $1+1/2+1/3-4/3-N=1/2-N$ 在本域正是 $4/3$；该式给 (1345.5) 的 Pochhammer 比。所含分母 $(4/3)_N,(1/2)_N$ 均无 $p$ 因子，而 $(5/6)_N=(-N)_N$ 及 $N!$ 均非零。因此这里支付的是完整和的单位。

最后 $U(J-Q)=2v(V+v)/U^2$，故准确有
$$
 R^\circ(0,J)=U^2\left(A_V(V)+2v\frac{B_V(V)-B_V(v)}{V-v}\right)
              +C_R\frac{V+v}{U}.                          \tag{1345.6}
$$
括号是次数至多 $\ell-1$ 的多项式。在 $J=Q$，最后的弦函数在该点原 additive 参数有首项 $1/t$，所以这里恰有一个简单极；在 $J=-Q$，该弦函数有二阶零。再取 R1339 的 $H_1=\Phi(W_+U^m)=\Phi(((v-V)/(2v))^k)$，其作为 $V$ 多项式的次数为 $\ell-d$。在 $V$ 线上，$3R^\circ(0,J)\omega$ 是 (1345.6) 括号中的多项式加 $C_R/(V-v)$ 后乘 $dV$。因此完整相对读数为
$$
 \boxed{\qquad C_{\rm rel}\big(H_1 R^\circ(0,J)\omega\big)=
 \frac{C_R H_1(Q)}{3}\frac{dV'}{V'-v^p}\ne0.\qquad}\tag{1345.7}
$$
多项式乘积的次数至多 $2\ell-1<p-1$，而 $H_1(V)/(V-v)$ 的多项式部分同样被杀。仅余真实简单主部，其单位由 (1345.5) 与 R1341 的 $H_1(Q)=4(-1)^N\binom{2N}{N}$ 给出。相对 Cartier 对该系数是底域线性的，极点位置为 $v^p$，并与从 $V$ 直线到原 $E$ 的可分拉回相容。此处锁定的是有限端有理微分；$H_1$ 的最高两槽及原 $e,K_4$ 非同时零仍待证明。全文为纸面证明。
# R1278：原 Fourier 一、四阶 jet 在二挠点的同一有限原函数

日期：2026-11-29。**已证明。** 令 $p=6k-1>37$、$N=k-1$、$m=3k-1$、$\ell=2k-1=(p-2)/3$。本篇的椭圆 Fourier 证明在整个这个素数行成立。沿用 R1061、R1095、R1113 的 $E:V^2=U^3+v_0^2$、$v_0^2=-108$、$Q_E=(0,v_0)$、$\omega=dU/(2V)$、$D=d/\omega$。原 $\Psi=UV S(U^3)$、$D\Psi=\delta\in\mathbf F_p^\times$；这里的 $S$ 是原次数 $N$ 的多项式，保全部归一。$v_0^p=-v_0$。原 Fourier 为相对底域线性的约定，下面以原局部留数计算，未对其外部常数施 absolute Cartier 的 $p$ 次根。

## 1. 原输入和 Picard 参数的两条行

始终取原 $f=U^m$ 及核 $J(T,R)$。R1113.13–15 在原第一变量 **$T=-Q_E$** 采用不变导数，$J_i(R)=(D_T^iJ)(-Q_E,R)$，给
$$
 A(f,J_1)=e,\qquad A(f,J_4)=16v_0e+4\delta^2 K_4,\qquad
 A(f,j)=\operatorname {Res}_O u^p f j\,\omega .
\tag{1278.1}
$$
在 $O$ 用原 $u=U^{-1/2}\sim-U/V$。$J_0=(V+v_0)^{2k}$ 为原 Miller 定标；$e,K_4$ 是原 Picard 两 jet，未改为对超几何参数的导数。置 $h=(V-v_0)/U$。从 R1113.6 的交换变量式、
$U(-Q_E)=0,\,V(-Q_E)=-v_0$，有
$$
 J_1/J_0=\Psi+(V^p+v_0)/U^p=\Psi+h^p .
$$

为算到四阶，在 $T=-Q_E$ 的短不变参数 $\tau_T$ 中剥去 $\exp(\tau_T\Psi)$，仅取至四阶，阶乘全是单位。可以取 $\tau_T=(\Psi(T)-\Psi(-Q_E))/\delta$，使 $D_T\tau_T=1$。R1113.7 的实际双变量方程于是给剥去后的二阶方程 $Y''=(2U(T)+U(R)^p)Y$。除初值 $J_0$ 后，其 $0,1,2,3,4$ 阶导数依次为
$$
1,\quad h^p,\quad U^p,\quad (Uh)^p-4v_0,\quad
(U^2)^p-8v_0h^p .
$$
第三个非平凡系数的常数来自 $2D_TU=4V(T)$；四阶的 $2D_T^2U=12U(T)^2$ 在指定点为零。对短指数重新作乘积微分，得 $J_4/J_0=\Psi^4+4\Psi^3h^p+6\Psi^2U^p+4\Psi((Uh)^p-4v_0)+(U^2)^p-8v_0h^p$。在第二变量求导只微分 $\Psi$；所有固定标量与 $p$ 次幂不动。

## 2. 同一个实际多项式原函数

定义
$$
 P(V)=\frac13\int_{-v_0}^{V}(w+v_0)^m(w-v_0)^N\,dw .
\tag{1278.2}
$$
这是度 $m+N+1=4k-1<p$ 的字面多项式，全部分母为单位，$P(-v_0)=0$ 且其在该点零阶恰 $m+1$。因为 $U^m=U^2(V^2-v_0^2)^N$、$dV=3U^2\omega$，有 $fJ_0\omega=dP$。在 (1278.1) 分部积分，使用 $d(u^p)=0$，得
$$
 e=-\delta\operatorname{Res}_O u^p P\omega ,
$$
$$
 16v_0e+4\delta^2K_4
 =-4\delta\operatorname{Res}_O u^p P
 \{\Psi^3+3h^p\Psi^2+3U^p\Psi+(Uh)^p-4v_0\}\omega .
\tag{1278.3}
$$
这两式中的 $P$ 是同一原函数。把第一式带回第二式，最后常数成为 $-8v_0$。

## 3. 全部留数归到一个 V 系数

对以下所用的 $H$，记
$$
 \Lambda(H)=[V^{p-1}](V^2-v_0^2)^\ell P(V)H.
$$
诸式虽用 $U,\Psi,h$ 缩写，下文给出整个无分母的 $V$ 多项式。结论是
$$
\boxed{\begin{aligned}
 e&=-\delta\Lambda(1),\\
 K_4&=-\delta^{-1}\Lambda\big(\Psi^3+3h^p\Psi^2+3U^p\Psi
                         +(V-v_0)^p-8v_0\big).
\end{aligned}}
\tag{1278.4}
$$

先核从局部到全局的参数替代。$V=-u^{-3}(1+v_0^2u^6)^{1/2}$，故 $-U/V=u+O(u^7)$；升 $p$ 次误差至少 $7p$ 阶。$P(V)$ 在 $O$ 极阶至多 $3(4k-1)=2p-1$；花括号内每项极阶至多 $3p$，因为 $\Psi,h,U,V$ 各自极阶为 $p,1,2,3$。$\omega$ 在 $O$ 是单位微分，所以误差乘整个项后无留数。得在这两行 $u^p$ 均可换成全局 $(-U/V)^p$。

在 $V$ 坐标写 $W_0=V^2-v_0^2$、$S=S(W_0)$，$\Psi=UVS$。乘上 $U^{p-2}=W_0^\ell$ 后，第二行括号准确为
$$
 W_0^{\ell+1}V^3S^3+
 3(V-v_0)^pV^2S^2+
 3W_0^{\ell+2k}V S+
 W_0^\ell\{(V-v_0)^p-8v_0\}.
\tag{1278.5}
$$
这里 $p+1=6k$、$U^{p+1}=W_0^{2k}$。因此不存在 $U=0$ 的未付留数。全局微分是 $-P(V)W_0^\ell H\,dV/(3V^p)$，在有限处只可能在 $V=0$ 有极。有三个几何二挠点 $U^3=-v_0^2$；在各点 $U\ne0$、$dV=3U^2\omega$，所以 $V$ 是同向的 uniformizer，三点读完全相同的 $V$ 多项式，未另选立方相位。每个留数是 $-\Lambda(H)/3$，故 $O$ 的留数是 $+\Lambda(H)$。最后 $(V-v_0)^p=V^p+v_0$，因 (1278.5) 在各项已无分母，读 $V^{p-1}$ 时可把它换为 $v_0$。这是完成 (1278.4) 后的低阶截断。

## 4. 同一真实二挠点的四个相邻加法系数

取唯一 $u_*\in\mathbf F_p^\times$ 使 $u_*^3=-v_0^2$，在原点 $T_*=(u_*,0)$ 写 $x=\Psi(T)$。有 $x(T_*)=0$、$D x=\delta$、$dx/dV=\delta/(3U^2)$，故 $x$ 是可分局部参数。令 $A_j=[x^j]P(V(x))$，$c=v_0/u_*$。于是
$$
\boxed{\begin{aligned}
 e&=-\frac{\delta}{u_*}A_{p-1},\\
 K_4&=-\frac1{\delta u_*}
 (A_{p-4}+3c A_{p-3}+3u_* A_{p-2}-7v_0 A_{p-1}).
\end{aligned}}
\tag{1278.6}
$$
事实上，$U^p=u_*+O(V^p)$，$h^p=c+O(V^p)$（因 $v_0^p=-v_0$）。对任何所用的 $x^j$，把 $\Lambda(x^j)$ 表为 $V=0$ 的留数，利用 $W_0^\ell=U^{p-2}$ 及 $dV/U^2=3dx/\delta$。$V/x=3u_*^2/\delta+O(x)$，而该常数在 $\mathbf F_p^\times$，故
$$
 \Lambda(x^j)=\frac{3u_*}{\delta}
       \left(\frac{\delta}{3u_*^2}\right)^p A_{p-1-j}
 = u_*^{-1}A_{p-1-j}\qquad(0\le j\le3).
$$
$p$ 次幂引入的相对误差从 $x^p$ 开始，乘正则函数不进留数。代回即得所示常数和相位。这里被检的点是实际 $V=0$ 的有理二挠点；原 Picard 参数一直是在 $-Q_E$ 的 (1278.1)，这两处的转换来自完整残数而非平移假设。

R1061 §10 已对同一 $I=3P+\mathrm{const}$ 得第一行 $e=-\delta\Lambda(1)$，且得 $I(v_0)-I(-v_0)$ 的单位；本篇将这第一行和已知单位用作原尺度核对。R1061.72 的独立第四阶系数采用 $\mathcal R(U)^2$。R1249 的原 Hahn–Cauchy 式对二端保留低半及高半；本篇把同一原 $f$ 的实际一、四阶 Fourier 核先对第二变量作分部积分，再用 (1278.2) 的一个全局多项式及一个几何二挠点读取。特别当 $e=0$ 时第二目标是 $A_{p-4}+3cA_{p-3}+3u_*A_{p-2}$ 的指定值；没有从邻接性推出非零。全篇为纸面证明。


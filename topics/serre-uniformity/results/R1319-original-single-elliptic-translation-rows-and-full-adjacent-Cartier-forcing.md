# R1319　原两标记在同一椭圆上的降极多项式、六个平移读数与首次强迫

2026-11-29。**已证明。** 取 R1305、R1315 的 $p=6k-1=6N+5>37,\ m=3k-1,\ s^2=-3,\ v=-6s,\ b=-s/(2\gamma),\ u_0=v/(3\gamma),\ \Gamma=(2v)^{2k}$。在原四亏格源上用 R1315.1 的 $Y_1^2=1+x^3,\ Y_4^2=1+4x^3,\ W=Y_1Y_4$，置 $\omega_1=dx/Y_1$。保持线性相对 Cartier，撇号始终在 twist；平移变量 $T$ 是 $x$ 坐标的加法参数，不是 R1061 的椭圆 Picard 参数。

## 1. 同一 $E_1$ 上的指定多项式与全部重数

沿 R1315.3 写
$$
 \rho=\frac{\chi}{\delta b},\quad \phi=xY_4\sigma_4(x^3),
 \qquad R(x)=\phi^2-9\rho^2x^p.
 \tag{1319.1}
$$
这是准确的 $m$ 次多项式，且
$$
 R'=2x\sigma_4(x^3),\qquad
 R(\alpha)=6\rho^2\alpha^2,\quad R'(\alpha)=2\rho\alpha
 \quad(\alpha^3=-1).
 \tag{1319.2}
$$
确实由 $d\phi=dx/Y_4$ 得导数式。在 $\phi^2=x^2(1+4x^3)\sigma_4(x^3)^2$，顶次为 $p$，系数 $4\sigma_{4,N}^2$，其中 $\sigma_{4,N}=-2v^2(4v^2)^N/\delta$。由 $b=u_0/4,\ u_0^3=16,\ \chi=4u_0^{m-1}$ 有
$$
 \frac{\Gamma b}{\chi}=\frac{\Gamma}{u_0^{m+1}}
 =(-27)^k=s^{6k}=s^{p+1}=3 .
$$
故顶系数恰为 $9\rho^2$。去掉此项后次数小于 $p$，导数实际次数 $3N+1$，给 $\deg R=m$。当 $\alpha^3=-1$ 时，R1315.2 把 $x=\alpha$ 映到 $U=0$，故 $\Psi=0$；又 $Y_4=\pm s,\ Y_4^p=-Y_4,\ \alpha^p=\alpha^{-1}$。代 $\Psi=\delta b\phi+\chi(Y_4/x)^p$ 得 $\sigma_4(-1)=\rho$。两条三点值随之成立，$\rho$ 是单位。

令 $A_n(T)$ 为整个相对 Cartier 微分
$$
 A_n(T)=\mathcal C(R(x+T)^n\omega_1).
$$
系数域可取 $\overline{\mathbf F}_p(T)$，对外部 $T$ 的导数逐系数进行。置 $d=\operatorname{ord}_0 q_N,\ j_0=1+3d$，并写 R1305.2 的 $\beta=\mathcal C(F_Q\Psi^{j_0}h)/h'=j_0!(-2v)^{j_0}H_{p,d}\ne0$。在单一椭圆 $E_1$ 上按次序取
$$
 A_1'(0),\ A_1(0),\ A_2'(0),\ A_2(0),\
 A_3'(0),\ A_3(0),\ldots .
 \tag{1319.3}
$$
以第一个位置为 $1$，则第一次非零的位置准确为 $j_0$。在该位置，若 $j_0=2n$，则
$$
 A_n(0)=b^{p-1}(\delta b)^{-2n}\beta\,\omega'_1 .
$$
若 $j_0=2n-1$，则
$$
 A_n'(0)=-\frac{2n b^{p-1}}{s(\delta b)^{2n-1}}\beta\,\omega'_1 .
 \tag{1319.4}
$$

证明同时使用原两标记。记 $X=\eta-\eta^{-1},\,L=\eta+\eta^{-1}$，则 $Lh=b\omega_1,\ Xh=sb\,dx/W$。在第一次非零层之前，R1305.2 与反射给 $\mathcal C(\Psi^r\eta^{\pm1}h)=0$；在第 $j_0$ 层，它们分别为 $(-1)^{j_0}\eta'^{-1}\beta h'$（正号指数）及 $\eta'\beta h'$（负号指数）。该反射也运输了 $V\mapsto -V$；首层 $\beta$ 是常数。由 R1315.3，$\Psi-\delta b\phi$ 是全局 $p$ 次因子乘外标量，故低层全零时替换为 $\delta b\phi$ 在首层准确。二项展开 (1319.1)，又有
$$
 A_n'(0)=2n\,\mathcal C\big(R^{n-1}\phi\,dx/W\big).
$$
所以偶层用 $Lh$，奇层用 $Xh$，低幂全消后分别得到 (1319.4) 的两个尺度。由于 $j_0\le 3N+1<p$，首层外因子非零。上述等式在四亏格源核出，再按可分拉回的单射得到 $E_1$ 上的完整输出。

特别 $d\ge2$ 当且仅当 $A_n(0)=A_n'(0)=0$ 对 $n=1,2,3$ 均成立。反向用 (1319.4)，因 $d=0,1$ 的首层为 $1,4$。这六个实际读数只涉及一个 $m$ 次多项式及其普通平移。由于 $\mathcal C$ 杀恰当微分，亦有
$$
 A_n'(0)=\frac32\mathcal C\!\left(\frac{x^2 R^n}{1+x^3}\,\omega_1\right).
 \tag{1319.5}
$$
这是在 $Y_1=0$ 三点保有实际双极的身份，由 $d(R^n/Y_1)$ 直接推出。

二阶平移满足新的非齐次降阶式。由 (1319.1) 的平方及微分，
$$
 (1+4x^3)(R')^2=4(R+9\rho^2 x^p),\qquad
 \mathcal L_4R=2,\quad \mathcal L_4=(1+4x^3)\partial^2+6x^2\partial .
$$
令 $D_1=Y_1\partial$，在 $\overline{\mathbf F}_p(x)$ 上 $\mathcal L_4=4D_1^2-3\partial^2$；$\mathcal C(D_1^2f\ \omega_1)=0$。故 $n\ge1$ 时
$$
 3A_n''(0)=-2n(2n-1)A_{n-1}(0)
              -36\rho^2 n(n-1)x' A_{n-2}(0),
 \tag{1319.6}
$$
$n=1$ 省去末项。这里的 $x'$ 来自原 $x^p$，不能在 $\mathcal L_4 R^n$ 的链式求导后删去。$A_0(0)=0$ 由 $E_1$ 的直接单项式 Cartier 读取。因此若 $d\ge2$，前三个 $A_n$ 在 $0$ 的二阶导数也为零，且 $A_4''(0)=0$。

## 2. 相邻六次幂的原 Cartier 列

设 $s_1\in\{1,-1\},\,\epsilon\in\{1,-1\}$。对原 $h,D,\eta,U,V,\Psi,F_Q$，有
$$
 \mathcal C(\eta^{s_1+6\epsilon}h)=0,\qquad
 \frac{\mathcal C(\Psi\eta^{s_1+6\epsilon}h)}{\eta'^{-s_1}h'}
 =-\frac{s_1(7+2s_1\epsilon)}{15}e+
      \frac{\delta(4s_1-6\epsilon)}{15v}d_0 ,
 \quad
 d_0=\Gamma\binom{m}{2k}.
 \tag{1319.7}
$$
因此若原 $e=0$，四个指数 $\pm5,\pm7$ 的第一次插入全是单位倍的真实 normal 列。R1061.89、95 已给单参数 $\eta_k$ 及相邻差；这里给的是各 marked 函数的完整相对微分、normal 源尺度以及下节所用的线性组合。

为核尺度，令 $T_6=\eta^6=(V-v)/(V+v)$。由 $DU=2V,\ DV=3U^2$ 得 $D\eta^{s_1}=s_1v\eta^{s_1}/U$。设 $\nabla f=Df+s_1v f/U$，则 $\eta^{s_1}\nabla f\,h=d(\eta^{s_1}f)$。下列两次有理分部均是原曲线函数域中的恒等式，
$$
\begin{split}
 T_6^\epsilon&=1+B+\nabla\!\left(\frac{A v+B V}{U^2}\right),\\
 \frac{A v+B V}{U^2}
    &=\frac1v\nabla\!\left(\frac{C v+D_0 V}{U}\right)-\frac{D_0}{v}U,\\
 A&=(8\epsilon-2s_1)/15,\quad B=(2s_1\epsilon-8)/15,\\
 C&=-(s_1A+2B)/3,\qquad D_0=-(2A+s_1B)/3=(4s_1-6\epsilon)/15 .
\end{split}
$$
第一式使用 $T_6^\epsilon=1+2(v^2-\epsilon vV)/U^3$；两次分别解行列式 $-15,-3$ 的二元系数式。$\eta^{-1}=\eta^p F_Q$，故原三条基列的 $\mathcal C(\eta^{s_1}h),\ \mathcal C(\Psi\eta^{s_1}h),\ \mathcal C(U\eta^{s_1}h)$ 除以 $\eta'^{-s_1}h'$ 后，依次为 $0,-s_1 e,d_0$：负指数来自 R1061、R1137 §2.2，正指数由 $\iota^*h=-h,\ \iota^*\Psi=-\Psi,\ \iota^*\eta=-1/\eta$ 得。代上述两次分部及 $d\Psi=\delta h$ 即为 (1319.7)。

还须保留第三角色的裸列。置 $z=\sqrt U=2\eta/y_4,\ Z=2/z$，则 $V^2=z^6+v^2,\ h=z\,dz/V$，且 $\eta^{\pm3}=-(V\mp v)/z^3$。从而
$$
 \mathcal C((\eta^3-\eta^{-3})h)=v B_3 Z'h',\qquad
 B_3=\binom{m}{k}(v^2)^{2k-1},\qquad
 \mathcal C(\Psi\eta^{\pm3}h)=0 .
 \tag{1319.8}
$$
第一式的输入是 $2v\,dz/(z^2V)$。提出 $V^{-p}$ 后分子指数 $6i-2$，$0\le i\le m$，确实有 $i=k$ 给 $p-1$，没有别的 Cartier 槽。对后两式，$\Psi\eta^{\pm3}h=-(V\mp v)S(z^6)\,dz$；$S(z^6)$ 次数 $p-5$，而 $V S(z^6)$ 提出 $V^{-p}$ 后只含六倍次数，最高 $6(m+1+N)=4p-2$，未到第一个可用槽 $5p-1$。两者都无输出。以上先在可分覆盖读取。

## 3. 保留整个 $\Psi$ 的有界平移多项式及首三阶单位

由 R1315.3 取实际有理输入
$$
 P^\sharp(x)=\frac{\Psi}{Y_4}
 =\delta b\,x\sigma_4(x^3)+\chi\frac{(1+4x^3)^m}{x^p}.
$$
定义 $b^\sharp(T)$ 为 $\mathcal C(P^\sharp(x+T)\omega_1)/\omega_1'$ 在 $E_1'$ 的无穷点的值。它确实正则，且准确有
$$
\begin{split}
 b^\sharp(T)={}&\delta b[x^{p-1}]\,(x+T)\sigma_4((x+T)^3)(1+x^3)^m\\
 &+\chi[x^{2p-1}]\,(1+4(x+T)^3)^m(1+x^3)^m .
\end{split}
\tag{1319.9}
$$
第一项源分子度数 $(3N+1)+3m<2p-1$，只有 $p-1$ 槽。第二项提出 $(x'+T^p)^{-1}$ 后，分子次数最多 $6m=3p-3$，两个可能槽给 $c_0+c_1x'$；除以 $x'+T^p$ 在无穷恰取 $c_1$。这一项来自三次同源的真实 $p$ 次差。

实际 $b^\sharp(T)\in\overline{\mathbf F}_p[T^3]$ 且 $\deg_T b^\sharp\le3N$。两行的 $T$ 指数均由取系数模三得为三的倍数。在第一行，$(x+T)$ 的总次数至多 $3N+1$，故次数界成立。第二行取 $(x+T)^j$，$j\le3m$。其提供的 $x^i$ 有 $i\ge2p-1-3m=m+1$。若 $j<p$，则 $j-i\le m-1$。若 $j\ge p$，在 $(x^p+T^p)(x+T)^{j-p}$ 中 $j-p\le m-1<i$，故只有 $x^p$ 项能贡献，且 $j-i\le m-1$。所以上界仍为 $m-1=3N+1$，取三的倍数后得 $3N$。

其前两项的准确尺度为
$$
 b^\sharp(0)=-\frac{b^{p-1}}s e,\qquad
 {b^\sharp}^{(3)}(0)
 =-\frac{b^{p-1}}s\left(8 e+\frac{4\delta}{v}d_0\right).
 \tag{1319.10}
$$
第一式由 $P^\sharp\omega_1=\Psi Xh/(s b)$ 及 $\mathcal C(\Psi Xh)=-eL'h'$ 得到。为核第二式，设 $w=1/Y_1$，三次分部给 $\mathcal C((P^\sharp)'''w\,dx)=-\mathcal C(P^\sharp(w'''/w)\omega_1)$。分部沿 $x$ 在源函数域进行，即使 $P^\sharp$ 有极也成立。参数导数与无穷取值交换，可直接用 (1319.9)，或由上面的 $(c_0+c_1x')/(x'+T^p)$ 在无穷的正则表达式看出。利用 $1/(1+x^3)=-X^2/3$ 有
$$
 X\,\frac{w'''}w
 =\frac{35X^3+54X^5+15X^7}{8}
 =\frac{15(\eta^7-\eta^{-7})-51(\eta^5-\eta^{-5})
       +80(\eta^3-\eta^{-3})-90(\eta-\eta^{-1})}{8}.
$$
记 $D_*=\delta d_0/v$。由 (1319.7–8)，$\mathcal C(\Psi(\eta^a-\eta^{-a})h)/(L'h')$ 在 $a=7,5,3,1$ 依次为
$$
 -3e/5-2D_*/15,\qquad e/3-2D_*/3,\qquad 0,\qquad -e .
$$
代入得 $8e+4D_*$，因 $L'h'=b^p\omega'_1$ 即得 (1319.10)。整个三阶读数在无穷取值前已是该常数乘 $\omega_1'$。因此若 $e=0$，$b^\sharp$ 在 $T=0$ 精确三重零，其 $T^3$ 系数为 $-2 b^{p-1}\delta d_0/(3s v)$，是单位。

若对 (1319.3) 的裸 $A_1$ 直接求四阶导数，则要使用 $\phi$，而非这里的完整 $\Psi$。确切为
$$
 \frac{A_1^{(4)}(0)}{\omega'_1}
 =-\frac{2b^{p-2}}{\delta s}
 \left(8e+\frac{4\delta d_0}{v}
       -10\chi v B_3\,s^p/\gamma^p\right).
 \tag{1319.11}
$$
确实 $R'=2x\sigma_4$，而 $\phi=(\Psi-\chi(Y_4/x)^p)/(\delta b)$。裸列 $\mathcal C(X(w'''/w)h)$ 的 $\pm1,\pm5,\pm7$ 项均为零，$\pm3$ 项是 (1319.8) 的十倍；再用 $(Y_4'/x')Z'=s^p L'/\gamma^p$ 得 (1319.11)。故不能把 (1319.10) 的确定单位无校正移到 $A_1^{(4)}$。

这里原第二个 jet 在 $e=0$ 时是 R1315.9 的 $\mathcal J(4)$，亦即 (1319.3) 的 $A_2(0)$ 乘已定的单位。$b^\sharp(T)$ 虽在 $T^3$ 中次数至多 $N$，其参数是移动 $x$ 的加法坐标；本篇未将 (1319.10) 的单位当作 $H_p'(0)$ 或 $A_2(0)$，原两 jet 同时零仍未排除。全文为纸面证明。

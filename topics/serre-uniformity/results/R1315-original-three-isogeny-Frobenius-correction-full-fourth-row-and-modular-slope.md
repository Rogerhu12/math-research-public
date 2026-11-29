# R1315　原三次同源的 Frobenius 差、四次完整 Fourier 行与模参数四处的确定斜率

2026-11-29。**已证明。** 保持 $p=6k-1=6N+5>37,\ m=3k-1,\ell=2k-1,\ s^2=-3,\ v=-6s,\ c=-4/v,\ \gamma^3=1/c$。原 $\mathbf F_p$ 椭圆 $E$ 的方程是 $V^2=U^3+v^2$，$\omega=dU/(2V)$，$\Psi=VU S(U^3)$，$d\Psi=\delta\omega$、$S(0)=a_0=\delta/(2v^2)$、$[U^{3N}]S(U^3)=-1$。以下利用原四亏格函数域上的两个二次根，既保留 $p$ 次差，也得到无条件的实际第四阶读数；末节的斜率来自另一条已付单位列。

## 1. 同一源的两个椭圆投影

原 $y_4^3=c(1-\eta^6)$、$U=4\eta^2/y_4^2,\ V=v(1+\eta^6)/(1-\eta^6)$。拉回的 $h=\omega$ 等于 $4\eta\,d\eta/(v y_4^2)$（亦见 R1305 的 $D=-2\gamma D_0$）。取同一个反射 $\iota(\eta,y_4)=(-\eta^{-1},-y_4/\eta^2)$，令
$$
 X=\eta-\eta^{-1},\quad L=\eta+\eta^{-1},\quad Z=y_4/\eta .
$$
$X,Z$ 固定，$L$ 变号。$Z^3=-c(X^3+3X)$；再添 $\eta$ 即回复源函数域，因为 $\eta^2-X\eta-1=0$。取
$$
 x=\gamma Z/X,\quad Y_1=s/X,\quad Y_4=L Y_1,\quad
 t=x^3,\quad b=-s/(2\gamma),\quad u_0=v/(3\gamma).
$$
于是 $t=-1-3/X^2$，并且
$$
 Y_1^2=1+t,\quad Y_4^2=1+4t,\qquad
 \Omega=Lh=b\,dx/Y_1,\quad h=b\,dx/Y_4 .
 \tag{1315.1}
$$
确实 $Lh=4dX/(vZ^2)$，代 $w=1/X,\ z=Z/X$、$w^2=-(z^3+c)/(3c)$ 立即给 $Lh=-dz/(2w)$。$X=s/Y_1,L=Y_4/Y_1,\eta=(L+X)/2,Z=xX/\gamma$，故这两个方根给整个同一源。它们的乘积 $W=Y_1Y_4$ 给亏格二曲线 $W^2=(1+x^3)(1+4x^3)$，函数域拉回均可分。

第二个椭圆 $Y_4^2=1+4x^3$ 到原 $E$ 的实际映射为
$$
 U=u_0(x+x^{-2}),\qquad V=-\frac v{3s}(1-2/x^3)Y_4 .
 \tag{1315.2}
$$
第一式由 $U=4/Z^2$，第二式由 $dU/(2h)=V$。它送无穷到无穷，故是椭圆群同态；$U$ 在两点 $(0,\pm1)$ 及无穷各有二阶极，故度数三。$p\ne3$，为可分三次同源。置
$$
 \sigma_\lambda(t)=S(v^2\lambda t)/a_0,\qquad
 \phi=xY_4\sigma_4(t),\qquad \chi=4u_0^{m-1}.
$$
这里 $\sigma_\lambda$ 是准确的 $N$ 次多项式。对实际 $E_4$ 上的 $\phi$ 有 $d\phi=dx/Y_4$：例如以 $\mu^3=4v^2$、$U=\mu x,V=vY_4$ 另作标准 Weierstrass 同构，则规范 $\Psi$ 的值为 $v\mu a_0\phi$，$d\Psi=\delta\mu dx/(2vY_4)$。这一步校准 $\phi$；(1315.2) 仍是原源所给的三次同源。

对 (1315.2) 的拉回，完整恒等式为
$$
 \boxed{\quad \Psi=\delta b\phi+\chi (Y_4/x)^p,\qquad
           u_0^3=16,\quad \chi^2=u_0^p,\quad\chi^3=4.\quad}
 \tag{1315.3}
$$
两项微分相同，差在几何函数域中为 $p$ 次幂。其极仅可能在 $x=0$ 两点和无穷，阶至多 $p$；差关于 $Y_4\mapsto-Y_4$ 为奇。相应三点单极空间由 $1,1/x,Y_4/x$ 张成（独立且由亏格一 Riemann–Roch 维数为三），其奇线只有 $Y_4/x$。在 $x=0,Y_4=1$ 用 $S$ 最高系数及 (1315.2)，$VU S(U^3)$ 的 $x^{-p}$ 系数为 $-2v u_0^{3N+1}/(3s)=4u_0^{m-1}$。这给出所示系数。最后 $u_0^3=16$，$16^m=1$，故两次、三次幂也如式。三次同源与上面的 Weierstrass 同构都在实际函数域定标；不能无条件删去 $\chi(Y_4/x)^p$。

## 2. 原两个 jet 的全部相对 Cartier 输出

记 $a_j=(1/2)_j/j!$，在所需安全次数 $F_E(X)=\sqrt{1-X}\,S(-v^2X)/a_0=\sum a_j X^j/(3j+1)$，见 R1137(T47–48)。令
$$
 \mathcal H(\lambda)=\sum_{j=0}^\ell a_j a_{\ell-j}\lambda^j,\quad
 \mathcal E(\lambda)=\sum_{j=0}^\ell
       \frac{a_j a_{\ell-j}}{3j+1}\lambda^j,\quad
 \mathcal J(\lambda)=[t^{2N}](1-t)^{-1/2}F_E(\lambda t)^4 .
 \tag{1315.4}
$$
本节的 $\lambda$ 是 $Y_\lambda^2=1+\lambda x^3$ 的模参数；此处求值只取 $4$。它与 $q_N$ 的原 $D_0^3$ 谱变量不同。固定 $\mathbf F_p$ 模型后作线性底域延拓；用撇号表示相对 Frobenius 目标。所以拉回映射的 **twist** 常数为 $s^p,b^p,u_0^p,v^p=-v$，相对 Cartier 运算本身对源的外标量线性。

写 $\beta_j=C_{\rm rel}(F_Q\Psi^j h)/h'$，$F_Q=\eta^{-(p+1)}$。由 $\eta^{-1}=\eta^p F_Q$ 及同一 $\iota$ 有
$$
 C_{\rm rel}(\Psi^j\Omega)
   =\big(\eta'\beta_j+(-1)^j\eta'^{-1}\beta_j(U',-V')\big) h'.
 \tag{1315.5}
$$
原 $\beta_0=0,\beta_1=e$；$\beta_3=3U'e$，$\beta_4=4(v-V')e+4\delta^2K_4$。三次公式可由 R1061.67 在 $R=-Q$ 读取：$t_f=D^2t_f=D^3t_f=0,\ Dt_f=e$，且 $Dh+h^2=U'$（这里为 R1061 的 chord），从而仅余 $3U'e$。四次式见 R1061 §19.4。

在 $x$ 坐标直接取全 Cartier，依次写为
$$
 C(dx/Y_1)=0,\quad C(\phi\,dx/Y_1)=-\mathcal E(4)\,dx'/W',
 \quad C(\phi^2dx/Y_1)=0,
$$
$$
 C(\phi^3dx/Y_1)=J_3 x'\,dx'/W',\qquad
 C(\phi^4dx/Y_1)=\mathcal J(4)\,dx'/Y'_1 .
 \tag{1315.6}
$$
在第 $r$ 项，$r$ 偶时提出 $Y_1^{-p}$，分子为
$x^r(1+t)^m(1+4t)^{r/2}\sigma_4^r$；$r$ 奇时提出 $W^{-p}$，分子为 $x^r(1+t)^m(1+4t)^{m+(r+1)/2}\sigma_4^r$。每一行仅有 $\equiv r\bmod3$ 的 $x$ 次数。$r=0,2$ 的最高次数分别为 $3m,\ 2+3(m+1+2N)<3p-1$，不存在相应 Cartier 槽（$r=0$ 的第一可能槽为 $2p-1>3m$）。$r=1,3,4$ 的最高次数分别为 $1+3(2m+1+N)$、$3+3(2m+2+3N)$、$4+3(m+2+4N)$，分别只许可 $p-1,2p-1,p-1$。在 $r=1$ 的 $[t^\ell]$ 槽，可将 $(1+t)^m$ 取为 $(1+t)^{-1/2}$ 的安全展开、$(1+4t)^{m+1}\sigma_4$ 取为 $F_E(-4t)$，因 $\ell<p$，故号为 $(-1)^\ell=-1$。$r=4$ 的 $[t^{2N}]$ 槽同理给正号。$J_3$ 此时定义为上述完整三次槽，下面无条件确定。没有通过 $3j+1=2p$ 的首次 $\;F_E$ 共振。

将 (1315.3) 代回 (1315.5)。一次左端为 $eX'h'=e s^p b^p dx'/W'$，而 (1315.6) 及 $\Omega=b\,dx/Y_1$ 给 $-\delta b^2\mathcal E(4) dx'/W'$。所以
$$
 e=-\delta b^{2-p}\mathcal E(4)/s^p=\delta\gamma^{p-2}\mathcal E(4)/2,
 \qquad \boxed{\mathcal E(4)=q_N(0)} .
 \tag{1315.7}
$$
末式用 R1301.2，$\gamma^{p-2}=(-v/4)^\ell$ 及 $4^\ell2^{2k}=2^{p-1}=1$。

为在四次式中完整保留斜率，置 $t'=x'^3$。在三次式，(1315.5) 为 $3U'eX'h'$，(1315.3) 的一次槽再乘 $3\chi^2(Y'_4/x')^2$。利用 $U'=u_0^p(1+t')/x'^2$、$(Y'_4)^2=1+4t'$ 及 (1315.7)，得到
$$
 \delta^2 b^2 J_3=9u_0^p\mathcal E(4).
 \tag{1315.8}
$$
具体地，未约 $x'$ 前右边的差为 $3\mathcal E(4)(\chi^2(1+4t')-u_0^p(1+t'))/x'^2$，恰等于 $9u_0^p x'\mathcal E(4)$。这一步没有除 $e$。

在四次式两边除以目标 $\Omega'=b^p dx'/Y'_1$。由 (1315.5)，一侧为 $4\delta^2K_4+4ve-4eV'X'/L'$；由 (1315.2) 的真正 twist，$V'X'/L'=v(1-2/t')/3$。另一侧由 (1315.6) 为
$$
 \delta^4 b^{5-p}\mathcal J(4)
 +4\chi\delta^3 b^{4-p}J_3
 -4\chi^3\delta b^{2-p}\mathcal E(4)(4+1/t').
$$
用 (1315.7–8) 及 $\chi^3=4,\ s=-v/6$，两边的 $1/t'$ 项准确抵消，得
$$
 \boxed{\qquad \delta^4 b^{5-p}\mathcal J(4)
              =4\delta^2K_4+16ve=D_R^4t_f(-Q).\qquad}
 \tag{1315.9}
$$
最后等号为原 R1061 §19.4。尤其在 $e=0$ 时，$K_4=-9\delta^2\gamma^{p-5}\mathcal J(4)/64$，结合 R1301.2 得 $\mathcal J(4)=8q_N'(0)/3$。一般 $e$ 时不得删 (1315.9) 的 $16ve$。

## 3. 模参数的简单 Hasse 零及准确原单位

对变量 $\lambda$，$W_\lambda^2=(1+x^3)(1+\lambda x^3)$。如上直接读取 $C(x\,dx/W_\lambda)=-\mathcal H(\lambda)\,dx'/W_\lambda'$（目标中的参数为 $\lambda^p$）。在 $\lambda=4$，$x\,dx/W=\gamma Zh/(s b)$。取 $R=2/Z$，则 $U=R^2,V^2=R^6+v^2,\ Zh=2dR/V$。其 Cartier 为零：把 $V^{-1}$ 改作 $V^{-p}(R^6+v^2)^m$ 后，可能的 $R^{p-1},R^{2p-1}$ 槽指数都不被六整除，下一槽已超过次数。故 $\mathcal H(4)=0$。

实际斜率可精确求出。对变量 $\lambda$ 的系数取导，提出的 $W_\lambda^{-p}$ 以及目标的 $\lambda^p$ 均无导数；等价地在上述单一系数读取中求导。得到
$$
 \mathcal H'(4)\,dx'/W'
 =C\!\left(\frac{x^4\,dx}{2Y_1Y_4^3}\right)
 =\frac{\gamma}{2 b s^3}C\big((Z/L^2-Z)h\big).
$$
最末式用 $Z^3=-cX(X^2+3)$、$L^2=X^2+4$。已知 $C(Zh)=0$。为在同一 marked 槽上定标，写 $T=\eta^6=(V-v)/(V+v)$，则
$$
 Z/L^2=\frac{y_4\eta}{(1+\eta^2)^2},\qquad
 (1+\eta^2)^{-2}=\frac{1-2T+(T-2)\eta^2+3\eta^4}{(1+T)^2}.
$$
六次 deck 作用 $\eta\mapsto\xi\eta,\ y_4\mapsto\xi^4y_4$ 固定 $E$。上式三个分量的指数为 $-1,1,3$，互异；第一分量由 $y_4\eta^2=(c/4)U(1-T)$ 准确为 $-\eta^{-1}U(3v-V)/(2V^2)$。由于 $\eta^{-1}=\eta^p F_Q$，它单独贡献到目标 $\eta'h'$ 槽。直接在 $E$ 求导，
$$
 D(F_QU^2/V)=F_Q\left(U+vU(3v-V)/V^2\right).
$$
故该槽的输出系数为 $d_0/(2v)$，其中
$d_0=C(F_QU\omega)/\omega'=(2v)^{2k}\binom{m}{2k}$ 是 R1137 §2.2 的真实 normal 中列单位。比较 $dx'/W'=X'h'/(s^p b^p)$ 中 $\eta'h'$ 的系数，得到
$$
 \boxed{\qquad
 \mathcal H'(4)=\frac{\gamma b^{p-1}s^{p-3}}{4v}\,d_0
                  =\frac1{12}\binom{m}{2k}\ne0 .
 \qquad} \tag{1315.10}
$$
末步使用 $s^p=-s,\ s^2=-3,\ b^{p-1}=-\gamma^{1-p}$、$\gamma^3=-v/4$ 及 $2^{p-1}=1$。所有二项式阶乘小于 $p$。

$(3\lambda\partial_\lambda+1)\mathcal E=\mathcal H$ 由 (1315.4) 逐项成立。因此若 $e=0$，则 $\mathcal E(4)=\mathcal E'(4)=0$，且 $\mathcal E''(4)=\binom{m}{2k}/144$ 是单位。这里的二阶导数沿模参数取，对应原 $d_0$；实际第四谱读数是 (1315.9) 的 $\mathcal J(4)$，两者不可互换。本结果仍未证明 $\mathcal E(4),\mathcal J(4)$ 不同时为零。全文为纸面证明。
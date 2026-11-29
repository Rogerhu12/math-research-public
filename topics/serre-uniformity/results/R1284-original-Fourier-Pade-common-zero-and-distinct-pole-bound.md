# R1284：原 Fourier–Padé 两输出的共同零阶与不同有限极点下界

日期：2026-11-29。**已证明。** 取 R1137 的原行 $p=6N+5>37$、$m=(p-1)/2$、$E:V^2=U^3+v^2$、$v^2=-108$ 与 $x=-U^3/v^2$。令 $\Phi(U^m)=U H(U^3)$、$\Phi(U^{m-1})=U^2J(U^3)$、$a_0=\delta/(2v^2)$；
$$
 Q(x)=H(-v^2 x),\qquad P(x)=-J(-v^2 x)/a_0 .
$$
这里 $Q$ 为 R1137 的实际 $\mathsf Q$，与其他原问题的 Jacobi 多项式同名字母无关。设 $g=\gcd(P,Q)$ 首一、$c=\deg g$、$d=\operatorname{ord}_0 g$。把既约有理函数写成 $R=P_0/Q_0$，$P_0=P/g$、$Q_0=Q/g$，置 $s=\deg P_0$、$t=\deg Q_0$、$h=\deg\operatorname{rad}Q_0$。令 $\epsilon_1=1$ 若 $Q_0(1)=0$，否则取零。均可在代数闭包数零点和极点。

则该实际有理函数在有限处至少有以下数量的**不同**极点：
$$
 \boxed{\quad 2h\ge N+c-d+\epsilon_1,\qquad
             3c-d\le N,\qquad d\le\lfloor N/2\rfloor .\quad}                 \tag{1284.1}
$$
原两个指定 jet 同时为零等价于 $d\ge2$。以下还给出全部高重分子零点的额外扣除量。

## 1. 原 contact 的 Gauss 残式

R1137(T47–49、T51) 在同一 $R=-Q_E$ 的 Picard 参数取得
$$
 QF-P=\varepsilon_0 x^{2N+1}+O(x^{2N+2}),\qquad
 \varepsilon_0\ne0,\qquad \deg P=N,\quad \deg Q\le N,\quad Q\ne0.
$$
这里 $F(x)=\sqrt{1-x}\,S(-v^2x)/a_0$，$F(0)=1$。由于实际两多项式次数均不超过 $N$，$QF-P$ 的阶大于两者的零阶，故 $\operatorname{ord}_0P=\operatorname{ord}_0Q=d$，从而 $P_0(0),Q_0(0)$ 均非零。准确地，$s=N-c\ge t$，并且
$$
 R-F=\alpha x^r+O(x^{r+1}),\qquad
 r=2N+1-d,\quad
 \alpha=-\frac{\varepsilon_0}{(g/x^d)(0)Q_0(0)}\ne0.                  \tag{1284.2}
$$
R1137(T49) 已把 $Q(0),[x]Q$ 固定为 $-e/(2v),-(10ve+\delta^2K_4)/(96v^2)$，所以 $d\ge2$ 正是原 $e=K_4=0$。

取
$$
 M=6x(1-x)\partial_x^2+(8-11x)\partial_x-1.
$$
完整代数级数 $F$ 满足 $3xF'+F=(1-x)^{-1/2}$，对其求导并消去右端即得 $MF=0$，不需跨过模 $p$ 的超几何分母。令 $C=Q_0^3 M R$。对 $R=P_0/Q_0$ 作两次微分即可见 $C$ 为多项式。由 (1284.2)，
$$
 C=2r(3r+1)\alpha Q_0(0)^3 x^{r-1}+O(x^r).                         \tag{1284.3}
$$
此处 $N+1\le r\le2N+1$，$3r+1\le6N+4=p-1$；首项所有因子都是单位。这给出演算所需的准确零阶，并直接排除本指定 $R$ 是该 Gauss 方程的有理解。

在无穷远 $R$ 的最高项为 $a x^u$，$u=s-t\in[0,N]$，$a\ne0$。$MR$ 的 $x^u$ 项系数为 $-(3u+1)(2u+1)a$，在此范围是单位倍 $a$。因此
$$
 \deg C=3t+u=s+2t.                                                   \tag{1284.4}
$$

## 2. 既约分母每个极点的准确贡献

在 $\xi\ne0,1$ 的 $j$ 重极，$R=a(x-\xi)^{-j}+\cdots$，$a\ne0$。$MR$ 的最低次系数是 $6\xi(1-\xi)j(j+1)a$，阶 $-j-2$。在 $\xi=1$ 的 $j$ 重极，$6x(1-x)$ 有简单零，$8-11x$ 常项为 $-3$，最低次系数是 $-3j(2j+1)a$，阶 $-j-1$。由于 $1\le j\le t\le N$，所有这些系数均非零。故 $C$ 在这些点依次恰有 $2j-2$、$2j-1$ 阶零。分母在零点为单位，这些贡献合计 $2(t-h)+\epsilon_1$。

若再记 $i_\xi=\operatorname{ord}_\xi P_0$ 对有限分子零点，取 $i_1=0$ 若 $P_0(1)\ne0$，则还可扣除
$$
 B=\sum_{P_0(\xi)=0,\ \xi\ne1}\max(i_\xi-2,0)
       +\max(i_1-1,0).
$$
既约性使所有这些点异于极点，且 $P_0(0)\ne0$。普通 $i\ge2$ 重零处 $6\xi(1-\xi)i(i-1)a$ 为非零首项，故贡献 $i-2$；在 $1$ 处若 $i\ge1$，首项是 $-3i(2i-1)a$，贡献 $i-1$。在普通简单零只使用非负阶下界。

将这些互不相交的零点与 (1284.3) 一起放入 (1284.4)，即得
$$
 r-1+2(t-h)+\epsilon_1+B\le s+2t,\qquad
 \boxed{\quad 2h\ge N+c-d+\epsilon_1+B.\quad}                         \tag{1284.5}
$$
最后 $h\le t\le N-c$，故 $3c-d+\epsilon_1+B\le N$，又 $c\ge d$，证明 (1284.1)。特别既约分母原先只知非零，现在至少有 $\lceil N/2\rceil$ 个不同有限极点。本证明依赖原 contact **恰**为 $2N+1$；若只有接触阶的下界，(1284.3) 中的首项及其安全范围都不能直接沿用。R1137(T53–54) 的 Pell 余式仍保留其原尺度。本界在 $p>37$ 仍允许 $d=2$，故两指定 jet 的非同时零继续开放。全文为纸面证明。

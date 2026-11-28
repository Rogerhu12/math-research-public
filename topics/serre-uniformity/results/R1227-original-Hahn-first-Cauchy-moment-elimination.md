# R1227：原 Hahn 单和中第一个 Cauchy 矩的完整消去

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o1_theta / root。

**已证明。** 本篇接续 [R1225](R1225-original-Hahn-right-factor-single-source-and-marked-sum.md) 的真实原单和 DA.28，保留新公式标签 DA.39–DA.42。原点值桥及 $e,K_4$ 的定义仍按 [R1194](R1194-original-Dixon-Hahn-extension-and-exact-kernel-norm.md)，不重新定义辅助初值。

始终 $p=6N+5\ge41$，
$$
u_r=\frac{(2/3)_r(1/6)_r(1/2)_r}{(4/3)_r(r!)^2},\qquad
J_N=\sum_{r=0}^{N+1}u_r\left(-\frac13-\frac4{27(r-1/3)}-\frac1{9(r-2/3)}\right).
$$
以下有限等式在同一个 $\mathbf F_p$ 中读取；其所有分母的单位性在正文保留。

## 完整证书、端点与实际余项

继续 (DA.28) 的同一个原 $u_r$，并记
$$
\mathcal U_N=\sum_{r=0}^Nu_r,\qquad u=u_{N+1},\qquad
M_1=\sum_{r=0}^N\frac{u_r}{r-1/3},\qquad
M_2=\sum_{r=0}^N\frac{u_r}{r-2/3}.
$$
这里 $M_1,M_2$ 只是本节两个明确有限和的记号，不更换原谱参数。

令
$$
q(r)=\frac{r^2(r+1/3)}{r-1/3}.
$$
原项比值给
$$
\frac{u_{r+1}q(r+1)}{u_r}=(r+1/6)(r+1/2),\qquad
q(r)=r^2+\frac{2r}{3}+\frac29+\frac{2}{27(r-1/3)}.
$$
因此有显式的一变量证书
$$
\boxed{\displaystyle
u_{r+1}q(r+1)-u_rq(r)
=u_r\left\{-\frac5{36}-\frac{2}{27(r-1/3)}\right\}.}
\tag{DA.39}
$$
在 $r=0,\ldots,N$ 上完整求和。下端 $q(0)=0$，
而 $N+1=1/6$ 于 $\mathbf F_p$ 给 $q(N+1)=-1/12$。
所以
$$
\boxed{\displaystyle
M_1=\frac98u-\frac{15}{8}\mathcal U_N.}
\tag{DA.40}
$$
全部 $r-1/3$ 在 $0\le r\le N+1$ 为单位；
原 $u_{N+1}$ 的三个上参数、下参数和阶乘在这段也均为单位。
故若原 $e=0$，则 $M_1=9u/8$ 确为单位。

现在在 (DA.28) 中先把实际的末项 $r=N+1$ 分开。
因为 $C(N+1)=C(1/6)=7/9$，代入 (DA.40) 得
$$
\begin{aligned}
J_N
&=\frac79u-\frac13\mathcal U_N-\frac4{27}M_1-\frac19M_2\\
&=\boxed{\displaystyle
\frac{11}{18}u-\frac1{18}\mathcal U_N-\frac19M_2.}
\end{aligned}
\tag{DA.41}
$$
因此 $e=0$ 时准确只剩
$$
\boxed{\displaystyle J_N=\frac{11}{18}u-\frac19M_2.}
\tag{DA.42}
$$
最后这个 Cauchy 矩未被删除，也没有被认作另一个已证单位。
原 $W_N=0$ 仍只将 $J_N$ 写成
$(N+5/3)^2W_{N+1}$，不额外迫使它为零。
所以本节支付一个真实消元，不据 (DA.40) 宣布原 $e,K_4$ 的共同零已排除。

root 与 o2 已分别独立纸核 (DA.39) 的多项式除法、
两个有限端点和 (DA.41) 的 $11/18,-1/18,-1/9$ 三个系数。
没有数学程序执行。

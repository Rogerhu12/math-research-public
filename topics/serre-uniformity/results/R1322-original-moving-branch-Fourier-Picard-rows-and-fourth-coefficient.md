# R1322　真实移动分支的两条 Fourier 边界、物理四阶及其单一系数多项式

2026-11-29。**已证明。** $p=6k-1=6N+5>37,\ m=3k-1,\ell=2k-1,\ v=-6s,\ s^2=-3$。沿 R1315、R1319 的准确三次同源和线性相对 Cartier。本文将移动的一个分支函数直接放入原 R1061 的 Fourier 空间，同时保留原 Picard 标记及原第一、第四插入。下文 $\Phi(f)$ 表示原 $t_f=\mathscr T_F(f)$ 的线性相对延拓；外部 $\mu$ 保持标量，不对它取 $p$ 次根。

## 1. 移动分支在同一三次同源上的两个角色

在 $E_4:Y_4^2=1+4x^3$ 上有 $h=b\,dx/Y_4$ 以及
$$
 U=u_0(x+x^{-2}),\qquad V=-\frac{v}{3s}(1-2/x^3)Y_4,\quad
 u_0=v/(3\gamma),\quad b=-s/(2\gamma).
$$
令 $\lambda$ 为外部参数，$\mu=u_0\lambda$，并取
$$
 H_\lambda(x)=1+x^3-\lambda x^2,\qquad
 Y_\lambda^2=H_\lambda(x),\qquad
 z_\mu=\frac{\sqrt{u_0}\,Y_\lambda}{x},\qquad z_\mu^2=U-\mu .
$$
取 $\sqrt{u_0}=2\gamma/s$，则 $\mu=0$ 时 $z_0=2\eta/y_4$，$Y_0=Y_1$ 为 R1315 记号中平方为 $1+x^3$ 的根。以下先在 $\lambda$ 一般且两个双覆盖光滑相异的函数域计算。所得系数与原 Fourier 多项式的身份再按多项式专门化，毋须在退化纤维另取光滑 Cartier。目标坐标 $x',Y_\lambda'$ 等均为相对 twist，方程中参数取 $\lambda^p$；对源外标量的 Cartier 自身线性。

定义 $g_\pm=\sqrt{u_0}(Y_4\pm s)/(2x)$，置 $n_\mu^\pm=g_\pm/z_\mu$。在旧源 $g_\pm=z_0\eta^{\pm1}$；它们本身已在 $E_4$。因 $F_Q=\eta^{-(p+1)},\ U^m g_Q=F_Q$，有
$$
 \frac{g_-}{g_+^p}=g_Q,\qquad
 n_\mu^-=(n_\mu^+)^p (U-\mu)^m g_Q,\qquad
 n_\mu^\pm=\frac{Y_4\pm s}{2Y_\lambda}.
 \tag{1322.1}
$$
上述 $g_Q$ 指 R1061.10 的原 Miller 函数，区别于 $g_\pm$。$n_\mu^\pm$ 的和乘 $h$ 是 $b\,dx/Y_\lambda$，差乘 $h$ 是 $s b\,dx/(Y_4Y_\lambda)$。

在原相对 Picard 参数 $R_0=-Q$ 处，$K(T,R_0)=g_Q(T)$。令
$$
 f_\mu=(U-\mu)^m,\qquad t_j(\mu)=(D_R^j\Phi(f_\mu))(R_0),
 \quad T_\mu=t_0(\mu),\quad E_\mu=t_1(\mu).
$$
源 $f_\mu$ 的极阶至多 $p-1$，一般 $\mu$ 也在原完整空间。写 $h_Z(R)=(V(R)+V(Z))/(U(R)-U(Z))$ 及
$B_j(U',V')=((D_R+h_Z)^j\Phi(f_\mu))(R_0)$。R1061.67 和 (1322.1) 给
$$
 \mathcal C(\Psi^j n_\mu^-h)=n_\mu^{+\prime}B_j(U',V')h',
 \qquad
 \mathcal C(\Psi^j n_\mu^+h)=(-1)^j n_\mu^{-\prime}B_j(U',-V')h'.
 \tag{1322.2}
$$
第二式使 $Y_4$ 变号、固定 $x,Y_\lambda$，其作用为 $n_\mu^\pm\mapsto-n_\mu^\mp,\ h\mapsto-h,\ \Psi\mapsto-\Psi$。$n_\mu^{\pm\prime}=(Y_4'\pm s^p)/(2Y_\lambda')$。计算先在一般 $Z$，因此 $R=-Q$ 的 chord 分母合法，所得完整有理函数再延拓。

## 2. 第一阶所给的两条完整物理行

用 $B_1=E_\mu+(v-V')T_\mu/U'$，取 (1322.2) 的差，得
$$
 \boxed{\quad
 \frac{\mathcal C((\Psi/Y_4)\,dx/Y_\lambda)}{dx'/Y_\lambda'}
 =-\frac{b^{p-1}}s\left(E_\mu+\frac{2v}{3u_0^p x'}T_\mu\right).
 \quad} \tag{1322.3}
$$
确实差式中 chord 的加权平均为
$$
 \bar h=\frac{v-s^p V'/Y_4'}{U'}=\frac{2v}{3u_0^p x'} .
$$
这里实际 $s^p V'/Y_4'=v(1-2/x'^3)/3$、$U'=u_0^p(x'+x'^{-2})$。因此一般 $\mu$ 时第三类项仍在 $1/x'$ 槽，不能未取值先删。

置 $t=x^3$ 及
$$
 A=x^p\Psi/Y_4=\delta b\,x^{p+1}\sigma_4(x^3)+\chi(1+4x^3)^m \in \overline{\mathbf F}_p[t] .
$$
$\deg_t A\le m$，且它满足有限微分恒等
$$
 (1+4t)\partial_t A+2A=(\delta b/3)t^\ell,\qquad A(-1)=A(2)=0.
 \tag{1322.4}
$$
微分式来自 $Y_4\partial_x\Psi=\delta b$ 和 $x^p$ 的零导数；两个值分别由原 $U=0$、$V=0$ 时 $\Psi=VU S(U^3)=0$ 得。保留 R1315 的 $\chi$ 项。对 (1322.3) 左侧提出 $x'^{-1}(Y_\lambda')^{-1}$，待取系数的分子 $AH_\lambda^m$ 次数至多 $6m=3p-3$，故两槽完全给出
$$
 E_\mu=-s b^{1-p}[x^{2p-1}] A H_\lambda^m,\qquad
 T_\mu=-\frac{3s b^{1-p}u_0^p}{2v}[x^{p-1}] A H_\lambda^m .
 \tag{1322.5}
$$
这是改变真实分支 $U-\mu$ 的 Fourier 读数。若将它换成 R1319 的加法平移 $(x+T)$，所得多项式及分支形状均不同。

## 3. 一般移动分支的真实第四 Picard 行

对四次插入取 (1322.2) 的和。记 $u'=U'=u_0^p(x'+x'^{-2})$，有
$$
\begin{aligned}
 \frac{\mathcal C(\Psi^4\,dx/Y_\lambda)}
      {b^{p-1}\,dx'/Y_\lambda'}
 ={}&t_4+4\bar h\,t_3+6u't_2\\
 &+4\left(-\frac{10v}3+\frac{2v}{3x'^3}\right)t_1
       +(u'^2-8v\bar h)t_0 .
\end{aligned}
\tag{1322.6}
$$
具体地，$\mathcal H_i=(D_R+h_Z)^i1$ 满足 $\mathcal H_2=2U(R)+U'$，
$\mathcal H_3=2D_RU(R)+(2U(R)+U')h_Z$，
$\mathcal H_4=2D_R^2U(R)+4(D_RU(R))h_Z+(2U(R)+U')^2$。
在 $R_0$ 有 $D_RU=-2v,\ D_R^2U=0$，故依次成为
$U',-3v-V',U'^2-8v h_Z$。用 (1322.2) 中
$(1\pm s^p/Y_4')/2$ 加权，$-3v-V'$ 的平均为显示的 $-10v/3+2v/(3x'^3)$。对 $t_j$ 的二项系数来自 $(D_R+h_Z)^4$ 的完整 Leibniz 展开。

取 (1322.6) 在 $x'=\infty$ 的 Laurent 常数项；一般 $\mu$ 下 $u'^2t_0$ 等可有正幂，此处取常数项，为其明确正则化。$\Psi^4=x^{-4p}(1+4x^3)^2 A^4$，故对应的唯一输入槽是 $5p-1$。得到
$$
 \boxed{\quad t_4(\mu)
 =b^{1-p}[x^{5p-1}](1+4x^3)^2 A^4 H_\lambda^m
                    +\frac{40v}3 E_\mu .\quad} \tag{1322.7}
$$
在 $\mu=0$ 始回原 $t_4(0)=16ve+4\delta^2 K_4$（R1061.74、R1315.9）；一般分支的 $t_2,t_3,T_\mu$ 没有在 (1322.6) 逐项置零。

## 4. 指定分支点的两个实际低系数

$T_\mu$ 只有 $\mu^{2\bmod3}$ 幂，$E_\mu$ 只有 $\mu^{0\bmod3}$ 幂，由 (1322.5) 的 $x$ 次数模三直接得。更准确，
$$
 T_\mu=\frac{d_0}{4v^2}\mu^2+O(\mu^5),\qquad
 E_\mu=e-\frac{2e+\delta d_0/v}{24v^2}\mu^3+O(\mu^6).
 \tag{1322.8}
$$
这里 $d_0=(2v)^{2k}\binom{m}{2k}$ 是原 normal 单位。为核，在 $\mu=0$ 附近按形式参数写
$n_\mu^s=\eta^s(1-\mu/U)^{-1/2}$（本段 $s$ 在指数位置代表 $\pm1$，不改变前文的平方根）。其 twist 修正始于 $\mu^p$，在本节的两个低阶无贡献。

若 $i=\pm1$，记 $\nabla_i=D+i v/U$。直接有
$\nabla_i((i v+2V)/U)=2U-3v^2/U^2$，所以
$\mathcal C(\eta^i h/U^2)=2d_0\,\eta'^{-i}h'/(3v^2)$。在 (1322.2) 的 $j=0$ 取负角色及二次系数 $3/8$，即得 $T_\mu$ 首项。
再用 $\eta^6+\eta^{-6}-2=4v^2/U^3$，R1319.7 的两个带 $\Psi$ 相邻行给
$$
 \frac{\mathcal C(\Psi\eta^i h/U^3)}{\eta'^{-i}h'}
   =\frac{i}{15v^2}\left(4e+2\delta d_0/v\right).
$$
在 (1322.2) 的 $j=1$ 取 $i=-1$，乘三次系数 $5/16$；此处 $T_\mu$ 的三次项为零，故正是 (1322.8) 的 $E_\mu$ 系数。

特别当 $e=0$ 时，原较低源 $\Phi(U^{m-3})$ 在同一 $R_0$ 的一阶导数是单位，且 $\Phi(U^{m-2})(R_0)$ 总是单位，因为相应二项式的源尺度是单位。待证的是 $\Phi(U^m)$ 的原第四导数。上述身份将这几个读数放在同一双参数多项式，仍未证明 $K_4$ 在 $e=0$ 时非零。全篇为纸面证明。

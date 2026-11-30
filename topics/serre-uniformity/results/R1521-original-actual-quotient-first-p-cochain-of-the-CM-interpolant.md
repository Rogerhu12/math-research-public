# R1521　原 CM 插值的实际商首 $p$ 共链与全标记主部

2026-11-30。会话 Astra-serre-24b8836b-20261126，o1_theta_resume。**已证明（实际商首 $p$ 读数及原 P3 的等价主部条件）**。全文纸证。

设 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ n=a-1,\ N=k-1$。物理原曲线 $E_0:V^2=U^3+v^2,\ B=(V+v)/(2v),\ X=1-B,\ \gamma^3=-4v^2,\ U^3=\gamma^3BX,\ \kappa=\gamma/(2v)$，$\gamma^p=\gamma,\ \kappa^p=-\kappa$ 均指约化后的标量。整标量继续使用 R1498 的未分歧标记环，不将其任取成 Teich 根。写 $P(0)=P_0=-A_1,\ P(1)=A_1,\ \mathfrak h=UP/\gamma$。仍用 R1500 的原 $M=M_B$ 与 P2 代表
$$
 M=E+(BX/a)\partial_B E,\quad \deg E\le n,\quad E(1)=1,\quad
 M\equiv A_1^2 B^n/P^2\bmod X^k .
$$
该候选保留原 $r$ 的可整除约束。R1519 的物理函数及其尺度为
$$
 Y=E/(\kappa B^n U),\quad H_Y=\gamma^2 X^a/(B^n U^2),\quad
 DY=H_Y J_M,\quad J_M=M/X^a,\quad
 Y+\kappa f_0/f_1=O_Q(U^m),\quad m=3k-1.
$$
这里 $Q=(0,v),\ -Q=(0,-v)$，已用原完整 $Z_0/f_1+A_E I_Q$ 的 CM 比值而非无补偿的多个局部解。R1513 的 $Z_{\rm can}=-\kappa X^a T_A/\mathfrak h$ 满足 $D Z_{\rm can}=w(X)/\mathfrak h^2$。

## 一、同一实际商和同一受测函数

在 R1498 的 connected ordinary 图取实际 quotient 的目标基坐标 $U_t,B_t$ 和实际相位 $\rho^{12}=1,\ \epsilon=\rho^6=\pm1$。取其 Teich 提升 $\varrho$，置
$$
 U_t^\sharp=\varrho^{-4}U_t,\qquad
 B_t^\sharp=\begin{cases}B_t&\epsilon=1,\\1-B_t&\epsilon=-1.\end{cases}
$$
这两点仍满足同一个整三次方程，因为 $\varrho^{12}=1$，且对换 $B,X$ 保乘积。R1498 的实际首 $p$ 坐标给
$$
 U_t^\sharp\equiv U^p,\quad B_t^\sharp\equiv B^p\bmod p,\qquad
 \Theta=\overline{(B_t^\sharp-B^p)/p}
        =B^p C_p+(BX)^p\,6\epsilon\mu ,
 \qquad C_p=(1-B^p-X^p)/p\bmod p.                               \tag{1}
$$
其中 $\mu=\overline{(F_Q(t)/F_Q(s)^{\epsilon p}-1)/p}$ 为原 Miller 共链。对负号支，从 $1-B_t-B^p$ 除 $p$ 多出 $C_p$，与 $-X^p C_p$ 合为 $B^p C_p$。两实际支的 $6\epsilon\mu=R_c/(P(BX)^a)+E_a$，包括 R1498 的全端项 $E_a$。

任选一个次数至多 $n$ 的整多项式提升 $\widetilde E$；若输入具有指定整系数则用该系数。以它定义整函数 $\widetilde Y=\widetilde E/(\kappa B^n U)$，在 ordinary 环先反演所需标记参数。因 $\kappa^p=-\kappa$ 在剩余域且 $E$ 的系数在 $\mathbf F_p$，有整除并可取
$$
 y_1=\overline{\{\widetilde Y(B_t^\sharp,U_t^\sharp)
                           +\widetilde Y(B,U)^p\}/p},\quad
 c_\gamma=(\gamma^{1-p}-1)/p\bmod p,\quad
 R_E=\{\widetilde E(B^p)+\kappa^{1-p}\widetilde E(B)^p\}/p\bmod p.
 \tag{2}
$$
$R_E$ 是次数至多 $pn$ 的有理标记底环剩余多项式。换 $\widetilde E\mapsto\widetilde E+p\widetilde D$ 时 $R_E$ 增加 $\bar D(B^p)$，因此不能把实际首 $p$ 函数本身视为与提升无关。

## 二、全域公式

在上述 ordinary 环内取参考点 $B_\circ=B^p$，其**同曲线**坐标为
$$
 U_\circ=\gamma^{1-p}U^p(1+p C_p^{\rm int}/X^p)^{1/3},\qquad
 C_p^{\rm int}=(1-B^p-X^p)/p .
$$
根取剩余一的 Hensel 支。两坐标严格满足曲线方程；除 $p$ 前不能将 $U_\circ$ 也删成 $U^p$。参考点计算给
$$
 \overline{\{\widetilde Y(B_\circ,U_\circ)+\widetilde Y_s^p\}/p}
 =\frac{1}{\kappa B^{np}U^p}
 \left[R_E-E^p\left(c_\gamma+\frac{C_p}{3X^p}\right)\right].
$$
在 $U_\circ\ne0$ 的这张图，$B$ 为局部 étale 参数。由 $dB/\omega=3U^2/(2v)$ 及 R1519.2，在参考点的剩余导数为
$$
 \partial_B Y(B_\circ,U_\circ)
     =\frac{2v\gamma^2 M^p}{3B^{np} U^{4p}}.
$$
导数中的 $2v$ 不另取 $p$ 次，因系在原标架的同一函数 $Y$ 上求导后于 $(B^p,U^p)$ 评价。实际点与参考点的差只须一次 Taylor，此导数乘 (1) 即为需要增加的全部。除以 $H_Y^p$，用 $(BX)^p=U^{3p}/\gamma^{3p}$、$2v\kappa=\gamma$、$(M-E)/(3X)=BE'$，得到
$$
 \boxed{\displaystyle
 \frac{y_1}{H_Y^p}=
 \frac{U^p}{\kappa\gamma^2 X^{ap}}
 \left\{R_E-c_\gamma E^p+(B E')^p C_p
                         +2\epsilon M^p\mu\right\}.}               \tag{3}
$$
这是从普通稠密开取得的全函数域有理恒等式。实际 $p$ 同源没有移作 SS 上的 ordinary splitting。所有 $E$ 的整提升及整 $\kappa,\gamma$ 的补偿保留于 (2–3)。

## 三、原 P3 等价于此实际首 $p$ 行减一个指定原函数的消极

命题为：原完整 P3 $M\equiv\chi X^a w(X)^p\bmod BP,\ \chi=\Lambda/A_1^2\ne0$，当且仅当
$$
                        y_1/H_Y^p-\chi Z_{\rm can}                \tag{4}
$$
在每个内部 SS 升点以及额外点 $-Q$ 都正则。这些**主部**独立于 $\widetilde E$ 的选择。式 (4) 在 $Q$ 和 $O$ 仍保留以下明确极。

先于 $B=\beta,\ P(\beta)=0$ 取 $B-\beta$ 参数；$U,B,X$ 都是单位。只有 (3) 的 $\mu$ 项可贡献。R1498 给 $6\epsilon\mu$ 的主部为 $(BX)^{-a}$ 在该点的值乘 $R_c/P$ 的主部，且 $R_c(\beta)=-1/K_\beta,\ K_\beta=\beta X_\beta P'(\beta)$。另一方面 $w(X_\beta)=-3X_\beta^aK_\beta T_A(\beta)$。所以 (4) 的简单极系数是
$$
 -\frac{U(\beta)^p M(\beta)^p}
   {3\kappa\gamma^2 X_\beta^{ap}(\beta X_\beta)^aK_\beta P'(\beta)}
 -\chi\,\frac{\kappa\gamma w(X_\beta)}
                 {3U(\beta)K_\beta P'(\beta)} .
$$
用 $U^{p+1}=\gamma^{p+1}(BX)^a,\ \gamma^{p+1}=\gamma^2,\ \kappa^2\gamma=-1$，消极恰为 $M(\beta)^p=\chi X_\beta^{ap}w(X_\beta)$。因 $\beta\in\mathbf F_{p^2}$，两边再作 $p$ 次恰回原 P3 的内部逐点等式。此推论不除以任何 $w$ 值。

两三挠端用整个 R1498 的
$$
 E_a=c_0\sum_{\ell=1}^a
 \frac{\binom{2a-\ell}{a}}{\ell}(X^{-\ell}-B^{-\ell}),
 \qquad c_0=a I_0 .
$$
$R_c/P(0)=I_0-3/P_0^2,\ R_c/P(1)=3/P_0^2-I_0$：可从 R1495 的一阶式在两端直接读出。因此 $6\epsilon\mu$ 在 $B=0$ 的 $B^{-a}$ 槽为 $-3/P_0^2$，在 $X=0$ 的 $X^{-a}$ 槽为 $+3/P_0^2$。在 $-Q$ 有 $B=U^3/\gamma^3+O(U^6)$，(3) 的其它补项正则（外乘 $U^p$）；所列槽给
$$
 [U^{-1}]_{-Q} y_1/H_Y^p=-M(0)/(\kappa P_0^2),\qquad
 [U^{-1}]_{-Q} Z_{\rm can}=-w(1)/(\kappa P_0^2).
 \tag{5}
$$
无更高负槽。由 $w(1)\in\mathbf F_p$，(5) 正给剩余的附加标记。

在 $Q$，$X=U^3/\gamma^3+O(U^6)$，$M(1)=1$。同一正端槽使 (3) 有且只有最高极阶 $p^2+p+1$，其 $U^{-(p^2+p+1)}$ 系数恰为 $\gamma^2/(\kappa P_0^2)$：用 $\gamma^{3a(p+1)-2}=\gamma^2$ 于剩余域。其它显示项在花括号内都正则，不能取消该槽。$Z_{\rm can}$ 在 $Q$ 整，$U^p$ 以下的 Taylor 槽皆为零。故 (4) 的正端最高极也相同。R1517 构造的另一亚纯函数在该处有两种可能极阶；这里的真实际首 $p$ 读数有上述固定最高槽。

最后核 $O$ 的界。原同一个 Tate 尖 R1506 给 $u=1/B$ 的实际靶 $u_t/u^p$ 为整单位（交换 $B_t,1-B_t$ 在尖仍只改变此单位）；真整曲线关系使 $U_t^\sharp$ 具有 $U$ 极阶的 $p$ 倍。在原细 Tate 标记盖上可逐参数读，再降回原尖。这也可于原 cusp 参数 $t_O$ 用 $u$ 的三阶零及 $U$ 的二阶极直接读。因 $\deg\widetilde E\le n$，目标 $\widetilde Y_t$ 在尖至少 $2p$ 阶零，源 $\widetilde Y_s^p$ 亦然；整差除常数 $p$ 保该 $t_O$ 阶。$H_Y$ 在尖恰一阶零，故 $y_1/H_Y^p$ 在尖至少 $p$ 阶零。由 R1513 原 $Z_{\rm can}$ 的恰 $p-1$ 阶极，(4) 在 $O$ 恰有 $p-1$ 阶极。除已列点外，各 ordinary 有限点在 (3) 中均无极。

**来源和作用。** R1491、R1498 的实际 quotient、标记相位和 Miller 首 $p$ 全源，R1500 的 P2/前缀，R1506 的实际 Tate 靶，R1513 的规范 $Z_{\rm can}$，R1517、R1519 的全正标记与真 CM 插值。R1517 已用 $J_M^p\mu$ 构造另一消极判据；(2–4) 计算的是对原插值 $Y$ 本身施实际靶映射的首 $p$ 函数，并保全部整提升项。消极仍须同时满足 P2、原固定前缀及可整除条件，不能由一个端点单位作普遍排除。


## 精度与原问题范围

式 (3) 先在同一整曲线上比较实际商点与 $B_\circ=B^p$ 的参考点，再作一次 Taylor；参考的 $U_\circ$ 包含 $\gamma^{1-p}$ 与立方根补偿。因而它保留了 $R_E$、$c_\gamma$ 及实际 $\mu$，没有将整数提升误作模 $p$ 的代入。换提升增加的项在内部 SS 与 $-Q$ 正则，在 $Q$ 的极阶低于所列最高极；所有相关主部遂确与提升无关。尖处使用 R1506 (HTP.14) 前实际 $\mathfrak u/u^p$ 为整单位的论证，保证先于整模型保零阶再除 $p$。原候选仍须满足 P2、固定 CM 前缀、可整除约束及同一 $\chi\ne0$；本篇没有以最高极非零替代这些完整条件的不相容证明。

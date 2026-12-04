# R1882：原三次CM配对的完整水平驯符号及有向费马商条件

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1797、R1806、R1808、R1862、R1870。四个 $(d,c)=(19,3),(43,9),(67,21),(163,231)$ 各按原同指标 $B_p(G_d)=Z^p>1$、原惰性与有向平方等条件。$p>37,\ p\equiv11\bmod12,\ a=c^2-1,\ h_Q^2=a^2-a+1,\ Q=(a,c h_Q),\ T_2=(-1,0)$。以下结论对每列所有充分大且符合原条件的 $p$ 成立；另删掉的素数只须排除下列固定代数零极支撑在良约化中出现额外碰撞。这是从实际全局虚单位得到的新标量写法，不声称所给反迹已非零。

令 $k=\mathbf F_{p^2}$，$K_0=\mathbf Q_{p^2}$ 为未分歧二次域，$\omega$ 为一个原始三次单位根，$\operatorname{Im} z=z-z^p$ 对 $z\in k$。对真未分歧单位 $u$ 定义
$$
 \delta(u)=\overline{(u/[\bar u]-1)/p}\in k .
$$
它可加于乘积、与未分歧 Frobenius 相容；它读真 $p^2$ 精度。取 $E_0:y^2=x^3+1$ 的微分 $dw=dx/(2y)$，唯一本位 LT 参数 $X$、$\varrho^{p^2-1}=p$ 如 R1808。R1870 §3 的
$$
 K_p=(\nabla_{p-1}x-k_0)/p\bmod p,\qquad k_0\equiv B=\binom{(p-1)/2}{(p-2)/3}\bmod p
$$
为只在几何原点 $O$ 有一个负槽 $X^{-p-1}$ 的整有理函数。任意整 $k_0$ 均可；在以下反迹和与带号差内其常数均被消去。$K_p$ 在 $\mu_6$ 下不变：主部权 $p+1$ 被六整除，剩余全纯常数在固定点 $x=0$ 定出（对反演也可直接用偶性）。

## 1. 真物理曲线和全局配对

以 $\psi:E_0\to E'$ 表示原四次曲线到 $E_0$ 的二同源 $\phi$ 的对偶，$\phi\psi=[2]$。由二倍公式及 $O$ 处原有向切参数，
$$
 C(\psi P)=-\frac{x^2+2x-2}{2y},\qquad
 f_b(P)=1-bY(\psi P)=1+\frac{2b y}{x^2+2x-2}.
$$
$\psi$ 在 $p$ 挠上为等构，保留原有向因子，仅统一选相应 $p$ 挠生成元。如果从 R1797 中已选的 $p$ 点反向取 $\psi$ 原像，两个生成元至多同受一个可逆 Cartan 标量；临界配对只相应乘非零范数。记 $R_w(b,t)$ 为 $f_b(P_p)$ 与 $f_t([w]P_p)$ 的原当地 Hilbert 指数，$w=1,\omega,\omega^2$。选择同一个固定 Artin 方向。用到的结论是
$$
                      R_\omega(c,1)=R_\omega(c,c)=0.            \tag{1}
$$
确 R1797 的全部非 $p$ 估值说明 $(\sigma_\omega-1)W_c,(\sigma_{\omega^2}-1)W_t$ 是真 $p$ 虚单位；固定坏位上 Cartan 恒定的估值在这两个差中皆消，唯一 $p$ 位之外的当地配对为一。$\operatorname{Nm}(\omega)=1$，展开当地配对即
$R_\omega-2R_{\omega^2}+R_1$。原数据实，实际本位的非分歧共轭给 $R_1=0,\ R_{\omega^2}=-R_\omega$；也可直接从下节的反迹与水平支撑的实共轭得这两条（自配的 $R_1$ 由交替性）。所以 (1) 的共轭乘子是可逆的三。两边都用相同差分则只会给自动的对称和。

## 2. 实际本位 Hilbert 与水平驯符号

在此节取 $f=f_c$，$g=f_t\circ[w]$，其中 $t=1$ 或 $c$。下面也适用于它们的局部实际一阶变分。取每一水平点 $S$ 的驯符号
$$
 u_S=(-1)^{m_S n_S}\left.\frac{f^{\,n_S}}{g^{\,m_S}}\right|_S,
 \qquad m_S=\operatorname{ord}_S f,\quad n_S=\operatorname{ord}_S g.
$$
共同零极时用同一整局部参数的首单位。各支撑良约化、各 $u_S$ 为未分歧单位；先去掉固定有限个碰撞素数。这里所有点和所用平方根均在 $K_0$：在源的四根是 $\pm Q$ 的二除点的 $x$ 坐标；$a+1=c^2$，另外两个有向平方根由 $(1+\omega a)(1+\omega^2 a)=h_Q^2$ 在 $k$ 为平方而存在，通常的二除点公式给全部 $k$ 有理约化，再以 Hensel 提升。固定极的 $x=-1\pm\sqrt3$ 在 $\mathbf F_p$，其两个纵号在 $k$，参考三/六挠亦在 $k$。记 $\bar S$ 为相应约化。存在同一个非零归一化常数（由 Artin 方向、$\Gamma$ 和指数的单位基决定），使 $R_w(b,t)$ 的判零等价于
$$
              \operatorname{Im}\sum_S K_p(\bar S)\delta(u_S)=0.  \tag{2}
$$
更精确地，各次使用的指数都是同一 $\mathbf F_p$ 线性同构作用于右侧反迹，故可以用同一方向把不同的 (2) 相减。

先证同还原的真挠提升情形。原实有向物理点的约化属于 $E'(\mathbf F_p)$，整群阶 $p+1$；取它唯一的 $(p+1)$ 挠提升，所得物理坐标 $b^\circ$ 与实际 $b$ 同余。两个函数改以这些坐标后，全部水平支撑是阶素于 $p$ 的挠点，仍在 $K_0$。在含 $\mu_p,E_0[p]$ 的当地域 $L$ 上，对 $S\ne O$ 取 $N_S$ 素于 $p$ 及 $h_S$，使 $\operatorname{div}h_S=N_S([S]-[O])$；取 $O$ 首单位一。符号代数
$$
 \{f,g\}-\sum_S N_S^{-1}\{u_S,h_S\}
$$
在泛纤维上无留数，故在 $\operatorname{Br}(E_{0,L})[p]$。在 $O$ 的留数也为零，由 Weil 互反 $\prod_S u_S=1$。这里 $O$ 处 $f=g=1$。对这余类，点上评价减去 $O$ 值通过 $\operatorname{Pic}^0$ 成群同态；这是 Lichtenbaum 的 $\operatorname{Br}\times\operatorname{Pic}$ 评价配对。在 $[s]P_p,\ s\in k^\times$ 上故只有常数与 $\mathbf F_p$ 加性线性函数。投影到 $s^{h_0}$，$h_0=p+1$，它们全消，因为加性线性函数只有 $s,s^p$ 两权，而自然的整个 Hilbert 指数恰随 $s^{p+1}$ 作用：原 Weil 配对使 $\sigma_s$ 在 $\mu_p$ 上作用为 $\operatorname{Nm}(s)=s^{p+1}$。$h_S$ 的首均匀化器 $X^{-N_S}$ 只给 $s$ 无关的因子及素于 $p$ 的 Teich 因子，在这个投影内亦消。

具体核原临界单位和可能的低槽回返。记 $e=p^2-1,\ M=e+h_0$，仍用 R1862 的真圆分提升，$1/\mathfrak s$ 的模 $p$ 唯一负槽是 $\Gamma^{-p} X^{-M}$，$\Gamma^p=-\Gamma$。在 Vostokov 分子的方向
$l(\beta)d\log\alpha-l(\alpha)d\log(\beta^\Delta)/p$ 中，取 $\alpha=1+p\lambda F(X)$ 的真单位，即使用 $1+[\bar\lambda]X^e\widetilde F(X)$ 的提升。$F$ 可为一，也可为原点消失的整函数；保留至 $h_0$ 所需全部槽，其余以及二次误差超临界。$\beta$ 是真整主单位提升。分子在唯一临界的系数恰是
$$
 \begin{aligned}
 \bar\lambda[X^{h_0-1}]\{l(\beta)(F'+eF/X)-
                    F(d\log\beta^\Delta/dX)/p\}
   &=-\bar\lambda[X^p]F(d\log\beta/dX).                       \tag{3}
 \end{aligned}
$$
确分部的附项为 $M[X^{h_0}]F l(\beta)$，$l(\beta)$ 取整且 $p\mid M$；再用 $l(\beta)'+(d\log\beta^\Delta/dX)/p=(\log\beta)'$。这同时支付浅一槽可能的 $p$ 次 Frobenius 回返，未先单独清除 $\mu_p$。积分系数再乘 $\Gamma^{-p}$ 并取 $k/\mathbf F_p$ 迹，等价于在原系数取 $\operatorname{Im}$。

将 (3) 用于 $F=1,\lambda=\delta(u_S),\beta=X^{N_S}h_S$。$D\log h_S=N_S k(-S,w)+$ 常数，由同留数、无剩余极得到，$D=d/dw$。$\beta$ 原点首项一；$(d\log\beta/dX)$ 的 $X^p$ 槽等于 $N_S[X^p]k(-S,X)$。因 $w=X+O(X^{p^2})$，用特征零 $\zeta(-S+w)-\zeta(-S)-\zeta(w)$，先对两个 $S$ 作差，不把可能含 $1/p$ 的两单项各自约化，得
$$
 [X^p]k(-S,X)=-K_p(\bar S)+C_0
$$
其中 $C_0$ 与 $S$ 无关，$K_p$ 偶。Weil 互反使 $\sum\delta(u_S)=0$，故这一个共同常数消去。这证明挠提升时 (2) 及共同线性归一化。

最后回到实际整数。举第一变量变化，令 $f_{\rm true}/f_{\circ}=1+p\lambda F+O(p^2)$，$F$ 是真函数在参数上的对数变差模 $p$，在 $O$ 消失。由 (3) 原指数变化为共同迹作用于
$$
 -\bar\lambda\operatorname{Res}_O K_p F\,d\log g
   =\bar\lambda\sum_{S\ne O}\operatorname{Res}_S K_p F\,d\log g. \tag{4}
$$
在 $g$ 的固定零极，(4) 的局部项为 $K_p n_S\delta\log f(S)$；在移动的 $f$ 零 $S$，若其不变局部坐标移 $p\,s_S$，则 $F$ 的极主部乘 $\lambda$ 为 $-m_S s_S/(w-w_S)$，故所得为 $-K_p m_S(D\log g)(S)s_S$。它们恰是原水平 $\delta(u_S)$ 的真实变差。固定共同极按首单位给同一公式。第二变量的变化由交替性，同步变化的乘积二阶项超过所需精度。$K_p(\bar S)$ 本身只读还原。这样 (2) 用的是实际 $c$，未以其 Teich 或挠提升代替原深槽。对 $w=\omega,\omega^2$，所需非固定零相互分离，见下一节。$w=1$ 也可直接由实共轭而无须变分重合的自配。

## 3. 原点、四个源零及两个参考值

记 $D_i(X)=\omega^{2i}X^2+2\omega^i X-2$。$f=f_c=1+2cy/D_0(x)$，$g=f_t\circ[\omega]=1+2ty/D_1(x)$。$f$ 的四零为
$$
       x_i^4-4a x_i^3-8x_i-4a=0,\qquad y_i=-D_0(x_i)/(2c).
$$
$D_1$ 的两对极是 $x=\omega^2 s_\pm,\ s_\pm=-1\pm\sqrt3$；$f$ 的两对极为 $x=s_\pm$。其对应的 $y$ 取双号。除去固定有限个素数后这些支撑及源、参考如上分离；在特征零 $a>0,\ a\ne0,2$，$x([2]S)=a$ 与旋转后的 $a$、参考 $0$ 及任一二挠横坐标不同。因此只需排除固定有限组不等代数数之差的坏素数。

取真未分歧平方根 $P^2=1+\omega a$。在 $f$ 零 $S_i$ 写
$$
 \epsilon_i=C(\psi[\omega]S_i)/P\in\{1,-1\},\quad
 S_Q=\sum_i K_p(x_i),\quad D_Q=\sum_i\epsilon_i K_p(x_i),\quad
 S_T=K_p(s_+)+K_p(s_-).
$$
$K_p(x)$ 写法利用偶性。每号各二：固定 $[2]S=Q$ 的四半点上，$C(\psi S)$ 与 $C(\psi[\omega]S)$ 的二阶特征不同，核分别为 $\{O,T_2\},\{O,[\omega^2]T_2\}$；若第一个 $C$ 为 $-c$，以 $-S$ 代之使其为 $c$，两个 $C$ 同反号，四点的新的第二符号仍各二。故 $g(S_i)=1-t/(\epsilon_i P)$。置 $U_t=(P-t)/(P+t)$；$P$ 换号时 $U_t$ 取逆，$D_Q$ 反号，乘积不变。

由 $\sum_{\delta\in E_0[2]}x(Z+\delta)=4x(2Z)$、$K_p$ 定义及 $\nabla_{p-1}$ 的真二倍低窗，得到
$$
          S_Q=4K_p(Q)+4B q_p(2),\quad
          2S_T=4K_p(T_2)+4B q_p(2),\quad q_p(2)=(2^{p-1}-1)/p.
                                                                    \tag{5}
$$
确在除 $p$ 前左侧 $\nabla_{p-1}x$ 的和是 $2^{p+1}\nabla_{p-1}x(2Z)$，减四个 $k_0$ 给所示项。源四点横坐标恰为四半点的横坐标；在 $2Z=T_2$，两个横坐标各出现两次。写 $\Delta K=K_p(Q)-K_p(T_2)$，则 $S_Q/2-S_T=2\Delta K$。它也等于 $-2\bar f_{p+1}(c)$，由 R1806 真偶差公式。

在 $t=1$，$g$ 四零的横坐标 $0,2,2\omega,2\omega^2$ 上，首个 $f$ 值为 $1-c$，后三者的 $f$ 值乘积为 $(1+c)^2(1-c)$。后三处 $K_p$ 相同且在 $\mathbf F_p$，故全部对反迹无贡献。配对两纵号有
$$
 f_b(Z)f_b(-Z)=\frac{x(2Z)-(b^2-1)}{x(2Z)+1}.
$$
在 $g$ 的极处据此给 $(-\omega^2-a)/(1-\omega^2)$，在 $f$ 的极处相应为 $-\omega/(1-\omega)$；按驯符号的两个负/正方向合计 $-S_T\delta(a+\omega^2)$。四源零的有符号项合计
$$
 -\tfrac12 S_Q\,\delta\big(\omega a/(1+\omega a)\big)
 -\tfrac12 D_Q\,\delta(U_1).
$$
因 $1+\omega a=\omega(a+\omega^2)$ 且 $\delta(a)$ 实，原 $R_\omega(c,1)=0$ 等价于
$$
          \operatorname{Im}\{2\Delta K\,\delta(a+\omega^2)
                              -D_Q\delta(U_1)/2\}=0.             \tag{6}
$$

在 $t=c$，$g$ 零是 $[\omega^2]$ 乘同一四源；按 $K_p$ 的 $\mu_6$ 不变，它们给原四源和的未分歧共轭，方向相反。两极组的净项为
$S_T\delta((a+\omega)/(a+\omega^2))$；四源和及其共轭的无符号净项为 $(S_Q/2)\delta((a+\omega^2)/(a+\omega))$。带号部分为 $(\overline{D_Q\delta(U_c)}-D_Q\delta(U_c))/2$，横线表示 $k$ 的 $p$ 次 Frobenius；这些是真实水平点全迹，不把某个非实几何项视为全局值。故 $R_\omega(c,c)=0$ 的反迹除可逆的二后正是
$$
          \operatorname{Im}\{2\Delta K\,\delta(a+\omega^2)
                             -D_Q\delta(U_c)/2\}=0.              \tag{7}
$$
从 (6)、(7) 同列相减，得到只含一份真有向半点和与固定代数输入的必要条件
$$
 \boxed{\displaystyle
       \operatorname{Im}\!\left[
        D_Q\,\delta\!\left(
          \frac{(P-c)(P+1)}{(P+c)(P-1)}
                    \right)\right]=0,\qquad P^2=1+\omega(c^2-1).}  \tag{8}
$$
比值亦为 $(\omega(c+1)-1-P)/(\omega(c+1)-1+P)$。每个 $c$ 使用自己的 $D_Q,P$ 和惰性素数。$D_Q$ 由上面同一四根的真符号及 $K_p$ 确定，没有代入任意可调参数。$\delta$ 仍随 $p$；固定代数输入并不证明其在任一指定非分歧素数非 Wieferich，也不能从一项非零推出其反迹非零。尚未用 (8) 排除四列中的任何一列对所有充分大素数的完幂。

## 4. 同一全局参考的负号和两个分离条件

这里还可单独使用 $t=-1$。准确地，R1797 §1 在同一 $L=K(E_0[p])$、同一分点 $T_p$ 上给 $u(-T_p)=-u(T_p)$；因而
$$
 W_{-1}(T_p)=W_1(-T_p)=\sigma_{-1}W_1(T_p).
$$
$\sigma_{-1}$ 属原 Cartan，并与 $\sigma_{\omega^2}$ 交换。故 $\sigma_{\omega^2}W_{-1}/W_{-1}$ 正是先前参考差的同一域共轭，非 $p$ 位的 $p$ 虚性完全继承。在上面参数化中 $P_p=[2]^{-1}T_p$，有 $f_b(P_p)=W_b(T_p)$，这也固定两个输入的同一有向半点。将 §1 的全局配对取 $t=-1$，同样得到 $R_\omega(c,-1)=0$。可具体核共轭：复共轭在 $L$ 保持唯一 $p$ 位，送 $P_p\mapsto[s]P_p$，且因平方为一，$s\bar s=1$；其在 $\mu_p$ 上取逆。故对两个实函数 $R_{\bar w}=-R_w$，尤其两不同实函数也有 $R_1=0$。

负参考的四零恰是正参考四零取负，四个横坐标及其 $K_p$ 不变；$f_c(-Z)=f_{-c}(Z)$，故在第一及后一组的乘积把 $c$ 换为 $-c$，均为有理数，对反迹仍为零。两对极的纵号都参与，所取积只含 $t^2$，原 (6) 的无号部分不变。四源处则 $U_{-1}=U_1^{-1}$、无号乘积不变。对 $w=\omega$ 不存在本来共零或共极的点：两组零之倍点的横坐标分别为 $a$ 和 $0$（自配为 $a$ 和 $\omega^2a$），两组极之倍点的横坐标分别为 $-1$ 和 $-\omega^2$；四个输入的 $a>0$，在特征零两两所需的支撑不同。因 $2$ 可逆，只删固定有限个碰撞素数。对于 $w=1$ 的重合自配，交替性直接给零；$t=\pm1$ 的共同固定极上若计算 (2)，局部符号为 $-g_{-1}/f_{-1}$，下标表示用同一局部参数的极首系数。$R_1=0$ 已由实共轭得到，无须把这些共同极拆作两个单点首值。上述事实给
$$
   \operatorname{Im}\{2\Delta K\,\delta(a+\omega^2)
                      +D_Q\delta(U_1)/2\}=0 .
$$
与 (6) 相加及相减，再代入 (7)，得到逐个原标记的三个必要零
$$
 \boxed{\quad \Delta K\,\operatorname{Im}\delta(a+\omega^2)=0,
 \qquad \operatorname{Im}\big(D_Q\delta(U_1)\big)
       =\operatorname{Im}\big(D_Q\delta(U_c)\big)=0 .\quad}      \tag{9}
$$
记 $v_c=(a+\omega^2)/(a+\omega)$。因 $\delta(v_c)=\operatorname{Im}\delta(a+\omega^2)$，由 (5) 及 R1806 的真实 $(p+1)$ 偶槽，(9) 第一式迫
$$
   \bar f_{p+1}(c)=0\quad\text{或}\quad
   v_c^{p^2-1}\equiv1\bmod p^2 .
$$
最后两个等式迫 $D_Q=0$ 或 $\delta(U_1),\delta(U_c)$ 在 $\mathbf F_p$ 上线性相关，即
$$
    \delta(U_1)\delta(U_c)^p-\delta(U_1)^p\delta(U_c)=0.         \tag{10}
$$
确当 $D_Q\ne0$ 时两者均在 $D_Q^{-1}\mathbf F_p$。这些条件对任选 $P$ 的两个号一致，且使用真代数单位在所选本位的除 $p$ 数字。仍未证明指定 $v_c$ 或 (10) 的固定输入在全部所需素数的非 Wieferich 性，亦未证明两个实际标记系数全域非零。

原始根据：[Lichtenbaum, *Duality theorems for curves over p-adic fields*, Invent. Math. 7 (1969), §3，特别是评价由除子降到 Picard 群](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0007/PPN356556735_0007.pdf#page=132)；[Vostokov, *Explicit formulas for the Hilbert symbol*, Part I §8.1.1，印刷第82页](https://msp.org/gtm/2000/03/gtm-2000-03p.pdf#page=94)。

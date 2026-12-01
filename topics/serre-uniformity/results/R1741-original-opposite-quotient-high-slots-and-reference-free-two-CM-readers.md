# R1741　原反向普通商的越 $p$ 系数、完整 SS 核与两条整 CM 读数的无参考公式

**状态：已证明实际高槽与真实正 CM 输入的非标量形状；指定共同根上的两行失配尚未证明。**

2026-12-01；会话 Astra-serre-24b8836b-20261126。取 R1739 的同一 $p=6k-1\equiv11\bmod12,\ p>37,\ q=p+1,\ a=2k,\ n=k-1,\ h=3k$。底上 $s=v_s,t=v_t$；$Q_i=(1,0)$；靶上 $X=t^3,B=1-X=b^3$。$H_i$ 是两物理短式的 literal 整 Hasse，$h_i=\bar H_i$。$F(X),G(X),A=F_{<a},B_{\rm per}=p(F-A)/X^a,\ B_0=B_{\rm per}(0)$ 保 R1730/32 原规范；此处刻意将周期分母与坐标 $B$ 分记。以下各纯导数若用 $s,t$ 作下标，指这些参数的普通导数。

## 1. 靶上的实际平滑测度有一个显式有理 Cauchy 核

在 R1739.(1–3),(5–8) 中真 $n_i$ 的未减参考变换，定义为 $K_{\rm SS}(T)=\sum_{T_i\ne Q_t}n_i k_i(T)$。取 R1486 的三次映射 $\pi(T)=(U,V)=(\gamma bt,v_0(b^3-t^3))$、$\kappa=\gamma/(2v_0)$、$\delta_{\rm L}=3/(\kappa^2\beta_0)$。三次映射的底微分为 $\pi^*\omega_0=\kappa\omega_t$。R1520.(1–10) 给原
$$
 Z_{\rm bd}=\frac{R_c(B)}{3\kappa U P(B)}-\frac{V}{\delta_{\rm L}U},
 \qquad D Z_{\rm bd}=\mathfrak h^{-2}-U/\delta_{\rm L}.
$$
$P(B)$ 为原首一 Jacobi，$\mathfrak h=(U/\gamma)P(B)$。$Z_{\rm bd}$ 在每个 SS 只有简单极，$Z_{\rm bd}\omega_0$ 在这些点的留数为 $-(D\mathfrak h)^{-2}$，在 $O$ 的留数为 $1/\delta_{\rm L}$。

在前向图比较字面短式 $L=3bv$ 的 $\rho^4$ 缩放给 $\mu=\rho^4$，R1739 §1 的靶导数为 $\rho^{p-1}\mu^{-1}(D_sh_s)^p=\rho^{-6}(D_sh_s)^p$；$\rho^{12}=1$。故同一权也可作 $n_i=\mu/(D_t h_t)^2$ 于靶 SS，原短式符号可能改变 $\mathfrak h$ 的正负而不改变该平方。于是 $-\mu\pi^*Z_{\rm bd}/\kappa$ 在靶 SS 的全部所需留数准确，另在三个靶尖各有留数 $-\mu/(\kappa^2\delta_{\rm L})$。三尖在 $3y^2=4x^3-1$ 上正是 $x^3=1,\ y=-1$，所以
$$
 \sum_{\rm cusp}k_i=-\frac{3x^2(y-1)}{2(x^3-1)}
                  =-\frac{2x^2}{y+1}=-\frac{1+b+b^2}{t}.
$$
三尖补将总剩余移至 $Q_t$。两边以 $t$ 为参都无首有限常项：$Z_{\rm bd}$ 的两项在原 $\mu_3$ 下皆为 $t^{-1}$ 乘 $t^3$ 的函数，每个 $k_i$ 则为 $-1/t+O(t)$。同主部的有理函数之差为常数，故
$$
 \boxed{\quad K_{\rm SS}(T)=
 -\frac{\mu}{\kappa^2 bt}
 \left(\frac{R_c(B)}{3\gamma P(B)}
           +\frac{2b^2+2b+1}{2\delta_{\rm L}}\right).\quad}                    \tag{1}
$$
这已经包括原 $Q,-Q$ 两端，只有在 R1739.(5) 中扣除原校准参考后才有 $p-1$ 阶高零。下文直接用原 $p$ 商消去该参考。

## 2. 反向普通投影的实际高系数

取 R1516.(4),(8),(11–12) 的**同一个**节点环 $xy=p$，$y,x$ 分别是原同源与对偶在物理纤维微分上的乘子。沿反向普通图，即在靶 $t$ 的穿孔形式邻域模 $p^2$ 上使 $y$ 可逆，$x=p/y$，$y\bmod p=-\rho h_t$。可具体在 $(\mathfrak o[[t]][1/t])^\wedge_p/p^2$ 内作；$H_t(t)$ 有单位线性项和零常项，在此可逆。$x^p$、$px^{p-1}$ 消于模 $p^2$；故 $y=-[\rho]H_t(t)-p\widehat G\bmod p^2$，$y^p=-[\rho]^p H_t^p\bmod p^2$。把它代入 R1516.(11)，并用 (1516.8) 在此支的 $\bar G=\rho^{-1}(v_{2,t}+1)/h_t,\ \overline{\widehat G}=-\rho(c_\Delta h_t+\overline{\mathcal D}_{p,t})$，给
$$
 H_s(s_\psi(t))=[\rho]^{p-1}H_t(t)^p+
       p\left\{\frac{\rho^{-2}v_{2,t}}{h_t}
               +(\rho h_t)^{p-1}(c_\Delta h_t+\overline{\mathcal D}_{p,t})\right\}
                 \pmod {p^2}.                                                   \tag{2}
$$
其中 $s_\psi(t)$ 是真的反向商源参数，$v_{2,t}=\overline{(\mathcal H_{p^2,t}-H_t^{p+1})/p}$，$c_\Delta,\mathcal D_{p,t}$ 是 R1506/1516 的同一判别式及 Eisenstein 差。$x$ 的 $-p[\rho]^{-1}/H_t$ 与 $v_{2,t}+1$ 中的一准确抵消。此穿孔计算也可先在完整节点环代 R1516 两个模 $p^2$ 基逆再局部化，不把整数形式群在 ordinary 跨 SS 分裂。

反图在 R1736 是 $s=\mu t^p$；$\mu'=\mu$。$H_s$ 的线性项单位，故 $s_\psi=[\mu]t^p+p\eta(t)$ 的系数由下式完全决定：
$$
 \eta=
 \frac1{h'_s(\mu t^p)}
 \left\{
  \overline{\frac{[\rho]^{p-1}H_t(t)^p-H_s([\mu]t^p)}p}
       +\rho^{-2}\frac{v_{2,t}}{h_t}
       +(\rho h_t)^{p-1}(c_\Delta h_t+\overline{\mathcal D}_{p,t})
 \right\}.                                                                     \tag{3}
$$
第一项的整除来自同一物理反向剩余图的权 $p-1$，也由 (2) 直接得；是两整 Hasse 的系数差，并非将两项分别除 $p$。$v_{2,t}(0)=-1$，故 $\eta$ 在 $Q_t$ 是至多一阶、实际一阶的 Laurent 极，其他两项在 $t=0$ 正则。此处不以 $h_t^{p-1}$ 在 $0$ 有高零而删去最后一项，本篇要读到 $p$ 以上。

将 R1739 的完整实际源行记作 $\mathcal B(0,t)=U_0(t)P_0(t)$，$P_0=\prod_C(t-v_C(0))=t^q+pL_0$，$U_0$ 为整单位。在同一正则框写
$$
 \mathcal A(s,t)=\mathcal B(s,t)/U_0(t)=P_0(t)+sA_1(t)+s^2A_2(t)+\cdots .
$$
这里 $A_1(t),A_2(t)$ 仅为**源 Taylor 系数**，不与原 Hasse 端常数 $A_{1,\rm H}$ 混同。因为特殊局部方程是 $(t-\mu s^p)(s-\mu t^p)$ 乘单位，而 $\overline{\mathcal A}(0,t)=t^q$，有某整剩余级数 $H_1,H_2$ 使
$$
 \bar A_1=-t/\mu+t^qH_1,\qquad
 \bar A_2=-t H_1/\mu+t^qH_2 .
 \tag{4}
$$
即把两图因子之外的单位除以它在 $s=0$ 的值后写成 $1+sH_1+s^2H_2+\cdots$。

实际 $\mathcal A(s_\psi(t),t)=0$。模 $p^2$ 将 $s_\psi=[\mu]t^p+p\eta$ 代入；因 $\operatorname{ord}_t\eta=-1$，$s^2$ 的裸项从 $2p$ 起，$s^j$ 中带 $p$ 的项对 $j\ge3$ 从 $2p-1$ 起。所以整个 $t^{2p-1}$ 以下的窗为
$$
 [\mu]t^p A_1\equiv-P_0-
 p\eta(\bar A_1+2\mu t^p\bar A_2)\pmod{p^2,t^{2p-1}} .                       \tag{5}
$$
在该窗括号等于 $-t/\mu-t^qH_1$。因 $P_0$ 为 $t^3$ 多项式，$[t^p]L_0=0$ 且 $\deg L_0<q$。比较 $t^p$ 以下给 $t\eta/\mu\equiv\bar L_0\bmod t^p$。记 $E_\eta=[t^{1-p}\eta]_{0,\ldots,p-2}$（方括号只取指定**非负**幂，不先移除 $\eta$ 的真实极）。同时比较 $t^p,\ldots, t^{2p-2}$ 得
$$
 A_1\equiv-t/[\mu]+p\{\mu^{-2}E_\eta+\mu^{-1}t\eta H_1\}
                 \pmod {p^2,t^{p-1}}.                                         \tag{6}
$$

## 3. 回到真源，把整准备返回与共同数字分开

令 $\Lambda=-d_t/(d_sK^2)$，各原 CM 标记如 R1730.(1–3)。实际移动源 $s_z=p\Lambda z\bmod p^3$：$g_s/f_s=s_s+O(s_s^4)$，在 $s_s\in p\mathfrak o\langle z\rangle$ 的短窗该余项属于 $p^3$（高系数的加权收敛界同 R1730 §2）。把 (4–6) 代 $\mathcal A(s_z,t)$。记真准备 $P_z=t^q+pL_z$。其首层准备单位为 $1+p\bar\Lambda z H_1\bmod p^2$，因模 $p^2$ 只需从 $p\Lambda z A_1$ 中除去 $p\bar\Lambda z\,t^qH_1$。至模 $p^3$ 再新增的单位只乘 $t^q$，故读取 $L_z$ 的低窗，(6) 的 $H_1$ 项与 $-\bar\Lambda zH_1\bar L_0$ 消去，(4) 的 $z^2\bar A_2$ 与回返的 $z^2H_1t/\mu$ 消去。得到
$$
 \boxed{\quad
 L_z=L_0-\frac{\Lambda}{[\mu]}zt+
               p\,\bar\Lambda\mu^{-2} z E_\eta(t)
            \pmod {p^2,t^{p-1}} .\quad}                                        \tag{7}
$$
整个 $P_0$ 是特征零指定源的输入。在穿孔反图上仅取一个 Hasse 的剩余值，或在 $P_z$ 的非首系数先除 $p$ 再截整行，都不能给 (7)。

由三阶标记 $E_\eta(t)=t(c_0+\sum_{j\ge1}c_j t^{3j})$ 在上述窗内。亦可由 (7) 和 R1732.(2) 的整 $\Xi=tG/F$ 直接读此角色。$c_0=\mu^2\bar\Lambda^{-1}\,\overline{(\Lambda/[\mu]-L_0(0))/p}$，分子被 $p$ 除由 (7) 的约化给出；它允许为零。对 $1\le j\le k-1$，置
$$
 W_j=[X^{a+j}]\frac{(1-X)^{-2/3}}{G(X)^2}\pmod p .
$$
则这些实际源的越 $p$ 槽为
$$
               c_j=[t^{p+3j}]\eta=-\frac{\mu^2 W_j}{3j\bar\Lambda\bar B_0^2}.
                                                                                \tag{8}
$$
给证。写 $D=A/B_{\rm per}$、$D_1=[(D-D_{<a})/X^a]_{<a}$。R1732.(1) 在 $z=0$ 给 $L_0=[D_{<a}(1-pD_1)]_{<a}$ 用 $X$ 为变量。前 $k$ 槽 $A=F$，且 $B_{\rm per}/(B_0G)=1+pE$，$E(0)=0$；R1732 §1 实付整移位精度至 $2a-1$。因此对 $1\le j\le k-1$ 有
$$
 \overline{\frac{[X^j](L_0G/F)}p}=
       -E_j/\bar B_0-\bar B_0^{-2}[X^{a+j}]A/G .
$$
原 Wronskian $(1-3X\partial_X)(F/G)=(1-X)^{-2/3}/G^2$；在 $F=A+X^aB_{\rm per}/p$ 处保 $1-3a=-p$，故
$$
 (1-3X\partial_X)(A/G)=
 (1-X)^{-2/3}/G^2+X^a B_{\rm per}/G+
                      3X^{a+1}(B_{\rm per}/G)'/p .
$$
约化 $X^{a+j}$ 槽给 $-3j[X^{a+j}]A/G=W_j+3j\bar B_0E_j$。代回准确消掉全部 $E_j$，再由 R1732.(2) 的 $L_z=L_0(1-z\Xi)$ 和 (7) 即得 (8)。最大指标 $a+k-1=3k-1<4k-1$，低 Gauss 解与 Euler 变换未碰 $4/3$ 的首个分母 $p$；同一范围 $G\equiv (1-X)^{1/3}P(X)/P(0)$（反射后的原首一 Jacobi），因而 $W_j=P(0)^2[X^{a+j}](1-X)^{-a-1}/P(X)^2$。分数幂按常项一取，在所用 $<p$ 窗 $-4/3\equiv-a-1$ 即可。

这些有效的高槽**至少有一个非零**。设全零，令 $R=[P(0)^2(1-X)^{-a-1}/P^2]_{\le a}$。则完整有理函数与 $R$ 的差属于 $X^{a+k}$。其一阶方程给
$$
 (1-X)P R'+\{2(1-X)P'-(a+1)P\}R\in X^{a+k-1}k[X] .
$$
左边表面次数至多 $a+k-1$，该次系数为 $-(2a+2(k-1)+1)[X^a]R=-p[X^a]R=0$，故整多项式为零。于是 $\partial_X((1-X)^{a+1}P^2R)=0$，其次数至多 $2a+2(k-1)+1=p$，在特征 $p$ 中是常数加 $cX^p$。它在 $X=1$ 以及 $P$ 的一个不同于一的根处都为零，常项却为 $P(0)^2\ne0$，矛盾。这个判定保全部 $k-1$ 槽，没有证明某一给定 $j$ 的单项必非零。

对物理输入还须排除唯一非零槽恰为 $k-1$。假设 $W_1=\cdots=W_{k-2}=0$。写 $N=k-1$，仍取上述 $R$，则 Pearson 多项式的次数已降至 $a+N-1$，且至少被 $X^{a+N-1}$ 整除，故等于 $cX^{a+N-1}$。设 $M=(1-X)^{a+1}P^2R$，得到
$$
 M'=c\{X(1-X)\}^a X^{N-1}P .
$$
同一 $P$ 的 Gauss 方程是 $\mathscr L P=-\lambda_N P$，$\mathscr L=X(1-X)\partial_X^2+(a+1)(1-2X)\partial_X$，$\lambda_N=N(N+2a+1)$。由 $P/P(0)={}_2F_1(-N,-N;a+1;X)$，且 $2N-1=-2(a+1)\bmod p$ 即得。$\mathscr L X^N=N(N+a)X^{N-1}-\lambda_N X^N$，$N(N+a)$ 为单位。将二式以自伴权相减可直接微分验证
$$
 I(X)=\frac{\{X(1-X)\}^{a+1}}{N(N+a)}
                 \{N X^{N-1}P-X^NP'\},\qquad
 I'(X)=\{X(1-X)\}^a X^{N-1}P .
$$
$\deg I\le p$，因为花括号的两个最高项相消；$I(0)=I(1)=0$。$M-cI$ 是次数至多 $p$ 的导数零多项式，其 $0,1$ 端值为 $P(0)^2,0$，故 $M=P(0)^2(1-X)^p+cI$。任取 $P(\beta)=0$，$\beta(1-\beta)\ne0$；上式强迫 $c\ne0$，且
$$
 P(0)^2(1-\beta)^p
 =\frac{c}{N(N+a)}
      \{\beta(1-\beta)\}^{a+1}\beta^N P'(\beta).
$$
同一 $P(1-X)=-P(X)$ 给 $P'(1-\beta)=P'(\beta)$，比较反射根即 $(\beta/(1-\beta))^{p+N}=1$。$p+N=7k-2$。R1447、R1478 的原三次提升说明 $\beta,1-\beta$ 都是 $\mathbf F_{p^2}^\times$ 的立方（此处的 $P$ 是原反射 Jacobi，R1559 亦给全部 lift），故该比的阶也除 $(p^2-1)/3=4k(3k-1)$。$\gcd(7k-2,3k-1)=1$，而 $4(7k-2)-7(4k)=-8$，因此公共阶数界至多八。$N$ 个不同根的比值各异；$k\ge10$ 即矛盾。本范围 $k$ 偶且 $p>37$，余下仅 $k=8,p=47$，其 $\gcd(54,32)=2<N$。于是首个非零 $j_0$ 满足 $1\le j_0\le k-2$。

## 4. 真实 $C_\pm$ 插入和仍需的指定线

给 R1693/99 的任一真实输入，$E_\pm(t)$ 沿 R1732.(5)，包括 $b^{-2}$ 或 $1$、$C_\pm(1-t^3)$、$12d_T^{\,2p^2+2}\widehat{\mathcal A}(b)^2$ 和全部 $F/G$ 尺度。记 $s_{\rm bin}=p+3/2$，$\bar s_{\rm bin}=3/2$，并取
$$
 T_0(t)=\frac{\Lambda}{[\mu]}\frac t{L_0(t)},\quad
 J^0_\pm(z)=[t^h]E_\pm\{(1-z T_0)^{s_{\rm bin}}-1\}.
$$
$\bar T_0=\bar\Xi$ 于此窗。与 (7) 直接比较的准确公式为
$$
 J_\pm(z)=J^0_\pm(z)+
 p\,\bar s_{\rm bin}\bar\Lambda\mu^{-2}z
 [t^h]\bar E_\pm(1-z\bar\Xi)^{\bar s_{\rm bin}-1}
                       E_\eta/\bar L_0\pmod {p^2}.                             \tag{9}
$$
$h=3k<p-1$。这里 $E_\eta$ 的 $tc_0$ 给所有行同一个 $z$ 导数倍数，$z^3=3A_{1,\rm H}^6w$ 下仍为同一 $w$ 导数倍数；$j\ge1$ 的部分按 (8) 给，不能再视为同一个盘参数首位。确实若 $j_0$ 是首个 $c_j\ne0$ 的正指标，对任意固定剩余 $z\ne0$，(9) 的后者与共同导数在**任意允许选取的多项式测试 $E(t)=E(X)$ 的空间**上线性独立。读三余类时两核分别最先从 $X^{j_0+1}$ 和 $X^1$ 开始：$t/\bar L_0$ 的首项为单位乘 $t$，必须取 $(1-z\bar\Xi)^{1/2}$ 中的 $t^2$，其系数由 $\binom{1/2}2 z^2\ne0$；其它同余的首项不更早。于是 $E=X^{k-1},X^{k-j_0-1}$ 两试即给二阶三角阵。这里只是在所有次数不超 $k-1$ 的形式多项式测试上说明本次形状确有非标量分量；R1693.(5) 的物理像本身带约束，且两个实际分子的剩余都含 $X$，不能据这两个形式试项代替物理 $C_\pm$。

这个加强已能直接用于实际正 CM 列。R1693.(4),(8) 及 R1233/1687 的 $\bar\nu_+(\mathscr I g)=c\mathcal A$（$c\ne0$，全列以 $u_g$ 归一）给 $\bar C_+\propto B X P(B)^3$。$P(1)\ne0$，故该真输入的 $\bar E_+(t)$ 在 $X=0$ 精确一阶零。把 (9) 的 $tc_0$ 交给共同导数后，正高形状在这个物理输入上作为 $z^3$ 多项式的次数**准确** $k-1-j_0\ge1$。确实最低 $\bar E_+$、$t c_{j_0}X^{j_0}$、$\bar L_0^{-1}$ 及 $\bar\Xi$ 的最低项给出最高的 $z$ 次数 $3(k-1-j_0)$：必须在 $(1-z\bar\Xi)^{1/2}$ 取 $i=3(k-1-j_0)-1$，这一项单独给最高项，$2\le i<h$ 且 $\binom{1/2}i=\binom{h}i\bmod p$ 为单位。对同一输入的 $z\partial_z\bar J_+$ 用 $j=0$ 的同一计算得次数准确 $k-1$；两者不可能为常数倍的同一多项式。这是对整个真实正 CM 输入的断言，指定的 $z_0$ 仍须在两原行相同处评价。

对真正 whole 的首根，R1699.(17–20) 在整 $I$ 内的总合给
$$
 N(x)=-\bar K_\diamond\overline{\frac{\hat x_+ J^0_++\hat x_-J^0_-}{p}}
      +x_+G_{\star,+}+x_-G_{\star,-}
 -\bar K_\diamond\bar s_{\rm bin}\bar\Lambda\mu^{-2}z
 [t^h](x_+\bar E_++x_-\bar E_-)
              (1-z\bar\Xi)^{1/2}E_\eta/\bar L_0 .                              \tag{10}
$$
原输入满足共同首层零，则上述 $J^0$ 的整个和也整除 $p$，由 (9) 的整差保证。高层 $G_\star$ 含原有界及临界/高返回，未作为参考误差扣去。取 $(x_+,x_-)=(-D_-,D_+)$ 就给同一真实楔积；若两导数全零，分别用两个实际端检查。只有合并元素属于 whole 时先合并再除，等深第三端仍先用自身的真实 $C$ 逐 deck 计算。将 (10) 乘原 $-L_\circ$ 给 R1699.(18) 的同一 $L_{\hat y}/p$，再依原范数和局部有向对数取值。这里的 $C_\pm$ 并未换成自由插值。式 (1–10) 确定新的实际高系数、在真实正 CM 列上的准确非零次数和两指定读数的分量；没有证明 (10) 在给定共同根非零。

全文纸证。
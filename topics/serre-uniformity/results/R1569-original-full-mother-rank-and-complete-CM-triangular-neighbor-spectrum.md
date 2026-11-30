# R1569　完整母测试的秩、全部原矩的 CM 三角列与分母固定的邻居读数

2026-11-30；Astra-serre-24b8836b-20261126。**已证明全测试满秩、全部实际母矩的单位三角式及同一真实邻居有理函数的完整极集。** 指定原行的一般失配仍未证明，单极及各留数非零不代替指定函数值或总和非零。全文纸证。

沿用 R1565、R1568 的 $p=12g-1>37,\ k=2g,\ N=k-1,\ n=2k-1,\ m=(p-1)/2$；$Y=2B-1,\ V=Y^2,\ P(B)=YP_o(V),\ Y_0(B)=YJ(V)$。本篇区分全部次数 $\le N$ 的测试及 R1502 的 $2g-2$ 条指定行。前一空间向 $g$ 个母矩的映射满射。实际母矩全由一个下三角单位矩阵作用于 $g$ 个明确的 CM 系数。每个系数均在同一有向四元数邻居的唯一分解范围内；它们依赖的有理函数有准确的全部 $2g$ 个单极。原指定行的相容性仍须检验。

## 一、全测试映射满射及窄窗口

R1568 定义了底域线性映射 $d\mapsto\mathcal U_d(v)$，源为 $\deg d\le N$，靶为 $\deg\mathcal U\le g-1$。为证满射，令某个非零泛函杀全部像。可在代数闭域上证，因 $\mathcal L=\{\lambda:(1-\lambda)P_o(\lambda)=0\}$ 的 $g$ 个不同标记全部非零且 $\bar r_\lambda$ 单位。唯一 $\deg F\le g-1$ 可将该泛函写作 $\sum_{\mathcal L}\bar r_\lambda\lambda^{m+1}F(\lambda)\mathcal U_d(\lambda)$。按 R1568.(1) 在源标记上定义
$$
 w_F(B)=-\frac{2}{9\beta}\sum_i b_i\mu_i^2Y_tV_t^m F(V_t),\qquad \beta^3=-16,\quad \beta\in\mathbf F_p.
$$
这一步不对外部 $F$ 的系数取 Frobenius。R1568 的配边、反射及微分比对任意 $F$ 适用，所以 $\sum r_x w_F(x)d(x)=0$ 对全部 $\deg d\le N$ 成立。$\alpha=dB/[B(1-B)P(B)]$ 在无穷远有 $N$ 阶零，故 $\sum r_xd(x)=0$；$N+2$ 个不同标记上的这条超平面恰为 $\deg d\le N$ 的评价像，因评价单射且维数为 $N+1$。因此 $w_F$ 为常数。$B=0$ 的三个 $b_i$ 都为零，三靶在有限 SS 点，故常数为零。

将 $g_{\rm phys}(B)=-2H(B)$ 写成 $\mathfrak g(V)$；它在全部标记是单位。取唯一 $\deg D_o\le g-1$ 令 $D_o(\lambda)=\mathfrak g(\lambda)\lambda^m F(\lambda)$ 于 $\mathcal L$，并置 $D_0(B)=YD_o(V)$。同一第二类同源比例 $\mu^{p+1}g_t=2g_s$ 给 $U_i=\mu_i^{p+3}D_0(B_t)$ 的源标记值为 $2g_s\mu_i^2Y_tV_t^m F(V_t)$。$V_t=0$ 时两边均由 $Y_t$ 杀掉，不需额外插值。R1565 §2 证明的多项式性、各尖 $\le3N+2$ 的极界及三种角色分解，对任何这种奇 $D_0$ 都成立。因此 $\sum_i\zeta^iU_i$ 是 $b^2$ 乘次数 $\le N$ 多项式，并在一切 $B\ne0$ 的标记为零（用 $w_F=0$）。$N$ 个内部标记及 $B=1$ 迫它恒零。反射 $b\leftrightarrow s$ 交换两非平凡角色且 $Y_t$ 变号，故另一分量也零。剩余 $U_i$ 对 $i$ 无关，必等于 $bs\,Y L_o(V)$，$\deg L_o\le g-1$；这是 $bs$ 角色的极界与反射奇性。

若 $D_o\ne0$，则 $L_o\ne0$。R1565 的 Hasse 恒等式 $\mu^{p-1}x_tY_tP_o(V_t)=x_sY_sP_o(V_s)$ 连同 $x_t/\mu^4=(z-16)/(3\beta^2 z)$ 给
$$
 \frac{D_o(V_t)}{P_o(V_t)}
 =\frac{z-16}{3\beta^2 z}\frac{L_o(V_s)}{P_o(V_s)} .
$$
令 $d_0=\deg D_o-(g-1),\ l_0=\deg L_o-(g-1)$。$z=\infty$ 时 $V_t,V_s$ 分别有一、二阶极，右侧前因子为单位，故 $d_0=2l_0$。$z=0$ 时极阶交换，前因子有一阶极，故 $2d_0=1+l_0$。这迫 $3l_0=1$ 为**整数**等式，不可能。故 $D_o=0$ 及 $F=0$，全映射的秩恰为 $g$。

窄测试 $d_2,\ldots,d_{k-1}$ 的次数依次为 $k-1,\ldots,2$，且由 R1502 的零带，恰张成
$$
 [B^{k-1}](1-B)^n d=[B^k](1-B)^n d=0 .
$$
这两线性泛函独立：在 $B^{k-1},B^{k-2}$ 上的两阶子式为 $-n(n+1)/2$（按列顺序取行列式），是单位。故窄矩的秩在 $g-2$ 至 $g$ 之间，全测试满射不自动给其等于 $g$。还可辨认所丢的两个实际源。用 $A=B(1-B)P$ 的节点 Lagrange 插值；对 $h=k-1,k$ 取 $[t^h](1-t)^n A(t)/(t-x)$。减去 $x=0$ 的读数后，于非零节点恰为
$$
                -x^{-h}[(1-B)^aP(B)]_{\le h}(x).
$$
实因 $x\ne0$ 的几何展开只到 $h-1$，$x=0$ 给恰第 $h$ 项。节点常数不改变留数和。两项恰与 R1565 的 $u_1,u_2$ 齐次前缀列成同一张成空间（由 $P(1-B)=-P(B)$ 校准非零比例）；P2 自身仍须另保。

## 二、全 $g$ 个真实母矩的单位三角式

写 $c^2=-6912,\ T=q^{1/12},\ R=T^2,\ A(T)=\eta(\tau)^2$，$g_{2p-1}$ 是 R1554 的规范 CM 理想 theta。定义
$$
 y_h=\sum_{\lambda\in\mathcal L}\bar r_\lambda\lambda^{m+1+h}J(\lambda)^p,\quad
 C_i=[T^{pi}]\, A(T)g_{2p-1}(T^4),\quad
 L_h=E_6^{2h+1}/\eta^{24h+14},\qquad 0\le h<g .
$$
全部留数 $\bar r_\lambda$ 属于 $\mathbf F_p$：内部点在 $B$ 平面的留数为 $6/g_{\rm phys}(B)$，端点由 $P(0),P(1)$ 给；中央分歧不在 $\mathcal L$。又每个 $\lambda=Y^2,\ Y\in\mathbf F_{p^2}$，故 $\lambda^{m+1}=Y^{p+1}\in\mathbf F_p^\times$。在完整根集置换下取 Frobenius，得
$$
 y_h=\sum_{\mathcal L}\bar r_\lambda\lambda^{m+1+ph} J(\lambda)
     =-\tfrac12\operatorname{Res}_{B=\infty}\alpha Y^{p(2h+1)}Y_0(B).
$$
中央标记的零来自正幂；其余两个 $B$ 原像给因子 $2$。沿原尖 $B$ 有六阶极，$\alpha=6c^k\eta^{2(p+1)}dT/T,\ Y=2E_6/(c\eta^{12})$，又 $\eta^{4p}Y_0=c^{-n}g_{2p-1}(T^4)/n$。将 $B$ 平面留数除以局部六次指标后得
$$
 y_h=-\frac{c^{k-n}(2/c)^{p(2h+1)}}{2n}
  \sum_{r=0}^h [T^{-(12r+7)}]L_h\ C_{12r+7}.                    \tag{1}
$$
因 $L_h$ 的首槽为 $T^{-(12h+7)}$ 且系数一，此后按 $12$ 递增；其非负槽乘 $A g_{2p-1}$ 时无常项。负槽系数属有理整数，取 $p$ 次不变。故 (1) 是含外非零因子的可逆下三角矩阵，$12(g-1)+7=p-4<p$。首行简为 $y_0=c^{-k}C_7/n$，用 $c^p=-c$。R1568.(7) 的原行因此准确是 $E_j= -8\Lambda\sum_{h=0}^{g-1}\mathcal M_{jh}y_h/(27\beta^2)$，没有自由母矩。

## 三、每个 $pi$ 的唯一有向邻居及同一有理函数

写 $K=\mathbf Q(\zeta),\ \lambda_3=1-\zeta,\ \mathcal O=\mathbf Z[\zeta],\
D_0^{\rm CM}=\zeta-\zeta^2=c/48$，本节用 $i=12r+7<p$。R1556 的权一有限角色是 $\epsilon_2(c)\chi_{\lambda_3}(c)$，其中 $\epsilon_2$ 在 $\mu_3$ 上平凡，在 $1+2h$ 上为 $(-1)^{\mathrm{Tr}_{4/2}(\zeta h)}$；$\chi_{\lambda_3}$ 在模三分歧素元的两个非零剩余上取 $\pm1$。非单位处延零。两个 theta 都以全六个生成元除六，所以定义的 $C_i$ 等于
$$
 \frac1{36}\sum_{N\alpha'+4N\beta'=pi}
    \epsilon_2(\alpha')\chi_{\lambda_3}(\alpha'\beta')\,(\beta')^{2p-1}.
 \tag{2}
$$
此处 $4$ 来自母列的 $T^4$，与 R1556 中 $T^2$ 的四元数阶不同。

取 $\mathscr O'=\mathcal O+2\mathcal O\mathbf j,\ \mathbf j^2=-1,\
\mathbf j c=\bar c\mathbf j$，范数 $N(a+2b\mathbf j)=Na+4Nb$。单位恰六个 $\mathcal O$ 单位。该阶恰有 $6(p+1)$ 个范数 $p$ 元素。详细地，$a(q)=\sum_{z\in\mathcal O}q^{Nz}$ 是层三、角色 $\chi_{-3}$ 的二元 theta（R1556 §2）。故
$$
         a(q)^2=\{3E_2(q^3)-E_2(q)\}/2 .
$$
两边均层三权二平凡角色，常数一；群指数四使赋值界 $2\cdot4/12<1$，故比较常数足够。取 $p$ 槽得 $12(p+1)$。两个 Eisenstein 整数的范数和为奇数时，模二剩余中恰一个为零，因为 $\mathcal O/2=\mathbf F_4$ 非零元范数一。交换两元正好对半，第二元偶即所用阶。

在 $\mathscr O'/p$ 上取 $\mathbf F_{p^2}$ 为二维空间，$a$ 作乘法，$\mathbf j(u)=\nu u^p,\ \nu^{p+1}=-1$，给 $\mathscr O'/p=M_2(\mathbf F_p)$。范数即行列式。范数 $p$ 的 $t$ 为非零秩一，同像线恰等价右单位：若 $\operatorname{adj}(t)t'$ 模 $p$ 为零，$t^{-1}t'$ 落整阶且范数一。$p+1$ 条像线全被用到。选右单位代表 $t=a_t+2b_t\mathbf j$。每个范数 $pi$ 的元素模 $p$ 非零秩一（$i<p$），其像线唯一给 $t$，右因子 $c_1+2d_1\mathbf j=t^{-1}(\alpha'+2\beta'\mathbf j)$ 整且范数 $i$。反向乘法恰为
$$
          \alpha'=a_t c_1-4b_t\bar d_1,\qquad
          \beta'=a_t d_1+b_t\bar c_1 .
$$
$\beta'\ne0\bmod p$：否则惰性也迫 $\alpha'=0\bmod p$。因而 $(\beta')^{2p-1}=\bar\beta'^2/\beta'$ 模 $p$ 合法。$Na_t=p-4Nb_t\equiv3\bmod4$，$a_t$ 为二单位；$Na_t+4Nb_t=2\bmod3$ 使 $a_t,b_t$ 均为 $\lambda_3$ 单位。$Nc_1+4Nd_1=i\equiv7\bmod12$ 使 $c_1$ 为二单位，$c_1,d_1$ 恰一个被 $\lambda_3$ 整除。设 $\sigma(c_1,d_1)=+1$ 若 $\lambda_3\mid d_1$，否则 $-1$。在两类中分别代入乘法式得
$$
 \epsilon_2(\alpha')\chi_{\lambda_3}(\alpha'\beta')
 =\epsilon_2(a_t)\chi_{\lambda_3}(a_tb_t)\,\epsilon_2(c_1)\sigma(c_1,d_1).
$$
特别这次模四的 $4b_t\bar d_1$ 真为零。下式用 $s=b_t/a_t$，$s\bar s=-1/4$；$s$ 不是前面 Fermat 坐标。

若 $d_1=0$，(2) 中角因子为 $\bar b_t^2 c_1^2/(b_t\bar c_1)$，其与 $\epsilon_2(a_t)\chi_{\lambda_3}(a_tb_t)$ 的邻居和为零。可将全部右单位代表的内和换成所有 $t$ 的 $1/6$；轴 $d_1=0$ 在相应单位重标下不变。对合 $a_t\mapsto\bar a_t$ 保其余因子但使 $\epsilon_2$ 反号，因 $\epsilon_2(Na_t)=-1$ 和 $\chi_{\lambda_3}(\bar a_t)=\chi_{\lambda_3}(a_t)$。因此整个轴消去。

对 $d_1\ne0$，置 $x=s\bar c_1/d_1,\ L=Nc_1/(4Nd_1)$；$c_1,d_1$ 的非零范数均 $<p$。角因子成为
$$
 \frac{\bar a_t^2}{a_t}\frac{\bar d_1^2}{d_1}
 \frac{(1-L/x)^2}{1+x},\qquad
 \frac{(1-L/x)^2}{1+x}
 =\frac{L^2}{x^2}-\frac{L(L+2)}x+\frac{(1+L)^2}{1+x}.
$$
独立作 $c_1,d_1$ 的六单位轨道，$\epsilon_2(e)=e^3$ 于 $e\in\mu_6$。对 $c_1$ 的第一、二项均消；余项用
$\sum_{e\in\mu_6} e^3/(1+xe)=-6x^3/(1-x^6)$。$d_1$ 的六单位给六倍（外 $\bar d_1^2/d_1$ 和 $x^3$ 相位抵消）。$1+L=i/(4Nd_1)$，故 (2) 化为
$$
 C_i=-\frac{i^2}{16}
 \sum_{\substack{[c_1],[d_1],\ d_1\ne0\\Nc_1+4Nd_1=i}}
 \frac{\epsilon_2(c_1)\sigma(c_1,d_1)}{\bar c_1^3}
 \Phi\!\left((d_1/\bar c_1)^6\right),\qquad
 \Phi(u)=\sum_{[t]}\frac{\epsilon_2(a_t)\chi_{\lambda_3}(a_tb_t)
             (Na_t)^2 b_t^3/a_t^6}{u-(b_t/a_t)^6}.                \tag{3}
$$
此处 $[c_1],[d_1]$ 是分别按六单位，$[t]$ 是前述邻居。若 $x^6=1$，某单位旋转即使 $\beta'=0\bmod p$，与上面秩一及 $i<p$ 矛盾；也可取范数得 $i=0\bmod p$。故所有取值都有定义。

式 (3) 中每条邻居的项对 $t$ 的右单位不变。亦对左单位不变（$a_t,b_t$ 同乘 $e$，$\epsilon_2(e)$ 与余权 $e^{-3}$ 抵消）。因此右单位取代表的和可用左单位代表。左单位按核线分，$s=b_t/a_t$ 由核线唯一决定，因为核的非零元素 $u_0$ 满足 $u_0^{p-1}=-1/(2s\nu)$；计数给 $s$ 遍历 $s^{p+1}=-1/4$ 的全部 $p+1$ 个元素。右单位将 $s$ 乘三次单位且不改权，$b_t\mapsto-b_t$ 给 $-s$，两处符号 $\chi_{\lambda_3}(a_tb_t)$ 与 $b_t^3$ 抵消。因此每个 $s^6$ 的六个权相同且单位，确有 $2g$ 个简单极，准确极点多项式为 $u^{2g}+1/4$。令 $\Phi=N_\Phi/(u^{2g}+1/4)$，则 $\deg N_\Phi<2g$ 且两多项式互素。另 $\Phi(0)=0$：分子权除以 $s^6$ 后角部分为 $(Na_t)^2/b_t^3$，再次由 $a_t\mapsto\bar a_t$ 反号。把 $a_t,b_t$ 同时共轭表明对系数的 Frobenius 有 $\Phi^{(p)}=-\Phi$，即 $\Phi/D_0^{\rm CM}$ 在 $\mathbf F_p(u)$。这仍不给任一非极处的函数值自动非零。

在 $i=7$，去掉 $d_1=0$ 后只有 $Nc_1=3,\ Nd_1=1$ 的一个轨道。取 $c_1=-D_0^{\rm CM},d_1=1$，则 $\bar c_1=D_0^{\rm CM}$，$\epsilon_2(c_1)=+1$（因 $-D_0^{\rm CM}=1+2\zeta^2\bmod4$），$\sigma=-1$。故首个指定母矩完全为
$$
 C_7=-\frac{49}{48D_0^{\rm CM}}\,\Phi(-1/27),\qquad
 y_0=\frac{c^{-k}}{n}C_7 .
 \tag{4}
$$
特别 (4) 是用于 (1) 的一个真实取值。即使 $\Phi$ 的全部极都恰一阶，(4) 本身仍可能为零。将 (1)、(3) 代入 R1568 的全部 $E_j$ 用同一个 $\Phi$ 和同一个 $\Lambda$；各行的标记、有限权和 $B=1$ 的端点均已计入，未把某个独立邻居的单位移作指定和的单位。

**来源。** R1502、R1551–56、R1562、R1565、R1568。权一角色与高 CM theta 的轨道约定取自 R1554/56；本篇 $4Nd_1$ 范数、三次下降的完全秩、全部 $7\bmod12$ 母矩及 (3) 的准确极集由上文给出。全文纸证。

**根复核。** root 核全部节点评价超平面、反射后三种角色和两个无穷阶给出的整数矛盾；回读 R1556 的两个实际有限角色及六生成元规范，再逐项核本篇层三权二范数计数、全部像/核线、$i<p$ 唯一整分解、两组六单位求和、$-i^2/16$、全部 $2g$ 个真极、$\Phi(0)=0$、系数 Frobenius 及 $C_7$ 的准确常数。原尖六次指标、母 $B=1$ 端与所有 $g$ 个三角槽均保留；未据此断言原矩非零或窄矩不相容。

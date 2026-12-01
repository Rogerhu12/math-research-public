# R1755　原两层 Gauss 迹的参数比较、反向同源首位的全域相对 Cartier 与两端整参考

2026-12-01，Astra-serre-24b8836b-20261126。沿 R1730、1732、1739、1741、1744、1747、1753 的全部满六回程。设 $p=6k-1\equiv11\bmod12,\ p>37,\ q=p+1,\ a=2k,\ h=3k,\ N=k-1$。原源、靶分别用自己的 Fermat 短式 $b^3+t^3=1$，靶 CM 取 $b(0)=1$。$\Xi(t)=tG(t^3)/F(t^3)$，$c=-d_t/(d_sK^2)$，$\mu=\rho^4,\ \rho^{12}=\rho^{p+1}=1$；$[\mu]$ 为其 Teichmüller 提升。$R,P,P_0=P(0)$ 是 R1744/47 的同一个 Jacobi 规范，$R(0)=0$、$\deg R\le N$、$P(1-X)=-P(X)$。本篇的取槽 $\mathcal E(\sum a_it^i)=\sum a_{pi}W^i$ 保持所有外系数。主式为
$$
 [\mu]^{-1}\tau_2(W)=
 \Xi\!\left(W\left[1-\frac p3
      \left(e_{\rm tr}+\frac{R(W^3)}{P_0^2P(W^3)}\right)\right]\right)
                       \pmod {p^2,W^{h+5}} .                         \tag{1}
$$
$e_{\rm tr}=\overline{(C_{\rm tr}-1)/p}$ 是 R1730.(6) 的原有理盘首位。$\tau_2$ 取 R1753.(7) 的真实循环 $p^2$ 核的整参数。本式给出其所需至 $W^{h+4}$ 的全部系数，下面的证明同样允许取任何较小的实际窗口。第二层中此前以两个整块给出的比值，现在由第一层已核的全局 $R/P$ 和 $C_{\rm tr}$ 唯一决定。

## 一、从全循环核到同一水平比的 $p$ 倍槽

记 $Q=pq,\ M_0=Q+1,\ \ell=cz$；沿 R1753 令 $E_0=tG_{<pa}(t^3)/B_2(t^3),\ E_1=pF(t^3)/B_2(t^3)$。低窗 $\mathcal E K_\ell=A_2-\ell C_2\bmod p^2,\ \tau_2=c C_2/A_2$。由该篇 (2–4)，在次数 $<Q-q$，$E_0/t,\ E_1/t$ 的约化都仅含 $t^p$ 的幂；后者的 $t^{-1}$ 槽本来被 $p$ 整除。二者同时乘 $1-pE_0^{[1]}$ 后作相对取槽，正给 $A_2,C_2$。若 $U,V$ 约化均只含 $t^p$，在这种有限窗将各自写为 $(\mathcal EU)(t^p)+pU_1$ 等，$\mathcal EU_1=0$；展开乘法，两个一次项取槽后为零。因而 $\mathcal E(UV)=(\mathcal EU)(\mathcal EV)\bmod p^2$，对常项单位的逆亦同。整体窗口留出一个系数容纳上述可能的 $t^{-1}$。实际 $p(h+4)+2<Q-q$，也在 $t^{3pa}$ 前，故两个公共单位都可消去，$G_{<pa}$ 可用真 $G$。得到实际整系数
$$
 \frac{\tau_2(W)}c=\mathcal E\!\left(\frac{pF(t^3)}{tG(t^3)}\right)(W)
                         \pmod {p^2,W^{h+5}} .                         \tag{2}
$$
特别 $W^{3j+1}$ 槽除 $c$ 为 $p[X^{pj+a}]F/G$；其它余类为零。真 Wronskian 给它的另一整表示
$$
          -\frac1{3j+1}[X^{pj+a}](1-X)^{-2/3}/G^2 .
$$
这里 $3j+1\le h+4<p$。即使 $[X^{pj+a}]F/G$ 本身有 $p$ 分母，(2) 及后一式的整数含义相同。

现在将这个高槽搬回物理商。R1730.(1) 在原连通节点的水平矩阵给
$$
                     \Xi(s_\psi(t))=\frac{pc}{\Xi(t)} .                \tag{3}
$$
为证明它在所用环带上属于哪条实际分支，取 R1739.(1–2) 的真实积方程 $(t-[\mu]s^p)(s-[\mu]t^p)+pV(s,t)=0$，$V$ 整且原点常项单位。置 $s=t^p b_*,\ P_*=p/t^q$。方程成为
$$
 (1-[\mu]t^{p^2-1}b_*^p)(b_*-[\mu])+P_*V(t^pb_*,t)=0 .
$$
在独立变量 $t,P_*$ 的整形式环中，$P_*=0,b_*=[\mu]$ 处的 $b_*$ 导数为单位，故有唯一 $b_*=[\mu]+P_*\,\mathfrak o[[t,P_*]]$。这就是反图支；其首位 $s_\psi=[\mu]t^p+p\eta(t)\bmod p^2$ 取 R1741.(2–3) 同一规范，且第 $j$ 项带 $p^j$ 时最低 $t$ 次数为 $p-qj$。在 $1/(pq)<v_p(t)<1/q$，$P_*$ 严格小、$v_p(s_\psi)=p\,v_p(t)>1/q$；$G(t^3)$ 的单位性由 R1753 §1 的 Newton 界，$\Xi(s_\psi)$ 的 Taylor 亦收敛。此支上的真同源给 (3)，没有把反图约化形式直接代入特征零周期。

还须能在 (3) 两侧逐个比较整低槽。由前两篇的系数赋值界，$[x^n]\Xi(x)$ 的亏至多 $\lfloor(n-1)/q\rfloor$：在 $v_p(x)=1/q$ 的 Gauss 范数上 $F(x^3)$ 各项赋值非负、常项一，幂级数逆逐系数亦满足此线性界，$G(x^3)$ 同界。将 $s_\psi=t^pb_*$ 代入 $x^n$，含 $P_*^j$ 的项最低次数为 $pn-qj$。任何模 $p^2$ 还能贡献的项须 $j\le1+\lfloor(n-1)/q\rfloor$，故其次数至少 $(p-1)n-q+1$。当 $n\ge q$ 时已严格超过 $p(h+4)$。更一般固定 $t$ 槽，随 $n$ 增大所需的 $j$ 趋向无穷，且 $j-\lfloor(n-1)/q\rfloor$ 亦趋向无穷，逐系数和确收敛。在 $n<q$ 一切系数整，只有 $j=0,1$ 两项。现在对 (3) 作 $\mathcal E$，结合 (2)，有
$$
   \tau_2(W)=[\mu]\Xi(W)+p\,\bar\Xi'(\mu W)\,\mathcal E\eta(W)
                  \pmod {p^2,W^{h+5}}.                               \tag{4}
$$
用了 $\Xi([\mu]W)=[\mu]\Xi(W)$，$\Xi'$ 为关于整个参数的导数，绝非 $X=t^3$ 导数。式 (4) 的 $\mathcal E\eta$ 需实际首位在全部 $p$ 倍指数，R1741 的低窗 $[t^{p+3j}]\eta$ 本身未覆盖这些槽。

## 二、五类点上的相对 Cartier

写 $X=W^3$。全域结果是
$$
 \frac{\mathcal E\eta(W)}W=e(X)
 =c_0-\frac{\mu R(X)}{3P_0^2P(X)},\qquad c_0=[t^p]\eta.             \tag{5}
$$
取 R1741.(3) 中的物理 $h_t=\bar H_t$ 及 $h_s$。在普通开集，R1739 §1 的靶上连接子群给一个实际整反向商图，$\eta=(s_\psi(t)-[\mu]t^p)/p\bmod p$ 是该图上两个基函数之差。它在非尖普通点正则，表面出现的 $h_s'$ 之零不会产生额外极。先在 $t,b$ 均为单位且 $h'_s\ne0$ 的稠密开集用 R1741.(3)。在 $b\mapsto\zeta b,\ \zeta^3=1$ 下，$H_t$ 乘 $\zeta$，$\mathcal H_{p^2,t}$ 及 $v_{2,t}$ 不动（同短式的 $L$ 带 $\zeta$，权 $p^2-1$ 迫其次数为三的倍数），Eisenstein 整差与 $H_t$ 同角色。$H_s([\mu]t^p)$ 中的底立方根由源 $b_s$ 的真标记决定，即在靶穿孔框约化为 $b^p$、其立方为 $1-t^{3p}$ 的唯一提升；故和 $H_t^p$ 都准确乘 $\zeta^p$，除 $p$ 后亦同。$h'_s(\mu t^p)$ 同乘 $\zeta^p$。如此 $\eta$ 在函数域内下降至 $k(t)$。另一方面 $t\mapsto\zeta t$ 时 $\eta$ 乘 $\zeta^p$，可由同一短式的 $H_i$ 角色或节点带原回程的图读出。于是 $\mathcal E\eta/W$ 是 $W^3$ 的有理函数。确切地 $\mathcal E\eta(W)dW/W$ 为 $\eta(t)dt/t$ 的相对 Cartier；在 $t=0$ 展开逐项即可核。于几何单极 $t_i$ 它把 $r_i\,dt/(t-t_i)$ 送到 $r_i\,dW/(W-t_i^p)$，外部 $r_i$ 保持原值。

内部 SS 指 $t_i^3=\beta,\ P(\beta)=0$。R1516 与 R1741.(3) 在该处给 $v_{2,t}=-1$，$h'_s(\mu t_i^p)\ne0$，故唯一本性简单极来自 $\rho^{-2}v_{2,t}/h_t$。由反图的 $h_s([\mu]t^p)=\rho^{p-1}h_t(t)^p\bmod p$，先落到 Frobenius 扭再求导，$h'_s(\mu t_i^p)=\mu^{-1}\rho^{p-1}h'_t(t_i)^p$。因此
$$
       r_i=\operatorname{Res}_{t_i}\eta\,dt/t
              =-\frac{\mu}{t_i h'_t(t_i)^{p+1}} .
$$
这里已用 $\rho^{p+1}=1$。同一 $\beta$ 的三个 $t_i$ 相差 $\zeta$，$h'_t(t_i)^{p+1}$ 不变。三个共轭分式之和为 $-3\mu\,t_i^{2p-1}/(h'_t(t_i)^{p+1}(X-\beta^p))$。$t_i^{2p-1}=\beta^{2a-1}$，$D_th_t=b_i^2 h'_t(t_i)=\pm3K_\beta$，$K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$；两个短式号对 $p+1$ 次幂相同。故 $e$ 在 $\beta^p$ 的留数为
$$
 r_\beta=-\frac{\mu\,\beta^{2a-1}(1-\beta)^{2a}}{3K_\beta^2}.        \tag{6}
$$
三个 $b_i$ 在下降至 $t$ 后只取其中一个，未另作三倍迹。

在 $t=0$ 的三个原 CM，R1741.(3) 及 R1739 节点给 $\eta=O(t^{-1})$，角色 $\eta(\zeta t)=\zeta^p\eta(t)$ 迫其无常项。故 $\eta\,dt/t$ 至多二阶极且留数零，相对 Cartier 在零点正则。三个 $b=0$ 端点须改用 $b$ 坐标。反图在这张正则框使源 $b_s=b^p+p\eta_b$，与节点两图因子计算相同，$\eta_b$ 在该点至多一阶极（分母为 $b-b^{p^2}$ 乘单位）。若 $t(0)=\epsilon\in\mu_3$，在模 $p^2$ 的穿孔框用 $t=\epsilon(1-b^3)^{1/3}$。$t_s-[\mu]t^p$ 除 $p$ 后是
$$
 [\mu]\epsilon^p\,
 \frac{(1-b^{3p})^{1/3}-(1-b^3)^{p/3}}p
       + O(b^{2p-1}) .
$$
前项在 $b=0$ 正则且零，两立方根均取常项一，分子的 mod $p$ 逐项为零；误差界来自对 $b_s$ 求导的 $b^{2p}$ 因子。于是 $\eta$ 在此三点正则，沿此驯三分歧商下降也无极。

最后三个尖是 $t$ 的全部无穷点，各一阶极。R1486 的射影满六至 Fermat 为 étale 四盖。逐尖取宽六实际 Tate 参数 $R$，原 $t$ 是 $u/R+O(1)$，$u$ 单位，这是该 étale 盖上拉回一阶极；靶上也有自己的相同展开。实际反向连接商把 $R$ 送至 $\zeta_6^j R^p$，因为乘法 Tate 核 $\mu_p$ 的商取 $q_{\rm Tate}^p$，同一 tame 基搬运只改六次根相位。源 $s_\psi$ 与 $[\mu]t^p$ 因此都至多 $p$ 阶极。它们的系数差在此穿孔环可被 $p$ 整除，逐系数除后仍至多 $p$ 阶。故 $\eta\,dt/t$ 在 $\infty$ 至多 $p+1$ 阶；相对 Cartier 至多二阶（局部坐标中 $u^{-p-1}du$ 回到 $u^{-2}du$）。所以 $\mathcal E\eta(W)/W$ 在无穷有界，五类点已经穷尽，未漏高次多项式补。

用 R1747.(2) 的真实节点值 $R(\beta^p)=P_0^2(1-\beta)/((\beta(1-\beta))^aK_\beta)$，并以 $1/P'(\beta^p)=(\beta(1-\beta))^p/K_\beta$ 代入，可见 $-\mu R/(3P_0^2P)$ 在各点的留数恰为 (6)，因为 $p-a=2a-1$。两个有理函数之差已在整条射影线上正则，故是常数；$R(0)=0$ 及 $\mathcal E\eta/W$ 的常项给 (5)。特别对 $1\le j\le k-1$，
$$
 [t^{p(3j+1)}]\eta
    =-\frac{\bar c\bar B_0^2}{\mu P_0^2}\,[t^{p+3j}]\eta .
$$
这由 R1747.(1) 得到。至少一个 $j\le k-2$ 的右端非零是 R1741 已付的 Pearson 结论；两带是同一全局 $R/P$ 的确定倍数。

## 三、共同常数与原两端的整转置

写 $B_0=[\bar B_0](1+p b_1)$、$K=[\bar K](1+p\kappa_1)\bmod p^2$。R1730.(5–6) 的完整 $K^q$ 及 $L_0(0)$ 给
$$
 \bar\kappa_1=\bar b_1+(U+3V_1)/\bar B_0,\qquad
 L_0(0)= B_0^{-1}(1-pU/B_0)\pmod {p^2}.
$$
这里 $[\bar K]^q=-[\bar B_0]$，$q\equiv1\bmod p$，而 $c[\bar B_0]/[\mu]\equiv1-2p\kappa_1\bmod p^2$ 由于 $-d_t/d_s$ 为实际 Teichmüller 符号。代 R1741.(7) 在 $t^1$ 的整系数得到
$$
 c_0=\frac{\mu^2}{\bar c}\overline{\frac{c/[\mu]-L_0(0)}p}
   =-\mu\left(\bar b_1+\frac{U+6V_1}{\bar B_0}\right)
   =-\frac{\mu e_{\rm tr}}3 .                                       \tag{7}
$$
$\bar c\bar B_0=\mu$。这是 R1730 的原三元轨 Norm 的首位，含 $K$ 和实际 $V_1$，消除了无穷处留下的常数。将 (5),(7) 代 (4) 即 (1)，$\Xi'([\mu]W)=\Xi'(W)$；各短窗只含整数位。

为给 (1) 在指定输入上的实际作用，取 R1732.(5) 的两条整 $E_\pm$ 与 $s_0=p+3/2$，包括 $C_\pm(1-W^3)$、$12d_T^{\,2p^2+2}$、两 deck 的 $b^{-2}$ 或一、同一个 $F^{p+1}$ 及两层 Hasse 分母。定义真正的第二层参考
$$
 J_\pm^{(2)}(z)=[W^h]E_\pm(W)
       \{(1-z\tau_2(W)/[\mu])^{s_0}-1\}.
$$
$J_\pm$ 仍为原完整 $\Xi$ 的整列。设 $\mathcal K(z,W)=(1-z\bar\Xi(W))^{3/2}-1$。一次 Taylor 及 $W$ 上系数分部给
$$
 \overline{\frac{J_\pm-J_\pm^{(2)}}p}
 =-\mu^{-1}[W^h](h-W\partial_W)(\bar E_\pm e(W^3))\,\mathcal K(z,W).
                                                                        \tag{8}
$$
确有 $\tau_2/[\mu]=\Xi+p W\bar\Xi' e/\mu$。线性展开给 $(3/2)z[W^h]\bar E_\pm W\bar\Xi' e(1-z\bar\Xi)^{1/2}/\mu$，而 $\partial_W\mathcal K=-(3/2)z\bar\Xi'(1-z\bar\Xi)^{1/2}$。取 $W^h$ 后精确得到负号和 $h-W\partial_W$。其中常数 $e_{\rm tr}$ 虽来自同一真有理源盘，却先作用在积分变量 $W$；不能直接在外部 $z$ 把整算子当成一个数字。

因此对 R1699/1732 的真 whole 合并 $x$ 在共同首根处，准确有
$$
 N_y(x)=
 -\bar K_\diamond\overline{\frac{\sum \hat x_\pm J_\pm^{(2)}}p}
 +\sum x_\pm G_{\star,\pm}
 +\bar K_\diamond\mu^{-1}[W^h](h-W\partial_W)
       \Big((\sum x_\pm\bar E_\pm)e(W^3)\Big)\mathcal K(z,W).          \tag{9}
$$
(8) 保证新参考的整合并在原 $I$ 内可除 $p$；先作相同的实际整合并，等深或相差一层的第三输入沿其自身 $C$ 逐 deck、同标记搬运。选原有理 $z^3\bmod p=3A_1^6w_0$；$G_\star$ 含同一临界及上尾，外部 $\delta D$ 仍须对全格取同一素域数字。两导可用时取 $x=(-D_-,D_+)$，两导皆零则逐真可达输入。R1747 以同一个 $R/P$ 描述的是第一层越 $p$ 系数；(3–9) 给第二层整参考的全域高指数倍槽、含真实共轭的各 SS 权和原 $e_{\rm tr}$ 的绝对校准。尚未证明 (9) 在指定根上离开共同导数线。

全文纸证。
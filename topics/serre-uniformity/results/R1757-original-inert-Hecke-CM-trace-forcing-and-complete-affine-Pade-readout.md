# R1757　惰性 CM Hecke 整迹的外圈系数、全节点强迫与指定 Padé 偏置

2026-12-01，Astra-serre-24b8836b-20261126。沿 R1687、1693、1730、1753 的同一满六级标记、物理短式及好 Hecke 归一。令 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ m=3k-1,\ q=p+1,\ \mathsf K=2p^2+2$。靶参数为 $t$，$X=t^3,\ B=1-X=b^3$。在末节 $X$ 是 R1589 原 Jacobi 测试的自变量，即已作上述反射。$P$ 首一、$P(1-X)=-P(X)$，$P_0=P(0)$；$\widehat P$ 是 R1693 的字面 Hasse 提升。原 CM 高权形式在特征零的 $T_p=0$ 给出 $k$ 个外圈系数，它们在模 $p^2$ 已由真实低度 $C_{\mathsf K}$ 决定。§5–6再用向下的整迹消去未知的低 $p^2$ 提升，给出节点之外的实际正端 $C_{\mathsf K}(1)/p$ 和特征零参考的精确第三位单位。(4) 的外行强迫第一个 $p$ 位在全部 $k$ 个节点的值，连同标记 $B=0$ 的不同尺度。对原仿射 $r$，这些值给出原 P3 的母列、唯一候选比例和两个尾系数；仍须检验列的其它系数、P2 和原 whole 的公共根条件。

## 一、实际整迹在外圈的 $k$ 个系数

沿 R1727/30 写 $f=F(X),\ g=tG(X),\ \Xi=g/f,\ A=F_{<a},\ B_{\rm per}=p(F-A)/X^a,\ B_0=B_{\rm per}(0)\in W^\times$。$d\Xi=(1-X)^{-2/3}dt/f^2$。$F_{\mathsf K}$ 是 R1687 的归一 CM 高权形式。其新向量在惰性 $p$ 有 $a_p=0$，来自惰性 Euler 因子只含偶次项。旧向量由真 $2$-级平移、伸缩和原有限级回程得到。$p\nmid6$，这些 tame 平移和伸缩在 $p$ 处分量为单位，与球面 $T_p$ 对易，故在同一满六图的原三个旧向量及它们的组合上特征零 $T_p$ 全消。以 R1730.(1) 的实际水平标度代逐条同源的 Hodge 乘子 $\lambda_C=K_{\rm hor} g(t_C)/f_s$；源的 Hodge 常数在 $p+1$ 条同源间公共。若用短微分写形式，统一再乘 $d_T^{\mathsf K}$ 得靶 germ $\Phi=F_{\mathsf K}/e^{\mathsf K}$（$e=\eta^2$）；这个常数没有吸收到依核变化的权内。于同一 CM 管，
$$
       \sum_{f(t_C)=zg(t_C)} g(t_C)^{\mathsf K}\Phi(t_C)=0.        \tag{1}
$$
$p^{-1}$ 的 Hecke 归一已在特征零乘回。真商靶及各自回程由 R1730 确认；先对一般源写 (1)，再在原解析盘延拓。亦可在 (1) 中取模三次数 $1$ 的部分 $\Phi_1=t\mathscr P(X)$：令 $t\mapsto\zeta t,\ \zeta^3=1$，同时 $z\mapsto z/\zeta$，在整盘恒等的迹上作此投影。$\mathscr P\in W[[X]]$，R1693.(7–8) 在此规范准确给
$$
 \mathscr P(X)\equiv (X(1-X))^{2a-1}
      \widehat P(1-X)^{\,2p-1}\,C_{\mathsf K}(1-X)\pmod {p^2},
 \qquad \deg C_{\mathsf K}\le m .                                  \tag{2}
$$
这是 $a_1=1$ 的 CM 参考；物理 $g$ 端还要恢复 $u_g$。

在包围原 $q$ 根的外边缘取 $\operatorname{Res}\Phi_1g^{\mathsf K}d\log(f-zg)$ 的 Laurent 系数；在这里 $X^aB_{\rm per}/p$ 是 $f$ 的主项，$\lVert\Xi\rVert<1$。对 $n>0$，$[z^n]$ 给 $-\operatorname{Res}\Phi_1g^{\mathsf K}\Xi^{n-1}d\Xi$；这是对 $d\log(1-z\Xi)$ 直接求导，没有 $1/n$。例如可取 $v_p(t)=1/(3q)$，原 $q$ 根在内、$B_{\rm per}$ 可逆，R1727/30 的加权估计给这些边缘条件。置 $n=2p+3r,\ 1\le r\le k$，展开 $f^{-n-1}$，消去特征零公共的 $-p^{n+1}$，有
$$
 \sum_{j\ge0}(-p)^j {n+j\choose j}[X^{pr+a-1+aj}]
 (1-X)^{-2/3}G^{\mathsf K+n-1}
           \frac{A^j\mathscr P}{B_{\rm per}^{n+1+j}}=0.           \tag{3}
$$
次数来自 $q(n+1+j)-\mathsf K-n-1=3(pr+a-1+aj)$。为估各系数，另取 $v_p(X)=1/(pa)$ 的 Gauss 范数。这里 $G$ 的范数至多一（第二层首次负赋值在 $pa$）；$B_{\rm per}/B_0-1$ 的范数严格小于一：$F$ 的第一次亏一已由外 $p$ 补回，第二次亏一须过第三层首界 $(p^3+1)/3$；其后每加一次亏一至少过下个奇数层的同类界。此为 R1753 §1 对各整块的估计，减去 $a$ 仍足付所有亏额。$(1-X)^{-2/3},A,\mathscr P$ 均整。因此 (3) 第 $j$ 项的赋值至少
$$
 j-\left\lfloor (pr+a-1+aj)/(pa)\right\rfloor .
$$
对 $r\le k=a/2,\ j\ge2$ 至少二，且趋于无穷。此较宽圆只用于估系数，没有加入第二层的其它根。$j=0,1$ 所用系数亦整。故 (2) 的未知 $p^2$ 项整段消失。记
$$
 H_r=(1-X)^{2a-1-2/3}\widehat P(1-X)^{2p-1}
                      G^{\mathsf K+n-1}/B_{\rm per}^{\,n+1},
$$
则真整线性行是
$$
 {\cal L}_r(C)=[X^{pr-a}] H_r C(1-X)
       -p(n+1)[X^{pr}] H_r (A/B_{\rm per}) C(1-X),\qquad
            {\cal L}_r(C_{\mathsf K})=0\bmod p^2 .                 \tag{4}
$$
第二项是原边界。两项全用相同的 R1693 字面 $\widehat P$。

## 二、模 $p$ 的整块与全节点的秩

R1753.(2) 给 $B_{\rm per}/G\bmod p=B_0P_s(X^p)/H_0(X^p)$，在 $X^{pa-a}$ 前成立；$H_0/P_s\equiv F/G\bmod X^a$。本篇 (4) 的 $pr-a$ 严在此界内，所需 $T=X^p$ 的次数 $<a$。同窗 $G^{\mathsf K-2}=G^{2p^2}\equiv1$；$2a-2/3=2p/3$，所以把 $(1-X)^{2a-1-2/3}$ 的约化写作 $(1-X)^{-1}(1-X^p)^{2/3}$；$P(1-X)^{2p-1}$ 按同一 Frobenius 分一次。于是
$$
 \overline{{\cal L}}_r(C)=\bar B_0^{-n-1}[X^{pr-a}]
 V_r(X^p)\,\frac{\bar C(1-X)}{\mathscr A(X)},\qquad
 V_r(T)=(1-T)^{2/3} P(1-T)^2(F(T)/G(T))^{3r+1},\quad
 \mathscr A=(1-X)P(1-X).                                          \tag{5}
$$
由 $n+1=2p+3r+1$，余下的 $2p$ 次在所需 $T$ 短窗中作用为常一。$V_r(0)=P(1)^2$ 是单位。

$\Sigma$ 为 $\mathscr A$ 的 $k$ 个单根，即所有内点及 $\beta=1$；不含 $0$。$\bar C(1-X)/\mathscr A$ 的多项式部次数至多 $m-k=a-1$。抽取的非负单项系数标号恰为 $ph+p-a,\ 0\le h\le r-1$，最低 $p-a=2a-1>a-1$；故由部分分式，该普通槽为
$$
 -\sum_{\beta\in\Sigma}\frac{\bar C(1-\beta)\,\beta^{\,a-p-1}
                                     (\beta^{-p})^h}{\mathscr A'(\beta)} .
$$
(5) 的各行是这列矩乘一个下三角矩阵，主对角 $\bar B_0^{-n-1}V_r(0)$。$\beta^{-p}$ 两两不同，故 $k$ 行在节点值上同构；在全 $\deg C\le m$ 上，核确为 $BP(B)$ 的倍数。这一步没有舍弃反射后的端点。记上述完整矩阵为 $M_{r,\beta}$，即用 (5) 和此分式定义，包含共同负号。

## 三、第一 $p$ 位的物理校准

令 R1672 对实际 $g$ 端的 $S(\iota g)=u_TA_b$，$A_b=bP(b^3)$，故 $T=u_T T_A$。实际 $a_1(\Theta_g)=u_g$；置 $\alpha=12\bar d_T^{\mathsf K}u_T/\bar u_g$，任选整提升 $\widetilde\alpha$，取次数 $m$ 的特定整参考 $C^\circ(B)=\widetilde\alpha B(1-B)\widehat P(B)^3$。由 R1693 正整列公式及上述 $S$，$\bar C^\circ=\bar C_{\mathsf K}$。以 $\widehat P$ 的整根标内点、$1$ 标原端点，设 $E_\beta=[(C_{\mathsf K}-C^\circ)/(p\widetilde\alpha)](1-\beta)\bmod p$（最后的多项式先整除，再可直接约根）。现在不用实际 $C_{\mathsf K}$ 的未知首 $p$ 槽便可求
$$
 \sum_{\beta}M_{r,\beta} E_\beta
      =-\alpha^{-1}\overline{{\cal L}_r(C^\circ)/p}
                         \qquad(1\le r\le k).                       \tag{6}
$$
这里 $\mathcal L_r(C^\circ)$ 可除 $p$ 由 (5) 自得。变 $\widetilde\alpha$ 只添 (5) 的核元。式 (6) 右方必须在 (4) 的整式中先除 $p$。

用 R1693 的准确短式
$\nu_g=(u_g/(12d_T^{\mathsf K}))\, b C_{\mathsf K}(B)/(BX\widehat P(B)^2)$
及 R1673 的实际二阶主部 $a_{-2,s}=-2(1-s^3)u_TT_A(s^3)$。在内点 $s^3=1-\beta$，乘回 $BX\widehat P^2/b$ 的二阶首系数，$\widehat P(b^3)$ 的线性项为 $3s^2P'(s^3)$，给
$$
 E_\beta=-18K_\beta^2T_A(1-\beta),\qquad
 K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times .
$$
在 $s=0$ 则 $BX/b=b^2(1-b^3)$，不用内点的三分歧尺度；直接给
$$
                        E_1=-2P_0^2T_A(0).                          \tag{7}
$$
$C^\circ$ 在内点有三重零，端点则固定为 $B=0$，故这些读数确是 (6) 的整参考。R1549、1612、1641 给 $\beta^a\in\mathbf F_p$ 及 $w_J(\beta)=-3\beta^aK_\beta T_A(1-\beta)$。令 $\deg\mathcal H\le N$ 由下列值插值：
$$
  \mathcal H(\beta)=\beta^{a-1}E_\beta^{\,p}\quad(\beta\ne1),\qquad
  \mathcal H(1)=E_1 .                                                \tag{8}
$$
在内点 (8) 就是 $6K_\beta w_J(\beta)^p/\beta$；在端点 $g_J(1)=2P_0$、$w_J(1)=-P_0T_A(0)$，亦得 R1589 的 $D_*(1)$。所以 $\mathcal H=D_*$，用的是同一归一和原零初值。先除真实单位 $\alpha$，再取 (8) 的 Frobenius；测试标量和 $\chi$ 未被 Frobenius 扭动。这里消除的是 (4) 对中间未知节点值的依赖。$\deg C\le m$ 的首 $p$ 位仍有上节所示的正则多项式部，负端也没有继承特征零 $T_p=0$。

## 四、实际 $\chi$、两尾和全部剩余读数

置 $J=(1-X)P(X)$，$g_J=-2(2X-1)P+6X(1-X)P'$。这是原测试方向，$J=-\mathscr A$，二者导数的负号在各自公式中已固定。令 $H=(1-X)^aP/P_0$，$r^0=[H^{-3}]_{<k}$，$r=r^0+r_kX^k+r_{k+1}X^{k+1}$，$\ell_r(d)=[X^a]r(1-X)^{a-1}d$。R1589 的全系数 Bézout 恒等在各根读取后，Lagrange 分解给
$$
 \ell_r(d)=-P_0\sum_{\beta\in\Sigma}
           \frac{D(r)(\beta)d(\beta)}{g_J(\beta)J'(\beta)}
                    \quad(\deg d\le N).
$$
用 (8) 替这里的 $D(r)$ 得 $L_{\mathcal H}(d)$。原 R1502、1612、1732 指定的 $d_2$ 在此次数界内、$d_2(0)=1$，对完整仿射输入总有
$\ell_r(d_2)=\delta_2=-185u_2^{\rm Pad}/8064\ne0$；$u_2^{\rm Pad}$ 为原标记单位。原完整 P3 约束为 $D(r)=\chi D_*$。所以真实 Hecke 读数计算后若 $L_{\mathcal H}(d_2)=0$，P3 排除；否则必须有唯一
$$
                         \chi=\delta_2/L_{\mathcal H}(d_2).          \tag{9}
$$
在有理原输入还取其本来的 $\mathbf F_p^\times$ 条件。

为给两尾及余式的字面值，设 $P_j=[X^j]P$、$c_s=(s+1/2)^2[X^s]H$。R1570 的全部列为
$[X^j]D(r)=6P_j\sum_{i=0}^{k+1}c_{a-i}r_i/(j+2a+1-i)$。设 $A'=3k+1,\ B'=3k$（此处为两个整数标签），对 $0\le j\le N$ 计算
$$
 S_j=\frac{(j+A')(j+B')}{6P_j}
       \bigl(\chi[X^j]\mathcal H-[X^j]D(r^0)\bigr),\qquad s=S_1-S_0 .
$$
原 Jacobi 相邻递推给全部 $P_j\ne0$、$c_k c_{k-1}\ne0$；$j+A',j+B'$ 均在 $1,\ldots,p-1$。给定 (9)，两个自由列的系数 $u=c_k r_k,\ v=c_{k-1}r_{k+1}$ 必须满足 $S_j=(j+B')u+(j+A')v$。由于 $A'-B'=1$，得到
$$
 r_k=(A's-S_0)/c_k,\qquad r_{k+1}=(S_0-B's)/c_{k-1},\qquad
                S_j-S_0-js=0\quad(2\le j\le N).                    \tag{10}
$$
(9)、(10) 均保留真实增长的 $r^0$。反之这几式使 $D(r)=\chi\mathcal H$ 全系数成立。P2 仍须另读
$$
 \ell_{r^0}(H)+
 r_k[X^{a-k}](1-X)^{a-1}H+
 r_{k+1}[X^{a-k-1}](1-X)^{a-1}H=0.                                 \tag{11}
$$
这也可直接与 R1575 在其非例外支的两真尖给定的尾系数相比较。式 (6) 来自额外的特征零整 Hecke 输入，在任意 $C$ 上有独立的 $k$ 个外行；对物理母点读数作 (7–8) 后，(9–10) 精确恢复原 P3，所以不能将它们再计为与 P3 并列的 $k$ 个独立障碍。尚无一般素数使某个 (10) 或 (11) 检验必不满足的证明。R1755 的同一 $N_y$ 仍包含两端真实整 $C_\pm$ 的正则部分、临界及高 $G_\star$、整 whole 合并后的一次除 $p$ 与共同 $\delta D$；本篇没有用仅在 $\Sigma$ 读取的 $E_\beta$ 代替这些项。
## 五、向下的 $2p-3r$ 行迫使 $a$ 个低槽再整除一次

下文保留特征零的 $\mathscr P$，直到显式证明其未知的 $p^2$ 项已退出读数。记
$$
 U_{n,j}=(1-X)^{-2/3}G^{\mathsf K+n-1}A^j/B_{\rm per}^{\,n+1+j},
 \qquad U_{n,j}(0)=B_0^{-(n+1+j)}.
$$
式 (3) 的推导对所有正 $n=2p+3r$ 同样成立，标号负的 Taylor 系数取零。由 (2) 和 $\bar C_{\mathsf K}=\alpha B(1-B)P(B)^3$，
$$
 [X^i]\mathscr P\in p^2 W\ (i<2a-1),\qquad
 \bar{\mathscr P}=\alpha X^{2a}(1-X)^{2a}P(1-X)^{2p+2}.           \tag{12}
$$
特别 $[X^{2a-1}]\mathscr P\in pW$。这一个端点少一层精度，下面不把它置于 $p^2W$。

取 $n=2p-3r,\ 1\le r\le a$，首个非负槽的 $j_0=3r-1$，标号是 $r-1$。消去 $(-p)^{j_0}$ 后第 $l\ge0$ 项为
$$
 (-p)^l {2p-1+l\choose j_0+l}
       [X^{r-1+al}]\,U_{n,j_0+l}\mathscr P .                       \tag{13}
$$
$j_0\in[2,p]$，当 $r=a$ 恰为 $p$；$\binom{2p-1}{j_0}$ 总为单位。$l=1,2$ 的二项式均为 $p$ 倍：若 $r<a$，$j_0+1$ 在 $[3,p-2]$、$j_0+2$ 在 $[4,p-1]$；若 $r=a$，分别是 $p+1,p+2$，其个位一、二分别大于 $2p,2p+1$ 的个位零、一。故 $l=1$ 带至少 $p^2$，所取槽至多 $2a-1$，由 (12) 全为 $p$ 倍；$l=2$ 带至少 $p^3$，所需系数整。$l\ge3$ 用 §1 同一 Gauss 界，下界 $l-\lfloor(r-1+al)/(pa)\rfloor\ge3$ 且趋于无穷。于是 (13) 模 $p^3$ 只余 $l=0$；从 $r=1$ 到 $a$，依各个 $U_{n,j_0}(0)$ 是单位，逐次得到
$$
                        [X^i]\mathscr P\in p^3W\qquad(0\le i<a).   \tag{14}
$$
最后的 $r=a,\ n=p-1$ 和其真实的 $p$ 倍槽在此都已用到。

## 六、$B=1$ 的真实正则首位及一个参考的第三位单位

取 $n=2p$，现 $j=0,1,2$ 的标号依次为 $a-1,2a-1,3a-1$。$j\ge3$ 的界与上节相同。由 (14) 第一项属于 $p^3W$。第二项在模 $p^3$ 仅须 $U_{n,1}(0)[X^{2a-1}]\mathscr P$，原因是该项已带 $p$，更低的 $\mathscr P$ 槽依 (12) 属于 $p^2 W$。第三项带 $p^2$；用 $(n+1)\equiv\binom{n+2}{2}\equiv1\bmod p$，除以 $p^2$ 得
$$
 \overline{[X^{2a-1}]\mathscr P/p}=
       [X^{3a-1}]\bar U_{2p,2}\bar{\mathscr P}/\bar U_{2p,1}(0).
$$
代 (12) 后所需窗只有 $X^{a-1}$。该窗中 $B_{\rm per}/G=B_0\bmod p$，$G^{2p^2}\equiv1$、$(1-X)^{2p/3}\equiv1$，$\bar A$ 是 $F$ 的安全截断。因此右方为
$\alpha P(1)^{2p}\bar B_0^{-1}[X^{a-1}]P(1-X)^2(F/G)^2$。
另一方面 (2) 给 $[X^{2a-1}]\mathscr P\equiv\widehat P(1)^{2p-1}C_{\mathsf K}(1)\bmod p^2$，而 $C_{\mathsf K}(1)\in pW$。R1753.(2) 的 Euler 短窗 $F/G=H_0/(P/P_0)$ 消掉整个 $P(1-X)^2$。于是确切地
$$
 \boxed{\ \overline{C_{\mathsf K}(1)/(p\widetilde\alpha)}
   =\frac{P(1)P_0^2}{\bar B_0}\,[X^{a-1}]H_0(X)^2,\quad
       H_0=\left[{}_2F_1(1/2,1/2;2/3;X)\right]_{<a}\bmod p .\ }     \tag{15}
$$
这是 R1693 的整 $C_{\mathsf K}\bmod p^2$ 本身的新正则读数，在原目标 $X=0,\ B=1$。与 (7) 的端点 $X=1,\ B=0$ 不同。确证它独立于旧节点的方式是替 $C$ 加 $p\widetilde\alpha B\widehat P(B)$。度数仍 $\le m$，(4)、(6) 和由此所得所有 (8–11) 的数据全不变；(15) 左边改变 $P(1)\in\mathbf F_p^\times$。故此新读数不能由那些节点及 P3 的像推出。用法是在原正端 $E_+$ 的整输入先扣已知常项 (15)，再保其余 $X$ 次及完整的负臂、$G_\star$ 和公共 $\delta$。目前没有从 (15) 单独推出指定 $y$ 的 $N_y$ 非零。

另一个精确标量只针对特征零参考。取 (13) 的 $r=1,\ n=2p-3,\ j_0=2$，看模 $p^4$。$l=1$ 含 $p^2$、其槽 $a<2a-1$ 由 (12) 再添 $p^2$。$l=2$ 的槽 $2a$，归约时恰只存 (12) 的第一个非零系数；$\binom{2p+1}{4}/p\equiv1/6$。$l=3$ 的 $\binom{2p+2}{5}$ 亦可除 $p$；$l\ge4$ 的 Gauss 界至少四。因 $\binom{2p-1}{2}\equiv1$、$U_{n,4}(0)/U_{n,2}(0)=B_0^{-2}$，真值得
$$
        \boxed{\ \overline{\mathscr P(0)/p^3}
          =-\alpha\,P(1)^{2p+2}/(6\bar B_0^2)\ne0.\ }              \tag{16}
$$
故 (14) 的常数槽恰三阶。这是特征零满六 CM 模形式在原有向参数的线性 Taylor 系数（或其模三投影，同一槽）。式 (15) 在真实 $\Theta_g\bmod p^2$ 的正端规范内可消费；(16) 没有擅自从 $F_{\mathsf K}$ 转给仅在模 $p^2$ 与其比较的 $\Theta_g$ 或任意 whole 整提升。

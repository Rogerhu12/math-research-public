# R1547　原 Hasse 与其 Lamé 导数给出的 Gauss–Lobatto 两规、共振端和物理双周期卷积

2026-11-30。Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明：同一物理两除子的完整求积差、共振端项和原 P2/P3 指定读数的双周期表达；尚未排除原共同条件。**

固定 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ n=a-1,\ N=k-1,\ m=3k-1,\ b=2a-1$。$B$ 为 R1486 的物理坐标，$X=1-B,\ Z=BX$。$P(B)$ 是原首一 Jacobi，$P(1)=A_1=-P(0)$。R1545 的 $H=(2B-1)P-3ZP'$ 为原 Lamé $f_1$ 导数的有界多项式，$H'=-P/12$，首系数 $m$。$P,H,B,X$ 互不共根，$P,H$ 各自平方自由。以下将 R1495 已付的全超奇 Lobatto 规则与这个真实 $H$ 除子上的 Gauss 规则配对，并把完整 P2/P3 的一个固定权读数运输到原物理椭圆的 holomorphic 与 second-kind 两行。本文不假设两类节点有相同的 Frobenius 轨道。

## 一、两个规则、首次缺项及原第四输入

令 $\mathcal L=\{0,1\}\cup\{\beta:P(\beta)=0\}$，两端标重 $\nu_0=\nu_1=1$，各内部 $\nu_\beta=3$。对多项式 $F$ 定义
$$
 L(F)=\sum_{x\in\mathcal L}\frac{\nu_x F(x)}{H(x)^2},
 \qquad G(F)=-12\sum_{H(h)=0}\frac{F(h)}{h(1-h)P(h)^2}.
$$
其完整差为
$$
 \boxed{\quad G(F)-L(F)=
 -\operatorname{Res}_{B=\infty}\frac{F\,dB}{ZHP}.\quad}             \tag{1}
$$
在 $H$ 根用 $H'=-P/12$；在 $P$ 根用 $H(\beta)=-3Z_\beta P'(\beta)$；$Z$ 在 $0,1$ 的导数各为 $1,-1$，并且 $H(0)=-P(0),H(1)=P(1)$。这给有理微分所有有限简单极的留数之和 $G-L$，故 (1) 成立。$ZHP$ 次数 $a+1$、首项 $-mB^{a+1}$，故 $G=L$ 对 $\deg F\le n$，而 $\deg F\le a$ 时
$$
G(F)-L(F)=-[B^a]F/m.                             \tag{2}
$$
不对 $F$ 的更高次数沿用 (2)。

R1495.3–4 给
$$
 3L(F)=\int_0^1 Z^{a-1}F(B)\,dB \quad(\deg F\le n).
$$
确实其内部三升点总权为 $\kappa^2/(3K_\beta^2)$，两端各为 $\kappa^2/P(0)^2$，其中 $H(\beta)=-3K_\beta,\ \delta\kappa^2=3/\beta_0,\ \beta_0=(n!)^2/(2a-1)!$。因此同一积分也等于 $3G(F)$。$H$ 与其导数给同一对称权的普通 Gauss 与含两端 Lobatto 规则。亦可由 $36Z H''-12(2B-1)H'-H=0$ 直接核 $H/H(0)={}_2F_1(-k,-k;a;B)$，因为 $k=1/6$、$-k$ 在整数索引 $k$ 终止。最高可逐项作普通积分的被积次数为 $2a-2+n=p-2$；在 $F=B^a$ 两个有限规则有确定差 $-1/m$，并无字面普通积分。

特别在 $e=0$ 时，用 R1544–45 的 $U,V\in\mathbf F_p[y]_{\le N-1}$，$\widehat U=B^{N-1}U(1-1/B)$，$\widehat V$ 同上。R1545.4 的两条真实读数遂给
$$
 \mu(V^2)=-\int_0^1 Z^a B\,\widehat U\widehat V\,dB,\qquad
 \mu(y^aV^2)=-\int_0^1 Z^a B\,\widehat V^2\,dB .                    \tag{3}
$$
这里两次取 $F=BZ\,\widehat U\widehat V$ 或 $BZ\,\widehat V^2$，次数至多 $2N+1=n$。原 R1541 的 $K_4=c_4\mu(V^2)$，R1544 付了 $d\ge2$ 时第二积分亦为零。故若两原 jet 共零，则在 R1495 的同一椭圆 $E_0$ 上，各 $f=BZ\widehat U\widehat V,BZ\widehat V^2$ 都有唯一 $\deg R_f\le n-1$ 满足 $D_E(U_E R_f(V_E))=f(B)$。这是 R1495.3 的精确有界分解，需先把 $B=(1+V_E/v)/2$ 代入。旧 R1492 的 $S$ 则从其自身的 Dixon 二阶非齐次行产生，未将它与本文的 $\widehat U,\widehat V$ 作未经证明的点态认同。

## 二、原正 Miller 条件及两端补项

记 $W(B)=w(1-B),\ W'(B)=X^aP^2/3,\ W(1)=0$，实际 $W(0)=w(1)$ 可为零。R1500 的 (P2) 给 $M=E+ZE'/a,\ \deg E\le n$、$M(1)=E(1)=1$。原 (P3) 在 $BP=0$ 的全部点给 $M=\chi X^a W^p$，$\chi\in\mathbf F_p^\times$。原前缀、截断整除及全部节点条件在使用下列必要行时不删。由于内部 $X(\beta)^a,H(\beta)^2=9K_\beta^2$ 均属于 $\mathbf F_p^\times$，Frobenius 置换内部节点，$0$ 项本身在底域，得
$$
             L(M)-1/P(0)^2=\chi L(X^a W).                            \tag{4}
$$
左侧减掉额外加上的 $B=1$ 处真实 $M(1)$，右侧在 $1$ 为零。这里撤 Frobenius 是对带实际固定权的总和。

写 $E_n=[B^n]E$。两条规则下有相同的精确端项
$$
 G(M)-2G(BE)=L(M)-2L(BE)=-E_n/(3a).                                 \tag{5}
$$
事实上 $M-2BE=(ZE'+a(1-2B)E)/a$ 的最高候选次数 $a=n+1$ 的系数含 $n+2a=p$，故它的次数至多 $n$。乘 $Z^{a-1}$ 后恰为 $(Z^a E)'/a$。其普通有限原函数在 $0$ 定零须取 $(Z^aE-E_n B^p)/a$，因为被微分的整多项式次数至多 $p$，其 $B^p$ 首槽为 $(-1)^aE_n=E_n$。这样在 $1$ 的值是 $-E_n/a$，而不是只看 $Z(1)=0$ 得零。再按 (1) 两规则同为普通积分的三分之一，即 (5)。另 $[B^a]M=-n E_n/a=2E_n$，这是原 $J_\infty$ 的同一槽，(2) 对 $M$ 与 $2BE$ 的差吻合。

## 三、右侧整个无穷留数是同一物理 cubic 的两 Hasse 行

$t=1/B,\ z=1-t$。置
$$
 P_+(t)=t^NP(1/t),\qquad P_-(t)=t^kH(1/t)/m .
$$
由 R1478 的 Pfaff 框及 R1545.(1)，以 Jacobi 反射得
$$
 P_+={}_2F_1(-N,3k;1;t),\qquad P_-={}_2F_1(-k,3k;1;t).
$$
例如 $P_+$ 是 $A_1Q(1-t)$、常数一，$mP_-=A_1J_k(1-t)$、常数 $m$；反射将两者的下参数都化为 $1$。$(1)_j j!$ 在这两个终止段均可逆。写 $\theta=t\partial_t$，则
$$
 \theta P_-=k(P_--P_+),\qquad
 z\theta P_+=k[P_-+(3t-1)P_+].                                      \tag{6}
$$
第一式直接由 $H'=-P/12,\ km=-1/12$。第二式用 $P_-$ 的 Gauss 方程 $z\theta^2P_-=t(2k\theta-3k^2)P_-$ 后消去 $\theta^2$。

在 R1484.2 的原短物理曲线 $Y^2=c_t(\xi)=\xi^3-3z\xi+z(1+z)$、$\omega=d\xi/(2Y),\eta=\xi\omega$ 上，
$$
 f=[\xi^{p-1}]c_t^m=z^kP_+,\qquad
 g=[\xi^{p-2}]c_t^m=z^kP_- .                                        \tag{7}
$$
首式即 R1484.16。后式从该文实际整 Gauss–Manin 两行模 $p$ 得 $g=6z\theta f+(1-2t)f$，并由 (6) 化简；因此两式来自同一实际 cubic 的两个不同 Cartier 输入。令
$$
 D(t)=-t^b W(1/t),\qquad
 (\theta+a)D=f^2/3,\qquad D(0)=1,\quad [t^b]D=-W(0).                 \tag{8}
$$
导数来自 $W'=X^aP^2/3$ 及 $b\equiv-a$；$W$ 最高次数 $b$ 的系数是 $1/(3b)=-1$，所以 $D(0)=1$。$0\le i<b$ 的各 $i+a$ 均为单位，$b+a=p$ 处从导数不可能恢复 (8) 的末值。

由 $X^a W=-z^a t^{-p}D,\ Z=-z/t^2,\ HP=m t^{-n}P_+P_-,\ dB=-dt/t^2$，右端整个无穷留数是
$$
 R_\infty=\operatorname{Res}_\infty\frac{X^aW\,dB}{ZHP}
 =-\frac1m[t^b]\frac{z^bD}{fg}.                                    \tag{9}
$$
因 $p-n=2a=b+1$，正读该槽。于是原 (4) 具体化为
$$
 \boxed{\quad G(M)+[B^a]M/m-1/P(0)^2
      =\chi\{G(X^aW)+R_\infty\} .\quad}                              \tag{10}
$$
左侧使用 (2)，右侧使用对高次也适用的 (1)。所有 $H$ 根上的 $P(h)$ 都非零，$G(X^aW)$ 仍是完整的实际有限值和；(9) 是与它配套的无穷项，不能独立取作整个右列。

给出 (9) 的首共振补偿和可比的物理周期写法。设 $K=z^b/(fg)$，$K(0)=1$，令 $L_b(t)=\sum_{j=1}^b[t^j]K\,t^j/j$。则
$$
 [t^b]KD=-W(0)-\tfrac13[t^b]f^2 L_b.                               \tag{11}
$$
实因 $j>0$ 时 $(a+b-j)[t^{b-j}]D=-j[t^{b-j}]D=[t^{b-j}]f^2/3$，$j=0$ 的整项只能按 (8) 保留；没有使用索引 $p$ 的反除。为与 R1484 的 Tate 正规周期 $F_\omega(t)$ 对齐，令 $F_\eta=(6z\theta+1-2t)F_\omega$，同一 vanishing cycle 上两者常数均为 $1$。由 R1484.11 全形式级数 $\overline F_\omega=f\,\overline F_\omega(t^p)$；对它施上述算子，得 $\overline F_\eta=g\,\overline F_\omega(t^p)$。故至 $b<p$ 全段，$K$ 恰为实际 $z^b/(F_\omega F_\eta)$ 的模 $p$ 截断。这个等式在普通尖 formal 环内，不将 $f^{-1},g^{-1}$ 当作在其各自零点仍整的分裂。亦可直接由 R1484.7 的迹零矩阵验证
$$
6\theta(1/(fg))=1/g^2-1/(z f^2).                     \tag{12}
$$
这给 (11) 同一双周期连接的正负两条 reciprocal-square 源。结合 (8)，$(\theta+a)$ 的 $b$ 槽还给 $[t^b]\{D/(z f^2)-D/g^2\}=2[t^b]f/g$，其中 $D_b$ 在左边两项准确相消。这是末端校准，并不取消 (9)、(11) 的 $-W(0)$，亦未证明 (10) 与其余原正块条件不相容。

来源为 R1275、R1478、R1484、R1486、R1492、R1495、R1500、R1517、R1520、R1544、R1545。全文纸证。

**根核验。** 逐点留数核 (1) 的 H/P/0/1 四类符号和无限端，R1495 的真实 δκ²给3L的精确 Beta 归一。P2的有界 E 来自 R1500 同一正 Miller 臂；(Z^aE) 的 B^p项确被微分杀，有限零常原函数必须保 −E_nB^p，故 (5) 不丢端点。反序 P/H 的两个终止 Gauss 多项式及 (6) 逐式对齐；回读 R1484 的两真实 exact GM 项、字面系数提取和全 formal 周期因子，得到同 cubic 的 f/g。t=1/B 的微分号、(9) 的 b槽、(11) 不能恢复的 D_b 与 (12) 共同末槽均已核定。两原输入的有界 primitive 仅在各自零平均条件下出现，不以另一 Dixon 输入替换。全文纸证，未执行数学程序。

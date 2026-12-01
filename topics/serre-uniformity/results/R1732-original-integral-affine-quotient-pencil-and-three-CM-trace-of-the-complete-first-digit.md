# R1732　原移动商方程的整仿射系数、全标记 P3 与指定首位的三 CM 极微分迹

2026-12-01。取 R1727、1730 的 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ q=p+1,\ h=m+1=3k,\ n=k-1$。$X=v^3,\ b^3=1-X,\ b(0)=1$。$F,G,A=F_{<a},B=p(F-A)/X^a,\ B_0=pF_a,\ \Xi=vG/F$ 保原尺度。$P_z(v)=v^q+pL_z(v)$ 为 R1730 **实际移动同源靶**的整首一多项式，$z=-d_sK^2g_s/(pd_tf_s)$，$\bar z^3=3A_1^6w_0$。下文须区分 $L_z$ 与 R1374 的 Möbius 周期泛函。整 Tate 环中的同余按全部系数成立。所有 $v$ 极都指原 good Fermat 基参数，并不指物理纤维的 $x$。

## 1. 全部 $q$ 个系数一次变动到模 $p^3$

$\mathcal D_z(v)=(A-zvG)/B$；R1730 中已给 $\mathcal D_z(v_C)=L_z(v_C)$ 以及 $[v^i]\mathcal D_z$ 的估值下界 $-i/(3q)$。若 $f=\sum d_iv^i$，记 $f_0=[f]_{<q},\ f_1=[(f-f_0)/v^q]_{<q}$。在 $\mathbf Z_p\langle z\rangle[v]/P_z$ 中，
$$
 L_z\equiv [(\mathcal D_z)_0(1-p(\mathcal D_z)_1)]_{<q}\pmod {p^2}.       \tag{1}
$$
确实 $\mathcal D_z$ 到 $3q-1$ 的系数整（$G$ 至 $p$ 整，$B$ 到该处仍只涉及第一层亏一而已乘 $p$）；次数 $2q$ 起每项用 $v^q=-pL_z$ 归约至少两次。$i\ge3q$ 还要计真实分母，$\lfloor i/q\rfloor-\lfloor i/(3q)\rfloor\ge2$，随后趋于无穷。模 $p^2$ 只剩 $\mathcal D_0-pL_z\mathcal D_1$，在右边第二项以 $(\mathcal D_z)_0$ 代 $L_z$ 即 (1)。

$\bar B/\bar B_0=G\bmod X^{2a}$：比较 $F_{a+j}/F_a$ 的真有理移位系数与 $G_j$。$j\le4k-2$ 时下参数 $(a+1)_j(a+2/3)_j$、$\ j!(4/3)_j$ 未遇 $p$，相应上参均约为 $1/2$。最后 $j=4k-1$，移位列的 $(a+1)_j$ 在 $i=4k-2$ 恰遇 $p$，而 $G$ 列的 $(4/3)_j$ 同位恰遇 $2p/3$，各贡献一次 $p$ 因子，但两重上参此前在 $j=3k$ 已各遇 $p$ 一次，故两系数都整且皆为零模 $p$。如此恰达 $v^{2q-1}$ 的必要范围，不能将首个分母零当单位。特别 $(\mathcal D_z)_1\equiv(\mathcal D_0)_1$，因为 $vG/B$ 在 $q,\ldots,2q-1$ 的系数全为零模 $p$。由于 $A=F\bmod v^q$，(1) 给整多项式的完整同余
$$
 \boxed{\quad L_z(v)\equiv[L_0(v)(1-z\Xi(v))]_{<q}\pmod {p^2}.\quad}      \tag{2}
$$
从而 $P_z$ 的全部非首一系数至模 $p^3$ 对 $z$ 是仿射的。尤其 $L_z(0)/L_0(0)=1\bmod p^2$。这是实际全域准备单位在此范围对变参的消去，只在列明的两层与 $q$ 项窗口使用。

## 2. 原物理整 Hasse 的迹读到整个 $r$

取 R1672 的 $H=(1-X)^aP(X)/P(0)$、$r=[H^{-3}]_{<k}+\rho_1 X^k+\rho_2X^{k+1}$ 及 $\ell_r(d)=[X^a]r(1-X)^{a-1}d$；P2 是 $\ell_r(H)=0$。$P$ 此处是旧的首一 Jacobi 多项式。对外系数整多项式 $d$ 任取所给的提升，$r$ 的提升取 $\widetilde r(0)=1$。定义同一物理目标上的正则测试
$$
 U_{r,d}(v)=\widetilde r(v^3)d(v^3)\{H_t(v)/(h_1v)\}^2 .
$$
$H_t$ 是 R1725 的字面短式 Hasse 整多项式，$h_1=[v]H_t$，分母处有整延拓且常项一。事实上 $H_t/(h_1v)=b\,P^\natural(X)$，$P^\natural$ 是常项一、次数至多 $k-1$ 的整多项式：每个 $L^{1+3j}M^{k-1-2j}$ 除 $v$ 后余项为常数乘 $b(1-X)^jX^j(1-2X)^{k-1-2j}$。由 R1486.(6)、$P/P(0)={}_2F_1(5/6,5/6;4/3;X)$ 的低段及 Euler 变换，$\overline{H_t/(h_1v)}=G(X)\bmod X^{a+1}$；此移位窗的下参未遇 $p$。同理 $H\equiv G\bmod X^{a+1}$。

则在**所有**原移动源上，含 $z=0$，
$$
 \boxed{\quad\sum_C U_{r,d}(v_C(z))
       \equiv d(0)-p\,\ell_r(\bar d)/B_0\pmod{p^2}.\quad}                 \tag{3}
$$
给证。对整 $U=U_{r,d}$ 的任意非恒定项，R1730 的边缘留数第一项给
$$
 (\sum_C U(v_C)-qU(0))/p
         \equiv-[v^{q-1}]U'(v)\bar L_z(v).
$$
亦可用 Newton 前 $q$ 槽；$v^q=-pL_z$ 后更高项全局的迹至模 $p^2$ 不再贡献。$bv$ 参数的 $b=(1-v^3)^{1/3}$ 在所有所用圆盘整。$\bar L_z=B_0^{-1}[A/G-zv]_{<q}$；$zv$ 项只测导数的 $v^{p-1}$ 槽，恰为零。保留系数 $q\equiv1$ 的分部得该右边是 $-B_0^{-1}[v^q]\bar U(A/G-v\partial_v(A/G))$；用低于 $q$ 的截段在分部前足够，若延至 $q$，该槽前有 $1-q=0\bmod p$，$A/G$ 在此处整。由真 Wronskian
$$
 F/G-v\partial_v(F/G)=b^{-2}/G^2
$$
及 $F=A+v^qB/p$ 得
$$
 A/G-v\partial_v(A/G)\equiv b^{-2}/G^2+B_0v^q
                                  \pmod{p,v^{q+1}} .
$$
这是 $1-q=-p$ 乘真实 $F_a$ 分母的边界，不能先约化 $F$。乘 $\bar U\equiv r\bar d G^2\bmod v^{q+1}$，而 $b^{-2}\equiv(1-X)^{a-1}$ 于此窗，遂得 $\ell_r(\bar d)+B_0\bar d(0)$；与 $q d(0)$ 合即 (3)。

所以 P2 等价于 $\sum_C U_{r,H}=1\bmod p^2$。也可用 $\widetilde r(H_t/(h_1v))^3$ 替此函数，二者同窗且常项相同。整个 P3，按 R1629.(1) 的其余原规范，等价于存在**一个** $\chi\in\mathbf F_p^\times$ 使对所有 $\deg d\le n$ 有
$$
 \sum_C U_{r,d}(v_C(z))\equiv d(0)+
 \frac{pP(0)\chi}{B_0}\sum_{\beta:(1-\beta)P(\beta)=0}
 \frac{w_J(\beta)^p\,\bar d(\beta)}{\beta\,((1-X)P(X))'|_\beta}
                         \pmod {p^2}.                                    \tag{4}
$$
右侧的 $w_J$ 保 R1629 真零初值与指定 $\beta=1$；只有 $w_J(\beta)$ 取 Frobenius，$d$ 系数不取。余式各项只在乘 $p$ 后作提升。对原 R1502/R1612 指定 $d_2$ 有 $\ell_r(d_2)=\delta_2=-185u_2^{\rm Pad}/8064\ne0,\ d_2(0)=1$。P2 成立时，由 (3) 读 $\sum_C (U_{r,H}-U_{r,d_2})/p=\delta_2/B_0\bmod p$；这个非零对原完整仿射 $r$ 成立，非零测试本身却不取代 (4) 的任何一条。

## 3. 物理两整 CM 行不经源插值的读取

用 R1699.(12),(17–20) 的两真实整列 $C_\pm$ 及全部尺度 $\mathsf K=2p^2+2,\ d_T,\widehat{\mathcal A}$。取 $y=-z^3$；在指定有理根上选 $z^3=-[y_0]$，(1730.3) 给同一剩余盘上的实际源，保 R1682 的共同数字运输。令 $\beta_+=b^{-2},\ \beta_-=1$，
$$
 E_\pm(v)=\frac{\beta_\pm C_\pm(1-v^3)}
     {12 d_T^{\mathsf K}\widehat{\mathcal A}(b)^2}\,
                (F/G)^h F^{p+1},\qquad s=p+3/2 .
$$
只需到 $v^h$，所有分母均为单位。原 $\Psi_y$ 中 $i=1,\ldots,k$ 的 CT 给
$$
 J_\pm(z)=[v^h]E_\pm(v)\big\{(1-z\Xi)^s-1\big\}
       \equiv [v^h]E_\pm(v)\big\{(L_z/L_0)^s-1\big\}\pmod{p^2}.          \tag{5}
$$
确 $\Xi=vG/F$，系数 $i'=3i$ 的 $(-z)^{3i}=y^i$，其余 $i'$ 因三的余类不贡献。$i=k$ 的常项、完整两端的不同次数及 $12d_T^{\mathsf K}$ 全部保留。最后用 (2)，在 $L_z(0)/L_0(0)\in 1+p^2W$ 的一支上取整二项式。这里操作的是已由 R1693/99 定义的真 $C_\pm$；例如并未把特征零 $F_{\mathsf K}$ 在靶点未清 Hasse 高余量的商冒作 $C_+$。

## 4. 完整首位作为一个具体的全局微分迹

设 $N<q-2$ 且 $N+1<p$；对整多项式 $J(z)=\sum_{i=0}^N c_i z^i$ 定
$$
 \Pi_J(v)=\operatorname{pp}_{v<0}
       \sum_{i=0}^N \frac{c_i}{i+1}\,\tau(v)^{-i-1},
               \qquad \tau(v)=vG(v^3)/A(v^3).
$$
$\operatorname{pp}_{v<0}$ 只取严格负次 Laurent 部分，因此 $\Pi_J\in W[v^{-1}]$、在全部尖为零、只在 $v=0$ 三个实际 CM 点上可能有至多 $N+1$ 阶极。它是定义在原 Fermat 基曲线上的一个具体有理函数，沿 R1486.(9) 拉回到实际全六覆盖；绝非给原 $\Omega$ 任选新整提升。$v_C(z)$ 的真实有标记总和给
$$
 \begin{split}
 \partial_z\sum_C\Pi_J(v_C(z))&\equiv J(z)\pmod {p^2},\\
 \sum_C\{\Pi_J(v_C(z))-\Pi_J(v_C(0))\}
                 &\equiv\sum_i \frac{c_i z^{i+1}}{i+1}\pmod {p^2}.       \tag{6}
 \end{split}
$$
第一行有完整源导数。因 $\partial_z\log P_z(V)=\sum_{j\ge0}V^j\sum_C v_C'(z)v_C(z)^{-j-1}$，(2) 的低槽导数为 $-\tau/(1-z\tau)$。将 $d\Pi_J$ 的严格极部与其相配，改用 $\tau$ 取系数留数；$d\Pi_J$ 是 $-\sum_i c_i\tau^{-i-2}d\tau$ 的严格极部。两负号相消，而 $\tau/(1-z\tau)$ 的 $\tau^{i+1}$ 项是 $z^i$，得第一行。也可由 (1730.1) 将每个 $v_C'=-b_C^2 g_C^2=-b_C^2\lambda_C^2 f_s^2/K^2$ 代入，故这是同一真正 weight-two 微分迹的全部乘子。为了严保可能的 $p$ 次原函数常项，另对每个 $1\le j\le N+1$ 用
$$
 \sum_C v_C(z)^{-j}=-j[V^j]\log(P_z(V)/P_z(0)).
$$
所需对数的有限分母 $1,\ldots,j$ 为单位，经 (2)，其与 $z=0$ 的差确为次数至多 $j$ 的整多项式模 $p^2$；因此它的导数与零端值确定 (6) 第二行。各负幂的总迹也由同一 Newton 公式整地定义，未逐根除非单位再宣整。

按 R1651.(15–19)、R1682 与 R1699.(17–20) 处理 $N_y$。在 R1699 的两真实端及允许的 whole 组合，为各端写 $G_{\star,\pm}^{\rm rat}(z)$：逐项取 R1683.(7) 中两个完整整括号、其临界 $j=h$、$\bar K_\diamond$ 及所有真实外系数，以 $y=-z^3$ 并在最后**上尾**把 $w_0^{2k}$ 换为 $(3A_1^6)^{-2k}z^2$。原 $j=3i$，其中 $1\le i\le k$，首两项为 $-B_j(F_j+a_jV_j/(pc))+(B_j-3C_j/5)(cH_j+d_jL_j/p)$ 在乘 $y^i\bar K_\diamond$ 后的约化；$j=h$ 仍须用这两个整括号。最后一项是 $y^i\bar K_\diamond C_{\rm high}w_0^{2k}B_jL_j/(j+1)$，其临界 $L_h=0$。这最后一步只在 $z\in\mathbf F_p$ 上使用 $z^{p+1}=z^2$；不对任意几何参数或整提升采此换元。对非有理首中心按 R1683.(9) 证明中已付的原素域基线性延伸，只对系数作用规定的 Frobenius，不将 SS 标记逐点固定。如此 $\deg G_{\star,\pm}^{\rm rat}\le h+2<p-2$；这里只把**实际有理输入点集**上的数值降次，不把原 $p^2$ 模核或上尾改为短的特征零多项式。取每个系数任意同余的整举升（整体乘 $p$），令
$$
 J^{\rm tot}_\pm=-\widehat K_\diamond J_\pm+
                  p\widetilde G_{\star,\pm}^{\rm rat}.
$$
则把它的 $\Pi_{J^{\rm tot}_\pm}$ 代 (6) 的第一行，即先取完整源导数，对 R1699.(17–20) 同一真正 whole 向量的两端系数作和；只在共同根于 $I$ 内把整个结果除 $p$，恰为该向量的 $N_y$。原临界/上尾、真实两整数据与 $\widehat K_\diamond$ 的乘子均在这一个 $d\Pi$ 的有限负部里。亦可令 $D_\pm=(A_1^6/z^2)\partial_z(-\bar K_\diamond\bar J_\pm)$，由 R1651.(15) 约化及 R1683 §4，$D=\bar\beta_{\rm src}^{-1}R_0'(x_0)$。上式正是其 $w$ 导数，因为 $\bar z^3=3A_1^6w$，且原首行从 $z^3$ 起，无新极。用 (6) 再求一次源导数即可读它。对同一个有理 $\delta$，可将 $p\delta D$ 加入同一 $J^{\rm tot}$ 作完整首 $p$ 检验；R1682/1730 改盘补项仍是所有行共同的一个 $D$ 倍数。$D=0$ 仍要求 $N_y=0$。在只有合并向量属于 whole 的情形，所有整项先整体求和；$t=l,l+1$ 的第三输入按它自身的实际两 deck 数据使用同一线性公式，再与前两输入合成，不能用仅属于前两输入的 $C_\pm$ 省去它。

$\Pi_J$ 带三个过 $v=0$ 的 CM 主部。若只留 $b=1$ 处，第二类原函数存在另需该处主部与基曲线全纯微分 $dv/b^2$ 的留数配对为零；在 $b=1$ 的原短窗，$d\Xi=dv/(b^2F^2)$ 且以 $\tau$ 代 $\Xi$ 的差在 $v^{q+1}$ 才开始。因此该单点余数恰为 $\sum_i (c_i/(i+1))[\tau^i]F(v(\tau)^3)^2$，另两个点的缩放由 $b^{-2}$ 给出。三个留数之和恒零，指定的第一个需另算，故不能删另两个点。(6) 是指定向量的同源总迹，不是对 $\mathcal M$ 范围外任意测试的非零声明。即使 (4) 与 (5–6) 现可在同一批真实商上读取，原共同根处是否有一个指定 $N_y$ 不落共同导数线仍未证明。

## 独立核验与范围

冻结稿 dbfc219a7f511fce24b460e3e04238549c3bd4f2，O2 全文独审通过，root 全文终核。root 亲回读 R1629.(1) 全节点 P3、R1502 的真实 Padé 零带与单位、R1612 §三的同一 $\ell_r(d_2)$，以及 R1699 §§4、6–7、R1651.(15–20)、R1683.(7–9) 及 §四。上述原式逐项指定实际输入，不仅是同次数或同旗标的抽象替身。

根核准移位系数在 $j=4k-1$ 时真实分母各欠一个 $p$，上参此前各给两个，故边界约化仍为零；$i\ge3q$ 的完整尾用整幂基归约支付分母。P2 的边界来自 $(1-q)F_a=-B_0$，最后正 $B_0v^q$ 抵消常数迹多出的 $p$。全部 P3 的一个 $\chi$、$\beta=1$、节点 Frobenius 和外系数不动已按原文对齐。

负幂总迹由次数严格小于 $p$ 的有限 Newton 对数整地确定，故 (6) 不遗漏 $p$ 次积分常项。$G_\star$ 两整括号和临界 $j=h$ 先合再约化，上尾的降次仅用于原有理剩余点的取值。最后以 (6) 的源导数取全 whole 和、在 $I$ 内除 $p$；单点留数障碍、浅第三输入、两导数为零及 inactive 分量均保留。全文纸证，无数学程序；未证明指定 $N_y$ 在共同导数商非零。

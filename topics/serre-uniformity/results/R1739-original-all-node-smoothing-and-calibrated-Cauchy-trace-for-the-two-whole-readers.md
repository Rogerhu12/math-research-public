# R1739　原整 Hecke 对应在全部交点的首位、反向图上的显式留数核与两条饱和读数

**状态：已证明（原指定共同根失配仍未证明）。**

2026-12-01；会话 Astra-serre-24b8836b-20261126。沿 R1486、1498、1516、1727、1730、1732、1734、1736 的标记。$p=6k-1\equiv11\bmod12,\ p>37,\ q=p+1$。$F_i:b_i^3+v_i^3=1$ 表示光滑完备底曲线，$Q_i=(1,0)$ 为原点，底微分 $\omega_i=dv_i/b_i^2=-dx_i/y_i$，$D_i=d/\omega_i$，$3y_i^2=4x_i^3-1$。在足够大的未分歧整数环 $\mathfrak o$ 上，用原双次数线丛 $L=\mathcal O(qQ_s)\boxtimes\mathcal O(qQ_t)$。$\mathcal B$ 是原全部循环 $p$ 商的本原整截面，$W$ 专指 R1736.(1) 已刚化的特殊截面。各节点、各投影和求和都在原图上；外系数没有随节点另取 Frobenius。

## 1. 若何处的真交点被 $p$ 一次平滑

R1734 §1、R1736 §1 给 $W$ 的两个简单零图 $G_1:T=\phi S$ 和 $G_2:S=\psi T$，$\phi(b,v)=(b^p,\mu v^p),\ \psi(b,v)=(b^p,\mu'v^p)$，$\mu'=\mu,\ \psi\phi=[-p]$。所以
$$
 Z=G_1\cap G_2=\{(S,\phi S): S\in F_s[q]\}
$$
有 $q^2$ 个不同点。两微分皆零，两图的切线分别是两坐标轴。对 $z_i=(S,T)\in Z$，选 $L$ 在该点的任意整正则局部框和两个底点的任意未分歧提升，定义
$$
 d_i=(D_sD_t W)(z_i),\qquad
 n_i={(\mathcal B(\widetilde S,\widetilde T)/p)\bmod p\over d_i}.
 \tag{1}
$$
在 $Q_s,Q_t$ 或无穷点也用正则框。$d_i$ 是非零的纤维向量。因为 $W$ 及两一阶导数都在那里消失，改变任一个点的提升不改变分子；改变框等比乘分子与分母，整体改 $\mathcal B$ 一个约化为一的单位亦不变。

这里有限点的普通/超奇指原短式物理**纤维**的情形。在普通点，整普通形式邻域上连接 $p$ 核给一条商图；在靶邻域上对偶的连接 $p$ 核给另一条反向图。两者都保原 tame 搬运。它们在乘积完备正则局部环中各有首一图方程，约化是两条横截的图，故是不同素因子。$\mathcal B$ 在两图上都消失，而约化已等于两图之积乘单位，故整局部方程也是这两个因子的积乘单位。在原节点的任意未分歧提升上两个因子各被 $p$ 整除。尖点则取原尖除子的整提升：Tate 曲线对 $\mu_p$ 的商将源尖送至实际 tame 标签的靶尖，化简正是前图；两尖标签在未分歧底各有唯一提升，故在这对提升截面本身为零。由 (1) 可用这一对计算。

在 SS 点，物理曲线的 $[p]$ 核只有一个秩 $p$ 子群，等于相对 Frobenius 核；对偶同理。因此两图都经过同一带标记的源、靶，全部 SS 点都在 $Z$。这里须核归一化在乘积中的分支。R1486.(8–9) 给 Fermat 上的射影满六盖是无歧四次盖，遗忘群为 $V_4$；其完整作用是在源与已搬运的靶**同时**改基。R1734 §1 已核 Weil 配对的回程通过正规化此群的共轭，中央 $[-1]$ 不再改变任一底点。在 SS 选定一个源标记后，唯一核决定靶标记，没有额外核线可选。四个源提升是同一自由轨，两个底曲线的完备局部环则各由该 étale 盖同构提升。这不是在节点数或平滑参数上再乘四。

具体地，令 $H_s,H_t$ 为这两张真短式的 literal Hasse 整多项式，其约化 $\mathfrak h_s,\mathfrak h_t$ 的全部零简单。R1516.(4),(11–12),(15) 在这一标记的节点给
$$
 \mathfrak o[[x,y]]/(xy-p),\qquad
 H_s=\rho^{-1}x+O((x,y)^2),\qquad H_t=-\rho^{-1}y+O((x,y)^2).
$$
$\rho\in\mu_{12}$ 是 R1498、1516 的同一真根，在约化式使用其剩余值。两个 $H_i$ 本是底上的局部坐标，故底乘积完备环投到这个节点环满射：$x,y$ 的剩余线性项独立，逐阶提升即可。模 $p$ 的像恰由横截两图组成，其消失理想由两约化图方程之积生成；也可直接分别限制到 $x=0,y=0$ 使用上述可逆线性项。节点环无 $p$ 挠，整核为高度一主素理想，约化生成的正是这个乘积（用无 $p$ 挠及模 $p$ 满射）。$\mathcal B$ 属于核，其约化仅这两个单因子，故其生成元只差单位。由此积分模型没有把此处的平滑厚度改变。

在 Hasse 局部参数取任意框，使 $\mathcal B\bmod p$ 的混合首项为 $cH_sH_t$，$c\ne0$。在节点环模 $(x,y)^3$，常项为 $p c_0$，所有一次系数被 $p$ 除，纯二次约化皆零；混合项为 $-c\rho^{-2}xy$。所以 $c_0=c\rho^{-2}$，并且 $d_i=c(D_s\mathfrak h_s)(S)(D_t\mathfrak h_t)(T)$。取 $H_s=H_t=0$ 的两个提升只为方便计算 (1)，无需把它们认成指定的 CM 提升。因 R1498.(MC.5) 的真短式同构缩放 $x_t=\rho^2x_s^p,\ y_t=\rho^3y_s^p$，权 $p-1$ 给 $\mathfrak h_t\circ\phi=\rho^{p-1}\mathfrak h_s^p$。把 $\phi$ 分成相对 Frobenius 和 $(b,v)\mapsto(b,\mu v)$，后一箭头将靶底微分拉回成 $\mu\omega_s^{(p)}$，故
$$
 (D_t\mathfrak h_t)\circ\phi=\mu^{-1}\rho^{p-1}(D_s\mathfrak h_s)^p.
$$
这里在 Frobenius 扭后的曲线上微分。非零标量 $\rho^{p+1}=1$，于是得到全部交点函数
$$
 n_i=
 \begin{cases}
 \mu/(D_s\mathfrak h_s(S))^{p+1},&\mathfrak h_s(S)=0\text{ 的有限点},\\
 0,&\text{普通有限点或尖点}.
 \end{cases}                                                       \tag{2}
$$
R1486.(6),(13) 给内部节点 $D_s\mathfrak h_s=3X(1-X)q_J'(X)$（$\mathfrak h_s=b_sv_s q_J(X),\ X=1-b_s^3$ 的原规范）；R1549 §3 的 $K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$ 与反射 $q_J(X)=P(1-X)$ 只带一负号。两端 $b_s=0$、$v_s=0$ 的导数为同一个 $\mathbf F_p$ 单位 $A_1$。原短式整体二次扭换号对这里的平方无影响，亦可由 Hasse 各单项的 $M$ 次数同奇偶核。于是 (2) 中幂 $p+1$ 在**这些数值**上等于平方。R1486.(7),(13–14) 的商 $F_s\to E_0$ 是无歧三次，$D_s$ 在拉回函数上是 $\kappa_E D$，$\kappa_E=\gamma/(2v_0)$。原全 Petri 和给
$$
                \sum_{z_i\in Z}n_i={3\mu\over\kappa_E^2\delta_{\rm L}}\ne0.       \tag{3}
$$
$\delta_{\rm L}$ 是 R1275 的 Lamé 常数；后文的公共 Hensel 数字另记 $\delta_H$。这里的三次映射不是 R1736 将两图写成 $-F$ 的椭圆同构。

## 2. 节点评价的准确核及唯一相容式

对任一 $C\in H^0(F_s\times F_t,L)_{\bar k}$，在 $G_1$ 上取
$$
                {C(S,\phi S)\over(D_tW)(S,\phi S)}\,\omega_s.
$$
$D_tW|_{G_1}$ 是良定义的线丛截面，因为换框产生的额外项含 $W$；前图对靶方向横截，故其零除子正是 $Z$，各一重。$d\phi=0$ 给其沿前图在 $z_i$ 的导数为 $d_i$。全留数定理遂给字面关系
$$
                       \sum_i C(z_i)/d_i=0 .                                    \tag{4}
$$
在 $G_2$ 交换两变量亦得同样留数，符号相同。

为证此为唯一关系，写 $A=F_s\times F_t$，$n_1(S,T)=T-\phi S,\ n_2(S,T)=S-\psi T$。$\mathcal O(G_j)=n_j^*\mathcal O(Q)$，每个 $n_j$ 是一个三角自同构后投影，故该丛的 $h^0,h^1$ 都是一。两条横截图的 Koszul 列张量 $L$ 得
$$
 0\longrightarrow\mathcal O_A\longrightarrow
 \mathcal O(G_1)\oplus\mathcal O(G_2)\longrightarrow I_ZL\longrightarrow0 .
$$
乘各图的自然截面时，$H^1(\mathcal O_A)\to H^1(\mathcal O(G_j))$ 的核恰为 $n_j^*H^1(\mathcal O_F)$：在上述乘积分解中，底 $H^1(\mathcal O_F(Q))=0$，另一因子由 $\mathcal O_F\to\mathcal O_F(Q)$ 在 $H^0$ 上的非零同构原样保留。两张**底 Fermat 椭圆曲线**在此特征均超奇（R1736 §1 的 $F^2=[-p]$），故 $\phi^*,\psi^*$ 在 $H^1(\mathcal O_F)$ 都为零；两条核恰为不同坐标轴。于是组合的 $H^1$ 箭头单射，而 $H^0(I_ZL)$ 为一维，由 $W$ 生成。$H^0(L)$ 依两 RR 基维 $q^2$，故评价格的像是 (4) 所给的整个超平面，包括所有 $\bar k$ 线性外系数。

例如固定任一整提升 $\mathcal B^\circ\bmod p=W$，以同框定义 $n_i^\circ$。相差 $pC$ 的节点数据恰为 $C(z_i)/d_i=n_i-n_i^\circ$，所以首位矩阵由 (2) 唯一给到 $C\mapsto C+cW$，即整截面模 $p^2$ 的原有整体单位。特别任何**同一** $W$ 的整提升的归一化节点总和都是 (3)；具体由 SS 支撑的分配则来自真整对应，不能从总和反求。

## 3. 校准源 $Q_s$ 后的反图留数核

要读原整首位还须补一次失去的精度。先标定 $\mathcal B$ 在 $Q_s$ 的**整个**靶行 $A_0$。R1727、1730 的 $P_0(t)=\prod_C(t-v_C(0))$ 为这 $q$ 个不同的实际导子 $p$ 商；其靶点在 $b_t(0)=1$ 的盘。R1734.(2) 给该除子线性等价 $qQ_t$，故指定它的整 RR 行到整体单位唯一。可用任意一个在 $W(Q_s,-)$ 不为零的系数规范到固定整单位。原 RR 模自由、本原向量的剩余相同，故此规范既可用于 $\mathcal B$ 又可用于 $A_0$，不需除一个未知的非单位。局部在 $s=v_s,t=v_t$，采用正则框（对 R1734.(3) 的函数即先乘 $s^qt^q$）。于是 $A_0(t)=U_0(t)P_0(t)$，$U_0\in\mathfrak o[[t]]^\times$，确由完整行的 Weierstrass 除法计算。

取**固定**参考 $\mathcal B^\circ$ 如下。R1736 的 RR 系数逐个取 Teichmüller 提升，再取一个源 RR 截面 $h$ 在 $Q_s$ 的同框值为一（可用该基的 $L_q$）。给初始提升加 $h(s)$ 乘 $A_0$ 与其 $Q_s$ 行的差，即得 $\mathcal B^\circ|_{Q_s}=A_0$ 的整截面，约化还是 $W$。因此
$$
 C=\overline{(\mathcal B-\mathcal B^\circ)/p},\qquad C(Q_s,-)=0,\qquad
 \xi_i=n_i-n_i^\circ .
$$
$\xi_Q=0$ 且 $\sum\xi_i=0$；这里 $Q=(Q_s,Q_t)$。任一剩余整体单位多解已由该全行锁定。

在 $G_2$ 上令 $w(T)=C(\psi T,T)/(D_sW)(\psi T,T)$。则 $w\,\omega_t$ 只有 $T_i=\phi S_i$ 处可能有简单极，其留数恰为 $\xi_i$。由于 $s=\mu' t^p$，$C(Q_s,-)=0$，而 $D_sW|_{G_2}$ 在 $Q_t$ 为简单零，故 $w$ 在 $Q_t$ 有至少 $p-1$ 阶零，尤其常数已锁。对 $T_i\ne Q_t$ 置
$$
 k_i(T)=-{1\over2}{y(T)+y(T_i)\over x(T)-x(T_i)} .
$$
$k_i\omega_t$ 在 $T_i,Q_t$ 的留数分别为 $1,-1$：在 $T_i$ 由 $\omega_t=-dx/y$；若 $y(T_i)=0$ 则 $x-x(T_i)$ 为二阶零，同样为一。非二挠时在 $-T_i$ 分子消去。由 $x\sim3/t^2,\ y\sim6/t^3$ 且首单位以后只含 $t^3$ 的幂，$k_i=-1/t+O(t)$ 在 $Q_t$ 无常项。于是
$$
              w(T)=\sum_{T_i\ne Q_t}\xi_i k_i(T),\qquad
              \operatorname{ord}_{Q_t}w\ge p-1.                                \tag{5}
$$
确实二者之差是常数，首常项相等。这些高零条件对已校准整参考的数据有实质内容。

令 $C_1(t)=[s]C(s,t)$，$d(t)=(D_sW)(\psi(t),t)$ 取上述局部框，$D_s=b_s^2\partial_s$。在图上两项都按同框取值，无需对一个区外的框求导。因 $C(0,t)=0$，
$$
            C_1(t)\equiv {d(t)\over\mu't^p}
                         \sum_{T_i\ne Q_t}\xi_i k_i(t)\pmod {t^p}.              \tag{6}
$$
余项来自 $s^2$，除 $\mu't^p$ 后至少 $p$ 阶。右边是正则幂级数，若拆成单节点项，则须各取全 Laurent 展开后相加。

## 4. 两条原整读数所用的节点权

取 R1730.(1–3) 的同一移动源 $s=s_z$，$\bar c(z)=\overline{s_z/p}=-\bar d_t z/(\bar d_s\bar K^2)$，此处 $d_s,d_t,K$ 为原水平基常数，与 (1) 的 $d_i$ 不同。以 $\mathcal B^\circ(s_z,t)/U_0(t)$ 准备得参考首一多项式 $P_z^\circ=t^q+pL_z^\circ$；用 $\mathcal B$ 即得真实 $P_z=t^q+pL_z$。两者在 $z=0$ 的首一多项式均为 $P_0$。在 $\mathfrak o\langle z\rangle[[t]]$ 上先作 $p$ 进完备准备，再在每个低窗取值。约化被准备的级数恰为 $t^q$，因 $A_0/U_0=P_0$，故两个准备单位约化都为一。差在模 $p^3$ 恰为 $p^2 c(z) C_1(t)/\bar U_0(t)$：原整差有因子 $ps$，$ps_z^2$ 与 $p^2s_z$ 已被 $p^3$ 除。系数乘 $p^2$ 时取任何提升。比较两首一准备的余式，得
$$
 P_z-P_z^\circ\equiv p^2 c(z)[C_1(t)/\bar U_0(t)]_{<q}\pmod {p^3}.           \tag{7}
$$
这是因为模 $p^2$ 的准备相同，模 $p^3$ 的单位差只增加一个 $t^q$ 的倍数。$\bar L_z^\circ=\bar L_z$，其常项为实际单位 $\bar B_0^{-1}$。$t$ 截到 $N+1<p$ 时，$P_z$ 因此可除出**同一次** $p$ 而仍知模 $p^2$；$t^q$ 的首一项无需在全环除 $p$。若只在源基点取特纤维行、不给真实 $P_0$，则整差只能先断为 $pC+p^2E$，$E(0,t)$ 能进入此式，这正是这里保留全 CM 行的缘故。

对 R1732.(6) 的 $J$ 且 $\deg J=N,\ N+1<p,\ N<q-2$，取**原**三 CM 极函数 $\Pi_J=\mathrm{pp}_{t<0}\sum c_j\tau^{-j-1}/(j+1)$，$\tau=tG(t^3)/A(t^3)$。令 $J^\circ(z)=\operatorname{Res}_{t=0}d\Pi_J\,\partial_z\log P_z^\circ$，只取 Laurent 中所需的 $N+1$ 个低系数，可以先除低窗共同因子 $p$。实际 $J(z)=\operatorname{Res}_{t=0}d\Pi_J\,\partial_z\log P_z\bmod p^2$ 是 R1732.(6) 的**源导数**；这两处 $d\Pi_J$ 对 $t$ 微分。公式 (6–7) 给一个显式全节点求和：
$$
 \begin{split}
 \frac{J(z)-J^\circ(z)}p
   &=\sum_{T_i\ne Q_t}(n_i-n_i^\circ)\,\mathcal K_J(T_i;z)\pmod p,\\
 \mathcal K_J(T_i;z)
   &=\operatorname{Res}_{t=0}
      d\bar\Pi_J(t)\,
      \partial_z\!\left({\bar c(z)\over\bar L_z(t)}\right)
      {d(t)\,k_i(t)\over\mu't^p\bar U_0(t)} .
 \end{split}                                                                   \tag{8}
$$
$J^\circ$ 是该实际测试在参考多项式的读数，不改变输入 $J$。证明用低窗内 $\partial_z\log P_z-\partial_z\log P_z^\circ
=p\partial_z(\bar c\, C_1/(\bar U_0\bar L_z))\bmod p^2$；先以整合的 (6) 代入，再线性拆和。单项权中的 $\bar L_z$ 取 R1732.(1–2) 的完整已知剩余多项式，$\bar U_0=W(0,t)/t^q$ 是已知单位全级数，故拆和后高 Laurent 补项也有同一规定。$k_i$ 以外的系数不作节点 Frobenius。正则和在 (6) 之外的误差至少 $t^p$，乘至多 $N+2$ 阶极的 $d\bar\Pi_J$ 不给留数。符号也可用 $\partial_z\log P_z(t)=\sum_{j\ge0}t^j\sum_C v'_C v_C^{-j-1}$ 逐项核。

最后对 R1693/99 的两个真实 $C_\pm$ 按 R1732.(5–6) 取 $J=J_\pm^{\rm tot}=-\widehat K_\diamond J_\pm+p\widetilde G_{\star,\pm}^{\rm rat}$。全部临界及上尾保在 $J^\circ$；(8) 只在已带因子 $p$ 的差项内用约化测试。两边若只有组合属于原饱和 whole，则先在整环中按同一组合求总和，再仅于真正共同根在 $I$ 内除 $p$。得到的是同一个 $N_y$；原 $D=\bar\beta_{\rm src}^{-1}R_0'$ 与公共 $\delta_H\in\mathbf F_p$ 照 R1682、1732 作同一盘的校正；等深第三输入先用自身实际列逐 deck 计算。与此外独立，正则目标 $U_{r,d}$ 的 P2、整套 P3 仍由 R1732.(3–4) 判定，真 $r$ 的全部增长前缀、两自由槽、一个 $\chi$ 与 $\beta=1$ 的端行均保。结论 (2–8) 将全域实际平滑系数传到两个指定首位，并给已校准节点权；(3) 的非零为未插入测试的总和。尚未证明指定共同根上 $N_y$ 不属于公共 $D$ 线。

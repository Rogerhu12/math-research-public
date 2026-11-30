# R1522　固定六标记 Robert 单位的正一权、类群反射与原三原像调节子

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明（原四固定分支的双向判据及非零支比例）**。全文纸证。

采用 R1437、R1452、R1518 同一原四个 $d=19,43,67,163$，$p\equiv11\bmod12$ 惰于 $K=\mathbf Q(\sqrt{-d})$，且 $B_p(G_d)=Z^p>1$，$p$ 对四个固定数据充分大。$H=\mathbf Q(A_d[2]),\ K_0=\mathbf Q(\zeta_3),\ L=HK_0,\ L'=L(\zeta_p)$。记 $\Delta=\operatorname{Gal}(L'/L)$，$\omega$ 为模 $p$ 的分圆角色（在整格上取 Teichmüller 提升），$\epsilon_0,\epsilon_K$ 是 $K_0,K$ 的二次角色。沿 R1452 的同一固定有理短式 $\mathsf A=A_d^*$、原 Mordell 曲线 $E_0$ 及两边三个真实二挠／三原像标记。R1518 (TR.1) 的 $\mathcal D$ 是原三次 étale 代数元素，$\mathcal D=0$ 意味着三个实际分量同时为零。

设 $\rho=\operatorname{Std}_{S_3}\otimes\epsilon_0,\ \mathcal V=\rho\otimes\omega$，均为 $\mathbf F_p[\operatorname{Gal}(L'/\mathbf Q)]$ 模。下列三个条件等价：

1. $\mathcal D\ne0$。
2. 普通类群 $\operatorname{Cl}(L')/p$ 中 $\mathcal V$ 的重数为零。若 $\mathcal D=0$，重数恰为一。
3. 固定 $\mathsf A$ 的 R1452 (SX.1) 正一权差包 $\mathscr A_{1;ij}$ 在全域幂类中给出非零标准模。此条件又等价于该包在任一选定原 $p$ 位的第一临界系数列不是常数。

在非零支，$\mathscr A_{1;ij}$ 生成全体 $\mathcal V$ 型的虚单位，三原像的逆范数包与它有一个共同的 $\mathbf F_p$ 比例。若 $\mathcal D=0$，这个固定 Robert 包本身全部变成全域 $p$ 次幂；此时不将 Mordell 包也判零。以上使用 R1518 已等同于模 $p$ 首对数的读数，没有以非零 $p$ 进对数代替其首位非零。

## 1　普通类群的准确反射

$H/K$ 是二导子的三次射线域，$H/\mathbf Q$ 群是 $S_3$（R1443 §1）。$L/\mathbf Q$ 群是 $S_3\times C_2$；$p$ 在 $L$ 未分歧，各 $p$ 位剩余次数二，$L/K_0$ 的六个 $p$ 位全分裂。$\mathbf Q(\mu_p)$ 在 $p$ 全分歧，所以与 $L$ 不交，$\Delta=\mathbf F_p^\times$。$\operatorname{Gal}(L'/K)=C_3\times C_2\times\Delta$；二次因子此处来自 $K_0$。所有有限商群阶均素于 $p$。

取 $L'$ 的最大处处未分歧初等阿贝尔 $p$ 扩张，群由 Artin 互反确认为 $\operatorname{Cl}(L')/p$。其 Kummer 根基 $\mathcal R\subset L'^\times/L'^{\times p}$ 与此群有完美等变配对至 $\mu_p$。故类群的 $\mathcal V$ 重数等于根基的 $\mathcal V^\vee(1)=\rho$ 重数。具体限制至 $K$ 再延系数到 $\mathbf F_{p^2}$，三次字符 $\lambda N_3\omega$ 的对偶乘 $\omega$ 为 $\lambda^{-1}N_3$，$N_3=\epsilon_0|_{G_K}$；另一三次字符是其共轭。这里 $\rho$ 在 $\Delta$ 上平凡；用素于 $p$ 的次数取平均／范数，$(L'^\times/L'^{\times p})^\Delta=L^\times/L^{\times p}$。

设根基的这个固定部分由 $u\in L^\times$ 表示。若 $v(u)$ 在 $L$ 的任一有限位不是 $p$ 倍，它在 $L'$ 的整数赋值仍不是 $p$ 倍，取 $p$ 根必分歧。这也排除仅在 $p$ 开放赋值的遗漏：每个 $p$ 上位由 $\Delta$ 逐个固定，但当前根基的 $\Delta$ 权本来就是零次，故这里必须实际检查 $p$ 赋值；原类群侧的权 $\omega$ 才能杀掉 $p$ 上素类。去掉固定有限个 $p\mid h_L$ 后，处处赋值被 $p$ 除的类由 $L$ 的真单位给出。反过来每个真单位在非 $p$ 位至多给未分歧扩张（先剥离剩余单位，再用 $\ell\ne p$ 的 Hensel）。无实无穷位。

在 $w\mid p$，$L_w=\mathbf Q_{p^2}$。对 $u$ 剥掉素于 $p$ 阶的 Teichmüller 部分。$\ell_w(u)=\log(u)/p\bmod p$ 若零，则 $u\in L_w^{\times p}$，因未分歧域上 $\log:1+p\mathcal O\to p\mathcal O$ 为同构。若 $\ell_w(u)\ne0$，$u-1$ 在 $L'_{w'}$ 的规范整数深度为 $p-1$。任何未分歧延拓不改这一深度；若 $z^p=u$，则 $\bar z=1$，而 $v((1+y)^p-1)\ge p$ 对 $v(y)\ge1$ 成立（$v(p)=p-1$）。故 $p$ 次根不可能在未分歧扩张内。根基的 $\rho$ 部遂恰是固定真单位 $\rho$ 部的所有 $p$ 位首对数的共同核，没有另加纯未分歧局部线。

固定 $\mathcal O_L^\times/p$ 中 $\rho$ 重数一。R1435 §2、R1436 §3 已以真实三单位 $G_i=f(-S+(2+i)B)$ 得到此饱和型；也可由 Dirichlet 无限位置换模核对：复共轭为 $(h,\kappa)$，$h$ 是换位，$\kappa$ 反转 $K_0$，在 $\rho$ 上有恰一条不变线。删固定单位格指数与根单位的素因子后，模块为绝对不可约 $\rho$。所有 $p$ 位共同核是子模，故或全或零。R1518 (TR.7) 在一处同时给三个 $G_i$ 的精确非零尺度，且各位置换这三项并可能取逆。因此共同核为全等价于 $\mathcal D=0$。这证明上述类群重数的两个方向。

## 2　全导子正一权的实际 Robert 生成

在固定 $\mathsf A$ 上取同一真的 $T_i\in\mathsf A[2]-O$ 及每个三线 $b$ 的点 $S_b\in b-O$。以 R1452 符号 $\sigma_b=N_{\mathbf F_9/\mathbf F_3}(S_b)=\pm1$，$z_{ib}=X_{\mathsf A}(T_i+S_b)$（对 $S_b$ 的两号相同）。在实际 $\mathbf F_{p^2}$ 秩一 $p$ 标记上以 $V_v$ 指标非零点，取 $h_v=N(v)^{-1}\bmod p$ 的整数代表。用加法写
$$
 \mathscr A_{1;ij}=\sum_b\sigma_b\sum_{v\ne0}h_v
        \left[\frac{z_{ib}-X_{\mathsf A}(V_v)}
                    {z_{jb}-X_{\mathsf A}(V_v)}\right].                \tag{RE.1}
$$
此为 (SX.1) 的 $t=1$。在 $\mathsf A$ 处各比值是真单位：潜好处过好模型，低点阶六，在 $2,3$ 还保另一互素挠分量而非原点，非零 $p$ 挠在非 $p$ 位约化仍阶 $p$，横坐标差为单位；原坐标的尺度在比中抵掉。在 $p$ 处低点阶六而高点约到 $O$，比值仍为单位。所过域只用于检查等式／赋值。在 $6p$ 标记域的幂类中先投影，然后按素于 $p$ 的群阶作范数除以次数，得到 $L'$ 的单位幂类；反向限制单射。由 R1452 §1，$\sigma_{gb}=\epsilon_0(g)\epsilon_K(g)\sigma_b$，高逆范数重新编号乘 $\omega(g)\epsilon_K(g)$。故总差型精确为 $\mathcal V$，与原 Mordell 三原像高逆范数的 $\omega\epsilon_0$ 三指标差型相同。

限制至 $K$，令 $\mathcal O=\mathbf Z_{p^2}$，$\chi=\lambda N_3\omega$ 取 Teichmüller 字符。其三因子在模 $2,3,p$ 的相应剩余乘法群上全非平凡，导子严格为 $(6p)$。两个 $\lambda$ 在 $\mathbf Z_p$ 上合成一个共轭轨。在 $L'/K$ 的单位模中 $\chi$ 的 $\mathcal O$ 秩一，因为 $K$ 虚二次、每个非平凡字符在单位的有理正则减平凡表示中出现一次。挠单位的 $p$ 部只在纯 $\omega$，不能贡献此型。有限层椭圆单位指数定理因 $h_K=1,\ w_K=2,\ p\nmid 6(p-1)$ 可用；Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields* (1991), Thm. 3.3 的同字符指数给
$$
      \#(\mathcal O_{L'}^\times/C_{L'})_\chi
                        =\#\operatorname{Cl}(L')_\chi
$$
（两边只取 $p$ 部；$C_{L'}$ 指椭圆单位）。可对照 [Oukhaba–Viguié (2013)，引言及 §4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0148F81E2EC11C708E2769B9AF48720C/S000843950000062Xa.pdf/on-the-gras-conjecture-for-imaginary-quadratic-fields.pdf) 与 R1443 §1 的原引文。这里需要整格指数：类群 $\chi$ 部非平凡时，秩一 $\mathcal O$ 格的椭圆单位子格包含于 $p\mathcal O$ 格；平凡时它就是整格。有限 $p$ 群的非平凡性等价于其模 $p$ 非零。

还需证明 (RE.1) 自身检测整个椭圆单位像。采用 R1452 §1、R1443 §1 已付的 Robert 全导子分布及平滑：小导子被 $\chi$ 杀掉，大导子逐步范数至 $6p$ 只乘 Euler 因子或一，无需作除法。模 $6p$ 的原始轨为 $T_i+S_b+V_v$，保留 $S_b$ 的两号。每个平滑 $\gamma$ 的两个有号 Robert 值及 $i,j$ 的差之除子恒等，正是 R1452 §1 对 $h_{ij,b}(V)=(X_{\mathsf A}(V)-z_{ib})/(X_{\mathsf A}(V)-z_{jb})$ 所给等式。其常数因 $\sum_v h_v\equiv0$ 消失；$\pm S_b$ 两项经 $v\leftrightarrow-v$ 给相同值，双计、原始射线范数及共同十二次方均为 $p$ 单位。投到 $\chi$ 后，平滑 Robert 共轭与 (RE.1) 的标号差生成同一模 $p$ 空间：一方面每个平滑的投影均在这些标号差张成内（取标号差不损非平凡 $\lambda$）；另一方面选固定 $\gamma=(1+\sqrt{-d})/2$，$N\gamma=5,11,17,41$，与 $6p$ 互素。重新编号两端的差包后其乘子为
$$
         N\gamma\{1-N_3(\gamma\bmod3)\lambda(\gamma\bmod2)\}.
$$
若以逆字符幂等投影标号，则 $\lambda$ 同时取逆，仍为单位：$\gamma\bmod2$ 是 $\mathbf F_4^\times$ 的生成元，两非平凡立方根均不是 $\pm1$。这使 (RE.1) 也在平滑 Robert 像中。上述乘子在权一使用高 $N\gamma$，并未套用负一权的类群消失。故 $\mathcal D=0$ 时所有 (RE.1) 在全域是 $p$ 次幂；$\mathcal D\ne0$ 时给出单位格模 $p$ 的该标准模。

## 3　固定 CM 的本位列和原 Mordell 差包

选两曲线各自的实际 $V_1$，共用 $\zeta_p$；取 R1437、R1441 的切向一等变参数 $\varpi_J$，$\Gamma_J=\overline{(\zeta_p-1)/\varpi_J^{p+1}}$。在固定 $\mathsf A:Y^2=X^3+aX+b_0$ 上，可从同一模型直接计算 (RE.1) 的首列。记
$$
  \Lambda_{\mathsf A}(X)=
   \big(\partial_{\mathsf A}^{p-1}X-[X^0]\partial_{\mathsf A}^{p-1}X\big)/p\bmod p,\qquad
  P_{\mathsf A}(i)=\sum_b\sigma_b\,2\Lambda_{\mathsf A}(z_{ib}).
$$
这里在 $\mathbf Z_{(p)}[X]$ 先作除法，$\partial_{\mathsf A}^p=0$ 于超奇异特纤维，而 $\partial_{\mathsf A}^{p-1}X$ 的 $X$ 次数为 $(p+1)/2<p$，故其模 $p$ 是常数。局部首系数的验证同 R1437 §2 和 R1508 (HS.3)：令 $s=X^{-1/2}$，$z=\int_0^s(1+a s^4+b_0s^6)^{-1/2}ds$，沿实际不变微分取 $X(z)=z^{-2}+O(z^2)$。到 $s^{p+1}$ 的对数截断整，即使次数 $p$ 在此模型出现，也因超奇异而积分系数整（等价地在高标记的 Teichmüller 平均参数中，$z(x)=x+O(x^{p^2})$，系数沿实际整严格改元运输）。特征零 $\partial_{\mathsf A}^{p-1}X/p$ 的全部极部来自 $(p-1)! z^{-p-1}$。消常数后，其第 $X^j$ 项为 $-[s^{p+1-2j}](s/z)^{p+1}$，$1\le j\le(p+1)/2$。另一方面 Lagrange 对 $\log(1-Zs^2)$ 的第 $z^{p+1}$ 槽给此多项式在 $Z$ 的两倍。先作整有限窗再代入挠点；签和所需的 $-\log X(V)$ 等公共项在标记差中消失。于是 (RE.1) 的首可能系数，以 $\zeta_p-1$ 为统一参数，是
$$
             e\{P_{\mathsf A}(i)-P_{\mathsf A}(j)\}/\Gamma_{\mathsf A},
                  \qquad e=p^2-1 .                                    \tag{RE.2}
$$
若低三挠的单点需未分歧扩域，先在其中作各项，再按真实 $\sigma_b$ 合并；$p$ 上的 Frobenius 保两组符号，点的两号给同一横坐标。整列回到所指定的未分歧二次剩余域。

本位列常数必迫全域类零。确实 (RE.1) 的 $\Delta$ 权是 $\omega$，固定 $\zeta_p$ 的 Kummer 配对把其加性角色在 $\Delta$ 上变成不变量，故由素于 $p$ 阶的 inflation–restriction 唯一下降为 $G_L$ 的 $\mathbf F_p$ 角色。非 $p$ 位由虚单位条件未分歧。$p$ 位参照 R1437 §3、R1510 (RA.2) 的同一临界 Hilbert 公式：对来自 $L_w$ 的 $1+p\alpha$ 的根扩张读取只依 (RE.2)，与 $\alpha$ 经非退化剩余迹配对；局部传递的范数只引入素于 $p$ 的次数。更深的余项同该单位配对全零，因为两层深度之和严格超过临界值 $p(p+1)$。$1+p^2\mathcal O_{L_w}$ 已是 $p$ 次幂，剩余单位群阶素于 $p$。故 (RE.2) 为零时该处惯性为零，未假局部未分歧角色自动平凡。一处全部标号差零即全部 $p$ 位如此，因这些位在 $L/K_0$ 被同一 $S_3$ 运输。下降到固定 $L$ 后由 $p\nmid h_L$ 才知这样的全域未分歧角色必零。反向若全域类零，则同一非退化临界迹迫本位列常数。因此
$$
            \boxed{\quad \mathcal D=0\quad\Longleftrightarrow\quad
                      P_{\mathsf A}(0)=P_{\mathsf A}(1)=P_{\mathsf A}(2).\quad}       \tag{RE.3}
$$
这在混合单位调节子全零时也给一个固定 $\mathsf A$ 的实际三列条件。

设 $\mathcal D\ne0$。普通虚单位正合列的末项是 $\operatorname{Cl}(L')[p]$，它在此 $\mathcal V$ 型为零，因为有限 $\chi$ 部本身为零。中项 $\mathcal V$ 型因而等于单位部分，重数一。R1437 §1 的原差包 $W_{ij}$ 含 $E_0[p]$、真实 $x(Q_i)$；它是逐原分母付清的虚单位，Kummer 型为 $\omega\epsilon_0$ 乘三指标置换差，按素于 $p$ 的次数同样忠实下降到 $L'$。两套实际三标签均取自 $H$ 的同一三非零二点；列差的和为零且反射相容。因此存在共同 $b_M\in\mathbf F_p$ 使
$$
       W_{ij}=b_M\mathscr A_{1;ij}\quad(L'^\times/L'^{\times p}),\qquad
       \frac{2\{\Lambda(a_i^3)-\Lambda(a_j^3)\}}{\Gamma_{E_0}}
          =b_M\frac{P_{\mathsf A}(i)-P_{\mathsf A}(j)}{\Gamma_{\mathsf A}}.           \tag{RE.4}
$$
标量在素域，因为含完整有理共轭作用的 $\operatorname{Std}_{S_3}\otimes\epsilon_0\omega$ 绝对不可约，端同态环为 $\mathbf F_p$；未把两个实际 Cartan 标签的局部参数认同。$b_M=0$ 仍允许。若 $\mathcal D=0$，虚单位的类群项不能删去；(RE.3) 仍成立，(RE.4) 的跨曲线比例不在此支主张。全文未进行数学计算实验。

## 引用范围与原未付分支

外部指数定理使用 Karl Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Inventiones mathematicae **103** (1991), 25–68, Theorem 3.3，[出版信息](https://doi.org/10.1007/BF01239508)。Hassan Oukhaba and Stéphane Viguié, *On the Gras conjecture for imaginary quadratic fields*, Canadian Mathematical Bulletin **56** (2013), 148–160，[原刊](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0148F81E2EC11C708E2769B9AF48720C/S000843950000062Xa.pdf/on-the-gras-conjecture-for-imaginary-quadratic-fields.pdf) 的引言 pp.148–149 明确列出这里用到的 Rubin 假设；§4、p.155 的分布关系与 Remark 4.3 说明所用两种椭圆单位群在反演扩张次数后相同。这里 $K$ 的 Hilbert 类域就是 $K$、$w_K=2$，扩张次数 $6(p-1)$ 与 $p$ 互素，未使用该文仅针对 $p\mid w_K$ 的 Theorem 1.1 来冒充本情形。

本篇反射先在普通类群上作 Kummer 对偶再下降至固定 $L$，并逐一检查 $p$ 赋值；类群型和根基型的 $\omega$ 不可混淆。局部首列为零只先给下降角色在 $p$ 处未分歧，随后才用固定 $p\nmid h_L$ 得到全域零。非零支的比例 (RE.4) 保留两个实际 $\Gamma$，不反除 $b_M$；$\mathcal D=0$ 时保留虚单位正合列的类群项。固定四个 $d$ 的这些必要关系未排空，也不代所有无 CM 曲线的绝对一致性。

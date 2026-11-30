# R1469　原二次挠平移的有向一次函数、全部分母与两个奇权首层

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿 R1463 的四条同指标原分支，$E_0:Y^2=X^3+1,\ K_0=\mathbf Q(\zeta_3),\ D=K_0(E_0[p]),\ k=\mathbf F_{p^2},\ e=p^2-1$。$p$ 充分大、$p\equiv-1\bmod12,\ (-d/p)=-1$，$A=X(P)\in\{8,80,440,53360\}$，$P$ 是 R1337 的固定非挠生成元扭像。保留 R1361 (DP.1) 的真正同指标假设 $B_p(G_d)=Z^p>1$，及 $c_p=\Psi_p(2)$。以下函数域部分不需完幂假设。**已证明原二次平移的奇部分只经一个共轭有向平面，并给原点处的局部检测。尚未证明四个指定点的检测必非零。**

## 1　先在函数域分离奇部

置 $\mathcal M=(D(E_0)^\times/D(E_0)^{\times p})\otimes_{\mathbf F_p}k$，外系数固定。以加法记 Kummer 类。Cartan $C=\operatorname{Gal}(D/K_0)=k^\times$ 作用于底域和标记 $V_v\mapsto V_{av}$，保持曲线自变量 $U$ 及外系数不动。写 $J=[\Psi_p/c_p]$，$F_d=[F_{v^d}]$ 为 R1463 真函数类的外系数线性组合，其中 $d=2,p+1,2p$ 在下标仅标示权；不引入非整数指数的有理函数。$T_b$ 表示 $U\mapsto U+V_b$ 的拉回。R1457 (ET.2) 给 $T_bJ=J$，R1463 (HQ.1) 给 $(T_b+T_{-b}-2)F_d=4b^dJ$。

对 $d=2,p+1,2p$，函数 $b\mapsto T_b F_d-2 b^d J$ 的中心二差为零，这是齐二次型的平行四边形律及上述两式。减去 $F_d$ 后它是 $b$ 的奇函数；把中心二差的两个端点取为任意两点，用二可逆得加性。故
$$
 L_d(b):=(T_b-T_{-b})F_d/2=b H_{d,1}+b^p H_{d,2},\qquad
 T_bF_d=F_d+L_d(b)+2b^dJ .                                        \tag{OR.1}
$$
这里用 $b\mapsto b,b^p$ 是 $\operatorname{Hom}_{\mathbf F_p}(k,k)$ 的 $k$ 基，可选择任意 $\mathbf F_p$ 基的两个 $b$ 取可逆矩阵解出 $\mathcal M$ 内惟一的两列。每个 $H_{d,i}$ 在几何反转 $U\mapsto-U$ 下取负，因 $F_d$ 偶。由 $g_a F_d=a^{-d}F_d,\ g_aT_b=T_{ab}g_a$，两列的 Cartan 特征分别是 $a^{1-d},a^{p-d}$。

模 $p$ 除子支于 $E_0[p]$，在 $V_v$ 处 $F_d$ 系数为 $2v^d$，对 $v=0$ 也成立，因非平凡乘法权和为零。因此 $L_d(b)$ 在 $V_v$ 的系数是 $(v+b)^d-(v-b)^d$。按 (OR.1) 的两列顺序，$d=2,p+1,2p$ 的三对系数依次为
$$
                         (4v,0),\qquad(2v^p,2v),\qquad(0,4v^p).
$$
从而 $H_{2,2},H_{2p,1},H_{2,1}-2H_{p+1,2},H_{2p,2}-2H_{p+1,1}$ 四个类的除子都为 $p$ 倍，Cartan 权依次是 $a^{p-2},a^{1-2p},a^{-1},a^{-p}$。

对零剩余除子的真实标量类，取 $\mathrm{div}/p$ 的零次除子类，得自然映射到 $\operatorname{Pic}^0(E_{0,\bar D})[p]$；其核是常数类。确实，若该除子在几何上主，则按 $O$ 处已定义的局参首系数归一化一个生成函数，唯一性给 $D$ 下降。这里并不要求生成函数在 $O$ 有非零有限取值。对外系数先分解成两条真实标量再张量，正合性保持。Picard 空间经原点典范识别 $E_0[p]$（点给 $[V]-[O]$），其在 $k$ 上的 Cartan 权正是 $a,a^p$。以上四权与它们均异，故四类均来自常数；几何反转固定常数，却将这四类各乘 $-1$，所以四者全零。这一步用的是底域 Cartan 和几何反转这两个不同作用。

## 2　同一个有向对及其在原标记中的准确位置

写 $H=H_{p+1,2}, H^\natural=H_{p+1,1}$。由于 $F_{p+1}$ 是真正 $\mathbf F_p$ 标量类，对**外部** $k$ 系数施 $p$ 次方互换这两列；这一定义不要求复共轭固定每个标签。上节给
$$
 L_{2}(b)=2bH,\qquad L_{p+1}(b)=bH^\natural+b^pH,\qquad
 L_{2p}(b)=2b^pH^\natural .                                        \tag{OR.2}
$$
特别 $H$ 的函数除子模 $p$ 在 $V_v$ 的实际系数为 $2v$，权为 $a^{-1}$；共轭列为 $2v^p$、$a^{-p}$。用 (OR.1) 对 $F_2$ 先平移 $c$ 再平移 $b$，跟 $b+c$ 一次平移相比，并取 $c=1$，得
$$
            T_bH-H=2bJ,\qquad T_bH^\natural-H^\natural=2b^pJ .        \tag{OR.3}
$$
原 $P$ 和 $P+V_z$ 均非挠；这些类可用 (OR.1) 中的真实函数比表达，因而可在这些点求值。R1361 (DP.1) 是特征零完整恒等 $\Psi_p(P)/c_p=\pm Z^p$，符号亦为奇数 $p$ 次幂。故 $H(P+V_b)=H(P)$ 及共轭式在 $D(P)$ 的全球 Kummer 群张量中成立。对每个 $\ell\mid Z$ 上**所有**标记位，R1463 §2 已给 $F_2(P+V_z)=0$ 当地全体 $z$；取 $b=1$ 的奇差由 (OR.2) 得 $H(P)=0$ 当地，共轭列也零。因此整个原二次平移族的有向变化只用这两个共轭分量；它们在原真分母同时分裂。若非零，它们在 $D(P)$ 上给两维奇 Kummer 平面：$D(P)/K_0(P)$ 含全 Cartan（$d$ 处分歧与交域论证见[实际除点域札记](../notes/2026-11-30-original-division-fibre-and-even-Kummer-relation-kernel.md) §1），两权共轭且互异。函数域的非零除子不能直接证明该指定点的取值非零。本节的精确平移式只对这里构造的函数成立。

## 3　两个不同深度的奇权本位读数

用 R1441、R1463 的同一整 Teich 参数 $x$，$x(V_v)=[v]\varpi,\ v_p(\varpi)=1/e$，以及 $u=X^{-1/2}$ 的切向一选择。记 $\partial=2Y\partial_X+3X^2\partial_Y,\ B=\partial^p/p\bmod p$ 为原整算子。选择与 R1463 一致的内嵌入。对外系数取真实的两条 $\mathbf Z_p$ 基坐标，以下双 Teich 权的乘积按这两个实际标量构造；$1/(2e)\in\mathbf Z_p$。由 (OR.1–2) 及乘法特征和有
$$
 H(P)=\frac1{2e}\sum_{z\ne0}z^{-1}F_2(P+V_z).
$$
常数和 $2z^2J(P)$ 的加权和均为零。把 $v$ 和 $z$ 的定向参数视为两个独立变量 $t,s$，单因子剥去与 $z$ 无关的 $-X(V_v)$ 后是整主单位 $1-X(P(s))u(t)^2$，$P(s)$ 为真实形式群平移。被剥项的外权和为零，且在 $s=0$ 的纯 $t$ 部分由 $\sum_z[z]^{-1}=0$ 消失。按各自标号的独立缩放，在内外剩余张量的两映射 $a\otimes b\mapsto ab,ab^p$ 下，首可能双次数分别是
$$
        (e-2,1),\qquad(e-2p,p).
$$
两坐标都取各自模 $e$ 的最小正代表，且无沿坐标轴项。这是因为 Teich 权 $v^2 z^{-1}$ 在两变量的特征分别为 $(-2,1)$，换外嵌入时为 $(-2p,p)$。总深度分别 $e-1,e-p$；最早深度的两倍仍大于晚深度，故到该窗末乘法的非线性项不能产生任何额外槽。被 $p$ 整除的正次整系数代入后深于两槽。两条真实主单位的这种权测试可对最低次逐次作，或用 $t\,d\log/dt$ 再除对应单位 $e-2,e-2p$。

先在特征零算有限形式系数。在所取两参数各自的次数小于 $e+1$ 时，可用 R1437 §2 的真实不变时间截断（整 Teich 坐标与不变时间的差从 $e+1$ 次开始）。Weierstrass 差公式的两项 $\log\sigma(P+s+t),\log\sigma(P+s-t)$ 在 $I>0$ 偶、$j>0$ 时给
$$
 [t^Is^j]\log(1-X(P(s))u(t)^2)
           =-\frac{2}{I!\,j!}(\partial^{I+j-2}X)(P).
$$
单变量项不贡献。对每个被选双次数，完整两次 Teich 求和给 $e^2$，再乘 $1/(2e)$。$I=e-2$ 的阶乘赋值为 $p-1$，$I=e-2p$ 的阶乘赋值为 $p-3$，二者的单位因子均为 $1/2\bmod p$（R1463 §3）；$p!/p=-1\bmod p$。所以按上面的两个**映射**顺序，真实剩余系数为
$$
 -2e\,B^{p-1}\partial^{p-4}X(\bar P)\quad(e-1),\qquad
 +2e\,B^{p-2}\partial^{p-3}X(\bar P)\quad(e-p).                     \tag{OR.4}
$$
其中第二个是较早的层。以上先由整算子付全部 $p$ 分母，再取模；没有在 $p$ 挠点直接代入无限解析对数。两总深度都小于 $e$ 且非 $p$ 倍。若较早系数非零，或它零而晚系数非零，二项式的 $p$ 次幂首层检验排除相应真实标量单位是当地 $p$ 次幂。于是这两个检测任一非零，§2 的全球有向平面即有维二。两个系数同时零与全平面为零仍在未排分支内。此处没有据有向函数的非零除子或整个单因子谱的秩，宣称指定系数必非零。

## 来源及范围

- [R1457](R1457-original-even-division-translation-and-rational-Tate-residue.md) (ET.2–3)：原偶除法函数在真挠平移下的 $p$ 次幂比。
- [R1463](R1463-original-harmonic-quadratic-translation-and-two-supersingular-layers.md) (HQ.1–3) 及 §3：原全部二次型、同 $Z$ 的全部平移点，以及两个真实标量的 Teich 权和整首层方法。
- [R1437](R1437-original-Mordell-torsion-factor-Hilbert-and-fixed-coefficient.md) §2：整 Teich 参数与不变时间的真实有限系数字典。
- [R1441](R1441-original-high-norm-virtual-units-and-integral-deformation-operator.md) §4：实际整算子 $B$ 及所有 $p$ 分母的支付。
- [R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) (DP.1)：原 $\Psi_p(P)/c_p=\pm Z^p$ 的完整特征零恒等式。

全文纸证，没有执行数学程序。函数域有向分解、原点处的全局平移不变及两个充分的本位检测均已证明；指定四点的检测共同零、全部奇平面为零，以及原完幂的排除仍开放。

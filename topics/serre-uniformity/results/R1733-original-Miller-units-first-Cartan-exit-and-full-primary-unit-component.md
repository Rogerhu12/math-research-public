# R1733：原首 Cartan 退出的实际 Miller 单位及完整对偶单位分量

日期：2026-12-01。会话：Astra-serre-24b8836b-20261126。

**状态：证明同一原曲线的两个全局单位确实实现 R1724 的首退出类；在首退出层为一时，进一步证明一个完整、指定的对偶单位分量在原唯一 p 位的 Kummer 映射为零。尚未证明该消失不可能，主目标仍开。** 本文不把核线上的判别式比替作完整挠点的 Kummer 单位，不从高层范数除以 p 的幂降回首层，也不假设任何变化二次域的类数或椭圆单位指数为 p 单位。

## 1. 同一原曲线、首层及局部域

沿 R1724，设 E/Q 非 CM，p>37，原模 p 像为完整 N_ns(F_p)。本篇另假设 j(E)∈Z，且 E/Q_p 在至多二次扭后有好超奇异约化。后一个条件在原 p≡1 mod12 分支自动成立；其它剩余类只在所述局部范围使用。

取 R1724 已固定的最优整基。令 n≥1 是原表示模 p^n 仍落在同一整非分裂 Cartan 正规化子内的最大层，c∈H¹(Q,W) 是 R1724 的实际非零首退出类。保持
$$
W=\{x\mapsto b x^p:b\in\mathbf F_{p^2}\},\qquad
L_j=\mathbf Q(E[p^j]),\qquad
\Gamma_j=\operatorname{Gal}(L_j/\mathbf Q).
\tag{1733.1}
$$
这里 L_j 是**完整线性**挠点域；R1724 的射影域仍记 M，不与 L_1 混用。

在本局部范围，原 p 进表示的局部像共轭于整非分裂 Cartan 的完整正规化子，故
$$
\rho(G_{\mathbf Q_p})\bmod p^j\ \text{与 }N_j\text{ 共轭，特别同阶}
\quad(j\ge1).
\tag{1733.2}
$$
此处使用 [R1737 §2](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md) 已补全的经典字符证明：R1724 的真实未分歧二次自扭在实际整格给 rank-one O 字符，其标号 Hodge–Tate 权为 0、1；除以同权 Lubin–Tate 字符后是权零晶体字符，故未分歧，整个惯性像满 O×。二次扭对 principal 部不变，对 tame 部为指数 1+(p²−1)/2 的双射；原 Frobenius 补出整个正规化子。初版曾旁引 BFL2026 Lemma 2.20 / Theorem 1.3(i)，现不以该新预印本为证明输入，也没有另选一条全局 CM 曲线。

在上述已固定的最优全局基中，n 的定义给出 j≤n 时的包含 Γ_j⊂N_j；(2) 又给其局部分解群的阶等于 |N_j|，故仅在这些层可以得字面相等。于是对 j≤n，
$$
\Gamma_j=N_j,\qquad
\text{L_j 中恰有一个 p 上方素位 }\mathfrak p_j .
\tag{1733.3}
$$
理由是 G_p 的分解群已经等于整个全局群，并非只从 p 在二次域 K 中惰性推出唯一性。对 j>n，不把局部 Cartan 轴与这个全局基中的轴认作相同；原文 BFL Remark 2.6 的像记号也按共轭理解。

此外，E/L_j 在所有有限非 p 位都有好约化。确实 j 整使原曲线处处潜在好约化；q≠p 的实际有限惯性像是 p′ 群，其模 p 约化单射。该像在 G_{L_j} 上模 p 为一，故在整个 T_p 上为一；再用 Néron–Ogg–Shafarevich。此论证同时包括 q=2,3 的原野惯性，未把它们删掉。

R1724 给出 c 在 G_p 上为上边界，在 G_M∩G_p 上严格为零；它在各非 p 惯性上亦严格为零。故 c|G_{L_n} 定义一个处处未分歧、在 \mathfrak p_n 完全分裂的扩张。以下把它的两个根式直接从原 E[p^{n+1}] 写出。

## 2. 四个实际 Miller 下降值

选择与整基相容的点 P_j,Q_j，满足 pP_{j+1}=P_j、pQ_{j+1}=Q_j，并固定
$$
\zeta=e_p(P_1,Q_1).
\tag{1733.4}
$$
Kummer 指数约定为 \kappa_\zeta(u)(g)=\log_\zeta(g\sqrt[p]u/\sqrt[p]u)。

对 R=P_1,Q_1，取真正的 Miller 函数
$$
f_R\in L_1(E)^\times,\qquad
\operatorname{div}(f_R)=p[R]-p[O].
\tag{1733.5}
$$
对 B=P_n,Q_n，选择 T=T_{R,B}∈E[p]，使
$$
T,\ B+T\notin\{O,R\},
\qquad
u_R(B)=\frac{f_R(B+T)}{f_R(T)}\in L_n^\times .
\tag{1733.6}
$$
最多排除四个 T，故 p>3 时总能选择。四个 T 可以不同。函数的整体乘数在比中消去；改变 T 不改变其 Kummer 类。

采用 Schaefer–Stoll §5 的下降约定 w_p(S)(R)=e_p(S,R)。其函数评价公式给出
$$
\kappa_\zeta(u_R(B))(g)
 =\log_\zeta e_p\bigl(gB_{n+1}-B_{n+1},R\bigr)
 \quad(g\in G_{L_n}).
\tag{1733.7}
$$
这是 [p] 的连接同态与同一 Weil 配对，不是另选任意根式代表。§5 的 good divisor 论证对单个 R 逐坐标使用；本篇的 (B+T)−T 恰是代表 B−O 的实际 degree-zero 除子。为完整比较各自的 T，取对所用全部非零 p 挠点同时 good 的 L_n 有理除子 D′，代表 B−O。记 D_T=(B+T)−T，则 D_T−D′=div h；两除子都避开 R、O，故 h 在这两点为单位。Weil reciprocity 给
$
 f_R(\operatorname{div}h)=\{h(R)/h(O)\}^{p}.
$
因此逐 R 选取的四个实际评价与文献的共同 good-divisor 评价严格给同一 Kummer 类，包含 n=1 时 B、T 自身皆为 p 挠点的情形。若使用将 Weil 配对两槽互换的文献约定，四条同时取逆即可恢复 (7)，不可只改其中一条的号。

写
$$
A(g)=\overline{\frac{\rho(g)-1}{p^n}}
 =\begin{pmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{pmatrix}
 \quad(g\in G_{L_n}).
\tag{1733.8}
$$
由兼容的实际挠点，
$$
\begin{aligned}
\kappa_\zeta u_{Q_1}(P_n)&= A_{11},&
\kappa_\zeta u_{P_1}(P_n)&=-A_{21},\\
\kappa_\zeta u_{Q_1}(Q_n)&= A_{12},&
\kappa_\zeta u_{P_1}(Q_n)&=-A_{22}.
\end{aligned}
\tag{1733.9}
$$

## 3. 离 p 的整单位性：水平截面与垂直部分同时保留

四个数 (6) 都是 \{\mathfrak p_n\}-单位。

固定 L_n 的任一 q≠p 位。在原好约化椭圆概形上，E[p^n] 是有限 étale；两个不同的 L_n 有理挠点的水平截面在特殊纤维仍不同。因此 (6) 中两个评价截面均不与 (5) 的水平零、极截面相交。f_R 在这个光滑模型上的整个除子，除了 p\bar R−p\bar O，只可能再有特殊纤维的一个整数倍 a_q\mathcal E_k。特殊纤维几何不可约，故分子和分母评价恰带同一个 a_q，二者在比值中严格相消。于是
$$
v_{\mathfrak q}(u_R(B))=0\qquad(\mathfrak q\nmid p).
\tag{1733.10}
$$
这付的是字面 S-单位，而不只是赋值模 p 为零的虚单位。也不要求原全局 Weierstrass 方程在 L_n 逐位最小：换模型产生的整体垂直常数同样在比值中消去。

## 4. 同一 anti-Cartan 投影，及真正二维独立性

把原非分裂整 Cartan 写为 Z_p[J]^\times，模 p 时取
$$
J=\begin{pmatrix}0&\delta\\1&0\end{pmatrix},
\quad \delta\in\mathbf F_p^\times\text{ 非平方}.
$$
所有下式指数中的 \delta 取任一整数提升。R1724 删除主轴的实际 d(g)，在 G_{L_n} 上满足
$$
c(g)=\operatorname{pr}_W A(g)
=\frac{A(g)-JA(g)J^{-1}}2
=\begin{pmatrix}x(g)&-\delta y(g)\\y(g)&-x(g)\end{pmatrix},
$$
$$
x=\frac{A_{11}-A_{22}}2,\qquad
y=\frac{A_{21}-\delta^{-1}A_{12}}2 .
\tag{1733.11}
$$
定义两个原下降值的乘积
$$
U_0=u_{Q_1}(P_n)\,u_{P_1}(Q_n),\qquad
U_1=u_{P_1}(P_n)^\delta\,u_{Q_1}(Q_n).
\tag{1733.12}
$$
则
$$
\kappa_\zeta(U_0)=2x,\qquad
\kappa_\zeta(U_1)=-2\delta y .
\tag{1733.13}
$$
原主轴包含 cyclotomic determinant 的首位，已经在 (11) 删除；没有把全部 A 当成 c。

c|G_{L_n} 的像确为整个 W。一个直接证明是 H¹(N_n,W)=0：令
$$
P_n^{\rm cong}=(1+p\mathbf Z_{p^2})/(1+p^n\mathbf Z_{p^2}),
$$
则 N_n/P_n^{cong}=N_1，后者阶素于 p；主同余群在 W 上平凡。Cartan 的 Teich 部分通过共轭在 P_n^{cong} 上平凡，而在 W 上没有不变量。因此
$$
\operatorname{Hom}(P_n^{\rm cong},W)^{N_1}=0,\qquad
H^1(N_n,W)=0.
\tag{1733.14}
$$
若 c 的限制为零，膨胀—限制序列迫其来自这个零群，违背首退出非零。其限制像又为 \Gamma_n 稳定子模，W 不可约，所以像全 W。于是 (13) 是两个线性独立的 Kummer 类。特别地，这里没有以两个函数的形式不同代替独立性。

等价地，R1724 的实际扩张 \mathcal L/M 在 p 完全分裂，而 L_n/M 在 p 的分解群是全部 Galois 群。因此
$$
\mathcal L\cap L_n=M,\qquad
[\mathcal L L_n:L_n]=p^2.
\tag{1733.15}
$$
(13) 的两个坐标切出的恰是这个同一扩张。

## 5. 中央整运输把 S-单位改成全局单位，保持原类

选 a∈F_p^\times，a²≠1；令 \sigma_a∈\Gamma_n 为原 Teich 标量 [a]I，并选整数 b，使 b(a²−1)≡1 mod p。

两个类 (12) 的 \Gamma_n 轨道组成
$$
\mathscr U_n\simeq V:=W^*(1)
\subset L_n^\times/(L_n^\times)^p .
\tag{1733.16}
$$
具体地，R1724 的 c 在 G_{L_n} 上是 Galois 等变映射到 W，把其两个线性对偶和 \mu_p 的实际作用同时保留，正得到 V。标量在 W 上作用平凡，在 \mu_p 上按 determinant 作用，所以
$$
[\sigma_a U_i]=a^2[U_i]\quad\text{于 }L_n^\times/(L_n^\times)^p .
\tag{1733.17}
$$
尤其这里是 a²，不是 a^{-2}；只平均核线会丢掉这一角色。

置
$$
\varepsilon_i=\left(\frac{\sigma_a(U_i)}{U_i}\right)^b
\qquad(i=0,1).
\tag{1733.18}
$$
(10) 给离 p 赋值零；(3) 的唯一 p 位由 \sigma_a 固定，故在该位分子分母的**整数赋值**也完全相同。因而
$$
\varepsilon_i\in\mathcal O_{L_n}^\times,\qquad
[\varepsilon_i]=[U_i].
\tag{1733.19}
$$
不需要选择一个全局 p 素元，亦没有从估值为 p 倍擅自抽根。

由于 c|G_p 是上边界，且 G_{L_n} 在 W 上作用平凡，其在 G_{L_n}\cap G_p 上严格为零。结合 (13)、(19)，
$$
\varepsilon_i\in (L_{n,\mathfrak p_n}^\times)^p,\qquad
\mathcal L L_n
 =L_n\bigl(\sqrt[p]{\varepsilon_0},\sqrt[p]{\varepsilon_1}\bigr).
\tag{1733.20}
$$
右边两个单位全局模 p 次幂独立，局部却都是 p 次幂；所得 p² 扩张处处未分歧且在 p 完全分裂。本文用“p-primary”时专指这一较强的局部 p 次幂条件，避免与只要求 Kummer 扩张在 p 未分歧的另一用法混淆。

## 6. n=1：完整 V 单位分量被原局部 Kummer 映射杀掉

现在且仅在本节设 n=1。令 L=L_1、\Gamma=N_1，|\Gamma|=2(p²−1)，素于 p。V 不是仅一个残余标签：它有如下明确的整 Teich 提升。把 Z_{p²} 看成 rank-two Z_p 模，对 Cartan \gamma∈F_{p²}^\times 和反射 s 定义
$$
\gamma\cdot v=[\gamma]^2v,\qquad s\cdot v=-\sigma(v).
\tag{1733.21}
$$
这给 rank-two 的绝对不可约整表示 \mathcal V，其约化正是 W^*(1)。两 Cartan 特征为 [\gamma]² 与 [\gamma]^{2p}，不相等；其迹属于 Z_p。相应中心幂等元
$$
e_{\mathcal V}
 =\frac2{|\Gamma|}\sum_{g\in\Gamma}
       \operatorname{tr}_{\mathcal V}(g^{-1})\,g
 \in\mathbf Z_p[\Gamma]
\tag{1733.22}
$$
是整的，并在模 p 下仍是同一绝对不可约 V 的块。

L 没有实嵌入。Dirichlet 单位定理的 Galois 模版本给出
$$
(\mathcal O_L^\times/\mu(L))\otimes\mathbf Q_p
 \simeq
 \ker\!\left(\mathbf Q_p[\Gamma/\langle c_\infty\rangle]
                      \xrightarrow{\ \mathrm{augmentation}\ }\mathbf Q_p\right).
\tag{1733.23}
$$
复共轭在 \mathcal V 上有一维不动子空间（其迹为零、平方为一）。由 Frobenius reciprocity，\mathcal V 在 (23) 中的重数准确为一，故
$$
\operatorname{rank}_{\mathbf Z_p}
 e_{\mathcal V}\bigl((\mathcal O_L^\times/\mu(L))
                         \otimes\mathbf Z_p\bigr)=2.
\tag{1733.24}
$$

根单位不会增加这个块。阶素于 p 的根单位在模 p 单位群中消失；L 不含 \mu_{p²}，因为 [L:Q] 素于 p，而 \mu_p 的作用是一维 determinant 角色，不能含绝对不可约二维 V。因此
$$
\dim_{\mathbf F_p}e_V
       \bigl(\mathcal O_L^\times/(\mathcal O_L^\times)^p\bigr)=2.
\tag{1733.25}
$$
这里从 (24) 到 (25) 使用原整数自由单位格及整幂等元，未拿有理秩直接代某个不饱和的有限单位子群。单位模 p 次幂到 L^\times/(L^\times)^p 单射：若一个单位是域中的 p 次幂，其根的所有赋值也为零。

(19) 的两个类独立且张成 V，故它们正好张满 (25) 的**整个**单位块。由 (20) 得
$$
\boxed{\quad
 e_V\bigl(\mathcal O_L^\times/(\mathcal O_L^\times)^p\bigr)
 \longrightarrow
 L_{\mathfrak p}^\times/(L_{\mathfrak p}^\times)^p
 \quad\text{是零映射。}\quad}
\tag{1733.26}
$$
唯一 p 位使该映射 \Gamma 等变。这个结论比只知道原 Cl(M)/p 有 W 商更具体：任何一个在同一 V 单位块上具有非零局部 Kummer 值的**真实全局单位**，都会排除 n=1 的该原曲线。但本文尚未给出这样一个单位。

## 7. 可消费范围与未付一步

本篇已经给出 (6)、(12)、(18) 的有限精确构造，逐步支付它们与同一个 c、同一个 \mathcal L、同一个 p 位的关系。可直接用原曲线的函数域、原四个挠点下降值与指定局部域检验；没有重定义退出层。

当 n>1，(19)–(20) 仍成立，且两个实际单位仍独立。此时 |\Gamma_n| 含 p，不能照抄 (22)–(26)，也不能把从 L_n 到 L_1 的范数除以 [L_n:L_1] 来宣称已有首层单位代表。其整下降、可能的 capitulation 及变化基域的单位指数必须另证。

同样，核线的 Vélu 判别式比中央作用平凡，虽能给真实的线域单位，却不是 (16) 的完整 V 角色。固定 K=Q(√−3) 或 Q(i) 的 Robert、Gras、Weston 或 Tsuji 单位输入，未经同一基域、字符及整范数比较不能代入 (26)。下一需要支付的是原 V 单位块的一个非零局部值，或对高层 (20) 的实际整下降/指数约束。本文没有把普通类数或单位指数可被 p 整除当作矛盾。

## 来源与核验

- R1724：原 n、c 的非零、W 不可约、p 处上边界与整数 j 时的实际 \mathcal L/M。
- E. F. Schaefer–M. Stoll, *How to do a p-descent on an elliptic curve*, Trans. AMS 356 (2004), 1209–1231；[作者长版本](https://www.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf)，§5 明确 w_\theta(R)(P)=e_\theta(R,P)、div f_P=p[P]−p[O] 与 good divisor 评价；§2 保留中央标量和 determinant 的作用。本文已亲读这些原段。
- M. Bisatt–L. Furio–D. Lombardo, [arXiv:2603.04021](https://arxiv.org/abs/2603.04021)，Lemma 2.20 / Theorem 1.3(i) 的实际局部整像；R1724 已亲核 Volkov 的原自扭及积分格，本文仅补使用同局部满像。
- (10)、(11)–(20)、(21)–(26) 均为上文纸面推导。未运行新的数学探针，未修改主仓库。


## 终核记录

冻结稿 d64399b9c42b0bba4dfe6dead5c9b43340ad8e2b 经 O1 全文独审，O2 对主体及 §6 的整格、根单位和满维步骤独审通过；root 全文终核，并亲读 Schaefer–Stoll 作者长版本 §5 的 Weil 配对次序、good divisor 评价，以及 BFL arXiv:2603.04021v2（2026-06-08）的 Remark 2.6、Lemma 2.20 和 Theorem 1.3(i)。局部分类也与同会话已读 Volkov 原 Proposition 2.7 及整数格来源一致。

root 修正了 (2) 的固定基范围：任意层仅声称局部像共轭于 N_j，只有 j≤n 用包含与同阶推出全局基中的相等；首退出之后不偷同步两轴。另按独审补共同 good 除子与 Weil reciprocity，保四个实际 T 的全部 Kummer 符号。

四 Miller 值在非 p 好模型上的水平截面不交、垂直纤维系数在比中相消，支付的是整数赋值严格为零。anti-Cartan 投影删除主轴，H¹(N_n,W)=0 支付两个实际类的独立性；中央角色为 a²，使唯一 p 位的整数赋值消掉而同一类不变。n=1 的整 Teich 幂等元、复共轭固定维一和根单位无 V 块逐项核实，故所得确为整个 V 单位块的局部零映射。n>1 未作积分下降或范数除 p。全文纸证，无数学程序；仍须对原指定单位块付一个非零局部值或其它真正矛盾。

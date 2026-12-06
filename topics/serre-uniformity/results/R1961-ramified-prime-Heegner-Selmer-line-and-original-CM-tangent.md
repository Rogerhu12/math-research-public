# R1961：同一分歧素数的 Heegner 一点 Selmer 群与实际 CM 切向和

2026-12-06，Astra-serre-272e3495-20261206。接续 [R1959](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md) 的原低权曲线及同一个 p 位。一般两辅助素数 Euler 互反已在 [R1957](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md) 登记；本条支付的是变化二次域判别式中的同一个 p、两套固定小水平、真实未除类数的点迹及其一阶局部化。下文 H 是 D 的 Hilbert 类域，与 R1957 的 H₃p 区别。

令 \(p\equiv11\bmod12\) 为充分大的素数，\(D=\mathbf Q(\sqrt{-p})\)，\(K=\mathbf Q(\sqrt{-3})\)，
\[
 E:y^2=x^3+4,\qquad E^{(-p)}:y^2=x^3-4p^3 .
\]
\(E\) 的导子是 \(108=2^2 3^3\)，CM 角色为 \(\psi_0\kappa_4\)：将 \(y^2=x^3+1\) 经 \((x,y)\mapsto(\sqrt[3]4\,x,2y)\) 送到 \(E\)，得到这个算术 Kummer 扭。\(L(E,1)>0\) 在下段直接证明，不使用数值中央值或尚未登记的周期公式。导子也能直接由角色核验。对 primary 的 \(a\equiv1\bmod3\)，有 \(\psi_0\kappa_4((a))=u(a)^2a\)，其中 \(u(a)\in\mu_3,\ u(a)\equiv a^{-1}\bmod2\)。任意素于六的生成元只须以其模三指定的唯一六次单位改成 primary，所以有限导子整除 \((6)\)。固定 primary 后的二处 \(u^2\) 非平凡，二部分恰为 \((2)\)。令 \(s=\sqrt{-3}\)，另取任意 \(b\equiv1\bmod2,\ b\equiv\zeta_3\bmod3\)，则 primary 生成元为 \(\zeta_3^{-1}b\) 且此时 \(u=\zeta_3\)，故 \(\psi_0\kappa_4((b))/b=\zeta_3\)。这就在 \(1+s\mathcal O_{K,3}\) 上非平凡，三部分恰为 \((s^2)\)。CM 诱导的水平是 \(3\operatorname{Nm}(6)=108\)。固定曲线及极小判别式可交叉核对 [108.a2](https://www.lmfdb.org/EllipticCurve/Q/108/a/2)。固定母曲线的非零性可完全直接核验。令 \(f(\tau)=\sum_{n\ge1}a_n e^{2\pi i n\tau}\) 为 \(E\) 的正规权二新形式。两处加性给 \(a_n=0\) 当 \((n,6)>1\)，CM 惰性给 \(a_5=0\)，Hasse 界及 Hecke 递推给 \(|a_n|\le d(n)\sqrt n\le2n\)。对 \(y\ge1/\sqrt{108}\)，置 \(x=e^{-2\pi y}<11/20\)，于是
\[
 \left|\frac{f(iy)}x-1\right|
 \le 2\left(7x^6+\frac{x^{10}(11-10x)}{(1-x)^2}\right)
 \le \frac{1088891740211}{2073600000000}<1 .
\]
这里只把唯一可能的 \(n=7\) 项单列，其余项从 \(n=11\) 起作几何级数估计。因此 \(f(iy)>0\) 于整个积分尾区间。Fricke 对合在固定点 \(i/\sqrt{108}\) 的权二乘子为 \(-1\)，而该点的 \(f\) 非零，故 Fricke 本征号为 \(-1\)，完成函数根号为 \(+1\)。Mellin 积分折半给
\[
 L(E,1)=4\pi\int_{1/\sqrt{108}}^\infty f(iy)\,dy>0.
\]
在 CM 域 \(K\) 上，\(\operatorname{End}_K(E)=\mathcal O_K\)，其 Hecke 中央值等于这个非零值。由 [Burungale–Flach，Theorem 1.2](https://arxiv.org/pdf/2206.09874#page=6) 的秩零部分，\(E(K)\) 有限，尤其 \(E(\mathbf Q)\) 秩零。这只用于固定母曲线。以下证明
\[
 L'(E^{(-p)},1)\ne0
 \ \Longrightarrow\
 \dim_{\mathbf F_p}\operatorname{Sel}_p(E^{(-p)}/\mathbf Q)=1,\qquad
 \Sha(E^{(-p)}/\mathbf Q)[p]=0 .                              \tag{1}
\]
实际上下面构造的 Hilbert 类群真迹直接生成这个一点群。所用 \(p\) 与 \(D\) 的判别式相同。对变动扭无须假设 BSD 精确公式、二逆定理或有理点在 \(\mathbf Q_p\) 非 \(p\) 倍。后者亦未由 (1) 推出。

## 1. 两种固定的模参数和生成指数

三在 \(D\) 分裂。二分裂时取 \(X_0(108)\)，在两个处分裂环面均沿其两本征线取水平 cyclic 标记。二惰时取同一个固定有理模曲线 \(X\)，其二处紧子群为 \(\mathrm{GL}_2(\mathbf Z_2)\) 中 \(\mathbf F_4^\times=C_3\) 的原像，三处为 \(K_0(27)\)，其它处极大。此处须取 Cartan 本身。\(E\) 二处为深零尖型：其 CM 域二处未分歧，CM 角色在剩余 \(\mathbf F_4^\times\) 上为非平凡三次角色（相较 \(\psi_0\) 的二部分，乘 \(\kappa_4\) 后仍为非平凡三次角色），在 \(1+2\mathcal O_{K,2}\) 上平凡。因此准确的二级有限尖表示是 \(\mathrm{GL}_2(\mathbf F_2)=S_3\) 的一维符号。在 \(C_3\) 上它平凡，且 \(D_2^\times=\mathbf Q_2^\times\mathcal O_{D,2}^\times\)，沿这条线的 normalized toric 矩阵元在整个局部环面恒一。三处分裂环面取新向量；其 Kirillov 的 \(W(\operatorname{diag}(a,1))\) zeta 积分等于 \(L(1/2,\pi_3)\ne0\)，给分裂 toric 泛函。在二分裂支也可同用分裂处的新向量。

两曲线各固定到 \(E\) 的非零有理模参数 \(\varphi\)。在二惰支，\(D_2=\operatorname{diag}(2,1)\) 给 \(D_2^{-1}K(2)D_2=K_0(4)\)，所以在满二上由原新形式取得该有理商；向 \(C_3\) 取三个共轭之和使商降到上述 \(X\)，因符号在 \(C_3\) 平凡而所得商非零。在 \(X\) 可取有理尖：在三层取 \(\infty\)，二 Cartan 在三个满二尖上传递，二次标记根单位有理。亦可直接用一个固定有理尖除子归零。乘一固定整数后所有尖均映到零，由 Manin–Drinfeld；该乘法以后固定。两种标记均包含相应 \(\widehat{\mathcal O}_D^\times\)，故相应 CM 点 \(x_1\) 定义于 \(D\) 的 Hilbert 类域 \(H\)。置 \(P=\mathrm{Tr}_{H/D}\varphi(x_1)\)。

取 Gross–Zagier 的**未除类数**的点迹归一。由于 \((108,p)=1\)，Cai–Shu–Tian 定理 1.5 后 special case 1 给
\[
           \widehat h(P)\asymp \sqrt p\,L(E,1)\,L'(E^{(-p)},1) .       \tag{2}
\]
常数至多随固定的两种二标记变化。具体，三及其余未经改动的素位用适配的新向量。惰二处也可用定理 1.6 仅改变二向量；上述 toric 系数非零，且 \(D_2\) 与紧子群仅一种，产生固定非零比值。单位指数为一，\(c=1\)，两种曲线和参数的度、Petersson 范数固定。对角 \(\mathbf Q\) 类群平凡，定理中的 \(P_\chi^0\) 是这里的整个类群和，不含 \(h(D)^{-1}\)。所需不定四元数是 \(M_2(\mathbf Q)\)：有限处上述 toric 泛函均非零，未分歧处用球形向量（在分歧的 \(p\) 处 \(a_p(E)=0\)，单位 coset 的矩阵元一、额外奇赋值 coset 为零）；无穷处用权二离散列的 Heegner 导数。也可按未分歧二次诱导在二处具有偶数导子直接核有限根号条件。[Cai–Shu–Tian, Theorems 1.5–1.6, §2.3](https://arxiv.org/pdf/1408.1733)。

曲线 \(E^{(-p)}\) 的导子为 \(108p^2\)。凸性及中心附近 Cauchy 界给 \(L'(E^{(-p)},1)\ll_\epsilon p^{1/2+\epsilon}\)，故 \(\widehat h(P)\ll_\epsilon p^{1+\epsilon}\)。当假设成立，(2) 又给 \(P\) 非挠。固定 \(E\) 上代数次数至多二的非挠点有统一正的规范高下界，由 Northcott。因而对充分大 \(p\)，该 \(P\) 在 \(E(D)\) 本身非 \(p\) 倍，否则其高至少是固定正数乘 \(p^2\)。此处无须先知道 \(E(D)\) 秩一。又 \(P+cP\in E(\mathbf Q)\) 是挠点，且 \(E(D)[p]=0\)（见下节），故其非零 Kummer 类 \(A\) 在复共轭 \(c\) 下为负。

## 2. 同一分歧 \(p\) 的局部条件和两级导数

写 \(V=E[p]\)，\(L=D(E[p])\)。\(\operatorname{Gal}(L/D)\) 阶素于 \(p\)，因为 CM 射影及标量像落在非裂 Cartan 正规化子。\(D\ne K\)，其 \(G_D\) 包含交换两个 CM 本征线的元素；又 \(E\) 在 \(p\) 好超奇异，未分歧二次 CM 域上的 \(p\) 进模是高度二 Lubin–Tate 模（差未分歧扭）。因此惰性剩余像在 \(\mathbf F_{p^2}^\times\) 为满，对 \(DK\) 限制后至少含指数二子群。两本征角色在此子群不同。故 \(V\) 在 \(G_D\) 绝对不可约，交换代数是 \(\mathbf F_p\)。

对互异的有理辅助素数 \(q\)（均同时惰于 \(D,K\)，且 \(q\equiv-1\bmod p\)）的平方自由积 \(n\)，记 \(H[n]\) 为 \(D\) 的导子 \(n\) 环类域。保持二、三结构不动，在每个新 \(q\) 取邻接的 cyclic \(q\) 商，得到真的 \(x_n\in X(H[n])\)，令 \(P_n=\varphi(x_n)\)。因为 \(q\) 惰，\(q+1\) 个商全部垂直；源的自同构只有 \(\{\pm1\}\)，环类相对群 \(T_q\simeq C_{q+1}\) 传递作用，故
\[
 \mathrm{Tr}_{H[nq]/H[n]}P_{nq}=a_q(E)P_n=0.
\]
此外在任何一个指定 \(q\) 位，\(\widetilde{P}_{nq}=\mathrm{Fr}_q\,\widetilde{P}_n\) 且对各共轭均成立。源在 \(q\) 超奇异，唯一秩 \(q\) 子群为 Frobenius 核，原二、三标记沿 Frobenius 运输；两模曲线与 \(\varphi\) 定义在 \(\mathbf Q\)。固定尖归零确保迹等式是点等式。

取 \(T_q=\langle t_q\rangle\)，\(D_q=\sum_{i=1}^q i t_q^i,\ D_n=\prod_{q\mid n}D_q\)。环类群正合列给 \(\operatorname{Gal}(H[n]/H)=\prod_{q\mid n}T_q\)。每个 \(H[n]/D\) 在 \(p\) 未分歧，故仍有上面的非标量惯性，尤其 \(V(H[n])=0\)。由 \((t_q-1)D_q=q+1-\sum_{t\in T_q}t\)，上层 \(\delta(D_nP_n)\) 唯一下降为 \(H^1(H,V)\) 的类，再 corestrict 到 \(H^1(D,V)\)，记此类 \(z(n)\)。\(z(1)=A\)。
在原分歧的 \(p\) 位，\(H[n]/D\) 的分解度至多二：\(\mathfrak p=(\sqrt{-p})\) 的理想平方 \((p)\) 由有理标量给出，在每个这样的环类群中平凡。故限制/核限制将点 Kummer 条件从上层下降，虽然 \(p\mid d_D\)。二、三处潜好加性，且 \(D\) 在二、三不分歧，\(V^{I}=0\)：非平凡有限惯性行列式一，\(p\) 不整除其阶，任一非平凡元素无特征值一。因此当地 \(H^1(D_v,V)=0\)（局部 Euler 公式及自对偶）。其它非 \(np\) 的好处由未分歧下降。于是所有 \(z(n)\) 在 \(q\mid n\) 以外都是有限类。

新的 \(q\) 在 \(H[n]/D\) 完全分裂，因为 \((q)\) 为有理主理想；\(D_w/\mathbf Q_q\) 未分歧二次。在此 \(V\) 平凡，且 \(\mathrm{Fr}_q^2=[-q]\) 于特殊纤维。有限、奇异值均用 \(V\) 表示，分别在 \(\mathrm{Fr}_{q^2}\) 及映到 \(t_q\) 的驯惯性上取值。则
\[
 \partial_w z(nq)=\mathrm{Fr}_q\,\mathrm{loc}_{w,f}z(n)         \tag{3}
\]
至多同时调整惯性生成元的非零标量。为核真值，设 \(X=D_nD_qP_{nq},Y=D_nP_{nq}\)，则 \((t_q-1)X=(q+1)Y\)。取 \(pR=X\)，对映到 \(t_q\) 的惯性 \(\tau\)，降类的奇异值是 \(\tau R-R-[(q+1)/p]Y\)，约化后只余最后一项；其负号与有限值的 \([-(q+1)/p]\) 相同，后者由 \(\mathrm{Fr}_{q^2}=[-q]\) 及 \(\widetilde E(\mathbf F_{q^2})=E[q+1]\) 给出。共轭后仍在同一 \(w\) 约化，类群迹与 \(\mathrm{Fr}_q\) 相容。这也适用 \(p^2\mid q+1\)。详细的惯性 cocycle 计算可对照[R1957 的原 Weber Euler 部分](R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)。

## 3. 互反和 Selmer 的准确维数

令 \(c\) 为复共轭。在 \(q\) 处若 \(c\) 搬运辅助素位，改取代表同一 \(\operatorname{Gal}(D/\mathbf Q)\) 陪集的算术 Frobenius；在全局上同陪集对 \(H^1(D,V)\) 的作用相同。它在有限值上的作用是其在 \(V\) 上的 Frobenius，在奇异值上则多乘 \(q^{-1}\equiv-1\)，源于对驯惯性的共轭。故在 (3) 两边，有限值的 \(c\) 号和奇异值的 \(c\) 号互换。我们可以直接把每个 \(z(n)\) 投到符号 \(-(-1)^{\omega(n)}\)；(3) 在投影后照旧成立。此法不依赖选定 Atkin–Lehner 和类群代表后的点级复共轭公式。

若 \(b_i\) 是互相 \(\mathbf F_p\) 独立且分别有 \(c\) 号 \(\epsilon_i\) 的全局类，因 \([L:D]\) 素于 \(p\)，它们限制到 \(G_L\) 给独立同态 \(f_i:G_L\to V\)。联合像是全部 \(V^r\)：它是半单 \(\operatorname{Gal}(L/D)\)-子模，\(\operatorname{End}(V)=\mathbf F_p\)，任何真子模会造成原同态的非零线性关系。可任选 \(v\in G_L\) 的各 \(f_i(v)\)，再以 Chebotarev 对有限正规闭包的 \(cv\) 选择具体上方素位。所得 \(q\) 同时惰于 \(K,D\)（\(K\subset\mathbf Q(E[p])\)），且 \(q\equiv-1\bmod p\)。在 \(D_w\) 的 Frobenius 值是
\[
           f_i((cv)^2)=(1+\epsilon_i c)f_i(v).
\]
所以各处所需的同号特征线的零或非零值可分别指定，且可避开有限多个素数。

先若有非零正号 Selmer 类 \(b\)，选 \(q\) 使 \(A,b\) 的有限值均非零。正号投影的 \(z(q)\) 由 (3) 有非零奇异值，在 \(V\) 中位于负线；\(b\) 的有限值位于正线。两条线由 Weil 配对完美互配，因为 \(\det c=-1\)。在 \(D\) 唯一的 \(q\) 位局部 Tate 配对非零，其余均为有限类互配零，违背全局互反。因此正号 Selmer 为零。

再若负号有独立于 \(A\) 的类 \(b\)，先取 \(q_1\) 使 \(A\ne0,\ b=0\) 于该处，得正号 \(z(q_1)^+\ne0\)。它与 \(b\) 符号不同，故独立；再选 \(q_2\ne q_1\) 使两者均非零。由 (3)，负号 \(z(q_1q_2)^-\) 在 \(q_2\) 奇异且与 \(b\) 互配非零，在 \(q_1\) 则 \(b=0\)，又矛盾。故 \(\operatorname{Sel}_p(E/D)=\mathbf F_p A\)。因 \(p>2\)，二次限制/核限制及点有限条件给其负空间正是 \(\operatorname{Sel}_p(E^{(-p)}/\mathbf Q)\)。非零 \(A\) 是点 Kummer 类，故得 (1)。当 \(L'(E^{(-p)},1)=0\) 时，本文无结论；当 (1) 成立时，确定这个唯一类在变动 \(p\) 位是否为零仍是另一项条件。



## 4. 分歧 CM 迹在真 \(p\) 位的一阶有限和

以下给出不用预知 \(L'\) 的充分条件。令 \(s=\sqrt{-p}\) 并固定一个 \(D\) 的 \(p\) 进嵌入，所有 CM 点使用同一复乘型。在 \(H\) 的 \(p\) 位的完备为 \(D_p\)，因为 \(\mathfrak p=(s)\) 在 Hilbert 类群平凡。按 §1 所用的那一条水平取向，逐个 \(b\in\mathrm{Pic}(\mathcal O_D)\) 记
\[
  \bar x_b=(\bar{\mathcal E}_b,\text{原水平标记}),\qquad
  \Pi_b=\iota_b(s)\in\operatorname{End}(\bar{\mathcal E}_b).
\]
点和复乘作用可先无歧扩张取细模模型。增加固定的素于 \(6p\) 的刚性标记也只作无歧提升，或遇二次自扭时先在未歧常数上更换模型；下面在几何点上不依赖这些选择。确切地，可先用好约化的带标扭：\(\mathcal O_D^\times=\{\pm1\}\)，CM 椭圆曲线在完成域上若需二扭而后取得好约化，始终保持同一个粗模 Heegner 点；也可直接在固定满级的有限 étale 细模图上读普遍椭圆曲线。曲线 \(X_0(27)\) 没有三类或二类椭圆稳定点（\(9\mid27,\ 3\equiv3\bmod4\)），所以 \(\{\pm1\}\) 以外的自同构在给定标记上不存在。

令 \(U_b=H^1_{\rm dR}(\bar{\mathcal E}_b)\)、\(F_b=H^0(\bar{\mathcal E}_b,\Omega^1)\subset U_b\)。该点超奇异，\(\Pi_b\) 为纯不可分度 \(p\) 同源，且 \(\Pi_b^2=[-p]\)。故其拉回有
\[
      \ker(\Pi_b^*)=\operatorname{im}(\Pi_b^*)= F_b .
\]
的确，一步相对 Frobenius 在 de Rham 上秩一（共轭滤过），在微分上为零；上述平方零给出像和核相等。余下的几何同构不改这两性质。由此有**具体的切向**
\[
 v_b=(\Pi_b^*:U_b/F_b\longrightarrow F_b)^{-1}\in
       \operatorname{Hom}(F_b,U_b/F_b)=T_{\bar x_b}X ,
\]
最后是 Kodaira–Spencer（标记阶素于 \(p\)）。取 \(E\) 的同一固定不变微分 \(\omega_E\)，设
\[
 \mathcal T_p=\sum_{b\in\operatorname{Pic}(\mathcal O_D)}
                  (\varphi^*\omega_E)_{\bar x_b}(v_b).         \tag{4}
\]
同一最优嵌入的方向必须保留。可以从任一已固定的相容 CM 种子出发，逐个用代表 \(b\) 的素于 \(6p\) 的整理想在特纤维取 \(\mathcal O_D\)-线性的理想同源，并运输二、三处的标记；这些操作与 CM 同源的约化可交换，恰产生 (4) 所索引的全部项。等价地选一个固定取向的 Deuring 最优嵌入并依同样的理想作用取其类群轨道；带 \(\mathcal O_{D,p}\) 的特殊 \(p\)-可除群是 height-one formal \(\mathcal O_{D,p}\)-module，对给定两种 CM 型中的一种有其 canonical 抬升。不同嵌入只按定义的整个轨道计数；不能忘掉标记直接把所有几何超奇异 \(j\) 加一次。将整条轨道的 CM 型换为共轭至多改变共同切向符号。

为证 (4) 的局部意义，取 \(R=\mathcal O_{D_p}/(p)=\mathbf F_p[s]/s^2\)，可相应扩未歧常数。以恒定特纤维为原点，Grothendieck–Messing 给在此双数环上的椭圆变形配以提升的 Hodge 线。Hodge 晶体在 \(R\) 上为 \(U_b\otimes R\)，特纤维的 \(\Pi_b\) 作用就是 \(\Pi_b^*\otimes1\)。对 \(0\ne u\in F_b\)，写提升线为 \(\langle u+s w\rangle\)，\(w\bmod F_b\) 唯确定。真实 CM 抬升在微分上把 \(s\) 送到 \(s\)（若取共轭型则全部同时送到 \(-s\)），故 \(\Pi_b^*w=u\)。它给出的正是 \(s v_b\)。惯性共轭 \(\tau\) 固定留数而把 \(s\) 变号，故 \(x_b-\tau x_b\) 的一阶切向为 \(2s v_b\)，这里的差是同一光滑局部环中两个截面的切向差。映到 \(E\) 再按群律相加，每项约化相同并已相消，得
\[
       \frac{\log_{\omega_E}((1-\tau)P)}{2s}\bmod s
                          =\mathcal T_p                         \tag{5}
\]
（共同 CM 型的另一号给负号）。在反不变子群上约化属二挠，因惯性在留数上平凡；\(2\) 是 \(p\) 单位。形式对数在这个二次分歧域的正深 \(1/2\) 上为等距整同构，且反不变正深格是 \(s\mathbf Z_p\)。因此 \(\mathcal T_p\ne0\) 当且仅当实际反点 \((1-\tau)P\) 局部非 \(p\) 倍，完备层与 §1 的原迹点只差可逆标量。式 (5) 也给 (4) 落在 \(\mathbf F_p\)。

特别，若 (4) 非零则 \(P\) 非挠（局部无 \(p\) 挠），由 (2) 即得 \(L'(E^{(-p)},1)\ne0\)。§§1–3 接着给 \(t=1,z=0\)，其中 \(t,z\) 沿[R1959 的两条真 Kummer 线及 Poitou–Tate 公式](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)。所以真正的 \(S_{\bar\alpha}=0\)。反之，在已知 \(L'\ne0\) 的支上，该稿的 Poitou–Tate 公式及这里 \(P\) 生成 Selmer 给
\[
       S_{\bar\alpha}=0\quad\Longleftrightarrow\quad
       \mathcal T_p\ne0 .
\]
这个模 \(p\) 的有限和未证明处处非零；若 \(L'\) 未知且该和为零，也尚不能由它判断原类群条件。晶体变形与 CM 专化的参考为 [Grothendieck–Messing 的曲线变形阐述，Theorem 2.4](https://math.nyu.edu/~tschinke/books/cmi-chai-oort/CMIPchaioort.pdf)、[Cornut–Jetchev，Liftings of reduction maps for quaternion algebras](https://webusers.imj-prg.fr/~christophe.cornut/papers/liftings.pdf)。



## 5. 结论范围与仍未支付的输入

本条的条件结论是：对全部充分大 \(p\equiv11\pmod{12}\)，解析秩一使上述实际点迹生成 \(\operatorname{Sel}_p(E^{(-p)}/\mathbf Q)\)，因而代数秩为一且其 \(\Sha[p]\) 为零。无条件的有限证书是保留全部原二、三标记与 CM 方向的 \(\mathcal T_p\ne0\)；它同时给解析秩一、原点的局部非 \(p\) 倍及 R1959 对偶槽零。这里的阈值只来自两条固定模参数、固定尖点挠的分母与统一高度比较，未随变化的 \(D\) 另选阈值。

本文没有证明 \(\mathcal T_p\) 对每个此类 \(p\) 非零，没有把 R1959 的一维二 Selmer 群当成解析秩一，也没有用这个分支宣称全部非 CM 原曲线的 Serre 一致性完成。继续处理原指定素位的 Sha 与周期整数归一。

# R1964　全部原异常素数上的同一虚二次范数与整 Brauer 类

2026-12-06，Astra-serre-272e3495-20261206。以下范数等式同时适用于两个模四同余类、两个实分支和任意有理 \(j\)。文末给出无穷多个 \(p\) 上同一整族范数条件都保留的 adelic 开集。绝对异常素数上界及无界反例族仍未得到。

## 1. 定理

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 为异常素数，\(J=j(E)=a/b\) 为既约分数，\(b>0\)。沿用 R1、R5，取真正的非分裂 Cartan 正规化子，令 \(\varepsilon\) 为其商二次角色，\(K\) 为对应虚二次域，\(d_K<0\) 为其基本判别式。写 \(\delta_2\) 为 \(G_{\mathbf Q}\) 在原三个非零二挠点上的置换号。定义
\[
 L_E=\mathbf Q\!\left(\sqrt{d_K\,|J-1728|}\right),\qquad
 \xi=\chi_{L_E}=
 \begin{cases}
 \varepsilon\delta_2,&J>1728,\\
 \chi_{-4}\varepsilon\delta_2,&J<1728 .
 \end{cases}                                                     \tag{1}
\]
确有 \([\Delta(E)]=[J-1728]\)，因为 \(J-1728=c_6^2/\Delta(E)\)。非 CM 假设排除 \(J=0,1728\)。若 \(p\equiv1\bmod4\)，R1927 给出 \(L_E=\mathbf Q(\sqrt{-r})\)，其中 \(r=\operatorname{sf}(b)>0\) 为分母的无平方因子代表。另一同余类用 (1)，无须预知 \(K\) 的判别式。

对 **每个** 素数 \(\ell>3,\ \ell\equiv3\bmod4,\ \ell\ne p\)，置 \(M=\mathbf Q(\sqrt{-\ell})\)，\(d=-\ell\)。对每个 \(p\mid f\) 且满足
\[
 v_2(f)=\begin{cases}0&J>1728,\\1&J<1728\end{cases}                \tag{2}
\]
的正整数 \(f\)，令 \(H=H_{df^2}\) 为该阶的首一类多项式，\(h=\deg H\)。则
\[
 A_{\ell,f}=b^hH(J)>0,\qquad A_{\ell,f}\in N_{L_E/\mathbf Q}(L_E^\times).    \tag{3}
\]
所有辅助 \(\ell,f\) 均读同一个 \(E,p,J,L_E\)。不限制 \((\ell/p)\)，也不需要依 \(a-1728b\) 的素因子选择 \(\ell\)。例如 \(p\equiv1\bmod4\) 时 \(A_{\ell,f}=u^2+r v^2\) 对某些 \(u,v\in\mathbf Q\) 成立；若 \(b\) 为平方，\(A_{\ell,f}\) 是两个整数平方之和。

## 2. CM 根的真实属域、两个二挠符号与实号

取任一根 \(\alpha\)，\(B=\mathbf Q(\alpha)\)，\(H_M=BM\) 为环类域。CM 主定理给类群在根上的单传递作用，复共轭作用为取逆；主格点的实根域是 \(H_M\) 中复共轭的不动域，其他根域是其共轭。设 \(p^*=(-1)^{(p-1)/2}p\)。在 \(M\) 上，\(M(\sqrt{p^*})\) 的角色是理想范数取模 \(p\) 勒让德号。它在 \(p\) 处对 \((\mathbf Z_p+p^{v_p(f)}\mathcal O_{M,p})^\times\) 平凡：此阶的单位模 \(p\) 来自非零标量，范数模 \(p\) 是平方。其余有限位该扩张未歧。用裂于 \(M\) 且惰于 \(\mathbf Q(\sqrt{p^*})\) 的有理素数取一次素理想可见该特征非平凡，因 \(M\ne\mathbf Q(\sqrt{p^*})\)。环类域的 idèle 定义遂给 \(M(\sqrt{p^*})\subset H_M\)。其中的实二次子域被复共轭固定，且为有理 Galois 域，故
\[
 \mathbf Q(\sqrt p)\subset B\quad(p\equiv1\bmod4),\qquad
 \mathbf Q(\sqrt{p\ell})\subset B\quad(p\equiv3\bmod4).            \tag{4}
\]
特别 \(h\) 偶，且 \(B\) 的每个 \(p\) 进完备化有偶数分歧指数。

取有不变量 \(\alpha\) 的曲线 \(C/B\)。\(BM\) 上的二进 Tate 模作用为阶单位乘法，另一陪集为单位乘法复合共轭。此处 \(T_2C\) 作为 CM 阶模是局部自由秩一：复格来自可逆的 proper CM 理想。曲线的二扭不改变二挠置换。若 \(f\) 奇，模二阶代数是 \(\mathbf F_4\) 或 \(\mathbf F_2\times\mathbf F_2\)，其单位全作偶置换，共轭在两种情形都作换位。若 \(v_2(f)=1\)，取基 \(1,2\omega\)，其中 \(\operatorname{Tr}\omega=1\)。单位 \(a_0+2c\omega\) 的 \(a_0\) 为奇数，模二矩阵的下三角幺幂参数是 \(c\bmod2\)，置换号为 \((-1)^c\)；行列式为其范数，模四等于 \(1+2c\)。共轭模二恒等且行列式为 \(-1\)。由 Weil 配对，二进表示的行列式是二进圆分特征。因而在 \(B^\times/B^{\times2}\)
\[
 [\alpha-1728]=[d']\ ,\qquad
 d'=\begin{cases}d,&f\text{ 奇},\\-d,&v_2(f)=1.\end{cases}          \tag{5}
\]
若 \(p\equiv3\bmod4\)，(4) 给 \([d]=[-p]\) 于 \(B\)。

每个实根在 \(f\) 奇时小于 1728，在 \(v_2(f)=1\) 时大于 1728，直接由 (5) 可知。非实根成共轭对，其对实 \(J\) 的因子积为正。后一分支 \(J\) 小于每个实根，而实根数与偶数 \(h\) 同奇偶，故两支 \(H(J)>0\)。此外 (5) 取范数给 \(H(1728)=(-d')^h N_{B/\mathbf Q}(u_0)^2\in\mathbf Q^{\times2}\)，其中 \(\alpha-1728=d'u_0^2\)。

## 3. 函数域恒等式与整模型

写 \(X=X_{\rm ns}^+(p)\)，\(x=j-1728\)，\(e\in\mathbf Q(X)^\times/\mathbf Q(X)^{\times2}\) 为定向双覆盖 \(X_{\rm ns}(p)\to X\) 的平方类。在原有理非尖非椭圆点，\(e\) 专化为 \(d_K\)。令
\[
 s=\begin{cases} e x,& f\text{ 奇},\\-e x,&v_2(f)=1,\end{cases}
 \qquad \mathcal B_H=(s,H(j)).
\]
括号表示四元数 Brauer 类，两个平方类相乘对应第一栏符号相加。对在 \(B\) 中与 \(\alpha-1728\) 同平方类的任意 \(c\in\mathbf Q^\times\) 写 \(\alpha-1728=cu^2\)。在 \(B(x)\) 上，
\[
 (x-cu^2)/x=N_{B(x)(\sqrt{c/x})/B(x)}(1-u\sqrt{c/x}).
\]
因此 \((cx,x-cu^2)=(cx,x)\)。对 \(B(x)/\mathbf Q(x)\) 核心限制，左边得 \((cx,H(1728+x))\)，右边得 \(h(cx,x)=0\)。由 (4)、(5) 得真正的函数域等式
\[
 \mathcal B_H=(ed,H(j)),\qquad
 \mathcal B_H=(-pe,H(j))\quad\text{若 }p\equiv3\bmod4.               \tag{6}
\]
同一证明可直接代入任意非 CM 的 \(J\)。因 \(h\) 偶，专化后第二栏换为 \(A_{\ell,f}\) 不改变符号。

该类属于同一个整模型
\[
 \mathcal B_H\in {\rm Br}(\mathcal X)[2],\qquad
 \mathcal X=X_{\rm ns}^+(p)_{\mathbf Z[1/(6p)]}.                    \tag{7}
\]
逐处证明如下。特征零中定向覆盖与二挠符号只会在椭圆点或尖处分歧；零型椭圆点的几何稳定子在除去标量后至多三阶，不能使定向二次覆盖分歧。\(j=1728\) 处第二栏是非零平方 \(H(1728)\)。每个尖处 \(H(j)/j^h\) 的剩余值为 1，故在完备域中第二栏是平方。

在 \(H(j)\) 的任一零点，其特征零剩余域 \(k\) 带着原来的 \(p\)-正规化子标记。这里 \(\alpha\ne0,1728\)，几何自同构 \(\{\pm1\}\) 都是标量；故可在粗点域取同不变量模型读取其射影表示。其 CM 阶在 \(p\) 处为 \(\mathbf Z_p+p^m\mathcal O_{M,p}\), \(m=v_p(f)\ge1\)。在基 \(1,p^m\omega\) 中，内 CM 乘法模 \(p\) 是标量加严格下三角幂零元；非平凡幺幂不在阶素于 \(p\) 的正规化子中，故内元必为标量。外陪集是乘法复合共轭，模 \(p\) 对角元为 \(a_0,-a_0\) 且 \(a_0\ne0\)，故分裂且本征值互异，只能在非分裂 Cartan 外。因此 \(e|_k=[d]\)，再用 (5) 得 \(s|_k=1\)，零点的剩余消失。其他水平点两栏均为未歧单位。

Deligne–Rapoport 的素于层数模曲线模型在所取基上适当；椭圆点与尖的几何稳定子在 \(q\nmid6p\) 温和，粗曲线光滑。\(j\) 映射在每个特殊纤维有限占优。在纵向一般点避开 \(j=0,1728,\infty\)，定向与二挠号来自素于剩余特征的有限层 étale 覆盖；\(H(j)\) 为首一整多项式，故其纵向赋值为零，即使 \(q\) 整除类多项式判别式也如此。于是所有余维一剩余均消失，正则方案的 Brauer 纯性给 (7)。

特别对 \(q\nmid6p\) 和每个有限扩张 \(F/\mathbf Q_q\)，在 **所有** \(X(F)\) 上评价为零：适当性使点延拓到 \(\mathcal O_F\)，而 \({\rm Br}(\mathcal O_F)=0\)。这一步包括 \(q=\ell\)，全程没有使用 \((\ell/p)\)。固定 \(p\) 时 (7) 的群有限。Kummer 正合列把它写成 \(H^2_{\rm et}(\mathcal X,\mu_2)\) 的商；对平滑适当结构映射 \(\pi:\mathcal X\to S=\operatorname{Spec}\mathbf Z[1/(6p)]\) 用 Leray。总次数二只涉及 \(H^2(S,\mu_2)\)、\(H^1(S,R^1\pi_*\mu_2)\)、\(H^0(S,R^2\pi_*\mu_2)\)。第一项由 \({\rm Pic}(S)=0\) 与 Brauer–Hasse–Noether 有限；后两层为有限局部系统，\(H^1\) 参数化次数有界、只在给定有限集分歧的有限 étale 扭子，由局部固定次数扩张有限及 Hermite–Minkowski 得有限。这里未断言 (7) 中每一类在函数域中都平凡。

## 4. 原点的剩余素数与真 Frobenius 核验

在 \(q=3\) 需直接判断；同一计算也记录任意奇 \(q\nmid p\ell b\) 且 \(v_q(A_{\ell,f})\) 奇时能从真正原表示读出的信息。由 \(A=N_{B/\mathbf Q}(a-b\alpha)\)，有 \(w\mid q\) 使剩余次数与 \(v_w(J-\alpha)\) 均奇。由 (4)，在 \(p\equiv1\bmod4\) 时 \((q/p)=+1\)，在 \(p\equiv3\bmod4\) 时 \(\chi_M(q)=\chi_{-p}(q)=(q/p)\)。

普通与超奇异类型由 CM 域在 \(q\) 的分裂性决定。对原 \(E\) 的任一指定算术 Frobenius 提升，R1940 §2 的整全分歧好模型保留该提升和剩余域 \(\mathbf F_q\)：在模去辅助 Tate 模的惯性核后，该提升生成的闭群为 \(\widehat{\mathbf Z}\) 的截面，开指数对应有限全分歧取得好约化的扩张。若 \(M\) 在 \(q\) 分裂，几何普通端代数是 \(M\)，\(p\) 处端环仍是上述原阶。理由为任一旧端同态若在约化后可被 \(p\) 整除，则杀尽特殊纤维 \(p\)-挠，素于 \(q\) 的挠点专化迫它在特征零也杀尽 \(p\)-挠，遂从 \([p]\) 因子化。因两个端环在相同有理二次代数内，该整饱和论证排除 \(p\)-指标。真 Frobenius 在该阶模 \(p\) 中标量加幂零，故只能是标量，\(\varepsilon(q)=+1\)。

若 \(M\) 惰，则 \(q\ge5\) 的真超奇异迹为零。在 \(p\equiv1\bmod4\) 时 \((q/p)=+1\)，在 \(p\equiv3\bmod4\) 时由惰性与属号得 \((q/p)=-1\)。两情况 \((-q/p)=+1\)，故该迹零矩阵有两个不同的 \(\mathbf F_p\) 本征值，必在 Cartan 外。\(q=3\) 且 \(M\) 惰时，第一情况 \(p\equiv1\bmod12\)，第二情况 \(p\equiv7\bmod12\)；其余可能超奇异迹 \(\pm3\) 的判别式为 \(-3\)，在 \(\mathbf F_p\) 中同为非零平方，但非零迹又排外陪集，所以仍只余迹零。由于上述结论对每个 Frobenius 提升成立，真正 \(\varepsilon\) 在 \(q\) 未歧且
\[
                 \varepsilon(q)=\chi_M(q).
\]
于是 (6) 的第一表示给这些素处的零求值。若 \(q=3\) 且 \(v_q(J)<0\)，首一性给 \(H(J)/J^h\in1+q\mathbf Z_q\)，第二栏是平方。若 \(v_q(J)\ge0\) 而 \(v_q(H(J))\) 偶，\(\varepsilon\) 未歧时直接用 \((ed,H(J))\)，因 \(3\nmid d\)。若 \(\varepsilon\) 在 3 分歧，Zywina Lemma 2.3(i) 保证 \(v_3(J-1728)>0\) 为奇数，故 \(\delta_2\) 亦分歧。奇剩余特征处两个分歧二号之积未歧，\(\chi_{-4}\) 在三处也未歧；原表示 \((\xi,H(J))\) 因而为零。至此 3 的所有情况已付。

在 \(p\) 处，R5 给原 \(\varepsilon\) 是未歧惰性号，R15、R294 给 \(J\) 在 \(p\) 整且几何上潜超奇异。若 \(M_p\) 惰，(6) 第一栏 \(ed\) 在 \(\mathbf Q_p\) 为平方。若 \(M_p\) 裂，则所有 CM 根在 \(p\) 的几何约化普通，包括 \(p\mid f\) 时，因而 \(H(J)\in\mathbf Z_p^\times\)。而 (4) 给 \(B_w/\mathbf Q_p\) 的每个分歧指数均偶。把 \(N_{B/\mathbf Q}(T-\alpha)\) 模 \(p\) 化，每个 \(w\) 的因子为剩余域范数多项式的 \(e_w\) 次幂（可在 \(\mathcal O_{B_w}/p\) 的分次滤过逐层取行列式）。因此 \(H\bmod p\) 是平方多项式；这不要求 \(\mathbf Z_p[\alpha]\) 极大。非零值 \(H(J)\bmod p\) 是平方，Hensel 引理付清 \(p\) 处。

实处由 §2 的正性。所有地方只剩 2，Hilbert 乘积公式给二处也为零，于是 ABHN 的局部—整体正合列或二次范数圆锥的 Hasse–Minkowski 原理给 (3)。\(r=1\) 时用整数两平方和定理得到所述整加强。

## 5. 集合的意义与统一 adelic 开集

先说明单个整范数确不由任意整数自动满足。取 \(p\equiv1\bmod4\) 和奇 \(f\)；环类域在 2 未歧，故不含 \(i\)。可取 \(q\equiv3\bmod4\) 在该环类域完全分裂，避开 \(2p\ell\) 及类多项式判别式。指定一个简单根并调第二位使 \(v_qH(J)=1\)，再用 CRT 同时取任意大的正整数 \(J\equiv-1\bmod8\)。这类 \(H(J)\) 不是两个整数平方之和。

但即使同时取所有 (2) 的 \(\ell,f\)，仍不能用这些 Brauer 条件排尽非 CM 的 adelic 候选。取任意 \(p>37,\ p\equiv1\bmod4,\ (-7/p)=-1\)；Dirichlet 定理给无穷这样的 \(p\)。\(\operatorname{disc}=-7\) 的有理 CM 曲线 \(J_0=-3375\) 给有理点 \(P_0\in X(\mathbf Q)\)，其 Cartan 商号为 \(\chi_{-7}\)。在 \(2,3,p\) 各取 \(P_0\) 附近的一个开球，使定向平方类 \(e\) 与 \(P_0\) 相同；覆盖在 \(P_0\) 的特征零点 étale，故可以这样取。再在 2 保持 \(J\) 奇，在 3 保持 \(J\equiv0\bmod3\)，在 \(p\) 保持与 \(J_0\) 同一超奇异剩余类。这三个开球不依赖 \(\ell,f\)。

在 2，\(\chi_{-7}\) 平凡，若 \(M_2\) 裂则 (6) 立即为零；若惰，则所有 CM 根在 2 的约化是唯一超奇异值 0，故 \(H(J)\) 是未歧二次扩张的单位范数。在 3，\(\chi_{-7}\) 惰；若 \(M_3\) 惰则第一栏平凡，若裂则 CM 约化普通，和 \(J\equiv0\bmod3\) 的超奇异值相异，故再次为未歧单位范数。在 \(p\)，若 \(M_p\) 惰则第一栏平凡，若裂则 §4 的整属域平方计算适用于球内全部 \(J\)。其余有限位由 (7)；实处 \(e(c)=-1=\chi_M(c)\)，因为复共轭在原 \(p\)-挠上本征值 \(1,-1\) 互异，不能落在非分裂 Cartan 内。含 \(H(J)=0\) 的点按已延拓类的连续性评价。

实分量可选 \(J\in(2000,2001)\)，也可选负数之间不含整数的一段：任一非特殊实不变量的椭圆曲线，均可将复共轭的分裂对合与非分裂正规化子中 \(\mathbf F_{p^2}/\mathbf F_p\) 共轭所给对合相识别，取得实标记。上述区间排除了全部有理 CM 不变量，因为有理代数整数必为整数。由此在这无穷多个 \(p\) 上，整族类的共同零集包含同一个（对该 \(p\) 的所有 \(\ell,f\)）非空 adelic 开集，且可完全避开有理 CM 点。由必要范数到原有理点仍缺独立的全局输入。

## 文献与已核接口

- D. Zywina, *On the surjectivity of mod \(\ell\) representations associated to elliptic curves*, Lemma 2.3(i)，包括 \(q=3\)；原端惯性、商号与 \(\delta_2\) 的既有接口为本题 R5、R15、R1927、R1940 §2、R294。[作者原文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)
- CM 主定理及椭圆曲线的 idèle 作用见 J. S. Milne, *The Fundamental Theorem of Complex Multiplication*；分裂／超奇异约化及乘法环见 M. Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*, Abh. Math. Sem. Hamburg 14 (1941), 197–272。[主定理原文](https://jmilne.org/math/articles/2007c.pdf)；[Deuring 原文](https://doi.org/10.1007/BF02940746)
- P. Deligne、M. Rapoport, *Les schémas de modules de courbes elliptiques*, IV, §6.7（一般同余层在可逆层数处）；K. Česnavičius, *A modular description of \(X_0(n)\)*，§4.1.2 “The case of an arbitrary congruence level \(H\)”也回指此条。在本文 \(6p\) 可逆的基上，再用温和一维商得到粗模光滑性。[Deligne–Rapoport 原文](https://doi.org/10.1007/978-3-540-37855-6_4)；[Česnavičius 原文](https://arxiv.org/abs/1511.07475)
- J.-L. Colliot-Thélène、A. N. Skorobogatov, *The Brauer–Grothendieck group*, Theorem 3.7.2、Corollary 3.7.3，给正则整方案上可逆素数初级 Brauer 类的余维一剩余正合列；本文取素数二。[作者原文，第 93–94 页](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf#page=93)
- 局部环及算术 Brauer 群可参 B. Poonen, *Rational Points on Varieties*, §6.6 中 “Examples of Brauer groups” 的非阿基米德局部环及 \(S\)-整数两例；正文只用 Hilbert 符号、局部单位范数及局部—整体原理。[作者原文](https://math.mit.edu/~poonen/papers/Qpoints.pdf)

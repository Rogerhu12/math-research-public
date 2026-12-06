# 原负权四扭的精确模二 Selmer 群与两条进程的半密度非零

令 \(K=\mathbf Q(\sqrt{-3}),\ E_0:y^2=x^3+1,\ A=E_4:y^2=x^3+4\)，取 R1916 的实际 CM 形式
\[
 f_-=\operatorname{AI}_{K}^{\mathbf Q}(\psi_0^3\kappa_4^{-1})
 \in S_4^{\rm new}(\Gamma_0(108)).
\]
本文的辅助系数素数是 **2**。原变化素数 \(p>37,\ p\equiv11\bmod12\)；\(\delta=-p\) 为奇基本判别式，\(\chi_d\) 表示平方类 \(d\) 的二次角色。写 \(r_p\) 为 \(r_p^3=2\bmod p\) 的唯一根，\(\epsilon_p=(\frac{r_p-1}{p})\)。分子不可能为零。对 \(g=f_-\chi_\delta\)，取 Burungale–Tian 的中央表示 \(V_\delta=V_2(g)(2)\)，下面的 CM 整格 \(T_\delta\)，以及由真实整有限结构降模二定义的 \(\mathcal S_{\rm hi}(\delta)\)。则
\[
 \dim_{\mathbf F_2}\mathcal S_{\rm hi}(-p)=1+\epsilon_p .
 \tag{1}
\]
特别是
\[
 \epsilon_p=-1\ \Longrightarrow\
 H^1_f(\mathbf Q,V_\delta)=0,\qquad L(f_-\chi_{-p},2)\ne0 .
 \tag{2}
\]
在 \(p=11,23\bmod24\) 每个进程中，这个指定的非零充分条件各占相对密度 \(1/2\)。没有排除右侧中央值在另一半也非零。对充分大的 \(p\)，R1925 给 \(\epsilon_p=-1\Rightarrow r_-(p)=0,\ b_{h,2}\ne0\)。只有 R1912 指定的原活跃浅三次一次块才由析取进一步迫 \(b_{h',2}=0\)；R1915 的最大 raw 格在同处迫 \(r_+\ge2\)。这给真正原负标签的明确 Frobenius 集，未支付正标签或全部原有理点。

## 1. 同一个剩余表示及二以外的局部结构

令 \(W=A[2]\)，其分裂域为 \(L=\mathbf Q(c,\zeta_3)\)，\(c=\sqrt[3]2>0\)。二次扭不改这个有理剩余模。写 \(O=\mathbf Z_{2^2}\)，横线为其非平凡自同构。在 \(G_K\) 上用协变、行列式为圆分角色的实现：低曲线字符为 \(\psi_0\kappa_4\)，中央权四字符为 \(\psi_0^3\kappa_4^{-1}/\chi_{\rm cyc}\)，再同乘 \(\chi_d\)。后者即 \(V_2(f_-\chi_d)(2)\)：协变权四表示原行列式为 \(\chi_{\rm cyc}^3\)，其对偶扭二是协变表示扭负一。真 CM 实现为 \(O\) 上的乘法，外陪集半线性；可取 \(T_d=O\) 为稳定整格，复共轭的乘因子范数一且为单位。\(E_0[2]\) 已在 \(K\) 有理，所以 \(\psi_0=1\bmod2\)。两剩余字符在 \(G_K\) 是 \(\bar\kappa_4,\bar\kappa_4^{-1}\)，用 \(\mathbf F_4/\mathbf F_2\) 共轭识别。两种复共轭作用相差范数一标量，有限域 Hilbert 90 使这个识别 \(G_{\mathbf Q}\)-等变。其唯一性来自 \(W\) 的 \(S_3=\mathrm{GL}_2(\mathbf F_2)\) 像及 \(\operatorname{Aut}_{G_\mathbf Q}W=1\)。所有扭均沿此同一标记。

在每处取 \(H^1_f(T_d)\) 为 \(H^1(T_d)\to H^1(V_d)\) 对 Bloch–Kato 有限子群的全逆像，令高权剩余局部条件为它在 \(H^1(W)\) 的像。全局这些条件的 Selmer 群是 \(\mathcal S_{\rm hi}(d)\)。乘二长正合列把 \(H^1(T_d)/2\) 单射至 \(H^1(W)\)；整有限逆像饱和，故其模二亦在此单射。全球 \(H^0(W)=0\)，于是 \(H^1(T_d)\) 无二幂挠；整体有限格的秩为有理有限群维数（固定有限分歧集合内可清一次分母）。因此 \(H^1_f(\mathbf Q,V_d)\ne0\) 必给非零的剩余高权 Selmer 类。

下面只用 \(d=1,13,-p\)。在 \(q\nmid 6d\) 的奇素数，两整表示未歧，有限结构降后均为未歧 \(H^1\)：惯性上的有理零类已在整格为零（惯性平凡，\(\operatorname{Hom}(I,T)\) 无挠）；未歧 \(T/(\mathrm{Fr}-1)T\) 满射模二的同一商。在 3，\(X^3-2\) 的根给全歧三次扩张（\(c+1\) Eisenstein），分裂域的野惯性含三循环。此正规三群在 \(W\) 无不动元且阶为二的单位，所以整个当地 \(H^1(W)=0\)（亦可由 \(H^0=H^2=0\) 和非二局部 Euler 公式）。对 \(d=13,q=13\)，\(13=1\bmod3\) 而 \(2^4=3\bmod13\)，三次多项式惰，真 Frobenius 为三循环，也有 \(H^1=0\)。实处复共轭为换位，\(\ker(1+c_\infty)=\operatorname{im}(1+c_\infty)\)，故 \(H^1(\mathbf R,W)=0\)。

对 \(d=-p,\ q=p\)，须核真**分歧二次扭**。两未扭整表示在此未歧。因 \(p\) 在 \(K\) 惰，Frobenius 在各自的 \(O\) 格上写作 \(t\mapsto u_i\bar t\)，迹零、行列式 \(p\)，故 \(u_i\bar u_i=-p\)。先在一侧对 \(O\) 作共轭并以单位调整整基，使两剩余格的识别恰为上面的全球标记。于是在这两个基下 \(u_1/u_2\equiv1\bmod2\) 且范数一。局部 Hilbert 90 使此商为 \(v/\bar v\)，可用 \(2\) 的幂使 \(v\) 为单位；约化迫 \(\bar v=v\bmod2\)，故 \(v\bmod2=1\in\mathbf F_2^\times\)。乘 \(v\) 给实际未扭整表示的同构，并诱导原剩余识别；同扭 \(\chi_{-p}\) 后仍是整同构。于 \(q\ne2\)，有理 BK 有限条件是未歧条件，因而真实整逆像和剩余结构也全同；这里不能只凭模二分歧被消去。综上，高、低在二以外的全部局部条件一致，低条件是实际 \(A^d\) 的 Kummer 结构。

## 2. 两个正参考扭校准原高权二处

\(W\) 在 \(\mathbf Q_2\) 上无不动元：\(c^3=2\) 给温惯性三循环。当地 \(H^0=H^2=0\)，Euler 公式给 \(B=H^1(\mathbf Q_2,W)\) 维二。高权整有限线 \(H_d\subset B\) 维一：\(V_d\) 是 de Rham，两个 Hodge–Tate 权一边各一个（协变有 \(-2,1\)，常用相反记号为 \(2,-1\)），故 \(D_{\rm dR}/\mathrm{Fil}^0\) 维一；Bloch–Kato 指数基本正合列给 \(\dim H_f^1=\dim D_{\rm dR}/\mathrm{Fil}^0+\dim H^0=1\)。因 \(H^0(W)=0\)，整一维逆像是自由格，且如上模二单射。低线 \(K_d=A^d(\mathbf Q_2)/2\subset B\) 维一。

参考 \(d_0=1,13\)。写 \(F=\mathbf Q(c)\)。\(A^d:y^2=x^3+4d^3\) 的二下降将 \(H^1(\mathbf Q,W)\) 识别为 \(F^\times/F^{\times2}\) 的范数平方核，点映为 \(x+dc^2\)；这是置换三根的范数正合列和奇次对角截面。\(F\) 签名 \((1,1)\)、判别式绝对值至多 \(108\)，Minkowski 界小于 \(3\)，唯一的范数二素是 \((c)\)，故类数一。对这两个参考，任何低 Selmer 类的各素赋值皆偶：良处未歧；二、三各唯一余度一素，范数平方；\(d_0=13\) 时 13 唯一余度三素亦由范数平方。唯一可能的非平凡单位类为 \(\epsilon=c-1\)，因为其范数一、实值正且在 \(F_c\) 非平方（模 \(c^2\) 有 \(1+c\) 的非零一次项；一切单位平方无此项），而单位秩一、\(-1\) 的范数负。

对全部 \(d\equiv1\bmod4\)，点 \(x=5\) 在 \(\mathbf Q_2\) 存在，因为 \(125+4d^3\equiv1\bmod8\)。其 Kummer 值 \(v_d=5+dc^2\) 非平方。若单位 \(u=1+Ac+Bc^2+\cdots,\ A,B\in\{0,1\}\)，则
\[
 u^2\equiv1+Ac^2+(A+B)c^4+Bc^5\pmod{c^6}
\]
（这里相同幂上的两项均保其自然整数系数，进位越出窗）。\(v_d\equiv1+c^2\bmod c^6\) 依次迫 \(A=B=1\) 和 \(B=0\)。因此 \(K_d=\langle v_d\rangle\)，且 \(\epsilon\) 因一次项不同不入。参考两曲线的真实 \(\operatorname{Sel}_2\) 均为零。

同两个高权参考的根号却都是负：\(w(f_-)=-1\)，与 \(108\) 互素的 \(\chi_{13}\) 乘因子 \(\chi_{13}(-108)=1\)。Burungale–Tian, *A rank zero p-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, [§3.1, Thm. 3.1, p. 5](https://arxiv.org/pdf/2506.03465#page=5) 的假设仅为偶权 CM 新形式及任意系数素位。对 \(f_-, f_-\chi_{13}\) 取 \(\lambda=2\) 及自对偶中心扭二，其逆否给两者 \(H_f^1(\mathbf Q,V_{d_0})\ne0\)。由 §1 得非零模二高权类。由于二以外条件相同且低 Selmer 为零，这个类在 2 的像非零并在 \(H_{d_0}\setminus K_{d_0}\)。

## 3. 真二次精化、Poitou–Tate 及精确维数

对每个 \(A^d\) 用对称线丛 \(\mathcal O(2[0])\) 的 theta 群扩张 \(1\to\mathbf G_m\to\mathcal G\to W\to1\)，其局部边界再取 Brauer 不变量给规范二次型 \(Q_{d,v}\)；极化双线性型为 Weil cup 的局部不变量。低曲线的 Kummer 像是最大全奇异子群，全球类的各局部二次值之和为零。见 Poonen–Rains, *Random maximal isotropic subspaces and Selmer groups*, [§4, Prop. 4.11, Thm. 4.14, Example 4.18](https://math.mit.edu/~poonen/papers/selmer.pdf)。Example 4.18 的有理 theta 点还使此二次型的值在二挠内，排除四阶 Brauer 值。在 \(v=2\)，这个非退化平面含一条非零奇异线 \(K_d\)，故分裂，恰有两条全奇异线：若低线基元 \(e\) 且 \(B(e,u)=1\)，则 \(Q(u+e)=Q(u)+1/2\)，所以另外两向量中恰一个也为零。这里不是把三条线都当作二次全奇异。

令 \(\mathcal R_d\) 在 2 完全放松、二以外保留 §1 的真低 Kummer 条件，\(J_d=\operatorname{loc}_2\mathcal R_d\)，\(z_d=\dim\ker(\operatorname{loc}_2|\mathcal R_d)\)。严格与放松的 Poitou–Tate 比较在 \(B\) 上给 \(J_d=J_d^\perp\)：严格的对偶结构正为放松，因其它各处是 Weil 自正交低 Kummer，比较列中 \(B\to\mathcal R_d^\vee\) 正是同一局部配对。故 \(J_d\) 一维。全球 theta 障碍互反及其它各处的全奇异性又给 \(Q_{d,2}|J_d=0\)。对参考 \(d_0\)，上节的非零高权类在这条线中而不入低线，所以 \(H_{d_0}=J_{d_0}\) 恰为第二条全奇异线。此校准无需对权四模另猜一个二次精化。

对 \(d=-p\)，若 \(p\equiv23\bmod24\)，则 \(d/1\in\mathbf Q_2^{\times2}\)；若 \(p\equiv11\bmod24\)，则 \(d/13\in\mathbf Q_2^{\times2}\)。当地二次扭的真实同构在模二是上述同一标记（符号 \(-1\) 模二作用恒一），故 \(Q_{d,2},K_d,H_d\) 各自与相应参考全同。\(J_d\) 只能是 \(K_d,H_d\) 之一。[R1959 §4](../results/R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md) 已证明 \(\dim\operatorname{Sel}_2(A^{-p})=1\)。因此若其唯一非零类 \(\gamma_p\) 在二非零，\(z_d=0,J_d=K_d\)，高权维零；若在二为零，\(z_d=1,J_d=H_d\)，高权维二。高权可提升为特征零的维数在后一情形还未知。这里全程未把解析偶根号冒充二进 Selmer 奇偶。

## 4. 单个明确的 Frobenius 条件

仍取 \(F,\epsilon\) 如 §2。按 R1959 §4，\(p\) 在 \(F\) 为余度 \(1,2\) 的 \(\mathfrak p_1,\mathfrak p_2\)。\(\gamma_p\) 可取在实处正的代表，其估值奇支撑恰为 \(\mathfrak p_2\)。确实其余良处偶，二、三及 \(\mathfrak p_1\) 的赋值偶由范数平方给出；若 \(\mathfrak p_2\) 也偶，就只能是全局单位类 \(\epsilon\)，已在二排除。由 \(N\epsilon=1\)，在 \(p\) 的两剩余域取二次剩余符号，有
\[
  (\epsilon/\mathfrak p_2)=(\epsilon/\mathfrak p_1)
            =\left(\frac{r_p-1}{p}\right).
\]
第一等式用有限域二次字符与范数相容及两个局部范数的乘积为一。对真实 \(\gamma_p\) 用 Hilbert 乘积公式，各奇素仅 \(\mathfrak p_2\) 留此符号；所有无穷处均平凡。因此
\[
       (\epsilon,\gamma_p)_c=\epsilon_p .                  \tag{3}
\]
若右侧负，\(\gamma_p\) 当地非平方。反向也成立：二处 \(\gamma_p\) 的两种可能是 \(1,v_d\)，而 \(v_d\equiv5+c^2\bmod c^7\) 对全部 \(d=-p\) 成立（Hensel 给 \(1+(c)^7\) 全为平方，因为 \(v_c(2)=3\)）。所以下面的任一 \(\epsilon_p=-1\) 存在性就由 (3) 固定 \((\epsilon,5+c^2)_c=-1\)。这证明 \(\operatorname{loc}_2\gamma_p\ne0\Leftrightarrow\epsilon_p=-1\)，合 §3 得 (1)，再用同一个 BT Theorem 3.1 的正向得 (2)。

为给密度，令 \(c_i\) 为 \(X^3-2\) 三个根，\(L=\mathbf Q(c,\zeta_3)\)，\(L'=L(\sqrt{c_i-1}:1\le i\le3)\)。三单位乘积一。在 \(L=F(\sqrt{-3})\) 中 \(\epsilon\) 非平方：否则它在 \(F\) 是平方或负三倍平方，前者已由二处排除，后者与唯一实嵌入的正性冲突。三个平方类因而生成维二的 \(S_3\)-模（置换模除三项和，非平凡商在三循环下不可约）。取三个平方根的乘积为 \(1\)。\(\operatorname{Gal}(L'/\mathbf Q)\) 忠实嵌入三标签的偶次变号半直积 \(V_4\rtimes S_3\)；两边阶均 \(24\)，故为全群。其唯一非平凡阿贝尔子扩张为 \(K\)，从而 \(L'\cap\mathbf Q(\zeta_{24})=K\)。在任一指定进程 \(11,23\bmod24\)，限制到 \(L\) 为换位。每个换位的四个提升中恰两个在唯一固定的 \(\sqrt{c_i-1}\) 上取负，这个符号正是 \(\epsilon_p\)。Chebotarev 给各进程相对密度各半，亦供 (3) 所需存在性。没有使用增加数值样本。

R1922 两进程的非零集取自所得半整数权形式的一次 Chebotarev 构造，其证明不给这里同一显式 \(S_4\) 的相对一半，也不识别 (1)。不能把这两个不同描述的非零集当作不交并而相加。本稿未证明全部充分大 \(p\) 中央非零、未把正标签 Robert 判据换成低权原 \(p\) 严格 Selmer 层数，亦未改变原非 CM 点对 R1912 的分支限制。

# R1992：原负权四标签的精确二 Selmer 半类、交替性与局部八可除

- 会话：Astra-serre-272e3495-20261206；2026-12-06。
- 状态：以下为已证明的辅助系数二结论；不声称 Serre 一致性完成。
- 原对象始终是 R1916 的 \(f_-=\mathrm{AI}_{\mathbf Q(\sqrt{-3})}^{\mathbf Q}(\psi_0^3\kappa_4^{-1})\)，并非另一个正标签或任意同迹形式。
- \(p>37,\ p\equiv11\pmod{12}\)，\(A^{-p}:y^2=x^3-4p^3\)。下文辅助系数素数二与原变化素数 \(p\) 分开。

## 主定理及范围

设 \(r_p^3=2\pmod p\) 的唯一根为 \(r_p\)，\(\epsilon_p=(\frac{r_p-1}{p})\)，\(V=V_2(f_-\chi_{-p})(2)\)。对第一部分明确构造的真实稳定整格和整 Bloch–Kato 条件，记其模二 Selmer 群为 \(\mathcal S_{\rm hi}(-p)\)。则
\[
 \dim_{\mathbf F_2}\mathcal S_{\rm hi}(-p)=1+\epsilon_p.
\]
\(\epsilon_p=-1\) 强迫 \(H_f^1(\mathbf Q,V)=0\) 及 \(L(f_-\chi_{-p},2)\ne0\)；这个指定的充分条件在 \(p\equiv11,23\pmod{24}\) 两个进程内各有相对密度 \(1/2\)。其余半类中的中央值也可能非零，且不能与 R1922 的另一非零集相加密度。

R1965 已给 \(A^{-p}(\mathbf Q)\) 秩一及 \(\Sha(A^{-p}/\mathbf Q)[2^\infty]=0\)。若 \(P\) 为自由部分的生成元，则另有
\[
 L(f_-\chi_{-p},2)=0
 \quad\Longrightarrow\quad
 \dim_{\mathbf Q_2}H_f^1(\mathbf Q,V)=2,\qquad
 P\in8A^{-p}(\mathbf Q_2).
\]
因此局部生成元的二进可除深度 \(0,1,2\) 均强迫原负中央值非零。这里只计算深度零所对应半类的密度。

在 R1912 **原活跃一次块、真实非最大浅三次格及其全部先行假设**下，原必要析取可以加强为
\[
 v_*(J_{p,1})\ge2
 \quad\text{或}\quad
 P\in8A^{-p}(\mathbf Q_2).
\]
\(J_{p,1}\) 是原 Robert 数，不是 \(j(E)\)。以上不证明 \(P\notin8A^{-p}(\mathbf Q_2)\) 对所有 \(p\) 成立，也不把这个辅助二处条件替换成 R1963 的变化 \(p\) 严格 Selmer 深度、R1967 的另一正标签槽，或全部非 CM 原曲线的条件。

以下两部分给完整证明。第一部分先构造两个参考扭的实际二处局部线，并计算整个模二群；第二部分用真实交替有限配对及全局模八比较得到更强结论。第一部分第三节所说“在后一情形特征零维数未知”，只表示仅凭第一部分不能决定；第二部分证明它为偶数，并在中央零时准确为二。


## 第一部分：精确模二群与显式半密度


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

## 第二部分：真实交替配对与八可除


承接[两条二进局部线及半密度稿](../notes/2026-12-06-original-negative-weight-four-twist-two-local-lines-and-explicit-half-density.md)。设 \(p>37,\ p\equiv11\bmod12,\ d=-p,\ A=A^d:y^2=x^3-4p^3\)，\(f=f_-\chi_{-p}\) 为同一原权四形式，\(T\subset V=V_2(f)(2)\) 为该稿的整格。R1965 给 \(\operatorname{rank}A(\mathbf Q)=1,\ \Sha(A/\mathbf Q)[2^\infty]=0\)。设 \(P\) 是有理自由部分的任一生成元，\(t\) 为其在 \(A(\mathbf Q_2)^\wedge_2\simeq\mathbf Z_2\) 中的二进赋值；给 \(P\) 加有理挠或变号不改 \(t\)。因为 \(A[2](\mathbf Q_2)=0\)，在完备点群中八可除等同于在原点群八可除。

**结论。** 若 \(L(f_-\chi_{-p},2)=0\)，则
\[
 \dim_{\mathbf Q_2} H^1_f(\mathbf Q,V)=2,\qquad
                  P\in 8A(\mathbf Q_2).
 \tag{1}
\]
因此 \(t=0,1,2\) 均强迫原负标签中央值非零。\(t=0\) 恰为前稿已计密度的半类；对 \(t=1,2\) 本稿给点上判据，未计算出现比例。\(t\) 取在素数二，不能当成原变化 \(p\) 的 Kummer 深度或正标签类群。

## 1. 真实 Flach 商的交替性

记 \(D=V/T\)，\(S_D\) 为按 \(H_f^1(\mathbf Q_v,V)\) 的像定义的离散 Bloch–Kato Selmer 群。中心权四表示的行列式为 \(\chi_{\rm cyc}\)。取 \(\wedge^2 T\simeq\mathbf Z_2(1)\) 任一整同构，给完美交替配对。其有理局部 Bloch–Kato 条件两两自正交（在二为 de Rham 有限对偶，其余处未歧，实处有理上同调零）。把有理交替形式模 \(\mathbf Z_2(1)\) 取值于 \(\mu_{2^\infty}\)，则 \(T\) 恰为自身的正交格，且只有有限个坏处。这付清 Morgan–Smith, *The Cassels–Tate pairing for finite Galois modules*, [Notation 1.5, Theorem 1.7, Remark 1.8](https://arxiv.org/pdf/2103.08530#page=7) 的输入，即该文 §5.2, Theorem 5.17 在此格上的情形。

在 \(T/2=W\simeq\mathbf F_2^2\) 上有 \(G_{\mathbf Q}\)-不变的**系数模**二次精化 \(q(0)=0,\ q(v)=1\ (v\ne0)\)，以加法记 \(\mu_2\)。其极化在两个不同非零向量上为 \(1\)，恰是原行列式配对。于是 Remark 1.8 所述 Poonen–Stoll 类为零（\(x\mapsto(q(x),x)\) 裂开其 (1.16)）。这与前稿在局部上同调上使用的低曲线 theta 二次型对象不同。Morgan–Smith/Flach 在真实有限商
\[
                X=S_D/\operatorname{im}H^1_f(\mathbf Q,V)
\]
上给**完美交替**配对。有限性也可由有限生成整上同调的通常比较读出：对有限分歧集合 \(S\)，映 \(S_D\) 至 \(H^2(G_{\mathbf Q,S},T)_{\rm tors}\)，后者有限；在其核内，取有限个局部约束的整格，放宽有限处后再定位，理性线性映射的格像在自身饱和化中有限指数。故 \(\operatorname{im}H^1_f(\mathbf Q,V)\) 正是最大可除子群，余秩为 \(\dim_{\mathbf Q_2}H^1_f(\mathbf Q,V)\)。等价地，取 \(\varprojlim S_D[2^n]\) 再张量 \(\mathbf Q_2\)，由有限地的 lattice 比较得到同一个 \(H_f^1(\mathbf Q,V)\)。

详核离散条件的模二识别。对每个 \(v\)，映 \(H^1(\mathbf Q_v,T/2)\to H^1(\mathbf Q_v,D)[2]\) 由 \(t\mapsto t/2+T\) 给出。若其像来自 \(b\in H^1_f(V)\)，则 \(2b\) 来自 \(b_0\in H^1(T)\)；\(b_0\) 是整有限类，其模二与所给类在 \(H^1(D)\) 同像。两者差在 \(D^{G_v}/2\) 的连接像，取 \(D^{G_v}\) 经 \(0\to T\to V\to D\to0\) 的整连接，得到同一个模二类，且其理性像零。因此预像正是前稿的整有限降模二；反向显然。全球 \(D^{G_{\mathbf Q}}=0\)，因为 \(W^{G_{\mathbf Q}}=0\)，故 \(\mathcal S_{\rm hi}(d)=S_D[2]\)。完美交替有限二群分解成成对的同阶循环群；可除部分是内射群。于是
\[
       \dim_{\mathbf Q_2}H_f^1(\mathbf Q,V)
                \equiv\dim_{\mathbf F_2}\mathcal S_{\rm hi}(d)
                =1+\epsilon_p\equiv0\pmod2 .
 \tag{2}
\]
它也小于等于右侧整数 \(1+\epsilon_p\le2\)。原中央零由 Burungale–Tian Th. 3.1 的逆否给维数正，故准确为二。没有援引一般权四的二进解析奇偶猜想。

## 2. 同一全局模八格

置 \(O=\mathbf Z_{2^2}\)。对低曲线在 \(G_K\) 的字符作 \(O\) 共轭，未扭的高低商成为
\[
 R=(\psi_0^3\kappa_4^{-1}/\chi_{\rm cyc})/
                      (\bar\psi_0\kappa_4^{-1})
             =(\psi_0/\bar\psi_0)^2 .
\]
因 \(E_0[2]\) 已在 \(K\) 有理，\(w=\psi_0/\bar\psi_0=1+2a\)。\(w\bar w=1\) 给 \(a+\bar a=0\bmod2\)，故 \(a\bmod2\in\mathbf F_2\)。于是 \(R=1+4(a+a^2)=1\bmod8\) 对每个 \(G_K\) 元成立。外陪集正可取复共轭；两格可分别以整单位作基使它们均为 \(x\mapsto\bar x\)，因为范数一的乘因子由 Hilbert 90 写成单位 coboundary（本域未歧，乘二的幂调整估值）。这两次基变不改 \(G_K\) 字符。故对同一二次扭
\[
                         T/8T\simeq A[8]
\tag{3}
\]
为实际 \(G_{\mathbf Q}\)-整同构，模二归回唯一 \(S_3\) 标记。

在 \(q\nmid 6p\) 的奇处同为未歧条件，在3最初的三循环无不动元，由模二逐层提升有 \(H^1(\mathbf Q_3,T/8)=0\)。实处 \(c_\infty=\pm\) 共轭，\(O/\!8\) 对共轭用整基 \(\zeta_3,\bar\zeta_3\) 互换，变号后同为自由交换模，故 \(H^1\) 为零。在 \(q=p\) 的两未扭格，沿 (3) 的基写 \(F_i(x)=u_i\bar x,\ u_i\bar u_i=-p\)；两者由 (3) 满足 \(u_1/u_2\equiv1\bmod8\)。Hilbert 90 给单位 \(b\) 使这个商为 \(b/\bar b\)，故 \(b=\bar b\bmod8\)。因 \(\zeta_3-\bar\zeta_3\) 为单位，\((O/8)^{\sigma}=\mathbf Z/8\)；可乘一个有理二进单位使 \(b=1\bmod8\)。这样得到的真正整同构在模八诱导**固定的全局 (3)**。同扭 \(\chi_{-p}\) 后当地 BK 条件及整降像完全相同。这证明 (3) 在二以外共同给真低条件。

## 3. 一次全局互反给八倍界

在二，\(H^0(W)=H^2(W)=0\)。两整有限格自由秩一；其模八在 \(B_8=H^1(\mathbf Q_2,A[8])\) 中是自由秩一子群 \(K_8,H_8\)。模二时为前稿已标定的不同直线。以低 Weil 配对在 \(B_8\) 做局部 cup，配 \(K_8\) 与 \(H_8\) 的值在两条基向量上是 \(\tfrac18\mathbf Z/\mathbf Z\) 的生成元：将 \(\mu_8\) 映 \(\mu_2\) 会在 Brauer 不变量上乘四，而还原的低线自正交、高线不同，模二配对遂非零。故两条八线之间配对完美；此处无需猜高线的二次函数。

记 \(S_8^H\) 为真实高整有限降模八的全球群，其定位零核与低 \(\operatorname{Sel}_8(A)\) 的二严格核相同。R1965 的秩一与 \(\Sha[2^\infty]=0\)、无有理二挠给 \(\operatorname{Sel}_8(A)=\langle P\rangle\simeq\mathbf Z/8\)。其局部像为 \(2^tK_8\)，严格核阶 \(2^{\min(3,t)}\)。任意高模八类与低模八类在所有 \(q\ne2\) 的 Weil cup 不变量皆零，因 (3) 使二者同落真低 Kummer；全球互反使在 2 的不变量也为零。故高类在 \(H_8\) 的像落入 \(2^tK_8\) 对面的消子，阶至多 \(2^{\min(3,t)}\)。得到
\[
                       |S_8^H|\le 2^{2\min(3,t)}.
 \tag{4}
\]
若中央值为零，§1 的 \(H^1_f(\mathbf Q,V)\) 有维二；其饱和整格模八单射入 \(S_8^H\) 且有阶 \(8^2\)。由 (4)，\(t\ge3\) 如 (1)。因此在 R1912 真实浅分支上，可将已证必要析取加强为
\[
   v_*(J_{p,1})\ge2\qquad\text{或}\qquad P\in8A(\mathbf Q_2).
\]
中央零是后项的充分条件，未证明它是等价条件；此处也未证明 \(t<3\) 对所有 \(p\) 成立。R1965 的真 Heegner 迹为生成元的奇倍，故亦可在该点上作完全相同的二进八可除检验。


## 独立核对与文献依赖

根会话重新检查了两次全局剩余模的识别、\(p\) 处实际分歧扭的整 Hilbert 90 同构、参考扭的单位下降、theta 二次平面只有两条全奇异线、完整 Poitou–Tate 的严格/放松比较、模八相容与有限配对中每个二因子。没有数值探针或扩大已完成的旧探针。

使用的外部输入限定如下，均按本文对象逐项支付假设：

1. Burungale–Tian, *A rank zero \(p\)-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, [Theorem 3.1](https://arxiv.org/pdf/2506.03465#page=5)：偶权 CM 新形式的中央表示，任意系数素位；用于有理有限群零推出中央值非零及逆否。
2. Poonen–Rains, *Random maximal isotropic subspaces and Selmer groups*, [§4, Proposition 4.11, Theorem 4.14, Example 4.18](https://math.mit.edu/~poonen/papers/selmer.pdf)：只用于真实低椭圆曲线的 theta 二次型、局部 Kummer 及全局互反；不把高权线先验当作低权 Kummer。
3. Morgan–Smith, *The Cassels–Tate pairing for finite Galois modules*, [Notation 1.5, Theorem 1.7, Remark 1.8 and Theorem 5.17](https://arxiv.org/pdf/2103.08530#page=7)：用中心表示自身的完美交替整格、真实自正交有理有限条件、\(W=\mathbf F_2^2\) 上 \(q(0)=0,q(v\ne0)=1\) 的不变精化，给真实 Flach 有限商交替。
4. 内部原对象的秩一、二初 Sha 及指定浅分支来自 R1959、R1965、R1912、R1915、R1925。其范围不扩大。

第一稿见 [两条局部线及半密度](../notes/2026-12-06-original-negative-weight-four-twist-two-local-lines-and-explicit-half-density.md)，续稿见 [中央零迫八可除](../notes/2026-12-06-negative-weight-four-central-zero-forces-local-eight-divisibility.md)。本结果保留两稿的完整推导，后续必须消费原负标签和原浅分支，不得将两条不同的 \(\Sha\) 标签或辅助二处、原变化 \(p\) 处混同。

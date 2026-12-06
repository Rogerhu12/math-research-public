# R1999：原二邻标准表示的正根号中央零点与整 Hecke 检验

2026-12-06，Astra-serre-272e3495-20261206。global 原稿，height 独核主几何及解析桥，root 独立核完整证明与主要原文。

## 同一原对象上的结论

设原非 CM 异常曲线的二挠域群为 \(S_3\)，其二次号域 \(k\) 不等于原 Cartan 商域 \(K\)。取同一原旋转的任一本原 \(\ell^j\) 特征 \(\chi\)，其中 \(\ell\ge5,\ \ell^j\mid p+1\)，并令 \(V_\chi=\mathrm{Ind}_K^{\mathbf Q}\chi\otimes\mathrm{Std}(E[2])\)。

- 若原 \(\bar j\ne0\) 且 \(p\) 充分大，至少 \(c\sqrt p/\log^2p\) 个不同复素水平新系统 \(g\) 的真 \(V_\chi\) Mordell–Weil 部非零，所有对应根号为正。
- 若 \(k\) 虚（即 \(J<1728\)），或者原 \(E[2]\) 在 \(p\) 未分歧，这些同一系统满足 \(\operatorname{ord}_{s=1}L(g\otimes V_\chi,s)\ge2\)。\(k\) 实且二挠在 \(p\) 分歧的共同水平边界仍保留。
- 同一原域上的 \(J_0(p)\) 没有 \(\ell\) 主挠；准确整 Hecke 理想因此把原节点差送入 \((1-\chi(\sigma))\) 倍的 Brandt 格。中央值为零的系统数至少为该节点的整个剩余 Hecke 循环模维数。
- 一个被该节点检测的剩余 Hecke 类，只要其全部复提升在这一指定 \(\chi\) 的中央值均非零，就否定这些实际原数据。这里只给完整的反向检验及证明，没有宣布其对全部变化域成立。

## 主要引用的实际适用范围

root 亲读 Mazur *Modular curves and the Eisenstein ideal* II, Propositions 9.7、14.2：Eisenstein 指数为 \(\mathrm{num}((p-1)/12)\)，与本 \(\ell\) 互素，且在剩余特征大于二时非 Eisenstein 的完整 \(J[\mathfrak m]\) 是二维不可约模。其行列式由好素特征多项式和 Chebotarev 确认为圆分角色。

root 亲读 BSV 2020 的 Assumption 1.3 和 Theorem B；其结论是 Bloch–Kato 群等于辅助处严格核，不能直接写作整个群为零。Ribet Theorem 6.2（原文印刷页61）给平方自由水平新部的全部几何端环正是 Hecke 域的积；Fuchs–Pham Theorem 2.2 随后用于所选系数嵌入的代数点对数。Tate 指定惯性提升的原文 Theorem 7.2.2 支付第二条 Spin 在 \(p\) 未分歧，而不要求第一条也未分歧。Nekovář 的 CM 分支保持同一 \(Kk\) 与指定角色，§0.12 允许原导子相交。

以下保留两份完整证明，公式编号各自独立。主稿提交3d14afac3c6693d082f0784a89111d8767e62314；整 Hecke 稿63187a44f8d2d5fe71569dfbfb5ac04c852d8a74。后续权一乘积迹及 \(j=0\) 六邻补支另稿核验，不提前并入此结果。

---

# 第一部分：原标准表示、真秩与正号中央零

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 是原非裂 Cartan 正规化子异常素数，\(K\) 为真正规化子二次域，\(G_K\) 在原射影 \(p\) 像中的旋转角色记作 \(\lambda\)。设 \(H_2=\mathbf Q(E[2])\) 的群为 \(S_3\)，其二次域 \(k\ne K\)。写 \(B\) 为三条原二线的二维标准表示，\(F=K H_2\)。所有结论中的 \(\chi\) 都来自同一 \(\lambda\) 的本原 \(\ell^j\) 角色，其中 \(\ell\ge5,\ 1\le j\le v_\ell(p+1)\)。\(D_\chi=\operatorname{Ind}_K^\mathbf Q\chi\)，\(V_\chi=D_\chi\otimes B\)。根号在整个这个范围内都有定义。秩结论要求 \(\bar j(E)\ne0\) 及 \(p\) 充分大。

**原点所迫。** 对每一指定的 \(\chi\)，至少 \(c\sqrt p/\log^2p\) 个不同的复正规化素水平 \(p\) 权二新形式 \(g\)，在 \(A_g\) 的相应系数嵌入有真 \(V_\chi\)-型非挠点。每个 \(g\) 都满足 \(w(g\otimes V_\chi)=+1\)。若 \(k\) 虚，或 \(E[2]\) 在 \(p\) 未分歧，这批相同 \(g\) 全部满足 \({\rm ord}_{s=1}L(g\otimes V_\chi,s)\ge2\)。常数绝对。这里按复特征系统计数，Galois 共轭可以都出现。

## 1. 实际的标准表示

对三条 \(L_i\subset E[2]\)，令 \(E_i=E/L_i,\ J_i=j(E_i)\)。不同 \(J_i\) 在特征零互异，由无 CM 时 \({\rm Hom}(E,E_i)\) 秩一。通过原度二同源，三个 \(E_i[p]\) 都是同一射影模。函数 \((j-J_i)/(j-J_j)\) 定义在 \(X_0(p)_F\)；其零极所标出的点域真的保一条 \(p\) 线，旋转群保线部分为射影恒等。由此循环代数
\[
  (\lambda_{\ell},(j-J_i)/(j-J_j))
\]
处处水平无留数，在尖取值一；取 Brauer 到 \(H^1(F,J_0(p))\) 的像 \(\gamma_{ij}\)。用 \(\lambda_\ell\) 的原最大 \(\ell\) 初商，\(C={\rm Gal}(H/F)\)，\(H=F H_\ell\)，其中 \(H_\ell/K\) 是同一旋转的精确 \(\ell^{v_\ell(p+1)}\) 域。原惯性指数至多三，因此此次数为全幂。\(H_\ell/\mathbf Q\) 为二面体且唯一二次域是 \(K\)，与 \(H_2\) 无公共非平凡正规商（\(\ell\ge5, k\ne K\)）；故其合成群为直积。循环类在 \(H\) 消失。置换三项时 \(\gamma_{ij}\) 被相应置换，且 \(\gamma_{ij}+\gamma_{jt}=\gamma_{it}\)。这给原置换模的和零子模到 \(H^1(C,J_0(p)(H))\) 的 \(S_3\)-线性映射。整于 \(\ell\) 时特征幂等元可用。所有下面的 Hecke 及循环群算子和 \(S_3\) 交换，故保纯 \(B\)。

当 \(\bar j(E)\notin\{0,1728\}\) 时，所有范数 \(\le4\) 的特征 \(p\) 自同态在同一虚二次域 \(V\)（若只有标量则任选域）。这是最大阶内非交换子满足 \(p\le4{\rm N}(x){\rm N}(y)\)。\(\mathcal O\cap V\) 的非零模二奇异矩阵至多有两条核线；取余下首线。若它与第二条线有同一靶 \(j\)，合成范数四自同态 \(\alpha\) 杀所选线，故 \(2\mid\alpha\)，\(\alpha/2\) 为单位，非堆栈源只容许 \(\pm1\)。所以原三邻点中有两不同约化。若 \(\bar j(E)=1728\)，采用 \(\ker(1+i)\) 及任另一二线。前者靶仍为 \(1728\)，后者若也如此便有第二个范数二自同态；它与 \(i\) 交换，落在 \(\mathbf Z[i]\)，仍只有该核。下文固定两不同邻点 \(A,B'\)；令 \(\eta:A\to B'\) 为经原源的度四真同源。

## 2. 同一素水平 Jacobian 上的 Hecke 独立

在 \(F\) 的原 \(p\) 位，剩余域含 \(\mathbf F_{p^2}\)。把除子移至连通核分支的普通开集上，循环类的 Tate 值恰为
\(\bar\lambda_\ell(u(\bar J_i)/u(\bar J_j))\)；两等度首一多项式之比 \(u\) 可在有限个超奇异标记任意插值非零剩余值。所用水平闭点可先在剩余域普通开集取可分支撑再 Hensel 提升；其真实函数由所用 \(j\) 坐标求值。这是满二标记稿§§1–2的同一论证，此处属于 \(J_0(p)\)。旧支分量归一化参数就是 \(j\)。原惯性在 \(\ell\) 初旋转上满，故 \(\bar\lambda_\ell\) 满射。

对 \(r=3\)，取固定 Hecke 消子 \(U=P_6(T_r)-(1+r^6)\)，其中 \(P_m=XP_{m-1}-rP_{m-2}, P_0=2,P_1=X\)。它消掉本群的 \(H^1(C,{\rm tors})_\ell\)。考察 \(UT_n\gamma_{ij}\) 的首项，\(n\) 为 \([X/2,X]\) 中素数，\(X=c_0\sqrt p/\log p\)。源 \(A\) 处取与最短非标量域 \(V\) 的至多两条奇异核线无关的 \(r,n\) 两条首线，任选循环 \(r^6\) 提升。这里与满二稿§3的差别为两源底曲线本身不同。若与同源 \(A\) 出发的 \(r^e m\) 核有同靶，得原 \(\hat\psi\theta\phi\)；若竞争源为 \(B'\)，取
\[
 \alpha=\hat\eta\,\hat\psi\theta\phi\in {\rm End}(A),\qquad {\rm N}\alpha=4r^{6+e}nm .
\]
同源情形无因子四。若 \(\alpha\in V\)，首线逐 \(r,n\) 迫 \(r^6n\mid\alpha\)；因 \(\eta\) 次数四素于 \(r,n\)，相同整除对 \(\hat\psi\theta\phi\) 成立。由范数得 \(e=6,m=n\)，除后是源间的度一同构。异源已由 \(\bar J_i\ne\bar J_j\) 排掉；同源只余自同构下的同一循环核轨，其基数 \(1,2,3\) 对 \(\ell\) 为单位，最高同度非循环核无贡献。在同源情形，真正落 \(\mathcal O^\times\) 的商强迫所有这样的核就是该自同构轨，均为正系数一。若 \(\alpha\notin V\) 且 \(n\mid\alpha\)，则 \(m=n\)，\({\rm N}(\alpha/n)\le4r^{12}\)；这种短非标量与最短非标量交换，矛盾。坏 \(\alpha\) 模 \(n\) 的核线因而唯一，范数至多给两个有序对 \((n,m)\)。最大阶逐次极小量 \(1,m_2,m_3,m_4\) 满足 \(m_2m_3\gg\sqrt p,\ m_2m_3m_4\asymp p\)；范数平方根 \(\le R\) 的域外质量为 \(O(R^3/\sqrt p+R^4/p)\)。\(R\ll r^6 X\)，因子二已吸收。与 \(\gg X^2/\log X\) 个方向比较，取绝对小 \(c_0\) 后保 \(\gg X/\log X\) 个不同素数，每素有其独占首项。所有相应超奇异靶在 \(\mathbf F_{p^2}\) 定义。全项证明及固定消子见下列两稿。

把 \(\gamma=\gamma_{ij}\) 映到 \(M=J_0(p)(H)/{\rm tors}\) 的 \(H^1(C,M)\)。由于 \(U\) 杀刚才的扭上同调，每个已保的 \(T_n\gamma\) 在该上同调内共同生成 \((\mathbf Z/\ell^a)^{k_0}\)，\(a=v_\ell(p+1)\)，\(k_0\gg\sqrt p/\log^2p\)。具体，若某组合在自由商为零，乘 \(U\) 后在全群为零，以那些独占首标记插值即迫系数逐个被 \(\ell^a\) 整除。

对固定 \(j\) 写 \(Q_j=\prod_{1\le t\le a,t\ne j}\Phi_{\ell^t}\)，取 \(\gamma\) 的范数零整代表 \(x\in M\)。\(\sigma\) 是 \(C\) 的生成元。把代表先由 \(S_3\) 的标准幂等元投影（分母仅因子 6）。\(Q_j(\sigma)\) 在上同调作 \(\ell^{a-1}\)，而 \(x_j=Q_j(\sigma)x\) 在本原 \(\ell^j\) 整格中。故 \(T_nx_j\) 模 \(\sigma-1\) 独立；否则同一线性关系在 \(H^1(C,M)\) 违背上述满幂。由 \(\mathbf Z_\ell[\zeta_{\ell^j}]\) 的均匀化元 \(\zeta_{\ell^j}-1\)，这些向量在 \(\mathbf Q_\ell(\zeta_{\ell^j})\) 上独立。幂等元亦可预先在 \(\mathbf Z_{(\ell)}\) 上作，故对每个复本原嵌入仍独立。此为同一向量的 Hecke 平移；特征零 Hecke 半单且对每个复特征系统作用标量，一个系统至多贡献一维。水平一无权二尖点形式，\(J_0(p)\) 的这些系统均精确水平 \(p\)。由 \(S_3\) 的 \(B\)-型和二面体中的 Frobenius 互反，得到开头的 \(V_\chi\)-型秩结论。

- [满二标记、格点计数和插值](../notes/2026-12-06-all-original-primes-full-two-marking-and-uniform-cyclic-rank-growth.md)
- [固定 Hecke 消子](../notes/2026-12-06-fixed-hecke-annihilator-of-cyclic-torsion-cohomology.md)

## 3. 正号及两种中央零点论证

\(V_\chi\) 为不可约四维正交表示，行列式一。在 \(q\ne p\)，\(g\) 球形，两个互逆的酉 Satake 参数把局部根号化为 \(w_q(V_\chi)^2=\det V_\chi(-1)=1\)。在 \(p\)，\(D_\chi\) 的两条惯性特征分别为 \(\chi,\chi^{-1}\)，且阶是 \(\ell^j\)；\(B\) 的惯性像阶只含 \(2,3\)，所以 \(V_\chi^{I_p}=0\)。对未分歧扭 Steinberg 的 Weil–Deligne 公式无单值算子的额外行列式，符号仍为 \(\det V_\chi(-1)=1\)。无穷位有四份权二参数，扭以实符号不改其同构类，乘积亦正。

**虚 \(k\)。** 令 \(L=Kk,\ L^+\) 为其真正的实二次子域，\(b\) 为 \(H_2/k\) 的本原三次特征。直积结构给
\[
 V_\chi={\rm Ind}_{L}^{\mathbf Q}\psi,\qquad \psi=\chi|_{G_L}\,b|_{G_L}.
\]
复共轭同时反演两条旋转。并且 \(\psi\) 在 \(\mathbf A_{L^+}^\times\) 上平凡：有限二面体商的转移在旋转上为与其逆的乘积，在另一陪集上为平方一。这给 Nekovář 所需真实反圆分环类角色。\(g_{L^+}\) 是完全实二次域上平行权二、平凡中心的 cuspidal 基变换；原 \(p\)-Steinberg 排除 CM 与该二次自扭。原 \(A_g\) 的 Tate 模在 \(G_{L^+}\) 上给这组 Galois 表示。若中央值非零，Nekovář Thm A 给 \(\psi^{\pm1}\) 相应特征的有理 Bloch–Kato Selmer 为零。其辅助条件 (A1)–(A3) 对此非 CM 形式有正密度选择；§0.12明确允许环类导子、水平、域判别式有公共素。Frobenius 互反把第2节的原非挠向量送到此特征的非零 Kummer 类，矛盾。由 Artin 形式主义及原根号，得正偶数阶消失。

**\(E[2]\) 在 \(p\) 未分歧。** 写 \(\varepsilon,\delta\) 为 \(K,k\) 的二次号。正交四空间的两条 \(SO_3\) 投影给真射影二表示；由 \(\bigwedge^2(D_\chi\otimes B)=(\det D_\chi)\otimes{\rm Sym}^2B\oplus{\rm Sym}^2D_\chi\otimes\det B\) 及两侧的行列式为一，两半恰为
\[
 W_1=\varepsilon\oplus\delta\,{\rm Ind}_K^\mathbf Q\chi^2,\qquad
 W_2=\delta\oplus\varepsilon B .
\]
两次维的不可约因子不同，配线亦由行列式唯一。两表示在复共轭的迹都是 \(-1\)，其 \(PGL_2\simeq SO_3\) 的像非循环二面体。\(W_2\) 在 \(p\) 未分歧，\(\varepsilon_p\) 自始为未分歧号。对这个投影先取 Tate 有限提升 \(\rho_2\)，在 \(p\) 规定未分歧提升（给有限射影 Frobenius 任意有限阶代表），其余处取未分歧或有限 local lift。由 \(SO_4=(SL_2\times SL_2)/\{\pm(1,1)\}\)，在固定张量识别下以 \(\rho_2\) 定义唯一 \(\rho_1\) 使 \(V_\chi=\rho_1\otimes\rho_2\)。两者皆有限，两份交替型的乘积正是原四维正交型，所以 \(\det\rho_1\det\rho_2=1\)。二者奇、不可约，二面体权一 theta 级数给相应 cuspidal \(h_1,h_2\)。精确水平只有 \(N_g=p\)，\(p\nmid N_{h_2}\)，故 BSV Ass.1.3.2 的三水平公因数为一。这里第一条 spin 在 \(p\) 通常确实分歧。

辅助素 \(r_0\) 可使两个权一 Frobenius 均投到复共轭的类，\(a_{r_0}(g)\ne0\)，且 \(r_0>4\) 未歧于系数域、三水平及所有所用有限域。存在性可直接固定一个 \(g\) 的 Galois 表示：上述有限商中复共轭陪集是某开子群的陪集。非 CM \(g\) 在任何开子群仍绝对不可约；若整个陪集上迹恒零，由 Burnside 该开子群张成整个矩阵代数，迹配对给可逆矩阵等于零，矛盾。在一非空开集中用 Chebotarev。两个权一 Hecke 多项式均可分。若每个 \(r_0\) 上方素都整除 \(a_{r_0}(g)\)，则 \(a_{r_0}(g)/r_0\) 是非零代数整数，其全部嵌入绝对值 \(\le2/\sqrt{r_0}<1\)，矛盾。取一个普通素并扩嵌入至其余系数，得到 BSV 的第四条件。必要时对所有系数同时作嵌入，原 \(\overline{\mathbf Q}\) 标记和代数向量一起搬运。

BSV Theorem B 给的是中央非零时所有 Bloch–Kato 类在此辅助位定位零。对任意系数次数的 \(g\)，以下核实原代数点的定位。Ribet Thm 6.2 对平方自由水平的整个新部给 \({\rm End}_{\overline{\mathbf Q}}^0 A_g=K_g\)，故 \(A_g\) 绝对单。取所用有限域上有理点模挠的一个 \(K_g\)-基 \(P_1,\ldots,P_m\)；乘整数使之皆为真点。在 \(A_g^m\) 中，\((P_1,\ldots,P_m)\) 的整数倍 Zariski 稠密：否则由完全可约性有非零 \(A_g^m\to A_g\) 消去某倍，给非平凡 \(K_g\)-线性关系。令 \(\omega\) 为指定嵌入的非零代数本征微分。若指定 \(g,V_\chi\) 的非零代数 Kummer 向量定位零，取一个非零 Artin 坐标得到
\(\sum_i c_i\langle\omega,\log P_i\rangle=0,\ c_i\in\overline{\mathbf Q}\) 不全零。把原点组先乘同一非零整数进入对数域。Fuchs–Pham Thm 2.2 给包含此组点而 Lie 代数落在上述真超平面的代数子群，与稠密矛盾（若超平面零维则对数单射直接矛盾）。因此该类的定位非零，BSV 即给所指各复 \(g\) 的中央零点。

- J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Thm A, §§0.9–0.12：[作者全文](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)。
- M. Bertolini, M. A. Seveso, R. Venerucci, *Diagonal classes and the Bloch–Kato conjecture*, Assumption 1.3, Theorem B：[期刊全文](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf#page=4)。
- Tate 的指定各处惯性提升见 *Computational Aspects of Modular Forms and Galois Representations*, Thm 7.2.2：[全文](https://www.math.u-bordeaux.fr/~jcouveig/publi/book.pdf#page=174)。K. Ribet, *Twists of modular forms and endomorphisms of abelian varieties*, Thm 6.2：[作者全文](https://math.berkeley.edu/~ribet/Articles/annalen_253.pdf#page=20)。C. Fuchs, D. Pham, *The p-adic analytic subgroup theorem revisited*, Thm 2.2：[全文](https://arxiv.org/abs/1502.00768)。

## 4. 未支付的量词

若 \(k\) 实且原 \(E[2]\) 在 \(p\) 分歧，特别是 \(\bar J=1728,\ v_p(J-1728)\) 奇的情形，两个射影 spin 都在 \(p\) 分歧。BSV 的三水平公因数条件在这里失败。此时本稿保留真实秩及正号；没有由上述逆否得到中央零。若 \(\bar J=0\)，三条二邻线为几何自同构三循环的一个轨，三邻靶在特殊纤维重合；满二稿仍给有界基域的原秩下界。若 \(k=K\)，张量在同一二面体上分解，纯不可约四维结论不适用。

在已付中央零的范围，要用其排除原 \(p\)，需要在同一原 \(K,H_2,\chi\) 的 Hecke 支撑上给相反结果。足够的数值判据是某个原本原 \(\chi\) 的正号消失的复新形式少于上述 \(c\sqrt p/\log^2p\)。单独一个新形式的非零或正比例非零均不能达到这个计数门槛。可替换为在同一卷积模 \(\ell\) 的 Hecke 特征系内每个特征零提升全部非零、同时其 Brandt 本征投影检测所选两真实邻点的条件；这里需要整投影控制，特征零合计非零不能排除同余提升。没有给出统一不依赖原域判别式的这种反向估计。


---

# 第二部分：无挠与原节点的整 Hecke 理想

沿用[原相邻点的中央零点结果](../notes/2026-12-06-actual-two-isogenous-neighbours-and-positive-sign-artin-central-zeros.md)的符号。原非 CM 异常素 \(p>37\)，\(H_2\) 的群为 \(S_3\)，\(k\ne K\)，\(\ell\ge5,\ n=\ell^j\mid p+1\)。固定真正本原 \(\chi\)，\(H_\chi/K\) 由其核定义，\(H=H_\chi H_2,\ F=K H_2,\ C={\rm Gal}(H/F)=\langle\sigma\rangle\)。令 \(A=J_0(p)\)，\(\mathbb T\) 表示其整 Hecke 代数。若取素于 \(p\) 的 Hecke 算子生成的子代数，下列论证原样成立；涉及 \(U_p\) 的陈述取其在素水平新部的作用，即负 Atkin–Lehner。在连通核分支和常规定标下这是带相应号的 \(p\)-Frobenius在超奇异除子上的作用。为避免归一约定，以下对素于 \(p\) 的 Hecke 代数 \(\mathbb T^{(p)}\) 陈述节点结论。扭点引理仍用完整 \(\mathbb T\)。

**全真原域的扭点消失。** \(A(H)[\ell]=0\)。由 Mazur II, Prop. 9.7，素水平 Eisenstein 理想指数为 \({\rm num}((p-1)/12)\)，与 \(\ell\) 互素。若有 \(\ell\)-挠，则有限非零 \(\mathbb T\)-模 \(A(H)[\ell]\) 中有某极大理想 \(\mathfrak m\mid\ell\) 消去的非零点。因 \(H/\mathbf Q\) 正规，\(A[\mathfrak m](H)\) 为 \(G_{\mathbf Q}\)-子模。Mazur II, Prop. 14.2 给 \(A[\mathfrak m]\) 是其剩余域上的不可约二维表示，行列式为 \(\bar\epsilon_\ell\)（在好素处 Hecke 特征多项式的常数项为该素）。所以全 \(A[\mathfrak m]\) 通过 \({\rm Gal}(H/\mathbf Q)\) 因子化。此群恰为 \(D_{2n}\times S_3\)，其交换化指数二；然而 \(\bar\epsilon_\ell\) 的像阶为 \(\ell-1>2\)，矛盾。这里无需对 \(A[\ell]\) 选一特定整同源模型或明算扭点，也不假设每个复新形式的残余像预先很大。

[Barry Mazur, *Modular curves and the Eisenstein ideal*, II, Propositions 9.7, 14.2；后者印刷页115](https://pmihes.centre-mersenne.org/item/10.1007/BF02684339.pdf#page=84)

**同一 \(\chi\) 的节点整理想。** 令 \(O\) 为足够大的 \(\ell\)-进数域整数环，包含全部素水平 Hecke 特征值和 \(\mu_n\)；固定代数系数到该域的嵌入。令 \(I_\chi^{\rm MW}\subset\mathbb T^{(p)}\otimes O\) 为在所有具有真 \(g,V_\chi\)-型非挠点的复 \(g\) 上取零的算子理想。设 \(S_i=\bar J_i\) 为原邻点在同一 \(p\) 位的真超奇异节点。以点的形式自由生成几何超奇异模 \(\mathscr B\)，Hecke 作用取循环同源目标及其重数（从固定点出发的除子作用）。对每两不同 \(S_i,S_t\)，有
\[
      I_\chi^{\rm MW}([S_i]-[S_t])
       \ \subset\ (1-\chi(\sigma))\,\mathscr B\otimes O. \tag{1}
\]
在中央值逆否已证明的分支，以 \(I_\chi^{\rm an}\) 替代 \(I_\chi^{\rm MW}\) 仍成立，前一理想要求在所有 \(L(g\otimes V_\chi,1)=0\) 的复系统上取零。

证明。真差类 \(\gamma_{it}\in H^1(C,A(H))\) 来自 \((\chi,(j-J_i)/(j-J_t))\)，其循环代表在范数零格中。前一引理使 \(H^1(C,A(H))_\ell\simeq H^1(C,A(H)/{\rm tors})_\ell\)：有限素于 \(\ell\) 的扭群在正阶 \(C\) 上同调全消。以 \(O\) 扩系数，取 \(S_3\) 标准幂等元后的整代表 \(x\)。设
\[
 P_\chi(Z)=\prod_{\substack{\theta\in\widehat C\\\theta\ne1,\chi}}
              (Z-\theta(\sigma))\in O[Z],\qquad
 P_\chi(1)=n/(1-\chi(\sigma)).
\]
\(P_\chi(\sigma)x\) 在特征零中落于指定复嵌入的 \(\chi\) 空间，无平凡分量；其 \(S_3\) 型仍是 \(B\)。故任何 \(T\in I_\chi^{\rm MW}\) 消去此点，扭点自由格嵌入有理格使整消失也成立。在 \(H^1(C,\cdot)\) 中 \(\sigma\) 等于一，得到 \(P_\chi(1)T\gamma_{it}=0\)。对同一 \(p\) 位的连通核分支，取值是满射的单位角色 \(\bar\chi_w:k_w^\times\to C_n\)，在节点差各系数上可分别插值到任意剩余单位。对任一素于 \(p\) 的循环 Hecke 对应，利用自伴和作用在函数上的范数，\(T\gamma_{it}\) 的取值正给 \(\bar\chi_w\) 作用于 \(T([S_i]-[S_t])\) 的带重数各项。此说明也可对多项式 \(T\) 按线性、乘法推得；所有测试点在 \(\mathbf F_{p^2}\subset k_w\)。因此每个系数 \(b\in O\) 满足 \(P_\chi(1)b\in nO\)，即 \(b\in (1-\chi(\sigma))O\)。这证明 (1)。同一原 \(p\) 及其复 \(\chi\) 始终固定；整扩域容许上面理想选用彼此不互为 Galois 共轭的复系统。

**可否定原点的检验及全体消零数。** 设 \(\kappa\) 是 \(O\) 的剩余域，\(w\in\mathscr B\otimes\kappa\) 是上述节点差。如果某个剩余极大理想的局部投影 \(e_{\mathfrak m}w\ne0\)，(1) 迫其至少一个特征零 Hecke 提升有真 \(g,V_\chi\)-型秩；在适用的解析分支，至少一个这样的提升在指定中央点消失。这里 \(e_{\mathfrak m}\) 是完整有限 \(\ell\)-进 Hecke 代数分解的整幂等元，通过在 \(\mathbb T^{(p)}\otimes O\) 中取对应分量作用。特定残余类如只有一个复提升，直接强制这个提升的中央零；有多个提升时，单个提升非零不够。只要一个被原节点看到的剩余类的所有提升中央值非零，就排除这些实际数据。更定量地，
\[
 \#\{g:L(g\otimes V_\chi,1)=0\}
 \ \ge \ \dim_\kappa ((\mathbb T^{(p)}\otimes\kappa)\,w)
\]
于已付解析范围内成立；因 \((\mathbb T^{(p)}\otimes O)/I_\chi^{\rm an}\) 是有限无挠 \(O\)-模，在分式域上秩至多左侧，(1) 给其剩余模到右侧循环模的满射。以上是按 \(p,\ell,S_i,S_t\) 可在有限 Brandt 模上直接计算的数，保留各系统间的整同余。

**导子及下降边界。** 令 \(\varepsilon=\chi_K,\delta=\chi_k\)，\(q(B)\) 为 Artin 导子。原 \(\ell\)-初旋转只在 \(K\) 的 \(p\) 位分歧：潜乘法素的射影惯性因非裂正规化子的阶素于 \(p\) 而平凡；潜好惯性因子来自好特殊纤维自同构，素因子只有 \(2,3\)。故对 \(v\ne p\) 有 \(D_\chi|_{I_v}\simeq{\bf1}\oplus\varepsilon|_{I_v}\)，即使在野二处亦成立。\(p\) 处 \(V_\chi\) tame 且无不变量。对所有这些 \(g,\chi\) 的有限算术导子精确为
\[
   q(g\otimes V_\chi)=q(V_\chi)^2
      =\big(p^{4-2a_p(B)}q(B)\,q(B\varepsilon)\big)^2 .
\]
这里 \(q(B)\) 正是原非正规三次域的判别式绝对值。若 \(B\) 在 \(p\) 未歧，把 \(\chi\) 改作平凡角色得到两个中央因子；各因子的根号均为 \(\delta(c)\delta(p)\)，因 \(p\) 处二次维未歧表示扭 Steinberg 的符号为其 Frobenius 行列式，而其他有限位根号乘积为其无限位行列式。两符号为负的原支，其低导子乘积已经恒零。无论此符号如何，(1) 自身没有证明在所有变化原域上存在可用的非零提升。

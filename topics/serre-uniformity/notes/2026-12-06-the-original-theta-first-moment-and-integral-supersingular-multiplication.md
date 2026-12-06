# 原旋转的整 theta 首矩与 Emerton 节点乘法

取前稿的非 CM 原异常曲线、素水平 \(p>37\)、满 \(S_3\) 二挠域 \(H_2\)、其二次域 \(k\ne K\)，以及原本原 \(\chi\) 的阶 \(n=\ell^a,\ \ell\ge5,\ n\mid p+1\)。本稿的导数公式要求原曲线在 \(p\) 有好超奇异二扭。包括一般非堆栈原剩余点、\(\bar J=1728\) 的好二扭支及前稿真 \(D_8\) 二色的 \(\bar J=0\) 支。令 \(B\) 为原二线标准，若走二色六邻则用 \(B'=B\eta\)，其余 \(B'=B\)。后者的 \(\eta\) 在本 \(p\) 未歧；把它放入下面第一条 spin 的诱导特征即可。令 \(w\) 为原差类的真正几何超奇异除子，含实际重数。前稿已付同一 \(\chi\) 的正号中央零点逆否与整 Hecke 理想。此处把独立的权一输入直接与 \(w\) 作整乘法，并处理 \(p\) 的一个真测试向量在退化 \(\chi=1\) 时的强消失。

## 1. 完整素水平 Hecke 环及整乘法

设 \(X\) 为超奇异点的自由模，\(M_2\) 为权二 \(\Gamma_0(p)\) 模形式，采用 Emerton 在 (0.2) 的 Brandt theta 配对。\(T\) 暂表示作用在全 \(M_2\) 的整 Hecke 环，包括 \(U_p\)。Emerton Theorem 0.5 及其 pp.5–6 明确给出下式；\(X[1/6]\)、\(M_2[1/6]\) 均为 \(T[1/6]\) 上的可逆模：
\[
 X[1/6]\otimes_{T[1/6]}X[1/6]\ \xrightarrow{\quad\Theta\quad}\
 M_2[1/6].
\]
它来自 \({\rm Hom}(E_i,E_j)\) 的四元范数 theta 级数，含该文规定的 \(1/2\) 规范。以下基变到含全部特征值及 \(\zeta_n=\chi(\sigma)\) 的有限 \(\ell\)-进域的整数环 \(O\)。由于 \(\ell\ge5\) 且 \(\ell\mid p+1\)，Mazur II 9.7 的数 \({\rm num}((p-1)/12)\) 在 \(O\) 是单位。因此全 Eisenstein 特征同所有尖点分量在 \(T\otimes O\) 中整分开。取全部 cuspidal 极大理想的分量即可得尖 Hecke 环 \(T^0\)、尖超奇异模 \(X^0\) 和 \(S_2(O)\) 的同一同构。没有在 \(\ell\ge5\) 的这些素水平尖分量上额外排除极大理想。\(T^0\) 为半局部环，故可逆模 \(X^0\) 自由秩一。**每个**生成元 \(v\) 给出生成元 \(v\otimes v\)，并由同构给出 \(S_2(O)\) 的 \(T^0\)-生成元 \(\Theta(v,v)\)；这是模张量的断言，不涉及数值内积 \(\langle v,v\rangle\) 是否单位。

原整理想对 \(U_p\) 亦有效。原 \(p\) 处连通核分支上源坐标是 \(j\)，对偶端目标是 \(j^p\)。对 \(W_p\) 变换的原循环类用同一节点测试，简单零极 \(S\) 置换到 \(S^{1/p}=S^p\) 并出现重数 \(p\)（每个节点在 \(\mathbf F_{p^2}\)）。局部单位角色的阶 \(n\mid p+1\)，所以 \(p\equiv-1\bmod n\)，\(W_p\) 在此给负 Frobenius。尖新部 \(U_p=-W_p\)，与 Brandt 模上的正 Frobenius 一致。所取原差除子次数零，Eisenstein 分量消失。由此，[Mazur 整理想](2026-12-06-eisenstein-torsion-exclusion-and-the-exact-original-hecke-packet.md)的证明完整适用于 \(T^0\)。

任何整尖形式 \(h\) 可唯一写为 \(h=t_h\Theta(v,v)\)，\(t_h\in T^0\)。若其特征零支撑的每个 \(g\) 都有 \(L(g\otimes V'_\chi,1)\ne0\)，则由该整理想
\[
                         t_h\,w=0\pmod{1-\zeta_n}.                 \tag{1}
\]
更换生成元 \(v'=b v,\ b\in(T^0)^\times\) 仅使 \(t_h\) 乘 \(b^{-2}\)。等价地，可检查整尖形式 \(\Theta(t_hw,v)\) 的 Fourier 系数。任一前 \(\lfloor (p+1)/6\rfloor\) 个系数不被 \(1-\zeta_n\) 整除即排除原数据；反过来此界足用，因为层 \(p\) 权二 Sturm 界对该 DVR 的任意有限幂模数可逐次应用。此处可直接通过 Brandt 矩阵、\(\Theta(v,v)\) 以及给定 \(h\) 的 Fourier 展开求解 \(t_h\)，无需 Petersson 周期。对任何已知这类 \(h\) 的整 Hecke 张成空间 \(\mathscr H\)（也可先在特征零取 Hecke 张成再于 \(S_2(O)\) 饱和），约化到剩余域 \(\kappa\) 后有
\[
 \dim_\kappa\overline{\mathscr H}+
 \dim_\kappa\big((T^0\otimes\kappa)\,\bar w\big)\le\dim S_2(\Gamma_0(p)).
\]
在生成元下右侧有限代数乘以代表 \(\bar w\) 的元素，其核维数为总维数减像维数，(1) 把左侧第一空间放入该核。

## 2. 与同一原 \(\chi\) 相容的权一诱导族

写 \(\varepsilon=\chi_K,\delta=\chi_k\)。先固定前稿中的第二条有限奇 spin \(\rho_2\)（在 \(p\) 未歧），其 \(SO_3\) 像为 \(\delta\oplus\varepsilon B\)。限制到 \(G_K\) 后它与 \(B|_{G_K}\) 的射影表示相同，因为 \({\rm Ad}^0 B=\delta\oplus B\)。故在固定同构下有 \(\rho_2|_{G_K}\simeq B|_{G_K}\otimes\alpha\)，\(\alpha\) 是唯一的有限标量角色。令 \(\xi=\alpha^{-1}\)（二色支乘 \(\eta|_{G_K}\)）。它在 \(p\) 未歧。投影公式严格给
\[
 \rho_{1,\chi}={\rm Ind}_K^{\mathbf Q}(\xi\chi),\qquad
 \rho_{1,\chi}\otimes\rho_2=({\rm Ind}_K^{\mathbf Q}\chi)\otimes B' .
\]
把 \(\chi=1\) 也代入。 \(\xi\ne\xi^c\)：否则 \({\rm Ind}_K\xi\) 为两个一维角色的和，比较两份 \(B',\varepsilon B'\) 会使 \(\rho_2\) 射影等价于 \(B\)，而 \(\delta\oplus\varepsilon B\ne\delta\oplus B\)（\(k\ne K\)）。故低、高两者均为奇的二面体 cuspidal theta 级数 \(h_{1,0},h_{1,\chi}\)，而 \(h_2\) 固定。所有非 \(p\) 导子相同，因为原 \(\chi\) 只可能在 \(p\) 分歧；原 \(p\) 惰于 \(K\)，精确惯性阶为 \(n>2\)，高 \(\rho_{1,\chi}\) 在 \(p\) 是导子指数二的无分歧二次扩张所诱导 tame supercuspidal，低表示在 \(p\) 未歧。中央字符的乘积总为一，高低卷积取真正的同一个系数嵌入。

两个低权一新形式都有 \(a_p=0\)。第一条由 \(p\) 惰于其诱导域立即得到。对第二条，原好超奇异二扭在 \(\mathbf F_p\) 的迹为零，故模二 Frobenius 仅能恒等或是换位；二扭不改二挠。两种情形分别给 \(\delta({\rm Fr}_p)-{\rm tr}B({\rm Fr}_p)=1-2=-1\) 或 \(-1-0=-1\)。这正是 \(W_2=\delta\oplus\varepsilon B\) 在 \(p\) 的迹，意味着原二次维提升的两个 Frobenius 特征值相反。此处没有假设原 \(p\) 在二挠二次域裂或惰。

## 3. 真 \(p\) 测试与低迹恒零

在 \(p\) 处固定 \(g_p={\rm St}\otimes\mu\) 的有向边 \(01\) 新向量，\(\mu\) 未歧。对高三重积，局部导子依次为 \((0,1,2)\)，即 \((h_2,g,h_{1,\chi})\)，局部符号为正。三类型分别为球形、极小 Steinberg、极小 tame supercuspidal，最小的总导子正是三项之和。Dimitrov–Nyssen Theorem 5(a) 的第一个选择取 \(h_2\) 的 \(\gamma^2\)-平移，\(g,h_{1,\chi}\) 保新向量；\(\gamma=\mathrm{diag}(\varpi_p^{-1},1)\) 在该标准路径上从0走到1。对应的古典平移为 \(h_2(p^2 z)\)，相差的惟一规范为 \(p\) 的幂，在 \(O\) 为单位。其它地方可保持原向量，或对两个局部因子择素于 \(p\) 的有限平移。若其余坏素没有给真非零 test，所得全局迹仍可为零。

令 \(v_{10,i},v_{2,i}\) 表示两个低球形向量沿同一路径走 \(i\) 步。对低表示的任一三线性不变泛函置 \(A_{ij}=\mathcal L(g_{01},v_{10,i},v_{2,j})\)。同顶点稳定子上平均将 \(g_{01}\) 投到零，故所有 \(A_{ii}=0\)。在顶点1，\(h_2\) 的球形邻接特征值为 \(\sqrt p\,a_p(h_2)=0\)。其一个母邻点是0、另外 \(p\) 个子邻点在边 \(01\) 的稳定群下传递，且固定 \(v_{10,0},g_{01}\)。在同一行列式规范下这些前行值相同；母项可带未歧中央角色的单位，与 \(A_{00}=0\) 相乘。于是 \(p A_{02}=0\)。低 \(p\)-depletion
\[
 h_{1,0}^{[p]}=h_{1,0}-a_p(h_{1,0})h_{1,0}(pz)
                 +\det\rho_{1,0}({\rm Fr}_p)h_{1,0}(p^2z)
\]
只有第0和第2两端。因此其与 \(h_2(p^2z)\) 的低三线性值为 \(A_{02}+c A_{22}=0\)。局部重数一或直接局部平均说明这一消失对所有 \(g\) 及所有素于 \(p\) 的平移有效。层一无权二尖形式，故低乘积的完整迹到 \(\Gamma_0(p)\) 在特征零已严格为零。另一个常见但无作用的选择是完全不平移高 \(h_{1,\chi},h_2\)：\(h_2\) 在 \(p\) 球形，\(h_{1,\chi}\) 的旧层 \(K_0(p)\) 投影为零，该乘积到层 \(p\) 的迹同样为零。

## 4. 真首矩及其整性

写 \(\Delta_\chi=(h_{1,\chi}-h_{1,0}^{[p]})/(\zeta_n-1)\)，在共同 \(p^2\) 层上看这两个级数。对 \(K\) 中与 \(p\) 和 \(\xi\) 导子互素的整理想写 \(\chi(\mathfrak a)=\zeta_n^{c(\mathfrak a)}\)。其余理想依精确诱导 Euler 因子排除。由于 \(p\) 惰，删去 Fourier 指数被 \(p\) 整除等价于删去 \(p\mid\mathfrak a\)。所以这个真差商的 Fourier 系数模 \(\zeta_n-1\) 是
\[
     [q^m]\Delta_\chi\equiv
       \sum_{{\rm N}\mathfrak a=m}\xi(\mathfrak a)c(\mathfrak a)
       \pmod{\zeta_n-1}.                                       \tag{2}
\]
取整数代表不影响结果。这个原首矩在共同层本身必为非零模 \(\ell\) 形式。事实上比较 \(\rho_{1,0}\) 的两条 adjoint 平面角色，或在 \(G_K\) 上比较 \(W_1=\varepsilon\oplus\delta({\bf1}\oplus\varepsilon)\)，得 \(\xi/\xi^c=\delta|_{G_K}\)。平衡二色支乘有理二次角色亦不改此比。\(Kk/K\) 的次数二与 \(H_\chi/K\) 的次数 \(n\) 互素，故 Chebotarev 给一个好素 \(u\) 裂于 \(K\)、惰于 \(k\)，且在 \(u=\mathfrak u\bar{\mathfrak u}\) 有 \(c(\mathfrak u)\not\equiv0\bmod\ell\)。其层外第 \(u\) 系数模剩余极大理想正是 \(2\xi(\mathfrak u)c(\mathfrak u)\ne0\)。因此与归一化 \(h_2(p^2z)\) 相乘也在共同层非零。取迹和执行 (1) 的节点乘法仍是额外两步。允许乘固定的素于 \(p\) 的平移并将低高两项用同一平移。由第3节，精确等式
\[
 h^{(1)}=\operatorname{Tr}\big(\Delta_\chi(z)\,h_2(p^2z)\big)
 =\frac{\operatorname{Tr}(h_{1,\chi}(z)\,h_2(p^2z))}{\zeta_n-1}
\]
在特征零成立。完整迹按有限指数**求和**，不除该指数。由 Harris–Kudla，\(h^{(1)}\) 的每个特征零非零分量均具有非零的原中央值。

若公共层 \(N\) 与所有额外平移的指标均素于 \(\ell\)，取素于 \(\ell\) 的细层，扩系数含相应根单位。在固定 Weil pairing 的连通分量用 Katz 定理1.6.1、推论1.6.2将 (2) 的整除提升到整截面；若用全部行列式分量，每分量的标准尖须同时检验，来自同一 \(\Gamma_1\) 形式的分量由 diamond、根单位自同构给出，用同一自同构搬运分子分母，与原理想 \((\zeta_n-1)\) 只差单位。亦可先在几何连通的 \(X_1(N)\) 做整除，再拉回细层。所有上述模映射和素于 \(\ell\) 平移保持整截面，未归一化迹亦然。原始若 \(\ell\mid N\)，本节不凭一个尖的级数断言所有坏层整性；可直接对最终层 \(p\) 的特征零迹 \(h^{(1)}\) 验证整性及其约化，也可以在每个实际竖分量/相关尖另证整性。层 \(p\) 自身始终与 \(\ell\) 互素。

把这个 \(h^{(1)}\) 代入 (1)。一旦由其真实 theta 离散对数矩和 Brandt 节点得出任何一项违反整除，即可排除相应原数据；先前低乘积中央因子即使被负根号强制为零，亦不改变第3节的精确消失和此高层判据。这里尚未证明全迹及其与每一原节点的乘积普遍非零。多个有限处测试可再作公分母清理和整饱和，须保同一高三重积的谱支撑。

- Emerton, *Supersingular elliptic curves, theta series and weight two modular forms*, (0.2), Thm 0.5, pp.5–6：[作者全文](https://math.uchicago.edu/~emerton/pdffiles/two.pdf#page=6)。
- Dimitrov–Nyssen, *Test vectors for trilinear forms when at least one representation is not supercuspidal*, Thm 5(a)：[全文](https://arxiv.org/pdf/1005.0724#page=10)。
- Katz, *p-adic properties of modular schemes and modular forms*, Thm 1.6.1、Cor. 1.6.2；Harris–Kudla, *On a conjecture of Jacquet*, (0.1)：[全文](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf#page=1)。


## 5. 同一 Artin 表示的奇、偶两项

\(\chi^{-1}=\chi^c\)，所以 \(V_\chi=V_{\chi^{-1}}\) 为同一个表示。可选同一第二条 spin，第一条依次用 \(\xi\chi,\xi\chi^{-1}\)。因此在原中心值支撑上容许同时取奇、偶两个独立的整除。令 \(z=\zeta_n\)，在共同层定义
\[
 D_1=\frac{h_{1,\chi}-h_{1,\chi^{-1}}}{z-z^{-1}},\qquad
 D_2=\frac{h_{1,\chi}+h_{1,\chi^{-1}}-2h_{1,0}^{[p]}}{z+z^{-1}-2}.
\]
两分母的主理想分别是 \((z-1)\)、\((z-1)^2\)。逐个与 \(p\) 互素的原理想 \(\mathfrak a\) 求 Fourier 系数，若 \(\chi(\mathfrak a)=z^c\)，相应 Laurent 多项式为 \((z^c-z^{-c})/(z-z^{-1})\) 和 \((z^c+z^{-c}-2)/(z+z^{-1}-2)\)，各自整；在剩余域的值为 \(c,c^2\)。因此 \(D_1,D_2\) 的级数皆有整系数。对与全部导子互素的指标 \(m\)，将 \(\mathfrak a\) 与 \(\bar{\mathfrak a}\) 配对，利用 \(\xi^c/\xi=\delta|_{G_K}\)。第一项在 \(\delta(m)=+1\) 消失，第二项在 \(\delta(m)=-1\) 消失。分别选裂于 \(K\)、在 \(k\) 惰/裂且 \(c\ne0\bmod\ell\) 的素数，两个非零系数分别为 \(2\xi(\mathfrak a)c\) 与 \(2\xi(\mathfrak a)c^2\)。故它们在共同层的两个级数线性无关。乘非零 \(h_2(p^2z)\) 仍线性无关；与第4节相同的整模型条件适用。按第3节取迹时低补偿项在特征零为零，两个迹皆仅支撑于同一 \(V_\chi\) 的非零谱。迹后独立性另需证明。

还有一个无整分母的 \(p\) 局部计算能区别这两阶的可见性。设 \(c(x)\in\mathbf F_\ell\) 是原 tame \(\chi\) 在 \(\mathbf F_{p^2}^\times/\mathbf F_p^\times\) 的约化离散对数，要求它非零（本处原 \(p\) 惯性在旋转商指数至多3，\(\ell\ge5\)）。取有限剩余域扩张包含 \(p(p-1)\) 次单位根。在每个由 \(({\rm Tr}\,x,{\rm N}\,x)\) 指定的纤维上 \(c(x)\) 的和为零，因为非实元素与 \(x^p\) 成对，\(c(x^p)=-c(x)\)，而 \(\mathbf F_p^\times\) 上为零。平方和则在任一 \(c(x)\ne0\) 的纤维为 \(2c(x)^2\ne0\)。对 \(\mathbf F_p\times\mathbf F_p^\times\) 作 Fourier 变换的阶 \(p(p-1)\) 素于 \(\ell\)，所以存在非零的
\[
     \sum_{x\in\mathbf F_{p^2}^\times}
      c(x)^2\,\mu({\rm N}x)\,\psi(a\,{\rm Tr}x).
\]
当 \(a=0\) 时，每个给定范数的核陪集上 \(c\) 取遍 \(\mathbf F_\ell\) 相同次数（范数一群在 projective torus 余指数二），\(\sum_{i\bmod\ell} i^2=0\)。当 \(\mu=1\) 时，迹零的非零元素属于同一个二阶 projective 类，\(c=0\)；固定任一非零迹，其全部元素各取正好一个来自除迹零以外所有 projective 类的代表，同样平方和为零。因此非零结果确有 \(a\ne0,\mu\ne1\)；以 \(x\mapsto a^{-1}x\) 可固定 \(a=1\)，仅乘非零 \(\mu(a^{-2})\)。一次平方差在这些真实局部 Gauss 和上可见，线性差在同一局部对称测试上完全消失。此处只用可逆的加法与乘法 Fourier 变换，未从局部 Gauss 和推出全球否定。

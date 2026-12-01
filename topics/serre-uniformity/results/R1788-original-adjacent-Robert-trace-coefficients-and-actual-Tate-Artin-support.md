# R1788　原坏素的第二个相邻横坐标系数、射影类群与实际 Tate 分母位的 Artin 和

令 \(A=A_D\) 为 R1771 的 Gaussian 平方自由扭或 R1772 的六角无立方扭，\(p>37\) 在相应 \(K\) 惰且 \(p\mid D\)。令 \(k=\mathbf F_{p^2},\ e=p^2-1,\ \delta=1/2\)（Gaussian）或 \(v_p(D)/3\)（六角），并记
\[
 d=e(1-\delta),\qquad b=d-p+1,\qquad b_0=e-b,\qquad
 Y_D=X_{d-p-1}=X_{b-2}.                                      \tag{1788.1}
\]
\(X_j\) 是 R1771.(5–7) 或 R1772.(5–6) 的**同一条**原横坐标射线迹 \(X(T)\) 在同一整 Teich 参数中的系数。各处说 \(X_j\ne0\bmod p\) 均指未歧系数环的约化。两种完整积分规范已分别给出 \(X_d\ne0\bmod p\iff p\nmid g_D\)。本文对 \(Y_D\) 不要求 \(p\nmid g_D\)。

若 \(Y_D\ne0\bmod p\)，则对任意给定的 \(F[p]\simeq A[p]\)，可相容提升的最高整层是 \(s=\min_{\ell:v_\ell j(F)<0}v_p(-v_\ell j(F))\)。空集取无穷，特别整数 \(j(F)\) 时 \(F\sim_{\mathbf Q}A\)。因而在这三种原坏素上，若某一标记的最高整层小于 \(s\)，则同时有
\[
        X_d=X_{d-(p+1)}=0\pmod p.                                \tag{2}
\]
第一槽来自 R1776，第二槽由本篇证明。两槽均零的分支保留；这里不宣称这两个零条件在算术上独立。还给出原分母支的更精确结果。若 \(M=s=\nu<\infty,\ Y_D\ne0\bmod p\)，同一原 Robert 单位在**至少一个**达到最浅深度 \(s\) 的分母位具有非 \(p\) 次幂的实际剩余像，所有这些位的有权向量和由本位 \(Y_D\) 的非零 Artin 值决定。这里 \(M,\nu\) 沿 R1771–72、R1778、R1783、R1785；\(M=\infty\) 是全层相容，\(\nu\) 是给定本位 CM 零截面的最高层。

## 1　换到反 Cartan 自身，保留原函数

写 \(L=K(A[p]),\ C=\operatorname{Gal}(L/K)\subset k^\times,\ \gamma=\gamma_D\)。令 \(\chi=\gamma^{1-p}\)，\(W=\operatorname{ad}^0_{\rm anti}A[p]\) 在 \(C\) 上是 \(\chi,\chi^p\) 的有理角色对，\(V=W^\vee(1)\) 在 \(C\) 上为 \(\gamma^2,\gamma^{2p}\)。令 \(H=\ker\chi,\ P=L^H\)；这是含 \(K\) 的原射影分点域。以 \(E_W\in\mathbf Z_p[C]\) 表上述 **\(W\)** 角色对的 Teich 幂等元。两角色对不同，因为 \(|C|\ge e/3>3p+1\)。本篇使用 \(W\) 型全局单位作为 \(W\) 值 Artin 同态的输入。

选 R1771 §3 的 Rubin 完整 \(\eta=\Lambda(P_0)\)（Gaussian）或 R1772.(7) 的完整射线范数 \(U\)（六角）。平滑元 \(B\equiv1\bmod6f\)，Gaussian 取 \(B\equiv i\bmod p\)，六角取 \(B\bmod p\) 生成 \(k^\times\)；均与全部导子互素。取 \(\sigma\in C\) 属固定本位的惯性，使 \(\chi(\sigma)\notin\mathbf F_p\)（其旋转阶至少 \((p+1)/3>2\)），令
\[
   u=E_W(\sigma-1)\eta \quad\hbox{或}\quad u=E_W(\sigma-1)U
\]
为 \(\mathcal O_L^\times\otimes\mathbf Z_p\) 中的元素，单位使用加法模记号。六角 \(f=1\) 时原值只在唯一 \(p\) 位可能有非零赋值，\(\sigma-1\) 使之为单位。模 \(p\) 计算可取各整指数的整代表。置 \(u_P=|H|^{-1}\mathrm N_{L/P}u\)；它是原 \(P\) 的完成单位，拉回 \(L\) 准确等于 \(u\)，因为 \(H\) 在 \(E_W\) 上恒等且阶素于 \(p\)。根单位的 \(p\) 型是 \(\bar\omega\)，与 \(W\) 不同。

在好辅助的惯性 Teich 参数上，\(\chi\) 的次数是 \(b\)，共轭次数是 \(b_0\)。Gaussian 由 R1771.(2) 得 \((1\mp e/4)(1-p)\equiv e/2-(p-1)\pmod e\)。六角令 \(h=v_p(D)e/6\)，R1772.(3) 给 \((1-h)(1-p)\equiv d-(p-1)\pmod e\)。二者均有 \(p\nmid b(b-1)b_0\)，且 \(p+1<b,b_0<e\)。两数不同，各阶的惯性作用在 \(\mathbf F_p\) 上不可约。在同一参数下，以 \(z=\int\omega\) 则 \(z(T)=T+O(T^{e+1})\)，只比较小于 \(e\) 的系数。

在 \(T(P_0)=\varpi\) 的原形式评价前投上述幂等元。其对数项只在 \(j=b,b_0\bmod e\) 出现。本位 \(j=b\) 系数为
\[
 A_b^T=
 \bigl([\chi(\sigma)]-1\bigr)\,
 c_*\frac{12(B^b-NB)}{b(b-1)}\,X_{b-2},
 \quad c_*=1\quad(\mathrm{Gaussian}),\qquad
 c_*=\frac e{6|C|}\quad(\mathrm{hexagonal}).                        \tag{3}
\]
Gaussian 用同一 \(\Lambda\) 的二阶平移 Robert 公式；\(b\equiv2\bmod4\)，故 \(B^b-NB\equiv-2\)。六角在 R1772.(8) 用完整 \((y,v)\) 射线代表、换 \(E_W\) 后，首轴的有限权为 \(\epsilon(v)^{p-1}\)，它等于 \(\epsilon(v)^{-2}\)，因为 \(\epsilon(v)\in\mu_6,\ p\equiv-1\bmod6\)；这正是原 \(X(T)=\sum_v\epsilon(v)^{-2}x_1(vS_0+T)\) 的权。对 \(y\in k^\times\) 正交给因子 \(e/(6|C|)\)，不除可能含 \(p\) 的全部射线扩域次数。\(B^b-NB\ne0\bmod p\)，因 \(B\bmod p\) 是生成元且 \(p+1<b<e\)。在 \(f=1\) 的原点极先除足 \(\Theta\) 的首单项再作对数，\(\log(z/T)\) 首在 \(e\)，\(x(T)\) 惟一极引起的换参修正在 \(e-2\) 后，均在当前窗口外。其它非零导子点的横坐标展开整。以上各步骤沿 R1771.(8)、R1772.(8–10)，本篇次数为 \(b\)、不是旧 \(d+2\)。

## 2　由原单位读真正的本位 Artin 值

在 \(K_p\) 取 \(\pi^e=-p,\ E=K_p(\pi)\)。R1783 §3 与 R1785 §2 给 \(\chi(p)=1\)，故 \(P_w\subset E\)，在 \(K_p\) 上全驯，剩余域正是 \(k\)。也可由本地互反验 \(E/K_p\)：\(\mathrm N_{E/K_p}(\pi)=p\)，单位上的商为 \(k^\times\)。其与 \(P_w\) 的相对次数素于 \(p\)。二者和计算 (3) 的域合成后只需扩大未歧常数，\(\varpi/\pi\) 为未歧单位，因为二者同赋值且惯性按相同 Teich 根单位作用（R1776 §2）。定义 \(A_b=(A_b^T(\varpi/\pi)^b)\bmod p\)。实际 \(A_b\in k\)：\(u_P\) 属原 \(P_w\) 的主单位完成，因 \(E_W\) 杀掉剩余根单位可直接取主单位；其本位对数在 \(E\) 内。模 \(\pi^{b+1}\) 它仅有深度 \(b\) 和可能较浅的 \(b_0\) 两个系数。用未歧 Teich 代表逐次取 \(\pi\)-首位，因 \(0<b,b_0<e\)，在任一中间次数换未歧代表只影响再加 \(e\) 以后的位，故这两系数都在 \(k\)。无需从额外未歧常数域取迹再反除其次数。投影后整形式单位从 \(\min(b,b_0)\) 阶开始，这个数大于 \(p+1\)；其实际对数/指数等距。若要在评价前截断，\(\log(1+Z)\) 的第 \(j\ge p\) 项的深度至少 \(j\min(b,b_0)-e v_p(j)>b\)，而 \(1\le j<p\) 分母为单位。故真正评价没有高尾反入 (3)。

若 \(Y_D\ne0\bmod p\)，则 \(A_b\ne0\)。\(u_P\) 在 \(E^\times/E^{\times p}\) 的首深度是 \(b\) 或较小的 \(b_0\)，非 \(p\) 倍且小于 \(e\)；根据 \((1+x)^p\) 的深度，这是真实局部非 \(p\) 次幂。\(L/P\) 次数素于 \(p\)，故 \(u\) 在 \(L\) 的相应 \(p\) 位亦非 \(p\) 次幂。它的 \(C\) 轨模 \(p\) 恰是整个 \(W\) 单位分量：在虚二次底域上 Dirichlet 的无穷位置换为 \(C\) 的正则表示，非平凡角色块的整秩为一，模 \(p\) 简单。

现在令 \(z\) 是原给定 \(F[p^M]\simeq A[p^M]\) 下一层差的 \(W\) 投影。可通过相容基逐层取该标记；余边界在 \(G_P\) 为零。因此其在 \(G_P\) 是有原矩阵标记的加法同态，改变整个类在有理范围中的坐标只统一改变目标基。若 \(M<\nu\)，它在本位全零。若 \(M=\nu\)，R1775 §3、R1785 §3 的实际分点比较给出下列两个完全指定的单位测试：\(m=b_0\) 的有关 Artin–Hasse 单位都被杀，而
\[
 \Phi_w:k\longrightarrow W,\qquad
 \alpha\longmapsto z\bigl(\mathrm{Art}_E(E_p([\alpha]\pi^b))\bigr)       \tag{4}
\]
是 \(\mathbf F_p\)-线性同构。这里固定算术互反。若换几何互反则所有地方一齐反号。说明全称：上述精确点域在范数域给全部 \(\alpha'\bar c\,u^{-b}\) 的 Artin–Schreier 线（Gaussian 的同一方程是 R1775–76 的 \(\delta=1/2\)，较大 \(b_0\) 也由跳数直接消去）。任一 \(m=b_0\) 的 \(d\log E_p\) 只在 \(mp^j\) 贡献，而 \(p\nmid b,\ m\ne b\)。未歧常数可能扩大的范数反降由 R1785 §3 已证。在原 \(E\) 上上跳仍是 \(b\)（同分歧指数的未歧基变保持），故 \(U_b/U_{b+1}\) 上映射非零。该层等于 \(k^+\)，原惯性按非有理标量的角色作用；核稳定，故为零。式 (4) 的加法性也可由截到 \(\pi^{b+1}\) 直接看出。整个 (4) 由给定 \(F,A\) 的相同 \(p^M\) 标记定义，绝不把局部同构任取为一。

\(E_p([\alpha]\pi^m)\) 与 \(\exp([\alpha]\pi^m)\) 在所用精度相同：其对数从 \(j=1\) 起的附加项有深度 \(mp^j-ej>b\)（\(m=b,b_0\)）。因而将原 \(u_P\) 的实际对数分成这两项、用范数互反，得到
\[
 z(\mathrm{Art}_{P_w} u_P)
   = [E:P_w]^{-1}\Phi_w(A_b) \quad (M=\nu).
                                                                    \tag{5}
\]
此处只反除真实的驯 \(p'\) 因子。即使 \(b_0<b\) 且该槽非零，也由同一个 \(z\) 全杀。若 \(M<\nu\)，(5) 的左侧为零。式 (5) 的成立不需要 \(s>M\)：R1775 的有限 Honda 图格和 \(z|_{G_{P_w}}\) 只涉及该当地标记。

## 3　一次辅助素杀原 \(W\) 类群，排两种先退

设 \(Y_D\ne0\bmod p\)。在 Gaussian 可直接对 §1 的原满导子 \(\eta\) 和 \(E_W\) 用 Rubin Cor.9.8（乘 \(\sigma-1\) 在该块可逆）；所得 \(\mathrm{Cl}(L)[p^\infty]^W=0\)。六角沿 R1772 §3 的一次辅助素证明，特说明本次的角色和所有交域。假设 \(\mathcal A=\mathrm{Cl}(L)/p\) 的 \(W\) 块非零。令 \(\mathcal H/L\) 为最大初等未歧 \(p\) 扩张，\(J=L(\sqrt[p]{\langle Cu\rangle})\)，其群为 \(V=W^\vee(1)\)，在 \(C\) 上不可约、非平凡且异于 \(W\)。\(J\) 确在 \(p\) 分歧：若未歧，当地 Frobenius 值被整个本位惯性稳定，但 \(V\) 在该惯性上无不变量，便应完全分裂，违反 §2 的真非 \(p\) 次幂。故 \(J\cap\mathcal H=L\)。\(L(\mu_{p^2})/L\) 的 \(p\) 部全歧且平凡角色，\([L:K]\) 素于 \(p\)；半单性使 \(\mathcal H,J,L(\mu_{p^2})\) 在 \(L\) 上的群为直积。可取一实际 \(\mathfrak q\) 在 \(L/K\) 全裂，\(v_p(N\mathfrak q-1)=1\)，某上位代表指定的非零 \(W\) 理想类，且原单位在该位的 \(p\) 次剩余非零。取 \(K(\mathfrak q)/K\) 的次数 \(p\) 子域，完整提升 R1772.(7) 的平滑单位、按原 \(\sigma-1\) 再按 \(E_W\)；Rubin Th.7.4、Cor.7.7 给提升的范数一及剩余指数 \((N\mathfrak q-1)/p\)。因此 R1772.(12–13) 的 Hilbert 90 主理想关系在 \(E_W\mathbf F_p[C]\) 上成立。该块为域，所得群环元素在所选剩余检测中非零，故不可能杀该非零理想类。由此
\[
            \mathrm{Cl}(L)[p^\infty]^W=0
       \quad\text{且}\quad
       \operatorname{Hom}_C(\mathrm{Cl}(P)/p,W)=0 .                      \tag{6}
\]
第二项用 \([L:P]\) 素于 \(p\) 的理想延拓与范数。完整射线到 \(L\) 的范数在六角情形仍可能含 \(p\)，未对其作除法。这里 (6) 是 Artin 的 \(W\) 类群块直接为零，R1771–72 用 \(V\) 类群加局部单位的证明则保其原角色。

若 \(M<\min(s,\nu)\)，原首差在 \(G_P\) 上所有有限位未歧、本位为零：潜好异 \(p\) 惯性有限 \(p'\)，潜乘法的真实指数均含 \(p^{M+1}\)，本位标记可多升一层。其反 Cartan 部被 (6) 杀去；Cartan 迹零部对应 \(\epsilon_K\)，由 \(h(K)=1\) 和 \(p'\) 下降也为零。原模剩余作用群阶素于 \(p\)，故全首差是余边界，可改基再升一层。矛盾。

若 \(M=\nu<s\)，则 \(z\) 在 \(P\) 的 \(p\) 外都未歧，所以主单位 \(u_P\) 的全局 Artin 和只有 \(w\mid p\) 可贡献。每项等于 (5) 的**同一向量**。确 \(C/H\) 在 \(w\mid p\) 上传递；在真全局 \(\langle Cu_P\rangle\bmod p\) 的 \(W\) 上，本位映射是 \(C_w\) 等变。\(C_w\) 已含一个非有理正则标量，在源与靶均生成同一个二次域作用；任一 \(C_w\) 等变映射已是 \(C\) 等变（源靶均为同一简单 \(C\) 模）。故另一上位 \(gw\) 的值为 \(g z_w(g^{-1}u_P)=z_w(u_P)\)。\(w\mid p\) 的数目整除 \(|C|\)，素于 \(p\)，而 (5) 非零，与主理想的 Artin 和为零冲突。这样排除了两种 \(M<s\) 的可能；\(M\le s,\nu\) 是原 Tate/Honda 局部上界。无穷情形依相容有限树与 Faltings 同源定理。得到 (2) 和首段全层结论。

## 4　同一行在真实分母上的剩余

固定 \(M<\infty\)，令 \(S_M\) 只含原 \(\ell\) 满足 \(v_p(m_\ell)=M,\ m_\ell=-v_\ell j(F)>0\)。在 \(S_M\) 以外的异 \(p\) 位，\(z|_{G_P}\) 未歧，故对 \(u_P\) 没有惯性贡献。在 \(S_M\) 的每个上位嵌入中，取原 \(F\) 的 Tate 基，按给定模 \(p\) 标记送回 \(A[p]\)。置 \(N_w\) 为此基中的本原幂零矩阵（取上右一），并以约定的 \(\zeta_p\) 记录 Tate 幺幂惯性；两者须按同一基共同运输。可能的二次标量对两条曲线完全相同：\(A\) 的有限 \(p'\) 惯性与残余的 Tate 标量相等，主同余核无 \(p'\) 挠。于是真首差在惯性为
\[
       (m_\ell/p^M)\,t_\ell\,\operatorname{pr}_W N_w,\quad
       t_\ell(g)=\log_{\zeta_p}\bigl(g(\ell^{1/p})/\ell^{1/p}\bigr)
                       \quad(g\in I_\ell).
\]
局部单位在最大未歧扩域有 \(p\) 次根，故此式只需 Tate 参数的赋值。非裂 Cartan 没有非零幂零元，故 \( \operatorname{pr}_W N_w\ne0\)。\(P/\mathbf Q\) 在这里未歧，因残余惯性标量。在 \(K\) 分裂时 residual Frobenius 属非裂 Cartan，Tate 的两个有理本征值迫它为标量、\(\ell\equiv1\bmod p\)。惰时 Frobenius 在反射陪集，迹零给 \(\ell\equiv-1\bmod p\) 并有射影阶二。所以每上位 \(w\mid\ell\) 的剩余次数 \(f_w\) 分别是 \(1,2\)，均有 \(p\mid \ell^{f_w}-1\)。用算术 Artin 在单位的真正方向，
\[
 t_\ell(\mathrm{Art}_{P_w} u_P)=
   -\log_{\bar\zeta_p}\big(\bar u_{P,w}^{(\ell^{f_w}-1)/p}\big).
\]
这是驯 Hilbert 符号：互换单位和一致化元取逆，而算术 Frobenius 对单位的 \(p\) 次根取 \(|k_w|\) 次幂。\(e(P_w/\mathbf Q_\ell)=1\)，无额外因子。对完成单位取模 \(p\) 的任一真单位代表，右侧不变。令 \(n_p=\#\{w\mid p\}\)（在 \(P/K\)），全局互反现给
\[
 \sum_{\ell\in S_M}\frac{m_\ell}{p^M}
   \sum_{w\mid\ell}\log_{\bar\zeta_p}
       \big(\bar u_{P,w}^{(\ell^{f_w}-1)/p}\big)\operatorname{pr}_W N_w
   =\begin{cases}
      n_p [E:P_{w_p}]^{-1}\Phi_{w_p}(A_b),& M=\nu,\\
      0,&M<\nu .
     \end{cases}                                                      \tag{7}
\]
\(w_p\) 取一个实际 \(p\) 位。(7) 也在 \(Y_D=0\) 时成立：若 \(u_P\bmod p\) 全零便逐位为零，否则它的 \(C\) 轨仍是同一个简单 \(W\) 块，证明各 \(p\) 位同步的论证相同。故 \(M=s=\nu\) 且 \(Y_D\ne0\) 时，左侧至少有一个真非 \(p\) 次剩余，它只能位于 \(S_M\)。此结论不把不同 \(\ell\) 或不同上位的和假设为不相消。在 \(M<\nu\) 或 \(Y_D=0\) 时保留实际的零和条件。

来源为 [Rubin，AWS，§§7–9](https://swc-math.github.io/notes/files/99RubinCM.pdf)，[CEGM，§3.1–3.5](https://arxiv.org/pdf/1608.06059) 及 R1771–72 的同一完整单位、R1775–76 的原有限 Honda 点域、R1783–85 的实际 Artin–Hasse 测试。
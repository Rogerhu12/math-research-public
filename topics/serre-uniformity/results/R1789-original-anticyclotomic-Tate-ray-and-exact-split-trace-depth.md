# R1789　原最浅 Tate 分母给出恰当的反圆分射线角色和全部好分裂迹差的二倍窗

设 \(A=A_D\) 是 R1769 的 Gaussian 或六角有理 CM 曲线，\(K\) 是其虚二次域，\(p>37\) 在 \(K\) 惰，允许 \(p\mid Dg_D\)。给定 \(F/\mathbf Q\) 及一个实际全局标记 \(F[p^n]\simeq A[p^n]\)，\(n\ge1\)，不要求 \(j(F)\) 为整数。令
\[
 m_\ell=-v_\ell j(F)>0,\quad t_\ell=v_p(m_\ell),\quad
 s=\min_{\ell}t_\ell,\qquad
 S_n=\{\ell:v_\ell j(F)<0,\ t_\ell<2n\},\qquad
 d=(2n-s)_+.                                                    \tag{1789.1}
\]
空分母时 \(s=\infty,d=0\)。原标记使 \(s\ge n\)。下文证明
\[
 \boxed{\quad
 \min(2n,s)=\min_{q\ {\rm 好},\,q\ne p,\,q\ {\rm 分裂于}\ K}
                   \min\big(2n,v_p(a_q(F)-a_q(A))\big).\quad}      \tag{2}
\]
这里好是两条曲线均好，\(v_p(0)=\infty\)。当 \(s<2n\)，极小值由有正密度的真好分裂素实现。更精确的逐素公式见 (6)、(8)，当 \(S_n\) 只有一个有理素时，所有截断估值由该素的**循环剩余群中的幂剩余性**和原 CM Frobenius 决定。R1778 已付空分母时的二倍全局同余；R1729 的惰素读数来自反 Cartan 首退。本篇计算在 \(G_K\) 上另一个有不同分歧支撑的 Cartan 分量，适用于 \(s=n\)。

## 1　原 Cartan 投影和精确惯性

以 \(T_pA\simeq O=\mathcal O_{K_p}\) 识别 CM 轴。选任一提升给定标记的整基，并在模 \(p^{2n}\) 写
\[
 c(g)=(\rho_F(g)\rho_A(g)^{-1}-1)/p^n\bmod p^n .
\]
原来共同的行列式是圆分角色，故 \(c\) 迹零。平方为零使它在整个 \(G_{\mathbf Q}\) 上是一余循环。整端同态模分解为 \(O/p^n\) 的乘法和反线性补 \(W_n\)；后者每个算子在 \(\mathbf Z/p^n\) 上迹零。因此
\[
      \lambda=\operatorname{pr}_{O}(c)|_{G_K}:
      G_K\longrightarrow O^-/p^n O^- ,\qquad
      O^-=\{x\in O:\bar x=-x\}.                                     \tag{3}
\]
\(G_K\) 在源标记的 Cartan 乘法上作用平凡，故这是与基提升无关的**真正加法同态**。复共轭将其取负：在 \(c(sgs^{-1})\) 中两项 \(c(s)\) 的差投 Cartan 后为零，\(s\) 在 Cartan 上是共轭。任何两种同样的层标记若需比较，在绝对不可约剩余上逐层用 Schur 知相差可整提升的标量，亦不改 (3)。

本位 \(p\) 的 \(\lambda\) 逐元素为零。\(p\nmid D\) 时由 R1765 §5 的原好超奇异整格，\(p\mid D\) 时由 R1778 §2 在真实 Honda \(\beta\in p^nR'\) 上的三重 Baer 计算和 \(p'\) 驯反降。这是本位证明，只用给定的标记；原 \(F\) 在 \(p\) 潜好由其同模不可约惯性已知，不要求其它素处潜好。任一异 \(p\) 潜好位的联合惯性有限 \(p'\)，因而 \(\lambda\) 于该位未歧，包括 \(2,3\) 的野惯性。

其余 \(\ell\) 是真 Tate 位。原残余惯性在 \(A[p]\) 上必须为标量：在 \(F\) 的 Tate 基中除去二次符号后，若剩余幺幂非平凡，将有阶 \(p\)，而 \(A[p]\) 的 CM 正规化子阶素于 \(p\)。同理模 \(p^n\) 的 Tate 惯性指数 \(m_\ell\) 被 \(p^n\) 整除，因为 \(A\) 在异 \(p\) 惯性上的像有限 \(p'\)，其任何标量剩余原像在该像中仍是同一二次标量。该标量等式也对高野惯性成立。特别 \(K\) 的二次商在 \(\ell\) 未歧（标量含于 Cartan），所以 \(K_{\mathfrak l}/\mathbf Q_\ell\) 未歧。用给定标记运输真正 Tate 基到 \(A[p^n]\)，以 \(N_{\mathfrak l}\) 记上右一的本原幂零算子。选该基的同一个 \(\zeta_{p^n}\) 定义
\[
 t_{\ell,n}(g)=\log_{\zeta_{p^n}}\!\big(g(\ell^{1/p^n})/
                   \ell^{1/p^n}\big),\qquad g\in I_{K_{\mathfrak l}} .
\]
它满射到 \(\mathbf Z/p^n\)。Tate 参数的单位部分在最大未歧扩域有 \(p^n\) 次根，故在惯性上准确有
\[
   \lambda(g)=\frac{m_\ell}{p^n}\,t_{\ell,n}(g)\,
                 J_{\mathfrak l},\qquad
     J_{\mathfrak l}=\operatorname{pr}_{O}(N_{\mathfrak l})\in O^-/p^n.
                                                                    \tag{4}
\]
\(J_{\mathfrak l}\) 是该秩一模的生成元：若模 \(p\) 的 Cartan 投影为零，则非零幂零元属于 \(z\mapsto a\bar z\) 的平面，但其任一非零元平方为非零范数标量。替换 Tate 方向的原始根时 \(t_{\ell,n}\) 和 \(J_{\mathfrak l}\) 共同变换，(4) 无任意尺度。

在每个这样的 \(\ell\)，\(f_{\mathfrak l}=[K_{\mathfrak l}:\mathbf Q_\ell]\) 为 \(1\) 或 \(2\)，有 \(\ell\equiv\epsilon_K(\ell)\bmod p^n\)。确在分裂处 \(\rho_A(\mathrm{Fr}_\ell)\) 是 Cartan 乘法；由 Tate 的本原 \(\mu_{p^n}\) 特征线，它有有理本原本征向量，因此在 \(O/p^n\) 上是标量（任一此向量作为 \(O/p^n\) 元为单位）。约比较两个 Tate 对角元给 \(\ell\equiv1\)。在惰处分属反射陪集，反线性算子迹零，而 Tate Frobenius 的迹为共同二次号乘 \(\ell+1\)。若原二次号分歧，固定任一 Frobenius 提升仍给同一比较。因此 \(\mu_{p^n}\subset K_{\mathfrak l}\)，且负位绝不在 \(2,3\)。每个 \(\mathfrak l\mid\ell\in S_n\) 的惯性像为精确阶 \(p^{2n-t_\ell}\) 的子群，且只驯分歧。由 \(h(K)=1\)，全局像由全部惯性生成，故
\[
   \operatorname{im}\lambda=p^{\,n-d}(O^-/p^n),\quad
   [K_\lambda:K]=p^d,\quad
   \mathfrak f(\lambda)=\prod_{\ell\in S_n}\prod_{\mathfrak l\mid\ell}
                   \mathfrak l,\quad K_\lambda=\bar K^{\ker\lambda}.
                                                                    \tag{5}
\]
空支对应平凡域。这里 \(\lambda\) 还是每个 \(p\) 位全分裂的反圆分角色。没有把 \(S_n\) 增到所有原分母。

## 2　原主元给出精确分裂迹

取 \(q\notin S_n\) 为好分裂有理素且 \(q\ne p\)，取 \(\mathfrak q\mid q\)，记 \(\psi_A(\mathfrak q)\in O^\times\) 为该原 CM 轴在算术 Frobenius 上的值。反 Cartan 项与 Cartan 乘法的积仍反线性，迹零，于是
\[
  \frac{a_q(F)-a_q(A)}{p^n}
     =\operatorname{Tr}_{O/\mathbf Z_p}
        \{\psi_A(\mathfrak q)\lambda(\mathrm{Fr}_{\mathfrak q})\}
         \pmod {p^n}.                                                \tag{6}
\]
换共轭素同时共轭两个因子，结果不变。要算第二因子，取任一生成元 \((\alpha)=\mathfrak q\)。以算术互反归一，\(t_{\ell,n}(\mathrm{Art}_{K_{\mathfrak l}}\alpha)=-\log_{\bar\zeta_{p^n}}(\bar\alpha_{\mathfrak l}^{(\ell^{f_{\mathfrak l}}-1)/p^n})\)，因 \(\ell\) 是当地一致化元，单位与一致化元在 Hilbert 符号中换位取逆。对主元作全局互反，\(q\) 处算术 Frobenius 与所有 ramified 单位项抵，\(p\) 处为零；故
\[
  \lambda(\mathrm{Fr}_{\mathfrak q})=
   \sum_{\ell\in S_n}\frac{m_\ell}{p^n}
    \sum_{\mathfrak l\mid\ell}J_{\mathfrak l}\,
       \log_{\bar\zeta_{p^n}}\!
             \left(\bar\alpha_{\mathfrak l}^{(\ell^{f_{\mathfrak l}}-1)/p^n}
             \right)\pmod {p^n}.                                   \tag{7}
\]
\(K\) 的根单位阶至多六，换生成元不改该 \(p\) 初剩余。每上位的 \(J_{\mathfrak l}\) 与 \(\zeta_{p^n}\) 在同一物理基上取。式 (7) 直接在 \(K\) 的原主元上运算，不需在额外理想类群中选原像。

若 \(S_n=\{\ell\}\)，可完全去掉该式的标记单位而仍逐素给估值。置
\[
      U_\ell=(\mathcal O_K/\ell)^\times/(\mathbf Z/\ell)^\times,
 \quad h_q=\min(n,v_p(\psi_A(\mathfrak q)-\overline{\psi_A(\mathfrak q)})).
\]
该群在分裂时通过两个分量的商识别为 \(\mathbf F_\ell^\times\)，在惰时是 \(\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times\)；阶为 \(\ell-\epsilon_K(\ell)\)，均循环。反圆分性且 \(p\) 奇使有理标量在 \(\lambda\) 中为零；完整射线正合列与 \(h(K)=1\) 给从 \(U_\ell\) 到 (5) 的满射，根单位的像在 \(p\) 部上自动消失。令 \(c_\ell(\alpha)\) 为 \(0\le j\le d\) 中使 \(\alpha\bmod\ell\) 属于 \(U_\ell^{p^j}\) 的最大 \(j\)。循环群到阶 \(p^d\) 群的满射有唯一核，故当 \(s=t_\ell<2n\) 时，(6) 给
\[
       \min(2n,v_p(a_q(F)-a_q(A)))
           =\min(2n,s+h_q+c_\ell(\alpha)).                           \tag{8}
\]
确取纯虚单位 \(\kappa\) 生成 \(O^-\)，则 \(\operatorname{Tr}(\psi\kappa)=(\psi-\bar\psi)\kappa\)。\(\alpha\) 换全局单位或共轭不改 (8)。此式使用真正的 Frobenius \(\psi_A\)、真实余类和原曲线 \(F\)，未把 \(\rho_F\) 认作某一张特征零 CM 扭。

## 3　最低分裂深度与条件密度

\(K(A[p^n])/K\) 与 (5) 的 \(K_\lambda/K\) 线性不交。确其交为循环 \(p\) 扩张，后者离 \(S_n\) 未歧、在 \(p\) 平凡；前者在 \(S_n\) 各位的惯性是有限 \(p'\)（\(A\) 潜好，原 Tate 标记在这里甚至使之为标量）。交域遂处处未歧，由 \(h(K)=1\) 平凡。此处使用**线性** CM 分点域而非只用同一个射影剩余角色。两域均在 \(\mathbf Q\) 上 Galois，故可对分裂有理素同时指定 CM 的共轭 Frobenius 类对及第二域的值，只有共同复共轭将两者同时反向；也可在 \(K\) 先取两阿贝尔域的直积，次数一的素理想具有全密度，再按不变事件下降到分裂有理素。

给定 \(K(A[p^n])/K\) 任一实际类 \(u\) 及其共轭，令 \(h=\min(n,v_p(u-\bar u))\)，取代表不影响截断。在具有此类对的好分裂有理素中，(5) 的值均匀遍历阶 \(p^d\) 循环群（对各自定向的 \(K\) 素理想）。所以若 \(s<2n,\ h+s<2n\)，对每个 \(0\le j<2n-s-h\) 有精确条件 Dirichlet 密度
\[
 \Pr\{v_p(a_q(F)-a_q(A))=s+h+j\}
                  =(p-1)/p^{j+1},\qquad
 \Pr\{v_p(a_q(F)-a_q(A))\ge2n\}=p^{-(2n-s-h)} .                    \tag{9}
\]
若 \(h+s\ge2n\) 或 \(s\ge2n\)，该类上的截断值全为 \(2n\)。存在 \(h=0\) 的实际类，因原惰素惯性在 CM 射影上的阶至少 \((p+1)/3>2\)（好 \(p\) 时满阶，Gaussian 坏 \(p\) 时亦由原整模型得到）。故 \(s<2n\) 的最小深度确为 \(s\)，\(s\ge2n\) 时全部至少 \(2n\)，证明 (2)。在 \(s=n\)、多处较浅分母或所有残数有抵消的指定好 \(q\) 上，(6–9) 各自保留其精确量词。密度不提供给定的固定好 \(q\) 上必达最小值，单素支此时由 (8) 单独判定。
# R17：原交叉单位的整全局反圆分障碍及其准确素数支持

**已证明的中间结论。** 下文的非零类来自两个原带标记除子的字面交叉值。它在密度二分之一的研究素数处非零，覆盖 #16 R18 所用的普通素数集合。本文没有证明两个原通常 Selmer 群中至少一个有限；最后准确列出尚缺的相对连接。

## 1. 原单位、系数与陈述

令
\[
 I=\mathbf Q(i),\quad D=137\cdot219=30003,\quad
 M=\mathbf Q(\sqrt D),\quad J=\mathbf Q(\sqrt{-D}),\quad B=IM.
\]
以 \(\chi_D,\chi_{-4},\chi_{-D}=\chi_D\chi_{-4}\) 表示相应二次角色。由本会话 [R15](R15-the-exact-cross-unit-of-the-two-original-marked-divisors.md) 及 #16 的 [R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md)（提交 ceeab22f64d731f11546d9f732c84b9f3a89e42f）的独立类数计算，两个原除子的交叉值是
\[
 U=R_{219}(\operatorname{div}R_{137})
   =\varepsilon^{-15360},\qquad
 \varepsilon=514881482+2972521\sqrt D,\qquad h(J)=40.             \tag{1}
\]
R15 已证明其字符、全部有限处为单位及非挠性。特别 \(U^\sigma=U^{-1}\)，\(\sigma\) 是 \(M/\mathbf Q\) 的非平凡自同构。

取 \(p\ge7,\ p\nmid D\)，置 \(S=\{\infty,2,3,73,137,p\}\)。反圆分 \(\mathbf Z_p\)-扩张的完整商给
\[
 s:G_I\longrightarrow\mathbf Z_p,\qquad s^c=-s,
\]
其中一个拓扑生成元的值规定为 1。换生成元只乘一个 \(\mathbf Z_p^\times\)。膨胀限制和次数二可逆，给唯一的类
\[
 s_{\mathbf Q}\in H^1(G_{\mathbf Q,S},\mathbf Z_p\chi_{-4})
\]
限制为 \(s\)。原 Kummer 类 \(\kappa(U)\) 同样唯一下降为
\[
 u_{\mathbf Q}\in H^1(G_{\mathbf Q,S},\mathbf Z_p(1)\chi_D).
\]
这里下降是限制到相应二次域后取反不变整直因子；投影分母只有 2。

定义具体的整全局类
\[
 \beta_p=s_{\mathbf Q}\cup u_{\mathbf Q}
      \in H^2(G_{\mathbf Q,S},T_p),\qquad
 T_p=\mathbf Z_p(1)\chi_{-D}.                                  \tag{2}
\]
有以下准确结论：

1. 限制到研究素数给整同构
   \[
   H^2(G_{\mathbf Q,S},T_p)\simeq H^2(\mathbf Q_p,T_p)
   \simeq
   \begin{cases}
      \mathbf Z_p,&\chi_{-D}(p)=+1,\\
      0,&\chi_{-D}(p)=-1.
   \end{cases}                                                \tag{3}
   \]
2. 在第一种情形 \(\beta_p\ne0\)，且其生成子格在完整整格中的指数为
   \[
    [H^2(G_{\mathbf Q,S},T_p):\mathbf Z_p\beta_p]
       =p^{v_p(\log_p U)-1}
       =p^{v_p(\log_p\varepsilon)-1}.                         \tag{4}
   \]
   任选相容的 \(p\) 进嵌入，\(v_p(p)=1\)；估价不依赖选择。
3. 因此非零素数，除上述有限例外外，恰为在 \(J\) 分裂的素数，自然密度 \(1/2\)。它包含
   \[
      p\equiv1\pmod4,\qquad (137/p)=(219/p)=-1,                \tag{5}
   \]
   即 #16 [R18](../../Astra-2Sha-a091f83b-20261203/results/R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md)（0ada922f3003c790832aaf7196772cb43642be34）实际 balanced 类所用的密度 \(1/8\) 集合。

## 2. 完整全局整格

令 \(A_p=(\mathbf Q_p/\mathbf Z_p)\chi_{-D}\)，是 \(T_p\) 的离散 Tate 对偶。全局不变元为零，因为角色非平凡且 \(p\) 奇。\(J\) 的基本判别式为 \(-30003\)：它平方自由且模 4 为 1。因此 \(3,73,137\) 处角色分歧，而 \(-30003\equiv5\pmod8\) 给 \(\chi_{-D}(2)=-1\)。在 \(S\) 的每个固定有限处 \(v\ne p\)，都有 \(A_p^{G_{\mathbf Q_v}}=0\)。局部 Tate 对偶给这些地方的 \(H^2(\mathbf Q_v,T_p)=0\)。无穷处用 modified Tate cohomology，在奇 \(p\) 上也为零。

还须排除全局限制的核。一个处处局部平凡的 \(H^1(G_{\mathbf Q,S},A_p)\) 类，限制到 \(J\) 后是取值于 \(\mathbf Q_p/\mathbf Z_p\) 的连续同态。在 \(S\) 上它在分解群为零，在 \(S\) 外已经未分歧，所以通过 \(J\) 的通常理想类群。由 \(h(J)=40\) 及 \(p\ge7\)，该同态为零。限制本身单射，因为次数二群的正次数上同调在 \(p\) 主系数上消失。

Poitou–Tate 的核配对及最后一行，应用于 \(T_p/p^n\) 并取逆极限，给 (3)。没有有限格误差：上述类群论证对每个有限 \(p\) 幂对偶也成立；相应不变元逐层为零，有限群逆系统满足 Mittag–Leffler 条件。唯一可能非零的局部项由
\[
 H^2(\mathbf Q_p,T_p)\simeq(A_p^{G_{\mathbf Q_p}})^\vee
\]
给出。若未分歧 Frobenius 为 \(-1\)，不变元因 2 可逆而为零；若为 \(+1\)，不变元为 \(\mathbf Q_p/\mathbf Z_p\)，其对偶恰为 \(\mathbf Z_p\)。

这里用已刊对偶定理：Milne, *Arithmetic Duality Theorems*, 2nd ed., I §2 及 Theorem I.4.10；[全文](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf)。有限系数的核配对和最后一行分别是该定理 (a)、(b)。各消去项已按本题的角色和类数核完。

## 3. 实际局部杯积与四种 Frobenius

限制到 \(I\)，置 \(\chi=\chi_D|_{G_I}\)、\(W=\mathbf Z_p(1)\chi\)、\(u=\operatorname{res}_Iu_{\mathbf Q}\)。在 \(W\otimes\mathbf Z_p[t]/t^2\) 上把作用乘以 \((1+t)^s\)。短正合列的连接是
\[
             \partial_su=s\cup u=\operatorname{res}_I\beta_p. \tag{6}
\]
将一个 1-cocycle 的任意提升代入余边界，\(t\) 的系数就是该杯积（另一余边界约定只改整体符号）。故 (6) 非零就是原 Kummer 类不能提升到此一阶变形的障碍。

当 \(B/I\) 在 \(v\mid p\) 分裂，选一支把 \(W|_{G_{I_v}}\) 识别为 Tate 线，\(u\) 识别为 \(\kappa(U)\)。当地类域互反的角色—Kummer 配对给
\[
 \operatorname{inv}_v(s\cup\kappa(U))
          =\pm s(\operatorname{rec}_{I_v}U).                 \tag{7}
\]
此公式逐 \(p^n\) 成立，故保留整格；没有 \(L\) 函数 Euler 因子。

**反圆分局部格。** \(h_I=1\)，全局单位是 \(\mu_4\)，在 pro-\(p\) 射线群中没有全局主单位关系。

- \(p\) 惰时，\(\Phi=I_p/\mathbf Q_p\) 为未分歧二次扩张，主单位对数格为 \(p\mathcal O_\Phi\)。设 \(c\) 为其非平凡自同构，取反迹单位 \(\tau\)。反圆分满商给
  \[
    s(\operatorname{rec}x)
       =a_p\frac{\log_px-\log_pc(x)}{p\tau},
       \qquad a_p\in\mathbf Z_p^\times.                     \tag{8}
  \]
  因子 2 可吸收入 \(a_p\)；Teichmüller 部分阶与 \(p\) 互素，故公式适用于所有单位。
- \(p=\mathfrak p\bar{\mathfrak p}\) 分裂时，主单位对数格为
  \(p\mathbf Z_p\oplus p\mathbf Z_p\)，复共轭交换因子。反圆分满商是两因子之差，在任意一处单因子上为
  \[
       s(\operatorname{rec}x)=a_p\log_px/p,
          \qquad a_p\in\mathbf Z_p^\times,                 \tag{9}
  \]
  另一处的相容选择换号。

这说明深度一归一化没有隐藏的 \(p\) 指数。四种 Frobenius 情况为：

| \(\chi_{-4}(p)\) | \(\chi_D(p)\) | 所选 \(I_v\) 上的情况 | \(\operatorname{res}_v\beta_p\) |
|---|---|---|---|
| \(+1\) | \(+1\) | \(I_v=\mathbf Q_p\)，\(\chi\) 平凡，\(U\in\mathbf Q_p^\times\) | 由 (7)、(9) 非零 |
| \(+1\) | \(-1\) | \(\chi\) 为非平凡未分歧二次角色 | 局部 \(H^2=0\) |
| \(-1\) | \(+1\) | \(I_v=\Phi\)，\(U\in\mathbf Q_p^\times\) | (8) 为零 |
| \(-1\) | \(-1\) | \(I_v=\Phi\)，\(c(U)=U^{-1}\) | 由 (7)、(8) 非零 |

最后一行中 \(M_p=\Phi\)，所以 \(B/I\) 在 \(v\) 分裂，Tate 线识别存在。第三行也分裂，但反迹读数为零。非零两行的精确估价都是 \(v_p(\log_pU)-1\)。从 \(\mathbf Q_p\) 限制到 \(I_v\)，局部 invariant 乘 \([I_v:\mathbf Q_p]\in\{1,2\}\)，是 \(p\) 进单位。因此得到 (4)。

这里的对数非零无须新猜想：\(U\) 是当地单位，其对数核只有单位根。若 \(\log_pU=0\)，嵌入单射迫 \(U\) 本身为代数单位根，与 (1) 矛盾。且 \(15360=2^{10}\cdot3\cdot5\) 在 \(p\ge7\) 为单位，故其对数估价可用 \(\varepsilon\) 代替。

结合 (3)，全局类非零恰在表中同号两行，即 \(\chi_{-D}(p)=1\)。非平凡二次角色的分裂素密度为 \(1/2\)。三个平方类 \(-1,137,219\) 独立，故 (5) 密度为 \(1/8\)，且在那里 \(\chi_D(p)=1\)。

还得到准确整理想
\[
 \operatorname{Fitt}_{\mathbf Z_p}
 \big(H^2(G_{\mathbf Q,S},T_p)/\mathbf Z_p\beta_p\big)
   =\big(p^{v_p(\log_pU)-1}\big)\quad(\chi_{-D}(p)=1).        \tag{10}
\]
这是所定义 Artin–Tate 群的完整理想，未识别为任何原椭圆 Selmer 群的理想。

## 4. 原两条 CM 线及 balanced 变形中的实际方向

按 R16 系数约定，置 \(\vartheta=\psi_1/\bar\psi_1\)，
\(W_{a,m}=\chi_{\rm cyc}\psi_a^{-1}\vartheta^{-m}\)。在相应 CM 系数域上逐因子有
\[
 W_{137,m_1}\otimes W_{219,m_2}^{c}
       =\mathbf Q_p(1)\chi\ \vartheta^{m_2-m_1}.             \tag{11}
\]
因为 \(\psi_1\bar\psi_1=\chi_{\rm cyc}\)，二次扭曲相乘为 \(\chi\)，共轭把 \(\vartheta\) 变为逆。因此 (6) 是两角差的法方向；在 \(m_1=m_2\) 的整个对角，该张量变形为常数。普通杯积的上同调次数仍是二，不能仅由 (11) 将其当作 \(u\in H^1\)。

在 (5) 的普通集合，可进一步核一个和 #16 R18 真变形同源的系数因子。取 R18 的准确坐标 \(t=W_1\)，令 \(\kappa_t(g)=(1+t)^{s(g)}\)。R18 表 (4) 的两目标因子在反圆分线上的 Galois 实现，交换全体逆约定至多把 \(\kappa_t\) 换成其逆，可写为
\[
 V_a(t)=\operatorname{Ind}_{I}^{\mathbf Q}(\psi_a\kappa_t^{-1}),
 \qquad
 V_b(t)=\operatorname{Ind}_{I}^{\mathbf Q}(\psi_b\kappa_t).
\]
诱导表示的张量分解给真正直和因子
\[
 \mathcal W(t)=
   \operatorname{Ind}_{I}^{\mathbf Q}
          (\chi_{\rm cyc}\chi\,\kappa_t^{-2})
       \ \subset V_a(t)\otimes V_b(t).                     \tag{12}
\]
在 \(t=0\)，它分裂为
\[
  \mathbf Q_p(1)\chi_D\ \oplus\ \mathbf Q_p(1)\chi_{-D}.
\]
具体取两个诱导基，在 \(G_I\) 上一阶作用为
\(\operatorname{diag}(1-2ts(g),1+2ts(g))\)，共轭交换两基。换到和、差基后，两个中央直因子之间的一阶项恰为 \(\pm2s\)。所以原 \(u_{\mathbf Q}\) 向 \(\mathcal W(t)/t^2\) 的提升障碍为
\[
                         \pm2\beta_p.                     \tag{13}
\]
这里 (12) 是两目标变形表示的张量因子，(13) 是此因子中的连接；没有断言 balanced 类的 regulator 等于它。由 (5) 和本文主结论，这个实际提升障碍在 R18 全部允许素数处非零。

### 同一个 rank-four 点的另一 CM 分支

这一障碍可以在 R18、R19 共用的原 rank-four 表示中辨认。写 \(r=r_ar_b\)，消去两文在张量中相消的有限 Dirichlet 重分配后，置
\[
 F=\operatorname{Ind}_I^{\mathbf Q}(\psi_a r),\qquad
 H=\operatorname{Ind}_I^{\mathbf Q}r.
\]
R18 的 \(g\otimes h\) 含 \(H\)，其两目标块为 \(F\otimes H\)；R19 的固定 \(f'\otimes g'\) 含 \(F\)，变化的最后因子中心恰为 \(H\)。这些是两文所列诱导字符直接相乘的等式，不只同构中央半单化的名称。R19 还证明同一 \(H\) 可从 \(J\) 诱导，且两 CM 家族都真实存在。

有 \(\det F=\chi_{\rm cyc}\)、\(\det H=\chi_{-4}\)：环类角色在有理 ideles 上为 1。对 \(L=I,J\)，用中心归一化的 CM 家族
\[
 H_L(t)=\operatorname{Ind}_L^{\mathbf Q}(\mu_L\Theta_L),
 \qquad \Theta_L^c=\Theta_L^{-1},\qquad H_L(0)=H.
\]
其行列式恒为 \(\det H\)。因为 2 可逆，实际楔平方有直和因子
\[
 \begin{aligned}
 \bigwedge\nolimits^2(F\otimes H_L(t))
 &\supset \det F\otimes\operatorname{Sym}^2 H_L(t)\\
 &=\chi_{\rm cyc}\operatorname{Ind}_L^{\mathbf Q}
                  (\mu_L^2\Theta_L^2)
   \ \oplus\ \chi_{\rm cyc}\chi_{-4}\chi_L .                \tag{14}
 \end{aligned}
\]
这是 \(\bigwedge^2(A\otimes B)
 =(\det A\otimes\operatorname{Sym}^2B)
 \oplus(\operatorname{Sym}^2A\otimes\det B)\) 和两个诱导基的计算。对称平方中交叉基向量的角色为 \(\det H_L\chi_L\)，从而给所示常系数行。

在 \(I\) 分支，该常行是 \(\mathbf Q_p(1)\)，而 \(\mu_I^2=r^2=\chi_D|_{G_I}\)。原 \(u_{\mathbf Q}\) 的线和 \(\chi_{-D}(1)\) 线被合入变化的诱导因子，正是 (12)，方向取逆至多改号；其一阶障碍是 \(\pm2\beta_p\)。在 \(J\) 分支，该常行却为
\[
       \chi_{\rm cyc}\chi_{-4}\chi_J
                =\mathbf Q_p(1)\chi_D .
\]
所以原 \(u_{\mathbf Q}\) 在第二 CM 分支的楔平方中有真实的全阶提升 \(u_{\mathbf Q}\otimes1\)，而在第一 CM 分支没有一阶提升。此对比成立于同一个固定 rank-four 特殊化，且其 \(U\) 直因子在中心是唯一的乘积角色线。它没有把第二分支上的提升转移到第一分支；那需要同一几何来源的额外相容性。

## 5. 原范数、整投影及尚缺的连接

对 R15 的原函数
\[
 H(z)=\prod_{P\in\operatorname{div}R_{137}}R_{219}(P-z)^{m_P}
\]
有 \(H(0)=U\)。在原好惰性 \(p\) 上，其完整范数为
\(\operatorname{Norm}_{[-p]}H=H\)，于是
\[
                 \prod_{0\ne S\in E_1[p]}H(S)=1.           \tag{15}
\]
这是全部非零分点的乘积，第一 primitive 范数并不是 \(U\)。不能把该序列称为 \(u\) 的已存在反圆分提升。

另外，令
\(\Delta=\operatorname{Gal}(I(\sqrt{137},\sqrt{219})/I)\)。
两单源分量分别属 \(\chi_{137},\chi_{219}\)，\(U\) 属乘积角色。四个投影
\[
              e_\eta=\tfrac14\sum_{g\in\Delta}\eta(g)^{-1}g
\]
在奇 \(p\) 处整且正交。完整交换射线域的限制、范数、Frobenius Euler 因子、群环 Kolyvagin 导数及反圆分取系数都与这些投影交换。因此这些整线性算子的复合不能从两单源的直接和产生 \(U\) 的乘积角色。保留该角色的是 (11)、(12) 的对角张量，不能用线性 CRT 投影替代。

本文尚缺的有效新命题是：两条原全局反圆分类的前两次除参系数同时为零，或 R18 的实际 balanced regulator 有同时坏所迫的高阶零，能够通过一个指定的相对类及其完整边界，给出 (6) 或 (13) 中 \(u\) 的一阶提升。那将与本文在相应素数集的非零障碍矛盾。当前未构造这样的相对类，也未证明 (10) 与原 R13/R14 的 Fitting 理想之间所需的整除。

所以本结果提供密度 \(1/2\) 的原混合全局非零输入；从它到题目所要求的通常 \(\Sha\) 仍缺上述实际连接。

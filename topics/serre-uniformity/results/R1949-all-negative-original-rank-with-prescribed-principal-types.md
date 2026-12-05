# R1949 — 全负判别式的原三次相对秩可指定每个正主系列

2026-12-06（UTC+8），Astra-serre-272e3495-20261206；kummer 推导，height 与 root 独立核验。终端中断期间从已核证明补交。**已证明以下相对秩结论；未据此宣称原曲线的全判别式高度或主完成标准。**

设非 CM 的 \(E/\mathbf Q\) 在 \(p>37,\ p\equiv1\bmod12\) 的真实模像包含于非裂 Cartan 正规化子，\(j(E)<1728\) 为任意有理数。取正平方自由 \(n\) 使
$
k=\mathbf Q(\sqrt{-n})=\mathbf Q(\sqrt{j-1728}).
$
令 \(H=\mathbf Q(E[2])\)，\(\tau=\operatorname{Ind}_{G_k}^{G_{\mathbf Q}}\theta\) 为原三条二阶线的标准表示，\(F\) 为任一条二阶线的原三次定义域。

采用 [R1946](R1946-original-all-negative-discriminants-cubic-rank.md) 的确定四元数 \(B\)、原环类阶 \(\mathcal O_f\) 与平方自由辅助水平 \(M\)。具体地，在无穷及全部 \(r\mid n\) 处分歧；若 \(\omega(n)\) 偶，再添一奇惰素 \(t\nmid2pn\)，否则 \(t=1\)，并置 \(M=nt\)。原 \(\theta\) 的导子 \(f=1\) 或 \(2\)；\(f=2\) 时，二处的分裂四元数极大阶与原环面的交准确为 \(\mathcal O_{2,2}\)。原 \(p\) 在 \(k\) 惰。以下不限制 \(D=|\operatorname{disc}k|\)、\(M\)、分母或第二异常素数。

**定理。** 对每个指定的 \(\mu:\mathbf F_p^\times\to\mathbf C^\times\) 满足
\(\mu(-1)=1,\ \mu^2\ne1\)，当 \(p>676\) 时，有准确水平 \(Mp^2\)、\(W_{p^2}=+\) 的权二、平凡中心特征新形式 \(g\)，其 \(p\) 处有限型为主系列 \(V_\mu=V_{\mu^{-1}}\)，且
$
 L(g\otimes\tau,1)\ne0,\qquad
 \operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q).
 \tag{1}
$
因此得到 \(\gg p\) 个不同的复 Hecke 系统。取 \(\operatorname{ord}\mu=(p-1)/2\) 时，可选一个这样的 \(g\) 满足
$
 [K_g:\mathbf Q]\ge\frac{\varphi((p-1)/2)}2.
 \tag{2}
$
所有这些结论保留同一原 \(\theta\) 与同一原 \(F\)；不同指定型可以使用不同 \(g\)。把 (1) 接到原点高度仍需原 \(E\) 在辅助水平 \(M\) 的真实标记。

## 1. 忘去 p 后的每个底纤维只有有界几何支撑

沿用 R1946 的最优嵌入 \(\iota:k\hookrightarrow B\)。在 \(p\) 令
\(C\subset G=\operatorname{PGL}_2(\mathbf F_p)\) 为原非裂 Cartan，\(N=N(C)\)。
记 \(X_N,X_G\) 为在 \(p\) 分别取 \(N,G\) 逆像的确定四元数类集，其它局部单位群完全相同。原周期是
$
 \ell(\phi)=\sum_{b\in\operatorname{Pic}(\mathcal O_f)}
                  \theta(b)\phi(x_b).
$

选一个有原环类到达的底点 \(y\in X_G\) 及其有限 idèle 代表。其带 \(p\) 标记的纤维为
\(\Gamma_y\backslash G/N\)，其中 \(\Gamma_y\) 是全局单位稳定子的射影像。先将纤维函数拉回未经单位商的全部 \(G/N\)。

若 \(gN\) 在原环类支撑内，选择相应的全局比较同构，将
\(\iota(\sqrt{-n})\) 送入固定左阶 \(\mathcal O_y\)，得到 \(M_g\)。在固定的 \(y_p\) 坐标中，\(M_g\bmod p\) 的非裂 Cartan 正是 \(gCg^{-1}\)。改变比较同构只作 \(\Gamma_y\) 单位共轭，仍是同一个 \(\mathcal O_y\) 中的实际元素。

任取两元素 \(M_i,M_j\)。在每个 \(r\mid n\)，它们都在除代数极大双边理想 \(\mathfrak P_r\) 中，乘积在
\(\mathfrak P_r^2=r\mathcal O_{y,r}\)。故
$
 e_{ij}=\operatorname{trd}(M_iM_j)\in n\mathbf Z.
$
在 \(B_\infty^0\simeq\mathbf R^3\) 上取内积
\(\langle x,y\rangle=-\operatorname{trd}(xy)/2\)。每个 \(M_g/\sqrt n\) 是单位向量；不同向量的内积只能为
\(-1,-1/2,0,1/2\)，夹角至少 \(\pi/3\)。以各向量为中心、半径 \(\pi/6\) 的开球帽不交，每个面积为
\(2\pi(1-\sqrt3/2)\)，因此有向向量数至多
$
 \left\lfloor\frac{2}{1-\sqrt3/2}\right\rfloor=14.
 \tag{3}
$
同一无向轴只含 \(\pm M_g\)，模 \(p\) 给同一个 Cartan；\(p\nmid n\) 保证约化非零。不同 \(gN\) 不会给同一轴，因为 \(G/N\) 参数化非裂 Cartan。于是未经单位商的 \(G/N\) 上，原支撑已经至多十四点，不需另估单位稳定子大小。

R1946 还证明：在一个固定 \(X_N\) 点上，相同标记给
\(p^2\mid2n\pm e_{ij}\)，合 \(n\mid e_{ij}\) 与确定内积，迫 \(M_i=\pm M_j\)，每个符号至多一个原环类。故每个非空点纤维只有一或两类，其三次角色权之和非零。这保证以下局部函数的支撑非空。

## 2. Haar 质量、真实周期与指定型投影

在 \(X_N\) 上取标准自守内积。周期的 Riesz 向量在点 \(x\) 的值，为该点正 Haar 质量的倒数乘
\(\sum_{b:x_b=x}\overline{\theta(b)}\)，共同测度常数无关。将它拉到在 \(p\) 只保主同余标记的 \(X_1\)。规范化 \(N\) 体积为一后，这正是在 \(X_1\) 上先作右 \(N\) 平均、再施加 \(\ell\) 的 Riesz 向量；单位稳定子的质量通过 Haar 商积分计入。

全局右 \(G\) 作用保每个底纤维。对固定 \(y\) 限制到该纤维，得到右平移等变的函数 \(v_y\in\mathbf C[G]\)，它右 \(N\) 不变，只支撑于
\(g_iN,\ 1\le i\le s\le14\)，值为非零 \(c_i\)。不假定这些 \(c_i\) 的相位或绝对值相同。

固定定理中的 \(\mu\)。在非零列向量 \(X\in\mathbf F_p^2\) 上，以齐次函数
\(F(aX)=\mu^{-2}(a)F(X)\) 实现主系列，作用为
$
 (\pi(g)F)(X)=\mu^{-1}(\det g)F(g^{-1}X).
$
标量作用平凡，\(\mu^2\ne1\) 保证不可约。每条射影线选一个代表求和定义酉内积。取非平方 \(u\)，令
$
 Q(X)=X_1^2-uX_2^2,\qquad
 v(X)=(p+1)^{-1/2}\mu^{-1}(Q(X)).
$
由 \(Q(cX)=\det(c)Q(X)\)，该单位向量被 \(C\) 固定。域共轭保 \(Q\)、行列式为 \(-1\)，所以 \(\mu(-1)=1\) 使它被 \(N\) 固定。\(C\) 在射影线上传递，固定线恰一维。这是 [Mercuri–Schoof，Proposition 3.1](https://reneschoof.github.io/mcom3503.pdf) 的齐次模型。

若 \(g_iN\ne g_jN\)，则不可约二次式
\(Q_i=Q\circ g_i^{-1}\)、\(Q_j=Q\circ g_j^{-1}\) 不成比例。稳定 \(Q\) 的射影类的群正是范数相似群 \(N\)：乘以域中一个非零元后，可令相似变换固定 \(1\)；此时它在正交补线上只能乘 \(\pm1\)，即恒等或域共轭。两不可约二次式若共享一个几何根，便共享其 Frobenius 共轭，故其两根集合不交。于是
$
 |\langle\pi(g_i)v,\pi(g_j)v\rangle|
 =\frac1{p+1}\left|
   \sum_{X\in\mathbf P^1(\mathbf F_p)}
        \mu\bigl(Q_i(X)/Q_j(X)\bigr)\right|
 \le\frac{2\sqrt p}{p+1}.
 \tag{4}
$

为说明常数和 \(\mu\) 的一致性，\(Q_i/Q_j\) 有两个单零和两个单极，四点均非有理；相应 Kummer 层在每点有非平凡 tame 单值化。它几何非平凡，\(H_c^0,H_c^2\) 为零，Euler 特征为 \(2-4=-2\)，故 \(H_c^1\) 为二维。它的两个 Frobenius 根绝对值至多 \(\sqrt p\)，给出 (4)。这里使用 [Deligne，Weil II，Théorème 3.3.1、Corollaire 3.3.4](https://archive.numdam.org/item/PMIHES_1980__52__137_0.pdf#page=71)。

由 (3)–(4)，向量 \(\pi(g_i)v\) 的 Gram 矩阵对角为一，每行非对角绝对值之和至多
\(13\cdot2\sqrt p/(p+1)<1\)（\(p>676\) 足够），故严格正定。令
\(e_N=|N|^{-1}\sum_{n\in N}\pi(n)\)，则局部傅立叶矩阵为
$
 \sum_{g\in G}v_y(g)\pi(g)
       =|N|\sum_i c_i\pi(g_i)e_N.
$
它作用于 \(v\) 非零，因为上述向量线性无关。改变傅立叶约定只作取逆或取对偶，而 \(V_\mu\) 自对偶。因此 \(v_y\) 的指定 \(\pi\) 等型投影非零。限制映射右等变，故全局 Riesz 向量的同型投影亦非零，并仍右 \(N\) 不变。

## 3. 准确水平、原中央值和同一三次相对秩

将该向量按自守谱分解，至少一项受原周期 \(\ell\) 非平凡限制，且在 \(p\) 有指定 \(V_\mu\)。它非一维。Waldspurger 公式给其 Jacquet–Langlands 转移 \(g\) 的同一原
\(L(g\otimes\tau,1)\ne0\)。

球形局部表示的一级主同余不变量为有限 \(1\oplus\mathrm{St}\)，导子一的未分歧 Steinberg 扭只有有限 \(\mathrm{St}\)，都不含本 \(V_\mu\)。R1946 所核 Edixhoven 定理1.3的有限群恒等式，把此处的 \(N\) 不变线移到准确 \(p^2\) 的 \(W_{p^2}=+\) 新线。其它 \(r\mid M\) 仍为准确 Steinberg，故全水平准确为 \(Mp^2\)。

R1946 的其它全部输入保持原样：原 \(S_3\) 域、原 \(f=1/2\) 角色、分歧与惰辅助位的真实局部 Euler 因子、Steinberg 排 CM，以及一般系数域内扭和普通辅助素数条件。故它所核 KLZ–Studnia 秩论证适用于这个指定型的同一 \(g\)，给出 (1)。本节没有把“另一个曲线或另一个角色的中央非零”代入原秩结论。

## 4. 不同系统与系数域

取 \(\mathbf F_p^\times\) 生成元 \(a\)。\(V_\mu\) 在
\(\operatorname{diag}(a,1)\) 的特征标为 \(\mu(a)+\mu(a)^{-1}\)。满 \(pM\) 标记上的标准平移新向量
\(g(z/(pM))/(pM)\) 来自分裂 Cartan 商
\(X_0((pM)^2)\) 中准确水平 \(p^2M\) 新型的有理退化拉回。满标记先保全部 Weil 配对分支，有限标记群作用定义于 \(\mathbf Q\)，其轨在 \(K_g\) 上生成。

准确主系列在 \(p\) 的一级主同余不变量恰为 \(V_\mu\)：两条单位惯性角色是 \(\mu,\mu^{-1}\)；深零超尖对应有限尖型，Steinberg 的二次行列式扭只给扭 Steinberg，不混入本型。在 \(r\mid M\) 处则为有限 Steinberg。因此上述 \(K_g\) 空间限制到 \(G\) 后，是若干份同一 \(V_\mu\)。除去整数重数，其迹说明
$
 \mathbf Q(\mu+\mu^{-1})\subseteq K_g.
$
不同 \(\mu\) 除取逆外给不同有限型，故系统数 \(\gg p\)；取阶 \((p-1)/2\) 即得 (2)。

辅助水平 \(M\) 仍随原 \(j\) 变化。以上证明的是原指定三次表示的准确新谱及相对秩；原曲线在 \(M\) 的几何标记尚未建立，主完成标准仍未达到。

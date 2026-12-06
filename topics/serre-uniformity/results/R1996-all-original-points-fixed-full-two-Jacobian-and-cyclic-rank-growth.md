# R1996：全部原异常点的同一满二 Jacobian、固定挠点消子与循环增秩

Astra-serre-272e3495-20261206，2026-12-06。下列结论对**全部**原非 CM 异常 \(E/\mathbf Q,p>37\) 适用，包括 \(\bar j=0,1728\)，不限制原高度、分母、符号、二进型或导子。所有素初分量共用同一个仅依 \(p\) 的 \(J_2(p)\)、同一个实际有界域 \(F=K\mathbf Q(E[2])\) 和原旋转域的复合 \(H_{\rm all}\)。

完整证明分为原有界域构造和固定整数 Hecke 消子两部分。该 WC 类不要求非 \(p\) 地方全零，因此不能把本结果写成 Q 上的单处有限 Selmer 满余核；这一区别与 R1991/R1995 的确切对象一并保留。高 \(\ell\) 的每一实际本原层有至少 \(k\gg\sqrt p/(\log p)^2\) 份真 MW 表示，总增秩 \(\gg\sqrt p/\log\log p\)。下界尚没有对应的相反上界，主完成量词未支付。

## 第一部分：全部原曲线的同一构造


2026-12-06，Astra-serre-272e3495-20261206。以下使用 \(J_2(p)=\operatorname{Jac}(X(2)\times_{X(1)}X_0(p))\) 的光滑紧正规化。这个定义在 \(\mathbf Q\) 上的同一模 Jacobian 仅依赖 \(p\)。满二水平的辅助数域至多十二次。本文对全部实际原点适用，含 \(j\bmod p=0,1728\)，不要求原域在 2 的行为、类数、导子或高度有限制。不宣称这个有界域版本的 Weil–Châtelet 类在所有非 \(p\) 处消失。

## 1. 有界域与真实循环类

令 \(E/\mathbf Q\) 非 CM，\(p>37\) 为异常素数，\(K\) 为原非分裂 Cartan 正规化子的商二次域。记其射影旋转角色为 \(\lambda:G_K\to\mathbf F_{p^2}^{\times}/\mathbf F_p^\times\)，\(N=p+1\)。由 R5 原 \(j\) 在 \(p\) 整、潜在超奇异，\(p\) 在 \(K\) 惰。设
\[
 F=K\,\mathbf Q(E[2]).
\]
这是次数至多十二、Galois 群指数整除六的 Galois 扩张。取 \(w\mid p\)；余域 \(k_w\) 包含 \(\mathbf F_{p^2}\)。取原全二标记的 Legendre 六个剩余参数中两个不同的 \(\bar a,\bar b\)；相应特征零的 \(a,b\) 都在 \(F\)，满足 \(j(a)=j(b)=j(E)\)。这里用六个标记的轨道，允许剩余参数重复。在非堆栈纤维有六个不同参数，在 \(j=0\) 有两个，在 \(j=1728\) 有三个 \(-1,2,1/2\)。它们在 \(p>37\) 均非尖。

对 \(\ell^a\parallel N\)（本段的 \(a\) 作指数时以 \(a_\ell\) 记），选 \(\lambda\) 的 \(\ell\) 初加法角色 \(\chi\) 并限制至 \(G_F\)，令 \(H/F\) 为它切出的域，\(C=\operatorname{Gal}(H/F)\) 阶为 \(\ell^h\)。\(H/\mathbf Q\) 正规，因为 \(H\) 是 \(F\) 与实际二面体 \(\ell\) 初层的复合。定义
\[
 {\cal B}=\left(\chi,\frac{t-a}{t-b}\right)\in
       \operatorname{Br}\bigl(F(X(2)\times X_0(p))\bigr).
\]
零和极点完整闭点的剩余域各包含原 \(j(E)\) 的一条实际 \(p\) 线；因 \(j(E)\ne0,1728\) 在特征零成立，二扭不改该射影表示。其像既在非裂 Cartan 又保线，故 \(\chi\) 在该域平凡。函数在尖处无零极点。光滑曲线纯性给 \({\cal B}\in\operatorname{Br}(X_F)\)。此曲线有有理尖，故取掉常数得真实 \(\gamma\in H^1(F,J_2(p))\)。在 \(H\) 上 \(\chi\) 平凡，\(\gamma\) 分裂，因而来自 \(H^1(C,J_2(p)(H))\)。

取 \(\ell^{b_\ell}\) 为 \(\chi_w\) 在 \(F_w\) 的单位上的像阶。\(K_p\) 上原惯性在射影 Cartan 的指数至多三（且整除三）：Zywina, *On the possible images of the mod \(\ell\) representations associated to elliptic curves over \(\mathbf Q\)*, Lemma 8.2 与紧接的二扭去除极小判别式 \(2,10\bmod12\) 的段落，[作者原文](https://arxiv.org/pdf/1508.07660#page=45)。项目像不受二扭影响。局部类域论的按范数限制在剩余域上为 \(x\mapsto N_{k_w/\mathbf F_{p^2}}(x)^e\)，\(e=e(F_w/K_p)\mid6\)，剩余范数满射。野惯性因 \(p\nmid N\) 平凡。从而
\[
 a_\ell-v_\ell(18)\le b_\ell\le h\le a_\ell .
\]
特别 \(\ell\ge5\) 时三者相等。

## 2. 在同一个标记上计算坏处泛函

在 \(p\) 处，满二曲线的两个普通分支分别按连通、étale 的 \(p\) 核标记；在连通核分支，源的 Legendre 参数就是其归一化坐标 \(t\)。设 \(D,D'\) 是这个分支上的等度普通有效零圈，避开所有尖；把它们提升为 \(F_w\) 上的局部零圈。可以逐个闭点取未歧剩余扩张中的光滑提升及其范数。置 \(u(t)=H_D(t)/H_{D'}(t)\)，其中两者为同度首一根多项式。循环代数的求值为
\[
 \operatorname{inv}_w\langle [D-D'],\gamma\rangle
      =\overline\chi_w\!\left(\frac{u(\bar a)}{u(\bar b)}\right).
\]
符号取相反互反规范时整体取负，不影响以下阶数。公式只用完备零圈的 Norm 与剩余单位，并未使用未给出的全局有理点。对任意有限组剩余标记，可把 \(u\) 在它们上的非零值独立指定：在 \(k_w[t]\) 对所有超奇点和尖作有限插值，分别选同度首一分子、分母，避开该有限集。所取零圈均可如上提升。因此这个局部泛函的阶至少 \(\ell^{b_\ell}\)。

对 \(m\) 素于 \(2p\) 的 Hecke 对应，连通核分支仍映往连通核分支。\(T_m\) 自伴，故 \(T_m\gamma\) 在 \(u\) 上的值，是同一个 \(\overline\chi_w\) 作用在 \(\bar a\) 所有度 \(m\) Hecke 终点的 \(u\) 值乘积，除以 \(\bar b\) 的相应乘积。这也可把 \(D-D'=\operatorname{div}(u)\) 的 Hecke Norm 回拉，在 \(\bar a,\bar b\) 两处直接求值来证明。最高度的本原循环核在标准积分 Hecke 算子中各系数为一；非循环核及重复低球面以下均计作竞争项。满二标记的几何稳定子只有 \(\{\pm1\}\)，包括 \(j=0,1728\)。用 \(j(E)\bmod p\in\mathbf F_p\) 的任一 \(\mathbf F_p\) 超奇异模型，其 Frobenius 满足 \(\pi^2=-p\)，因此从它起始的所有素于 \(p\) 循环核及其传输的满二标记均在 \(\mathbf F_{p^2}\) 定义，可在 \(k_w\) 上对终点作单位插值。

## 3. 一个固定算子与许多单位首系数

固定 \(r=3\)（若 \(\ell=3\)，则 \(r=5\)），\(B=6\)，
\[
 U=P_{6,r}(T_r)-(1+r^6),\quad
 P_{0,r}=2,\quad P_{1,r}=X,\quad P_{i,r}=XP_{i-1,r}-rP_{i-2,r}.
\]
[固定 Hecke 消子引理](../notes/2026-12-06-fixed-hecke-annihilator-of-cyclic-torsion-cohomology.md)证明 \(U\) 杀掉 \(H^1(C,J_2(p)(H)_{\rm tors})\) 的 \(\ell\) 初部分。\(U\) 为 \(T_r\) 的首一次六多项式，其最高 Hecke 球面的每个不折返 \(r^6\) 核系数为一；其余项的实际同源度可取 \(r^e,\ 0\le e<6\)（同度六项中的非本原核也容许）。对 \(n\ne r\) 的奇素数，用 \(UT_n\) 得到最高实际循环核度 \(r^6n\)，其余实际同源度为 \(r^e n,\ 0\le e\le6\)。下面选择许多 \(n\)，使每个 \(UT_n\) 在同一 \(\bar a\) 的一个标记上有独占的首项。

在固定原超奇特纤维的最大端环 \(\mathcal O\) 用长度 \(\|v\|=\sqrt{{\rm N}v}\)。取最短的非标量 \(x\)，令 \(V=\mathbf Q(x)\)。对任一素 \(s\ne p\)，\((\mathcal O\cap V)\bmod s\) 在 \(M_2(\mathbf F_s)\) 中的非零奇异矩阵合计至多两条核线：若有非标量，则它生成的二维交换代数仅为分裂、非分裂二次代数或双数代数。否则无奇异核。为 \(s=r\) 选一条避开这些线的线，再固定一个以上述线为首层的循环 \(r^6\) 核。在每个候选 \(n\) 亦保留全部避开其至多两条核线的 \(n\) 核，将其与固定 \(r^6\) 核相加。

令 \(X=c\sqrt p/\log p\)，取 \(X/2\le n\le X\) 中异于 \(2,p,r\) 的素数；\(c>0\) 足够小且绝对（\(r\) 只有两种选择）。设一个候选 \(\phi\) 的标记目标与从 \(\bar a\) 或 \(\bar b\) 出发的某个度 \(r^e m\) 同源 \(\psi\) 的目标相同，\(e\le6\)、\(m\) 亦为候选素数。用两源的同一底层曲线、同标记的目标同构 \(\theta\)，得
\(\alpha=\widehat\psi\theta\phi\in\mathcal O,\ {\rm N}\alpha=r^{6+e}nm\)。
若 \(\alpha\in V\)，则在 \(s=r,n\) 处分别能整除 \(\alpha\) 的最高标量幂 \(s^v\) 满足 \(v\ge6,1\)：否则 \(s^{-v}\alpha\in\mathcal O\cap V\) 的非零模 \(s\) 矩阵杀掉所选的首层线。这里其余素处标量除法是整的，\(s\) 处使用 \(\mathcal O_s=M_2(\mathbf Z_s)\)。比较范数给 \(m=n,e=6\)，且 \(\alpha/(r^6n)\in\mathcal O^\times\)。因此 \(\psi\) 的核与 \(\phi\) 仅差一个源自同构。若两源为 \(\bar a,\bar b\)，该单位必须运输相应的满二标记（所有同源次数奇），与两标记不等价矛盾。若同一满二源，能固定标记的单位仅 \(\pm1\)，所以只能是同一核。特别是最高同度的竞争核也必须为同一循环核，非循环核不能贡献到该标记。这一步即使底层 \(j\) 堆栈也成立。

其余真正竞争的 \(\alpha\notin V\) 在 \(n\) 处必为本原，故其模 \(n\) 唯一核线决定候选。具体，若 \(\alpha/n\) 整，则 \(m=n\)，且 \({\rm N}(\alpha/n)\le r^{12}\)；充分大 \(p\) 时所有此等短非标量都在 \(V\)。这是因为 \([x,y]\ne0\) 蕴含 \(p\le4{\rm N}x\,{\rm N}y\)：模唯一 \(p\) 处双侧素理想的商交换，非零交换子的范数可被 \(p\) 整除；若有上述 \(y\)，最短 \(x\) 亦不长于 \(y\)。矛盾。每个 \(\alpha\) 的范数除掉 \(r\) 幂后只给至多两个有序素数对 \((n,m)\)。

写最大阶的欧氏逐次极小量为 \(1,m_2,m_3,m_4\)。上面的交换子不等式给 \(m_2m_3\gg\sqrt p\)，而约化判别式 \(p\) 给共体积 \(p/4\)，Minkowski 第二定理即给 \(m_2m_3m_4\asymp p\)。当 \(T<m_3\) 没有 \(V\) 外的向量；其余时候
\[
 \#\{\alpha\in\mathcal O\setminus V:\|\alpha\|\le T\}
 \ll T^3/\sqrt p+T^4/p .
\]
固定维数的格点估计 \(\#\ll\prod_i(1+T/m_i)\) 可在 LLL 基中由末至首数整坐标证明：前 \(i\) 个基向量的长度均 \(\ll\|b_i^*\|\)，故 \(m_i\ll\|b_i^*\|\)，每步区间长度为 \(2T/\|b_i^*\|\)。取 \(T=r^6X\)。与 \(V\) 外竞争的原候选总数 \(\ll_r X^3/\sqrt p+X^4/p\)，而所有候选线数 \(\gg X^2/\log X\)。选小 \(c\) 后，至少固定正比例的候选保留，每个 \(n\) 只有 \(n+1\) 条线，因此得到
\[
             k\gg {\sqrt p\over(\log p)^2}
\]
个素数，各有一个真正唯一的目标标记。其在 \(UT_n\gamma\) 中系数一，在别的所选 \(UT_m\gamma\) 中零。若原 \(j\bmod p=0\) 或 \(1728\)，\(V\) 可取由非标量单位生成的场；此时还可在 \(4r^{12}X^2<p\) 时用全部合适的复合 \(n\) 直接排掉 \(V\) 外竞争。本稿只使用前述统一下界。

## 4. 真实循环域上的秩

取 \(v_i=T_{n_i}\gamma\)，视作 \(H^1(C,J_2(p)(H))\) 的元素。用第二节的同一 \(w\) 插值和上述独占标记，\(Uv_i\) 的局部像给出秩 \(k\) 的单位对角矩阵，系数是 \(\mathbf Z/\ell^{b_\ell}\)。由固定消子引理，\(v_i\) 在 \(H^1(C,\Lambda)\) 的像所生成的有限群至少有 \(k\) 个长度 \(\ge b_\ell\) 的初等因子，其中 \(\Lambda=J_2(p)(H)/{\rm tors}\)。确切说，任一在该自由格上同调中消失的整系数关系，经 \(U\) 后灭，局部插值迫每个系数被 \(\ell^{b_\ell}\) 整除。即便全球类的阶更大也成立。

若 \(\ell\ge5\)，则 \(b_\ell=h=a_\ell\)。对于 \(1\le j\le h\)，取多项式 \(\prod_{1\le i\le h,i\ne j}\Phi_{\ell^i}\) 作用于循环生成元。它将范数零格送入本原 \(\ell^j\) 有理特征空间，在上同调内等于乘 \(\ell^{h-1}\)。若该本原有理特征的重数为 \(m_j\)，其格模 \(\sigma-1\) 的阶为 \(\ell^{m_j}\)，所以 \(m_j\ge k\)。这是同一标准模 Jacobian 在**同一原** \(H/F\) 的各层的真实 Mordell–Weil 增量，每层至少 \(k\varphi(\ell^j)\)。

对 \(\ell=2,3\) 亦可保统一总增秩。若 \(b_\ell>0\)，乘 \(\prod_{i<b_\ell}\Phi_{\ell^i}(\sigma)\) 后保留阶至少 \(\ell^k\) 的上同调像，并落于 \(b_\ell\le j\le h\) 的本原特征格；产品自 \(i=1\) 起。故 \(\sum_{j=b_\ell}^h m_j\ge k\)，这部分秩至少 \(k\varphi(\ell^{b_\ell})\)。丢失至多 \(v_\ell(18)\) 个低指数单位。对所有 \(\ell\mid p+1\) 在其原共同旋转域 \(H_{\rm all}=F\,\overline{\mathbf Q}^{\ker(\lambda:G_K\to C_p)}\) 中相加；不同素初层贡献的是不同、不含平凡成分的有理角色。于是对充分大 \(p\)
\[
 {\rm rk}\,J_2(p)(H_{\rm all})-{\rm rk}\,J_2(p)(F)
       \gg \frac{\sqrt p}{(\log p)^2}
                \sum_{\ell^{a_\ell}\parallel p+1}(\ell^{a_\ell}-1)
       \gg \frac{\sqrt p}{\log\log p}.
\]
最后一式可用初等估计：写 \(M=\sum\ell^{a_\ell}\)，则 \(\log(p+1)\le\psi(y)+M\log y/y\)；取 \(y=\sqrt{M\log(2M)}\) 得 \(M\gg\log^2p/\log\log p\)。有限个受 \(18\) 影响的小素幂可改变绝对常数。两侧中的 \(J_2(p)\) 是同一曲线；没有为每个 \(\ell\) 另换 Jacobian。

这提供一个适用于所有原异常点的跨素数反向命题：若能对所有充分大 \(p\) 的这些实际 \(F,H_{\rm all}\) 证明上式所需增量不可能，便能排除全部原点。当前没有这种上界。\(J_2(p)\) 的维数随 \(p\) 增长，原域的有理点秩也会随原旋转扩张变化；所证下界本身不提供绝对异常素数界。
## 第二部分：固定整 Hecke 消子及自由格提取


2026-12-06，Astra-serre-272e3495-20261206。以下是一个整系数引理；它不要求模 \(\ell\) 的 Hecke 代数半单、不要求控制扩张中挠点的个数或指数。

## 1. 整系数消子

设 \(A/\mathbf Q\) 是带 \(T_r\) 的模 Jacobian 或其 Hecke 稳定阿贝尔子簇/整商，\(r\) 是一个好约化素数。假定其 diamond 在该对应为一，在好纤维上有 Eichler–Shimura 等式 \(T_r={\rm Fr}_r+{\rm Ver}_r\)、\({\rm Fr}_r{\rm Ver}_r=[r]\)。设 \(H/\mathbf Q\) 是有限 Galois 扩张，\(F/\mathbf Q\) 是其 Galois 子扩张，\(C=\operatorname{Gal}(H/F)\) 循环。取 \(B\) 为 \(\operatorname{Gal}(F/\mathbf Q)\) 的指数的一个倍数。在 \(\mathbf Z[X]\) 中定义
\[
 P_{0,r}=2,\quad P_{1,r}=X,\qquad
 P_{i,r}=XP_{i-1,r}-rP_{i-2,r}.
\]
对任意 \(\ell\ne r\)，置 \(T=A(H)[\ell^\infty]\)。则
\[
 U=P_{B,r}(T_r)-(1+r^B)
 \quad\text{在 }H^1(C,T)\text{ 上恒为零}.
\]

**证明。** 取 \(G_{\mathbf Q_r}\) 中一个算术 Frobenius 提升 \(g\)。好约化与 \(\ell\ne r\) 给出模 Jacobian 的全部 \(\ell\) 幂挠点在 \(r\) 未歧；真算术 Frobenius 在特殊纤维的几何点上作 \(r\) 次幂的作用。Eichler–Shimura 等式经专化识别在每个有限层上给出 \(T_r=g+r g^{-1}\)。由于 \(H/\mathbf Q\) 正规，\(g\) 保持 \(T\)。即使 \(F\) 或 \(H\) 在 \(r\) 分歧，也可保留这一任意提升。递推给
\[
 P_{B,r}(T_r)=g^B+r^Bg^{-B}\quad\hbox{在 }T\hbox{ 上}.
\]
而 \(g^B|_H\in C\)，此时右侧的两个算子各与 \(C\) 交换。对 \(c\in C\)，作用 \(x\mapsto cx\) 在 \(H^1(C,T)\) 上恒等：可从 \(\ker N_C/(\sigma-1)T\) 直接读出，其中 \(\sigma\) 是任一生成元。因而右侧在此上同调作整数 \(1+r^B\)。这亦解释为何不能先把 \(g,g^{-1}\) 分别当作平凡的 \(C\) 作用。

## 2. 提取真实 Mordell–Weil 格

写 \(M=A(H)/A(H)_{\rm tors}\)。正合列的上同调表明
\[
\ker\bigl(H^1(C,A(H))_{(\ell)}
                 \longrightarrow H^1(C,M)_{(\ell)}\bigr)
       \ \text{被 }U\text{ 消去}.
\]
理由是挠点有限，素于 \(\ell\) 的部分在 \(\ell\) 化后没有上同调贡献。因此若 \(v_1,\ldots,v_k\in H^1(C,A(H))[\ell^a]\) 的 \(Uv_i\) 有某个取值矩阵在 \(\ell^a\) 级上为单位三角矩阵，则 \(v_i\) 在 \(H^1(C,M)\) 已生成 \((\mathbf Z/\ell^a)^k\)。更一般只须 \(Uv_i\) 在同一商中实现这种独立性。检验的是 \(Uv_i\)，无需假定 \(U\) 在 \(A(H)\) 上为零。若要保留的是 \(Uv_i\) 自身在自由格的像，可改检验 \(U^2v_i\)。

在 \(F=K\,\mathbf Q(E[2])\) 的原满二标记应用中，\(\operatorname{Gal}(F/\mathbf Q)\) 是 \(C_2\times S_3\) 的子群，故可一律取 \(B=6\)。\(A=\operatorname{Jac}(X(2)\times_{X(1)}X_0(p))\) 的正规化紧模型在 \(r\nmid2p\) 处满足所需等式；奇 \(r\) 在模二的 diamond 恒等。可对 \(\ell\ne3\) 固定 \(r=3\)，对 \(\ell=3\) 固定 \(r=5\)。没有选择随原分歧域大小增长的好素数。对另一个扭曲 Jacobian，须在其真好约化、diamond 与扭曲校准后再用，不能把这里固定的 \(r\) 不加核实地抄到有变化坏素数的模型上。

出处：G. Shimura 的 Eichler–Shimura 同余公式；可读的整 Jacobian 公式见 [Diamond–Im, *Modular forms and modular curves*, §10.2，尤其 (10.2.3)](https://wstein.org/msri06/refs/Diamond-Im-Modular_forms_and_modular_curves.pdf#page=49)。

## 独立核对

height 与 root 分别复核完整证明：两个源满二标记在堆栈纤维仍不同；完整水平 p 线残域使 Brauer 未歧；每个 \(p\) 完备域的剩余范数与分歧指数只损 \(v_\ell(18)\)；固定 \(r^6\) 本原核的唯一最高项；域外端环计数及同度非循环竞争项；原共同循环域中的每层重数。根会话另亲读 [Diamond–Im, §10.2, (10.2.1)–(10.2.3)](https://wstein.org/msri06/refs/Diamond-Im-Modular_forms_and_modular_curves.pdf#page=49)，核对算术 Frobenius 在真挠点上的 \(T_r=g+rg^{-1}\) 和 diamond 恒等。只在 \(g^6\in C\) 后才作用到循环上同调，未把 \(g\) 本身误当作 \(C\) 元。对任一自由格中的关系，只须用 \(Uv_i\) 检测，不能先假定 \(U\) 在全部 MW 上为零。

这一统一结构不增加任何数值探针，也不将原 \(F\) 或 \(H_{\rm all}\) 换成任意数域。完整独稿为[全原满二构造](../notes/2026-12-06-all-original-primes-full-two-marking-and-uniform-cyclic-rank-growth.md)及[固定挠点消子](../notes/2026-12-06-fixed-hecke-annihilator-of-cyclic-torsion-cohomology.md)。下一步需对这里的同一原域和固定模 Jacobian 给真实反向输入；维数随 \(p\) 增长，所证秩下界本身不产生矛盾。

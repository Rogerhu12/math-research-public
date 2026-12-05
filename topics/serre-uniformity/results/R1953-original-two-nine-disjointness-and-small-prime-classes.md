# R1953 — 原二九挠域的分离、完整九核与小素数的指定三类

2026-12-06（UTC+8），Astra-serre-272e3495-20261206；global 推导，height 与 root 独立核验。使用 [R1948](R1948-original-four-nine-finiteness-and-anti-invariant-cubic-class.md) 中的实际域。本篇的 \(p>37\) 为非 CM 原曲线 \(E/\mathbf Q\) 的异常素数，\(p\equiv1\bmod12\)，\(j=t^3<1728\)，\(k=\mathbf Q(\sqrt{j-1728})=K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})\)。假定原投射九挠像在原 \(D_8\) 模三像上的首核完整；前稿已证模四不满时只需去掉一个有限的异常素数集。以下没有关于变化判别式、导子或高度的上界。

## 全部原整立方中首核的确定范围

设 \(p>37,\ p\equiv1\bmod12\)，\(j=t^3\in\mathbf Z\) 是原非 CM 异常点。此段允许任意符号、任意模四像，也不要求 \(k=K_3\)。若 \(t\) 为奇数或 \(3\mid t\)，则原九挠投射首核为完整 \(V=\mathfrak{sl}_2(\mathbf F_3)\)，没有有限个待查例外。

前稿给 \(V=J\oplus T\) 的切线与忠实不可约二维模分解。任何真首核包含于 \(J\) 或 \(T\)，补群共轭分别给 \(N_{\rm ns}(9)\) 或已确定的三次覆盖。据[Baran，Theorem 1.1 后说明及 Table 5.2](https://arxiv.org/pdf/0801.4693)，\(X_{\rm ns}^{+}(9)\) 的九个有理整点中八个为 CM，唯一非 CM 的 \(j=1117947^{\,3}\)。其根 \(1117947\equiv3\bmod8\)，而 [R1940 定理 B](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md) 给所有原整奇根 \(t\equiv\pm1\bmod8\)。因此所有原整点都排除第一情形。[R120 §6](R120-nine-cartan-twist-and-explicit-cubic-cover.md) 用过同一张表处理另一二次覆盖。

第二情形给 \(t=f(u)=u^3+9u-6\)。若 \(t\) 为奇数，则 \(u\in\mathbf Z_2\) 而 \(f\) 在 \(\mathbf Z_2\) 恒偶。若 \(3\mid t\)，前稿给原点 \(t\equiv12\bmod27\)，三次式却迫 \(u\in3\mathbf Z_3,\ t\equiv21\bmod27\)。这两项排 \(T\) 的局部论证也适用在二、三整的有理立方；非整时不能用 Baran 整点表。故原整数点的真首核只可能在 \(t\) 偶、\(3\nmid t\) 且 \(f(u)=t\) 有整数根时出现。R1940 再给负侧 \(t\equiv0\bmod32\) 或正侧 \(t\equiv20\bmod32\)，分别迫 \(u\equiv-2\) 或 \(2\bmod32\)。确实，偶 \(u\) 上导数奇，且 \(f(-2)=-32,\ f(2)=20\)；奇 \(u\) 时 \(f(u+4)-f(u)=4(3u^2+12u+25)\equiv0\bmod32\)，只取 \(f(1),f(3)\equiv4,16\bmod32\)。

任意有理立方另有一个直接的 Tate 惯性检验。若某个约分后的分母素数 \(q\) 满足 \(9\nmid v_q(\operatorname{den}j)\)，因 \(j=t^3\) 已有 \(3\mid v_q(\operatorname{den}j)\)。[R2 的 Tate 描述](R2-exact-tate-local-criterion.md) 在 \(\mathbf P(E[9])\) 给惯性元素 \(1+3cE_{12}\)，\(c\in\mathbf F_3^\times\)；潜乘法的二次扭在射影上平凡。于是首核包含非零幂零向量。\(J\) 和 \(T\) 都不含这种向量（前者非裂，后者行列式为 \(-a^2-b^2\)）。因此凡 [R1320](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) 给原模三 \(D_8\) 的有理立方，此类分母均使原九核完整。真首核迫所有分母赋值为九的倍数。

在本文的负整重合支，前稿给 \(t=12-27n^2,\ n\in\mathbf Z_3\)，故 \(3\mid t\)。因此对每个原整重合点及每个这样的 \(p>37\)，以下取完整 \(V\) 的结论，以及前稿的原反不变三商、相对秩和条件高度，都没有模四限制和有限 \(p\) 例外。对非整重合点保留实际完整 \(V\) 的假设；模四不满时前稿已给充分大 \(p\) 的完整性。

## 原二挠不来自九挠

令 \(H_2=\mathbf Q(E[2])\)，\(H_i=\mathbf Q(\mathbf P(E[i]))\ (i=3,9)\)。[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 给 \(H_2/\mathbf Q\) 群为 \(S_3\)，\(H_2/k\) 的实际特征 \(\theta\) 在三处未分歧。因 \([H_3:\mathbf Q]=8\)，有 \(H_2\cap H_3=k\)。\(D_8=\operatorname{Gal}(H_3/\mathbf Q)\) 在 \(\mathrm{Gal}(H_2H_3/H_3)=C_3\) 上作用为 \(\chi_k\)，即旋转为正，反射为负。前稿写
\[
 V=\mathrm{Gal}(H_9/H_3)=J\oplus T
\]
为切线 \(J\) 与忠实二维不可约模 \(T\) 之和；\(J\) 正是 \(\chi_k\)，且仅出现一次。因此若 \(H_2H_3\subset H_9\)，则必等于 \(H_9^T\)。前稿三处 Lubin–Tate 惯性在 \(V\) 的像恰为 \(J\)，故 \(H_9^T/H_3\) 在三处全分歧，而 \(H_2H_3/H_3\) 在三处未分歧。排除这一包含。\(H_2/k\) 为素数次，故
\[
 H_2\cap H_9=k,\qquad
 \mathrm{Gal}(H_2H_9/H_3)=\mathbf F_3(\chi_k)_{\theta}
       \oplus\mathbf F_3(\chi_k)_{9}\oplus T .
\]
两同型直线由三处局部作用区分。

## 原有理三次式与各自导子

固定三次覆盖 \(t=u^3+9u-6\) 的纤维给一个实际 \(S_3\) 域 \(H_\beta\)，即 \(u^3+9u-(t+6)\) 的分裂域。确实，\(V\) 在纤维的三点上由 \(V/T=J\) 传递平移，原 \(D_8\) 的反射给反演。因此此纤维不可约，平方判别式域是 \(k\)，且 \(H_\beta H_3=H_9^T\)。三次多项式的判别式是 \(-27(t^2+12t+144)\)。\(H_\beta/k\) 三次特征 \(\beta\) 的三处分量精确导子为 \((9)\)。此处 \(k_3/\mathbf Q_3\) 未分歧二次，前稿所用的实际 Lubin–Tate 模九投射作用为 \((\mathcal O_{k_3}/9)^\times/(\mathbf Z/9)^\times\)。其三初商恰为 \( (1+3\mathcal O_{k_3})/((1+3\mathbf Z_3)(1+9\mathcal O_{k_3}))\)。三次特征在这群非零，在 \(1+9\mathcal O_{k_3}\) 平凡。

若 \(j\) 整，则在 \(r\ne3,p\) 的势好惯性嵌入模 \(p\) 正规化子的行列式一子群，其阶 \(2(p+1)\) 素于三；\(p\) 处的九挠射影惯性平凡，见前稿。因此 \(\beta\) 在其余地方未分歧。反射反演且阶三，使它在有理局部单位上平凡，故为虚二次 \(k\) 的精确导子九的环类角色。[R1940](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md) 给整负偶 \(t\) 时 \(32\mid t\)，二在 \(k\) 惰且原 \(\theta\) 精确导子二。整负奇 \(t\) 时 \(\theta\) 导子一，二上全裂。这里均无需模四条件；若另有模四不满，则 \(t=16h-4h^4\)，整性迫 \(h\in\mathbf Z_2\)，自动属于偶支。偶支的两条指定独立角色 \(\theta,\beta\) 分别有导子二、九，\(\theta^{\pm1}\beta^{\pm1}\) 精确导子十八；奇支的对应导子为一、九，混合角色导子九。任意分母的 \(H_2\cap H_9=k\) 与三处的精确导子仍成立，允许 \(\beta\) 在分母素数另有分歧。

这个结论对同一 \(k\) 的三阶理想类有直接算术限制。取素于六的任意分式理想 \(\mathfrak a\)，若 \(\mathfrak a^3=(\alpha)\)，在整负偶分支有
\[
             \alpha\equiv1\bmod 2\mathcal O_k,\qquad
             \alpha^4\bmod9\in(\mathbf Z/9)^\times .
\]
在 \(\operatorname{Pic}(\mathcal O_f)\) 对 \(\mathfrak a^3\) 取指定角色得一，其在主理想上的值通过商 \((\mathcal O_k/f)^\times/(\mathbf Z/f)^\times\) 的局部限制计算。二处这个群为 \(C_3\)，指定角色在其上忠实；九处为 \(C_{12}\)，指定角色的核阶四。两处全局单位无歧义，因为 [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 已排 \(k=\mathbf Q(i),\mathbf Q(\sqrt{-3})\)。整负奇支仍有九处限制。上述条件可排除有相应违反理想类的 \(k\)，对 \(3\nmid h(k)\) 的 \(k\) 没有额外排除。

## 小惰素在指定反不变三商全裂

令 \(M=H_9^J\)，\(F=H_3^{\langle s\rangle}\) 为一条原三线的四次域，\(s\) 是固定这条线的反射。前稿的指定三次商
\[
 \varphi:\mathrm{Gal}(M/F)=T\rtimes\langle s\rangle
       \longrightarrow T^s=C_3
\]
在整 \(j\) 时处处未分歧，由 \(F\) 的普通理想类群给出，在中央半转 \(z\) 下反不变；对任意分母由前稿指定的平方自由射线模 \(\mathfrak m_F\) 给出。若 \(r\ne3,p\) 是有好二扭且在实际商域 \(K_p\) 惰的有理素数，\(r<p^2/4\)，模 \(p\) 射影正规化子外陪集使好二扭的整数迹 \(a_r\equiv0\bmod p\)。Hasse 给 \(a_r=0\)。在任何与 \(r\) 互素的挠层，二扭不改射影像，且好曲线的 Frobenius 平方是标量 \([-r]\)。特别在九层 Frobenius 阶至多二，故每个 \(r\) 上的 \(F\)-素理想在 \(\varphi\) 中全裂。

三处也全裂。三处在未分歧二次扩张上整个分解群的模九作用与当地 Lubin–Tate \(\mathcal O_{k_3}\) 作用交换，所以局部投射群落在非裂 Cartan；其模九至模三的核包含于 \(J\)。原惯性已覆盖 \(J\)，故 \(M/H_3\) 在三处分解群平凡。降到 \(F\) 后分解群至多二，在 \(\varphi\) 仍平凡。

在整 \(j\) 的负支 \(K_p=k\)。每个 \(r\ne3,p\) 在 \(k\) 惰都满足好二扭的假设：惯性进入行列式一 Cartan 阶 \(p+1\)，其二、三部的乘积至多二；势好惯性忠实且除二、三外无素因子，故为标量 \(\pm1\)。这一标量惯性特征能延拓成当地分解群的二次特征：取固定惯性核的商，其惯性为中央的 \(C_2\)，在不分歧商 \(\widehat{\mathbf Z}\) 上取 Frobenius 提升给出截面。因此有好二扭。

## 小素数所留的唯一分解型

在**全部整重合支**中，取 \(S\) 为 \(F\) 中所有其下有理素数 \(r<p^2/4\) 未在 \(H_3/\mathbf Q\) 完全分裂的素理想（允许 \(r\) 分歧）。则原商通过
\[
       \mathrm{Cl}(\mathcal O_F[S^{-1}])/3\twoheadrightarrow
           \mathbf F_3,\qquad z\text{ 在目标作 }-1 .
\]
更准确地，下列各类在指定三商中的 Frobenius 均为一。

1. 三处已在上节处理。若 \(t\) 偶，二在 \(k\) 惰，由原好二扭的零迹处理；若 \(t\) 奇，R1940 给二在 \(k\) 分裂且有好普通二扭，适用下项的非恒等旋转论证。于 \(p\)，原 \(j\bmod p\) 超奇异且与 \(0,1728\) 都不同（后两者在 \(p\equiv1\bmod12\) 为普通）。因而素于 \(p\) 的 Tate 模惯性在几何自同构群 \(\{\pm1\}\) 中；有好二扭。好特殊纤维在 \(\mathbf F_p\) 超奇异，整数迹为 \(p\) 的倍数且绝对值至多 \(2\sqrt p<p\)。故迹零，投射九层的分解群至多二。
2. 若 \(r\ne2,3,p\) 在 \(k\) 分裂或惰，则惯性进入 \(C_p\)，由上节的证明有好二扭，故 \(H_3\) 未分歧。惰时且 \(r<p^2/4\) 已由零迹处理。分裂时，如未在 \(H_3\) 完全分裂，则 Frobenius 是 \(D_8\) 的非恒等旋转。每个这样的旋转 \(g\) 在 \(T\) 上无不变向量；若阶为 \(n=2,4\)，则 \(1+g+\cdots+g^{n-1}=0\)。因此 \(T\rtimes D_8\) 中每个提升也只有阶 \(n\)，在任何 \(F\)-素理想的三商上消失。这一类无需 \(r\) 的大小限制。
3. 若奇 \(r\ne3,p\) 在 \(k=K_p\) 分歧且 \(r\equiv1\bmod4\)，[R119](R119-ramified-prime-gaussian-frobenius-square-bound.md) 证明 \(r\ge p^2+4\)。若 \(r\equiv3\bmod4\)，同篇的有限惯性论证给实际好约化域的惯性 \(C_4\)。其生成元 \(i\) 在三进 Tate 模上满足 \(i^2=-1\)，算术 Frobenius 提升 \(g\) 满足 \(gig^{-1}=i^r=-i\)。环 \(\mathbf Z_3[i]\) 为三处未分歧二次整数环，Tate 模是其秩一自由模。\(g\) 半线性，故 \(g^2\) 为标量，射影上 \(g\) 与 \(i\) 均阶至多二且交换。整个射影九层分解群阶至多四；亦不要求 \(r\) 小。

在有理负重合支同样 \(K_p=k\)。确实 \(t=12-27n^2,\ n=a/b\) 既约且 \(b\) 素于六（原 \(j\) 在二、三整，且 \(n\in\mathbf Z_3\)）。因此 \(\operatorname{den}t=b^2,\ \operatorname{den}j=b^6\)。R2 又迫 \(b\) 为 \(p\) 次幂，故 [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 的分母平方自由部为一，负侧给 \(\chi_k=\varepsilon_p\)。非整时上一节的局部化射线商照样适用于有好二扭的 \(k\)-惰小素数及三处。分母素数为潜乘法，需另查其九层惯性及 Frobenius，不能用好扭的 Hasse 零迹来消去它们。

整 \(j\) 时，\(\mathrm{Cl}(F)\) 由范数不超过
\[
       B_F=(4/\pi)(4!/4^4)\sqrt{|\mathrm{disc}\,F|}
\]
的素理想生成。于是只要 \(B_F<p^2/4\)，就存在一个在 \(H_3/\mathbf Q\) 完全分裂的有理素数 \(r\le B_F\)，及其上一个 \(\varphi(\mathfrak q)\ne0\) 的次数一素理想。在 \(M/H_3\) 的 Frobenius 必为 \(T\) 的非零向量。此 \(r\) 在 \(k=K_p\) 分裂，原模 \(p\) 迹没有零迹约束。Minkowski 不能从这个生成素数推出矛盾，对任意大 \(|\mathrm{disc}\,F|\) 也没有不依赖判别式的小生成素数上界。

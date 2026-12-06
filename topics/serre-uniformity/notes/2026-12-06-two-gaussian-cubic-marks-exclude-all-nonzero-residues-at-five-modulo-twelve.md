# 两个 Gaussian 三标记排除整个五模十二非零剩余支

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 为原异常素数，真实非裂 Cartan 正规化子二次商域为 \(K=\mathbf Q(\zeta)\)，\(\zeta^2+\zeta+1=0\)。若 \(J=j(E)=t^3\) 为有理立方且 \(p\equiv5\bmod12\)，则
\[
                              v_p(t)>0 .
\]
换言之，这一素数进程的全部非零剩余 \(J\bmod p\) 均不可能。对分母、导子、原二挠号域、四挠像和 \(v_p(t)\) 的上界均无假设。原 \(J\) 在 \(p\) 潜在超奇，故 \(v_p(J)\ge0\)；只需排除 \(t\) 是 \(p\)-单位。

## 真正的两个辅助点

取 \(M=\mathbf Q(i)\)。曲线 \(A:y^2=x^3-x\) 有 \(j=1728=12^3\)，端环为 \(\mathbf Z[i]\)。以 \((1,0)\) 为核作有理二同源。平移 \(u=x-1\) 后原方程为 \(y^2=u^3+3u^2+2u\)，二同源目标为 \(y^2=v^3-6v^2+v\)。对 \(y^2=v^3+a v^2+b v\)，
\[
          j={256(a^2-3b)^3\over b^2(a^2-4b)}.
\]
故目标的 \(j=256\cdot33^3/32=66^3\)。其乘子环是 \(\mathbf Z+2\mathbf Z[i]\)：二同源格的乘子环含 \(\mathbf Z+2\mathbf Z[i]\)，又不可能是极大环，因为极大环的类数一且目标 \(j\ne1728\)。两序在 3 极大，且三在 \(M\) 惰，其 \(\mathbf F_9\) 子代数给各自唯一规范 Cartan 正规化子标记。用 \(X_{\rm ns}^+(3)\) 的有理坐标 \(T^3=j\)，两个点均在 \(\mathbf Q\) 定义（Galois 保几何端环及其模三子代数），所以 \(T=12,66\)。这里确实选择了原三标记覆盖的一张指定支；有理数有唯一的有理立方根，包含 \(j=1728\) 的纤维。

本进程 \(p\) 在 \(M\) 分裂，所以在两个 CM 点处均有 \(M\)-有理的水平 \(p\)-线，来自 \(O\otimes\mathbf Z_p\simeq\mathbf Z_p^2\) 之幂等。两曲线均在 \(p\) 普通。所选 \(x=12,66\) 对应的三标记和一条水平 \(p\)-线，在 \(X_0(p)\times_j\{j=Jy^3\}\) 的正规化上给 \(KM\)-点，\(y=x/t\)；在堆栈处也可用模解释同时选中两标记，标记组合受 \(G_{KM}\) 保持。推到 \(K\) 为真次数二零圈。\(KM/K\) 两嵌入可交换水平线，始终保同一个有理 \(T\)。

## 唯一原 \(p\) 位的角函数

写 \(\lambda:G_K\to\mathbf F_{p^2}^{\times}/\mathbf F_p^\times\) 为真实射影旋转特征。R1995 §1 对 \((12\lambda,(y-\zeta)/(y-\zeta^2))\) 的非 \(p\) 局部论证适用于以上零圈：圈中使用完整的保线域，普通碰撞的 Frobenius 保线并与原非裂 Cartan 相交为标量，超奇及加性单位的有界作用由 12 次支付；分母处用潜乘标量，有理尖取零。局部论证不预设原 \(J\) 在 \(p\) 的剩余值。\(p\) 在 \(K\) 惰，故只有一个 \(p\) 位。若 \(v_p(t)=0\)，置 \(s=\bar t\in\mathbf F_p^\times\)。所有辅助值在 \(p\) 是单位；其普通 \(j\) 亦排除与原超奇 \(J\) 重合。对这两个真圈分别取范数并用全局互反，得到
\[
         u_x={x-\zeta s\over x-\zeta^2s}\in\mathbf F_{p^2}^\times,
            \qquad u_x^{48}=1\quad (x=12,66).                 \tag{1}
\]
细言之，圈范数为对应比的平方，\(u_x^p=u_x^{-1}\)，原满射影惯性把单位送到 \(1-p\) 次幂（或逆幂）；在范数一群上又得平方。因子 \(12\cdot2\cdot2=48\)。原 \(\bar J=1728\) 于此进程本已因 \(p\equiv1\bmod4\) 是普通 \(j\) 而不可能；其它非零超奇剩余 \(J\) 的原满惯性由好超奇二扭立即得到。[R1995](../results/R1995-original-1728-cubic-marking-rational-WC-and-dihedral-ranks.md)

由于 \(\gcd(p+1,48)=6\)，(1) 要求 \(u_x\in\mu_6\)。从
\[
                 s/x=(1-u_x)/(\zeta-u_x\zeta^2)
\]
直接列举：\(u_x=1\) 迫 \(s=0\)，\(u_x=\zeta^2\) 使分母零而分子非零，故只余 \(-1,\zeta,-\zeta,-\zeta^2\)，所给的 \(s/x\) 依次是 \(-2,-1,1,-1/2\)。于是同一个 \(s\) 必同时落入
\[
            \{-24,-12,12,-6\},\qquad \{-132,-66,66,-33\}\pmod p .
\]
将第一集合各元素逐个减去第二集合的元素，得到
\[
 \begin{pmatrix}
108&42&-90&9\\
120&54&-78&21\\
144&78&-54&45\\
126&60&-72&27
\end{pmatrix}.
\]
其中没有零，全部素因子属于 \(\{2,3,5,7,13\}\)。这排除所有 \(p>37\)。

## 与现有结论的范围

R21 Thm. B 给同一 \(K\) 中相差阶整除 \(\gcd(12,p+1)\) 的 CM 特征；R116 的固定三次导子界明确排去 \(\mathbf Q(\sqrt{-3})\)。R1766 处理的 \(p\equiv1\bmod12\) 及七个商域也不含本域。R1927 的 \(p\equiv1\bmod4\) 分母平方类律在此有效，本身只规定二挠号与分母的关系；本证明又从两个普通 CM 辅助零圈排除了任意分母的所有非零剩余值。已有 \(J\equiv1728\) 的三标记结论在这个进程由普通性自动满足。本稿仍留下 \(v_p(t)>0\) 和 \(p\equiv11\bmod12\) 的相应原问题。[R21](../results/R21-twelfth-power-signature-and-cm-twists.md)；[R116](../results/R116-fixed-class-one-cubic-conductor-prime-bound.md)；[R1766](../results/R1766-seven-class-number-one-fields-effective-integral-j-exclusion-and-marked-depth.md)；[R1927](../results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md)。

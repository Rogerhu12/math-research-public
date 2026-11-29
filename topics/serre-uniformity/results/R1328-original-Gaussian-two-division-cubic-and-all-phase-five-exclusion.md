# R1328：Gaussian 二挠符号、九导子三次层与素数五的全相位排除

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 且其模 \(p\) 像不满。记 \(K\) 为此像的正规化子商二次域，\(H=\mathbf Q(E[2])\)，\(k\) 为三个非零二挠点置换的符号域。沿用 [R1325 §1](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 的
\[
U=\prod_{\substack{q\ge5,\ v_q(j)>0\\3\nmid v_q(j)}}q .
\]
**若 \(k=\mathbf Q(i)\)，则 \(U>1\)。** 不限制 \(j\) 的分母或在二、三的正赋值。更一般地，固定含有 \(U\) 的所有素因子的有限集合 \(S\)，则这条 Gaussian 符号支上的异常 \(p\) 有仅依赖 \(S\) 的上界。\(U=1\) 时对全部 \(p>37\) 的排除使用同一个素数五。此外存在绝对常数 \(\eta_G>0\)，使整个变化 \(U\) 的分支也满足 \(U\gg p^{1+\eta_G}\)，见 §4；此下界不把变化支集变成有限集。结合 R1325 §4，\(U=1\) 时 [R1318 §3](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) 两个退化符号域都已排除。

## 1. 原三次特征的导子

R1318 §3 给 \(K=k=\mathbf Q(i)\)、\(p\equiv11\bmod12\)。Lemos 的无有理二同源结论给二挠作用传递，非平凡符号使 \(\operatorname{Gal}(H/\mathbf Q)=S_3\)。故 \(H/k\) 有忠实三次特征 \(\theta\)，复共轭使 \(\theta^c=\theta^{-1}\)。

对 \(q\ge5\)，若 \(E\) 潜在好，则达好约化的惯性阶为 \(12/\gcd(12,v_q\Delta_{\min})\)；含三部分迫 \(v_q(j)=3v_q(c_4)-v_q\Delta_{\min}>0\) 且非三倍数。若潜在乘法，二次扭对二挠平凡，Tate 二挠惯性至多阶二。因此 \(H/k\) 在所有 \(q\ge5,\ q\nmid U\) 未分歧；此论证对 \(q=p\) 同样用二进 Tate 模。见 R1325 §1。在二上方，\(k\) 的剩余域为 \(\mathbf F_2\)，局部单位群无三商，故三次阿贝尔扩张在该位未分歧，允许未分歧部分。在三上方 \(k_3/\mathbf Q_3\) 未分歧二次；收敛的对数/指数互逆 \(1+3\mathcal O_{k_3}\simeq3\mathcal O_{k_3}\)，故 \(1+9\mathcal O_{k_3}=(1+3\mathcal O_{k_3})^3\)，三次导子指数至多二。

当 \(U=1\)，\(\theta\) 经过模 \(9\mathcal O_k\) 的射线类群。因 \(\mathbf Z[i]\) 类数一，此群为 \((\mathbf Z[i]/9)^\times/\mu_4\)。对来自 \((\mathbf Z/9)^\times\) 的元素，复共轭固定其类，反圆分性使特征值既二次幂平凡又三次幂平凡，故为一。于是实际三次特征经过
\[
G=(\mathbf Z[i]/9)^\times / \big((\mathbf Z/9)^\times\mu_4\big).
\tag{GN.1}
\]
分子的阶为 \(81-9=72\)，两个分母子群的阶分别为六、四，交为 \(\{\pm1\}\)。这个阿贝尔群的阶为六，非平凡三次特征只有同一指数三核。范数五的 \(\pi=1+2i\) 满足 \(\pi^2=-3+4i\bmod9\)；它的实部与虚部模九都非零，而有理单位乘 \(\mu_4\) 必有一个坐标为零。故 \(\pi^2\ne1\) 于 \(G\)，\(\pi\) 不在阶二的核中。主素理想 \((\pi)\) 的 Artin 符号取 \(\pi\) 或其逆类，任一方向在 \(\operatorname{Gal}(H/k)\) 中均为非平凡三轮换；共轭素理想给逆三轮换。

## 2. 同一个 Frobenius 的二挠与 CM 十二相位

更一般地，设 \(q\ge5\) 在 \(k\) 分裂、在 \(H\) 未分歧，且 Frobenius 是三轮换。在 \(G_{\mathbf Q_q}\subset G_k\) 固定算术 Frobenius 提升 \(g\)。有理 \(\mu_2\) 与 Tate 二挠的上三角表示说明潜在乘法时 \(g\) 至多作换位，不会为三轮换。因此 \(E\) 潜在好。由 [R1312 §3](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md)，取惯性在 \(T_2E\) 的核 \(I_0\)。\(G_{\mathbf Q_q}/I_0\) 内由 \(g\) 拓扑生成的闭子群是剩余域商 \(\widehat{\mathbf Z}\) 的一个截面，有限指数；其原像对应一个剩余次数一的好约化域，包含同一 \(g\) 于其绝对 Galois 群。故 \(g\) 的二进 Frobenius 整数迹 \(a\) 满足 \(|a|\le2\sqrt q\)，且三轮换使 \(a\) 为奇数。又 \(q\ne p\)，因 \(p\) 惰性。好约化使 \(g\) 的模 \(p\) 迹同余于这个 \(a\)。

取固定 \(A:y^2=x^3-x\)，它在 \(q,p\) 好约化。由 [R21 Theorem B、§6](R21-twelfth-power-signature-and-cm-twists.md)，在 \(G_k\) 有原 Cartan 特征 \(\lambda=\psi\nu\)，其中 \(\psi\) 是 \(A[p]\) 的两个 CM 嵌入中选定的一支，\(\nu^{12}=\nu^{p+1}=1\)。这是对每一个 \(g\) 的等式。其原因是适当定向后 \(\lambda^{12}/\psi^{12}\) 到处未分歧，\(h(k)=1\)，而 Weil 配对固定两范数。\(A\) 在此分裂处的 Frobenius 在其 CM 次数二代数中（它交换定义在 \(\mathbf Q_q\) 的 \(i\)，该代数是 \(i\) 的中心化子），为整 Gaussian 数 \(\alpha=m+ni\) 或其共轭，范数 \(q\)，\(m,n\in\mathbf Z\) 均非零。定向或交换两个共轭根都允许。取 \(\mathbf Q(\zeta_{12})\) 到 \(\overline{\mathbf F}_p\) 的相容约化及其 \(\mu_{12}\) 中唯一提升 \(u\) 给 \(\nu(g)\)。因 \(p\equiv11\bmod12\)，剩余 Frobenius 在 \(\mu_{12}\) 及 Gaussian 根上均作复共轭，于是
\[
a\equiv u\alpha+\bar u\bar\alpha\pmod{\mathfrak p}.
\tag{GN.2}
\]
实际模型、所选 \(g\) 及 \(\psi\) 的同一支贯穿此式；没有把 \(\nu\) 的三部分去掉。

若 \(u\in\mu_4\)，右侧是偶整数 \(\pm2m,\pm2n\)。其与 \(a\) 的差非零、绝对值至多 \(4\sqrt q\)。否则右侧为 \(\pm m\pm n\sqrt3\) 或 \(\pm n\pm m\sqrt3\)，每个都为无理代数整数；两实共轭绝对值均至多 \(2\sqrt q\)。故 \(a\) 与它的差的 \(\mathbf Q(\sqrt3)/\mathbf Q\) 范数为非零整数，绝对值至多 \(16q\) 且被 \(p\) 整除。这证明一般的 \(p\le16q\)。

对 §1 的 \(q=5\)，有 \(\{|m|,|n|\}=\{1,2\}\)，\(a\in\{\pm1,\pm3\}\)。四次相位的整数差绝对值至多七；其余相位之差的范数为 \((a\pm1)^2-12\) 或 \((a\pm2)^2-3\)，都非零，绝对值分别至多十二、二十二。两类都与 \(p>37\) 矛盾。故此 \(U=1\) 分支完全排除。

## 3. 固定正赋值例外支集

若 \(q\in S,\ q\ge5\)，三次阿贝尔特征在各个 \(q\) 位的导子指数至多一（主单位为 pro-\(q\)）。因此实际 \(\theta\) 经过固定模 \(9\prod_{q\in S,\ q\ge5}q\) 的有限射线类群，只产生有限多个 \(H\)。对每个实际 \(S_3\) 域，由 Chebotarev 取一个 \(q_H\ge5\) 未分歧、Frobenius 属三轮换共轭类的有理素数；它在 \(k\) 分裂，且 \((\mathrm{GN}.2)\) 已给 \(p\le16q_H\)。取有限最大值得到所称上界。若 \(S\) 随 \(E\) 变化，此最大值未获绝对控制。


## 4. 同一检测机制对变化 U 的量化

这一段继续用同一实际 \(S_3\) 域 \(H\)，没有另外选取检测扩张。令 \(s=\chi_{\mathbf Q(i)}\)，\(\tau\) 为 \(S_3\) 的标准二维表示，比较
\[
                  W_+=1\oplus s,\qquad W_-=\tau.
\]
虚迹 \(1+s-\operatorname{tr}\tau\) 在恒等与换位上为零，在三轮换上为三。前两个共轭类型的全部正幂仍不会成为三轮换。因此没有三轮换的未分歧素数处，两侧整个 Euler 因子相同，而不仅是一次迹。

由 §1 的逐位导子，\(Q(\tau)\ll U^2\)；在二、三的贡献是绝对常数。表示 \(\tau=\operatorname{Ind}_{G_k}^{G_{\mathbf Q}}\theta\) 是固定底 \(\mathbf Q\) 上的尖二面体自守诱导。取 R1325 §3 已亲读的 Michel–Venkatesh Theorem 1.1 的某个 \(0<\delta<1/24\)，则
\[
 L(1/2+it,\tau)\ll (1+|t|)^A U^{1/2-2\delta}.
\]
\(L(z,W_+)=\zeta(z)L(z,\chi_{\mathbf Q(i)})\) 的两条因子均固定，其在 \(1\) 的残数恰为 \(L(1,\chi_{\mathbf Q(i)})=\pi/4>0\)。这里无需 Brauer–Siegel 的变化残数下界。取坏素集 \(S_0\) 为 \(2,3\) 及 \(H\) 的全部其他分歧素数，则 \(\prod_{q\in S_0}q\ll U\)。删去两侧完整 Euler 因子后，临界线仅多 \(O_\epsilon(U^\epsilon)\)；简单极残数至少为
\[
       \frac{\pi}{4}\prod_{q\in S_0}(1-q^{-1})^2
                                  \gg_\epsilon U^{-\epsilon}.
\]
可能的固定 \(2,3\) 因子只改变绝对常数。

现在逐字应用 R1325 §3 的平滑 Mellin 比较：如截至 \(X\) 没有 \(S_0\) 外的三轮换，两侧系数和全等；移到临界线后，正的残数项 \(XU^{-\epsilon}\) 必由
\(O_\epsilon(\sqrt X\,U^{1/2-2\delta+\epsilon})\) 吸收。取足够大的固定常数并重新分配任意小的 \(\epsilon\)，得到真正的有理素数
\[
 q\ge5,\qquad q\ \text{在 }k\text{ 分裂、在 }H\text{ 未分歧且为三轮换},
 \qquad q\ll_\epsilon U^{1-4\delta+\epsilon}.
\]
§2 对同一个 \(q,g,\lambda,\psi\) 已经证明 \(p\le16q\)，故
\[
                  p\ll_\epsilon U^{1-4\delta+\epsilon}.
                  \tag{GN.3}
\]
例如固定 \(\epsilon=2\delta\)，可取
\(\eta_G=(1-2\delta)^{-1}-1>0\)，便有 \(U\gg p^{1+\eta_G}\)。所有常数与原曲线、\(p,U\) 无关；这里未给出有效数值。§1–2 的 \(U=1\) 排除则是显式的，对每个 \(p>37\) 都适用。本文未运行数学程序。

# 分歧 CM 在同一三标记的取值及原异常素数的次幂计数

令 \(\mathcal P\) 为所有满足下列条件的素数 \(p>37\)：存在非 CM \(E/\mathbf Q\)，其模 \(p\) 像不满，真实 Cartan 商域是 \(K=\mathbf Q(\zeta)\)，其中 \(\zeta^2+\zeta+1=0\)；\(J=j(E)=t^3\) 为有理立方，且 \(J\equiv1728\bmod p\)。每个 \(p\) 只计一次。则对每个 \(\epsilon>0\)，
\[
              \#\{p\in\mathcal P:p\le X\}\ll_\epsilon X^\epsilon.       \tag{1}
\]
计数不以 \(J\) 的高度、分母、导子或同一条曲线为参数。下面构造的每个辅助分裂条件都有一个确定的非零整数作为例外证书。

## 1. 三标记的整数类多项式

取任一素数 \(q\equiv7\bmod12\)，令 \(M=\mathbf Q(\sqrt{-q})\)，\(O=O_M=\mathbf Z[(1+\sqrt{-q})/2]\)，\(H_M\) 为 Hilbert 类域。因 \(3\) 在 \(M\) 中惰，特征零每条以 \(O\) 作端环的 CM 曲线 \(A_{\mathfrak a}\) 都有规范的非裂 Cartan 结构：取其 \(3\) 挠上的 \(O/3=\mathbf F_9\) 子代数及其正规化子。它在改变同构或将 CM 作用共轭时不变。按 \(X_{\rm ns}^+(3)\) 的有理坐标 \(j=T^3\)，记该点坐标 \(t_{\mathfrak a}\)。由复乘的主定理，各 \(M\)-自同构按 \({\rm Pic}(O)\) 遍历 CM 曲线；复共轭仍保持这个指定结构。故
\[
              G_q(T)=\prod_{[\mathfrak a]\in{\rm Pic}(O)}
                    (T-t_{\mathfrak a})\in\mathbf Z[T].               \tag{2}
\]
确实 \(t_{\mathfrak a}^3=j_{\mathfrak a}\)，每个根都整；给定 \(j_{\mathfrak a}\) 后选的仅一个结构，特别 \(t_{\mathfrak a}\in\mathbf Q(j_{\mathfrak a})\)。此论证不要求另外选择一个解析立方根的相位。记
\[
       B_q=G_q(12\zeta),\qquad
       A_q=\big|N_{K/\mathbf Q}(B_q^{48}-\bar B_q^{48})\big| .
                                                                         \tag{3}
\]

## 2. 在 q 验证两个非实标记恰有一端碰撞

固定 \(\overline{\mathbf Q}\) 到 \(\overline{\mathbf Q}_q\) 的嵌入。\(q\) 在 \(K\) 中分裂，\(12,12\zeta,12\zeta^2\) 在 \(\mathbf F_q\) 中两两不同。\(j=1728\) 的三标记中，CM \(i=\sqrt{-1}\) 在三挠上的 Cartan 就是 \(T=12\)：在特征零它由 \(\mathbf Q(i)\) 的完整端环规范给出，任意有理自同构保这子代数，所以是三个点中唯一有理的点。\(q\nmid6\)，其规范结构良好专化至同一有理标记。

令 \(E_0:y^2=x^3-x\) 在 \(\mathbf F_q\) 上。因 \(q\equiv3\bmod4\)，它超奇并有 Frobenius \(\pi\)，满足 \(\pi^2=-q\)、\(i\pi=-\pi i\)；例如迹零也可由 \(x\mapsto-x\) 使二次特征和相消。三个非零二挠点全部有理，故 \(\pi\) 在 \(E_0[2]\) 上恒等。\((1+\pi)/2\) 是整端同态，因为 \(1+\pi\) 杀整个 \(E_0[2]\)，能经 \([2]\) 因子分解。Deuring 提升定理应用于这一个实际端同态，给特征零提升并保其作用；它生成的二次序已经极大，故所得曲线的端环恰为 \(O\)。提升曲线的三标记可沿素于 \(q\) 的三挠搬运，所到的是 \(\mathbf F_3[\pi]\)。因 (2) 是整个有理轨，所选固定的 \(q\) 嵌入下至少有一个根作此专化。[Deuring 原论文](https://doi.org/10.1007/BF02940746)

反过来，任意根若碰到 \(j=1728\)，经有限扩张取好模型并把特殊纤维同构于 \(E_0\)。此时 \(\sqrt{-q}\) 作度 \(q\) 端同态。超奇曲线没有几何非零 \(q\) 挠，故这项同态纯不可分，必为 \(u\pi\)，其中 \(u\in{\rm Aut}(E_0)=\{\pm1,\pm i\}\)。\((1+u\pi)/2\) 整要求 \(u\pi\) 在 \(E_0[2]\) 上恒等。\(i\) 交换 \(x=1,-1\) 的二挠点，因而仅有 \(u=\pm1\)。无论出现多少个 CM 根，其全部标记均由同一 \(\mathbf F_3[\pi]\) 给出。它是非裂子代数，因为 \(\pi^2=-q\equiv-1\bmod3\)。且 \([i,\pi]=2i\pi\) 在三挠上可逆，故 \(\mathbf F_3[\pi]\ne\mathbf F_3[i]\)。两者的正规化子结构也不同：在 \({\rm PGL}_2(\mathbf F_3)\) 中非裂 Cartan 为四阶循环群，是其八阶二面体正规化子中唯一四阶循环子群。变换特殊纤维的同构只将 \(\pi\) 改为 \(\pm\pi\)，故保持该标记。三个标记的几何纤维仍是三点（\(T^3=1728\) 在 \(q\) 处可分）；亦可由 \(i\) 在 \({\rm PSL}_2(\mathbf F_3)\) 为双换位、固定全部三个标记验出。因此在所选 \(q\) 位，端点 \(12\zeta,12\zeta^2\) 中恰一个有根碰撞。结论为
\[
                         v_q(B_q)\ne v_q(\bar B_q),\qquad A_q\ne0.  \tag{4}
\]
本步不用碰撞根的确切个数、重数或局部交数。

## 3. 原 p 在 M 分裂时必整除固定整数

取 \(p\in\mathcal P\) 且在该 \(M\) 分裂。R5、R15 给 \(p\) 在真实 \(K\) 惰，且在 \(j=1728\) 超奇，故 \(p\equiv11\bmod12\)。由 \(t^3=J\)，有 \(\bar t=12\)，因为在 \(\mathbf F_p\) 中取立方可逆。\(K\) 不含于 \(H_M\)：\(H_M/\mathbf Q\) 在 3 未歧，而 \(K/\mathbf Q\) 在 3 分歧。因此 \([K H_M:K]=2h(M)\)。

在一条 \(H_M\) 上的 CM 模型取第1节的规范三标记，再取 \(p\) 的一条真正水平线。它由 \(O\otimes\mathbf Z_p=\mathbf Z_p^2\) 的一枚幂等指定，\(H_M\) 包含 \(M\)，故该线在 \(H_M\) 上稳定。在
\[
                  X=X_0(p)\times_j\{j=J y^3\}
\]
的正规化上取 \(y=t_{\mathfrak a}/t\) 及此水平线。将 \({\rm Spec}(K H_M)\) 的点作为 \(K\) 上真零圈，全部共轭使 (2) 的每个根恰计两次。其角函数 \(r=(y-\zeta)/(y-\zeta^2)\) 的范数为 \((G_q(t\zeta)/G_q(t\zeta^2))^2\)。R1995 §1 的循环代数 \((12\lambda,r)\) 在各非 \(p\) 位对该真圈求值为零，其中 \(\lambda\) 为原射影 Cartan 角色；含有限位的完整剩余度与原分母处。该类在有理尖取值零，故可对正次数圈使用全局互反。\(p\) 分裂 \(M\) 使每个辅助 \(j\) 普通，而 \(1728\) 在 \(p\) 超奇，故比值的分子分母都是 \(p\)-单位。唯一的 \(p\) 位上 \(\lambda_p\) 对单位为满的 \(1-p\) 惯性角色。其约化比值 \(B_q/\bar B_q\) 在 \(\mathbf F_{p^2}\) 范数一群，\(1-p\) 在此为平方；连同真正的二重轨与系数12，互反给
\[
         (B_q/\bar B_q)^{48}\equiv1\pmod {pO_K},
         \qquad \left(\frac{-q}{p}\right)=+1\Longrightarrow p\mid A_q.  \tag{5}
\]
使用了同一个原 \(K,J\)，并只在 \(p\) 分裂辅助 \(M\) 时读 (5)。[R1995](../results/R1995-original-1728-cubic-marking-rational-WC-and-dihedral-ranks.md)

## 4. 绝对控制例外及二次大筛

为使 (5) 可以同时用很多个 \(q\)，粗高度足够。判别式 \(-q\) 的正定约化型有 \(1\le a\le\sqrt{q/3}\)、\(|b|\le a\)，其 \(c\) 由 \(a,b\) 唯一定出，故 \(h(M)\ll q\)。相应 \(\tau=(-b+i\sqrt q)/(2a)\) 所在的标准基本域内 \(\log^+|j(\tau)|\ll1+\sqrt q\)；这由 \(j(z)-e^{-2\pi i z}\) 在该域有界马上得到。因 \(t_{\mathfrak a}^3=j_{\mathfrak a}\)，各嵌入的 \(\log(12+|t_{\mathfrak a}|)\ll\sqrt q\)。从 (2)–(4) 得
\[
                          \log(2A_q)\ll q^{3/2} .                    \tag{6}
\]
常数绝对，不需要类数下界或非有效输入。

任给小 \(\epsilon>0\)，选整数 \(k>10/\epsilon\)，固定 \(\eta=\epsilon/8\)。在 \(X/2<p\le X\) 中取 \(T=X^{1/k}\)，令 \(\mathcal Q_T\) 为 \(T/2<q\le T\) 中所有 \(7\bmod12\) 素数。对足够大的 \(X\)，不同的 \(p,q\) 均不等。被任一 \(A_q\) 整除的 \(p\) 先作例外，(6) 给其个数 \(\ll T^{5/2}/\log X\)。其余原 \(p\) 由 (5) 对每个 \(q\in\mathcal Q_T\) 均有 \((-q/p)=-1\)，而 \(p\equiv3\bmod4\)，故 \((q/p)=+1\)。

对每个正奇平方自由 \(n\le X\)，取 \(a_n=1\) 当且仅当它是 \(\mathcal Q_T\) 中 \(k\) 个互异素数之积，否则取零。固定模12的素数定理及分解唯一性给
\[
      W=\sum_n a_n^2=\sum_n a_n=\binom{\#\mathcal Q_T}{k}
             \gg_k X/(\log X)^k .
\]
所有非例外原 \(p\) 都有 \(\sum_n a_n(n/p)=W\)。Heath-Brown 二次大筛原 Thm.1 给
\[
 \sum_{\substack{m\le X\\m\text{ 正奇平方自由}}}
     \Big|\sum_n a_n(n/m)\Big|^2\ll_\eta X^{1+2\eta} W .
\]
所以非例外数 \(\ll_{\eta,k} X^{2\eta}(\log X)^k\)。加上先扣的例外，得到每个倍增区间的 \(O_\epsilon(X^\epsilon)\)，按倍增区间求和保持同阶。这证明 (1)。[Heath-Brown, *A mean value estimate for real character sums*, Thm.1](https://doi.org/10.4064/aa-72-3-235-275)

(5) 还逐一给固定 \(q\) 的有限例外分裂禁令。先前两条显式小 CM 锚给出 \(p\equiv23\bmod24\) 及 \((-7/p)=-1\) 的无例外版本。本篇的无高度上限计数借助任意大的分歧 \(q\) 保持同一侧三标记，以及平方自由乘积的大筛。它仍容许一个无限稀疏的素数集合；式 (1) 本身不推出绝对上界。
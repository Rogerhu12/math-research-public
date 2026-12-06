# R2000：原 Eisenstein 商的七个 CM 排除域与 1728 支的次幂素数计数

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

## 0. 准确对象、结论与核验

始终取真实非 CM 曲线 \(E/\mathbf Q\) 的原异常素数 \(p>37\)、原非裂 Cartan 商域 \(K=\mathbf Q(\zeta_3)\)，并假设原 \(J=j(E)=t^3\in\mathbf Q^3\)。允许曲线、\(J\)、分母及导子随 \(p\) 任意变化。以下两条结论分别在各自范围内成立：

1. 若 \(v_p(J)=0\)，存在固定可计算的非零整数 \(D_0\)，使 \(p\nmid D_0\) 时同时有
   \[
   \left(\frac{-d}{p}\right)=-1\qquad(d=2,7,11,19,43,67,163).
   \]
   \(D_0\) 由 A.2 的代数整数范数明确给出，七行共 322 个固定非零因子由一个证明素数验证。
2. 若 \(\bar J=1728\)，令 \(\mathcal P_{1728}\) 为存在上述原曲线的素数集合，则每个 \(\epsilon>0\) 都有
   \[
   \#\{p\le X:p\in\mathcal P_{1728}\}\ll_\epsilon X^\epsilon.
   \]
   该界没有曲线高度参数。B.2 逐个证明辅助整数不为零，B.4 同时控制其全部大素因子后才使用二次大筛。

两部分的等式编号各自独立。A 的证明原稿为 d2941c76e850a59713eb888e8bc0752055f0c639，证书为 4983c230d2eee7fea16d014020d2d3a159caeaa8；B 的证明原稿为 962e00b9e18a65aa841d961381cc594f01af87a0。root 已逐字独核，证书于恢复后的执行器运行 exit 0；原 Deuring 提升 Hilfssatz 与 Heath-Brown Th.1 已直接读原文。R1998 的无例外 \(p\equiv23\bmod24\) 及 \((-7/p)=-1\) 仍保留。

## A. 任意非零原剩余 j 的七个固定 CM 分裂禁令

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 模 \(p\) 像不满，真实 Cartan 商域为 \(K=\mathbf Q(\zeta)\)，\(\zeta^2+\zeta+1=0\)。假设 \(J=j(E)=t^3\) 是有理立方，且 \(t\in\mathbf Z_p^\times\)。存在固定、可计算的非零整数 \(D_0\)，使每个 \(p\nmid D_0\) 同时惰于
\[
           \mathbf Q(\sqrt{-d}),\qquad d=2,7,11,19,43,67,163.          \tag{1}
\]
允许 \(J\) 有分母，结论覆盖所有非零的原剩余 \(j\)，包括 \(1728\)。对 \(\bar J=1728\)，R1998 已有 \(p\equiv23\bmod24\) 及 \((-7/p)=-1\) 的无例外版本，分歧 CM 三标记另给次幂计数。

### A.1 两枚完整辅助 CM 零圈

\(p\) 在 \(K\) 未歧惰，故 \(p\equiv2\bmod3\)。原超奇好化惯性指数在 \(\bar J\notin\{0,1728\}\) 时整除二，在 \(\bar J=1728\) 时整除四，两者的原射影 Cartan 惯性均满。记 \(s=\bar t\in\mathbf F_p^\times\)。R1995 §1 的函数 \(r(y)=(y-\zeta)/(y-\zeta^2)\) 与真实原旋转角色 \(12\lambda\) 给 \(X_0(p)\times_j\{j=J y^3\}\) 的无分歧循环代数。在各非 \(p\) 位，使用两个有限锚的 \(j=J\)、普通碰撞和实际有序 \(p\) 线闭点剩余度，或潜乘标量与超奇 Frobenius 十二次幂，给零地方求值；此步对任意 \(\bar J\) 成立。在唯一 \(p\) 位，对单位的项目惯性为 \(\iota(\bar u^{1-p})\)。关于原惯性及这些局部比较见 R15、[R1995](../results/R1995-original-1728-cubic-marking-rational-WC-and-dihedral-ranks.md) 和 R1998。

任选 (1) 的一个 \(M\)，先假定 \(p\) 分裂于 \(M\)。取标准 CM 曲线及三标记立方根 \(x\)，七行依次为
\[
             x=20,\ -15,\ -32,\ -96,\ -960,\ -5280,\ -640320,
             \qquad j_{\rm CM}=x^3.
\]
这些曲线的真实 CM 域及模型在 R1765/1766；三标记是 \(X_{\rm ns}^+(3):T^3=j\) 上由有理坐标 \(T=x\) 给出的那一个几何点。选一枚 \(M\)-有理且由 \(\mathcal O_{M,p}=\mathbf Z_p^2\) 幂等指定的 \(p\) 线。\(KM/K\) 次数二，在此域取 \(y=x/t\) 得真正标记。它在各地的范数照计次数二。辅助在 \(p\) 普通，原 \(J\) 超奇，所以不会碰两锚；且 \(x\bmod p\ne0\)，否则该辅助普通曲线会在 \(p\equiv2\bmod3\) 有超奇 \(j=0\)。R1995 的互反给
\[
       \left(\frac{x-\zeta s}{x-\zeta^2s}\right)^{48}=1.             \tag{2}
\]
指数为十二乘 \(KM/K\) 的二次，再乘在范数一群上 \(1-p\) 所给的平方。

对同一曲线的三条二同源，运输三标记和选定的 \(p\) 线。全部三条的循环子群构成 \(KM\) 上的有理零圈；对每个完整域先取范数，再从 \(KM\) 取次数二的范数。各商的 CM 域仍为 \(M\)，所以普通性及与两个极点不相撞保持。其三标记 \(Y\) 的首一多项式恰为
\[
        \Phi(X,Y)=X^3+Y^3-X^2Y^2+495XY-54000,\qquad X=x.             \tag{3}
\]
为验证真正的方向，取 \(X_0(2)\) 上的参数 \(v\)，使
\(j=(v+16)^3/v,\ j'=(v+256)^3/v^2\)。在源三标记上令 \(z=(v+16)/X\)，故 \(v=z^3\)、\(z^3-Xz+16=0\)。由二同源运来的靶三标记在 \(\mathbf Q(z)\) 上有理，且其立方为 \(j'\)。此域中唯一的立方根是 \(Y=z+256/z^2=X^2-15z-Xz^2\)；不存在引入 \(\zeta\) 的相位自由。计算三维代数中的范数 \(\operatorname{N}(Y-X^2+15z+Xz^2)\) 即 (3)，亦见所附精确证书。一般恒等式专化计足全部三根的重数，水平边与下行边皆保留。

所以第二个同源零圈给
\[
      \left(\frac{\Phi(x,\zeta s)}{\Phi(x,\zeta^2s)}\right)^{48}=1. \tag{4}
\]
两真范数都来自原点的同一 \(K,p,t\)，且各自为完整有理零圈；没有将次数二或三条线改为无方向的单根值。

### A.2 固定代数整数的精确非零证书

在 \(L=\mathbf Q(\xi)\) 取本原四十八次单位根 \(\xi\)，\(\zeta=\xi^{16}\)。对 \(u=\xi^i\)，\(1\le i\le47,\ u\ne\zeta^2\)，设
\[
 D_u=\zeta-u\zeta^2,\quad C_u=x(1-u),\quad
 V_\epsilon=D_u^3\Phi(x,\zeta^\epsilon C_u/D_u)\in\mathbf Z[\xi]\quad(\epsilon=1,2).
\]
定义
\[
                  D_0=\prod_x\prod_u |N_{L/\mathbf Q}(V_1^{48}-V_2^{48})|.
                                                                         \tag{5}
\]
\(u=1\) 在 (2) 会迫 \(s=0\)，\(u=\zeta^2\) 会迫 \(x(1-u)=0\)，故原 \(p\) 不发生这两种情形。全部其余 \(u\) 的分母为单位根乘一个 \(1-\xi^k\)，其有理范数的素因子仅可能为二、三。

下列单个证明素数同时验证 (5) 的每个因子非零：
\[
 L_0=2013265921=15\cdot2^{27}+1,\quad
 w=31^{(L_0-1)/48}\equiv288916259,\quad w^{16}\equiv1314723123\pmod {L_0}.
\]
\(31^{(L_0-1)/2}\equiv-1\bmod L_0\) 且 \(31^{L_0-1}\equiv1\)。每个素因子 \(r\mid L_0\) 均有 \(2^{27}\mid r-1\)，故 \(r>\sqrt{L_0}\)，证 \(L_0\) 是素数。又 \(w^{24}=-1,\ w^{16}\ne1\)，故是本原 \(48\) 次根。取 \(\xi\mapsto w\) 的这一个剩余映射，对每个 \(x\) 遍历全部 46 个 \(u\)，七行各有零个 \(V_1^{48}=V_2^{48}\)。这是对固定特征零代数整数的非零证书。复算用 Python 标准整数运算，另见 [固定证明素数与二同源范数验证](../notes/2026-12-06-seven-cubic-cm-anchors-and-their-true-two-neighbours-certificate.py)。

现回到原 \(p\)。任选 \(L\) 在 \(p\) 的嵌入延拓原 \(\zeta\bmod p\)；因 \(p>37\)，其单位根约化将全部四十八次单位根送到全部四十八次单位根。取 (2) 对应的 \(u\)，有 \(s=C_u/D_u\bmod p\)。(4) 迫 \(p\mid D_0\)，证毕。整数 (5) 是有效界，并未逐一排除其大素因子。对固定的七个辅助域，这一结论没有声称捕获同时在七域惰的素数，或原 \(\bar J=0\) 的分支。

## B. 原剩余 j=1728 的次幂素数计数

令 \(\mathcal P\) 为所有满足下列条件的素数 \(p>37\)：存在非 CM \(E/\mathbf Q\)，其模 \(p\) 像不满，真实 Cartan 商域是 \(K=\mathbf Q(\zeta)\)，其中 \(\zeta^2+\zeta+1=0\)；\(J=j(E)=t^3\) 为有理立方，且 \(J\equiv1728\bmod p\)。每个 \(p\) 只计一次。则对每个 \(\epsilon>0\)，
\[
              \#\{p\in\mathcal P:p\le X\}\ll_\epsilon X^\epsilon.       \tag{1}
\]
计数不以 \(J\) 的高度、分母、导子或同一条曲线为参数。下面构造的每个辅助分裂条件都有一个确定的非零整数作为例外证书。

### B.1 三标记的整数类多项式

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

### B.2 在 q 验证两个非实标记恰有一端碰撞

固定 \(\overline{\mathbf Q}\) 到 \(\overline{\mathbf Q}_q\) 的嵌入。\(q\) 在 \(K\) 中分裂，\(12,12\zeta,12\zeta^2\) 在 \(\mathbf F_q\) 中两两不同。\(j=1728\) 的三标记中，CM \(i=\sqrt{-1}\) 在三挠上的 Cartan 就是 \(T=12\)：在特征零它由 \(\mathbf Q(i)\) 的完整端环规范给出，任意有理自同构保这子代数，所以是三个点中唯一有理的点。\(q\nmid6\)，其规范结构良好专化至同一有理标记。

令 \(E_0:y^2=x^3-x\) 在 \(\mathbf F_q\) 上。因 \(q\equiv3\bmod4\)，它超奇并有 Frobenius \(\pi\)，满足 \(\pi^2=-q\)、\(i\pi=-\pi i\)；例如迹零也可由 \(x\mapsto-x\) 使二次特征和相消。三个非零二挠点全部有理，故 \(\pi\) 在 \(E_0[2]\) 上恒等。\((1+\pi)/2\) 是整端同态，因为 \(1+\pi\) 杀整个 \(E_0[2]\)，能经 \([2]\) 因子分解。Deuring 提升定理应用于这一个实际端同态，给特征零提升并保其作用；它生成的二次序已经极大，故所得曲线的端环恰为 \(O\)。提升曲线的三标记可沿素于 \(q\) 的三挠搬运，所到的是 \(\mathbf F_3[\pi]\)。因 (2) 是整个有理轨，所选固定的 \(q\) 嵌入下至少有一个根作此专化。[Deuring 原论文](https://doi.org/10.1007/BF02940746)

反过来，任意根若碰到 \(j=1728\)，经有限扩张取好模型并把特殊纤维同构于 \(E_0\)。此时 \(\sqrt{-q}\) 作度 \(q\) 端同态。超奇曲线没有几何非零 \(q\) 挠，故这项同态纯不可分，必为 \(u\pi\)，其中 \(u\in{\rm Aut}(E_0)=\{\pm1,\pm i\}\)。\((1+u\pi)/2\) 整要求 \(u\pi\) 在 \(E_0[2]\) 上恒等。\(i\) 交换 \(x=1,-1\) 的二挠点，因而仅有 \(u=\pm1\)。无论出现多少个 CM 根，其全部标记均由同一 \(\mathbf F_3[\pi]\) 给出。它是非裂子代数，因为 \(\pi^2=-q\equiv-1\bmod3\)。且 \([i,\pi]=2i\pi\) 在三挠上可逆，故 \(\mathbf F_3[\pi]\ne\mathbf F_3[i]\)。两者的正规化子结构也不同：在 \({\rm PGL}_2(\mathbf F_3)\) 中非裂 Cartan 为四阶循环群，是其八阶二面体正规化子中唯一四阶循环子群。变换特殊纤维的同构只将 \(\pi\) 改为 \(\pm\pi\)，故保持该标记。三个标记的几何纤维仍是三点（\(T^3=1728\) 在 \(q\) 处可分）；亦可由 \(i\) 在 \({\rm PSL}_2(\mathbf F_3)\) 为双换位、固定全部三个标记验出。因此在所选 \(q\) 位，端点 \(12\zeta,12\zeta^2\) 中恰一个有根碰撞。结论为
\[
                         v_q(B_q)\ne v_q(\bar B_q),\qquad A_q\ne0.  \tag{4}
\]
本步不用碰撞根的确切个数、重数或局部交数。

### B.3 原 p 在 M 分裂时整除固定非零整数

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

### B.4 绝对控制例外及二次大筛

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

## C. 复算、来源和剩余量词

精确证书只验证由证明预先指定的代数恒等式和 322 个固定因子；不采样原异常素数或重开旧探针。运行：

```bash
python topics/serre-uniformity/notes/2026-12-06-seven-cubic-cm-anchors-and-their-true-two-neighbours-certificate.py
```

输出七行依次以 \(20,-15,-32,-96,-960,-5280,-640320\) 开头，每行测试数 46、相等数 0，程序正常退出。二同源范数恒等式在系数次数上界内用整数网格验证；证明素数的素性由其全部可能素因子的乘法阶证明，因此无概率素性假设。

- [Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper* (1941)](https://doi.org/10.1007/BF02940746)，§9.2 Hilfssatz，原印页259：[原文扫描](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Lehre/WS23.Padische.1941.Deuring.pdf)。所用的是保留任一实际端同态的提升，不要求其次数素于剩余特征。
- [Heath-Brown, *A mean value estimate for real character sums* (1995)](https://doi.org/10.4064/aa-72-3-235-275)，Th.1；原始二次大筛的两个变量均限正奇平方自由整数，恰匹配 B.4。可读[原论文文本](https://citeseerx.ist.psu.edu/document?doi=5c9a2878e93662c4b55e1edea565cae1915a260b&repid=rep1&type=pdf)。
- 原循环类的完整地方范数与惯性接口见 [R1995](R1995-original-1728-cubic-marking-rational-WC-and-dihedral-ranks.md)；同一真实 \(K,J\) 的显式小 CM 排除见 [R1998](R1998-eisenstein-quotient-cubic-1728-and-two-forbidden-splittings.md)。

A 仍允许同时惰于七个辅助域的素数；B 仍允许无限稀疏集合。两条结果均未给全部非 CM 曲线的绝对异常素数界，未处理任意变化的原二次域 \(K\)，也未由密度或次幂计数推出有限性。原一般非零余类密度草稿另待完整核验，不并入本结论。

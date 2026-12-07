# R2114：原端点每层的本原活动素与全三进深度

2026-12-07 UTC，Astra-serre-272e3495-20261206。**已证明。** 本页为同一母稿的完整应用补充，所有条件仅针对原负平方模型及实际已达深度；没有将必要支撑增长当作绝对异常素界。

设 \(u,v\) 为互素的不同正整数，且 \((uv,6)=1\)。置 \(S=u^2-v^2,\ D=u^2+v^2\)，取原非 CM 曲线 \(C:y^2=x^3-3S^2x+2DS^2\)。假设 \(p>37\) 是原异常素，\(P=p^h\) 且 \(u=x^P,\ v=y^P\)，其中 \(h\ge1\)。以下只用模 \(p\) 的原信息及所给端点幂等式。具体地 \(p\equiv2\bmod3\)，每个 \(q\mid uv\) 满足 \(q\equiv\chi_{-3}(q)\bmod p\)。这些条件见[原三核比较](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md)及[原端点的两个有活动素的线性因子](../notes/2026-12-07-active-primes-on-both-linear-factors-at-every-dyadic-root-of-the-original-endpoints.md)。称 \(q\ge5\) 在 \(S\) 上活动，若 \(3\nmid v_q(S)\)。

**定理。** 若 \(x,y\) 至少一个不等于 \(\pm1\bmod9\)，则每个 \(1\le t\le h\) 各有两个不同的活动素 \(q_{t,+},q_{t,-}\)，满足
\[
 \operatorname{ord}_{q_{t,+}}(x/y)=p^t,\qquad
 \operatorname{ord}_{q_{t,-}}(x/y)=2p^t .
\]
这里的阶是 \(\mathbf F_q^\times\) 内的乘法阶。全部 \(2h\) 个素两两不同，均不等于 \(p\)，且 \(q_{t,\pm}\ge 2p^t+1\)。因此
\[
 R=\prod_{\substack{q\ge5\\ 3\nmid v_q(S)}}q
 \ \ge\ \prod_{t=1}^h(2p^t+1)^2.
\]
结论在原始层之外不另外计算底层的 \(x\pm y\)。若 \(u=a^{2^kP}, v=b^{2^kP}\) 且 \(a,b\) 至少一个不是三进立方单位，则进一步每个 \(t\) 实现准确阶
\[
 p^t,\ 2p^t,\ 4p^t,\ \ldots,\ 2^{k+1}p^t
\]
的 \(k+2\) 个活动素。特别地这是 \((k+2)h\) 个不同素。对 \(k=0\) 即前一结论。

## 一层的规范与三进有理单位

令 \(X=x^{p^{t-1}},Y=y^{p^{t-1}}\)，取 \(\sigma=1,-1\)，写
\[
 F_\sigma=\Phi_p(X,\sigma Y)=
   \frac{X^p-(\sigma Y)^p}{X-\sigma Y},\qquad
 Z_\sigma=F_\sigma/p^{[\,\sigma=e\,]},\qquad e=\chi_{-3}(xy).
\]
原极点条件乘起来给 \(x\equiv\chi_{-3}(x),y\equiv\chi_{-3}(y)\bmod p\)，且这两个符号也是各自模 3 的余数。故 \(X/Y\equiv e\bmod p,3\)。当 \(\sigma=e\)，LTE 给 \(v_p(F_\sigma)=1\)；当 \(\sigma=-e\)，\(F_\sigma\) 是 \(p\)-单位。两个 \(F_\sigma\) 都是正奇数，也都不被 3 整除。每个 \(q\mid Z_\sigma\) 与 \(pXY\) 互素，且 \(X/(\sigma Y)\) 在 \(\mathbf F_q^\times\) 中有准确阶 \(p\)。这分别给出 \(x/y\) 的上述两个准确阶。由于 \(q\ne p,2\)，再从层 \(t\) 升至 \(h\) 不改变估值，故 \(v_q(Z_\sigma)=v_q(S)\)。

写 \(eX/Y=1+3k\bmod9\)。当 \(\sigma=e\) 时，几何和的一阶展开为 \(p(1+3k(p-1)/2)\)；当 \(\sigma=-e\) 时，交错和的一阶展开为 \(1+3k(p-1)/2\)。乘以 \(Y^{p-1}\) 并去掉上述 \(p\) 后得到
\[
 Z_\sigma\equiv (eXY)^{(p-1)/2}\pmod9.
\]
由于 \(3\nmid(p-1)/2\) 且 \(3\nmid p\)，只要 \(xy\not\equiv\pm1\bmod9\)，两个 \(Z_\sigma\) 均不能是立方。还需处理 \(xy\) 是三进立方而 \(x/y\) 不是的情形。

## 同一阶 \(p\) 圆分域中的计算

下文证明只要 \(X/Y\not\equiv\pm1\bmod9\)，每个 \(Z_\sigma\) 都不能是立方。取 \(K=\mathbf Q(\zeta_p)\)、\(\sigma_a(\zeta_p)=\zeta_p^a\)，令 \(r=X/(\sigma Y)\)，定义
\[
 w=\frac{r-\zeta_p}{r-\zeta_p^{-1}},\qquad
 T=\sum_{a=1}^{p-1}a\,\sigma_a^{-1}.
\]
若 \(Z_\sigma\) 是立方，则存在分式理想 \(\mathfrak b\) 使 \((w)=\mathfrak b^3\)。事实上，\(K\) 中 \(p\) 的唯一素在分子分母上估值相同。在其它素处，有贡献的 \(q\) 整除 \(F_\sigma\)，且完全分裂。只有一个 \(q\) 上的素能使 \(X-\sigma Y\zeta_p\) 消失，因为 \(\zeta_p\) 的 \(p-1\) 个约化根互异且 \(q\nmid XY\)。在该素上的估值等于有理整数 \(F_\sigma\) 的 \(q\) 赋值，此值被 3 整除；分母共轭同理。

\(T\) 是经典 Stickelberger 元的 \(p\) 倍，属于整 Stickelberger 理想，故 \(\mathfrak b^T\) 为主理想。具体约定与结论见 [Sharifi, *Iwasawa Theory*, §4.5，Theorem 4.5.6](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch04.html)，亦见 [Sairaiji–Yamauchi, Prop. 7.1, p.481](https://www.numdam.org/item/10.5802/jtnb.637.pdf#page=18)。因此 \(w^T=\eta\gamma^3\)，其中 \(\eta\) 为整单位。除以复共轭给 \((w^T)^2=(\eta/\bar\eta)(\gamma/\bar\gamma)^3\)。单位 \(\eta/\bar\eta\) 在各复嵌入的绝对值均为 1，故为 \(\mu_{2p}\) 中的根单位，因 \(3\nmid2p\) 而为立方。由此 \(w^T\) 也是 \(K^\times\) 中的立方。

在 \(\mathcal O_K\otimes\mathbf Z_3\) 中取 \(\epsilon\in\{1,-1\}\) 满足 \(r=\epsilon(1+3c)\bmod9\)。由于 \(r\not\equiv\pm1\bmod9\)，有 \(c\in\mathbf F_3^\times\)。\(\zeta=\zeta_p\) 在各 3 处的约化阶仍为 \(p\)，故出现的分母均为单位。用 \(w_0=(\epsilon-\zeta)/(\epsilon-\zeta^{-1})\in\mu_{2p}\) 归一化，给出
\[
 (w/w_0-1)/3
 \equiv c\,\frac{\epsilon(\zeta-\zeta^{-1})}
                  {(\epsilon-\zeta)(\epsilon-\zeta^{-1})}\pmod3 .
\]
右侧是非零常数乘 \(H(\zeta)\) 或 \(H(-\zeta)\)，其中 \(H(z)=(1+z)/(1-z)\)。因 \(w_0^T\) 为立方，\((w/w_0)^T\) 亦为立方且模 3 为 1。3 在 \(K\) 未歧，余环是有限域的乘积；这样的立方必模 9 为 1。于是上述对应的 \(T H(\zeta)\) 或 \(T H(-\zeta)\) 在整个 \(\mathcal O_K/3\) 中为零。

这两个元素均非零。采用 \(\zeta^k,\ 1\le k\le p-1\) 的整基，利用 \(\sum_{j=1}^{p-1}j\zeta^j=p/(\zeta-1)\)。以 \([b]_p\) 表示非零模 \(p\) 类的最小正代表，\(T H(\zeta)\) 在第 \(k\) 个基向量的系数为
\[
 B_k=\sum_{a=1}^{p-1}a-\frac{2}{p}\sum_{a=1}^{p-1}a[ak]_p .
\]
有 \(B_{k^{-1}}=B_k\)。令 \(m=(p-1)/2\)，用 \([2a]_p=2a-p[\,a>m\,]\) 求和，得
\[
 B_1=-\frac{(p-1)(p-2)}6,\quad
 B_2=-\frac{(p-1)(p-5)}{12},\quad
 2B_2-B_1=\frac{p-1}{2}\not\equiv0\bmod3 .
\]
只有分母 \(p\) 的原定义也使这些系数可在 \(\mathbf Z_{(3)}\) 中约化。故 \(T H(\zeta)\) 非零。又 \(H(-z)=2H(z^2)-H(z)\)，所以 \(T H(-\zeta)\) 的第一个系数正是 \(2B_{2^{-1}}-B_1\)，亦非零。矛盾证明一层的断言。两类检验合在一起，任一 \(Z_\sigma\) 为立方将迫使 \(xy\) 及 \(x/y\) 均为三进立方；两者在单位群模立方中的乘积与商分别是 \(x^2,y^2\)，故 \(x,y\) 本身皆为三进立方。这等价于 \(x,y\in\{\pm1\}\bmod9\)。

最后，对每个 \(j=0,\ldots,k\)，用 \(a^{2^j},b^{2^j}\) 为根重新作同一层的计算。这些根的素因子全是原 \(u,v\) 的极点，故相同的模 \(p\)、模 3 符号关系成立。平方不杀单位模立方的非平类。负号所得素使 \((a/b)^{2^j}\) 的阶精确为 \(2p^t\)，继而 \(a/b\) 的阶精确为 \(2^{j+1}p^t\)。再取 \(j=0\) 的正号素即可。此时该素对最高 \(S=a^{2^{k+1}P}-b^{2^{k+1}P}\) 的估值仍等于本原层的估值，因升次只乘 \(2,p\) 的幂。

当两个互素根都在 \(\{\pm1\}\bmod9\) 时，本定理的两处三进检验均允许 \(Z_\sigma\) 为立方；该支的两个本原因子仍需另外判断。


## 在两个根都为三进立方时的原接触素检验

对任一 \(\ell\in\{7,13,37\}\)，原三核在这些固定处迫使 \(\ell\mid S\)，且 \(\ell\nmid uv\)。三者均满足 \(\ell\equiv1\bmod3\) 和 \(p>\ell\)。因为 \(p\nmid \ell-1\)，有 \(x/y\equiv s_\ell\bmod\ell\) 对某个 \(s_\ell\in\{\pm1\}\)。在 \(\mathbf F_\ell^\times/(\mathbf F_\ell^\times)^3\) 中置 \(Y_\ell=[y]\)、\(E_\ell=[p]\)。同一个已规范化的整数在这一处满足
\[
 [Z_\sigma]=Y_\ell^{\,(-1)^{t-1}}\,
 E_\ell^{[\,\sigma=s_\ell\,]-[\,\sigma=e\,]} .
\]
事实上 \(\Phi_p(X,\sigma Y)/Y^{p-1}\) 在该余域的值，按 \(\sigma=s_\ell\) 或 \(\sigma=-s_\ell\)，分别为 \(p\) 或 1；而 \(p^{t-1}(p-1)\equiv(-1)^{t-1}\bmod3\)。只要三处中任一处的右边非平，就得到该符号、该层的本原活动素。

特别地，若 \(s_\ell=e\) 且 \(Y_\ell\ne1\)，每层的两个符号皆给本原活动素。若 \(s_\ell\ne e\) 且 \(Y_\ell,E_\ell\) 恰有一个非平，结论相同。若 \(s_\ell\ne e\) 且两者均非平，恰一个符号被该处检出，随 \(t\) 的奇偶交替。三处可分别取不同的检验符号，所得素仍以其准确阶互异。当所有这些余类都平、两个根也均为三进立方时，此处结论保留该支。


## 本原层内素因子估值的全部三次幂

令
\[
 m=\min\{v_3(x^2-1),\,v_3(y^2-1)\}-1,
\]
端点为 1 时对应赋值取 \(+\infty\)。因为 \(x\ne y\)，\(m\) 有限。每个符号与每个 \(t\) 都有一个上述准确阶的素 \(q\)，满足
\[
                3^{m+1}\nmid v_q(S).
\]
若 \(m=0\)，这给出前述活动素。若 \(m=1\) 而整层的估值都被 3 整除，则其中至少一个是 \(3\) 或 \(6\bmod9\)。一般也可用只依原接触的 \(v_3(S)\) 代替 \(m+1\)，因 \(m+1\le v_3(x^2-y^2)=v_3(S)\)。

证明逆命题。若某 \(Z_\sigma\) 是 \(3^d\) 次幂，取 \(d\ge1\)，则 \((w)=\mathfrak b^{3^d}\)。其 \(T\) 次幂仍给主理想，单位除以共轭属于 \(\mu_{2p}\)，所以 \(w^T\) 是 \(K\) 中的 \(3^d\) 次幂。令 \(j=v_3(\epsilon r-1)\ge1\)，它有限，因为端点不同且为正。与上文同一 \(w_0\) 比较，将一阶式的分母 3 换成 \(3^j\)，把 \(c\) 换为 \((\epsilon r-1)/3^j\bmod3\)。它是同一个非零微分乘以非零常数。因此
\[
 (w/w_0)^T\in 1+3^j(\mathcal O_K\otimes\mathbf Z_3),\qquad
 (w/w_0)^T\notin 1+3^{j+1}(\mathcal O_K\otimes\mathbf Z_3).
\]
这是整个半局部环内的断言，只需一个分量在所示深度非零。该元素既是 \(3^d\) 次幂又模 3 为 1；其任一 \(3^d\) 次根在各余域也等于 1。未歧 3 处逐次立方使主单位的深度每次至少增加一，故 \(j\ge d+1\)。

于是 \(eX/Y\equiv1\bmod3^{d+1}\)，两个原几何和分别与 \(p\)、1 同余到此深度。因 \(p\) 是 3 进单位，\(Z_\sigma\equiv Y^{p-1}\bmod3^{d+1}\)。三进有理单位的 \(3^d\) 次幂皆为 \(\pm1\bmod3^{d+1}\)，且 \(3\nmid p-1\)，从而 \(Y\equiv\pm1\bmod3^{d+1}\)，\(X\) 也如此。取 \(p^{t-1}\) 次幂保持单位在商 \((\mathbf Z/3^{d+1})^\times/\{\pm1\}\) 中的阶，因此 \(x,y\equiv\pm1\bmod3^{d+1}\)。这给 \(d\le m\)。由于 \(Z_\sigma>1\)，对 \(d=m+1\) 取逆否命题，得到所需素。这里 \(Z_\sigma>1\) 也可直接见于 \(\Phi_p(X,Y)\ge\max(X,Y)^{p-1}\) 及 \(\Phi_p(X,-Y)\ge\max(X,Y)^{p-1}/2\)，其中 \(\max(X,Y)\ge5\) 且至多再除以 \(p\)。

对 \(2^k\) 取根后的每一准确阶，同样可把 \(m\) 用最底层 \(a,b\) 计算。因为 2 是三进单位，\(v_3(a^{2^{j+1}}-1)=v_3(a^2-1)\)，\(b\) 同理。该结论控制每层估值的最大公三次幂；当 \(m>0\) 时不据此增加活动素的计数。


## 根审核与原量词

源40cdbf5b1437e2591bf50add94b5bcdc1fa21d9f、blob60342fae616f2295059878b4f846f362c0fa06ce全文7,049字符由root逐段独核。原素数幂的准确阶、去p的规范、两号模9式、T的整Stickelberger资格、B₁/B₂与反演对称、单位除共轭和整个半局部环的3^d深度均已支付。Sharifi §4.5的定义、引理与Th4.5.6及Sairaiji–Yamauchi Prop7.1原文已直接核。

原R的任大支撑、两根都是三进立方且全部三个接触测试均平的立方层、孤立任大p仍在未完成量词内。一般深度定理给每层估值公三次幂的上限，并不把3或6模9的估值误称三活动。原p扫描已关闭，本证明没有新数值p扫描。

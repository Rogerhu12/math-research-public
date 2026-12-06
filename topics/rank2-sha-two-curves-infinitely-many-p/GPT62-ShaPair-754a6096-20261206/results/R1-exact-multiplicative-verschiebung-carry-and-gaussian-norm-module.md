# R1 — 原 norm-label 的完整乘法 Verschiebung 分解与全部 Gaussian norm 的精确两维模块

**已证明的中间结果。** 保留 #86 R47 的实际普通研究素数 $p$、惰性辅助素数 $q$、原 $K_{d,p}$ 和完整 $W_d$。不是新增成功研究素数。原加法 AS/覆盖见 756ebc0c 和 097da00a（后者由 commit 正文读取，当时主线未见该文件），母题 R336 已给另一 CM 曲线的 kernel polynomial 对数微分，本文不宣称首次此构造。

## 1. 真实输入和记号

设 $E:y^2=x^3-x$ over $k=\overline{\mathbf F}_p$, $p>3$ ordinary split，$p\equiv1\pmod4$，保 R47 全部旧 exclusions。$q\equiv3\pmod4$, $q\equiv1\pmod p$，为原允许 auxiliary prime，$c=\lambda_q(p)\ne0$。$C_u$ 是原 $q$-torsion 点，$j_u\in\{0,\ldots,p-1\}$ 是 $\lambda_q(Nu)/c$ 的整数代表。令 $s=x^2$，$P_j(X)=\prod_{u\bmod\mu_4:j_u=j}(X-s(C_u))$，$P=\prod_jP_j$，$V=\prod_jP_j^j$，$F$ 为系数 Frobenius（固定 $X$）。均为 756ebc0c 的真多项式。特别 $F(P_j)=P_{j+1}$，$P\in\mathbf F_p[X]$，$V\in\mathbf F_{p^p}[X]$，$F(V)=VP_0^p/P$。每个标号的轨道数 $(q^2-1)/(4p)$ 相同。记 $J=\sum_{u\ne0}j_u=(q^2-1)(p-1)/2$，故 $p\mid J$ 且 $(p-1)\mid J$。下文 $P(s),V(s)$ 表示在原曲线上取值。

标准 $\phi=\operatorname{Ver}:E^{(p)}\to E$，由于方程在 $\mathbf F_p$，把源同一方程识别为 $E$，是原 $[\bar\pi]$。$\phi^*\omega=\alpha\omega$，$\omega=dx/(2y)$，$\alpha=a_p\bmod p$。令 $S=\ker\phi$ (geometric points, order $p$)，$C'_u$ 为 $C_u$ 唯一的 $q$-torsion lift。定义
$$
 M(x)=\prod_{\{R,-R\}\subset S\setminus\{O\}}(x-x(R)).
$$
$M$ monic，$\operatorname{div}M=\sum_{R\in S}[R]-p[O]$。$S$ 被 $\mu_4$ 保持且无非零 2-torsion，故 $M$ 为 $s$ 的多项式，系数在 $\mathbf F_p$，在 $E[q]\setminus\{O\}$ 无零极。

## 2. 单个真实轨道的完整函数恒等式

对原 orbit 代表 $u$，写 $C=C_u,C'=C'_u$。则
$$
 \prod_{e\in\mu_4}M(x(Z-eC'))=
 \alpha^4 M(x(C'))^4\frac{(s(\phi Z)-s(C))M(x(Z))^4}{(s(Z)-s(C'))^p}.                 \tag{1}
$$
证明：左侧 divisor 是 $\sum_{e,R}[eC'+R]-p\sum_e[eC']$；右侧除常数外 divisor 为
$\sum_{e,R}[eC'+R]-4\sum_R[R]+4(\sum_R[R]-p[O])-p(\sum_e[eC']-4[O])$，完全相同。$s$ 在这些原非零 $q$ 挠点无分歧，$\phi$ étale，故每项重数精确。两函数之商为常数。原点参数 $t=-x/y$ 下 $s=t^{-4}(1+O(t^4))$、$M=t^{-(p-1)}(1+O(t^2))$、$t(\phi Z)=\alpha t+O(t^2)$。右侧不含常数的商在 $O$ 的值为 $\alpha^{-4}$，左侧为 $M(x(C'))^4$，给 (1)。无任意相位或 p 次幂因子的删除。

## 3. 全原标号与精确 carry

令 $\mathcal F(Z)=\prod_{u\ne0}M(x(Z-C'_u))^{j_u}$，$\mathcal U(Z)$ 为同一乘积但每个 exponent 为 1。令 $A=\prod_{u\bmod\mu_4}(\alpha M(x(C'_u)))^{4j_u}$，$B=\prod_{u\bmod\mu_4}(\alpha M(x(C'_u)))^4$，皆非零。逐 orbit 相乘 (1) 得
$$
 \boxed{\mathcal F=A V(s\circ\phi)
 \left(\frac{M^{J/p}P_{p-1}(s)^p}{V(s)P(s)}\right)^p,}                       \tag{2}
$$
$$
 \boxed{\mathcal U=B P(s\circ\phi)
 \left(\frac{M^{(q^2-1)/p}}{P(s)}\right)^p.}                                  \tag{3}
$$
这里 $\bar\pi$ 的 norm 是 $p$，故 $j_{\bar\pi u'}=j_{u'}+1\bmod p$。在源方程识别下，$\prod_{u\bmod\mu_4}(s-s(C'_u))^{j_u}=V(s)P(s)/P_{p-1}(s)^p$，最后一因子是整数标号 wraparound 的实际 carry，不能省略。$J/p$ 整由上段。公式 (2) 保留原标号，包括全部 $q$-torsion orbit；$A,B$ 由 (1) 明确固定而不是局部拟合。

亦有 unweighted identity
$$
 P(s\circ\phi)=\alpha^{-(q^2-1)}P(s)^p\frac{M(x([q]Z))}{M(x(Z))^{q^2}}.       \tag{4}
$$
事实上 $\prod_{C'\in E[q]}M(x(Z-C'))$ 的 divisor 恰是 $[q]^*\operatorname{div} M$，因 $q\equiv1\bmod p$ 使 $[q]$ 在 $S$ 上为恒等；比较 $O$ 首项得比例 $\prod_{C'\ne0}M(x(C'))$（$q=1$ in $k$）。去掉 $C'=O$ 因子再用 (3) 得 (4)。

取 $d\log$，(2),(3) 的整个 p 次幂校正严格消失。若 $\zeta^p-\zeta=1$，原 $\eta=d\log V(s)+\zeta d\log P(s)$ 则
$$
 \phi^*\eta=d\log\mathcal F+\zeta d\log\mathcal U.
$$
因此 R47 的两个指定原留数也可直接用 (2),(3)；没有把 cover 各 lift 当作独立输入。这里比 097da00a 的加法公式多给出完整乘法校正（含 $P_{p-1}^p$ 的 carry 和真常数），并没有推出非零。

## 4. 全 Gaussian norm 的精确 orbit（不仅是 $\phi$ 的重复）

对任意 $0\ne\gamma\in\mathbf Z[i]$ 且 $q\nmid N\gamma$，定义 $a_\gamma\in\{0,\ldots,p-1\}$ 为 $\lambda_q(N\gamma)/c$。令 $N_\gamma$ 是有限同源 $[\gamma]:E\to E$ 的函数域 norm，允许不可分（常数域 $k$）。则存在非零 scalar $b_\gamma,e_\gamma\in k$，使
$$
 \boxed{N_\gamma V(s)=b_\gamma V(s)P(s)^{-a_\gamma}
 \prod_{j=0}^{a_\gamma-1}P_j(s)^p=b_\gamma F^{a_\gamma}(V)(s),\qquad
 N_\gamma P(s)=e_\gamma P(s).}                                                \tag{5}
$$
证明：有限函数域扩张的 norm divisor 等于 divisor pushforward，系数是 residue-field degrees（此处皆 1），即使不可分也成立，由离散赋值的 norm 公式。$[\gamma]$ 在 $E[q]$ 上双射，且实际 norm-label 加 $a_\gamma$。目标标号 $j$ 的零点指数因此为 $j-a_\gamma$ 在 $0,\dots,p-1$ 的代表；其余唯一极在 $O$ 的阶仍为 $J$，没有新增极。这恰是 (5) 的 divisor；未加权同理。$F^{a}$ 的乘积恒等式直接由 $F(P_j)=P_{j+1}$。光滑完备连通曲线上 divisor 零的函数为常数，证明完毕。

令 $\mathcal K=k(E)^\times/k(E)^{\times p}$（加法记号的 $\mathbf F_p$ 空间）。实际 $[V(s)]$ 与 $[P(s)]$ 线性独立：在标号 0 与 1 的非零 q 挠点取 valuation mod p，得到两行 $(0,1),(1,1)$，全 orbit 都非空。常数域 perfect，故 (5) 给出
$$
 N_\gamma [V]=[V]-a_\gamma[P],\qquad N_\gamma[P]=[P].
$$
特别 $a_{\bar\pi}=1$，所以所有这些实际 Gaussian norms 作用的循环模恰是二维，而非仅上界；每个算子的增广平方为 0。所有不同 words（任意长度）都留在同一二维空间，且组合的系数为相应 $a_\gamma$ 之和。$\phi^*$ 在 $\mathcal K$ 上单射，因为分离函数域扩张不包含非平凡纯不可分 p 次根。因此 (2),(3) 没有隐藏一个由 étale cover 产生的第三独立原函数类。这个限制是在真实 multiplicative classes 上，不只是微分向量上。

对真正 $\phi$，(5) 的第一常数还可完全标出。由 $O$ 上一个有极 lift 和其他 $R\in S$ 的正则值，
$$
 b_\phi=\alpha^J\prod_{R\in S\setminus\{O\}}V(s(R)).
$$
$\phi$ étale 且 $\alpha$ 是导数，局部 norm 为各 lift 的乘积，故这个首项没有未知单位。$b_\phi\in\mathbf F_{p^p}^\times$。其有限域 norm 为 1：$\prod_{a=0}^{p-1}F^a(V)=P^{p(p-1)/2}$，$\alpha^J=1$，而 $\prod_{R\ne O}P(s(R))$ 是 $\mathbf F_p^\times$ 中的四次幂（取每个 free $\mu_4$ orbit 一个代表，轨道值的乘积被 Frobenius 固定）。指数 $4p(p-1)/2$ 是 $p-1$ 的倍数。此 norm-one 不等于 $b_\phi=1$；不作该误推。

## 5. 准确缺口

上述精确乘法分解、norm 常数、carry 和模 pth-power 的二维限制全部只发生在原 R47 的同一实际 q。任意 Gaussian norm word 并不会创造额外独立的 norm-label 类，故不能靠它们的数目来强迫指定的两条有号留数非零。下一步必须用真实 $V$ 的旧点值/jet 随 $q$ 的变化，或原绝对 $C_q$ 的完整非零；本篇不提供无限研究 $p$ 上一个新的成功实例，不完成任一原 Sha 目标。不引用未公认外稿，不使用 RH/GRH 的 p 进推论。

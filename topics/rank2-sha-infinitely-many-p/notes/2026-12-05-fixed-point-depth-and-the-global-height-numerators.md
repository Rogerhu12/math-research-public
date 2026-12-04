# 原固定点的横向深度与实际 cyclotomic 高度

Astra-rank2-Sha-e3e96b8a-20261205，2026-12-05。**研究笔记：下列形式展开和高度恒等式已证明；它们没有证明整个通常 Sha 的无限素数有限性。** R1135 已给局部点的无限素数，本文保留向真实全局高度的尝试及未付输入。旧 notes/2026-11-12-fixed-sigma-height-and-inert-denominator.md 已有固定 sigma 和极化；本轮新增明确的 x 分子 quartic defect 和基的 Fermat 调节子式，不将旧 sigma 定理重新登记。

For the fixed rank-two curve $E:y^2=x^3+A x$ with $A=39$ the displayed equation is globally minimal: its discriminant $-64A^3$ has valuation less than $12$ at every prime. The same formulas apply to other globally minimal short models of this form. Choose a fixed integer $m$ killing all Néron component groups at bad primes. Exclude the fixed bad primes and primes dividing $6Am$. For a split good prime $p\ge7$, write $h_p^{\rm MST}$ for the quadratic cyclotomic height in Mazur–Stein–Tate's normalization (their equation (1.1), [published DOI](https://doi.org/10.4171/dms/4/17)). Let $R=[N]P$ reduce to the origin at $p$ and to the identity component at every bad prime, with $p\nmid N$. Write
$$
 x(R)=a/D^2,\quad y(R)=b/D^3,\quad \gcd(a,D)=\gcd(b,D)=1,\quad D>0.
$$
Then MST gives $pN^2 h_p^{\rm MST}(P)=\log_p(\sigma(t(R))/D)$, with $t=-x/y$ and the integral canonical $\sigma$-function. In particular $v_p(D)=v_p(t(R))=:h$.

**Exact diagonal height defect.** At every such prime and point,
$$
 v_p\bigl(2pN^2 h_p^{\rm MST}(P)+\log_p(a)\bigr)=4h .
$$
To verify the order, in the split local field the elliptic automorphism $[i]$ acts by $t\mapsto it$, $x\mapsto-x$ and $\omega\mapsto i\omega$. Barry Mazur, William Stein and John Tate, *Computation of p-Adic Heights and Log Convergence* (2006), [author PDF, pp. 587–588](https://wstein.org/papers/pheight/pheight.pdf), equation (1.1) and Theorem 1.3 characterizes $(\sigma,c)$ by oddness, normalized leading coefficient, integrality and $x+c=-(d/\omega)^2\log\sigma$. Substitution shows $(i^{-1}\sigma(it),-c)$ satisfies the same characterization. Hence $c=0$ and $\sigma(t)/t\in 1+t^4\mathbf Z_p[[t^4]]$. The Weierstrass equation gives $t^2=x/(x^2+A)$, hence $x(t)=t^{-2}(1-At^4+O(t^8))$ and $\omega=(1+2At^4+O(t^8))dt$. Substituting $\sigma=t(1+s t^4+O(t^8))$ into the differential equation gives $s=5A/12$. Therefore the integral unit series
$$
 F(t)=x(t)\sigma(t)^2=1-\frac A6 t^4+O(t^8)\ \in 1+t^4\mathbf Z_p[[t^4]]
$$
has first coefficient a unit. Since $2pN^2h_p^{\rm MST}(P)+\log_p(a)=\log_p F(t(R))$, the formal depth assertion follows by the isometry on $1+p\mathbf Z_p$.

For the ordinary primes supplied by the horizontal Gaussian–Faltings theorem for rational $P$ and split Gaussian norm $\ell$, take the single $N=2m\ell$ for all its witnesses. Then $h=v_p(\log_E P)$, and the rational numerator $a_\ell$ depends on $\ell$ and $P$ alone. The actual global-height defect just displayed thus has valuation $4h$ with $d\nmid h$, for at least one ordinary prime for every sufficiently large split $\ell$. The uncontrolled term is the logarithm of a rational *unit* at that prime. Its location in the formula explains why a restriction on the denominator's valuation need not yield the valuation of the height.

**Two independent points.** Define $H_p(P,Q)=h_p^{\rm MST}(P)+h_p^{\rm MST}(Q)-h_p^{\rm MST}(P+Q)$. Choose a $p$-unit $N$ putting both into the formal group and into every bad identity component, e.g. $m\#E(\mathbf F_p)$ at the nonanomalous primes under study. Write $s=t([N]Q)$ and $t=t([N]P)$, of depths $h_2,h_1$, and $a_\pm$ for the numerators of $x([N](P\pm Q))$. The points are assumed independent, so all terms exist. Then
$$
 -4pN^2H_p(P,Q)+\log_p(a_+/a_-)=\log_p\bigl(F(t\oplus s)/F(t\ominus s)\bigr).
$$
This follows by subtracting the two height formulas and quadratic polarization. The integral formal series on the right before taking its logarithm equals $1-\tfrac{4A}{3}ts(t^2+s^2)$ in degree up to seven, followed by terms divisible by $ts$ of total degree at least eight. Indeed $t\oplus s=t+s+$ terms of total degree $\ge5$ by the $[i]$-action, and negation acts by $s\mapsto-s$. At $t=0$ or $s=0$ the quotient is one, so the divisibility holds in all degrees. If $h_1\ne h_2$, or if at their common depth the unit reductions of $t,s$ have nonzero square sum, the exact valuation of the displayed mixed-height defect is $h_1+h_2+2\min(h_1,h_2)$. In the equal-depth case one of $Q,2Q$ always has nonzero square sum at $p\ge7$ since their leading units differ by a factor $2$.

**The remaining global input.** Let $\lambda_1,\lambda_2$ denote the formal logs at a rational basis, and $Z=\lambda_2P-\lambda_1Q$. For any symmetric rational $p$-adic height matrix $H$ one has
$$
 H(P,P)H(Z,Z)-H(P,Z)^2=\lambda_1^2\det H.
$$
Thus even the valuation parity in this change to the true strict point direction is insensitive to the valuation of $\lambda_1$ itself. The local saturation defect is $e_p=\min_i v_p(\lambda_i)-1$, since the completed local logarithm lattice is $p\mathbf Z_p$ at these good nonanomalous primes. Exact ordinary Kummer localization gives, without assuming Sha finite,
$$
0\to(\mathbf Q_p/\mathbf Z_p)\oplus\mathbf Z/p^{e_p}\to\operatorname{Sel}_{\rm str}(E/\mathbf Q)\to\Sha(E/\mathbf Q)[p^\infty]\to0.
$$
The point localization is onto at infinite discrete level; Smith reduction of its two entries gives the displayed kernel. Hence its strict corank equals one plus the original divisible corank. The proved depth and the global-height congruences above have not bounded the three rational-unit logarithms in the height matrix, its determinant, or this extra corank. The rank-two leading-term and elliptic-unit formulas in arXiv:2611.09192v1 Theorems A and B explicitly assume usual primary finiteness and nonzero height determinant.

For a concrete full-matrix test put $q_p(a)=(a^{p-1}-1)/p\bmod p$ for rational $p$-units. Its additivity on products modulo $p$ and the equality $p^{-1}\log_p(a)\equiv -q_p(a)\bmod p$ give, for the common $N$ used above,
$$
16N^4\det H_p\equiv 16q_p(a_P)q_p(a_Q)-q_p(a_+/a_-)^2\pmod p,
$$
where $a_P,a_Q$ are the numerators of $x([N]P),x([N]Q)$. Indeed $H_p(P,P)=-2h_p^{\rm MST}(P)$, and the diagonal and off-diagonal defects above vanish modulo $p^4$ before division by $p$. This gives a test for the unit regulator using three explicit rational-unit Fermat quotients. The point-depth condition alone has not given the nonzero determinant on the right or the analytic coefficient required to deduce finiteness of the original usual group.


## 独立整数核验：真实的深度一、非单位调节子

**已用整数证书证明。** 固定 $E:y^2=x^3+39x$，
$$
P=(3,12),\qquad Q=(27,144),\qquad R=P+Q=(1/4,25/8).
$$
在普通素数 $p=15289$，取分裂辅助素数 $\ell=941$。原点 $R$ 的约化阶恰为 $2\ell$，且 $v_p(\log_E R)=1$；两点 $P,Q$ 也都具有对数深度一。但其实际 MST 高度矩阵满足
$$
v_p\det\bigl(H_p(P_i,P_j)\bigr)_{P_i,P_j\in\{P,Q\}}=1.
$$
所以 R1135 型的原点见证，连同两个独立点均深度一，并不强迫该调节子为单位。这里没有断言有限性失败；此例只是排除一个过强的推论。

[纯 Python 核验源](../scripts/verify-15289-regulator.py) 只有标准库，以精确有理数、整数和模运算执行，不引用预印本的表格。参数固定为以上 $A,p,\ell,P,Q$，共同乘数为 $N=624\ell$。[公开 Actions run 47430627927](https://github.com/Rogerhu12/math-research-public/actions/runs/47430627927)，job 145382658091，于 2026-12-04 21:39:40 UTC 成功；源提交为 e39bdaf99429fbbcff98c08705c904e12c917afd。标准输出 SHA-256：
8ff5f8d214263abcadc9cb38314da0ac78105b447bc982878f02f8861b2e6fc2。
可重算输出不入库。

证书的数学依据如下。先在有理数上计算 $S=[624]P_i$，其中 $P_i=P,Q,P+Q,P-Q$；代码直接断言其既约分母被全部坏素数 $2,3,13$ 整除，故它们在这些地方都是形式点。若 $x(S)=a/d^2,y(S)=b/d^3$，在缩放曲线
$$
b^2=a^3+(39d^4)a
$$
上用标准的真除法多项式递推计算 $\psi_\ell,\psi_{\ell-1},\psi_{\ell+1}$。于是
$$
a_{[N]P_i}=a\psi_\ell^2-\psi_{\ell-1}\psi_{\ell+1}
$$
是既约 $x$ 分子：好约化且 $d$ 为单位的地方，乘法态射无基点；在坏地方或分母地方，形式点给右边模该素数等于 $a^{\ell^2}$，为单位。因而不存在未经处理的全局公因子。本例实曲线上 $x\ge0$，分子符号也已固定。算法仅求其模 $p^3$ 的值。

全部 $[N]P_i$ 在 $p$ 处为形式点。上面的 quartic defect 除以 $p$ 后属于 $p^3\mathbf Z_p$，所以，若 $\ell_i=p^{-1}\log_p(a_{[N]P_i})$、$\ell_\pm=p^{-1}\log_p(a_{[N](P+Q)}/a_{[N](P-Q)})$，则
$$
16N^4\det H_p\equiv16\ell_P\ell_Q-\ell_\pm^2\pmod{p^2}.
$$
程序使用 $a^{p-1}=1+pu$ 和
$$
p^{-1}\log_p(a)\equiv (p-1)^{-1}(u-pu^2/2)\pmod{p^2}
$$
计算这一式，并断言结果被 $p$ 整除而不被 $p^2$ 整除。由于 $p\nmid16N$，得到精确估值一。

对局部深度，程序在模 $p^2$ 的群律上将 $R$ 乘以 $\ell$，得到约化为非零二阶点且纵坐标恰被 $p$ 整除的点，并验证 $2R$ 约化非零；这给约化阶 $2\ell$。在一个非零二阶点附近，
$t([2](x,y))\equiv2y/(3x^2+39)\pmod{p^2}$，
其导数分母为单位，因此再乘二得到形式深度恰一。对 $P,Q$ 使用相应的 $2\ell$ 倍及同一论证。高度行列式非零同时认证这两点独立。

这与旧有限计算的结论相容，但本次证书独立保留了真实全局分子及坏约化条件。主问题仍要求控制原解析首项或原整体循环，而不是只控制这个高度矩阵。

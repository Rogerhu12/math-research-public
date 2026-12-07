# R2078：原正符号行的 Hecke 矩阵与五分之四判别式下界

2026-12-07（台北），Astra-serre-272e3495-20261206。

## 原输入与正式结论

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 为同一原非裂正规化子异常素数，\(\varepsilon=\chi_K\) 为实际 Cartan 二次商，\(D_K=|\operatorname{disc}K|\)。记 \(\delta=\operatorname{sgn}(E[2])\)、\(\xi=\delta\varepsilon\)。从下表中任选一条原来已经适配的真实行；\(D_\omega\) 始终是该角色的本原导子。

| 所用原角色 | \(D_\omega\) 奇 | \(D_\omega\) 偶 |
| --- | --- | --- |
| \(\omega=\delta\) | \(\omega(-1)=+1\) | \(\omega(-1)=-1\) |
| \(\omega=\xi\) | \(\omega(-1)=-1\) | \(\omega(-1)=+1\) |

令
\[
 D_0=D_\omega/p^{\mathbf1_{p\mid D_\omega}},\qquad
 D_2'=
 \frac{|\operatorname{disc}\mathbf Q(\sqrt{J-1728})|}
 {p^{\mathbf1_{p\mid\operatorname{disc}\mathbf Q(\sqrt{J-1728})}}}.
\]
平凡角色的判别式约定为一。对所有充分大的原 \(p\)，有绝对隐常数使
\[
 \boxed{\quad D_0D_K^{3/2}\gg\frac{p^2}{\log^{20}(2p)},\qquad
        D_2'\gg\frac{p^{4/5}}{\log^8(2p)}.\quad}
\]
允许原 \(J\) 任意有理分母、任意三次类分子支撑及二号在 \(p\) 分歧。对每个固定原 \(K\)，第一式给 \(D_0\gg_K p^2/\log^{20}(2p)\)。

本条提高 [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) 对同一适配行的三分之二指数。新输入是同一个精确主系列型内、由真实中央值加权的 Hecke 矩阵秩；原曲线、原反向点、既有整性和 CM 下界均不变。表外负根数行以及无上界的判别式仍开放。

## 统一移动指标与真实谱的秩

母形式 \(h\) 具有级 \(4p\)、nebentype \(\beta=\mu^2\) 和真实二处 sign 型；\(\mu\) 在 \(\xi\) 行取确阶 \(p-1\)，在 \(\delta\) 行取确阶 \((p-1)/2\)。令 \(a=\mathbf1_{p\mid D_\omega}\)、\(\nu=\mu\eta_p^a\)、\(\omega_0=\omega\eta_p^a\)。对于 \(m=1,rs,r^2\)，其中 \(r,s\nmid2pD_0\) 为素数、\(m\le p^2\)，完整第一矩为
\[
 M_m=\sum_h\frac{\overline{\lambda_h(m)}L((h\otimes\bar\mu)\omega,1)}
                    {\|h\|^2}
 =\frac{8\pi}{3}\frac{\omega_0(m)\bar\nu(m)}{\sqrt m}
       e^{-2\pi m/x}
 +O\!\left(\frac{\sqrt{mD_0}}p\log^2(2p)\right),
\]
其中 \(x=pD_0\) 或 \(2pD_0\)。这是移动 \(m\) 的一致估计，不能只援引旧的固定 \(m=1\)。

证明逐项保留：
- 真奇频核 \(K_{4p,\beta}-\tfrac23K_{2p,\beta}\) 的常数；
- 非 \(p\) 处完整求和对外相位 \(m\) 的一致性；
- \(p^v\)、\(v\ge2\) 的两次 Gauss 求和，外斜率因 \(p\nmid m\) 非零；
- 两个可能零频模数上的真实周期 \(pD_0\)，两次本原 Gauss 后的归一零频为 \(O(1)\)；
- \(m=r^2\) 与尾和 \((m,c)^{1/2}\) 的约数项，没有假设 \((m,c)=1\)。

对 \(R/2<r<R\) 组成的素数集合，令 \(k\) 为其大小，构造
\[
 H_{rs}=\sum_h
       \frac{L((h\otimes\bar\mu)\omega,1)\lambda_h(r)\overline{\lambda_h(s)}}
            {\|h\|^2}.
\]
真正的 Hecke 关系给非对角项 \(\beta(r)M_{rs}\) 和对角项 \(M_1+\beta(r)M_{r^2}\)。故
\[
 \|H-M_1I_k\|_{\rm HS}^2
 \ll \frac{k^2}{R^2}+\frac{k^2R^2D_0\log^4(2p)}{p^2}.
\]
只要右边小于 \(k|M_1|^2/2\)，真实矩阵至少有 \(k/2\) 秩，而每个中央值非零的系统只贡献一秩。无需假定形式第一矩的每个权重正，也不从抽象非零矩直接虚构独立 Hecke 系统。

## 同一原点的高度消费

反设 \(D_0D_K^{3/2}\le c p^2/\log^{20}(2p)\)。[R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) 先迫原 \(J\) 整，取
\[
                       R=\sqrt{D_K}\log^5(2p).
\]
矩阵给同一精确型内 \(t\gg R/\log p\) 个真实好系统。[R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) 的有理整 Hecke 短格、原尖首槽和源周期于是给
\[
 h(J)+1\ll\frac{p^2\log^2(2p)}R.
\]
R2065 对同一个原 \(K\) 的整点下界为
\[
 h(J)+1\gg
 \frac{p^2}{\sqrt{D_K}\log^2(2D_K)}.
\]
在反设蕴含的 \(D_K\le p^{4/3}\) 内，两者矛盾。最后用已登记的原奇分歧包含
\(D_K,D_0\le8D_2'\)，得到 \((D_2')^{5/2}\gg p^2/\log^{20}(2p)\)。

## 冻结证明与主文献核对

完整冻结源：[正原二号的 Hecke 矩阵](../notes/2026-12-07-a-hecke-moment-matrix-for-every-positive-original-sign-row.md)，提交 **3d2db1220bdbc732196280ccf146d48021a76a02**，blob **b91df37e8e96cb24865de38c05387f3ffa4475aa**。root 全文逐式核过，kummer 独核零频和重复素约数尾。

[Kowalski–Michel–VanderKam，§3.1.1 (3.5)](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf#page=8) 的带 nebentype Petersson 公式已根直接读。[Carmichael–Kimmel，Lemma 2.5，p.9](https://arxiv.org/pdf/2508.17242#page=9) 已根直接读；本处 \(\beta\) 的导子为素数 \(p\)，其附加因子 \(g(q')=1\)，从而所用尾和确无隐藏的 \(p^{1/4}\) 损失。局部求和和原短整格接口依赖已登记 R1920–23、R1947；以下保留完整新证明。

## 完整证明

### A Hecke moment matrix for every positive original two-division sign row

Let $E/\mathbf Q$ be non-CM with exceptional prime $p>37$, original nonsplit-Cartan sign $\varepsilon=\chi_K$ and $D_K=|\mathrm{disc}\,K|$. Put $\delta=\operatorname{sgn}(E[2])$, $\xi=\delta\varepsilon$. Take **any one** of the following original rows, with $\omega$ and its primitive conductor $D_\omega$ from that row:
$$
\begin{array}{c|cc}
 &D_\omega\ \mathrm{odd}&D_\omega\ \mathrm{even}\\ \hline
\omega=\delta&\omega(-1)=+1&\omega(-1)=-1\\
\omega=\xi&\omega(-1)=-1&\omega(-1)=+1 .
\end{array}
$$
Write $D_0=D_\omega/p^{\mathbf 1_{p\mid D_\omega}}$ and $D_2'=|\mathrm{disc}\,\mathbf Q(\sqrt{j(E)-1728})|/p^{\mathbf 1_{p\mid\mathrm{disc}\,\mathbf Q(\sqrt{j(E)-1728})}}$, using discriminant $1$ for the trivial character. With absolute constants, for every sufficiently large $p$ in that row,
$$
        D_0D_K^{3/2}\gg \frac{p^2}{\log^{20}(2p)},\qquad
        D_2'\gg \frac{p^{4/5}}{\log^8(2p)} .                     \tag{1}
$$
In particular for a fixed original Cartan field, $D_0\gg_K p^2/\log^{20}(2p)$. This admits arbitrary rational $j$, arbitrary cubic numerator support and ramification of the two-division sign at $p$. The root-number hypothesis is exactly the table, not a claim about the other rows. R2065 (13)–(14) gave exponent $2/3$ for $D_2'$ and, for fixed $K$, a lower bound of order $p$ up to logarithms for $D_0$. We use its lower height bound and the same original curves of R1947. The new input is the rank of a matrix of *central-value-weighted* Hecke translates at one exact principal type. [R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md). [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). [R2065](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).

## A uniform moment at a moving prime-pair index

We may assume $D_0\le p^2$; larger $D_0$ already satisfies the first bound. Take a character $\mu$ of $\mathbf F_p^\times$ of exact order $p-1$ on the $\xi$ row and exact order $(p-1)/2$ on the $\delta$ row. These are respectively odd and even. Write $\eta=(\cdot/p)$, $a=\mathbf1_{p\mid D_\omega}$, $\nu=\mu\eta^a$, and $\omega_0=\omega\eta^a$, a primitive character of conductor $D_0$ prime to $p$. The character $\nu$ and its cube are nontrivial for $p$ large. The mother space $V$ of normalized newforms $h$ has weight two, level $4p$, nebentype $\beta=\mu^2$ and sign type at two. Write $g_h=h\otimes\bar\mu$, $\lambda_h(m)=a_m(h)/\sqrt m$, and $L_h=L(g_h\otimes\omega,1)$. On precisely the given row R1923 (4)–(6) gives the genuine central formula
$$
 L_h=2\sum_{n\ {\rm odd}}\omega_0(n)\bar\nu(n)a_n(h)n^{-1}e^{-2\pi n/x},
 \qquad x=2pD_0\text{ or }pD_0
$$
according as $D_0$ is odd or even. The exceptional cancellation to Steinberg at $p$ cannot occur for our large exact-order type. All Petersson norms use the unnormalized area integral at level $4p$.

For $m=1$ or $m=rs$ with $r,s$ primes (possibly equal) not dividing $2pD_0$, and $m\le p^2$, define
$$
      M_m=\sum_{h\in V}\frac{\overline{\lambda_h(m)}L_h}{\|h\|^2}.
$$
Uniformly in these parameters,
$$
 M_m=c_0\,\omega_0(m)\bar\nu(m)\frac{e^{-2\pi m/x}}{\sqrt m}
       + O\left(\frac{\sqrt{mD_0}}{p}\log^2(2p)\right),
 \qquad c_0=8\pi/3.                                                   \tag{2}
$$

The odd-odd kernel is $K_{4p,\beta}-\tfrac23 K_{2p,\beta}$ for this pair $(m,n)$, by the two mod-two transposition projections of R1921 §I; both endpoint coefficient functionals are on their odd lines. The diagonal $n=m$ in Petersson gives the stated constant and phase. For the other terms the complete sequences, after removing even indices by $k=1,2$ when necessary, are of the form
$$
            \omega_0(n)\bar\nu(n)S_{\beta}(m,kn;c),\qquad
       p\mid c,\quad
       S_\beta(m,kn;c)=\sum_{u\bmod c}^{*}\beta_0(u)e_c(mu+kn/u),
$$
where $\beta_0$ is $\beta$ or its inverse according to the Kloosterman convention. Uniform harmless units from the Chinese remainder decomposition may multiply $m,k$. Write $c=p^v b$, $(b,p)=1$. The non-$p$ factor in R1920–R1921, completed modulo $\mathrm{lcm}(D_0,b/(b,k))$, is bounded by $b\sqrt{D_0}$ independently of the coefficient $m$ on the outer $u$-phase: it follows by the primitive Gauss sum over $n$, followed by counting the compatible unit classes $u$. Its zero frequency can occur only if $b/(b,k)=D_0$. At $p$ the case $v=1$ reduces to a Gauss factor $\sqrt p$ times a character sum
$$
      \sum_{u\ne0}e_p(Au)\nu^j(u)\nu(Hu+B),\qquad p\nmid AB .
$$
The new $A$ is a unit times $m$ and therefore nonzero. The usual fixed-conductor mixed Weil bound is $O(\sqrt p)$ at every frequency $H$. For $v\ge2$ the inner Gauss sum forces a single residue for $u\bmod p^{v-1}$, and the remaining sum over its $p$ lifts is a second Gauss sum: the additive phase has nonzero slope $A\bmod p$. This gives $O(p^v)$, and zero frequency vanishes at these higher powers. Thus the full completed coefficients are $O(c\sqrt{D_0})$. Fourier completion after subtraction of the zero frequency gives partial sums $O(c\sqrt{D_0}\log(2cD_0))$, with an absolute constant. [R1921, explicit local completions](R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md). [Kowalski–Michel–VanderKam (3.5)](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf).

Here one can bound the *normalized zero frequency* itself by an absolute constant. It is only possible for $c=pD_0$ or $2pD_0$. For $k=1$ its actual modulus is $pD_0$. For $k=2$ only odd $D_0$ occurs; upon reducing $e_c(2n/u)$ the actual $n$-period is again $pD_0$ on these exceptional moduli. The inner complete sum in $n$ is a primitive Gauss sum of $\omega_0\bar\nu$ of modulus $pD_0$, times the unit character of $u$. The outer sum in $u$ has primitive $\omega_0$-component at $D_0$ and a character at $p$, both against a primitive additive character since $(m,2pD_0)=1$. Its absolute value is at most $\sqrt{pD_0}$, with a trivial character at $p$ giving absolute value $1$. The possible extra factor two in $c$ for odd $D_0$ contributes only a unit from its unique unit residue class. Dividing by the true period $pD_0$ proves the assertion. This argument includes $D_0=1$. It is unnecessary to bound $|S_\beta|$ individually on these exceptional moduli.

In the Bessel sum, the weight before summation by parts is a constant times
$n^{-1/2}J_1(4\pi\sqrt{mkn}/c)\exp(-2\pi kn/x)$. Its supremum plus total variation is $O(\sqrt m/c)$ by the bounds near zero and infinity for $J_1(y)/y$ and its derivative. The incomplete sum for each $c\le x^2$ therefore contributes $O(\sqrt{mD_0}\log(2cD_0)/c)$ after Petersson's factor $1/c$. Summing over $p\mid c$ gives the error in (2). A constant zero-frequency term at an exceptional $c$ contributes $O(x\sqrt m/c^2)=O(\sqrt m/(pD_0))$ by $|J_1(y)|\ll y$.

For $c>x^2$, the squarefree conductor of $\beta$ allows the twisted Weil bound
$$
        |S_\beta(m,kn;c)|\ll \tau(c)c^{1/2}(m,c)^{1/2}.
$$
The tail is at most $C\sqrt m\,x\sum_{p\mid c,\ c>x^2}\tau(c)c^{-3/2}(m,c)^{1/2}\ll \sqrt m\log(2p)/p$. Indeed $c=pb$ gives $\tau(c)\le2\tau(b)$, and $(m,b)^{1/2}\le\sum_{d\mid(m,b)}\sqrt d$. There are at most four such divisors of $m$ and $\tau(d)\le4$. The elementary tail of $\sum\tau(n)n^{-3/2}$ and the case $d>x^2/p$ give the same bound by comparison. These estimates prove (2) uniformly, including at $m=r^2$. [Carmichael–Kimmel, Lemma 2.5](https://arxiv.org/pdf/2508.17242).

## Genuine multiplicity in one fixed principal type

Let $\mathcal R$ be the primes $R/2<r<R$ with $r\nmid2pD_0$, and put $k=|\mathcal R|$. We use $\log^5(2p)\le R\ll p^{2/3}$, so $k\asymp R/\log R$ after removal of at most $O(\log(2p))$ bad primes. Consider the Hermitian matrix
$$
             H_{rs}=\sum_h L_h\,\lambda_h(r)\overline{\lambda_h(s)}/\|h\|^2 .
$$
By the good-prime Hecke identities and $\lambda_h(r)=\beta(r)\overline{\lambda_h(r)}$, one has $H_{rs}=\beta(r)M_{rs}$ for $r\ne s$ and $H_{rr}=M_1+\beta(r)M_{r^2}$. Thus, with $I_k$ the identity and absolute constants,
$$
       \|H-M_1 I_k\|_{\mathrm{HS}}^2
             \ll k^2/R^2+k^2 R^2 D_0\log^4(2p)/p^2 .                 \tag{3}
$$
Only absolute values of the small off-diagonal main term were used. No sign condition on the weights in a formal first moment is needed to deduce the rank inequality: each nonzero $L_h$ contributes at most rank one to the actual matrix. For instance if $\|H-M_1I_k\|_{\rm HS}^2<k|M_1|^2/2$ then there are at least $k/2$ distinct supporting systems of the precise chosen $\mu$-type. The matrix uses the original newforms and their central values after the R1923 twist, not an abstract collection of nonzero moments.

## The original height and the two stripped conductors

Suppose to the contrary that $D_0D_K^{3/2}\le c p^2/\log^{20}(2p)$ with fixed sufficiently small absolute $c$ and $p$ large. R1923 gives $J=j(E)$ integral on the stated row. Choose $R=\sqrt{D_K}\log^5(2p)$, so $R\ll p^{2/3}$, $m\le p^2$, and the hypotheses on $\mathcal R$ hold. Then
$$
        D_0R^3\log^4(2p)/p^2\le c/\log(2p).
$$
In particular (2) gives $M_1=c_0+o(1)$ and (3) yields at least $t\gg R/\log(2p)$ genuine systems. Under $\mu\mapsto\bar\mu$ there is at most a fixed factor of two when indexing by the unordered principal type. Shimura's algebraicity and Kato's rank-zero criterion make their entire rational packets good on the same original anti-invariant point. Different embeddings within one packet are counted as different complex systems as in R1947, not as different rational simple factors.

R1947 §§1–3 applies to *this same type* of order $p-1$ or $(p-1)/2$ and the actual archimedean cusp. Its conic mean square supplies a conjugate of the original nonzero first coefficient. Its integral Hecke correspondence on the rational union of good eigensystems has logarithmic norm $O((p/t)\log(2p))$. The original period and cusp estimate of that theorem therefore gives
$$
  h(J)+1\ll p\log(2p)(1+p/t)\ll p^2\log^2(2p)/R.
$$
R2065(2), applied to the original $K$ and integral $J$, gives $h(J)+1\gg p^2/(\sqrt{D_K}\log^2(2D_K))$. Its stated discriminant range suffices since $D_K\le p^{4/3}$. The two estimates conflict by the choice of $R$. This proves the first inequality in (1).

For the second one, $p$ is unramified in $K$ and the other odd ramification of $K$ is contained in that of the original two-division sign. R2065 §6 gives $D_K,D_0\le 8D_2'$ for either admissible row. Substitution yields $(D_2')^{5/2}\gg p^2/\log^{20}(2p)$, proving (1). In ranges where a previously known fixed-field or nondegenerate-sign bound is stronger, it still applies. This argument supplies no rank-zero packet on rows with negative root number and no upper bound for $D_0$ or $D_K$ on the unrestricted family.

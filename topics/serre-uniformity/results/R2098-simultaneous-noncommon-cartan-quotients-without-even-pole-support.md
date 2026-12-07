# R2098 — 同一原曲线的全部非同二号商与偶数极点的消去

## 1. 定理及准确的同时量词

固定非 CM $E/\mathbf Q$，$J=j(E)$。令 $k$ 为原二挠作用的符号域，$\delta$ 为其角色；平凡时置 $k=\mathbf Q,D=1$，否则 $D=|\operatorname{disc}k|$。置
$$
 U=\prod_{\substack{q\ge5\\v_qJ>0,\ 3\nmid v_qJ}}q,\qquad H=3DU .
$$
对原异常素数 $\ell>37$，只取同一曲线的真实非分裂 Cartan 商 $K_\ell$ 及最高实际整正规化子层 $\ell^{b_\ell}$。任取一批这些商，令 $T$ 是它们与 $k$ 的合成域。对 $s\in\operatorname{Gal}(T/k)$ 定义
$$P_s=\prod_{\varepsilon_\ell(s)=-1}\ell^{b_\ell}.$$
则对每个 $\epsilon>0$，
$$                       P_s^2\ll_\epsilon H^{1+\epsilon}. \tag{1}$$
常数不依赖曲线、所取商数目或最高层深度；由于二次 $L(1,\delta)$ 的 Siegel 下界，允许其无效。对有限子积的论证一致。

以下是 (1) 的直接同时消费者：

| 原二挠号与真实字符关系 | 最高层积的必要界 |
|---|---|
| $k$ 实或平凡，即本非 CM 输入 $J>1728$ | $P_{\rm all}^2\ll_\epsilon H^{1+\epsilon}$ |
| $k$ 虚，且其它商的字符能在固定 $k$ 的元素上同时取负 | $P_{\ne k}^2\ll_\epsilon H^{1+\epsilon}$ |
| $k$ 虚，任意其它商关系 | $P_{\ne k}^2\ll_\epsilon H^{2+\epsilon}$ |

第二行可直接用 (1) 检验；充分条件为 $k$ 不含于其它商的合成域。第三行是对数平均的结果，不是假设所有二次字符独立或可同时为负。每个非同商在 $\operatorname{Gal}(T/k)$ 上为非平角色，恰在半数元素上为负。

$DU$ 不含任何偶数赋值极点。平方分母下，$D$ 的大于三奇根基只由 $J-1728$ 的正奇赋值素数构成；于是以上全商界完全不支付任何分母素数。本条不限制这些正支撑的大小，故没有给绝对 $p$ 界。

### 1.1 与实际首二进脱层的全商合并

若 $k$ 虚且本身出现为原异常商，[R2095](R2095-an-effective-linear-conductor-bound-at-the-first-dyadic-exit.md) 的同一实际首脱层给 $e\in\{1,2,3\}$，并有
$$
 P_k^2\ll DU V_e\log^5(3DUV_e),\qquad
 V_e=\prod_{\substack{q\ge5\\v_qJ<0,\ v_2(-v_qJ)=e}}q .
$$
与第三行相乘，得到全部真实最高层积的统一必要式
$$                P_{\rm all}^2
 \ll_\epsilon H^{3+\epsilon}V_e\log^5(HV_e). \tag{2}$$
若非同商还能同时取负，则 $H$ 的指数可降为 $2+\epsilon$。若共同商根本不出现，就直接用表中 $P_{\ne k}=P_{\rm all}$ 的界。需要不指定实际层的表达时可将 $V_e$ 放大为 $V_{(16)}$。R2095 的单独同商界仍有效；合入本条之后的常数不宣称有效。

## 2. 完整证明来源及根核查

下附证明固定自提交 1f7e15b50f9eb4fbaa0ab9f7a8eafb891e767ca3，
blob e0f081aa1af911265c9f4c58e632d8a43519dc75，
[原 note](../notes/2026-12-07-simultaneous-noncommon-cartan-quotients-from-the-two-division-permutation-and-the-gaussian-sign.md)，root 已全文核读。

二次 $k$ 时用原二挠标准二维表示 $\tau$ 和 Gaussian 号 $\iota$，构造真实四维
$$W=1\oplus\delta\oplus(\iota\tau),\qquad W\delta\simeq W.$$
所有二次扭 $W\psi$ 的奇处实际导子指数均至多二：换位惯性本有正负各二，唯一温和二次扭仅交换它们；三循环仅见于正 $U$，所有二号在此未歧。二、三处各单个表示来自有界次数的域。因此 $Q(W\psi)\ll H^2$ 一致，不把整个多二次合成域的次数误塞进单个解析导子。

在固定 $k$ 的符号类上作精确字符平均，仅 $1,\delta$ 两个相同留数留下，权重都正。二次留数的次幂下界、被删 Euler 因子的次幂损失和 $|\operatorname{Gal}(T/\mathbf Q)|=H^{o(1)}$ 同时支付；函数方程的平均误差不另乘群阶。若 $k$ 平凡，用 $1\oplus\iota\theta$ 的二次 Dirichlet 乘积即可。此时唯一留数可以是复数，论证取其**绝对值**再以三角不等式压过误差，并不要求它为正实数。

### 2.1 每个原极点都有全部最高层的平方同余

对每个真实 Tate 极点 $q$ 及每个原最高层 $\ell^{b_\ell}$，原 Tate 模保留一条本原直线。整数非分裂 Cartan 中保此线的元素必须为标量：若本原向量为 $v$、非分裂代数生成元为 $\omega$，则 $v,\omega v$ 经模 $\ell$ 约化成基，故已是整层的基。于是原一次 Frobenius 在 Cartan 内给 $q\equiv1\bmod\ell^{b_\ell}$，在外给 $q\equiv-1\bmod\ell^{b_\ell}$。二扭标量不影响该结论。故
$$
 P_{\rm all}\mid q^2-1,\qquad
 \sum_{\substack{q\le X\\q\ {\rm 极点}}}\frac1q
 \ll 2^{\omega(P_{\rm all})}
 \left(P_{\rm all}^{-1/2}+
       \frac{\log(2X)}{P_{\rm all}}\right). \tag{3}$$
第一个项用 $q^2-1\ge P_{\rm all}$，第二个项只计有限个平方根同余类中的调和和；不依赖极点个数或素数分布。这个真幂省足够承受前面的 Siegel 次幂损失。

### 2.2 同一合数承载的各实际素外迹

主项迫出一个 $m\ll H^{1+\epsilon/4}$，其在 $T$ 上的 Frobenius 符号为指定 $s$，系数非零且所有素因子都不是极点。每个被 $s$ 取负的原 $\ell$ 必在某个奇指数素因子 $q\mid m$ 上取负。$W$ 的奇 Euler 系数在二挠换位或 Gaussian 负的恒等作用时恒零；其余情形的同一真好纤维迹为奇数，或为 $2\bmod4$，所以非零。该素数也不是任何原异常素数本身，否则原超奇异素域迹为零。将选中同一个 $q$ 的最高层相乘后用 Hasse，得到
$$                           P_s\le2^{\omega(m)}\sqrt m.$$
这里没有为不同异常素数分别选互不相容的 Frobenius，也没有假设一个大异常素数必须伴随第二个。次幂因子吸收后即 (1)。

## 3. 去重与继续范围

R1325 的不同单商已有更强或更精细尺度；本条新增的是**同一原曲线的任意相容符号组和全部非同商积**，包括实二号时 $k(i)$ 内的 Gaussian 号与实镜像号。R1837 支付所有极点，R2045 的三挠比较支付非三倍极点；此处所有偶极点都不入 $DU$。R2065 已全排平凡二号与 $\mathbf Q(i)$ 二号的充分大原素数，不将统一表达中的这两个旧支再次计算新增排除。变化大的 $D,U,V_e$ 仍是原任务的剩余输入。

## 4. 完整证明

### Simultaneous noncommon Cartan quotients from the two-division permutation and the Gaussian sign

Let $E/\mathbf Q$ be non-CM, with rational $J=j(E)$. For each exceptional prime $\ell>37$ let $\varepsilon_\ell$ denote the original nonsplit Cartan quotient and $\ell^{b_\ell}$ its highest actual integral normalizer level. As usual the set is finite by the open image theorem. Let $\delta$ be the sign of the action on the three nonzero two-division points and $k$ its field, with $k=\mathbf Q$ if $\delta=1$. Write $D=|\operatorname{disc} k|$, $D=1$ in the trivial case, and
$$
 U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q,\qquad H=3DU .
$$
Let $T$ be the compositum of $k$ and any collection of actual quadratic Cartan fields $K_\ell$. For $s\in\operatorname{Gal}(T/k)$ put $P_s=\prod_{\varepsilon_\ell(s)=-1}\ell^{b_\ell}$, restricting the product to the collection under consideration. For every $\eta>0$,
$$
                   P_s^2\ll_\eta (3DU)^{1+\eta}.                     \tag{1}
$$
No even-valuation pole of $J$ occurs in $DU$. All signs and the product in (1) concern one and the same curve. The constant for quadratic $k$ is allowed to be ineffective by Siegel's theorem.

In particular let $P_{\ne k}$ be the product over all quotients $K_\ell\ne k$. When $k$ is real or trivial the complex conjugation fixes $k$ and is negative on every $K_\ell$, giving
$$                  P_{\rm all}^2\ll_\eta (3DU)^{1+\eta}.
                                                                    \tag{2} $$
When $k$ is imaginary, (2) still holds for $P_{\ne k}$ if $k$ is not contained in the compositum of the other quotient fields. Indeed prescribe complex conjugation on that compositum and the identity on $k$. If $k$ is contained in their compositum, averaging (1) over $\operatorname{Gal}(T/k)$ gives
$$                        P_{\ne k}^2\ll_\eta (3DU)^{2+\eta}.       \tag{3} $$
Each individual quotient different from $k$ is nontrivial on this group and hence negative on half the elements. One may use (1) itself whenever the given character relations permit a better simultaneous choice.

#### The four-dimensional detector

First suppose $k$ is quadratic. The genuine two-division Galois group is $S_3$, by transitivity of the action on three points. Denote its standard representation by $\tau$, and the Gaussian quadratic Dirichlet character by $\iota=\chi_{-4}$. Use the genuine representation
$$                         W=1\oplus\delta\oplus(\iota\tau).
$$
Since $\delta\tau\simeq\tau$, we have $W\delta\simeq W$. For every quadratic character $\psi$ of $\operatorname{Gal}(T/\mathbf Q)$ the conductor is
$$                               Q(W\psi)\ll H^2 .                  \tag{4}$$
Here is the local computation. At $q\ge5$ the two-division inertia is trivial, a transposition, or a three-cycle. A transposition occurs only at $q\mid D$, and every odd prime of ramification of an original Cartan quotient divides $3D$ by [R1318 §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Thus $\psi$ can ramify at such $q$ only when $\delta$ does. On the tame inertia at a transposition the four eigenvalues are two of each sign. A ramified twist multiplies them by the same sign, and their invariant dimension stays two. If the quadratic twist is ramified there it arises from the unique tame quadratic inertia quotient, with no extra independent local inertia. Three-cycle inertia is possible only in $U$, and all the quadratic characters are then unramified. The nontrivial pair from $\tau$ alone has codimension two in the invariant-space calculation. At $2,3$ the individual representation $W\psi$ factors through $\mathbf Q(E[2],i)$ times a single quadratic extension, of bounded degree; the different bound gives effective bounded exponents. This proves (4), including all prime divisors of the exceptional levels.

Away from $6DU$ the Euler factor for $W$ has no odd coefficients at a transposition: its eigenvalues are $1,-1,1,-1$ in either Gaussian sign. At a prime splitting completely in the two-division field with $\iota(q)=-1$ the eigenvalues are also $1,1,-1,-1$. Consequently an odd prime-power coefficient can be nonzero only if the two-division Frobenius is a three-cycle, or if it fixes all of $E[2]$ and $q\equiv1\bmod4$. At a potentially good prime choose a totally ramified good extension preserving the original Frobenius lift, as in [R2040 §3](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). In the first case the good trace over $\mathbf F_q$ is odd. In the second, all four two-division points are rational over $\mathbf F_q$, hence $4\mid(q+1-a_q)$ and $a_q\equiv2\bmod4$. In either case $a_q\ne0$. For $q>3$ such a prime therefore differs from every exceptional prime of $E$, since the latter have supersingular reduction with zero good trace over their prime residue field.

#### Removing poles with an absolute congruence

Put $P=P_{\rm all}$ for this curve. Every prime $q$ of potentially multiplicative reduction satisfies
$$                               P\mid q^2-1.                      \tag{5} $$
Indeed $q\ne\ell$ for each exceptional $\ell$. Up to quadratic twist the Tate module at $\ell$ has a Galois-stable primitive cyclotomic line at each level. A Cartan element on the free rank-one unramified quadratic algebra over $\mathbf Z/\ell^{b_\ell}$ preserving such a line must be scalar: if $v$ spans the line and $\omega$ reduces to a generator of $\mathbf F_{\ell^2}/\mathbf F_\ell$, then $v,\omega v$ are a basis by reduction. Thus if Frobenius is inside the Cartan its two Tate eigenvalues $\pm1,\pm q$ (with common sign) agree modulo $\ell^{b_\ell}$, giving $q\equiv1\bmod\ell^{b_\ell}$. If outside, its integral trace is zero modulo this power, so $q\equiv-1\bmod\ell^{b_\ell}$. The argument allows a ramified quadratic twist and uses no assumption on the Tate extension parameter. Multiplying the prime-power congruences proves (5).

For every $X\ge2$, (5) gives the uniform bound
$$
 \sum_{\substack{q\le X\\ q\ {\rm pole}}}\frac1q
 \ll 2^{\omega(P)}
           \left(P^{-1/2}+\frac{\log(2X)}P\right),\qquad P>1.     \tag{6}
$$
Indeed $q\ge\sqrt{P+1}$ and there are at most $2^{\omega(P)}$ root classes of $x^2=1\bmod P$, since all primes dividing $P$ are odd. For each class bound its first possible term by $P^{-1/2}$; the positive reciprocals after the first are bounded by the harmonic sum in step $P$. This removes every potentially multiplicative prime at once. It permits a subpower lower bound for the residue.

#### Fourier projection and the common integer

Use all characters of $G=\operatorname{Gal}(T/\mathbf Q)$, including $\delta$. Its order is $\ll_\nu H^\nu$ for every $\nu>0$ by the ramification support and the bound for the number of fundamental discriminants on that support. For $s$ as in the statement, average $L^{(6DU)}(z,W\psi)$ with weights $\psi(s)/|G|$. Only $\psi=1,\delta$ have a pole at one. Their residues agree because $W\delta\simeq W$; both weights are positive. In the remaining factors the twisted standard representation is an irreducible monomial two-dimensional Artin representation. If $k$ happens to be $\mathbf Q(i)$, the identity $\iota\tau\simeq\tau$ causes no further one-dimensional constituent or pole.

The full pole residue of $W$ is $L(1,\delta)L(1,\iota\tau)\gg_\nu H^{-\nu}$. For the first factor this is Siegel's bound. For the second, use the normal field $\mathbf Q(E[2],i)$ of uniformly bounded degree with discriminant $\ll (3DU)^C$. All its irreducible Artin factors are entire except the trivial summand (they are linear or twists of the monomial standard representation). The residue bound from the fixed-degree Brauer–Siegel theorem in [R1325 §2](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md), and individual $|L(1,\chi)|\ll_\nu H^\nu$, give the asserted lower bound for this real factor. Alternatively its multiplicity two permits a direct effective Stark bound. The deleted factors at one cost at most $H^\nu$ for any fixed $\nu>0$.

For clarity, if $k$ is trivial the transitive two-division field is cyclic cubic. One can replace $W$ by $1\oplus\iota\theta$, where $\theta$ is either faithful cubic character of that field. When the Frobenius fixes all two-torsion and $\iota(q)=-1$, the Euler factor again has only even coefficients. Every other nonidentity two-division action is a three-cycle. The pole is simple only at $\psi=1$, all other factors are Dirichlet functions, and the order-six character has nonzero $L(1)$ with the same subpower bound. At odd $q\ge5$ its tame conductor divides $U$ and the Cartan signs are unramified. Thus (4) and all subsequent estimates remain valid.

Take $X=C_\eta H^{1+\eta/4}$ and a fixed smooth nonnegative nonzero $w$ supported in $(1/2,1)$. The functional equation of each full $L(z,W\psi)$ on the line $\Re z=-1/(100\log H)$ gives $O(H\log^4(3H)(1+|\Im z|)^8)$ by (4). Deleting the Euler factors in $6DU$ costs $\exp(O(\log H/\log\log(3H)))\ll_\nu H^\nu$ on this line, uniformly in $\psi$. Mellin inversion and the positive residue therefore give, on taking $\nu$ sufficiently small in terms of $\eta$,
$$
 \left|\sum_{\substack{m\ge1,\ (m,6DU)=1\\\mathrm{Frob}_T(m)=s}}
                       a_W(m)w(m/X)\right|\gg_\nu X H^{-\nu}
$$
for all sufficiently large $H$. This expression comes from exact character orthogonality on integers prime to the deleted support. The average over the twists introduces no factor $|G|$ into the error. The choice of $\nu$ absorbs the group order and all residue losses by initially applying their bounds with correspondingly smaller exponents.

If $P\le H^{1/3}$, (1) is immediate. Otherwise (6), $2^{\omega(P)}\ll P^{1/8}$, and $|a_W(m)|\le d_4(m)$ show that all terms with at least one pole among their prime divisors have total absolute contribution
$$
   \ll X\log^3(2X)\sum_{\substack{q\le X\\q\ {\rm pole}}}q^{-1}
   \ll XH^{-1/9}
$$
for large $H$ (enlarge the constant for bounded $H$). Here $d_4(qm)\le4d_4(m)$, and the exponent $1/9$ is smaller than $(1/2-1/8)/3$. Thus there is one $m\le X$ in the prescribed class with $a_W(m)\ne0$ and with no pole prime divisor. Every $\ell$ counted in $P_s$ has an odd-exponent prime divisor $q$ of $m$ with $\varepsilon_\ell(q)=-1$. The odd Euler coefficient there is nonzero, so the same nonzero genuine $\mathbf F_q$ trace from the first section is divisible by $\ell^{b_\ell}$. If several original levels select the same $q$, their powers are coprime and may be multiplied. Hasse now gives
$$                    P_s\le2^{\omega(m)}\sqrt m .
$$
Absorbing the subpower factor proves (1), with a harmless rechoice of the initial $\eta$ if necessary. For bounded $H$ the uniform coarse polynomial bound for all $K_\ell\ne k$ in [the first-escaping-level note](../notes/2026-12-07-a-fourth-power-obstruction-on-even-nonquartic-poles-in-the-common-cartan-field.md) handles the finite small range without controlling $P_k$.

For comparison, [R1325](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) supplies a stronger exponent for one distinct field. Formula (2) covers all distinct fields simultaneously for real $k$, including the two imaginary fields inside $k(i)$, and all rational denominators. [R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) pays all poles; [R2045](R2045-all-original-cartan-depths-and-the-simultaneous-tate-prime-sieve.md) is restricted to the full projective three-image and pays non-cubic pole valuations. Even pole valuations contribute to neither $D$ nor $U$ here. Under a square reduced denominator and real $k$ (equivalently $J>1728$ in the nontrivial-sign case), the odd parts of $D$ away from $3$ come only from positive odd valuations of $J-1728$. Both these numerator supports can still grow.
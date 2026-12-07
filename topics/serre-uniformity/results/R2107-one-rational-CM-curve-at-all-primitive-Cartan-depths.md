# R2107 — 本原短式全部真实 Cartan 层的同一有理 CM 比较

2026-12-07，Astra-serre-272e3495-20261206。**这是完整证明的本原短式母定理及其原方程应用；全题仍未完成。**

## 1. 主定理与新覆盖的量词

设 $E:y^2=X^3+AX+B$ 为非奇异、非 CM 的有理椭圆曲线，$A,B$ 是互素整数。每个实际异常素数 $p>37$ 的 $n_p$ 是原整表示落入非裂 Cartan 正规化子的最大真实深度；$P=\prod p^{n_p}$。若 $P>1$，则存在**与 $p$ 及深度无关**的同一条有理 CM 曲线 $C_E$，使
$$E[P]\simeq C_E[P]\quad(G_{\mathbf Q}\text{-模}).$$
实际 Cartan 域对全部 $p$ 相同，只能是 $I=\mathbf Q(i)$ 或 $M=\mathbf Q(\sqrt{-3})$；其二处完整判据已在 [R2104](R2104-the-actual-cartan-field-and-either-coefficient-on-primitive-short-equations.md) 付清。$C_E$ 属于有限表
$$
y^2=X^3-dX\ (I),\qquad y^2=X^3+d\ (M),\qquad
d=\pm2^b3^c,\quad0\le b,c<w_K,\quad(w_I,w_M)=(4,6).
$$
表内两个小普通素的精确迹唯一决定一个有理同源类；不从有限迹声称 $E$ 本身与 CM 曲线同源。

对任意真正乘法极点 $q\ge5$，若 $q$ 在这个同一 $K$ 裂，则 CM Frobenius 的一个固定代数整数 $\pi_q$ 满足
$$
\pi_q\equiv s_q\pmod{P\mathcal O_K},\qquad
s_q=\left(\frac{6B}{q}\right),\qquad
P^2\mid q+1-s_q a_q(C_E).
$$
单个全局 Hecke 特征因此控制全部 $p^{n_p}$，不在各个素数重新选择扭曲或单位。

在 $A=9x^2$ 的两个 Eisenstein 行，进一步有以下整乘积平方同余：

|原常数项|全部 $P^2$ 上的必要同余|
|---|---|
|$B$ 奇|$x^3\equiv0$，$B\equiv1$ 或 $-1$|
|$B=2v$，$v$ 奇；此时 $x$ 奇|$3x^3\equiv1$ 或 $-1$，$v\equiv1$ 或 $-1$|

每个符号是模整个 $P^2$ 的普通整数符号。这两行与原 Lehmer 对的本原素结合，完整排除：

1. $x=\pm5r^h$，$r$ 为任意素数、$h\ge0$，$B$ 为**任意与 $3x$ 互素的整数**。奇行、twice-odd 行、$4\parallel B$ 与 $8\mid B$ 都已分别处理，故所有 $p>37$ 满。若 $r=2,h>0$，互素条件自动只允许奇 $B$。
2. 奇 $B$ 行中，$x$ 的所有大于 $37$ 的素因子处在任意同一 $[X,2X-2]$、$X>37$ 内，指数任意；也含没有或只有一个此类素因子的情况。
3. 固定任意正整数 $b$ 素于 $6$，且每个 $\ell>37,\ell\equiv2\pmod3$ 都有 $\ell^2\nmid b^2-1$。则对**全部** $(x,b)=1$ 的 $x\ne0$，$B=\pm b$ 行全 $p>37$ 满；$B=\pm2b$ 时另需 $x$ 奇。这样的充分常数集合在素于 $6$ 的整数中有自然密度
$$
\prod_{\ell>37,\ \ell\equiv2(3)}(1-2/\ell^2)>0.9906.
$$

任意 twice-odd 行的潜在异常素数都必须使同一固定非 CM 曲线
$$E_0:y^2=X^3+9X+6,\qquad j(E_0)=1296$$
超奇异；这一必要素数集上密度为零，并非绝对有限界。删除任一 $r^{v_r(x)}$ 后的显式全 $P$ 界亦在下文给出。Gaussian 的特殊坐标 $A=3x^2,8\mid B$ 早由 R2101/Bennett–Chen 全排，本稿保留其条件计算作比较校验，不作为新增覆盖。

## 2. 独立核验及证据

完整冻结源为 [同一 CM 全层母稿](../notes/2026-12-07-one-rational-cm-curve-at-every-exceptional-depth-of-a-primitive-short-equation.md)，commit 30a23c1972a9c7c35baf1f410a5d1b94f6331410，blob 75d7f41d82f50b7ef1b1f7acaaf9e1fe589ebbc4。root 已阅读全文，并直接重读 [R1737 §2](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md) 的局部整格、惯性选轴和最高层论证；该局部论证不需要全局整 $J$。所有 $p$ 处的好超奇异表示先由同一 $T^2+p$ 晶体和过滤线的域乘法传递得到有理同构，再由局部残表示绝对不可约得到整格同伦。有限惯性与真 Tate 的秩一/秩二矛盾随后使全局高层比特征处处未歧，类数一消去它。

root 独立执行的固定整数证书如下；这里没有枚举候选异常素数。

|证书|精确输出|
|---|---|
|$I$ 的 $32$ 个带号 $2/3$ 四次扭参数，在 $5,13$ 的共同核|先余 $8$，后余 $(0,0,0),(1,2,0)$；比值 $1,-4$|
|$M$ 的 $72$ 个带号 $2/3$ 六次扭参数，在 $7,13$ 的共同核|先余 $12$，后余 $(0,0,0),(1,0,3)$；比值 $1,-27$|
|$E_0$ 在 $5,7,47$ 的点数|$8,11,54$，迹 $-2,-3,-6$|
|唯一理论剩余 $47$ 的 Hasse 系数|四项 $3,9,16,13$，和为 $41\bmod47$|
|充分常数集的下界|$1-2/41^2-1/123=0.9906801507\ldots$|

两个普通锚点的 Frobenius 判别式分别为 $-16,-19$，证明 $E_0$ 非 CM；$47$ 是由 $374=2\cdot11\cdot17$、$376=8\cdot47$ 唯一强制得到，随后一次固定 Hasse 计算将它排除。源中先出现的 $r\not\equiv\pm1\pmod{47}$ 中间应用，被最后的全 $r$ 定理完整加强。

## 3. 完整证明

下文逐段保留已核冻结源的论证，只调整相对链接和标题层次。

### A single rational CM curve at every exceptional Cartan depth of a primitive short equation

Let $E:y^2=x^3+Ax+B$ be nonsingular and non-CM, with relatively prime integers $A,B$. For each exceptional prime $p>37$, let $n_p$ be the largest depth at which the true integral image is in a nonsplit Cartan normalizer, up to an integral change of basis. Put $P=\prod p^{n_p}$. If the set is nonempty, there is a single rational CM elliptic curve $C_E$, determined up to rational isogeny within the finite lists below, for which
$$
                   E[P]\simeq C_E[P]\quad\text{over }\mathbf Q.       \tag{1}
$$
The CM field $K$ is the actual Cartan field of every one of these primes. The only choices are the Gaussian and Eisenstein fields. Two specified ordinary split primes distinguish the possible rational CM isogeny classes for each $K$. This compares finite Galois modules of the two curves.

There are three coordinate congruences at the square of the entire depth product:
* For $A=9x^2$ and $B$ odd, $P^2$ divides one of $12x^3,12x^3+1,12x^3-1$.
* For $A=9x^2$ and $2\parallel B$, the same statement holds with $3x^3$ in place of $12x^3$.
* For $A=3x^2$, $8\mid B$, the ordered pair $(x^3,B/2)$ modulo $P^2$ is either $(\pm1,0)$ or $(0,\pm1)$. The congruence also holds for $x=\pm1$.

No restriction on the radical of the other coefficient, the denominator of $J$, or the number of exceptional primes is used. The exceptional set is finite by the open image theorem, and all the assertions about $P$ of size one are vacuous. The layer in (1) is the actual integral normalizer depth, including the first layer.

For the coordinate specialization $A=3x^2$, $8\mid B$, put $v=B/2$. Primitivity makes $v,x$ coprime, $v$ is a multiple of four, and $3\nmid v$. Its reduced $j$ denominator is exactly $x^6+v^2$, which is prime to six. Every prime exponent in this denominator is divisible by each exceptional $p$ by the original Tate condition. Consequently $x^6+v^2=Z^p$, impossible for $vx\ne0$ by Bennett–Chen, Theorem 1. Thus R2101 already excludes both Gaussian coordinate rows. Their conditional calculations below record the CM character and give no further exclusions. The single-curve comparison (1) still concerns all primitive Gaussian equations, including other $A$. [Bennett–Chen, Algebra & Number Theory 6 (2012), Theorem 1](https://msp.org/ant/2012/6-4/ant-v6-n4-p04-p.pdf)

#### The true residual comparison

The [primitive short-equation dyadic table](../notes/2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) proves that the same $K$ is fixed by $A,B$, independently of $p$. For odd $B$ it is $M=\mathbf Q(\sqrt{-3})$. For $2\parallel B$ the only remaining rows are $A\equiv1\pmod8$ with $K=M$, and $A\equiv5\pmod8$, $A^3+27(B/2)^2\equiv24\pmod{32}$ with $K=I=\mathbf Q(i)$. The row $4\parallel B$ is empty and $8\mid B$ gives $K=I$. The local geometric inertia at two in the two Eisenstein rows has order $3$ or $6$; in the odd row this uses $v_2(\Delta)=4$, and in the $2\parallel B$ Eisenstein row it uses $v_2(J)=4$. Both are the projective $C_3$ row of the dyadic table. The fields $M,I$ have class number one.

At $q\ge5$ a bad prime of the given short equation divides neither coefficient. The criterion $v_q(c_4)=0<v_q(\Delta)$ therefore gives genuine multiplicative reduction. Every such prime is a pole; the given equation is minimal at that prime. At $p$ the curve is actually good, since the Tate denominator theorem excludes $p$ as a pole. The reduction at $p$ is supersingular. At two and three there are no poles, so inertia there is finite on prime-to-residue-characteristic Tate modules.

Use the actual orientation in [R21, Theorem B](R21-twelfth-power-signature-and-cm-twists.md). With $C_0:y^2=x^3+1$ for $M$ and $C_0:y^2=x^3-x$ for $I$, choose the $K$-CM character $\psi$ such that the ratio $\nu=\lambda/\psi$ of the true characters satisfies $\nu^{12}=1$, $\nu^c=\nu^{-1}$. It is unramified at each $q\ge5$: the two good supersingular curves at $p$ have the same chosen fundamental inertia character since the two choices differ by a character of order $p+1>12$. At a bad $q\ne p$, the splitting twist of the genuine Tate curve is unramified and the mod-$p$ Tate transvection is trivial in the normalizer.

For $I$ the odd numerator support of [R1332, §1](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) is empty: a positive $v_q(J)$ for $q\ge5$ arises only at $q\mid A$ and equals $3v_q(A)$. R1332 therefore gives $\nu^4=1$ even for $p\equiv11\pmod{12}$. This is exactly its established conductor-nine comparison at five. For $M$, $\nu^6$ is unramified at two by the inertia orders just established. At three the original curve has potentially good reduction. The inertia order divides $12$ (the geometric supersingular automorphism group in characteristic three has order $12$, and the ordinary group has order two). Because $M/\mathbf Q$ ramifies at three, the subgroup of actual inertia over $M$ has index two in that inertia image, since the Cartan sign factors through it and is ramified. Its order divides six. The reference curve has an inertia character in $\mu_6$ at every place away from $p$, by its CM character of type $(1,0)$, so $\nu^6$ is unramified everywhere. Class number one gives $\nu^6=1$.

Write $w=4$ for $I$ and $6$ for $M$. Lift $\nu$ to the corresponding geometric $\mu_w$. It extends as a $\mu_w$-valued 1-cocycle of $G_{\mathbf Q}$ by setting its value on a fixed complex conjugation to one: conjugation acts by inversion both on $\nu$ and on $\mu_w$. Kummer theory and the quartic or sextic twist action give the required rational twist $C_d$ of $C_0$; replacing $d$ by its inverse if required fixes the conventional action. Over $K$ the characters agree. They induce the absolutely irreducible rational two-dimensional residual representation over $\mathbf F_p$; equivalently the semilinear actions of complex conjugation are conjugate by finite-field Hilbert 90 as in R21 §7. At $q\ge5$, including $p$, the cocycle is trivial on inertia. Since $K/\mathbf Q$ is unramified there and $q\nmid w$, this implies $w\mid v_q(d)$. Thus a representative is $\pm2^b3^c$ with $0\le b,c<w$. Here $C_d$ means $y^2=x^3-dx$ for $I$ and $y^2=x^3+d$ for $M$.

#### Two ordinary traces determine one member of the list

In the Gaussian case take $q=5,13$; in the Eisenstein case take $q=7,13$. Both curves are good there by the Tate denominator condition $q\equiv\pm1\pmod p$ at a pole, and the CM reference is ordinary at these split primes. Each congruence mod $p>37$ gives equality of integer traces because $4\sqrt{13}<37$. For two members of the finite list, equality of traces at one of these primes is equivalent to their ratio $d'/d$ being a $w$-th power modulo $q$. Indeed the CM Frobenius on the chosen embedding has norm $q$, generates the corresponding prime ideal, and twisting multiplies it by the $w$-th power residue symbol or its inverse. To preserve its trace this multiple must be itself or its algebraic conjugate. The latter generates the other prime over $q$ and is impossible.

Here is an integer certificate for the kernels of these two evaluations. Enumerate triples $(s,b,c)$ with $0\le s<2$ and $0\le b,c<w$ for the representative $(-1)^s2^b3^c$. At each indicated prime retain precisely the triples for which its $(q-1)/w$ power equals $1\bmod q$.
  
|$K$|First prime and number left|Second prime and number left|Final triples|
|---|---|---|---|
|$I$|$5,8$|$13,2$|$(0,0,0),(1,2,0)$|
|$M$|$7,12$|$13,2$|$(0,0,0),(1,0,3)$|

The surviving ratios are $1,-4$ or $1,-27$, respectively, and the second members are the rational two- and three-isogenous curves in the displayed families (quotient by the point $(0,0)$ or the stable subgroup over $x=0$). Select a single representative $C_E$ of the detected class. These isogenies have degree prime to every $p>37$, hence the same representative works for all exceptional primes simultaneously. This finite computation is solely on the possible twist parameters, with no sample of candidate exceptional primes.

A cross-prime consequence valid for every $p>37$ is that an Eisenstein row with $7\cdot13\cdot19\mid A$ and $B\equiv1\bmod91$ requires $B$ to be a sixth power modulo $19$. At the first two primes $E$ has the same reduction as $C_1$; at the third it has that of $C_B$, and all are ordinary. The last comparison is exact because $4\sqrt{19}<37$. In a Gaussian row with $5\cdot13\cdot17\mid B$ and $A\equiv-1\bmod65$, $-A$ must likewise be a fourth power modulo $17$. Each individual reduction can be a local CM twist. The restrictions use the common global class.

#### The whole Cartan depth

Fix an actual $p$ and $n=n_p$. The good supersingular curves $E$ and $C_E$ have isomorphic integral Tate modules over $\mathbf Q_p$. For completeness their two rational crystalline modules have Frobenius polynomial $T^2+p$ in the cohomological convention, since good supersingular reduction over $\mathbf F_p$, $p>3$, gives $a_p=0$. Their Frobenius modules are the regular one-dimensional modules for $\mathbf Q_p[\sqrt{-p}]$. Its multiplicative group acts transitively on the $\mathbf Q_p$-lines, so carries the one-dimensional filtered line to its counterpart. Crystalline comparison and full faithfulness identify the rational Galois representations. The residual representation over $G_{\mathbf Q_p}$ is absolutely irreducible (the two fundamental inertia characters are distinct and interchanged by Frobenius). Hence its stable integral lattices are homothetic: scale one into the other with nonzero reduction; irreducibility gives full reduction and Nakayama gives equality. The local integral character and the comparison with the genuine finite-level Cartan axis are also given in [R1737 §2](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md), equations (5)–(7); the integrality of $J$ is unnecessary for this local argument.

On $G_K$ compare the global characters into $(\mathcal O_{K_p}/p^n)^\times$ using the already fixed residual orientation. Over $K_p$ the local isomorphism identifies the two character pairs: an inertia unit with residual projective order greater than two is not an outer element, and it generates the entire rank-two algebra integrally by Nakayama. The mod-$p$ orientation chooses which of the two characters agrees. Thus the ratio is trivial on inertia at $p$ and lies everywhere in the $p$-group of principal units. At two and three it is unramified because the source and target have potentially good reduction with finite inertia of order prime to $p$. At a multiplicative prime $q\ge5$ the whole Tate inertia modulo $p^n$ is trivial. If a nontrivial transvection existed, divide its difference from the identity by the largest common $p$-power and reduce modulo $p$. The resulting matrix has rank one, whereas a nonzero element of the reduction of the unramified Cartan algebra has rank two. The transvection lies in the Cartan since the quadratic quotient is unramified at the Tate prime. The same argument gives $p^n\mid v_q(\Delta_{\min})$ there. At all other primes ordinary unramifiedness suffices. The ratio over $K$ is therefore an unramified ideal class character, hence trivial. The semilinear conjugation matrices over the quadratic unramified ring are conjugate by a unit: norm-one units are images $z/\bar z$ (use Hilbert 90 modulo $p$, then the trace-zero/anti-invariant principal unit quotients at each next layer, with $2$ invertible). This establishes (1) at $p^n$; the Chinese remainder theorem combines the isomorphisms. In particular the powers of the different exceptional primes do not introduce independently varying CM twists or finite field extensions.

#### Square-depth congruences in two norm equations

Let $q\ge5$ be a multiplicative prime split in $K$. Put $s_q=(6B/q)\in\{1,-1\}$, the sign of multiplicative reduction, since $-c_6=864B$ on the short model and $864/6=12^2$. At $q$ the true Tate module modulo $p^n$ has an unramified rank-one quotient on which Frobenius acts by $s_q$. Over a prime of $K$ above $q$ the same action via (1) is multiplication by a CM Frobenius generator $\pi_q$ of that prime ideal (conjugation exchanges the two choices). Thus multiplication by $\pi_q-s_q$ has its image in a free rank-one direct summand of the two-dimensional module. A nonzero multiplication map by a nonzero element of $\mathcal O_{K_p}/p^n$ has image $p^j(\mathcal O_{K_p}/p^n)$ for some $j<n$ and cannot be contained in such a summand. This proves
$$
             \pi_q\equiv s_q\pmod{P\mathcal O_K}.                       \tag{2}
$$
At either prime above $q$ one obtains the same sign; in particular a fixed choice of the algebraic Frobenius generator is valid simultaneously for all $p$. The order of the CM reduction at every split pole, after its actual unramified Tate quadratic twist, is divisible by $P^2$. Equivalently $P^2\mid q+1-s_q a_q(C_E)$.

Consider now one of these three elements with $M=\mathbf Q(\sqrt{-3})$, $I=\mathbf Q(i)$:
$$
\begin{array}{c|c|c}
 (A,B)&K&\alpha\\ \hline
 (9x^2,B),\ B\text{ odd}&M&B+6x^3\sqrt{-3}\\
 (9x^2,2v),\ v\text{ odd}&M&(v+3x^3\sqrt{-3})/2\\
 (3x^2,2v),\ 4\mid v&I&x^3+iv .
\end{array}
$$
The numerator and denominator parities make the middle element integral because $x$ is odd. Their norms are $B^2+108x^6,(v^2+27x^6)/4,x^6+v^2$, respectively. In every row the norm is an odd positive integer prime to three: in the second row $v^2+27x^6\equiv4\bmod8$, and in the third row the norm at three is either one or two modulo three. By coprimality of the original coefficients the ideals $(\alpha)$ and $(\bar\alpha)$ are relatively prime. For the first two rows the sum and difference would force a common rational prime outside six to divide both $x$ and $B$; the third row has the same property. Thus every prime divisor of the norm is split. At a divisor $q$ of the norm the original numerator $c_4$ is a unit, and $v_q(N\alpha)=v_q(\Delta_{\min}(E))$. Hence that exponent is divisible by the entire $P$. Choose at each prime ideal dividing $(\alpha)$ the corresponding algebraic CM Frobenius $\pi_q$. Its norm is $q$. For some single global unit $u$ one has
$$
            \alpha=u\prod_{q\mid N\alpha}\pi_q^{P m_q},
            \qquad \alpha\equiv\epsilon\pmod{P^2\mathcal O_K},
            \quad\epsilon\in\mathcal O_K^\times .                     \tag{3}
$$
Indeed (2) and the binomial theorem give $\pi_q^P\equiv s_q^P\bmod P^2$ even when $P$ has several prime divisors or is not squarefree. This is a single unit at the product modulus. For $M$ write $\alpha=(u_0+v_0\sqrt{-3})/2$. Its unit coordinates are $(\pm2,0)$ and $(\pm1,\pm1)$. As $P$ is odd, (3) gives simultaneously the coordinate alternatives stated at the beginning. For $I$ use the four Gaussian units. The norm-one boundary also satisfies the same conclusion directly. The size bound from an axis alone is already covered more strongly by R2100: its primitive divisors at $e=P$ on the small-coordinate side divide $x$. The information here is the single paired residue modulo the square of the full product, together with the common rational CM isogeny class. The argument refines the ordinary Tate divisibility at a split pole by using its same rational CM generator at all depths. It does not require the Lehmer primitive-divisor theorem. 


#### The finite CM character fixes the coordinate

In the three norm equations above one can specify which axis occurs. The following congruences retain the entire product $P$, and each displayed sign is an ordinary integer sign at that product:
$$
\begin{array}{c|c|l}
 A & \text{condition}&\text{necessary congruences mod }P^2\\\hline
 9x^2 & B\text{ odd} & x^3=0,\quad B=\pm1\\
 9x^2 & B=2v,\ v\text{ odd} & 3x^3=\pm1,\quad v=\pm1\\
 3x^2 & 8\mid B=2v,\quad3\mid x & v=0,\quad x^3=\pm1\\
 3x^2 & 8\mid B=2v,\quad3\nmid x & x^3=0,\quad v=\pm1 .
\end{array}                                                          \tag{4}
$$
Thus in the first row a potential exceptional prime must divide $x$ and be inert in $M$. In the third row it must divide $B$ and be inert in $I$, and in the fourth row it must divide $x$ and be inert in $I$. Removing these primes gives actual families with full image at all $p>37$. For instance in the first row $x$ may have arbitrarily many arbitrarily large primes congruent to $1\bmod3$, with any powers, and any further primes at most $37$, while $B$ is any odd integer coprime to $3x$. In the two Gaussian coordinate rows the prior Bennett–Chen exclusion applies for arbitrary splitting support. These assertions concern non-CM nonsingular inputs as throughout. They do not require any exponent of a large prime on the unrestricted side to be a multiple of $p$.

To prove (4), fix the algebraic Hecke character $\Psi$ of the rational CM elliptic curve $C_E$ with the embedding chosen so that $\Psi(\mathfrak q)$ generates $\mathfrak q$. Write $\mathfrak f$ for its conductor. On principal ideals prime to $6$ the ratio $\Psi((z))/z$ is a finite residue character $\vartheta(z)$ with values in $\mathcal O_K^\times$; it is trivial on $z\equiv1\bmod\mathfrak f$. On ideals $(m)$ of rational integers $m$ prime to $6$, it is real: for $m>0$, $\Psi((m))=\chi_K(m)m$ by the central character (or by multiplying conjugate split Frobenii and using the degree-two inert Frobenius); the sign of a negative $m$ makes no difference to realness. The finite character is supported at $2,3$. Consequently, to determine its class modulo $\{\pm1\}$ from $z$ we may multiply $z$ at both places by a rational unit, with its two residues prescribed by the Chinese remainder theorem. Equation (2) gives
$$
                   \Psi((\alpha))\equiv\pm1 \pmod{P^2}
$$
by multiplying the actual CM Frobenii to the indicated $P$-divisible powers. It is therefore enough to decide the real or nonreal class of $\vartheta(\alpha)$.

In both Eisenstein rows $v_3(\Delta_{\min} E)=3$, since $3\nmid B$ and $A=9x^2$. Ogg's conductor formula gives $v_3(N_E)\le3$. The exponents at three of $N_E$ and $N_{C_E}$ agree. In fact both inertia actions are finite of order prime to $p$; the dimensions of invariants on every ramification subgroup are unchanged by reduction mod $p$ by averaging, and the two residual representations are isomorphic on the same inertia. The Artin conductor, including its Swan part, is thus the same. The conductor-discriminant formula of the CM induced representation gives $N_{C_E}=3N_{M/\mathbf Q}\mathfrak f$, so $v_{(\sqrt{-3})}\mathfrak f\le2$. At three $\alpha$ is congruent to the rational unit $B$ or $v/2$ modulo $(\sqrt{-3})^3$. At two in the odd-$B$ row it is congruent to the rational unit $B$ modulo two. The group $1+2\mathcal O_{M_2}$ is pro-two and its finite image in $\mu_6$ is real. This gives $\vartheta(\alpha)\in\{\pm1\}$, and hence the first row of (4).

For $B=2v$ with $v$ odd, put $\zeta=(-1+\sqrt{-3})/2$. The coefficient of $\zeta$ in $(v+3x^3\sqrt{-3})/2$ is $3x^3$, odd. Its residue at two therefore lies in $\mathbf F_4^\times\setminus\{1\}$. The cubic part of $\vartheta$ there is nontrivial. Indeed the actual inertia of $E$ has projective order three at two, so by (1) the same is true for $C_E$. The quadratic CM extension at two is unramified, and the inertia of its Hecke character is precisely the finite local character on local units up to reciprocity convention. The pro-two group contributes only real signs, leaving a faithful cubic character on $\mathbf F_4^\times$. Thus $\vartheta(\alpha)$ is nonreal. The two rational coordinates of a nonreal Eisenstein unit give the second row of (4).

For the Gaussian rows $x$ is odd, $4\mid v$, and $3\nmid v$ by primitivity. The elliptic bound $v_2(N_{C_E})\le8$ and $N_{C_E}=4 N_{I/\mathbf Q}\mathfrak f$ imply $\mathfrak f_2\mid(1+i)^6=(8)$ as ideals. At two the quotient $\alpha/x^3$ belongs to $1+4\mathcal O_{I_2}$ and its square lies in $1+8\mathcal O_{I_2}$, so its finite character value is real. At three the finite character of $\mathcal O_{I_3}^\times$ has order four. Indeed $v_3(\Delta_{\min} E)=3$ since $x^6+v^2\not\equiv0\bmod3$; any good reduction field has ramification index divisible by four. The faithful image of potentially good inertia on $E[p]$ therefore has order divisible by four. At three the CM quadratic field is unramified, so its inertia equals the local inertia of $\mathbf Q_3$. The true comparison (1) identifies this image with the local angle of $\Psi$. The pro-three unit kernel maps trivially to $\mu_4$, leaving an order-four character of the cyclic group $\mathbf F_9^\times$ of order eight (that is, a character surjecting onto $\mu_4$ with kernel of order two). Its values on squares are real and its values on nonsquares are nonreal.

If $3\mid x$, the residue of $\alpha$ at three is $iv$, and $i=(1-i)^2\bmod3$. The rational unit $v\bmod3$ is itself a square in $\mathbf F_9$. Thus the angle is real. If $3\nmid x$, the norm of $x^3+iv$ in $\mathbf F_3$ is two, so its residue is a nonsquare in $\mathbf F_9$. The quartic angle is nonreal. In both cases taking one rational integer unit agreeing with $x^3$ at two and with $1$ at three removes any rational residue ambiguity. The units of $I$ now give exactly the last two rows of (4).

#### A uniform bound after deleting any one prime-power factor

For either Eisenstein row and any prime $r\mid x$ write $h=v_r(x)$ and $x_0=x/r^h$. Set $c=12$ for odd $B$, and $c=3$ for $B=2v$ with $v$ odd. Then
$$
                          P\le c|x_0|^3+1.                              \tag{5}
$$
In the second row there is a sharper alternative. Either some prime dividing $x_0$ is $\pm1\bmod P$, or $r\equiv\pm1\bmod P$ and $c x_0^3\equiv\pm1\bmod P$. Here the entire power of the freely varying prime $r$ is removed. The primitive-divisor lower bound on $r$ alone cannot give (5).

For clarity, in $M$ absorb the unit in the factorization $(\alpha)=\mathfrak a^P$ to obtain $\alpha=w^P$ since raising to $P$ permutes $\mu_6$. The integral ideals of $w$ and $\bar w$ are coprime. Their quotient is not a root of unity, since otherwise their coprime ideals agree, whereas $N\alpha>1$ in both rows. Thus $(w,\bar w)$ is a Lehmer pair: $(w+\bar w)^2$ and $w\bar w$ are nonzero coprime rational integers. For coprimality a prime dividing both would force some prime of $M$ to divide both $w$ and $\bar w$; nonzero trace follows likewise from the non-root-of-unity condition. For $P>1$, $P>37$, the Bilu–Hanrot–Voutier theorem gives a primitive prime divisor $s$ at the odd index $P$. It divides the difference of the two $P$-th powers, and hence $6x$; it avoids $2,3$, because at a primitive divisor the reduction of the quotient has order $P$, dividing $s-1$ or $s+1$. For the latter assertion reduce at an unramified prime above $s$, where the residual quotient is defined and has primitive order $P$ by the defining primitive-divisor property and the lower odd/even Lehmer terms. A divisor above $s=3$ is ramified and the quotient reduces to $1$; $s=2$ has residue group of order three. Neither can be primitive. This is the same axis primitive-divisor argument as R2100. Thus $s\mid x$ and $s\equiv\pm1\bmod P$. If $s\ne r$ then $P\le|x_0|+1$. If $s=r$, (3) gives either $P^2\mid c x_0^3$ (the removed prime is a unit modulo $P$), or $c x_0^3\equiv\pm1\bmod P$; the latter is forced in the second row by (4). This proves (5) and its sharper alternative.

For example take $A=9(5r^h)^2$, $B=2v$, with $r$ an odd prime different from $5$, $h\ge1$, $v$ odd, and $(3\cdot5r,v)=1$. Any exceptional $p>37$ must have $r\equiv\pm1\bmod p$ and $375\equiv\pm1\bmod p$. Indeed the prime $5$ cannot be the Lehmer primitive divisor. Since $374=2\cdot11\cdot17$ and $376=8\cdot47$, only $p=47$ is possible, and it additionally requires $r\equiv\pm1\bmod47$. Therefore every such non-CM nonsingular curve with $r\not\equiv\pm1\bmod47$ has full mod-$p$ image at every prime $p>37$. This conclusion uses the prime forced by the displayed two factorizations, with no test of a sample elliptic curve at $47$.

#### Simultaneous support on the zero coordinate

In the first, third, or fourth row of (4), define $Z$ to be respectively $x$, $v=B/2$, or $x$. If an exceptional prime exists, then
$$
 \text{every }p\mid P\text{ divides }Z,\qquad
 \text{some prime }s\mid Z\text{ satisfies }s\equiv\pm1\pmod P .     \tag{6}
$$
The first assertion is (4). For the Eisenstein row the second is the primitive prime above. For the Gaussian rows use the same proof with $(w,\bar w)$ if $Z=v$, and with $(w,-\bar w)$ if $Z=x$. In the latter case the numerator of the odd Lehmer term is the sum of the two conjugate $P$-th powers and so divides $2x^3$ in the sense that its primitive divisor divides that coordinate. The Lehmer parameters remain relatively prime. The finite quotient at $s$ is $-w/\bar w$ of norm one in the inert case and in $\mathbf F_s^\times$ in the split case. At $2$ or the Gaussian ramified prime its residue cannot have order $P$. The norm-one boundary $x=\pm1$ and $v\ne0$ also gives $N\alpha>1$. This proves (6).

In particular $s\ge2P-1$, since $P$ is odd and greater than $37$ and $P\pm1$ is even. It is distinct from every $p\mid P$. If the prime factors of $Z$ exceeding $37$ all belong to one interval $[X,2X-2]$ with $X>37$, all the original representations at primes $p>37$ are surjective. This allows arbitrary exponents and arbitrarily many large prime divisors of either splitting type in that interval. It includes the case of only one such prime. In the last Gaussian row every exceptional prime in fact satisfies $p\equiv11\bmod12$: it divides $x$, so the original good special fiber has $j=0$ and must be supersingular, forcing $p\equiv2\bmod3$; it is also inert in $I$.


#### A set of constant coefficients of natural density exceeding 99 percent

Let $b$ run over positive integers prime to $6$ (the same statement holds with both signs). Define $\mathcal B$ by the condition
$$
       \ell^2\nmid b^2-1
       \quad\hbox{for every prime }\ell>37,\quad \ell\equiv2\pmod3.
$$
For **each** $b\in\mathcal B$, the following two entire families have full image at every $p>37$:

* $E:y^2=X^3+9x^2 X+b$, for every nonzero integer $x$ with $(x,b)=1$.
* $E:y^2=X^3+9x^2 X+2b$, for every odd integer $x\ne0$ with $(x,b)=1$.

As throughout take nonsingular non-CM curves. The parity and coprimality conditions give primitive short equations. Every exceptional $p$ would be inert in $M$. Equation (4) in either row would give $b\equiv1$ or $-1\bmod p^2$, contrary to the definition. The same statement holds on replacing $b$ by $-b$.

The relative natural density of this specific set of $b$ among integers prime to $6$ is
$$
             \prod_{\substack{\ell>37\ {\rm prime}\\
                              \ell\equiv2\ (3)}}
                     \left(1-\frac2{\ell^2}\right)>0.9906 .
$$
Indeed the finite product through $Y$ is the exact natural density relative to $(b,6)=1$, by the Chinese remainder theorem. An omitted square divides one of the two integers $b-1,b+1$. For $2\le b\le X$ this requires $\ell\le\sqrt{X+1}$. Hence the exceptional tail among all integers is at most $2X\sum_{n>Y}n^{-2}+2\sqrt{X+1}$. Divide by the count $X/3+O(1)$ and then let $Y$ increase. For the displayed lower bound use $\prod(1-u_i)\ge1-\sum u_i$ and
$$
       \sum_{\ell>37,\ \ell\equiv2\ (3)}\frac2{\ell^2}
       \le\sum_{k\ge0}\frac2{(41+6k)^2}
       \le\frac2{41^2}+\frac1{123}<0.0094.
$$
This is a uniform statement in the other coefficient. It computes the density of the sufficient set $\mathcal B$, without asserting an exact density for all the families with full image.

There is a separate fixed-curve constraint in the second row, valid for every $b$ even when $b\notin\mathcal B$. If $P>1$, the same finite CM character calculation in (4) gives $3x^3\equiv\pm1$ and $b\equiv\pm1\bmod P^2$, with each residue a single sign over the product modulus. In particular $x$ is a unit modulo $P$. Put $E_0:y^2=X^3+9X+6$. There is one $d=x$ or $-x$ for which $6d^3\equiv2b\bmod P^2$. Thus the displayed primitive equation and the quadratic twist $E_0^{(d)}:y^2=X^3+9d^2X+6d^3$ have the same coefficients modulo $P^2$. Their discriminants are units at every $p\mid P$, and
$$
                       j(E)\equiv j(E_0)=1296 \pmod{P^2}.
$$
Consequently each $p\mid P$ is a supersingular prime for the **single fixed** curve $E_0$. This curve is non-CM. Its traces at $5$ and $7$ are respectively $-2$ and $-3$, by counting points in the displayed equation. Both reductions are ordinary and their Frobenius discriminants $-16$ and $-19$ give different quadratic endomorphism algebras. A CM field would embed into both. The supersingular primes of $E_0$ have natural density zero among primes. Indeed its open $\ell$-adic image for any fixed auxiliary prime $\ell$ contains a principal congruence subgroup. The fraction of this image with trace zero modulo $\ell^m$ is $O_{E_0,\ell}(\ell^{-m})$, by counting matrices, and finite Chebotarev followed by $m\to\infty$ proves the assertion. This last conclusion concerns the primes occurring anywhere in the second row, irrespective of $x$ and $b$.


In particular choose $x=\pm 5r^h$ for **any** rational prime $r$ and integer $h\ge0$. For **every** integer $B$ coprime to $3x$, the equation with $A=9x^2$ has full image at every prime $p>37$. In particular, for odd $b$ coprime to $3x$ one may take $B=b$ for all such $x$, and $B=2b$ whenever $x$ is odd. The primitive table already excludes the row $4\parallel B$. If $8\mid B$, that table gives $K=\mathbf Q(i)$. The original equation has good supersingular reduction at $5$, since $5\mid x$, $5\nmid B$, and its reduction has $j=0$. Its trace is zero. Every candidate Gaussian CM curve in (1) has good ordinary reduction at this split prime, with nonzero trace of absolute value at most four. Equality modulo $p>37$ is impossible. This last row also follows from the established Gaussian character comparison in R1332. In the odd row (6) would require two distinct prime factors exceeding $37$ in $x$. In the twice-odd row the primitive divisor $s\mid x$ in (5) satisfies $s\ge2P-1$, so $s=r$ and $r\equiv\pm1\bmod P$. In particular the case $h=0$ or $r=5$ is already impossible. Reducing $3x^3\equiv\pm1\bmod P$ then gives $P\mid374$ or $P\mid376$. Since $374=2\cdot11\cdot17$ and $376=8\cdot47$, the sole remaining depth product is $P=47$. The fixed curve $E_0$ is ordinary at this prime. Indeed the coefficient of $X^{46}$ in $(X^3+9X+6)^{23}$ receives four terms, with respectively $12,13,14,15$ copies of $X^3$. Their residues modulo $47$ are $3,9,16,13$, with sum $41$. Equivalently $a_{47}(E_0)=-6$. This contradicts the fixed-curve supersingularity condition. All powers $h$ and splitting types of the unrestricted prime $r$ are included.


## 4. 剩余输入

本定理未给所有 primitive $(A,B)=1$ 的绝对异常素数界，更未覆盖全部非 primitive 二次扭类。固定 $C_E$ 的有限模比较不能反推两曲线有理同源；固定曲线超奇异素的零密度不排除孤立大素数。未满足坐标、支撑或平方同余排除条件的两系数仍在原开放清单；$P$ 的上界若依赖可任意变化的 $x_0$，也不是全题要求的绝对界。继续处理这些原输入。

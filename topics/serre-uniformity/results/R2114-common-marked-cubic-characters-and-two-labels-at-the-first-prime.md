# R2114 应用补充：共同标记三次字符与首层同槽的两种实际取向

**状态：已证明。** 第一部分给共同指数含 $3$ 的真实本原阶之三次 Frobenius 字符，及两个原三次域的共同标记类群商。第二部分回到无需共同立方根的首个 $p$ 层，用同一个实际 CM 参数迫一个圆分因子内出现两枚非立方活动素的相反取向。普通未标记属类下界是既有内容；这里的原新增约束是共同标记、明确相位与同槽取向。

完整源分别为 [56d951326ad694d56ab79dccbc1dc388b544ce69](https://github.com/Rogerhu12/math-research-public/blob/56d951326ad694d56ab79dccbc1dc388b544ce69/topics/serre-uniformity/notes/2026-12-08-the-marked-cubic-genus-characters-of-the-original-primitive-contacts.md)，blob 8be84c2da7ce4d70c3eedf5157d6efedd5c9f9f5；以及 [f1dc79cd121ce2d129ba719fcdade4d76c0c4a09](https://github.com/Rogerhu12/math-research-public/blob/f1dc79cd121ce2d129ba719fcdade4d76c0c4a09/topics/serre-uniformity/notes/2026-12-08-two-actual-cubic-labels-on-one-factor-at-the-first-exceptional-prime.md)，blob 446ee9516f97d61af7e89de1dad5706867dd8a8b。下文给全证明，并把最终 Chebotarev 兼容的交域条件明写。

两部分各有自己的明定假设；第二部分不继承第一部分的 $3\mid D$ 假设。Chebotarev 段只证明所列极点读数可同时实现，未证明所构造参数都会缺少那两枚所需活动素，更未构造异常反例族。

## I. 同一原本原阶的明确三次字符

Let $p>37$, $p\equiv2\bmod3$, and suppose that the coprime positive endpoints of the original negative-square-pole curve are $u=a^D,\ v=b^D$, where $D=2^k3^s p^h$, $s,h\ge1$; they are prime to $6p$. Put $S=u^2-v^2$. The original Tate condition at each prime $r\mid ab$ is $r\equiv\chi_{-3}(r)\bmod p$. A contact is active if it divides $S$ to an exponent prime to three. Write $M=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$.

Consider any subset of the orders $n=2^j3^ip^t,\ 0\le j\le k+1,\ 1\le i\le s,\ 1\le t\le h$, each having an active prime $q$ with ${\rm ord}_q(a/b)=n$. Let $N$ be the number selected. There is a single family of independent rational cubic Dirichlet characters $\chi_n$, each having conductor exactly the product of **all** active primes of that one order. For arithmetic Frobenius and a consistent identification of the target with $\mu_3$, put $L(r)=(\chi_{-3}(r)r-1)/3\bmod3$. Then
$$
 \chi_n(2)=\chi_n(p)=1,\qquad
 \chi_n(r)=
 \begin{cases}\omega^{-L(r)}&r\mid a,\\ \omega^{L(r)}&r\mid b.\end{cases}       \tag{1}
$$
Every prime different from 2,3 and $p$ dividing $a^2-b^2$ splits completely. For $p\equiv11\bmod12$ this includes every such prime dividing $a^4-b^4$. For $p\equiv5\bmod12$ splitting at every additional prime of $a^2+b^2$ costs at most one common linear equation on products of the characters. All the characters are unramified at 3. They split there if $i\ge2$, or if $9\mid p+1$. Imposing splitting there in general costs at most one common linear equation.

These genus characters give the following marked class-group constraint. Let $F_C=\mathbf Q(\sqrt[3]{(u+v)/(u-v)})$ be the actual cubic two-division field of the source, and let $F_A=\mathbf Q(\sqrt[3]{b_A})$ for its actual marked comparator $A:y^2=x^3+b_A^2$. For either field let $T_F$ consist of all primes over $2,3,p$ and the prime divisors of $ab(a^4-b^4)$. The two class groups of the rings of $T_F$-integers have a **common elementary cubic quotient of rank at least**
$$
 \max\{0,N-1-[p\equiv5\bmod12]-[\text{some selected }i=1\text{ and }9\nmid p+1]\}.       \tag{2}
$$
The common quotient is realized by composing both fields with the same rational abelian extension. In particular these primary ideals can generate the entire 3-class quotient in either field only if the displayed lower bound is nonpositive. The ordinary, unmarked class groups already have genus classes from the ramified split primes. The simultaneous Frobenius restrictions in (1) and (2) account for arbitrarily many original places without a loss per prime in (2).

### I.1. The characters and all their local ramification

For $j=0$ let $m=3^{i-1}p^{t-1}$ and take $x=a^m,\ y=b^m$. For $j>0$ take $m=2^{j-1}3^{i-1}p^{t-1}$, $x=a^m,\ y=-b^m$. Set $z=x/y$ and
$$
 \alpha=(x^p-\omega y^p)/(x-\omega^2y),\qquad
 \beta=\alpha/(\omega^2\bar\alpha).
$$
Here $\alpha$ is integral and $N\alpha=\Phi_{3p}(x,y)$. The primes dividing its norm are prime to $6pab$; the order of $z\bmod q$ is exactly $3p$. Each such $q$ splits in $M$; only the prime at which $z^p=\omega\bmod q$ divides $\alpha$. Its valuation is $v_q(S)$, since the remaining multiplier in the top exponent has support in $2,3,p$. Conversely, the primes of the prescribed order $n$ divide the norm. For completeness, when $j=0$ the norm is $\Phi_{3p}(a^m,b^m)=\Phi_{3^ip^t}(a,b)$; when $j>0$ it is $\Phi_{3p}(a^m,-b^m)=\Phi_{6p}(a^m,b^m)=\Phi_{2^j3^ip^t}(a,b)$. In each identity every prime dividing $m$ already divides the displayed base index. The exact-order assertion excludes $2,3,p$ by reducing the cyclotomic factorization at those primes; all remaining divisors have the displayed full order. Their residue order for $z=x/y$ is $3p$, so the cubic component singles out just one prime above each split rational divisor. The top exponent has no such prime factor, proving the claimed equality of valuations. This is the same oriented factor used in [the fully proved three-depth result](R2114-three-adic-depth-at-every-original-split-order.md).

The Kummer group of the elements $\beta$ has rank $N$ over $\mathbf F_3$ by their distinct active carriers. Conjugation acts by inversion on each $\beta$. Choose the complex cube roots with absolute value one; conjugation acts on those roots by inversion and on $\mu_3$ by inversion. Thus the Kummer extension of $M$ is Galois over $\mathbf Q$, with group $C_2\times C_3^N$. Its real subfield gives the rational characters with the indicated orientation. Away from 3 a unit radicand gives an unramified local Kummer extension, and a valuation prime to three gives tame ramification of order three and conductor exponent one.

At 2, $\alpha\bmod2=-\omega$ gives $\beta\equiv1\bmod2$. At $p$, $z=\pm1\bmod p$ by the original Tate condition, and the identity
$$
 g(z)=(z-\omega)/(z-\omega^2),\qquad \beta=g(z^p)/g(z^{-1})                    \tag{3}
$$
gives $\beta\equiv1\bmod p$. All the denominators at $p$ are units. Hensel's lemma gives local cubes in both cases. Being split after extending the rational local field to $M$ suffices since the rational cubic extension and the quadratic extension have coprime degrees.

At 3 normalize valuations by $v(3)=1$. The identity (3) gives
$$
 \beta-1=\frac{(\omega-\omega^2)(z^p-z^{-1})}
 {(z^p-\omega^2)(z^{-1}-\omega)} .
$$
The numerator has valuation at least $1/2+i+v_3(p+1)$, since $z=\pm(a/b)^m$ and $3^{i-1}\mid m$. The denominator has valuation at most one: each factor has valuation $1/2$ for a rational unit congruent to $1\bmod3$, and zero otherwise. Thus $\beta\in1+(1-\omega)^3\mathcal O_{M,3}$, with valuation of $\beta-1>3/2$ under either stated splitting hypothesis. In the latter case the local logarithm and exponential give a cube. In the boundary case put $\lambda=1-\omega,\ \beta=1+d\lambda^3$. The equation for a cube root $1+\lambda Y$ reduces to $Y^3-Y-\bar d=0$, since $\lambda^2=-3\omega$. It is separable and splits over an unramified residue extension of degree dividing three, and Hensel lifts its roots. Thus the local Kummer extension, and its rational cubic subextension, are unramified even in the boundary case. At that one rational place all unramified characters factor through one Frobenius.

At $r\mid b$, $\beta\bmod r=\omega$, and at $r\mid a$ it equals $\omega^2$ by reduction of the integral expression. For split $r$, a chosen Frobenius evaluates the radicand by the power $(r-1)/3$. For inert $r$ the corresponding power is $(r^2-1)/3$, and arithmetic Frobenius at the prime of $M$ is the square of the rational one. Since $2(r^2-1)/3\equiv(-r-1)/3\bmod3$ when $r\equiv-1\bmod3$, this proves (1) with the same orientation at both ends.

At a prime $r\ge5,\ r\ne p$, dividing $a^4-b^4$, the ratio $z$ reduces to a fourth root of unity. If $z=\pm1$, or if $p\equiv3\bmod4$, (3) gives one. In the remaining case $z=\pm i_r,\ i_r^2=-1$; the two values in (3) are mutual inverses. Relative to the fixed choice $i_r=a/b\bmod r$ at each $r\mid a^2+b^2$, a given index either has $z=\pm1$, or chooses $i_r$ or $-i_r$ by its one exponent $m\bmod4$ and sign, independently of $r$. Thus this whole family of places costs at most one equation. This argument includes inert $r$ by testing the local cube in $M$.

### I.2. Ordinary descent and a marked conductor test

Every active carrier $q$ above is totally ramified in $F_C$: the two odd factors $u\pm v$ are coprime away from 2, so the valuation of their ratio is prime to three. It is also totally ramified in $F_A$, because comparison of true cubic inertia gives $v_q(b_A)\equiv\pm v_q(S)\bmod3$; see [the actual two-division comparison](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md). Both fields are thus genuine non-Galois pure cubics when $N>0$. The rational $C_3^N$-extension is disjoint from either field. After passage to $MF_C$ or $MF_A$, all local valuations of every $\beta$ are multiples of three at the tame carriers. The residual unit gives an unramified extension there. Descent across the quadratic extension preserves absence of inertia in an extension of 3-power degree. At every real place the rational characters are even. Finally taking the kernel of the single equation that the exponents sum to zero kills (1) at all poles; the other possible two equations were handled above. Ordinary class field theory with the indicated local splitting proves (2).

There is also a direct test for a proposed marked CM conductor which does not require a class group calculation. At each $q\equiv1\bmod3$ in that conductor use either nontrivial cubic Dirichlet character $\psi_q$ modulo $q$. On a given slot call $Q_n$ the candidate split primes with the required multiplicative order modulo $q$. For any list of rational primes $r$ away from these candidates the vector of prescribed values of $\chi_n(r)$, in additive $\mathbf F_3$-notation, must belong to the span of the vectors $(\psi_q(r))_r,\ q\in Q_n$. Only original data for which the above calculation specifies the value are used. This follows from the Chinese remainder theorem and the proved conductor, and the actual coefficients on its support are all nonzero. For instance, if a pole $r\not\equiv\pm1\bmod9$ divides $ab$, the corresponding vector is nonzero in **every** slot. If $r$ is a cube at every candidate of a single slot, that mark is impossible, however numerous the candidates. A single actual active carrier $q$ in a slot must have both 2 and $p$ cubic residues; it also has all the split conditions in the preceding proof at that one prime. Conversely, using only the already factored actual contact and its mandated support supplies arithmetic identities, not a bound on unrestricted exceptional $p$.

## II. 首个原异常素层的同槽两种真实标签

Let $C:y^2=x^3-3S^2x+2DS^2$ be the original negative-square-pole curve, with $S=u^2-v^2,\ D=u^2+v^2$. The positive distinct endpoints are coprime and prime to $6p$. Suppose the original $p>37,\ p\equiv2\bmod3$, is exceptional. Use the rationally three-marked comparator $A_b:y^2=x^3+b^2$ at this same prime; already its residual comparison with $C$ suffices here. A prime $q\ge5$ with $3\nmid v_q S$ is forward or reversed according as $v_q b$ is $v_q S$ or $-v_q S\bmod3$. The prime $p$ is forward, and $v_3 b\equiv v_3 S\bmod3$. At every $q\ge5$ away from $S$ the valuation of $b$ is a multiple of three. Thus, for some $d_2\in\{0,1,2\}$, in $\mathbf Q^\times/\mathbf Q^{\times3}$
$$
                 [b]=[2^{d_2} S R^-],\qquad
                 R^-=\prod_{q\ {\rm reversed}}q^{v_q S}.                  \tag{1}
$$
This uses one set of reversed primes at every place. The CM marking and the valuation data are proved in [R2112 §5](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md) and [R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md).

### II.1. A local identity using the actual mark

Let $r\mid uv$ be a pole split in $M=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$, and fix a prime $\mathfrak r\mid r$ of $M$. For rational $z$ prime to $r$ write $[z]_r$ for its cubic residue class in $\mathbf F_r^\times/\mathbf F_r^{\times3}$, using additive notation. At this pole
$$
              [p]_r=E\big([2]_r+[b]_r\big),\qquad
                                E=(p^2-1)/3 \pmod3.                       \tag{2}
$$
In particular $E=1,2,0$ for $p\equiv2,5,8\bmod9$, respectively. When $9\mid p+1$ the independent physical class $[b]_r$ can still be read from the Frobenius on $A_1$.

Here are the sign and orientation in (2). Let $\pi_1$ be arithmetic Frobenius on $A_1:y^2=x^3+1$. Its norm is $r$; its prime ideal is $\mathfrak r$, since the reduction of Frobenius has zero differential in the action $[\omega]:(x,y)\mapsto(\omega x,y)$. Over $M_{\mathfrak r}=\mathbf Q_r$ the twist $A_1\to A_b$ sends $(x,y)$ to $(t^2x,by)$, $t^3=b$, using a cubically equivalent $r$-unit representative of $b$. Thus on the first CM line the Frobenius is $\pi_1\chi_b^2$, where $\chi_b=(b/\mathfrak r)_3$. At either endpoint the nodal multiplicative reduction has the quadratic splitting sign $\varepsilon_r=(3/r)$, as seen on the reduced equation $Y^2=(X-1)^2(X+2)$. The original Tate line is primitive, and the Cartan action preserving a rational residual line must be scalar, acting on the Tate quotient by $\varepsilon_r$. Therefore
$$
                         \pi_1=\varepsilon_r\chi_b\bmod p .
$$
The nonzero two-torsion of $A_1$ is all rational over $M$, so $\pi_1=1\bmod2$. If $\pi=\mu\pi_1\equiv-1\bmod3$ is the primary generator, the full cubic symbol at the inert prime 2 gives $\mu=\pm(2/\pi)_3$. Applying cubic reciprocity to $\pi,p$ with the full residue field $\mathbf F_{p^2}$ gives
$$
                  (p/\pi)_3=(\pi/p)_3=(2/\pi)_3^E\chi_b^E .
$$
The exponent $E$ is even, so the tangent sign introduces no factor. This proves (2). For the cubic-symbol convention see [Friesen, Spearman and Williams, p.395 and §2(a)](https://people.math.carleton.ca/~williams/papers/pdf/141.pdf). This use of the fixed $A_1$ is valid even when the two-division fields of the source and the comparator differ.

### II.2. A test at the first prime, with no common cubic power hypothesis

Take $u=1,\ v=r^p$, where $r$ is a rational prime satisfying
$$
 p\equiv2\bmod9,\quad r\equiv1\bmod 3p,\quad 3\mid v_p(r-1),\quad
 [2]_r=[3]_r=0,\quad [p]_r\ne0.                                    \tag{3}
$$
The four integers
$$
              1-r,\quad 1+r,\quad\Phi_p(1,r),\quad\Phi_p(1,-r)        \tag{4}
$$
have product $S=1-r^{2p}$. At least one of the four must contain **two different active primes $q_1,q_2\ge5,\ q_i\ne p$, both noncubes modulo $r$, one forward and one reversed**. Every reversed prime must be a quadratic residue modulo $p$. At a split reversed prime the fixed Frobenius $\pi_1(q)$ additionally satisfies $(\pi_1(q)/\bar\pi_1(q))^3=1\bmod p$, by the actual exchange of the two cubic inertia labels. These give a test on the four factored integers, including arbitrarily large active support: if after these necessary local filters no factor has an eligible reversed noncube and a distinct active noncube, $C[p]$ is surjective. The pole exponent $v_r J=-2p$ then rules out every other exceptional prime $>37$ by the original Tate condition. This statement does not require an upper bound for the radical of $S$.

Indeed, away from $2,p$, every prime divisor of (4) belongs to exactly one factor with precisely its exponent in $S$. This follows from the distinct simple roots of the four cyclotomic factors in residual characteristic prime to $2p$. In $\mathbf F_r^\times/\mathbf F_r^{\times3}$ every entire factor has class zero: they take the values $1,1,1,1\bmod r$. On removing the primes $2,3,p$, the four classes become, in their displayed order,
$$
                  -v_p(r-1)[p]_r,\quad0,\quad-[p]_r,\quad0 .
$$
Here $r\equiv1\bmod p$ and $v_p(\Phi_p(1,r))=1$. At inactive primes all valuations already vanish modulo three. If within each factor its active noncubes have one common label, the reversed contribution of that factor is either the entire displayed class or zero. By (3) the product of all reversed contributions then has class zero or $-[p]_r$. But $S=1\bmod r$, and (1), (2), (3) require $[R^-]_r=[b]_r=+[p]_r$. These three classes are distinct. This proves the two-label assertion. Two-division matching forces each whole factor to have only one label, because each one is entirely on one of the two sides $1\pm r^p$ away from $2,p$. The conclusion thus also recovers the unequal-field fourth-power lower bound for $R$ on (3), together with the extra same-factor constraint when $R$ is large.

More generally take $u=a^p,\ v=c^p$ and any set of original split poles. For a pole dividing $a$ put $c_r=c$, and for one dividing $c$ put $c_r=a$. Each whole factor $\Phi_n(a,c)$, $n=1,2,p,2p$, has class $\varphi(n)[c_r]_r$, since its constant and leading coefficients are signs. Strip $2,3,p$ and use their actual valuations in each factor. If no factor has a mixture of labels among its active primes, (1) requires the vector $([b]_r)_r$ to be the vector of $2^{d_2}S$ plus one common subset sum of the resulting four column vectors. Even if some factors have both labels, failure of this subset test forces a mixture already among the primes whose column is nonzero on the indicated poles. Each $[b]_r$ uses the true local scalar above, independently of two-division matching. Testing at one pole at a time with a new subset or a new sign for every row would lose this condition.

### II.3. Compatibility of the pole data

For example fix any prime $p\equiv11\bmod36,\ p>37$. Infinitely many $r$ meet (3) with the known local pole condition on the Gaussian mark, the Eisenstein Frobenius equal to a nontrivial cube root modulo $p$, and 432 a $p$-th power modulo $r$. Over $F=M(i)$ the prime $p$ has two places, both unramified quadratic over $\mathbf Q_p$. Normalize their residue identifications so that the two relative local norm products to $M,I=\mathbf Q(i)$ are $xy,xy^p$. At the two places take the same Teichmüller unit $x=y$ of order three. The first product has order three, the second is one, and the norms to $\mathbf Q_p$ are one. The good CM local Artin characters at $p$ on $A_1[p]$ and the Gaussian reference identify these unit products with their actions, up to the common inverse convention. Equivalently, in the ordered norm convention $(N_{F/I},N_{F/M})=(xy,xy^p)$ of the already proved oriented pole calculation, use $(x,y)=(\omega,\omega^{-1})$. It has Gaussian norm one and nontrivial cubic Eisenstein norm. This explicitly reconciles the two choices of residue identifications. The two local units act trivially on the cubic splitting fields of 2 and 3 over $F$, which are unramified at $p$. Let $K/F$ be the finite abelian compositum carrying these CM and cubic conditions, and let its prescribed element be $\sigma$, of order three. The Galois extension $F(\mu_p,432^{1/p})/F$ has degree dividing $p(p-1)$, which is prime to three because $p\equiv2\bmod3$. Thus $\sigma$ is trivial on its intersection with $K$, and the pair consisting of $\sigma$ and the identity extends to their compositum by the Galois fiber-product description. This proves the asserted compatibility without assigning inconsistent restrictions on an intersection. The ray norm calculation is precisely the one already proved in [the oriented pole comparison](R2109-oriented-cubic-pole-consumers.md). The rational norm-one condition fixes $\mu_p$ and all the imposed finite $p$-power cyclotomic levels.

Any fixed rational cyclotomic condition of conductor prime to $p$ asking for identity can be imposed as well, using the same local-inertia elements. To obtain $3\mid v_p(r-1)$ exactly, first adjoin a sufficiently large $p$-power cyclotomic layer to the fixed fields with identity action there. For a sufficiently large multiple $m$ of three, the next degree-$p$ layer $\mathbf Q(\mu_{p^{m+1}})$ is not contained in the fixed finite field composed with $\mathbf Q(\mu_{p^m})$. This follows from stabilization of its intersection with the cyclotomic tower, or by disjoint ramification degrees in the prime-to-$p$ part here. Choose the lift which acts nontrivially on that last relative cyclotomic group. Its restriction to the fixed fields is unchanged. Chebotarev over $\mathbf Q$ gives infinitely many $r$ with $v_p(r-1)=m$; conjugation can invert the nontrivial cubic Frobenius without affecting nontriviality. Equation (2), or cubic reciprocity applied directly to the prescribed $\pi_1(r)$, now yields $[p]_r\ne0$ since 2 is a cube and $E=1$. Choosing auxiliary congruences at 7,13,37 ensures that their divisibility conditions on $S$ also hold. This construction proves compatibility of the specified pole readings. It makes no assertion that the resulting integers lack the required two differently labelled active primes.

## III. 与同一原下降的接口及未付门

第一部分构造的是同一个有理阿贝尔扩张。它在两个**实际**纯三次域上均未分歧，并使所有明定标记处完全分裂。损失是至多三个共同线性条件，不随极点个数逐项增加。标记类群的维数下界不等于同一 CM 曲线的有理 Selmer 类；需要该消费者时，应再代入 [真实三下降的局部 Hilbert 矩阵](R2114-split-auxiliary-orders-and-the-actual-rational-three-descent.md)，不能跳过局部像。

第二部分的 $[b]_r$ 由真实的 CM Frobenius 和同一个 Tate 符号给出，不是可任择的三次标签。所需的反向素还必须满足 [同一 CM 仿射系统](R2114-the-integer-contact-coordinates-and-the-one-CM-affine-system.md) 的全部接触、三处和极点行。原首 $p$ 的四个因子各自只有一种非平标签时，才可把它们的反向贡献压成四列的共同子集和；失败迫同槽混合，而不是允许换一个局部比较曲线。

这些都是原输入的必要条件和准确的条件性排除。没有证明任意原输入的 marked 类群或仿射矩阵有统一上界，也没有证明所有 Chebotarev 参数缺少所需混合。全部相容支撑、一般参数与绝对异常素界继续列于 [open.md](../open.md)。

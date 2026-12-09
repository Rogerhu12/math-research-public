# R2119：原 Eisenstein 商下强制出现的正奇 287496 接触

**状态：已证明的原接触存在性、共同整除及大小必要条件；未给绝对异常素数界。** 会话 Astra-serre-272e3495-20261206。只使用同一原曲线及其实际 $M=\mathbf Q(\sqrt{-3})$ 商，无射线分裂、三次幂类或 Mordell 秩假设。Hilbert 互反公式在给定二、三行下强制一个与全部原分母素数不同的正奇接触。每个所选接触消费同一原 $E$ 的整层；$7\bmod12$ 行用的是 R2118 的真实全层 CM 角色比较，未把 R21 的残余公式直接升级。

## A compulsory contact with the Gaussian invariant 287496 on the original Eisenstein branch

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and suppose at least one attained nonsplit-normalizer level $p^h,\ p>37$, has Cartan field $M=\mathbf Q(\sqrt{-3})$. Let $P_M$ be the product of the maximal such attained prime powers on this curve, and let $L_M$ be their maximum. Write

$$
 J_* = 66^3=287496,\qquad j_0=1728,\qquad
 X=\frac{J-J_*}{J-j_0},\qquad d=\operatorname{sf}(-3(J-j_0)).

$$
The two differences are nonzero, since both invariants are CM. Use the original curve, with no rational Mordell rank, cubeclass or ray-splitting hypothesis. Define

$$
 \mathcal C(J)=
 \{q\ge5\ {\rm prime}:(3/q)=-1,\ v_q(J-J_*)>0\ {\rm odd}\}.

$$

**Theorem.** There is a two-place formula

$$
          (-1)^{|\mathcal C(J)|}=(3,X)_2(3,X)_3.                    \tag{1}

$$
For each $q\in\mathcal C(J)$, all Eisenstein-Cartan levels satisfy the following tests.

* If $q=5\bmod12$, let $a_q^*$ be the integral trace of the fixed curve $A_*: y^2=x^3-6x^2+x$ over $\mathbf F_q$. It is $2\bmod4$, and $2P_M\mid a_q^*$. In particular $q\ge P_M^2$.
* If $q=7\bmod12$, take a generator $\pi\in\mathcal O_M$ of either prime above $q$ and let
  
$$
                   t_q=(\pi^6-\bar\pi^6)/\sqrt{-3}.
  
$$
  This is a nonzero rational integer, well-defined up to sign, and $P_M\mid t_q$. For each $p^h\mid P_M$, with $p^h$ an attained prime power, some $\zeta\in\mu_6$ satisfies $\pi-\zeta\bar\pi\in p^h\mathcal O_M$. In particular $4q\ge L_M^2$. The unit may depend on $p$ and is not chosen independently to manufacture a global comparison.

Consequently all these primes are genuine positive contacts of the same rational $J$, and none is an original pole. If $\mathcal C(J)\ne\varnothing$, $P_M$ divides the gcd of the nonzero integers $a_q^*/2$ and $t_q$, taken over the two respective parts of this set. If (1) is negative, the reduced numerator of $J-J_*$ has an odd prime factor at least $L_M^2/4$, of odd valuation. An unbounded shifted numerator still permits an isolated large $p$.

In particular, (1) is negative whenever $d$ is even and either $v_3(J-1728)<6$ or $d$ is a square in $\mathbf Q_3^\times$. The [original Hilbert pole theorem](R2119-an-odd-set-of-original-poles-from-the-local-squareclasses-at-two-and-three.md) already forces an odd set of denominator primes in the even-$d$, three-adic-square case. The present odd set is disjoint from all of them and occurs at a different, fixed CM value. Thus the same input must pass both the Tate congruences at those poles and the ordinary Gaussian or Eisenstein norm tests above. These keep their full force for unbounded positive $1728$-contact support. No bound on the number of poles is needed.

## 1. An odd set of shifted numerator primes

The earlier Hilbert pole theorem proves that if $q\ge5$ and $(3/q)=-1$, then $v_q(J-1728)$ cannot be positive and odd. This is a condition on the actual Cartan group. In particular it applies to every such $q$ at once. At a true pole the two terms $J-J_*$ and $J-1728$ have the same negative valuation. At any other $q$ where $3$ is a quadratic nonresidue their valuations are both nonnegative, with the latter even. Consequently $v_q X$ is odd at exactly the primes in $\mathcal C(J)$ among these nonresidues. This also handles $q=7$, where the reductions of the two fixed invariants coincide. For odd $q\ne3$ we have $(3,X)_q=(3/q)^{v_qX}$, and the archimedean symbol is $+1$. Quadratic Hilbert reciprocity over $\mathbf Q$ now proves (1).

For the stated even-$d$ case, the same dyadic theorem gives $J=64u$ with $u\in\mathbf Z_2^\times,\ u=5\bmod8$, and all the Eisenstein coefficients are $11\bmod12$. Thus $v_2(J-1728)=7$ with unit part $1\bmod4$, whereas $v_2(J-J_*)=3$ with unit part $3\bmod4$, since $J_*/8=33^3=1\bmod4$. Hence $v_2X=-4$ and its odd unit is $3\bmod4$, so $(3,X)_2=-1$.

At three put $v=v_3(J-1728)$. When $v<6$, the difference of the two fixed invariants is divisible by $3^6$, so $X\in1+3\mathbf Z_3$ without any hypothesis on the squareclass of $d$. The condition $d\in\mathbf Q_3^{\times2}$ says that $J-1728$ has squareclass $-3$, so $v$ is odd and its unit part is $2\bmod3$. The identity

$$
             J_*-1728=2^3\,3^6\,7^2=392\cdot3^6

$$
shows that $X\in1+3\mathbf Z_3$ if $v<6$, including negative $v$. If $v>6$, then $(J-J_*)/3^6=-392\bmod3=1\bmod3$, so $J-J_*$ is a three-adic square. Since $(3,-3)_3=1$, also in this case $(3,X)_3=1$. Equality $v=6$ cannot occur. This proves the claimed oddness. The criterion (1) itself allows all other local rows.

## 2. Actual Frobenius at every forced contact

The fixed curve $y^2=x^3-x$ has three rational nonidentity points of order two and CM by $\mathbf Z[i]$. After translating $x$ by $1$ its equation is $y^2=x^3+3x^2+2x$; its usual quotient by $(0,0)$ is $A_*$. Directly $\Delta(A_*)=512$ and $j(A_*)=287496$. For $q=1\bmod4$ the isogeny preserves the trace, and the full rational two-torsion of the source gives $a_q^*\equiv q+1\equiv2\bmod4$, in particular $a_q^*\ne0$. For $q=3\bmod4$ the trace is zero, directly by pairing $x$ with $-x$ in the character sum of $x^3-x$.

At $q\in\mathcal C(J)$, $q$ is $5$ or $7\bmod12$. The prime $11$, at which $J_*$ reduces to zero, is absent. Except at $7$ the common reduction $J=J_*\bmod q$ is therefore neither 0 nor 1728. The original prime-to-$q$ inertia is scalar of order at most two. For example, on a minimal short model, the two nonzero residues of $J,J-1728$ imply that $v_q(\Delta)$ is divisible by six; its potential good reduction becomes good after at most a quadratic twist. At $7$, if it occurs, $J$ is a unit, $v_7(J-1728)$ is positive and even, and $3\mid v_7(\Delta)$ with $v_7(\Delta)\equiv v_7(J-1728)\bmod2$. Again a good quadratic twist exists. For completeness, if $w=v_q(\Delta)/6$, twisting the short equation by $q^{w\bmod 2}$ makes the discriminant valuation a multiple of 12; since $3v_q(c_4)\ge v_q(\Delta)$ and $2v_q(c_6)\ge v_q(\Delta)$, the needed integral good scaling exists. This works over $\mathbf Q_q$ itself.

If one of the original coefficients with field $M$ were $q$, it would be $2\bmod3$, so $q=5\bmod12$. But its good reduction at the common nonspecial $J_*$ would then have the same geometric isomorphism class as the ordinary Gaussian curve at $q=1\bmod4$. This contradicts potential supersingularity at an original coefficient. Equivalently, the good trace is $\pm a_q^*\ne0$, whereas for $q>3$ supersingularity over $\mathbf F_q$ gives trace zero. All the coefficient levels in question are thus prime to $q$.

When $q=5\bmod12$, it is inert in $M$. The trace of the good quadratic twist is $\pm a_q^*$, because at a nonspecial invariant over $\mathbf F_q$ the only twists are quadratic. Frobenius belongs to the exterior normalizer coset at every original $p^h$ with field $M$, where its trace is zero modulo $p^h$. Multiplying a matrix by a scalar sign has no effect on this vanishing. The same integer is divisible by $P_M$; it is even and $P_M$ is odd. The Hasse bound now gives $P_M\le\sqrt q$.

When $q=7\bmod12$, it splits in $M$. The trace on the good quadratic twist of $E$ is zero, since on the Gaussian side $q=3\bmod4$. At $q=7$ the good reduction has invariant 1728; every such curve in characteristic seven has equation $y^2=x^3+c x$ up to isomorphism and its trace is zero by the same pairing $x,-x$. Take the CM comparison with $B_*:y^2+y=x^3$ at a prime above $q$. The original full-depth theorem for [class-number-one Cartan fields](R2118-full-depth-inertia-and-principal-ideals.md) gives the eigencharacter of the original $p^h$-representation as one orientation of the CM character times a norm-one character $\nu$ of exponent dividing 12. This is the integral finite-order comparison, not an extrapolation from one mod-$p$ trace. The eigenvalues on the chosen good Frobenius are accordingly $\nu\pi,\nu^{-1}\bar\pi$, up to exchanging the orientation or a common sign, where $\pi\bar\pi=q$. Using any generator of the chosen prime ideal instead changes $\pi$ by a sixth root of unity. The comparison may be applied to the good quadratic twist, or one may choose a lift realizing the same good trace on the original curve; either procedure gives zero. Thus $\pi\equiv-\nu^{-2}\bar\pi\pmod{p^h}$, with the new unit corrected by the square of the generator-change factor if needed. All sixth roots in the unramified coefficient ring are reductions of the six actual units of $\mathcal O_M$, since $p>3$ is inert. This gives the asserted congruence with a global $\zeta$.

The ideals $(\pi)$ and $(\bar\pi)$ are distinct, so $\pi-\zeta\bar\pi\ne0$. Its positive integer norm is a multiple of $p^{2h}$ and at most $4q$. Raising the congruence to the sixth power also gives $P_M\mid t_q$, because $\sqrt{-3}$ is a unit at every such $p$, and the difference of conjugates of an Eisenstein integer is an integral multiple of $\sqrt{-3}$. This proves all assertions. In particular $7$ cannot actually be in the resulting set when $P_M>1$, as $4\cdot7<37^2$.


There is a common-sign refinement of the $7\bmod12$ test. Use the fixed orientation and reference $B_*$ in the [simultaneous angle theorem](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md). The characters $\nu_{p^h}^6=\theta$ coincide across all these levels. Fix one Frobenius above $q$; their sixth and fourth powers are unramified there, since the original local good twist differs only by a quadratic sign. For the CM character's generator $\pi$ of this prime, the preceding congruence yields simultaneously

$$
               P_M\mid \pi^3+\theta(\mathrm{Frob}_q)\bar\pi^3
               \quad\hbox{in }\mathcal O_M .

$$
The sixth power of a CM unit is one, so any other generator gives the same divisibility. At a fixed $q$, the common cube $\zeta^3=-\theta(\mathrm{Frob}_q)$ leaves at most three possible values of $\zeta$. If $C$ is the upper bound on the number of distinct cubic characters in the simultaneous angle theorem, there are at most $D=\min(3,C)$ values, because $\zeta^2=\nu^{-4}$ and its cube determine $\zeta$. For each group of levels using a fixed $\zeta$, their product divides $\pi-\zeta\bar\pi$ in $\mathcal O_M$, giving

$$
               4q\ \ge\ \max\{L_M,P_M^{1/D}\}^{\,2}.

$$
When all the actual cubic angles coincide the same reasoning instead gives $4q\ge P_M^2$, also in the $7\bmod12$ row.

On the even-$d$ branch there is a further common quadratic check at every prime in this set. Each actual coefficient is $p=11\bmod12$. In the $5\bmod12$ row, write the Frobenius on the fixed Gaussian curve as the Gaussian integer $a+bi$, of norm $q$; the trace congruence implies $p\mid a$, so $q$ is a nonzero square modulo $p$. In the $7\bmod12$ row the good trace zero Frobenius is inside the nonsplit Cartan at $p$ because $q$ splits in $M$. A nonscalar trace-zero Cartan element has irreducible polynomial $T^2+q$ over $\mathbf F_p$. Thus $(-q/p)=-1$; as $p=3\bmod4$ this again gives $(q/p)=1$. Every prime in the forced set therefore splits in each $\mathbf Q(\sqrt{-p})$, with no choices between the two residue classes.


## 旧范围与未付量词

本条不把 $p\equiv8\bmod9$、$[J]=[p]$ 或 $[p^2]$ 的 Eisenstein 支重计为新大素数覆盖。[R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md) 已控制这类共同三次域：当 $9\mid p+1$ 时原旋转三商在 $p$ 外未歧，反圆分 Kummer 类降为有理类，只有 $p$ 的非零三次赋值，故旋转域是 $M(\sqrt[3]p)$；上述 $J$ 类即使二分域任变仍满足它的共同域前件。这里保留的主定理不加这些旧受控前件，而允许全部实际三次根基和任大的正奇 $1728$ 接触支持。

所迫素数可以随 $J$ 任意大，移位分子的高度也未有一致上界。因此一次或任多次强制大接触仍不等于绝对 $p$ 界；一般无界移位分子继续在全局缺口中。

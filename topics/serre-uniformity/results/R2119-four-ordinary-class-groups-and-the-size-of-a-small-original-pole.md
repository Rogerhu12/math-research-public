# Four imaginary quadratic fields of the original invariant and the cost of a near-minimal true pole

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `752e1019d2cdc33eb683f0d25134c6a501892f3d`；root 全文审读并精确重算十六个类数，height 独审类群部分，global 独审整模数计数。结论适用同一原曲线的全部选定原层，其实际二次商域可不同。


Let $E/\mathbf Q$ be non-CM with nonintegral $J=A/B$ in lowest terms, $B>1$. Choose any nonempty set of the actual exceptional primes $p>37$, at one genuinely attained nonsplit Cartan-normalizer depth $p^{h_p}$ each, and put $P=\prod p^{h_p}$. No common quadratic quotient is assumed. Each true pole $q\mid B$ is prime to $2P$, has $P\mid v_q(B)$ and has $J\in\mathbf Q_q^{\times P}$. For each $p^{h_p}\parallel P$, $q\equiv1$ or $-1\bmod p^{h_p}$ according to splitting in its genuine field $K_p$. These are the original local conclusions of §1 of the [ordinary ideal-class theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md); for the interior case use the full Tate local group on its primitive line, and for the exterior case the full zero trace and the invertible powering on residue units.

Let $A_2$ be the unique integer $0<A_2<B$ with $2A_2\equiv A\bmod B$. It exists because $2\nmid B$, and $(A_2,B)=1$. For $i=0,1,2,3$ put

$$
 D_i=(A_2+iB)(A_2+(i-4)B)<0,\qquad F_i=\mathbf Q(\sqrt{D_i}).
                                                                         \tag{1}

$$
All are imaginary quadratic fields, even if the positive magnitude happens to be a square. Define a single divisor of $P$ and a positive group order at each true pole by

$$
 d_q=\operatorname{ord}_{\mathbf F_q^\times/\mathbf F_q^{\times P}}(2),
 \qquad D=\operatorname{lcm}_{q\mid B}d_q .
                                                                         \tag{2}

$$
Here $D$ denotes an integer obtained solely from the actual poles and attained modulus. All four $F_i$ are quadratic fields obtained by the four translates in (1).

**Theorem.** For every $i$ there is a distinguished ideal class $b_i$ of $F_i$, determined up to inversion, whose order divides $P$ and is divisible by $D$. In particular $D$ divides $\gcd(P,h(F_0),h(F_1),h(F_2),h(F_3))$. If $D>1$ the fields are linearly disjoint as squareclasses, their compositum $K$ has degree $16$, and

$$
                              (\mathbf Z/D)^4\ \hookrightarrow\
                                     \mathrm{Cl}(K).                    \tag{3}

$$
These are ordinary ideal class groups. The theorem applies even when $J$ is negative or is greater than $1728$, when $J(J-1728)$ is already a rational square, and when $2,3$ have any of the allowed integral local values. None of the four fields is allowed a varying set of omitted primes.

For each $q\mid B$ put $P_+(q)=\gcd(P,q-1)$ and $P_-(q)=P/P_+(q)$. They are the whole products of the individual positive and negative layers, so $P_-\mid q+1$. There is an exact ordinary integer divisibility and a size inequality

$$
         q\mid 2^{\,a_q d_q}-1,\qquad a_q=(q-1)/P_+(q),\qquad
         d_q>\frac{P_+(q)\log_2 q}{q-1}
                \ \ge\ \frac{P\log_2 q}{q^2-1}.                       \tag{4}

$$
In particular if some true pole has $q^2-1\le P\log_2 q$, or if some true pole split in every selected $K_p$ has $q-1\le P\log_2 q$, then (3) holds with $D>1$. At least one actual prime on the positive side of that pole divides all four ordinary class numbers. If instead the right side of (4) exceeds a larger integer $H$, their common divisor is larger than $H$. This conclusion requires no advance assumption about whether two is a power modulo any specified true pole.

## 1. The four classes and independence

Put $t_i=(A_2+iB)/B$. The element $u_i$ satisfying

$$
                              u_i+u_i^{-1}=2-t_i

$$
lies in $F_i$, since the polynomial discriminant is $D_i/B^2$. Its norm is one. At every finite prime outside $B$ both roots are integral units. At every $q\mid B$ the rational value $2-t_i$ has negative valuation $-v_q B$. Its two roots are in $\mathbf Q_q$ by Hensel's lemma on $z^2-z+(2-t_i)^{-2}$, whose two residual roots are simple even in residue characteristic two. The unique negative branch of $u_i$ defines a place $\mathfrak q_i$ of $F_i$. Let

$$
       \mathfrak b_i=\prod_{q\mid B}
                        (\bar{\mathfrak q}_i/\mathfrak q_i)^{v_q(B)/P}.

$$
The full fractional ideal of $u_i$ is $\mathfrak b_i^P$. On the negative branch the ratio $u_i/(2-t_i)$ is a principal unit. The scaled variable differs from $J/2$ by a rational number integral at this odd pole: $t_i=(J-a_i)/2$ where $a_i=(A-2A_2)/B-2i$ is an integer. Thus $(2-t_i)/(-J/2)=1-(a_i+4)/J$ is a principal unit at $q$. Since $q\nmid P$ these principal units are $P$th powers, and $J$ itself is a local $P$th power. We get

$$
                             [u_i]_{\mathfrak q_i}=[2]^{-1}.

$$
The sign is a $P$th power. Consequently the class $[\mathfrak b_i]$ has order $b_i^{\rm ord}\mid P$, and taking a generator of $\mathfrak b_i^{b_i^{\rm ord}}$ proves $d_q\mid b_i^{\rm ord}$ for every $q$. Indeed the complementary global unit of the imaginary quadratic field is a $P$th power. This argument uses the original leading Tate parameter at the pole as well as its valuation. It proves the first claim.

The eight nonzero integers $A_2+jB$, $-4\le j\le3$, are coprime to $B$. A prime dividing two of them divides $|j-j'|\le7$. Thus any odd ramified prime bigger than seven in $F_i$ is unramified in the other three. If $F_i$ had no such prime its squarefree radicand would be $-n$, $n\mid210$. All sixteen of these imaginary quadratic fields have class numbers at most eight, as follows from reduced primitive positive binary quadratic forms. In increasing order of the squarefree $n$, the pairs $(n,h)$ are

$$
 (1,1),(2,1),(3,1),(5,2),(6,2),(7,1),(10,2),(14,4),
 (15,2),(21,4),(30,4),(35,2),(42,4),(70,4),(105,8),(210,8).

$$
For an integer certificate set $\Delta=-n$ if $-n=1\bmod4$, and $\Delta=-4n$ otherwise. For $1\le a\le\sqrt{|\Delta|/3}$ and $-a\le b\le a$ count those with $c=(b^2-\Delta)/(4a)$ integral, $a\le c$, $\gcd(a,b,c)=1$, and $b\ge0$ when $|b|=a$ or $a=c$. This is exactly the usual reduced-form enumeration and gives the displayed numbers. If $D>1$ it has a prime divisor greater than $37$. None of these fields is therefore possible. Each of our four quadratic squareclasses has its own odd prime with odd valuation, proving their independence.

Let $K$ be their compositum. Extension of ideals sends the subgroup of order $D$ in $\langle[\mathfrak b_i]\rangle$ injectively into $\mathrm{Cl}(K)$: applying relative norm raises a class of $F_i$ to the eighth power, which is invertible on this subgroup. The nonidentity automorphism of $F_i/\mathbf Q$ acts on its ideal classes by inversion. Choose the automorphism of $K$ that conjugates $F_i$ while fixing the other three. Applying it to any product relation and dividing the result by the original relation squares the term from $F_i$ and removes the others. Since $D$ is odd that term must be the identity. Do this for each $i$ to obtain (3).

## 2. A small true pole forces a class or a sparse list of whole moduli

The finite group $\mathbf F_q^\times$ has order $q-1$. Its subgroup of $P$th powers has order $a_q$. The point $2^{d_q}$ lies in this subgroup by definition, which gives the divisibility in (4). Since $2^{a_qd_q}-1$ is a positive multiple of $q$, $a_qd_q>\log_2 q$. Finally $q+1\ge P_-$ gives $a_q\le (q^2-1)/P$, yielding the second inequality. A nontrivial $d_q$ only contains primes from $P_+(q)$ because the residue unit group has no prime from $P_-(q)$. This proves all the specified lower bounds; in particular poles inert in all the selected fields cannot by themselves witness a positive-side class.

The same integer divisibility counts possible *values* of the entire realized $P$, independent of how many original curves have this value. Fix $X\ge 3$, $A,H\ge1$. Among $X\le P\le2X$ admitting some true pole split in every selected field with $q\le A P$ and with $D\le H$, their number is at most

$$
                      \frac{\log 2}{\log X}
                      \left(\sum_{a\le A} a\right)
                      \left(\sum_{b\le H} b\right)
                      \ll A^2H^2/\log X.                               \tag{5}

$$
Indeed $1\le a=(q-1)/P\le A$, $1\le b=d_q\le H$, $q\ge X+1$ and $q\mid 2^{ab}-1$. At most $ab\log2/\log X$ such distinct primes divide this fixed integer, and then $P=(q-1)/a$ is determined. Repetition between pairs only increases the upper bound. Thus the assumption $D\le H$ may for instance be replaced by the entirely ordinary bound $\gcd(P,h(F_0),h(F_1),h(F_2),h(F_3))\le H$. There is no bound on the discriminant of the original Cartan field, the number of poles or the size of any conductor of an auxiliary modular form. For fixed $A,H$ (5) eventually becomes zero.

For arbitrary combinations of splitting signs, fix $Y\ge2$. Among the same dyadic $P$ admitting some $q\mid B$ with $q\le Y$ and $D\le H$ the count is, for $Y^2\ge X$ and every $\epsilon>0$,

$$
                     \ll_\epsilon
                 (Y^2/X)^2 H^2\,Y^\epsilon/\log X .                   \tag{6}

$$
There are none if $Y^2<X$ since $P\mid q^2-1$. In (4) take $a=a_q\le Y^2/X$ and $b=d_q\le H$. Now $q^2>P$ gives $\log q>\tfrac12\log X$. Having found a prime divisor $q$ of $2^{ab}-1$, one must have $P_+=(q-1)/a$, while $P_-$ divides $q+1$. There are at most $\tau(q+1)\ll_\epsilon Y^\epsilon$ possibilities. Summing the same elementary number-of-prime-divisors estimate proves (6). The divisor-function bound with fixed $\epsilon$ is effective. For example (5) gives $o(X)$ when $A H\le X^{1/2-\epsilon}$, and (6) gives $o(X)$ for $Y\le X^\theta$, $H\le X^\sigma$ and $2\theta-1+\sigma<1/2$. The count concerns actual moduli passing the stated ordinary-class bound or the indicated local-order bound. Without either bound (4) and (3) still give the forced ordinary class subgroup at a sufficiently small pole.

The four shifts give specific fields and ideals for actual original $J$; no assertion about typical class groups or likely power residues is used. The case of growing common class numbers or large poles continues to be allowed.


## 核验与剩余量词

root 对 $n\mid210$ 的全部十六个正平方自由数，按正文约化条件逐项枚举本原正定二元型，所得类数顺序为 $1,1,1,2,2,1,2,4,2,4,4,2,4,4,8,8$。四个二次类中每一个必须有自己独占的奇素数，因而确得次数十六；理想延拓的核由相对范数限制为八挠，再用四个不同的符号作用证明四个奇阶循环子群直积注入。局部整数指数采用 $a_q=(q-1)/\gcd(P,q-1)$，保留真实分裂与惰性层的整个幂次。式 (5)–(6) 只计不同的已实现模数值；它们不计原曲线的密度，也不为变化的普通类数提供上界。即使四个类数均增长，所有必要条件仍可同时成立，故本结论没有达到绝对异常素数界。

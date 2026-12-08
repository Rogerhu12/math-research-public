# A forced ordinary prime of the original shifted contact at every retained $1\bmod4$ layer

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。冻结源 blob `99f020b1935bd41de6eb3734ac86605135d3c558`；root、height、global 全文复核。本结论在同一原 $J-1728$ 的真实正接触中，强制存在特定分裂符号、精确层数和奇半接触阶的素数。


Assume the exact original CM comparison in one of the four fields $k=\mathbf Q(\sqrt{-d})$ for $d=19,43,67,163$. Thus the original non-CM invariant $J$ has a pole, $N\ge41$ is the gcd of its actual pole orders, all prime divisors of $N$ are inert in $k$, and on a rational common twist the original $E_0$ and the fixed maximal-order CM curve $A_0$ have $E_0[N]\simeq A_0[N]$. Use the semistable normalization and true inertia at $d$ of [the seven-field comparison](../results/R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md). Suppose $0<J<1728$. Choose any product $P$ of actual original layers at primes greater than $37$ dividing $N$, at most one factor per prime, and let $b\mid P$ be the order of the actual signed pole ideal class in the imaginary quadratic field $F=\mathbf Q(\sqrt{J(J-1728)})$ as in [the ordinary pole-class theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md). Set $m=P/b$. This construction uses no extra Cartan containment at $m$ beyond the actual comparison at $N$.

**Theorem.** For every $p\mid m$ with $p\equiv1\bmod4$ and every $1\le j\le v_p(m)$, there is a rational prime $r_{p,j}$, different for every pair $(p,j)$, with

$$
 \begin{gathered}
 r_{p,j}\equiv1\bmod4,\qquad \chi_k(r_{p,j})=-1,\qquad
 r_{p,j}\equiv \chi_F(r_{p,j})\pmod{2p^j},\\
 v_{r_{p,j}}(J-1728)\equiv2\bmod4,\qquad
 r_{p,j}\ge N^2/4.                                                     \tag{1}
 \end{gathered}

$$
It is a genuine good prime for both curves. On the actual original fibre $E_0$ it is ordinary of invariant $1728$, with nonzero trace divisible by the *whole* original $N$, while the fixed companion has trace zero there. The prime has a sum-of-two-squares representation $r=x^2+y^2$ with $2x$ equal to that actual trace. If the normalized $\Delta_{E_0}$ has rational squareclass $-d$ (in particular on the even pole-gcd branches of the standard five-field record), also $r_{p,j}\equiv-\chi_{-3}(r_{p,j})\bmod 2p^j$, where $\chi_{-3}$ is the quadratic character of $\mathbf Q(\sqrt{-3})$.

Consequently the number of distinct ordinary shifted-contact primes satisfying the first two signs and the valuation and lower bound in (1) is at least $\sum_{p\mid m,\ p\equiv1(4)}v_p(m)$. Their product divides the radical of the numerator of the original $J-1728$. If there is no such contact, the product of all $p^{h_p}\parallel P$ with $p=1\bmod4$ divides the one class order $b$. This condition allows arbitrarily many true poles and arbitrarily many positive contacts of other types. It does not assume that $N$ is even.

## 1. Local endpoints and the quadratic residue of a primitive factor

Here $v_2 J\ge12$ and $v_3J=3$ by the true supersingular good reductions at $2,3$ in the four rows. Thus there is a genuine norm-one $z\in F^\times$ with $u=z^m$, $u+u^{-1}=2-J/432$. Write $s=z+z^{-1}=a/c$ in lowest terms with $c>0$. The only rational primes dividing $c$ are true poles: if $z$ has negative valuation its inverse has positive valuation and vice versa, and away from the true poles both are units. At a pole one branch of $u$ has negative valuation, so $z$ does also and $s$ is nonintegral. In particular $2,3,d$ and all primes dividing $N$ are prime to $c$. The latter assertion uses potential good reduction at the original coefficient primes; at small primes dividing $N$ the absence of a pole also follows from the full comparison, as stated in [the seven-field theorem](../results/R2119-exact-cm-torsion-from-one-unmarked-class-number-one-cartan-prime.md). Alternatively $q\mid N$ and $q$ a pole would give $q\equiv-1\bmod N$ when $q$ is inert, impossible.

At each place over two, $u$ reduces to $1$ because $u+u^{-1}$ reduces to zero in characteristic two. The order of the residual unit group of a quadratic field over $\mathbf Q_2$ is $1$ or $3$, prime to $m$, so $z$ also reduces to $1$ and $s\equiv2\bmod2$. To see the stronger $s\equiv2\bmod4$, use the polynomial identity

$$
 2-T_m(s)=(2-s)\prod_{1<n\mid m}\Psi_n(s)^2,\qquad
               T_m(Z+Z^{-1})=Z^m+Z^{-m},                              \tag{2}

$$
where $\Psi_n$ is the monic minimal polynomial of $\zeta_n+\zeta_n^{-1}$. Each $\Psi_n(2)=\Phi_n(1)$ is odd for $n>1$ odd; $\Phi_n$ denotes the usual cyclotomic polynomial. Hence $v_2(2-s)=v_2(J/432)\ge8$.

At $d$ the reference has tame order-four geometric inertia, which is faithfully read on original $E_0[p_0]$ for any true $p_0>37$ under the normalized comparison; $p_0\ne d$ because $p_0$ is inert in $k$. Thus the original is potentially good with an automorphism of order four on its special fibre of characteristic $d>3$, forcing $J\equiv1728\bmod d$. Indeed potentially multiplicative inertia, after its unipotent dies modulo $p_0$, has only scalar signs and cannot supply that element. We conclude $u\equiv-1$ at every place of $F$ over $d$. Every $p\mid m$ is prime to $d^2-1$: the largest prime factors of the four numbers $d^2-1$ are respectively $5,11,17,41$, and in the last case $-163\equiv1\bmod41$, so $41$ is split in $k$ and excluded. Because $m$ is odd, $z\equiv-1$ there; thus $s\equiv-2\bmod d$.

Fix $p,j$ as in the theorem, $n=p^j$, and put

$$
    f=\varphi(n)/2,\qquad Q=c^f\Psi_{2n}(a/c)\in\mathbf Z .

$$
It is nonzero because $z$ is not a root of unity. The number $f$ is even since $p=1\bmod4$, and the endpoint values are

$$
       \Psi_{2n}(2)=\Phi_{2n}(1)=1,\qquad
       \Psi_{2n}(-2)=(-1)^f\Phi_{2n}(-1)=p .

$$
As $s\equiv2\bmod4$ and $c$ is odd, this gives $Q=1\bmod4$. At $d$, $(Q/d)=(p/d)=-1$: the power $c^f$ is a square unit, $s\equiv-2$, and the quadratic character of discriminant $-d$ is $(\,\cdot\,/d)$ since $d=3\bmod4$. In particular $d\nmid Q$. For the real field $\mathbf Q(\sqrt d)=k\mathbf Q(i)\cap\mathbf R$ put $\chi_{4d}$ for its quadratic character. Quadratic reciprocity, valid also when $Q<0$ since this character is even, yields

$$
                           \chi_{4d}(Q)=-1.                             \tag{3}

$$
For example if $Q<0$ then $|Q|=3\bmod4$, $(|Q|/d)=-(Q/d)$ and the additional reciprocity sign is $-1$, as required. Thus some prime $r\mid Q$ has odd $v_r(Q)$ and $\chi_{4d}(r)=-1$.

## 2. The same prime gives the original order and the full CM trace discrepancy

Since $Q$ is a homogeneous monic polynomial evaluated at coprime $a,c$, every prime of $Q$ is prime to $c$. At a prime $r\nmid2n$ of $Q$, the two roots of $T^2-sT+1$ have exact order $2n$ in the residue field: lift the relation defining $\Psi_{2n}$ to a root of the separable polynomial $T^{2n}-1$ modulo $r$. This excludes $r=3$ directly since a root in the quadratic residue algebra there has order at most eight. The prime $r=p$ cannot divide $Q$ either. The homogeneous factorization

$$
  c^m(2+T_m(s))=(2c+a)\prod_{1<v\mid m}\Psi_{2v}(a,c)^2

$$
would then force positive $v_p(J-1728)$, since $p>37$ and $p\nmid c$. At this coefficient $E_0$ has supersingular good reduction while $j=1728$ is ordinary in characteristic $p=1\bmod4$. This contradiction excludes $p$. At any remaining $r\mid Q$ the two trace roots are distinct because their order exceeds two, so $r$ is unramified in $F$ and the order divides $r-\chi_F(r)$. In particular $r\ge2n-1>37$ and is a true positive contact of $J-1728$. A rational prime can serve only one pair $(p,j)$ by its exact order. These arguments apply in particular to the odd valuation prime selected in (3).

Because $\chi_{4d}=\chi_k\chi_{-4}$, precisely one of the fields $k,\mathbf Q(i)$ splits at $r$. We claim that $r$ cannot be split in $k$ and inert in $\mathbf Q(i)$. In that orientation $A_0$ is good ordinary and $E_0$ is good supersingular with $j=1728$ in characteristic $r=3\bmod4$. Both are good here because $r\nmid2d$ and it is not a true pole. The degree-one supersingular trace is zero. Hence the Frobenius at $r$ on the original $E_0[p]$ has trace zero, determinant $r$, and is interior because $r$ splits in the actual field $k$. But $r=\pm1\bmod p$ from the root order. As $p=1\bmod4$, $-r$ is a nonzero square in $\mathbf F_p$. The polynomial $T^2+r$ has two distinct rational roots; no element of the nonsplit Cartan has this characteristic polynomial. The chosen orientation is impossible.

Thus $r$ is inert in $k$ and split in the Gaussian field. If $r\mid N$, it exceeds $37$ and would itself be a genuine exceptional coefficient with supersingular good reduction; this contradicts the ordinary $j=1728$ at $r=1\bmod4$. Therefore $r\nmid N$. The fixed CM curve has zero trace there, and the original ordinary trace $a_r(E_0)$ is nonzero, with $N\mid a_r(E_0)$ by the full torsion comparison. The inequality $2\sqrt r\ge |a_r(E_0)|\ge N$ follows. The ordinary special fibre has Gaussian CM since its origin-preserving automorphism group contains an element of order four. Its Frobenius of norm $r$ is $x+iy$ with $x,y\in\mathbf Z$ and $2x=a_r(E_0)$. As $r\ge N^2/4>N$, it divides no other index factor in $m$. At this prime $v_r(z^n+1)=v_r(Q)$ by the simple factorization of $\Phi_{2n}$, or by (2)'s shifted analogue: among the integral factors only $\Psi_{2n}$ vanishes since $r\nmid2m$ and the exact order is $2n$. Consequently $v_r(J-1728)=2v_r(Q)=2\bmod4$ as asserted.

Finally, the identity $J(J-1728)=c_4(E_0)^3c_6(E_0)^2/\Delta_{E_0}^2$ identifies $F$ with $\mathbf Q(\sqrt{c_4(E_0)})$. If $\Delta_{E_0}$ has squareclass $-d$, at this good prime $J\equiv1728\bmod r$ gives $(c_4(E_0)/r)=(J\Delta_{E_0}/r)=(-3d/r)$. With $r$ inert in $k$ and $r=1\bmod4$ this is $-\chi_{-3}(r)$. This proves the last optional refinement in (1). All the conclusions refer to actual good prime traces and valuations of the one original $J$. They allow all retained levels to be lost in a large ordinary pole class; they impose no general upper bound on its order.


## 核验与未覆盖范围

root 逐项核验 $d^2-1=360,1848,4488,26568$，其大于 $37$ 的唯一候选因子为最后一项的 $41$，而 $-163\equiv1\pmod{41}$ 已由原惰性条件排除。$Q$ 可以为负；使用实二次域的偶字符保留符号后，仍从 $Q\equiv1\pmod4$ 与 $(Q/d)=-1$ 得到同一个奇估值素数。精确阶论证先单独排除 $r=p$，再排 $r\mid N$，没有把简单的多项式因子关系误当作自动 primitive。排除错误的分裂方向使用原非分裂 Cartan 不含具有两不同有理特征根的元素，随后才使用实际全 $N$ 比较和 Hasse 界；得到的 $v_r(J-1728)\equiv2\pmod4$ 与 $N\mid a_r(E_0)$ 确实属于同一个素数。本结论不依赖 BHV 定理来保证负字符因子存在；该存在性来自固定两端的二次剩余符号。没有控制的部分仍是原普通极点类阶以及允许任意大的这些正接触。

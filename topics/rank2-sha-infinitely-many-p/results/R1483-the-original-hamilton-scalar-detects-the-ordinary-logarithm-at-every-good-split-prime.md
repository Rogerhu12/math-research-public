# R1483 — 每个良好分裂素数上原Hamilton标量对普通对数的真实检测

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-logarithm-from-the-original-scalar-hamilton-product-at-every-good-split-prime.md)。以下保留全部证明正文。

# The ordinary logarithm from the original scalar Hamilton product at every good split prime

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and retain the integral coordinate $w=s(f-\bar f)/(2\delta)$ of the quaternionic vector for $\pi_{300}$ with its full old toric character $\Omega$ for $E_{225},E_{400}$. Put $q=x+by$, $b^2=-2$, $ba=\bar a b$. On the primitive Hurwitz generators $\mathcal P(N)$ of reduced norm $N$ put $W(q)=w((q^{-1})^{\mathrm{old}})$, and use
$$
 qT=\frac{xT-2\bar y}{yT+\bar x},\qquad
 V_N=\prod_{q\in\mathcal P(N)}(q\infty)^{W(q)}\in K^1,\qquad
 F_N(T)=\prod_{q\in\mathcal P(N)}(qT)^{W(q)} .
$$
All indices are prime to $30$. The scalar is the original marked product at $T=\infty$. Elements on $K^\times$ or $bK^\times$ have zero original weight. Each right ideal has all its $24$ generators. At split primes on the full old ray one can compare the scalar and generic logarithms without losing a depth, by the two coordinate involutions in [the full-ray scalar comparison](../notes/2026-12-09-one-scalar-hamilton-product-at-the-original-supersingular-and-ordinary-reductions.md). We prove the comparison for **every sufficiently large split prime**, including those at which $V_N$ itself can have a nonzero valuation. The additional factor has bounded degree independent of the prime and has a nonzero response at the original ordinary unit root.

Choose $p=\pi\bar\pi$ split in $K$ and mark $\pi$. Write $v=v_\pi$, $v(p)=1$, and suppose $p>5$ is good. All congruences of rational functions use the Gauss valuation on $\mathbf Q_p(T)$. The embedding of $K$ and all its multiplicative values is the marked one. For nonzero $L,L'$ write $L\doteq_a L'$ to mean $L/L'\in1+p^a\mathcal O_{\rm Gauss}$. This imposes equality of the two valuations; it makes sense also for nonunits. Choose a normal congruence subgroup of the product of all old maximal compact groups in the right level of the finite table (with rational center acting trivially). Its finite quotient may be taken simultaneously for $f,\bar f$. Let $e$ be its exponent. Since every generator $\pi$ at a good prime is an old unit, $t=\pi^{\rm old}$ has $t^e$ in this normal subgroup. In particular $w(t^{-j}g)$ is periodic in $j$ of period dividing $e$ for **all** old unit arguments $g$: by normality $t^{-e}$ can be moved to their right. The number $e$ depends only on the fixed old marking. Let $\epsilon_\pi$ denote the toric eigenvalue for right translation by $t^{-1}$ on $f$, and set $s_p=\epsilon_\pi+\epsilon_\pi^{-1}\in\mathbf Z$. In general $t^{-1}$ acting on the *left* of the old argument cannot be replaced by this eigenvalue.

Fix a positive $M$ prime to $30p$. For $m\ge1$ let $C_m^\infty$ be the product for $V_{p^m M}$ restricted to the generators whose first target direction modulo $\pi$ has nonzero finite slope. Let $H_m(T)$ be the corresponding product at the generic input $T$. For $d\ge1$ define the following nonzero rational numbers:
$$
 E_d^{(j)}
 =\prod_{\substack{q=x+by\in\mathcal P(p^dM)\\
          x,\ y,\ \bar x,\ \bar y\ {\rm units\ at}\ \pi}}
       \left(-\frac{Nx}{2Ny}\right)^{w(t^{-j}(q^{-1})^{\rm old})},
 \qquad
 B_M^{(j)}
 =\prod_{\substack{q=x+by\in\mathcal P(M)\\
             \bar x,\bar y\ {\rm units\ at}\ \pi,\ xy\ne0}}
       \left(-\frac{Nx}{2Ny}\right)^{w(t^{-j}(q^{-1})^{\rm old})}.
$$
The latter is allowed to have nonzero valuation. Both are $e$-periodic in the superscript. On the support in $E_d^{(j)}$ all four entries are units, and
$$
       -\frac{Nx}{2Ny}=1-\frac{p^dM}{2Ny}\equiv1\bmod p^d.
$$
Thus $E_d^{(j)}\in1+p^d\mathbf Z_p$ for every $j$ and for every $M$ as above.

## Comparing the two inputs

For every $m\ge1$ there is a multiplicative comparison
$$
 \frac{C_m^\infty}{H_m(T)}
      \doteq_m B_M^{(m)}\prod_{d=1}^{m-1}E_d^{(m-d)} .               \tag{1}
$$
A matrix $q'$ with nonaxial first target line has two possible first columns. If that column is primitive, its two entries are units and $q'\infty$ gives the target slope mod $p^m$. More explicitly $q'T/(q'\infty)=1-p^mM/(x'(y'T+\bar x'))$, whose denominator has Gauss valuation zero. These factors contribute a principal unit of depth $m$ to the quotient.

For the remaining generators let $j\ge1$ be the common valuation of the two first-column entries (the minimum of the two valuations). It is at most $m$, by the determinant and primitivity. Right multiplication by $\pi^{-j}$ gives an integral generator $q=q'\pi^{-j}$ of reduced norm $p^{m-j}M$. At $\pi$ this removes $p^j$ from the first column up to a unit and preserves the second column up to a unit. At the conjugate place integrality follows from the same split matrix description; at all other places $\pi$ is a unit and preserves the local order. The first column of $q$ is primitive and both entries in its second column are units. When $d=m-j>0$ its rank-one reduction makes both entries in the first column units also. When $d=0$ its determinant is already a unit and the first column is primitive automatically. Conversely each matrix in the indicated product for $E_d^{(j)}$ or $B_M^{(m)}$ gives exactly its original generator $q'=q\pi^j$ of this shape. A matrix with $xy=0$ and second column both units cannot occur.

In the two column coordinates, $q'\infty=q\infty$ and $q'T=q((\pi/\bar\pi)^jT)$. The second-column entries are units, $v_\pi(\pi/\bar\pi)=1$, and the determinant of $q$ has valuation $m-j$. Expanding its linear fractional function at zero therefore gives $q((\pi/\bar\pi)^jT)\doteq_m q0$. This leaves $q\infty/q0=-Nx/(2Ny)$. Its full weight is $w(t^{-j}(q^{-1})^{\rm old})$ even when the left translation at the old places changes that weight. Multiplication over all the generators proves (1).

Let $Y$ lower $m$ by one; integral operator coefficients act as powers. For $m>e$, cancel the common factors of (1) at $m$ and $m-e$. In particular the entire possibly nonunit $B_M^{(m)}$ cancels, with its marked unit part. The remaining factors have $d\ge m-e$. This gives
$$
        (1-Y^e)(C^\infty/H)_m\ \in\ 1+p^{m-e}\mathcal O_{\rm Gauss}.
                                                                         \tag{2}
$$
No bound on the size of $M$ is needed. For example the valuation of $C_m^\infty$ itself is the $e$-periodic valuation of $B_M^{(m)}$. For $p$ on the full old ray the additional coordinate involutions cancel even the unshifted exceptional product, which gives the stronger precision in that case.

## The original ordinary moment

Let $D_p(Y)=1-s_pY+Y^2$. The equality of the two left cap recurrences in [the integral comparison](../notes/2026-12-09-an-unpowered-integral-numerator-and-the-two-true-hecke-recurrences-in-the-hamilton-frobenius-criterion.md) applies both to the generic input and to the $\infty$ input:
$$
           D_p(Y)V_{p^mM}=C_m^\infty/C_{m-2}^\infty,\qquad m\ge3 .
$$
For the scalar version, multiplying by $\pi$ or $\bar\pi$ on the left simply scales the value at $\infty$; its exponent on the retained cap is the zero sum of the full old weights. These equalities can first be taken with coefficients in the integral value lattice of $f$, so projecting to $w$ also preserves constants of finite order. From (2) it follows that
$$
 (1-Y^e)D_p(Y)V_{p^mM}
       \ \doteq_{m-e-2}\ (1-Y^e)(1-Y^2)H_m(T),\qquad m\ge e+3.       \tag{3}
$$
In particular the left side is a $p$-unit. Its valuation is zero even when earlier levels of the same tower have nonzero valuations.

Let $\alpha$ be the $p$-adic unit root of $X^2-a_pX+p$, $\beta=p/\alpha$. On the unit first branches the previous ordinary comparison gives
$$
       \log H_m-\beta\log H_{m-1}
          \equiv 24c(M)\alpha^m J_w\pmod {p^m}\quad(m\ge2).
$$
The logarithm kills the constant Teichmüller part; the residual function of $H_m$ is constant at every positive depth. Here $c(M)$ is the full cyclic-sphere eigenvalue on the unchanged form, and $J_w$ uses the original bounded ordinary measure and the test $\mathbf1_{\mathbf Z_p^\times}\log_p t$. In (3) use $\log_p p=0$ when taking logarithms of the scalar factors in the expansion. Applying the stable recurrence and passing to the limit yields
$$
 \lim_{m\longrightarrow\infty}\alpha^{-m}(1-\beta Y)(1-Y^e)D_p(Y)
                \log_p V_{p^mM}
     =24c(M)(1-\alpha^{-e})(1-\alpha^{-2})J_w.                        \tag{4}
$$
Both factors in parentheses are nonzero, since at any complex embedding the unit root has absolute value $\sqrt p$. This proves detection of the actual ordinary logarithm by the original endpoint on the pure tower. The other factors of $M$ are kept unchanged.

For a congruence free of tame residue, put $Q_p(Y)=1-a_pY+Y^2$. The exact generic unit-branch reduction is $B_p^{c(M)P_{m-1}}$, where $B_p$ is the full first-direction product and $P_b$ satisfies $P_b=a_pP_{b-1}-pP_{b-2}$. The unpowered integral comparison proves $Q_p(1-Y^2)H_m\equiv1\bmod\pi$ for $m\ge5$. Consequently
$$
  W_m(M)=Q_p(Y)(1-Y^e)D_p(Y)V_{p^mM}\ \in1+p\mathbf Z_p,\qquad
                 m\ge e+5 .                                          \tag{5}
$$
If $J_w=0$, the same generic comparison has $v(\log H_d)\ge d$ for $d\ge1$. Equations (3) and (5) therefore give
$$
                 v(W_m(M)-1)\ge m-e-4\qquad(m\ge e+5) .              \tag{6}
$$
Conversely if the bounds (6) hold at every sufficiently large depth for $M=1$, then the left side of (4), after also applying $Q_p$, has limit zero. Its right side is multiplied by $Q_p(\alpha^{-1})=(1-p)\alpha^{-2}$, a unit. Thus (6) on the pure tower is equivalent to $J_w=0$. By the [ordinary transfer comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md), a nonzero limit in (4) gives finiteness of $\Sha(E_{225}/\mathbf Q)[p^\infty]$. Equations (4)–(6) do not establish that the limit is nonzero at infinitely many primes. At split primes outside the full old ray the original products at $p$-prime-to indices can still have nonzero valuation.
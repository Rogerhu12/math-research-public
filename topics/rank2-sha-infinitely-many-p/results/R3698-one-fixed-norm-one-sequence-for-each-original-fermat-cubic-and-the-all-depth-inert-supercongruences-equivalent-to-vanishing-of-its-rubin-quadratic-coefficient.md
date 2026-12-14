# R3698 — One fixed norm-one sequence for each original Fermat cubic and the all-depth inert supercongruences equivalent to vanishing of its Rubin quadratic coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md)。以下保留全部证明正文。

# One fixed norm-one sequence for each original Fermat cubic and the all-depth inert supercongruences equivalent to vanishing of its Rubin quadratic coefficient

Let $\omega^2+\omega+1=0$, $K=\mathbf Q(\omega)$, $\delta=\omega-\bar\omega$, and let $q=19$ or $37$. For each $q$ we construct a single sequence $W_q(m)\in K^\times$ of absolute norm one. Its defining products are independent of the study prime, of any local logarithm, of the precision, and of a choice of generator of a wild Galois group. For every sufficiently large inert $p$, vanishing of the **original Rubin quadratic coefficient** at $p$ is equivalent to
$$
 W_q(p^{2t})\equiv W_q(p^{2t-2})\pmod {p^{2t}\mathcal O_{K,p}}
                  \quad\hbox{for every }t\ge1.                          \tag{1}
$$
In particular a violation at a single depth proves finiteness of the whole usual $p$-primary Tate–Shafarevich group for the indicated rank-two Fermat cubic. For the opposite conclusion the necessary supercongruences also hold with every fixed Hecke multiplier prime to $3pq$. The two sequences start at reciprocal powers of one element of $K$.

The [signed definite first-moment theorem](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md) already proves the exact half slope of the raw toric first moment, its relation to the original Rubin coefficient, and its consequence for the usual group. The contribution here is its realization through powers of one globally fixed sequence of explicit elements of $K$ for each original curve, including the exact removal of the tame residue, the extra Hecke multipliers and the common calibration. The positive rational [all-index norm sequence](../notes/2026-12-14-a-fixed-rational-norm-sequence-with-all-index-frobenius-congruences-for-the-original-fermat-digits-and-six-independent-shell-checks.md) has a different kernel and reads the signed extreme first-orbit digit. Its logarithm does not occur in (1).

## Fixed products

Use the definite maximal order $\mathfrak O=\mathcal O_K+\mathcal O_K J$, with $J^2=-1$ and $Jz=\bar zJ$, and all raw quaternions $\beta=a+bJ$ of norm $qm$. At $q$ order the two split components by choosing $\omega\mapsto7$ for $q=19$ and $\omega\mapsto10$ for $q=37$ in the first. The split matrix is
$$\begin{pmatrix}a_1&b_1\\-b_2&a_2\end{pmatrix}.$$
Ignore zero reductions and horizontal kernels. For every remaining kernel, let $t$ be its first coordinate divided by its second. Set $\nu_q(t)=\omega^j$ if $t^{(q-1)/3}$ is the image of $\omega^j$ in the chosen component, and
$$
 e_q(\beta)=\frac{\nu_q(t)-\nu_q(t)^{-1}}{\delta}\in\{0,1,-1\}.
$$
Changing the old orientation replaces the resulting sequence by its inverse. This is the antisymmetric partner to the real cubic origin in the [two genuine old norm-shell tables](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md).

For $m\equiv1\bmod3$ let $\phi(\beta_3^{-1})$ be the level-$27$ old coefficient, normalized by $\phi(1)=1$. It is one if one of $a,b$ is zero modulo $3\mathcal O_K$, and $-1/2$ otherwise. Put
$$
 v(\beta)=\frac{b\bar a}{\bar b a},\qquad
 W_q(m)=\prod_{\beta}v(\beta)^{\,2\phi(\beta_3^{-1})e_q(\beta)}.       \tag{2}
$$
Only the indicated off-axis kernels with nonzero exponent enter. Both coordinates are nonzero there. Define $W_q(m)=1$ for $m\not\equiv1\bmod3$. Every $v(\beta)$ has norm one. Therefore $W_q(m)$ is a unit at every inert prime, even when the individual coordinates $a,b$ have positive valuation. Left multiplication by $\mathfrak O^\times=\mu_6\cup\mu_6 J$ preserves $v$, the kernel and $\phi$: in particular $J$ on the left takes $b/a$ to $-1/\overline{b/a}$. On the right $J$ inverts $v$, exchanges $\nu_q$ with $\nu_q^{-1}$ since the slope goes to its negative inverse, and preserves $\phi$. Right multiplication by $\mu_6$ multiplies $v$ by a sixth root of unity; these units have zero $p$-adic logarithm. The cubic coloring is unchanged by this rotation since $\mu_6$ consists of cubes at both old primes.

Fix $(n,3pq)=1$ and write
$$
 V_t(n)=W_q(p^{2t}n)/W_q(p^{2t-2}n).
$$
Suppose first that $n\equiv1\bmod3$. Removing quaternions divisible by $p$ from (2) gives exactly the product over the primitive ones: $v(p\beta')=v(\beta')$, and both finite weights are unchanged. Each such quaternion is a unit in both its $K_p$ coordinates since $Na+Nb=qp^{2t}n$ and $p$ is inert. This calculation takes place in the fixed field $K$ before any reduction.

## Residue and wild logarithm of the same product

Write $k=2t$. In a split local model at $p$ represent $J$ by $x\mapsto j\bar x$ on $\mathcal O_{K,p}$, with $Nj=-1$. For a primitive quaternion the kernel line modulo $p^k$ has a generator $x$ that is a unit, unique modulo a scalar unit. Consequently its torus coordinate $T=x/\bar x$ satisfies
$$
 T=-j\,b/a\pmod {p^k},\qquad v(\beta)=-T^2/j^2\pmod {p^k}.             \tag{3}
$$
The norm of the constant $-1/j^2$ is one. The maps $x\mapsto x/\bar x$ identify cyclic lines with the complete finite norm-one torus. Indeed the kernel is the rational units modulo $p^k$, and the sizes agree. Normalize the wild generator $\gamma$ of that torus so its pro-$p$ part is generated by $\gamma\in1+p\mathcal O_{K,p}$, $v_p(\log_p\gamma)=1$. Then $\log_p T$ is congruent modulo $p^k$ to the centered wild exponent of this actual kernel times $\log_p\gamma$. The orientation of the torus action on kernel lines may reverse this exponent; choose $\gamma$ consistently with that action. A fixed initial vertex translates the coordinate by a constant and has no effect in a zero-mass row.

The tame residue of $V_t(n)$ is **exactly one**. For $n=1$ factor $\beta=hg$, $Ng=q$, $Nh=p^k$, with a prescribed representative of the norm-$q$ left-unit class $g$. The original $q$ kernel depends just on $g$, since $h$ is invertible there. A specified first kernel direction $y$ for $\beta$ at $p$ specifies a single first direction $g y$ for $h$. The [old adjacency identity on every vertex](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md) gives the sum of the transported old scalars over all depth-$2t$ descendants of this direction as
$$
                       -(-p)^{t-1}\phi(g_3^{-1}).
$$
For depth two the sum over forward neighbors of a first vertex is minus the root value. Each additional pair of steps multiplies a forward sum by $-p$. The formula is independent of the first direction. On summing against $e_q(g)$ it vanishes in characteristic zero by pairing $g$ with $gJ$. By (3) the value of $v(\beta)$ in the residue field is constant within each original first direction; hence its total exponent there is zero. The twelve choices of left unit merely repeat the count.

For general $n$ factor a primitive $\beta=l\beta_0$ with $Nl=n$ and $N\beta_0=qp^k$, choosing a representative of each left-unit class of $\beta_0$. The right factor left ideal is the ideal of $\beta$ at $p,q$ and maximal elsewhere. Existence and uniqueness follow from principality of integral left ideals; conversely the unconstrained integral left classes of norm $n$ give all factors $l$. Both kernels of $\beta_0$ are unchanged, since $l$ is invertible at $p,q$. Summing the old scalar over $l$ gives $a_n(f_0)\phi((\beta_0)_3^{-1})$ by the full good degree-$n$ Hecke correspondence on the fixed weight-two vector, including noncyclic isogenies. This proves the same residue-one assertion and multiplies the logarithm from (3) modulo $p^k$ by $a_n(f_0)$. If $n\equiv2\bmod3$, $a_n(f_0)=0$ and both sides below are zero by the definition of $W_q$.

We specify the normalization of the logarithm. Use the signed definite theorem with the same $\phi(1)=1$, old cubic slope origin above and $\gamma$ acting positively on the first local torus; equivalently fix the signs of the old character and of the cyclic generator by these kernel coordinatizations. Normalize the old test by recording the sum over the actual proper class group, with one term per class. At conductor $qp^k$ this group consists of the off-axis $q$ directions and all $p^k$ kernel lines, divided by the diagonal order-three action of $\mu_6/\{\pm1\}$. Indeed the two local torus quotients have sizes $q-1$ and $(p+1)p^{k-1}$, and their product modulo the common unit stabilizer is the order class group since $K$ has class number one. Their labels determine the final left ideal and hence determine one quaternion left-unit class. This is the same genuine toric period, including old markings, that appears in the signed definite theorem. Its trivial component vanishes. It follows as well by the root value $\sum_g\nu_q(g)\phi(g_3^{-1})=0$ of the actual active cubic period and the radial recurrence. Translating the coordinate in (3) may therefore be discarded also in the complex $\nu_q$ row.

Denote the centered first moment of the raw $\nu_q$ row at wild depth $k-1$ by $D_{q,k-1}$. In the sum over all left-unit classes, right multiplication by $J$ shows that the $\nu_q^{-1}$-weighted $\log_p v$ sum is exactly the negative of the $\nu_q$-weighted sum. Therefore (2) and (3) give
$$
  \log_p V_t(n)\equiv
       \frac{288}{\delta}\,a_n(f_0)\,\log_p\gamma\,D_{q,2t-1}
                           \pmod {p^{2t}\mathcal O_{K,p}}.                \tag{4}
$$
The factor is $12$ from raw left units, $3$ from the diagonal old units, $2$ from the exponent normalizing $\phi$, $2$ from the two opposite cubic readings, and $2$ from the square of the torus parameter. Right old units do not alter a wild exponent. Reversing the convention for the old exponent or for the wild coordinate reverses the corresponding signed reading, without changing any valuation.

Write $B'_q(0)$ for the derivative of the bounded signed definite series of that theorem, with this same scaling. By its exact first-moment congruence, (4) is
$$
 \log_p V_t(n)\equiv
 \frac{288}{\delta}\,a_n(f_0)\,\log_p\gamma\,(-p)^{t-1} B'_q(0)
                              \pmod {p^{2t}\mathcal O_{K,p}}.             \tag{5}
$$
Since $V_t(n)\equiv1\bmod p$, $v_p(V_t(n)-1)=v_p(\log_p V_t(n))$. When $a_n(f_0)B'_q(0)\ne0$ this valuation is exactly $t+v_p(a_n(f_0)B'_q(0))$ for every $t>v_p(a_n(f_0)B'_q(0))$. If $B'_q(0)=0$, all depths in (1) hold, also with $n$ inserted. The converse takes $n=1$ and arbitrarily high $t$. The cited usual Selmer control gives the stated sufficient condition for finiteness. This does not assert a converse from finiteness of the usual group to interpolation order two.

## Fixed initial calibration and two bounded rational coordinates

Let $\pi=3+\omega$ of norm seven. Directly in the marked origin of (2),
$$
           W_{19}(1)=(\pi/\bar\pi)^{144},\qquad
           W_{37}(1)=(\pi/\bar\pi)^{-144}.                              \tag{6}
$$
At $19$ only the unordered norm shape $\{7,12\}$ contributes. Take $a=\pi,b=2\delta$. The slope is $16$ modulo $19$, whose sixth power equals $7$, so $e_q=1$; $2\phi=-1$. At $37$ the contributing shapes are $\{28,9\}$ and $\{21,16\}$. Representatives $a=2\pi,b=3$ and $a=\delta\pi,b=4$ give slopes $7,5$; their twelfth powers both equal $10$, so $e_q=1$ on both. Their values of $2\phi$ are respectively $2,-1$. The remaining shapes at both old primes are cubes or horizontal. In each contributing shape one coordinate has twelve representatives (unit multiples of the indicated prime factor or its conjugate) and the other has six. Including the interchanged norms gives $144$ total. Unit rotations leave the cubic sign unchanged; their sixth-root factors in the product are one, since the product of their squares is one. Conjugating the coordinates or multiplying on the right by $J$ simultaneously inverts $v$ and $e_q$'s sign. These facts give the exponents $144$ and $-288+144$ in (6), including the signs coming from $\bar\delta=-\delta$ which disappear in the even full orbit.

For $j$ prime to $3q$ define $A_q(j)=W_q(j^2)$ and the rational coordinates
$$
 r_q(j)=A_q(j)+A_q(j)^{-1},\qquad
 s_q(j)=(A_q(j)-A_q(j)^{-1})/\delta .
$$
Both are integral at every inert prime; in the fixed complex embedding they satisfy $|r_q(j)|\le2$, $|s_q(j)|\le2/\sqrt3$. Their pair recovers $A_q(j)=(r_q(j)+\delta s_q(j))/2$ at full inert precision. Thus $B'_q(0)=0$ gives the ordinary index-$p$ supercongruences, for every $t\ge1$, $(j,3pq)=1$, and $c=r_q,s_q$,
$$
               c(p^t j)\equiv c(p^{t-1}j)\pmod {p^{2t}}.               \tag{7}
$$
One may extend both coordinate sequences by zero on multiples of $3q$ to cover every $p$-free index in this formulation. These are the local degree-two Gauss congruences at that particular inert $p$, in the terminology of [Schwarz, Vologodsky and Walcher](https://arxiv.org/abs/1702.07135). The comparison, even when imposed at every sufficiently large inert prime, does not establish rationality of any generating function, or bounds on denominators at split primes. Proving that (1) fails for infinitely many distinct primes for a fixed row remains open.

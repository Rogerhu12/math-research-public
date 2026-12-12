# R2190 — One total weight without prime selectors and an ordinary nonzero determinant in every size

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-total-weight-without-prime-selectors-and-an-ordinary-nonzero-determinant-in-every-size.md)。以下保留全部证明正文。

# One total weight without prime selectors and an ordinary nonzero determinant in every size

Fix $E:y^2=x^3+225$. We construct one rational matrix whose entries are complementary Taylor determinants at a single total weight. At any prescribed finite list of good inert primes and positive precisions it has the native moment interpretation up to one scalar per prime. There are no entry multipliers selected at the individual primes. A calculation at the fixed ordinary prime $19$ gives an exact finite valuation of its determinant in every size.

## One fixed reference for the ordinary test

Keep the original real degree-$90$ section $C$ on the coordinate curve, with $C(0)=0$. We can use any real rational global section $B$ of the same degree such that $B(0)=1$ and the local sections are integral outside fixed primes. For each retained inert $p$ define the reflected moments $M_i^{(p)}$ by the signed graph of $C,B$. The proofs of the [tame-independent period](../notes/2026-12-11-one-tame-independent-period-for-the-entire-inert-gram-matrix-by-moving-an-elliptic-pole-between-the-two-slots.md) and of its determinant use exactly these local conditions. In particular
$$
       M_0^{(p)}=2\gamma_p\,D'_{C,0}(0)/p=-2\delta F'_p(0),
       \qquad \gamma_p=-\delta p/((p+1)\log_p\xi_p).                  \tag{1}
$$
Here $F_p$ is the original ratio with its original reference. Indeed the right side of the first equality depends on $C$ and on the value one of the new reference at zero. The period proof gives the very same mass when evaluated on the old reference. Thus the usual-primary finiteness criterion stays in the matrix.

Write $w=x^{-1/2}=z+O(z^7)$ in the equianharmonic chart, $S=(\sigma/w)^{90}$, and $u_n(A)=n![z^n]A$. Among $B=S$ and $B=S(1+w^{18})$ fix one with $19\nmid u_{18}(B)$. It exists because the difference in these jets is $18!$. Both functions are real rational sections in the reduced frame: the two basis terms are $\sigma^{90}x^{45}$ and $\sigma^{90}x^{36}$. Their integral ordinary measures at $19$ are supplied by formal multiplicative uniformization and the normalized ordinary sigma with vanishing Eisenstein correction for the cubic CM action, precisely as in the [ordinary $19$ calculation](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). These statements apply to either polynomial in the fixed integral frame. Denote the common unit period by $\Omega$ and the measures by $\mu_B,\mu_C$. Thus $\Omega^n u_n(A)=\int x^n\,d\mu_A(x)$.

For $A=C,B$ put $f_A(k)=\int_{\mathbf Z_{19}^\times}\exp(k\log\langle x\rangle)\,d\mu_A(x)$. These are restricted analytic functions on $\mathbf Z_{19}$. Here $\langle x\rangle$ is the principal-unit part of $x$. For positive $18\mid n$,
$$
       \Omega^n u_n(A)=f_A(n)+O(19^n),\qquad
       f_C(0)=0,\quad v_{19}(f'_C(0))=1,\quad v_{19}(f_B(0))=0.     \tag{2}
$$
The first estimate discards the ball $19\mathbf Z_{19}$. The two assertions about $C$ are the fixed ordinary theorem just cited, including its unit-ball trace. For $B$ use $f_B(0)\equiv\Omega^{18}u_{18}(B)\pmod {19}$ because $x^{18}\equiv1$ on units.

## Removing all block-dependent divisors

Take $m\ge1$, a finite nonempty set $\mathcal P$ of retained inert primes, and precisions $k_p+1\ge1$. Put $P=\prod_{p\in\mathcal P}p$, $e_p=p+1$, $N_p=e_p/6$. Write $c_n=[z^n]C$, $b_n=[z^n]B$ and
$$
 V(r,j)=\frac{c_{r-j}b_j-c_jb_{r-j}}{b_r}.
$$
Choose an integer $U>0$ divisible by each $p^{k_p}$, and put $j_l=6Ul$ for $1\le l\le2m$, $J=12mU$. Additional divisibilities of $U$ are allowed. Take $r>2J$ divisible by all $e_p$, with $d_p=r/e_p$ such that
$$
        v_p(d_p)\ \ge\ k_p+1+
              \left\lfloor\log_p\max(1,\lfloor J/e_p\rfloor)\right\rfloor .
                                                                         \tag{3}
$$
These are ordinary divisibilities of one positive integer, including when a study prime divides a different $e_q$. The native Newton reference is a unit in weight, so $b_r\ne0$ as soon as $\mathcal P$ is nonempty.

Use the same rational entries at all primes:
$$
 X_l=\frac{V(r,j_l)}{rP},\qquad
 K_{ij}=X_{i+j}+{\bf1}_{i\ne j}X_{|i-j|}\quad(1\le i,j\le m),         \tag{4}
$$
omitting the second term on the diagonal. For a fixed $p\in\mathcal P$ write $j_l=a e_p+h$, $0\le h<e_p$. Condition (3) gives
$$
           {d_p-1\choose a}
               =(-1)^a\prod_{t=1}^a(1-d_p/t)
               \equiv (-1)^a\pmod {p^{k_p+1}}.
$$
At $h=0$ one has $a>0$ and
$$
     \frac{d_p-2a}{d_p}{d_p\choose a}
         =(d_p/a-2){d_p-1\choose a-1}
         \equiv 2(-1)^a\pmod {p^{k_p+1}} .
$$
Both displayed reductions are units. In the complementary and resonant cases of the single-period formula the normalized reading is therefore congruent to $V(r,j_l)/(pd_p)$. This quotient is integral, since it is the corresponding integral reading times a unit. Thus
$$
      \gamma_p e_p(P/p)\,X_l\equiv M_{Ul}^{(p)}
                                      \pmod {p^{k_p+1}}
                                      \qquad(1\le l\le2m).              \tag{5}
$$
The scalar is a unit independent of $l$.

The native measure in (5) is evaluated on the image of $t^{N_p}=-1$ under $t\mapsto t^U$. Its size is $n_p=N_p/(N_p,U)$, and it is stable under inversion. Let $L_p(U)$ be its number of inversion orbits; it is at most $\lfloor n_p/2\rfloor+1$. The unpunctured Gram matrix on this image has rank at most $L_p(U)$ in characteristic zero. If $M_0^{(p)}=0$ and $m>L_p(U)$, (5) implies
$$
               v_p(\det K)\ge(k_p+1)(m-L_p(U)).
$$
If $N_p\mid U$ the image is a single sign and $M_{Ul}^{(p)}$ is this sign to the power $l$ times the mass. At a zero of that mass every entry in (4) is consequently divisible by $p^{k_p+1}$, giving the stronger bound $m(k_p+1)$ for the determinant valuation. One may impose $2N_p\mid U$ at every study prime to make all these image signs positive. This permits arbitrary simultaneous depth and removal of the orbit-count loss.

## The actual determinant at the fixed prime $19$

The choices above can always be made with
$$
                         v_{19}(\det K)=m+v_{19}(2m-1).                \tag{6}
$$
Here $r$ remains a single common total weight and the matrix receives no diagonal perturbation.

Fix an integer $t>1+v_{19}(2m-1)$. Enlarge $U$ first so that all $j_l$ are positive multiples of $18$ arbitrarily near zero $19$-adically. Choose $r$ divisible by $18$ and satisfying (3), with
$$
                 v_{19}(r)\ge t+1+\lfloor\log_{19}J\rfloor .
$$
In particular $v_{19}(r-2j_l)=v_{19}(j_l)$. The product expression for $\binom{r-1}{j_l-1}$ gives
$$
       {r\choose j_l}\frac{r-2j_l}{r}
          =(r/j_l-2){r-1\choose j_l-1}
          \equiv 2 \pmod {19^t},                                      \tag{7}
$$
as $j_l$ is even.

From (2), $f_B$ is a unit near zero. The function
$$
 \frac{f_B(x)f_B(y)}{f_B(x+y)}
 \frac{(f_C/f_B)(x)-(f_C/f_B)(y)}{x-y}
$$
is analytic near $(0,0)$ including the diagonal, and its value there is $f'_C(0)$. Evaluate it at $x=r-j_l$, $y=j_l$. Taking $v_{19}(U)$ sufficiently large makes every value congruent to $f'_C(0)$ modulo $19^{t+1}$ by continuity. Replacing $f_A(n)$ with $\Omega^n u_n(A)$ in this expression has error of valuation at least $j_l-v_{19}(j_l)$, since $x>y$ and all reference denominators are units. This tends uniformly to infinity when $v_{19}(U)$ increases. The powers $\Omega^r$ cancel. By the factorial identity for $V$ and (7),
$$
             P X_l\equiv 2 f'_C(0) \pmod {19^{t+1}}\quad
                                            (1\le l\le2m).
$$
The scalar on the right has exact valuation one. Hence after dividing $PK$ by $2f'_C(0)$ the reduction modulo $19^t$ is $2\mathbf1\mathbf1^{\rm t}-I_m$. Its determinant is $(-1)^{m-1}(2m-1)$. This proves (6), since $P$ is a $19$-unit.

## The total-weight height available from the Gaussian metric

One can bound a single homogeneous integer array before any local normalizations. Put
$$
 T_l={r\choose j_l}
   (u_{r-j_l}(C)u_{j_l}(B)-u_{j_l}(C)u_{r-j_l}(B)),
                       \qquad D=rP u_r(B).
$$
Then $X_l=T_l/D$. There is a fixed integer $a\ge1$ such that $a^{n+1}u_n(A)\in\mathbf Z$ for all $n$ and both sections. Indeed the invariant derivative on the regular local differential algebra with variables $t,\zeta-t^{-1},\sigma/t$ is defined on a fixed affine neighborhood at the rational initial point, using the regular derivative expressions in the cited curvature calculation. Shrink to a principal open if necessary and adjoin inverses of its regular denominators, which are nonzero at that point. In a finite presentation choose integer multiples of the variables whose initial values are integral, and include integer multiples of the two section expressions among the generators. A fixed multiple of the derivation preserves the resulting finitely generated $\mathbf Z$-algebra, since it suffices to check its finitely many generators. Evaluating the iterates of that multiple gives the asserted exponential clearing.

On the complex plane, both sections satisfy a fixed Gaussian growth bound $|A(z)|\le a_1\exp(a_2|z|^2)$ in the reduced frame by the Gaussian metric on the compact elliptic curve. Optimizing Cauchy's estimate gives $|u_n(A)|\le a_3^{n+1}\sqrt{n!}$, increasing the fixed constant to absorb a polynomial factor. The entire row therefore has
$$
 |T_l|\le a_4^{r+1}\sqrt{r!}\sqrt{{r\choose j_l}},
 \qquad |D|\le rP a_4^{r+1}\sqrt{r!}.
$$
Clearing with $a^{r+2}$ gives one integer array of projective logarithmic height at most $\tfrac12\log(r!)+O(r+\log(rP))$. By Hadamard the reduced numerator of its order-$m$ determinant has logarithm bounded above by $\tfrac m2\log(r!)+O(mr+m\log(mrP))$. The more precise factor $\sqrt{\binom r{j_l}}$ keeps the dependence on a thin part of the total-weight row, where $J\ll r$. Equations (5) and (6) do not supply a lower bound for the common integer content large enough to remove the $\sqrt{r!}$ from this estimate. The fixed ordinary witness and the inert divisibilities concern the same genuine rational determinant. Its present size estimate leaves cross-prime nonvanishing open.
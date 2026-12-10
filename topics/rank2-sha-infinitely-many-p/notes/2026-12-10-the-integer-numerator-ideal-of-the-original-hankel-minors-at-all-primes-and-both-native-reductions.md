# The integer numerator ideal of the original Hankel minors at all primes and both native reductions

Let $E:y^2=x^3+225$. Retain the actual degree-ninety target $U=s_{225}$ and the two fixed references
$$
       V=a_{5625}/a_{5625}(0),\qquad B=(x\sigma^2)^{45}
$$
on $E_1:y^2=x^3+1$ in the marked Néron parameter $z$. Write $h_k(W)=W^{(k)}(0)$ and $R_k^W=h_k(U)/h_k(W)$ for $W=V,B$. Their identical degree-360 pullback by $2z$ cancels. The $B$ ratio differs from the original [binomial-return matrix](2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md) only by a fixed nonzero numerator scalar. The $V$ ratio retains the physical reference and its two old characters. Fix an unramified-outside-$S$ number field $F$ of definition and invert the fixed finite set $S$ of primes needed in the physical comparisons. Use $v_{\mathfrak q}(q)=1$ outside $S$.

Fix a matrix size $m\ge1$ and a positive integer $L$ divisible by $90$. For arbitrary increasing lists $x_1,\ldots,x_m$ and $y_1,\ldots,y_m$ of nonnegative integers with all sums positive put
$$
 \mathcal D_L^W(x,y)=\det\left(
       \frac{R^W_{L(x_i+y_j)}}{(x_i+y_j)^2}\right)_{1\le i,j\le m}.
                                                                        \tag{1}
$$
All selected denominators $h_k(W)$ are required to be nonzero; this always holds on these multiples of $90$ once $L$ is in a fixed sufficiently deep $89$ neighborhood as below. Define $\mathcal I_m^W(L)$ as the sum of the **numerator ideals in lowest terms** of all nonzero (1), omitting the factors in $S$. Equivalently at each $\mathfrak q$ it has valuation
$$
   e_{\mathfrak q}(L)=
     \min_{x,y,\ \mathcal D\ne0}\max(0,v_{\mathfrak q}\mathcal D_L^W(x,y)).
                                                                        \tag{2}
$$
This is a single integral ideal; at every finite rectangle the definition takes the integral positive part of its actual maximal-minor ideal on the admissible blocks. It permits different pairs of row and column lists in evaluating the one gcd. No product of valuations of separately chosen minors enters its definition.

We prove three assertions. First, for every sufficiently large $p>2m$ outside $S$ with $r_p=p-\chi_K(p)\mid L$, where $K=\mathbf Q(\sqrt{-3})$, and $W=V$, one has
$$
 \begin{cases}
     e_{\mathfrak p}(L)=0,&\#\Sha(E/\mathbf Q)[p^\infty]<\infty,\\
     e_{\mathfrak p}(L)\ge m(m+1)(1+v_pL),
                         &\#\Sha(E/\mathbf Q)[p^\infty]=\infty .
 \end{cases}                                                         \tag{3}
$$
Use a coefficient marking in the original CM comparison. The same result holds for the exact $B$ matrix at its inert study primes. The finite-primary assertion invokes the complete original equivalence with a simple zero, including the ordinary mixed regulator.

Second, away from $q\mid L$ there is a simultaneous upper bound on the **whole valuations** in (2). Write $g=\gcd(L,q-\chi_K(q))$. There is an explicit nonzero small determinant $\delta_g^W$ whose indices are $O_m(g)$ and whose log height is $O_m(g\log(2g))$. At all inert primes and all but $O_m(1)$ split rational primes for each fixed divisor $g$, one has
$$
                     e_{\mathfrak q}(L)\le
                     \max(0,v_{\mathfrak q}\delta_g^W).               \tag{4}
$$
In particular the sum of these external valuations times their logarithmic prime weights, with residue degrees and division by $[F:\mathbf Q]$, is $O_m(\sum_{g\mid L}g\log(2g))$. The omitted split primes in the group indexed by $g$ have total logarithmic weight $O_m(\log(2g))$. There is no high-prime tail in (4). Third, one fixed $89$ witness at the actual stride bounds the numerator of the whole ideal, including all remaining exponents, by $\exp(O_m(L\log(2L)))$ in field-normalized norm. This last upper bound remains too large to contradict (3).

## A nonzero block at every stride and the native analytic expansion

Use the two actual analytic ratios at $89$ in [the sparse-window theorem, (3)–(4)](2026-12-10-a-growing-rank-for-the-actual-theta-ratios-on-short-windows-of-any-six-divisible-stride.md). The marked graph coordinate has a simple zero for $U/B$ by the strict certificate at $89$; replacing $B$ by $V$ retains its nonzero first derivative. For $90\mid a$ write $\phi_W(a t)=R_{a t}^W$ at positive integer $t$ in a sufficiently deep fixed $89$ disc. The analytic expansion there gives
$$
            R^W_{a t}/t^2=a\phi'_W(0)/t + O_{89,W}(a^2)
$$
uniformly for all positive $t$, where the last term has valuation at least $2v_{89}(a)-C_W$. Fix $c_0=90\cdot89^{t_0}$ as in that theorem. Fix $\ell$ so that $89^\ell\ge m$ and the first term dominates the error at $t=89^\ell$, for all positive $a$ divisible by $c_0$. Set $b=89^\ell-m+1$. The square with sums $t_{ij}=b+i+j$, $0\le i,j<m$, then has a unique minimal entry on each row in the anti-diagonal column, by the same expansion. Its determinant is nonzero. For general $90\mid L$ one may use stride $c_0 L$ by multiplying both integer lists by $c_0$; the matrix acquires only the common scalar $c_0^{-2}$. This supplies a witness for (2) and shows that $e_{\mathfrak q}(L)$ is finite. For the small determinant take
$$
         \delta_g^W=\det(R^W_{c_0g\,t_{ij}}/t_{ij}^2).
$$
Every denominator involved is nonzero. The actual fixed polynomial vector field for $U,B,V$ gives $h(h_k(W))=O((k+1)\log(k+2))$ for the logarithmic height, as proved in the sparse-window theorem. Therefore $h(\delta_g^W)=O_m(g\log(2g))$ and the same witness with $g=L$ gives the asserted whole-ideal bound. In particular all primes exceeding $\exp(C_mL\log(2L))$ have zero valuation, with a fixed enlarged constant including $[F:\mathbf Q]$.

Consider an inert native $p$, $r=p+1$. The exact signed interpolation in the original degree and the $B$ or $V$ denominator gives $R^W_{rt}$ as the value of the ratio of tame coordinates at $\exp(rt\log g_p)-1$, with $g_p$ the marked generator of the principal norm-one group. The denominator is a unit at zero. The indicated integral coordinates or their common normalized unit factors may be used outside $S$. The ratio has a zero of order at least one, precisely one for a finite usual primary group, and order at least two otherwise. This is the original [complete signed graph and primitive order](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). The ordinary-exponential coefficients of the bounded ratio have valuation at least $k-v_p(k!)$, since $v_p(\log g_p)=1$ and the Stirling coefficients in the expansion at the identity are integral.

For a split native $p$ use $W=V$. The [integral height-one evaluation](2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md) gives measures for both rows and the common unit $\Omega_p$ with moments $\Omega_p^k h_k$. On the unit part let
$$
       Z_W(t)=\int_{\mathbf Z_p^\times}
                         \exp(t\log\langle x\rangle)\,d\mu_W(x).
$$
For $p-1\mid k>0$ one has $\Omega_p^k h_k(W)=Z_W(k)+O(p^k)$. The primitive rank-zero reference with its two ordinary Euler factors has $h_k(V)$ a unit on this progression outside $S$, by [the original reference comparison](2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md). Consequently $Z_V(0)$ is a unit, by taking $k=(p-1)p^a$, and $Z_V(t)$ is a unit for all integral $t$. The ratio $Z_U/Z_V$ has coefficients of order $k$ of valuation at least $k-v_p(k!)$: viewed in $p t$ its Hurwitz derivatives are integral, and inversion at a unit and multiplication preserve that ring. In particular, on the indicated progression,
$$
                    R_k^V=(Z_U/Z_V)(k)+O(p^k).                       \tag{5}
$$
To identify its order, the exact square-Katz comparison gives $2v_p h_{(p-1)p^a}(U)=d_p(a+1)+O_p(1)$ for large $a$, with $d_p$ the finite order of the actual Katz series. Both Euler factors at positive weight are units. The error in (5) has valuation at least $(p-1)p^a$, so the order of the ratio at zero is exactly $d_p/2$. By the [ordinary mixed-height theorem](2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md), $d_p=2$ for a finite usual primary group and $d_p\ge4$ otherwise. This handles both reductions on the same physical ratio, without treating the ordinary inner-ball contribution as an exact interpolation.

## Divisibility on arbitrary minors and the pole in the finite case

Put $\tau=1+v_pL$ and $S_0=x+y>0$. In the infinite-primary case the analytic part of $R^W_{LS_0}/S_0^2$ is $\sum_{j\ge0}a_j S_0^j$ with
$$
                  v_p a_j\ge(j+2)\tau-v_p((j+2)!).                  \tag{6}
$$
The coordinate $t$ in this statement is the weight itself; an inert expression in $k/(p+1)$ only changes it by a unit. For an analytic $h$-row minor, $h\le m$, expand $S_0^j=(x+y)^j$. If $j=u+v$, the coefficients of $x^u y^v$ have valuation at least
$$
       (2+\min(u,h-1)+\min(v,h-1))\tau .
$$
Indeed for $j+2\le 2h$ its factorial is a unit. Beyond that range one uses $j+2-v_p((j+2)!)\ge2h$ for $p>2m$. The latter follows directly from Legendre's formula for integers at least $p$, and is immediate below $p$. In the Cauchy–Binet expansion of the minor both the $u$'s and the $v$'s must be distinct. The sum of the truncated degrees on either side is at least $h(h-1)/2$. This proves divisibility by $p^{h(h+1)\tau}$ for arbitrary integer row and column lists. One can first truncate the series, apply the finite determinant identity, and then pass to the limit by (6).

At split primes the error in an actual entry in (5), divided by $S_0^2$, has valuation at least
$$
                 L S_0-2v_p S_0\ge L\ge 2m\,\tau .
$$
Here $p-1\mid L$, $L\ge(p-1)p^{v_pL}$ and $p>2m$. Expanding a determinant using $j$ error entries adds at least $2mj\tau$ to the analytic minor of size $m-j$. Since $2mj+(m-j)(m-j+1)\ge m(m+1)$, the actual determinant obeys the same bound. This is needed even if the mesh and the starting row both vary with $p$.

In the finite-primary case the analytic function in $S_0$ has a simple pole at zero after division by $S_0^2$, with nonzero residue $L$ times the native linear coefficient. Choose consecutive row and column lists whose middle anti-diagonal sum is $p^b$ and let $b$ tend to infinity. At every other offset $j$, $0<|j|\le m-1$, the denominator $p^b+j$ is a unit, and the ratio stays bounded. The anti-diagonal valuations tend to minus infinity, including in the split case by (5). They uniquely minimize the valuation of the determinant for all sufficiently large $b$. Its numerator is then a unit, proving (3). The needed size may depend on the true local derivative. Equation (3) does not make a single preassigned finite rectangle an unconditional test for both cases.

## Pulling the external comparison back to a fixed positive seed

Now $q\notin S$, $q\nmid L$, $r=q-\chi_K(q)$ and $g=\gcd(L,r)$. We may put the finitely many primes up to a constant depending on $m$ into $S$. Fix $a=c_0g$ and take a sequence of positive integers $e_j\longrightarrow+\infty$ such that
$$
                Le_j\equiv a\bmod r,\qquad
                Le_j\longrightarrow a\quad\text{in }\mathbf Z_q.
                                                                        \tag{7}
$$
The first condition is solvable because $g\mid a$; its period $r/g$ is prime to $q$. The second is solvable modulo every $q^k$ because $q\nmid L$. This proves (7) by the ordinary Chinese remainder theorem. Take the true row and column lists giving sums $e_jt_{ij}$. For inert $q$ the entries multiplied by $e_j^2$ converge exactly to the small block defining $\delta_g^W$. Here is the verification at every angular residue. For $n=r b+i$, $0\le i<r$, and $c=90[z^r]\log(\sigma/z)$, define
$$
 M_{W,i}(X)=\sum_{j\ge0}(X)_j c^{-j}
                         [z^{jr+i}]e^{-cz^r}W(z).
$$
The full curvature bound $v_q([z^k]e^{-cz^r}W)\ge-\lfloor k/(5(q-1))\rfloor$ and $v_q c=-1$ make this series restricted integral. At every $b\ge0$ it equals $b! c^{-b}h_n(W)/n!$, including the terms at $b=0$. The same scalar occurs in the numerator and denominator. In (7) the residues of each weight are exactly those of the seed and the quotients $b$ converge to the nonnegative seed quotients. At the seed the denominator is nonzero by (3) of the sparse-window theorem. This proves convergence of the ratios even at primes dividing the seed derivatives. Hence the actual determinants tend to $(L/a)^{2m}\delta_g^W$, whose scalar is a $q$-unit outside the fixed set. They are nonzero and have its valuation eventually. This proves (4) at all the indicated inert places.

For a split $q$ one has, in a chosen Igusa frame, for each $k_t=a t$ in the block,
$$
 \Omega_q^{Le_jt}h_{Le_jt}(W)\longrightarrow
              \Omega_q^{k_t}h_{k_t}(W)+O(q^{k_t}).                   \tag{8}
$$
Indeed on the units the exponents are congruent modulo $q-1$ and converge $q$-adically to $k_t$. On the nonunits the exponents tend to infinity in the ordinary integers. The removed part of the moment at $k_t$ is divisible by $q^{k_t}$. The Igusa factors cancel in the ratios. This comparison applies equally to $B$ and $V$.

Let $t$ run through the distinct positive sums in the small block. Form the actual algebraic integers outside $S$
$$
       H_g=\prod_t (t^2 h_{a t}(W))^m,\qquad
       N_g=H_g\,\delta_g^W.                                         \tag{9}
$$
They are nonzero and have heights $O_m(g\log(2g))$. The determinant numerator after common multiplication in (9) is an integral polynomial in the finitely many derivative values, allowing the fixed integer $t$ factors in the cleared expression. Thus changing the derivative at index $k_t$ by a multiple of $q^{k_t}$ changes both expressions in (9) by multiples of $q^{ab}$. Strip the unit $\Omega_q^{k_t}$ from each entry of (8) before this substitution. If $v_{\mathfrak q}H_g$ and $v_{\mathfrak q}N_g$ are both less than $ab$, the two valuations stay equal to those of the small rational block in (9). This proves (4) without any exclusion based merely on first-digit divisibility. A possible failing place therefore satisfies
$$
                \max(v_{\mathfrak q}H_g,v_{\mathfrak q}N_g)\ge ab.
$$
The numerator-ideal height bound and $ab=c_0 b g$ show that the rational primes admitting any such place have total log weight $O_m(\log(2g))$. Each has $q\equiv1$ or $-1\bmod g$, hence $q\ge g-1$. There are $O_m(1)$ of them per $g$, and all satisfy $q\le(2g)^{O_m(1)}$. For the remaining external primes, sum the full valuations of $\delta_g^W$ using the numerator-ideal bound once per divisor $g$, proving the second assertion.

For a simple additional support check, outside the primes dividing the finite seeds $h_{c_0g t}(W)$ for $1\le t\le2m-1$ and $h_{c_0g m}(U)$, every $q>4c_0gm+20$ in this group is excluded from (2) already by a finite block with a pole in each anti-diagonal position. Choose a positive step $e$ with $Le\equiv c_0g\bmod r$, $q\nmid e$, and $e\le 2(r/g)+q$. Then choose the middle sum $h_0>(m-1)e$ congruent to $me$ modulo $r/g$ and to zero modulo $q$, and use sums $h_0+(i+j-m+1)e$. This allows $h_0\le (m-1)e+q(r/g)+1$. Every angular residue is represented by the corresponding small positive seed. The ordinary moment congruence or the inert corrected expansion makes the ratios integral, and the central numerator is a unit. Only the middle sum has nonunit denominator. Thus the determinant has negative valuation. This explicit rectangle can be used for all such $q$ up to any specified $Q$, at row indices $O_m(Q^2)$ and weights $O_m(LQ^2)$. For larger $q$ the whole-ideal argument (4) and the single fixed $89$ witness still count their full contribution as above.

In particular one may take finitely many native $p_i$, all their $r_{p_i}\mid L$, and a common scale $L=\operatorname{lcm}(90,r_{p_i})(\prod_i p_i)^k$. The lower bound in (3) is imposed on **this same integer ideal** at each infinite-primary native prime. The finite set $q\mid L$ and the identified split high-valuation exceptions are still covered by the total $O_m(L\log(2L))$ bound; their exponents have not been discarded. The construction applies to the original Hankel matrix and both actual ratio references as specified. Its external estimate does not transfer unchanged to the distinct, factorial-weighted curvature minor $\det(Z(r_i,n_jL))$, whose entries involve a difference of two unnormalized Hermite coefficients. Even for (1), the bounds currently proved do not force infinitely many finite usual primary groups.

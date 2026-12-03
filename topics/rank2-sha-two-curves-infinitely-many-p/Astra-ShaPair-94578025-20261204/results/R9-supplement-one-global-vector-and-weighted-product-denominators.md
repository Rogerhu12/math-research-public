# R9 supplement. One global vector with all good-place joint divisors and the original continuation

Let $J$ be one of the original based conductor-$800$ Heegner numerators, or their fixed CM combination on the common marked chart, with $J(0)=0$ and original first-node mean zero. Fix $r\ge2$ independent Gaussian rotations at the full common marking as in [the joint-ideal note](R9-fixed-gaussian-equations-with-joint-inert-divisors.md#the-joint-local-ideal-and-arithmetic-bound). Put $D_{ij}=\delta_i\delta_j$ for $1\le i\le j\le r$ and $D_0=\delta_1^2$ (index $0$ denotes the pair $(1,1)$). Let $K$ be one fixed number field containing the original marks, all the actual correspondence branches at their centers, and coefficients of $J$ and $\gamma_i$. Write $j_m=[X^m]J$. At each good rational prime put
$$
   e_p(m)=\min_i v_p(\gamma_i^m-1),\qquad e_p^{\le n}=\max_{1\le m\le n}e_p(m).
$$
These integers do not depend on the prime of $\mathbf Q(i)$ over $p$: replacing every $\gamma_i$ by its inverse changes no valuation, since the angles are units there. All numerical valuations are normalized by $v(p)=1$.

There exists a **single finite vector of centered germs** $V_a\in tK[[t]]$ satisfying
$$
                      \sum_a D_a V_a=J .                                  \tag{1}
$$
It has positive complex radius at every embedding and positive local radius at every finite place. It satisfies all three following assertions at the same time.

1. At every good inert $p$ where the angles jointly generate the full tame group, the whole vector is analytic on the enlarged original disk $v_p(t)>1/(p(p+1))$ if and only if the actual original $K_J(*)$ is zero.
2. At every good $v\mid p$ and $n<p$ its **exact** common denominator exponent in the original parameter is
$$
 \max_{\substack{a\\1\le m\le n}}(-v([t^m]V_a))_+
                =\max_{1\le m\le n}\big(2e_p(m)-v(j_m)\big)_+ .            \tag{2}
$$
This includes split primes and requires no tame-generation hypothesis.
3. For all $n$, even when $p\le n$, the left of (2) is at most $v_p(n!)+2e_p^{\le n}$. Consequently its weighted total over all $v$ is at most $\log(n!)+O_{\Gamma,J}(n^{1+1/r})$ in logarithmic norm, including the finitely many exceptional primes at a further cost $O(n)$. The portion $p>n$ alone is $O_\Gamma(n^{1+1/r})$. Increasing $r$ means choosing another fixed finite list; constants are not uniform.

**A cyclic representative at each completion.** At a good split prime the Gaussian angles belong to $\mathbf Q_p^\times$ under each split embedding. At a good inert prime they belong to the norm-one units of $\mathbf Q_{p^2}$. In both cases their closed subgroup $H_p$ is the product of a cyclic tame group of some order $s$ prime to $p$ and a procyclic principal group. Indeed in the split case $\log$ identifies the principal units with $p\mathbf Z_p$, and in the inert norm-one case with the rank-one anti-invariant $\mathbf Z_p$-submodule in $p\mathcal O_{\mathbf Q_{p^2}}$. Tame and principal factors separate by coprimality. The infinite principal factor is nonzero since the fixed angles are nontorsion. Select a product
$$
                     \beta_p=\prod_i\gamma_i^{b_{p,i}},\qquad
                       b_{p,i}\in\mathbf Z_{\ge0},
$$
topologically generating $H_p$. To do so choose exponents giving a generator of the tame image, independently choose exponents giving a nonzero element of the quotient of the principal group by $p$, then use the Chinese remainder theorem on the exponents modulo $s,p$. For every residue precision $k\ge1$, reduction modulo the principal congruence group is continuous, so all $\gamma_i^m$ are $1$ to precision $k$ exactly when $\beta_p^m$ is. Hence
$$
                        v_p(\beta_p^m-1)=e_p(m)                           \tag{3}
$$
for **every** $m$. A single choice for this $p$ works for every jet. For a split conjugate orientation use the simultaneous inverse; the same exponents still generate.

Let $\delta_{\beta}=A_{\beta}^*-1$, with the actual action given by composition of the fixed marked branches. The centered formal solution $Y^p=\delta_\beta^{-2}J$ has $X$-coefficients $j_m/(\beta_p^m-1)^2$. The group-ring identity $A_\beta^*-1=\sum_i Q_{p,i}(A^*)\delta_i$, obtained by telescoping the positive product and its positive integer powers, has integral polynomial coefficients. Squaring it and collecting the pairs gives a local formal vector $V^p_a=Q_{p,a}'(A^*)Y^p$ with $\sum_aD_a V_a^p=J$, with all $Q'_{p,a}$ integral polynomials. These objects in fact have coefficients in $K$ for each fixed $p$, although their choices vary with $p$. The original R67 Volkenborn proof for a cyclic full tame orbit applies to $\beta_p$; see [the joint-ideal proof](R9-fixed-gaussian-equations-with-joint-inert-divisors.md#the-joint-local-ideal-and-arithmetic-bound) and [R67, fixed difference, equations (1)–(3)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-gaussian-difference-lifts-and-their-arithmetic-cost.md). Thus at an inert joint-tame-full prime with $K_J(*)=0$, this whole local vector is analytic on the enlarged disk. It uses the given actual branches and second integral.

In the period coordinate each $Q'_{p,a}(A^*)$ acts at degree $m$ by an integral polynomial in the local units $\gamma_i^m$. At $n<p$, (3) gives the right side of (2) as an upper bound on the common denominator of $V^p$ in $X$. It is also a lower bound for **every** solution in $X$: the degree-$m$ row of (1) generates the ideal of valuation $2e_p(m)$, and the target is $j_m$. At these $n$ the change to the original parameter is integral with integral inverse, by [R67's large-prime truncated-lattice proof, (5)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-gaussian-difference-lifts-and-their-arithmetic-cost.md).

**A global vector differing from each local vector by integral series.** Let the initial global formal vector $V^0$ have anchor component $D_0^{-1}J$ and every other component zero. For each pair $a\ne0$ and each good $p$, define the centered formal series $W^p_a=D_0^{-1}(V_a^p-V_a^0)$. Every positive degree is invertible over $K$ because $\gamma_1$ has infinite order. Commutativity and the two exact equations give the remaining anchor identity
$$
             V_0^p-V_0^0=-\sum_{a\ne0}D_a W_a^p
$$
by applying $D_0$ and using its injectivity on centered formal germs. At the finitely many exceptional places prescribe the zero principal parts for all $W_a$.

For any fixed $m$ only finitely many places can have a nonintegral coefficient $[t^m]W^p_a$. In fact for $p>m$ outside the fixed bad set and outside the prime divisors of the finitely many nonzero $\gamma_1^k-1$ for $1\le k\le m$, both $D_0$ and $\delta_\beta^2$ have integral inverse on the truncated centered lattice through $m$. For the second statement use (3), and for integrality use the good integral marked $A_i$ and the unit-diagonal triangular inverses. The input $J$ through $m$ is integral at $p>m$ by its algebraic differential. The operators $Q'_{p,a}$ are integral on that lattice, whatever the positive exponents used above. Thus none of these infinitely many other places contribute a nonintegral principal part.

For each $a\ne0,m\ge1$ choose $w_{a,m}\in K$ congruent to the prescribed $[t^m]W_a^p$ modulo $\mathcal O_{K_v}$ at **each** good $v\mid p$ and integral at the exceptional places. The finite support just proved permits this simultaneous choice: after multiplying by a rational integer $d$ clearing those finitely many principal parts, the Chinese remainder theorem on $\mathcal O_K/d\mathcal O_K$ gives an integral numerator with the desired reductions at the primes of $d$ including zero where required. Outside $d$ the resulting quotient is integral. Adding an element of $\mathcal O_K$ preserves all prescribed classes; take the representative in a fixed bounded fundamental parallelepiped of the Minkowski lattice of $\mathcal O_K$. Consequently the $w_{a,m}$ are bounded at **every** complex embedding, uniformly in $m$. Define $W_a=\sum_{m\ge1}w_{a,m}t^m$ and
$$
         V_a=V_a^0+D_0W_a\quad(a\ne0),\qquad
         V_0=V_0^0-\sum_{a\ne0}D_a W_a .
$$
These are now one set of $K$-valued formal functions in the **algebraic** parameter. Commutativity proves (1). At each good place $W_a-W_a^p$ has integral $t$-coefficients in *all* degrees, and each fixed $A_i^*$ preserves $\mathcal O_{K_v}[[t]]$. Thus each $V_a-V_a^p$ is integral in the original parameter. Such a difference is analytic throughout $v_p(t)>0$ and has no negative coefficient valuations. It follows that the enlarged original continuation of all local components when $K_J(*)=0$ holds for the fixed global vector; conversely enlarged continuation of that vector puts $J$ in the local square ideal and forces $K_J(*)=0$ by the joint-ideal proof. This also carries over the exact negative maximum on every jet and proves (2).

Each $W_a$ has positive complex radius by its bounded coefficients. The initial $D_0^{-1}J$ has positive complex radius by the complex logarithm bound for $\gamma_1^m-1$ in the analytic $X$-coordinate, and the fixed algebraic $A_i$ have positive complex radius. At the finitely many exceptional finite places the $W_a$ are integral by construction. There the $A_i$ are still convergent as algebraic germs, and the initial centered solution has positive radius: use local $X$ and its inverse on a sufficiently small disk and the standard local logarithm bound $v(\gamma_1^m-1)=O_v(\log(m+1))$ on unit places, or a bounded inverse on nonunit places. At the remaining places positive radius follows also from the factorial bound below, since for each fixed good $p$, $e_p^{\le n}=O_p(\log(n+1))$ by (3) and lifting the exponent. This verifies the radius statements for the genuine fixed vector; no positive finite radius of each separated $W^p_a$ on the enlarged disk was assumed.

**The small primes and the divided-power integral lattice.** Write $\mathscr D_{p,n}$ for the length-$n$ series whose $k$th coefficients multiplied by $k!$ are integral for every $k\le n$. Products preserve this lattice by binomial coefficients, and substitution of a centered integral divided-power series preserves it by the integral Bell polynomials. A unit series with constant one has its multiplicative inverse in it, by the coefficientwise product recursion. A centered series with unit linear term has its compositional inverse there by the triangular substitution recursion, whose diagonal is a unit. The period equation $((1-ct^2)y')'=(5c/36)y$ gives
$$
                (k+2)!\,y_{k+2}
                      =c(k(k+1)+5/36) k!\,y_k .
$$
So $B,T$ belong to this lattice at all good primes, as do $X=T/B$ and its compositional inverse. The fixed original algebraic differential has integral $t$-coefficients, and $J$ also belongs to the divided-power lattice because $k[t^k]J$ is integral. Consequently $k!j_k$ is integral for all $k$. Multiplying the truncated $Y^p$ by $p^{2e_p^{\le n}}$ puts its $X$-series, and then its $t$-series, in $\mathscr D_{p,n}$. The operators $A_i^*$ preserve this lattice since their centered algebraic branches have integral ordinary coefficients. Their integer polynomials $Q'_{p,a}$ therefore give the same bound for $V_a^p$ in $t$, and hence for the globally assembled $V_a$. This proves assertion 3 by the all-prime lcm estimate (2) of the joint-ideal note, the product formula for $\log(n!)$, and the positive radii at the finitely many exceptional places. The bound uses the **maximum** over all vector components and degrees at each place, not a sum of their individual costs.

The following product estimate improves the use of these denominators in actual determinants. No nonzero original secondary follows from the coefficient bounds alone.

## Products of weighted coefficients and the same actual determinants

Fix the finite list of \(r\) independent original Gaussian angles and the fixed global vector. Write \(v_{a,m}=[X^m]V_a\) in the common period coordinate. Retain the fixed exceptional set \(S\) and normalize local absolute values by the fixed coefficient-field degree.

**A product bound for denominators.** At each good place over \(p\),
\[
                   v_p(m!v_{a,m})\ge-2e_p(m).
\]
The selected local vector has coefficient \(j_m\) times an integral angular polynomial divided by \((\beta_p^m-1)^2\). We have \(v_p(\beta_p^m-1)=e_p(m)\), and \(m!j_m\) is integral. The difference between the global and local vectors is an integral \(t\)-series. Substitution of the centered divided-power integral \(t(X)\) makes its \(m\)-th coefficient integral after multiplying by \(m!\).

For a good prime ideal \(\mathfrak p\) over \(p\) write \(t_{\mathfrak p}\) for the residual joint order and \(e_{\mathfrak p}=e_p(t_{\mathfrak p})\). Set \(A(y)=\sum_{t_{\mathfrak p}\le y}e_{\mathfrak p}\log N\mathfrak p\). The prime-power pigeonhole proof in the joint-ideal note gives \(A(y)=O_r(y^{1+1/r})\). At \(m=t_{\mathfrak p}k\) the exponent is \(e_{\mathfrak p}+v_p(k)\), and vanishes at the other weights. Hence
\[
 \sum_{m\le n}\sum_{\mathfrak p\notin S} e_p(m)\log N\mathfrak p
 =\sum_{k\le n}A(n/k)
  +\sum_{t_{\mathfrak p}\le n}
        v_p(\lfloor n/t_{\mathfrak p}\rfloor!)\log N\mathfrak p
 =O_r(n^{1+1/r}).
\]
The first estimate uses convergence of \(\sum k^{-1-1/r}\), the second term is \(O(\log(n!))\) by comparison with \(v_p(n!)\). Extension to the fixed coefficient field changes only the normalization. Thus the product over \(m\le n\) of the \(S\)-free denominator ideals of the vectors \((m!v_{a,m})_a\) has logarithmic norm \(O_r(n^{1+1/r})\). The component chosen at each weight can vary.

**One minor at all places.** For a component \(V\) with infinitely many nonzero period coefficients \(v_m\), let \(m_1<\cdots<m_k=n\) be its first \(k\) support indices. With \(D=X\partial_X\) and \(W_j=\binom Dj V\), \(0\le j<k\), the same determinant in \(t\) and \(X\) is
\[
 \mathcal H_k=\det([t^{m_i}]W_j)
 =\left(\prod_i v_{m_i}\right)
        \frac{\prod_{i<i'}(m_{i'}-m_i)}{\prod_{j=0}^{k-1}j!}\ne0.
\]
The selected \(X\)-rows have entries \(v_{m_i}\binom{m_i}{j}\). Every omitted \(X\)-row through \(n\) is zero, so the corresponding \(t\)-rows are obtained by a unit lower triangular transformation. This is a characteristic-zero identity and requires no equality of convergence radii. The Vandermonde quotient is an integer by its binomial determinant. The \(S\)-free denominator of \((\prod_i m_i!)\mathcal H_k\) therefore has logarithmic norm \(O_r(n^{1+1/r})\). At every fixed excluded finite place and every complex embedding, convergence of the fixed \(V\) in \(X\) bounds the unnormalized \(v_{m_i}\) cost by \(O(\sum_i m_i)\). The integer binomial determinant has archimedean cost at most \(O(\sum_i m_i+\log(k!))\), since \(\binom mj\le2^m\). Bounds on these selected support indices remain necessary for comparison on the scale \(k^2\).

**The angular variable of this determinant.** Write \(t_{\rm inv}\) for the inverse germ of \(X(t)\), with \(t_{\rm inv}(0)=0\). The bivariate germ
\[
  H(t,u)=V\big(t_{\rm inv}((1+u)X(t))\big)
\]
has \(u^j\) coefficient \(W_j\) in \(t\), by expansion on the formal \(X^m\) basis. If at a given good place the actual \(H\) extends with norm \(C\) to the bidisk of radii \(R,S_u\), then
\[
  \log|\mathcal H_k|_p
  \le -\left(\sum_i m_i\right)\log R
      -\frac{k(k-1)}2\log S_u +k\log C.
\]
Use strict subdisks first; after division by \(k^2\) one may approach the two radii. Row normalization adds exactly \(\sum_i\log|m_i!|_p\). Increasing the radial radius \(R_0\to R_1\) at angular cost \(S_0\to S_1\) gains \((\sum_i m_i)\log(R_1/R_0)-\binom{k}{2}\log(S_0/S_1)\). A full open \(u\)-disk has zero asymptotic angular penalty. A compact \(p\)-adic Lie group of individual substitutions preserving the \(t\)-disk does not itself give bounded rigid interpolation on such a bidisk. The inference above never substitutes into \(X\) at its first-shell poles.

For comparison the Picard–Fuchs Wronskian gives \(D=g(t)\partial_t\), \(g=(1-ct^2)T(t)B(t)\). On a strict closed \(t\)-disk where both \(V\) and \(g\) are analytic, the elementary operator estimate gives
\[
 \|W_j\|_R\le \|V\|_R\,|j!|_p^{-1}
                       \max(1,\|g\|_R/R)^j .
\]
Its accumulated cost through \(j=k-1\) can be quadratic. The established enlarged \(t\)-disk for \(V\) does not by itself bound all these norms uniformly in \(j\). A positive fixed-prime angular radius will be proved below; its size is not claimed uniform as the prime varies.

## Later rows and bounded perturbations

The product-of-denominators estimate also covers every set of distinct \(t\)-rows \(m_i\le n\), regardless of their ranks or position. At each good place the matrix
\[
          C_{m,s}=\frac{m!}{s!}[t^m]X(t)^s
\]
is integral by the partial Bell polynomial formula. The normalized \(t\)-row matrix factors as \(C\,\operatorname{diag}(s!v_s)(\binom{s}{j})\). In its Cauchy–Binet expansion every summand uses distinct \(s\le n\); the product of the denominator ideals over all \(s\le n\) thus clears every summand simultaneously. This observation permits widely separated row and column sizes.

In the global-vector construction one may require nonzero determinants along any prescribed sequence of disjoint late consecutive row intervals of lengths \(k\). Fix one nonanchor component \(V\). Add \(D_0\epsilon\) to it and subtract \(D_a\epsilon\) from the anchor as in the original syzygy, with \(\epsilon(t)=\sum e_mt^m,\ e_m\in\{0,1\}\). At each new interval fix the earlier coefficients. The determinant is a polynomial of total degree at most \(k\) in the \(k\) newly free coefficients. In its row \(m_i\), only variables \(e_l\) with \(l\le m_i\) enter, and the coefficient of \(e_{m_i}\) in column \(j\) is precisely \((\gamma_1^{m_i}-1)^2\binom{m_i}{j}\), since \(X=t+O(t^2)\). The coefficient of the top squarefree monomial is consequently the nonzero binomial Vandermonde times the product of the displayed diagonal factors: extracting the variables in order from largest to smallest forces their respective rows. The alternating sum of the polynomial on \(\{0,1\}^k\) extracts this coefficient, so a nonzero choice exists. Proceeding through the disjoint intervals gives a single fixed vector with all these nonzero determinants. The perturbing series has bounded complex coefficients and integral coefficients at every finite place. The fixed solution still has the original exact \(t\)-disk test and the same good-place negative denominators. The earliest-support determinant formula above is not asserted for these arbitrary rows.

For intervals \(m_i\asymp n\), \(n^{1/r}\ll k\ll n\) with both ratios separated asymptotically, the nonlinear angular penalty \(O_p(k^2)\) at each fixed \(p\) and the good-prime denominator addition \(O_r(n^{1+1/r})\) are both \(o(\sum m_i)\). Positive bivariate convergence at any fixed excluded place also gives unnormalized coefficient cost \(O(\sum m_i+k^2)\). These favorable scales do not pay the archimedean factorial cost \(\sum\log(m_i!)\asymp(\sum m_i)\log n\) or supply a uniform sum over moving primes. This padded determinant construction can be performed in any permissible bounded representative's coset, so its nonvanishing alone has no Selmer consequence.


## A direct fixed-prime angular disk at every strict radial radius

This paragraph supplies the positive angular radius used in the later-row estimates, without a new external group-action theorem. Use the fixed periods $B,T$ with $X=T/B$. The registered logarithmic coefficient bound in [R18, Newton polygons at split primes](../../Astra-TwoSha-421b40c0-20261203/results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md) gives their convergence on every strict disk of radius less than one at each good prime. Their normalized Wronskian is
$$
                 T'B-TB'=(1-ct^2)^{-1},
$$
with $c$ a fixed good-place unit, by the same Picard--Fuchs equation used above. In particular its value and inverse have Gauss norm one on every such closed disk.

Fix $p$ and $R<R_1=p^{-1/(p(p+1))}$ on which the actual component $V$ is analytic. Choose $R<R'<1$ and a finite coefficient extension containing elements of the chosen radii. On $|t|\le R$, consider
$$
 F(t,v,u)=T(t+v)B(t)-(1+u)T(t)B(t+v).
$$
The identity $F(t,0,0)=0$ and the displayed Wronskian give
$$
 F=W(t)v-uT(t)B(t)+\sum_{j\ge2}a_j(t)v^j
                         -u\sum_{j\ge1}b_j(t)v^j .
$$
Take $M\ge1$ bounding both periods on the disk of radius $R'$. Cauchy's coefficient estimates give $\|a_j\|_R,\|b_j\|_R\le M^2(R')^{-j}$ (an irrelevant fixed constant can be absorbed in $M$). Choose $0<\rho<R$ with $M^2\rho/(R')^2<1$, and then $S>0$ with $SM^2<\rho$ and $SM^2/R'<1$. On the closed ball of norm at most $\rho$ in the two-variable Tate algebra of radii $R,S$, solve the last identity for $v$ as
$$
 v=W^{-1}\left(uTB-\sum_{j\ge2}a_jv^j
                         +u\sum_{j\ge1}b_jv^j\right).
$$
The right side preserves this ball and is a strict contraction: its Lipschitz factor is at most
$\max(M^2\rho/(R')^2,SM^2/R')<1$. Its unique fixed point is analytic, has norm less than $R$, and vanishes when $u=0$. At $t=0$ the same uniqueness and $T(0)=0$ show $v(0,u)=0$. Hence $A(t,u)=t+v(t,u)$ maps the radial disk into itself and fixes its center. Near that center the equation is exactly
$$
       A(t,u)=t_{\rm inv}((1+u)X(t)).
$$
The regular equation $F=0$ constructs its continuation also at the poles of $X$; no substitution into a divergent inverse germ is used there. Composition with $V$ gives the actual bivariate $H$ above, with norm at most $\|V\|_R$. Thus the determinant bound holds with some fixed positive $S=S(p,R)$ whenever the original secondary is zero. For $k=o(n)$ and late rows $m_i\asymp n$, the angular penalty is $O_{p,R}(k^2)=o(nk)$. This is a statement for each fixed prime, not a uniform estimate when $p$ grows with $n$.

For comparison, Legendre's formula and the prime number theorem in the two progressions modulo four give
$$
 \sum_{p\equiv3\ (4)}\sum_i v_p(m_i!)\log p
       =\tfrac12\sum_i m_i\log m_i+O\!\left(\sum_i m_i\right).
$$
One can see the error by writing the first-power contribution as
$m\sum_{p\le m,\ p\equiv3(4)}\log p/p+O(\sum_{p\le m}\log p)$; the higher-power contribution is $O(m)$. Thus a purely radial estimate at inert primes, even with all angular costs omitted, pays only half the leading factorial normalization: $\sum_i m_i\log R\le0$ for $R\le1$. The ordinary-place estimate for the different original Kronecker minor cannot be transferred to this determinant. A uniform estimate at moving primes, or another argument paying this same determinant's remaining normalization, is still required. The constructed analytic vectors and nonzero minors do not establish the requested infinite set of usual Tate--Shafarevich finite primary groups.

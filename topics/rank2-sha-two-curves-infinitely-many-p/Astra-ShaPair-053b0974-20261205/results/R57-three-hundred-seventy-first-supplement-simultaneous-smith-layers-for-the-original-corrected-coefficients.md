# R57.371. A simultaneous determinant for the corrected original entries

Fix either $d=137$ or $219$. Use **the same** $E_d,f=8d,Q,a_Q,\Theta=\Theta_d,z,Y$ as in R302 and R308 (the convention without the additional $Y$). Let $t=z^4$, $T=(0,0)$, and define
$$
 [Y^0]\Theta=B(t),\quad [Y]\Theta=z^3 V(t),\quad
 [Y^2]\Theta=z^2 C(t),\quad
 \zeta(z+T)-\zeta(T)=z^3 h(t),\quad R(t)=(C(t)-C(0))/t.
$$
The last definition uses the point $T$, not a choice of lift. Use lower case $b_i,v_i,h_i$ for coefficients and $R_i=[t^i]R$; negative indices on these four series are zero. The exponents follow from the quartic action (the derivative of the last zeta difference is $-x(z+T)$, with $x(T)=0$). In particular $b_0=0$ by the ground central value, and $b_1v_0\ne0$: apply the shifted lattice evaluation in the proof of R308 (1) to $(m,j)=(4,0),(3,1)$, where the two Euler products of exponent 5 converge absolutely at 5 and 4. They are units outside a fixed finite set.

For each $m$ let $\epsilon=0$ or any one standard basis vector of length $m$, and put
$$
 M_{ij}=R_{i+j}-(h_i+\epsilon_i)v_j,\qquad 0\le i,j<m .
$$
All entries belong to one fixed number field. For each sufficiently large inert $p=4u+3$ with $u<m$,
$$
 M_{uu}\equiv K_{2p,3}\pmod p,\qquad
 \mathrm{Sha}(E_d/\mathbf Q)[p]\ne0\ \Longrightarrow\
      v_p(v_u)\ge3,\quad v_p(M_{uu})\ge2 .                 \tag{1}
$$
Here and below work at the study place, with $v_p(p)=1$. Indeed $R_{2u}=c_{2p,2;d}$, $v_u=c_{p,1;d}$, and $h_u-u_{\sigma,d}/p$ is integral by R302 and the integral chord difference with $\zeta(z)$ after removing its pole. The correction uses $b_0=0$. Apply R308 (6) and the evenness of the usual residual dimension: it is always at least two and in the indicated case at least four.

There are unbounded sizes with a choice $\epsilon$ giving $\det M\ne0$. For **every** nonzero such determinant,
$$
 \log|\det M|=-2m^2\log m+O_d(m^2)                         \tag{2}
$$
at each archimedean embedding. We give a simultaneous refinement at the inert primes, with an exact test for excess divisibility and a precision bound on the part involving (1).

## Two exact negative layers and descent to a smaller, fixed matrix

Take the whole interval $u+2\le m\le 2u+1$. Put
$$
 K=2u+2-m,\quad r_2=m-K,\quad r_1=\max(0,2K-u-1),\quad
 L=K-r_1=\min(K,u+1-K).
$$
The elementary divisors of $M$ over the study DVR have precisely $r_2$ valuations $-2$, precisely $r_1$ valuations $-1$, and all the rest are nonnegative (including infinity). After those two blocks have been removed, the **entire** integral block reduces to the following fixed matrix of size $L$:
$$
 P_{ij}=R_{i+j}-2[t^{i+j}]V^2/B+
       \big(2[t^i]V/B-h_i-\epsilon_i\big)v_j,\qquad 0\le i,j<L.          \tag{3}
$$
The divisions are Laurent divisions at zero. In particular the excess
$$
 e_p(M)=v_p(\det M)+2r_2+r_1
$$
is at least the residual nullity of $P$, and is zero exactly when this nullity is zero. With $\epsilon=0$ these are leading sections of a single infinite matrix, not matrices constructed afresh from the reduction of $E_d$.

To prove this, write $\tau=ph_u$, a study unit by R302. Up to $z$-degree $8m-2<4p$, the only possible nonintegral term of $\zeta_T=\zeta(z+T)-\zeta(T)$ is $\tau z^p/p$. Indeed its derivative is integral in this range by the supersingular formal exponential estimate of R341, and the exponent of a nonintegral term would need to be $3\bmod4$ and divisible by $p$. The difference of the linear logarithmic coefficient $\zeta(z+Q)-\bar Q/\mathcal A_d$ and $\zeta_T$ is an elliptic function regular at zero, integral there outside a fixed set. Here $\mathcal A_d=\Omega_d^2/\pi$; use the old algebraic reduced values and the addition law. The remaining logarithmic coefficients through order three of $Y\Theta_{Q,0}$ are integral by the same estimate, being fixed multiples of $x(z+Q),x'(z+Q)$. Thus $B$ and the first two following jets of $e^{-\tau z^pY/p}\Theta$ are integral through this range. Write their coefficients in degrees $4i+3,4i+6$ respectively as $v_i^o,R_i^o$. Then
$$
 v_i=v_i^o+\tau b_{i-u}/p,\qquad
 R_i=R_i^o+\tau v_{i-u}^o/p+\tau^2 b_{i-2u}/(2p^2).           \tag{4}
$$
There is no negative-index contribution from the term $C(0)$.

In $p^2 M/\tau^2\bmod p$ we obtain
$$
        b_{i+j-2u}/2-\mathbf1_{i=u}b_{j-u}.
$$
It is supported on $i,j\ge K$. On that last square it is invertible: the first nonzero antidiagonal $i+j=2u+1$ has $b_1/2$ with just one sign reversed. Call the original last square $D$. The off-diagonal rectangles have at most simple poles, so Schur elimination uses integral operations and changes the first $K$-square by an integral matrix. After multiplying the latter by $p/\tau$ and reducing one gets $v_{i+j-u}$ by (4), as $K\le u$. This has its nonzero block on the last $r_1$ indices, invertible there by $v_0\ne0$. The rest of the Schur complement is integral off that block. The second elimination therefore has no effect modulo $p$ on the first $L$-square. Both assertions about negative layers follow.

To compute the first elimination on the surviving square set $a=u-K$. Label indices of $D$ by $u+r,u+s$ with $-a\le r,s\le a+1$. Let $D',E,F$ be the reductions of $p^2D/\tau^2$ and of the top-right and bottom-left rectangles times $p/\tau$, taking only small indices $i,j<L$. We have
$$
 D'_{rs}=(1/2-\mathbf1_{r=0})b_{r+s},\quad
 E_{is}=v_{i+s}-(h_i+\epsilon_i)b_s,\quad
 F_{rj}=v_{r+j}-\mathbf1_{r=0}v_j.
$$
Indeed the mixed sums of original indices are at most $2u$, where $b_0=0$, and $v_u^o=v_u$. All coefficients used in these reductions are integral.

For column $j$ of $D'^{-1}F$, its entry at $s$ is $[t^{-s}]X_j$, where
$$
 X_j=2(t^{-j}V-v_j)/B .
$$
Indeed $j\le a$, so the series starts no earlier than $-a-1$; truncation above $a$ is immaterial for $BX_j$ through degree $a+1$. Its constant coefficient after multiplication by $B$ is zero, accounting for the reversed row sign. Thus $ED'^{-1}F$ has entry $[t^i]VX_j$, since $i\le a$ and the term involving $b_s$ gives zero. Subtracting this from $M_{ij}$ proves (3).

## How the two original entries can first enter

For precision, compare the same matrix construction after changing the two raw entries
$$
            R_{2u}\mapsto R_{2u}+x,\qquad v_u\mapsto v_u+p y
$$
at this place, with $x,y$ arbitrary integral. This comparison of inputs does not assert that varying them independently is realized by an elliptic curve. It includes setting both to zero since the raw entries are integral and $v_u\in pO$. Put $q=2r_2+r_1$. The normalized determinant $p^q\det M$ changes by an element of
$$
 \begin{cases}
 p^2 O,&K>L,\\
 p O,&K=L .
 \end{cases}                                                   \tag{5}
$$
In the second case one can give the **full first variation**. Write $e$ for the last basis vector in the $K$-square, $e_+$ for the last in $D$, and $\Delta$ for changed minus initial. Then
$$
 \Delta(p^q\det M)\equiv
 -p\,x\,\tau^{2r_2-1}\det D'\,
 \operatorname{tr}\left(\operatorname{adj}(P)
 (e e_+^tD'^{-1}F+E D'^{-1}e_+ e^t)\right)\pmod{p^2}.           \tag{6}
$$

In fact (6) vanishes except at the unique possible prime
$$
                  2K=u+1,\qquad 8m=3(p+1).                  \tag{7}
$$
Here we take study primes large enough that $u>2$. At (7) the trace on the right of (6) is
$$
                 (4v_0/b_1)\det P_{[0,K-2],[0,K-2]}.
$$
Thus across this entire interval there is at most **one** place of rational prime index where first variation could read the raw second coefficient. The raw first coefficient, when modified within its automatic divisibility, does not affect that digit anywhere.

To see this, keep lifts $\widehat D=p^2D/\tau^2$ and $\widehat E,\widehat F$ of the two rescaled rectangles, now with **all** $K$ small indices. The large square changes by $O(p^2)$ in these coordinates. In the first square of size $K$ there is no change at all. In the rescaled rectangles only the two end positions can change modulo $p^2$, by $px/\tau$: on $i+j=2u$ the first possible index is $K-1$, and the term involving $py$ and a polar $h_i$ is confined to the large square. The first Schur complement is
$$
 S=M_{[0,K-1],[0,K-1]}-\widehat E\widehat D^{-1}\widehat F.
$$
The full normalized determinant is $\tau^{2r_2}\det\widehat D\cdot p^{r_1}\det S$. If $K>L$, multiply the last $r_1$ rows of $S$ by $p$. The resulting integral matrix has zero lower left block modulo $p$; modulo $p^2$ the change is supported only in its upper right block and is divisible by $p$. No determinant change survives. For $K=L$ direct first-order expansion gives (6), including for singular $P$.

Finally when $K=L$ we have $a\ge K-1$ and $a>0$. Both the last row and the last column of $D'^{-1}$ are supported on the first index $-a$, with entry $2/b_1$, by the antidiagonal just proved. Hence the two products $e_+^t D'^{-1}F,E D'^{-1}e_+$ are $2/b_1$ times the row $(v_{j-a})_j$ and column $(v_{i-a})_i$. Both vanish unless $K=a+1$, when both are supported at the last small index. This proves (7) and the cofactor formula.

## Height and the excess budget

Here are details giving (2) and an aggregate bound, to distinguish this computation from local tests on unrelated matrices. Use the fixed field generated over $\mathbf Q(i)$ by the old torsion, the character values and the algebraic reduced zeta values. The latter are equivariant at these marks: iterating
$$
 e_{(j+1)Q}=e_{jQ}+e_Q+\text{chord}(jQ,Q),
 \qquad e_Q=\zeta(Q)-\bar Q/\mathcal A_d
$$
through $j=f-2$, using the tangent at the first step and $e_{-Q}=-e_Q$, expresses $fe_Q$ rationally in the torsion coordinates. The square lattice quasi-periods give the displayed reduced values independent of the lift. Consequently the logarithmic jet formulas used above realize every complex conjugate by the same finite sums at marks of the same order, with conjugated weights.

At the specified complex embedding the absolutely convergent shifted lattice expansion of R308 (1) for $(4k+6,2)$ yields
$$
 R_k=\sum_{j\ge1}w_j z_j^k,\quad z_j=\xi_j^{-4},\quad
    w_j=\frac{4a_{Q_j}\bar\xi_j^{\,2}}{2\mathcal A_d^2\,\xi_j^7},
 \qquad \xi_j\in Q_j+\Omega_d\mathbf Z[i],
$$
one representative per unit orbit. The four contributions are equal since $a_{iQ}=i a_Q$. The nodes are distinct and infinitely many, the weights nonzero. Ordered by absolute value of $\xi_j$, they satisfy $|z_j|\ll_d j^{-2}$, $|w_j|\ll_d j^{-5/2}$. At all other embeddings the same bounds hold after combining associates, whether or not cancellations occur. Thus $\sum R_k X^k$ is nonrational by its actual poles, with normal convergence away from the poles. The leading-minor argument of R341 (apply it to the functional $X^k\mapsto R_k$) gives unbounded sizes for which $H=(R_{i+j})$ is invertible. If $M$ for zero perturbation is singular at one of those sizes then $v^tH^{-1}h=1$, with the size-$m$ columns $v,h$. Any coordinate where $v^tH^{-1}\ne0$ gives a successful perturbation, by the determinant lemma.

For each archimedean embedding the Cauchy--Binet estimate in R341 gives the upper bound in (2) for $\det H$. It gives the same for every cofactor: each alternant with one missing degree is a Vandermonde times an elementary symmetric polynomial, by expanding a Vandermonde with one extra variable. The extra factors cost $\exp(O_d(m))$ since the nodes are bounded. More explicitly, for $k=m,m-1$ selected nodes in order, the product of squared differences is at most
$\prod_{a=1}^k(C_d a^{-2})^{2(k-a)}=\exp(-2m^2\log m+O_d(m^2))$;
the sum of products of absolute weights is at most $(\sum|w_j|)^k$. Pass from truncations by absolute convergence. The entries of $h,v$ cost $\exp(O_d(m))$ by analyticity at zero. Expanding the rank-one update proves the asserted upper bound for $\det M$.

For a rational prime $\ell$ use $D_\ell=\ell-1$ if split, $\ell^2-1$ if inert, away from a fixed exceptional set including 2, 3, the primes of $f$, and field ramification. At every place over such a good prime a coefficient of degree $n\le 8m$ of $x(z+Q)$, $x'(z+Q)$ or the translates at $T$ costs at most $n/D_\ell$ in denominator valuation by R341, using the integral invariant derivative. The translated reduced zeta costs at most $n/D_\ell+\lfloor\log_\ell(8m)\rfloor$ by one integration. The $Y^2$ jet has at most three such factors, the $Y$ jet two; the product $h_i v_j$ again has at most three. In each entry the total $z$-degree is at most $4(i+j)+6$. If $D_\ell>8m$, the $D_\ell$ cost is unnecessary by integrality of valuations before integration. At the finitely many exceptions the fixed addition-law expansions, or invariant derivatives divided by factorials as in R341, cost $O_d(m)$ per entry.

Thus a denominator allowance is $A_\ell=C_dm^2$ at the exceptions and otherwise
$$
 A_\ell=3m\lfloor\log_\ell(8m)\rfloor+
                 \mathbf 1_{D_\ell\le 8m}(4m^2+2m)/D_\ell .
$$
At the study places above our interval take instead the exact negative allowance $2r_2+r_1$. This changes the weighted sum of allowances times log primes by $O_d(m^2)$ by Chebyshev. The sum is therefore $2m^2\log m+O_d(m^2)$ by the split-prime Mertens estimate and convergent inert series of R341. The product formula for $\det M\ne0$, with local degrees divided by the fixed field degree, now bounds the total nonnegative finite excess times log primes by $O_d(m^2)$, and gives the matching lower bound in (2) at each embedding. In particular
$$
 \sum_{\substack{p=4u+3\ {\rm prime}\\ u+2\le m\le 2u+1}}
    \operatorname{null}_{p}P_L\,\log p
 \ \le\ \sum_p^{\rm same} e_p(M)\log p=O_d(m^2)               \tag{8}
$$
for large $m$ of nonzero determinant, using one study place per prime.

The issue with using this budget to force nonvanishing is precise. Even setting the two original entries equal to zero locally makes no change in the first two normalized digits except possibly at (7). Thus one cannot read an additional large rank loss due to (1) from the two polar blocks or the first integral reduction. There can still be arithmetic relations with other entries, or an effect at higher precision. No claim of nonvanishing for unbounded primes follows here.

Sources in this session: R302 (original correction and its unit), R308 (1), (6) (actual raw positions and usual Selmer bound), R341 (formal exponential, determinant and product formula arguments).

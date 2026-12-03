# R25 supplement — Arbitrarily large true Hankel minors attain the first Frobenius radius

**Status: proved intermediate result. The matrices here are the true one-variable primitives, rather than the two-variable R4 array. This is an exact infinite-size statement at each fixed prime, not an infinitude result for study primes.**

The actual first-shell change and all-weight integrality are [R24](R24-all-original-weights-and-the-next-secondary-digit.md). The fixed-conductor high-weight nonvanishing input is the original common-800 comparison and the Greenberg use recorded in [R16 supplement](R16-supplement-full-finite-gaussian-orbit-and-sharp-tradeoff.md).

Fix a sufficiently large inert prime, one of the two actual conductor-800 numerators, and $M=p+1$. Put $j_m=[X^m]J$ in its original period chart and use the genuine radial series of the first-shell Frobenius result $V(z)=\sum_{k\ge1}v_kz^k$ in $z=Z^M/p$. Define $t_p=\min_k v_p(v_k)$. This is a finite integer: the radial series is not identically zero since its coefficients in $X$ at the high weights $jM$ are nonzero by the original common-800 toric comparison and the fixed-conductor Greenberg witness at large multiples of four. An invertible radial-coordinate change takes it to those that occur in $V$. Also $v_p(v_k)\ge k-v_p(k)\to\infty$. These bounds and the zero constant make $P(z)=p^{-t_p}V(z)\bmod p$ a **nonconstant polynomial**, whatever the value of $t_p$. In particular this applies under true usual infinitude without postulating that the cubic coefficient is nonzero.

Let $Y=X^M/p$. The integral first-shell reduction gives $z=z(Y)$ with $Y=z/(1+\bar\lambda z)^{p+1}$ and $z=Y+O(Y^2)$. Hence the exact central normalized sequence
$$
          \sum_{j\ge0}p^{j-t_p}j_{jM}Y^j\bmod p=P(z(Y))
$$
is not rational in $Y$. In fact on the projective $z$-line the nonconstant polynomial on the right has a pole at $\infty$ and is regular at $0$. Both points map to $Y=0$, so it cannot be the pullback of a rational function on the $Y$-line. Equality of the formal branches would imply equality in $k(z)$ by substitution at $z=0$.

A nonrational series $\sum c_iY^i$ over a field has infinitely many invertible *leading* Hankel squares $[c_{i+j}]_{0\le i,j<n}$. Here is an elementary verification. Let $L(t^i)=c_i$. Suppose $k$ is the largest invertible size, including size zero. The monic polynomial $Q=t^k+\sum_{i<k}a_it^i$ is uniquely determined by $L(t^jQ)=0$ for $0\le j<k$. If all further such values vanish, their recurrence makes the series rational. Otherwise let $m\ge k$ be the first subsequent nonzero one. For the size $m+1$ Gram matrix choose the monic basis $1,\ldots,t^{k-1},Q,tQ,\ldots,t^{m-k}Q$. The two parts are orthogonal because their cross products involve $L(t^jQ)$ only with $j<m$. The second block has zero entries below total exponent $m-k$ and the same nonzero value $L(t^mQ)$ on the anti-diagonal, so it is invertible. This contradicts maximality. For $k=0$ take $Q=1$ and the same argument.

Consequently, for each original curve and each such fixed $p$ there are infinitely many $n$ for which its actual finite central entries obey the exact valuation
$$
 v_p\det[j_{(i+j)M}]_{0\le i,j<n}=n t_p-n(n-1).
$$
Indeed scaling rows and columns by $p^i,p^j$, and every row by $p^{-t_p}$, gives precisely the integral Hankel matrix of the preceding series. This proves there is no additional positive quadratic valuation at all sizes after this normalization, even if all the central coefficients have the genuine higher initial order from usual infinitude.

For the full ordinary Taylor Hankel of the actual *unaveraged* $J$ there is likewise an infinite sequence with
$$
        v_p\det[j_{i+j}]_{0\le i,j<n}
                            =(4n-n(n-1))/(p+1).
$$
Here adjoin $\pi$ with $\pi^M=p$. The first-shell change reads $x=X(\pi s)/\pi=s/(1+\bar\lambda s^M)$ on reduction. Its inverse $s=s(x)$ is formal with leading term $x$. Write $w$ for the integral parameter on the target elliptic curve. The based $w(P(t))$ is an integral power series of order four and unit fourth coefficient. The formal target logarithm is $w+\sum_{l\ge2}\gamma_l w^l$, with $v_p(\gamma_l)\ge-v_p(l)$ from its integral differential. For $l\ge2$ one has $(4l-4)/(p+1)>v_p(l)$: for $p\nmid l$ this is immediate, and for $p^a\mid l$ use $4(p^a-1)/(p+1)>a$ for $a\ge1,p\ge7$. It follows coefficientwise that $J(\pi s)/\pi^4$ is integral with reduction $j_4s^4$. Inverting the integral parameter at its unit leading coefficient yields the same residue evaluated at $s(x)$. The polynomial $j_4s^4$ is nonrational in $x$ by the two preimages of $x=0$, as above, and the elementary Hankel argument gives the asserted exact value along unbounded sizes.

The normal sizes need not coincide for different primes or curves. The first Hankel uses a $p$-dependent weight spacing, while the second uses consecutive weights and is a fixed one-variable matrix. Neither is the bivariate R4 Kronecker minor. Their role is to distinguish fixed-prime quadratic gain in these actual one-variable arrays from finite changes of the central normalization.

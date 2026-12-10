# R57.388. Independent reductions over all places versus a rank-one controlled rectangle

Take the two genuine numbers $W,W_*$ of R386–387 with the same choices for both curves. Put $J=\lfloor\sqrt{\log x}\rfloor$ and raise the fixed exponent 16 in $M$ to $2J+16$. Thus $\log M=O(\sqrt{\log x})$ still, and the prime-power component is cyclic on rational units. The energy proof of R385, with the alterations of R387, is unchanged. All conclusions below concern the resulting choices, outside $O(x/(\log x)^3)$ study primes of the interval, with the same sharp leading constant of the common multiplication integer.

Put $F_0=L(W)=L(W_*)$, $\mathfrak p$ the selected prime of $L$, and $k$ its residue field. The complete splitting proved in R387 gives
$$
 \mathcal R=\mathcal O_{F_0}/\mathfrak p\mathcal O_{F_0}
                \simeq k^{[F_0:L]} .
$$
One can equally work with the semilocal ring at $\mathfrak p$; all numbers reduced below are integral there. Write $T=\tau|_{F_0}$, where $\tau$ is the fixed auxiliary Frobenius of R386, and $\tau_j$ for the signed translates of R387, $j\in I=\{-1,0,1\}^s$. Write $d'=|I|$.


Each of the following two lists is linearly independent in $\mathcal R$ **over $k$**:
$$
       T^e\tau_j W_*,\qquad T^e\tau_j W,\qquad
                      j\in I,\quad 0\le e\le 2J.                    \tag{1}
$$
In particular $W$ itself is a unit at some place above $\mathfrak p$ even in the possible case $C_3(B)=0$. This last unit at an unspecified place need not be a G1 witness. On the controlled places we prove a contrasting exact statement below.

## Separation from the characteristic-zero orbit orders

Put $t=\bar\pi/\pi$, for the fixed auxiliary prime element of R386. We first ensure that $t^4$ and $t^2$ on reduction are not eigenvalues of $T$ on $\mathcal R$. The argument tolerates the large final class multipliers of R385: no smoothness of the entire menu is required.

Let $Y=(\log x)^8$. Except at $o(x/\log^3 x)$ inert primes of the interval, the order of $t^4\bmod p$ has a prime factor $r>Y$. In fact primes where the order is at most $B=x^{1/3}$ divide the product of the absolute norms of the nonzero numbers $\bar\pi^{4j}-\pi^{4j}$, $1\le j\le B$. Its logarithm is $O(B^2)$. At the remaining primes the order divides $p+1$ by conjugation. If all its prime divisors are at most $Y$, multiply them with multiplicity until reaching a divisor $D\in[B,BY]$ of $p+1$.


For $\eta=15/16$ the count of such candidate $D$ is at most
$$
 (BY)^\eta\prod_{v\le Y,\ v\ {\rm prime}}(1-v^{-\eta})^{-1}
             \le (BY)^\eta \exp(O(Y^{1-\eta}))=B^{15/16+o(1)}
$$
by summing the logarithm even over all integers $v\ge2$ up to $Y$. Each costs $O(x/B)$ candidates for $p$, giving a power saving.

The full division group over $L$ has order dividing
$H_x=|(\mathbf Z[i]/m_0m_x)^\times|$ by the CM action, where $m_x$ is the common label multiple. In particular $H_x\le(m_0m_x)^2$ and $\log H_x=O(\log x\log\log x)$. This integer is independent of the retained prime. The number of $p$ with $p+1$ divisible by some prime factor $r>Y$ of $H_x$ is at most
$$
       O((1+x/Y)\log H_x)=o(x/\log^3 x).
$$
Thus the order of $t^4$, hence also of $t^2$, fails to divide $H_x$. Since $T^{H_x}=1$, the two operators $T-t^4,\ T-t^2$ on $\mathcal R$ are invertible. This uses only the polynomial identity and does not assume semisimplicity in characteristic $p$.


## A finite-window linear independence argument

Let $V:k^{d'}\to\mathcal R$ have columns $\tau_j W_*$, and let $E:\mathcal R\to k^{d'}$ evaluate after $\tau_{-i}$, $i\in I$, at the chosen place. R386–387 give
$$
                    ET^e V=(t^4)^e U,\quad 0\le e\le2J ,
$$
where $U=EV$ is the nonsingular tensor matrix including its nonzero scalar. Indeed the degree-eleven filter may start at every such $e$, because the data are uniform modulo $\ell^{2J+16}$ and $e+11\le 2J+16$. The six-frequency calculation is identical on this longer range, with the same plus polynomials of degree at most two.


If $\sum_{e=0}^{2J}T^e V c_e=0$, apply $E$. Invertibility of $U$ shows that the vector polynomial $\sum c_e Z^e$ vanishes at $t^4$. Divide it by $Z-t^4$. Substituting back shows the quotient is a relation of the same kind, since $T-t^4$ is invertible. Iterating proves every coefficient zero. For the second list use the exact identity
$$
                   (T-t^4)W_*=(T-t^2)W
$$
from the definitions of the two filters. The resulting invertible map on $\mathcal R$ commutes with all the translates, proving (1). Thus the independence concerns the actual reduced numbers and not just characteristic-zero linear algebra.

## The controlled submatrix

For $i,j\in I,\ 0\le r,e\le J$, form the square matrix
$$
         \left( T^r\tau_{-i} T^e\tau_j W\bmod\mathfrak P
                                  \right)_{(r,i),(e,j)}.
$$
Its $n=(J+1)d'$ rows represent different places: equal places would give equal automorphisms by complete splitting, impossible by (1). R386 gives the entries explicitly as
$$
      u^2 P(t^2) C_3(B)\,(t^2)^{r+e}
                         (\bar g_{j-i}/g_{j-i})^2 .
$$
Thus the rank is exactly $\epsilon=\mathbf1_{C_3(B)\ne0}$. On the other hand the restriction to these columns **without** the row restriction has rank $n$ by (1). In particular at least $n-\epsilon$ other places are needed to recover the columns, and that many additional independent rows exist. The same square for $W_*$ has rank $d'$, since it is the invertible matrix $U$ tensored with the nonzero outer product of two geometric vectors.


Equivalently, over the local integers of $L$ at $\mathfrak p$ the span of the $n$ full columns of $W$ is a direct summand in the semilocal integral lattice. A maximal minor is a unit by (1); projection onto its rows supplies a left inverse. This remains true in the case where **every entry** on the indicated $n$ rows is in the maximal ideal. Such a case would imply $[F_0:L]\ge 2n$. No positive index in the full lattice can be deduced from the rank loss on those selected rows alone. In particular, finding a unit among unrestricted conjugates, even for almost every inert prime, does not prove the required nonvanishing on the specified original orbit.

# The first unshifted original weight and every prescribed multiple of it admit unbounded confluent orders with an exact fixed digit correction

In the [fixed trace multiplier construction](2026-12-13-finitely-many-fixed-cm-trace-multipliers-give-four-exact-native-digits-in-the-small-confluent-ratio-on-an-unbounded-sequence-of-determinant-orders.md) on $A:y^2=x^3+225$, one may prescribe **any** integer $k\ge1$ before choosing the determinant order. For this $k$ there are arbitrarily large fixed $m\ge2$ and a fixed list of genuine CM multipliers $j$, with fixed rational weights $w_j$, such that for $n=k(p-1)$ and every sufficiently large ordinary $p=\pi\bar\pi$ the nonzero ratio
$$
  Y_{p,k,m}=\frac{S_\pi((n+k)!^m B_{n,m})}
                    {\sum_j w_j S_{j\pi}((n+k)!^m F_{n,m})}
$$
satisfies
$$
 \min\{-v_\pi Y_{p,k,m}-r_{k,m},4\}=\min\{v_pJ_{k(p-1)},4\},\qquad
               r_{k,m}=\#\{0\le i<m:12i<k\}.                          \tag{1}
$$
In particular $k=1$ reads the actual first weight $p-1$ with exactly one additional marked digit of valuation. This case requires no choice among different positive multiples of $p-1$. The archimedean and full moving-weight height estimates of the preceding theorem hold with the same $A_0=m(n+1)+6m(m-1)$ and $D=n+12(m-1)+1$:
$$
 \log|Y_{p,k,m}|\le-\tfrac12(A_0-D)\log p+O_{k,m}(n),\qquad
 h(Y_{p,k,m})\le\tfrac12 A_0\log p+\tfrac12 mn\log n+O_{k,m}(n).     \tag{2}
$$
The functions $B,F$ are the determinant and the product of the diagonal of the divided derivatives at the original point; $S_\alpha$ is the trace over nonzero $\alpha$-division points.

## The exact residue matrix at the prescribed weight

Let $G_0(z)$ denote the old elliptic function in the complex additive parameter and put
$$
    b_j=[z^{6j}]\,z^k\,\partial_z^kG_0(z)=
       \begin{cases} 0,&6j<k,\\ J_{6j}/(6j-k)!,&6j\ge k.\end{cases}
$$
These are rational numbers and their generating function is not rational. Indeed $z^k\partial_z^kG_0(z)$ is six-unit invariant, and it still has a pole at every nonzero lattice translate of an old pole. A rational Taylor series in $z^6$ would contradict these infinitely many poles by analytic continuation. Its Hankel form therefore has zero radical. The leading-block argument of the preceding theorem yields arbitrarily large $m$ for which the rational determinant $\det[b_{i+j}]_{0\le i,j<m}$ is nonzero.

Use any such order, discard its finitely many bad primes, and write $d=6(i+j)$. The normalized entry of the matrix at $O$ is
$$
                      \frac{(n+k)!}{(n+d)!}\,J_{n+d}.
$$
If $d<k$, the numerator product contains $n+k=kp$, and all its other factors are $p$-units for $p$ sufficiently large. If $d\ge k$, the factorial ratio is a $p$-unit with residue $1/(d-k)!$. The native moment comparison gives $u_p^{-n}J_{n+d}\equiv J_d\bmod p$ for $d>0$. It follows that after the common unit marking each entry reduces to $b_{i+j}$. Thus the normalized determinant is integral and a unit at the origin. It is integral on the entire good complement of the old poles for this prime. The connected $\pi$-torsion then gives a genuine unit numerator in (1).

In the normalized diagonal product, exactly those $d=12i<k$ contribute one digit from the factorial ratio. All $J_{n+d}$ with $d>0$ are $p$-units, since $J_d$ is a fixed nonzero derivative. The factor with $d=0$ is the genuine original $J_n$. Therefore
$$
                   v_p((n+k)!^m F_{n,m}(O))=v_pJ_n+r_{k,m}.            \tag{3}
$$
This calculation includes the reference digit at $k=1$.

## Restoring that many digits with the fixed complete division traces

The pole degree of the normalized product is $A_0$. Its integrality near each old pole after multiplication by the $A_0$th power of the integral local parameter was checked above: factorial denominators with $d>k$ consist only of $p$-units. In the additive old-pole trace expansion all of its coefficients $C_l$ at the marked prime still have valuation at least $-A_0/(p-1)$, by the integral-parameter comparison in the preceding theorem. Take $L=mk+r_{k,m}+6$ and the Lagrange weights for evaluation at zero on $j=1+90t$, $0\le t\le L$. Exactly the same identities $\sum w_j=1$, $\sum w_jj^l=0$ for $1\le l\le L$ cancel the constant norm term and the first trace coefficients. The remaining tail has valuation at least $r_{k,m}+4$ since $A_0/(p-1)=mk+O_m(1/(p-1))$. The weighted denominator is thus congruent to the negative of the genuine value in (3) to the required precision. This proves (1).

The common replacement of $n!$ by $(n+k)!$ costs $O_{k,m}(\log n)$ in the separated archimedean estimates and cancels from the ratio. The list of $j$ remains fixed, with a unique largest node. Its top coefficient, the old Euler product for the $m$th power of the primitive residue character, ensures nonvanishing of the denominator for large $p$. Outside the marked prime, clearing the $O_{k,m}(1)$ additional integer factors $n+a$ costs $O_{k,m}(\log n)$ as well. The good inert common integral divisors from the original derivatives of order at least $n$ remain available. This proves (2). The estimate does not bound $v_pJ_{p-1}$ independently of $p$; (1) identifies its four relevant digits in this fixed list of trace operations.

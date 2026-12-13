# One moving inert Euler factor prescribes the real error while every small ordinary prime keeps its entire original denominator

Let $A:y^2=x^3+225$, and let $A_r\in\mathbf Q_{>0}$ be the [fixed balanced ratio of the original positive derivatives](2026-12-13-one-positive-rational-sequence-has-every-original-ordinary-order-as-an-exact-denominator-slope-and-a-simultaneous-smooth-part-threshold.md). Fix any $\beta>0$. For large $n$ choose any rational prime $q\equiv2\bmod3$ in $[n^{\beta/2},2n^{\beta/2}]$; it is inert in $K=\mathbf Q(\sqrt{-3})$. Such primes exist by the prime number theorem in progressions. Write $Q=q^2$, let $k$ be any fixed integer $>26\beta+4$, and put $r=6\operatorname{lcm}(1,\ldots,n)^k$.

There are positive rationals $Y_n,T_n$ given by finite Euler corrections to $A_r$ and $1$, respectively, with
$$
 \frac{Y_n}{T_n}-1=(1-q^{-6})^2 q^{-r-1}(1+o(1))>0,\qquad
                         h(T_n)=O_\beta(Q).                              \tag{1}
$$
For **all** sufficiently large split primes $\ell\le n$ at once,
$$
    v_\ell(\operatorname{den} Y_n)
       = v_\ell(\operatorname{den} A_r)
       = v_{\mathfrak l} C_\ell((1+\ell)^r-1)
       \ge (2+t_\ell)(1+k\lfloor\log_\ell n\rfloor),                   \tag{2}
$$
where $C_\ell$ is the original ordinary characteristic-series comparison and $t_\ell$ is the usual excess corank on the fixed curve. The cutoff for $\ell$ is independent of the moving primes $q,n$ and the set of deleted Euler factors. In particular
$$
           \log\operatorname{den}(Y_n)
                 \ge (r+1)\log q-O_\beta(Q).
                                                                         \tag{3}
$$
Thus an arbitrarily large constant multiple of $r\log n$ can be required of the full denominator while preserving all the original local readings in (2). The positive sign and leading coefficient in (1) hold along the entire sequence.

## Corrections in the fixed rational field

Write $L_s=\sum_{(m),\ (m,90)=1}t(m)/m^{s+1}$ for the original untwisted Hecke series at a multiple $s$ of six, with the usual unit-compatible choice of generators. Then $A_r=L_{r+6}^2/(L_rL_{r+12})$. Let $\mathcal S$ consist of the prime ideals prime to $90$ of norm at most $2Q$, with the one inert ideal $(q)$ omitted. Take any generator $m$ of each such ideal. The balanced correction
$$
 E(s)=\prod_{\mathcal S}
   \frac{(m^{s+7}-t(m))^2}{(m^{s+1}-t(m))(m^{s+13}-t(m))}
$$
is defined even at $s=0$. Every factor is invariant under changing $m$ by a sixth root of unity, as the net weight is zero. Grouping conjugate primes gives a positive rational product for $s=0$ and for every positive multiple of six: the two factors at a split pair are conjugate, and an inert ideal has a positive rational generator and $t(m)=-1$. The latter equality follows from $\psi_A((q'))=-q'$ for a good inert rational prime $q'$. Define
$$
                   T_n=1/E(0),\qquad Y_n=A_r E(r)/E(0).
$$
At each prime in the finite product the contribution to $h(E(0))$ is $O(1+\log\operatorname{Nm}(m))$, since its powers are fixed and $\lvert m\rvert=\sqrt{\operatorname{Nm}(m)}$. The Chebyshev bound for prime ideals gives $h(T_n)=O(Q)$.

At a place above a sufficiently large $\ell\le n$ split in $K$, and for $m$ a local unit, one has
$$
       m^r\equiv1\bmod\mathfrak l^{1+k\lfloor\log_\ell n\rfloor}.
$$
This follows by first taking the $(\ell-1)$st power and then using the integer $\ell$-valuation of $r$, since $\ell-1\mid r$. If $j=1,7,13$, the nonzero old algebraic integer $m^j-t(m)$ has absolute norm at most $( (2Q)^{j/2}+1)^2$. Its valuation is therefore less than $1+k\lfloor\log_\ell n\rfloor$, uniformly in $\ell\le n$, for large $n$. Indeed the logarithm of the norm is at most $13\beta\log n+O_\beta(1)$, and $\log_\ell n<2\lfloor\log_\ell n\rfloor$ except at endpoints where the weak inequality suffices. It follows that $m^{r+j}-t(m)$ and $m^j-t(m)$ have identical valuations. If $m$ is not a local unit both differences are already units. Multiplying the three equalities at every prime ideal in $\mathcal S$ gives $v_\ell(E(r))=v_\ell(E(0))$. The exact local assertion (2) is now the original result applied to $r$; the factorial correction in $A_r$ is a unit since $r$ is divisible by $\ell$ and $\ell>12$.

## The single surviving low Euler factor

Multiplying $A_r$ by $E(r)$ deletes from each of the three Hecke series precisely the Euler factors in $\mathcal S$. This follows directly by writing the Euler deletion as $1-t(m)/m^{s+1}$, whose powers of $m$ cancel in the balanced ratio. In the corrected series at weight $s$ the one surviving Euler factor below $2Q$ equals $(1+q^{-s-1})^{-1}$. After taking it out, every nonidentity ideal in the remaining Dirichlet series has norm greater than $2Q$. The absolute value of its tail is bounded by
$$
                       \zeta_K(2)(2Q)^{2-(s+1)/2}.
$$
Thus at $s=r,r+6,r+12$ the corrected series equals the displayed inert factor times $1+O((2Q)^{2-(s+1)/2})$. In the balanced ratio the exact contribution of that inert prime is
$$
        \frac{(1+q^{-r-1})(1+q^{-r-13})}{(1+q^{-r-7})^2}
               =1+\frac{q^{-r-1}(1-q^{-6})^2}{(1+q^{-r-7})^2}.
$$
The additive error from the remaining factors, after division by $q^{-r-1}$, is $O(Q^2 2^{-(r+1)/2})$, which tends to zero. This proves (1). For distinct rationals $Y_n,T_n$, their absolute distance is at least the reciprocal of the product of their reduced denominators. Combine (1) with the bounds for $\log^+T_n$ and for its denominator to obtain (3).

For example the selected small ordinary logarithmic denominator mass on the left of (2), summed with weights $\log\ell$, has baseline $(1+k)n+o(n)$ because split primes have density one half. If all but finitely many have infinite usual primary it is at least $2(1+k)n+o(n)$. These distinctions concern the smooth part. The larger lower bound (3) for the full denominator does not distinguish the finiteness cases. The construction shows directly that a strong real approximation, even with a prescribed sign and leading term and with all small ordinary places calibrated, does not provide the missing upper bound on the smooth part.
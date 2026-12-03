# Exact inert reduction rank of the original diagonal Hankel matrix

**Proved intermediate result.** Put $a_t=S_{4t,4t,d}$ for $t\ge0$, $d=137,219$, with $a_0=0$. For every sufficiently large inert $p\equiv3\pmod4$ and any place of the fixed coefficient field above $p$, set
$$
              T_p=(p^2-4p-1)/4,\qquad n_p=T_p+1.
$$
The reduction of this actual sequence has last nonzero entry at the explicitly given index $T_p$:
$$
                         \bar a_{T_p}\ne0,\qquad
                         \bar a_t=0\quad(t>T_p).                    \tag{1}
$$
It follows that $H_n=(a_{i+j})_{0\le i,j<n}$ has $\det H_{n_p}$ a $p$-unit, and that $\operatorname{rank}(H_n\bmod p)=n_p$ for every $n\ge n_p$. In particular infinitely many specified leading Hankel minors are nonzero in characteristic zero. A uniform inequality $v_p(\det H_n)\ge c n^2/p-O_d(n\log(n+1))$ for all sufficiently large inert $p$ and all $n$, with fixed $c>0$, is impossible.

**The normalization at an inert prime.** Let $u_m=m!\kappa_{d,m}$ for the fixed original weight-one section in the exact period coordinate. The [original central-jet comparison (4)–(5)](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md), transported to both $d$ as in [the 219 comparison](../../Astra-ShaPair-4ec5e805-20261203/results/R4-e219-e3-matched-central-squareclasses-and-original-row.md), and the [original single-diagonal critical-value identity](R3-one-original-diagonal-moment-detects-usual-finiteness.md) give
$$
             S_{m,m,d}=C_d B_d^m u_m\qquad(m>0,\ 4\mid m),            \tag{2}
$$
where the prefactors can be taken to be units at all the places in question after fixed finite exclusions. To see the normalization explicitly, the source expresses $\kappa_{d,m}$ as a fixed nonzero marked multiplier times
$$
 {Z'_d(0)^m\over\Omega_d}\,{f_d^{m+1}\over\bar f_d^m}
              L(\bar\psi_d^{2m+1},m+1).
$$
Here $\Omega_d=\beta/\sqrt d$, $f_d=(1+i)^3d$ is the conductor generator, and $Z'_d(0)=-3\pi_{\mathbf R}/(4d^4\Omega_d^2)$. The fourth-power block makes the conductor phase constant. The marked smoothing is a single scalar before taking any Taylor coefficients. Indeed [the actual transverse result, equation (3)](../../../rank2-sha-infinitely-many-p/results/R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md) proves the identity of sections on the marked family $F_D(\tau)=-24(n_0^2-n_0)F(\tau,1)$: $\sum_{U\in E[n_0]}E_1^*(T+U)=n_0E_1^*(n_0T)=n_0E_1^*(T)$ everywhere because $n_0\equiv1$ on all marking orders, and the odd quotient doubles the translated divisor. Simultaneous conjugation can be used in either labeling. The multiplier $n_0^2-n_0^j$ for the separate highest-critical derivatives of the division function along the elliptic fiber is absent from this derivative of the section along the marked modular curve. Equation (4) of [R3](R3-one-original-diagonal-moment-detects-usual-finiteness.md) then gives (2) with $B_d=-4d^3/3$ up to a fixed dyadic phase, and $C_d$ fixed nonzero algebraic. Alternatively algebraicity of $C_dB_d^4$ follows from the fixed nonzero algebraic coefficients at $m=4$ and the displayed scaling. The [weight-four result R25](../../Astra-TwoSha-421b40c0-20261203/results/R25-order-four-theta-germs-and-full-hadamard-squares.md) proves that both original $L(\bar\psi_d^9,5)$ are strictly positive, so $u_4\ne0$ and is a unit after the same type of finite exceptions. The coefficient $u_0=0$ since both original $L(E_d,1)$ vanish.

**Truncation in all higher degrees.** Put $M=p+1$ and $e^M=p$. In the integral rescaling of [R22](../../Astra-TwoSha-421b40c0-20261203/results/R22-all-original-angular-sectors-and-divided-derivative-congruences.md) one has $q=1/B$, $W(y)=X(ey)/e$ integral with integral compositional inverse and $B(ey)$ integral. The integrality assertions on the whole formal series follow from [the hypergeometric bounds for all coefficients](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md). The actual original tame section $F_d$ is integral in the fixed smooth algebraic local parameter $t$ outside a fixed exceptional set (this local parameter is available also at inert primes). Hence
$$
 \sum_{m\ge0} e^m\kappa_{d,m} W^m
       =\left. B(ey)F_d(ey)\right|_{y=W^{-1}(W)}
$$
is integral in the ramified extension. In particular $v_p(\kappa_{d,m})\ge-m/M$ for all $m$. The fixed field of these coefficients is unramified at sufficiently large $p$, so the lower bound is at least $-\lfloor m/M\rfloor$. For $m\ge p^2$,
$$
 v_p(u_m)\ge\lfloor m/p\rfloor+\lfloor m/p^2\rfloor-\lfloor m/(p+1)\rfloor\ge1 .
$$

For $m=jp+s<p^2$ with $0\le j,s<p$, the actual inert divided-derivative formula R22 (2) gives zero reduction if $s<j$; otherwise it gives
$$
              \bar u_{jp+s}=(-c_d)^j
                   \left({s!\over(s-j)!}\right)^2\bar u_{s-j},
                         \qquad \bar c_d\ne0.                       \tag{3}
$$
For $4\mid m$, one has $s-j\equiv m\bmod4$. If $j>p-5$, the only nonnegative possible multiple of four among $s-j$ is zero, and its coefficient is $u_0=0$. For $j=p-5$, $s=p-1$ the residual index is four, and (3) is nonzero since all indicated factorials and $u_4$ are units. This is $m=p^2-4p-1$. Combined with the higher-degree bound and (2), this proves (1). Reversing the $n_p$ columns of $H_{n_p}$ gives a triangular reduction with all diagonal entries equal to $\bar a_{T_p}$. All rows beyond index $T_p$ are zero modulo $p$, proving the full rank statement.

**Why the ordinary normalization does not extend by a norm or a unit angle.** For $j=0,1,2$, (2)–(3) imply
$$
 {S_{4+jM,4+jM,d}\over S_{4,4,d}}\equiv
       (-c_d B_d^M)^j\left({(j+4)!\over4!}\right)^2\pmod p.
$$
The three are units, and the product of the first and third divided by the square of the second is $36/25\bmod p$, unequal to one for $p>11$. In an integral one-variable moment representation on units reducing to an order-$M$ subgroup, values at exponents differing by $M$ agree modulo $p$. A unit exponential scaling would only insert a geometric progression, which leaves this three-point ratio equal to one; nonunits contribute zero to these positive-weight reductions. For a putative norm coordinate taking values in $\mathbf Z_p$, exponents $4$ and $2M$ are congruent modulo $p-1$, whereas $S_{4,4,d}$ is a unit and (3) gives $S_{2M,2M,d}\equiv0$. Thus neither a norm-one angle nor a $\mathbf Z_p$ norm coordinate with unit exponential normalization supplies the missing inert ordinary-style moment bound.

The factorial upper size for the unnormalized Hankel determinant is $4n^2\log n+O_d(n^2)$: the diagonal value formula and a positive convergence radius for the generating series of the $L$-values bound $|a_t|\le C_d^{t+1}(4t)!$. In any determinant term, $\sum_i(i+\sigma(i))=n(n-1)$ and every index is $O(n)$. The split one-variable falling-factorial baseline, even on both polynomial factors, has summed leading size only $2n^2\log n$. Formula (1) prevents a uniform inert estimate of the displayed stronger type. It does not show that the full sum over moving primes, or the limiting slope at any fixed prime, follows from this one matrix size. It does not supply a common-bad excess on the split Hankel matrix.

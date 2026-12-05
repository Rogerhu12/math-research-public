# R58 supplement. The original invariant derivative with exact denominator support

**Status.** Proved intermediate result. All numbered references below are to [the fixed-formal-group comparison](R58-one-fixed-formal-group-and-all-ordinary-denominator-primes.md), and the CM coefficient formula is in [the source-kernel proof](R58-a-fixed-cm-kernel-for-the-original-principal-pole.md). Thus this statement concerns one specified rational formal series for each of the two original rows, with the original usual-group test. “Successful” refers to ordinary study primes. Its complex radius remains zero.

## The invariant derivative removes the entire auxiliary lcm

In fact the lcm in (1) can be replaced by a genuine derivative of precisely the same native series. Define
$$
 {\cal V}_d(t)={{\cal W}_{d,2}'(t)\over L_3'(t)}
       =\sum_{4\mid n>0} P_{d,n}v_n^2 {L_3(t)^{n-1}\over(n-1)!}.
$$
The formal power series $L_3'$ and its inverse belong to $\mathbf Z[[t]]$ with constant 1. At a good split $p$ with $M'=0$, ${\cal V}_d$ is the Amice transform of a bounded integral additive measure in the ${\cal F}_3$ Igusa frame. To see this, apply $D=(1+T)d/dT$ to (6). For a term with $\xi=(\bar\pi/\pi)^{a_0}\bar\pi^a$, its derivative includes
$$
    p^{-a}\xi (1+T)^\xi
              C'\big((1+T)^\xi-1\big).
$$
The scalar $p^{-a}\xi$ is integral of valuation $a_0$, the additional binomial coefficients are integral, and $C'$ starts in degree at least three. For fixed coefficient index its valuation tends to infinity with $k=a+a_0$, by the same binomial bound used in (7). The sum is therefore coefficientwise integral. It is precisely $\Omega^3{\cal V}_d(\Xi_3^{-1}(T))$. At a good inert $p$ each invariant coefficient is already integral: $2v_p(v_n)\ge 2v_p((n-1)!)-2\lfloor n/(p^2-1)\rfloor\ge v_p((n-1)!)$. The integral $L_3$ substitution proves ${\cal V}_d(t)\in\mathbf Z_p[[t]]$.

At a successful good $p$ the radius of ${\cal V}_d$ is exactly $p^{-1/(p-1)}$, since formal differentiation does not alter a finite nonarchimedean power-series radius, and multiplication or division by the integral unit $L_3'$ preserves all disks of radius less than one. Equivalently its shifted invariant moments again include the unbounded original subsequence. Over any place, multiplication by $L_3'$ or its inverse preserves the common denominator exponent of the first $H$ coefficients exactly. Differentiation changes the coefficient $a_{d,n}$ to $n a_{d,n}$ at index $n-1$, losing at most $\lfloor\log_p(H+1)\rfloor$ in the exponent of that initial segment. Thus (3), its all-good-support assertion, and its aggregate limit still hold for the native coefficients of ${\cal V}_d$ themselves; with the harmless index shift one can dominate $\max v_p$ divided by $H$ by $C/(p-1)$ on $p\le H+2$, using the pointwise bound for $a_{d,n}$. There is no n-dependent lcm applied to these coefficients. If the successful study primes form a finite set, there exists one positive integer $A$ supported at it and at the fixed excluded primes such that $A\,{\cal V}_d(At)$ has ordinary integer coefficients (one fixed additional scalar covers any fixed row normalization). Indeed the coefficients have at worst linear negative valuation at the finitely many remaining places, by positive local radius there.

At the complex place ${\cal V}_d$ has zero radius. The signed sequence $P_{d,4m}$ is a nonzero integer for every $m>0$ by R49; (6) of the CM kernel calculation gives $|v_n|\asymp(n-1)!|\tau|^{-n}$ on $4\mid n$. Thus the invariant coefficients $P_{d,n}v_n^2/(n-1)!$ grow at least factorially. Since $L_3$ and its local inverse are complex-analytic at zero, analytic convergence in native $t$ would imply invariant-coordinate convergence, a contradiction. This exact archimedean fact does not contradict integrality after a finite rescaling for a divergent formal series.

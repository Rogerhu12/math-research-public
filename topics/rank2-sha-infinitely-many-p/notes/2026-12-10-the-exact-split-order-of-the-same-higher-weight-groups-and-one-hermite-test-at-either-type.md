# The exact split order of the same higher-weight groups and one Hermite test at either type

**Proved.** Use the [simultaneous comparison](2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md) with $W=C=E_{225}$ or $R=E_{5625}$ and a sufficiently large split $p$. Take $n>0$ divisible by $L$ and $p-1$, and $a=1+v_p(n)$. Write $H_W(n)$ and $u_{W,n}$ for the algebraic central value and the original Néron Hermite derivative on the common degree-360 cover of the [absolute primitive square](2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md). Then
$$
               v_p\#B_{W,n,p}=v_p H_W(n)=2v_p u_{W,n}.               \tag{1}
$$
Thus there is **no unknown finite-submodule error** in passing from these arithmetic orders to the original analytic evaluation. The usual primary group of $C$ is finite precisely if some such $n$ has $v_p u_{C,n}<2a$. We give a two-type version at the end.

## The integrated determinant in the ordinary direction

Use $\psi$ for the CM character of $W$ with connected Tate line at $\mathfrak p\mid p$. Both curves have a rational point of order three, at $x=0$. For sufficiently large split primes the étale eigenvalue modulo $p$ is not one: otherwise $a_p=1$ by Hasse and the reduction would have order $p$, impossible. Take $\rho=\langle\psi^c/\psi\rangle$ on the principal anticyclotomic quotient.

Use the same inverse regular action and the same smoothed global Robert class as in the [inert determinant argument](2026-12-10-the-absolute-order-and-total-smith-slope-of-the-simultaneous-high-weight-groups-at-inert-primes.md). The evaluation character $\rho^{-n}$ gives the coefficient
$$
 T'=\mathbf Z_p(\psi^c\rho^n)
   =\mathbf Z_p(1)\otimes\chi^{-1},\qquad
      \chi=\psi^{n+1}(\psi^c)^{-n}.
$$
Indeed the residue ratio has order dividing $p-1$. At $\mathfrak p,\bar{\mathfrak p}$ the two local exponents of $T'$ in the convention assigning one to the cyclotomic character are $-n,n+1$ respectively. The local residual invariants on both the coefficient and the Tate dual vanish, by nonanomaly and inertia. Thus each local $H^1$ is free of rank one. The crystalline finite sublattice is zero at $\mathfrak p$ and the entire group at $\bar{\mathfrak p}$, by the de Rham dimension formula and saturation. In particular the singular quotient needed here is the **whole** first group.

Both global rational finite groups vanish by the simultaneous theorem, using induction and conjugation. At the old places the two lines have the unchanged nontrivial inertia; the smoothing norm difference for $(11)$ is still $132$ up to sign, since $\chi((11))=-11$. Consequently the integral two-variable determinant argument there (Johnson-Leung–Kings, Theorem 5.2(3), specialized after the finite projector) applies verbatim: the specialized quotient of global $H^1(T')$ by the specialized class $z'$ has length $\operatorname{length} H^2(T')$. More explicitly, global degree two is finite by duality, degree one torsion free of rank one, and the determinant argument at the evaluation prime gives a nonzero class before taking lengths. Poitou–Tate for the one singular place followed by Shapiro yields
$$
 v_p\#B_{W,n,p}=
    \operatorname{length}_{\mathbf Z_p}
     (H^1(K_{\mathfrak p},T')/\mathbf Z_p\operatorname{loc}_{\mathfrak p}z').
                                                                    \tag{2}
$$
The conjugate line occurring in the dual Selmer group gives the same induction over $\mathbf Q$.

## Measuring this length

Use [Agboola–Howard, Theorem 2.1.1, Remarks 2.1.2–3, (2.4) and Proposition 2.3.4](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf#page=26). In their notation use their $\mathfrak p^*$ for our $\mathfrak p$, so the original local coefficient is the unramified $\mathbf Z_p(\psi^c)$ and the Katz twist is by $\psi$. Use the integral statement over $R_0$ (the completed unramified integers), since the old ray degree is prime to $p$. As in the [weight-two specialization](2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md), their anticyclotomic Coleman map is an isomorphism; the local perfect complex has only a free rank-one degree-one term after cancellation by residual $H^0,H^2$ vanishing. Thus integral evaluation gives exactly (2) as the valuation of the primitive Katz element at $\chi$, the smoothing being a unit. This argument uses neither the sign nor the conductor restrictions of the varying finite-order companion. The equality of characters here uses the *inverse* of the coefficient twist.

For precision about the scalar, use the explicit normalization of **the same Coleman image** in [Sano–Venjakob, §§2.1–2.3 and Theorem 3.2.1, formula (3.2.2)](https://arxiv.org/pdf/2610.36607#page=14). Their class is the norm of the smoothed ray class to the division field, their map the semilocal Yager map, and the displayed smoothing differs by a sign from the convention above. Both formulas use de Shalit II.4.14. The character $\chi$ factors through that division field, so the norm is exactly the projection needed to evaluate the ray class; changing a generator in the Lubin–Tate identification changes the integral variable by a unit action. The period $\Omega_p$ is the derivative of a formal isomorphism and hence a unit. With $k=n+1,j=-n$ there, the formula after canceling the removed Euler factor at $\mathfrak p$ reads, in these periods,
$$
  \Omega_p^{2n+1} n!\left(\frac{2\pi}{\sqrt3}\right)^n
   \Omega_\infty^{-(2n+1)}
  (1-\chi(\mathfrak p)/p)(1-\chi^{-1}(\bar{\mathfrak p}))
                 L_K(\psi^{2n+1},n+1).
$$
Indeed $\chi^{-1}=(\psi^c)^{2n+1}N^{-n-1}$, so we conjugate ideals in the complete series. There are no removed old Euler factors to restore: $6\mid n$ and the finite old character stays primitive. The subtracted quantities have valuation $n$ in both factors. Passing from the minimal period to the original fixed period is a fixed algebraic change, up to CM units. The extra multiplier $6 f^{2n+1}/N(f)^n$ of the diagonal convention is a unit as well. This proves the first equality in (1), without canceling a factorial of possibly positive valuation. The second equality follows from the fixed primitive square. In particular $u_{R,n}$ is a unit for split $p$ by the reference vanishing in the simultaneous comparison.

## One test using only the common two rows

For either type set $r=p-\chi_K(p)$ and let $L\mid n$, $r\mid n$, $n>0$; write
$$
            R(n)=u_{C,n}/u_{R,n},\qquad a=1+v_p(n).
$$
Then for this $p$ the following are equivalent:
* the whole usual primary group of $C$ is finite;
* for some such $n$, $v_p R(n)<2a$;
* for every such $n$ with $a$ sufficiently large, $v_p R(n)<2a$.

Also $v_p\# B_{C,n,p}=2v_p R(n)$ at **all sufficiently large depths** for either type. More precisely, if $s$ is the order at zero of the original physical unit Mellin transform at split $p$ or of the original signed integral graph quotient at inert $p$, and $c$ is the valuation of its initial coefficient, then
$$
                  v_p R(n)=sa+c\qquad(a>c).                      \tag{3}
$$
At a split prime use the variable $(1+p)^n-1$ for the unit Mellin transform. A topological generator change does not affect $c$.

At split $p$ the arithmetic equality at every depth follows from (1). To see the precise assertion about the raw Taylor row, let $n_j=n+Lr p^j$. These weights tend to $n$ locally and to infinity at the real place. By (1) and continuity of the Katz element nonzero at the specified weight, $v_p u_{C,n_j}=v_p u_{C,n}$ eventually. In the ordinary multiplicative parameter the raw moment of degree $n_j$ differs from the unit-restricted one by an element of valuation at least $n_j$, being the integral over $p\mathbf Z_p$; conversion to the Néron derivative uses only a unit period. Hence the limit of the unit transforms has exactly this same valuation. This proves (3) by initial term dominance. The first derivative criterion for this precise row is the [original two-type comparison](../results/R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md): $s=1$ in the finite case, $s\ge2$ otherwise. Alternatively the lower bound $2a$ for an infinite usual group follows directly from the simultaneous comparison through exponent $a$ and parity.

At inert $p$ use the [free signed line, (1)](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md), with tame averages of the two physical sections. The reference average divided by its value at zero is an integral generator since that value is a unit. In the Néron exponential frame the norm-one action is Taylor substitution, so taking the $n$-th derivative evaluates the series in the generator difference at $g^n-1$. This passage to a series follows by continuity of each fixed coefficient and the valuation of $g^n-1$; both tame averages multiply that derivative by $p+1$. Thus $R(n)$ is the value of the physical quotient, up to a unit, at an argument of valuation $a$. In particular the factorial and carry factors of the absolute primitive square have canceled. The signed criterion gives the same dichotomy on $s$, and (3) follows. The [inert order theorem](2026-12-10-the-absolute-order-and-total-smith-slope-of-the-simultaneous-high-weight-groups-at-inert-primes.md) gives the order of $B$ using the same integral ideal and an argument of valuation $a$. Hence it gives the asserted equality at $a>c$ even without identifying the two generator orientations.

In both cases the series is integral, with zero constant term. Order at least two forces valuation at least $2a$ at every argument in question. Order one gives the strict inequality for $a>c$, and arbitrarily large depths occur. This proves the criterion. The missing assertion is its satisfaction at infinitely many distinct primes.

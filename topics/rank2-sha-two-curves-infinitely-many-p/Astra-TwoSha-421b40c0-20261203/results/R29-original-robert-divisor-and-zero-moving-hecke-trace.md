# The complete original Robert divisors give zero Hecke trace on the moving fiber

**已证明。** Let $d=137$ or $219$, let $F_d$ be the actual full weight-one section from the fixed smoothed odd Robert quotient of $E_d$, and take any sufficiently large inert $p$. On the chart and with the transported target marking of R26 put $S_d(t)=tU_d(t)F_d(t)$. The $p+1$ genuine moving branches $\tau_C(w)$ satisfy
$$
 \sum_C S_d(\tau_C(w))=0,\qquad
 \sum_C I^{\rm raw}_{F_d}(\tau_C(w))=0,                    \tag{1}
$$
on $|p|^{1/(p+1)}|w|<1$. In the second identity the primitive vanishes at its marked target center and is the original Cauchy primitive of R27. These equalities apply to each actual divisor and section separately, including its original finite character and smoothing.

The period/frame and primitive comparisons used below are the proved [R26](R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md) and [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md). This is an intermediate result, not a finiteness assertion for the usual Tate–Shafarevich group.

### Distribution in the whole marked family

Use the divisor from the mother [mixed critical value](../../../rank2-sha-infinitely-many-p/results/R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md), the [transport of its sections](../../../rank2-sha-infinitely-many-p/results/R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md), and the same E219 local construction verified in R1 and in #17 R2. The actual divisor of one translated Robert factor has the form
$$
 12\left(n_0^2[-T]-\sum_{S\in E[n_0]}[-T+S]\right).
$$
The full divisor sums over the original signed ray orbit and takes its odd difference under $[-1]$. The smoothing integer is the original rational $n_0$ for the indicated curve. The level contains every denominator of the ray points and the smoothing sections. At the square CM point each primary numerator $\alpha$ is read modulo $f=(1+i)^3 d$ up to the chosen unit of the fixed generator, and its odd quadratic sign is $\gamma_\alpha=(N\alpha/d)$, including both odd factors $3,73$ when $d=219$. One may either put $\gamma_\alpha$ into the ray mark $\gamma_\alpha\alpha/f$ or, after oddification, into the coefficient. The divisor multiplicities are unchanged under the following permutation in either convention.

Take $m=-p$, $p\nmid 2d n_0$. Since $m\equiv1\bmod4$, multiplying by $m$ permutes the primary classes; it preserves their odd signs since $N(m)=p^2$. The rational pairs $(u,v)$ for $\alpha/f=u+iv$, transported as $u+v\tau$, form the actual constant prime-to-$p$ level labels. Multiplication by the rational integer $m$ acts on both entries by $m$ throughout the marked modular family, regardless of endomorphisms of a varying fiber. It permutes the $n_0$-torsion and commutes with oddification. Thus the actual relative divisor $D_t$ on every marked fiber $E_t$ satisfies
$$
                      [m]_*D_t=D_t.                              \tag{2}
$$
In particular if $g_t$ is its original defining function then $\operatorname{Nm}_{[m]}g_t/g_t$ is constant in the *elliptic* variable. Possible dependence of this constant on $t$ disappears under the elliptic logarithmic derivative. Put $b_t(P)=(d_{E_t}\log g_t/\omega_t)(P)$ in the primitive source frame, and $F_d^{\rm src}(t)=b_t(O)$. In the convention in which the divisor sum $\sum n_T E_1^*(T)$ represents the section with the opposite sign, multiply both source and target by that same sign. Evaluation of the logarithmic derivative of (2) at $O$ gives
$$
          \sum_{P\in E_t[p]}b_t(P)=-p\,b_t(O).                    \tag{3}
$$
Indeed $(\operatorname{Nm}_{[m]}g_t)([m]Q)=\prod_{P\in E_t[p]}g_t(Q+P)$; $[m]^*\omega_t=m\omega_t$. All values are regular by disjointness of the nonzero original tame support and $E_t[p]$.

For any one cyclic quotient $\phi_C:E_t\longrightarrow E_t/C$, $\phi_C$ is an isomorphism on the full tame labels. Pushforward of the displayed translated divisor therefore gives exactly the same marked divisor on the quotient, with ray points and smoothing torsion carried through $\phi_C$. Its function differs from $\operatorname{Nm}_{\phi_C}g_t$ only by a scalar in the elliptic variable. If $\phi_C^*\omega_{t_C}=\lambda_C(t)\omega_t$, the same fiber differentiation yields
$$
 \lambda_C(t)F_d^{\rm tgt}(t_C(t))=\sum_{P\in C}b_t(P).
$$
In the full-level correspondence the outgoing target has Weil pairing raised to the $p$-th power, exactly the component in R26. The formula carries the entire marking to this component. It does not fix a coefficient field embedding while independently changing its ray labels. Since every nonzero $p$-torsion point lies on one line and $O$ belongs to $p+1$ lines, (3) gives
$$
 \sum_C\lambda_C(t)F_d^{\rm tgt}(t_C(t))=0.                       \tag{4}
$$
This proves the whole outgoing Hecke equation by the divisor itself. In particular the relation persists away from the square CM point, even though $b_t(O)$ need not vanish there.

### Moving primitives

Apply the exact unmarked period and frame comparison (1) of R26 on the $a=d$ chart. Multiplication of (4) by $B_d(t)$ gives the first identity of (1) near $w=-L_p^2 X_s(t)/p=0$. The same Hensel branches and analytic continuation as in R26 extend it to the indicated disk. For the primitive one has
$$
 \frac{d}{dw} I^{\rm raw}_{F_d}(\tau_C(w))
     =-\,\tau_C(w)U_d(\tau_C(w))F_d(\tau_C(w)).
$$
This is the Wronskian formula $v'=-1/((1-z)t^2U^2)$ applied to $I'_{F_d}=F_d/((1-z)tU)$. The primitive of R27 exists on a disk strictly containing the first-division points, and the branches on the disk under consideration stay on $|\tau_C(w)|=|p|^{1/(p+1)}$. Thus the trace of primitives is constant there. Its value at zero is $(p+1)I_{*,F_d}=0$ by R27, proving the second identity.

Equivalently the entire original trace of derivatives $\sum_C(\mathcal D^j S_d)(t_C)$ vanishes for every $j\ge0$, where $\mathcal D=-(1-z)t^2U^2\partial_t$. R27 identifies the next unsigned central coefficient $J_{*,d}$ with the calibrated square of the *theta* primitive. The distribution relation (4) computes the unweighted trace of the original section and does not supply a nonzero digit of that square or of the original Lubin–Tate Mellin coefficient.

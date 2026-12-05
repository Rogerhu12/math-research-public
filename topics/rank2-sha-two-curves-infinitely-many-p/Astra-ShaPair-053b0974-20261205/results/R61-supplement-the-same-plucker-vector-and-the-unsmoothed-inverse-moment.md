# Exact sizes of the genuine two-row exterior power

Let $C_H=(c_{d,n})_{0\le n\le H;d=137,219}$, $c_{d,n}=[t^n]\mathcal V_d(t)$ from R58, and denote its actual minors by $D_{ij}$, $0\le i<j\le H$. All local statements below use this same rational Plücker vector. Choose $\bar\pi$ as the connected ordinary axis, put $\delta=\bar\pi/\pi$, and let $\epsilon_d\in\{\pm1\}$ be the signed original annulus factor of R45/R58. Write $\alpha=1/(p-1)$. Then
$$
 \lim_{H\to\infty}{\max_{i<j\le H}(-v_pD_{ij})_+\over H}=
 \begin{cases}
    0&\text{if both }M'_{d,p}=0,\\
    (1+1/p)\alpha&
       \text{if both }M'_{d,p}\ne0
                 \text{ and }\epsilon_{137}\ne\epsilon_{219},\\
    \alpha&\text{otherwise}.
 \end{cases}                                                         \tag{1}
$$
At every good inert place all these minors are integral. At infinity the exact limit is
$$
 \lim_{H\to\infty}
 \left({\max_{i<j\le H}|D_{ij}|\over (H!)^3}\right)^{1/H}
       = T_{137}T_{219},\qquad T_d=2\sqrt{\pi d}/\beta^3 .            \tag{2}
$$

## Residues on the first two actual annuli

Use $W_d=\mathcal W_{d,2}$ and the common multiplicative parameter $T=\Xi_3(t)$, writing $[u]A(T)=A((1+T)^u-1)$. Unit and higher shell projectors use the additive support of the attached measure. In R58 let $\eta_d=\Omega^2\mu_{P_d}^{\times} Z_{E,p}^2$. The two rows have the same frame and the same meromorphic multiplier. Fix an integer $g$ primitive mod $p^2$ and put $r_d=\operatorname{aug}((1-[g])\eta_d)$, where $[g]$ here acts by unit-group multiplication. The augmentation counts precisely the principal tame component. The $\eta_d$ have at most one simple pole, on that component, and $r_d=0$ exactly when $M'_{d,p}=0$. The combination $r_2\eta_1-r_1\eta_2$ is bounded on the full unit group. All computations can be made over the unramified coefficient ring; fixed nonzero scalars affect no limit.

On the primitive $W$ side remove just the old Euler by $\widetilde W_d=(1-\epsilon_d[\delta]/\pi)W_d$. The remaining Euler restoration from R58 is its formula (6) with $a_0=0$ only. Hence $r_2\widetilde W_1-r_1\widetilde W_2$ has coefficients of valuation at least $-\lfloor\log_p n\rfloor-O_{p,d}(1)$ and analytic radius at least 1. Put $Z=r_2W_1-r_1W_2$, in the case both residues are nonzero. If $\epsilon_1=\epsilon_2=\epsilon$, invert $1-\epsilon[\delta]/\pi$ on this weak combination by the geometric series: the input has zero constant term, $\epsilon/\pi$ is a unit and $[\delta]^k(T)\to0$ uniformly on every closed disk of radius $<1$. Thus $Z$ is analytic on these disks. If the signs differ, then
$$
 Z=(r_2\widetilde W_1-r_1\widetilde W_2)
       +\pi^{-1}[\delta](\epsilon_1 r_2 W_1-\epsilon_2 r_1 W_2).
$$
The second summand has radius at least $p^{-1/[p(p-1)]}$: the unit dilation in $\delta=p\pi^{-2}$ preserves centered disks below 1, and $[p](T)$ has norm bounded by $\max(p^{-1}u,u^p)$ on $|T|\le u<1$. This proves the needed upper bound on its denominator slope.

For the matching lower bound set $A=(1-[g])Z$ and define the mass on $p\mathbf Z_p^\times$ by
$$
 {\mathcal U}_1(A)=
  p^{-1}\sum_{\zeta^p=1}A(\zeta-1)
   -p^{-2}\sum_{\zeta^{p^2}=1}A(\zeta-1).
$$
R58 (6) for the smoothed rows converges at these roots. Every term is a pushforward of an actual unit-supported measure with its mass at 0 subtracted. The latter subtraction contributes zero. Only $a_0+a=1$ survives. The original old factor contributes $\epsilon_d/\pi$; the doubled common CM-kernel factor contributes $2/p$. Thus
$$
         {\mathcal U}_1(A)=r_1r_2(\epsilon_1-\epsilon_2)/\pi\ne0 .
$$
For the degree-$H$ truncation $P_H$ of $Z$, one has ${\mathcal U}_1((1-[g])P_H)=0$, since a unit dilation permutes that shell and a polynomial in $T$ is a finite additive measure. The difference $A-(1-[g])P_H$ starts above $H$. Its coefficients there have valuation at least the minimum of $-O(1)-\lfloor\log_p n\rfloor$ and $-d_H$, $d_H=\max_{k\le H}(-v_p[T^k]Z)_+$. The nonzero value on the displayed projector and $v_p(\zeta_{p^2}-1)=1/[p(p-1)]$ now give $d_H\ge (H+1)/[p(p-1)]-O_p(1)$ for all sufficiently large $H$, exactly as for the first shell in R58. Passing to native $t$ is invertible integral in both directions, and taking the invariant derivative loses at most $O(\log H)$ in common denominator exponent. The original $V$-row and this combination therefore have slopes $\alpha$ and $\alpha/p$, respectively. With identical signs the combination has slope zero. If only one row succeeds, the other row already has slope zero; if both fail the two original columns are bounded.

A constant invertible change of two columns scales every minor by its one determinant. To see the slope of the wedge suppose the columns after such a change have initial-segment denominator slopes $a>b>0$. Choose an index $i\le H$ attaining the first maximum, and $j\le(1-\varepsilon)H$ attaining the second maximum in that smaller segment. The negative valuation of the product from these choices is at least $aH+b(1-\varepsilon)H-o(H)$; the opposite product has negative valuation at most $a(1-\varepsilon)H+bH+o(H)$. Their separation is linear for fixed $\varepsilon>0$. In particular the indices are different for large $H$, and the ultrametric inequality is strict between the two terms of that actual minor. The upper bound is $aH+bH+o(H)$. Let $\varepsilon\downarrow0$. If $b=0<a$, fix an index of a nonzero coefficient of the second column and take a first-column maximizer at $i\le H$; the other product has negative valuation $o(H)$. Such an index exists, since the two original rational columns are independent already over $\mathbf Q$ by their different complex types, hence over every characteristic-zero scalar extension. This proves (1).

## Actual complex peaks in the same full window

Write $A_d=\sqrt{\pi d}/\beta$, $\kappa_d=A_d^2/2$. The bounded periodic Hermitian norm of the nonzero original $P_d$ gives for all large $r$
$$
 e^{\kappa_d r^2-O_d(r)}\ \le\ \max_{|z|\le r}|P_d(z)|
                       \ \ll_d e^{\kappa_d r^2}.
$$
For the lower bound choose a fixed nonzero value at $z_0$ and a point $z_0+k\beta$ inside the disk with modulus $r-O_d(1)$. Cauchy's bound yields $|P_d^{(n)}(0)|/(\sqrt{n!}A_d^n)\ll_d(n+1)^{1/4}$. At $r=\sqrt N/A_d$, the size of the $n$-th term in the resulting coefficient majorant is a polynomial times $\exp(\tfrac n2(1+\log(N/n)))$. The sum outside $|n-N|\le N^{7/8}$ is $O(\exp(N/2-cN^{3/4}))$: use the second derivative $-1/(2n)$ on $N/2\le n\le 2N$, and the geometric tail beyond $2N$. The disk lower bound forces at least one $n$ inside the window with $|P_d^{(n)}(0)|/(\sqrt{n!}A_d^n)\ge e^{-C_d\sqrt N}$. The exact uniform nearest-pole estimate for the original $\nu_n$, on the nonzero fourfold sector, gives the same statement up to polynomial factors for $|[z^j]G_d|/((j!)^{3/2}T_d^j)$, $j=n-1$.

These peaks persist in native $t$ in windows of half-width $2N^{7/8}$. Indeed the analytic-inverse substitution estimate from (1) of the sharp growth proof gives
$$
 { |[z^j]G_d|\over(j!)^{3/2}T_d^j}
 \le\sum_{l=0}^j{(C/T_d)^l\over l!}
          {|c_{d,j-l}|\over((j-l)!)^{3/2}T_d^{j-l}} .
$$
The normalized native coefficients are polynomially bounded by the forward substitution. The $l>N^{7/8}$ tail is $O(\exp(-cN^{7/8}\log N))$; therefore some coefficient in the larger window is at least $e^{-C'_d\sqrt N}$.

Choose a 219 peak $i$ in a window centered at $H-3H^{7/8}$, and a 137 peak $j$ in one centered at $H-9H^{7/8}$. Both indices are at most $H$ and $i-j\gg H^{7/8}$. After dividing both determinant terms by $(i!j!)^{3/2}$, the peak product is at least $T_{219}^iT_{137}^j e^{-O(\sqrt H)}$; the other product is at most a polynomial times $T_{137}^iT_{219}^j$. Since $T_{219}>T_{137}$, the first dominates exponentially in $H^{7/8}$. Meanwhile $\log(H!^2/(i!j!))=O(H^{7/8}\log H)=o(H)$. The reverse bound for the maximum follows from the polynomial normalized coefficient upper bounds and eventual monotonicity of $(n!)^{3/2}T_d^n$. This proves (2).

The exterior vector in (1) and (2) is one global object. Its local norm is a maximum over the same coefficient set; the maximizing indices can vary from place to place. These results give the true local and complex sizes but do not furnish a product of place-by-place best minors or a lower bound for the denominator support.
## Keeping the unsmoothed inverse moment

Fix one rational integer $b\ge2$ and set
$$
  \mathcal V_d^\flat(t)=\mathcal V_d(t)
      -b^{-1}\mathcal V_d\bigl([b^{-1}]_{\mathcal F_3}(t)\bigr).
$$
This pair uses both original $P_d$ and all old phases. It is unconditionally bounded at all good study places away from $b$: its primitive $W^\flat$ corresponds on the full unit group to $(1-[b^{-1}])\eta_d$, canceling the sole possible simple pole, and the restored derivative is bounded by R58. At inert places this follows directly from integral substitution. A fixed rescaling clears the remaining finitely many places (the scaled analytic formal logarithm and its inverse have positive radius there). Its invariant heat transform is exactly $B_d(w)-B_d(w/b^2)$; the second term extends beyond the first circle. Consequently the two globally bounded smoothed series retain both exact complex types, both first-circle natural boundaries and the differential algebraic independence proved in the preceding work.

At split $p\nmid b$, writing $\mu^\flat$ for the additive measure of $\Omega^3\mathcal V_d^\flat(\Xi_3^{-1}T)$, the still genuine detection is
$$
   \int_{\mathbf Z_p^\times}x^{-1}\,d\mu^\flat(x)
              =\operatorname{aug}\bigl((1-[b^{-1}])\eta_d\bigr).
$$
Indeed the invariant derivative multiplies the $k=0$ unit measure by $x$ and kills its centering point mass; the other restored terms are supported on $p\mathbf Z_p$. In the principal Iwasawa coordinate with generator $1+p$, the right side is
$(\log_p b/\log_p(1+p))$ times the residue of $\eta_d$, hence a nonzero multiple of the original $M'_{d,p}(0)$. The fixed $b\ge2$ has $\log_p b\ne0$ for all $p\nmid b$; no primitive-root or non-Wieferich restriction is used for nonvanishing. Global boundedness, ordinary Frobenius integrality and differential algebraic independence thus all hold for these actual smoothed rows. The inverse unit moment is the extra information still required.


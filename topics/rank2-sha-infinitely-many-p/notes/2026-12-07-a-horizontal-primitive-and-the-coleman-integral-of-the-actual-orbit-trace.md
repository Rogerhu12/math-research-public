# A horizontal primitive and the Coleman integral of the actual orbit trace

Date: 2026-12-07 (Asia/Taipei). This computes a horizontal derivative trace of the [whole-derivative orbit formula](2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). It also identifies its actual scalar as a Coleman integral on a punctured projective line and decides the global algebraicity of its particular formal logarithm.

## 1. A first-order equation on the original vector extension

Use $S=\sigma^{34}v$, $N=34$, the actual division-point weights $M(Q)$, $L_j(Q)$ and $C_r(Q)$ of the orbit formula. In this section regard $L_j(P), C_r(P)$ as rational functions on $E$. On its vector extension use $W=\zeta(z)-w$ as in the [compatible theta calculation](2026-12-07-one-compatible-algebraic-theta-system-and-a-fixed-function-for-the-actual-generic-kernel.md). Write $V$ for the translation-invariant horizontal vector field along $(z,w)\mapsto(z+t,w)$. Thus $V$ acts by $D$ on $K(E)$, $VW=-x$, and
$$
       Z=N W+D\log v,\qquad VZ=L_2,\qquad D L_j=L_{j+1}\ (j\ge2).
$$
For example $VZ=L_2$ also follows by differentiating the six original sigma factors in the horizontally translated germ. In particular $V$ and $\partial_Z$ commute. Write
$$
 h=\log Z+\sum_{r\ge2}\frac{(-1)^{r-1}C_r}{r Z^r},\qquad
 T=\partial_Zh=\sum_{r\ge0}\frac{(-1)^r C_r}{Z^{r+1}} .
$$
Here $\log Z$ can be interpreted by its derivative in the formal calculation, and by the chosen $p$-adic logarithm at the ordinary points. Differentiation of $\exp(\sum_{j\ge2}L_j t^j/j!)=\sum C_r t^r/r!$ gives
$$
               D C_r=C_{r+1}-r L_2 C_{r-1}\quad(r\ge1)
$$
and $D C_0=C_1=0$. Indeed the derivative in the base is the derivative in $t$ minus $L_2t$ times the series. In $V T$, the parts containing $L_2$ from differentiating its coefficients and $Z^{-r-1}$ therefore cancel. The remaining shifted series gives the exact equation
$$
                              (V+Z)T=1.                            \tag{1}
$$

For a nonzero $Q\in E[b]$, follow its horizontal germ $P_Q(t)=Q+t,\ W_Q(t)=Z^*(Q)+\zeta(Q+t)-\zeta(Q)$. This notation specifies the Taylor coefficients algebraically; $\zeta$ differences are used in the invariant additive parameter. At $t=0$ the scalar $Z$ is $Z(Q)$ from the orbit formula, of valuation $-1$. On a sufficiently small $p$-adic disk the Laurent series and their differentiated series converge: the rational coefficients $C_r$ are integral on the integral disks avoiding the six divisors, and the inverse of $Z$ has positive valuation there. The horizontal logarithmic derivative of the same reduced theta germ $S[Q](t)$ is $Z(P_Q(t),W_Q(t))$. By (1),
$$
 \frac{d}{dt}\{S[Q](t)T(P_Q(t),Z(P_Q(t),W_Q(t)))\}=S[Q](t).
$$
In this expression the second argument of $T$ is its $Z$ coordinate. At $t=0$, $T(\xi Q,\xi^{-1}Z(Q))=\xi T(Q,Z(Q))$ for $\xi\in\mu_6$, since $C_r(\xi Q)=\xi^{-r}C_r(Q)$. The sum of the constants over the nonzero $b$-kernel therefore vanishes. The genuine cylinder identity in the orbit formula, summed over its nontrivial characters, gives $\sum_{Q\ne O}S[Q](t)=bS(t/\kappa)-S(t)$, where $\kappa=\pi/b$. We obtain
$$
 \sum_{Q\ne O}S[Q](t) T(P_Q(t),Z(P_Q(t),W_Q(t)))
                 =\int_0^t\{bS(v/\kappa)-S(v)\}\,dv.              \tag{2}
$$
This evaluates the horizontal primitive of the vertical derivative in the true trace.

## 2. The scalar as an integral on the projective line

For the fixed prime, put $Z_Q=Z(Q)$. The $p-1$ centers $-Z_Q$ have absolute value $p$ and pairwise distance $p$: the means $\Omega\kappa Z_Q$ belong to distinct residue classes and $|\Omega\kappa|=p^{-1}$. On the common domain $|u+Z_Q|>1$ in $\mathbf P^1$ define
$$
    \Lambda_p(u)=\sum_{Q\ne O}M(Q)T(Q,u+Z_Q).
$$
On affinoid subdomains with $|u+Z_Q|\ge \rho>1$ the series converge uniformly. The residue of $\Lambda_p(u)du$ at each omitted disk, with the Laurent coordinate $u+Z_Q$, is $M(Q)$. Their total is zero by the true zero unit mass. A Coleman primitive tending to zero at infinity is explicitly
$$
 \sum_{Q\ne O} M(Q)\left\{\log_p(u+Z_Q)+
     \sum_{r\ge2}\frac{(-1)^{r-1}C_r(Q)}{r(u+Z_Q)^r}\right\}.
$$
The displayed logarithms are taken with a common branch, whose change cancels on a common scalar of all arguments. At infinity use $\sum M=0$ and $\log_p(u+Z_Q)-\log_p u=\log_p(1+Z_Q/u)$. The remaining series furnish a single-valued rigid analytic primitive after the simple-pole differentials are removed. Direct evaluation at $u=0$ in the whole-derivative formula gives
$$
                 \int_{\infty}^{0}\Lambda_p(u)\,du
                                =b\log_p(1+p)J_S.                  \tag{3}
$$

The complete germ of this differential at infinity follows from the physical section. Write $h_n(S)=D^nS(0)$ and $\mathcal B_S(u)=\sum_{n\ge0}(-1)^n h_n(S)u^{-n-1}$. The $h_n$ are integral at the study prime from the original Amice moments and the unit period. Expanding $(u+Z_Q)^{-r-1}$ binomially, the coefficient at $u^{-n-1}$ of $T(Q,u+Z_Q)$ is $(-1)^n\sum_{r=0}^n\binom nr C_r(Q) Z_Q^{n-r}=(-1)^n S[Q]^{(n)}(0)/M(Q)$. Summing the cylinder identity in §1 gives exactly
$$
        \Lambda_p(u)=b\kappa\,\mathcal B_S(\kappa u)-\mathcal B_S(u)
                     \qquad (|u|>p).
$$
This specifies the infinity germ with the original fixed rational moments and also keeps the individual nonzero disk residues.

## 3. The formal logarithm does not come from a global algebraic function

In characteristic zero $T$ is transcendental over $K(E)(W)$. Otherwise a finite algebraic function-field extension containing it would give a rational solution $T_0$ of (1) by the field trace divided by the degree. Indeed the unique extension of the derivation through this separable extension commutes with normalized trace.

To exclude a rational solution, consider any finite $W$-pole of $T_0$ over the generic point of $E$, after extending constants to $\mathbf C$. At the generic point of the resulting curve the vector extension is smooth and $V,Z$ are regular. If $V$ is transverse there, differentiation raises the pole order by one, which $Z T_0$ cannot cancel. Thus the pole curve would be $V$-invariant. The horizontal complex subgroup $(t,0)$ is Zariski dense in the vector extension: its algebraic closure is a connected algebraic subgroup surjecting to $E$. If it were a curve, its kernel in the additive line would be finite and hence trivial in characteristic zero. The subgroup would give a splitting of the extension. Such a splitting would lift on the complex universal covers to a complex-linear map taking each period to its quasi-period, contrary to Legendre's relation. Invariance under $V$ would make the curve contain a translate of the dense subgroup, a contradiction. Thus $T_0$ is a polynomial in $W$ over $\mathbf C(E)$. On this polynomial $V$ preserves the degree bound, whereas multiplication by $Z=N W+D\log v$ raises it by one with nonzero leading coefficient. Neither the zero polynomial nor any nonzero polynomial solves (1).

Consequently $\mathcal U=Z\exp(h-\log Z)$ from the whole-derivative note is also transcendental over that function field: its logarithmic vertical derivative would otherwise give an algebraic $T$. This argument concerns the fixed formal germ. It does not decide algebraicity at an individual torsion point, or the vanishing of the particular integral (3).

There is an independent complex check of the global assertion. At any complex $P$ outside the finite divisor of $S$ and a fixed lift $h$ of $P$, the exponential generating series of the centered derivatives is the entire function
$$
 \sum_{r\ge0} C_r(P)t^r/r!
   = \frac{S(h+t)}{S(h)}\exp\!\big(- (D\log S)(h)t\big).
$$
It grows at least as $\exp(c n^2+O(n))$, $c>0$, along $t=n\lambda_0$ for any nonzero period $\lambda_0$, by the sigma quasi-period rule and the positive equianharmonic Hermitian form. A positive complex radius for $\sum_{r\ge2}(-1)^{r-1}C_r(P)X^r/r$ would bound $|C_r(P)|$ by $C R^r$ for some constants, forcing the entire exponential generating series to have at most exponential type. This contradiction shows that the correction has complex convergence radius zero. If $\mathcal U$ were algebraic over $K(E)(W)$, a polynomial relation would specialize nontrivially outside a finite exceptional set of $P$, and the resulting algebraic power series $\mathcal U/Z$ at $Z^{-1}=0$, with constant one, would be convergent over $\mathbf C$. Taking its local logarithm would give the excluded positive radius.
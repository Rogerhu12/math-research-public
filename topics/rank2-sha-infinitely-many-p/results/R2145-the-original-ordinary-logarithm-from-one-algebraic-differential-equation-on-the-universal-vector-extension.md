# R2145 — The original ordinary logarithm from one algebraic differential equation on the universal vector extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-original-ordinary-logarithm-from-one-algebraic-differential-equation-on-the-universal-vector-extension.md)。以下保留全部证明正文。

# The original ordinary logarithm from one algebraic differential equation on the universal vector extension

Let $E=E_1:y^2=x^3+1$, $D=d/dz$ for the Néron logarithm, $d=90$, $C=s_{225}=\sigma^d R_C$, and $K=\mathbf Q(\sqrt{-3})$. Use a sufficiently large good split study prime with the ordinary marking of [the opposite-ray theorem](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Write $p=\pi u$ with $u=\bar\pi$, $F=[\pi]$, $V=[u]$, $q=\pi/u$, $e=\eta_C/u$, and $\Omega=\Omega_p$ for the ordinary unit period, so the physical Néron variable is $z=\Omega\log(1+T)$. The opposite ray uses the canonical evaluation $C_{\rm op}(Q)$. Put $\nu=\mu_C|_{\mathbf Z_p^\times}$, of mass zero, and $H=\int\log_p x\,d\nu=\log_p(1+p)A_p/(p-1)$, with the branch $\log_p p=0$. By [the ordinary equivalence](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md), $H\ne0$ exactly when the entire usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite.

On the fixed universal vector extension $E^\sharp$ use the usual Weierstrass chart away from $O$ with additive coordinate $v$ and addition displacement equal to the chord slope. Thus the complex horizontal coordinate is $v=\zeta(z)+c$ with $c$ constant and $Dv=-x$. This follows from the zeta addition formula, or from the [algebraic universal extension chart](../notes/2026-12-11-horizontal-rigidity-of-algebraic-differential-readings-and-the-independent-logarithms-in-the-actual-ordinary-shell.md). On the complement of the old zero divisor define the fixed rational fiber coordinate and elliptic function
$$
        h=dv+D\log R_C,\qquad g=D^2\log C=-d x+D^2\log R_C.
$$
Define $B_0=1$, $B_1=0$, and $B_{n+1}=D B_n+n g B_{n-1}$ for $n\ge1$. The following Laurent–log expression is normalized at fiber infinity:
$$
       \mathcal J(Y,h)=\log h+
              \sum_{n\ge2}\frac{(-1)^{n+1} B_n(Y)}{n h^n}.              \tag{1}
$$
Its fiber derivative is the unique formal solution with leading term $h^{-1}$ of the fixed inhomogeneous linear equation
$$
       \big(D+g\partial_h+h\big)\mathcal L=1,\qquad
                                  \partial_h\mathcal J=\mathcal L.       \tag{2}
$$
At *any* depth $s\ge1$ take the finitely many primitive points $Q\in E[u^s]$ with their unique torsion lifts $\widetilde Q\in E^\sharp$. Then
$$
 \boxed{\quad
       H=e^s\sum_{Q\ {\rm primitive}} C_{\rm op}(Q)\,
                           \mathcal J(Q,h(\widetilde Q)).
 \quad}                                                                \tag{3}
$$
Already $s=1$ gives an exact finite trace of the fiber primitive of (2). The Laurent part converges there since $v_p h(\widetilde Q)=-s$. Replacing $\mathcal J$ in (3) by just $\log_p h$ gives the original $H$ modulo $p^{2s}$. The formula works without an order condition on the residual unit root.

There is also a distribution law on the entire generic universal extension. For $VX=Y$ put
$$
 a(X)=C(\pi z_X)/C(u z_X),\qquad
 \delta_Y=u^{-1}D_X,\qquad h_X=\frac{h+\delta_Y\log a(X)}q .
$$
The equal-degree ratio $a$ is an elliptic rational function. Over the generic $Y$, the precise identity at fiber infinity is
$$
           \mathcal J(Y,h)-\log q
                   =e\sum_{VX=Y}a(X)\,\mathcal J(FX,h_X).              \tag{4}
$$
With the $p$-adic logarithm it is an equality of convergent functions sufficiently far out in the fiber wherever the base points involved avoid poles. A version before division by $C$ specializes at the fixed old point $O$. Removing its single zero-angle branch there yields the full unit reading at the opposite end of the fiber. We specify the continuation below.

## Whole translated germs and the true barycenters

Write $\mathscr A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$, $\Lambda=\Omega_\infty\mathcal O_K$. At depth $s$ put $r=\pi^s$, $b=u^s$, and use $Q_{s,j}$ for the correctly oriented point of (2), (9) in the opposite-ray theorem. Choose its particular lift $w=(r/b)\lambda_j$ supplied by Fourier inversion, with $\lambda_j\in\Lambda$. In the opposite-ray theorem apply the period translation leading from its (7) to (8) at $\lambda_j+z$, leaving $z$ free. In each summand the common degree-$d$ period multiplier at $z$ cancels, and the remaining multiplier for its connected shift is exactly the inverse Fourier character $\iota(P)^{-j}$ of its (8). On the right the multiplier removed is $\exp(d(z\bar\lambda_j+|\lambda_j|^2/2)/\mathscr A)$. Finite character inversion on the left gives the whole germ of the restricted measure. Hence for every additive label
$$
  \int_{j+p^s\mathbf Z_p}\exp(z x/\Omega)\,d\mu_C(x)
   =e^s\exp\!\left(-\frac{d(z\bar\lambda_j+|\lambda_j|^2/2)}{\mathscr A}\right)
                                 C(w+q^s z)
   =e^s\, C_{{\rm op},Q_{s,j}}(q^s z).                               \tag{5}
$$
The middle expression is the complex representative of the Taylor coefficients; the outside expressions use algebraic transport. The last equality uses $q^s\bar w=\bar\lambda_j$, $|w|=|\lambda_j|$, and formulas (5), (6) of that theorem with the two places exchanged. In particular the special-lift phase is one and the normalized local frame on the right has value $C_{\rm op}(Q)$ at zero. The exponential on the left denotes its Taylor germ at zero. This proves, for every $k\ge0$,
$$
 \Omega^{-k}\int_{j+p^s\mathbf Z_p}x^k\,d\mu_C
        = e^s q^{sk}D^k C_{{\rm op},Q_{s,j}}(0).
$$
All these normalized moments lie in the same opposite division field with the old coefficients: the constant term is the algebraic opposite-ray evaluation, the first sigma logarithmic derivative is the logarithmic derivative of the CM division quotient given there, and all its higher derivatives come from $-x$ and invariant differentiation. At a zero one uses the translated holomorphic product itself.

The fixed [six sigma factors](../notes/2026-12-10-the-original-division-quotient-generates-the-robert-system-with-augmentation-forty-one.md) have labels $3\sqrt{-3},2\sqrt{-3},2\sqrt{-3},5,2+3\omega,2+3\bar\omega$. Every point in their kernel divisors has order supported at $2,3,5,7$. For $p>7$ the nonzero opposite $p$-power points retain their exact orders on reduction because the opposite subgroup is étale. Thus none reduces into $\operatorname{div}_0 C$. The good model-norm formula of the opposite-ray theorem now makes *every* nonzero-label $C_{\rm op}(Q_{s,j})$ a unit. In particular every $g,Dg,\ldots$ at these reductions is integral: $g=D^2\log C$ has no poles outside the fixed zero divisor, and invariant differentiation preserves the integral localized ring.

The unique torsion lift of $Q$ in $E^\sharp$ has $v=\zeta(w)-\bar w/\mathscr A$. Indeed this expression is invariant under changing $w$ by a lattice period and gives a homomorphism into the chart by the zeta addition formula. On torsion it is the unique lift killed by the order of $Q$, since the additive fiber is uniquely divisible. The division-function calculation for the opposite sigma gives precisely this coordinate after algebraic transport. Consequently
$$
        h(\widetilde Q)
       =D\log C_{{\rm op},Q}(0),\qquad
        D^k\log C_{{\rm op},Q}(0)=D^{k-2}g(Q)\quad(k\ge2).             \tag{6}
$$
In particular the conditional mean of $x/\Omega$ under the *normalized true cylinder measure* is $q^s h(\widetilde Q)$, by (5). For $j$ a unit this satisfies
$$
             q^s h(\widetilde Q)\equiv j/\Omega\pmod{p^s}.
$$
Indeed $x-j$ is divisible by $p^s$ on that cylinder, its normalized mass is one and its measure is integral. This proves the claimed exact valuation at every primitive $Q$. It is the unique torsion lift in a single algebraic group which recovers the varying ordinary labels.

## Centered moments, convergence and the fixed equation

Define $G_Y(t)=\sum B_n(Y)t^n/n!$. The translation identity for logarithmic derivatives gives the algebraic Taylor formulas
$$
 \log G_Y(t)=\sum_{k\ge2} (D^{k-2}g)(Y)t^k/k!,
 \qquad \partial_tG_Y=D_YG_Y+t g(Y)G_Y .
$$
Comparing coefficients proves the stated recurrence, including $B_2=g$ and $B_3=Dg$. Thus $G_Q(t)$ is the centered exponential series of the opposite translated section, after dividing by its value. For the probability-normalized cylinder in (5), the $n$th moment of $x/\Omega-q^s h(\widetilde Q)$ is $q^{sn}B_n(Q)$. In particular its first centered moment vanishes exactly. The normalized measure can be signed.

Expand $\log_p x$ around the *true mean* $\Omega q^s h(\widetilde Q)$. The relative displacement has valuation at least $s$ everywhere on that cylinder. The uniformly convergent log series can be integrated termwise, and the result after division by its mass is
$$
         \log_p(\Omega q^s)+\log_p h(\widetilde Q)
                 +\sum_{n\ge2}(-1)^{n+1}B_n(Q)/(n h(\widetilde Q)^n).
$$
The common constant vanishes after summing the unit cylinders. This proves (3). A term of index $n$ has valuation at least $ns-v_p(n)$. For $p>7$, all terms with $n\ge2$ therefore have valuation at least $2s$, and inclusion of any prescribed further number of terms gives the corresponding higher precision. The same estimates establish convergence over the entire good complement at $|h|_p>1$. Differentiating (1) in $h$ gives $\mathcal L=\sum_{n\ge0}(-1)^nB_n h^{-n-1}$. Substitution of the recurrence gives (2); comparison of successive powers proves uniqueness. Its coefficients and horizontal vector field live on one fixed surface. Only the chosen points and the local realization of the logarithm in (3) vary with the prime.

## A distribution identity at every generic base point

For use in (4), the rational function $a$ has divisor $F^*\operatorname{div}_0 C-V^*\operatorname{div}_0 C$. In particular its constant normalization is the displayed theta ratio. The [global trace of the equal-degree quotient](../notes/2026-12-11-a-fixed-meromorphic-section-measure-and-the-full-two-variable-fourier-kernel-of-the-original-ordinary-logarithm.md), (4), gives $e\sum_{VX=Y} a(X)=1$ after dividing the identity by $C(Y)$. Work over the generic $Y$ and take a local horizontal parameter $z$ on the output. Put $M(Y,h;z)=\exp(hz)G_Y(z)$. The fiber change in (4) is exactly the rational expression for the corresponding CM lift: the normalized logarithmic slopes at zero obey $q h_X-h=\delta_Y\log a(X)$, and
$$
           q^2g(FX)-g(Y)=\delta_Y^2\log a(X).
$$
Alternatively the first equality defines the lift in this chart and the second checks directly that it carries the horizontal vector field correctly. Comparing all logarithmic derivatives of the normalized germs yields
$$
    M(FX,h_X;qz)
          =\frac{a(X+z/u)}{a(X)}M(Y,h;z),\qquad
    e\sum_{VX=Y}a(X)M(FX,h_X;qz)=M(Y,h;z).                            \tag{7}
$$
Here addition by $z/u$ is in the local Néron logarithm. The second identity is just the trace at $Y+z$.

To pass to logarithms without choosing an integration constant, center *all* branches at the same formal $h$. In the summand of (7) the centered exponential series is $\exp((\delta_Y\log a)z)G_{FX}(qz)$. Apply to the corresponding moments the formal expansion of $\log(h+t)$ at infinity. Centering that summand instead at $q h_X=h+\delta_Y\log a$ gives $\log q+\mathcal J(FX,h_X)$. The recentering is the binomial theorem coefficient by coefficient in $1/h$; each coefficient uses only finitely many moments. The right side gives $\mathcal J(Y,h)$. This proves (4) as a formal distribution identity, and hence wherever the stated convergent expansions overlap. For an actual outer fiber over a good base point, sufficiently large $|h|_p$ dominates the finitely many branch shifts and guarantees convergence. The same calculation iterates with $F^s,V^s,e^s,q^s$.

## The branch at the original old zero

Before dividing by its value, an arbitrary translated section germ $S_{Y}(t)$ in a fixed horizontal frame defines the unnormalized fiber expression
$$
        S_Y(0)\log v+
           \sum_{n\ge1}\frac{(-1)^{n+1} D^n S_Y(0)}{n v^n}.
$$
At a regular nonzero point this is precisely $S_Y(0)\mathcal J(Y,v+D\log S_Y(0))$, by formal recentering. It remains defined at the old zero itself. On its distinguished Néron lift the unnormalized expression is
$$
         J_0(v)=\sum_{n\ge1}(-1)^{n+1}D^n C(0)/(n v^n)=F_0(-1/v),
$$
for $F_0$ of [the fixed connection series](../notes/2026-12-11-the-original-ordinary-logarithm-as-a-connection-constant-of-one-fixed-series-and-its-transcendental-boundary.md). At $|v|_p>1$ insert (5) at depth one and remove the nonprimitive branch at $O$. The resulting exact expression is
$$
 J_0(v)-eJ_0(v/q)
   =e\sum_{0\ne Q\in E[u]} C_{\rm op}(Q)\,
                        \mathcal J(Q,h(\widetilde Q)+v/q).             \tag{8}
$$
The common $\log q$ drops by zero unit mass. This identity is also the unnormalized specialization of (7); deriving it directly from (5) avoids dividing by $C(O)$. On the inner disk $|v|_p<1$, each $h(\widetilde Q)+v/q$ still has valuation $-1$. Applying the same centered-cylinder calculation to $\log_p(v+x/\Omega)$ gives the right side of (8) throughout this disk. At $v=0$ it is exactly $H$, since the unit measure has mass zero. Thus the continued *difference* at the one fixed old point absorbs all positive-depth divisible angles. The primitive on the inner disk is fixed by the actual logarithm; on the outer disk it agrees with the original germ through the same unit-measure expression. The single summand $J_0$ has the accumulating boundary of the cited connection-series theorem. Formula (8) gives no single-valued continuation of that summand through all its boundary disks.

These results express the original ordinary scalar as a finite torsion trace of the fiber primitive of (2), and equally as the continued old-point difference (8). An argument controlling the vanishing of these traces as the split study prime varies would give the required infinitude.

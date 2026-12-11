# An order-p forced zero and a fourth-power height or balance alternative

**Theorem (proved).** In every split-direction case of [the maximal odd quotient theorem](R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md), the height alternative can be replaced by
$$
                         \boxed{\quad H\ll\delta^{-2}p^4\log p .\quad}    \tag{1}
$$
Concretely, if any nonzero linear sign on the constructed labels satisfies $|\sum_v(-1)^{L(x_v)}H_v|>\delta H$, $0<\delta\le1/4$, then (1) holds with an effective absolute constant. Thus every integral point with at least one split direction satisfies $H\ll p^4\log p$. If one of $2^r$ labels is missed, $H\ll 4^r p^4\log p$. These implications allow all the denominator cases in the cited theorem.

The gain comes from the multiplicity of the exceptional zero that remains after using a small auxiliary function. We force an absolute positive multiple of $p$ derivatives to vanish. The derivatives act on the original modular functions, with no dependence on a coordinate equation's discriminant.

## 1. Setup and a derivation with integral control

Use §§1–3 of [the fifth-power argument](R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md), with the basis and order bounds of §4 of the maximal odd quotient theorem. Designate the sign of greater mass by $+$, so that
$$
                 H_+>(1+\delta)H/2.
$$
Over $\mathcal K=\mathbf Q(\zeta_p)$ use the single split double cover $Y$ with $Z^2=W/\lambda$. As before $s=(p-1)/2$, $M=p\lceil C p/\eta\rceil$ with $0<\eta\le1/10$, $E_{c'}=p^2+|\operatorname{ord}_{c'}W|$, and $\sum E_{c'}\le\eta s M$. The nonzero auxiliary function
$$
                        f=A_0+B_0 Z,\qquad A_0,B_0\in\mathcal K(X)
$$
has order at least $L_0=\lfloor(2-4\eta)sM\rfloor-M$ at $c_+$. Its other poles are bounded in the base parameters by $M+E_{c'}$. Its polynomial norm to $\mathcal K(j)$ has degree at most $2sM+2\sum E_{c'}$ by total pole order and integral coefficients with logarithmic sizes $O(\eta^{-2}p^5\log p)$ at all embeddings.

Use the derivation
$$
                      \mathcal D=2p\,j(j-1728)\frac{d}{dj}
$$
on $\mathcal K(Y)$. Away from the cusps it is regular. Indeed the original $j$-map can ramify there only above $0,1728$, and adjoining the square root is étale there in characteristic zero since $W$ is a modular unit. At an index-$e$ branch above one of these values the simple zero of the polynomial in $j$ gives a local vector field vanishing to order one. At the actual point $P$ the derivation is nonvanishing since $J\ne0,1728$.

For the Tate coordinate $w^p=Q$ the operator has the exact form
$$
                   \mathcal D=2w^{-p}V(w^p)\,w\frac{d}{dw},\qquad
                           V\in\mathbf Z[[Q]],\quad V(0)=-1 .           \tag{2}
$$
This follows by differentiating the series $j=Q^{-1}+744+\cdots$; the factor inverted has constant term one. Thus the order loss is at most $p$ per application, also on series in $w^{1/2}$.

We need integrality at finite places even for repeated derivatives on the noncongruence double cover. Put $f_h=\mathcal D^h f=A_h+B_h Z$. Then
$$
          A_{h+1}=\mathcal D A_h,\qquad
          B_{h+1}=\mathcal D B_h+
                        \frac{\mathcal D W}{2W} B_h .                 \tag{3}
$$
Both $A_h$ and $B_h$ are regular away from the cusps on $X$, with integral Laurent coefficients in every transformed full-level frame. At $h=0$ this follows from the scaled basis and the choice of integral coefficients. In (3) the factor two cancels by (2). Also $W$ after removing its leading monomial and coefficient is an integral series with constant one. In fact $R_i^p$ in signed descent is the $p$-th power of an actual analytic Siegel quotient on a fixed frame, so its root $R_i$ differs from that quotient by just a constant root of unity. Integral exponents in the normalized Fourier products persist when taking inverses or products. Thus $wW'/W$ is integral, with constant term the integer order. This proves the assertion by induction even above two and $p$.

Taking monic polynomials over the sheets as in §1 of [the basis argument](R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound.md) shows that $A_h,B_h$ are integral over $\mathcal O_{\mathcal K}[j]$. The same holds for $Z$ by the norm argument there and in the fifth-power proof, since the leading ratios after projection are units at all cusps. In particular no positive contribution occurs in the product formula for $f_h(\widetilde P)$ at a finite nonpole. This would not follow just by using a binomial series with a growing power of two in the denominator.

## 2. Simultaneous bounds for the jets

For $0\le h\le p$, at all true poles the bounds of §4 of the fifth-power proof hold with a loss of at most $hp$ in each order, by (2) and integrality of the local series after stripping the leading powers. The true poles are prime to $2p$. At the real places the corresponding bounds hold with the same loss and an error of $O(\eta^{-2}p^3\log p)$ per embedding, uniformly in this range of $h$.

Here are details of the analytic assertion. Use $x=w^{1/2}$ in a local expansion, also when the branch is unramified. On $|x|=p^{-C_1}$ the bound on the original function has logarithm $O(\eta^{-2}p^3\log p)$ by the monomial bounds, including the cusp powers. On the annulus between this circle and half its radius, (2) has coefficient in front of $d/dx$ bounded by $\exp(O(p\log p))$. On successively smaller annuli, leaving margins of size $p^{-C_1}/(10p)$ per differentiation, Cauchy's estimate therefore increases the logarithmic bound by $O(p\log p)$ per step. A fixed intermediate circle remains for all $h\le p$. Taking the Laurent order into account by the maximum principle gives the stated estimates inside this circle. The cutoff cost for the largest order is $O((L_0+M+\max E_{c'}+p^2)\log p)$, within the error bound. On the rest of the compact part use regularity of $f_h$ and the maximum principle over a fixed circle $|j|=p^{C_2p}$ outside that part, evaluated in the smaller cusp neighborhoods. This proves the claimed uniform assertion.

Consequently if $f_h(\widetilde P)\ne0$, the product formula gives
$$
          (M+L_0)H_+
              \le (sM+\textstyle\sum E_{c'}+s hp)H+
                                      O(s p\,\eta^{-2}p^3\log p).      \tag{4}
$$
The saving at the selected branch is still at least $M+L_0$, because both the baseline growth and the loss in the vanishing order increase by the same $hp$. The same estimate at infinity uses the absorbing error just proved.

Take $\eta=\delta/100$ and increase the absolute $C$ in $M$ if necessary. For $h\le p$, $hp/M\le\eta/C$, and $M+L_0\ge(2-4\eta)sM-1$. Thus the difference between the left side and the coefficient of $H$ on the right of (4), after dividing by $sM H$, is at least $\delta/2$ using the lower bound on $H_+$. It follows that any nonzero derivative in this range gives
$$
                            H\ll\delta^{-2} p^2\log p.
$$
This is already stronger than (1).

## 3. The remaining case of a multiple zero

Otherwise $f_h(\widetilde P)=0$ for $0\le h\le p$. Since $\mathcal D$ is nonvanishing in the local parameter at $\widetilde P$, this is a zero of order at least $p+1$. Therefore the nonzero norm polynomial $N_f(j)$ has a root at $J$ of multiplicity at least $p+1$: all functions are regular in this fiber and the orders of their norms add with the residue degrees.

For a polynomial over a number field with a root $J\in\mathbf Q$ of multiplicity $m$, the product formula and the local Gauss norms give
$$
                 m h(J)\le h_{\rm proj}(\text{coefficients})
                                 +\log(1+\deg N_f).
$$
Indeed at a finite place the Gauss norm is the absolute leading coefficient times the product of the maxima of one and the root magnitudes, and at an infinite place this latter expression is the Mahler measure, bounded by the sum of the coefficient magnitudes by Jensen's formula. Sum after dividing by the leading coefficient. With $m\ge p+1$, the integral coefficient estimate for $N_f$ now proves (1).

The proof locates the remaining height cost in a high multiplicity zero of an auxiliary function. It does not exclude the polynomial range below (1) or the simultaneous mass alternative.

# A fixed rational family of genuine CM references for every stride of the physical Hankel matrices

Retain $U=s_{225}$, $V=a_{5625}/a_{5625}(0)$ and the actual integer grid from [the three-term CM reference](2026-12-10-a-single-rational-three-term-cm-reference-attaining-the-native-disk-bound-on-the-original-target.md). There is a single family over the original coefficient field, independent of the level, the prime, the stride and the matrix size. Its indices are ordinary integers $t,k$. With $\delta^2=-3$ put
$$
 u_t=\frac{t+\delta}{t-\delta},\qquad s_{t,k}=\frac{1+\delta(t^2+3)k}{2},
 \qquad
 D_{t,k}(n)=u_t^{-n}(1-s_{t,k}+s_{t,k}u_t^n)^2 .                \tag{1}
$$
Include the original reference $V$, and for each parameter use the genuine reference
$$
 (1-s_{t,k})^2 V(u_t^{-1}z)+2s_{t,k}(1-s_{t,k})V(z)
                                +s_{t,k}^2 V(u_t z).
$$
As previously, its normalized $n$th jet multiplier is $D_{t,k}(n)\in\mathbf Q$ and its constant is one. Common CM denominator clearing realizes each comparison as sections of a common raised degree. One may restrict to the parameters for which $D_{t,k}(n)\ne0$ for every positive $n$. This convention makes all admissible lists equal to those of $V$. We prove the assertions with that restriction.

For every stride $90\mid L$, let $I_m^{\rm all}(L)$ be the sum of the usual numerator ideals of all these individual matrices, retaining a single reference throughout each minor. At nonnative places outside the fixed normalization set its exponent is zero in every size. At a marked native place with a simple zero the same holds. At a marked native place with a double or higher zero its exact all-size asymptotic is
$$
  \lim_m m^{-2}v I_m^{\rm all}(L)
       =1+v_pL+\frac{v_p(d!)}d,\qquad d=p^{h-1},                   \tag{2}
$$
where $h$ is the first depth detecting a mass or a first moment of the original measure. This uses the same arrays for all strides, even when the parameter chosen for a particular minor grows with $m$. In particular a $p$-denominator in a CM dilation of some member cannot decrease the native lower rate. Keeping the factor $t^2+3$ in (1) is important for this last assertion.

## A uniform native estimate over all parameters

If $u_t$ is a local unit, then on native weights $D_{t,k}^{-1}$ is the bounded unit
$$
   H_s(X)=X^b(1+s(X^b-1))^{-2},
 \qquad b=\log\langle u_t\rangle/\log g_p\in\mathbf Z_p .
$$
The norm of $H_s$ and its inverse is at most one, including when $p\mid b$ or $b=0$. Both have augmentation one. The original measure and its convolution with $H_s$ have simultaneous zeroth and first disk moments zero through precisely the same levels, by the product rule before passing to the finite group rings. Their norms are uniformly bounded by the norm of the fixed original measure.

For specificity the error term in the native bound is uniform in this situation. Use the monic disk polynomials $M_i$, integral scaled functions $B_i$, and the double-primitive functional $\nu$ from [the native disk lower bound](2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md). On each of the $d$ fixed parent disks the double primitive can be chosen with its own two integration constants. Its estimate on $B_i B_j$ is $O_{p,L,d}((i+j+2)^2)$ in absolute $p$-adic norm times the measure norm. The proof bounds the coefficients of the integral local coordinate and the two integrations, followed by evaluation against that bounded measure. The coordinates depend on $p,L,d$ alone. Each monic coefficient has valuation at least $\tau i+v_p(d!)\lfloor i/d\rfloor$, $\tau=1+v_pL$. The two Cauchy–Binet expansions therefore give $(\tau+v_p(d!)/d)m^2-O_{p,L,d}(m\log(2m))$ for every analytic determinant, with the same implied constant for the whole family. At a split prime the true inner-ball factors are those of the original pair multiplied by $D^{-1}$. On native positive weights $D$ is a unit of norm one. Thus the error entries have the same uniform lower bound $2Lm-O_{p,L}(\log(2m))$ in the prescribed tail. The determinant expansion gives the same quadratic lower bound for the true entries. At inert primes there is no inner-ball term.

If $v(u_t)\ne0$, the prime is split and $p\mid t^2+3$. The factor in $s_{t,k}$ gives $s_{t,k}\equiv\bar s_{t,k}\equiv 1/2\bmod p$ at either place. It follows exactly from (1) that
$$
                         v(D_{t,k}(n))=-n\,|v(u_t)|,\qquad n>0 .
$$
There is no cancellation of the two terms because the valuations differ. The true original entries $R_{L(x+y)}/(x+y)^2$ in this double-zero native case are bounded uniformly in $x,y$. This is immediate from the bounded analytic double-zero ratio and the split Euler factors, both units for large positive weights; the remaining finitely many admissible small weights can be included in a fixed constant. Hence every entry using the new reference gains at least $2Lm-O_{p,L}(1)$ in size $m$. The resulting minor lower bound $2Lm^2-O_{p,L}(m)$ suffices, since $L\ge\tau+v_p(d!)/d$. This establishes the required lower bound after taking the sum of all the individual numerator ideals.

## A bounded parameter count at each native prime

For the upper bound in (2) use $t=p$. Its principal logarithm has valuation one, so $b$ is a unit. At $M=p^h$ let $Y=X^b$ in $\mathbf Q_p[\mathbf Z/M]$ after enlarging the coefficient field if necessary. Then $H_s=Y(1-s+sY)^{-2}$. The functions of $s$ obtained by applying a fixed nonzero coordinate functional after convolution with a nonzero mass vector are nonzero, as proved by the spanning coefficients $Y(Y-1)^j$ at $s=0$ in the three-term construction. The same holds for the first moments if the mass vector vanishes identically there. More quantitatively, the common denominator of these coordinate functions divides
$$
                ((1-s)^M+s^M)^2 .
$$
Indeed expand the inverse of $1-s+sY$ by its finite geometric sum modulo $Y^M=1$ and square. Each resulting numerator has degree at most $2M-2$. The denominator is a unit for $p$-integral $s$ since (in residue characteristic $p$) $(1-s)^M+s^M=1$. Thus among any $2M^2+1$ distinct $k$ values at least one makes all $M$ selected coordinates nonzero. This bound has no dependence on the valuation of the initial nonzero coordinate. It is a statement about characteristic-zero nonvanishing.

To meet also the convention on integer jet denominators, for this fixed $u=u_p$ choose a fixed auxiliary split prime outside $2,3$, $p$, and $p^2+3$ where $u$ is a unit. Prescribe a single residue class of $k$ making $s$ zero at one place above that prime; $\bar s=1-s$ is then a unit there. Thus $-\bar s/s$ cannot equal any $u^n$. Apply the preceding parameter count inside that progression. This yields a reference with every parent active at the unchanged first depth $h$. The [simultaneous active-disk upper bound](2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md) gives (2). For a simple zero the baseline $V$ suffices.

At a nonnative $q$ where the baseline could contribute, select $t\bmod q^2$ with $u_t$ of primitive norm-one residue and principal logarithm of valuation one, as in the three-term construction. In particular $t^2+3$ is a unit at $q$. Thus varying $k$ gives the whole same trace-one parameter progression at this prime as in that construction. Impose the congruence placing $-\bar s/s$ in the nontrivial accessible coset, avoid the finite set of zeros of the true angular numerator and denominator, and impose the auxiliary split-prime congruence just described, choosing the auxiliary prime away from $t^2+3$. The double pole gives a negative actual minor in every size. Outside the baseline's finite possible support it already has zero valuation. No search for a parameter meeting conditions at different primes is required in the ideal sum, since it is defined by all the fixed arrays.

These conclusions retain the exact original tangent at the members with unit dilation, and control the other members uniformly at a split native prime. They give the precise local growth of the joint numerator and a finite parameter bound inside each native testing progression. An upper bound of the needed global strength for its norm, or for the original single-reference numerator, is still missing.

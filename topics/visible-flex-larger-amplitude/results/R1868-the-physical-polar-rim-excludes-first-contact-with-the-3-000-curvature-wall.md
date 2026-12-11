# The physical polar rim excludes first contact with the 3.000 curvature wall

**Status: proved for the true marked rim at every time.** Use the positive cap of R1878 for the balanced R1808 pair at $b=.004$, with the Dirichlet height specified there. Write $x_*=16/5$, let $D$ point inward along the cap in its material metric, and let $\lambda$ be its larger positive principal curvature. At a first contact with the constant boundary value $3.000$, under an interior comparison $\lambda\le B(x)$ with $B(x_*)=3.000$, both possible signs of the mixed second fundamental form force
$$
 D\lambda/(Dx)>1.1882.
$$
Consequently first contact is impossible if $B'(x_*)=.56$. The estimate is quantitative on the entire marked rim and time interval, and the true initial maximum there is less than $2.414335$. In particular, for the wall $B(x)=3.014-5.6(3.25-x)_+^2$, once the interior comparison is available whenever the boundary remains below its wall, the actual boundary stays strictly below $3.000$. The interior comparison is a separate assertion.

## Inward derivative determined by the boundary data

Use the positive shape convention $S=-H_g Z/n_z$ for the upward convex cap, where $Z$ is the physical height. Let $T$ be its positively oriented unit boundary tangent, and $s$ material arclength. Write $k=S(T,T)$, $m=S(T,D)$, $l=S(D,D)$, $\nabla_TT=k_gD$, $w=Z_s$, $y=DZ$, and $u=\sqrt{1-w^2-y^2}>0$. Then
$$
 k=\frac{k_g y-Z_{ss}}u,\qquad y_s=-mu-k_gw .
$$
The Dirichlet trace determines $w,Z_{ss},Z_{sss}$ completely, and R1864 encloses the actual $y$ on the whole rim. At a candidate tangential maximum $\lambda=\Lambda$ one has $\lambda_s=0$. The following equations recover every quantity needed for its inward derivative from the metric, the height trace, $y$ and a choice of sign:
$$
 l=\Lambda+K/\Lambda-k,\qquad m=\pm\sqrt{(\Lambda-k)(k-K/\Lambda)},
$$
$$
 k_s=(k_{g,s}y+k_g y_s-Z_{sss})/u
         +k(wZ_{ss}+y y_s)/u^2,
$$
$$
 l_s=K_s/\Lambda-k_s,\qquad
 2m m_s=(l-k)k_s-(1-k/\Lambda)K_s.
$$
Indeed these are the derivative of the first formula for $k$, the tangent derivative of the trace $\lambda+K/\lambda$, and the tangent derivative of $kl-m^2=K$. Extend the orthonormal frame inward by parallel transport along the normal geodesics. Codazzi gives
$$
 Dk=m_s+k_g(k-l),\qquad Dm=l_s+2k_g m.
$$
Differentiating $kl-m^2=K$ and the trace in the inward direction now gives
$$
 Dl=(K_D-lDk+2mDm)/k,\qquad
 D\lambda=\frac{Dk+Dl-K_D/\Lambda}{1-K/\Lambda^2}.
$$
There is no free third derivative left at such a point. The rim lies in a smooth portion of the material metric and has smooth Dirichlet data. The classical solution is strictly on the definite elliptic branch, giving local smooth boundary regularity; all the indicated spatial derivatives are taken at a fixed time. Temporal continuity of the shape follows from the strong spatial $C^2$ dependence of R1878.

For a test that also behaves well before separation from $m=0$ is known, set $A=(l-k)k_s-(1-k/\Lambda)K_s$, $g_*=1-K/\Lambda^2$ and $\epsilon_m=\operatorname{sign}(m)$. The numerator $2|m|k g_*D\lambda$ is
$$
 N=(k-l)[\epsilon_m A+2|m|k_g(k-l)]
    +4|m|m(l_s+2k_g m)+2|m|(1-k/\Lambda)K_D.
$$
If $m=0$, the undivided tangent identities instead require $A=0$. All seven physical levels in the finer enclosure have $m^2>.17884$ whenever a contact is algebraically possible, so division by $2|m|k g_*Dx$ is permitted in the reported bounds. Positivity of $k$, $g_*$ and $Dx$ was checked.

## Directed evaluation on the actual rim

The complete physical functions at $x_*$ and their $x$ derivatives were obtained by the true R1860 meridian transport from zero, followed by the first Taylor coefficient of each of its fourteen radial jet amplitudes. The full R1808 balancing interval $1.76\,10^{-6}\le d\le6.68\,10^{-6}$ is used. Set $R=r(x_*)$, $v_0=G'_{\rm mer}/G_{\rm mer}$, and write $E,F,G$ for the material metric in the regular polar frame $(\partial_r,r^{-1}\partial_q)$. Write $o=\sqrt{E-F^2/G}$, $L_q=R\sqrt G$. The unit inward conormal is $D=-(\partial_r-(F/G)r^{-1}\partial_q)/o$, so
$$
 Dx=\frac1{v_0 R o},\qquad
 K_D=\frac{K_x/v_0+(F/G)K_q}{R o},\qquad K_s=K_q/L_q .
$$
Radial and angular automatic differentiation of $K$ use the same complete first and second jets. For $V=F_{\rm surf,q}/r$, $U=F_{\rm surf,r}$ and $W_{vv}=(F_{\rm surf,qq}+rU)/r^2$, one has $\partial_q\log L_q=V\cdot(RW_{vv}-U)/G$. The height derivatives use the actual three harmonics of the R1878 Dirichlet trace, whose nonconstant part may be written
$$
 A_1\cos q+A_2\cos(2q)+A_3\cos(3q).
$$
Explicitly, put $s_b=\sqrt{1+b^2}$, $c=\sqrt{1+b^2+d^2}$, $\eta=\sqrt{1-.24t(1-t)}$, $w_0=v_0+P/2$ and $j=bR(.332)h(c-d)/(s_b\eta)$. Then $A_1=bR(c+d)/(s_b\eta)+3j/4$, $A_2=.332 h w_0(1-b^2-2t)/(L s_b\eta)$ and $A_3=j/4$. In these coefficients $h,P,L$ are the original R1736 meridian amplitude, potential and vertical scale. Thus $Z_{ss}=(Z_{qq}-(\partial_q\log L_q)Z_q)/L_q^2$, followed by $Z_{sss}=\partial_q Z_{ss}/L_q$. The original 23-by-37 degree-twelve height interpolant and the unconditional first comparison from R1864 give the interval for $y$; its unknown derivative is supplied by $y_s=-mu-k_gw$ separately for each sign.

Reflection covers the second material half-circle. The directed calculation covers the first half in 8,192 angle boxes and all time in 576 closed Chebyshev-angle boxes. Heights, metric tensors, their required derivatives, and both signs are interval quantities within each box. Columns in the table are lower bounds for $D\lambda/(Dx)$ at a putative tangential maximum, rounded down.

| Boundary level $\Lambda$ | $m>0$ | $m<0$ | Lower bound for $m^2$ |
| ---: | ---: | ---: | ---: |
| 2.850 | .41767 | .53322 | .17884 |
| 2.900 | .70298 | .80659 | .20434 |
| 2.914 | .77714 | .87801 | .21152 |
| 2.950 | .95797 | 1.05251 | .23005 |
| 2.980 | 1.09872 | 1.18878 | .24558 |
| 3.000 | 1.18820 | 1.27199 | .25598 |
| 3.014 | 1.24902 | 1.32054 | .26327 |

The signs are those on the tested half-circle; reflection exchanges them on the other half. Consequently the global guarantee without a sign restriction is the smaller of the two entries. At level $2.914$ some boxes with $m^2>0$ also give upper bounds $2.22812$ and $2.28002$ for the two algebraic rates, respectively. The original slope four did not pass the contact test.

Finally, suppose a boundary point first reaches $3.000$. Compactness gives a time and marked boundary maximum, with a strictly later time than the initial one by the direct endpoint calculation. At that point the interior comparison gives $D(\lambda-B)\le0$ by the inward one-sided first derivative. The table gives $D(\lambda-B)>(1.18820-.56)Dx>0$, a contradiction. Applying the argument requires the interior comparison through the first time, as follows by continuity if it is available at all prior times. The table concerns the physical boundary of this fixed-height polar cap; the common-metric joining annuli still require their own construction.

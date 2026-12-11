# A full boundary distance and landing-angle right inverse on thick embedded shoulders

**Status: proved for the linearized boundary data.** After an arbitrarily small spatial $C^2$ physical change of the R1940 shoulders, the complete two boundary distance functions, both complete landing maps and the total area admit a common smooth right inverse for their differential. The controls vanish near both entire caps and the waist. The construction is uniform over the original time interval and makes no common-metric assertion on the interior.

In one shoulder let $T,N,V$ denote the unit tangential geodesic, chosen surface normal and positive transverse tangent, with Fermi metric $ds^2+J^2d\theta^2$. Write $k,m,b$ for the second form on $(T,T),(T,V),(V,V)$, using $\partial_sT=kN$. For a physical normal speed $a$, write the velocity at fixed Fermi coordinates as $aN+AT+BV$. Differentiating the unit and orthogonality equations gives
$$
 A_s=ka,\qquad (B/J)_s=2ma/J-A_\theta/J^2,\qquad A(0)=B(0)=0.
$$
At the fixed cap curve, the endpoint velocity at fixed launch label is $(A+\delta L)T+BV=(L'T+JV)\delta Q/Q'$. Thus $\delta D(Q)=-A(L)$ for the fixed cap label distance, and $\delta Q/Q'=B(L)/J(L)$. R1944 prescribes the former with $a$ supported in a positive-curvature exterior cap collar. Subtract its known contributions from the other targets.

For zero distance prescribe $A$ compactly supported in this collar and set $a=A_s/k$. Integrating by parts in $s,\theta$ gives
$$
 \delta Q/Q'=-\partial_\theta M_0+M_1,\qquad \delta{\cal A}=\int M_2\,d\theta,
 \qquad (M_0,M_1,M_2)=\int {A\over J^2}(1,\Xi,\Psi)\,ds ,
$$
where $h=J_s/J$ and
$$
 \Xi=-2J_\theta/J-2J[(m/k)_s-(m/k)h],\qquad
 \Psi=J^2\partial_s[J(k+b)/k].
$$
The area identity uses $-\int(k+b)aJ\,ds\,d\theta$. All angle derivatives of fields in these formulas are taken at fixed $s$.

Here is a physical choice giving independent moments on one open angular interval at every time. In the smooth strictly definite exterior collar choose three separated interior points on one reference ray, continuously in time, staying away from either cut. At the last two add smooth compactly supported normal graphs with central polynomial $\alpha u^2v+\beta uv^2$ in orthonormal coordinates tangent to $T,V$. The cutoff is one on the middle half of a radius-$\delta$ disk. At its center the position and two-jet stay fixed while $m_s,b_s$ change by $2\alpha,2\beta$ and $k_s$ stays fixed. Thus the limiting changes of $(\Xi,\Psi)$ are $(-4J\alpha/k,2J^3\beta/k)$. Select bounded coefficients so the last two pairs approach the first pair plus $(1,0)$ and $(0,1)$.

For this limit one must follow the *same launch ray* through both perturbations. The $C^2$ changes cost $O(\delta)$, the third derivatives stay bounded, and each passage occupies $O(\delta)$ length by transversality. The geodesic acceleration change in the material chart is $O(\delta)$ there. Continuous dependence outside the disks gives ray position and tangent changes $O(\delta^2)$, including arrival at the second disk. The arrivals stay in the central polynomial regions. For $J,J_s$ use the Jacobi equation, and for $J_\theta$ differentiate it at fixed $s$. Its forcing involves only $dK$ and the first ray variation. The latter obeys the variational geodesic ODE with bounded changed coefficients on these short intervals. Since $dK$ stays bounded, these fields change by $o(1)$. The material third jets on the central polynomials vary by $o(1)$ under the $O(\delta^2)$ displacement, including cutoff errors bounded in fourth derivative by $O(1/\delta)$. These estimates are uniform in the compact time interval. Thus for fixed small $\delta$ the three rows $(1,\Xi,\Psi)$ have determinant separated from zero on a common angular neighborhood, recentered on the chosen launch label. Both hemispheres can use this construction. All strict R1924 and R1940 geometric inequalities persist with slightly reduced slack.

For the global inverse take a smooth collar profile $W$ normalized by $\int W/J^2\,ds=1$ at every angle. Setting $A=PW$ contributes $-P'+cP$ to the angular target, $c=\int W\Xi/J^2\,ds$. On the distinguished interval, three narrow smooth profiles around the three points have an invertible matrix of all three moments, by the determinant gap. They can give local corrections with moments $(0,\psi,0)$ and $(0,0,\psi)$ for a fixed nonnegative bump $\psi$ of positive integral. For a residual angular target $g$, solve $-P'+cP=g-d\psi$ from initial value zero at a section. Its positive integrating factor gives a unique $d$ making $P$ periodic with terminal value zero; the denominator is the integral of the positive factor times $\psi$. The first local correction pays $d\psi$, while the second pays the remaining area scalar. Do this on both circles, using one of the area corrections for the total. All supports stay inside free material. Integration, finite differentiation and inversion of uniformly nonzero denominators give a right inverse with finite spatial derivative loss. The same formulas hold at nearby smooth shapes. The whole interior stretch $J$ remains an independent function to fit.
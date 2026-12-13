# A straight segment in the geodesic development of an analytic oval

**Proved.** Start the metric $dv^2+J(v)^2ds^2$, $J=\cosh(\mu v)$, $\mu>0$, at a planar closed unit speed geodesic with positive analytic curvature $f(s)$ and constant transverse unit vector. Use the orthonormal second form $a=f,b=0,c=-\mu^2/f$ in the order $s,v$ there. In any full strip of smooth existence about $v=0$ with $a>0$ and $|b|<\mu$, a nonconstant straight segment **anywhere** in the image of the parametrized surface requires
$$
              f'=0,\qquad 2f''=f(f^2+\mu^2)                       \tag{1}
$$
at some initial label. We mean a segment traced on the surface, with local immersion charts. This gives a condition directly on the central profile when the ends of the strip will be used in the spatial length test. It holds also for profiles depending on $\mu$ with no uniform analytic radius.

## 1. Evolution of the asymptotic directions

Use the [fixed-width equations](R940-fixed-width-for-oscillating-curvatures-on-the-intersecting-closed-annuli.md), Section 1. On the real covering line put
$$
 W_\pm=(b/\mu\pm1)/a,\quad A_\pm=\arctan(\mu W_\pm),
 \quad \lambda_i=-\tan A_j/J,\quad D_i=\partial_v+\lambda_i\partial_s
$$
where $i,j$ are opposite signs. The angle equations are
$$
                   D_i A_i=J'\lambda_i .                            \tag{2}
$$
The asymptotic slopes are exactly $ds/dv=\lambda_\pm$ by the quadratic equation for zero normal curvature. A straight segment must be on one family throughout any small connected part, since the two roots are distinct and a nonzero asymptotic tangent has nonzero $v$ component. For the family $j$ the additional geodesic condition is
$$
   D_j\lambda_j+2(J'/J)\lambda_j+JJ'\lambda_j^3=0.
$$
The left hand side is $-\sec^2 A_i\,(D_j A_i-J'\lambda_j)/J$. Thus on a straight segment
$$
 D_j(A_i-A_j)=0,\qquad
 D_j(A_i-A_j)=(\lambda_j-\lambda_i)Z_i,\quad Z_i=\partial_s A_i-J'.
$$
Differentiation of (2) gives the exact identities
$$
 D_i Z_i=-(\partial_s\lambda_i)Z_i-J'',\qquad
 D_j Z_i=-(\partial_s\lambda_i)Z_i-J''
                          +(\lambda_j-\lambda_i)\partial_s^2A_i .    \tag{3}
$$
In particular the straight segment is possible only where $Z_i=D_jZ_i=0$.

## 2. Continuation along the characteristic

We justify why this condition reaches the initial line. Label a point by its two initial feet $p,q$ for $+,-$ respectively. The two characteristic Jacobians are positive and the slopes have opposite signs, so these are local coordinates everywhere. For $v>0$, $p<q$. The triangle of all nested pairs $p\le p'\le q'\le q$ is covered between the initial line and the point. Indeed characteristics of each family preserve their order. For any nested pair, at the time of the given meeting the $+$ curve is already on or to the right of the $-$ curve, and their separation is strictly increasing. The reversed statement holds for $v<0$.

Write $h=J'/J$. In the labels just defined,
$$
 s_p=\lambda_- v_p,\quad s_q=\lambda_+ v_q,\quad
 (A_-)_p=J'\lambda_-v_p,\quad (A_+)_q=J'\lambda_+v_q .
$$
Comparing mixed derivatives of $s$ gives
$$
       v_{pq}= h\,\tan A_+\tan A_-\, v_pv_q .
$$
In fact $\partial_p\lambda_+=-h(\sec^2 A_-\,\lambda_-+\lambda_+)v_p$, and likewise interchanging the two signs and variables. Consequently $v_p/\cos A_+$ depends only on $p$, and $v_q/\cos A_-$ only on $q$. On the diagonal, $v_p+v_q=0$ and $s_p+s_q=1$. With $L(s)=\sqrt{f(s)^2+\mu^2}/(2\mu)$ we obtain
$$
 \begin{split}
 v_p&=-L(p)\cos A_+,\qquad v_q=L(q)\cos A_-,\\
 (A_-)_p&= h(v)L(p)\sin A_+,\qquad
 (A_+)_q=-h(v)L(q)\sin A_- .                                      \tag{4}
 \end{split}
$$

In particular the two angles are analytic in $p,q$ throughout the solved strip. Here are details avoiding a derivative continuation assumption. For a pair $(P,Q)$ use the parameter triangle $0\le r\le t\le1$ by
$$
                  p=P+(Q-P)r,\qquad q=P+(Q-P)t.
$$
Use the integral equations for $v,A_+$ in $q$ from $(p,p)$ and for $A_-$ in $p$ from $(q,q)$, with diagonal values $0$ and $\pm\arctan(\mu/f)$. Each integral after this substitution has a factor $Q-P$ and runs through smaller subintervals of $[r,t]$. Fix the real solution on the triangle of one such pair. For complex $P,Q$ sufficiently close to this pair the transformed equations have analytic coefficients on a small uniform neighborhood of the real solution range. This uses the real analyticity of $f$ only near the given compact initial interval.

On triples of continuous functions of $r,t$ take the norm given by the maximum of the absolute values weighted by $\exp(-C(t-r))$. For large fixed $C$ the integral map is a contraction on a sufficiently small closed ball about the fixed real solution. Indeed its Lipschitz constant is at most a fixed coefficient bound times $|Q-P|/C$, by integrating the exponential weight in the appropriate variable. Choose the ball small enough in the weighted norm to stay in the indicated neighborhood in ordinary norm. The residual of its center tends to zero as the parameters approach the original real pair, so the ball is preserved. Iteration from this center gives a limit holomorphic in the two parameters by uniform convergence. For real nearby pairs in the solved region this agrees with the original solution by continuity and uniqueness. This proves analyticity at $(P,Q)$ by evaluation at $(r,t)=(0,1)$. The same proof applies in reversed order, and at the diagonal.

Along the family $j$ one of the feet is fixed. A constant value of $A_i-A_j$ on a subarc continues to the diagonal by the one-variable identity principle. Thus (3) forces $Z_i=D_jZ_i=0$ on the diagonal there. At $v=0$ we have $J'=0$, $J''=\mu^2$ and $A_\pm=\pm\arctan(\mu/f)$. The first condition gives $f'=0$. For $i=+$ the second then says
$$
                 (-2\mu/f)(-\mu f''/(f^2+\mu^2))=\mu^2 .
$$
For $i=-$ both signs reverse. This proves (1).

## 3. Preparing the initial profile

For a doubly symmetric oval of prescribed perimeter one can avoid (1) with an arbitrarily small adjustment in any fixed smooth norm. Use arclength with both reflection symmetries, hence half-periodic curvature. Approximate the smooth positive curvature by a real trigonometric polynomial with the same symmetries and integral $2\pi$. Positivity persists and integration gives a closed convex profile by the half-period symmetry. If the approximation is constant, (1) already fails. Otherwise there are finitely many critical points. Replace $f$ by
$$
                     (1-\epsilon) f+\epsilon\bar f,
$$
where $\bar f$ is its mean. For $0\le\epsilon<1$ the critical points are unchanged. At each such point the second condition in (1) is a polynomial equation in $\epsilon$ that fails at $\epsilon=1$. Thus arbitrarily small choices exclude every critical point simultaneously.

For a fixed smooth profile independent of $\mu$ there is also a direct small-$\mu$ variant. If $f>0$ and $2f''\ne f^3$ at its critical points, no straight segment occurs in any prescribed bounded width for all sufficiently small $\mu$. Indeed the smooth estimates in [Section 2 of the fixed arc construction](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md) give $A_\pm/\mu\to\pm1/f$ through two derivatives and $\lambda_\pm/\mu\to\pm1/f$. If there were such segments for arbitrarily small $\mu$, (3) at any of their interior points, divided respectively by $\mu$ and $\mu^2$, would force $f'=0$, $2f''=f^3$ at a limit point. The analytic argument above permits the additional regime where parts of the profile have initial curvature comparable to $\mu$.

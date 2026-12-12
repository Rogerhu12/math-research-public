# Six signed integrals for polar closure and the exact metric of the transported positions

**Proved.** For the [general orthogonal metric construction](./R940-the-exact-moving-waist-in-any-three-mirror-metric-by-one-linear-radial-integral-equation.md), a single transport from the prescribed moving waist can be used. The following formulas test the actual position even if Gauss is not yet solved. They give six scalar integral conditions per longitude for closure of position and frame in the prescribed polar convention. They also distinguish three different contributions to the relative metric, one of which enters only to second order.

## Six components

Use the same $s,r$ and $U=(T,Q,n)$, $X=ak,\ Y=bl,\ p=a_r/b,\ d=b_s/a$. Integrate $Z_r=bQ$ and the radial frame equations from $r=0$. Let
$$
 P=XY-ab h^2+p_r+d_s,\quad
 w(r)=\int_0^r P(u)n(u)\,du,\qquad
 m(r)=\int_0^r P(u)\, Z(u)\times n(u)\,du .
$$
The longitude and clock variables have been suppressed. With $B$ the angular matrix in the [position estimate](./R940-position-reconstruction-from-both-ends-with-integral-gauss-error-and-exact-patches.md),
$$
 (U_s-UB)U^t=[w]_\times,\qquad
 v=Z_s-aT=m+w\times Z
       =\int_0^r P(u)n(u)\times\big(Z(r)-Z(u)\big)\,du .       \tag{1}
$$
The first identity is the radial curvature identity using Codazzi. For the second one differentiate $v-w\times Z$ in $r$. The term $b w\times Q$ cancels exactly. Both initial errors vanish at the given waist.

In a geodesic polar collar let $r=H-\rho$, with $b=1$ and the given regular polar data. We claim that
$$
                   w(H,s)=m(H,s)=0\quad\text{for every }s      \tag{2}
$$
is equivalent to having a single pole and the standard limiting transported frame $T=e_\phi,\ Q=-e_\rho,\ n=e_3$ there. Indeed the data of the latter assertion satisfy the angular equations since $a(H)=0,\ p(H)=-1/C,\ X(H)=0$. This implies (2). Conversely, $w(H)=0$ gives at the pole $T_s=Q/C,\ Q_s=-T/C,\ n_s=0$. On the first mirror $T=e_2$, and on the second mirror a quarter turn later $T=-e_1$, by uniqueness of radial transport and continuity of the unit tangent on each mirror. These fix the solution of the angular equations, including the positive vertical normal. Formula (1) now gives $Z_s(H)=0$ from $m(H)=0$. Both mirrors fix the common position, placing it on the vertical axis.

With the prescribed limiting $l=L+\beta\cos2\phi$ we have $Z_{\rho\rho}=-l n$ in the limit. This gives the same $C^2$ Cartesian expansion as in the [pole calculation](./R940-one-polynomial-moment-gives-a-closed-waist-and-an-automatic-polar-jet-without-a-fixed-cap.md). In particular (2) suffices for one actual closed sphere map without any cutoff. We do not require any equivalence with closure under an arbitrary unprescribed limiting frame.

## Actual metric and second form

Use $v_T,v_Q,v_n$ for projections onto the transported frame. The differential in the orthonormal **material** frame has columns $T+v/a,Q$. Define
$$
 A=2v_T/a+|v|^2/a^2,\qquad B_1=v_Q/a .
$$
Then its exact relative Gram error in operator norm is
$$
              \frac{|A|+\sqrt{A^2+4B_1^2}}{2}.               \tag{3}
$$
Indeed the relative Gram difference has entries $A,B_1,0$. Thus tolerance $\epsilon$ is equivalent to $|A|+B_1^2/\epsilon\le\epsilon$. A purely normal defect costs just $v_n^2/a^2$.

Where (3) is below one, the actual oriented normal is
$$
 \widehat n=\frac{(a+v_T)n-v_n T}{\sqrt{(a+v_T)^2+v_n^2}} .
$$
To evaluate the second form with the same sign convention use $-\widehat n\cdot Z_{ij}$ with
$$
\begin{aligned}
 Z_{rr}&=b_rQ-bdT-bY n,\\
 Z_{sr}&=b_s Q+b(pT-ah n+w\times Q),\\
 Z_{ss}&=a_s T+a(-pQ-X n+w\times T)+v_s .
\end{aligned}
$$
Here $v_s$ is obtained by differentiating (1), with $n_s=XT+ah Q+w\times n$ and $Z_s=aT+v$. These formulas are exact away from the pole and the Cartesian expansion supplies the value there. Test the eigenvalues relative to the actual metric. None of the angle or position equations assumes that the selected $k,h,l$ already give the true principal curvatures.

## A scalar primitive that preserves cancellation

Let $I_1(r)=\int_0^r P$ and $I_2(r)=\int_0^r I_1$. For smooth fields two integrations by parts in (1) give the exact formula
$$
 v(r)=-b(r)I_2(r)T(r)
     +\int_0^r I_2(u)\big[n_{uu}\times(Z(r)-Z(u))-2n_u\times Z_u-n\times Z_{uu}\big]\,du .
$$
In fact the kernel vanishes at the upper end and its $u$ derivative there is $b(r)T(r)$. Thus an upper bound on the remainder is the integral of
$$
 |I_2(u)|\left\{|n_{uu}|\int_u^r b\,dx+2b|n_u|+|Z_{uu}|\right\}.
$$
One can use the corresponding reversed primitives from the pole if (2) holds, since both full integrals then vanish. These estimates apply to the same fixed metric and permit charging a signed second primitive in a solve. Concentrating a residual at high frequency need not give a small remainder when the derivatives in braces are large. The identity (3) and the tests on the physical derivatives avoid relying on any such heuristic.

The endpoint, full metric, curvature and global tests must still be achieved together. In particular solving just the six integrals does not imply the Gauss equation or the requested fixed-input refinement.

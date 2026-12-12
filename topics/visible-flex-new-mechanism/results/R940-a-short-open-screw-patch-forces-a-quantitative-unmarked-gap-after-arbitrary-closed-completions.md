# A short screw patch forces a quantitative unmarked gap after arbitrary closed completions

**Proved.** The following criterion removes the need to preserve a known long chord as the diameter of a filled surface. No assumption is made on the filling metric. The criterion is stated for a range of local screw data so that the remaining parts of the film can change.

Fix a compact reference set $S_0$ of diameter at most 10. At each of $10^{11}+1$ labels suppose a closed embedded $C^2$ surface $S_i$ has reach at least $1/2$. On each one retain an open screw patch where the field
$$
                  V(x)=a\times(x-o)+\lambda a,\qquad |a|=1,
$$
is tangent, with $.7\le\lambda\le 2$ and distance to the axis at most 4. In a positively oriented rigid frame with axis $Z$, the patch contains the five points and normals
$$
 \begin{aligned}
   x_m&=(r\cos u,r\sin u,\lambda u),\\
   n_m&=(A\cos u-B\sin u,A\sin u+B\cos u,C),\qquad
                      u=m b,\quad -2\le m\le2 .
 \end{aligned}
$$
Assume $r>0$, $.003\le b\le .006$, $1/4\le |C|\le .9$, and the Euclidean distances of the five points to $x_0$ are less than $.018$. The intrinsic ball of radius $.04$ at $x_0$ must stay in the patch, meaning in particular that no curve from $x_0$ of length less than $.04$ can exit it. Assume the pitches $\lambda$ at different labels are separated by at least $10^{-31}$. Then for some label, the Hausdorff discrepancy from $S_0$ after optimal rigid placement, even allowing reflections, is at least $10^{-140}$. This positivity certificate is deliberately coarse. It is independent of any symmetry or correspondence on the added pieces.

## From coincidence of placements to five tangent equations

Suppose all discrepancies are smaller. Place the images independently within that tolerance of $S_0$. After a common translation taking one reference point to zero, the marked centers $x_0$ lie in $[-11,11]^3$. Cubes of side $.005$ number at most $4401^3<10^{11}$. Hence two centers have distance below $.009$ and the entire two placed surfaces have Hausdorff distance at most $\eta=2\cdot10^{-140}$.

Put the first of these patches back in its displayed frame. For every $x_m$ a closest point $y_m$ of the other surface has distance at most $\eta$, so is within $.028$ of the second center. Its intrinsic distance to that center is less than $.04$. Indeed on a surface of reach at least $1/2$, the surface gradient of distance $d$ to a fixed foot has length at least $\sqrt{1-d^2}$ when $0<d<1$, by the two normal balls at the moving foot. Following the decreasing normalized gradient to the foot costs at most $\arcsin d$. Thus $y_m$ is in the second patch.

If $n'$ is the normal at $y_m$, then $\min_\pm|n_m\pm n'|\le 10\sqrt\eta$. To see this, travel arclength $\sqrt\eta$ in any initial unit tangent direction $v$ by a geodesic on the first surface. The resulting point differs from $x_m+\sqrt\eta\,v$ by at most $\eta$ by the curvature bound 2. Choose a point on the second surface within $\eta$ of this point. Its distance to $y_m$ is at most $\sqrt\eta+2\eta$ and its normal component relative to $y_m$ has magnitude at most the square of that distance. It follows that $|v\cdot n'|\le 5\sqrt\eta$ for every $v$, proving the assertion. These arguments need no common orientation.

In the chosen frame the other screw field is $a\times x+c$ where $|a|=1$ and $|a\cdot c|=\lambda'$ is its positive pitch, also for reflected placements. At the second feet its norm is at most 6. It is tangent there. At the central foot use also $|x_0|=r\le4$ and $|x_0-y_0|\le\eta$, giving $|c|\le\sqrt{4^2+2^2}+4+\eta<10$. Thus
$$
           |n_m\cdot(a\times x_m+c)|\le 80\sqrt\eta,
                    \qquad |c|\le 10.                                \tag{1}
$$

## Determining the pitch

The five left sides before taking absolute values are evaluations of a linear combination of $1,\cos u,\sin u,u\cos u,u\sin u$. The absolute determinant of this evaluation matrix is
$$
         \tfrac{b^2}{4}|1-e^{ib}|^4 |2\sin b|^4 > 10^{-28}.
$$
Indeed pass to complex exponentials of bases $1,e^{ib},e^{-ib}$ with the latter two repeated using the columns $m z^m$. Shifting the exponents $-2,\ldots,2$ to $0,\ldots,4$ preserves the determinant modulus by column additions and unit factors. Take one ordinary Vandermonde difference quotient at each repeated base. The two factors $b$ and the two real-to-complex column pairs give the prefactor. The lower bound follows from $|1-e^{ib}|\ge b/2$ and $2\sin b\ge b$.

All entries have magnitude at most one. Cofactors are at most 24, hence every coefficient has magnitude at most $10^{32}\sqrt\eta$. The last pair has norm $\lambda\sqrt{A^2+B^2}\sqrt{a_x^2+a_y^2}$ by expanding the cross product. The constant is $C c_z+rB a_z=C(c_z-\lambda a_z)$ since the first screw is tangent. Thus $|(a_x,a_y)|<6\cdot10^{32}\sqrt\eta$ and $|c_z-\lambda a_z|\le 4\cdot10^{32}\sqrt\eta$. Using $|c|\le10$ and $|a|=1$ gives
$$
       |\lambda'-\lambda|\le |a\cdot c-\lambda|
             <10^{34}\sqrt\eta<10^{-31}.
$$
This contradicts pitch separation.

## Local data in an actual changing meridian

For example, for the [changed meridian](./R940-a-changed-screw-meridian-fits-its-initial-inward-rolling-balls-below-the-closed-diameter-budget.md) use only the local chart $|w-\pi|<.05,\ |s|<.09$ and the last $10^{-18}$ of its pitch parameter $h$, divided into $10^{11}$ equal steps. This example specifies the open patch. It requires no assumption that the remote part of that particular annulus can be filled.

In these coordinates the physical screw pitch is $\lambda=h/\omega$, not $h$. Differentiating the maximum formula in that proof at its unique critical point $\alpha$ gives
$$
      \lambda'=\frac{1}{\omega}
              \frac{j(\alpha)^2-2h^2}{j(\alpha)^2-h^2}.
$$
On this short interval $\alpha\in(-.35,-.33)$ and $1.27<\omega<1.28$. In detail $j\ge1.598$, $|j'|<1.18$, $j<3.78$, $j^2-h^2>.06$. Hence $|\partial_w\partial_h\log f|=4h|jj'|/(j^2-h^2)^2<10^4$ on the maximum chart. The proved second derivative bound $-.82429$ gives $|\alpha'|<2\cdot10^4$, and $(\log\omega)'=h/(j(\alpha)^2-h^2)<27$. Apply the endpoint enclosures. Thus $j(\alpha)>2.32$ and $\lambda'>.01$, sufficient for the required spacing.

At $w=\pi$ take $s=.003m$ and remove the central angle and height by a rigid motion. Then $b=.003\omega$, the five distances along the helix from its center are at most $.006j(\pi)<.017$, and $|C|=|j'|/(\omega\sqrt K)$ lies between $.4$ and $.7$. On the stated chart $j>2.6$, $\sqrt K>1.3$, $|L'|<.82$. The metric $j^2 d(s+L)^2+K dw^2$ bounds the rates of $w,s$ on unit-speed paths by $1/1.3$ and $1/2.6+.82/1.3$ respectively. No path of length $.04$ exits from the center. The radial bound is immediate. These strict inequalities are useful when changing the rest of the construction.

Consequently a candidate that preserves such a patch and meets the marked threshold throughout those labels will have the two displacement conditions simultaneously somewhere among them, whatever geometry is used for its closed completion. This assertion supplies neither the missing filling nor a normal tube for it.
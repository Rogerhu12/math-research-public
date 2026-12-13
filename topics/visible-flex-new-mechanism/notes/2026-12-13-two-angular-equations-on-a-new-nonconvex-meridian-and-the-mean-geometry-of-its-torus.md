# A nonconvex generating curve with simultaneous second and fourth angular shooting

**Analytic reduction and numerical evidence.** In the D branch we change the entire surface. No material chart or comparison tensor from the 435-edge torus enters the equations. We seek a torus with a circle-invariant metric and nonrotational image. The [skew-period theorem](../results/R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md) requires an unbounded angular spectrum in the exact mean curvature. Here the angular equations are solved successively in powers of one physical amplitude. The metric itself may be chosen in the construction. Only one frozen choice would be allowed for the final motion. For the earlier context on perturbing a surface of revolution to allow a first bending see R. Berlanga and M. de los Angeles Sandoval-Romero, *Small Perturbations and Infinitesimal Deformations on Surfaces of Revolution* (2013), [abstract](https://arxiv.org/abs/1312.3266).

## One moving physical torus, in meridian angle and longitude

Start with an upper meridian parametrized from its top toward either waist, $0\le t\le\pi/2$, $x=\sin t$, $z=h\cos t$. With $\sigma=+1$ on the outside and $-1$ on the inside use
$$
 r=R+V x^2+W x^4+
 \sigma(a x-c_\sigma x^3+d_\sigma x^5+e_\sigma x^7+
                 g_\sigma x^9+l_\sigma x^{11}).
$$
Reflect across $z=0$ to complete the meridian. Its signed transverse coordinate near the top is $\sigma t$, hence the two second jets agree there even for different cubic coefficients. Put
$$
 (R,h,a,V,W)=(3.249,4.373,2.3,.146,.203),\quad
 (d_+,e_+,g_+,l_+)=(.096,-.440,.387,-1.897),\quad
 (e_-,g_-,l_-)=(.761,.035,.206).
$$
The three unknowns are $c_+,c_-,d_-$. The frame $e_r,e_\phi,e_z$ is the usual cylindrical frame at longitude $u$. Use $n=2$, $m=2n$, $k=n^2$, $K=m^2$. The first terms of an embedding with amplitude $\epsilon$ are
$$
 \begin{aligned}
 X_0&=r e_r+z e_z,\\
 U&=A\cos(nu)e_r-(A/n)\sin(nu)e_\phi+Y\cos(nu)e_z,\\
 W_2&=P\cos(mu)e_r+Q\sin(mu)e_\phi+T\cos(mu)e_z,\\
 X&=X_0+\epsilon U+\epsilon^2 W_2.
 \end{aligned}
$$
The functions $A,P,Q$ are even across the waist and $Y,T$ odd. To obtain this static embedding's metric independent of angle to second order, use primes in $t$ and set $p=r'$, $v=z'$. The first-order equations are
$$
 A'=\frac{-(k-1)p A-kvY}{r},\qquad Y'=-p A'/v.
$$
Indeed $U_u=-[(n-1/n)A e_r+n Y e_z]\sin(nu)$ gives zero first variation in the angular entry. The other two entries give the displayed equations. Use $A(0)=0$, $Y(0)=1$.

Set $b=n-1/n$ and define
$$
 M=b^2 A^2+kY^2,\qquad G=(1-1/k)(A')^2+(Y')^2,\qquad L=b A A'+n Y Y'.
$$
The second-order nonconstant harmonics of the angular, transverse and mixed entries vanish exactly when
$$
 P+mQ=M/(4r),\qquad pP'+vT'=-G/4,\qquad
 rQ'-(mP+Q)p-mvT=L/2.
$$
The mixed term uses $U_t\cdot U_u=-L\sin(mu)/2$. Eliminating $Q$ gives
$$
 J=\frac{b^2 A A'+k Y Y'}2-\frac{p M}{2r}-\frac{m L}2,\quad
 P'=\frac{J-(K-1)pP-KvT}{r},\quad T'=\frac{-G/4-pP'}v.
$$
The surviving average adds $[(1+1/k)(A')^2+(Y')^2]/2$ and $M/2$ to the transverse and angular entries at order two, with no mixed mean. It is important to keep this common metric correction. For example forcing the original angular mean would require a radial zero-mode correction $-M/(4r)$. At the top its transverse equation would leave $-k(k-1)p^2/(4r^2)$ in $p(-M/(4r))'+[(1+1/k)(A')^2+(Y')^2]/4$.

## The three scalar matches

At $t=0$, $Y'=kp/R$ and $P'=-k^2p/(4R^2)$, so the regular initial conditions are
$$
 P(0)=-\frac{k(k+2)}{4R(K-1)},\qquad T(0)=T_* .
$$
Indeed the first value of $P'$ follows from $G/4+pP'=0$ there and $p\ne0$. The apparent divisions are regular on the analytic branch. For instance with $S=A/t$, $w=v/t$ and $u_1=[-(k-1)p S-kwY]/r$ the equations read
$$
 tS'=-S+t u_1,\qquad Y'=-p u_1/w,\qquad
 P'=(J-(K-1)pP-KvT)/r,\qquad
 tT'=(-G/4-pP')/w .
$$
The initial data annul the last numerator. Successive Taylor coefficients of positive degree $j$ are obtained for $S,Y,P,T$ in that order with divisors $j+1,j,j,j$. The common degree-two coefficients in the signed coordinate across the two sides depend only on the initial data and the meridian two-jet. For the last equation one may first subtract the algebraic particular value of $P$ removing the term proportional to $p^2$ in $-G/4-pP'$ at $t=0$. Terms involving $r'''(0)$ thus cancel. The numerical solve below assumes this branch.

Shoot $Y(\pi/2)=0$ independently on both sides. At the next order integrate $P,T$ first with $T_*=0$ and simultaneously propagate the homogeneous solution $H,I$ with $H(0)=0,I(0)=1$. Thus, if $I(\pi/2)\ne0$, the actual axial condition is $T_*=-T(\pi/2)/I(\pi/2)$. Equality of these two values on the two sides gives the third scalar equation. At the waist $p=0$, $v=-h$ and $Y=T=0$ imply $A'=P'=Q'=Y''=T''=0$ using the equations, including $M'=0$. For $T''$ the forcing derivative $G'$ vanishes. These are the needed two-jet parity conditions.

## Reproduction

Run the [coupled shooting script](../scripts/r940_two_coupled_shots_for_the_second_and_fourth_harmonics_of_a_nonconvex_torus.js) in Node with no arguments. The numerical code uses RK4 with the removable first derivative at the top, and Newton iteration for the two axial returns and the equality of $T_*$. The last column is the maximum residual after doubling the mesh **without** changing the parameters found on the displayed mesh.

| Steps per quarter | $c_+$ | $c_-$ | $d_-$ | $T_*$ | Doubled residual |
|---:|---:|---:|---:|---:|---:|
|128|−.28388676460|.26314488068|−1.38716485164|−.14026692135|4.69e−6|
|512|−.28388680341|.26314782474|−1.38716027366|−.14016799134|6.02e−8|
|2048|−.28388680357|.26314786393|−1.38716020914|−.14016156715|1.67e−9|
|4096|−.28388680357|.26314786484|−1.38716020759|−.14016124251|2.68e−10|

The 1024-step sample with the last meridian gives $\max 2\sqrt{r^2+z^2}=11.85009754$ rounded up, $\min r=1.94630807$ rounded down, maximum absolute profile curvature about $.83943073$ and smallest sampled signed-ball radius about $1.19078937$. Thus the sampled radius divided by diameter is about $.10048773$ on the **unperturbed** torus. The first radial mode at the outer waist is about $15.12608$, against $.69697$ at the inner waist. On opposite outer radial marks the formal difference of the two pair lengths between phases $0$ and $\pi/2$ has leading magnitude $4\epsilon |A|$, since the fourth mode does not change at those labels. The linear estimate alone reaches a displacement of $.3$ of this base diameter around $\epsilon=.118$. There is no thickness claim for that amplitude.

These values are numerical. The root and global tube require directed enclosure. A second-order construction alone does not solve the higher angular equations. A static exact carrier shifted in $u$ would still have fixed image, requiring a separate actual change of shape. The geometry at nonzero amplitude, marked threshold and full fixed-input refinement all remain open.

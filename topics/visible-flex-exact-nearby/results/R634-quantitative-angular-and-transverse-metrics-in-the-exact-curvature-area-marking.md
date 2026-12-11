# Angular and transverse metric bounds in the exact curvature-area marking of the same closed sphere

Use the [single closed sphere with the true body, exact curvature form and quantitative polar domains](R634-one-exact-curvature-sphere-with-two-entire-quantitative-radial-shells.md). Its curvature-area marking can be chosen so that, on each original polar disk of **meridional radius $.10$**, every complete angular length column and the orthogonal component of every meridian length column have the bounds below. For $Y$ the final spatial parametrization, set $A=|Y_\theta|/w$, $B=|P_{Y_\theta^\perp}Y_r|$ in the original physical meridian arclength $r$. The numbers hold at every positive radius including every material angle, with their limits at the pole.
$$
 .988<A<1.013,\quad .981<B<1.019\quad(S);\qquad
 .878<A<1.139,\quad .823<B<1.218\quad(N).
$$
On each of the six actual mirror meridians per pole $Y_\theta\cdot Y_r=0$ exactly by symmetry. Hence the full first fundamental form on these twelve complete marked polar segments has relative length singular values in $(.981,1.019)$ south and $(.823,1.218)$ north. All these statements concern the **same material parametrization that realizes the prescribed Gauss curvature area form everywhere**. On each entire original small R607 polar patch the metric itself is exact. In the remaining angular sectors the uncontrolled part on these $.10$ disks is the tangential component of $Y_r$ along $Y_\theta$. The true body and its two actual positive collars retain their full original metrics and markings.

## A latitude-preserving curvature-area matching before the outer shoulder

On the actual [strictly convex pole-based development, simply parabolic at the rim](R634-exact-marked-curvature-area-and-simple-terminal-degeneracy-on-both-pole-developments.md), take $k_a(r,\theta)\,dr\,d\theta$ for its original spatial curvature density before material reparametrization, and $k_g(r)=K_g(r)w(r)$ for the target. Both densities are positive away from the center and rim. Their total integrals are equal. Define the unique increasing radial change $s(r)$ by
$$
 \int_0^{s(r)}\overline{k_a}(z)\,dz=\int_0^r k_g(z)\,dz,\qquad
 \overline{k_a}=(2\pi)^{-1}\int k_a\,d\theta .
$$
At each $s$ choose $\phi$ by
$$
             \int_0^{\phi(r,\theta)}k_a(s(r),\eta)\,d\eta
                         =\theta\,\overline{k_a}(s(r)).
$$
Then $(r,\theta)\mapsto(s,\phi)$ pulls back the exact curvature density, $\phi_\theta=\overline{k_a}/k_a(s,\phi)$, and symmetry fixes every mirror argument for every radius. Both maps are the identity throughout the exact pole patch. On the open positive disk they are smooth.

If this marking is also used through the terminal circle, it can retain precisely the old terminal angle. In the [simple-parabolic second-jet surgery](R634-exact-marked-curvature-area-and-simple-terminal-degeneracy-on-both-pole-developments.md), allow a positive smooth thickness $a(\theta)$ and use $a^2j(\theta)h(x/a)$. The normal derivative of the final curvature **density** at $x=0$ in inward arclength has the exact form $A_0(\theta)+B_0(\theta)/a(\theta)$ with $B_0>0$. At the boundary the only varying third jet is $g_{xxx}=j h'''(0)/a$, and its coefficient has the strictly negative sign of $Y\cdot n$ times the positive angular second form. All other boundary jets of order at most three are fixed by $j,j'$ and the original geometry. Choose $a=B_0/(C-A_0)$ for a large positive constant $C$. The simple inward density derivative is then precisely $C$ on the entire boundary. The positivity proof by rescaling $x/a$ still applies uniformly: $a$ and all its angular derivatives are $O(C^{-1})$, and its ratio to $C^{-1}$ has a smooth strictly positive limit. Thus the angular cumulative map extends smoothly as the identity on the rim, and the radial map extends with positive derivative by the simple-zero formula. Alternatively only use this explicit marking on an inner polar region and carry out the existing relative area interpolation on the complementary annulus. Both choices allow the exact curvature marking of the closed sphere.

## Actual subpercent and five-percent density errors on the polar profiles

On the outer polar regions, before the changing middle metric starts, no added radial $f$ is needed. There $X_t=wU$, $X_\theta=wV+D$, $|D|/w<5\,10^{-8}$. The area Jacobian relative to the original metric differs from one by less than $5\,10^{-8}$. For either pole, for $w\le.30$, the polar branch satisfies $dw/dr>.953,.965$. This follows from the explicit southern sphere or from $u^2=1-.835x^2+.3975x^4$, $x=w/W_N$, and $W_N>1.05$ in the north. In the [signed angular jet estimates](R634-an-actual-spatial-development-of-the-two-r607-positive-wings.md) keep the actual integral $I=r-r_{\rm cut}$. Monotonicity of the polar radius speed gives the much smaller factor
$$
 \frac{I}{w^2}\le\frac{w-w_{\rm cut}}{u_{\min}w^2}
       \le\frac{1}{4u_{\min}w_{\rm cut}}<14.34,\ 26.66 .
$$
In the [spatial determinant estimate](R634-strict-positive-spatial-disks-at-both-original-turns-with-small-metric-error.md) there is no modifying $f'$, so $d_{11}=0$. Use $|s_{\rm shape}|<10.51,7.76$ for the radial curvature: in the north $(8.206+.010301)/\sqrt{1.1245}<7.76$. Keeping the signed $I/w^2$ estimates now gives $E_*<.00511,.00790$ for $w\le.30$. For example in that formula take $|d_{12}|\le(1.002(5\,10^{-8})+|e|)/w$, $|d_{22}|\le |e|/w+(I/w^2)[6.8\,10^{-6}Z+4.2\,10^{-9}(Z(\sqrt{1.002^2+3.27^2}+|e|)+1.727)]$, with the previous $Z,R$, $|e|\le4.2\,10^{-9}(Z+R)$ and the separate actual cut radii. The physical $K_g$ exceeds $.99,.15$ there.

For $w\ge .30$ on the southern outer piece the earlier $\Lambda/w$ bound gives $E_*<.0034$. On the northern outer piece use $E_*<.000143+.000550/w$ by the same formulas, with $\Lambda=1.90$ and $Z<5.45$. There $K_g>.0074$; also $K_gw>.0172$ because $(.835w-.795w^3/W_N^2)/W_N^2$ is concave on $[.30,W_N]$, its lower endpoint gives $>.045$, and its upper endpoint gives $.04/W_N>.0172$. Including the normalized area Jacobian and $c^2$ terms yields on the **entire outer polar annuli**
$$
 .9945<k_a/(K_gw)<1.0055\quad(S),\qquad
 .946<k_a/(K_gw)<1.054\quad(N).
$$
The same inequalities hold for the physical spatial Gauss curvature divided by $K_g$, since the extra area Jacobian changes these strict numbers by less than $10^{-7}$ within the indicated slack. Finite-face smoothing can be done with arbitrarily small extra $C^2$ error. The original genuine polar patch has exact density.

## Bounding the material shift without a radial derivative of the weak forcing

For any one of these polar annular circles the mean enclosed curvature difference, divided by $2\pi$, is bounded by
$$
       F(w)=2.25\,10^{-7}+1.02\,10^{-6} w .
$$
Apply Gauss--Bonnet with $T=X_\theta/|X_\theta|$, $m=P_{T^\perp}U/|P_{T^\perp}U|$ in the original increasing clock orientation (reverse both signs for the opposite polar orientation). Integrate the error of $U\cdot(T_\theta-V_\theta)$ by parts. Use $|m-U|<5.1\,10^{-8}$, $|T-V|<1.01\,10^{-7}$, $|e|<6.84\,10^{-8}$, $|U_\theta|\le1.002+1.887w+|e|$ and $|T_\theta|\le1.003+15.68w$ on these pieces. The last bound uses the signed angular row, $|D_\theta|/w<.0001$, and $|X_\theta|\ge(1-5\,10^{-8})w$. Since the target mean cumulative density is exactly $1-dw/dr$, the matched radii satisfy $|u_{\rm polar}(s)-u_{\rm polar}(r)|\le F(w(s))$ whenever $s$ is polar.

For $r\le .10$, $s$ also stays on its polar branch with $w(s)<.11$. At $w=.11$ the difference between the target slope there and at $w\le.10$ exceeds $10^{-4}$ in both profiles, using $W_N<2.315$ in the north. This exceeds $F(.11)$, and the cumulative masses are strictly increasing. Both $r$ and $s$ are on the same side of the exact small cut. In the south $|w(s)^2-w(r)^2|\le2F(w(s))/.998^2$. In the north the corresponding bound is
$$
 |w(s)^2-w(r)^2|
 \le {2 W_N^2 F(w(s))\over .835-.3975(w(s)^2+w(r)^2)/W_N^2 }
 <13.0 F(w(s)).
$$
Dividing by $w(s)^2$, the worst case is its own lower cut radius $.0183,.00972$. Hence $.9992<w(s)/w(r)<1.0008$ south and $.98<w(s)/w(r)<1.021$ north. The annular velocity formula $A=(w(s)/w(r))(|X_\theta|/w(s))\,\phi_\theta$ gives the claimed bounds for $A$.

In this very marking the relative physical area Jacobian is $J=K_g(r)/K_X(s,\phi)$ exactly. The southern polar curvature is constant. In the north $K_g(r)/K_g(s)$ lies between $.990$ and $1.010$ on these radii by the same explicit formula and $W_N>1.05$. The displayed physical-curvature bounds imply $B=J/A$ in the stated intervals. On the reflection meridians $\phi_r=0$ and the reflection fixes the radial tangent and reverses the angular tangent. This proves the full two-dimensional first-form bounds there.

Finally these material subdisks lie inside the unscaled spatial regions retained by the actual closed construction. The starting polar normals are within $.019,.055$ radians of the axis. Beyond the small cut, the norm of the spatial normal derivative per original radial arclength is less than $10.7,8.1$, using the radial and mixed rows above, the angular relative first-column errors below $5\,10^{-8}$, and the physical radial and mixed bounds $10.51,1.887$ or $7.76,1.887$ on the two sides. In the first case the radial bound is in fact $(8.206+.010301)/\sqrt{.6443}<10.24$. The material shift gives $w(s)<.1021$ and $s<.103$ using the polar formulas there. Starting at the separate cut arclengths at least $.0183,.00972$, the total normal distances are therefore less than $1.03,.90$ respectively. On these retained spatial regions use exactly the explicit area marking of this proof, and use the relative area interpolation outside them. Thus the estimates refer to one closed spatial body with one exact-curvature-area material marking, rather than merely to independent disks.

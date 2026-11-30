# R938. A uniformly regular horizontal projection on the first buffered bridge

## The two true boundary circles

Keep the complete R938 double-buffer material $ds^2+D(s)^2d\phi^2$, both fixed Enneper fields, the other two shoulders, the cone amplitude $\gamma=.08$, and the marked stationary shell. On the first bridge write $x=s-1/200$ and $L=47/40$. The horizontal construction uses the two marked polar charts of R920 §1. The transition and the spatial fields below define a new shell. In particular its former measured curvature and Hausdorff values must be measured again.

Put $e=1/2048$, $w=1/8$ and $\chi=1-S_5((x-e)/w)$ with $S_5$ the clipped quintic step. Let $a(x)=\int_0^x\chi$, $\delta=e+w/2<.064$ and
$$
 v=(x-a(x)+a(L-x)-\delta)/(L-2\delta).
$$
The two traces are the left original surface continued by arclength $a(x)$ and the right tilted surface continued by signed arclength $-a(L-x)$. The radial coordinate increases to the right on both. Their material radii obey $.75<r_l<.8$ and $.029<r_r<.033$. Indeed $r_l(0)<.7532$ and $dr_l/du=1/(1+r_l^2)$, while $r_r(L)=63/2048$ and $dr_r/du=1/[\lambda(1+r_r^2)]$, $38<\lambda<39$. Let $\theta_j(u,\alpha)$ be the actual lift of the horizontal azimuth at the indicated material angle, and let $p_j(u,\theta),z_j(u,\theta)$ be the true polar radius and height after its inverse. In formulas suppress the two different arclength arguments.

For the unrotated Enneper surface, $P=r e^{i\alpha}-(r^3/3)e^{-3i\alpha}$, and the polar determinant in $(r,\alpha)$ is $r(1-r^4)$. Consequently
$$
 .59<p_l<.971,\quad
 (\theta_l)_\alpha\ge(1-r^2)/(1+r^2/3)>.29,\quad
 (p_l)_u|_\theta\ge(1-r^2)/(1+r^2)>.219 .
$$
The last comparison divides the determinant by $p_l(\theta_l)_\alpha\le |P_\alpha|$ and by $1+r^2$. On the tilted circle write $c=(1-R^2)/(1+R^2),\,d=2R/(1+R^2),\,R=1/32$. The R920 bounds $|P-\lambda r e^{i\alpha}|<.005\lambda r$, $|P_\alpha-i\lambda r e^{i\alpha}|<.008\lambda r$ hold up to $.033$. The exact horizontal determinant is $\lambda^2 r(1+r^2)[c(1-r^2)+2dr\cos\alpha]$. Hence
$$
 p_r>.995(38)(.029),\quad p_r<1.30,\quad
 (\theta_r)_\alpha>.986/(1.005)^2>.97,\quad
 (p_r)_u|_\theta>[c(1-r^2)-2dr]/1.008>.98.
$$
In particular $p_r-p_l>1/8$ at **every common physical angle**. The inequalities $\theta_j(\alpha+2\pi)=\theta_j(\alpha)+2\pi$ use the positive radial component of $e^{-i\alpha}P$. The estimates use the analytic hard surfaces on the extended widths, not a fixed table of endpoint samples.

## Global projected area and both singular values

Take the lifted mark $\psi=(1-v)\theta_l(\phi)+v\theta_r(\phi)$. At physical angle $\theta=\psi$ set $p=(1-v)p_l+vp_r$ and $X_h=p(\cos\theta,\sin\theta)$. The world height may be any periodic $C^2$ function with the two given open hard collars. For example it may equal the retained physical height at the same original material point. With partial derivatives in $(x,\theta)$,
$$
 p_x=(1-v)\chi(x)(p_l)_u+v\chi(L-x)(p_r)_u+
 (1-\chi(x)-\chi(L-x))(p_r-p_l)/(L-2\delta).
$$
Where $\chi(x)>0$, $v<.12$; where $\chi(L-x)>0$, $v>.88$. This follows by inserting $e+w$ into the monotone $v$ at the left and reflecting at the right. The three nonnegative weights $\chi(x),\chi(L-x),1-\chi(x)-\chi(L-x)$ sum to one. Thus $p_x>.093$ and $\psi_\phi>.29$. The determinant in the real material coordinates is exactly
$$
 \det\big((X_h)_s,(X_h)_\phi\big)=p(p_x|_\theta)\psi_\phi>.015 .
$$
For each radius level the angular map has degree one. For each physical angle the radial map is strictly increasing from the true left boundary to the true right boundary. Hence this horizontal projection is one-to-one on the whole first annulus. The adjacent hard disk and hard tilted ring have consistently nested projected boundary circles by the same determinant formula throughout their physical domains. The union embeds as a single graph, including the disk center in Cartesian coordinates.

There is an explicit lower bound independent of all vertical derivatives. In the unperturbed horizontal map $|(\theta_j)_u|<1.7$ since the spatial arclength speed is one, and $|(\theta_j)_\phi|<2.1$ since $|P_\phi|/p$ has that bound. Also $|\theta_l-\theta_r|<.31$ using $|\arg(1+z)|\le\arcsin|z|$ for the two errors $r_l^2/3$ and $.005$. Thus $|\psi_s|<2.1$, $|\psi_\phi|<2.1$. In both charts $|(p_j)_\theta|<4.7$ by $|P_\phi|/(\theta_j)_\phi$, and $|(p_j)_u|_\theta<9$ by differentiating at fixed material angle and subtracting $(p_j)_\theta(\theta_j)_u$. The convex combination above gives $p_x<10$. In norm $|(X_h)_s|<23$ and $|(X_h)_\phi|<13$. In *Two curvature buffers with prescribed open ends on the three-shoulder material*, §§2–3 define $D''=\beta-Af_-+Bf_+$ with $0<\beta\le .81$, $A,B>0$. The negative pulse ends and the positive pulse starts at $5L/8$. Before that point $D''\le .81$ and integration gives $D\le1.20+1.73x+.405x^2<2.72$. After it $D''\ge0$, so the maximum is at an endpoint of that segment, with $D(L)<1.20$. The same reference proves $D>.43$ throughout. Therefore the operator norm of the horizontal matrix $B_h=[(X_h)_s,(X_h)_\phi/D]$ is less than $50$, and
$$
 \sigma_{\min}([X_s,X_\phi/D])\ge\sigma_{\min}(B_h)
   =|\det B_h|/\sigma_{\max}(B_h)>.015/(2.72\cdot50)>10^{-4}.
$$
Adding the actual height row only adds a positive semidefinite term to the tangent Gram. The same inequalities hold under the physical yaw and the material angular shift of the constant-amplitude shell.

## Free changes which preserve rank

Take two independent five-mode trigonometric polynomials $c_0(\theta),c_1(\theta)$ in $1,\cos\theta,\sin\theta,\cos2\theta,\sin2\theta$. At each fixed physical angle form a positive polynomial density
$$
 q(t,\theta)=1/4+[1+c_0(\theta)(2t-1)+c_1(\theta)(6t^2-6t+1)]^2,\qquad
 \sigma(v,\theta)=\int_0^v q(t,\theta)\,dt/\int_0^1 q(t,\theta)\,dt.
$$
Only the radial mixing weight is replaced by $\sigma$. For independent material angle changes take two five-mode vectors with coefficients interpolated as $a_j(v)=a_{j0}+(2v-1)a_{j1}$. Denote their nonconstant trigonometric sum by $g(v,\phi)$, their constant coefficient by $b(v)$, and put
$$
 T(v)=64v^3(1-v)^3,\quad
 N(v)=1+\sum_{j=1}^2j\,[\sqrt{a_{j,c}(v)^2+10^{-12}}+\sqrt{a_{j,s}(v)^2+10^{-12}}],
 \qquad \Phi=\phi+T(v)\,[b(v)+g(v,\phi)/N(v)] .
$$
Use $\psi=(1-v)\theta_l(\Phi)+v\theta_r(\Phi)$ and evaluate the radial mixture at $\theta=\psi$. Then $\Phi_\phi\ge 1/N(v)$, $\psi_\phi>.29/N(v)$. If $M$ is the sum of the absolute coefficients in both radial polynomials, set $k=(1/4)/[1/4+(1+M)^2]$. At every angle $\sigma_v\ge k$, $\sigma\ge kv$, $1-\sigma\ge k(1-v)$. At fixed $\theta$ the radial determinant proof now gives $p_x>.093k$. Consequently the entire controlled field has positive material determinant greater than $.015k/\max N$ at every phase. In particular changes of angle and density cannot reintroduce a point of rank one. At zero horizontal controls $\sigma=v,\Phi=\phi$ and the sharper numerical lower bound of the preceding section applies.

Ten additional height modes $T(v)(2v-1)^i e_j(\Phi)$, $i=0,1$, and a scalar blend between the retained material height and $(1-v)z_l+vz_r$ preserve the same horizontal graph. All radial weights are constant on the true open hard collars and $\Phi=\phi$ there. The six jets through both rims are the original jets including mixed derivatives after the positive material clock. The conic and stationary spatial parts and the first and second radial buffers use the same target as before. For any particular field, normal curvature on a unit target vector is bounded by the supremum of the corresponding physical second directional derivative divided by $\sigma_{\min}^2$ when material coordinates are fixed (equivalently use covariant target second jets, since the subtracted terms are tangential). This supplies a diagnostic relation. The construction does not supply the required numerical curvature limit, the three Gram tolerances, tube bounds to other sheets, or the held-set displacement. Those require the actual full field.

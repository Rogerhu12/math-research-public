# R1176. A finite nonconvex waist with more than 1.83 steradians of negative curvature, two complete flexible caps and a tenth-diameter normal tube

The central material level in R1172 is changed once, by an explicit finite profile. Its deepest excursion in the defining level is $.12015$. The total positive curvature of the waist alone equals its total negative curvature in magnitude, and each exceeds $1.83$. Both complete moving cap disks still have their true initial metric. A signed normal estimate on all spatial chords, including chords crossing a transition, gives reach greater than $.94$ for the physical comparison throughout the motion. On this same metric a second closed field restores all three rows on two entire two-dimensional sides from the prescribed lower cap to the prescribed upper cap. Its short angular transitions have excessive curvature. These are distinct fields.

## 1. One fixed metric with finite curvature reserve

Keep $A=1.04$, $B=.08$, $C=2.90$, $e=.01$, $R=1.40$ and the functions $G(X)=L((|X|-A)_+)$, $J(Y)=L((|Y|-B)_+)$, $M(s)=L(s)-L(s-1)$ from R1172. Here $L=0$ for $s\le0$, $L''(s)=Q(s/e)$ for $s>0$ with $L(0)=L'(0)=0$, and $Q$ is the extended quintic step $10x^3-15x^4+6x^5$. Define a nonnegative even function $p$ supported on $[-2.80,2.80]$ as follows. Divide this interval from left to right into three lobes of lengths $4h$, where $h=.25,.90,.25$, respectively. In each lobe let $p,p'$ start at zero. In its successive four cells of length $h$ put
$$
 p''=.15\,s_j Q(v/.01)\,Q((h-v)/.01),\qquad
 (s_1,s_2,s_3,s_4)=(1,-1,-1,1),\quad 0\le v\le h.
$$
The easing factors have disjoint varying interiors and their product is symmetric about $h/2$. The integral over a positive cell is $a_h=.15(h-.01)$. Over a lobe $p'$ successively attains $0,a_h,0,-a_h,0$. Reflection gives $p=0$ at its other end and $p$ is even about its center. The maximum of $p$ on the lobe is $h a_h$. Indeed during the first two cells the two translated values of $p'$ sum to $a_h$. The maximum on the central lobe is $.12015$ and on either outer lobe it is $.009$. The full function is $C^4$ across all joins, and $|p'|\le.1335$, $|p''|\le.15$. This profile and its amplitude are fixed independently of time, the cap amplitude, or any desired metric tolerance.

Take the actual initial sphere to be the complete boundary
$$
 S=\{G(X)+J(Y)+M((|z|-C)_+)+p(z)=.98\}.                                    \tag{1}
$$
There is no subsequent displacement of the initial marks. Each horizontal nondegenerate section is one convex Jordan curve, with a straight open side wherever one of $G,J$ vanishes. Away from the waist (1) is the sphere of R1172, and on the waist smooth polar coordinates identify the new sections with the old ones. In detail $G+J=.98-p(z)\ge.85985$ and the radial derivative is positive by convexity and the lower level at the origin; implicit radial solution gives a periodic $C^4$ parametrization. On the caps use the regular $(X,Y)$ charts, on the vertical parts use the angle and $z$, with actual overlapping implicit charts. The initial metric everywhere is that of this marked inclusion. For example writing a belt point as $(r(\alpha,z)e(\alpha),z)$ gives
$$
 g_{\alpha\alpha}=r^2+r_\alpha^2,\quad
 g_{\alpha z}=r_\alpha r_z,\quad g_{zz}=1+r_z^2,\qquad
 G(r\cos\alpha)+J(r\sin\alpha)=.98-p-M .
$$
The pole charts are those of the exact graph. The closed volume is contained in the old closed base body since $p\ge0$. In particular $D_0<9.17$ and $|Y|\le1.49$ by the full box-plus-ball proof of R1172.

Write $P=G$ or $J$. We shall use $2P-e^2\le (P')^2\le2P$, obtained by integrating the derivative of $(P')^2-2P$ over the one transition of width $e$. On the waist, for almost every horizontal outward normal $n=(\cos a,\sin a)$, both components are nonzero. There is a unique point of each level with this normal: the active derivatives $G',J'$ are strictly increasing in their active coordinates so the common scale $q$ in $(G',J')=qn$ uniquely specifies the point for the given level. It depends smoothly on $a,z$ within each open quadrant. Indeed differentiating the level with respect to $q$ gives $q\sum_i n_i^2/P_i''>0$. Here $0<q\le R$ and $q\ge\sqrt{1.96-2(.12015)-2e^2}>1.31$. The full surface outward unit normal, in these coordinates, is the spherical point with azimuth $a$ and height
$$
 N_z=\frac{p'}{\sqrt{q^2+p'^2}}.
$$
Spherical area in azimuth-height coordinates is $da\,dN_z$. At the center of a lobe $N_z=0$. At the two adjacent cell boundaries its values have opposite signs and magnitudes at least $a_h/\sqrt{R^2+a_h^2}$. Passing from one such extremal sample to the other therefore contributes at least twice this number to either positive or negative oriented variation. Passing from the start of the lobe to the first sample and from the last sample to the end contributes at least twice this number in the opposite orientation. This argument requires no monotonicity between the samples. Both variations include all four open quadrants. The straight strips over the four excluded horizontal normal directions have Gaussian curvature zero; their edges have surface area zero. Returning to height zero on each lobe also gives equality of the two signed integrals over the waist. Thus with the normal-area multiplicities of the actual surface,
$$
 \int_{\rm waist}K_+\,dA=\int_{\rm waist}(-K)_+\,dA
 \ \ge\ 4\pi\sum_{h=.25,.90,.25}\frac{a_h}{\sqrt{1.96+a_h^2}}
 \ >\ 1.83.                                                                  \tag{2}
$$
For the last inequality one may use $\sum a_h=.2055$ and $\sqrt{1.96+.1335^2}<1.407$. These are the intrinsic integrals of the single initial metric (1). In particular the reserve exceeds $2(.83)=1.66$, the area omitted by two otherwise complete hemispheres with relative axial tilt $.83$. Actual directions and boundary data matter in any subsequent isometry; comparing the areas alone does not establish such an isometry. The simpler single waist $p=.12\cos^4(\pi z/5.60)$ on the same interval gives the same method of measuring the reserve but its smaller total variation does not supply (2).

## 2. Whole-space chord estimate for the bent level

Use the same finite physical carrier as R1172. With $\Theta=.83t^2$, $k=\Theta\chi/5.70$, the even cutoff $\chi=1$ on $[-2.82,2.82]$, zero outside $[-2.88,2.88]$, joined by the two quintic steps of width $.06$, put $\phi' = k$, $\phi(-\infty)=0$, $U=(\sin\phi,\cos\phi)$, $E=(\cos\phi,-\sin\phi)$ in the vertical plane, and $\Gamma'=(1-1.51k)U$ with $\Gamma=ze_z$ below the bend. The map is
$$
 B_t(X,Y,z)= X e_x+\Gamma(z)+YE(z).
$$
Its columns are $e_x,E,A_Y U$, $A_Y=1-(1.51+Y)k$. On $|Y|\le2.5$ one has $A_Y>0$ and it is one-to-one on the extended axial band. At fixed $Y$ the vertical coordinate increases strictly in $z$ from $-\infty$ to $+\infty$. At fixed world vertical coordinate its world $y$ component increases in $Y$ with derivative $\sec\phi$. This also gives a smooth inverse on the open band. The cap phase parameter in the next section is for now set to one (i.e. $\eta=0$).

Write the defining function from (1) in these inverse coordinates in physical space, and call it $\Psi_t$. We bound its Hessian on the *straight segments between actual physical marks*. For two level points at Euclidean distance at most $1.90$, the whole joining segment is in the inverse band $|Y|\le2.44$. To see this, continue the inverse along each half segment from its own endpoint. The coordinate $Y$ has unit gradient $E$, hence varies by at most $.95$ before the midpoint. The inverse cannot escape at infinite $z$ there, by the monotone vertical coordinate and the uniform positive lower bound on $A_Y\cos\phi$ in this enlarged band. The two inverses agree where they meet by global injectivity. At each point of the segment
$$
 \nabla^2Y=-(k/A_Y)\,U\otimes U .
$$
This follows by differentiation of $E(z)$ in the orthonormal frame $e_x,E,U$. Thus $Y$ is concave along the segment, and its excess above its endpoint linear interpolation is at most $(.146/[1-3.95(.146)])(1.90)^2/8<.157$. Consequently
$$
 -1.49\le Y<1.65,\qquad A_Y>.538,\qquad |J'(Y)|\le1.57                    \tag{3}
$$
along the entire segment. The upper bound for $J'$ follows directly from $0\le L''\le1$.

Where $k=0$ neither the bent coordinate frame nor its scale varies. In these regions $p=0$ also (except that at $t=0$ it can be nonzero in its waist, where the following waist formula equally applies). The original ambient Hessian is diagonal with norm at most one. Where $k$ can vary, $M=0$ throughout. In the orthonormal frame the waist Hessian has $xx,EE$ entries $G'',J''$, all $x$ cross entries zero, and
$$
 (\nabla^2\Psi_t)_{EU}=p'k/A_Y^2,\qquad
 (\nabla^2\Psi_t)_{UU}
 =p''/A_Y^2+p'(1.51+Y)k'/A_Y^3-(k/A_Y)J'.                                \tag{4}
$$
The term with $k'$ vanishes identically: the whole support of $p'$ is inside the constant-rate interval, including its ends. Formula (3) gives absolute values of the mixed and $UU$ entries less than $.068$ and $.946$, respectively, using $.1335$ and $.15$ as the derivative bounds in (1). The norm of this symmetric block is bounded by the largest eigenvalue of the entrywise majorant with diagonal $(1,.946)$ and off-diagonal $.068$, namely
$$
 .973+\sqrt{.027^2+.068^2}<1.047<1.05 .
$$
This is a mixed-direction bound; neither a single meridian nor a principal-coordinate-only test gives (4).

At the actual level $|\nabla\Psi_t|\ge.995$. On the waist the horizontal lower bound $1.31$ suffices. On the two end bodies the R1172 estimate is unchanged: for $s=(|z|-C)_+\le1$ the square of the gradient is at least $1.96-3e^2$; otherwise $M'(s)\ge.995$. On an interval in which $k$ is nonzero and $p=0$, the horizontal bound for $G+J=.98$ again suffices. Taylor's formula on the entire world segment and the equality of its two endpoint levels therefore imply, for either choice of the ordered marks $P,Q$ with $|Q-P|\le1.90$,
$$
 2|(Q-P)\cdot N(P)|\ \le\ (1.05/.995)\,|Q-P|^2.                            \tag{5}
$$
If $|Q-P|>1.90$ the same contact test at radius $.945$ follows directly from Cauchy–Schwarz. Since $.945<.995/1.05$, (5) gives strict two-sided open-ball separation, a uniform local principal-curvature bound, and a nonsingular signed normal product through $.945$. Explicitly $P+\ell N(P)$ has $P$ as its unique closest point for $|\ell|\le.945$ by expanding the squared distance to any other $Q$. Compactness makes this a regular embedded signed product. Nothing in this calculation assumes that the waist itself is close in $C^2$ to a convex level, or that its oscillation is reduced with the metric tolerance.
## 3. Both true cap maps, the macroscopic return and the global scope

Now use $\lambda=1+\eta t^2$ for a sufficiently small positive $\eta$ fixed independently of the profile (1). Keep the two full real graph caps $G+J\le.475$, $\sigma z\ge3.91$, with the same actual cut circles of slope squared in $[.9498,.95]$. In the material coordinates of (1), take
$$
 \begin{split}
 x_\lambda'&=\sqrt{1+(1-\lambda^2)G'^2},\qquad
 y_\lambda'=\sqrt{1+(1-\lambda^{-2})J'^2},\qquad
 x_\lambda(0)=y_\lambda(0)=0,\\
 C_\lambda&=-(2Q((z+1)/2)-1)\big[(\lambda-1)G+(\lambda^{-1}-1)J\big],\\
 F_t&=x_\lambda(X)e_x+\Gamma(z)+y_\lambda(Y)E(z)+C_\lambda U(z).
 \end{split}                                                                 \tag{6}
$$
The initial map is the marked inclusion of (1). This is one $C^2$ field on the complete sphere and all $t$, including the joins of the three finite waist lobes. In either rigid end coordinate frame the two caps are $(x_\lambda,y_\lambda,\sigma(4.385-\lambda G-\lambda^{-1}J))$. Hence all three cap coefficients are exactly $(1+G'^2,G'J',1+J'^2)$, with full two-jets at their edges. At their two axial opposite pairs the heights differ by $.475(\lambda-\lambda^{-1})$, so neither whole marked rim is planar at a positive phase. The lower cap keeps its true central rectangle $|X|<1$, $|Y|<.03$ pointwise fixed; the full grip has diameter greater than two.

The signed product of (6) converges uniformly in $C^1$ on $S\times[-.94,.94]$, uniformly over all phases, to the signed product established in (5) when $\eta$ goes to zero. The compact local and distant pair argument in R1172 Section 6 gives all-phase reach at least $.94>.1D_0$ for (6). This argument only changes the free cap parameter. The full fixed $.12015$ waist is present on both sides of the stability argument.

At $t=1$, use $v_*=-E(+\infty)$ in the vertical plane. The initial upper flat point at $Y=-.08$ has support coordinate $4.385\sin\Theta+.08\cos\Theta$. The upper bound for the entire terminal carrier remains $-2.88\sin\Theta+5.76\sin(\Theta/2)-1.51(1-\cos\Theta)+1.49$. This follows by integrating $\Gamma'\cdot v_*=(1-1.51k)\sin(\Theta-\phi)$, using $\phi(-z)=\Theta-\phi(z)$ and the uniform horizontal bound. The difference exceeds $2.08$, so (6) has a terminal held distance greater than $2.05$ after decreasing $\eta$. At $\eta=0$ the enclosed volume strictly decreases because the spatial Jacobian of $B_t$ is $A_Y\le1$ with strict inequality on an open subset of the body. The bounded solid defined by (1) is preserved as the material solid in this argument. Positive terminal Hausdorff distance modulo the full Euclidean group persists under sufficiently small $\eta$ by the same compactness over orthogonal matrices and bounded translations as in R1172. Finally every cross-cap chord at a positive phase is shorter than its original Euclidean chord by more than $.004t^2$. This follows by applying (5) of R1172 for the ambient carrier (the contraction is estimated there in its Section 5, equation (9)) to the straight segment between these *unchanged cap endpoints*: $A_Y\le1$, $1-A_Y^2\ge.02k$, $|\Delta z|\ge7.82$, $|\Delta P|<9.17$. The two $\lambda$ perturbations together cost less than $.003t^2$. Thus all actual original surface paths, including every crossed-label intercap path, satisfy the required chord inequality at once.

The comparison still has a material station of order-one error. At the positive $Y$ extreme and $z=0$, (1) has $Y>.08+\sqrt{1.96-2(.12015)}>1.39$ and $p'(0)=0$. Its vertical coordinate vector initially has unit length. In the carrier at the terminal phase its stored square is $[1-(1.51+Y).83/5.70]^2<.34$. Choosing $\eta$ small leaves relative metric error larger than $.60$ on this true mark. The finite negative curvature reserve in (2) and the complete field bounds do not pay this missing strain.

## 4. Actual full-height isometric bands for this finite input

The two material strips $|X|<1.04$ with $Y=\nu f(z)$, $\nu=\pm1$, and $|z|\le H=3.94$, now have
$$
 f(z)=.08+L^{-1}\big(.98-p(z)-M((|z|-2.90)_+)\big),\qquad
 v(z)=\sqrt{1+f'^2},\qquad g=dX^2+v^2dz^2 .
$$
The angle and position shooting below is stated explicitly because using the R1174 choice of core clock alone can lose its zero-phase branch when the finite neck changes $f'$. In the core $f_c-.10<f\le f_c<1.49$ and $|f'|<.103$, by $(J')^2\ge 2(.98-.12015)-e^2$ and $|p'|\le.1335$. On the lower half the total downward variation of $f$ is at most $(.12015+.009)/1.31<.099$, since only one outer lobe and the increasing half of the central lobe contribute. The upper and lower cap traces and their prescribed spatial frames are those of (6).

Use $c=\Theta/2$, $d(z)=\phi(z)-c$ and the angle $b=d+\arctan(\nu f')+j[\arctan(\lambda y_\lambda'(f)\nu f')-\arctan(\nu f')]$, with $j$ the even step from zero at $|z|=3.62$ to one at $3.82$. The original exact cap velocities on both overlaps are $v(\cos b\,U_c+\sin b\,E_c)$. Let $D_\nu$ denote the actual endpoint separation in $U_c$ between the lower and upper cap positions at $z=\pm H$ with the same $X,\nu$. Their separation in $E_c$ is zero by reflection. Set $\Delta_\nu=\int v\cos b\,dz-D_\nu$. For $\eta=0$ the exact identity for this new $f$ is still
$$
 \Delta_\nu=\int (1.51+\nu f)k\cos d\,dz .
$$
Changing $\eta$ costs at most $C\eta t^2$ by differentiation of the actual $b$ and the two endpoint vectors in $\lambda$. Hence there are fixed positive lower bounds for $\Delta_\nu/t^2$, and $\Delta_\nu<2.50t^2$, with $\Delta_+(1)>2.19$, for sufficiently small $\eta$. In particular the two different prescribed end poses have not been replaced by symmetric but unmarked auxiliary points.

On the lower half set $q=Q((z+2.70)/.05)Q((-.90-z)/.05)$ and add the separate shoulder clock
$$
 q_e=Q((z+3.86)/.07)\,Q((-2.94-z)/.08).
$$
It equals one on $[-3.79,-3.02]$. The two supports are disjoint. Use $B_1=1.52$ and
$$
 b_h=b+h(q+q_e)(\nu B_1-b),\qquad 0\le h\le1 ,
$$
and take its odd continuation. Define $P_\nu(h)=\int v(\cos b-\cos b_h)\,dz$ over both reflected halves. All angles stay strictly in $(-\pi/2,\pi/2)$: off the supports use $|b|<1.25$ for small $\eta$ and on them take convex combinations with $\nu B_1$. Hence $P_\nu$ is strictly convex. At $h=1$ on the core plateau $|b|<.519$ and the cosine loss exceeds $.81$. The total core plateau length is $3.40$. Its four ramp subintervals have total length $.20$ and pointwise loss bounded below by $-.14v$ since $|b|<.519$ and $v<1.006$. On the separate shoulder support the loss is nonnegative at $h=1$ on its plateau. A lower bound on the ramps valid for either sign is obtained without assuming a constant sign of $b$: the minimum of $\cos b-\cos b_h$ over the interpolation is at least $-(1-\cos b)$. There $|b|\le .415+\arctan(1.07)+O(\eta)<1.25$ and $v<1.47$. The two half-shoulder ramps together have length $.30$. A sharper bound is immediate for the negative side: $b<0$ there for $\nu=-1$ at small $\eta$, so the rotation to $-B_1$ only decreases the cosine. For the positive side the only adverse case is $b<0$, and then $|b|\le .415+O(\eta)$ since $f'\ge0$. Its loss is at worst $-.09v$. It follows for both signs that $P_\nu(1)>3.40(.81)-.20(1.006)(.14)-.30(1.47)(.09)>2.68$. There is exactly one $0<h<1$ with $P_\nu(h)=\Delta_\nu$ at each $t>0$, and the derivative in $h$ is positive at the root.

At $t=0$ the spatial change begins at $h=0$. Indeed, writing $j_h=q+q_e$ temporarily, the derivative at zero in $h$, divided by two for reflection, is
$$
 \int j_h f'(B_1-\arctan f')\,dz .
$$
The negative contribution from the core is less than $.099(1.52+.103)<.161$. The shoulder plateau alone gives more than $.29(1.52-\arctan(1.07))>.203$. Here $f(-3.02)-f(-3.79)>.29$ follows from $M(.12)\le.12^2/2$, $M(.89)\ge(.89-.01)^2/2$ and $\sqrt{2l}\le L^{-1}(l)\le e+\sqrt{2l}$. Thus the derivative is strictly positive for both signs, without using an infinitesimal waist. The scalar implicit equation at zero now gives smooth $h(\tau)=O(\tau)$ for $\tau=t^2$. On every later phase its positive derivative gives the same smooth branch. The returned positions come from
$$
 C_\nu(z)=F_t(0,\nu f(H),-H)+
       \int_{-H}^z v(\cos b_h\,U_c+\sin b_h\,E_c)\,dz,\qquad
 F_{\rm strip}(X,z)=Xe_x+C_\nu(z).
$$
In this formula $F_t(0,\nu f(H),-H)$ denotes the marked point of (6) in its vertical plane. Both end positions, their full returned tangents and their accelerations agree with the same two cap maps throughout $3.91\le|z|\le H$. The cosine moment is exactly $D_\nu$; the sine integral vanishes by reflection. On the two resulting surfaces the three entries equal $1,0,v^2$ throughout. No periodic angle is identified with an independent shooting variable.

To obtain a single marked closed field, interpolate with (6) using a $C^2$ weight in $X$ equal to one for $|X|\le.90$ and zero for $|X|\ge1.02$. The full cap graphs are kept. For each fixed edited $X$ both sides are regular graphs over $Z_c$ along $U_c$, since $\cos b_h>0$ and the raw axial derivative is at least $.56\cos(.415)-1.07\sin(.415)-O(\eta)>.07$. The $\pm$ starting transverse coordinates have difference $2y_\lambda(f(H))\cos c>1.85$. On the lower half the positive-side correction only increases the transverse derivative, and the negative-side correction only decreases it. The reference angle contributes $\sin d+\nu f'\cos d$ there; the raw field has $A_Y\sin d+\nu f'\cos d$ up to $O(\eta)$ in this formula. The maximum possible drop on the positive side is at most $H\sin(.415)+.099+O(\eta)<1.70$, and the negative side rises by at most $.099+O(\eta)<.105$. Thus the two entire sides have disjoint $E_c$ ranges, including in the interpolating zone and both reflected halves. The fixed cap remainder below $-H$ has world vertical at most its starting seam. The lower-half negative side stays strictly above it: its lower-frame angle is $c+b_h$, bounded strictly between $-\pi/2$ and $\pi/2$ since the correction target for this sign is $-1.52$, the original lower-frame angle is $\phi-\arctan f'+O(\eta)$ and where $\phi$ is appreciable one has $|f'|<.103$. The raw vertical derivative is also positive (on $|z|\le2.88$ use $A_Y\cos\phi-|f'|\sin\phi>0$; beyond this on the lower half use $\phi=0$). The positive side starts at the largest lower-cap $Z_c$ because both its lower-frame height and its $Y$ in the lower frame are maximal at that endpoint on the remaining lower cap. It thereafter increases strictly in $Z_c$. The upper halves cannot reach the lower cap since the positive endpoint is below the reflection plane and the whole lower cap lies at or below its $Z_c$. Reflect for the upper cap. As in R1174 the unmodified material points with $|X|\ge1.04$ cannot enter the edited $x$ band (here the marked $X$ of (1) is already the unperturbed physical $X$). This proves global embeddedness and strong $C^2$ continuity for the spliced family, including at zero.

There is again a measured geometric price. At $t=1$ the terminal positive root has
$$
 h_+>\frac{2.19}{2[1.80(1.006)(2.05)+.92(1.47)(1.95)]}>.17 .
$$
In this estimate the two support lengths on a half are $1.80$ and $.92$. On the core $|B_1-b|<2.05$, and on the positive shoulder $b\ge-.415-O(\eta)$ so $|B_1-b|<1.95$. At $z=-2.675$, $q'=37.5$ and $d<-.38$, $|\arctan f'|<.103$. The spatial angle derivative on the actual positive strip is
$$
 (1-hq)b'+h q'(B_1-b).
$$
Here $|b'|<.28$ since $|f''|\le .15/1.31+.1335^2/1.31^3<.124$ on the core, from differentiating $J(f)=.98-p$. With $v<1.006$ the magnitude of the true arclength derivative is greater than $10$. This is a principal curvature of the plane-section cylinder $Xe_x+C_+(z)$. Thus this replacement also fails tenth-diameter thickness (the original axial diameter alone is $8.77$). All cross-cap material path bounds still hold because both caps and the initial metric are unchanged. The thick family (6) and these exact sides do not pay the remaining curved angular sectors, the other pair of straight sectors, or the three pointwise Gram equations with a single full-shell reach bound. In particular (2) removes a scalar shortage without solving the full periodic boundary problem.

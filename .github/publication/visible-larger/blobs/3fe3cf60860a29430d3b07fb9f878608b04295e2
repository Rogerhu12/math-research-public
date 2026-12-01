# R1294. A finite contraction of the positive developable annulus with its full signed normal product

**Proved for the positive window of R1291.** Keep the whole initial metric and all material coordinates from R1291. On the closed longitudinal annulus centered at $v_*=5\pi/4$ there is a continuous family in spatial $C^2$ starting at its actual initial world position. Every member realizes all three metric coefficients exactly. The distance between the two original midline labels $q=0,\pi$ decreases from more than $2.55$ to less than $2.015$ between the first and last members. Every member has a regular injective signed surface normal product through the entire interval $[-.317,.317]$. Both actual rims extend, for a common positive material width, into the neighboring positive-curvature regions with the same fixed metric. The annulus and these extensions are periodic in world space, with all material position two-jets matched. The extended union has an injective signed normal product through $[-.316,.316]$.

This contracts an entire prescribed pair on the positive window by more than $.535$. To see the relevance of the chosen pair, at the R1291 terminal outer label $v=\pi$ the two desired world positions are $1.46$ apart. Their longitudinally corresponding window midpoints lie a material distance at most $\sigma\pi/4$ away, by two transverse meridians. Any exact solution with those marks must have window midpoint distance less than $2.089$. The present finite branch goes through that distance with positive curvature available on both sides. It gives neither the transverse return to the other annulus nor the four marked world positions on a completed torus.

## Metric and the longitudinal weight

Use $\epsilon=.005$, $\rho=.4$, window half-width $d=1/2048$ and the actual noncircular section $y$, scale $\sigma$, angle $\delta_0$ of R1291 (Git c8cc42a155ca09ba8753370f8bbdc638c1c2af7d). Its construction gives $|\sigma-.4|<.000003$, $|\delta_0|<.000006$, $|y(v)-.4e^{iv}|<.00000459$. In the window $x=v-v_*\in[-d,d]$ put $y_*=y(v_*)$, $t_*=i e^{i(v_*+\delta_0)}$ and identify the section plane with $\mathbb R^2$. Write $t_1,t_2$ for the components of $t_*$; $|t_1-1/\sqrt2|,|t_2+1/\sqrt2|<.000006$, and $|y_{*,i}+.4/\sqrt2|<.00000459$.

The initial center is $(\cos q,\sin q,.005\sin10q)$, $q$ modulo $2\pi$. Put $h=.05\cos10q$, $W=(1+h^2)^{1/2}$, $ds=W\,dq$, and use its periodic Bishop frame $O$ of R1291 with angle $P=(1/10)\arcsin(.05\sin10q/\sqrt{1+.05^2})$. Write $\gamma_i$ for the two initial curvature components. Direct differentiation gives
$$
 \gamma_1=\cos P/W^2-h_q\sin P/W^3,\qquad
 \gamma_2=\sin P/W^2+h_q\cos P/W^3 .
$$
We use $.994<\gamma_1<1.003,\ |\gamma_2|<.506,\ |P|<.0051$. Put
$$
 A=1-\gamma\cdot y_*,\quad w=\gamma\cdot t_*,
 \quad dl=w\,ds,\quad f(l)=A/w,\quad
 \mathcal L=\oint dl,\quad R=\mathcal L/(2\pi),\quad \bar f=\mathcal L^{-1}\oint A\,ds .
$$
Here $.344<w<1.068$, $A>1.137$ and $f>1.064$. In these coordinates the fixed metric is
$$
              G=(f-\sigma x)^2dl^2+\sigma^2dx^2.                    \tag{1}
$$
For any unit-speed spherical curve $n(l)$ of period $\mathcal L$ define
$$
          \Gamma_l=-f n_l,\qquad F(l,x)=\Gamma(l)+\sigma x n(l).    \tag{2}
$$
The initial spherical curve is $n_0=Ot_*$. Since $(Ot_*)_s=-wT$, with $T$ the unit tangent of the space center, one has $n_{0,l}=-T$. Fix the integration constant in (2) at the initial world position at one material station, and keep this anchoring prescription continuously. All three coefficients (1) follow from $|n|=|n_l|=1$ and $n\cdot n_l=0$.

The weights are even about $q_*=\pi/20$ and have period $\mathcal L/10$ in $l$. Their other reflection stations are $l(q_*)+k\mathcal L/20$, $k\in\mathbb Z$. Require the horizontal parts of $n$ to reverse after a half period, and $z=n\cdot e_z$ to have period $\mathcal L/2$ and be even about any one of those stations. Then $\oint f n_l=0$: the horizontal integrals cancel between the halves and the vertical one vanishes by reflection. In fact $\int_I f z_l=0$ on any full half period $I$. Consequently (2) has the prescribed position period, and periodic $n$ and its derivatives give the actual frame and material two-jet period. This uses three world moments. Intrinsic periodicity alone would allow a nonzero translation.

We give bounds retaining the rapidly oscillating part of $f$. Integration by parts, using $P_q=h/W$, gives
$$
 \gamma_1 ds=\cos P(1+h\arctan h)\,dq/W-d(\arctan h\sin P),\qquad
 \gamma_2 ds=\sin P(1+h\arctan h)\,dq/W+d(\arctan h\cos P).          \tag{3}
$$
The second integral vanishes on the circle. The first divided by $2\pi$ belongs to $(.99998,1.000625]$: $(1+h\arctan h)/W\in[1,W]$, $\cos P>.99998$, and $\operatorname{avg}W\le1+\operatorname{avg}h^2/2=1.000625$. The lower elementary inequality follows for $h\ge0$ by differentiating $1+h\arctan h-\sqrt{1+h^2}$, or by $\arctan h\ge h/(1+h^2)$ on the present interval. Thus $.7069<R<.7077$, $1.80<\bar f<1.83$. For the latter use
$$
 \bar f=\frac{\oint ds-y_{*,1}\oint\gamma_1ds}{t_1\oint\gamma_1ds}.
$$
Write $d_i=y_{*,i}+\bar f t_i$. Then $d_1=\oint ds/\oint\gamma_1ds$, $|1-d_1\gamma_1|<.0095$, and $|d_2|<1.59$.

There are periodic primitives
$$
              H_l=f-\bar f,\quad J_l=H,\quad
                  \|H\|_\infty<.086,\qquad \|J\|_\infty<.0096.      \tag{4}
$$
Choose $H=0$ at $q_*$; $H$ is odd there and has period $\mathcal L/10$. Integrate $(f-\bar f)dl=(1-d_1\gamma_1)ds-d_2\gamma_2 ds$ from a congruent station within $\pi/10$ in $q$. In (3) its exact derivative has zero initial value since $h(q_*)=0$. The total is bounded by $.0095(1.002)\pi/10+1.59[.05+.0051(1.002)\pi/10]<.086$. Center the range of a primitive of $H$; its oscillation is at most $\|H\|_\infty\mathcal L/20$, by zero mean and use of the shorter of two arcs. This proves (4).

## From the true bank to a latitude

For a prescribed vertical coordinate $z(l)$ with $1-z^2-z_l^2>0$ construct the sphere curve with positive longitude derivative by
$$
 n=(\sqrt{1-z^2}\cos\lambda,\sqrt{1-z^2}\sin\lambda,z),\qquad
 \lambda_l=\sqrt{1-z^2-z_l^2}/(1-z^2).
$$
It has speed one. With $b=n\times n_l$, $k=\langle n_{ll},b\rangle$, the exact identities are
$$
        b_z=\sqrt{1-z^2-z_l^2},\qquad k=(z_{ll}+z)/b_z .              \tag{5}
$$
The initial $z_0=(-t_1\sin P+t_2\cos P)/W$ differs from $-1/\sqrt2$ by less than $.005$, and $z_{0,l}=-h/W$ has absolute value at most $.05$. Its positive-longitude sign follows directly from $(n_0)_l=-T$ at $q=0$, and cannot change since $1-z_0^2-z_{0,l}^2>0$. Its longitude turns once: the horizontal component has negative radial projection at every $q$ by the expression for $Ot_*$ in the initial frame.

For $0\le u\le1$ set $z=-C+(1-u)(z_0+1/\sqrt2)$ and solve for $C$ so that the integral of $\lambda_l$ over the whole period is $2\pi$. At $C=.69$ the integrand is at most $1/\sqrt{1-.695^2}<1/R$. At $C=.725$ it is at least $\sqrt{1-.720^2-.05^2}/(1-.720^2)>1/R$. It increases strictly in $C$ since $1-z^2>2z_l^2$ and $z<0$. Thus $C$ exists, is unique, and is smooth; $C(0)=1/\sqrt2$. The chosen phase of the longitude recovers $n_0$ exactly. The derivative of the longitude has period $\mathcal L/10$, so all three world moments still vanish. The endpoint is the latitude of horizontal radius $R$.

The curvature in (5) is strictly negative along this entire connection. Indeed $z_{0,ll}=-h_q/(W^4w)$ has absolute value below $.5/.344$. When $h_q<0$ the expression for $w$ above gives
$$
 w=(t_1\cos P+t_2\sin P)/W^2+
                 (-t_1\sin P+t_2\cos P)h_q/W^3>.699+.699|h_q|.
$$
For the other sign $z_{0,ll}\le0$. Hence $z_{0,ll}<.48$ whenever it is positive, while every $z<-.685$. Also $|z|\le.730$ and (5) gives $|k|<3.23$. This bound will control the complete normal product during the connection from the actual initial field.

## A family of strictly convex spherical curves with fixed perimeter

Let $c$ decrease from $\arcsin R$ to $.35$. On the unit sphere take two equal disks of geodesic radius $c$, with centers $p_\pm=(0,\pm\sin D,-\cos D)$. Take their spherical convex hull inside the southern hemisphere. In this paragraph $0\le D<\pi/2-c$. Its unsmoothed boundary has two common tangent great-circle arcs and the two exposed portions of the disk circles. To compute it, the two outward normals to the supporting great circles are
$$
 m_\pm=(\pm\sqrt{1-j^2},0,j),\qquad j=\sin c/\cos D.
$$
They satisfy $p_\pm\cdot m=-\sin c$. In each supporting plane the contact points are $(p_\pm+\sin c\,m)/\cos c$. The point midway between these contacts has horizontal radius $j$, and the two contacts have spherical distance $\lambda_*=\arcsin(\sin D/\cos c)$ from the midpoint. At the positive center, the unit radial contact vectors have component $\tan c\tan D$ toward increasing $D$. Hence the exposed arc there subtends $2\arccos(\tan c\tan D)$ at the disk center. These four arcs bound the desired hull: the two tangent planes support both spherical disks, and the gnomonic projection to the tangent plane at the south pole maps the common great-circle segments to straight supporting segments. Equivalently, use the ordinary planar convex hull of the two projected disks.

The perimeter is
$$
 L(c,D)=4[\lambda_*+\sin c\,\arccos(\tan c\tan D)]
       =2\pi\sin c+4\int_0^D\sqrt{1-\sin^2c/\cos^2y}\,dy .           \tag{6}
$$
The second expression follows by direct differentiation in $D$. At the upper endpoint the perimeter tends to $2\pi$. Thus $L=\mathcal L$ determines $D(c)$ uniquely and continuously, starting with $D=0$. The whole parameter set is compactly inside $D+c<\pi/2$. At $c=.35$ one has $.56<D<.66$: the lower bound follows from $L\le2\pi\sin c+4D$; for the upper one use $\sin(.35)\in(.342,.343)$, $\cos(.66)>.789$ in the integral (6), giving $L(.35,.66)>4.51>\mathcal L$. Thus at the terminal short-axis midpoint $j<.435$, while $\lambda_*>.56$.

All the following smoothing is part of a single family with this same frozen metric. Let $\theta$ be plane longitude, and write the gnomonic reciprocal radius as $g(\theta)>0$, so
$$
                n(\theta)=(\cos\theta,\sin\theta,-g)/\sqrt{1+g^2}.
$$
Each $g$ is $C^{1,1}$, piecewise analytic. The parameters in (6) yield uniform upper and positive lower bounds on $g$ and $\lvert n_\theta\rvert$, uniform piecewise second-derivative bounds and a compact family in $C^1$ (at $D=0$ the two straight segments shrink to points and the disk circle remains). For clarity these bounds also follow from the common closed subhemisphere, a fixed positive disk around the origin in the convex gnomonic projections, and the explicit great and small circles above. The projection of that positive disk exists uniformly: the midpoint is strictly interior for every $c$ by the tangent and cap formulas, including $D=0$, and compactness makes the inradius positive. The projected curves meet the radial directions transversely by a uniform angle. For the positive-longitude orientation,
$$
 |n_\theta|=\frac{\sqrt{1+g^2+g_\theta^2}}{1+g^2},\qquad
 -k=(g+g_{\theta\theta})\left(\frac{1+g^2}{1+g^2+g_\theta^2}\right)^{3/2}. \tag{7}
$$
The first equality comes from the squared cross product of the unnormalized vector and its derivative, the second from their determinant with the second derivative. The unsmoothed $(g+g_{\theta\theta})$ is a bounded nonnegative density. There are no point masses because the arcs join with their unit tangents. On the disk arcs $-k=\cot c$ and on the great-circle arcs $k=0$.

Convolve the periodic $g$ with a common strictly positive analytic heat kernel on the circle, of time $\delta>0$. The resulting $g_\delta+(g_\delta)_{\theta\theta}$ is strictly positive everywhere, because at each parameter the original circle has disk arcs of positive length. The reflection and half-turn symmetries are unchanged. The convergence in $C^1$ is uniform over $c$. In (7) the multiplicative factor is a positive function with a common modulus of continuity. Split the convolution into a small near arc and its complement. On the near arc compare the values of this factor before and after translation using that modulus; on the complement the kernel mass tends to zero and the original density is uniformly bounded. Consequently the supremum of $-k$ after smoothing is at most $\cot(.35)+o(1)$, uniformly along the family. This argument controls true curvature even at the old junctions.

Restore the exact perimeter by replacing $g_\delta$ by $\mu g_\delta$ for a positive scalar near one. Here are details of the scalar inverse. Moving $\mu$ moves every point along its longitude toward the south pole. The signed inward conormal component of $\partial_\mu n$ has one sign and magnitude bounded below on this compact family: with the orientation just used its absolute value is $g_\delta/[\sqrt{1+\mu^2g_\delta^2}\sqrt{1+\mu^2(g_\delta^2+g_{\delta,\theta}^2)}]$. The perimeter derivative is its negative integral against the nonnegative geodesic curvature measure. This measure has total mass bounded below for the unsmoothed family, since the sum on the actual disk arcs is $4\cos c\,\arccos(\tan c\tan D)>0$ on the parameter compactum. For $\delta$ small and $\mu$ near one the lower bound persists: equation (7) times the length element expresses the mass as a uniformly positive continuous weight times $\mu(g_\delta+(g_\delta)_{\theta\theta})\,d\theta$; convolution preserves its unweighted integral. Thus the scalar perimeter derivative is strictly negative with magnitude bounded below independent of $c$. The lengths at $\mu=1$ converge uniformly to $\mathcal L$ by $C^1$ convergence. The unique nearby choice $\mu=\mu(c,\delta)$ enforces length $\mathcal L$ and tends uniformly to one. At $D=0$ the constant $g$ was unchanged and $\mu=1$. For one sufficiently small fixed $\delta$, the entire family has $-2.8<k<0$. The positive function $-k$ on the compact product of the $c$ interval and the entire longitude circle has a positive minimum. This minimum may be small. Continuity follows from convolution at fixed $\delta$, continuity of $g$ in $C^1$ and the scalar inverse above.

Use the true spherical arclength on each oval. The smoothed longitude is strictly increasing and $z<0$. Place the short-axis midpoint at the reflection station $l_*=l(q_*)+k\mathcal L/20$ nearest to $l(0)$. Then $|l(0)-l_*|\le\mathcal L/40<.112$. The vertical coordinate is even about this station and has period $\mathcal L/2$. The horizontal components reverse after the half period. The circle at the beginning allows a constant world rotation about the vertical axis to match the longitude at the end of the preceding latitude construction, without changing the station chosen here. Both stages of the joined family have true position period by (2). Smoothness in the material variables and continuity in their $C^2$ norm hold through the join. Fixed positive heat time produces uniform analyticity in the material longitude along the entire second stage. Inversion of the arclength coordinate preserves a common, possibly smaller, complex strip, by the positive minimum of the real speed and compactness. The first stage has a common analytic strip as well, by the displayed height formula and strictly positive radicands.

## The two material stations

First use the unsmoothed last oval, for which the weighted integral in (2) is well-defined in $C^1$. At $l(0)$ its horizontal radius satisfies $r_h<.450$. In fact this station is on the great-circle arc, where its squared radius is $j^2\cos^2(l-l_*)+\sin^2(l-l_*)\le .435^2+.112^2$. By the half-turn, the unweighted chord of $n$ joining $q=0$ to $q=\pi$ has length $2r_h$. For this actual half period $I$, twice integrating (4) by parts yields
$$
 \left|\int_I(f-\bar f)n_l\,dl\right|
 \le 2\|H\|_\infty+
 \|J\|_\infty\left(|n_{ll}(\partial_-I)|+|n_{ll}(\partial_+I)|
                                    +\operatorname{Var}_I n_{ll}\right). \tag{8}
$$
The integration by parts includes the jumps in the original $n_{ll}$. At both stations $|n_{ll}|=1$ because the arc is a great circle. On its smooth pieces
$$
 n_{ll}=-n+k b,\quad b_l=-k n_l,\quad
              (n_{ll})_l=-(1+k^2)n_l+k_l b.
$$
The half period includes exactly one exposed disk arc in total, of length at most $\pi\sin(.35)$, and two curvature jumps totaling $2\cot(.35)$. Hence the quantity in large parentheses in (8) is at most
$$
       2+\mathcal L/2+\pi\sin(.35)\cot^2(.35)+2\cot(.35)<17.9 .
$$
Equations (4) and (8) give an error below $.345$. The true weighted distance of these two labels is at most $2\bar f r_h+.345<1.992$. The strict inequality uses $\sqrt{.435^2+.112^2}<.4492$ if the last decimal is retained. After the single smoothing/scalar restoration and true arclength parametrization, the field $n$ converges in $C^1$ to the reference end oval. In particular the weighted integral in (2) converges to this actual integral, at the very same two labels. We can and do choose the fixed positive $\delta$ above small enough that the resulting distance is less than $2.015$.

For the starting value, at $q=0,\pi$ the true initial inward frame column is $-e_r$ and the other column has no radial component; the positions project on that diameter to $\pm(1-y_{*,1})$. Since $|y_{*,1}+.4/\sqrt2|<.00000459$, their distance is greater than $2.55$. No upper bound along the path is substituted for a lower bound on this initial separation. These labels are on the moving positive window; the four required labels on the remainder of the eventual torus are separate gluing conditions.

## Global injectivity of the signed normal map

The following argument covers every member of the family, including the path out of the ten-wave initial surface. The spherical curve has one positive longitude turn, $z<0$, $b_z>0$ and $k<0$. Here $b_z=(n\times n_l)\cdot e_z$, which is positive for the star-shaped projected ovals as well as in (5). The true signed normal map of (2), for $|x|\le d$ and $|u|\le.317$, is
$$
       \Phi(l,x,u)=\Gamma(l)+\sigma x n(l)+u b(l),\qquad
       \Phi_l=-(f-\sigma x+u k)n_l .                                 \tag{9}
$$
The scalar in parentheses is positive, uniformly, since $f>1.064$, $\sigma d<.00020$ and $|k|<3.23$. The differentials $\Phi_l,\Phi_x,\Phi_u$ are independent everywhere. We prove that distinct feet, signs and radii cannot meet.

Use the subscript $h$ for horizontal projection and $J_h$ for its positive right-angle rotation. The curve $n_h$ is star-shaped in positive longitude. Its tangent turns once: in polar coordinates, $n_{l,h}=e^{i\lambda}[(|n_h|)_l+i |n_h|\lambda_l]$, and the bracket stays in the upper half-plane for the entire cycle. Moreover its tangent argument has derivative
$$
            \frac{(n_l\times n_{ll})_z}{|n_{l,h}|^2}
                 =\frac{b_z+kz}{|n_{l,h}|^2}>0 .
$$
For each fixed $(x,u)$, (9) therefore has a regular horizontal projected curve turning positively **exactly once**, with the same directed tangent angle at each $l$, independent of both parameters. It is a simple strictly convex closed curve: for any normal direction the scalar product with the curve increases and decreases on the two complementary arcs determined by the tangent direction, and its unique maximum is the supporting point. This yields the entire boundary of the convex hull, parameterized without repetition. The outward projected unit normal of this curve at $l$ is $e=J_h n_{l,h}/|n_{l,h}|$.

Denote its enclosed compact planar domain by $K(x,u)$. At a fixed outward normal its support value has partial derivatives
$$
       \sigma n_h\cdot e=-\sigma b_z/|n_{l,h}|<0,\qquad
       b_h\cdot e=z/|n_{l,h}|<0 .                                   \tag{10}
$$
The second equality uses $(n_l\times b)_z=n_z$. Thus $K$ strictly decreases under inclusion in either variable separately. For fixed $u$ a horizontal point $Y$ can occur only in $K(-d,u)\setminus\operatorname{int}K(d,u)$. Conversely every point of that closed shell has a unique pair $(l,x)$ projecting to it: inclusion is strict and continuous in $x$, so a unique boundary passes through the point, and the boundary itself is embedded. At this fixed $Y$, the set of $u$ satisfying $Y\in K(-d,u)$ is a closed initial subinterval of $[-.317,.317]$, allowing the empty and full cases. The set satisfying $Y\notin\operatorname{int}K(d,u)$ is a closed terminal subinterval. Their intersection is an interval. In its interior the projected inverse is smooth, since the projected $(l,x)$ Jacobian has nonzero magnitude $(f-\sigma x+uk)\sigma b_z$. On that inverse the true height has derivative
$$
                   \left.\frac{d\Phi_z}{du}\right|_{Y}=1/b_z>0 .
$$
Indeed dot its full derivative with $b$: the $\Phi_l$ and $\Phi_x$ terms vanish, and $\Phi_u=b$. Continuity up to the endpoints follows by compactness and uniqueness; a one-point interval introduces no second preimage. The height therefore distinguishes all admissible signed offsets at this plane point. This gives injectivity of the entire signed normal product in (9). It covers all ordered pairs of window feet and all signs, without a local-to-global inference from principal curvatures.

## Positive-curvature continuations at both physical rims

Here the material variable $v$ is extended across the two true endpoints of the R1291 window, keeping the original frozen $G$. In center arclength $s$ on these neighboring material regions write
$$
 G=H(s,v)^2\,ds^2+\sigma^2dv^2,\qquad H=1-\gamma(s)\cdot y(v),
 \qquad \Delta=K H^2\sigma^2=-H H_{vv}.
$$
These coefficients are smooth in $v$ (the profile is flat at the endpoints), analytic in the periodic $s$ and continuous in $v$ with these analytic norms on a common strip. In the ruled region use the normal $b$ as in (9) and write $a=\mathrm{II}_{ss}$, $m=\mathrm{II}_{sv}$, $c_2=\mathrm{II}_{vv}$. At the two actual rims the full shape data are
$$
       a=-(f-\sigma x) w^2 k>0,\qquad m=c_2=0,\qquad x=\pm d.        \tag{11}
$$
The strict lower bound on $-k$ throughout the compact smoothed family, and the separate bounds (5) on the initial path, give a **uniform positive minimum** of $a$ at both rims. Shrinking the common $s$-strip once, $a$ remains separated from zero there. This is why the curvature sign was retained in designing the finite contraction.

For completeness the Cauchy system used here is
$$
 \begin{aligned}
 c_2&=(m^2+\Delta)/a,\\
 a_v&=m_s+(H_v/H)a-(H_s/H)m+(H H_v/\sigma^2)c_2,\\
 m_v&=(c_2)_s-(H_v/H)m .
 \end{aligned}                                                        \tag{12}
$$
It follows directly from Gauss and the two Codazzi equations for this metric. The smooth dependence on $v$ suffices; there is no assertion of analytic continuation in $v$ of the original flat profile. One may apply the analytic-in-the-tangential-coordinate Cauchy existence argument of R1239, or the two-rim strip estimate of R1292 (Git bce4d9b5ffde16ff1f14280b540f30598e6adf0b), to (12). More explicitly, use periodic analytic strip norms in $s$ with the product bound and $\|\partial_s u\|_{\zeta'}\le C(\zeta-\zeta')^{-1}\|u\|_\zeta$. On the ball about (11) separated from $a=0$ and $H=0$, the right side of (12) is uniformly Lipschitz from width $\zeta$ to $\zeta'<\zeta$ with constant $C/(\zeta-\zeta')$. Its value at the Cauchy data is uniformly bounded on a smaller starting strip. The shrinking-strip Cauchy theorem (equivalently the Picard majorant with $j$ equal subdivisions of the strip loss giving $j^j/j!\le e^j$ in its $j$th iterated integral) yields a common positive one-sided $v$ interval at each endpoint, uniqueness in a smaller strip, and continuous dependence on the analytic Cauchy data. All constants can be taken uniform because the parameter family on its original strip is compact, the lower bounds persist on one fixed smaller strip, and the two rims are finite in number. Spatial smoothness in $v$ then follows by (12). This argument does not estimate a width comparable to the remaining transverse interval.

Develop (12) with its original real position and orthonormal frame on the rim. Gauss and Codazzi give a flat Euclidean position/frame connection. Equivalently integrate its $v$ equation simultaneously from the actual full rim and use vanishing curvature to propagate the $s$ equation. All coefficients and all original rim data have their real $s$ period, so uniqueness gives periodic position and frame everywhere in the extensions. Gauss's position formula from the metric and (11) matches the three second position derivatives on both seams in the **same world coordinates**. One may take the width smaller than the positive sides displayed in R1291. There $K>0$ on each open extension. The undeformed member agrees with the actual initial surface by the same Cauchy uniqueness.

Lastly the normal product on the united annulus and these added shoulders remains regular and injective through $|u|\le.316$ after another common reduction of their widths. To see this, suppose arbitrarily small enlargements admitted a singular derivative or coincident images for phases tending to a limit. Compactness brings their parameters back into the original signed product. Nonsingularity and injectivity there have just been proved, so any colliding parameters must tend to the same parameters, including the sign and radius. At that point the spatial three-dimensional normal-coordinate map has invertible derivative; its derivative varies continuously on nearby phases and on the shoulder extension. Compose with the inverse derivative at the limit and work in one local coordinate box. The derivatives there differ from the identity by norm less than $1/2$ on the nearby phases, proving local injectivity by integrating the difference along the straight segment. At seams the two position two-jets match, so this is one $C^1$ normal-coordinate map. Compactness yields the claimed common width. This is a signed normal product result for a bordered embedded annulus. It imposes no unverified distance bound to an as-yet unconstructed part of a closed surface.

The two opposite full transverse regions between this positive window and the separate negative-side window still carry a nonlinear matching problem for their positions, frames and full metric. Neither the finite contraction nor its open positive shoulders finish that return. The actual Run165 source and its budgets are separate and unchanged.

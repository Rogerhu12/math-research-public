# Flat-face propagation and the cost of cutting the rulings on the inward arm

**Proved.** Raising or lowering the rectangular core by a height function alone cannot yield a convergent common metric for the inward turn, even with the high terminal and middle labels released. This includes the [localized raised input](R940-a-raised-input-preserving-all-hard-chords-with-a-strict-intrinsic-gain-on-the-diagnosed-diagonal.md), whose improvement on a particular diagonal is compatible with this obstruction.

Use the same initial straight length $3.44$ at the terminal end. Write $u$ for distance back from that end on either vertical wall, and measure height by $y$. At the last pose keep the two ordinary arclength registrations on **any positive open band about $y=0$** on the walls. Use the radii and lengths
$$
  b=1.01,\quad r=1.23,\quad R=3.25,\quad E=1.24,\quad L=2.20,
        \qquad \rho=.995
$$
where $\rho$ is a lower bound on the required rolling radius in the limit. The statement needs only the two poses. It also holds for approximate isometries with errors tending to zero, smoothings tending to the indicated input, and uniformly converging marked wall positions. It is an exclusion of convergence for such inputs. No explicit one-ppm error bound follows from the compactness step.

At **each** station $2.30\le u<3.44$ the following local initial data already give a contradiction.

1. Each straight vertical face has the flat metric $du^2+dy^2$ up to its upper edge $y=h(u)>0$, across a longitudinal neighborhood from the prescribed band to the edge.
2. The transverse roof at that station is the ordinary semicircle of radius $b$ on the edge of the variable-height core. Its interior and the two faces may be changed away from the data used below. Specifically, it suffices to keep the semicircle's intrinsic subarc distances and its two first-order attachments to the faces.

The contradiction does not require a flat interval in $h$, a bound on its slope, or the same area registration off the prescribed bands. At $u=3.35$, a replacement geodesic with the same attachments would have to have length above $3.777$ instead of $\pi b<3.174$. A separate cut-length condition below applies if the ruling ends before reaching the semicircle.

## The actual separation to be paid

At the last clock the longitudinal wall stations in question lie on two circular arcs. In the plane of the axis let $n_\theta=(\sin\theta,-\cos\theta)$ and $T_\theta=(\cos\theta,\sin\theta)$. In the frame centered on the circular part the two positions are
$$
 P_i=r n_{\theta_i},\qquad P_o=R n_{\theta_o},\qquad
 \theta_i=1.95-(u-E)/r,\quad\theta_o=1.95-(u-E)/R.
$$
The position derivatives in $u$ are $-T_{\theta_i},-T_{\theta_o}$. Thus, with $A=\theta_o-\theta_i$ and $w=(P_o-P_i)/d$,
$$
 \begin{aligned}
 d&=\sqrt{(R-r)^2+2rR(1-\cos A)},\\
 T_{\theta_i}\cdot w&=R\sin A/d,\qquad T_{\theta_o}\cdot w=r\sin A/d .
 \end{aligned}                                                        \tag{1}
$$
Here $A$ increases from zero to a value below $1.112$. In particular $d(2.30)>2.2803$ and $d(3.35)>2.8653$.

## Compactness in material coordinates and continuation on a face

We give the details since a statement for smooth exact flat immersions alone would miss limiting inputs. Initial surface neighborhoods can be identified by the converging first-order charts of the input, or by nearest projection for the smoothings of the thickened sheet. We only require convergence of the lengths of fixed local competitors and of the lower distance estimates on the indicated patches. For the raised input these follow from local graph convergence in $C^1$ on the piecewise smooth surface, including the tangent joins, and the strictly larger normal margins. The first pose can also just be the indicated limiting metric on these charts.

If the two poses have squared differential bounds $1\pm\epsilon$ relative to one metric, their intrinsic distances differ by factors between $\sqrt{(1-\epsilon)/(1+\epsilon)}$ and its reciprocal. Hence the placements in the second pose are equicontinuous on our compact material patches and, after alignment, have uniformly convergent subsequences. For points at a small limiting intrinsic distance $s<\pi\rho$, their limiting chord $D$ satisfies
$$
                   2\rho\sin(s/(2\rho))\le D\le s .                  \tag{2}
$$
In fact a shortest geodesic on a smooth closed surface with rolling radius $\rho'$ has ambient curvature at most $1/\rho'$. For length below $\pi\rho'$ the scalar products of its unit tangents at two parameters are bounded below by the cosine of their separation divided by $\rho'$. Double integration gives (2) on passing to the limit. It suffices that the lower limit of the rolling radii be at least $\rho$.

On each flat face the distances of nearby points are asymptotic in the sequence to their flat distances. The straight segment attains the initial lower bound, also given by the initial ambient chord. Let $F$ be the limiting target on this face. For small vectors $a$ in a compact subrectangle the parallelogram identity and (2) give
$$
 \begin{aligned}
 |F(z+a)+F(z-a)-2F(z)|^2
      &\le 4|a|^2-4\rho^2\sin^2(|a|/\rho)\\
      &\le 4|a|^4/(3\rho^2).
 \end{aligned}
$$
Thus $F$ is locally $W^{2,\infty}$ by distributional second differences in the coordinate and diagonal directions. Its $C^{1,1}$ representative is an isometric immersion by (2).

Apply the flat developability theorem of Mohammad Reza Pakzad, *On the Sobolev space of isometric immersions* (2004), as stated in Zhuomin Liu and Mohammad Reza Pakzad, [*Rigidity and regularity of co-dimension one Sobolev isometric immersions*](https://arxiv.org/pdf/1302.0075), Theorem 1.1 (2013 preprint, 2015 publication). On any open rectangle compactly inside the face, at a point without an affine neighborhood the differential is constant along a straight segment through the point reaching the rectangle boundary at both ends. In the prescribed band $F=P_j(u)+yW$, where $W$ is the height direction and $j=i,o$. Neither arc in (1) is straight. The only possible direction of the segment there is vertical. Choose arbitrarily narrow rectangles extending from the band up to any height below $h(u)$. It follows that
$$
                    F(u,y)=P_j(u)+yW
$$
all the way to the edge by continuity. The same argument propagates with a different cutoff height on each wall, up to the first interruption of the flat rectangle. If the entire initial transverse profile is flat intrinsically in a product rectangle, already a single such continuation would carry a vertical ruling across to the other wall.

## The moving semicircle and its endpoint tangents

A section on the upper edge of the initial straight sheet is a great semicircle of the sphere of radius $b$ centered at the edge point. Radial projection onto this sphere contracts lengths on the whole initial surface, since it is outside the open ball. Thus every subarc distance is its arclength, including for a nonzero edge slope. In particular, (2) applies to the image of each short subarc. This gives unit speed, $C^{1,1}$ regularity by the same second differences, and curvature at most $1/\rho$. For the last bound, writing $\tau$ for the unit tangent, at a differentiability point of $\tau$ the squared arc-chord deficit over length $s$ is
$$
 \frac12\int_0^s\int_0^s|\tau(t+a)-\tau(t+b')|^2\,da\,db'
                =|\tau'(t)|^2s^4/12+o(s^4).
$$
Use (2) and let $s$ tend to zero.

The initial unit direction into the arc has components $(-h',1)/\sqrt{1+(h')^2}$ in the $(u,y)$ coordinates of the inner face. The outgoing direction is its opposite on the outer face. These tangencies pass to the limiting placement. Indeed take a face segment of length $s$ directly back from the inner foot along the opposite direction, then length $s$ forward along the arc. The initial distance between the two ends is $2s+o(s)$ by the initial chord. By (2) this is also the limiting target chord to first order, forcing agreement of the two tangents. At the outer end use the same argument in reverse. Thus the two forward tangents in the target are
$$
 \frac{W+h' T_{\theta_i}}{\sqrt{1+(h')^2}},\qquad
             -\frac{W+h' T_{\theta_o}}{\sqrt{1+(h')^2}}.
$$
By (1) their scalar products with the direction of displacement are $x$ and $-kx$ for some $x\in[-1,1]$ and $k=r/R$. This ratio holds for every height slope.

## Paying both turns

For a unit-speed curve of curvature at most $1/\rho$, on a length at least $\rho\pi/2$ from one end the loss in projection onto a fixed unit vector, measured as length minus displacement in that direction, is at least $\rho V(x)$, where
$$
 V(x)=G(\arccos x)-G((\arccos x-\pi/2)_+),\qquad G(t)=t-\sin t.
$$
Here $x$ is the forward tangent component at the end, and only the first $\rho\pi/2$ need be used. This follows by integrating the maximal possible tangent component under the angle speed bound, also reading from the last end with the forward tangent unchanged. On $[-1,1]$,
$$
               V(x)\ge\pi/2-1-x+\tfrac38 x^2 .
$$
For $x<0$ use $V(x)=\pi/2-\sqrt{1-x^2}-x$. For $x\ge0$ the second derivative of $G(\arccos x)$ is $(1-x)/(1-x^2)^{3/2}$, with minimum at $1/2$ above $3/4$.

The two charged portions are disjoint since the length $\pi b$ exceeds $\pi\rho$. Therefore every such replacement of length $l\ge\pi\rho$ with the indicated endpoint positions and tangencies and curvature bound must satisfy
$$
 \begin{aligned}
 l&\ge d+\rho\left(\pi-2-(1-k)x+\tfrac38(1+k^2)x^2\right)\\
  &\ge d+\rho\left(\pi-2-\frac{2(1-k)^2}{3(1+k^2)}\right).          \tag{3}
 \end{aligned}
$$
The subtracted fraction is below $.22528$. Even at $u=2.30$ the right side exceeds $3.192$, ruling out $\pi b$. At $u=3.35$ it exceeds $3.777$. All numerical inequalities here follow by the alternating cosine series through degree 14 with the next-term error for $0\le A\le1.112$, and $3.14159265<\pi<3.14159266$.

For a **smooth exact** common metric one may also use (3) when the replacement is not a geodesic. In that case replace $l$ on the left by
$$
                l+2\int_0^l(\sqrt{1+\rho^2 k_g^2}-1)\,ds ,
$$
provided $l\ge\pi\rho$, where $k_g$ is the initial geodesic curvature. The target ambient curvature is at most $\sqrt{\rho^{-2}+k_g^2}$. Parametrize the unit tangent by time of density $\sqrt{1+\rho^2 k_g^2}$, giving angular speed at most $1/\rho$. The excess cost of integrating the projection loss in this time is at most twice the added time. This last estimate makes no claim of curvature transport from a pointwise approximate metric.

## How soon the vertical rulings have to end

Suppose the inner and outer flat rectangles at this station reach heights $v_i,v_o$ and the remaining transverse bridge is a geodesic of length $l$ joining their upper points with forward endpoint tangents $W,-W$. In a limiting input it suffices to have the local subarc distance and first-order attachments used above. For example this applies at any such cuts of the ordinary constant-height initial cylinder, whose unrolled transverse lines are locally minimizing. Then
$$
                l\ \ge\ \pi\rho+\sqrt{(d-2\rho)^2+(v_i-v_o)^2}.    \tag{4}
$$
Indeed $l\ge\pi\rho$ by the opposite tangents. Use the projection direction $\lambda w+\mu W$ with $\lambda\ge0$, $\lambda^2+\mu^2=1$. The two endpoint angles add to $\pi$, so each can be charged its full $G$ on disjoint intervals of length $\rho$ times its angle. The loss is at least $\rho(\pi-2\lambda)$. Maximizing the resulting bound proves (4).

For a retained total transverse length $2H+\pi b$ over the upper half, set $a_i=H-v_i$, $a_o=H-v_o$, $p=\pi(b-\rho)$. Substituting $l=2H+\pi b-v_i-v_o$ gives the necessary condition
$$
                    (2a_i+p)(2a_o+p)\ge(d-2\rho)^2 .                \tag{5}
$$
With $H=1.30$ and $v_o=.10$, at $u=3.35$ one needs $v_i<1.168$. Thus even stopping the inner flat face at $1.239$ would be too late if the original transverse geodesic length and both vertical tangencies were retained. Equation (5) can also be used when the two designated bands are much narrower but their flat continuation reaches the tested heights.

For the raised input the unaltered initial diameter witness is above $9.95$ in the limit, so the diameter requirement supplies the rolling-radius assumption. Its terminal straight includes $u=2.50$ on the raised plateau and $u=3.35$ on the descending part, with the ordinary vertical faces and radius-$b$ semicircles. Thus (3) applies directly without fixing any high terminal marks. A new input needs to change the flat propagation, the transverse length or the endpoint and curvature data used in this argument. No conclusion here rules out a different roof.

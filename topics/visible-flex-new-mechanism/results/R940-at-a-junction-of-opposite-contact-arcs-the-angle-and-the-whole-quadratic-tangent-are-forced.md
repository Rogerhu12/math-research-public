# At a junction of opposite contact arcs the angle and the whole quadratic tangent are forced

**Proved.** Let $S$ be a $C^{1,1}$ surface of reach at least $r$, with two opposite-sign circular contact arcs issuing from $p$. Thus on each arc $C_\sigma(x)=x+\sigma rN(x)$ is constant, with $\sigma=+1$ on the first, $-1$ on the second. Write $v,w$ for their unit tangents at $p$ pointing into the respective arcs. Assume the a.e. Gauss curvature has a continuous representative at $p$, with
$$
                         c=r^2K(p)\in(-1,1).
$$
For instance these hypotheses apply on the exact isometric limit images in [the all-radius proof](./R940-the-pressure-price-at-every-polynomial-tube-radius-and-two-integrated-bounds.md). Then
$$
                   c\le0,\qquad -v\cdot w=\frac{1+c}{1-c}.                    \tag{1}
$$
In particular positive curvature prohibits such junctions. At zero curvature the arcs have opposite tangents. At negative curvature their inward angle is exactly $2\arctan(1/\sqrt{-c})$. These restrictions are local and require no pressure measure.

In length units $r$ take coordinates in the tangent plane, with the graph height $G_0$ measured along $N(p)$ and origin at $p$. Set
$$
             Q_v(z)=\tfrac12\big((v\cdot z)^2+c(v^\perp\cdot z)^2\big),
              \qquad n=\frac{v-w}{|v-w|} .
$$
There is a **unique** second-order blow-up. In $C^1$ on every compact set,
$$
 \rho^{-2} G_0(\rho z)\ \longrightarrow\
 G(z)=\begin{cases}
       Q_v(z),& n\cdot z\ge0,\\
       -Q_w(z),& n\cdot z\le0 .
       \end{cases}                                                            \tag{2}
$$
The two quadratics agree in value and gradient along the common line $n^\perp$. This direction is asymptotic on both pieces. If $c<0$ it is parallel to $v+w$.

## One saturated ray produces a sector

Take any convergent subsequence of the rescaled graphs, available by $C^{1,1}$ compactness. In this proof $r=1$. As in [the arc exclusion](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md), the limit satisfies
$$
              -I\le D^2G\le I,\qquad \det D^2G=c\quad\text{a.e.}
$$
Indeed the rescaled slopes tend to zero in the original graph coordinates, the ball inequalities give the Hessian bound, and the determinants pass distributionally by the divergence identity for Hessian determinants. The fixed spherical arcs give
$$
                  \nabla G(sv)=sv,\qquad \nabla G(sw)=-sw\quad(s\ge0).
$$
For the first ray let $v$ be the $x$ axis and put $m=Q_v-G$, $A=D^2G$. Since $\det A=c$ and $I-A\ge0$,
$$
      -m_{xx}\le A_{22}-c=(1-A_{11})A_{22}+A_{12}^2\le m_{xx}.
$$
Thus $m_{xx}\ge0$, $\Delta m\ge0$, and $m_{yy}-m_{xx}\le0$. The last inequality and the zero Cauchy data on the positive $x$ axis give $m\le0$ on $x>|y|$, by the one-dimensional wave formula in time $y$ on each side. This formula applies by smoothing on each compact characteristic triangle and passing to the limit, since the data converge in $C^1$. Subharmonicity and the interior zero on the axis now give $m=0$ throughout this cone. For each fixed $y$, $m$ is convex in $x$ and vanishes on a right half-line. Consequently
$$
                m\ge0,\qquad m_x\le0\quad\text{on the entire plane}.            \tag{3}
$$
The same proof for $-G$ with the second ray yields $Q_w+G\ge0$ and its nonincrease in direction $w$.

## Propagation up to the characteristic slope

We prove that if $c\le0$ then
$$
                          m=0\quad\text{on } x>\sqrt{-c}\,|y|,                 \tag{4}
$$
and if $c>0$ then $m$ vanishes everywhere. By expanding $\det D^2 G=c$ around $Q_v$,
$$
                     m_{yy}+c m_{xx}=\det D^2m .
$$
Write $J$ for a right-angle rotation. Twice integrating the determinant by parts gives for every smooth compactly supported test $\psi$
$$
     \int {\cal A}:D^2\psi=0,\qquad
           {\cal A}=m\,\operatorname{diag}(c,1)+
                   \tfrac12 J\nabla m\otimes J\nabla m .                        \tag{5}
$$
Indeed the determinant is $-\operatorname{div}\operatorname{div}(J\nabla m\otimes J\nabla m)/2$ in distributions by smoothing. The bound $|\nabla m|^2\le4m$ follows from (3) and the global Hessian norm bound two by taking a step $-\nabla m/2$. Hence $|{\cal A}|\le C m$.

Let $D$ be the closed support of $m$. The following barrier observation uses only (5). Suppose a smooth function $\phi$ attains its maximum $M$ on $D$ in a bounded open window, the maximizing set is compactly inside the window, and
$$
                   c\phi_x^2+\phi_y^2\ge b>0
$$
on $D$ near the maximizing set. Assume the values on $D$ near the window boundary have a strict gap below $M$. For $h<M$ close to $M$, use $\psi=(\phi-h)_+^4$ with a cutoff supported inside the window and equal to one on the relevant part of $D$. The test is $C^2$ and allowed by approximation. The integrand in (5) is bounded below on $\phi>h$ by
$$
                   12 b m(\phi-h)^2-C_\phi m(\phi-h)^3 .
$$
There are positive values of $m$ arbitrarily close to the maximum on its support. For $h$ close enough the integral is strictly positive, a contradiction.

If $c\le0$ and (4) fails at some point with $y>0$, choose $q>\sqrt{-c}$ and $\varepsilon>0$ so that $\phi=x-qy-\varepsilon y^2$ is positive there. On $D$ in the upper half-plane we have $x\le y$ by the first cone. Positive superlevel sets bounded away from level zero are therefore compactly inside that half-plane. The barrier applies at a positive maximum, since $c+(q+2\varepsilon y)^2\ge c+q^2>0$. Reflecting $y$ proves (4). For $c>0$ take $\phi=x-y^2$ on the whole plane. Every nonempty $D$ has a maximum in a compact window since $x\le|y|$ there. The lower bound $c+4y^2\ge c$ permits the barrier. Thus $D$ is empty. The resulting $G=Q_v$ for $c>0$ is incompatible with $\nabla G(sw)=-sw$ for $s>0$.

## Matching the sectors

Now let $-1<c\le0$. The two open sectors from (4) have respective axes $v,w$ and half-angle $\alpha=\arctan(1/\sqrt{-c})$ with $\alpha=\pi/2$ at zero. Their interiors cannot overlap, since then $Q_v+Q_w$ would vanish on an open set, impossible by its positive Laplacian $2(1+c)$. Thus the angle $\theta$ between $v,w$ is at least $2\alpha>\pi/2$. Conversely $Q_v+Q_w\ge0$ on the plane by (3). Its Hessian has smaller eigenvalue
$$
                         (1+c)-(1-c)|v\cdot w| .
$$
Nonnegativity gives $\theta\le 2\alpha$. This proves (1).

The sum of the quadratics is now exactly $(1+c)(n\cdot z)^2$. On $n^\perp$ both nonnegative differences $Q_v-G$ and $Q_w+G$ vanish. Since the first is nonincreasing along $v$ and $n\cdot v>0$, it vanishes on the entire positive half-plane. The second vanishes on the other by the same argument along $w$. This proves (2) for every subsequential limit and therefore gives convergence without extraction. The common line is a zero direction of $Q_v$ and $Q_w$ by the angle formula, including at $c=0$.

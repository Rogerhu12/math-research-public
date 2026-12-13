# Two opposite pairs of translated plane geodesics on a common curved rectangle

**Proved.** The two-family crossing equations have a rectangular solution with exact transfer of **both** pairs of opposite edges, even for long edges and turning that reverses repeatedly. Each edge is a unit-speed planar geodesic. Its opposite is a translate in space at every parameter, with the same tangent and normal at corresponding marks. There are exact straight collars along all four edges if the two input angles vanish near their ends. In the interior one can have moving regions of both signs of Gaussian curvature.

The rectangle is useful for [paired turns on a closed period](R940-a-closed-sphere-with-a-true-conjugate-period-four-paired-turns-and-two-open-metric-disks.md) after adding a reversed lobe to make the cumulative angle odd about the midpoint. The opposite-edge displacement is an ordinary scalar integral in each direction. No period approximation is involved. This gives a doubly curved patch, with the remaining closure and thickness depending on its application.

## A scalar solution and the side conditions

Use a rectangle $0\le u\le A,\ 0\le v\le B$. Prescribe sufficiently smooth real functions $K(u),L(v)$ that vanish at the endpoints and satisfy
$$
             K(A-u)=-K(u),\qquad L(B-v)=-L(v).
$$
Here $K$ is an angle function. We write $K_g$ for intrinsic curvature. Set $k_0=\|K\|_\infty,\ l_0=\|L\|_\infty$ and suppose
$$
 \begin{split}
 x_*&=k_0l_0<\pi/2,\\
 b_1&=\frac{B\,\|K'\|_\infty l_0}{2\cos x_*},\qquad
 b_2=\frac{A\,\|L'\|_\infty k_0}{2\cos x_*},\qquad
 b=\max(b_1,b_2)<1/2 .                                                  \tag{1}
 \end{split}
$$
Start with the odd solution $w$ of
$$
                  (xw')'=\cos w,\qquad w(0)=0 .
$$
Indeed $w'(x)=\int_0^1\cos(w(tx))\,dt$. Integrating this formula gives a contraction on continuous functions on each symmetric interval of radius less than $1$. Uniqueness gives oddness by sending $w(x)$ to $-w(-x)$. The ordinary equation continues the solution away from zero, with $|w'|\le1,\ |w(x)|\le|x|$ by the integral formula. Differentiating that formula inductively gives smoothness through zero. In particular
$$
           f(x)=w'(x)/\cos w(x)
$$
is even on our interval and bounded by $1/\cos x_*$ in absolute value. Put
$$
            \theta=\pi/2+w(KL),\qquad \theta_{uv}=K'L'\sin\theta .
$$

For two fields $P,Q$ solve
$$
 \begin{array}{ll}
       P_v=-Q K' L f(KL), & P(u,0)=1,\\
       Q_u=-P K L' f(KL), & Q(0,v)=1 .                                \tag{2}
 \end{array}
$$
The two integrations contract in the uniform norm on the first quarter of the rectangle, with constant $b$ in (1). Extend both fields evenly across each middle line. The coefficients in the first equation are even across the $u$ midpoint and odd across the $v$ midpoint. The parities in the second equation are reversed. More explicitly the integrand determining $P$ is odd under $v\mapsto B-v$ at fixed $u$, and the integrand determining $Q$ is odd under $u\mapsto A-u$ at fixed $v$. Thus the reflected functions solve the integral equations on the whole rectangle with the same data, including
$$
                    P(u,B)=1,\qquad Q(A,v)=1 .
$$
The continuous solution of those full equations is unique: in the norm with weight $\exp(-c(u+v))$, the norm of the integral operator is bounded by the maximum absolute coefficient divided by $c$. Take $c$ large. This also gives regularity on the middle lines. For example differentiate the successive integral iterates. At each order the highest-order unknown derivatives have the same weighted contraction bound, and differentiating an integration limit only involves lower orders. This proves convergence at each order allowed by the data. It gives continuous dependence in the corresponding norms, including as $L$ tends smoothly to zero with $K$ fixed. The contraction on the first quarter gives
$$
           \|P-1\|_\infty\le b_1/(1-b),\qquad
           \|Q-1\|_\infty\le b_2/(1-b).
$$
Both fields are strictly positive.

## The full metric and frame

Set $p=P/\sin\theta,\ q=Q/\sin\theta$. The metric is
$$
                p^2du^2+2pq\cos\theta\,du\,dv+q^2dv^2 .
$$
For any $\lambda>0$ use a positively oriented orthonormal frame $E,J,N$ initially equal to $e_1,e_2,e_3$ at $(0,0)$. Integrate
$$
 \begin{array}{ll}
 E_u=\lambda K'\sin\theta\,N, &
 E_v=-\theta_v J,\\
 J_u=-\lambda K'\cos\theta\,N, &
 J_v=\theta_v E+\lambda^{-1} L' N,\\
 N_u=-\lambda K'(\sin\theta\, E-\cos\theta\,J),&
 N_v=-\lambda^{-1}L' J .
 \end{array}                                                            \tag{3}
$$
These are the [two-way crossing equations](R940-an-exact-two-way-crossing-for-perpendicular-goursat-and-translation-bends.md) in their constant reciprocal case. Directly, the $E$ mixed derivatives agree by $\theta_{uv}=K'L'\sin\theta$, and both mixed derivatives of $N$ equal $K'L'\cos\theta\,N$. The remaining equation follows from orthonormality. Thus one obtains a single frame by integrating along the first edge and then up each vertical, since the unused equation has zero initial discrepancy and homogeneous linear evolution. In particular the frame at $(u,v)$ depends on the two values $K(u),L(v)$ alone, for fixed $\lambda$. On the first edge the system is a rotation with parameter $K(u)$, and up each vertical the system depends on $K(u)$ and uses $L(v)$ itself as the evolution variable. This last assertion follows by solving in the angle variable first and composing, and holds across its turning points.

Let $F=\cos\theta\,E+\sin\theta\,J$. Equations (2) say $(p\sin\theta)_v=-q\theta_u$, $(q\sin\theta)_u=-p\theta_v$. Using (3) gives $(pE)_v=(qF)_u$. Thus a single map $X$ with $X(0,0)=0$ is specified by
$$
             X_u=pE,\qquad X_v=qF .
$$
Its second form has entries $p\lambda K'\sin\theta$, $0$, $q L'\sin\theta/\lambda$. In particular $K_g=K'L'/(pq)$, which can change sign across either kind of turn. The shape norm is bounded by
$$
       \frac{\sin\theta}{1-|\cos\theta|}
           \max\left(\frac{\lambda |K'|}{p},\frac{|L'|}{\lambda q}\right). \tag{4}
$$
Indeed in the unit oblique frame $E,F$ the metric has least eigenvalue $1-|\cos\theta|$ and the second form is diagonal there.

## Exact opposite edges

At $v=0,B$ one has $p=1,\theta=\pi/2$. The full frame is the same on both edges at given $u$. The respective statements at $u=0,A$ use $q=1$. More explicitly
$$
 \begin{split}
 X(u,0)&=\int_0^u(\cos(\lambda K),0,\sin(\lambda K))\,ds,\\
 X(0,v)&=\int_0^v(0,\cos(L/\lambda),\sin(L/\lambda))\,ds .
 \end{split}
$$
Here and below the integrands use their own integration variable. By oddness the last components integrate to zero over the full lengths. Hence
$$
 \begin{split}
 X(A,v)-X(0,v)&=e_1\int_0^A\cos(\lambda K)\,du,\\
 X(u,B)-X(u,0)&=e_2\int_0^B\cos(L/\lambda)\,dv .
 \end{split}                                                            \tag{5}
$$
Each edge has unit speed in its running coordinate and normal acceleration only, by (3). Thus these four planar edges are true geodesics. In particular both translation formulas include exact material and frame transfer. In a strip next to an edge where its transverse input angle vanishes identically, (2) gives $p=q=1$ and (3) gives the exact straight extrusion of the edge. The same is true at the far edges by the reflection result.

For example prescribe $A=10.10$, $B=.80$, $k_0\le1.57$, $\|K'\|_\infty\le.987$, $l_0\le.0005$, $\|L'\|_\infty\le.005$ and $.05\le\lambda\le1$. Equations (1)–(4) give
$$
       b_1<.00020,\qquad b_2<.040,\qquad
       p>.99979,\quad q>.958,\quad \|S\|<.989 .
$$
Both signs of $K_g$ can be present with a true change of the two normal curvatures. The vertical edge length stays $.80$, while the separation of the two long edges is the second integral in (5). It increases strictly with $\lambda$ if $L$ is nonzero in this example. Matching this scalar separation matters when one connects such a rectangle to other pieces. The construction allows the transverse input to be arbitrarily small while retaining the exact matching of the two opposite pairs and a fixed nonzero horizontal motion.

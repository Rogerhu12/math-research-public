# The quadratic fourth harmonic of a planar waist and the second-order embedding jet on the sphere

**Proved.** We compute the leading fourth harmonic of the speed with respect to normal angle for a second-mode bifurcation. It distinguishes the profile with one negative block on each half-sphere from profiles with positive curvature at the mirror waist. The [large displacement requirements](R940-the-second-and-fourth-speed-harmonics-required-for-a-thirty-percent-waist.md) make the sign and magnitude of this coefficient relevant to choosing a shooting family.

Consider a smooth rotational reference sphere in the variables of the [transport equations](R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) and [polar integral equations](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md). On the upper half write
$$
    f''=B f,\qquad p=f',\quad A^2=1+p^2,\quad
    f(0)=1,\quad p(0)=0,\qquad
    g=A^2f^{-4}dx^2+f^{-2}d\theta^2 .
$$
Here $B$ is even around the waist, $f>0$, and $B=q^2$ with $q>0$ on $[x_*,\infty)$, where the coefficient of $e^{qx}$ in $f$ is positive. The reference position has radius $1/f$ and height $\int_0^x f^{-2}$. Reflect across the waist. Assume the two scalar equations
$$
             \phi''=4B\phi,\quad \phi(0)=1,\quad\phi'(0)=0,
             \qquad Y''=16B Y
$$
have $\phi$ decaying at the pole, and take $Y$ to be a nonzero decaying solution with $Y'(0)\ne0$. Thus there is a mode-two resonance and no mode-four resonance for the even waist condition.

In an isometric jet with three coordinate mirrors and pure second harmonic to first order, suppose the planar radius of curvature as a function of the outward normal angle $\eta$ is
$$
      W(\eta)=1+e\cos(2\eta)+O(e^2).
$$
Write $c_2$ for its coefficient of $\cos(4\eta)$. Then for the fixed reference metric through second order
$$
 \begin{aligned}
        c_2 &= C e^2+O(e^3),\\
        C &= \frac8{Y'(0)}\int_0^\infty
                  \left(p^2Y-\frac{fpY'}{16}\right)
                  \left(B\phi^2-\frac{(\phi')^2}{4}\right)\,dx .            \tag{1}
 \end{aligned}
$$
Conversely there is an embedding jet on the entire closed sphere through this order with $W=1+e\cos(2\eta)+Ce^2\cos(4\eta)$ to that order. By a jet we mean coefficients of smooth fields modulo $e^3$. Evaluating the resulting polynomial in $e$ gives actual embeddings for small $e$, with metric error $O(e^3)$ in every fixed smooth norm. This statement by itself gives no convergence at fixed $e$ to a nonlinear solution.

## The two scalar fields

Use the orthonormal frame pointing along increasing meridian arclength and increasing material angle. Put $k,m,n$ for the meridian, mixed and angular entries of $dN$, with the exterior normal. Introduce $u,v$ by
$$
       n=\frac fA(1+A^2u),\qquad m=f^2 v,\qquad
              k=\frac{f^3}{A^3}\frac{B+A^4v^2}{1+A^2u}.
$$
This solves Gauss. The Codazzi equations become
$$
        u_x=v_\theta-fp\,H,\qquad v_x=-B u_\theta+A^2 H_\theta,\qquad
                       H=\frac{Bu^2+v^2}{1+A^2 u}.                         \tag{2}
$$
Indeed, with $R=1/f$ and $s$ meridian arclength, the original equations are $n_s=f m_\theta+(R_s/R)(k-n)$ and $m_s=f k_\theta-2(R_s/R)m$. Substitution gives (2).

At the waist $v=0$ by the horizontal reflection, $u=1/W-1$ and $d\theta=W\,d\eta$ with the axes aligned. In material angle, the first-order coefficients are consequently
$$
             u^{(1)}=-\phi\cos(2\theta),\qquad
             v^{(1)}=-\tfrac12\phi'\sin(2\theta).
$$
In particular $\theta=\eta+e\sin(2\eta)/2+O(e^2)$, so the second-order fourth cosine coefficient of $u$ at the waist is $1-C$. One contribution is $\cos^2(2\theta)$ from the reciprocal and another is $-\sin^2(2\theta)$ from the change of angle.

Let $U,V$ be the coefficients of $\cos(4\theta),\sin(4\theta)$ in $u^{(2)},v^{(2)}$ respectively. Write $J=B\phi^2-(\phi')^2/4$. Equation (2) gives
$$
          U'=4V-fpJ/2,\qquad V'=4BU-2A^2 J,
          \qquad U(0)=1-C,\quad V(0)=0.                                  \tag{3}
$$
On the constant positive end $\phi$ decays as $e^{-2qx}$, so $J=0$. There the regular solution must satisfy $V=-qU$, since the growing term would give unbounded second form. Pair (3) with the decaying solution $Y$. Integrating the derivative of $YV-Y'U/4$ gives
$$
       \tfrac14 Y'(0)(1-C)=\int_0^\infty(-2A^2Y+fpY'/8)J\,dx.
$$
Also $(Y(\phi^2)'-Y'\phi^2)'=-8YJ$. Integrating this last equation gives $\int_0^\infty YJ=-Y'(0)/8$ and proves (1). In reverse, (1) ensures the vanishing of $YV-Y'U/4$ on the constant positive end, so (3) is regular there. The calculation of this coefficient only uses modes two and four.

## Mean and both poles

The mean of $v^{(2)}$ vanishes and $u^{(2)}=D/12+U\cos(4\theta)$, with
$$
               D=p^2\phi^2-2fp\phi\phi'+f^2(\phi')^2/4.
$$
Indeed $D'=-6fp(B\phi^2+(\phi')^2/4)$, and $D(0)=0$ as required by the perimeter. The remaining second-order modes can all be set to zero. Reflect $u$ evenly and $v$ oddly across the waist, which preserves smoothness by (2) and the initial values.

To check smoothness of the formal second form at the upper pole put $y=\exp(-q(x-x_*))$. Write $f=\alpha/y+\beta y$, $p=q(\alpha/y-\beta y)$, so $yA$ is smooth and positive in $y^2$ there. On that end
$$
       \phi=d y^2,\quad U=h y^4,\qquad
       D/12=d^2 q^2 y^2(\alpha^2/2-\beta^2 y^4/6)
$$
for constants $d,h$. The polar material coordinates are $(y\cos\theta,y\sin\theta)$. In the orthonormal frame pointing radially out from this pole and then along increasing angle, the mixed component is $-m$. The frame obtained by unwinding its polar rotation is smooth through the origin. In fact the coefficients of $dy^2$ and $y^2 d\theta^2$ in the metric are smooth in $y^2$ with a common positive value at zero, so their inverse square roots differ by $O(y^2)$, canceling the denominator in the radial projector. It suffices to check $k+n$ and $e^{2i\theta}(k-n-2im)$.

For either nonconstant mode $j=2,4$ the paired coefficients in (2) are $u=u_j\cos(j\theta)$, $v=-q u_j\sin(j\theta)$ with $u_j$ a multiple of $y^j$. At the corresponding order the trace coefficient is
$$
                    f(A^2-q^2 f^2)u_j/A=O(y^j)
$$
since $A^2-q^2 f^2$ is constant on this end. The coefficients of the second expression at angular frequencies $2+j,2-j$ are
$$
                   -f(A-q f)^2u_j/(2A),\qquad
                   -f(A+q f)^2u_j/(2A)
$$
respectively. They are $O(y^{j+2}),O(y^{j-2})$. Each is its indicated power times a smooth function of $y^2$. The only nonlinear contribution to $k$ at second order on this end is the mean $q^2f^3 A\phi^2$. Thus the mean of $k-n$ at this order is
$$
           -(q^2 f^3/A+fA)D/12+q^2 f^3 A\phi^2 .
$$
It is smooth in $y^2$, and the two constant terms cancel. Its factor $y^2$ is exactly what is needed for the angular rotation of the frame. The corresponding trace mean is smooth as well. This proves the assertion at the upper pole. Reflection gives the lower pole.

## Recovering the embedding jet

The Gauss and Codazzi equations now hold over $\mathbb R[e]/(e^3)$. For clarity, one can integrate the flat connection on the tangent bundle plus a unit normal line directly over this ring. It has the Levi-Civita block and the two skew off-diagonal blocks from $dN$ and its negative adjoint. Its curvature vanishes coefficient by coefficient. The transport equation along a path is just three successive linear ordinary differential equations with the same leading coefficient. Differentiating transport in a homotopy of paths with fixed endpoints gives the integral of conjugated curvature, hence zero. The sphere is simply connected, so a fixed orthogonal frame at one point produces an isometric identification with a fixed copy of three-space over this ring. Under that identification the tangent inclusion is a closed vector-valued one-form by torsion freeness and symmetry of the second form. Its primitive is the desired embedding jet, with zeroth coefficient fixed to be the original sphere.

Each material reflection preserves the first and second forms. Uniqueness of the preceding integration up to rigid motion consequently realizes the reflections by ambient isometries through this order. To normalize all of them at once, subtract the average of the orbit of an origin under the finite reflection group. For the linear parts use the projectors given by averaging with each of the three coordinate sign characters. Applied to the corresponding three original axes these projectors give mutually orthogonal vectors with unit leading values, which can be normalized over the ring. This gives the three coordinate mirrors. Thus the waist is planar, and reversing the preceding change of angle gives the asserted $W$. Evaluating through degree two gives smooth embeddings by openness near the original compact embedding, with the stated metric error by multiplication of the series.

## Evaluation without quadrature for block profiles

In (1) one has $J'=B'\phi^2$. In particular the last interval of constant positive $B$ contributes zero. On each other constant nonzero block $J$ is constant. Put
$$
          Q_B=Y'(f^2+5p^2/B)-16fpY .
$$
Differentiation gives $Q_B'=64(p^2Y-fpY'/16)$. Thus the coefficient is the simple transfer quantity
$$
                   C=\frac{\sum_i J_i\,\Delta_i Q_{B_i}}{8Y'(0)},           \tag{4}
$$
using the end value minus the beginning value within each block. The formula for a discontinuous $B$ is a limit statement for the scalar boundary problem. It does not require a surface with a discontinuous second form to be $C^2$. In smoothing such blocks, (1) converges to (4) whenever the profiles converge in $L^1$ on a fixed compact interval containing the transitions, remain uniformly bounded there, the final positive constants converge and the resonance holds throughout with nonzero limiting $Y'(0)$. This follows by uniform convergence of the solution pairs and the vanishing of $J$ on the common final interval.

For example, use a negative block $B=-b^2$ up to $x=\tau/b$, $0<\tau<\pi/4$, followed by $B=q^2$, $q=b\tan(2\tau)$. Here $\phi=\cos(2bx)$ on the negative block. Normalize $Y=1$ at the join. Then $Y(0)=1$, $Y'(0)=4q$ and $J=-b^2$. The two values of $Q_B$ there and at the join are $4q$ and $-4q(\cos^2\tau-5\sin^2\tau)+16b\sin\tau\cos\tau$, respectively. Substitution gives
$$
                           C=-b^2\sin^2\tau/4 .
$$
Thus an initial constant negative interval and a sufficiently narrow smoothing of its single transition give the opposite initial sign to that required by the two axial marks. This is a local second-order comparison. It does not prevent a sign reversal at finite amplitude.

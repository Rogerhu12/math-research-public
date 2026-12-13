# Exact variable-speed rational motions are ruled at every moving regular level

**Proved.** Let $C,A,B$ be $C^2$ vector fields along a material surface (maps to Euclidean three-space), and $h$ a real $C^2$ function. Consider the finite form
$$
 F_t=C+\sin\alpha\, A-\cos\alpha\,B,\qquad
                         \tan(\alpha/2)=t e^{h}.                          \tag{1}
$$
No orthogonality or unit speed is assumed. Suppose the pullback is independent of $t$ on a nonempty open time interval and is positive definite. This is the general rational quadratic numerator over $1+t^2 e^{2h}$, with coefficients depending on the material point.

* On an open set where $dh\ne0$ and the point moves, each connected segment of a level of $h$ maps to a straight line at every instant.
* Where the plane of the motion varies to first order the local form is explicit. In coordinates $h,\beta$ take constants $r>0$, $a_0$ and a constant orthonormal-axis vector $f$, and a rotating pair $e,n$ perpendicular to $f$ with $e'=r n,\ n'=-r e$ in the $h$ coordinate and $e\times f=n$. Up to translation put
$$
 \begin{aligned}
        A&=a_0 e+\beta f,\qquad B=-\beta e+a_0 f,\\
        C&=-\frac{r^2+1}{2}a_0 h f+\frac{r^2-1}{2r}\beta n .             \tag{2}
 \end{aligned}
$$
Every regular portion of (2) works. At time zero the rulings describe a right helicoid for $a_0\ne0$ and a plane for $a_0=0$. Where the motion plane is fixed on an open set the regular form has $A,B$ constant perpendicular vectors of equal length and $C=C_*-\tfrac12 h B+v n$ with $n$ their constant unit normal.
* On a **closed** surface, $dh$ must vanish wherever the point moves. Thus varying the speed in this rational shape cannot join two different constants through a moving transition. There is no assertion here for distinct moving components separated by stationary points or for more general rational time dependences.

## Resolving the angular coefficients

At a fixed material point the differential of the angle is $\sin\alpha\,dh$. All time identities are trigonometric polynomial identities at that point, also valid at $t=0$. In particular the fourth harmonic of the metric comes only from
$$
        \sin^2\alpha\,|\cos\alpha\,A+\sin\alpha\,B|^2\,dh^2.
$$
Hence on $dh\ne0$ one has $|A|=|B|$ and $A\cdot B=0$. Where the point moves take the positive common length $a$ and $A=aE_1$, $B=aE_2$, $n=E_1\times E_2$. Write
$$
 dC=M E_1+N E_2+P n,\quad
 dE_1=\omega E_2+p n,\quad dE_2=-\omega E_1+q n ,
$$
with scalar one-forms. Set $L=dh$, $s=\sin\alpha$, $c=\cos\alpha$. Then
$$
 dF=dC+(sE_1-cE_2)da+a(cE_1+sE_2)(\omega+sL)+a(sp-cq)n.
$$
Products below are symmetric, equivalently the equations are evaluated on any one common tangent vector. The first and second harmonics give
$$
 \begin{aligned}
 M\,da+a(N+aL)\omega+aPp&=0, &
 -N\,da+aM\omega-aPq&=0,\\
 a^2L^2+2aNL+a^2(p^2-q^2)&=0, &
                  ML-a p q&=0.                                         \tag{3}
 \end{aligned}
$$
The second line on $\ker L$ implies $p=q=0$ on this line. Write $p=uL$, $q=vL$, $r^2=u^2+v^2$. Then
$$
                   M=a u v L,\qquad N=a(v^2-u^2-1)L/2.                  \tag{4}
$$
In particular $n$ is locally a function of $h$ alone, with $n'=-u E_1-v E_2$. Its derivative is also constant along each connected segment of the level, by agreement of these local expressions.

When $r=0$ equations (3) and (4) imply $da=\omega=0$. On the level the frame is constant and only the normal component of $C$ can vary. This proves the line assertion here and gives the fixed-plane expression on any open set of this type.

When $r>0$ put $e=(uE_1+vE_2)/r$ and $f=n\times e$. They are constant along the level. After canceling $a L$ from the first two equations in (3), linear combinations give
$$
                 e\cdot dA=0,\qquad P=\frac{r^2-1}{2r}\,f\cdot dA.        \tag{5}
$$
For example the equations after cancellation have rows
$(uv,(v^2-u^2+1)/2,u)$ and $((1+u^2-v^2)/2,uv,-v)$ on $(da,a\omega,P)$. Combining them with weights $(v,u)$ gives $(1+r^2)(u,v,0)/2$. The combination with weights $(u,-v)$ gives the second identity after using $f=(-vE_1+uE_2)/r$. This includes $r=1$.

Write $A=a_0 e+\beta f$, so $B=n\times A=-\beta e+a_0 f$. On the level $a_0$ is constant. There
$$
        dF_0=\left(e+\frac{r^2-1}{2r} n\right)d\beta .
$$
Thus $\beta$ has nonzero tangential derivative on the level, and (1) gives straight rulings for all $t$.


## Integration

On $r>0$ take $h,\beta$ for local coordinates. The frame has
$e'=r n+\kappa f$, $f'=-\kappa e$. Equation (5) gives
$a_0'(h)=\kappa(h)\beta$ on an open interval of $\beta$ for each $h$. Hence $a_0$ and $f$ are constant. Substituting in (4) and (5) gives
$$
 dC=-\frac{r^2-1}{2}\beta e\,dh-\frac{r^2+1}{2}a_0 f\,dh+
           \rho n\,d\beta,\qquad \rho=\frac{r^2-1}{2r}.
$$
Integrating in $\beta$ gives $C=C_*(h)+\rho\beta n$. Its $h$ derivative has normal coefficient affine in $\beta$ with slope $\rho'$, so $\rho'=0$ and $r$ is constant. This yields (2) up to translation. Conversely these differentials obey (3), which proves independence of time. The description at zero follows from
$F_0=\beta(e+\rho n)-a_0(1+(r^2+1)h/2) f$
after translating. In the open fixed-plane case (4) gives $dC=-B\,dh/2+n\,dv$, and again (3) holds. All changes of coordinates used here need only be $C^1$.

## The two ends of a ruling

If $dh$ were nonzero at a moving point of a closed surface, there would be a globally regular value of $h$ meeting a moving submersion neighborhood, by Sard's theorem for $C^2$ real-valued maps of surfaces. Take the circle component of this level through such a point and a connected component of its moving subset. Along it $n,n'$ are constant, and so is $r=|n'|$.

For $r=0$, $a$ is a positive constant along the component. Consequently there is no stationary endpoint and the circle would immerse in a straight line. For $r>0$, the scalar $\beta$ has nowhere zero derivative along the component, excluding the entire circle. At either end of an open arc $A=B=0$, so $|\beta|\le |A|$ tends to zero at both ends. This contradicts strict monotonicity on the arc, including the case when both ends represent the same stationary point. Thus $dh=0$ throughout the moving set, as claimed.

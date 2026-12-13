# Spherical parallels with free centers fail at second order on a warped belt

**Proved.** Consider a $C^2$ isometric immersion
$$
          X(s,v),\qquad g=dv^2+f(v)^2 ds^2,\qquad f>0
$$
with $f$ of class $C^2$. Suppose a connected arc at $v=0$ lies on a sphere, and either $f'(0)\ne0$ or $K(0)=-f''(0)/f(0)\ne0$. Even to accommodate a **sequence** of spherical parallels with nonzero $v\to0$, the arc must be circular or $X_v$ must be radial throughout the arc. Each new sphere may move its center and change radius arbitrarily. In fact, for a noncircular arc and a transverse direction not everywhere radial the smallest uniform error from fitting a sphere to a suitable compact subarc is bounded below by $c v^2$ for small $|v|$, with $c>0$ depending on the immersion. Allowing spatial reparametrization on each parallel does not change this.

In particular the [actual tilted negative belt](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md) leaves this class immediately, even though the entire center circle of the material cylinder lies on a sphere and its two sides have the same exact metric. One must permit nonspherical parallels in an extension retaining those data.

## Two jets of sphere fitting

Suppose the initial arc is noncircular. It has four affinely independent points, since any plane cuts a sphere in at most a circle. Use these fixed parameter values to interpolate the unique sphere with center $O(v)$ and radius $r(v)>0$. These are $C^2$ by solving three linear equations followed by a length calculation. The function
$$
              |X-O|^2-r^2
$$
then vanishes to second order in the sense of a zero two-jet at $v=0$ if the fit errors along some sequence are $o(v^2)$ in unsigned distance to a sphere. Indeed near the four points, any approximating center and radius are bounded: subtract the squared radius equations and invert the uniformly nonsingular three by three matrix. This bounds the center by a fixed constant plus $O(\text{error})$ times the fitted radius, which in turn is at most the center norm plus a constant. The fitted parameters then differ from the interpolated ones by $o(v^2)$ on that sequence. Ordinary Taylor expansion proves the assertion. One may restrict to a compact interval containing the four points and any further points used below.

All remaining quantities are evaluated on the initial arc. Write
$$
 G=(X-O)/r,\qquad E=X_s/f,\quad W=X_v,\quad
 G=xW+y n,\quad N=-yW+x n,\qquad x=\cos\psi,\quad y=\sin\psi ,
$$
where $n$ is a continuous unit normal. Use the differential of $n$ in $E,W$ with entries $(a,b;b,c)$. Put $\beta=f'/f$, $d=r\beta$. In the angular variable $u$ defined by $du=(f/r)\,ds$ we have $G_u=E$. Differentiating in $s$ and using $W_s=f'E-fb n$, $n_s=f a E+f b W$ gives
$$
       \psi_s=fb,\qquad r a y=1-dx,\qquad
       E_u=-G+\kappa N,\quad N_u=-\kappa E,\qquad \kappa=(d-x)/y .
$$
The last expression is used where $y\ne0$. If $x$ is constant and $|x|<1$ then $\kappa$ is constant, so the curve is circular by constancy of $N+\kappa G$. If $|x|=1$ throughout we are in the radial exception. It remains to exclude a nonconstant $x$. Restrict to an open arc on which $x_u$, $y$ and $1-dx$ are nonzero.

Let $A=O'$, $B=r O''$, and resolve the first derivative of the center in the moving frame:
$$
       z=A\cdot G=x-r',\qquad p=A\cdot E=x_u,\qquad h=A\cdot N .
$$
The first equality is the first sphere jet. Since $h_u=-\kappa p$,
$$
         h=H-y,\qquad H=C+d\psi,\qquad
         p^2=Q-h^2,\qquad Q=|A|^2-z^2                                \tag{1}
$$
with constant $C$. In the second sphere jet use $X_{vv}=-c n$ and $W=xG-yN$. The result is
$$
   B\cdot G=p^2+H^2-r c y-r r''=F(x),\qquad
         F(x)= H^2-\frac{d x p^2+r^2 y^2 K}{1-dx}-r r''.                  \tag{2}
$$
Indeed $b=-p/(ry)$ and $ac=K+b^2$ by Gauss. The prime on $F$ below denotes ordinary differentiation with respect to $x$ on this arc, using $d\psi/dx=-1/y$.

## Eliminate the moving center, including a stationary first radius

The other scalar product $B\cdot E=F' p$ gives the identity
$$
 (D-zF)^2+h^2(F^2-|B|^2)
           +p^2\{Q(F')^2-2F'(D-zF)\}=0,\qquad D=A\cdot B.            \tag{3}
$$
It follows by squaring $D-zF-p^2F'=h(B\cdot N)$, using the norm of $B$ and (1).

If $d\ne0$, this is a polynomial of degree at most six in $\psi$ with periodic rational trigonometric coefficients. After clearing the powers of $y$ and $1-dx$ it holds identically by analyticity of the scalar expression. Every coefficient vanishes, by fixing the angle modulo $2\pi$ and evaluating at all its lifts. But the leading degree-two coefficients of $F,F'$ are $d^2/(1-dx)$ and $d^3/(1-dx)^2$. Since the corresponding coefficients of $h^2,p^2$ are $d^2,-d^2$, the degree-six coefficient in (3) is
$$
      \frac{d^6}{(1-dx)^4}
                \big\{(1+d r'-2dx)^2-d^2 |A|^2\big\},
$$
which cannot vanish on an interval.

If $d=0$ and $K\ne0$, put $k_*=r^2K\ne0$. Now $H=C$, $F=k_*x^2+C^2-k_*-rr''$ and
$$
                    p^2=|A|^2-r'^2-C^2-1+2r'x+2Cy .
$$
Identity (3) is polynomial on $x^2+y^2=1$. It holds on the whole complex conic by rational parametrization. On the branch $y=i x+O(1/x)$ at infinity, $p^2=O(x)$. The terms of fourth degree in $Q(F')^2+2zFF'$ cancel. The first two terms of (3) together have highest possible degree five from $(|A|^2-p^2)F^2$. The coefficient of $x^5$ is $-2(r'+iC)k_*^2$, forcing $r'=C=0$. Now $p^2$ is constant, $z^2+h^2=1$, and the degree-four coefficient in (3) is $k_*^2$, again impossible. This exhausts the two cases and proves the lower bound by contradiction. No spatial analyticity of the surface was used.

## Consequence for a whole circular coordinate

Suppose the coordinate $s$ is periodic of period $2\pi$, all parallels are embedded and spherical, and $K\ne0$ on a dense set of stations. If any parallel were noncircular it would remain so on an open interval by the four-point test. On a subinterval with $K\ne0$ each transverse direction would then have to be radial. The first sphere jet forces $O'=0$ and $r'=\pm1$ there since $A\cdot G$ is constant and the arcs are noncircular. Also $1-dx=0$. Consequently $f$ is proportional to $r$ on that subinterval and $K=0$, a contradiction.

Thus every parallel is a circle. Write
$$
       X=C_0(v)+f(v)(e_1(v)\cos s+e_2(v)\sin s)
$$
with an orthonormal pair, absorbing arbitrary phases and orientation into the frame. Speed and embeddedness give the stated radius. Orthogonality to $X_s$ for every $s$ forces the center velocity to be axial and the in-plane frame rotation to vanish. The remaining axial component of $X_v$ has the form of a constant plus a first harmonic. Its square is constant since $|X_v|=1$. Therefore the harmonic vanishes, the frame is fixed and the immersion is a surface of revolution.

For the tilted rim itself $x=\cos\psi$ varies with angle and its spherical geodesic curvature $(.95-x)/y$ is nonconstant. This applies at every time before and after the material shift. The order-two test only uses the central metric jets, position and conormal. A different nonspherical return can use the same boundary data.

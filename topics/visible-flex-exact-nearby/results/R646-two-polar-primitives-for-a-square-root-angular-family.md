# A conserved highest coefficient and two actual turns for an algebraic angular family

**R646.** Consider a rotational sphere in conformal meridian time $t$, with metric $w^2(dt^2+d\theta^2)$, $u=w'/w$, $k=u'$. Assume $k$ has exactly two simple zeros $t_1<t_2$, is positive between them and negative on the two polar intervals. Assume the usual pole limits $u(-\infty)=1,\ u(+\infty)=-1$ and $|u(t_i)|<1$. This includes the type of the R607 metric. Assume a smooth metric and bounded curvatures of the realization at both poles. Take a single integer $n\ge2$.

Use $A=II_{tt}/w,\ M=II_{t\theta}/w,\ C=II_{\theta\theta}/w$. The following reflection-symmetric ansatz includes infinitely many angular Fourier coefficients through its common square-root denominator. Set $x=\cos(n\theta)$, $y=\sin(n\theta)$ and take
$$
 D=1+f(t)x+g(t)x^2>0,\qquad
 C=\frac{b+a x}{\sqrt D},\quad M=\frac{m y}{\sqrt D},\quad
 A=\frac{p+q x}{\sqrt D}.                                      \tag{1}
$$
Use smooth real coefficients on the ordinary meridian, without assuming that the degree of $D$ is constant. A closed embedded realization of (1) must have rotational second form on the entire negative annulus. In fact it must have rotational second form on the whole ordinary meridian. This test applies before estimating displacement. It does not reduce arbitrary smooth solutions of the boundary problem to (1).

## 1. Invariants on every component where the shear is present

The equations are
$$
 AC-M^2=-k,\qquad C_t=M_\theta+u A,\qquad M_t=A_\theta-u M.     \tag{2}
$$
On a component with $m\ne0$ use the two affine functions
$$
 B=(b+a x)/m,\quad P=(p+q x)/m,\qquad r=a/m,\quad h=q/m .
$$
Gauss says $BP-1+x^2=-k D/m^2$. The second Codazzi equation gives the polynomial identity
$$
 D_t=2(m'/m+u+n h)D-nP D_x .
$$
Its quadratic coefficient is $g'=2(m'/m+u)g$. Subtract the logarithmic shear equation times $B$ from the first Codazzi equation to obtain
$$
 B_t=u(P+B)+n\left[x+B h-(BP-1+x^2)\frac{D_x}{2D}\right]
     =u(P+B)+\frac n2(B h-P r).
$$
Indeed the expression multiplying $D_x/(2D)$ is a scalar multiple of $D$, so the last simplification holds even at a curvature zero. In particular,
$$
 g=\sigma w^2 m^2,\qquad r'=u(h+r),\qquad r h+1=-k\sigma w^2    \tag{3}
$$
for a real constant $\sigma$, possibly zero. Thus $((r^2-1)/w^2)'=-2\sigma u u'$ and
$$
                     r^2=1+w^2(\ell-\sigma u^2) .              \tag{4}
$$
In particular $r$ is bounded at every finite endpoint of its component.

## 2. A zero of the shear amplitude

Suppose $m$ vanishes at a finite endpoint of a nonzero component. By (3)–(4), $a=g=0$ there. If $k\ne0$ then $b\ne0$ by Gauss. The same conclusion holds at a simple turn. Otherwise $C=M=0$ along the full latitude. With its unit tangent $T$ and unit meridian vector $E$ one would have $T_\theta=-u E,\ E_\theta=u T$ there by the frame equations. If $0<|u|<1$ the frame cannot be periodic, and for $u=0$ the tangent is constant, precluding closure.

Thus near this endpoint
$$
       p=(m^2-k)/b,\qquad q=(-k f-a p)/b,\qquad
       m'=n(-q+p f/2)-u m.                                    \tag{5}
$$
The last line follows by setting $x=0$ in the shear equation. Also $b'=n m f/2+u p$ from the other equation. Its linear coefficient after clearing $D^{3/2}$ gives
$$
 a'+b'f-b f'/2=n m(1+g)+u(q+p f).
$$
Equation (3) and (5) cancel all terms independent of $m$ in the following exact identity on the component,
$$
 a'=u(q+a)+r m',\qquad
 \frac b2 f'=u a+r m'+n m(f^2/2-1-g).                         \tag{6}
$$
In particular $|f'|+|m'|\le C_1(|f|+|m|)$ locally up to the endpoint. If $f$ vanished there too, the zero initial value and Gronwall would contradict the nonzero component.

Assume $u$ is nonzero there. If $k\ne0$ then $p\ne0,\ q=p f\ne0$ at the endpoint. Equations (5) give $m'=-n p f/2\ne0$ there. If $k$ has a simple zero, (5) first gives $m'=0$, then $m=O(d^2)$ for signed distance $d$ to the endpoint. Since $a=O(m)$, we have $p=-k/b+O(d^4)$, $q=-k f/b+O(d^3)$ and $m'=n k f/(2b)+O(d^2)$ there. In either case $u q/m$ has constant sign and size at least $c/|d|$ on a short punctured side. This contradicts boundedness of $r$ by integrating $r'=u(q/m+r)$.

Thus the component can end at a finite point only where $u=0$. At such an endpoint $r$ tends to zero. For $k\ne0$, one has $C_t=0$ at the endpoint by (2) and $b'=0$. Thus
$$
 a'(1+f x)-b(f'+g'x)/2=0 .
$$
Here $g'=0$ by (3) and $f\ne0$, so $a'=0$. Since $m'\ne0$, $r$ extends smoothly with limit zero. For $k=0$ at this endpoint, the previous expansions now give $m$ of exact order two, $u=O(d^2)$ and $C_t=O(d^2)$. Hence $C(t,\cdot)$ agrees with its endpoint value up to $O(d^3)$ uniformly. Also $g=O(d^4)$, $b'=O(d^2)$. The two functions $x/\sqrt{1+fx}$ and $-b x/(2(1+fx)^{3/2})$ at the endpoint are independent since $bf\ne0$. Evaluating $C$ at two distinct nonzero $x$ thus gives $a=O(d^3)$ by the ordinary inverse function theorem in $(a,f)$. In this case $r=O(d)$, and even $r=O(d^2)$ by $r'=u(q/m+r)=O(d)$ and its zero limit. But $r^2=O(d^4)$ contradicts (4). Indeed $u=k'(t_i)d^2/2+O(d^3)$ and $w/w(t_i)=1+k'(t_i)d^3/6+O(d^4)$ give a nonzero cubic term once the constant term vanishes.

Every possible endpoint is consequently a simple zero of $m$ with $u=0$, $k\ne0$. The other side has nonzero $m$ as well. The constants $\sigma,\ell$ in (3)–(4) continue through it, since $\sigma$ is determined by $g''/(2w^2(m')^2)$ and $\ell=-1/w^2$ at that point. As $u$ has only finitely many zeros, a single nonzero component forces these identities along the entire meridian with $r$ continuous and smooth through such removable zeros. In particular $m$ is nonzero at both turns.

## 3. Two scalar tests along the reflection meridians

At $x=\pm1$ abbreviate the two values of $C$ by $C_\pm$. On either of these meridians $M=0$. Consequently
$$
       (u^2+C_\pm^2)'=2 C_\pm M_\theta
                       =\pm 2n C_\pm m/\sqrt{D(\pm1)} .       \tag{7}
$$
This follows by substituting $u'=-AC_\pm$ and $C_\pm'=M_\theta+u A$. At either smooth pole $u^2+C_\pm^2$ tends to 1 since bounded curvatures imply $C_\pm=O(w)$.

Assume a nonzero component exists. There cannot be a zero of $m$ in the southern positive cap $t<t_1$. Otherwise it is the unique zero of $u$ there. Write $f_0$ for $f$ at this zero. By Section 2, $f_0\ne0,\ a=g=0,\ m'=-n p f_0/2$. The signs of $p,b,C_+,C_-$ agree throughout this positive cap by definiteness. Between the southern pole and the zero, the sign of $m$ is that of $p f_0$. Equation (7) integrated from that pole implies $C_+^2-C_-^2$ has sign $f_0$ at the zero. But at the zero its value is
$$
               b^2\left(\frac1{1+f_0}-\frac1{1-f_0}\right)
$$
of the opposite sign. The same proof on the northern cap works by integrating backward from the northern pole and observing that on this side of a putative zero the sign of $m$ is that of $-p f_0$.

At either turn $BP=1-x^2$, so both affine factors are nonconstant with their roots at opposite endpoints. The root of $B$ is $x_*=-b/a=\pm1$, where $C=0$. On the adjoining positive cap, $m$ has one sign as just proved. The value of $C$ on the meridian $x_*$ has constant sign on that open cap equal to that of $b$ at the turn, since $b=C|_{x=0}$ is nonzero there. The derivative in (7) on that meridian has the sign of $b m x_*$, which is the sign of $-1/r$ at the turn. Its primitive $u^2+C^2$ goes from 1 at the southern pole to $u(t_1)^2<1$ at the first turn, and from $u(t_2)^2<1$ back to 1 at the northern pole on the corresponding second meridian. This proves
$$
                        r(t_1)>0,\qquad r(t_2)<0 .              \tag{8}
$$

## 4. The intervening zero is impossible

For $\sigma\ge0$, a zero of $r$ between the turns with $m\ne0$ would imply $1=-k\sigma w^2$ by (3), impossible since $k>0$. A zero of $m$ there would also have $r=0$, $u=0$ by Section 2. This is a strict local minimum of $w$, at value $w_c$. But (4) then reads $r^2=1-w^2/w_c^2-\sigma w^2 u^2$, strictly negative on both punctured sides.

For $\sigma<0$ take a global maximum $w_M$ of $w$. It is attained at an ordinary point with $u=0$ since $w$ tends to zero at the poles. Equation (4) gives $\ell\ge-1/w_M^2$. Throughout the open negative annulus,
$$
                r^2\ge 1-w^2/w_M^2+|\sigma|w^2 u^2>0 ,
$$
since no interior point there can be a maximum. Both cases contradict (8).

We conclude $m=0$ identically. Equation (2) then gives $A_\theta=0$ and $AC=-k$, whence $C$ too is radial off the turns and thus everywhere by continuity. This proves the assertion. In particular rotating an embedding in this class while shifting the material angle only gives rigidly congruent realizations, by uniqueness from both fundamental forms. No assertion about angular representations of higher algebraic degree is needed.

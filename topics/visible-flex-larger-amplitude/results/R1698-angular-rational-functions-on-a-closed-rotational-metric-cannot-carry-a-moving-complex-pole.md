# R1698. Angular rational functions on a closed rotational metric cannot carry a moving complex pole

Let $F$ be a real analytic isometric immersion of a two-pole sphere with metric
$$
              ds^2+r(s)^2du^2,\qquad 0<s<S,\quad u\bmod 2\pi.
$$
Use regular analytic polar charts at the two poles, with $r$ real analytic up to the ends, $r>0$ in the interior, $r(0)=r(S)=0$ and $r_s(0)=1,\ r_s(S)=-1$. In particular the polar expressions along each fixed angle extend analytically to both closed ends. Use one of the following two assumptions.

1. One scalar $f$, the height in a fixed direction or half the squared distance to a fixed point, is a rational function of $\zeta=e^{iu}$ on each regular latitude.
2. The three entries of the second form in the orthonormal meridian and parallel frame are rational functions of $\zeta$ on each regular latitude.

Then in case 1 the **same scalar** has finite angular Fourier degree with a common global bound. In case 2 the entire second form has finite angular Fourier degree with a common global bound. In particular in case 2 the immersion is rotational by [R1238](R1238-a-nonaxisymmetric-static-isometric-sphere-with-rotational-metric-needs-infinitely-many-angular-frequencies-in-its-second-fundamental-form.md). No bound on the number or degree of the rational terms needs to be assumed in advance. This includes denominators varying with the meridian, even when their roots collide. The real analyticity at the ends is part of the statement.

Consequently in case 1, if $\sup(r_s^2+r r_{ss})<4$, only the mean and first angular harmonic are possible by [R1676](R1676-single-circle-rigidity-from-finite-angular-height.md). In particular a half-turn invariant rational height must then be radial. If a height in the axial direction of a registered rotational first jet is rational throughout, the one-circle part of R1676 applies without that inequality. The result addresses an attempted infinite Fourier tail of rational type, not a general nonrational analytic tail.

## Rational representations and exceptional meridians

The following argument applies separately to each scalar function under consideration. The set of meridians $s$ admitting numerator and denominator degrees at most $d$ in $\zeta$ is closed in the interior. Indeed normalize their joint coefficient vector and take a convergent subsequence. The limiting denominator cannot vanish identically because the limiting identity on the real circle would then also kill the numerator. Removable factors do not matter. By Baire there is an interval with a common bound. Take the largest minimal degree $d$ attained on that interval, using the maximum of the two polynomial degrees.

At a parameter of this degree interpolate at $2d+1$ distinct angular samples. The homogeneous linear equations for both polynomials have a one-dimensional kernel there. Cross multiplication against a reduced pair gives a polynomial of degree at most $2d$ vanishing at all samples, so any other pair must be proportional by minimality and coprimality. The vector of maximal minors thus yields coefficients analytic in $s$ and not all identically zero. The resulting rational identity on real angles holds nearby by uniqueness, and hence on the whole meridian after cross multiplication by real analyticity. This also handles $d=0$.

Work over meromorphic functions of $s$ on a neighborhood of the closed interval, reducing common factors and, for the second form, taking a common least denominator. All coefficients used below are meromorphic up to both ends. Away from finitely many exceptional $s$, the distinct denominator roots are locally analytic with fixed multiplicities, actual poles of at least one entry. Indeed remove factors at zero, use the discriminant of the square-free part and the nonzero leading coefficients and resultants of the reduced pairs. This needs only finitely many meromorphic functions not identically zero on a compact interval. In the discussion of poles we use these generic values. The poles remain uniformly separated from $|\zeta|=1$ on compact interior meridian intervals by the holomorphic extension of the real analytic angular expressions near the real circles. Poles at zero and infinity will be allowed throughout.

## The same motion law from two different equations

Write $dx=ds/r$, $p=r_s=(\log r)'$, where prime now denotes $d/dx$. In particular $x$ ranges from $-\infty$ to $+\infty$. At a generic nonzero finite pole choose a local complex lift $u=\alpha(x)$ and write $v=u-\alpha(x)$. In both cases
$$
                    \alpha''+p\alpha'(1+\alpha'^2)=0 .                \tag{1}
$$
All these identities refer to meromorphic extension in $u$, without complex conjugation.

**One physical scalar.** The equation is
$$
 \det\nolimits_g\nabla^2 f+K|\nabla f|^2=
 \begin{cases}K&\text{for height},\\
 \Delta_g f+2K f-1&\text{for half squared distance},\end{cases}
                \qquad K=-p'/r^2 .
$$
Suppose $f=a v^{-d}+\cdots$, $d\ge1$, $a\ne0$. Use the frame $D=\partial_x+\alpha'\partial_u,\ \partial_u$, of determinant one relative to the coordinate frame. Then $Dv=0$ and
$$
    \nabla_D D=p(1-\alpha'^2)D+
              [\alpha''+p\alpha'(1+\alpha'^2)]\,\partial_u .
$$
The $DD$ entry of the Hessian has leading possible term $d a[\alpha''+p\alpha'(1+\alpha'^2)]v^{-d-1}$. Its mixed entry has order at most $d+1$, and the angular entry starts with $d(d+1)a v^{-d-2}$. The coefficient of order $2d+3$ in the determinant must vanish because no other term of the equation has this order. This proves (1).

**Second form.** In the notation $l,m,n$ for its entries put $H=r l,\ W=r m,\ Z=r n,\ P=p'$. Gauss and Codazzi are
$$
       HZ-W^2=-P,\qquad Z'=W_u+pH,\qquad W'=H_u-pW.                  \tag{2}
$$
At any pole the order of $H$ cannot exceed that of $W$, by the last equation, since the moving-pole derivative raises order by at most one, and the order of $W$ cannot exceed that of $Z$, by the middle equation. Use order zero for regular entries. Thus $Z$ has a pole, of some order $d\ge1$, and $U=W/Z$ is regular there. The leading coefficient of $Z'=W_u+pH$ gives $\alpha'=-U(x,\alpha(x))$. By (2),
$$
         U'=U U_u-pU(1+U^2)+P Z_u/Z^3+pU P/Z^2 .                   \tag{3}
$$
The last two terms vanish at the pole. Differentiating $-\alpha'=U(x,\alpha(x))$ along its moving graph proves (1) again.

## A moving denominator cannot pass both poles of the sphere

Consider the first interval of generic parameters adjacent to $s=0$. Roots off zero and infinity occur in reciprocal-conjugate pairs since the original functions are real on the unit circle. Take a nonconstant pole branch inside the unit circle if there is one, and write $\zeta_*=\exp(i\alpha)$. In (1) the solutions $\alpha'=0,\pm i$ are invariant by uniqueness. The first is stationary. The latter two give $\zeta_*'/\zeta_*=\mp1$, incompatible with staying inside the unit circle on the full $x$-line. In the other cases (1) gives the nonzero constant
$$
        C=\frac{r^2\alpha'^2}{1+\alpha'^2},\qquad
        \left(\frac{\zeta_*'}{\zeta_*}\right)^2=\frac C{C-r^2}.        \tag{4}
$$
At the left end the logarithmic derivative tends to $+1$ or $-1$. Staying inside requires $+1$.

In using (4) continue the explicit solution as far as its coefficients allow. It remains a root of the common denominator by the analytic identity theorem, even through an exceptional parameter at which a cancellation or collision occurs. Locally remove any common meromorphic scalar from the polynomial coefficients. On generic parameters the root must still be an actual pole. Uniform separation from the real circle thus prevents the continued modulus reaching one even at a cancellation. The same reasoning justifies continuation in the constant cases $\alpha'=\pm i$.

For nonreal $C$ or negative real $C$, the chosen square root has strictly positive real part throughout and tends to $+1$ at the other end, which is impossible. For positive $C$ the same holds if $r^2$ never reaches $C$. Otherwise let $x_0$ be its first contact with $C$. Up to that point the logarithmic derivative is $+\sqrt{C/(C-r^2)}$. If the zero of $C-r^2$ has order at least two, this derivative has divergent integral, forcing modulus one earlier.

At a simple zero put $t=\sqrt{x_0-x}$. The logarithm of the branch is an analytic function of $t$ near zero, since the simple pole in $1/t$ of the logarithmic derivative in $x$ is cancelled by $dx/dt=-2t$. Its limit is finite with modulus of $\zeta_*$ strictly less than one. The denominator evaluated at $x_0-t^2$ and this analytic branch vanishes identically. Replacing $t$ by $-t$ gives a second branch on the **same left interval**, also inside near $x_0$, with logarithmic derivative $-\sqrt{C/(C-r^2)}$. Continue it backwards. It reaches modulus one before $-\infty$ since its logarithmic derivative tends to $-1$. This last contradiction rules out the simple collision. No assumptions about how the poles are labeled on the far side of the collision were used.

Thus every nonzero finite pole on the initial generic interval is fixed. By polynomial identity the monic denominator has the same constant roots with multiplicities on every generic interval. In particular isolated exceptional meridians cannot introduce additional moving families.

## Fixed poles of a single scalar

With the denominator fixed the real-circle functions lie in a common finite-dimensional space, including the polynomial part and all fixed principal parts. Each Laurent coefficient at a fixed pole is bounded by a constant times the supremum on the real circle by equivalence of norms. The coefficients also extend analytically across the exceptional meridians by using finitely many real sample evaluations in this space. For a physical scalar its nonconstant angular part is $O(r)$ at both ends, by its bounded gradient on the compact surface and the length $2\pi r$ of the parallel. Thus at a fixed pole of order $d$, the leading coefficient $a(x)$ in powers of $v=u-\alpha$ is $O(r)$.

The order $2d+2$ in the scalar equation gives
$$
       d(d+1)a(a''-pa')-d^2(a'-pa)^2-d^2 p'a^2=0.                   \tag{5}
$$
On an interval where $a\ne0$, put $a=r y^{d+1}$ with a continuous complex root. Substitution, or the logarithmic derivative of $a/r$, gives
$$
              y''+p y'+\lambda p' y=0,\qquad \lambda=(d+1)^{-2}.
$$
Continue this linear solution over the line. By real analyticity $a=r y^{d+1}$ holds everywhere, so $y$ is bounded at both ends regardless of zeros. Since $(r y')'=-\lambda r p' y$ with integrable right side, $r y'$ has limits at the two ends, necessarily zero by boundedness of $y$ and divergence of the integrals of $1/r$. Integration by parts on expanding finite intervals, using real parts for the complex solution, now yields
$$
          \int_{\mathbb R} r\left(
            |y'+\lambda p y|^2+\lambda(1-\lambda)p^2|y|^2
                          \right)dx=0.                              \tag{6}
$$
Indeed the boundary terms are the real part of $r y'\bar y$ and the term $\lambda r p|y|^2$, both tending to zero. Since $0<\lambda<1$ and $p$ tends to one at the left pole, (6) forces $y=0$, a contradiction.

## Fixed poles of the second form

Each of $H,W,Z$ is $O(r)$ uniformly at both poles by boundedness of the second form in an orthonormal frame. Thus the coefficient $a$ of $v^{-d}$ in $Z$ at a fixed pole must again be $O(r)$. Here $U$ has zero constant term. Write $U=bv+O(v^2)$. The coefficient of $v^{-d}$ in (2) gives $a'=(1-d)ba$, since $H=U^2 Z-P/Z$ has lower order. For $d=1$ this already makes $a$ a nonzero constant. For $d\ge2$ comparison at order one in (3) gives $b'=b^2-p b$ because $Z_u/Z^3$ has order of vanishing at least three. Write $b=-g'/g$ locally. Then
$$
           (r g')'=0,\qquad
           a=c g^{d-1},\qquad g=c_0+c_1\int^x d\tau/r(\tau).
$$
These formulas for $g,a$ continue analytically over the meridian. Neither a nonzero constant nor a nonconstant such $g$ can make $a$ tend to zero at both ends. This excludes every remaining nonzero finite pole.

Only zero and infinity remain, so the rational functions are Laurent polynomials with a uniform degree bound. This extends to exceptional latitudes by continuity of the angular coefficients. The two alternatives of the theorem follow.

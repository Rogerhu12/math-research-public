# A thick sphere with one transverse waist resonance and a uniform gap for every higher even mode

**Proved by construction.** There is a $C^2$ sphere of revolution with diameter below $2.80$, reach at least $.35$, and a nonzero infinitesimal bending in the symmetry class of the three coordinate mirrors. Its kernel in this class has dimension exactly one. The kernel has frequency two in the azimuth. Its matching equation crosses zero with nonzero derivative as one changes the length of a conical portion. All higher even modes have an angular matching gap larger than $5\cdot10^{-6}$, with no cutoff in frequency.

The first variation changes the difference of the two waist intercepts. This is a linear starting point for moving the [oval of the hyperbolic belt](R940-a-fixed-width-hyperbolic-waist-and-two-complete-caps-on-one-thick-folding-sphere.md) away from circular data while solving a whole cap. We use different parameters and a different negative curvature profile here. **An infinitesimal bending alone gives neither a finite isometric deformation nor the required displacement.**

## The linear equation and the design variable

Use a radius $R(z)>0$ away from the poles, even in height $z$, and the immersion
$$
                  F=R(z)e_r(\theta)+ze_z .
$$
A field respecting the three reflections has, at each nonzero even integer frequency $m$, a component
$$
         V=a(z)\cos(m\theta)e_r+d(z)\sin(m\theta)e_\theta+
                                      c(z)\cos(m\theta)e_z .
$$
The first two coefficients are even in $z$, the last odd. Working on one half from the waist to the pole and denoting $z$ derivatives by subscripts, the three linearized equations for the metric are
$$
       a+md=0,\qquad R_z a_z+c_z=0,\qquad
                  R d_z-R_z(ma+d)-mc=0.
$$
Eliminating $a,c$ gives
$$
             R d_{zz}+(m^2-1)R_{zz}d=0,\qquad
            c=\{R d_z+(m^2-1)R_z d\}/m.                                 \tag{1}
$$
These formulas also make sense for $C^2$ profiles with no third derivative, since the derivative of $c$ equals $-R_z a_z$. The zero mode has $a=0$, no $e_\theta$ component by reflection, and only a constant $c$, which vanishes by the horizontal reflection.

Introduce $x$ by $dx/dz=1/R^2$, $x(0)=0$. Use primes for $x$ derivatives and set
$$
              f=1/R,\qquad B=-R^3 R_{zz},\qquad d=R D .
$$
Then $f'=-R_z$ and the entire construction and linear problem become
$$
    f''=Bf,\quad z'=f^{-2},\qquad
    D''=m^2 B D,\quad D'(0)=0,\qquad
    c=(D'+m^2 R R_z D)/m .                                               \tag{2}
$$
We choose $B$ and integrate $f$ starting from $f=1,\ f'=0$. The negative and positive signs of $B$ correspond to the signs of Gaussian curvature. This follows also from the signed rates of the surface of revolution for the outward normal,
$$
              -\frac{R_{zz}}{(1+R_z^2)^{3/2}},\qquad
                       \frac1{R\sqrt{1+R_z^2}} .                         \tag{3}
$$

## A continuous profile and the one free length

Take
$$
     b=1.65,\quad q=2.20,\quad w=10^{-5},\qquad
     x_a=\frac{\pi}{8b}-\frac45w,\quad x_b=x_a+w,\quad
                 x_c=x_b+X,\quad x_d=x_c+w .
$$
On the upper half set
$$
 B(x)=
 \begin{cases}
    -b^2,&0\le x\le x_a,\\
    -b^2\sqrt{(x_b-x)/w},&x_a\le x\le x_b,\\
    0,&x_b\le x\le x_c,\\
    q^2(x-x_c)/w,&x_c\le x\le x_d,\\
    q^2,&x\ge x_d .
 \end{cases}                                                            \tag{4}
$$
In particular $\int_0^{x_b}\sqrt{-B}\,dx=\pi/8$. The length $X$ is in the $x$ coordinate. On the last interval a regular solution of the mode equation must be a multiple of $\exp(-mq(x-x_d))$. Indeed $R$ will be comparable to $\exp(-q(x-x_d))$, so the growing solution would give unbounded $d$ for $m\ge2$. The decaying solution will be verified regular at the pole below.

For each $m$ continue the positive decaying solution back to $x_c$ and set
$$
                 \mu_m=-D'(x_c)/D(x_c).
$$
It is independent of $X$. The solution remains positive and decreasing in $x$ through the positive ramp, by (2) starting from the right. Thus
$$
                0<\mu_m\le mq,\qquad
                  \mu_m\ge mq-m^2q^2w .
$$
For example the logarithmic slope $y=-D'/D$ solves $dy/d(x_d-x)=m^2B-y^2$ starting at $mq$, giving both bounds. The zero interval then gives the required slope at $x_b$,
$$
                 \lambda_m=\frac{\mu_m}{1+X\mu_m}.
                                                                            \tag{5}
$$
For $m=2$ continue the solution initialized at $D(0)=1,\ D'(0)=0$ to $x_b$ and set $A=D(x_b)$ and $V=-D'(x_b)$. Take
$$
                    X=X_*=\frac{A}{V}-\frac1{\mu_2}.                     \tag{6}
$$
The numbers satisfy
$$
 .7070<A<.7072,\qquad 2.3332<V<2.3338,\qquad
          4.3997<\mu_2\le4.4,\qquad .0755<X_*<.0760 .                    \tag{7}
$$
Indeed at $x_a$ the respective left values are $\cos(2b x_a)$ in $(.70712,.70713)$ and $2b\sin(2b x_a)$ in $(2.33338,2.33340)$. During the ramp $|D|<1,\ |D'|<3$ by integrating $|D''|\le4b^2$ up to any first equality. The resulting changes are at most $3w$ and $4b^2 w$. The other inequalities follow by substitution. The exact mode-two condition
$$
            D'(x_c)+\mu_2 D(x_c)=-V+\mu_2(A-XV)=0                       \tag{8}
$$
therefore has derivative $-\mu_2 V\ne0$ at the chosen length. All numbers defining the profile can be computed with arbitrary precision by scalar integrations. For instance on the square root ramp, solve the two first-order equations with $x=x_b-wt^2$ in the new parameter $t$, so all coefficients are polynomial.

## Actual shape, scale and two-sided reach

The bounds in this paragraph hold for the whole range $.0755<X<.0760$. Starting from the waist the first part has $f=\cos(bx)$ and $z=\tan(bx)/b$. At $x_a$,
$$
       .92388<f<.92389,\qquad .63140<-f'<.63142,\qquad
                              .25102<z<.25104 .
$$
All these trigonometric bounds and those for (7) follow, for example, from the alternating series through degree 13 and the next term, taking $3.14159265<\pi<3.14159266$. On the two short ramps the changes of $f'$ are bounded by $q^2w$, and those of $f$ by $w$, since $0<f\le1,\ |f'|<1$ there. In between $f$ is affine. A first exit from these bounds is excluded by the same estimates. At $x_d$ this gives
$$
             .875<f_d<.877,\qquad .630<v_d=-f'_d<.633,\qquad z_d<.353 .
$$
Use $z'\le1/.875^2$ from $x_a$ to $x_d$ for the last inequality.

The remaining part is an ellipsoid of revolution. Put
$$
   L=\frac1{\sqrt{f_d^2-v_d^2/q^2}},\qquad M=\frac{L^2}{q},\qquad
                          z_c^*=z_d+\frac{v_d M}{q f_d}.
$$
Direct substitution verifies $R^2/L^2+(z-z_c^*)^2/M^2=1$ with the given initial values and $-R^3R_{zz}=q^2$. Equivalently
$$
    f=f_d\cosh(q(x-x_d))-(v_d/q)\sinh(q(x-x_d)).
$$
Thus $f>0$ and the missing endpoint at $x=\infty$ is the regular upper pole. The reflected profile closes a $C^2$ sphere because $B$ is continuous and the waist data are even. The bounds above give
$$
        1.205<L<1.211,\quad .660<M<.667,\quad 0<z_c^*<.573 .
$$
Up to $x_d$ use $\sqrt{.875^{-2}+.353^2}$ for a radius bound. On the ellipsoid the squared radius is at most $L^2+(z_c^*)^2L^2/(L^2-M^2)$, by maximizing the quadratic in $z-z_c^*$. This is less than $1.40^2$.

The rates (3) are both less than $2.8$ in absolute value. On the negative part and the straight segment use $R\ge1$. On the positive ramp use $R\ge1/.877$ and $R_z>.630$. On the ellipsoid the largest absolute rate is $L/M^2=q^2/L^3$. For any signed normal offset $\xi$ with $|\xi|<.35$, the new height is $z-\xi R_z/\sqrt{1+R_z^2}$, strictly increasing with $z$ by (3), and the new radius $R+\xi/\sqrt{1+R_z^2}$ stays positive off the poles. At fixed new height the derivative of this radius in $\xi$ is $\sqrt{1+R_z^2}>0$. The same strict nesting holds at a pole of the smaller layer by the height range and positivity for the larger one. Thus all layers are embedded and disjoint. A nearest point gives a normal segment, proving reach at least $.35$.

For the regularity of the decaying solution at the pole put $y=\exp(-q(x-x_d))$. Then $R=y/(a_0+a_1 y^2)$ with $a_0>0$. Therefore $y=R$ times an analytic function of $R^2$ near zero. Both $R R_z$ and $z$ are analytic in $R^2$ there. By (2) the $z$ component of the field is $R^m\cos(m\theta)$ times an analytic function of $R^2$. The two horizontal components use frequencies $m-1,m+1$, times $R^{m+1}$ and analytic functions of $R^2$. These are analytic in the Cartesian disk at the pole. At the other joins (1) and (2) give $C^2$ coefficients since $f$ and $D$ are $C^2$. The waist reflection works by uniqueness with the even initial conditions. In particular (6) gives a true field on both halves.

## Uniform angular separation above the resonant mode

We prove the high-frequency assertion analytically. This is important for (4), since replacing the negative ramp by a jump changes the high-frequency matching condition. Run the ramp backwards with $t=x_b-x\in[0,w]$. Normalize the solution required from the cap by $Y(0)=1,\ Y_t(0)=\lambda_m$. It satisfies
$$
           Y_{tt}+\omega^2 Y=0,\qquad
           \omega=mb(t/w)^{1/4},\qquad \eta=\int_0^t\omega\,dt
                                                =\frac45 t\omega .
$$
Write $\theta$ for the lifted argument of $(Y,-Y_t/\omega)$, taken by continuous dependence from the case of zero initial slope where it starts at zero. Set $\delta=\eta-\theta$. At the left end $x_a$ the pair for the required solution is $(D,D'/ (mb))$, since $\omega(w)=mb$. Its angle is $\theta(w)$. The incoming waist solution has angle $-mbx_a$ in these same coordinates. The difference of the two line angles, modulo $\pi$, is
$$
                        m\pi/8-\delta(w).                                 \tag{9}
$$

First use zero initial slope and subscript the corresponding angle by zero. Differentiating the argument, with $\eta$ the independent variable, gives in both cases
$$
                 \theta'=1-\frac{\sin(2\theta)}{10\eta}.
$$
For zero slope $\theta_0$ tends to zero at the origin with $\theta_0/\eta\to 1/(1+2c)$, $c=1/10$. This follows by integrating $Y_{tt}=-\omega^2Y$ once. For $0<\eta\le1$,
$$
              \frac{\eta}{1+2c}\le\theta_0\le\eta .
$$
Indeed the angle stays positive by the equation at a zero, and cannot exceed $\eta$ before $\pi/2$. The lower bound follows by integrating $\theta_0'+2c\theta_0/\eta\ge1$. Consequently
$$
        \delta_0(\eta)\ge c\left(\frac{2\eta}{1+2c}
                                         -\frac{4\eta^3}{9}\right)          \tag{10}
$$
from $\sin u\ge u-u^3/6$. Positive initial slope only increases the lag at a fixed positive $t$. For example the linear map from $(Y(0),Y_t(0))$ to $(Y(t),-Y_t(t)/\omega(t))$ has negative determinant, so increasing the initial slope decreases the lifted angle.

For an upper bound at any target $t>0$, propagate the phase in the fixed scale $\omega(t)$. At time $s$ between zero and $t$ its derivative is
$$
           \omega(t)\big\{ (s/t)^{1/2}\cos^2\theta_{\rm fixed}
                                      +\sin^2\theta_{\rm fixed}\big\}.
$$
It starts at $-\arctan(\lambda_m/\omega(t))$ and ends at $\theta(t)$, with the lifts agreeing by continuity. Integrating just the lower bound $\omega(t)(s/t)^{1/2}$ gives
$$
          \delta(t)\le\frac{\eta(t)}6+\arctan(\lambda_m/\omega(t)).        \tag{11}
$$

For $\eta\ge1$ the change in lag from $\eta=1$ has absolute value at most $.11$. In fact
$$
     \sin(2\theta)=-\tfrac12(\cos(2\theta))'+c\sin^2(2\theta)/\eta .
$$
Use this in $\delta'=c\sin(2\theta)/\eta$ and integrate by parts. The boundary terms and the integral with $\cos(2\theta)/\eta^2$ cost at most $c$ altogether, and the last term costs at most $c^2$. At $\eta=1$, $\omega=5/(4t)\ge5/(4w)$, while $\lambda_m\le1/X$. By (10) and (11) this gives $.012<\delta(w)<.278$ whenever $\eta(w)\ge1$.

Otherwise at $t=w$ use (11) and (5) to obtain
$$
        \delta(w)\le \tfrac16+
                 \arctan\left(\frac{q}{b(1+.0755\,m q)}\right).
$$
This is less than $.843$ for $m\ge4$ and less than $.632$ for $m\ge10$. The lower bound from (10) is greater than $6\cdot10^{-6}$ for $m\ge4$, since $\eta(w)\ge4bw\cdot4/5$ in that case. Substitution into (9) now proves the uniform gap. For multiples of eight the lag itself separates the two lines. For $m=4,6$ the residues $\pi/2,3\pi/4$ exceed the upper bound $.843$. For larger even modes outside the multiples of eight all residues are at least $\pi/4$, while the lag is less than $.632$.

The Fourier argument needs no hypothesis of finite angular bandwidth. Each projection of a $C^2$ infinitesimal bending in the symmetry class satisfies the corresponding equations, and only the one mode remains by uniqueness of Fourier coefficients. For its normalization $D(0)=1$, the variations of the positive $x$ and $y$ intercepts are $-2$ and $+2$, respectively. Rigid motions cannot produce this change of the two opposite chord lengths. The nonzero derivative in (8) is a scalar control for the nonlinear matching problem.

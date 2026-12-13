# A skew intrinsic circle action with meridians in a pencil of half-planes is a spatial rotation

**Proved.** Consider a $C^2$ immersion on a product with a periodic coordinate $u$ and transverse coordinate $v$. Either $v$ is periodic, or its range is an interval with both ends collapsing to poles, with the length of $\partial_u$ tending to zero there. Suppose that the induced metric is invariant under translation in $u$ and that
$$
 X(u,v)=r(u,v)e_r(\Theta(u))+z(u,v)e_z,\qquad r>0,\qquad
               \alpha(u)=\Theta'(u)>0 .                            \tag{1}
$$
Here $e_r(\theta)=(\cos\theta,\sin\theta,0)$, $e_\theta=e_r'$, and $\Theta$ increases by an integral multiple of $2\pi$ on one period. The half-planes may turn at **nonuniform** speed. No orthogonality between $\partial_u$ and the plane sections is assumed.

After transverse arclength parametrization the mixed metric entry vanishes identically, the planar profile is independent of $u$, and $\alpha$ is constant. Thus intrinsic shift in these labels is just ambient rotation. There is also a $C^{1,1}$ version below for uniform angle. This rules out a static carrier for large material motion by a hidden circle action of this form, even with skew coordinates and an arbitrary noncircular starting profile. It does not assume that the closed surface is convex. The [warped planar-section result](./R940-planar-closed-geodesic-sections-of-a-warped-Hu-annulus-force-a-cylinder-or-a-surface-of-revolution.md) starts with zero mixed term. The main issue here is to force that hypothesis.

## The equations in one half-plane

Use common transverse arclength, possible because $|X_v|$ before reparametrizing depends only on $v$. Write the metric and its positive transverse determinant root as
$$
 E(v)\,du^2+2F(v)\,du\,dv+dv^2,\qquad
 L=(E-F^2)^{1/2},\qquad A=E'/2 ,
$$
where the prime on metric functions is differentiation in $v$. Write
$$
 T=X_v=\cos\phi\,e_r+\sin\phi\,e_z,\qquad
 U=-\sin\phi\,e_r+\cos\phi\,e_z,\qquad
 X_u=F T+q U+p e_\theta,\qquad p=\alpha r .
$$
Angles may be lifted locally. In particular $p^2+q^2=L^2$. Differentiation gives
$$
 \begin{split}
 r_u&=F\cos\phi-q\sin\phi,\qquad z_u=F\sin\phi+q\cos\phi,\\
 T_u&=\phi_u U+\alpha\cos\phi\,e_\theta,\\
 q\phi_v&=F',\qquad q\phi_u+p\alpha\cos\phi=A .                    \tag{2}
 \end{split}
$$
The last line uses $T_u\cdot T=0$ and $X_{uv}=T_u$.

Suppose $F$ is not identically zero. Take $v_0$ where $|F|$ has a positive maximum. For the polar case this exists in the interior because $|F|\le\sqrt E$. From now until the mixed term is eliminated all undifferentiated metric functions stand for their values at $v_0$, so $F\ne0$ and $F'=0$. The continuous intrinsic Gauss curvature is constant along this orbit. For clarity, the weak Gauss equation follows by smoothing the $C^2$ immersion in coordinates and passing in the distributional curvature of the metric. Equivalently the orthonormal coframe $Ldu,dv+Fdu$ gives $K L=-(A/L)'$ in distributions. Thus the curvature depends only on $v$, and continuity gives the claim on this specific orbit.

## Intervals where the in-plane conormal speed vanishes

Where $q\ne0$, (2) gives $X_{vv}=0$. With unit normal $(q e_\theta-p U)/L$ the mixed normal coefficient is
$$
         b=\frac{q\alpha\cos\phi-p\phi_u}{L}.
$$
Gauss therefore gives $b^2=-K L^2$, constant throughout this open set. It follows that
$$
               |T_u|^2=(A/L)^2+b^2                               \tag{3}
$$
is constant there and on its closure. This formula comes from resolving $T_u$ perpendicular to $T$.

If $q=0$ on the entire orbit, then $p=L$, $\alpha\cos\phi=A/L$ and $r=L/\alpha$. By (2),
$$
                \alpha'/\alpha=-F A/L^2,                           \tag{4}
$$
where here the prime is in $u$. Periodicity forces $A=0$ and $\cos\phi=0$, contradicting periodicity of $z$ since $z_u=\pm F$ with fixed sign. Hence $\{q\ne0\}$ is nonempty.

On any component of the interior of $\{q=0\}$ the same identities and (4) hold. If $A\ne0$ then $\alpha$ is strictly monotone on the interval and $\cos\phi=A/(L\alpha)$ has nonvanishing derivative up to both endpoints. Hence $\sin\phi$ stays nonzero there and
$$
       |T_u|^2=(A/L)^2+(FA/L^2)^2\,\cot^2\phi .
$$
The endpoint values differ by strict monotonicity of $|\cos\phi|$. This contradicts (3) because the endpoints are in the closure of $\{q\ne0\}$. If $A=0$ on the chosen orbit and one such interval exists, $\cos\phi=0$ there and the endpoint value of $|T_u|$ is zero. Then (3) and the same argument on all zero intervals give $T_u=0$ everywhere. This is again impossible since $\alpha>0$ would imply $\cos\phi=0$ everywhere, $z_u=\pm F$. This reasoning also excludes a vanishing constant in (3) when there are no zero intervals.

We have proved that $\{q\ne0\}$ is dense, $|T_u|^2=C>0$ on the whole orbit, and $b^2$ is constant there. Thus the continuous $b$ itself is constant.

## A first integral and the failure of axial closure

The orthogonal basis $T,T_u,T\times T_u$ now gives two constants $c=A/C$, $d=Lb/C$ with
$$
                X_u=F T+c T_u+d\, T\times T_u .
$$
Indeed $T\times T_u=\alpha\cos\phi\,U-\phi_u e_\theta$. Set $\theta=\Theta(u)$ and $V=d\phi/d\theta$. The component identities become
$$
       r=c\cos\phi-dV,\quad
       q=c\phi_u+d\alpha\cos\phi,\quad
       z_u=F\sin\phi+c(\sin\phi)_u+d\alpha\cos^2\phi .              \tag{5}
$$
If $d=0$, differentiating $r$ in (5) and using (2) gives $F\cos\phi=0$ and $r=0$, impossible. Thus $d\ne0$ and (5) implies $V$ is continuously differentiable. Put
$$
         \ell=\sqrt{\cos^2\phi+V^2}=\sqrt C/\alpha>0,\qquad
         B=F/(d\sqrt C).
$$
Comparison of the two formulas for $r_u$ gives
$$
          V_\theta=\cos\phi\,(\sin\phi-B\ell).
$$
Differentiating $\ell$ consequently gives $\ell_\theta=-B(\sin\phi)_\theta$. For some constant $a$,
$$
   \ell=a-B\sin\phi,\qquad
   V^2=(a-B\sin\phi)^2-1+\sin^2\phi .                              \tag{6}
$$
The $z$ closure in (5), using $du=\ell\,d\theta/\sqrt C$, requires
$$
             \int(\cos^2\phi+B\ell\sin\phi)\,d\theta=0              \tag{7}
$$
over one circuit.

If $V\equiv0$, then $\cos\phi\ne0$ by $r>0$, and the differential equation gives $\sin\phi=B\ell$. The integrand in (7) equals one. For a nonconstant solution every zero of $V$ is a strict turning point by uniqueness of the smooth system in $\ell>0$, and $\cos\phi\ne0$ there. The right hand side in (6) is a strictly convex quadratic in $\sin\phi$. Between successive turns the sine must reach $1$ or $-1$: otherwise the two distinct endpoint sine values would be roots with positive quadratic between them. After reaching that extreme, the first repeated root on the return is the starting sine value. In particular the two endpoint cosines have opposite signs. This contradicts $r=c\cos\phi>0$ at both turns.

It remains that $V$ never vanishes. The tangent angle then winds through a nonzero integral number of full turns. In (7) integrate over the angle $\phi$ in increasing order, with density $1/\sqrt{\ell^2-\cos^2\phi}$. The cosine-squared contribution is positive. The other term has nonnegative integral: pair opposite sine values $s,-s$ with $s>0$, and write $x^2=1-s^2$. The paired integrand is
$$
       Bs\left[
       \frac{a-Bs}{\sqrt{(a-Bs)^2-x^2}}
       -\frac{a+Bs}{\sqrt{(a+Bs)^2-x^2}}\right]\ge0
$$
since $w/\sqrt{w^2-x^2}$ is nonincreasing for $w>|x|$ and both arguments are in that interval. This completes the contradiction to (7). We have proved $F\equiv0$.

## Uniform angle at lower regularity

Suppose instead $X$ is $C^{1,1}$, with $\alpha$ a positive constant. The same arclength coordinate is $C^{1,1}$. In this case one can eliminate $F$ without taking curvature values on a specified orbit. Work locally in $v$ away from collapsed ends. The metric is Lipschitz and $A=E'/2$ has a locally Lipschitz representative by $K L=-(A/L)'$, since $K$ is bounded. This weak identity follows by local smooth approximation of the immersion, with its first jets converging uniformly and second jets bounded and converging in all finite $L^p$, then by using the above coframe of the limiting metric. All functions in (2) except derivatives are locally Lipschitz, with the derivative identities a.e.

Choose again a nonzero extremum of $F$ at $v_0$. On each rectangle with $q$ separated from zero, $\phi_u=(A-p\alpha\cos\phi)/q$ has a Lipschitz representative. In particular it differentiates $\phi$ along $u$ on every slice there, by the fundamental theorem on almost all slices and continuity. Also $\phi_v=F'/q$ a.e. Commuting derivatives on the rectangle gives
$$
 A'=\alpha^2\cos^2\phi+\phi_u^2+
               F'\left[-\frac{F\phi_u}{q}
                         -\frac{p\alpha\sin\phi}{q}
                         -\frac{q_u}{q}\right].                    \tag{8}
$$
For this computation differentiate $A=q\phi_u+p\alpha\cos\phi$ in $v$, using $q_v=\phi_u-F F'/q$, $p_v=\alpha\cos\phi$ and $q\phi_{uv}=-F' q_u/q$. Here $q_u=-p\alpha r_u/q$ is continuous on the rectangle. For a.e. $v$, (8) holds for all $u$ in the rectangle by continuity, and we can take one full-measure set for countably many such rectangles.

There are limiting pairs of $(F',A')$ along this full-measure set approaching $v_0$ whose convex combination has first component zero. Indeed the left and right mean slopes of $F$ have opposite weak signs at an extremum and the derivatives are locally bounded. Take clustered derivatives on the two sides, choosing ones with first coordinate at least $-o(1)$ and at most $o(1)$ respectively, interchanging sides if needed. Passing in (8) and taking this same combination gives
$$
               \alpha^2\cos^2\phi+\phi_u^2=C
$$
with a **single** constant at every $u$ with $q\ne0$ on the extremal orbit.

There $p^2+q^2=L^2$ and $p\alpha\cos\phi+q\phi_u=A$. Thus on each connected interval with $q\ne0$ there is a constant $b$ with
$$
 \alpha\cos\phi=\frac{A p}{L^2}+\frac{b q}{L},\qquad
 \phi_u=\frac{A q}{L^2}-\frac{b p}{L}.
$$
Indeed the perpendicular coefficient is continuous and has fixed square. Differentiate the first equality in $u$ and use $q_u=-p\alpha r_u/q$. This yields
$$
        -\sin\phi\,\phi_u=r_u\,\phi_u/q,\qquad
                     F\cos\phi\,\phi_u=0 .
$$
At any point with $q\ne0$ and $r_u\ne0$, a nonzero $\cos\phi$ would force $\phi_u=0$ on a neighborhood. Then $A=p\alpha\cos\phi$ is constant with fixed nonzero cosine there, contradicting $r_u\ne0$. At $q=0$ one necessarily has $r_u=0$ since $r\le L/\alpha$ at the fixed $v_0$. Hence either $r_u=0$ or $\cos\phi=0$ at every point. In the first case $|z_u|\ge |F|$ by the first line of (2), and in the second $|z_u|=|F|$. This contradicts periodicity since $z_u$ is continuous. Thus $F\equiv0$ also in this version.

## Removing the remaining plane motion

Once $F=0$, for each fixed $u$ the vector $(r_u,z_u)$ is the in-plane perpendicular to the unit section tangent multiplied by $q$. On $\{q\ne0\}$ the section is straight with constant unit tangent locally in $v$. This follows either from (2), extending across exceptional $u$ by continuity on rectangles, or by the planar inverse-coordinate argument of the warped-section test. Integrating in $v$ on a rectangle shows that the planar position has the form $a(u)+v b(u)$ there with $a,b$ of class $C^1$. Therefore $q$ is locally affine in $v$ and hence affine on each such component at fixed $u$. Both ends of a proper component have limiting value zero, using $|q|\le\sqrt E$ at collapsed ends. A full periodic straight section cannot close. It follows that $q=0$ everywhere. Equations (2) give $r_u=z_u=0$, and $\alpha r=\sqrt E$ gives constant $\alpha$. This proves both assertions.

For fixed-input refinement in the uniform-angle case, suppose one uses a Lipschitz positive metric of this invariant form in the interior of such a chart, and a uniform positive reach bound with errors tending to zero. The [material compactness argument](./R940-a-critical-curvature-density-point-locks-its-sign-through-every-exact-thick-sphere-motion.md#a-vanishing-strain-sequence-with-no-time-modulus) gives $C^{1,1}$ isometries in the limit. Whenever the limiting carrier has (1) with uniform angle and stays off the axis in the interior, all material shifts in $u$ on that carrier are rigid motions. This is a restriction on that way of generating amplitude. It does not exclude other isometries or meridians that turn out of these half-planes.

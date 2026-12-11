# Exact orthogonality and full first-form bounds on complete polar latitude bands

On the [curvature-area-exact closed sphere with the true body and registered polar disks](R634-quantitative-angular-and-transverse-metrics-in-the-exact-curvature-area-marking.md), choose any finite set of interior radii on either positive wing. There is an exact-curvature-area marking for which the two material columns are **exactly perpendicular on a whole open latitude neighborhood around every chosen radius**, all angles included. The starting parametrized circle itself is retained pointwise. Values of its angular length column and transverse radial length column therefore stay as in the preceding marking. When the selected circles are on the two actual polar disks of meridional radius $.10$, the complete first form on their open neighborhoods has relative length singular values in $(.980,1.020)$ south and $(.822,1.220)$ north. The closed physical surface, genuine outer collars and regular poles are retained.

Moreover, given any $\delta>0$, a *single* such marking can make the whole first-form bounds and exact orthogonality hold on finite unions of complete open latitude bands covering all but $\delta$ of the original material area of both these polar disks. The intervening thin bands can have large shear. In particular this statement does not yield a vanishing conformal-strain integral or an exact isometric cap.

Let $a(r)=\int_0^r K_g w\,dr$ be curvature mass per unit angle. Use the existing area-preserving marking on the positive interior; the prescribed area form is $da\wedge d\theta$ in the polar orientation. In a local isothermal coordinate $y=(y_1,y_2)$ of the fixed spatial surface write its metric as $e^{2\lambda}|dy|^2$ and its curvature form as $\rho(y)\,dy_1\wedge dy_2$ with $\rho>0$. From the prescribed parametrized starting circle solve
$$
       y_a=-\,\frac{J\,y_\theta}{\rho(y)|y_\theta|^2},
       \qquad J(y_1,y_2)=(-y_2,y_1)
$$
with the consistent orientation. This equation simultaneously sets $\rho\det(y_a,y_\theta)=1$ and $y_a\perp y_\theta$ on the fixed spatial surface. It is a well-posed smooth Cauchy problem on a whole sufficiently short two-sided annulus. In fact write $p=y_\theta$, $F(y,p)=-Jp/(\rho(y)|p|^2)$ and evolve
$$
      y_a=F(y,p),\qquad p_a=F_y(y,p)p+F_p(y,p)p_\theta .
$$
The principal matrix on $p$ is a scalar multiple of $J(I-2\widehat p\otimes\widehat p)$, which is real symmetric (the two-dimensional reflection anticommutes with $J$). The whole block system is symmetric hyperbolic, with smooth coefficients where $p\ne0$. The consistency error $p-y_\theta$ satisfies a homogeneous linear ordinary differential equation and vanishes initially. Local existence and uniqueness in isothermal charts thus glue on the compact initial circle, with its exact periodic and dihedral symmetries. The solution is a local diffeomorphism and an embedded annular parametrization on a sufficiently short collar by its positive Jacobian and the simple initial circle. This uses no analytic continuation in the elliptic direction.

At the starting circle the new angular vector is the old one. The signed product of the angular length and transverse radial length is fixed pointwise by curvature area and the unchanged spatial point. The orthogonal solution therefore realizes both old measured column bounds there, with zero tangential radial component. Continuity on the compact circle supplies the stated slightly widened bounds on a whole annulus about it. If a chosen radius is within an already orthogonal exact patch, keep that marking there. For radii fixed on the genuine outer collar the exact marking there already has the asserted orthogonality.

For a compactly supported extension, express the new annular parametrization in the previous material area coordinates. It is a symplectic map $H:(x,\theta)\mapsto(A,\eta)$, $x=a-a_0$, which fixes the central circle pointwise. Thus $A=x+O(x^2)$, $\eta=\theta+O(x)$ in smooth angular norms. Coordinates $(x,\eta)$ are regular after shortening the collar. Area preservation gives $\partial_\eta\theta=\partial_x A$. Consequently there is a smooth periodic function $S(x,\eta)$ with
$$
  S_x=\theta-\eta,\qquad S_\eta=A-x,\qquad S(0,\eta)=0 .
$$
The one possible angular period vanishes at $x=0$ and is constant in $x$. In particular $S=O(x^2)$, $S_\eta=O(x^2)$ and $S_{x\eta}=O(x)$. This construction respects the marked symmetries; under angular reflection the generating function acquires the orientation sign.

For any chosen buffer fraction $\gamma>0$, cut $S$ off in $x$ to equal its original value on $|x|\le h$ and zero on $|x|\ge(1+\gamma)h$. The generating equations $\theta=\eta+\partial_x(\chi S)$ and $A=x+\partial_\eta(\chi S)$ still define a symplectic diffeomorphism. The mixed derivative has size $O(h)+O(h/\gamma)$, less than $1/2$ by taking $h$ small enough, so the angular inverse exists everywhere. The map is a proper local diffeomorphism of degree one after extending by the identity, hence a diffeomorphism. It is the required orthogonal parametrization on the inner part and exactly the preceding material marking outside the buffer. Compact supports at finitely many disjoint circles may be chosen disjoint; no spatial modification or gluing of surfaces occurs.

On the compact radial region from each genuine polar cut to $.10$, arbitrarily small expanded intervals admissible by the foregoing construction form a Vitali cover. Select disjoint expanded intervals covering almost all the one-dimensional radial measure and then a finite collection covering all but an arbitrarily small remainder. Taking $\gamma$ small leaves an arbitrarily small total measure for their outer buffers as well. The same holds for the original material area because $a$ and $r$ here have smooth positive conversion weights, bounded above and below on these compact regions. Below the cuts the original marking is exactly isometric and orthogonal. The two collections lie on independent material wings and give one global marking. None of these area estimates bounds the shear on the discarded buffers uniformly as their relative width tends to zero.

## An exact mean derivative and a scalar curvature criterion on the orthogonal bands

Write $G=|Y_\theta|^2$ and let $K_X(a,\theta)>0$ be the physical Gaussian curvature after the above marking. On every such band the full material surface metric is
$$
         g_X=\frac{da^2}{K_X^2G}+G\,d\theta^2 .
$$
The orthogonal-coordinate curvature formula, using $K_X\sqrt{\det g_X}=1$, reads
$$
 \partial_a(K_X\,\partial_aG)+
 \partial_\theta\!\left[K_X\,\partial_\theta(1/(K_X^2G))\right]=-2 .
$$
There is an exact complete angular mean on each circle,
$$
       \frac{1}{2\pi}\int_0^{2\pi}K_X\,\partial_a G\,d\theta
       =2\,\frac{dw}{dr}=2(1-a).
$$
Indeed the positive disk inside it has prescribed curvature integral $2\pi a$, and the signed geodesic turning of its edge in these coordinates is $\tfrac12\int K_X G_a\,d\theta$. Gauss--Bonnet gives the identity with the stated polar orientation. It applies to every complete orthogonal latitude regardless of how the adjoining regions were marked.

In particular on a connected orthogonally marked positive band where the physical curvature function itself equals the target $K_g(a)$, equality of the full metric propagates from an overlapping genuine isometric latitude neighborhood. The displayed scalar equation for $G$ has strictly hyperbolic principal part $K_g G_{aa}-(K_gG^2)^{-1}G_{\theta\theta}$ while $K_g,G>0$. Its smooth periodic Cauchy problem is locally unique. The known target $G=w^2$ solves it in the same curvature-mass coordinate and has the same two initial rows, so continuation gives equality wherever these smooth positive coordinates exist. The hypotheses on $K_X$ and on an adjoining full orthogonal band have not been established on the two complete shoulders.

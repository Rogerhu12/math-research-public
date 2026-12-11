# The unregistered whole-image coefficient on the Hu–R520 closed sphere

Use Boyang Hu, *Smooth isometric bending of a closed sphere* (2026), Proposition 2.3 and Theorem 10.3, with the carrier and reference rescaling of [R520](../../visible-flex-new-mechanism/results/R520-arbitrarily-thick-exact-flexes-from-scaled-annular-reference-data.md). Fix the carrier, the reference rescaling, the shallow recess and the similarity ratio $a_0>0$ before varying the branch parameter $q$. They may be chosen with strict room for any prescribed $c<1/2$. Write $w=h'$ for the resulting reference radial slope before the final similarity. Normalize height on the outer flat collar. Let $\phi(r)\cos2\theta$ denote the physical second harmonic in $\partial_q z_q|_0$, absorbing the Fourier basis normalization into $\phi$. The branch changes the disk metric by $O(q^2)$; every motion below uses one fixed $q$ and has the single metric selected at that value. [Hu, §§2.3, 10.4–10.5](https://hexagonmath.org/pdf/2611.00534v1)

Define
$$
 A(r)=-\,4r^{-3}\int_{r_-}^r s^2 w(s)\phi(s)\,ds,\qquad
 N(r)=\frac{\phi(r)-w(r) A(r)}{\sqrt{1+w(r)^2}}.
$$
Extend the velocity by zero outside the annulus. If $S_{q,t}$ is the actual closed image at phase $t\in\mathbb R/\mathbb Z$ of R520, then
$$
 d_H(S_{q,0},S_{q,1/4})
       = 2a_0|q|\max_r |N(r)|+O(q^2),\qquad \max_r|N(r)|>0.              \tag{1}
$$
The implicit constants depend on the fixed carrier and profile. This is an image distance between complete embedded surfaces. The material height difference in R520 (4) takes a different first variation.

To see the formula, differentiate the normalized planar development $P_q$ at zero. The data depend smoothly on $q$ in every fixed smooth norm. One can see this directly by constructing an oriented orthonormal coframe from the positive planar metric, integrating its closed connection form from the fixed outer collar, and then integrating the resulting closed parallel coframe. On the filled disk both primitives exist; a fixed finite atlas with bounded paths gives smooth dependence of each fixed finite order. At $q=0$, $P_0$ is the identity. Its infinitesimal horizontal components are
$$
 \dot P=A(r)\cos2\theta\,e_r+B(r)\sin2\theta\,e_\theta.
$$
Indeed the first metric variation is zero. Fourier projection of the linear strain equations leaves only this forcing mode; a zero-strain planar displacement is a Euclidean infinitesimal motion, and its value vanishes on the outer open collar. The angular-angular, meridional-angular and meridional-meridional entries, respectively, give
$$
 A+2B=0,\qquad rB'-B-2A-2w\phi=0,\qquad A'=-w\phi'.
$$
Thus $rA'+3A=-4w\phi$. On the inner Euclidean disk the second mode vanishes because the planar development is a rigid rotation there. Integration gives the stated $A$. Dotting $(\dot P,\phi\cos2\theta)$ with the upward unit normal gives $N\cos2\theta$. If $N$ vanished throughout then $\phi=wA$ and $(1+w^2)A'=-ww'A$. The zero collar value would imply $A=\phi=0$, contrary to the normalization of Hu's seed. A quarter phase negates this normal mode. The carrier is stationary, and the final similarity multiplies normal speeds by $a_0$.

For completeness, if two smooth compact embedded families agree at $q=0$ as a common embedded surface $S$, with normal speeds $v_1,v_2$ after identification, then
$$
 d_H(S_{1,q},S_{2,q})=|q|\,\|v_1-v_2\|_\infty+O(q^2).
$$
Use the fixed tubular projection onto $S$. Its restriction to either surface is a diffeomorphism for small $q$ and the two normal graphs are $qv_i+O(q^2)$ in $C^1$. Pair points over the same base for the upper bound. At a base point maximizing the absolute graph difference, a nearest point on the second graph projects within $O(|q|)$ in intrinsic distance, by the upper bound and the fixed smooth inverse tubular charts. The normal component of the difference of the base points is $O(q^2)$; varying a graph height over this distance costs $O(q^2)$. Normal projection therefore gives the matching lower bound. Applying this to the closed graphs proves (1).

The fixed material shell can also serve as the entire grip $H$. R520 §3 retains all extreme points of its common compact convex hull $C_\eta$ on the pointwise fixed shell, which contains an open patch. A diameter direction of $C_\eta$ has opposite support planes at separation $D$; choose an extreme point of each support face. These are extreme points of $C_\eta$, hence fixed, and their distance is at least $D$ and at most $D$. Consequently $\operatorname{diam}F_0(H)=D$. Together with R520's $\delta_E>0$ (including reflections) and $\inf_t\operatorname{reach}S_{q,t}>cD$ for $c>.03$, the one missing quantitative conclusion here is the prescribed finite unregistered image displacement on the same allowed branch. A sufficient finite certificate based on (1) would bound its remainder by $Cq^2$ and exhibit an allowed value satisfying $2a_0|q|\max|N|-Cq^2\ge .05D$ inside the same tube neighborhood. Neither the asymptotic expansion nor the primary theorem supplies such a value.

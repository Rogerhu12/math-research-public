# A finite nonplanar isometric belt and cubic matching of two different polar caps

Let the central material annulus have coordinates \(x\in\mathbb R/(2\pi\mathbb Z)\), \(-a\le y\le a\), and metric \(dx^2+dy^2\). Its initial immersion is a circular cylinder with radius one. Two rotational initial caps can have different meridians. Their metric is fixed once both are chosen. Write \(t\) for meridional distance inward from each attachment towards its own pole. The belt normalizations below give the same positive circumferential curvature on both initial caps. Each cap is assumed to have an actual unit spherical polar disk and the regularity in [the quadratic and cubic pole calculation](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md).

## An actual finite belt with independent curvature and torsion data

Choose any smooth closed unit-speed space curve \(c(u)\) with \(\kappa>0\), Frenet tangent, normal and binormal \(T,N,B\), and \(\eta=\tau/\kappa\). If \(a\|\eta'\|_\infty<1\), the equation \(x=u+y\eta(u)\) has a unique inverse modulo \(2\pi\) for each material \(y\). Put
\[
 X(x,y)=c(u)+y[B(u)+\eta(u)T(u)] .
\]
This is the classical rectifying developable. Its generator and first form appear in Starostin and van der Heijden, *Equilibrium Shapes with Stress Localisation for Inextensible Elastic Möbius and Other Strips*, §2, equations (1)–(2). [Primary paper](https://doi.org/10.1007/s10659-014-9495-0)

Indeed \((B+\eta T)'=\eta'T\), whence \(X_x=T,\ X_y=B\) in the specified material coordinates. With the signed normal \(N\) its full second form is
\[
 (l,m,n)=\frac{\kappa}{1+y\eta'}(1,-\eta,\eta^2).
\]
Thus the exact belt has its original labelled metric, actual labelled boundary positions and actual transverse frame at both ends. Its only possibly nonzero principal curvature is \(\kappa(1+\eta^2)/(1+y\eta')\).

Both cosine-curvature and sine-mixed data in any even mode \(k\ge2\) are realized independently at the initial circle. Prescribe its unit tangent by
\[
 T=(-\cos\psi\sin\theta,\ \cos\psi\cos\theta,\ \sin\psi),\qquad
 \theta=u+s(a_k/k)\sin ku,\quad
 \psi=s f_k\sin(ku)/[k(k^2-1)].
\]
The horizontal integral is zero by a half-turn and the vertical integral by oddness. Integrate \(T\) with any fixed centering gauge. Writing \(e_r=(\cos u,\sin u,0)\), \(e_\theta=(-\sin u,\cos u,0)\), the vertical tangent variation \(g e_z\) gives \(\delta B=-g e_\theta+g' e_r,\ \delta\tau=g+g''\). The horizontal tangent-angle variation gives \(\delta\kappa=a_k\cos ku\) and no torsion. Consequently \(\delta l=a_k\cos ku,\ k\,\delta m=f_k\sin ku\) at \(y=0\). The same argument applies order by order: new tangent-angle and inclination coefficients at time order \(j\) enter the \(j\)-th frame data by these very same linear maps. Any lower-order forcing is retained. Finite sums of even sine harmonics keep both closure symmetries.

For the application below \(\psi=O(s^2)\). Then \(\kappa=(\cos^2\psi\,\theta'^2+\psi'^2)^{1/2}=\theta'+O(s^4)\), so through degree three the actual mean centreline curvature equals one. The mixed coefficients through that order are freely prescribed in the nonzero forced sine modes after subtracting their known lower-order terms. For example at degree three a product of modes two and four forces only two and six. The independence just proved applies to both. These are statements about exact closed curves with the designated time jets.

The curve can be joined to the original planar Poisson oval clock without changing its final marks. Add the prescribed finite tangent-angle and inclination corrections multiplied by a smooth cutoff supported in \(0\le s<\epsilon\) and equal to one near zero. The planar Poisson angle is \(u\) plus an odd \(\pi\)-periodic function, so the horizontal and vertical closure arguments still apply. The corrections and all fixed orders of material derivatives tend uniformly to zero with \(\epsilon\). At the initial circle the normal map of the belt is a smooth embedding for \(|b|\le .24\), also on a slightly extended material collar. By openness of compact \(C^1\) embeddings, the perturbed belt's signed normal map is injective and nonsingular for \(|b|\le .235\) for small \(\epsilon\); the correction is identically zero outside the small-time interval where this argument is used. There the known planar waist has inward radius at least \(.24\). This proves an all-time signed normal tube of the belt itself, including the tips of its two boundary circles. The cap-to-belt and opposite-cap reach questions for a completed moving surface require separate control.

## The two true cap equations

For any harmonic, let \(A=\sigma p\,l_k,\ F=kp^2m_k\) refer to the local cap coordinates, with \(p\) the rotational radius and \(\sigma=(1-p'^2)^{1/2}\). Throughout the belt \(p=\sigma=1\). At first order \(A'=F,\ F'=0\) in increasing \(y\), so the two cap inputs are
\[
 (A_\epsilon,F_\epsilon)=(a_k+\epsilon a f_k,\epsilon f_k),\qquad \epsilon=+1,-1 .
\]
The sign of the mixed form changes on reversing the radial coordinate. Writing \(\alpha_{\epsilon,k},\beta_{\epsilon,k}\) for the spherical \(F+kA\) of the homogeneous input columns \((1,0),(0,1)\), respectively, the coupled regular first-mode condition is
\[
 \det\begin{pmatrix}
 \alpha_{+,k}& a\alpha_{+,k}+\beta_{+,k}\\
 \alpha_{-,k}&-a\alpha_{-,k}-\beta_{-,k}
 \end{pmatrix}=0 .
\]
This includes caps without individual Neumann roots; the following cubic statement uses the explicit even start for which both caps have such a root.

Suppose each cap has a true regular frequency-two solution from \((1,0)\). Use its unit amplitude on the central circle and initially zero torsion to first order. The corresponding first forms share the exact belt. At degree two its only forced harmonics are zero and four. On either cap the zero solution and its pole follow from formula (3) of the linked result. It is zero on the cylindrical belt. Denote by \(b_{\epsilon,4}\) the irregular interface coefficient of the forced frequency-four solution with zero entrance data on that particular cap. Solve
\[
 \alpha_{\epsilon,4} A_{\epsilon,4}+\beta_{\epsilon,4}F_{\epsilon,4}+b_{\epsilon,4}=0,\qquad
 A_{\epsilon,4}=a_4+\epsilon a f_4,\quad F_{\epsilon,4}=\epsilon f_4 .
\]
A nonzero displayed two-by-two determinant at four gives a unique \((a_4,f_4)\). These parameters are the centreline curvature and mixed coefficients, implemented as above. Indeed \(m=O(s^2)\) on the belt, so \(n=m^2/l=O(s^4)\); the exact Codazzi system gives \(m_y=0,\ l_y=m_x\) through degree three. Thus the affine transport through the whole physical belt at these degrees is exact modulo higher time order. One-point frame alignment at each belt end and the smooth genuine polar disks give a global spatial quadratic jet by the flat-connection argument in the linked proof.

For each cap use its own matched quadratic data to compute
\[
 I_\epsilon=\int_{\mathrm{cap}_\epsilon}
 (4p A_1+\sigma p' F_1)
 \frac{M m_{24}-L(n_{20}+n_{24}/2)-N(l_{20}+l_{24}/2)}{l_0}\,dt .
\]
Here \(L,M,N,A_1,F_1\) denote that cap's unit first mode, and the primes point from its own waist to its own pole. The scalar cubic condition for the complete pair is precisely
\[
 I_++I_-=0 .
\]
Indeed the cubic Wronskian starts at \(W_\epsilon(0)=\epsilon f_3\) for the actual third frequency-two centreline mixed coefficient and obeys \(W_\epsilon'=-\)the displayed integrand. Its smooth pole value must vanish. These equations are simultaneously soluble exactly when their sum vanishes, with \(f_3=I_+\). The full annular frequency-two solution then matches a smooth disk by the spherical particular/regular homogeneous decomposition. If the two-by-two determinant at frequency six is nonzero, its two waist coefficients also fit both degree-three frequency-six targets, after subtracting each disk's smooth particular. No other frequency is forced for this start. Integration of the spatial connection therefore gives a global third time jet. This proof does not assert a continuum zero for any tested pair, convergence of the series, or finite cap closure.

Each \(I_\epsilon\) is affine in that cap's two matched degree-two entrance numbers. It must be evaluated at the pair solution: the two numbers obtained by separately forcing zero mixed curvature for symmetric copies of each cap need not have their signs or sum. For identical caps with invertible matching at four this construction gives \(f_4=0\) and reduces exactly to the single-cap cubic obstruction. For different caps it provides a new coupled scalar, and the underlying nonplanar belt has already been realized as a finite isometry.


## Solving directly for the physical width

Suppose additionally \(\alpha_{i,4}\ne0\) for each individual cap. Its own mirror-symmetric quadratic solution uses \(c_i=-b_{i,4}/\alpha_{i,4}\), and let \(z_i=\beta_{i,4}/\alpha_{i,4}\). Relative to that symmetric solution, a regular homogeneous change of unit incoming flux has inlet \((-z_i,1)\). Write \(J_i\) for the change of the integral \(I_i\) under this addition to the fourth harmonic, with the zero and first fields kept fixed. Let \(I_i^0\) be the original mirror-symmetric integral for that cap. Linearity of the fourth-harmonic transfer and affinity of the integral give
\[
 f_4=\frac{c_+-c_-}{2a+z_++z_-},\qquad
 I_++I_-=I_+^0+I_-^0+\frac{(J_+-J_-)(c_+-c_-)}{2a+z_++z_-}.
\]
Indeed the first cap requires \(a_4+(a+z_+)f_4=c_+\) and the other \(a_4-(a+z_-)f_4=c_-\). When \(I_+^0+I_-^0\ne0\), a possible nondegenerate physical half-width is therefore determined explicitly:
\[
 a_*=-\frac{z_++z_-}{2}
       -\frac{(J_+-J_-)(c_+-c_-)}{2(I_+^0+I_-^0)} .
\]
It must be positive and give nonzero matching determinants at four and six. If the original sum is zero, the unmultiplied equations above distinguish impossible, already compatible and singular cases. Selecting a different \(a\) changes the full initial metric by adding or removing a true isometric cylindrical belt before the experiment. Each chosen pair has one fixed width at all times. For initial geometric bounds previously based at width \(a_0\), raise each cap's ball-radius bound by at most \(\max(0,a-a_0)\): every upper cap point undergoes precisely this signed axial translation, with its altitude remaining nonnegative. The lower cap is treated in reflected coordinates. All initially disjoint signed parallels remain disjoint across the straight middle band by monotonicity at fixed height. Finite motion still requires consistency of all higher orders and the actual nonlinear cap boundary solve.

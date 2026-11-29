# R846. Equilibrium stress and the two physical boundary works on the complete source fillet

Use the same closed material ring, weak baseline, long S and terminal .174 fillet as R743/R750. The signed planar curvature convention is \(T=\gamma_s,\ T_s=k n,\ n_s=-kT\), with \(s\) true source arclength of period \(P\) and \(k_T=\int_0^P k\,ds=-2\pi\). The variables below live on the original material. A proper rigid motion of all positions and vectors gives precisely the R750 comparison frame at the selected phase.

## 1. An equilibrium stress measured against both true boundary circles

The terminal reference has
$$
 Z(u,s)=(x(u),\gamma(s)-Q(u)n(s)),\quad x'=c=\cos\theta,\quad Q'=p=\sin\theta,\quad
 \kappa=\theta',\qquad h=1+kQ>0 .
$$
The actual material ends of the nonconstant quarter turn are \(a=.602+.174(.0005)\) and \(b=.776-.174(.0005)\). On \(a<u<b\), \(0<\theta<\pi/2,\ c>0,\ \kappa>0\). Before \(a\) or after \(b\) there are the actual constant-angle parts. Take first an arbitrary compact cylinder \(J=[l,r]\times\mathbb R/P\mathbb Z\) inside that interval. With respect to \(du\,ds\) the diagonal stress has components
$$
 A=\frac{k}{c},\qquad D=\frac{\kappa}{h c^2},\qquad S^{us}=0.                  \tag{1}
$$
In the world frame the two tractions are
$$
 A Z_u=k(e_x-\tan\theta\,n),\qquad D Z_s=\kappa\sec^2\theta\,T .
$$
Here \(T,n\) have zero axial component. Their \(u\) and \(s\) derivatives sum to zero. In particular neither the numerator \(k\) nor the parallel factor \(h\) can be replaced by a value at a single shoulder.

For any periodic \(F=Z+V\) of class \(C^1\), set \(E=|F_u|^2,\ G=|F_s|^2\), and
$$
 W(u;V)=\int_0^P k(e_x-\tan\theta\, n)\cdot V(u,s)\,ds.
$$
The expansions of both squares, periodic integration by parts and (1) give
$$
 \int_J A(E-1)+D(G-h^2)
 =\int_J A|V_u|^2+D|V_s|^2+2\{W(r;V)-W(l;V)\}.                         \tag{2}
$$
A shift at one boundary contributes work. In particular \(V=d\) on the circle gives \(W=k_Td_x\), because \(\int k n=0\). For a circle rigidly rotated by \(\alpha\) about a parallel axial line and translated by \(d\), with \(d_x\) the axial translation, the result is \(k_Td_x-(P+k_T Q)(1-\cos\alpha)\tan\theta\). Indeed \(\int T_s\cdot\gamma=-P,\ \int T_s\cdot J\gamma=0,\ n\cdot Jn=0\), where \(J\) rotates the transverse plane by a right angle. Transverse translations and changes of the transverse rotation center integrate out. Distinct rigid boundary traces therefore need their own work even when each has exactly the source circumferential metric.

If the metric error on \(J\) has source-relative operator norm at most \(\eta\), let \(k_\pm=\max(\pm k,0)\). Since \(|E-1|\le\eta,\ |G-h^2|\le\eta h^2\), (2) proves
$$
 \int_J\frac{k_+}{c}|V_u|^2+D|V_s|^2
 \le \int_J\frac{k_-}{c}|V_u|^2+
 \eta\int_J\left(\frac{|k|}{c}+\frac{\kappa h}{c^2}\right)
 -2\{W(r;V)-W(l;V)\}.                                                    \tag{3}
$$
All the terms refer to the same position map. This necessary inequality measures the negative contribution and its location. It supplies no independent bound on the mixed Gram component. At the truly vertical stop \(c\) tends to zero. Formula (3) is asserted on compact inner cylinders. To pass (2) to an improper endpoint requires its actual boundary limit and integrable terms. Equality of two limiting position traces alone cannot be used to set the work there to zero.

## 2. Conditional rigidity and its exact range on the coupled material

The principal curvatures of \(Z\), for the normal \((p,c n)\), are \(-\kappa\) and \(k c/h\). Its Gaussian curvature is \(-k\kappa c/h\). Suppose \(F\) is a \(C^2\) isometric immersion on \(J\), and in each connected component of \(k<0\) in its interior there is a nonempty open patch on which \(F=Z\) in the **same world pose and material labels**. Both values and differential then agree there. Propagation is local in the elliptic region. At a boundary point of open agreement within that component the complete two jets agree by continuity. Choose the same height direction along their common normal. Nearby the Darboux equations for their two heights have the same metric coefficients. Subtraction gives the uniformly elliptic difference equation on a sufficiently small disc since both height Hessians are definite with the same sign; the cofactor-divergence formulation and bounded drift are exactly the hypotheses checked in R787. Planar projections of the two surfaces, after the height is identified, develop the same positive planar metric on the disc. Their Euclidean motions agree on the open overlap, hence on the disc. The open coincidence set is also relatively closed, and exhausts that component. This uses the interior unique continuation argument in R787; it assumes no continuation through a parabolic line. The helical form excluded in R787 is unnecessary here.

Assume in addition \(W(r;V)=W(l;V)\). This holds, for example, at two interior circles at which both physical positions agree. Formula (2) now has zero left side and zero boundary term. Every negative term vanishes by that elliptic agreement, while \(D>0\) everywhere. Consequently \(V_s=0\) throughout and \(V_u=0\) wherever \(k>0\). Since the true ring has nonempty \(k<0\) arcs, each circle contains an already fixed material point. It follows that \(V=0\) on the entire cylinder, including all zero-curvature plateaus. If the deformation is supported compactly inside the full open fillet, one can choose genuine interior cut circles outside its support; there is then an open initial coincidence patch in every positive-Gauss component. Thus **no isolated exactly isometric correction compactly supported in the rigid original fillet can change its position**. This applies to an isolated R842 perturbation on that reference, irrespective of how many extra periodic controls one allows inside its compact support. An original prescribed rim in the neighboring flat material, or equality just on one boundary curve, does not supply the required interior elliptic patch.

For an arbitrary already deformed parent \(B\) and an increment \(V\), the correct work identity for the *difference of their two metrics* has the additional term
$$
 2\int_J A(B_u-Z_u)\cdot V_u+D(B_s-Z_s)\cdot V_s.                       \tag{4}
$$
Indeed apply (2) to \(B+V-Z\) and \(B-Z\), then subtract. Formula (4) persists even if the parent is known to be isometric. Neither the rigid interior patches nor an equilibrium identity about \(B\) follow from a small parent Gram error. The R796–R842 coupled arrays allow motion on both sides of interior cuts. Their two tractions, their full six jets, and (4) are part of the actual problem.

## 3. Finite fields with complete-filleted signed balance and nonzero internal work

Take \(v=(u-a)/(b-a)\), \(m=(a+b)/2\), \(g=[4v(1-v)]^3/c(m)^2\) in \([a,b]\), and \(f=g c^2\), zero outside. Symmetry of the source turn gives \(c(m)^2=1/2\). This \(f\) is positive on the whole open turn, takes value 1 at \(m\), and its zero extension retains two zero derivatives at each end. Use the real upper main-shoulder labels \(s=1+v_{\rm main}\). On an open interval containing \([1.225,1.277]\) the source has constant
$$
 k_*=.0052/(.102\cdot.998)>0.
$$
Only the first basal pulse contributes there. Define \(j_i(s)=[1-((s-s_i)/.009)^2]_+^4\) using the periodic extension, with \(s_1=1.234,\ s_2=1.268\). Then \(\chi=j_1-j_2\), \(\int k\chi=0\), and \(\int k\chi^2=k_*\int\chi^2>0\). These genuine bumps avoid each zero/variable-curvature junction. In particular, they vanish on all the elliptic components \(k<0\).

Define \(I=\int_a^b f'^2/c\), \(H=-k_T I>0\), and
$$
 J= I k_*\int\chi^2\,ds+
 \left(\int_a^b\frac{\kappa f^2}{c^2(1+k_*Q)}\,du\right)\int\chi_s^2\,ds>0 .
$$
These are finite improper integrals: \(f'^2/c=c(cg'-2g p\kappa)^2\) and \(f^2/c^2=c^2g^2\); also \(1+k_*Q>0\). The positive mass, nonconstant \(f\), and the true positive sign of \(k_*\) give strict nondegeneracy. With either sign \(\alpha=\pm\sqrt{H/J}\), take any sufficiently small fixed \(\epsilon_*>0\) and the full phase parameter \(\epsilon=\epsilon_*\lambda,\ 0\le\lambda\le1\). The changed position on the reference is the actual axial graph
$$
 F= Z+\epsilon f(u)(1+\alpha\chi(s))e_x .                                \tag{5}
$$
The extent is the *whole nonconstant turn*. On every interior positive-Gauss component it moves for each \(0<\lambda\le1\). At the two hard regions it has the true zero change in position and all five material derivatives. Across the complete periodic seam those changes match. The axial displacement, two first and three second derivatives, in material order \(0,u,s,uu,us,ss\), are
$$
 \epsilon \big(f(1+\alpha\chi),\ f'(1+\alpha\chi),\
 f\alpha\chi',\ f''(1+\alpha\chi),\ f'\alpha\chi',\ f\alpha\chi''\big)e_x.  \tag{6}
$$
The signed boundary works vanish in the limits at \(a,b\): the transverse displacement is identically zero and the axial displacement tends to zero. The improper integrals in the *combined* (2) are legitimate here. For its linear axial term \(A c f'=k f'\), integrability holds separately. Thus the right side of (2) over the whole turn is precisely \(\epsilon^2(-H+\alpha^2J)=0\). This is a finite cancellation, not a linearized stress calculation. Yet on the actual circles \(v=1/4,1/2\), \(W=k_T\epsilon f\), and \(f(1/4)\le 27/32\). The work difference has magnitude at least \((5/32)|k_T\epsilon|\). Its two signs and the contribution of every collar remain necessary on any proper subcylinder.

Pointwise the three true metric changes for (5) are
$$
 \begin{aligned}
 E-1&=2\epsilon c f'(1+\alpha\chi)+\epsilon^2 f'^2(1+\alpha\chi)^2,\\
 F_u\cdot F_s&=\epsilon c f\alpha\chi'+\epsilon^2ff'\alpha\chi'(1+\alpha\chi),\\
 G-h^2&=\epsilon^2 f^2\alpha^2\chi'^2 .
 \end{aligned}
$$
In particular the last quantity is strictly positive on genuine open shoulder sets for every positive phase. This construction demonstrates how the *full* signed necessary test and both nonzero internal works can coexist with a nonzero, registered finite shape. No complete isometry follows. In the coupled continuation the two amplitudes are free, all R842 parameters retain their original values at zero new amplitude, and the three residuals about the actual parent include the terms (4). Acceptance still requires the original full Gram, hard open sets, seam and physical shell checks.

## 4. Source geometry and scope of the physical estimate

The axial graph has a \(C^2\) ambient extension near the compact embedded source fillet. One can use smooth local surface charts near the support, extend the scalar in a fixed transverse direction and patch by a finite partition. At the initial turn the nonzero radial chart derivative is \(x'=1\); at the vertical stop \(Q'=1\). A chart exists across both joins, where all two-jets of the displacement vanish. On distant shell parts choose zero extension, using sufficiently small neighborhoods of the compact arc including its genuine adjoining material. Treat a second reflected disc by its own rigidly transported field on disjoint material neighborhoods. For the full source its reach and strict macro margins then persist for sufficiently small fixed amplitude. Specifically, for an ambient displacement with \(\|DV\|_\infty\le e_1<1,\ \|D^2V\|_\infty\le e_2\), the ordered normal-chord calculation in R842 gives a lower radius \((1-e_1)^2/((1+e_1)/\tau_0+e_2)\) for an original embedded component of reach \(\tau_0\). Source displacements, support and all-pose diameter changes are bounded by the actual \(C^0\) displacement. For an unknown nonrigid complete parent, (5) only specifies a material perturbation; one must verify its full reach, supports, diameter, hard areas and both seam registrations afresh. In particular no embedded full-amplitude base shell is inferred from the existence of the above reference strip.

## 5. An elementary radial representative for the two actual solver columns

The numerical field uses a second, explicitly differentiable wave. All conclusions (5)–(6) and the definitions of \(I,H,J\) remain valid with
$$
 f_*(u)=[4v(1-v)]^3
    \exp\{(1-(v/(1-v))^2)/256\},\quad 0<v<1 ,
$$
extended by zero. It differs from \(gc^2\) in §3. This choice gives literal six jets from elementary operations, without assigning a separately integrated curvature to the derivative of a stored angle interpolant. The value is one at \(v=1/2\), and \(f_*(1/4)<.424\). It again changes on every open elliptic portion. The complete actual two free coefficients multiply \(f_*e_x\) and \(\sqrt{H_*/J_*}f_*\chi e_x\). Both signs of each coefficient are permitted; the four balanced seeds choose the two equal-magnitude absolute coefficients. Independent quadrature orders produce separate normalizing numbers and store their residual in each other's rule.

Here is the improper endpoint check for this distinct field. Write \(\delta=(b-u)/.174,\ e=.0005\). By reflection, \(c=\sin((\pi/2)S(e+\delta))\) with \(S\) the true convolved angle step. For \(0<\delta\le e\), retain the part of its mollifier integral \(z=-1+y,\ \delta/(4e)\le y\le\delta/(2e)\). Its positive-part numerator \(\delta-ey\) is at least \(\delta/2\); its kernel is at least \(\exp(-4e/\delta)/N\) with \(N=\int_{-1}^{1}\exp[-1/(1-z^2)]dz\). Hence
$$
 c\ \ge\ S(e+\delta)\ \ge\ \delta^2\exp(-4e/\delta)/(8e\cdot .998 N).
$$
In contrast \(f_*\) and each of its first two derivatives decay like a fixed power times \(\exp[-C/\delta^2]\) with \(C>0\) as \(\delta\downarrow0\). This proves absolute integrability for both \(I_*,J_*\), zero endpoint work, and positivity on the entire open turn. The positive root is computed on a true constant positive-\(k\) shoulder, checked against the physical ring. All nonlinear terms relative to a nonrigid parent remain as in (4); the shell gates and each of the three pointwise metric equations remain active.

The mathematical reference waves and their signs use exact integrals. A numerical full coupled trial has its own stored quadrature levels, Hessians and reference works. Its finite observations do not establish continuous all-point or all-phase qualification.

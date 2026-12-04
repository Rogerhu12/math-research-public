# Superlevel fluxes of the angular velocity on a positive polar disk

Let $X$ be an exact isometric polar disk for a smooth rotational metric. Orient the shape operator by $dN=dX\circ S$, require $S\succeq0$, and suppose $K>0$ in the free interior. A registered flat collar is permitted. On the hard circle let $P=|X_u|$, $e=X_u/P$, and $T=X_s$ point into the unknown disk, with $N=e\times T$. Its outward conormal is $-T$. The rotation generator $\partial_u$ is smooth and vanishes at the regular pole.

Suppose a convex closure of the disk contains a ball about $O$ and $V=(X-O)\cdot a>0$ on the entire polar disk for a fixed unit vector $a$. Write $Y=X-O$, $h=Y\cdot N$, $f=|Y|^2/2$. For any constant world vector $c$ set
$$
 w=\frac{Y\cdot X_u-c\cdot Y}{V},\qquad
 A=\frac{V^2}{h^2}\operatorname{cof} S .
$$
The cofactor here is the metric endomorphism $(\operatorname{tr}S)I-S$. On the whole material disk
$$
                 \operatorname{div}_g(A\nabla_g w)=0 .                 \tag{1}
$$
Consequently, for every threshold $\tau$ of the same registered boundary function, with $d\ell=Pdu$ and $\nu=-T$,
$$
  \int_{\partial D\cap\{w>\tau\}} A\nabla w\cdot\nu\,d\ell\ \ge 0,
  \qquad \oint_{\partial D} A\nabla w\cdot\nu\,d\ell=0 .              \tag{2}
$$

**The equation and the sign.** In a metric frame put $A_f=I-\nabla^2 f=h S$. The [squared-distance identity](R938-one-registered-squared-distance-and-its-scalar-curvature-defect-develop-a-whole-polar-surface.md) gives $\det A_f=K(2f-|df|_g^2)$. Differentiating its material rotations shows that $v=f_u$ is in the kernel of
$$
 {\cal L}v=h\operatorname{cof}S:\nabla^2v-2K\nabla f\cdot\nabla v+2Kv .
$$
Translations of $O$ give $v=Y\cdot b$ in the same kernel for every constant $b$. Codazzi gives $\operatorname{div}_g\operatorname{cof}S=0$, while $\nabla h=S\nabla f$. Hence $\mathcal L v=h^3\operatorname{div}_g(h^{-2}\operatorname{cof}S\,\nabla v)+2Kv$.
Subtract the equations for $V$ and $v$ after cross multiplication to obtain (1). For any smooth bounded nondecreasing $\Phi$, integration by parts gives
$$
 \oint_{\partial D}\Phi(w) A\nabla w\cdot\nu\,d\ell
       =\int_D\Phi'(w)\,\langle A\nabla w,\nabla w\rangle\,dA_g\ge0 .
$$
Increasing ramps converging pointwise to the open superlevel indicator give (2), including levels of positive boundary measure. A regular pole contributes no boundary.

The equation has a weak justification for a $C^2$ isometric immersion. For a finite rotation $\gamma$ its scalar difference quotient $v_\gamma$ satisfies the linear equation at the mean scalar $\bar f_\gamma=(f^\gamma+f)/2$ since the two-dimensional determinant and $|df|^2$ are quadratic. The covariant divergence of $\operatorname{cof}(I-\nabla^2\bar f_\gamma)=(1-\Delta\bar f_\gamma)I+\nabla^2\bar f_\gamma$ is $K\nabla\bar f_\gamma$ in distributions, by commuting the Hessian divergence and the gradient of the Laplacian. The equation can thus be read as a divergence plus first-order terms. Its coefficients converge uniformly, as do $v_\gamma,\nabla v_\gamma$ since $f\in C^2$. This gives $\mathcal L f_u=0$ weakly. Product rules with the $C^1$ quantities $h,V$ give (1); on a smooth registered hard collar the flux is classical, and a continuous limiting flux gives the same statement at its edge.

**A planar formula.** In an oriented orthonormal world frame $(b_1,b_2,a)$ project centrally onto $a\cdot y=1$. Set $\xi=(Y\cdot b_1,Y\cdot b_2)/V$ and $q=1/V$. Positive support puts at most one upper point on each ray. The position in this domain is $Y=(\xi_1b_1+\xi_2b_2+a)/q$. The Minkowski functional of the convex body centered at $O$, restricted to this plane, is $q$ and is convex. Direct differentiation gives
$$
 q_i=N\cdot b_i/h,\qquad II_{ij}=(h/q)q_{ij},\qquad
 \sqrt{\det I_\xi}=(h q^3)^{-1},\qquad
 \sqrt{\det I_\xi}\,A^{ij}=(\operatorname{cof}D^2q)_{ij}.
$$
Therefore $\xi_1,\xi_2,w$ all satisfy the same divergence equation. With the boundary traversed counterclockwise in the projective plane its flux measure equals
$$
                      w_1\,dq_2-w_2\,dq_1 .                           \tag{3}
$$
Subtracting a projected affine function from $f_u/V$ is allowed. On the material side put $\ell=\langle S e,e\rangle$, $m=\langle S e,T\rangle$. The same density with respect to $du$ is
$$
                   \frac{V^2}{h^2}(m\,w_u-P\ell\,w_s).                \tag{4}
$$
Here $w_u,w_s$ require only $X,X_u,X_s,X_{uu},X_{us}$ and $N$ on the registered circle. In an exact rotational frame $X_{us}=P_s e-PmN$. Equations (3) and (4) have the same sign since $(\partial_u,\partial_s)$ is the positive orientation and increasing $u$ goes counterclockwise around the projected disk. The boundary matrix $\int w_i A\nabla w_j\cdot\nu\,d\ell$ on the three functions is also symmetric positive semidefinite.

**Both positive denominators from the hard rim.** Use the [convex closure of the relieved rim](R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md). Require a strictly convex horizontal footprint containing the projection of a ball $\overline B(O,r_0)$ in its interior, and require every outward rim tangent plane to contain that ball on its inner side. Put the whole ball below the lowest rim height and require $\min_\text{rim}(X-O)\cdot a>r_0$, with $a_z>0$. Replace the lower graph in the closure argument by the lower graph of $\operatorname{conv}(\text{rim}\cup\overline B)$. Every projected boundary point has its unique original lift. The same supporting planes give the crossing-line slope inequality. Gluing to the candidate gives a locally convex closed sphere and hence a convex boundary. Its body contains the ball: at each projected point of the ball a lower-graph point and a point of $\operatorname{conv}(\text{rim})$ above the ball bound the full vertical interval. Thus $h\ge r_0$ everywhere. The artificial lower graph contains $O-r_0a$, a lowest point of this hull in direction $a$ because the whole rim lies strictly higher in that direction, and $a_z>0$. The support plane there, with outward normal $-a$, supports the convex completion: in a neighborhood of the contact the lower graph agrees with the strictly exposed ball patch since the rim is compact and has a strict directional gap. A strictly convex point on the upper disk cannot also have normal $-a$; the two contacts would give a boundary segment through that strictly convex point. No point of a prescribed flat entrance can be an interior height minimum if the known normals there avoid both directions $\pm a$. At a strictly convex interior minimum one must have $N=-a$. Hence $\min_D V$ is its positive rim minimum. For the exact original $.24$ cut, the certified bounds give $\min N\cdot X>.196-.24(.5832)>.055$, horizontal footprint inradius $>.293$, and $X_z>.83(.24)$. Thus $O=0,r_0=.04,a=e_z$ suffice there. A finite extension, including the stored $.008$ ruler, must check the hypotheses with its own data.

Equations (1)–(4) select superlevel sets of the angular motion. The registered Killing rotation flux has a different integrand and sums the entire circle. A negative superlevel flux excludes an exact positive polar continuation of that hard rim under the given hypotheses. A passing family of tests leaves the scalar equation and the complete spatial construction open. A sign on an approximate rim requires a separate transfer to the exact shoulder. An additional negative-curvature band changes the elliptic sign and remains available for the next whole-disk solve.

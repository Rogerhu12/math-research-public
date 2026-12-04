# The quarter turn of a mirror-registered embedded carrier has one global optimal rigid motion

Let $X$ embed a material sphere into $\mathbb R^3$. Use polar material coordinates $(s,u)$ in the upper half and their reflected copies in the lower half. Suppose the two vertical coordinate-plane reflections act on the actual world and on material longitudes in the registered way, and a third reflection across $z=0$ exchanges the two material halves without changing $u$. Register the first open upper quadrant with $x,y,z>0$ and the angle $u$ increasing from the positive $x$ mirror toward the positive $y$ mirror. Write $a_\alpha(s,u)=(s,u+\alpha)$ and $J(x,y,z)=(-y,x,z)$. For the reference carrier put
$$
 d(\alpha)=\inf_{O\in O(3),\ b\in\mathbb R^3}\;
       \sup_p |X(a_\alpha p)-OX(p)-b|.
$$

At the quarter turn one proper rotation attains this minimum over every point at once:
$$
 d(\pi/2)=\sup_p |X(a_{\pi/2}p)-JX(p)|.
 \tag{1}
$$
The supremum can be restricted to one closed upper material quadrant. At each $p$ set $A=X(p)$ and $B=X(a_{\pi/2}p)$. Writing the horizontal components as $a,b$, the square under the supremum is
$$
 |a|^2+|b|^2-2\det(a,b)+(A_z-B_z)^2.
 \tag{2}
$$

Indeed, a point of the surface on a spatial mirror has the same image as its material reflection. Injectivity forces it to lie on the fixed set of the corresponding material reflection. Each open material quadrant is connected and stays in the corresponding open spatial quadrant. Thus $\det(a,b)\ge0$ and $A_zB_z\ge0$, with the boundary cases given by continuity. The orbit under quarter turns and the horizontal reflection has eight members counted with multiplicity. Their source and target means vanish. The cross-covariance has the horizontal block $\det(a,b)J_h/2$ up to transpose, no mixed entries, and vertical entry $A_zB_z$. Orthogonal Procrustes gives (2) as the minimum mean squared residual. The particular rigid motion $J$ has this same squared residual at every one of the eight members. Every global pose has a maximum error at least the minimum root-mean-square error on each orbit, and $J$ attains all these lower bounds orbit by orbit. This proves (1), including if a point or an orbit lies on a fixed circle.

## A finite full-time upper bound conditional on the material metric

Assume the actual first form satisfies $I\preccurlyeq(1+\epsilon)(ds^2+P(s)^2du^2)$. On each polar chart choose a physical radial grid, a periodic angular grid and a finite grid of clock phases on the requested time interval. If a material point and phase have nearest grid labels with coordinate errors at most $h,k,a$, let $P_* $ bound $P$ between their two radial coordinates. Use the same motion $(O_j,b_j)$ measured at the nearest sampled phase for the entire phase cell. Suppose $M$ bounds every residual from these sampled source and target positions under their chosen motions. If each sampled position of the actual carrier is within $\delta$ of its recorded value, then
$$
 \sup_{\alpha} d(\alpha)\le M+2\delta+
 \sqrt{1+\epsilon}\left(\sqrt{h^2+P_*^2 k^2}+
                   \sqrt{h^2+P_*^2(k+a)^2}\right).
 \tag{3}
$$
Use the maximum over all covered chart cells with their own constants. The bound assumes access to the sampled target $X(s_i,u_m+\alpha_j)$ at its registered label. A periodic grid whose phase shifts permute the angular nodes satisfies this directly. The source and target move by at most the lengths of the two material coordinate segments. Orthogonality preserves the source-side error, while keeping the same motion throughout a phase cell removes any dependence on the center of rotation or on the derivative of an optimizing pose. The argument also works at a regular pole by a limit.

For a fixed static Euclidean-registered trial the sampled minimum on a single orbit is a lower bound. Formula (3) supplies a different result: it can exclude a whole neighborhood of sampled positions as a source of the requested visible material motion, conditional on the near-isometry bound. A full-time application must cover all retained hard pieces, including the waist and the entire shoulder. If the material time profile ranges over fewer angles, only that phase interval is required. If a separately constructed moving marked family differs from $X$ and $X\circ a_\alpha$ by at most $e_0,e_\alpha$ in the registered world coordinates, its minimax errors differ by at most $e_0+e_\alpha$. The same statement helps transfer a lower bound, with the errors deducted. The marks can destroy mirror symmetry, so (1) applies directly to the symmetric reference before this last perturbation estimate.

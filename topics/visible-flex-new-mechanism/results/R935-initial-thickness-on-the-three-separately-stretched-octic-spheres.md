# Initial thickness on the three separately stretched octic spheres

For each certified mixed ray take its own $q^2$ interval and the exact simultaneous octic rectangle. Separately take the binary reference and binary axes actually used in its physical load ladder. The six inputs have their own diameter and curvature bounds. The following complete ordered-ball test generalizes the earlier circular quartic check to the degree-eight profile and two different horizontal semiaxes; a principal-curvature test can also bound reach from above.

Put $P(z)=(1-z^2)U(z^2)$, where $U(v)=b+(1-b)v+a v(1-v)+d v(1-v)(2v-1)$. The surface is the zero level of $H(X,Y,z)=X^2/a_x^2+Y^2/a_y^2-P(z)$ on $-1\le z\le1$. This surface is embedded and regular provided $U>0$ there and its polar values are positive. At source height $z$ and target height $w$ put $r=\sqrt{P(z)}$, $s=\sqrt{P(w)}$, $d_z=w-z$ and $E=|s e_\beta-r e_\alpha|^2$ for the two azimuthal unit vectors. Write $K=P[z,z,w]$ for the second divided difference with the continuous derivative value at equal heights. The exact identity
$$
 \nabla H(\mathrm{source})\cdot(\mathrm{target}-\mathrm{source})=-E+K d_z^2
$$
comes from expanding the horizontal quadratic and the vertical polynomial at the source. If $m=\min(a_x^2,a_y^2)$, $M=\max(a_x^2,a_y^2)$, then the squared chord is at least $mE+d_z^2$ and the gradient magnitude is at least $g=\sqrt{4P(z)/M+P'(z)^2}$. The two inequalities
$$
 (g m+2\tau\epsilon)E+(g-2\tau\epsilon K)d_z^2\ge0,\qquad \epsilon=\pm1
$$
suffice for both ordered normal balls of radius $\tau$ at this source. They are affine in $E$, so it suffices to check $E=(r-s)^2,(r+s)^2$. Reflection in height reduces source heights to $[0,1]$ with targets still on $[-1,1]$.

For interval cells near equal labels the raw inequality may contain the common vanishing factor $d_z^2$. Put $p=P[z,w]$. For the same-azimuth endpoint one can replace $(E,d_z^2)$ by $(p^2,(r+s)^2)$, since $(r-s)(r+s)=-p\,d_z$. At $d_z\ne0$ the two pairs are positive multiples whenever $r+s>0$. At $d_z=0$ the same-azimuth pair is coincident. When $r+s=0$ and $d_z\ne0$, both points are poles, $E=p=0$ and the scaled pair is zero, hence the code requires a strict lower bound to use this replacement. For the opposite-azimuth endpoint the corresponding alternative is $(p^2,(r-s)^2)$. When $p\ne0$ and $r+s>0$ it is a positive multiple of the original pair. If $p=0$ and $r+s>0$, then $r=s$, so the alternative is zero and cannot give a strict pass. For $r+s=0$, the only noncoincident points are the distinct poles, again giving zero in the alternative. Thus an enclosure may accept each sign using its raw or its strictly positive rescaled test, or using two nonnegative coefficients directly. These statements include the polar limits. Horner recurrences evaluate both divided differences without dividing by $w-z$. A finite successful covering proves both normal-ball inequalities for every material pair. Equivalently the nearest-point projection is unique at all distances smaller than $\tau$: if $p$ is a nearest point to a center at distance $d<\tau$, the center is on its normal line, and comparing squared distances to any distinct $q$ gives the positive lower bound $(1-d/\tau)|p-q|^2$. Hence reach is at least $\tau$.

For a direct upper bound let the source lie in a principal meridian plane with horizontal semiaxis $A$, transverse semiaxis $B$. Reflection fixes this meridian, so its normal curvature is the curvature of the regular generating arc. The two principal magnitudes are
$$
 k_m=\frac{2A|2PP''-(P')^2|}{(4P+A^2(P')^2)^{3/2}},
 \qquad k_p=\frac{2}{B^2\sqrt{4P/A^2+(P')^2}} .
$$
At the poles these expressions have finite limits. The second follows from the implicit Hessian in the transverse tangent direction. Every positive local curvature lower bound $k$ gives reach at most $1/k$ by the limiting tangent-point quotient. The complete initial diameter is twice the maximum radius by central symmetry. Its upper and lower bounds come from the single-variable maximum of $M(1-v)U(v)+v$ as in the [physical load-ladder description](R935-three-separate-reference-endpoints-for-the-actual-mixed-octic-rays.md). A strict curvature witness below the required reach ratio rules out keeping that physical initial position, irrespective of subsequent time controls. A successful lower bound here concerns time zero. A failed sufficient pair-cover by itself supplies no upper bound.

These tests are evaluated from the official static job [142961103274](https://github.com/Rogerhu12/math-research-public/actions/runs/46736333906/job/142961103274), without repeating the selection, second-order inverses or mixed quartic integrations. The actual results require the public job.

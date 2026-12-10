# Changing the Gauss map while preserving separation of opposite normal sheets

Let $p\mapsto X(p)$ be an oriented closed embedded surface with outward unit normal $n$. Take a smooth odd, positively one-homogeneous diffeomorphism $H$ of $\mathbb R^3\setminus\{0\}$. Set $J(n)=DH(n)$, $m=H(n)/|H(n)|$ and choose $s>0$. For an odd support function $h$ on the unit sphere, write $b(m)=h(m)m+\nabla h(m)$. The following world uses the actual position and normal at every material point:
$$
Y_0=sJ(n)^{-T}X,\qquad Y=Y_0+b(m).
$$
Both $J$ and $b$ are even under the antipodal map. Euler's identity gives $J(n)n=H(n)$ and $D^2H(n)[v]n=0$. Thus $Y_0\cdot H(n)=sX\cdot n$ and $Y_0\cdot J(n)dn=sX\cdot dn$. Differentiating the first identity gives $dY_0\cdot H(n)=0$. The support contributes only a tangent vector to $dY$, so the new normal is $m$ on the oriented regular branch. For a tangent increment $u$ the exact jets are
$$
dY_0[u]=J^{-T}\{s\,dX[u]-(dJ[u])^T Y_0\},\quad dm[u]=\frac{(I-mm^T)J\,dn[u]}{|H(n)|},\quad
dY[u]=dY_0[u]+(\nabla^2h(m)+h(m)I)dm[u].
$$
They require only the original two space jets for the new metric and the two focal signs. A $C^3$ original physical chart before a $C^2$ material registration gives the stated $C^2$ new map.

**All opposite normal chords.** The map $n\mapsto H(n)/|H(n)|$ is an odd sphere diffeomorphism since $H$ and its inverse are positively one-homogeneous. If the new normals at $p,q$ are opposite, $n_q=-n_p$ and
$$
Y_p-Y_q=s J(n_p)^{-T}(X_p-X_q).
$$
The same identity holds at equal normals. Suppose the old reach is at least $R$, and $s\ge\sup_{S^2}\|J\|_{\rm op}$. Every opposite chord of the new surface then has length at least $2R$ by the [opposite-normal separation theorem](R940-anisotropic-affine-world-changes-and-odd-normal-supports-preserve-a-global-separation-of-all-opposite-normal-sheets.md). In a continuous family starting embedded, if each new map remains regular, every member stays embedded. At a first collision of distinct sheets the normals must agree up to sign, since transverse intersection persists under small $C^1$ perturbation. Either sign gives the displayed chord formula, impossible on the embedded original member. Compactness and uniform local immersivity exclude a new double point approaching the diagonal. Hence, once the changed surfaces meet the whole-domain local conditions
$$
(dY)^T dY\succ0,\qquad (dY)^TdY-r^2(dm)^Tdm\succeq0,
$$
their reach is at least $\min(r,R)$. More generally the nonlocal radius is at least $sR/\sup\|J\|$. These statements use the outward orientation at the initial state and an orientation-preserving regular branch. They apply also if the original embedded surface varies with time. A finite check of the tangent inequalities does not establish the whole-domain result.

**An explicit globally noncontracting world control.** For $|a|=1$, $\lambda>0$ take the smooth, even, positively two-homogeneous potential
$$
\Phi_a(p)=\tfrac12\sqrt{|p|^4+\lambda(a\cdot p)^4},\qquad U_a=\frac{\nabla\Phi_a}{3(1+\lambda)} .
$$
Convexity follows by taking the squared $\ell^4$ norm of the nonnegative pair $(|p|,\lambda^{1/4}|a\cdot p|)$, which is coordinatewise nondecreasing on this quadrant. At $|p|=1$ the Hessian of the quartic $q=4\Phi_a^2$ has norm at most $12(1+\lambda)$, and $q\ge1$. The Hessian formula $D^2\Phi_a=D^2q/(4\sqrt q)-(dq\otimes dq)/(8q^{3/2})$ therefore gives $0\preceq DU_a\preceq I$ throughout the punctured space by homogeneity. For any finite family of axes put
$$
H(p)=p-\sum_a c_a U_a(p),\quad c_a\ge0,\quad\sum_a c_a\le\theta<1 .
$$
Then $(1-\theta)I\preceq J\preceq I$. The subtracted term extends to a globally $\theta$-Lipschitz map at zero. The contraction mapping theorem solves $H(p)=y$ uniquely for every $y$; the inverse is smooth off zero. Thus one can take $s=1$ throughout. Unlike a constant anisotropic matrix, $J$ may vary across one connected surface. Dyadic nonnegative knot coefficients and their convex time interpolants preserve the global guarantee.

The Gauss curvature measure transforms according to $K_Y dA_Y=(m\circ n)^*d\omega$, where here $m(n)=H(n)/|H(n)|$ is the sphere map. Explicitly on the world its density factor relative to $K_X dA_X$ is $\det J(n)/|H(n)|^3$ for the positive branch, by the two tangent derivatives and $J(n)n=H(n)$. The odd support leaves this factor unchanged. The initial embedding may be fixed using zero controls at the first time. The resulting full induced metric, Hodge periods and endpoint witness motions must be evaluated on this same new family. No target metric follows from the nonlocal separation alone.

# One boundary mixture for the rotation, translation and pitch of the material motion

**Proved.** Let $X$ be a $C^2$ immersion of a compact connected disk, smooth with strictly positive Gaussian curvature in the interior. The second form uses $S=dN>0$, $N$ the oriented unit normal. Let $W$ be a smooth intrinsic Killing field (also denoting its spatial image by $W$), with the field and its first derivatives continuous up to the boundary. This includes the regular radial disk with a possibly parabolic rim in the [shifted-pair test](R940-every-nonvanishing-shifted-curvature-pair-on-a-radial-positive-cap-winds-at-most-minus-two.md); see there also for interior regularity under a smooth intrinsic metric.

Define the instantaneous Euclidean motion at each point by
$$
 dW=Y\times dX,\qquad C=W-Y\times X,\qquad H=Y\cdot C=Y\cdot W .
$$
The first equation has a unique solution: the skew tangential differential and the two normal derivatives give its three components. Put $U=(Y,C,H)\in\mathbb R^7$. Then for every compact subdisk, including the full disk,
$$
 U(\text{interior})\ \subset\ {\rm relint}\,{\rm conv}\ U(\text{boundary}).
 \tag{1}
$$
In particular every nonconstant linear combination of the **seven** entries has its extrema only on the boundary. At a given interior point a single probability measure on the boundary must give all seven entries by averaging, and one can require it to charge every open arc. This is not just a separate interval check of the turn and slide. Equivalently, for every pair of fixed vectors $a,b$, the scalar $(Y-a)\cdot(C-b)$ obeys the same maximum and minimum principle.

In material coordinates $dz^2+L(z)^2d\phi^2$ ($\phi$ arclength angle of period $2\pi$, $z$ increasing into the cap) write $T=X_\phi/L,\ V=X_z,\ N=T\times V$, and $k=S(T,T), m=S(T,V)$. With $W=X_\phi$ the actual rim data to average are
$$
 Y=-LmT+LkV-L'N,\qquad C=LT-Y\times X,\qquad H=-L^2m .
 \tag{2}
$$
Indeed $\partial_T W=-L'V-LkN,\ \partial_V W=L'T-LmN$. At a smooth closing pole $o$, $L\to0,\ L'\to-1$, so the required tuple is
$$
 (N_o,\ -N_o\times X_o,\ 0).
 \tag{3}
$$
Thus a candidate pole must pass a linear boundary feasibility test once its position and normal are specified. In (2) the factor is $L=PJ/(2\pi)$ when $u$ is waist arclength of period $P$ and the metric reads $dz^2+J^2du^2$.

## A common elliptic inequality

Write $R v=N\times v$ in a tangent plane and $D=\mathcal L_W S$ as a bilinear form, using the intrinsic flow of the Killing field. Then $D$ is symmetric, Codazzi, and $(\operatorname{cof}S):D=0$ by differentiating Codazzi and the intrinsic Gauss determinant along local isometries. The differential $A=dY$ takes values in the tangent plane: $dY(e_1)\times e_2=dY(e_2)\times e_1$ by commuting the mixed derivatives of the position variation. Differentiating the normal variation $\dot N=Y\times N$ and the scalar second form, the two frame-rotation terms cancel, giving $D(v,\cdot)^\sharp=A(v)\times N$. Thus $A=R D^\sharp$.

For arbitrary constant vectors $a,b$ and a real number $\lambda$ put $f=a\cdot Y+b\cdot C+\lambda H$. The exact differential is
$$
 df(v)=A(v)\cdot Z,\qquad Z=a+b\times X+\lambda W.
$$
Here $dC=-dY\times X$, so both terms from differentiating $Y\cdot C$ combine into $dY\cdot W$. The intrinsic covariant derivative of the tangent part $Z^\top$ has the form $\omega R-(Z\cdot N) S^\sharp$: the tangential derivatives of the ambient rigid field and of the intrinsic Killing field are skew.

Let $Q=\operatorname{cof}S$. In an orthonormal frame, tracing $\nabla^2 f$ against $Q$, the entire term from $\nabla Z^\top$ vanishes. Its skew contribution is $\omega Q:D=0$, and the other is proportional to $K\,{\rm tr}(A)=0$ since $SQ=K I$ and $D$ is symmetric. In the remaining term use $\nabla R=0$ and
$$
 Q^{ij}\nabla_iD_{j\ell}=Q^{ij}\nabla_\ell D_{ij}
      =-(\nabla_\ell Q^{ij})D_{ij}.
$$
Consequently $|Q:\nabla^2 f|\le c |D|\, |Z^\top|$ on each relatively compact interior chart. On that chart the least singular value of $A$ is bounded below by $c_1|D|$ with $c_1>0$: a nonzero symmetric matrix with $Q:D=0$ is indefinite, and one may normalize $|D|=1$ and use compactness. This proves
$$
 |Q:\nabla^2 f|\le c_2 |\nabla f|,
$$
including at zeros of $D$ or $Z^\top$, with local constants independent of the seven multipliers. The strong maximum principle applies locally; for example take a bounded drift $-(Q:\nabla^2 f)\nabla f/|\nabla f|^2$ off the critical set and zero on it. Interior extremizers force constancy throughout the connected interior. Only continuity is needed at the outer rim.

Separating hyperplanes now give (1), including strictness relative to the affine span. To see the full-support assertion, subtract a sufficiently small fraction of the boundary arclength mean from the target and renormalize: this stays in the convex hull by relative interior. Use an ordinary finite convex combination for the remainder and add back the arclength component. The same argument uses any fixed full-support probability for an irregular boundary.

For the completely symmetric two-axis data, a proposed axial pole may make (3) a weak check after group averaging. The force of (1) then also applies to every smaller subdisk and every intermediate physical meridian, without assuming that the solution inherits those symmetries. This is a necessary condition on an exact positive immersion, not a stability assertion under arbitrary $C^0$ Gram error.

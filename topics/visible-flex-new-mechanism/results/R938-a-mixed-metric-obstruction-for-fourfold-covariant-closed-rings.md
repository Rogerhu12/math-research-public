# A mixed-metric obstruction for the fourfold covariant closed rings

The fourfold construction of an R924 bridge has a positive answer for its angular metric. There is also a restriction on its mixed metric. Every exactly orthogonal family in this class has a stationary center and a constant axis direction throughout the bridge. The two required hard collars have different axis directions. Thus adjusting the 36 radial coefficients, or letting their radial dependence be arbitrary, cannot give an exact isometric bridge in this class.

## The first two modes of the four mixed terms

Let $S=\operatorname{diag}(R_{\pi/2},-1)$. At each material $s$, set $c(s)=(2\pi)^{-1}\int Y(s,\phi)\,d\phi$ and suppose that a $C^1$ proper orthogonal frame $G(s)$ makes $x=G^T(Y-c)$ satisfy
$$
x(s,\phi+\pi/2)=Sx(s,\phi).
$$
This holds for the rings of the preceding construction. Their angular derivative transforms by $S$ in the frame that includes the radial roll. Integration gives the displayed equation up to an additive vector, and taking the angular average sets that vector to zero. The circle derivative $b=x_\phi$ and the material derivative $x_s$ then obey the same relation. This uses the same material angle at every $s$.

Write $v=G^T c'$ and define $\omega$ by $(G^TG')u=\omega\times u$. The mixed metric at the four marked angles, with $j=0,1,2,3$, is
$$
F_j=x_s\cdot b+ v\cdot S^jb+\omega\cdot[(S^jx)\times (S^jb)].
$$
The cross product in the last term is $(-1)^jS^j(x\times b)$. Use complex horizontal coordinates $B=b_x+ib_y$, $H=(x\times b)_x+i(x\times b)_y$, $V=v_x+iv_y$, and $\Omega=\omega_x+i\omega_y$. Then
$$
F_j=x_s\cdot b+\omega_z(x\times b)_z+(-1)^jv_z b_z+
       \Re\{i^j(\overline V B+\Omega\overline H)\}.
$$
The four real characters $1,(-1)^j,\Re i^j,\Im i^j$ are linearly independent. Their coefficients therefore give the necessary identities
$$
v_zb_z=0,\qquad \overline V B+\Omega\overline H=0
$$
whenever $F_j=0$ for all four labels and all $\phi$.

## Why the horizontal rotation must vanish

Fix $s$. Assume this registered ring is regular, closed and real analytic in its material angle, and that its height $z=x_z$ is nonconstant. Since $b_z=z'$ takes a nonzero value, the second-frequency coefficient gives $v_z=0$. To treat the first-frequency coefficient write $X=x_x+ix_y$. The actual cross product is $H=i(zX'-Xz')$. If $\Omega\ne0$, conjugating the coefficient equation implies
$$
zX'-Xz'=\lambda\,\overline {X'}
$$
for a single complex constant $\lambda$ independent of the angle. As a real map $h\mapsto\lambda\bar h$ has a symmetric traceless matrix. Rotate the horizontal axes to diagonalize it with entries $\kappa,-\kappa$, where $\kappa=|\lambda|$. In the rotated axes $X=x_1+ix_2$, the two equations read
$$
(z-\kappa)x_1'=x_1 z',\qquad(z+\kappa)x_2'=x_2 z'.
$$
There is a nonempty open interval where $z\ne\pm\kappa$. There the two ratios $x_1/(z-\kappa)$ and $x_2/(z+\kappa)$ are constant. Thus the ring obeys two affine plane equations $x_1=A(z-\kappa)$ and $x_2=B_0(z+\kappa)$ on this interval. The two planes have independent normals. Real analyticity continues both affine equalities to the full connected circle, whose image would be in their common line. A periodic regular parametrization into a line is impossible, since its scalar coordinate attains an extremum. This also handles $\kappa=0$. Consequently $\Omega=0$. The same identity now gives $V=0$, since $B$ cannot vanish identically on a regular closed curve. Hence $v=0$ and $\omega$ is parallel to $e_z$.

This argument works at every nonconstant-height analytic ring. A planar ring lying in a horizontal plane has $b_z=0$. The coefficient identity alone then gives no condition on $v_z$ at that ring. Adjacent nonconstant-height rings can extend a previously established identity by continuity, but an open interval of such planar rings would need separate analysis. No planar exception occurs here.

## The two actual collars

In the registered frame the previously prescribed ring tangent is $D(s)b(r,\theta)$ with
$$
b(r,\theta)=\frac{(-\sin\theta+r^2\sin3\theta,\ \cos\theta+r^2\cos3\theta,\ -2r\sin2\theta)}{1+r^2}.
$$
The radial roll, when present, belongs to the outer frame $G$. The latitude $r(s)$ is strictly positive and finite. At fixed $s$ the unit-circle warp $\zeta=e^{i\theta}$ is analytic, has degree one and has denominators bounded away from zero by the parameter bound. It takes every angle, so that $-2Dr\sin 2\theta/(1+r^2)$ is not identically zero. The angular primitive is regular with speed $D>0$. In fact the ring is nonplanar: the first horizontal harmonics force the horizontal component of any constant normal to vanish, and its second vertical harmonic then forces its remaining component to vanish. The same conclusion about the tangent image holds if the degree-one warp reverses direction locally.

If the mixed metric vanished everywhere, the preceding section would give $c'=0$ and
$$
(G e_z)'=G(\omega\times e_z)=0
$$
throughout the connected material interval. On the left hard collar the actual frame is $I$. On the right hard collar it is the prescribed nontrivial tilt $O$, with $O e_z=(d,0,c_0)$, $d>0$. The two fixed axis directions differ. This suffices for the contradiction independently of how the hard centers are translated.

This excludes the exact mixed equation for the stated family, including its arbitrary radial pole and roll fields. The identity $|Y_\phi|=D$ and the true open-collar matches remain valid. The argument supplies no numerical lower bound for a sampled residual or for a $10^{-6}$ near-isometry tolerance. General zero-mean unit tangent fields need not transform by one spatial $S$ about a single moving center.

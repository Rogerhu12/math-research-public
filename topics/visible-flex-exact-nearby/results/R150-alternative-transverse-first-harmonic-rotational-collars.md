# R150. Transverse first-harmonic heights force genuine rotational end collars on every normal-sign-changing interval

**Status. Proved reduction for a new input.** The result concerns one Cartesian coordinate of an immersion, not a Cartesian Fourier bound on the immersion. The other two coordinates may have infinitely many angular modes. It supplies a positive cap-closing test and a finite differential system for the open belt. An exact belt crossing between such collars with the required geometry is still needed.

## 1. A rotation test using one height

Let $F:J\times\mathbb R/(2\pi\mathbb Z)\to\mathbb R^3$ be a $C^2$ immersion with first form $ds^2+a(s)^2d\theta^2$, $a>0$, and $C^2$ coefficient $a$. Choose a fixed unit vector $e$. Suppose that its height is
$$
x=e\cdot F=d(s)+b(s)\cos\theta+c(s)\sin\theta.
$$
Write $n=F_s\times F_\theta/a$, $\eta=e\cdot n$. If on every circle of an open connected interval $I\subset J$ the function $\eta(s,\cdot)$ assumes both signs, then on $I\times S^1$ the material circle action is induced by a single fixed axis of Euclidean rotations. If the belt is embedded, its parametrized orbits traverse their circles once.

**Proof.** The unit frame $(F_s,F_\theta/a,n)$ gives
$$
\eta^2=1-x_s^2-x_\theta^2/a^2=:P.
$$
At fixed $s$, $P$ is a nonzero nonnegative real trigonometric polynomial of degree at most two. There are at least two distinct zeros of $\eta$ on the circle since it changes sign. Each is at least a double zero of $P$ by nonnegativity. Multiplying by $z^2$, $z=\exp(i\theta)$, gives a nonzero polynomial of degree at most four. Consequently the two zeros are precisely double and there are no others. Denote their angles by $\alpha,\beta$. The real function
$$
L(\theta)=\sin((\theta-\alpha)/2)\sin((\theta-\beta)/2)
=\tfrac12[\cos((\beta-\alpha)/2)-\cos(\theta-(\alpha+\beta)/2)]
$$
has degree one and those two simple zeros. The polynomials $z^2P$ and $z^2L^2$ are nonzero scalar multiples because they have the same four roots counted with multiplicity. Thus $P=kL^2$ with $k>0$. On each complementary arc $\eta/L$ is a constant in $\{\sqrt k,-\sqrt k\}$. Since $\eta$ is $C^1$ in angle and the zeros of $L$ are simple, its derivatives from the two sides require the same constant at each zero. In particular $\eta$ itself lies in the real linear span of $1,\cos\theta,\sin\theta$.

The Euclidean Gauss formula gives $\nabla_g^2x=\eta\,\mathrm{II}$. Its three coordinate components
$$
x_{ss},\qquad x_{s\theta}-(a'/a)x_\theta,\qquad
x_{\theta\theta}+aa'x_s
$$
all have degree at most one in $\theta$. Each vanishes at the two zeros of $\eta$. Evaluation at two distinct unit-circle points has rank two on the three-dimensional space of affine linear functions on that circle: the two evaluation rows have first coordinate one and are distinct. Therefore each of the three components is a scalar multiple of $\eta$ on this whole circle. By continuity at the two zeros all entries of $\mathrm{II}$ are independent of $\theta$. This reasoning is circlewise and requires no choice of smooth nodal angles in $s$.

For every $\gamma$ the maps $F(s,\theta+\gamma)$ and $F(s,\theta)$ have precisely the same first and second forms, with the indicated oriented normals. A unique proper Euclidean motion $A_\gamma$ takes the second parametrization to the first on the entire connected band. Indeed at a single base point align the two oriented orthonormal frames and the positions. Along any coordinate path the Gauss–Weingarten equations with continuous coefficients and then the position equations give equality by uniqueness of linear ODE. Uniqueness also follows from the base frame. Hence $A$ is a continuous homomorphism of the circle, with $A_{2\pi}=\mathrm{id}$; continuity follows from the base frames and positions. The orbit average of a point is fixed by this compact group. After moving that point to the origin the homomorphism takes values in $\mathrm{SO}(3)$. The action is nontrivial because $|F_\theta|=a>0$. Its image contains a rotation of angle different from $0,\pi$ (use a nonidentity element near the identity); every image element commutes with that rotation, hence fixes its oriented axis. The common axis is thereby fixed and the action about it has angle $k\gamma$, $k$ a nonzero integer, by the continuous circle homomorphism law. If $|k|>1$, distinct material points on each circle coincide. This proves the last assertion. $\square$

## 2. Finite belt system and positive reconstruction from one collar

Write $H_{11},H_{12},H_{22}$ for the three displayed Hessian entries above, and $P=1-x_s^2-x_\theta^2/a^2$. One exact belt equation is
$$
H_{11}H_{22}-H_{12}^2=-aa''P. \tag{1}
$$
Its constant, cosine and sine coefficients of orders one and two give **all five real equations** in $(a,d,b,c)$ with no omitted Fourier modes. Equation (1) alone at $P=0$ does not guarantee an immersion. A reconstruction test which works even on a signed transition is as follows. Demand a signed $C^1$ square root $\eta$ of $P$, and $C^1$ periodic coefficients $h_{ij}$ with $H_{ij}=\eta h_{ij}$. Demand the Codazzi equations for $h$ with respect to $g$, and the Gauss equation $h_{11}h_{22}-h_{12}^2=-aa''$. These conditions are sufficient. On open sets $\eta\ne0$, smooth inputs satisfying (1) imply these extra two Codazzi equations automatically: $h=H/\eta$, differentiating $\eta^2=1-|\nabla x|_g^2$ gives $\partial_i\eta=-h_{ij}x^j$, and commutation of the third covariant derivatives of a scalar plus the Gauss relation gives Codazzi. Equivalently on these sets the positive definite metric $g-dx^2$ has zero curvature by the scalar graph curvature formula. Across a closed zero set with empty interior, if the $h_{ij}$ extend $C^1$, the two equations continue by continuity. When $\eta$ vanishes on a region of nonempty interior the Gauss–Codazzi and height-frame data there must be supplied, for example by an actual planar collar.

More precisely, suppose an initial open collar, with its known immersion and given height, realizes these first and second forms. Suppose also $d\eta=-h_{ij}x^j\,du^i$ everywhere (automatic off $\eta=0$, or on an actual collar). On the universal cover integrate the flat Gauss–Weingarten frame connection of $(g,h)$ with base position and frame from the collar; the symmetry of $h$ gives closed position differential. The deck shift has trivial Euclidean holonomy because the integrated position and frame already agree after one period on the actual initial collar. By uniqueness along paths it is trivial everywhere. To check the fixed height, the triple $(x_s,x_\theta/a,\eta)$ satisfies the same first-order frame-component equations as the projections of the integrated frame onto the initial vector $e$: the first two equations are $H_{ij}=\eta h_{ij}$ and the last is the prescribed $d\eta$ identity. Equality of the triples and of the initial heights gives $e\cdot F=x$ on the full belt. This proves closed angular reconstruction, with no separate row of period conditions at the far end.

If there is a second open interval where $\eta$ takes both signs on each circle, the first theorem recovers a genuine rotational cap collar there, even when its axis is different from the initial axis. For an embedded configuration cut within the two rotational collars, closing by smooth surfaces of revolution amounts to continuing each regular meridional profile to a smooth pole and checking avoidance against the rest of the surface. The circle equivariance on a neighborhood pays all angular matching conditions. Embedding, separation, reach and the held amplitude of the resulting assembly still require quantitative checks. Rotating the whole belt as a set without a static asymmetric piece does not prove noncongruence.

## 3. A restriction on the untwisted zero-mean trial

For $x=b(s)\cos\theta$, let $w=b/a$, $p=b'$. Then
$$
\eta^2=(1-p^2)\cos^2\theta+(1-w^2)\sin^2\theta,
\qquad a^2(w')^2=aa''(1-w^2).
$$
The second equality is exactly (1) at $\theta=\pi/2$. A connected active interval where $|w|<1$ therefore has $a''\ge0$. Suppose its two finite boundary circles lie in horizontal planar rotational caps, with the usual transverse coordinate $e$ in their common directions of horizontality, $|w|=1$ and $a'=\pm1$ at each. No such single interval exists. Indeed if the two slopes are equal monotonicity makes $a''=0$ so $w$ is constant. A decrease is also impossible. The remaining slopes are $-1,+1$. If $|p|=1$ throughout, $p$ is constant and $H_{22}(s,0)=0$ because $\eta(s,0)=0$. Thus $aa'p=b$ and $a^2-b^2$ is constant. The endpoint condition makes it zero, contradicting $|w|<1$. Otherwise at some $s$ one has $|p|<1$, and $\eta$ has a strict common sign there. At each of $\theta=\pi/2,3\pi/2$ the sign is constant throughout the interval since $|w|<1$. These signs therefore agree. At other angles continuity and the displayed square give the same weak sign: at any given station only $\theta=0,\pi$ can be zeros. Thus the Gauss map of the whole compact annulus lies in one closed hemisphere. It is constant on each boundary circle by planarity. The pullback sphere area form consequently has zero integral: on a neighborhood of the hemisphere choose a primitive of the area form by removing a point in the opposite hemisphere, and apply Stokes at the two constant boundary maps. But its integral equals $\int K\,dA=-2\pi(a'_+-a'_-)=-4\pi$. This contradiction rules out this simple bridge. The proof assumes the stated two planar boundary circles and does not classify more general end data.

The mean $d$ and varying phase in $(b,c)$ in (1) allow a transition normal whose zero need not occur at a flat planar circle, unlike the zero-mean untwisted example. Neither existence of a crossing nor the requested global thresholds follow from the finite system. The earlier R3 concerns finite bands of the *three embedding coordinates*, while larger-amplitude R623 bounds a highest height mode that vanishes on a circle with $a'\ne0$. In the present transverse test a flat initial plane with $x=a\cos\theta$ already has a nonzero first mode.

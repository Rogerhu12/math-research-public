# The full cylindrical Hessian controls cross-height normal balls on a positive-radius annulus

**Proved.** Let a $C^2$ embedded annulus be given in physical height $z$ and horizontal polar angle $\phi$ by a positive radius $R=A/H$. Here $A(z)>0$ and $H(z,\phi)>0$ are $C^2$ on an open set containing the parameter values used below. They may vary as design variables. For a prescribed $r>0$ the following condition suffices for both tangent balls of radius $r$ at a source point to avoid all the targets specified in the condition. It applies to curved horizontal sections and allows cross-height chords. The angular coordinate is taken modulo $2\pi$.

## The condition on a spatial chord

Write a world point as $(Y,z)$ with $\rho=|Y|>0$ and $\phi=\arg Y$. Define $F(Y,z)=\rho H(z,\phi)-A(z)$. In the orthonormal cylindrical frame its gradient and Hessian are
$$
 \nabla F=(H,H_\phi,\rho H_z-A'),\qquad
 M=D^2F=
 \begin{pmatrix}
 0&0&H_z\\
 0&(H+H_{\phi\phi})/\rho&H_{z\phi}\\
 H_z&H_{z\phi}&\rho H_{zz}-A''
 \end{pmatrix}.
$$
Indeed differentiation in the unit angular direction differentiates both the coefficient functions and the two horizontal basis vectors. The contributions to the radial-angular entry cancel. Since $H>0$, $N=\nabla F/|\nabla F|$ is a consistently defined unit normal on $F=0$.

Take source $p$ and target $q$ on this graph, $v=q-p$. If $|v|\ge 2r$, Cauchy–Schwarz already gives $2r|N(p)\cdot v|\le |v|^2$. For each remaining chord require that $F$ be defined along $p+tv$, $0\le t\le1$. Choose a source lower bound $0<m_p\le|\nabla F(p)|$. It suffices that, in the local orthonormal frame at each point of this chord,
$$
 -(m_p/r)I\ \preceq\ M(p+tv)\ \preceq\ (m_p/r)I.
 \tag{1}
$$
Indeed the exact value at the two ends is zero, so Taylor's formula gives
$$
 \nabla F(p)\cdot v=-\int_0^1(1-t)D^2F(p+tv)[v,v]\,dt.
$$
The integral of the weight is $1/2$. Dividing by the source gradient proves the stated chord inequality and hence $|q-(p\pm rN(p))|\ge r$. The target may be a source in another block with different gradient bounds. Both orders must be covered if both ends carry balls. Verifying this inequality for an entire closed smooth embedded surface gives reach at least $r$ via the two-point characterization of reach. Applying it to a subannulus accounts only for the source and target pairs covered there.

## A convex design test for physical cells

Suppose both horizontal endpoint radii of a short chord are at least $R_0>r$. Its horizontal component satisfies
$$
 |(1-t)Y_p+tY_q|^2=(1-t)|Y_p|^2+t|Y_q|^2-t(1-t)|Y_p-Y_q|^2
       \ge R_0^2-r^2 .
$$
The upper horizontal radius is at most the larger endpoint radius, and the height lies between the endpoint heights. These bounds keep the whole chord away from the polar axis. The entire angular sweep must also be covered. On cut rims whose height depends on angle, part of the chord can lie outside the graph's parameter strip. In this case one needs either an actual extension of $F$ to that part of the chord or a separate estimate for the pair.

On a cell with $\rho\in[a,b]$, $a>0$, the displayed matrix is affine in the two scalars $\rho$ and $1/\rho$ when $(z,\phi)$ are fixed. Test its two Loewner inequalities at the four vertices of $[a,b]\times[1/b,1/a]$. Convexity covers the entire radial interval. For a unit covector $w_p$ specified in the cylindrical components at the source, one may impose the linear condition $w_p\cdot\nabla F(p)\ge m_p$. For a source-radius interval at fixed $(z,\phi)$ its two endpoint tests suffice. These assertions hold for every $(z,\phi)$ in a cell once the coefficients there have enclosing bounds. For a finite parametric family with affine $H,A$, with fixed covectors, fixed physical cells and fixed $r$, the resulting exact matrix and source constraints are convex in the coefficients and the $m_p$. The positive gauge $A$ allows a change in the defining function even when the graph stays fixed.

There is also a weaker directional version. In a subinterval $[t_j,t_{j+1}]$ enclose the unit chord vector *in the local cylindrical frame*, which varies even for a straight world chord. If $b_j$ bounds $|D^2F[\hat v,\hat v]|$ there, the exact sufficient inequality is $\sum_j[(1-t_j)^2-(1-t_{j+1})^2]b_j\le m_p/r$. For a family of moving chords the direction sets and the traversed cells must themselves enclose all the motions under consideration. Neither a negative test margin at a finite station nor an indefinite Hessian proves a normal-ball penetration.

## The finite calculation on the wide surface

The accompanying implementation starts at the saved 117-control surface of run 47406186763. Compact radial controls preserve both registered edge two-jets. The new denominator is $H=q_0(A+b)$ with $q_0=1/R_{\rm old}$; $b$ is an angular Bernstein field times a radial B-spline field vanishing through order two on the edges. Two bounded height functions vary $A$. Its lower bound and the absolute bounds on $b$ give $H>0$ on the entire parameter strip. The original material chart and radial reference metric stay fixed. The numerical design uses selected short chords at three interior parameters, two source-radius endpoints, and four radial box corners. It computes the eigenvalues of the full matrix at those sites and measures the two principal curvatures and both ordered ball distances again on the changed Cartesian surface. Certification of (1) on all physical cells is a separate requirement.

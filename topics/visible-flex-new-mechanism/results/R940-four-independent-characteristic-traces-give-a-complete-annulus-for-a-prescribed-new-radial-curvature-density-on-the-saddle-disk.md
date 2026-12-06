# A fixed prescribed change in radial negative curvature admits a full annulus of Gauss–Codazzi solutions with four independent characteristic traces

Write $g=e^{2\sigma(p)}(dX^2+dY^2)$, where $p^2=X^2+Y^2$ in Cartesian coordinates rotated to the two asymptotic directions of the Enneper disk. Put
$$
 q=.865766,\quad w=.0004,\quad \eta=.0007,\quad
 C(p)=2\exp[-.0002S((p-q)/w)] .
$$
Here $S=0$ for $x\le0$, $S=1$ for $x\ge1$, and on $0<x<1$ let $S=b(x)/(b(x)+b(1-x))$, $b(x)=\exp(-1/x)$. Use the original $\sigma=\log(1+p^2)$ through $q$; beyond it solve $(p\sigma')'=p C^2e^{-2\sigma}$. The metric is smooth, $K=-C^2e^{-4\sigma}<0$. This one radial metric remains fixed when the four traces below vary. It differs from an extension of the original Enneper metric on the outer annulus.

Put $c=\log C$, and let
$$
 (L,M,N)=\frac C{1-AB}\big(2A,\,1+AB,\,2B\big).
$$
Gauss holds identically. The conformal Codazzi identities are $L_Y-M_X=\sigma_Y(L+N)$ and $N_X-M_Y=\sigma_X(L+N)$. Direct substitution gives
$$
 A_Y-B A_X=F=(A+B)(\sigma_Y+A\sigma_X)
               +(1-AB)(c_X-Ac_Y)/2,
$$
$$
 B_X-A B_Y=G=(A+B)(\sigma_X+B\sigma_Y)
               +(1-AB)(c_Y-Bc_X)/2.
$$
At $(A,B)=(0,0)$ the source usually has nonzero terms on the transition. A copy of the unperturbed second form consequently fails Codazzi there.

Use characteristic labels $(\alpha,\beta)$. Let $P=X_\alpha,\ Q=Y_\beta$ in this paragraph, and solve
$$
 \begin{array}{lll}
 X_\alpha=P,& B_\alpha=GP,& Q_\alpha=(AG-F)PQ/(1-AB),\\
 Y_\beta=Q,& A_\beta=FQ,& P_\beta=(BF-G)PQ/(1-AB).
 \end{array}
$$
The data on $\beta=0$ are $A=a_0(\alpha),\,P=1,\,Y=-\int_0^\alpha a_0(t)\,dt$, and on $\alpha=0$ are $B=b_0(\beta),\,Q=1,\,X=-\int_0^\beta b_0(t)\,dt$. Each of the four smooth one-sided functions vanishes on the original disk and has absolute value at most .002. Thus the equations encompass both signs of each coordinate with matching data. They give $X_\beta=-BQ,\ Y_\alpha=-AP$ by differentiating the integral equations, using $\partial_\alpha(X_\beta+BQ)=P_\beta+GPQ+BQ_\alpha=0$ and the analogous second identity. Their determinant is $(1-AB)PQ$.

On any closed past rectangle in a quadrant these are six ordinary Volterra integral equations, each along its designated characteristic. On a small rectangle the integral operator contracts in the supremum norm by the local Lipschitz constants multiplied by the side lengths. Covering a finite past rectangle by such rectangles proves uniqueness and continuation for bounded values that stay away from $AB=1$. Parameter differentiation gives the analogous linear integral systems for the derivatives, and smoothness follows to each finite order. In the label disk $p_{\rm lab}\le q$, every such past rectangle is entirely on the original solution $A=B=0,\ P=Q=1,\ (X,Y)=(\alpha,\beta)$.

For the outer annulus, let $h_\alpha,h_\beta$ denote the lengths outside the original disk along the two incoming coordinate segments at a label. In the disk $p_{\rm lab}\le q+\eta$ each is at most $d=\sqrt{2q\eta+\eta^2}<.03483$. Also $h_\alpha h_\beta\le \sqrt2\,d^3/q<.000070$. For the latter bound, one terminal coordinate has magnitude at least $q/\sqrt2$. The exited length on its segment is the difference of two square roots and is at most $d^2/(q/\sqrt2)$, while the other length is at most $d$. The same estimate holds when a segment begins outside the original disk on an axis, using its axis distance and the other coordinate's magnitude $>q$.

Start with $\max(|A|,|B|)\le .06,\ 1/1.1\le P,Q\le1.1$. On the needed physical neighborhood the radial equation gives $|\sigma'|\le1.01$; for instance $p\sigma'(p)=q\sigma'(q)+\int_q^p sC^2e^{-2\sigma}ds$ and the interval through $q+.004$ suffices. For $1/3\le x\le2/3$, the logit derivative estimate $|S'|\le(x^{-2}+(1-x)^{-2})/4\le2.813$ holds. On $x\le1/3$, put $v=1/x\ge3$; then $|S'|\le e^{1.5-v}(v^2+2.25)\le 11.25e^{-1.5}$, and symmetry covers the other side. The resulting conservative bound $|S'|\le4.5$ gives $|\nabla c|\le2.25$. Therefore $|F|,|G|<1.34$ and the integral equations give $\max(|A|,|B|)<.002+1.34(1.1)d<.054$, $\max(|\log P|,|\log Q|)<.055$. For the map, integrate $X_\beta=-BQ$ and $Y_\alpha=-AP$, starting with their respective axis values. The two contributions from prescribed traces cost at most $(1+1.1).002\,\eta$ per coordinate: the axis contributions have support only on the parts outside $q$. The integrated source term costs at most $1.34(1.1)^2h_\alpha h_\beta$. Thus each component differs from its original label by less than .000117. This closes the bootstrap on physical radius as well. The diagonal error in the Jacobian is $e^{.055}-1$ and its two off-diagonal entries have absolute value less than .060; hence the Jacobian differs from the identity in operator norm by less than .13 throughout the convex label disk. The map is injective, preserves orientation, and sends its boundary outside the physical disk of radius $q+w$, since $\sqrt2(.000117)<\eta-w$. Its image contains the origin and, by degree, covers that entire target disk.

Integration of the compatible Gauss–Weingarten system gives a single-valued immersion on the physical disk. The original open disk, including all its material labels and frame, agrees exactly with the starting immersion after one ambient rigid motion. Different traces on a physical coordinate axis within the target change the second form. They cannot be a rigid motion of an immersion already fixed on the starting open disk. To ensure a nontrivial difference on the target itself, take the differing trace on an interval strictly inside $q<p<q+w$. Coordinate changes off an axis are included in this conclusion: the characteristic axis is obtained by integrating the same geometric characteristic data backward from each fixed point, so equality on the full target would give identical traces there.

## Size of the changed metric and the material shell

Write $\sigma_0=\log(1+p^2)$. On $q\le p\le q+w$, integrating the radial equations under $|\sigma-\sigma_0|\le10^{-8}$ bounds $|\sigma'-\sigma'_0|$ by
$$
 \frac{q+w}{q}\,w\,\frac{4}{(1+q^2)^2}
          \big(\exp(2(.0002+10^{-8}))-1\big)<2.2\,10^{-7}.
$$
A second integration closes the bootstrap with $|\sigma-\sigma_0|<9\,10^{-11}$. At $p=q+w$ the ratio of the two absolute Gaussian curvatures is $\exp[-.0004-4(\sigma-\sigma_0)]$; this changes the Gaussian curvature magnitude by more than 399 parts per million. This is a new target radial metric. The four input traces in the physical computation have amplitudes .0016 and −.0006 on the positive and negative first axis, and −.0012 and .0008 on the positive and negative second axis. Each multiplies $S((|t|-q)/w)$.

In the added annulus, $|A|,|B|<.054$ and $|C-2|<.0004$. The difference of the two coordinate second-form matrices in the global natural Cartesian axes has absolute row sums below .231, from $2C(.054)/(1-.054^2)$ on the diagonal and $.0004+4(.054)^2/(1-.054^2)$ off diagonal. This proves a principal-curvature norm below .74, using the positive conformal factor at $q$. Along each fixed radial material ray the two orthonormal polar frames agree at $q$; in a radial conformal metric there is zero in-plane connection along the ray. Its difference of angular velocities is bounded by $.231/(1+q^2)$ plus the conformal-factor error from the preceding paragraph, thus below .133 in the coordinate $p$. The frame difference in operator norm is below .000054 over width $w$. The position difference is below $2.0\,10^{-8}$, by integrating the difference of the radial length factors and the linearly growing frame error. These bounds compare with the actual original Enneper extension on every material point.

Every point of the new annulus is joined to the original disk by a material radial segment of length below .000701. For the whole-disk two-sided ball test, the unchanged interior has curvature at most 2. Material pairs with planar separation at most .85 have a path of length below 1.49. The radial metric has strictly convex boundary $1+p\sigma'>0$, so an intrinsic minimizing geodesic is available in the disk for the short-pair sine-kernel bound at $B=2,r=.4997$. For the remaining pairs the original chord $d>.21$ and its sharp half-radius ball give the signed lower bound $(1-2r)d^2-(4 e_X+2r e_N)d-4r e_X$, positive throughout with $e_N=.000054,e_X=2\,10^{-8}$. The disk is embedded: for separated points the same chord bound suffices, and for material separation at most .85 the short geodesic turning bound gives a strictly positive chord for distinct endpoints. The normal strip on the disk counts its ordinary normal lines, without an exterior normal cone on the boundary. Bounds between this disk and a static second piece still require that piece's true clearance and size estimates.

Here the input has fixed nonzero curvature density on the two sides of the transition. The proof establishes a finite complete negative-curvature collar. It gives no passage through a zero of $K$, no match to the distant stationary planar circle, and no control of an unconstructed intervening bridge. The new radial metric and the original disk calibration are identified explicitly to permit a fixed-metric refinement at this collar.


## A transverse parabolic parallel carries a constraint from the Enneper principal line

Let the outward coordinate have metric $ds^2+P(s)^2\,du^2$. Suppose a $C^3$ immersion continues the marked Enneper disk through a connected negative-curvature annulus, reaches a parallel $s=s_*$ with $K=0$ and $K'>0$, and has $\|S\|_{\mathrm{op}}\le B$. Then
$$
                   P(s_*)K'(s_*) \le P'(s_*)B^2 .
$$
In particular the first such change to positive curvature must have $P'(s_*)>0$.

Use the oriented orthonormal material frame $e_s=\partial_s,\ e_\phi=P^{-1}\partial_u$ and write the shape operator as $\bigl(\begin{smallmatrix}n&m\\m&k\end{smallmatrix}\bigr)$. The derivative of the determinant vanishes at the zero matrix. Hence $K'\ne0$ forces rank one everywhere at the parallel. Its surviving eigenvalue $\lambda$ is continuous, never zero, and has one sign. Its unoriented eigenline is the continuous limit of the eigenline of that sign on the negative annulus. The material map to the circle of lines at the inner Enneper parallel has degree $-2$. Indeed its doubled phase there is $-2u+\text{constant}$. Both principal lines have this degree. Homotopy carries it to $s_*$.

Let $\theta$ be any local real lift of the surviving line angle at the parabolic parallel. Whenever $\theta=0\bmod\pi$, radial differentiability of Gauss and the angular Codazzi equation give
$$
   K'=\lambda k_s,\qquad
   P k_s=m_u+P'(n-k),\qquad
   m_u=\lambda\theta_u,\qquad n=\lambda,\ k=m=0 .
$$
Thus $\theta_u=PK'/\lambda^2-P'$ at every preimage of the meridional line. If $P'\le0$, all these derivatives are positive. If $P'>0$ and $PK'>P' B^2$, the same holds. In either case that line is a regular value with strictly positive oriented preimage count, contradicting degree $-2$. The argument uses a transverse zero and a differentiable second form. The radial width and the transverse slope of a proposed change of type must be selected with these hypotheses in mind. A flat zero of $K$, a general $C^2$ continuation, and the existence of a continuation obeying the inequality remain separate questions.

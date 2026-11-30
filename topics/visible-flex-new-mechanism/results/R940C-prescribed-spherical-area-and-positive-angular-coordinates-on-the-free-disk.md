# The spherical area of a prescribed radius and two exact angular mass coordinates on the free disk

Fix a metric $g$ on a marked material sphere $M$, a spatial center $c$, a positive material radius $R$, and a map $P:M\longrightarrow S^2$. The physical surface is
$$
Y=c+RP,\qquad h=dR\otimes dR+R^2 Q,\qquad Q=P^*\gamma ,
$$
where $\gamma$ is the unit round metric. The squared-distance reconstruction and fixed-direction radius results in this series give pointwise equations for $R$ and $P$. Here an integral of the radius determines whether the angular map can match the required *area form* over the whole sphere. A positive two-dimensional change of coordinates gives that match, including the free pole and the entire prescribed open grip. The remaining angular distortion and all spatial requirements still need control.

## 1. A necessary integral under approximate isometry

Suppose $P$ is an orientation-preserving diffeomorphism and $(1-\eta)g\preceq h\preceq(1+\eta)g$, with $0\leq\eta<1$. Write $u=|\nabla_gR|^2$, and for $\lambda>0$ define
$$
 {\cal A}_\lambda(R)=\int_M \frac{\sqrt{\lambda(\lambda-u)_+}}{R^2}\,dA_g .
$$
Then
$$
 u\leq1+\eta,\qquad {\cal A}_{1-\eta}(R)\leq4\pi\leq{\cal A}_{1+\eta}(R).
$$
Indeed $R^2 Q$ lies between $(1-\eta)g-dR^2$ and $(1+\eta)g-dR^2$, where $dR^2=dR\otimes dR$. In a $g$-orthonormal frame the two eigenvalues of $\lambda g-dR^2$ are $\lambda,\lambda-u$. Use monotonicity of the determinant on positive semidefinite matrices for the upper bound and wherever the lower matrix is positive. At the other lower-bound points the displayed integrand is zero. Finally $\int_M dA_Q=4\pi$ by change of variables. If a whole subdomain has prescribed physical positions, its actual spherical area can instead be removed from the middle quantity and the integrals taken over the complementary domain. The degree and positivity hypotheses matter. Multiple sheets of a radial projection can add absolute spherical area.

For exact isometry $u<1$ and $q_R=(g-dR^2)/R^2$ is positive, with total area $4\pi$. The sphere integral concerns a specified material radius. Varying the embedding may vary $R$ even at the same $g$.

## 2. A clamped correction of the total angular area

Assume $R$ is $C^2$, $g$ sufficiently regular for the following divergence, $u<1$ on the compact sphere, and $R$ has a local maximum at an interior point of the free region. Under $R\mapsto R+\epsilon v$, with $v$ supported in that region, the derivative at zero is
$$
 \int_M \left[-\frac{2\sqrt{1-u}}{R^3}v
       -\frac{\langle\nabla R,\nabla v\rangle}{R^2\sqrt{1-u}}\right]\,dA_g.
$$
After integration by parts the coefficient of $v$ at the maximum equals
$(R\Delta_gR-2)/R^3<0$. A smooth nonnegative nonzero bump supported in a sufficiently small neighborhood has strictly negative area derivative. Continuity preserves both $R>0$ and $u<1$ for a small variation. Thus the map from the bump amplitude to spherical area has an open interval about the original area as image and has a unique local inverse there. In particular a sufficiently small total-area discrepancy can be corrected exactly. More generally, at a radius with the correct integral this same bump can correct nearby free perturbations back to the original integral. No size for that neighborhood follows without a quantitative derivative bound. A numerically chosen bump away from a proved maximum can use the actual directional derivative and a bracket.

## 3. Positive angular registration including the polar point

Let $P_0:M\longrightarrow S^2$ be an orientation-preserving diffeomorphism. Assume a closed coordinate disk covers the whole free part, with the remaining fixed region and an open edge collar carrying the prescribed $R,P_0$ and $h=g$. Set $\mu_0=P_0^*dA_\gamma$ and $\mu_1=dA_{q_R}$. Then $\mu_0=\mu_1$ on the fixed region and the open edge collar. If ${\cal A}_1(R)=4\pi$, the two disk masses agree. The following gives a diffeomorphism $\Phi$ equal to the identity near the edge and on the rest of $M$, satisfying $\Phi^*\mu_0=\mu_1$.

Identify the disk with $|x|\leq b$ in oriented smooth material coordinates. Write $\mu_i=d_i(x)\,dx_1dx_2$, with $d_i>0$. For each $d=d_i$, set $r=|x|$, let $m(r)$ be the angular average of $d$, and take the periodic angular primitive $H$ of $d/m-1$ with zero angular mean. Define
$$
 S(r)^2=2\int_0^r s m(s)\,ds,\qquad
 \Psi_d(x)=\frac{S(r)}r\,{\rm Rot}_{H(x)}x .
$$
The mean-zero choice gives regularity at the pole. In fact $m$ is a rotational average of the original smooth Cartesian density. The square of $S(r)/r$ is $2\int_0^1 t\,m(t r)\,dt$, hence is a positive smooth radial function all the way through zero. Inverting the angular derivative on mean-zero functions is convolution over the rotation group with a bounded sawtooth kernel. Cartesian derivatives of the rotated smooth density may be differentiated under that fixed integral. Thus $H$ is smooth in the disk chart and $H(0)=0$. These arguments preserve $C^k$ regularity for $k\geq1$ when the densities have only that regularity.

At positive radius $S'(r)>0$ and $1+\partial_\phi H=d/m>0$. The map is bijective onto the round disk of radius $S(b)$ by monotonicity on radii and circles. Its Cartesian Jacobian is
$$
 \frac{SS'}r(1+H_\phi)=d,
$$
also at zero by continuity. Set $\Phi=\Psi_{d_0}^{-1}\circ\Psi_{d_1}$. Equal disk masses give the same outer radius. On the entire edge collar the angular primitives agree, and the interior cumulative integrals agree because the final masses and the outer ordinary densities agree. Hence $\Phi$ is the identity there and extends by identity. This proves the claim without imposing an independent phase mark at the free pole.

With $C^2$ densities the construction is $C^2$. A merely $C^2$ physical source can yield $C^1$ densities and only a $C^1$ registration by this argument. For that case, if the constructed $\Phi$ is the identity on a collar, smooth its Cartesian displacement on the interior disk in $C^1$, with a cutoff in that identity collar. Sufficiently close approximants are diffeomorphisms by positive determinant and the boundary degree, with the same hard data. Their Gram tensors converge uniformly to the constructed ones. Exact area equality belongs to the original $\Phi$; a smoothed field requires its own error estimate. The low-regularity static markings can stay outside the free construction.

## 4. The remaining physical deformation and angular distortion

Take $P=P_0\circ\Phi$, keep $R$ at its original material label and put $Y=c+RP$. On the fixed region $Y$ agrees with the prescribed positions. It is embedded whenever $R>0$, since $P$ is a diffeomorphism and $Y$ is a positive radial graph. It may change the physical image on the free part because $R$ need not equal $R\circ\Phi$. Under the area equality,
$\det(q_R^{-1}Q)=1$ pointwise. If $\Lambda\geq1$ is its greater eigenvalue, the other is $1/\Lambda$. Therefore
$$
 (1-u)(\Lambda-1)\ \leq\ \|h-g\|_g\ \leq\ \Lambda-1 ,
$$
with the symmetric operator norm relative to $g$. For the upper bound use $h-g=R^2(Q-q_R)$ and $R^2q_R=g-dR^2\preceq g$. For the lower bound test the eigenvector of $q_R^{-1}Q$ for $\Lambda$ and use $R^2q_R\succeq(1-u)g$. Exact equality of areas permits unequal principal distortions. Exact equality of the full metric requires $\Lambda=1$.

All orientation-preserving angular maps with this area form differ by postcomposition with an area-preserving map of the round sphere. Keeping the hard data requires that map to be the identity on the corresponding open spherical patch. Infinitesimally a compactly supported area-preserving field on the complementary disk satisfies $d(\iota_VdA_\gamma)=0$; integrating this one-form gives a stream function, with its constant chosen to vanish near the edge. Its flow keeps the angular determinant fixed and can alter the two components of angular shear. A radius correction and a stream function can therefore be used jointly as genuine spatial trial fields. For the moving C family all hard jets, the actual diameter-normalized curvature and ordered balls at every phase, the held displacement and fixed-metric errors of the new physical sphere must be checked for that particular change. No corresponding qualification is inherited from a previous body.

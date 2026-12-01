# Curved Cartesian time arcs with exact material endpoints

Let $Y_i$ be $C^2$ maps of a compact material surface into $\mathbb R^3$. The same material labels and charts are used for all $i$. The constraint that the physical points of a time cell lie on affine segments has a quantitative cost in the [keyframe estimate](R938-material-amplitude-forces-time-refinement-in-Cartesian-keyframe-paths.md). Two different complete position interpolants release that constraint. Both reproduce all six spatial jets at each material keyframe. This includes both Cartesian positions and the actual first and second derivatives of that same position.

## A four-node arc with a uniform fourth-order bound

On $[t_i,t_{i+1}]$ select four consecutive distinct knots containing both ends, using the two nearest exterior neighbors when available and the first or last four knots at a time boundary. At least four knots in total are assumed. Write $L_j(t)=\prod_{k\ne j}(t-t_k)/(t_j-t_k)$ for their Lagrange polynomials and put $Z(t,p)=\sum_j L_j(t)Y_j(p)$. Since the coefficients depend only on time, the same formula on each genuine spatial derivative through order two gives its derivative. Different polynomials meet with precisely the same position function at a common time knot. A common increasing $C^2$ clock in each cell, covering its whole parameter interval and flat to order two at both ends, gives a jointly $C^2$ physical family. For instance use $10w^3-15w^4+6w^5$ in the normalized physical time of each cell. Spatial mixed derivatives with time have zero limits at each joining knot. The clock does not alter any physical image or labelled position visited.

Suppose the four data are actual values of a comparison family $F$ with four continuous time derivatives valued in $C^2$ on a finite compact atlas. Let $M$ bound the $C^2$ norm of $\partial_t^4 F$. Then throughout the cell, in the geometric parameter,
$$
 \|F(t)-Z(t)\|_{C^2}\le \frac{M}{24}\prod_{j=0}^3 |t-t_j|.
$$
For each individual component of a spatial derivative this is the scalar interpolation remainder, obtained by subtracting a multiple of the product and applying Rolle's theorem four times. Equivalently one applies the scalar remainder to every norm-one linear functional on the Banach space; this gives the asserted norm bound. At the nodes the error is zero. On a uniform mesh of spacing $h$, write $z=(t-t_i)/h$. On an interior cell the normalized product is $q(2+q)\le9/16$, $q=z(1-z)$. On an edge cell its absolute value is $|(z^2-3z+1)^2-1|\le1$, including the reflected edge. Thus the all-cell bound is $Mh^4/24$. If the values of $Y_j$ have individual $C^2$ errors $e_j$, add $\sum|L_j(t)|e_j$. Signed interpolation weights need this absolute-value allowance.

In a material orthonormal reference frame let $b$ be a uniform operator error on the two tangent columns, using the preceding bound and the actual reference chart conversion. If the true comparison has Gram matrix $I$ then the complete operator error is at most $2b+b^2$. The estimate follows from $(T+E)^{\mathsf T}(T+E)-I=T^{\mathsf T}E+E^{\mathsf T}T+E^{\mathsf T}E$ and $\|T\|=1$. A fixed finite-degree Cartesian polynomial time cell by itself cannot supply an exact nonrigid isometry on a closed surface, as in the keyframe result. The rate here is a conditional approximation result, permitting curvature of the physical time arc even on a fixed finite mesh.

For actual polynomial time slots of degree at most three, the old affine degree-eight bound must change. At each fixed material site write $N=Z_1\times Z_2$, $v=(v_1,v_2)$, $T(v)=\sum v_iZ_i$, $H(v,v)=\sum v_iv_j Z_{ij}$. Let $d$ be the genuine position difference for an ordered pair with this source. The full pair inequality and the source's two-sided curvature inequality are respectively
$$
 |N|^2|d|^4-4\tau^2(N\cdot d)^2\ge0,\qquad
 |N|^2 |T(v)|^4-\tau^2(N\cdot H(v,v))^2\ge0.
$$
Both have time degree at most 24. The latter is homogeneous of direction degree four. These inequalities use $N\ne0$, namely immersion, at the source. A crossing of distinct labels must still be checked since the first polynomial vanishes at a crossing. The two affine direction charts $v=(1,z),(z,1)$, $|z|\le1$, cover the whole real projective line. Thus the exact Bernstein machinery for the affine trajectories extends to degree $24$ in normalized cell time and degree $4$ in direction, with new controls computed from these cubic slots. At a labelled short material segment the three integrated derivative rows in the ordered Taylor formula are linear in the full position field, so the same four weights apply to those rows. Spatial quadrature error and spatial coverage remain separate.

## A position-dependent ambient motion with an explicit inverse

On one physical interval let $A,B$ be its two complete material positions. Choose a differentiable family of ambient $C^2$ diffeomorphisms $\Phi_s$, $0\le s\le1$, with $\Phi_0=I$. Let $\lambda_s(p)$ be a smooth material-dependent clock, $\lambda_0\equiv0$, $\lambda_1\equiv1$. Then
$$
 X(s,p)=\Phi_s\!\left((1-\lambda_s(p))A(p)+
                         \lambda_s(p)\Phi_1^{-1}(B(p))\right)
$$
has endpoints exactly $A,B$, including all their spatial derivatives. For instance $\lambda_s=s e^{f(p)}/(1-s+s e^{f(p)})$ has strictly positive $s$-derivative everywhere. All spatial derivatives of this clock must be included. If $L=\Phi_1^{-1}\circ B-A$ then the inner field is $V=A+\lambda L$ and
$$
 V_i=A_i+\lambda_i L+\lambda L_i,\qquad
 V_{ij}=A_{ij}+\lambda_{ij}L+\lambda_i L_j+\lambda_j L_i+\lambda L_{ij}.
$$
The final field has $X_i=D\Phi_s(V)V_i$ and $X_{ij}=D\Phi_s(V)V_{ij}+D^2\Phi_s(V)[V_i,V_j]$. The same flattening clock as above joins independently chosen neighboring motions. If a prescribed material isotopy is realized by $\Phi_s$ from the first node, then $\Phi_1^{-1}\circ B=A$ and this formula recovers it exactly. For a smooth comparison isotopy $F_s$ of a compact embedded surface, prescribe $V_s(F_s(p))=\partial_sF_s(p)$. Extend locally in space-time charts by holding the value constant in the normal direction. A partition of unity equal to one on the compact time-dependent surface and a cutoff in a large ball give a compactly supported smooth ambient vector field with this trace. Its time-dependent flow satisfies $\Phi_s(F_0(p))=F_s(p)$ by uniqueness of the ordinary differential equation. This is the ambient extension used in the [earlier hinge construction](R938-an-embedded-ambient-extension-of-both-earlier-hinge-hard-motions.md), applied here to a whole comparison isotopy. The representation allows a general ambient field.

Explicit practical factors have two types. In an oriented coordinate plane transverse to an axis through $P$, rotate by the factors
$$
 \cos\alpha=(1-a^2)/(1+a^2),\qquad \sin\alpha=2a/(1+a^2),
$$
where $a=s f(z,r^2)$ or $4s(1-s)f(z,r^2)$, and $z$ and $r$ are the axial coordinate and perpendicular radius. Both arguments remain constant under the factor, so its inverse negates $a$. About another coordinate plane apply $(x_\perp,x_k)\mapsto (x_\perp,e^{s g(x_\perp)}x_k+s b(x_\perp))$ in centered coordinates, or use the pulse $4s(1-s)$ in place of $s$. The positive exponential permits a change of local volume and gives the inverse at the same $x_\perp$. A finite ordered composition has the inverse in reverse factor order; rotations about distinct axes generally fail to commute. Smooth bounded global coefficients make every factor an ambient diffeomorphism for all indicated times. The spatially varying factors create actual changes of the physical images. An intermediate interpolation of two arbitrary endpoint surfaces can lose immersion or injectivity, so its full spatial Gram, both orders of every normal ball and all-time geometry are still required for any candidate. The degree-24 statement belongs to the four-node polynomial choice only.

One may also use four actual nodes in the moving coordinates, replacing the two-term inner interpolation by the four-node field through $\Phi_{t_j}^{-1}\circ Y_j$, then applying $\Phi_t$. This interpolates the same endpoints and has the fourth-order bound in those moving coordinates when their own fourth time derivative is bounded. The final position errors are transported by bounds for the derivatives of the chosen ambient map on the traversed compact region. None of these constructions assumes that a rigid registration at one endpoint extends along a time cell.


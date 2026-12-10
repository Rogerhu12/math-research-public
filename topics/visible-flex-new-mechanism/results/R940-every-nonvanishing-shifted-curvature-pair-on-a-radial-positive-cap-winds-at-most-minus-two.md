# Every nonvanishing shifted curvature pair on a radial positive cap winds at most minus two

**Proved.** Here is a boundary test for the [complete new parabolic port](R940-a-genuine-swept-circular-sector-on-a-thick-beta-belt-reaches-a-complete-transverse-parabolic-rim-with-two-continuous-shape-derivatives.md) and other radial-cap problems. It applies at exact isometry, not to an arbitrary small $C^0$ error of the Gram tensor. It is distinct from the [signed support flux](R940-a-rotation-flux-on-the-entire-marked-boundary-tests-every-convex-radial-cap-and-fixes-the-negative-strip-exit-scale.md): it uses only two scalar curvature traces and no choice of an origin of support.

Let a smooth Riemannian disk of strictly positive Gaussian curvature in the interior have isometries rotating the boundary arclength parameter $s$ of period $P$. Allow $K=0$ at the rim. Assume a $C^2$ isometric immersion up to the rim. Orient the disk so the increasing unit tangent $T$ and **inward** conormal $V$ form a positive frame; the boundary then has its positive orientation. Choose the sign of the second form $S$ positive definite inside. Put
$$
 k=S(T,T),\qquad m=S(T,V),\qquad b=k+i m .
$$
For every fixed shift $a$ for which $b(s)-b(s+a)$ never vanishes, its winding number satisfies
$$
 {\rm wind}_s(b(s)-b(s+a))=-2-\sum_j n_j,\qquad n_j\in\mathbb N,\quad n_j\ge1 .        \tag{1}
$$
There is one summand per interior coincidence $S=\Phi_a^*S$. In particular winding $-2$ implies no such coincidence. At the center of a radial disk the half-period differential is minus identity, so a nonzero difference on that entire rim for $a=P/2$ entails winding at most $-3$ (also odd by antisymmetry). Any shift with winding $-2$ and nonvanishing boundary difference rules out an umbilic center. The same $-2$ upper bound applies to $b'$ if it is continuous and nowhere zero by taking small nonzero shifts.

This is a disk index calculation for a difference of Codazzi tensors. For context compare the negative-index argument for contact with a transitive family in J. A. Gálvez and P. Mira, [*Uniqueness of immersed spheres in three-manifolds*, 2016 preprint, Theorem 2.5 and proof](https://arxiv.org/abs/1603.07153). We give the argument directly because the two forms here are compared on **one material metric**, not assumed to be tangent to a transitive spatial family.

## Interior coincidence index

The immersion is smooth locally in the interior. One way to spell out the regularity step is to take height $f$ in the direction of a normal at a given point. Then $\nabla_g^2 f$ is definite near that point and $\det_g\nabla_g^2 f=K(1-|df|_g^2)>0$. Use either sign to make the Hessian positive. For clarity one can bootstrap a classical $C^2$ solution here without assuming an analytic boundary. The difference quotients of $f$ along either coordinate direction solve linear uniformly elliptic equations, obtained by integrating the derivative between the two translated jets. On smaller balls their principal coefficients are uniformly close to a fixed positive matrix by continuity of the second derivatives; the lower terms and right sides are uniformly bounded because the difference quotients of $f,df$ are bounded. The interior $W^{2,4}$ bound follows by multiplying by a compactly supported cutoff, using the constant-coefficient second derivative estimate on the plane and absorbing the small coefficient difference. Thus $f$ is locally $W^{3,4}$ and $C^{2,1/2}$ by Sobolev embedding. Differentiating and using interior Schauder estimates gives smoothness by induction. The second form itself is the signed covariant Hessian divided by the nonvanishing normal component in the height direction. Only interior regularity was used.

Write $B=\Phi_a^*S$, $D=S-B$, $A=S+B$, viewing these as symmetric bilinear forms. Both $S,B$ satisfy Codazzi for the same connection and have determinant $K$ in the metric. Polarizing the two-dimensional determinant gives
$$
 {\rm tr}(A^{-1}D)=0,\qquad \nabla_iD_{jk}=\nabla_jD_{ik}.
$$
In a positively oriented isothermal chart for the smooth positive metric $A$, write $D_{11}=p$, $D_{12}=q$, $D_{22}=-p$. Codazzi for the **original** connection gives
$$
 p_x+q_y=\text{linear in }p,q,\qquad
 q_x-p_y=\text{linear in }p,q .
$$
Thus $f_*=p-iq$ satisfies $\bar\partial f_*=\alpha f_*+\beta\overline{f_*}$ with smooth coefficients. Locally put $c=\alpha+\beta\overline{f_*}/f_*$ off the zero set and set $c=0$ on it. This is bounded. A Cauchy integral of a cutoff times $c$ solves $\bar\partial h=c$ on a smaller disk with $h$ continuous and locally $W^{1,4}$. Hence $e^{-h}f_*$ is holomorphic there by distributional differentiation. If it vanishes identically on one chart, the identity principle on successive charts forces the same on the disk, contrary to the boundary hypothesis. The other zeros are isolated, of positive integral winding $n_j$ for $f_*$ and **negative** winding $-n_j$ for $(p,q)$. There are finitely many since $D$ is continuous and nonzero along the compact boundary.

To identify the index in one frame on the entire disk choose a positive orthonormal frame for $g$. In it encode the trace-free part of $D$ by
$$
 F=(D_{11}-D_{22})/2+iD_{12}.
$$
This vanishes in the interior only where $D=0$, since a nonzero trace-free matrix relative to $A$ is indefinite. Its local index at a zero is $-n_j$: on a small circle compare with the isothermal frame by a change of positively oriented basis defined over the whole local disk. This change is homotopic to the identity there, and the trace-free pair never vanishes on the circle during the homotopy because congruences preserve indefiniteness.

## The two units of boundary rotation

At the boundary $\det D\le0$ by continuity. In the $(T,V)$ frame put $p_0=D(T,T), q_0=D(T,V), h_0=D(V,V)$. The assumed pair $p_0+iq_0$ is homotopic through nonzero values to $(p_0-h_0)/2+iq_0$ by linear interpolation. Indeed if $q_0=0$ then $p_0\ne0$ and $p_0h_0\le0$. This also works for rank-one limiting data. The second pair is $e^{-2i\theta}F$, where $\theta$ is the angle of $T$ relative to the disk frame. The positive tangent winds once relative to a frame extending over a disk, so its contribution is $-2$. The winding of $F$ in that extending frame is the sum of its interior indices. This proves (1), including the sign with **inward** $V$. For the parametrization of the new port $T$ increases with the original waist angle and $V$ points beyond the belt into the proposed cap.

The calculation can be run directly on two boundary functions. For example, if a finite approximation to a difference curve is within a uniform error smaller than its distance from zero, straight interpolation certifies its winding. A sampled count without such a margin is a diagnostic only. For an identically repeating shift or other boundary coincidence use a different shift; the formula makes no assertion at a boundary zero. Passing all the winding tests does not solve the elliptic disk problem.

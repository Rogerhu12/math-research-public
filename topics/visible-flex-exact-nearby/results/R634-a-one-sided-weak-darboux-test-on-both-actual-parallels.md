# A one-sided weak Darboux test on both genuine circular cuts

Use the two [positive parallel cuts](R634-two-actual-parallel-cuts-with-hemispherical-normal-data.md) with the smooth metric splice there, taking a short open round-metric segment at the end of the layer. The positive immersion continues slightly across the cut by its analytic angular evolution on that segment. The argument also works for a general smooth positive metric disk with a genuine matching exterior collar when the following hold:

* The boundary geodesic curvature $\kappa$ toward the interior is positive and the total curvature is less than $2\pi$.
* For an axial unit vector $p$ the measured normal height $z_b=p\cdot N_b$ is positive, with $N_b$ the positive-shape normal. The horizontal tangent winds once positively, with the positive boundary orientation of the material disk.

These are true at both cuts: the geodesic curvature is $u/w_b$ and the total curvature is $2\pi(1-u)$. Let $s$ be boundary arclength, $\nu$ the material outward unit conormal, and
$$
 F_b=p\cdot X_b,\qquad b_0=p\cdot dX_b(\nu),\qquad v=(F_b)_s .
$$
Here $dX_b$ refers to the given full collar differential. A smooth positive isometric immersion filling the disk and agreeing with the incident immersion on the joined collar exists **if and only if** there is a real $F\in W^{2,2}$ on this fixed material disk such that for some $\epsilon>0$
$$
 |dF|_g\le1-\epsilon,\qquad
 F=F_b,\quad \partial_\nu F\ge b_0\ \text{on the boundary},\qquad
 \det_g\nabla^2 F\le K(1-|dF|_g^2)\ \text{almost everywhere}.
 \tag{1}
$$
No convexity, symmetry or smoothness of the test is assumed. The determinant is in orthonormal frames. Both one-sided inequalities must automatically be equalities. This is a full immersion criterion. It does not give the reach of the filled surface or construct the test.

## Necessity

On a smooth filling the Gauss map is positively oriented and locally invertible. If its image met the closed lower hemisphere in the interior, it would cover the open lower hemisphere by openness and compactness since the boundary avoids it. This contradicts the total curvature bound. Thus $p\cdot N$ is uniformly positive by compactness. The height has $\nabla^2 F=(p\cdot N) II$, giving (1).

## A boundary identity with its sign

Write $b=\partial_\nu F$ on the boundary, $z=(1-|dF|^2)^{1/2}$, and introduce the horizontal metric $a=g-dF\otimes dF$. Its signed curvature form and the integral of its boundary geodesic curvature satisfy
$$
 \int_D \frac{K z^2-\det_g\nabla^2 F}{z^3}\,dA_g
     +\int_{\partial D}\mathcal B(b)\,ds=2\pi,\qquad
 \mathcal B(b)=\frac{\kappa+b\,v_s/(1-v^2)}{\sqrt{1-v^2-b^2}} .
 \tag{2}
$$
For smooth heights the area integrand is the curvature form of $a$. For instance express $g$ as the graph metric over $a$. Its vertical normal component is $z$, its second form in the product is $\nabla_g^2 F/z$, and its tangent sectional curvature from the product is $K_a z^2$. Multiplying $K_a$ by the area ratio $z$ gives the stated formula. Alternatively the connection change is
$$
 \nabla^a_X Y-\nabla^g_X Y= -\frac{\nabla^2_g F(X,Y)}{z^2}\nabla_g F .
$$
Along the positively oriented unit tangent $T$ we have $\nabla^g_T T=-\kappa\nu$, $\nabla^2_g F(T,T)=v_s+\kappa b$. Taking the oriented $a$-area of $(T,\nabla^a_T T)$ divided by $|T|_a^2$ gives exactly $\mathcal B(b)$. This proves (2) by Gauss–Bonnet.

Here is the weak justification. Work in a global smooth oriented frame on the disk and orthonormalize it for $a$ by Gram–Schmidt. The frame coefficients are $W^{1,2}\cap L^\infty$ and its connection $\beta=\langle\nabla^a e_1,e_2\rangle_a$ belongs to $L^2$. On interior charts $-d\beta$ equals the displayed curvature density in distributions. Indeed regularize the height locally by convolution. Its gradients stay in a slightly enlarged compact spacelike set on smaller charts by continuity of $g$ and convexity of the gradient ball. Frame connections converge strongly in $L^2$ and curvature densities in $L^1$ by strong Hessian convergence and bounded continuous coefficients evaluated at the gradients.

For a direct justification also at the edge, take a smooth sequence converging to $F$ in $W^{2,2}$ up to the boundary with common strict gradient margin. Such a sequence is obtained in each flattened half chart by translating slightly inward and mollifying on a smaller scale, and using ordinary interior mollification in the remaining charts. Combine by a partition of unity. Gradient margins persist by convex averaging and uniform continuity of the metric. Terms with derivatives of cutoffs tend uniformly to zero by uniform convergence of the heights. Translation and mollification give the strong convergence up to order two. No boundary value has to be imposed on this sequence.

Write $v_i,b_i$ for its boundary derivatives. They converge strongly in $H^{1/2}$ to $v,b$ by trace, and their values are in a common compact subset of $v^2+b^2<1$. The smooth functions of these two entries in the boundary integrand converge strongly in $H^{1/2}$ as well. For the fractional seminorm this follows by taking an almost everywhere convergent subsequence and using uniform integrability of the squared difference quotients of the original strongly converging traces, with the common Lipschitz bound of the coefficient function. The derivatives $(v_i)_s$ converge in $H^{-1/2}$, so the pairing in (2) converges. The limit $v$ is smooth by the prescribed height. The area integrand converges in $L^1$ as above, proving (2).

For the actual rim $\int\mathcal B(b_0)\,ds=2\pi$ by the horizontal tangent winding in its genuine flat horizontal projection. Pointwise
$$
 \mathcal B'(b)=\frac{v_s+\kappa b}{(1-v^2-b^2)^{3/2}},\qquad
 v_s+\kappa b_0=z_b II_b(T,T)>0 .
$$
Thus $b\ge b_0$ makes the boundary integral at least $2\pi$ with equality only at $b=b_0$ almost everywhere. The area integrand in (2) is nonnegative. Both conclusions of equality now follow. In particular the test has the full first-order height trace and the exact Darboux equation.

## Recovering the full genuine spatial disk

Glue $F$ across the rim to the actual exterior height. Matching both first traces gives $W^{2,2}$ on a slightly enlarged disk. Shorten the added open collar so that the metric is smooth positive there and a common strict gradient margin holds. The equation and therefore $d\beta=0$ hold distributionally across the seam. On this simply connected disk the closed $L^2$ connection has a $W^{1,2}$ primitive. Rotate the orthonormal frame by the negative of that primitive. Its connection vanishes weakly, and both dual one-forms are weakly closed by the torsion-free structure equations. All products here involve bounded frame coefficients and $L^2$ derivatives, so the identities follow by the Sobolev product and chain rules. Integrate the two forms to a $W^{2,2}$ map $P$ into the horizontal plane. It has $dP^T dP=a$ almost everywhere. Thus $X=P+Fp$ is a $W^{2,2}$ isometric immersion of the enlarged positive disk.

Peter Hornung and Igor Velčić, [*Regularity of intrinsically convex $W^{2,2}$ surfaces and a derivation of a homogenized bending theory of convex shells*](https://arxiv.org/abs/1506.02571), 2015 preprint, Theorem 2.1, give smoothness for precisely these weak isometries on open charts with smooth strictly positive curvature. Apply it also at the original rim, now interior. On the exterior collar both planar maps are developments of the identical positive metric $a$, so a single planar rigid adjustment makes the immersion identical to the measured one there. The shape stays positive throughout by connectedness and $K>0$. This proves sufficiency including the full second jet.

## A weakly compact version

It suffices to produce heights bounded uniformly in $W^{2,2}$ with common strict gradient margin, boundary heights converging to $F_b$ in $L^2$, and
$$
 \|(b_0-\partial_\nu F_i)_+\|_{L^1(\partial D)}\to0,\qquad
 \int_D \eta\,(\det_g\nabla^2 F_i-K(1-|dF_i|^2))\,dA_g
       \ \text{having limsup at most zero}
$$
for every nonnegative smooth compactly supported $\eta$. After weak extraction the gradients converge strongly in $L^2$ and the first boundary traces strongly in $L^2$. In coordinates the determinant of the ordinary Hessian is distributionally
$\partial_1(F_1 F_{22})-\partial_2(F_1 F_{12})$ with indices denoting derivatives. This passes to the limit by strong-weak pairing. The connection terms in the covariant determinant are also strong-weak products or strongly converging lower terms. Hence (1) holds on the limit. The same proof permits checking only a countable uniformly dense cone of nonnegative tests on compact subdomains by the common $L^1$ bound of the determinants. It does not suffice to check one fixed truncation.

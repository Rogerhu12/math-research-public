# Exact augmented motion on the whole wide annulus with independent control and pressure

**Proved on the annulus.** Let $G_0=a^2\,ds^2+dr^2$, $a=\cosh(.064r)$, $|r|\le .425$. Use the actual finite-regularity [translated waist](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md) on $I=[-1/2,1/2]$. There are disjoint compact sets $U,V$ a positive distance from the waist, in an arbitrarily small neighborhood of it, and a smooth tensor $Q=q\,dr^2$ supported in $V$, with the following properties.

For any sufficiently small $H=w\,dr^2$ supported in $U$, $w\in H^8$, and scalar $p$ small, there is a material embedding $X(t,H,p)$ of the **entire** annulus with the original Cauchy data of time $t$ on the waist, inducing
$$
                  G_0+H+pQ .
$$
It has reach at least $.29869$ through both edges. On the initial slice its diameter is below $2.978$ and its inward tangent balls of radius $.29869$ on $|r|\le .36$ fit strictly in the radius $1.49$ container. Both signs of the marked bound $>.897$ and positive unmarked separation persist at a common late time for every continuous small $p(t)$. These are comparisons of the annuli.

Write $S$ for the cofactor density of the second form as in the [one-pressure reduction](./R940-one-pressure-parameter-and-a-stationary-phase-for-correcting-the-whole-closed-motion.md). The restrictions of $S$ to $U$ and $V$ are independent of $p$ and $H$ respectively. Moreover
$$
 A(t,p)=\langle S_{X(t,0,p)},Q\rangle,\qquad
 A(t,0)=t,\qquad A_t(t,p)>1/2 .
$$
At $H=0$ the map $H'\mapsto\langle S,H'\rangle$ on the controls supported in $U$ has the fixed-loss right inverse $H^{18}(I)\to H^8$, **for any** pressure path in this range. For a small $C^1$ path $p(t)$ one can alternatively take waist time $\tau=\tau(t,p(t))$ to have phase exactly $t$. Only the fixed material time version is used for the last section.

## Separated regions

Use two angular intervals $-2l<z<-l/4$ and $l/4<z<2l$ from the exact translation patch. Each admits a smooth partition by translations of period $l$, by dividing a bump positive on a closed interval longer than $l$ by the periodic sum. In the [fixed-strip inverse](./R940-the-translated-hyperbolic-moment-is-onto-with-a-fixed-loss-of-ten-derivatives-away-from-the-waist.md) use these two partitions separately. For each, take the radial support in $d<r<2d$, decreasing $d$ as needed. Use compact rectangles $U,V$ containing the corresponding supports in the indicated angular intervals and $[d,2d]$. For $Q$ use a smooth periodic extension of the function $t$, equal to it on a slightly longer interval. The waist formulas and all strict initial bounds extend over such a longer time interval by continuity. Orthogonality gives $A(t,0)=t$ there. All of this can also be done with reflected copies of the sets and tensors, with normalized weights in the synthesis.

## Material Cauchy equations and their stability

Put $b=(1+w+p q)^{1/2}$, $f=a_r/(ab)$, $e=b_s/(ab)$, and
$$
 K=-\frac{(a_r/b)_r+(b_s/a)_s}{ab}.
$$
In the orthonormal frame of the $s,r$ coordinates, denote the entries of $dN\cdot dX$ by $k,h,L$. The Gauss and Codazzi equations are
$$
 \begin{aligned}
 L&=(K+h^2)/k,\\
 k_r&=(b/a)h_s+bf(L-k)+2be h,\\
 h_r&=(b/a)L_s-2bf h+be(L-k).
 \end{aligned}                                                   \tag{1}
$$
Indeed with $E_1,E_2$ the two frame fields the connection coefficients $\langle\nabla_{E_i}E_1,E_2\rangle$ are $-f,e$ respectively. These give the displayed curvature by exterior differentiation, and symmetry of the covariant derivative of the second form gives both transport equations. The waist values are the actual planar curvature and zero. At $w=p=0$ we have the solution on the full interval from the [wide-belt construction](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md). There $k$ is strictly positive throughout. It has uniform positive minimum by compactness, also in the slightly larger time range.

For detail on the regularity required here, write $y=(k,h)$ and (1) as $y_r+B(y)y_s=D(y)$, suppressing the dependence on $s,r,b$. Then
$$
 B=\frac b a\begin{pmatrix}0&-1\\ L/k&-2h/k\end{pmatrix},\qquad
 D=\binom{bf(L-k)+2be h}{bK_s/(ak)-2bf h+be(L-k)} .
$$
On a compact neighborhood of the reference graph, for small $C^6$ perturbations of $b$, the speeds $(b/a)(-h\pm\sqrt{-K})/k$ are separated and bounded. A matrix with columns $(1,(h\mp\sqrt{-K})/k)^t$ diagonalizes $B$ with bounded inverse. The coefficients have three bounded continuous coordinate derivatives there. The signs of the speeds need not be used.

Here are the estimates giving existence on the **same** width. One may first use smooth approximants to the data and coefficients. For a linear system with the above matrix evaluated at a prescribed $C^1$ field, multiply by its inverse eigenvector matrix. Differentiating the matrix contributes bounded order-zero terms, so integrating along the two characteristics bounds the sup norm by the initial norm times a fixed constant plus the integrated sup norms of the field and source times a fixed constant. Equivalently use the sup norm in diagonal coordinates for the initial term. The same estimate on an interval shrinking at both ends at a bound for both absolute speeds uses no external data. The linear solution itself is obtained by iteration of these order-zero integrals on short slabs.

For local quasilinear existence, freeze $B,D$ at the preceding iterate starting with the initial field constant in $r$. Differentiating the linear solve once and twice in $s$ adds products of derivatives of the frozen coefficients through that order and derivatives of the new field through that order. Thus on a short slab the iterates have a common bound through two spatial derivatives: first fix a bound larger than twice the initial bound times the two matrix norm factors, then choose the slab length so the integrated terms under this bound are smaller than the remaining margin. The $r$ derivative of the frozen field used in the diagonalization is bounded by the preceding equation and the first spatial bound. The iterates stay in the chosen neighborhood by the bound on their $r$ derivative. The sup estimate for successive differences contracts on a shorter slab since the differentiated factor multiplying a coefficient difference is bounded by the first spatial bound. Interpolation gives convergence through the first derivative and uniqueness follows by the same difference estimate. For smooth data, higher smoothness follows successively by the differentiated equations. More explicitly, at each order $\ge 2$ the highest derivative enters linearly with coefficients bounded by the first-order bounds and lower terms bounded by preceding orders, so on the existing slab a Gronwall estimate controls it. This can first be applied on shorter slabs of smooth existence, obtained by freezing with one more derivative bound and passing by interpolation, and then continued by the bounds.

Subtract the unperturbed equation and its first $s$ derivative, using the new transport matrix on the differences. On the bootstrap range of bounded first derivatives, the combined source is bounded by a constant times the $C_s^1$ difference plus $C\|b-1\|_{C^4}$, with the reference second derivative used in the coefficient difference. The same diagonal estimate and Gronwall therefore keep these differences small throughout $[0,.425]$ when initial and metric discrepancies are small. The second and third derivative estimates just given prevent loss of continuation. Negative $r$ is identical after reversing the evolution variable. Passing from smooth approximants with uniform third bounds gives a classical solution through two derivatives, with mixed derivatives supplied by the equation. The estimates also give continuity through first derivatives under convergence of $b$ in $C^6$ and of the waist data through two derivatives. In particular bounded weak $H^8$ convergence suffices for the metric input by compact Sobolev embedding in dimension two. For derivatives in $p,t$ or on a smooth line of controls, take difference quotients of (1). The quotient solves the linear transport equation with coefficients averaged in the lower-order terms by the mean value formula and with the differentiated reference field multiplying the matrix differences. First derivatives of the quotients are bounded by the second derivative bounds of the fields, including the $C^2$ waist bounds for differentiated initial data. The sup difference estimate, or compactness and uniqueness of the limiting linear solve, gives continuous parameter derivatives through spatial order zero.

For reconstruction, set $P=a_r/b$, $J=b_s/a$. The orthonormal frame equations in order $E_1,E_2,N$ have columns
$$
 \begin{array}{lll}
 (E_1)_s=-P E_2-akN,& (E_2)_s=P E_1-ahN,& N_s=ak E_1+ah E_2,\\
 (E_1)_r=J E_2-bhN,& (E_2)_r=-J E_1-bLN,& N_r=bh E_1+bL E_2 .
 \end{array}
$$
The skew systems commute in mixed differentiation by (1) and the formula for $K$. Solve in $r$ with the periodic waist frame. The error in the $s$ equation satisfies the homogeneous $r$ equation with zero initial data. Then integrate $X_r=b E_2$, obtaining $X_s=a E_1$ since the mixed derivatives match at the level of these formulas and the waist position is prescribed. This proves closure around the cylinder, with continuous parameter derivatives in the spatial $C^2$ topology by the frame formulas.

The finite propagation estimate above makes the values throughout $U$ independent of $p$, and throughout $V$ independent of $H$. Indeed take $2d$ times the uniform speed bound smaller than the angular gap, using the bound on a fixed compact neighborhood **before** choosing the smallness threshold on the controls. No signals from the opposite side of the waist are involved. The frame and position integration is vertical. In particular $S^{rr}=ak/b$ has the indicated independence. The fixed-strip inverse thus still applies at $H=0$, and $A_t>1/2$ by compactness and continuity after decreasing the pressure range. The scalar implicit equation $A(\tau,p)=t$ has a unique nearby solution for every $t\in I$ by the extended interval. Along a small $C^1$ path its time derivative is $(1-A_p p')/A_t>0$.

## Uniform geometric tests

Extend the new metric by $G_0$ to the infinite cylinder. A shortest ambient intrinsic geodesic between belt points stays on the belt since outside it the radial coordinate is convex above and concave below by the unperturbed equation. The extended metric is uniformly comparable with the complete base, and its distances converge uniformly on the belt as the controls tend to zero. Absolute principal curvatures remain strictly below $1/R$, $R=.29869$, by the original $3.285$ bound and spatial $C^2$ continuity. The midpoint tangent argument of the wide belt then applies unchanged to intrinsic distances below $\pi R$, including closest points at an edge. For larger distances the original bound $>.5987>2R$ persists with a smaller strict margin: otherwise a sequence of violating times and pairs has a limit with original intrinsic distance at least $\pi R$ and separation at most $2R$. This proves the claimed embedding and tube. The initial container, inward balls and diameter bounds have strict margins. The two distances between poses are stable under uniform perturbation, since every rigid alignment changes its supremal error or Hausdorff distance by at most the two uniform perturbation norms added together. This works also for the small change of time used in the unit phase option.

## Corrected scalar potential, with the waist clock held fixed

Suppose now that a closed extension satisfies $G_X=g+H+pQ$ with $g$ fixed, $g=G_0$ on the annulus, and agrees on the two supports with the above solution for its own value of $p$. Use compatible normals. The following calculation needs no reparametrization of the waist and no control on the dependence of the cap on time beyond differentiability into spatial $C^2$. In the notation of the one-pressure reduction put
$$
 \mathcal P=P_{g+H}(X)+pA(t,p)-\int_0^p A(t,v)\,dv .
$$
Then **along any differentiable branch**, allowing a differentiable path of control tensors,
$$
 d\mathcal P=\langle S_{X(t,H,0)},dH\rangle
                -\left(\int_0^p A_t(t,v)\,dv\right)dt.           \tag{2}
$$
Indeed the closed first variation gives $\langle S_X,dH\rangle-p\,dA$, and the added terms cancel the full $p\,dA$. The support separation evaluates the remaining pairing using only the computed annulus. For fixed $H$, constancy of this potential is equivalent to zero pressure. At fixed time its finite change along a segment of controls with such closed lifts is exactly
$$
           \int_0^1\langle S_{X(t,uH,0)},H\rangle\,du .
$$
Thus the response can be computed locally on the control region in this version, even if the base pressure is nonzero. This is conditional on closed lifts. In particular, a multi-parameter family of such lifts would require the local response one-form in (2) to be closed on the selected parameter space. Independent control of the waist for the annulus does not imply the same freedom for the closed problem. A correction of the Cauchy data when matching caps can change (2).

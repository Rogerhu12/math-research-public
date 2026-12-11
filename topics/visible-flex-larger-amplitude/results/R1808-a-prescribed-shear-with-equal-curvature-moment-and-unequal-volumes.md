# A prescribed physical shear gives a thick, equal-total-mean-curvature, unequal-volume pair

**Status: proved for the specified marked endpoint spheres.** Take the first R1736 mother, $e=.332$, and the rank-one change $S=e_1(de_1+b e_3)^T$ of R1796. At the fixed shear $b=.004$ there is a unique $d_*$ in $[0,.000008]$ for which the two signed total mean curvatures coincide. It satisfies
$$
 1.76\cdot10^{-6}<d_*<6.68\cdot10^{-6}.
$$
The two images are closed $C^2$ embedded spheres, have exactly the same material metric, have different enclosed volumes, and have reach at least $.33134>.1D_0$ individually. Their material displacement modulo the full Euclidean group is at least $.664>.2D_0$. The certificate concerns the two endpoints of the prescribed finite shear. The companion four whole-film searches record what still happens on the one-metric connection problem.

## Physical body and integrals

Use the frozen R1736 parameters $(.010273062979929339,-.0014604577983964,0,.04904729618807787)$ as their exact binary64 rationals in the R1736 analytic ODE. Its enclosures include the two original conventions for evaluating the positive axial constant $L$. From R1796 write $P=X+Y$, $M=X-Y$. If $c=\sqrt{1+d^2+b^2}$ and $w=dM_1+bM_3$, the new coordinates pointwise are
$$
 P_S=(cP_1+w,P_2,P_3),\qquad
 M_S=M+(de_1+b e_3)\left(P_1+\frac{w}{1+c}\right).
$$
The split-orthogonal identity gives $dP_S^T dP_S=dM_S^T dM_S$. Let $J(d,b)=\mathscr H(P_S)-\mathscr H(M_S)$ with $\mathscr H$ the signed integral of half the trace, outward-positive on a round sphere. In the northern coordinates $N=F_x\times F_q$ points inward, so put $D=N\cdot N$, $(l,m,n)=(F_{xx},F_{xq},F_{qq})\cdot N$ and $(E,f,G)=(|F_x|^2,F_x\cdot F_q,|F_q|^2)$. Then
$$
 H\,dA=\frac{G l-2 f m+E n}{2D}\,dx\,dq,\qquad K=\frac{ln-m^2}{D^2}.
$$
At every parameter both members have the same $D,E,f,G,K$. Their antipodal material symmetry sends each northern point to the opposite southern point after the ambient inversion. Northern angular means are multiplied by $4\pi$ to give the complete surface integrals.

For either complete surface the first variation under velocity $V$ is $-\int K(V\cdot N)\,dx\,dq$ in this orientation. It follows by differentiating the shape and integrating the normal-speed Laplacian on the closed surface. On a portion of the parameter domain this curvature formula computes that portion of the **full variation integral**. Boundary terms would be needed for the variation of the mean curvature integral restricted to that portion. The distinction is important when bounding the tail of a finite moment below.

## Directed slope and support

Fix $b=.004$. The first budget enclosed $J_d$ simultaneously for every $d\in[0,.000008]$. It used the explicit physical coordinate derivatives to form the finite angular trigonometric polynomials and the directed R1600–R1736 interval initial-value enclosure. For a polynomial denominator $D(q)>0$ use any dyadic complex Laurent polynomial $W$ with $\rho=\|1-DW\|_1<1$, where the norm is the sum of absolute Fourier coefficients. Then the angular mean of a quotient with denominator $D^j$ is obtained from $W^j(1-(1-DW))^{-j}$ by taking constant terms, with an absolute tail bounded by the scalar binomial series. The floating Fourier fit selects $W$ only. All coefficients, residuals, and tails in the certificate are directed. Cartesian meridian coordinates and the regular polar basis of R1736 verified on the same complete first mother the stronger original support bound $p_W>.48$ for $W=\operatorname{diag}(1,1,.12)$, using the old quarter correspondence to cover both endpoints. The repeated symbol $W$ in this support bound denotes the fixed three-dimensional matrix.

The five finite slope enclosures, in increasing meridian order $[0,1],[1,2],[2,4],[4,8],[8,16]$, lie in
$$
 (1.05175,1.14921),\quad(.67064,.74664),\quad(-1.94027,-1.88928),\quad
 (-.13754,-.12101),\quad(-.00001453,-.00000911).
$$
The R1736 Riccati trap and polar bounds give original area of the two tails together below $.000010712$. Here is an explicit uniform integrand bound, also used for the finite tail. Put $\eta=\|S\|+\sqrt{1+\|S\|^2}-1<.00402$, $m_0=1-\eta$, $M_0=1+\eta$. The original initial metric measures all norms in this paragraph. One has $m_0\le s_{\min}(dF_S)\le s_{\max}(dF_S)\le M_0$ and shape norm below $2.98M_0/m_0^2<3.02$. In the $d$ direction the coordinate formula gives $|\partial_d F_S|<3.34$ for either member, using $|P|,|M|<1.65$. Thus $|\partial_d J|$ from both tails, measured per unit area of a single original surface on those tails, is less than $2(3.02)^2(3.34)M_0^2<100$. Summation yields
$$
 -.357<J_d(d,.004)<-.113. \tag{1}
$$
The same budget also integrated $J_{bb}(0,b)$ for $b\in[0,.004]$. Its complete enclosure was too wide to determine the sign of the finite change.

## The finite sign at zero diagonal

There is a boundary issue in combining the finite meridian panels with a second-variation tail. We first describe a direct tail estimate for the **finite curvature density**, rather than identifying it with the derivative formula of a closed surface. Use the regular polar chart of R1736, parametrized by $r$ and $q$. The scaled first jets $U=F_r,V=F_q/r$ span the tangent plane; its scaled corrected second jets are those in R1600 directed_geometry.py, evaluate_r. The corrections subtract the flat polar Christoffel terms of the coordinate domain and hence make no change to their normal components. They are linear in the ambient map, so the same corrections apply to the boosted maps. The densities in these jets are integrated against $r\,dr\,dq$. The true endpoint terrain near the poles has uniformly bounded second derivatives in these coordinates. A direct second-derivative bound for the original curvature density is supplied below.

At $d=0$ the map at $-b$ is a rigid rotation of the map at $b$ following $q\mapsto q+\pi$ on each sphere. At $b=0$ a quarter turn interchanges the two endpoints on each latitude. Hence the curvature-density difference has zero angular mean at $b=0$ and even angular mean in $b$, separately at each latitude. The same statements hold for the full polar tails.

On finite meridian intervals a second budget enclosed the actual moment at $b=.004$. Each complex meridian disk used the frozen analytic Riccati equation $u'=-Q-u^2$, $r'=-ur$, $h'=-2ph$, with $Q=p'/2-p^2$. For a disk of radius $R$, $|\Delta\tanh x|\le2R(1-\tanh^2 x)/(1-2R)$ follows from the addition formula and $|\tanh z|\le\tan R\le2R$. A polynomial Taylor enclosure gives the analytic $p,Q$ throughout; first exit from the complex Riccati ball and the exponential integral give the matching $u,r,h$ enclosures. The Fourier inverse on the complex disk gives a supremum bound $M$ for the angular mean using its actual physical denominator. The 13 equally spaced rational Lagrange weights $w_i$ integrate degree 12 exactly. For a panel of length $h$, choose $s=h/(2R)<1$. The uniform Taylor remainder and the operator norm of this quadrature bound the **mean** quadrature error by $(1+\sum|w_i|)Ms^{13}/(1-s)$. Integrating this bound pays the full meridian error.

The direct finite moment retained adequate enclosures on $[0,1],[8,12],[12,16]$. On the five intervening portions possible cancellation was too large. To enclose the same angular mean there, evaluate the finite coordinate jets in the three-point algebra $z^3=b^2 z$, with triple $A_0+zA_1+z^2 A_2$ matching values at $0,\pm b$. The boost factor has the exact triple $(1,0,1/(1+\sqrt{1+b^2}))$. If $N_0+zN_1+z^2N_2$ is the numerator of the difference and $D_0+zD_1+z^2D_2$ its common denominator, put $D_e=D_0+b^2D_2$. The even divided difference of the quotient is exactly
$$
 \frac{(N_2D_0-N_0D_2)D_e-(N_1D_0-N_0D_1)D_1}
 {D_0(D_e^2-b^2D_1^2)}.
$$
After multiplication by $b^2$ and angular averaging, the two rotation identities give the original desired finite value. Verified Fourier inversion on this quotient keeps its small scale. The five new portions use the already proved complex disks and supremum bounds for the same angular mean. No parameter interval or pole in the earlier successful portions was replaced.
In units of $10^{-6}$, outward bounds for the eight final portions through $x=16$ are
$$
\begin{array}{c|r|r}
[0,1]&-12.583864&-12.582189\\
[1,2]&-14.038892&-14.032582\\
[2,3]&6.112074&6.116599\\
[3,4]&11.335505&11.337429\\
[4,6]&8.629904&8.632691\\
[6,8]&1.099341&1.100248\\
[8,12]&.114152&.139712\\
[12,16]&-.000115&.002770
\end{array}
$$

For the finite tail, choose an oriented orthonormal tangent frame for the original metric $g_0$ at a material point. Its original covariant coordinate Hessians for $P,M$ are normal-valued with directional norm below $2.98$. They can be used for all the boosted normal components: the change of the domain Christoffel symbols multiplies $dF$ and hence has zero normal component. For pure $b$ the new $dF$ has norm below $1.005$ and smallest singular value above $.99598$. More sharply $\|dF\|\le M_0<1.00402$. Both $\partial_b dF=a\otimes\alpha$ and $\partial_b^2dF=a\otimes\alpha_2$ have one common fixed unit ambient axis $a$ for that member. The explicit boost gives $|\alpha|<1.005$ and $|\alpha_2|\le1$. Consequently $N=dF_1\times dF_2$ in the original orthonormal frame obeys
$$
 |N|<1.009,\quad |N'|<1.011,\quad |N''|<1.006 .
$$
Indeed $N'=a\times dF(\alpha_1e_2-\alpha_2^{\rm comp} e_1)$, where the subscripts here denote components of $\alpha$, and the cross product of the two first variations in $N''$ vanishes. The original covariant Hessians of $F,F',F''$ have directional norms below $2.98M_0, 2.98(1.005),2.98$ respectively. Thus $Q_{ij}=N\cdot\nabla^0_{ij}F$ and its two $b$ derivatives have operator norms below $3.03,6.1,12.2$. The norms for $g,g',g''$ are bounded by $1.009,2.02,4.05$; the adjugate in dimension two is a fixed orthogonal congruence of a symmetric matrix and preserves these bounds. With $T=\operatorname{tr}(\operatorname{adj}(g)Q)/2$ one obtains $|T|<3.06$, $|T'|<12.3$, $|T''|<50$. Also $D=|N|^2>.983$, $|D'|<2.05$, $|D''|<4.12$. The quotient rule now bounds $|(T/D)''|<150$ for each member per unit original area. Thus $450$ is a conservative bound for the difference. Original area density is the same for both and is preserved by the quarter correspondence at $b=0$. By the angular symmetries the constant and first-degree contributions to the integral over the two polar regions vanish. The finite tail therefore has absolute size at most $450\,(.000010712)(.004)^2/2<.038565\cdot10^{-6}$.

Summing gives
$$
 .629\cdot10^{-6}<J(0,.004)<.754\cdot10^{-6}.
$$
Together with (1) this gives the claimed strictly interior root and uniqueness by the intermediate value theorem. The last midpoint quadrature root of the earlier numerical fit was $.00000294301450533$.

## Material and unlabelled comparisons

By R1796 the initial diameter of either central boost is below $3.3(1+\eta)<3.31327$, and its maximal absolute principal curvature stays below $2.98(1+\eta)/(1-\eta)^2$. Take $r_*=.33134$. One has $r_* C<1$. The change in $(WF)\cdot n-r_* n\cdot Wn$ is at most $[1.65+1.02(1.65+2r_*)]\eta$, by the normal-angle and position estimates of R1796. This is smaller than $.12(.48-r_*)$. The true support of both complete transformed endpoints exceeds $r_*$. The offset covering and monotonic flow-parameter argument in R1796 proves reach at least $r_*$, greater than one tenth the diameter upper bound. The equatorial material pair at $q=\pi/2,3\pi/2$ stays on the second Cartesian axis and both boosts fix those coordinate vectors pointwise. Its antipodal radii are $1-e$ and $1+e$ at the two ends. Applying the triangle inequality to the difference of the two antipodal chord lengths shows that every ambient Euclidean motion leaves a labelled error at least $2e=.664$.

For an exact volume comparison let $v=(d,0,b)$ so $S=e_1v^T$. Write $C=(I+SS^T)^{1/2}$, $D_1=(I+S^TS)^{1/2}$. Their determinants equal $c$, $Ce_1=ce_1$, $D_1v=cv$. Under an addition $F\mapsto F+a\xi$ in a single constant direction $a$, the signed enclosed volume increment is $\int \xi\,a\cdot n_F\,dA_F$, exactly: the component of oriented area normal in direction $a$ is unchanged along the straight rank-one path. Apply this identity first to $CP$ and then to $D_1 M$. The cofactor identities $\operatorname{cof}(C)e_1=e_1$ and $\operatorname{cof}(D_1)v=v$ reduce the entire difference to
$$
 \int (v\cdot M)\,e_1\cdot n_P\,dA_P
 -\int P_1\,v\cdot n_M\,dA_M .
$$
The original volume terms cancel by the quarter correspondence. The coefficients of $b$ vanish by the original reflection in the plane perpendicular to $e_1$. The coefficient of $d$ is the explicit R1796 physical integral, so
$$
 \mathcal V(P_S)-\mathcal V(M_S)=-3\pi eLd_*\int_{\mathbb R}r^4 h\,dx\ne0.
$$
Compactness then gives strictly positive Hausdorff discrepancy after optimization over all of $\mathrm E(3)$. R1804 gives the additional three-patch motion for arbitrarily small balanced changes. Its parameter neighborhood has no stated radius reaching this particular $.004$ value. The present complete material and geometric estimates are endpoint estimates. The accompanying actual fixed-shear moving-waist computations make the remaining free-shoulder error explicit.

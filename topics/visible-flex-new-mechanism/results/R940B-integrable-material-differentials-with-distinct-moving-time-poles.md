# Closed material differentials with several independently moving time poles

Let $M$ be a connected closed material surface and let $s$ range in a real interval containing zero. A complex pole is a pole of a rational **material differential** as a function of time. Its material primitives need not be rational functions of time. The constructions below give actual real positions, with both material derivatives taken from those positions. We distinguish them from the previously treated rational position with one conjugate pair and from a rotation field whose material exterior derivative is still nonzero.

## The two coefficients of the material exterior derivative

Let $\rho_j:M\to(0,\infty)$ be $C^2$, with disjoint compact ranges. Suppose
$$
A(s)=A_\infty+
\sum_{j=1}^m\left(\frac{U_j}{s-i\rho_j}+
                    \frac{\overline{U_j}}{s+i\rho_j}\right)
$$
is a real spatial-vector-valued material one-form for real $s$. The coefficients $U_j$ are complex $C^1$ one-forms. Its material exterior derivative is identically zero for all $s$ precisely when
$$
dA_\infty=0,\qquad d\rho_j\wedge U_j=0,\qquad dU_j=0
$$
everywhere for every $j$. Indeed partial fractions give the respective coefficients $i\,d\rho_j\wedge U_j$ at order two and $dU_j$ at order one. The constant term is read at infinity. Vanishing on a real interval suffices by the rational identity at each material point. This test includes critical points without division. On a connected portion of a regular level, local coordinates $(\rho_j,y)$ give $U_j=L_j\,d\rho_j$ and $\partial_yL_j=0$. Distinct components of the same level may carry different profiles. An arbitrary local choice does not automatically extend across critical points, around a level cycle, or to a single profile on the numerical range of $\rho_j$. On a sphere every globally defined closed one-form here has a primitive. On another closed surface the periods must also vanish.

For a constructive globally exact choice, take a single complex vector profile $L_j(u)$ on the whole range of each $\rho_j$, of class $C^1$. Fix $u_j$ in that range and a $C^2$ initial position $X$. Set
$$
K(s,u)=\frac{1}{s-iu}-\frac{i}{u}=\frac{s}{u(u+is)},\qquad
Y(s,p)=X(p)+2\operatorname{Re}\sum_j
             \int_{u_j}^{\rho_j(p)}K(s,u)L_j(u)\,du. \tag{1}
$$
For every real $s$ this gives a single-valued position on every component and at every critical point. It has $Y(0)=X$. Writing $D_j=K L_j$, its first and second material derivatives in an arbitrary chart are
$$
Y_a=X_a+2\operatorname{Re}\sum_jD_j\rho_{j,a},\qquad
Y_{ab}=X_{ab}+2\operatorname{Re}\sum_j
\left(D_j\rho_{j,ab}+\partial_uD_j\,\rho_{j,a}\rho_{j,b}\right). \tag{2}
$$
In particular the angular and radial velocities cannot be assigned independently of the position. Time compositions by a common $C^2$ clock preserve these formulas.

## Exact fixed-metric conditions and finite degree

For (1), $A=dY$ has the displayed rational form with $U_j=L_j(\rho_j)d\rho_j$. In the following formulas dots are complex bilinear extensions of the real Euclidean dot product. Let $A_j^{\rm reg}$ be the constant Laurent term of the one-form $A$ at $s=i\rho_j$, evaluated at the given material point. It includes the other upper and lower poles, the conjugate of the same pole, and $A_\infty$.
The conditions for $A(s)^TA(s)=g$ for all real $s$ are
$$
 A_\infty^TA_\infty=g,\qquad
 U_j^TU_j=0,\qquad 2\operatorname{Sym}(U_j^TA_j^{\rm reg})=0
 \quad (1\le j\le m). \tag{3}
$$
These are exactly the constant, double and simple coefficients of the rational Gram difference. Conjugate coefficients follow automatically. At a regular point the second condition is $L_j\cdot L_j=0$, and the third is the vanishing of the entire material one-form $L_j\cdot A_j^{\rm reg}$. At a critical point the undivided formulas (3) apply. For (1) one may replace the test at infinity by $dX^TdX=g$, since the vanishing of all principal parts makes the Gram constant. A null residue by itself places no restriction on the regular contribution of the other poles and gives no isometric immersion conclusion.

At one fixed material label put $Q=\prod_j(s^2+\rho_j^2)$. Formula (2) writes the tangent columns as $T/Q$ and the three Hessian vectors as $H/Q^2$, with numerator degrees at most $2m$ and $4m$. Here $K=s/(s^2+u^2)-i s^2/[u(s^2+u^2)]$ on the real line. Thus $T^TT$ and $Q^2g$ both have degree at most $4m$. For the principal curvatures put $G=T^TT$, $W=T_1\times T_2$ and $B_{ab}=W\cdot H_{ab}$. At an immersed label the first and second forms are $G/Q^2$ and $B/(Q^2\sqrt{\det G})$. The test $|\kappa_i|\le1/\tau$ on this entire time line reduces to
$$
 \det G>0,\qquad (\det G)^2G-\tau^2B\operatorname{adj}(G)B\succeq0. \tag{4}
$$
The matrix in (4) has degree at most $20m$; a determinant test can have degree $40m$. These are full-time polynomial tests at fixed material labels for the **isolated model (1)**. When a preceding trajectory or other fields are added, their own differentiations and time descriptions have to be included. A chord between distinct material labels in (1) generally contains logarithms, so (4) does not give the two ordered ball tests or a global reach certificate.

## Integrals actually used for the position

Take $\rho_j=m_j+h_j\,a_j\cdot n$ on a material sphere with unit coordinate $n$, and $h_j>0$. Four tetrahedral vectors $a_j$ recover $n$ from the four dot products. Positive disjoint intervals $[m_j-h_j,m_j+h_j]$ keep the poles distinct over the whole space. For a quadratic spatial profile $L_j(u)$ use the real basis $1,(u-m)/h,((u-m)/h)^2$ independently for the real and imaginary vector coefficients. With
$$
 H_s=\log\!\left(1+\frac{u-m}{m+is}\right),\qquad H_0=\log(u/m),
$$
the three primitives in (1), anchored at $m$, are
$$
 J_0=i(H_s-H_0),\quad
 J_1=(sH_s-mJ_0)/h,\quad
 J_2=[s(u-m)-(is^2+2ms)H_s+m^2J_0]/h^2 .
$$
The integral $H_s$ uses the continuous logarithm from $m$ to $u$ on a horizontal segment in the right half-plane. Its logarithm of a ratio has positive real argument component, so the principal branch suffices. Differentiation gives the three integrands exactly, using $uK=s/(u+is)$ and $u^2K=s-is^2/(u+is)$. The real position columns are $2\operatorname{Re}J_\ell$ and $-2\operatorname{Im}J_\ell$. In particular both ends of a material chart and the coordinate poles of the sphere use the same global smooth scalar evaluation.

There is a specific reason to keep additional independent material directions. Suppose on a two-sheet region a proposed update is $G_s(u,v)$, common to both sheets, and the two old positions differ by $h(u,v)e$ with constant unit $e$. Equality of the new metric to the corresponding old metric on both sheets, followed by subtraction, gives
$$
 2\operatorname{Sym}\big(dh\otimes d(e\cdot G_s)\big)=0.
$$
At a point with $dh\ne0$ this forces $d(e\cdot G_s)=0$, by evaluating on a nonzero gradient direction and then on its kernel. If this covers a dense connected region the missing derivative extends there by continuity. Four material directions spanning $\mathbb R^3$ avoid the forced coincidence of all scalar arguments at two different sphere labels. The four arguments do not ensure solvability of (3). A separately free Cartesian family, actual time-dependent amplitude after both orthogonal alignments, curvature, and both directions of ball contact remain part of the physical calculation.

## Interpolating real time jets and approximating full trajectories

Several disjoint pairs can use the same material coordinate $v=a\cdot n$. Let $\rho_\ell(v)=m_\ell+h_\ell v$ with $h_\ell>0$, and let all their positive ranges be pairwise disjoint. A material derivative in the $v$ coordinate of the correction (1) is
$$
 \sum_{\ell=1}^k
 \frac{2h_\ell\big(s\,\operatorname{Re}L_\ell+
                    s^2\operatorname{Im}L_\ell/\rho_\ell\big)}
      {s^2+\rho_\ell^2}. \tag{5}
$$
At any fixed $v$ its $2k$ real scalar basis functions span exactly the rational functions
$$
 \frac{p(s)}{q_v(s)},\qquad
 q_v(s)=\prod_{\ell=1}^k (1+s^2/\rho_\ell(v)^2),\qquad
 p\in\mathbb R[s],\quad \deg p\le 2k,\quad p(0)=0. \tag{6}
$$
The functions are in (6) by multiplication by the common denominator. If a real linear combination vanishes, its residue at each upper pole is $h_\ell L_\ell$, so each of its two coefficients vanishes. Equality follows by the real dimension. For a family of prescribed polynomials with smooth coefficients in $v$, conversion between (6) and the profiles in (5) is smooth, since the finite-dimensional coefficient system is smooth and invertible at every $v$.

It follows that $2k$ further real Hermite data can be prescribed, besides the compulsory value zero at $s=0$. At each distinct nonzero node use successive derivative orders starting with the value; additional derivatives at zero must start with order one. To see this directly, prescribe the corresponding jets of $p=q_v f$ by the product rule. The homogeneous polynomial satisfying $2k+1$ zero data has roots, counted with multiplicity, totaling $2k+1$ and degree at most $2k$. This proves unique solvability by dimension; fewer conditions can be completed arbitrarily. The data here are for the true derivative along $v$. Integration gives positions up to a common time-dependent translation for the constants averaged over each material argument. For example,
$$
 \partial_s Y(0)=2\sum_j\int^{\rho_j}\operatorname{Re}L_j(u)\,du/u^2,\qquad
 \partial_s^2Y(0)=4\sum_j\int^{\rho_j}\operatorname{Im}L_j(u)\,du/u^3,
$$
with the fixed lower limits in (1). Consequently one pair per material direction can realize two prescribed derivative profiles at the initial time, independently, by choosing $\operatorname{Re}L$ and $\operatorname{Im}L$. Neither formula makes an incompatible target a genuine infinitesimal isometry.

On a compact real time interval containing zero, the union of the position families (1), with arbitrarily many directions, poles and smooth profiles, and an optional common time-dependent translation, is dense in the jointly $C^2$ position families with a prescribed $C^2$ initial map on the standard smooth material sphere. Here the topology controls all derivatives of total order at most two in time and material, in a fixed finite sphere atlas. The initial map is preserved exactly. For a proof let $Z(s,n)$ be the target difference from the fixed initial map. Extend it to a spatial neighborhood by radial projection and extend in time across the two endpoints. For the time extension at an endpoint one may reflect a linear combination of the three values at the inward times $t,2t,3t$, choosing the three weights by the Vandermonde equations that match orders $0,1,2$. Multiply by a smooth cutoff equal to one on a smaller compact neighborhood. Convolution with a Gaussian tends to the extended function in $C^2$ on that compact neighborhood, by uniform continuity of its derivatives. For fixed Gaussian width the convolution of the compactly supported extension is entire in the complexified variables, by differentiating the exponential integral on compact sets. Its Taylor polynomials and their derivatives through order two converge uniformly on the compact real set. Subtract the polynomial at $s=0$ from each such approximation. Since the target difference is zero there, the resulting jointly polynomial approximants still converge in $C^2$ and have their initial value exactly zero.

Every polynomial in $n$ is a finite sum of polynomials in linear forms $a\cdot n$ plus a constant. For each homogeneous degree the symmetric powers $(a\cdot n)^d$ span: a linear functional killing all these powers would give a polynomial in the entries of $a$ vanishing identically, hence kill every degree-$d$ monomial. Normalize all nonzero $a$. This reduces the approximation problem to a product $P(s)w(v)$ with $P(0)=0$, together with a translation. Take $2k\ge\deg P$, and shift $k$ disjoint positive pole intervals towards infinity with their widths fixed. For the desired $v$ derivative use in (6)
$$
   w'(v)\,P(s)/q_v(s).
$$
On the compact range of $v$ and $s$, $q_v\to1$ together with all its derivatives of any fixed finite order; the inverse has the same convergence to one. The derivatives with respect to $s$ and $v$ of this proposed function therefore converge to those of $w'(v)P(s)$. Obtain its smooth profiles by (5). Integrate from $v=0$ and add the common translation $w(0)P(s)$. The resulting positions and their joint derivatives through order two converge to $P(s)w(v)$. For the finite number of terms all intervals can be made mutually disjoint. This proves the stated density.

The regular pole approximants can also interpolate the time jets of a prescribed **finite ridge-polynomial** target at specified times. Choose the Hermite nodes, including zero, with total multiplicity $2k+1\ge\deg P+1$. If necessary add nodes or increase $k$. For each $v$ replace the numerator $P$ in the preceding approximation by the degree-at-most-$2k$ polynomial interpolating $Pq_v$ at those nodes with the specified multiplicities. The numerator still vanishes at zero, and division by $q_v$ reproduces the desired time jets there. The interpolation is a fixed linear operation in the node jets. Applied to $Pq_v$ it tends with its material derivatives to the interpolant of $P$, which equals $P$. The approximation on the whole real time interval thus persists along with exact time interpolation at the prescribed nodes. These are existence and representation statements; widely separated far poles may lead to poorly conditioned coefficient recovery. They provide no numerical convergence rate, no recovery of a compatible deformation from incompatible data, and no certification by a fixed finite pole list. Joint periodicity at a seam requires matching its genuine time jets or an explicitly periodic common clock.

## Solving the time-independent residue equations in a prescribed family of null directions

For each pole choose a known nonzero complex null vector $E_j(u)\in\mathbb C^3$, with $E_j\cdot E_j=0$. Its direction may vary smoothly along its own material coordinate. Write $L_j=a_j E_j$ with a complex scalar profile $a_j$. There is no relation between the profiles at different poles. All double Gram residues vanish identically in this class. At $s=i\rho_j$ the regular value of the differential other than its own singular term is
$$
 T_j=dX+2\sum_k\frac{\operatorname{Im}L_k}{\rho_k}\,d\rho_k+
       \sum_{k\ne j}\frac{L_k}{i(\rho_j-\rho_k)}\,d\rho_k+
       \sum_{k}\frac{\overline L_k}{i(\rho_j+\rho_k)}\,d\rho_k .
$$
This follows by taking the constant Laurent coefficient of (2); the second sum excludes the selected upper pole and the third includes its lower conjugate. On each active region $a_j\,d\rho_j\ne0$, the simple coefficient vanishes exactly when the complex one-form
$$
    E_j\cdot T_j=0. \tag{7}
$$
Indeed it is the symmetric tensor $a_j[d\rho_j\otimes(E_j\cdot T_j)+(E_j\cdot T_j)\otimes d\rho_j]$. The map $b\mapsto v\otimes b+b\otimes v$ is injective for a fixed nonzero real covector $v$, also after complexifying $b$. At inactive points one uses the undivided tensor. With $E_j$ prescribed, (7) is real-affine in the real and imaginary scalar profiles, including every other pole. Thus fixed finite scalar basis functions give a simultaneous real linear system on all sampled material labels. Enforcing (7) beyond an active set can restrict the solutions and is optional. For the isolated position (1) a solution on the entire material sphere has $dY^TdY=dX^TdX$ for every real $s$ by (3). An embedded complete family, sufficient material movement, and an unlabelled separation need their own arguments.

There is a residual formula covering the whole real time line at each label. Set
$$
 B_j=a_j[d\rho_j\otimes(E_j\cdot T_j)+(E_j\cdot T_j)\otimes d\rho_j].
$$
Then
$$
 dY_s^TdY_s-dX^TdX=2\operatorname{Re}\sum_jK(s,\rho_j) B_j. \tag{8}
$$
Both sides have those exact simple principal parts, no double parts and zero value at $s=0$. Their difference is a rational function without poles including infinity and hence is zero. For $g=dX^TdX>0$, $\|b\|_{g^{-1}}^2=\overline b^T g^{-1}b$ and the spectral norm on the complexified tangent frame, (8) gives
$$
 \sup_{s\in\mathbb R}\|g^{-1/2}(dY_s^TdY_s-g)g^{-1/2}\|_{\rm op}
 \ \le\ 4\sum_j
 \frac{|a_j|}{\rho_j}\,\|d\rho_j\|_{g^{-1}}\,\|E_j\cdot T_j\|_{g^{-1}}. \tag{9}
$$
Use $|K(s,\rho)|\le1/\rho$ and the two rank-one terms per pole. A fixed envelope for $|a_j|$ turns the right side into a convex sufficient bound on the affine unknowns in (7). Formula (9) has a whole-material interpretation only with uniform material bounds. Its value from finite floating data is a pointwise model estimate. Extra time-dependent physical terms require the associated additional Gram coefficients.

A fixed direction can be selected from any measured polynomial vector residue $L(u)$ without a search over rotation angles. Form $M=\int L L^*\,d\mu=A+i[v]_\times$ with a positive sampling or integration measure and real symmetric $A$. A unit complex null line has projector
$$
 P_n=\tfrac12(I-nn^T+i[n]_\times),\qquad |n|=1.
$$
Indeed one may write its generator as $(e+if)/\sqrt2$ with $e,f$ real orthonormal and $e\times f=n$. Minimizing $\int |L-P_n L|^2d\mu$ amounts to maximizing
$$
   \operatorname{tr}(P_n M)=\tfrac12\big(\operatorname{tr}A-n^T A n+2v\cdot n\big).
$$
The last identity follows from $\operatorname{tr}([n]_\times[v]_\times)=-2n\cdot v$. This is the three-dimensional sphere-constrained quadratic problem. Adding a scalar multiple of $|n|^2$ gives a positive definite quadratic term; its maximum over the unit ball lies on the unit sphere. Thus the full secular solution, including its possible extremal eigenspace case, applies directly. The best shared line is exact for the given measure. It only initializes the coupled (7) and does not imply their solvability. For polynomial data the moments of the coefficient products over a real interval can be evaluated directly.

A changing null direction on an interval can also be prescribed algebraically. For two complex scalar functions $a,b$ the vector $(a^2-b^2,\ i(a^2+b^2),\ 2ab)$ has zero bilinear square at every argument. Choosing $a,b$ affine in the scalar material coordinate gives a quadratic vector profile covered by the explicit primitive above, with an independent constant complex gain. One may retain unrestricted physical coefficients alongside the restricted exact-double-residue proposals. The latter impose (7) on an actual space of integrated positions and do not imply a global rotation representation for arbitrary additional spatial fields.


## Recovering one null profile from the regular differential of the other layers

Leave out layer $j$ in the formula for $T_j$ above, including its conjugate and its contribution to the constant at infinity, and call the remaining differential $C_j$. For a unit null generator $E$ at the given value of $\rho_j$, the exact contribution of its own layer is
$$
 E\cdot T_j=E\cdot C_j+i\overline{a_j}\frac{d\rho_j}{2\rho_j}.                 \tag{10}
$$
Indeed its two vector terms beyond $C_j$ are $(-iL_j+i\overline{L_j}/2)d\rho_j/\rho_j$. The term in $E\cdot E$ vanishes and $E\cdot\overline E=1$. Both first material derivatives of the full position enter (10).

On any regular material level, express the covectors in an orthonormal frame for the frozen metric and use a positive measure on that level. Let $U$ be the stacked real covector $d\rho_j/(2\rho_j)$ and let $C$ denote the two rows of $C_j$ at each material point. Both are elements of the corresponding complex $L^2$ space, with $C$ acting on constant vectors in $\mathbb C^3$. For fixed generator $E$, the phase and magnitude minimizing $\|CE+i\overline a\,U\|^2$ satisfy
$$
 \overline a=i\frac{U^*CE}{U^*U},\qquad
 \inf_a\|CE+i\overline a\,U\|^2=\|(I-\Pi_U)CE\|^2.                         \tag{11}
$$
This is an equality for the weighted Hilbert norm. If $U=0$, the term from $a$ is zero and one uses the full residual. The undivided Gram test at an inactive or critical point remains (3).

More generally require one constant generator on a band and set $a(u)=\sum_\ell a_\ell p_\ell(u)$ with real scalar basis functions. Stack the weighted rows and form the real operator $V$ with columns $p_\ell(\rho_j)U$. The minimizing complex coefficients solve $iV\overline{\boldsymbol a}=-\Pi_V CE$. An orthonormal basis of the range gives the unique projected value even in deficient rank. If the finite data are used numerically, the largest discarded singular value and the remaining residual belong in the report. A component of the representation lying in the actual kernel need not be fixed to an arbitrary nonzero value.

Define the positive Hermitian $3\times3$ matrix $M=C^*(I-\Pi_V)C=A+i[v]_\times$. Optimizing the unit null direction as well is exactly the minimization of $\operatorname{tr}(P_nM)$ from the preceding section. Its minimum is obtained by **maximizing** $n^TAn-2v\cdot n$ on the real unit sphere. Form the generator from that normal and recover all complex amplitudes through (11). Its choice of unit complex phase is canceled by the recovered amplitude. This optimizes the chosen layer's equation with the other physical profiles held fixed. Replacing it changes the equations for the other layers. One can update their regular tensors and then refit all layers and all endpoint position rows in one system. No monotone decay or exact solution for the full system follows from the one-layer formula.

There is an obstruction to using an isolated moving pole on a complete regular level. Suppose $X$ is a real immersion of a closed surface and only one group $L(\rho)$ occurs. If the exact metric equals $dX^TdX$ on a time interval and $L(u)\ne0$ for a regular value $u$ in the image, the unit null line at $u$ is fixed along any component of $\rho^{-1}(u)$. Evaluate the simple equation on its tangent to obtain $E\cdot dX(T)=0$. The real vector $dX(T)$ must lie in the fixed real line perpendicular to both $\operatorname{Re} E$ and $\operatorname{Im} E$. A regular immersed circle cannot have its derivative everywhere a nonzero scalar multiple of a fixed real vector, by the maximum principle for its coordinate on that line. Thus $L$ vanishes at every regular value in the image of a nonconstant $C^2$ scalar $\rho$. Sard's theorem and continuity give $L=0$ on the full interval of values of $\rho$ when the surface is connected. If $\rho$ is constant then $d\rho=0$ and its primitive changes only the translation. The same level-circle argument applies if every other pole coordinate is constant on that level component, since then $C_j(T)=dX(T)$. It does not apply to transverse pole coordinates, whose contribution to $C_j(T)$ generally has a nonzero imaginary part. This obstruction concerns the exact fixed-metric class and does not quantify a finite tolerance gap.


## The size of the transverse layers on a closed latitude

Assume (1) with $g=dX^T dX$, where $X$ is a real $C^2$ immersion. Give the material sphere its actual metric $g$. Fix a regular value $u$ of $\rho_j$ and one closed component $\Gamma$ of its level. Choose either unit tangent $T$ and let $N=\nabla_g\rho_j/|d\rho_j|_g$ there. The real $2\times3$ matrix with rows $\operatorname{Re}L_j(u)$ and $\operatorname{Im}L_j(u)$ has smaller singular value $\sigma_j(u)$. If its rank is two, let $e$ be a real unit normal to the row plane. At an extremum of $e\cdot X$ on $\Gamma$, $dX(T)$ belongs to that plane and has length one. Thus
$$
 |L_j(u)\cdot dX(T)|\geq \sigma_j(u).
$$
In rank at most one the lower bound is zero and needs no plane choice. A nonzero null residue has two perpendicular real rows of the same length, so $\sigma_j(u)=|L_j(u)|/\sqrt2$, using the Hermitian vector norm.

At this material point define
$$
 B_j(T)=\sum_{\ell\ne j}\frac{u}{\rho_\ell}
 \left(\frac1{|u-\rho_\ell|}+\frac1{u+\rho_\ell}\right)
 |L_\ell(\rho_\ell)|\,|d\rho_\ell(T)|.
$$
The $j$-th derivative in the $T$ direction vanishes at every time because $d\rho_j(T)=0$. Substituting $s=iu$ in each other pole pair of $A(s)(T)-dX(T)$ gives coefficients $-iu/[\rho_\ell(u-\rho_\ell)]$ and $iu/[\rho_\ell(u+\rho_\ell)]$. Hence the norm of their sum is bounded by $B_j(T)$. For a nonzero exactly null residue an exactly isometric path must have $B_j(T)\ge1/\sqrt2$ at the stated extremum. This is a constraint on how much the other material coordinates change around a complete level.

There is a finite-error version that also covers a profile whose two real rows are not a null pair. Take any $4m-1$ distinct real parameters $s_d$ reached by the actual path, with Lagrange interpolation polynomials $\ell_d$. At the chosen material point set
$$
 Q_j(s)=(s^2+u^2)\prod_{\ell\ne j}(s^2+\rho_\ell^2)^2,\qquad
 H_j=\frac{\sum_d|\ell_d(iu)|Q_j(s_d)}
 {2u\prod_{\ell\ne j}|\rho_\ell^2-u^2|^2}.
$$
Let $\eta$ bound the operator norm of $A(s_d)^TA(s_d)-g$ in a $g$-orthonormal frame at these times and this material point. The mixed component $r(s)=A(s)(N)\cdot A(s)(T)-g(N,T)$ has simple poles at $\pm iu$ and at most double poles at every other pair. Here and below “at most” includes vanishing residues. Since $r$ is bounded at infinity, $P=Q_jr$ is a polynomial of degree at most $4m-2$. Its residue at $iu$ before multiplication was $d\rho_j(N)L_j\cdot A_j^{\rm reg}(T)$. Interpolating $P$ at the real nodes gives
$$
 \eta H_j\ \ge\
 |d\rho_j(N)|\,|L_j\cdot A_j^{\rm reg}(T)|
 \ \ge\ |d\rho_j|_g\,\big(\sigma_j-|L_j|B_j(T)\big)_+.                 \tag{12}
$$
The first inequality holds at every regular point for its true mixed residue. The second displayed estimate uses the selected level extremum. One may take the infimum of its nonnegative right side divided by $H_j$ over the whole level if only bounds uniform on the circle are available. A computed small residue or a very large $H_j$ may give no useful numerical separation. The time-polynomial step is specific to (1). Extra moving backgrounds require their own time terms.

## When all pole coordinates lie in one material plane

Here $n$ denotes the standard material coordinate on $S^2$. Suppose $X:S^2\to\mathbb R^3$ is a $C^2$ embedding. Take in (1) finitely many affine material functions $\rho_j=m_j+a_j\cdot n$ with disjoint positive ranges, and suppose all the nonconstant active vectors $a_j$ span a subspace of dimension at most two. Assume each complex vector profile $L_j$ is real analytic in the interior of its interval of values and continuous to its ends. Polynomial profiles satisfy this assumption. If the path has exactly the metric $dX^TdX$ throughout a time interval, its members differ by rigid motions. The following proof imposes no reflection symmetry on $X$ or on its metric.

Discard identically zero profiles and absorb constant-coordinate layers into translations. With no remaining layer the assertion follows directly. If the material directions lie on one line, all the other pole coordinates are constant on any complete regular level of a given layer. The last paragraph of the preceding single-layer proof applies to each such level, forcing each active profile to vanish.

For span two let $P$ be the plane of the active material directions. Orthogonal projection from the material sphere onto the open unit disk in $P$ has two smooth inverse sheets $n_\pm(q)$. Both sheets extend continuously to the same points of the boundary circle. Write $X_\pm(q)=X(n_\pm(q))$. The displacement $G_s=Y_s-X$ is a single function of $q$ on both sheets up to the same translation. On each sheet the exact metric equation reads
$$
 dX_\pm^TdG_s+dG_s^TdX_\pm+dG_s^TdG_s=0 .
$$
Subtracting eliminates the last term. At each upper pole the residue of the difference is
$$
 2\operatorname{Sym}\!\left[(d(X_+-X_-)^TL_j)\otimes d\rho_j\right]=0 .
$$
A symmetric product of a complex covector with a nonzero real covector can vanish only when the complex covector vanishes, as one sees in coordinates with the real covector along the first axis. Each active $d\rho_j$ is nonzero on the open disk. Thus $L_j\cdot d(X_+-X_-)=0$ for every $j$. The double residue on either sheet separately gives $L_j\cdot L_j=0$.

The vector $\delta X=X_+-X_-$ is nonzero everywhere on the open disk because $X$ is injective, and tends to zero on its boundary. At least one derivative of $\delta X$ is nonzero on some interior open neighborhood. The zero set of any nonidentically zero analytic one-variable profile is discrete in its interval, so one can shrink to a connected open set on which all the profiles and one particular derivative of $\delta X$ are nonzero. The real and imaginary parts of each $L_j$ span a plane perpendicular to that derivative. Their real normal lines therefore coincide at each point of this open set. Take coordinates $u=\rho_1,v=\rho_2$ from two independent active directions and restrict further to a product rectangle. The common normal line of $L_1(u)$ and $L_2(v)$ depends only on $u$ and only on $v$. It is a fixed line over the rectangle. Choose a real unit vector $e$ on it. For every $j$, $e\cdot L_j$ vanishes on a nonempty interval of $\rho_j$ values since every active affine function maps the rectangle to an open interval. Analytic continuation in just this one real variable, followed by endpoint continuity, gives $e\cdot L_j=0$ everywhere on its range.

Equation (1) now gives $e\cdot(Y_s-X)=0$ on the entire material sphere, allowing a common translation if a different primitive was chosen. Apply the closed fixed-coordinate isometric-path theorem in [R938](R938-a-closed-isometric-path-preserving-one-labelled-cartesian-coordinate-is-rigid.md). This proves rigid congruence for the full time interval. It gives no numerical value for a finite-error gap. A tetrahedral set of four active material directions spans three dimensions and falls outside this result. Additional independent Cartesian fields can also distinguish the two projected sheets.

A finite estimate uses the same two genuine material sheets without analyticity. At a regular projected label let $M=(dX_+)^TdX_++(dX_-)^TdX_-$. For a common displacement $G_s$, the difference of the two actual Gram errors equals $d(\delta X)^TdG_s+dG_s^Td(\delta X)$ exactly. If each relative error is bounded by $\eta$ against its own positive material metric, adding the two Loewner bounds gives
$$
 \left\|M^{-1/2}\!\left[d(\delta X)^TdG_s+dG_s^Td(\delta X)\right]M^{-1/2}\right\|_{\mathrm{op}}
 \le \eta .                                                               \tag{13}
$$
For a general physical candidate decompose its position into two possibly different background positions $Z_\pm$ and a shared increment $G_s$. In (13) add the known difference of the background Gram errors and replace $\delta X$ inside the brackets by $Z_+-Z_-$. The same derivation applies. With the backgrounds fixed this difference is an affine function of the full finite common update. Both individual Gram errors and the separate geometry and amplitude conditions still require evaluation on the resulting positions.

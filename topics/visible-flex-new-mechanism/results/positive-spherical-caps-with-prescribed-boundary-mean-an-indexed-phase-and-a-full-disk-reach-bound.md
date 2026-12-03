# An entire positive cap with prescribed boundary mean curvature, a scalar seam phase, and a two-sided distance bound

Choose a round material disk $D_k(s_0)$ of Gaussian curvature $k>0$, geodesic radius $s_0<\pi/(2\sqrt k)$, labelled up to and including its full rim. The pole is an ordinary interior point. Prescribing a *nonconstant* smooth function $h>\sqrt k$ on this rim produces genuinely nonrotational isometric disks. For the branches below, their entire physical curvature is controlled by $\max h$; a further explicit size inequality controls every pair of points on each physical disk, including its edge.

This produces exact choices for the positive end of a mixed-curvature cap problem. The [previous spherical Dirichlet construction](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md) already uses Caffarelli–Nirenberg–Spruck for arbitrary smooth gnomonic Dirichlet values and gives one scalar normal-derivative matching equation. The boundary mean datum below is a different choice: when taken from an actual incoming immersion it sets both principal eigenvalues without any nonlinear equation at the seam. Their eigendirection still needs matching all around the rim. Neither criterion makes the intervening annulus exist.

## Hong's theorem and its precise registration

We use [Jiaxing Hong, *Positive disks with prescribed mean curvature on the boundary*, Asian J. Math. 5 (2001), 473–492](https://doi.org/10.4310/AJM.2001.v5.n3.a4), in the author's explicit [ICM statement, Theorem 7, pp. 162–164](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2002.3/ICM2002.3.ocr.pdf#page=162). For a smooth positive-curvature disk admitting a $C^2$ reference isometric immersion $X_0$, orient the second form positively and let $H_0$ denote its mean curvature (half the trace). A sufficient boundary assumption is
$
 h/\sqrt K-1>4\max_{\partial D}(H_0/\sqrt K-1)
 \quad\hbox{at every boundary point}.
$
Fix a nonnegative integer $n$, a boundary label $p_0$, and $n$ distinct interior labels $p_1,\dots,p_n$. The prescribed $h$, one principal direction tangent to the boundary at $p_0$, Hong index $n$, and $H(p_j)=H_0(p_j)$ give two smooth solutions on the closed disk, with rigid pose factored out. We use the two solutions as an unordered pair; no assertion that these are all immersions with the same $h$ after dropping the phase, index or interior conditions is required. *For a round material disk* the reference round embedding gives $H_0=\sqrt k$, so every smooth $h>\sqrt k$ satisfies the strict condition. For $n=0$ there are no additional interior labels; for $n>0$ the specified labels are umbilics of the round-disk solutions, since a positive $2\times2$ shape with determinant $k$ and half-trace $\sqrt k$ is scalar. This theorem gives immersions; the embedding and reach conclusions below are separate. A nonconstant $h$ immediately excludes any ambient one-parameter rotation realizing the intrinsic rotations of this disk, since the positive mean curvature would otherwise be constant along its boundary orbit.

The index sign matters. Use a positively oriented, smooth conformal Cartesian chart on the disk and its global oriented orthonormal frame. With metric coefficients $E,F,G$ and second-form coefficients $L,M,N$, Hong's index is the winding of
$
 (EM-FL)+i(GL-EN)
$
along the positively oriented boundary for a rim with no umbilics. In the global orthonormal frame put $C=(A_{11}-A_{22})+2iA_{12}$, where $A=g^{-1}II$ is written in orthonormal components. In conformal coordinates $E=G>0,\ F=0$. Multiplying the real coordinate of Hong's complex number by 2 and dividing by a positive scalar does not alter winding; the resulting direction is $i\overline C$. Thus ${\rm wind}(C)=-n$. In the oriented rim frame $(T,U)$, where $T$ is the counterclockwise unit tangent and $U$ points **into the disk**, the frame angle $\beta$ relative to the global conformal frame winds once. Direct rotation of the basis gives $C_{\rm rim}=e^{-2i\beta} C$ and
$
 {\rm wind}(C_{\rm rim})=-n-2. \tag{1}
$
Use the same orientation and true material labels on both sides of a seam. In particular, a nowhere-umbilic incoming rim with zero winding in its own tangent–inward frame does not match any of this theorem's $n\ge0$ branches. Other spherical disk solutions remain available through the previous Dirichlet criterion.

## An entire physical curvature bound from the boundary data

For a smooth immersion with positive definite $A$ and intrinsic Gaussian curvature $K>0$, put $T_0=\operatorname{tr}A=2H$. In an orthonormal frame use the rough Laplacian $\Delta=\nabla_i\nabla_i$ with Euclidean sign. Commuting derivatives of the Codazzi tensor $II$ gives
$
 (\Delta II)_{ij}=(\nabla^2 T_0)_{ij}
                      +K(2II_{ij}-T_0g_{ij}).
$
Indeed $\nabla_a II_{ij}=\nabla_i II_{aj}$; after taking another derivative in $a$, the divergence term is $\nabla_i\nabla_jT_0$ and the two curvature contractions in dimension two yield the stated zero-order term. Also
$
 \Delta\log\det A=\operatorname{tr}(A^{-1}\Delta A)
      -\sum_i\operatorname{tr}(A^{-1}\nabla_iA\,A^{-1}\nabla_i A).
$
By Gauss, $\det A=K$ and $\operatorname{tr}A^{-1}=T_0/K$. Hence
$
 A^{-1}:\nabla^2 T_0=
 \Delta\log K +\sum_i\|A^{-1/2}(\nabla_iA) A^{-1/2}\|_{\rm F}^2
                         +T_0^2-4K.
$
An interior maximum of $H$ has nonpositive left side. In constant curvature, $H\ge\sqrt k$, and no interior value strictly above the rim maximum is possible. In particular, for $h_*=\max_{\partial D}h$,
$
 \max_D H=h_*,\qquad \max_D\|A\|_{\rm op}
     = B:=h_*+\sqrt{h_*^2-k}. \tag{2}
$
The equalities include the rim. The calculation also gives $H_{\max}^2\le\max\{\max_{\partial D}h^2,\sup_D(K-\Delta\log K/4)\}$ for variable strictly positive $K$, provided the metric and immersion have the indicated derivatives. No such bound is asserted across $K=0$.

## Physical embeddedness and all ordered normal pairs, including boundary feet

Assume $2Bs_0\le\pi$. The round material disk is geodesically convex: it is a geodesic ball in an open hemisphere and the shorter spherical arc lies in it (equivalently, the gnomonic chart sends these arcs to straight chords). For any two distinct material points this arc has length $0<\ell\le2s_0$. Denote its physical unit tangent by $V(s)$. It is an intrinsic geodesic, so (2) gives $|V'|\le B$.

Let $d=X(q)-X(p)$ and let $c(s)$ denote this physical arc from $p$. Projection of $d$ on its midpoint tangent gives
$
 |d|\ge\int_0^\ell\cos(B|s-\ell/2|)\,ds=2\sin(B\ell/2)/B>0.
$
For *any* unit direction $n$ with $n\cdot V(0)\le0$, put $o=c(0)+n/B$ and $y=(|c-o|^2-B^{-2})/2$. By the bound on the very same arc and concavity of the square root,
$
 y''=1+(c-o)\cdot c''\ge1-\sqrt{1+2B^2 y}\ge-B^2y,\qquad
 y(0)=0,\quad y'(0)=-n\cdot V(0)/B\ge0 .
$
The variation-of-constants formula has initial-velocity term $y'(0)\sin(Bs)/B$ and integral kernel $\sin(B(s-t))/B$ on $0\le t\le s\le\ell\le\pi/B$. Both are nonnegative against $y''+B^2y\ge0$, so $y(\ell)\ge0$. Expanding this inequality gives $n\cdot d\le B|d|^2/2$ exactly. The first bound excludes coincident physical points, giving an embedding of the compact disk. If an ambient point has a closest point $X(p)$ at distance $a\in(0,1/B)$, its unit direction $n$ from $X(p)$ satisfies $n\cdot V(0)\le0$ for every such inward or tangent initial arc by first variation of squared distance. This includes a boundary foot and every one-sided outward conormal component; no two-sided tangent-space assumption is necessary there. For every other $q$,
$
 |X(q)-[X(p)+an]|^2-a^2
      \ge (1-aB)|d|^2>0 .
$
Every point at distance below $1/B$ therefore has a unique closest foot and the **compact disk as a subset** has reach at least $1/B$. The argument also applies on any other geodesically convex disk with such a curvature bound and intrinsic diameter at most $\pi/B$.

For instance, $k=1,\ s_0=1/5,\ h(u)=6/5+\cos(2u)/40$ meet the round-disk hypothesis and $h_*<5/4$, hence $B<2$, $2Bs_0<.8$, and each registered solution has reach $>1/2$. This exact example gives a thick whole positive cap and a nonconstant physical boundary mean. It does not prescribe the embedding of its complementary annulus.

## One scalar seam equality at all labels

Suppose an actual immersed annular collar reaches the true material boundary of this round disk, with its metric and its first jet matching the disk metric in common smooth material coordinates. Suppose its limiting intrinsic curvature is $k$, its shape on that circle is positive for a consistent common normal, and its boundary half-trace is the chosen smooth $h>\sqrt k$. At the specified $p_0$ the actual rim tangent must be principal if using a Hong branch. In the common frame $(T,U)$, set
$
 Z_A=\frac{A_{TT}-A_{UU}+2iA_{TU}}{2\sqrt{h^2-k}}.
$
For both incoming and disk shapes $|Z_A|=1$. Test (1) first, then compare the *full* circle-valued function $Z_{\rm collar}$ with $Z_{\rm disk}$ of each selected solution. One test per branch suffices. The common trace and determinant fix the size of the deviatoric part, so $Z_{\rm collar}=Z_{\rm disk}$ at every label is equivalent to all three shape entries matching. Equality only at $p_0$, equality only of winding, or equality only of $h$ does not imply this conclusion.

With equality align one position and oriented Darboux frame by a single Euclidean motion. The full boundary Darboux ODE has the same geodesic curvature and the same two shape entries applied to $T$; uniqueness aligns all labelled frame vectors and positions around the whole circle. The matching metric first jet and shape fix each Cartesian second jet by the Gauss formula. Hence the physical immersion glues $C^2$ across this seam. Conversely any extension by that branch must pass its full phase test. Geometric separation of opposite pieces, mixed reach pairs, the actual diameter and the isometric development of the rest of the marked sphere remain to be proved on the same body. The boundary maximum argument and within-cap tube can also be applied to an accepted solution obtained from the [scalar Dirichlet-to-Neumann construction](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md), whether or not its index is in Hong's prescribed branch set.

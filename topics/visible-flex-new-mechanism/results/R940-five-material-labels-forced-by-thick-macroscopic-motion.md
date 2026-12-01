# Five material labels forced by thick macroscopic motion

Let $X,Y$ be two $C^2$ embeddings of the same material sphere into Euclidean three-space. Write $D=\operatorname{diam}X(S^2)>0$, $h_0=X^*e$, $h_1=Y^*e$, and let $\tau_0,\tau_1$ be positive lower bounds on the reaches of the respective images. All suprema over material labels below use the same label at both ends. For $i=0,1$, assume $(1-\eta_i)g\le h_i\le(1+\eta_i)g$ for the same metric $g$, where $0\le\eta_i<1$. Put

$$
 k_-=\sqrt{(1-\eta_1)/(1+\eta_0)},\qquad
 k_+=\sqrt{(1+\eta_1)/(1-\eta_0)} .
$$

Write $d_{\rm rig}(X,Y)=\inf_{Q\in O(3),\,b}\|Y-QX-b\|_\infty$. The Euclidean vector norm is used pointwise.

## 1. Real chords in any prescribed direction

For a unit vector $v$ and $0<s<2\tau_0$, two labels satisfy $X(q)-X(p)=sv$. Indeed, the bounded component $\Omega$ of the complement contains an open ball of any prescribed radius $r<\tau_0$, internally tangent at a smooth boundary point. This follows by moving the center distance $r$ along the inward normal within the reach tube. Take $r>s/2$. The two balls in $\Omega$ and $\Omega+sv$ intersect. The extrema of $v\cdot x$ on their closures show that neither closure contains the other. Their boundary spheres must therefore intersect. To see the last assertion, disjoint spheres place the whole second sphere in one complementary component of the first. If it is inside, the unbounded exterior of the first connects to infinity away from the second, so the second bounded region lies in the first. Interchanging the roles gives the reverse possibility. If each boundary lies outside the other, the first interior is connected, avoids the second boundary, and has points in the second exterior arbitrarily close to its boundary. It lies entirely outside the second. This exhausts the cases by Jordan–Brouwer separation. A common point of the spheres gives the claimed labelled chord.

We use the following chord-to-length estimate. On a closed manifold of reach at least $\tau$, two points at chord distance $a<2\tau$ have intrinsic distance at most $2\tau\arcsin(a/(2\tau))$. This is Theorem 1 in Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019). [Original paper](https://doi.org/10.1007/s41468-019-00029-8).

## 2. An arbitrary affine fit must approach a rigid fit

Let $e=\|Y-AX-b\|_\infty$ for a real $3\times3$ matrix $A$ and a vector $b$. With $0<s<2\tau_0$ and $k_-s\le\pi\tau_1$, its extreme singular values satisfy

$$
 \frac{2\tau_1}{s}\sin\frac{k_-s}{2\tau_1}-\frac{2e}{s}
 \ \le\ \sigma_{\min}(A)\ \le\ \sigma_{\max}(A)
 \ \le\ k_+\frac{2\tau_0}{s}\arcsin\frac{s}{2\tau_0}+\frac{2e}{s}.
$$

Use §1 first in a right singular direction for $\sigma_{\min}$ and then in a right singular direction for $\sigma_{\max}$. For the first pair, the intrinsic distance $d_1(p,q)$ is at least $k_- d_0(p,q)\ge k_-s$. The estimate in §1 gives the lower bound $2\tau_1\sin(k_-s/(2\tau_1))$ on its image chord. If the chord is at least $2\tau_1$, the same lower bound already holds. For the second pair the image chord is at most $d_1(p,q)\le k_+d_0(p,q)\le 2k_+\tau_0\arcsin(s/(2\tau_0))$. The intrinsic comparisons follow by comparing all material path lengths and taking infima. The differences between each image chord vector and the affine chord vector have norm at most $2e$.

Let $R_0$ be the radius of the smallest enclosing ball of the first image. A singular-value decomposition supplies an orthogonal $Q$ with $\|A-Q\|_{\rm op}=\max(1-\sigma_{\min},\sigma_{\max}-1)$, including when $A$ is singular. Choose the new translation so that the affine maps agree at the center of the enclosing ball. Then

$$
 d_{\rm rig}(X,Y)\le e+R_0\max(1-\sigma_{\min},\sigma_{\max}-1).
$$

For completeness, the center belongs to the convex hull of its contact points since strict separation gives a center shift decreasing the maximal squared radius. Compactness gives a uniform gap outside a neighborhood of the contacts and the first variation gives a decrease inside. Carathéodory supplies at most four contact points $x_i$ with convex weights $\lambda_i$ and this center as barycenter. Thus $2R_0^2=\sum_{ij}\lambda_i\lambda_j |x_i-x_j|^2\le D^2(1-\sum_i\lambda_i^2)\le3D^2/4$. In particular $R_0/D\le\sqrt{3/8}<49/80$.

## 3. A quantitative necessary observable

Assume $\eta_i\le10^{-6}$ and both reaches are at least $D/10$. In §2 use $s=\tau_0=\tau_1=D/10$, taking these lower bounds even when the true reaches are larger. The two pure distortion terms are bounded by $1-2\sin(k_-/2)<1/20$ and $k_+\pi/3-1<1/20$. Indeed $0.99999<k_-\le1$, $k_+<1.000002$, $2\sin(k_-/2)\ge k_--k_-^3/24$, and $\pi<22/7$. If $e\le D/50$, we obtain

$$
 \frac{d_{\rm rig}(X,Y)}{D}
 \ \le\ \frac{1}{50}+\frac{49}{80}\frac{9}{20}
 =\frac{473}{1600}<\frac{3}{10}.
$$

The space of affine evaluations on $X(S^2)$ is finite dimensional, so the infimum of $e$ is attained. Consequently a pair attaining $d_{\rm rig}\ge0.3D$ has uniform error **strictly greater than $D/50$ against every affine map**. For a continuous family on a compact time interval, $d_{\rm rig}(X,Y_t)$ depends continuously on $t$, so the conclusion applies at a maximizing time. Here $D$ is the full initial diameter.

Fix any orthonormal axes in the target. For axis $u_j$, let $e_j$ be the scalar Chebyshev distance from $u_j\cdot Y$ to the four-dimensional space $\{a\cdot X+c\}$. Combining independently optimal rows gives $\inf_{A,b}e\le(\sum_j e_j^2)^{1/2}$. For one axis $u$ we have $e_u>D/(50\sqrt3)$. There exist at most five material labels $p_i$ and real weights $w_i$ such that

$$
 \sum_i |w_i|=1,\qquad \sum_i w_i=0,\qquad
 \sum_i w_i X(p_i)=0,\qquad
 u\cdot\sum_i w_iY(p_i)=e_u>\frac{D}{50\sqrt3}.
$$

Indeed, take an optimal scalar affine fit. On the compact extremal set write $\epsilon(p)$ for the sign of its residual, taking residual as target minus fit. The vectors $\epsilon(p)(1,X(p))$ have zero in their convex hull. Otherwise strict separation yields an affine perturbation reducing the residual uniformly near the extremal set, while a small coefficient preserves the strict gap on its compact complement. Carathéodory in $\mathbb R^4$ gives at most five vectors. Multiplying the resulting convex weights by the residual signs gives the identities. Since $e_u>0$, coincident labels have the same sign. This argument uses no rank assumption on the particular five labels.

## 4. Motion of both endpoints in a finite step

For any selected labels and real weights with $\sum_i w_i=0$, $\sum_i|w_i|\le1$, each of the following bounds holds for the changed, complete endpoint fields $X',Y'$:

$$
 d_{\rm rig}(X',Y')\ \ge\
 \left\|\sum_iw_iY'(p_i)\right\|
 -\left\|\sum_iw_iX'(p_i)\right\|
 \ \ge\ u\cdot\sum_iw_iY'(p_i)-\left\|\sum_iw_iX'(p_i)\right\|,
 \qquad |u|=1 .
$$

This follows by summing the labelled rigid residuals and applying the triangle inequality, for either sign of $\det Q$. If $X'$ changes, retain its complete norm. In a finite affine Cartesian step the last inequality yields a convex second-order cone lower-bound constraint by imposing an upper bound on that norm. A conservative polyhedral form bounds it by the maximum of the eight signed coordinate sums. Scalar Chebyshev fits on finite point sets can supply weights and a direction for a proposed step. The small necessary threshold in §3 does not certify $0.3D$. A finite labelled lower bound certifies the requested amplitude only after it exceeds $0.3$ times a valid upper bound for the full initial diameter. An unsuccessful search on finite labels gives no upper bound on the continuum Chebyshev error.

## 5. A stronger two-label conclusion using the joint endpoint geometry

For arbitrary continuous maps $X,Y$ on the same compact label set into $\mathbb R^3$, let $r$ be the affine dimension of $z(p)=(X(p),Y(p))$ in $\mathbb R^6$. If $r>0$, there is a set $S$ of at most $(r+1)(r+2)/2\le28$ material labels such that

$$
 d_{\rm rig}(X,Y)^2\ \le\ \frac{r^{3/2}}2
       \max_{p,q\in S}\left|\,|X(p)-X(q)|^2-|Y(p)-Y(q)|^2\,\right| .
$$

For $r=0$ both maps are constant. In particular, whenever the labelled displacement is at least $0.3D$, **some pair of labels has squared chord-length change at least $0.03D^2/\sqrt6$**. This assertion uses neither reach nor a metric bound. It concerns the alignment to the entire label set; the choice of $S$ depends on the joint endpoint images of that entire set. The earlier five-label conclusion gives the different observable of a signed non-affine displacement with exactly zero initial moment.

**Choice of $S$.** Choose Euclidean coordinates for the affine span of $z$. Among probability measures on its compact range, maximize the determinant of the moment matrix of $(1,z)$. The matrix lies in a compact convex hull of symmetric $(r+1)\times(r+1)$ matrices whose first entry is one. Some matrix is positive definite because the range affinely spans $\mathbb R^r$. Carathéodory supplies a maximizing matrix with at most $(r+1)(r+2)/2$ support points, hence that many original labels, with positive weights $w_i$. Write $M$ for this matrix, $\bar z=\sum w_i z_i$, and $C=\sum w_i(z_i-\bar z)(z_i-\bar z)^\top$. Moving a small mass towards any label and taking the one-sided derivative of $\log\det M$ gives $(1,z^\top)M^{-1}(1,z^\top)^\top\le r+1$. Passing to centered coordinates splits off the constant block and gives

$$
 (z-\bar z)^\top C^{-1}(z-\bar z)\le r
 \quad\hbox{for every label.}
$$

This is the determinant-optimal design argument of Kiefer and Wolfowitz. [Original paper](https://doi.org/10.4153/CJM-1960-030-4).

**Averaged squared displacement.** Form matrices $U,V$ with rows $\sqrt{w_i}(X_i-\bar X)^\top$ and $\sqrt{w_i}(Y_i-\bar Y)^\top$. The Procrustes minimum of the weighted squared error over $O(3)$ and translations is $\operatorname{tr}(UU^\top+VV^\top)-2\|U^\top V\|_*$. Put $A=(UU^\top)^{1/2}, B=(VV^\top)^{1/2}$. By polar decompositions the nonzero singular values of $AB$ equal those of $U^\top V$: the partial isometries on either side restrict to isometries on the support spaces of this product. In particular $\|U^\top V\|_*=\|AB\|_*\ge\operatorname{tr}(AB)$. The weighted minimum is therefore at most $\operatorname{tr}(A-B)^2$, meaning the trace of the square.

For completeness, let $E=A-B$. In an orthonormal eigenbasis of $E$ one has $(A+B)_{ii}\ge|E_{ii}|$ because $A,B$ are positive semidefinite. Hence
$$
 \|A^2-B^2\|_*\ge\operatorname{tr}\{\operatorname{sign}(E)(A^2-B^2)\}
 =\operatorname{tr}\{|E|(A+B)\}\ge\operatorname{tr}(E^2).
$$
The identity uses $A^2-B^2=AE+EB$ and cyclicity of trace. All estimates allow singular covariances and allow both orthogonal components.

For these labels put $\Delta_{ij}=|X_i-X_j|^2-|Y_i-Y_j|^2$, $W=\operatorname{diag}(\sqrt{w_i})$, $v_i=\sqrt{w_i}$, and $J=I-vv^\top$. Double centering gives $A^2-B^2=-JW\Delta WJ/2$. Its Frobenius norm is at most $\frac12(\sum_{ij}w_iw_j\Delta_{ij}^2)^{1/2}$, which is at most $\frac12\max|\Delta_{ij}|$. Its range is contained in the sum of the ranges of $U$ and $V$. This sum is the column space of the weighted, centered joint endpoint matrix and has dimension at most $r$. Thus its nuclear norm is bounded by $\sqrt r$ times its Frobenius norm.

**From $S$ to all labels.** Choose a rigid alignment attaining the weighted minimum, including the optimal translation. Its residual at any label has the form $L(z-\bar z)$ for a single linear map $L:\mathbb R^r\to\mathbb R^3$. The weighted mean squared residual equals $\|LC^{1/2}\|_F^2$, while the uniform squared residual is at most $r\|LC^{1/2}\|_F^2$ by the leverage inequality. This proves the stated bound. The more precise bound with $(\sum_{ij}w_iw_j\Delta_{ij}^2)^{1/2}$ in place of the maximum also follows. The known Euclidean isometric-approximation problem is treated in Alestalo, Trotsenko and Väisälä, *Isometric approximation* (2001). [Original paper](https://doi.org/10.1007/BF02773375).

**Use on actual poses.** For an arbitrary full affine-span set of finite design weights, the same argument gives $\frac12 L_*\sqrt r(\sum_{ij}w_iw_j\Delta_{ij}^2)^{1/2}$ as a squared upper bound wherever $(z-\bar z)^\top C^{-1}(z-\bar z)\le L_*$. A leverage maximum checked only on one sampled cloud gives an upper bound only there. For a candidate motion of both true endpoint positions, the differential of the signed squared chord change $|Y_i-Y_j|^2-|X_i-X_j|^2$ contains $2(Y_i-Y_j)\cdot(\delta Y_i-\delta Y_j)-2(X_i-X_j)\cdot(\delta X_i-\delta X_j)$. Along a Cartesian line the additional finite term is exactly $|\delta Y_i-\delta Y_j|^2-|\delta X_i-\delta X_j|^2$. These rows can monitor possible macroscopic motion on the actual embedding. Exceeding the small necessary pair threshold alone supplies neither a $0.3D$ alignment lower bound nor a conclusion about the unlabelled images.

## 6. Two affine contractions on the same labels

Let $M$ be any compact label set, let $X,Y:M\to\mathbb R^3$ be continuous, and set $D=\operatorname{diam}X(M)>0$. Write $\delta=d_{\rm rig}(X,Y)$ and define
$$
 e_f=\min_{\|A\|_{\rm op}\le1,\ c\in\mathbb R^3}\|Y-AX-c\|_\infty,\qquad
 e_b=\min_{\|B\|_{\rm op}\le1,\ d\in\mathbb R^3}\|X-BY-d\|_\infty .
$$
The translations in these independent fits may differ. The matrix balls are compact. Bounding the residual at one label also bounds the translation, so both minima exist. An orthogonal fit and its inverse show $\max(e_f,e_b)\le\delta$. In the other direction,
$$
 \boxed{\quad
 \delta\le e_f+\sqrt{\frac38}\,
 \sqrt{D^2-\big[D-2(e_f+e_b)\big]_+^2}.\quad}
$$
The same estimate with the two ends exchanged uses $\operatorname{diam}Y(M)$ and $e_b$ in the corresponding places. No surface regularity or thickness enters these inequalities.

To prove the displayed estimate, take minimizing affine maps. For any two labels let $u$ be their difference at $X$ and $v$ their difference at $Y$. Then $|v-Au|\le2e_f$, $|u-Bv|\le2e_b$ and $|Bv|\le|v|$. In particular $|Au|\ge[|u|-2(e_f+e_b)]_+$. Take an orthogonal polar factor $Q$ of $A$, extending it orthogonally across its kernel when needed. In singular coordinates $0\le\sigma_i(A)\le1$ and $(1-\sigma_i)^2\le1-\sigma_i^2$, hence
$$
 |(Q-A)u|^2\le |u|^2-|Au|^2
 \le |u|^2-\big[|u|-2(e_f+e_b)\big]_+^2 .
$$
The last expression is nondecreasing in $|u|$. This bounds the squared diameter of $(Q-A)X(M)$ by the expression under the square root. Any compact set of diameter $d_*$ in $\mathbb R^3$ has enclosing radius at most $\sqrt{3/8}\,d_*$. Indeed, the center of a smallest enclosing ball belongs to the convex hull of its contact points, by separation and translation of the center. Choose at most four such points with barycentric weights $\lambda_i$. Their common squared radius is $\frac12\sum_{i,j}\lambda_i\lambda_j|p_i-p_j|^2\le\frac12(1-\sum_i\lambda_i^2)d_*^2\le3d_*^2/8$. Incorporating the enclosing center into the rigid translation proves the estimate.

Thus both contraction errors vanish exactly when the labelled configurations agree up to $O(3)$ and translation. For $0\le\epsilon\le1/4$ and $e_f,e_b\le\epsilon D$, one has $\delta/D\le\epsilon+\sqrt{3\epsilon-6\epsilon^2}$. At $\epsilon=1/40$ this gives $(1+\sqrt{114})/40<3/10$. Consequently $\delta\ge .3D$ requires **at least one contraction error strictly greater than $D/40$**. A value just above this necessary threshold leaves the requested amplitude undecided. A small forward error alone can coexist with a large rigid discrepancy, for example when $Y=\lambda X$ with $0<\lambda<1$.

There is a finite form useful for spatial optimization. For vector loads $u_i$ at any finite set of labels impose $\sum_i u_i=0$ and $\sum_i|u_i|\le1$. Write $X_i=X(p_i)$, $Y_i=Y(p_i)$ and use the nuclear norm $\|\cdot\|_*$. Every such load gives the lower bound
$$
 e_f\ \ge\ \sum_i u_i\cdot Y_i-\left\|\sum_i u_iX_i^{\mathsf T}\right\|_* .
$$
The translation cancels and the support of the operator-norm unit ball at the indicated matrix is its nuclear norm, by singular value decomposition. This single support includes both orthogonal components. The same formula with $X,Y$ exchanged estimates $e_b$.

If $e_f>0$, equality can be attained by at most thirteen labels. To see this, take a minimizing $(A,c)$. At its active labels put $n(p)=(Y(p)-AX(p)-c)/e_f$. The convex subdifferential of the maximum residual is the convex hull of $(-n(p)X(p)^{\mathsf T},-n(p))$ over the active set. Indeed the directional derivative is the maximum of the active directional derivatives, by compactness and the ordinary derivative of the norm at nonzero residuals. The displayed compact convex hull has that support function. Optimality under the closed matrix-ball constraint gives a convex combination of these vectors whose negative is a normal to the constraint; the objective is continuous on the entire finite-dimensional parameter space. The translation component of the normal is zero. Carathéodory's theorem in the twelve matrix and translation coordinates gives at most thirteen active labels and nonnegative weights $\lambda_i$ summing to one. With $u_i=\lambda_i n(p_i)$, the matrix $C=\sum_i u_i X_i^{\mathsf T}$ lies in the normal cone of the matrix ball at $A$. Thus $\langle C,A\rangle=\|C\|_*$, and the weighted residual identity gives equality. The zero load suffices for $e_f=0$. This also proves the reverse-direction finite characterization.

For a spatial control with both endpoints affine, a fixed load gives a **concave** lower bound for the rigid discrepancy: the endpoint-dependent nuclear norm must change with the current positions. A prescribed lower level is a convex constraint. Equivalently require the linear inequality for every orthogonal matrix in the support; its most violated matrix is obtained by a $3$-by-$3$ singular value decomposition. A positive-semidefinite formulation uses symmetric matrices $P,Q$ with
$$
 \begin{pmatrix}P&C\\ C^{\mathsf T}&Q\end{pmatrix}\succeq0,\qquad
 \tfrac12(\operatorname{tr}P+\operatorname{tr}Q)\le\sum_i u_i\cdot Y_i-\text{required lower level}.
$$
For completeness, an SVD $C=U\Sigma V^{\mathsf T}$ achieves the minimum trace with $P=U\Sigma U^{\mathsf T}$, $Q=V\Sigma V^{\mathsf T}$. Positivity tested on each pair of matching singular vectors with opposite sign gives the converse after summation. Choosing either direction independently is legitimate. Two positive levels at different times cannot be added. Finite labelled evaluations supply valid lower bounds for the complete labelled supremum. A small fitted residual supplies an upper bound only on the set actually covered, and conversion of a material lower bound to a lower bound divided by $D$ still requires an upper bound for the complete initial diameter.

## 7. Reachable reverse load after a shared Cartesian displacement

Consider fixed initial labels $X\in\mathbb R^{m\times 3}$ and a proposed terminal position $Y\in\mathbb R^{m\times 3}$. The same scalar material fields give every Cartesian component of a further displacement. Write $Y'=Y+Kq$, where $K\in\mathbb R^{m\times n}$ is their terminal value matrix and $q\in\mathbb R^{n\times3}$ contains their true spatial coefficients. Let $w\in\mathbb R^{m\times3}$ be any balanced load from Section 6. All calculations below use one time and one set of physical labels. Choose positive coefficient scales $m_i$, put $M=\operatorname{diag}(m_i)$ and $A=w^{\mathsf T}KM^{-1}$. Let $P$ be the orthogonal projection in $\mathbb R^3$ onto $\operatorname{im}A$. The projection is defined also for ranks zero, one and two.

For the reverse material support and an arbitrary starting step $q_0$, put $C=w^{\mathsf T}(Y+Kq_0)$ and $b=\langle w,X\rangle_F$. The maximum possible value of this support over *all* coefficient changes is exactly
$$
  b-\|(I-P)C\|_* .
$$
Indeed, the mutable part of the covariance is precisely $AZ$ for $Z=M(q-q_0)$, and $(I-P)(C+AZ)=(I-P)C$. Multiplication by an orthogonal projection contracts the nuclear norm. Choosing $Z=-A^\dagger PC$ realizes equality. This assertion concerns all coefficients in the given linear field. A trust bound, another load, curvature, three Gram entries or a contact constraint can reduce the achievable support.

If the present value $b-\|C\|_*$ is below a requested level which is at most this maximum, take the smallest $\lambda\in[0,1]$ such that
$$
 b-\|(I-P)C+(1-\lambda)PC\|_*
$$
reaches the level. This expression is continuous and nondecreasing in $\lambda$. The square of the singular-value matrix on the right is determined by $C^{\mathsf T}(I-P)C+(1-\lambda)^2 C^{\mathsf T}PC$, a decreasing positive-semidefinite matrix. Taking the trace of its positive square root gives the claim. The correction $-\lambda M^{-1}A^\dagger PC$ has the least $M$-weighted Frobenius norm among all corrections with that **chosen covariance change**, by orthogonal projection in coefficient space. No claim about the least correction among *all* covariances on the same nuclear-norm level is needed.

For the forward orientation the support at $q_0$ is $s=\langle w,Y+Kq_0\rangle_F-\|w^{\mathsf T}X\|_*$. Its derivative in the weighted coordinates is the constant matrix $A^{\mathsf T}$. If the required level is $b_f>s$ and $A\ne0$, the least weighted change is $M^{-1}A^{\mathsf T}(b_f-s)/\|A\|_F^2$. When $A=0$ the support is constant. Each construction uses a single load controlling both components of the full orthogonal group. If $X$ also moves the reverse support has a varying first term and the forward one has a varying covariance, as in Section 6. In a numerical rank truncation the displayed maximum is a maximum over the retained image, while the proposed support must be read back on the true updated endpoint. It supplies a finite-label lower bound in length units. A whole-diameter upper bound is needed to certify the requested ratio.

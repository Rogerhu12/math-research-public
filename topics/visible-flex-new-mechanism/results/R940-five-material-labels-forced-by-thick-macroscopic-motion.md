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

For completeness, the center belongs to the convex hull of its contact points since strict separation gives a center shift decreasing the maximal squared radius. Compactness gives a uniform decrease outside a neighborhood of the contacts and the first variation gives the decrease inside. Carathéodory supplies at most four contact points $x_i$ with convex weights $\lambda_i$ and this center as barycenter. Thus $2R_0^2=\sum_{ij}\lambda_i\lambda_j |x_i-x_j|^2\le D^2(1-\sum_i\lambda_i^2)\le3D^2/4$. In particular $R_0/D\le\sqrt{3/8}<49/80$.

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

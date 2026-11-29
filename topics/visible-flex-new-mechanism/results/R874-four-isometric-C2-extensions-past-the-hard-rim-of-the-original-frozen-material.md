# R874. An exact four-parameter C² extension across the entire hard Enneper rim for the original frozen material

## 1. The two actual sides and a characteristic rectangle inside the hard disk

Keep the R858 §6 continuous metric, including the ten originally frozen binary-lift design coefficients. Use the true conformal radius $r=T\exp x$, where $T=3/4$ and $x=\int_0^t m/D$. In material Cartesian coordinates $(p,y)=(r\cos\phi,r\sin\phi)$ the tensor on the moving side is
$$
 g=e^{2\omega(r)}(dp^2+dy^2),\qquad \omega=\log(D/r).
$$
On $r\le T$ it is the Enneper tensor, $\omega_E=\log(1+r^2)$. The shared values of $D,D_\ell,D_{\ell\ell}$ give matching two-jets of $\omega$: $dr/d\ell=r/D$ and $\omega_r=(D_\ell-1)/r$. Each side of the moving material is smooth up to this first rim. Here and below we only extend into the first actual central segment. Put
$$
 k=\sqrt{-K e^{4\omega}}=\sqrt{e^{2\omega}(\omega_{pp}+\omega_{yy})}.
$$
At the rim $k=2$. It is positive in a fixed outer neighborhood, continuous and locally Lipschitz through the rim, with bounded smooth one-sided derivatives there. The outer first radial derivative of $k$ may have a finite jump from the inner value zero. The R866 §6 computation and R867 make this distinction necessary for the actual frozen input.

The same proof works for every strictly positive rotational metric with the same inner two-jet and smooth one-sided data on a negative-curvature outer neighborhood. Constants and extension lengths depend on its actual one-sided coefficients. In particular it works for the new R870 material after starting from the hard Enneper disk. The result will realize the original three metric entries exactly on $r\le T+d/2$ for all sufficiently small $d>0$, with a single frozen metric for an entire family of actual immersions.

Use two characteristic labels $\xi,\eta$ with base map
$$
 \Phi_E(\xi,\eta)=((\xi-\eta)/2,(\xi+\eta)/2),\qquad
 \Lambda_d=\{\xi^2+\eta^2\le 2(T+d)^2\}.
$$
Every rectangle between $(0,0)$ and a point of $\Lambda_0$ is contained in $\Lambda_0$, in any of the four quadrants. The fixed interface in the labels is the circle $\partial\Lambda_0$. It intersects a horizontal or vertical line in at most two points; at the four tangencies the length of the intersection of a nearby segment with the outer thin region can be proportional to $\sqrt d$.

## 2. An exact two-directional system for a variable negative curvature

Write $L=b_{yy}$, $M=b_{py}$ and $N=b_{pp}=(M^2-k^2)/L$. Take
$$
 P=(M-k)/L,\quad Q=(M+k)/L,\quad L=2k/(Q-P),\quad M=L(P+Q)/2,\quad N=LPQ .
$$
The inner values are $P=1,Q=-1$. In physical variables the two Codazzi expressions are $L_p-M_y=\omega_p(L+N)$, $M_p-N_y=-\omega_y(L+N)$. For a smooth field, substitution gives $P_p-QP_y=f_P$ and $Q_p-PQ_y=f_Q$, where
$$
 f_P=-(P\omega_p+\omega_y)(1+PQ)-(k_p-Pk_y)/L,\qquad
 f_Q=-(Q\omega_p+\omega_y)(1+PQ)+(k_p-Qk_y)/L.
$$
In particular
$$
 c_*=(f_Q-f_P)/(P-Q)
   =\omega_p(1+PQ)-k_p/k+(P+Q)k_y/(2k).                               \tag{1}
$$
We construct the solution directly in labels. With $X=p_\xi$, $Y=-p_\eta$ prescribe
$$
\begin{aligned}
 P_\xi&=X f_P, & Q_\eta&=-Y f_Q,\\
 Y_\xi&=XY c_*,& X_\eta&=-XY c_*,\\
 p_\xi&=X, & y_\xi&=-QX .                                                \tag{2}
\end{aligned}
$$
At $\eta=0$ prescribe $Q=-1+q_a(\xi)$, $X=1/2$. At $\xi=0$ prescribe $P=1+p_a(\eta)$, $Y=1/2$, $p=-\eta/2$, and $y=\frac12\int_0^\eta(1+p_a(s))ds$. Each free function is smooth, supported on the two outer portions of its axis with $|\xi|>\sqrt2 T$ or $|\eta|>\sqrt2 T$. They may be identically zero. Write $\varepsilon$ for their maximum absolute value.

For signed integrals from zero, use the horizontal initial values for the $\eta$ equations, the vertical initial values for the $\xi$ equations. Thus, for example,
$$
\begin{aligned}
 P&=1+p_a(\eta)+\int_0^\xi (X f_P)(s,\eta)\,ds,\\
 Q&=-1+q_a(\xi)-\int_0^\eta (Y f_Q)(\xi,s)\,ds,\\
 y&=\tfrac12\int_0^\eta(1+p_a(s))ds-\int_0^\xi (QX)(s,\eta)\,ds .
\end{aligned}                                                            \tag{3}
$$
The equations for $X,Y,p$ are integrated in exactly the indicated directions of (2). These formulas work simultaneously across both signs of each axis. They require no derivative of the unknown fields in the integration sources.

## 3. The jump lies on a known curve, and the resulting map selects the true side

On the inner *label* disk insert $\omega_E,k=2$ in (1)–(3). On its exterior use a fixed smooth extension of the **outer** coefficients to a small two-sided neighborhood of the physical rim, provisionally evaluated at $(p,y)$. The true one-sided central formulas admit such an extension with $k$ bounded below. Only values at the correct physical side will enter the resulting immersion. This temporary extension lets the contraction be taken on continuous trial maps without assigning a discontinuous branch according to a trial value of $r$.

Here are quantitative smallness conditions. Use the norm which is the maximum of the six component suprema for $Z=(P,Q,X,Y,p,y)$. Choose a radius $b>0$ for a ball around the base
$$
 Z_E=(1,-1,1/2,1/2,\Phi_E).
$$
Take $b<1/16$ and the coordinate part of the ball small enough that every exterior-label trial position stays within the two-sided coefficient neighborhood for $d$ small. On this compact set choose $C_0$ bounding each difference of the six integration sources from the corresponding base source, and $C_1$ bounding each source's Lipschitz constant in this maximum norm, separately on the indicated side. These bounds use outer smooth extensions only up to two derivatives of $k$ and of $\omega$, and a positive lower bound for $k$. For instance each Lipschitz constant can be the supremum of the sum of six absolute partial derivatives of that displayed source. These constants can be held fixed as $d$ decreases by using a fixed slightly larger compact set. Set
$$
 \lambda_d=\sqrt{2((T+d)^2-T^2)} .
$$
On each directed horizontal or vertical segment in (3), the length lying outside the inner disk is at most $\lambda_d$. Indeed for a line at fixed other coordinate $v$, with $v^2\le2T^2$, the greatest difference between the two positive square roots of $2(T+d)^2-v^2$ and $2T^2-v^2$ occurs at $v^2=2T^2$. For $v^2>2T^2$ even the entire directed segment has length at most $\lambda_d$.

Restrict the ball to fields exactly $Z_E$ on $\Lambda_0$. The rectangle property makes all six integral equations preserve that condition. Their right sides map continuous fields to continuous fields: on neighboring lines the integrands converge away from finitely many intersections with the fixed jump circle and are uniformly bounded. Dominated convergence also covers an exactly tangent line. The initial $y$ difference is at most $\frac12\lambda_d\varepsilon$. Consequently the map preserves the ball and is a strict contraction when
$$
 \max(1,\lambda_d/2)\varepsilon+C_0\lambda_d<b,\qquad C_1\lambda_d<1 .     \tag{4}
$$
The second inequality follows from the fact that the difference of two trial fields is exactly zero on the inner disk. The first supplies the resulting uniform deviation $O(\varepsilon+\sqrt d)$, with constants independent of the free derivatives of $p_a,q_a$. Banach's theorem constructs continuous $P,Q,X,Y,p,y$. In their integrated directions they have bounded weak derivatives as in (2).

The unused coordinate derivatives follow from the same equations. For $p$ differentiate the horizontal integral in $\eta$ to obtain $p_\eta=-Y$. For $y$ the lower endpoint contributes $P(0,\eta)Y(0,\eta)$ and
$$
 -\partial_\eta(QX)=XY(f_Q+Qc_*)=XY(f_P+Pc_*)=\partial_\xi(PY).
$$
All derivatives in this calculation occur in the integrated direction of their factors and are bounded. Fubini on each rectangle gives the identities in distributions. The resulting right sides are continuous, so $y_\eta=PY$ and $p_\eta=-Y$ hold classically. In particular
$$
 D\Phi=\begin{pmatrix}X&-Y\\-QX&PY\end{pmatrix},\qquad
 \det D\Phi=(P-Q)XY>0 .                                                   \tag{5}
$$
Its difference from the constant base matrix in operator norm is $O(\varepsilon+\sqrt d)$. More explicitly if the six-component deviation is $\beta<1/16$, each of the two bottom entries differs by at most $(3/2+\beta)\beta$, while the two top differences are at most $\beta$. The Frobenius bound is therefore less than $3\beta$. Conditions (4) can ensure $3\beta<1/(2\sqrt2)$. Integration on straight segments in the convex outer label disk proves global injectivity, using the base smallest singular value $1/\sqrt2$. Its orientation and its identity with $\Phi_E$ on the whole inner disk imply that exterior labels land strictly outside the *physical* hard circle. This verifies the coefficient branch used in (1)–(3), independent of the smooth extension on its unused side.

Along each outer label radius, start at the point on $\partial\Lambda_0$, where positions agree exactly. At the outer edge the position error from the base is less than $3\beta\sqrt2 d<d/2$. Every outer image boundary point therefore has radius $>T+d/2$. The injective map sends the disk onto the enclosed Jordan domain and sends its center to the origin. Its image contains the full physical disk $r\le T+d/2$. Both true coordinate derivatives extend continuously across the shared rim, though second angular derivatives of the characteristic coordinates are not required.

## 4. Weak compatibility gives a C¹ frame and a C² position

For a positively oriented orthonormalized tangent frame $(e_p,e_y,n)$ write
$$
 \Omega(h,b,c)=\begin{pmatrix}0&-h&-b\\ h&0&-c\\b&c&0\end{pmatrix},
 \qquad \nu=k e^{-\omega}.
$$
The two matrices on the label disk are the actual pulled-back connection coefficients
$$
\begin{aligned}
 \Omega_\xi&=\Omega(-X(\omega_y+Q\omega_p),-\nu QX,-\nu X),\\
 \Omega_\eta&=\Omega(Y(\omega_y+P\omega_p),-\nu PY,-\nu Y).
\end{aligned}                                                             \tag{6}
$$
For example $N-QM=-kQ$ and $M-QL=-k$. Both matrices are continuous across the material seam because $k,\omega,\nabla\omega$ and the six actual fields are continuous. Each entry of $\Omega_\xi$ is Lipschitz in $\eta$ and each entry of $\Omega_\eta$ is Lipschitz in $\xi$: the only field derivatives involved are the four integrated derivatives in (2), with the $C^1$ coordinate map and Lipschitz $k$. Transverse differentiation across the jump adds no boundary measure.

For specificity, the tangent rotation form is $-\omega_y dp+\omega_pdy$, with exterior derivative $(\Delta\omega)\,dp\wedge dy$. The normal pairing cancels this term because $\nu^2=e^{-2\omega}k^2=\Delta\omega$. For the two normal components one may substitute (2) directly in
$$
 \partial_\eta\Omega_\xi-\partial_\xi\Omega_\eta+
 [\Omega_\eta,\Omega_\xi]=0 .                                              \tag{7}
$$
In the component corresponding to the second normal coefficient, the derivative difference is
$-\nu_\eta X+\nu_\xi Y+2\nu XYc_*$.
After division by $\nu XY$, the two chain derivatives contribute
$2(k_p/k-\omega_p)-(P+Q)(k_y/k-\omega_y)$; the commutator contributes $-(P+Q)\omega_y-2\omega_pPQ$. Their sum is zero by (1). In the component corresponding to the first normal coefficient the same substitution yields, after division by $\nu XY$,
$$
 (P+Q)(k_p/k-\omega_p)-2PQ(k_y/k-\omega_y)
 +(P+Q)c_*+f_Q+f_P+2\omega_y+(P+Q)\omega_p.
$$
It vanishes on inserting (1) and the two $f$ formulas. These equalities hold off the fixed label circle almost everywhere, and the bounded directional derivatives give (7) on the full disk in distributions.

Solve $E_\eta=E\Omega_\eta$ along $\xi=0$ with the actual Enneper frame at the origin, then $E_\xi=E\Omega_\xi$ on every horizontal section. The skew matrices preserve orthogonality and orientation. The horizontal integral equation is Lipschitz in the transverse variable because the initial frame is $C^1$ and $\Omega_\xi$ is transversely Lipschitz; this can be checked on compact label rectangles. By (7) the defect $E_\eta-E\Omega_\eta$ solves the homogeneous horizontal linear equation with zero vertical-axis data. It vanishes almost everywhere, and its asserted derivative equals the continuous $E\Omega_\eta$. Thus $E$ is $C^1$ in both variables and, by (5), in the physical material coordinates.

The continuous physical vector-valued one-form $e^\omega(e_p\,dp+e_y\,dy)$ is now $C^1$. Its mixed derivatives agree by the actual torsion-free connection and the symmetry of $(N,M,L)$. Integrating from the fixed origin produces a single $C^2$ world map $F$, with the true inner position and frame. It is exactly $F_E$ throughout the hard disk and realizes $g$ on the whole larger physical disk. Higher derivatives of $F$ were never assumed across its rim or at the four characteristic marks. In particular R867 and R866 §6 imply that for the original frozen metric the two ordinary angular derivatives $H_\phi,q_\phi$ cannot both have the required continuous traces at any of those marks. The square-root change of integration lengths in §3 permits this regularity loss. No pointwise asymptotic coefficient of that loss is needed for existence.

Embeddedness also holds for sufficiently small parameters. On the outer region $k=2+O(d)$ and $\omega,\nabla\omega$ approach their inner Enneper continuations. Consequently $N-2,M,L+2=O(\varepsilon+\sqrt d)$ uniformly. The physical frame equations have uniformly bounded coefficients and share the inner frame. Radial integration gives uniform $C^1$ closeness of the world map to $F_E$ as $d,\varepsilon$ decrease. The cubic horizontal projection of $F_E$ on $r\le T+d/2<1$ has global chord lower bound $1-(T+d/2)^2$ times the material Euclidean distance. This bound persists after a sufficiently small $C^1$ change on the convex disk. Hence the constructed world map is an embedded disk. A closed-shell reach assertion requires the complementary surface and its mixed pairs.

## 5. Four independent changes at the same four physical material labels

Choose $d$ meeting (4) with slack and small enough for the preceding graph bound. Write $s_*=\sqrt2(T+d/4)$. Near each of $\pm s_*$ on each characteristic axis choose a disjoint smooth scalar pulse equal to one at its mark, supported in $|s|>\sqrt2T$, whose integral from the origin up to its mark is zero. For example use the derivative of $(s-s_*) b((s-s_*)/h_0)$ with $b$ the smooth unit bump of R871 and support width $h_0$ less than half the distance to the inner endpoint and the outer edge; translate at the negative mark as well. The primitive vanishes at both ends and at its mark. Multiply the four pulses by independent sufficiently small real amplitudes. These derivatives need not obey a fixed angular-strip bound.

On $\eta=0$, $p_\xi=1/2$ and $y_\xi=-Q(\xi,0)/2$. The zero primitive therefore fixes the *physical* material point $p=y=\xi/2$ at either marked value for all four amplitudes. There $Q=(M+k)/L$ has the prescribed independently varying value. On $\xi=0$, $p=-\eta/2$ and $y_\eta=P(0,\eta)/2$. The same calculation fixes $p=-\eta/2,\ y=\eta/2$ at each of the other two marks, while the value of $P=(M-k)/L$ varies independently there. All four points lie at radius exactly $T+d/4$, inside the fully covered physical disk. The continuous second forms in one and the same Cartesian material chart distinguish the resulting immersions. The entire hard disk stays fixed, so its marked ambient pose cannot absorb any of these four changes. Condition (4) and its contraction constant can be uniform on a small closed amplitude box. The fixed points depend continuously in the supremum norm on the amplitudes, as do the physical frames and their second forms after the uniformly invertible coordinate change. This yields continuity in the $C^2$ topology on the common physical disk.

This construction reaches into the actual R858 shoulder material, whose curvature derivative fails the regular angular compatibility test. It supplies real full-circle position, first derivatives and second derivatives at the cut $r=T+d/2$, using the one integrated frame and $F_{ij}=\Gamma_{ij}^kF_k+b_{ij}n$. The proof uses negativity on a bounded initial collar. Passing through $k=0$ to the positive-curvature portion and matching the full rigid outer cap remain separate equations. No diameter fraction, closed-shell normal tube or complete macroscopic flex follows from this partial disk extension.

## 6. An explicit width for the ten R858 coefficients

The contraction need not absorb a large derivative constant into the thickness. In §3 use the equivalent norm $\sup_{\Lambda_d}e^{-\gamma(|\xi|+|\eta|)}|Z|$. Every directed Volterra integral has norm at most $1/\gamma$ in this norm; the zero axis data of a difference introduce no term. A global Lipschitz constant $C_1$ for the branch sources on the invariant ball now requires only $\gamma>2C_1$. Its supremum-norm invariance still uses the first inequality of (4).

The following conservative numbers give a width before any numerical evaluation. Use $0\le t\le10^{-4}$, the exact underlying reference speed $h=m_{\rm ref}$, and its arclength $l=\int h$. The actual speed is $m=h e^{a}$ and the actual radius $D=U(l)e^b$ for the reference quintic $U$ and the two log-designs $a,b$. The absolute sums of their five frozen native coefficients are below $5.5$ and $.12$ respectively (original first-five sum uses $1.203768298997576,\ 2.0408983531991884,\ 1.4172171893432302,\ .5672628274196324,\ .1128628565397988$; the remainder is in R866 §6). Write $a=t^3A$, $b=t^3B$. For $0\le j\le3$,
$$
 |A^{(j)}|\le125\,64^j,\qquad |B^{(j)}|\le2.4\,64^j .
$$
Indeed remove $t^3$ from the common window $64Q(.30)t^3(1-t)^3(1-S(t/Q(.82)))$. The two remaining factors have derivatives bounded by $3^j$ and $6^j$ here, the latter by the explicit $S(z)=10z^3-15z^4+6z^5$. Each shifted Chebyshev polynomial through degree four has derivative bounded by $32^j$ on this real interval, directly from its quartic expression. Leibniz's formula gives the claim.

The six barycentric controls of $h$ before its volume bump lie in $(0,2)$ by the endpoint formulas of R858. Its bump amplitude is at most $260$. The first two Bernstein differences give $|h_t|<13,\ |h_{tt}|<130$ on the indicated interval: the polynomial parts are bounded by $5(2)/.819$ and $20(4)/.819^2$; the bump $(z(1-z))^3$ contributes less than $.001$ and $1$ there. Since $h(0)=Q(.60)(1+T^2)$, we have $.936<h<.94$. With subscripts $l$ denoting $h^{-1}\partial_t$, the preceding elementary bounds give
$$
 |a|<1.3\,10^{-10},\quad |a_l|<4.1\,10^{-6},\quad |a_{ll}|<.09,\quad
 |b|<2.5\,10^{-12},\quad |b_l|<8\,10^{-8},\quad |b_{ll}|<.0018,\quad
 |b_{lll}|<19 .
$$
In the last estimate the three terms are $b_{ttt}/h^3$, $-3h_t b_{tt}/h^4$ and $(3h_t^2/h^5-h_{tt}/h^4)b_t$. The radius quintic has controls in $(0,2.5)$; a third difference has absolute value at most $10$, hence $|U'''|\le60(10)/1.519^3<180$. Its initial $U,U',U''$ are the exact Enneper values in R866. Over $0\le l<.94\,10^{-4}$ this gives $1.17<U<1.18$, $1.70<U'<1.73$ and $.76<U''<.81$. In true arclength $\ell$,
$$
\begin{aligned}
 D_\ell &=e^{b-a}(U'+U b_l),\\
 D_{\ell\ell}&=e^{b-2a}J,\qquad
 J=U''+(2b_l-a_l)U'+(b_{ll}+b_l^2-a_l b_l)U,\\
 D_{\ell\ell\ell}&=e^{b-3a}(J_l+(b_l-2a_l)J).
\end{aligned}
$$
Substitution of the displayed bounds gives $D<1.181$, $1.69<D_\ell<1.74$, $.75<D_{\ell\ell}<.84$ and $|D_{\ell\ell\ell}|<205$. For example the leading two contributions in $|J_l|$ are $180$ from $U'''$ and $1.18(19)$ from $U b_{lll}$; all remaining terms together are less than one. The derivative $r_t=rm/D>.59$, so this interval contains all conformal radii from $T$ to $T+10^{-5}$.

Here the size of the characteristic sources follows from real scalar derivatives,
$$
 k^2=D^3D_{\ell\ell}/r^4,\qquad
 r\,\omega_r=D_\ell-1,\qquad
 r\,(\log k)_r=\tfrac32D_\ell-2+\tfrac12D D_{\ell\ell\ell}/D_{\ell\ell}.
$$
In particular $|\nabla\omega|<1.1$, $|\nabla\log k|<225$ throughout that physical radial interval. For evaluating a provisional exterior-label trial in the contraction, clamp its radius into $[T,T+10^{-5}]$ in these two scalar gradient magnitudes and use the trial's unit radial direction. The trial radii are bounded away from zero. This extension is Lipschitz, which suffices in (3). Replace $(k_p-Zk_y)/L$ in each source by $(Q-P)((\log k)_p-Z(\log k)_y)/2$. This avoids extending incompatible $k,k_p$ separately. The equations on the final image always evaluate the true gradients.

Take $b_{\rm ball}=.03$, $d=2^{-30}$ and $\varepsilon\le1/200$. On the ball $|1+PQ|\le.061$, $|Q-P|\le2.06$, $|P|,|Q|\le1.03$, $|X|,|Y|\le.53$. Thus both $|f|$ are bounded by $.061(2.03)(1.1)+1.03(2.03)(225)<471$, while $|c_*|<233$. The six source differences from the base have absolute values less than $260$. Since $\lambda_d<.000054$, the first bound in (4) is below $.0191$. The weighted norm absorbs the finite Lipschitz constant of the extended sources; their finiteness follows from the original smooth one-sided polynomials and the proved strict denominators. Equation (5) puts the actual outer edge within $3(.0191)\sqrt2 d$ of the base edge, so every exterior evaluation lies below $T+10^{-5}$. This proves coverage of the physical disk to $T+2^{-31}$ for the *actual* ten frozen numbers. The four pulse amplitudes must be scaled to keep their actual suprema within $1/200$. At this concrete width we also retain embeddedness. The scalar bounds give $k<2.2$, $|L|,|N|<2.6$, $|M|<.09$, $e^\omega<1.58$ and $e^{-\omega}<1$ there. Along a physical radial unit segment the orthogonal-frame connection has operator norm less than $10$ for each of the two frames. Their common initial value at $T$ gives a frame difference at most $20d$ on the covered disk. The two conformal factors, equal at $T$ and each having radial derivative of absolute value less than $2$, differ by at most $4d$. These bounds leave the horizontal derivative perturbation in operator norm less than $60d$, below the original chord margin $1-(T+d/2)^2$. This is a rigorous conservative lower bound on the extension radius. It gives no upper bound on continuation.

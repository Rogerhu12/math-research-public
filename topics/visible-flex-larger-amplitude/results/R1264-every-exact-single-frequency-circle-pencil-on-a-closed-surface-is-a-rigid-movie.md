# R1264. Every exact single-frequency circle pencil on a closed surface is a rigid movie

**Proved.** Let $M$ be a connected compact surface without boundary, and let $X,Y,Z:M\to\mathbb R^3$ be $C^2$ maps. Suppose that
$$
 F_t=X+Y\cos t+Z\sin t                                             \tag{1}
$$
has one and the same positive definite induced metric for all $t$ in a real interval with nonempty interior. The center map $X$ is allowed to have rank less than two. Then the entire family is a Euclidean rigid motion of $F_0$, with the same material labels. More precisely, either $Y,Z$ are constant and the family consists of translations, or there is one fixed unit vector $n$ such that
$$
 F_t=R_n(t)F_0+a(t),                                               \tag{2}
$$
where $R_n(t)$ is rotation through angle $t$ about the axis direction $n$, and $a(t)$ is a vector depending on $t$.

In particular, both quotient displacements of this family vanish: $\delta_{\rm mat}=\delta_E=0$. If the center map $X$ itself is an immersion, the translation case is the only possibility. This latter fact is already a pointwise linear algebra statement.

The conclusion concerns exactly the full single-frequency Cartesian representation (1). It does not exclude higher time harmonics, a genuinely nonlinear dependence of the world field on time, or the two isolated isometric embeddings $X+Y$ and $X-Y$. It also does not exclude a minimal associate family on an open surface. The compactness and immersion hypotheses in the theorem are used explicitly below.

## 1. The five temporal coefficients and the common positive metric

For maps $A,B$ write
$$
 (dA\mathbin{\odot}dB)(v,w)
 =\frac12\big(\langle dA(v),dB(w)\rangle+
                   \langle dA(w),dB(v)\rangle\big),
 \qquad dA^2=dA\mathbin{\odot}dA .
$$
Expansion of the induced metric gives
$$
\begin{aligned}
 dF_t^2={}&dX^2+\frac12(dY^2+dZ^2)
       +2\cos t\,dX\mathbin{\odot}dY
       +2\sin t\,dX\mathbin{\odot}dZ\\
 &+\frac12\cos(2t)(dY^2-dZ^2)
       +\sin(2t)\,dY\mathbin{\odot}dZ .
\end{aligned}                                                     \tag{3}
$$
A trigonometric polynomial that is constant on an interval has all its nonconstant coefficients zero. Thus the exact hypotheses are
$$
 \begin{gathered}
 dX\mathbin{\odot}dY=dX\mathbin{\odot}dZ=0,\\
 dY^2=dZ^2=:Q,\qquad dY\mathbin{\odot}dZ=0,\qquad
 g=dX^2+Q>0. 
 \end{gathered}                                                    \tag{4}
$$
These identities also show that (1) is an immersion with metric $g$ for every real $t$, even if the original hypothesis specified a shorter phase interval.

The tensor $Q$ is positive semidefinite, and its rank is the rank of $dY$. It has the same rank as $dZ$. No positive definiteness of $Q$ will be assumed globally.

## 2. The pointwise null-line lemma

Put $W=Y+iZ$ and extend the Euclidean dot product complex bilinearly, without conjugation. The last two quadratic identities in (4) say precisely
$$
                    dW\cdot dW=0.                               \tag{5}
$$
The complex span of the image of $dW$ has dimension at most one. Here is a direct verification that includes the relevant real structure. A nonzero null vector has the form $w=u+iv$, where $u,v$ are real, perpendicular, and have the same nonzero length. After a real orthogonal change of frame and multiplication by a nonzero real number, it is $(1,i,0)$. If another vector $(a,b,c)$ is null and is orthogonal to this vector, then
$$
 a+ib=0,\qquad a^2+b^2+c^2=0,
$$
so $c=0$ and the second vector is a complex multiple of $(1,i,0)$.

Consequently, at every point where $Q\ne0$, one obtains a unique unit vector
$$
 N=\frac{dY(e)\times dZ(e)}{Q(e,e)}                              \tag{6}
$$
by choosing any real tangent vector $e$ with $Q(e,e)>0$. The answer is independent of $e$. Indeed, if $dW(e)=\zeta(u+iv)$, its real and imaginary parts have cross product $|\zeta|^2u\times v$. Thus on the open set
$$
                        U=\{p\in M:Q(p)\ne0\}
$$
there is a well-defined $C^1$ field $N$ satisfying
$$
 |N|=1,\qquad N\cdot dY=N\cdot dZ=0,\qquad dZ=N\times dY.           \tag{7}
$$
The regularity follows directly from (6), using a fixed local tangent vector with nonzero denominator near each point.

The first two identities of (4) imply an additional, important conclusion:
$$
                         dX=N\alpha                              \tag{8}
$$
on $U$, where $\alpha=N\cdot dX$ is a real $C^1$ one-form. For a tangent vector $e$ with $dW(e)\ne0$, the diagonal infinitesimal identity gives
$$
 \langle dX(e),dW(e)\rangle=0.
$$
Since $dW(e)$ is a nonzero complex multiple of a vector with independent, perpendicular real and imaginary parts in $N^\perp$, this forces $dX(e)$ to be parallel to $N$. Such real tangent vectors are dense in the tangent plane, which proves (8) for every tangent vector.

In particular, wherever $Q\ne0$ the center differential has rank at most one. This proves at once that if $X$ is an immersion on all of $M$, then $U$ is empty. In that case $dY=dZ=0$, and connectedness gives the translation case.

For completeness, there is an even shorter coordinate check for this immersion-center corollary. At a fixed point choose a material basis with $dX$ columns $e_1,e_2$. The two infinitesimal identities in (4) make the columns of $dW$ have the form
$$
                     (0,A,B),\qquad(-A,0,C),\qquad A,B,C\in\mathbb C .
$$
Equation (5) gives
$$
                  A^2+B^2=A^2+C^2=BC=0 .
$$
It follows immediately that $A=B=C=0$.

The rest of the proof allows a degenerate center $X$.

## 3. What happens on a rank-two component of $Q$

Let $U_2=\{p:\operatorname{rank}Q(p)=2\}$, and let $C$ be a connected component of $U_2$. The map $Y$ is an immersion there, with induced metric $Q$, and $Z$ is its conjugate minimal map. These facts can be obtained directly from (5), so no regularity or continuation hypothesis is being imposed in addition to (4).

At any point of $C$, the complex differential $dW$ has a complex line as its image and has real rank two. At least one component $W_j$ is therefore a local real coordinate pair. Use $z=W_j$ as a local complex coordinate. For each other component,
$$
                         dW_k=f_k\,dz .
$$
This is the Cauchy--Riemann equation: $W_k$ is holomorphic in $z$. Thus $W$ is locally a holomorphic null curve. Its real and imaginary parts have the same conformal metric, are conjugate, and are harmonic in these conformal coordinates. In particular $Y$ is a minimal immersion. Its induced geometry, including $N$, is real analytic in these coordinates.

The second fundamental form of a minimal immersion, in an orthonormal tangent basis, is
$$
 \begin{pmatrix}a&b\\ b&-a\end{pmatrix}.
$$
Thus at every nonflat point its determinant is $-a^2-b^2<0$, and $dN$ has rank two. If $C$ is not planar, the points where $dN$ has rank two are dense in $C$: otherwise $dN$ would vanish on an open set, and real analytic continuation on the connected component would make $N$ constant everywhere. The holomorphic coordinates above provide that continuation across overlapping charts.

Take the exterior derivative of (8). With the convention
$$
 (dN\wedge\alpha)(v,w)=dN(v)\alpha(w)-dN(w)\alpha(v),
$$
one has the vector-valued identity
$$
                    0=d(dX)=dN\wedge\alpha+N\,d\alpha.             \tag{9}
$$
Its normal and tangential parts are, separately,
$$
                       d\alpha=0,\qquad dN\wedge\alpha=0.         \tag{10}
$$
At a point where the two columns of $dN$ are independent, the second equation forces both components of $\alpha$ to vanish. If $C$ is nonplanar, this happens on a dense set, and continuity therefore gives
$$
                         dX=0,\qquad g=Q\quad\hbox{on }C.        \tag{11}
$$

Here the positive metric $g$ is what prevents a minimal patch from ending at a rank-drop set. If $p\in\overline C$, continuity in (11) gives $Q(p)=g(p)>0$. Thus $p\in U_2$. A connected coordinate neighborhood of $p$ contained in $U_2$ intersects $C$, so it belongs to the same component. Therefore $p\in C$. We have proved that a nonplanar component $C$ would be both open and closed in $M$. Connectedness would force $C=M$.

This is impossible on a compact surface without boundary. In that case $Y$ would be a global minimal immersion with positive metric $Q=g$. Each of its three coordinate functions would satisfy $\Delta_QY_j=0$. Integration by parts on the closed surface gives
$$
                 \int_M|\nabla_QY_j|^2\,dA_Q=0
$$
for every $j$, so $Y$ would be constant rather than an immersion.

It follows that **every connected component of $U_2$ is planar**, and hence
$$
                         dN=0\quad\hbox{on }U_2.                \tag{12}
$$

## 4. The rank-one open pieces and the remaining rank-drop set

Let $V$ be the interior, relative to $U$, of the rank-one set of $Q$. On a sufficiently small coordinate neighborhood in $V$, the constant-rank theorem gives a real coordinate $u$ and a curve $y$ such that
$$
                   Y=y(u),\qquad y'(u)\ne0 .
$$
The equality $dZ^2=dY^2$ gives $\ker dZ=\ker dY$, so $Z=z(u)$ on the same neighborhood. Equations (4) give
$$
 |z'(u)|=|y'(u)|,\qquad y'(u)\cdot z'(u)=0 .
$$
Consequently the normal from (6) depends only on $u$:
$$
              N=N(u)=\frac{y'(u)\times z'(u)}{|y'(u)|^2}.
$$
By (8) and (4), the actual positive metric is
$$
                     g=\alpha^2+|y'(u)|^2\,du^2.                 \tag{13}
$$
Its positive definiteness is equivalent here to
$$
                            du\wedge\alpha\ne0 .
$$

Both exterior derivative equations in (10) continue to hold. With $N=N(u)$ they read explicitly
$$
                   d\alpha=0,\qquad N'(u)\,du\wedge\alpha=0.      \tag{14}
$$
The nonzero two-form in (13) forces $N'(u)=0$. Thus
$$
                              dN=0\quad\hbox{on }V.              \tag{15}
$$
This step uses the full immersion metric. It would fail if a transverse material direction were allowed to collapse.

The set $U_2\cup V$ is dense in $U$. Indeed, any open subset of $U$ that contains no rank-two point consists entirely of rank-one points and lies in $V$. Since $N$ is $C^1$ on $U$, (12) and (15) imply
$$
                              dN=0\quad\hbox{everywhere on }U.   \tag{16}
$$
This explicitly covers rank-one sets with empty interior and all their accumulation points; no unstated regularity of the rank stratification is needed.

## 5. Why $Q=0$ cannot separate different local motions

The set $U=\{Q\ne0\}$ is open. It is also closed in $M$.

To see this, suppose $p\in\partial U$. Since $U$ is open, $Q(p)=0$. Equation (8) says that $dX$ has rank at most one on $U$. All two-by-two minors of $dX$ vanish there, and continuity makes them vanish at $p$ as well. But (4) would then give
$$
                     g(p)=dX(p)^2,\qquad\operatorname{rank}g(p)\le1,
$$
contrary to the assumed positive definiteness of $g$.

Thus there is no boundary point of $U$. By connectedness, either $U=\varnothing$ or $U=M$. This is the actual open-and-closed argument; it does not identify $U$ with $U_2$, and it does not discard a possible rank-one set.

If $U=\varnothing$, then $Y,Z$ are constant and the family consists of translations.

If $U=M$, (16) gives one constant unit vector $n$ on all of $M$. Integrating (7) and (8), there are constant vectors $x_0,y_0,z_0$, a real function $h$, and a map $P$ into $n^\perp$ such that
$$
                  X=x_0+n h,\qquad Y=y_0+P,\qquad Z=z_0+n\times P. \tag{17}
$$
For example, take $h=n\cdot X$, subtract its perpendicular constant from $X$, and choose $P=Y-Y(p_0)$ at one basepoint. The derivative identities show that the remaining differences in (17) are constant. No exactness assumption on an arbitrary closed one-form is required: the original global maps provide these primitives.

Substitution gives
$$
 F_t=x_0+n h+y_0\cos t+z_0\sin t
                   +P\cos t+(n\times P)\sin t .
$$
Since $P\perp n$, its last two terms are $R_n(t)P$. Therefore
$$
 \begin{aligned}
 F_t&=R_n(t)F_0+a(t),\\
 a(t)&=x_0+y_0\cos t+z_0\sin t-R_n(t)(x_0+y_0).
 \end{aligned}                                                    \tag{18}
$$
This proves the claimed global rigid motion with every material label fixed.

## 6. Scope for the present construction problem

The proposed mechanism
$$
 dX\mathbin{\odot}dY=dX\mathbin{\odot}dZ=0,\qquad
 dY^2=dZ^2,\qquad dY\mathbin{\odot}dZ=0
$$
does not turn a genuine immersed center $X$ and two infinitesimal bending fields into a nonrigid exact circle. The pointwise calculation in Section 2 already forces both fields to be constant in that case. Allowing the center to degenerate does not rescue a closed immersed movie: Sections 3--5 cover that possibility completely.

For (18), the particular Euclidean alignment $A_t(p)=R_n(t)p+a(t)$ gives $F_t(p)=A_tF_0(p)$ for every material point. Hence the material quotient error is exactly zero at every phase, and the quotient Hausdorff error is also zero. An exact circular pencil therefore cannot supply either required nonrigid displacement, regardless of a favorable diameter or reach of its images.

This conclusion does not invalidate the two-sign construction $X\pm Y$: that construction needs only $dX\mathbin{\odot}dY=0$ and has no second field satisfying all the quadratic identities. Nor does it classify higher-frequency Cartesian time representations, where the temporal coefficients contain additional mixed products. A reparameterized nonconstant phase $X+Y\cos\varphi(t)+Z\sin\varphi(t)$ is still covered whenever the range of $\varphi$ contains an interval. General nonlinear physical corrections of the R1262 conformal movie, or a different full nonlinear input, remain outside this theorem.

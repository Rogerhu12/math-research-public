# Three Gauss–Codazzi defects control the recovered metric and curvature

**Proved.** This is a weighted, regular-pole extension of the scalar-Gauss reconstruction estimate in [R1313](../../visible-flex-larger-amplitude/results/R1313-scalar-gauss-residual-controls-a-closed-cartesian-shoulder.md). Neither Codazzi equation is assumed exact. It bounds the first form and actual principal curvatures of the integrated Cartesian map, and explicitly pays a later waist correction. It does not certify any present numerical candidate without continuous enclosures of the quantities below.

## The fixed radial metric and the actual map

Let the material cap have angle $\theta\in\mathbb R/(2\pi\mathbb Z)$ and $0\le x<L$, with pole at $x=L$, and fixed metric
$$
 g=s(x)^2\,dx^2+r(x)^2\,d\theta^2,\qquad
 w=\frac{r_x}{s},\qquad K=-\frac{w_x}{sr}.
$$
Assume $s>0$, $r>0$ off the pole, and a regular pole with
$r(L)=0$, $r_x(L)=-s(L)$. Use sufficient smoothness for the displayed derivatives; piecewise smooth fields with matching traces also suffice. In particular the angular derivatives used below exist and are integrable uniformly up to the pole.

Supply real shape fields $a,m,n$. Define the actual orthogonal frame and position by
$$
 E=(e,V,N),\quad E_x=EA,\quad F_x=sV,
$$
where
$$
 A=\begin{pmatrix}0&0&sm\\0&0&sn\\-sm&-sn&0\end{pmatrix}.
$$
The initial position at the pole is independent of $\theta$. After one rigid choice of coordinates, the directional pole frames are
$$
 e=(-\sin\theta,\cos\theta,0),\qquad
 V=(-\cos\theta,-\sin\theta,0),\qquad N=(0,0,1).
$$
The radial ODE preserves $E\in SO(3)$. Assume the prescribed polar jets make $F$ a $C^2$ map in the material Cartesian chart. This is a condition on the represented pole, not a consequence of a small sampled residual.

Put
$$
 B=\begin{pmatrix}
 0&w&ra\\-w&0&rm\\-ra&-rm&0
 \end{pmatrix}.
$$
Write $|C|_*$ for $\sqrt{C_{12}^2+C_{13}^2+C_{23}^2}$ on skew $3$ by $3$ matrices. This equals their operator norm. It is invariant under orthogonal conjugation and satisfies
$|[C,D]|_*\le |C|_*|D|_*$.

The three unscaled defects are
$$
 f_0=ra_x+r_x(a-n)-s m_\theta,\quad
 f_1=rm_x+2r_xm-s n_\theta,\quad
 f_G=an-m^2-K.
$$
Direct matrix multiplication gives
$$
 R=B_x-A_\theta+[A,B],\qquad
 (R_{12},R_{13},R_{23})=(sr f_G,f_0,f_1).                 \tag{1}
$$
Thus the natural forcing includes the factor $sr$ on Gauss. It has no division by a principal curvature and is valid through changes of sign of $K$.

## No exponential loss in the frame defect

The actual angular connection is $\widehat B=E^TE_\theta$. Let
$D=\widehat B-B$. Commuting $x$ and $\theta$ derivatives gives
$$
 D_x+[A,D]=-R,\qquad
 (EDE^T)_x=-ERE^T.                                      \tag{2}
$$
At the regular pole $D(L,\theta)=0$: both angular connections tend to the same matrix with $B_{12}=-1$ and the other independent entries zero. Consequently, if
$$
 |R(x,\theta)|_*\le \rho(x),\qquad
 \beta(x)=\int_x^L\rho(v)\,dv,
$$
then
$$
 |D(x,\theta)|_*\le\beta(x).                              \tag{3}
$$
This follows by integrating (2) and using invariance of the skew norm. No Gronwall exponential appears.

Set $W=F_\theta-r e$. The pole gives $W(L,\theta)=0$, while the defining ODE and the second column of $B$ give exactly
$$
 W_x=sE D e_2,\qquad
 |W(x,\theta)|\le I(x):=\int_x^L s(u)\beta(u)\,du,          \tag{4}
$$
where $e_2$ on the right is the second standard coordinate vector. These are bounds for the actual derivative of the integrated position.

## The full relative metric, including the pole

The $g$-normalized differential of $F$ has columns
$$
 [\,V,\ e+W/r\,].
$$
It differs from the orthonormal pair $[V,e]$ in one column. With
$q(x)=I(x)/r(x)$, expansion of the Gram matrix therefore yields
$$
 \left\|g^{-1/2}(F^*e_{\rm Eucl}-g)g^{-1/2}\right\|_{\rm op}
       \le 2q+q^2.                                      \tag{5}
$$
Here the displayed matrix is in the coordinate frame normalized by $s,r$; the norm is intrinsic. In particular $q<1$ proves immersion off the pole.

There is no singular loss from $r=0$. If $\rho$ and $s$ are bounded and
$r(x)\ge c(L-x)$ near the pole, then
$$
 I(x)\le \tfrac12\|s\|_\infty\|\rho\|_\infty(L-x)^2,\qquad
 q(x)\le \frac{\|s\|_\infty\|\rho\|_\infty}{2c}(L-x).
$$
Thus the right side of (5) tends to zero at the regular pole. The assumed Cartesian pole regularity supplies the remaining immersion statement there.

## A first angular defect bound pays actual curvature

Suppose additionally
$$
 |R_\theta|_*\le\rho_1(x),\quad
 |A_\theta|_*\le\alpha_1(x),\quad |B|_*\le b(x)
$$
uniformly in angle. Differentiating (2) in its covariant form gives
$$
 (D_\theta)_x+[A,D_\theta]
       =-R_\theta-[A_\theta,D].
$$
Its pole value is zero. Therefore
$$
 |D_\theta|\le\beta_1(x):=
 \int_x^L\{\rho_1(v)+\alpha_1(v)\beta(v)\}\,dv.             \tag{6}
$$
Differentiating (4), using $E_\theta=E(B+D)$, now gives
$$
 |W_\theta(x,\theta)|\le
 J(x):=\int_x^L s(u)\{[b(u)+\beta(u)]\beta(u)+\beta_1(u)\}\,du. \tag{7}
$$

The nonzero Christoffel symbols of the prescribed metric needed here are
$\Gamma^x_{xx}=s_x/s$, $\Gamma^\theta_{x\theta}=r_x/r$ and
$\Gamma^x_{\theta\theta}=-rr_x/s^2$.
The three normalized covariant Hessian entries of the actual map satisfy
$$
\begin{aligned}
 s^{-2}\nabla^g_{xx}F&=-nN,\\
 (sr)^{-1}\nabla^g_{x\theta}F
   &=-mN+\frac{ED e_2}{r}-\frac{wW}{r^2},\\
 r^{-2}\nabla^g_{\theta\theta}F
   &=-aN+\frac{ED e_1}{r}+\frac{W_\theta}{r^2}.
\end{aligned}                                           \tag{8}
$$
These are vector identities, so no estimate for the difference of the actual and formal normals is needed. Define
$$
 d_m=\frac{\beta}{r}+\frac{|w|I}{r^2},\qquad
 d_a=\frac{\beta}{r}+\frac{J}{r^2},\qquad
 d_2=\sqrt{2d_m^2+d_a^2}.
$$
The error in the vector-valued bilinear form in (8) is at most $d_2$ in Frobenius norm and hence in bilinear operator norm. Project onto the actual unit normal. The reference part becomes
$-\langle N,N_F\rangle\begin{pmatrix}n&m\\m&a\end{pmatrix}$ and has operator norm at most
$\kappa_{\rm form}=\|\begin{pmatrix}a&m\\m&n\end{pmatrix}\|_{\rm op}$.
The actual first form has least $g$-normalized eigenvalue at least $(1-q)^2$. For $q<1$ it follows that
$$
 \max(|\kappa_1(F)|,|\kappa_2(F)|)
       \le\frac{\kappa_{\rm form}+d_2}{(1-q)^2}.           \tag{9}
$$
If $\rho,\rho_1,\alpha_1,b,s$ stay bounded near the pole, then
$\beta,\beta_1=O(L-x)$ and $I,J=O((L-x)^2)$.
Thus $d_m,d_a$ remain bounded there. The curvature estimate is compatible with the actual regular pole.

## An explicit waist correction

Let $C(x,\theta)$ be a represented $C^2$ correction supported away from the pole, for example the quintic Hermite correction of the waist two-jets, and put $Y=F+C$. Define
$$
 c_1=\left(\frac{|C_x|^2}{s^2}+\frac{|C_\theta|^2}{r^2}\right)^{1/2},
 \qquad
 c_2=\left(
 \left|\frac{\nabla^g_{xx}C}{s^2}\right|^2+
 2\left|\frac{\nabla^g_{x\theta}C}{sr}\right|^2+
 \left|\frac{\nabla^g_{\theta\theta}C}{r^2}\right|^2
 \right)^{1/2}.
$$
The same two-column comparison and normal projection give
$$
 \|g^{-1/2}(Y^*e_{\rm Eucl}-g)g^{-1/2}\|_{\rm op}
       \le2(q+c_1)+(q+c_1)^2,                            \tag{10}
$$
and, when $q+c_1<1$,
$$
 \max(|\kappa_1(Y)|,|\kappa_2(Y)|)
       \le\frac{\kappa_{\rm form}+d_2+c_2}{(1-q-c_1)^2}.  \tag{11}
$$
For $C=\sum_{i=0}^2b_i(x)\Delta_i(\theta)$, all quantities in $c_1,c_2$ are explicit in the fixed Hermite polynomials and the actual jet mismatches $\Delta_i,\partial_\theta\Delta_i,\partial_\theta^2\Delta_i$. Those mismatches require their own continuous bounds. They cannot be set to zero merely because the formal shape fields satisfy a waist parity.

If the resulting two-jet projection joins the reflected half exactly, (10) and (11) apply to the full represented closed surface. The reflection is a Euclidean isometry and the comparison tensor has the corresponding radial symmetry, so the second half has the same bounds.

## What this supplies for computation

The inequalities require enclosures on the full intervals and angle circles. Samples of $f_0,f_1,f_G$, including the largest sampled residual, cannot be inserted as certified suprema. A numerical reference ODE must likewise be enclosed, or its integration defects must be included in (1). The formulas do not silently identify a numerically interpolated radius with an exact antiderivative.

For a fixed metric, small enclosed three-defect integrals and small actual waist-correction derivatives imply small full relative metric error. An enclosed first angular defect derivative and (11) also pay the local curvature part of a reach test. A nonlocal normal-chord or parallel-surface argument is still needed for embedding and global reach. None of these statements supplies the missing macroscopic material displacement or a changed image. A bounded-curvature approximate sequence alone also does not establish a $C^2$ exact limit.

The scalar-Gauss, arc-length, two-ended construction and its physical blending remain as proved in R1313. The additional content here is the simultaneous treatment of both Codazzi errors, the meridian speed, the regular-pole normalization and the explicit corrected-position bounds (10)–(11).

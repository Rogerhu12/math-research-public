# Prescribing both mirror jets to any finite order in an exact thirty-three percent positive annulus

**Proved.** In the [positive Jacobi annulus](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) one can further prescribe any finite number of radial derivatives of the meridian rates on the two mirrors, while keeping the same exact analytic metric and the same zero-order rates. In particular, there are examples where at **every time** both mirror curves have the jets of circles at the selected parallel through any prescribed finite order. Initial and final curvatures can still equal the two pairs of the original constant-rate block, exchanged at the end. The same annular conclusions hold with
$$
              D_0<2.97,\qquad {\rm reach}\ge .303,\qquad
              \delta_{\rm mat}>.33D_0,\qquad \delta_{\rm E}>0 .
$$
The two displacement conclusions hold at common times near the end. The annulus may get arbitrarily thin as the order increases. The proof does not give a closed shell, a common positive width across orders, or exact circles on open subintervals.

## 1. Spatial central parallel

Use the notation $R,p,K$ at $s=s_*$ and $k,m,n$ in meridian, mixed and angular order from the linked construction. Take two trigonometric polynomials of period $\pi$, the positive even angular speed $Q$ of mean one, and an odd vertical component $b$ with $b'=0$ at $0,\pi/2$. Primes on angular functions denote $\partial_\theta$. Set
$$
 \begin{split}
 &\psi'=Q,\quad \psi(0)=0,\quad H=(\cos\psi,\sin\psi,0),\quad J=(-\sin\psi,\cos\psi,0),\\
 &w=\sqrt{1-b^2},\qquad E=wJ+b e_z,\qquad Z=w e_z-bJ .
 \end{split}
$$
The spatial curve $X_\theta=RE$ closes since the horizontal terms change sign on shifting by $\pi$, and $b$ has mean zero. Center the curve by subtracting its mean. Reflection in either vertical coordinate plane agrees with the corresponding material reflection. Use
$$
 \begin{split}
 &A=|E'|=\sqrt{w^2Q^2+(b'/w)^2},\qquad
 \varphi=\arctan\frac{b'}{w^2Q},\\
 &D=-E'/A=\cos\varphi\,H-\sin\varphi\,Z,\qquad
 L=\sin\varphi\,H+\cos\varphi\,Z,\\
 &c=p/A,\quad f=\sqrt{1-c^2},\qquad
 T=cD+fL,\qquad N=fD-cL .
 \end{split}
$$
Throughout we keep $|b|<1$ and $A>|p|$. Since $D'\cdot L=-\varphi'-bQ$, the relations $E'=-pT-RnN$ and $T'=pE-RmN$ give
$$
           n=\frac{\sqrt{A^2-p^2}}{R},\qquad
           m=\frac1R\left(\frac{pA'}{A\sqrt{A^2-p^2}}-\varphi'-bQ\right),
           \qquad k=\frac{K+m^2}{n}.                                      \tag{1}
$$
The normal $N$ and tangent $T$ have the same mirror equivariance as the position. In particular $n,k$ are even and $m$ odd about each mirror. At the two axes $A=Q$, so the zero-order data agree with those of the planar construction when the values of $Q$ there are preserved. The periodic analytic Cauchy argument of the linked proof applies unchanged.

## 2. Exact triangular solution

On each mirror, prescribe the first $2d$ radial derivatives of $k$ at $s_*$. If fewer are needed, assign arbitrary values to the rest. Since $m$ vanishes on the whole mirror, $n=K/k$ there, so this equivalently prescribes the radial derivatives of $n$ to that order. Here $K$ is constant and positive. The same reasoning works for an analytic $K(s)$ with $K(s_*)>0$.

Put $U=(n,m)^{\mathsf T}$. The system
$$
             (Rn)_s=m_\theta+R'k,\qquad (R^2m)_s=Rk_\theta
$$
has the form $U_s=B U_\theta+F$ where $B,F$ are functions of $(s,U)$. At a mirror
$$
                      B=\frac1R\begin{pmatrix}0&1\\-k/n&0\end{pmatrix}.
$$
By differentiating and substituting, the term of highest angular order in $\partial_s^j U$ is $B^j\partial_\theta^j U$ with all remaining terms involving angular derivatives of $U$ of order below $j$. Thus the radial derivatives of $n$ in successive orders $2h-1,2h$ determine successively
$$
                      m^{(2h-1)},\qquad n^{(2h)},\qquad h=1,\ldots,d,
$$
since the coefficients are $(-k/n)^{h-1}/R^{2h-1}$ and $(-k/n)^h/R^{2h}$. All angular derivatives of the other parity are zero.

Now realize each such pair by (1). First solve for $Q^{(2h)}$ from $n^{(2h)}$, with coefficient $Q/(R\sqrt{Q^2-p^2})$. The coefficient of $b^{(2h+1)}$ there is zero since $b=b'=0$. Then solve for $b^{(2h+1)}$ from $m^{(2h-1)}$. Its coefficient is $-1/(RQ)$ from $-\varphi'/R$, and the $A'$ term has zero coefficient since $b'=0$. All other needed derivatives are known at each step. This gives the prescribed jets simultaneously at the two axes, in exact algebra. Real analytic families of targets and initial axis values give real analytic solutions wherever the stated strict conditions hold.

## 3. Small realization of the finite corrections

Given the planar input of the linked proof, use zero-mean corrections to $Q$ and odd corrections to $b=0$. Take a large odd integer $N_0$. For the angular frequencies $2N_0 l$, use the disjoint groups
$$
                     l=2,4,\ldots,2d+2,\qquad l=1,3,\ldots,2d+1.
$$
Use cosines for $Q$ and sines for $b$. At the second axis the relevant derivative entries acquire a factor $+1$ for the first group and $-1$ for the second. Hence use the half-sum and half-difference of the two target corrections. In each group the system for the cosine coefficients uses orders $0,2,\ldots,2d$, with order zero unchanged. After division by the signed powers of $2N_0$ the matrix is Vandermonde in $l^2$. The cosine coefficients are $O(N_0^{-2})$. For the sines the orders are $1,3,\ldots,2d+1$, with order one zero. The matrix after division has an extra nonzero factor $l$ on each column, and the coefficients are $O(N_0^{-3})$. Thus the corrections tend to zero in $C^1$ for $Q$ and $C^2$ for $b$. On compact analytic parameter intervals these bounds also hold for the parameter derivatives. This proves the finite jet assertion for any chosen analytic family on one interpolation.

## 4. Motion and reach

Apply the construction to the outgoing interpolation from the round parallel to $Q_*$ of the linked proof, taking all the higher radial derivatives of $k$ zero on both mirrors. This makes the spatial meridian jets circular by unit speed, reflection and the plane Frenet equations. At the round end the two inputs at the axes and all targets coincide, so only the even group occurs and the corrected data have period $\pi/2$. Use the corrected interpolation backwards, then run its quarter-shifted copy forwards. The two pieces meet after aligning the horizontal frames. The last annulus is congruent to the initial one. More general targets on one piece can also be used with the shifted copy if the round-end targets are the same on both axes.

The central curves converge to the planar ones in $C^2$, together with their parameter derivatives. The central frames converge in $C^1$, and (1) converges uniformly, so the strict bound $3.25$ for the operator norm of the normal derivative persists. At all times the diameter of the central curve remains below $2.97$, and the change of half the marked chord from the first to the last time stays above $.33\cdot2.97$. The sum of the integrals of squared curvature over the two boundary curves at width zero still has strictly positive parameter derivative at the nonround end of the outgoing interpolation, since this integral depends smoothly on the central curve in $C^2$. For each fixed sufficiently large $N_0$ these strict comparisons persist at small positive widths by analytic dependence.

For reach, take a sequence $N_0\to\infty$ if arbitrarily large choices fail at arbitrarily small widths. For each choice take a failing width so small that on this whole band the position, first and second partial derivatives differ from their values at the central latitude by less than $1/N_0$, uniformly in phase. This is possible by the compact parameter ranges at each fixed $N_0$. On the central latitude the second partial derivatives converge uniformly to those of the planar construction by (1) and the frame equations. Thus on these bands the local Taylor bounds about points with coinciding limiting labels have the same limiting remainders as for the original planar construction, by integrating the second derivatives on the coordinate segments. The bands are embedded for large $N_0$ by local metric comparability, the first derivative convergence and injectivity of the limiting central curves. For distinct limiting labels the unit nearest direction is again in the limiting normal and outward conormal cone, with horizontal projection parallel to the planar normal. The two cases of the reach proof in Section 4 of the linked construction now give the identical contradiction at radius $.303$. This proves the claimed reach after fixing $N_0$ sufficiently large and then a sufficiently narrow band. No uniform transverse analyticity radius is used.

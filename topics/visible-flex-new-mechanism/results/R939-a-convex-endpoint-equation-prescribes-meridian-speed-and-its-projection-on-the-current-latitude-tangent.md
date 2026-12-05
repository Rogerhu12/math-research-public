# Meridian speed and the projection on a supplied latitude tangent from one convex endpoint equation

**Proved for a regular prescribed annulus.** Fix a positive definite material metric $H$ on a cylinder $[0,L]\times S^1$. It can be the pullback of one fixed metric through a known material chart. Fix a spatial immersion $X$ with the desired two hard open collars. Assume $H=dX^T dX$ on those collars. The [speed-only endpoint equation](R938-one-convex-endpoint-equation-per-angle-prescribes-the-physical-speeds-of-all-wide-meridians.md) allows arbitrary changes of direction on a sphere. Prescribing a second scalar with the current latitude tangent restricts each direction to its own spatial circle. The nondegeneracy test consequently uses the normal directions of a complete meridian.

Write $U=X_u$, $f=U/|U|$, $P=I-ff^T$, $T=PX_s/|PX_s|$, $h=H_{su}$,
$$
b={h\over|U|}f,\qquad a=\sqrt{H_{ss}-|b|^2}.
$$
Assume $a>0$. Along a single meridian take $D=X(L,u)-X(0,u)$ and a smooth nonnegative weight $w(s)$ supported away from both collars. For $c\in\mathbb R^3$ let
$$
\mathcal E(c)=\int_0^L a\,{|T+wPc|-1\over w}\,ds-
\left(D-\int_0^L b\,ds\right)\cdot c .
$$
For $w=0$ the quotient means $T\cdot c$. The energy is convex. At a point where $T+wPc$ never vanishes, its gradient vanishes exactly when
$$
p=b+a n,\qquad n={T+wPc\over |T+wPc|},\qquad\int_0^L p\,ds=D. \tag{1}
$$
Here $n\perp f$. Thus $|p|^2=H_{ss}$ and $p\cdot U=H_{su}$, at finite amplitude, for every regular solution. After subtracting the fixed zero-weight contribution from the required vector, a sufficient condition for coercivity is that this vector $d$ satisfy $d\cdot v<\int_{w>0} a |Pv|\,ds$ for every unit $v$. Indeed these strict inequalities have uniform margin by compactness. Along each sequence $|c|\to\infty$ the normalized direction has a convergent subsequence and the bounded normalized integrands converge pointwise. Coercivity supplies a minimizer but by itself does not exclude a zero denominator.

## A finite regularity and existence test

Set $j=f\times T$, $m=\lambda_{\min}\int aw\,jj^T\,ds$, $W=\max w$, $J=\int a w^3\,ds$ and $e=|D-\int (b+aT)\,ds|$. If some $r>0$ satisfies
$$
 Wr<1,\qquad r\sqrt J<\sqrt m,\qquad
 e<mr{2+Wr\over2(1+Wr)^2}, \tag{2}
$$
there is a unique root of (1) in $|c|<r$. It is the unique global minimizer. At a regular parameter the Hessian is $\int aw\,P(I-nn^T)P/|T+wPc|\,ds$. For $|c|=r$, contraction of the Hessian at $\sigma c$ with $c$ twice gives $\int aw |(Pc)\times T|^2/|T+\sigma wPc|^3\,ds$. Since $|(Pc)\times T|=|j\cdot c|$, integration in $\sigma$ gives an outward derivative at the sphere by (2). For any unit $v$ on the entire ball, use the weighted reverse triangle inequality on $(Pv)\times(T+wPc)$. Its norm in $L^2(aw\,ds)$ is at least $\sqrt m-r\sqrt J$. Thus the Hessian is bounded below by $(\sqrt m-r\sqrt J)^2/(1+Wr)^3$. The interior minimum is strict, and convexity excludes every other global minimum. When the unperturbed directions span only a plane this three-dimensional test can fail. That failure does not exclude endpoint closure by some other construction.

Assume existence of a regular root with positive Hessian around every angle, either by the uniform test or by separate verification. Uniqueness within the certified root branch, periodic data, and the implicit function theorem give periodic roots when (2) holds globally. More generally require a selected periodic branch. Assume input regularity sufficient for the integrand $p$ and its $s,u,uu$ derivatives to be continuous. For example take smooth data and a regular root. Then
$$
Y(s,u)=X(0,u)+\int_0^s p(\xi,u)\,d\xi
$$
is a single $C^2$ spatial position, equal to the original donor throughout each hard collar. At either end $p=X_s$ because $H$ agrees with the donor metric. Equality of the total integral enforces the right-hand position. For a family these conclusions hold continuously under uniform regularity and nonsingularity.

## The actual full metric after integration

Define $E=Y_u-U$. It is obtained by differentiating the same primitive and includes the response of $c(u)$. The relative Gram error follows from the **physical** difference
$$
M=dY^TdY-H=
\begin{pmatrix}0 & p\cdot E\\ p\cdot E & |U+E|^2-H_{uu}\end{pmatrix}.
$$
With $\tau=\operatorname{tr}(H^{-1}M)$ and $\eta=|p\cdot E|/\sqrt{\det H}$, its largest absolute generalized eigenvalue is exactly $(|\tau|+\sqrt{\tau^2+4\eta^2})/2$. The determinant of $H^{-1/2}MH^{-1/2}$ is $-\eta^2$. Bounding the two quantities over one family compares it with one fixed target in the registered labels. Immersion where that bound is below one follows from positive definiteness. Global embedding, curvature and reach require the actual surface. In a finite spline realization, measured radial and mixed errors must be read again after interpolation and endpoint restoration.

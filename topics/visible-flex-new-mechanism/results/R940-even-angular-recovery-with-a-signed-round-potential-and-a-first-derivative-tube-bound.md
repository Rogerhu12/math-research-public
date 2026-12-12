# Recovering the actual angular field from an approximate solution even with large curvature peaks

**Proved.** The [squared radius recovery](./R940-a-squared-radius-equation-with-an-explicit-even-inverse-returning-the-physical-closed-spheres.md) can use an approximately solved angular equation and a metric close in **values** to a known round one. No pointwise pinching or positivity of its Gaussian curvature is needed. We give an explicit two-row bound, including the derivative needed for the tube. An old physical solution can supply the background independently at each time.

## Inputs and inequalities

Work on a material sphere with a known round metric $h_0$ of curvature one, and use the antipodal involution of that metric. All metrics and functions below are even. The trial angular metric $h$ is positive definite. Use smooth data for simplicity. Given an approximation $v$, write
$$
 f=K_h-\Delta_h v-e^{2v},\qquad L=\Delta_h+2e^{2v}.
$$
The task is to correct $v$ to $v+z$ so $e^{2(v+z)}h$ becomes round. Unlike $K_h-1$, $f$ includes the second derivatives of the trial field.

Identify the background with the unit sphere. At each $x$, let $D_x$ be the positive symmetric map fixing $x$ and restricting on $x^\perp$ to the positive square root of $h_0^{-1}h$ there. Let $\gamma_x$ be the round metric pulled back by $y\mapsto D_x y/|D_x y|$. Then $\gamma_x=h$ as forms at $x,-x$. For the set of round metrics $\gamma=h_0,\gamma_x$ use
$$
 m_\gamma=dA_h/dA_\gamma,\qquad
 B_\gamma=m_\gamma h^{-1}\gamma-\mathrm{Id}.
$$
These are the area ratio and deviation of the gradient coefficient, measured in $\gamma$. Suppose
$$
 a^{-1}h_0\le\gamma\le a h_0,\qquad m_\gamma\le m,\qquad
 |m_\gamma e^{2v}-1|\le\tau,\qquad
 |B_\gamma|_{\rm op}\le b,\qquad
 |\nabla^{\gamma_x} B_{\gamma_x}|_{\rm op}\le P .
$$
For the last bound differentiate in the field variable $y$ with $x$ held fixed, in any unit direction. Put
$$
 J=\pi b\big(1+\log^+(\pi P/(2b))\big),\qquad
 D=\frac{2\sqrt a}{1-aJ},\qquad A=\frac32+2b\sqrt a\,D .
$$
Take $J=0$ if $P=0$ or $b=0$. If $aJ<1$ and $2\tau A<1$, then $L$ has an even inverse and
$$
 \|L^{-1}q\|_\infty\le C\|q\|_\infty,\qquad
 \|\nabla_0 L^{-1}q\|_\infty\le C_1\|q\|_\infty,\qquad
 C=\frac{A m}{1-2\tau A},\quad C_1=\frac{D m}{1-2\tau A}.         \tag{1}
$$
The logarithm permits large first derivatives in a close metric. For example if $(1-\delta)h_0\le h\le(1+\delta)h_0$, use $a=(1+\delta)/(1-\delta)$. Indeed the norm of the projective differential is bounded by the condition number of $D_x$, and the same holds for its inverse. The eigenvalues relative to $\gamma$ thus lie between $\ell=(1-\delta)/a$ and $u=(1+\delta)a$. It suffices to use $m=u$, $b=\sqrt{u/\ell}-1$ and $\tau=\max\{u e^{2\max v}-1,1-\ell e^{2\min v}\}$. One may use sharper separate bounds for the actual tensors.

## The two Green estimates

For even functions the inverse kernel of $\Delta_\gamma+2$ is
$$
 k(s)=\frac{1-\cos s\log\cot(s/2)}{4\pi},\qquad s=d_\gamma(x,y).
$$
Indeed it solves the homogeneous radial equation off the poles, with mass $1/2$ at each pole by its logarithms, so integration by parts reproduces every smooth even function. Put $l=\log\cot(s/2)=\operatorname{atanh}(\cos s)$ for $0<s\le\pi/2$. Then
$$
 4\pi k'=\sin s\,l+\cot s,\qquad
 4\pi k''=\cos s\,l-1-\csc^2 s .
$$
On the entire sphere the integral norms in $y$ of $k$ and its first gradient are at most $3/2$ and $2$. For the first use $\int_0^1 t\operatorname{atanh}t\,dt=1/2$ by the power series, for the second $\sin^2 s\,l\le\cos s$ by integration of the derivative of $\operatorname{atanh}$. The mixed derivative away from the poles has operator norm at most $2/(4\pi\sin^2 s)$. In fact its two singular values are $|k''|,|k'|/\sin s$ by differentiating $\cos s=x\cdot y$ in round coordinates along and transverse to the great circle, and the same elementary inequalities give both bounds.

Write $Lz=q$. In every such round metric the equation becomes
$$
 (\Delta_\gamma+2)z=m_\gamma q-2(m_\gamma e^{2v}-1)z
                         -\operatorname{div}_\gamma(B_\gamma\nabla_\gamma z).
$$
Let $H=m\|q\|_\infty+2\tau\|z\|_\infty$, $W=\|\nabla_0 z\|_\infty$. Direct integration by parts gives
$$
                 \|z\|_\infty\le (3/2)H+2b\sqrt a\,W.           \tag{2}
$$
For the derivative at $x$ use the one **fixed** metric $\gamma_x$ throughout the differentiation of the representation formula, evaluating at $x$ afterwards. The size of $B_{\gamma_x}$ at a distance $s$ from the nearer pole is at most $\min(b,Ps)$ because it vanishes at both poles. To justify integrating by parts, first differentiate the convolution with the smooth divergence source, which uses only the integrable first derivative of $k$, then remove balls of radius $\epsilon$ around both poles and integrate by parts in $y$. Boundary terms vanish since the gradient is $O(1/\epsilon)$, the flux field $O(\epsilon)$ and the boundary length $O(\epsilon)$. Thus the mixed derivative costs at most
$$
 2\int_0^{\pi/2}\frac{\min(b,Ps)}{\sin s}\,ds\le J .
$$
This uses $\sin s\ge 2s/\pi$. Taking the derivative in the background norm gives $W\le 2\sqrt a H +aJ W$. Together with (2) this proves (1). The kernel is zero by these estimates, so the elliptic Fredholm alternative gives the inverse, with the same result for continuous right sides by approximation. There is no assumption on the first eigenvalue of the unknown metric.

## Signed residual and a tube error estimate

For the actual residual $f$ let $F_0$ bound the sup norm of the round potential of $m_0 f$ for $h_0$. Let $F_1$ bound, at every $x$, the norm in $\gamma_x$ of the gradient at $x$ of the round potential of $m_{\gamma_x} f$ with that metric held fixed. Here the round potential always means convolution with $k$. The integral bounds give $F_0\le(3/2)m\|f\|_\infty$, $F_1\le 2m\|f\|_\infty$ for the least such bounds. These two inputs can instead use cancellation of the signed load. Repeating the preceding estimates without taking the absolute value of $m_\gamma f$ inside the integrals gives
$$
 \|L^{-1} f\|_\infty\le B_*=
   \frac{F_0+b\sqrt a\,D F_1}{1-2\tau A},
 \qquad
 \|\nabla_0 L^{-1} f\|_\infty\le D(F_1/2+2\tau B_*).
$$
Indeed in the derivative inequality $2\sqrt a H$ is replaced by $\sqrt a(F_1+4\tau\|z\|_\infty)$ and in (2) the first term by $F_0+3\tau\|z\|_\infty$.

For a proposed $s_*>0$ put $E_*=\exp(2\max v)$ and $N(s)=e^{2s}-1-2s$. If
$$
             B_*+ C E_* N(s_*)\le s_*,\qquad
                     2 C E_*(e^{2s_*}-1)<1 ,
$$
the iteration $z=L^{-1}(f-e^{2v}N(z))$ contracts in the even closed sup ball of radius $s_*$. Here $N(z)$ is evaluated pointwise, and on $[-s_*,s_*]$ it has maximum $N(s_*)$. Its limit makes $e^{2(v+z)}h$ round and satisfies
$$
 \|\nabla_0 z\|_\infty
    \le D(F_1/2+2\tau B_*)+C_1 E_* N(s_*).
$$
Use $v+z$ in the recovered Gram, second form, tube and volume of the squared radius result. In particular the **only** derivative of $z$ needed in those further inequalities has just been bounded. Uniform contraction with continuously varying smooth data gives the same time continuity as there.

## Getting the constants from the physical maps

If $P_0$ bounds the operator norm of $\nabla^0 h$ on background unit vectors, one may take
$$
  P=\frac{2u}{\ell^2}a^{3/2}
      \left(P_0+\frac{4(1+\delta)\delta}{1-\delta}\right).
$$
Indeed the connection difference $\nabla^{\gamma_x}-\nabla^0$ acts on $V,W$ by $-V(\log|D_x y|) W-W(\log|D_x y|) V$. This follows by twice differentiating the normalized linear map and dropping the radial term at its image. For a unit tangent $V$, $|\langle D_x y,D_x V\rangle|\le\delta$ since $V\perp y$. This proves the bound for $\nabla^{\gamma_x}h$ given by the parenthesis times $a^{3/2}$. In a $\gamma_x$ frame, differentiating $\sqrt{\det h}\,h^{-1}$ now gives the stated factor $2u/\ell^2$ by the product rule.

For example take an existing centrally symmetric embedding $Y$ with positive support, use $r=|Y|$, $G=Y^*e$, and $h_0=(G-dr^2)/r^2$. If $Y$ is odd with respect to the material involution, this is a known round metric with that antipodal involution by radial projection. Take an even static target $g$ and $h=(g-dr^2)/r^2$. From
$$
        (1-\epsilon)g\le G\le(1+\epsilon)g,\qquad
        (Y\cdot N_Y)/r\ge c>0
$$
one may use $\delta=\epsilon/((1-\epsilon)c^2)$ whenever it is less than one. Indeed $G-dr^2\ge c^2 G$ by decomposing the radial unit vector into tangent and normal components. This makes the input directly a matter of the original material coordinates. As a scale example, at $\epsilon=.0000312$ a support ratio of $.2$ suffices for $\delta<.000781$. The statement does not assume that the cited five-position numerical work has already checked this support ratio or the residual tests. For changed scalar radii the same background can be kept by directly bounding the new $h-h_0$. This option does not rely on $K_h$ being nearly constant before correction.
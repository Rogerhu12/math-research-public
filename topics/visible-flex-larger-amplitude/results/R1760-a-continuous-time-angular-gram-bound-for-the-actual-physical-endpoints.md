# A continuous-time angular Gram bound for the actual physical endpoints

**Status: proved within the stated scope.** A material position path joining the R1732 endpoints and having at most six cubic time segments in fixed ambient coordinates has relative angular Gram error greater than $5\cdot10^{-11}$ somewhere on the actual material waist. The endpoints may be placed by arbitrary Euclidean motions. The result applies to all four R1736 physical endpoint pairs. It also applies to the two new meridian profiles in the numerical part because their waist position and angular derivative are unchanged. It leaves the one-ppm threshold and other time representations open.

## 1. A cubic vector on an interval

Let $p(t)=a+bt+ct^2+dt^3$ be a real Euclidean vector polynomial on $[-1,1]$. Suppose $|\lVert p(t)\rVert^2-1|\le\epsilon$ throughout the interval, with $0\le\epsilon\le5\cdot10^{-11}$. Then

$$
 \lVert p(1)-p(-1)\rVert<0.14008.
$$

For the proof put $r=\lVert p\rVert^2-1$. A scalar polynomial of degree at most six and uniform norm at most $\epsilon$ has sixth power coefficient at most $32\epsilon$ in absolute value. Indeed the leading coefficient of $T_6$ is $32$, and its seven alternating extrema prove the bound by subtraction and the degree-five zero count. In $r$ that coefficient is $\lVert d\rVert^2$, so $D=\lVert d\rVert\le0.00004$. For every positive Chebyshev index the cosine integral gives coefficient at most $2\epsilon$. Reading the $t^4$ and $t^2$ coefficients of $T_2,T_4,T_6$ gives

$$
 |\lVert c\rVert^2+2b\cdot d|\le112\epsilon,\qquad
 |\lVert b\rVert^2+2a\cdot c|\le56\epsilon .
$$

Since $\lVert a\rVert\le\sqrt{1+\epsilon}$, if $B=\lVert b\rVert\ge0.070$ these imply

$$
 (B^2-56\epsilon)^2\le4(1+\epsilon)(2BD+112\epsilon).
$$

At $B=0.070$ the left side exceeds $0.00002399$, while the right side is less than $0.00002243$. For $B\ge0.070$ the derivative of the left side is at least $4(0.070)(0.070^2-56\epsilon)>0.00137$, while the derivative of the right side is at most $8(1+\epsilon)D<0.000321$. This rules out $B\ge0.070$. Finally $\lVert p(1)-p(-1)\rVert=2\lVert b+d\rVert<0.14008$. Affine changes of the time parameter preserve the bound.

## 2. Two physical material tangents

At the actual physical equator of R1732 the angular derivative of the two endpoint positions is

$$
 F_{\pm,q}=e_q\mp k\sin(2q)e_r,\qquad k=\tfrac32 e=0.498.
$$

Choose $q_1=\pi/4$ and $q_2=3\pi/4$. Both true speeds are $\sqrt{1+k^2}$. The usual angle in $[0,\pi]$ between the two specified oriented unit tangents equals $\pi/2-2\arctan k$ at one endpoint and $\pi/2+2\arctan k$ at the other. This difference is unchanged by arbitrary independent endpoint rigid placements, including reflections. The spherical triangle inequality implies at least one corresponding unit tangent changes by angle at least $2\arctan k$. Its endpoint chord is at least

$$
 2\sin(\arctan k)=\frac{2k}{\sqrt{1+k^2}}>0.89.
$$

Suppose the trajectory of positions is a polynomial of degree at most three in time on each of at most six intervals common to all materials. Its derivative in the material coordinate $q$ is cubic on every interval. The polynomial coefficients inherit spatial differentiability by interpolation of four time evaluations. Divide that derivative by the fixed physical speed at each of the two selected points. If the relative angular Gram error were always at most $5\cdot10^{-11}$ there, section 1 and the triangle inequality would bound each endpoint tangent chord by $6(0.14008)=0.84048$. This contradicts the invariant pair just computed. Continuity at the interval endpoints suffices. No control of a separate curvature or Gauss residual enters this estimate.

In particular, the physical degree-three time curve below cannot be brought to the requested final precision solely by increasing the accuracy of the same six spatial fits or of their evaluation. The bound concerns continuously controlled time. Measurements at a finite list of phases alone do not imply its hypothesis.

## 3. One pole-regular material position for the full sphere

A new four-word budget uses a single material position, without joining independently developed frames. In the northern material cylinder write $t_0=\tanh(Bx)$ and $w=\operatorname{sech}(Bx)$. The horizontal Cartesian component is complex. Its correction is a real linear combination of odd signed harmonics $e^{imq}$ multiplied by cubic splines in $t_0^2$ and by

$$
 h_m(x)=\left[\frac{(1+c)w^2}{w^2+c}\right]^{|m|/2},\qquad c=1/16.
$$

For the vertical component use $t_0 h_m(x)\cos(mq)$ with nonnegative even $m$. Reflect across the equator using even horizontal and odd vertical parity. In a physical polar chart with radius $\exp(-Bx)$, $h_m$ is that radius to order $|m|$ times a smooth even radial factor. Each spline has a polynomial germ at the pole and three-fold interior continuity counting value, first and second derivatives at simple knots. Hence the correction is spatially $C^2$ on the sphere. The two exact analytic endpoint fields supply the base position $X+(1-2t)eY$. A linear constraint freezes the difference of the two material axial spans at its true interpolated value. It is obtained by summing the coefficients at the waist for horizontal modes $m=3\bmod4$. The full finite movie uses one cubic coefficient spline through seven times.

The initial strain and second-order diagnostic use the same actual reference position $F_+$ and its actual metric throughout the material surface. At $F(t)=F_++tV+t^2Z+O(t^3)$ the two equations tested are

$$
 dF_+^{T}dV+dV^{T}dF_+=0,\qquad
 dF_+^{T}dZ+dZ^{T}dF_++dV^{T}dV=0.
$$

The second diagnostic uses the actual fitted first field, including its residual. It provides no necessary obstruction for all smooth first fields. The known nonrigid rotational-mother field $Y$ gives independent analytic first-strain calibration below $3\cdot10^{-16}$ on all four input meshes. Each finite phase fits the actual three Gram components of one position as well as sampled curvature and weighted support protection. Both fixed endpoint metrics and both freely tested meridian perturbations preserve the same material coordinate system. Moving the meridian requires a fresh endpoint reach proof for the changed object.

The fine physical-2 input selected an additional $-0.044\,t_1^3(1-t_1^2)^2(2t_1^2-1)$ in its mother function, with $t_1=\tanh x$. At half time the three independent Gram discrepancies were approximately $0.00250149,0.00186387,0.00193198$. The sampled curvature was $2.91092$ and the sampled weighted support was $0.94808$. At the interleaved time $0.61$ the largest Gram discrepancy was $0.0163844$. The other original words similarly missed one ppm. These are diagnostics of actual closed material position maps. The required all-time metric, embedding and quantitative reach remain unverified for the intervening maps. The accompanying note retains the inputs, all finite budgets and outputs.

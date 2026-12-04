# Two monotone families recover the entire physical endpoint set for a meridian with variable curvature limits

Take physical arc length s in [0,R], an initial heading zero, and a terminal angle 0<Θ<π. Let 0≤l≤u be integrable bounds on the signed meridional curvature. Write A(s)=∫₀ˢ l, B(s)=∫₀ˢ u and assume A(R)≤Θ≤B(R). An admissible heading θ is absolutely continuous with these two terminal angles and l≤θ′≤u almost everywhere. Its actual planar displacement is X=∫₀ᴿ(cos θ,sin θ)ds. The following two scalar extremal profiles give a necessary and sufficient test for a specified X. They also give a curve attaining it.

Put
$$
L(s)=\max\{A(s),\Theta-B(R)+B(s)\},\qquad
U(s)=\min\{B(s),\Theta-A(R)+A(s)\}.
$$
These are themselves admissible. They bound every heading pointwise. Define clip(q,d,e)=min(e,max(d,q)). Use the two families
$$
\begin{split}
\theta^+_a &= A+\operatorname{clip}(a,L-A,U-A),
&0\le a\le\Theta-A(R),\\
\theta^-_b &= B+\operatorname{clip}(b,L-B,U-B),
&\Theta-B(R)\le b\le0 .
\end{split}                                                     \tag{1}
$$
Each profile is a pointwise median of three admissible-rate functions. Clipping preserves the interval of derivatives almost everywhere, and the envelopes impose the exact end angles. Each family increases pointwise and continuously from L to U as its parameter increases.

Let c=Θ/2, e=(cos c,sin c), and t=(−sin c,cos c). For any heading define F(θ)=t·X=∫sin(θ−c) and G(θ)=e·X=∫cos(θ−c). Given the target D, first require F(L)≤t·D≤F(U). Select a and b in (1) so that both profiles have F=t·D. If a parameter has more than one solution, pointwise monotonicity and strict increase of the sine on [−c,c] imply the corresponding continuous headings are equal. The remaining necessary and sufficient test is
$$
               G(\theta^-_b)\le e\cdot D\le G(\theta^+_a).       \tag{2}
$$

To prove necessity, θ−A is nondecreasing for any admissible heading. In (1) the clamped offset θ⁺−A agrees first with the upper envelope, next with a constant, and finally with the lower envelope, allowing empty pieces. Therefore θ⁺−θ is nonnegative before a crossing and nonpositive afterwards. For θ⁻ use θ−B nonincreasing to obtain the reverse crossing. All headings are nondecreasing. Write g=sin(θ−c) and h(g)=√(1−g²), a strictly concave function with finite derivative on this interval. At a crossing with common value g₀, both functions lie below g₀ before the crossing and above it afterwards. The decreasing derivative of h gives h(g⁺)−h(g)≥h′(g₀)(g⁺−g) on both sides. The integral on the right is zero by equality of F. Reversing the crossing proves the lower bound. Equal headings and intervals of equality are included by continuity.

For sufficiency use z,λ in [0,1] and take the pointwise convex combination
$$
 \theta_{\lambda,z}=(1-\lambda)\theta^+_{z(\Theta-A(R))}
                +\lambda\theta^-_{(1-z)(\Theta-B(R))}.             \tag{3}
$$
This is an admissible heading, with endpoint position given by integrating its own sine and cosine. For each λ, select z so that F(θ)=t·D. The selected heading is unique even on a flat part of the z map, by the preceding pointwise comparison. It varies continuously with λ in the uniform topology: every subsequence of selecting parameters has a convergent subsubsequence and any resulting limit gives the same heading at the limiting λ. Its G therefore attains every value between the endpoints in (2). This argument establishes actual reachability without assuming that every point in a convex hull of displacement vectors is attainable.

If A(R)=B(R), or Θ equals one of those extremes, the heading is uniquely fixed by the integral and the construction reduces to testing its single displacement. Open end collars may be prescribed by setting l=u there, including a variable terminal approach to zero curvature. The curve is recovered in its original physical arc parameter. For two registered positive polar mirrors and an independently specified radial curvature K≥0, the physical budget M gives l≥K/M and u≤M. The two pole curvatures must have product K(0), and the terminal ratios K/θᵢ′ must have the actual two circumferential limits. These collar conditions can be imposed before applying the construction to each mirror.

**Smooth realization for a strict interior target.** Suppose l,u are smooth on [0,R], agree on the two prescribed end collars, A(R)<Θ<B(R), and both the F bounds and the two inequalities in (2) are strict. Then at least one smooth heading meets the exact same spatial displacement and agrees with the prescribed collar headings. Here are details accounting for both coordinates. First, any admissible heading is uniformly approximable by smooth admissible headings with the same terminal angle. Write θ′=l+(u−l)q with 0≤q≤1. Approximate q in the finite weighted measure (u−l)ds by smooth functions in [0,1], for instance by extending and mollifying followed by a smooth truncation into [0,1]. Correct the small mismatch in ∫(u−l)q by convex mixing with the constant 0 or 1. The strict total mass leaves room for either correction. The corrected derivative stays smooth, and on each fixed collar it equals the prescribed one.

The boundary of the parameter square in (3) avoids the target. At z=0 and z=1 the first coordinate has strictly opposite signs after subtracting t·D. On the λ=0 and λ=1 edges, wherever the first coordinate vanishes the second is respectively strictly above and strictly below the target. The boundary map has nonzero degree: deform the second component linearly to 1−2λ on the two edges, with any continuous interpolation in the square. No boundary zero is introduced. Then deform the first component linearly to 2z−1. This gives the degree of an affine isomorphism of the square. Approximate (3) uniformly by a continuous family of smooth admissible headings. One explicit construction triangulates the parameter square, approximates the heading at every vertex as above and extends by barycentric combinations on each triangle. The displacement map changes uniformly by at most R times the uniform heading error. For a sufficiently close approximation the boundary degree remains nonzero. Some smooth member attains both target coordinates exactly. Additional whole-latitude frame constraints and the existence of a closed spatial surface require their own checks.

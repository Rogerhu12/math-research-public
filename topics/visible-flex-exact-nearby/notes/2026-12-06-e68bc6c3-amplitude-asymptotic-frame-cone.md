# A vertical frame and radial normal cone over every point of the sign-changing characteristic annulus

Use the actual initial material coordinate, the fixed R436 cut \(t_*=14901177/500000000\), and \(0\leq\chi\leq.030\) from [the sign-changing collar](2026-12-06-e68bc6c3-amplitude-asymptotic-characteristic-crossing.md). The unperturbed bracketed donor has throughout this whole collar
\[
 U_z>.7778,\qquad |V_z|<.300,\qquad N_z>.4264.
\]
A sufficiently small, fixed R435 grip insertion and the fixed joining layers preserve \(U_z>.777,\ |V_z|<.301,\ N_z>.425\). On this same closed annulus the cylindrical radius is greater than \(1.16\) and \(-N\cdot e_\rho>.409\). In particular these new points pass the ascending low-height part of the R441 witness gate. For \(O=(0,0,h)\), \(h\geq1.78\), they satisfy \(-N\cdot(F-O)>.474\).

## The entrance and the characteristic-frame equations

The former R443 fixed-angular frame evolution is clipped at the specified rational material time. Its time intervals are ordered chronologically; if a slab substep has start \(a\) and width \(d\), it is skipped when its rightward remainder \(t_*-a\) is nonpositive, and otherwise has width \(\min(d,t_*-a)\). The other computations use the R443 interval source unchanged. The original 1024 angular boxes cover closed angular cells centered at \(2\pi i/1024\) in \(\phi=4\theta\). The enclosed entrance component ranges, with outward rounding here, are \(U_z\in(.78666742,.89447120)\), \(|V_z|<.29951413\), and \(N_z\in(.42646433,.61685383)\). The actual triples per material-angle cell are retained in the second verification.

Write \({\cal F}=(U_z,V_z,N_z)\). For \(a=(a_0,a_1,a_2)\), set
\[
 {\cal A}(a){\cal F}=(a_0V_z+a_1N_z,\,-a_0U_z+a_2N_z,\,-a_1U_z-a_2V_z).
\]
In the original two characteristic coordinates used in the collar proof let
\[
 a=(-r u\sin\beta,\ r\kappa\sin\beta,\ r q_r\cos\beta),\qquad
 b=(-v u\sin\alpha,\ -v\kappa\sin\alpha,\ -v q_r\cos\alpha).
\]
Then \({\cal F}_\xi={\cal A}(a){\cal F}\) and \({\cal F}_{-\eta}={\cal A}(b){\cal F}\). Indeed \(U_\tau=SN,\ V_\tau=PN,\ U_\theta=uV+PN,\ V_\theta=-uU+QN\). Substitution of \((\partial_\xi\chi,\partial_\xi\theta)=r(\cos\beta,-\sin\beta)\), \(d\chi=c\,d\tau\), and the trigonometric reconstruction for \(S,P,Q\) gives the first equation, including the cancellations of the two coefficients of \(N\) to \(r\kappa\sin\beta,rq_r\cos\beta\). Substitution on \(-\eta\) gives the second one. These equations continue smoothly at both zeros of \(\cos\alpha\cos\beta\).

The second verifier merges four adjacent R450 entrance angular boxes at a time, keeping their original nonuniform physical-label widths. It includes all intersecting old frame angular cells, with indices \(\lfloor1024 j/65536+1/2\rfloor\) through the same formula at the right endpoint in the input fine labels. On each triangular or rectangular cell, the R450 semilinear integral enclosure controls the coefficients. Each frame component is initially bounded by \([-1,1]\). If \(E\) contains the whole frame on the cell, then intersect \(E\) with the two integral enclosures from the left and bottom edges, using \([0,h_x]{\cal A}(a)E\) and \([0,h_y]{\cal A}(b)E\). Three intersections improve the bounds. A whole outgoing edge uses the full increment normal to its starting edge on rectangles and the inclusive increment on the initial diagonal triangles. This also proves coverage when an individual physical point has \(Q=0\). Level 83 has every outer cell edge above \(\chi=.03045402525\). The extrema accumulated over every entire cell meeting \(0\leq\chi\leq.030\) are printed below.

The scalar interval operations use IEEE binary64 addition, multiplication and division. They enclose results on both sides with \(2^{-38}\), rejecting a rounded interval outside \([-4096,4096]\). In this checked range one real binary64 operation and the final enlargement rounding together have error below \(2^{-39}\). A square-root proposed by the runtime is accepted only after its interval endpoints pass the squared enclosure tests. The input dyadics of scale \(2^{40}\) are exactly representable. Trigonometric Taylor remainders on \(|\chi|\leq .3\) are enclosed by \(2.4\cdot10^{-10}\) on each side. The remaining rough-box extra padding has no sign implications and is accepted only after the interval integral maps into that box. The threshold used for collecting cells is strictly above \(3/100\), and the coverage test uses the same larger threshold.

## Radial direction and support

Every horizontally projected collar circle is strictly convex and contains the orbit of its points under rotations by \(\pi/2\). For a boundary point with polar angle differing by \(\delta\) from the angle of its outward planar supporting normal, support comparison with the other three orbit points gives \(\cos\delta\geq1/\sqrt2\) and \(|\sin\delta|\leq1/\sqrt2\). With \(t\) the unit projected angular tangent, \(\nu\) the unit exterior planar normal, and \(d_h=\sqrt{1-V_z^2}\), the adapted frame satisfies
\[
 -N_h=(U_z\nu+N_zV_z t)/d_h.
\]
Orthonormality gives \(|N_z V_z|\leq(1-U_z^2)/2\). The numerator of the radial component is positive, so
\[
 -N\cdot e_\rho\ \geq\ {U_z-(1-U_z^2)/2\over\sqrt2}>.409.
\]
The true nested old shoulder contains the fourfold orbit of the old wide point with horizontal radius greater than \(1.644\). Its convex hull contains the centered disk of radius \(1.644/\sqrt2>1.162\). The small real perturbations preserve the weaker strict inequality \(\rho>1.16\). The old flat top lies below \(1.56\), the former negative section and thin joins add less than \(.060\) in length, and this characteristic annulus adds less than \(1.64\cdot.070<.115\). Hence \(z<1.74\), and
\[
 -N\cdot(F-O)=\rho(-N\cdot e_\rho)+(h-z)N_z>1.16(.409)>.474 .
\]

## Replay

From this notes directory, use the physical angular table produced by the earlier R450 input generator. The two additional sources are [the rational-time entrance](2026-12-06-e68bc6c3-amplitude-asymptotic-frame-input.mjs) and [the complete characteristic frame observer](2026-12-06-e68bc6c3-amplitude-asymptotic-frame-gate.mjs).

~~~sh
node 2026-12-06-e68bc6c3-amplitude-asymptotic-frame-input.mjs /tmp/frame-cut.dat
node 2026-12-06-e68bc6c3-amplitude-asymptotic-frame-gate.mjs /tmp/characteristic-boxes.dat /tmp/frame-cut.dat
~~~

The two input table SHA256 digests are respectively 5ccc0b48089e51847db8ba14eb60758e0f042c13080361fde83f9e360e136c1e (characteristics) and 2f81380efc19535582a132ae2832d8e73d1b6fbfedbff5e761a6320f593fbb9d (frame). The full checked output from the core, from those inputs, was

~~~json
{"N":1024,"level":83,"low":0.030454025250849132,"loU":0.7778690088999772,"hiV":0.299670683802538,"loN":0.4264643370916019}
~~~

The central connecting annulus to the twisted waist, its curvature and its support still require their own full solution.

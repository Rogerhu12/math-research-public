# An antipodal chord excludes the long original shoulders at the waist's focal radius

Consider the actual mild near-stadium waist with \(b=0.30\), maximum curvature \(k=25/8\), and cylinder half-height \(h=0.01\). Retain its two registered reflected shoulders on \(p(t)=1+0.07t^4\), the upper and lower height reflection, and the half-period waist symmetry. Any closed \(C^2\) embedding containing these physical pieces through \(t=0.83\) has diameter strictly greater than 3.2 and reach at most 0.32. Consequently it cannot have reach at least one tenth of its own diameter. The remote caps are arbitrary. The same conclusion holds if a candidate merely contains the two identified spatial points and the unchanged high-curvature waist patch.

The initial long-axis tip is \((A,0,h)\) with \(A>1.36\). Indeed the unsmoothed tip is \(0.32+(1/b-0.32)\sin(51\pi/452)\), and the angular convolution changes this coordinate by at most \((25/8-b)0.04^2/2=0.00226\). The bound \(\sin(51\pi/452)>0.346\) gives the claimed strict lower bound. The high-curvature input remains constant on each side of that tip for material arclength greater than 0.348. See [the true waist and its smooth near-stadium construction](R938-a-thick-closed-comparison-with-two-exact-negative-shoulders-and-waist-curvature-at-least-point-three.md) and the [extremal fronts](R938-exact-extremal-fronts-and-a-short-physical-shoulder-that-consumes-the-circular-inlet.md).

The angular distance consumed from each high-plateau endpoint by time \(t\) is
\[
   J_k(t)=\int_0^t \frac{v\sqrt{0.84/p(v)}}{\sqrt{k^2-p'(v)^2}}\,dv .
\]
Since \(p'(0.90)=0.20412\) and \(p\ge1\), one has \(J_k(0.90)\le\sqrt{0.84}(0.90)^2/[2\sqrt{k^2-0.20412^2}]<0.121\). The true long-axis meridian is therefore still inside the exact constant-curvature fan at \(t=0.83\). To see its position, the circular arc in each horizontal plane has the same center and polar angle as at the waist, and its radius is \(p(t)/k\). The arclength condition on a fixed polar ray gives the increasing height derivative \(\sqrt{1-(p'/k)^2}\). This is the actual fan of the preceding characteristic solution on the given domain of dependence. The upper tip is
\[
 x(t)=A+\frac{0.07t^4}{k},\qquad
 z(t)=h+\int_0^t\sqrt{1-(0.28v^3/k)^2}\,dv.
\]
At \(t=0.83\) the first coordinate exceeds 1.37 and the height exceeds \(0.84-(0.28/k)^2(0.83)^7/7>0.839\). Here \(\sqrt{1-y}\ge1-y\) for \(0\le y\le1\). The opposed tip on the reflected lower shoulder is \((-x,0,-z)\), so
\[
 D^2\ \ge\ 4(x^2+z^2)>4(1.37^2+0.839^2)>3.2^2 .
\]
The unchanged waist contains a circular cylindrical patch of radius \(1/k=0.32\). In its circular tangent direction the two-point normal-chord ratio on that patch is exactly 0.32. The reach of the full closed surface is at most that ratio by the normal-ball inequality. Thus \(\operatorname{reach}<0.1D\). The argument uses the fixed physical fans; it places no obstruction on another realization of the same abstract metric with different extrinsic shoulder data. It also leaves the short shoulder at \(t=0.10\) available.

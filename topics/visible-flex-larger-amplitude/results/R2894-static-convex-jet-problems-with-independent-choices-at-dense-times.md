# R2894. Static convex first-jet problems with independent choices at dense times

**First jets suffice, with no continuity condition on the solutions of the individual convex problems.** Use the R2151 material sphere $M$, movie $F$, induced initial metric $g$ and $X=F_0$. Take $\tau=10^{-11}$ and $R=.33066$. Supply a continuous unit field $\nu(t,p)$ with continuous spatial derivative satisfying
$$
 \nu_0=n_X,\qquad |d\nu_t|_{g,\mathrm{op}}\le3.024 .
$$
The actual R2151 normals qualify by R2245 and R2292. Supply also continuous centers $c_t(p,v)$ on $g$-unit directions, with $c_0=dXv$. One can take $c_t=dF_tv$.

Here is a sufficient system of **finite convex problems on fixed material samples**, one time at a time. Use any nested finite sets dense in $M$ in the limit. Allow any common finite $L$ and $0<a<\tau$. Require feasibility on every set at every time in a dense subset of $[0,1]$. At a sampled $p$ the variables are the actual position $z_p$ and a $3\times3$ matrix $A_p$.
$$
\begin{aligned}
 |z_p-F_t(p)|&\le .000137,\qquad A_p n_X(p)=0,\qquad \nu_t(p)^T A_p=0,\\
 w&=A_p\,dX_p v,\qquad |w|^2\le1+a,\qquad 2c_t(p,v)\cdot w-|c_t(p,v)|^2\ge1-a,\\
 |A_q-A_p|&\le L|\Delta X|,\qquad
 |z_q-z_p-A_p\Delta X|\le L|\Delta X|^2 .
\end{aligned}
$$
Use operator norms, all pairs and $\Delta X=X(q)-X(p)$. Take increasingly dense nested finite direction sets at each retained point. It suffices separately at each time to have solutions for unbounded levels. There is no requirement to extend earlier solutions.

These conditions imply a movie continuous in spatial $C^2$ from the **exact** $X$, with full relative error below $\tau$, reach at least $R$ throughout and both displacements above $.66351,.06521$ respectively. They allow different displacements on every sheet of a given Gauss direction. For the indicated centers $dF_t$ the limit differentials must be within $\sqrt{2a}$ of $dF_t$ on unit vectors, so this specific choice can be restrictive.

**From the arrays.** At any given real time take levels tending to infinity at tested times tending to that time. For each fixed retained point, two independent tested directions eventually bound its full matrix since it kills the initial normal. Diagonal compactness and the last line give a Lipschitz extension of $A$ and a continuous extension of $z$ to all of $M$. The Taylor inequality gives $dz=A\,dX$, hence $z$ is $C^{1,1}$ with uniform bounds in fixed relatively compact charts. All directions satisfy the middle line. It gives $|w|^2\ge1-a$ by adding $|w-c|^2$. Use $X$ itself at zero, increasing $L$ if necessary. The initial Taylor estimates follow in local coordinates by compact $C^2$ embedding and away from the diagonal by compactness.

**The gluing issue.** At a uniform mesh of times select any of these maps, and take linear interpolation $Y$ in time. Write $o(1)$ for uniform errors as mesh size tends to zero. Both metric inequalities persist with $a+o(1)$ by convexity and uniform continuity of $c$. The position price is $.000137+o(1)$. Also $\nu_t\cdot dY=o(1)$. Thus up to sign the normal of $Y$ differs by $o(1)$ from $\nu_t$. At each selected time $s$, differentiation almost everywhere gives
$$
 \nu_s\cdot D^2 z_s[v,v]=-d\nu_s(v)\cdot dz_s(v).
$$
For $g$-unit $v$ the absolute value is at most $3.024\sqrt{1+a}$. Replacing $\nu_s$ on the left by $\nu_t$ costs $o(1)$, even for arbitrarily varying choices, by the common Hessian bound. Interpolating gives the same signed bounds up to $o(1)$.

Smooth the finitely many maps spatially by convolution on a fixed chart cover with a smooth partition. Retain $X$ unchanged. Interpolate as before. The maps and derivatives change uniformly by $o(1)$ as the smoothing radius tends to zero. The contracted Hessian bound persists. In each chart move $\nu_t$ and the normalization of $v$ inside the averages by uniform continuity and bounded Hessians. On changing charts the extra term is a bounded coefficient times $\nu_t\cdot dY=o(1)$. Terms differentiating the partition cancel up to $o(1)$ by the uniform first-jet approximation and the partition sum. Equivalently one can use a fixed smooth connection throughout. Replacing $\nu_t$ by the final normal up to sign costs another $o(1)$ by bounded Hessians. Hence the absolute curvatures are at most
$$
 \frac{3.024\sqrt{1+a}+o(1)}{1-a-o(1)}<1/R.
$$
Choose both scales small enough to retain the target error and position cost below $.000138$.

**All chords.** For material distance $s\ge1.038$, the old image chord is at least $L_{.3308}(\sqrt{1-4.338\cdot10^{-9}}\,s)$ by R2811. The clipped sine argument differs from $\pi/2$ by less than $.002$. Thus the new chord exceeds $.6616(1-.002^2/2)-.000276>2R$. For shorter pairs the new intrinsic distance $\ell$ is below $\sqrt{1+\tau}\,1.038<\pi R$. A minimizing material geodesic for the new metric maps to a unit-speed curve with curvature below $1/R$. Project its velocity onto the midpoint tangent and integrate the lower bound $\cos(|u-\ell/2|/R)$ to obtain chord at least $2R\sin(\ell/(2R))$. This proves injectivity and the R2811 reach criterion. Apply the R2151 endpoint margins with the position allowance. The calculation is a reduction to static constraints, leaving the choice of feasible fields and numerical refinements open.

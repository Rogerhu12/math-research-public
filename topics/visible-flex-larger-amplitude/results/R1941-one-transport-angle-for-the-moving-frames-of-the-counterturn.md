# R1941 A common parallel-transport angle from hard tangent frames

Suppose two material labels have an upper bound $U<\pi r$ on their intrinsic distance in a common metric. For every spatial $C^2$ isometric realization with reach at least $r$ we give two restrictions on the **same angle** between their prescribed frames. In particular one may use the short chord of a single realization to limit even a later pair of planes whose positions have yet to be chosen. This excludes a range of short central flats in the counterturn construction without using the later chord.

## One material segment

Choose one unit speed minimizing geodesic in the material metric, of length $\ell\le U$. Any realization carries this segment to a minimizing geodesic. The parallel transport along the chosen segment is the same material map at every time. No comparison of transports along different minimizing paths is asserted. A spatial $C^2$ immersion gives a $C^1$ first form. The Euler equation for a minimizing constant-speed path first gives continuous derivatives of its momenta, hence a $C^2$ path, and the parallel frame solves a linear ODE with continuous coefficients. No stronger metric regularity is needed here.

Let $E_i,E_j$ be the $3\times2$ images of the prescribed oriented material orthonormal frames, $N_i,N_j$ their oriented normals, $W=F_j-F_i$ and $R_\beta$ the planar rotation through $\beta$. The transported frame begins at $E_i$ and ends at $E_jR_\beta$. In any realization along the segment write $T=F'$, $E'=Nk^\top$. Then
$$
 |T|=1,\qquad T\cdot N=0,\qquad |k|\le 1/r .
$$
The last bound follows from the shape operator. A short chord $d<2r$ in any one realization permits $U=2r\arcsin(d/(2r))$ by the reach chord-arc inequality used in R1897. Other intrinsic upper bounds can be substituted.

### A matrix inequality

Put $\Delta=E_jR_\beta-E_i$. Integrating the three columns $[T,E']$ and applying Cauchy-Schwarz to their linear combinations gives
$$
 [W,\Delta]^\top[W,\Delta]\preceq
 \ell\,{\rm diag}\left(\ell,\int kk^\top ds\right).
$$
The Schur complement and the trace give
$$
 |\Delta|_F^2+\frac{|\Delta^\top W|^2}{\ell^2-|W|^2}
 \le\ell^2/r^2 .
$$
If $\ell=|W|$ one must have $\Delta^\top W=0$, and the bound on the Frobenius norm alone still holds. In fact the geodesic is then a straight segment. Enlarging $\ell$ to $U$ gives a necessary inequality. For $\sigma=U^2-|W|^2>0$, set
$$
 B=E_i^\top E_j,\quad p=E_i^\top W,\quad x=E_j^\top W,
 \qquad D=\sigma B+px^\top.
$$
In scalar form,
$$
 (D_{11}+D_{22})\cos\beta+(D_{12}-D_{21})\sin\beta
 \ \ge\ \tfrac12[(4-U^2/r^2)\sigma+|p|^2+|x|^2].
$$
This is a circular arc test, possibly full or empty. If $|W|>U$ the length test has already failed.

### A spin inequality using no positions in the tested realization

Use the full oriented parallel frame $[E,N]$ relative to its starting position. Lift its rotations to unit quaternions starting at 1. The body angular velocity has no third component and has magnitude $|k|$. The spherical speed of the lift is $|k|/2$. Its terminal scalar component is positive since $U<\pi r$. Let
$$
 a=U/(2r),\qquad c=\sqrt{(1+N_i\cdot N_j)/2},\qquad
 \beta_0=\operatorname{atan2}(B_{12}-B_{21},B_{11}+B_{22}).
$$
Antipodal normals are already impossible since the normal travels length less than $\pi$. If $b$ is the signed principal difference $\beta-\beta_0$, the terminal quaternion has
$$
 q_0+i q_3=c\exp(ib/2).
$$
Indeed the top left rotation block is $BR_\beta$ and the trace of that block plus $i$ times its lower-left minus upper-right entry equals $2(q_0+iq_3)^2$. The positive scalar fixes the square root.

Multiply the lifted curve on the right by $\exp(\pm\mathbf k e s/\ell)$ where $\mathbf k$ is the third imaginary unit. This rotates the horizontal velocity within its plane and adds a vertical speed $e/\ell$. Either new path has length at most $\sqrt{a^2+e^2}$. For $0\le e\le\pi/2$ this is less than $\pi$, so its terminal scalar is at least $\cos\sqrt{a^2+e^2}$. Taking the smaller scalar gives
$$
 c\cos(e+|b|/2)\ge\cos\sqrt{a^2+e^2}.
$$
In particular $|b|\le\pi-\sqrt{\pi^2-4a^2}$ by choosing the right side zero. Intersect all these arcs and the matrix arcs over time. Pairwise overlap is only a necessary test for a common angle on a circle.

## Short central flats cannot work, even with the next two positions free

Use the upright R1925 meridian data with a changed central flat $0<m_0\le .06$. Both outward arms along $+x,-y$ have length $s=1.16$ from the same pole to the chosen labels. Their unit circles at this station turn through $\gamma=s-m_0$. The available circle angle is $\arccos((5.09/2-\pi/4-m_0)/(6.14-\pi/2-m_0))>1.16$, so both labels are strictly on these circles. Take the outward material unit tangents first and the positive orthogonal tangents second. At a phase with inclinations $\alpha,\lambda$ these give
$$
 E_i=[(\cos\alpha,0,-\sin\alpha),(0,1,0)],\qquad
 E_j=[(0,-\cos\lambda,-\sin\lambda),(1,0,0)] .
$$
At the upright phase $\alpha=\lambda=\gamma$. Require only that at a second phase one arm be flat there and the other inclination have magnitude less than $\pi$. That makes the second centre $\beta_0=\pi/2$ wherever a realization is possible. This includes both counterturn extrema, since the long terminal plateau on one of the two axes covers the chosen station. We do not prescribe the second chord.

Use $r=.996$. For the counterturns retaining the original initial flat ends this is forced by the problem's diameter ratio. The upper outer short-axis flat end and its lower rotated mate have vertical normals, opposite in sign, and horizontal separation $\sqrt2 M$. The two interior balls of radius $\rho=D_0/10$ imply
$$
 8\rho\ge\sqrt{2M^2+4(H+1-\rho)^2}.
$$
With the initial data $M>1.64,\ H>3.811$ this fails for $\rho\le .996$. These bounds follow from the R1925 endpoint formulas with $m=.006$, $\delta=0$, by bracketing the short-root height between $T=.50$ and $.55$. In detail put $D=L-\pi-a_{\rm arm}-O$ where $a_{\rm arm}=\arccos(-.67)$. The height equation reads $H=Z+2+(D+2T)\tan(T/2)$. Substitution gives $3.8121<H<3.8124$ from the long side, right side below $3.812$ at $.50$ and above $3.813$ at $.55$. On the positive straight branch the height derivative is the straight length $b_{\rm arm}$ and $M'=-b_{\rm arm}\tan(T/2)$. Even $M(.55)>1.64$. Ball statements at reach follow by taking the limit from smaller radii.

At the upright phase the chord is $\sqrt2(m_0+\sin\gamma)$. It increases with $m_0$. Consequently
$$
 a\le\arcsin\frac{\sqrt2(.06+\sin1.10)}{1.992}<.744,
 \qquad c\le\sqrt{(1+\cos^2 1.10)/2}<.777 .
$$
The gap of the two arc centres is
$$
 \arctan\frac{\sin^2\gamma}{2\cos\gamma}>.71 .
$$
Use $e=.55$ upright. The right side of the spin inequality exceeds $.600$ and $\arccos(.600/.777)<.70$, so the first half-width is below $.30$. At the other phase choose $e=1.38$. Now $\sqrt{a^2+e^2}<\pi/2$, so the half-width is less than $\pi-2.76<.382$. The two widths cannot cover the gap. All bounds are strict, so the contradiction persists under sufficiently small changes of the prescribed positions and tangent frames and applies to close smooth realizations. It requires genuine material frames and a common first form.

## Test on the eight openings

Run 48779994102, job 149965614297, used the ideal belt and arm formulas at 23 equally spaced phases $-.67\le k\le.67$. There are 251 stations per arm and $241\times10$ belt positions in a facing sector. The common frame on the belt starts with $F_X$. On the arms the first column is the unit meridian tangent directed from the pole towards the belt. The mirror copy has its second column sign corrected. The upper representative sectors, including adjacent and opposite arms, cover the eight face types by reflections, exchange of axes and the lower rotation. Sampling retains pairs whose smallest sampled distance is between .13 and $2r-10^{-6}$, with $r=.996$. The observed circular-arc conflicts are pairwise checks using twelve spin choices between zero and $\pi/2$. The other two schedules keep the same terminal configuration. They use respectively

* $m=.006$ and $\delta=.84q$ through $.25$, then a linear decrease to zero at $.40$ with zero beyond,
* $m=.046-.04q/.67$ and $\delta=0$.

| Schedule and adjacent arms | Retained pairs | Chord failures | Matrix flags | Spin flags | Mixed arc flags |
| --- | ---: | ---: | ---: | ---: | ---: |
| R1925 | 7119 | 0 | 0 | 0 | 0 |
| First short flat | 9813 | 7209 | 7167 | 2213 | 5824 |
| Second short flat | 9585 | 6274 | 6284 | 683 | 4826 |

All three schedules had 33034 retained belt-to-arm pairs each. The opposite-arm counts were 4216, 4961 and 4798 respectively. Neither group gave flags on this grid. The code divides each slack by $\min(1,U)^2$ and reports values below $-10^{-8}$. For an already failed chord it continues with $\sigma$ clamped to zero. A matrix impossibility receives a negative width. Thus the flags are diagnostic counts and cannot be added as independent exclusions. The second short-flat row has more matrix flags than chord failures. The real R1925 schedule survives this finite screening. It still needs the whole face metrics.

Artifact 16520990438 contains `angles.json` with SHA256 `ea885a786b5d8a821372b74795a8f9b48c5e5c0ae06a32039faa843953154a1b`. Restore both Python sources from the [manifest](../notes/r1941-124.json) with the R1839 workflow-source loader.

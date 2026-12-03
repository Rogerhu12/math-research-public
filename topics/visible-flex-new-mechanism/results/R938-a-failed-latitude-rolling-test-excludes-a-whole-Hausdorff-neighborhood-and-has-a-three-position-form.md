# A failed latitude rolling test excludes a whole Hausdorff neighborhood and has a three-position form

Let $\Gamma\subset\mathbb R^3$ be a regular simple closed $C^2$ curve. Fix $r>0$ and write $B=1/r$. Consider any closed embedded oriented $C^2$ spheres with reach at least $r$, each carrying its own intrinsic metric
$$
 d\rho^2+p(\rho)^2du^2,\qquad u\in\mathbb R/(2\pi\mathbb Z).
$$
Here $\rho$ runs between two regular poles, $p>0$ between them, $p=0$ at each pole, and the inward endpoint slopes have absolute value one. Assume $p\in C^2$ and that the intrinsic Gaussian curvature is $-p''/p$ on the open cylinder. The result applies to exact isometric embeddings of such metrics. The metrics, total meridian lengths and latitude labels may all vary.

**Geometric exclusion.** If regular material latitudes from these spheres converge to $\Gamma$ in Hausdorff distance, then $\Gamma$ has a single continuous unit normal $N$ perpendicular to its unit tangent $e$, and a constant $c$, such that, in arclength $s$,
$$
 V=N\times e,\qquad \Gamma_{ss}=cV+\ell N,\qquad |\ell|\le B.
 \tag{1}
$$
The orientation of $e$ may be chosen either way with a corresponding sign of $c$. For any two points $x_i,x_j$ of $\Gamma$, with $d=x_j-x_i$,
$$
 r^2|N_i-N_j|^2+2r|d\cdot(N_i+N_j)|\le |d|^2 .
 \tag{2}
$$
In particular, if the [finite spatial two-jet test](R938-two-spatial-two-jets-of-a-material-latitude-test-the-global-rolling-radius.md) rules out every common $c$ and every assignment of admissible normals on a finite subset of $\Gamma$, some strictly positive Hausdorff neighborhood of $\Gamma$ contains no such latitude. Neither registration along $\Gamma$ nor convergence of second derivatives is required. The neighborhood size in this implication is qualitative.

First, $|\kappa_i|\le B$ by reach, hence $|p''|\le B^2p$ by the Gauss equation. On every component of $\{p'>0\}$ the derivative of $p'^2-B^2p^2$ is nonpositive. Its value at the left endpoint is at most one, using either the regular pole or $p'=0$. Reverse the meridian for the decreasing components. Thus
$$
 |p'|\le\sqrt{1+B^2p^2}.
 \tag{3}
$$
If a latitude has spatial diameter at least $d_0>0$, either shorter connecting arc has length at most $\pi p$, so $p\ge d_0/\pi$. For its Darboux frame one has $|c|=|p'|/p$, $|\ell|,|m|\le B$, and
$$
 e_s=cV+\ell N,\qquad V_s=-ce+mN,\qquad N_s=-\ell e-m V,\qquad |N_s|\le B.
$$
The last bound uses the operator norm of the shape operator, including its two components along $e$. In particular $|e_s|,|V_s|\le K_0=\sqrt{2B^2+(\pi/d_0)^2}$. No upper bound on $p$ is needed here.

For the asserted sequence take $d_0<\operatorname{diam}\Gamma$ and discard a finite prefix. Extend each latitude periodically by unit arclength to the real line, choosing an arbitrary initial label and its outward normal. Their images are bounded, and the preceding estimates are uniform. On compact intervals, diagonal Arzelà–Ascoli gives $X_j\to Y$ in $C^1$, $N_j\to N$ uniformly, and $c_j\to c$ after extraction. The image of $Y$ is contained in $\Gamma$ and $|Y_s|=1$ on $\mathbb R$. Lifting $Y$ to the arclength parametrization of the regular simple curve $\Gamma$ gives an arclength parameter with derivative everywhere $+1$ or everywhere $-1$. Thus $Y$ traverses all of $\Gamma$ periodically, is $C^2$, and has its ordinary geometric curvature vector. This argument even allows the lengths of the approximating curves to tend to infinity.

On each compact subinterval take a weak-star limit of the uniformly bounded $\ell_j$. Passing in $X_{j,ss}=c_j V_j+\ell_j N_j$ in distributions gives (1), first almost everywhere and then everywhere with $\ell=Y_{ss}\cdot N$ by continuity. The opposite open tangent balls on each approximating sphere give (2) at all pairs of parameters, so the inequality passes to the limit. At two parameters mapping to the same point it forces equality of the normals. The limit normal descends to a single continuous field on $\Gamma$ even when $Y$ makes several traversals. In fact (2) gives $|N_i-N_j|\le |x_i-x_j|/r$. This completes the exclusion by contradiction. The same proof uses only that the approximating latitudes stay in shrinking ambient neighborhoods of $\Gamma$ and have diameters uniformly bounded below.

**Finite test using three positions.** For an actual latitude with angular label $u$ as in its metric, take positions $X_-,X_0,X_+$ at angle increments $\delta_->0$ backwards and $\delta_+>0$ forwards. Put $h_\pm=p\,\delta_\pm$, $h_T=h_-+h_+$ and $a=(h_-^2+h_+^2)/h_T$. Define
$$
 L=\frac{X_+-X_-}{h_T},\qquad
 M=\frac{2}{h_T}\left(\frac{X_+-X_0}{h_+}-\frac{X_0-X_-}{h_-}\right).
$$
There must exist a single pair $(p,c)$ for the entire latitude and orthonormal frames $(e_i,N_i,V_i=N_i\times e_i)$ at all central labels. Each triple satisfies
$$
 |L-e_0|\le K_0a/2,\quad
 |M-cV_0-bN_0|\le (|c|K_0+B^2)a/3
 \quad\hbox{for some }|b|\le B .
 \tag{4}
$$
In particular $|M\cdot V_0-c|\le K_0^2a/3$ and $|M\cdot N_0|\le B+K_0 B a/3$. All pairs of central positions must also satisfy (2). The scalar $b$ can vary between triples. A sharper $K_0=\sqrt{B^2+c^2}$ is valid when testing a given $c$. Formula (4) involves no derivative of any sampled position.

Indeed $L$ is the uniform average of $e$ on $[-h_-,h_+]$, with first absolute moment $a/2$. The second divided difference $M$ is the average of $X_{ss}$ against the positive tent density $2(s+h_-)/(h_T h_-)$ on $[-h_-,0]$ and $2(h_+-s)/(h_T h_+)$ on $[0,h_+]$. Its mass is one and its first absolute moment is $a/3$. Use (1) and the Lipschitz bounds on $N,V$, taking $b$ as the tent average of $\ell$. For the two scalar inequalities compare the varying $V,N$ directly to their central values under the tent integral. Enclosing only the three Cartesian positions and the angle increments therefore gives a conditional finite feasibility problem for unknown shared $p,c$ and the frames. The increments in (4) are those of the *intrinsic angular coordinate* or angles related by a known registration; the preceding Hausdorff corollary has no such requirement.

There are elementary bounds if a finite checker needs a bounded search interval for $p$. Equation (3) gives $|(\sqrt{1+B^2p^2}-1)'|\le B^2 p$ in meridian arclength. Integrating from each pole separately gives
$$
 A_{\mathrm{sphere}}\ge\frac{4\pi}{B^2}(\sqrt{1+B^2p^2}-1).
$$
An upper bound on area thus gives an upper bound on $p$. An upper bound $D_*$ on the spatial diameter also suffices: the signed tube of any width $0<s<r$ has volume $2s A_{\mathrm{sphere}}+8\pi s^3/3$ by the two-sided normal Jacobian and Gauss–Bonnet, and fits inside a ball of radius $D_*+s$. For close adjacent labels at distance $d$, one always has $d\le p\delta$. If $K_0 p\delta\le\pi$, projection of the arc on its middle unit tangent gives $d\ge 2\sin(K_0 p\delta/2)/K_0$. Both inequalities can tighten the tested $p$ interval before (4).

The existing two-generation Cartesian-box calculations certify conditional failures for the prescribed input boxes. A particular spatial reference curve enters the Hausdorff corollary only after proving that its two-jets satisfy the hypotheses of such a failure, or by proving a new obstruction for that curve. No stored sampled map is asserted here to satisfy that extra inclusion. A finite approximate metric bound alone supplies neither exact constant geodesic curvature nor the arclength registration in (4).

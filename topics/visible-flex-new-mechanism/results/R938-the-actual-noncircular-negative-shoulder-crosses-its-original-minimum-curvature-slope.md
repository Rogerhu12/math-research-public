# The genuine noncircular negative shoulder continues beyond its original minimum-curvature slope

**可信度：已证明。** 本文延长同一实际负肩的存在区间；新增段的全局嵌入与厚度另需验证。

Keep the received mild waist and $p=1+ct^4$, $c=.07$, of [the true half-length outlet](R938-the-full-half-length-true-shoulder-has-a-signed-tube-to-its-first-focal-distance.md). Its positive physical inlet curvature has minimum $b=.30$ and maximum $25/8$. There exists a smooth positive-time periodic development of the *same fixed metric* across the first time $t_b=(15/14)^{1/3}$ with $p'(t_b)=.30$, and through a strictly longer interval. Both characteristic fields and the actual full frame and position stay single-valued and regular across that time. The inlet and every previously constructed outlet are retained. The assertion extends the existence interval of this particular noncircular shoulder; its estimated tube to $t=.50$ is a separate assertion.

## A monotone pair of effective thresholds

For $t>0$ let $q=\sqrt{p''/p}$, $d\tau=q\,dt$, $A=(\log(p^2q))_\tau$ and $B=pp'q$. In the positive hyperbolic chart of the real inlet the system is
$$
 (\partial_\tau+s\partial_u)r=-\tfrac12 A(r-s)+B r^2s,\qquad
 (\partial_\tau-r\partial_u)s=\tfrac12 A(r-s)+B rs^2 .
$$
Here $L=pl,\ m=M/p^2$, $r=(1+m/q)/L$ and $s=(1-m/q)/L$. For this profile $A>0$, $B>0$; the same argument applies on any smooth positive-time profile where these coefficients have those signs. Define
$$
 h_r=p'^2+r^{-2},\qquad h_s=p'^2+s^{-2}.
$$
Since $(p'^2)_\tau=2B$ and $h_s-h_r=(r-s)(r+s)/(r^2s^2)$, their exact equations are
$$
\begin{split}
 (\partial_\tau+s\partial_u)h_r
 &=\frac{r^2s^2}{r+s}\left(\frac A{r^3}+\frac{2B}{r}\right)(h_s-h_r),\\
 (\partial_\tau-r\partial_u)h_s
 &=\frac{r^2s^2}{r+s}\left(\frac A{s^3}+\frac{2B}{s}\right)(h_r-h_s).
\end{split}\tag{1}
$$
In particular the common angular minimum of the two thresholds is nondecreasing, and their common maximum is nonincreasing. This follows by diagonal transport along characteristics and scalar comparison at either extreme, first on any compact regular positive-time interval. It does not impose a pointwise sign on $r_u$ or $s_u$.

At any such restart time $t_*$ put $\beta^2=\min_{u,j}h_j(t_*,u)$, $P^2=\max_{u,j}h_j(t_*,u)$. Both are numbers obtained from the actual single material solution. For a compact subsequent interval on which $p'>0$, $p''>0$, $A,B>0$ and $p'^2\le\beta^2-\eta$ with $\eta>0$, (1) yields the a priori state bounds
$$
 1/P\le r,s\le\eta^{-1/2}.
$$
These bounds give continuation of the true solution, not only an estimate conditional on its already reaching the far endpoint. In detail put $w=r+s$, $R=w r_u$, $T=w s_u$ and write $F,G$ for the two original right sides. Then
$$
 D_s R=[(F+G)/w+F_r]R+F_s T,\qquad
 D_{-r}T=G_rR+[(F+G)/w+G_s]T .
$$
Their coefficients are bounded on this compact state range for a compact regular positive-time profile, and $w$ is bounded below. Characteristic Gronwall bounds first angular derivatives even if a candidate maximal interval were shorter. Differentiating the diagonal system to higher angular orders gives linear transport at the highest differentiated order with bounded first derivatives and lower terms already bounded on the compact interval. Periodicity prevents boundary losses. The usual local existence and continuation theorem for the smooth one-dimensional diagonal strictly hyperbolic system therefore extends past any hypothetical earlier breakdown. The positive branch has $L=2/(r+s)>0$, $|m|/q=|r-s|/(r+s)<1$, and all three reconstructed second-form entries stay regular. The exact Gauss--Weingarten connection is compatible and has trivial frame and translation holonomy around the material circle, as it did at the existing inlet. Parallel transport along the extended periodic annulus preserves that trivial holonomy by conjugation. This gives the actual immersion on this longer interval.

## A strict gain on the specified material

Up to $t_*=.90$ the original comparison already applies because $p'=4ct^3\le .20412<.30$. The [extremal-front theorem](R938-exact-extremal-fronts-and-a-short-physical-shoulder-that-consumes-the-circular-inlet.md) identifies equality $r=R_b$ or $s=R_b$, $R_b=(b^2-p'^2)^{-1/2}$, exactly when the entire inlet interval $[u-J_b,u+J_b]$ has curvature $b$, with $J_b=\int_0^t qR_b\,dt$. For clarity, necessity follows by subtracting the two states from the positive constant-state solution, obtaining a nonnegative diagonal pair with strictly positive off-diagonal couplings. A zero forces both differences to vanish down its backward characteristic by the scalar integrating factor on positive-time compact intervals. The actual speed there equals $\pm R_b$. A single switch between the two available characteristics covers the entire earlier interval; continuity takes it to the inlet. Only this necessary implication is needed here.

For this fixed mild waist each low plateau has half-length $\pi/2-u_0-.04<1.144$, where $u_0=(8/25)(\pi/2-51\pi/452)>.388$. There are no longer intervals of inlet curvature $b$. As $R_b\ge1/b$ and $q=t\sqrt{.84/p}$,
$$
 J_b(.90)\ge\frac{\sqrt{.84}\,(.90)^2}{2b\sqrt{1+.07(.90)^4}}>1.20 .
$$
Thus **both** threshold fields are strictly greater than $.30^2$ at every angle at $.90$. Their minimum on the compact material circle attains its value, so
$$
 b<\beta=\sqrt{\min_{u,j}h_j(.90,u)} .
$$
This is a strict continuum statement. It uses no fitted or discretely rounded numerical margin. Let $t_+=[(b+\beta)/(8c)]^{1/3}$. Then $p'(t_+)=(b+\beta)/2<\beta$ and $t_+>t_b=(b/(4c))^{1/3}>1.02$. Apply the restart theorem on $[.90,t_+]$, for example with $\eta=\beta^2-[(b+\beta)/2]^2>0$. This proves the claim for the original, unchanged quartic profile, through and strictly beyond the slope at which the extreme *rotational* comparison would have diverged. No $C^2$ injection or signed-normal bound on the part beyond $.50$ follows from this existence proof.

## Reading the gain from a genuine saved state

The labels in the existing negative-shoulder continuation use the first two state columns $(L,M)$. At any positive outlet on its true branch the full-circle threshold is exactly
$$
 \beta^2=p'^2+\left[\min_u\frac{L}{1+|M|/(p^2q)}\right]^2 .
 \tag{2}
$$
The maximum threshold is $p'^2+[\max_u L/(1-|M|/(p^2q))]^2$. Both identities follow by comparing the two denominators at each label and using $L>0$, $|M|<p^2q$. A numerical continuation can resume the full fifteen-column physical state from its stored $t=.50$ outlet, integrate only the new interval, and report (2) at $.90$ and later times. It should also preserve the new positions, the Gauss--Weingarten discrepancies, and the independently differentiated position Gram. The old low-plateau exact-shape test at every time must not be imposed after those plateaus actually disappear.

For an outward lower bound from a spatially verified grid, suppose the true $L,M$ at $u_j$ have errors $e_L,e_M$ relative to reported values and the whole circle has $|L_u|\le H_L$, $|M_u|\le H_M$. For uniform $N$ use $\delta=\pi/N$ and the minimum of
$$
 \frac{[L_j-e_L-H_L\delta]_+}{1+(|M_j|+e_M+H_M\delta)/(p^2q)}
$$
over all vertices in (2), rounding outwards. Each point of the circle has a vertex at distance at most $\delta$, which proves the enclosure. If using measured FFT tails or cross-mesh errors in place of proven error and derivative bounds, the resulting read is numerical. The rigorous strict gain above does not require this extra numerical certificate. The full curvature and image criteria, the elliptic polar end, and a fixed metric on the closed remote disk remain separate.

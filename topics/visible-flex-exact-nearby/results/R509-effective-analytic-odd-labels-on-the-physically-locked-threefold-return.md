# R509. Analytic odd labels for the exactly locked physical return from a full supremum defect

For the physical target $\alpha=(-1114+3\sqrt3)/1693$, take an increasing physical output lift $H_0$ commuting with reflection, and use angles normalized to period $2\pi$. Let $f$ be the true positive material foot at one and the same scalar and metric and $f_-(x)=-f(-x)$. Assume the true return $f\circ f_-^{-1}$ has rotation displacement $2\pi\alpha$ in the chosen lifts. This is the real condition tested in [R505](R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md), also on the signed-mean-zero family in [R507](R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md).

Set $s=\pi\alpha$ and define the initial input coordinate and the even defect by
$$
 T_0(x)=\frac{H_0(f(x))-H_0(f(-x))}{2},\qquad
 d(T_0(x))=\frac{H_0(f(x))+H_0(f(-x))}{2}-s .
$$
Assume $T_0$ is a real increasing degree-one coordinate and $d$ extends holomorphically to $|\Im u|<r$, with its full supremum bounded by $\epsilon$, $0<r\le3$. If
$$
 \epsilon\le\frac{(\tfrac13r)^2}{16D_1},\qquad
 D_1=\frac{\pi}{\sqrt2\,(.09615)},
 \tag{1}
$$
then there exist genuine odd increasing analytic changes $A,B$ in the output and input coordinates, respectively, satisfying
$$
 A(H_0(f(x)))=B(T_0(x))+s,\qquad
 A(H_0(f_-(x)))=B(T_0(x))-s .
$$
The changes $A,B$ are holomorphic on $|\Im z|<r/7$. On their real circles
$$
 .89794<A'<1.10745,\qquad .89353<B'<1.11235.
$$
On the same open complex strip $|A'-1|<.10745$, $|B'-1|<.11235$. These are multipliers in the indicated coordinates, so to obtain material derivative bounds multiply by the actual derivatives of $H_0,T_0$ respectively. At $r=.0006$ a complete supremum defect up to $1.08206\cdot10^{-10}$ is sufficient. No nonphysical frequency shift occurs in this construction.

## Inverting the linearized even equation

Let $\|\,\cdot\,\|_r$ denote strip supremum. For real even $d(u)=a+\sum_{n\ge1}d_n\cos(nu)$, choose the odd function
$$
 \zeta(u)=-\sum_{n\ge1}\frac{d_n}{\sin(ns)}\sin(nu).
$$
Indeed $[\sin(n(u+s))+\sin(n(-u+s))]/2=\sin(ns)\cos(nu)$. The actual half-foot denominator is $|\sin(\pi n\alpha)|$. The [independent integer arithmetic certificate](../notes/2026-12-06-e68bc6c3-amplitude-A1693-constant-check.mjs) gives $n\|n\alpha\|_{\mathbb R/\mathbb Z}>g=.09615$ for all $n\ge1$, including the smallest head value at $n=142$. Here $\|t\|_{\mathbb R/\mathbb Z}$ is distance to an integer.

For $1\le n\le M$ put the points $n\alpha$ in $[-1/2,1/2]$ modulo one. They and zero have mutual circle distance at least $g/M$. On each side of zero the $j$th point outward is therefore at distance at least $jg/M$. Since $\sin(\pi t)\ge2t$ on $0\le t\le1/2$,
$$
 \sum_{n\le M}\frac1{|\sin(\pi n\alpha)|^2}
 \le 2\frac{M^2}{4g^2}\sum_{j\ge1}j^{-2}
 =\frac{\pi^2 M^2}{12g^2}.
$$
The series value also follows by orthogonality of the Fourier coefficients of $x$ on $(-\pi,\pi)$, whose nonzero moduli are $1/|n|$. The sum with an additional factor $n^2$ is at most $\pi^2M^4/(12g^2)$. Integrate these two counting bounds against $2\sigma e^{-2\sigma t}\,dt$ over $t\ge0$. The resulting exponentially weighted squared-denominator sums are at most $\pi^2/(24g^2\sigma^2)$ and $\pi^2/(8g^2\sigma^4)$.

On the two boundaries of any smaller strip, Fourier orthogonality gives $\sum_{n\ge1}|d_n|^2 e^{2nr}/4\le\epsilon^2$ after increasing the boundary heights to $r$. Cauchy–Schwarz and $|\cos(nz)|,|\sin(nz)|\le e^{n|\Im z|}$ give
$$
 \|\zeta\|_{r-\sigma}\le D_0\epsilon/\sigma,\qquad
 \|\zeta'\|_{r-\sigma}\le D_1\epsilon/\sigma^2,\qquad
 D_0=\pi/(\sqrt6 g).
 \tag{2}
$$
In particular (2) uses only the full supremum defect, without converting an unweighted boundary supremum into a weighted absolute coefficient sum.

## One true coordinate step, including the constant

In the current input coordinate $u$ the two images under the existing output label are $u+s+d(u)$ and $u-s-d(u)$. Change the output coordinate by $z\mapsto z+\zeta(z)$ and the input coordinate by $u\mapsto u+K(u)$ where
$$
 K(u)=\tfrac12[\zeta(u+s+d(u))-\zeta(-u+s+d(u))].
$$
The new defect before changing this input argument is $a+R(u)$, with
$$
 R(u)=\tfrac12\sum_{\pm}
 [\zeta(\pm u+s+d(u))-\zeta(\pm u+s)] .
$$
If $\epsilon\le\sigma/16$, both expressions are analytic on $S=r-\sigma-\sigma/16$; there
$$
 \|K\|_S\le D_0\epsilon/\sigma,\qquad
 \|R\|_S\le D_1\epsilon^2/\sigma^2,\qquad
 \|K'\|_S\le (D_1\epsilon/\sigma^2)(1+16\epsilon/\sigma).
$$
For the derivative use the Cauchy bound for $d'$ inside this strip and the chain rule. The holomorphic straight segments from $\pm u+s$ to $\pm u+s+d(u)$ stay inside $r-\sigma$.

Under the smallness conditions below $K$ is odd, $\|K\|_S<\sigma/16$ and $\|K'\|_S<.066$. On $r'=r-5\sigma/4$ the equation $L=-K\circ(\operatorname{Id}+L)$ has a unique bounded holomorphic solution in $\|L\|_{r'}\le\sigma/16$: its iterates stay in $S$, and the derivative bound gives contraction. It is the genuine inverse correction; restriction to the real circle proves the degree and the choice of lift.

The new defect is $(a+R)\circ(\operatorname{Id}+L)$. The real conjugated return at an input point with parameter $u'$ has displacement $2s+2d_{\rm new}(u')$. If $a>\|R\|_{\rm real}$, every displacement is at least $2s+2(a-\|R\|_{\rm real})$, which iterates to a rotation displacement strictly larger than $2s$. The reverse sign likewise forces a smaller rotation. Both contradict the assumed genuine rotation at this same physical parameter. Hence $|a|\le\|R\|_{\rm real}$ and
$$
 \|d_{\rm new}\|_{r'}\le 2D_1\epsilon^2/\sigma^2. \tag{3}
$$
The real ordering in this step controls the constant in the complex equation. In particular setting the mean artificially to zero would not give (3).

## All steps, actual labels and input verification

Take $\sigma_j=r/(3\cdot2^j)$ and $r_{j+1}=r_j-5\sigma_j/4$, starting at $r_0=r$. Put $q_j=8D_1\epsilon_j/\sigma_j^2$. By (1), $q_0\le1/2$, and (3) gives $q_{j+1}\le q_j^2$. Thus $\sigma_j\le1$ and at every step
$$
 \epsilon_j\le\frac{\sigma_j^2}{16D_1}<\sigma_j/16,\qquad
 \|\zeta_j'\|\le q_j/8,\qquad
 \|K_j\|\le\frac{D_0}{16D_1}\sigma_j<\sigma_j/16,\qquad
 \|K_j'\|\le(q_j/8)(1+1/D_1).
$$
These bounds prove all inverse and orientation conditions above. We have $r_\infty=r/6$ and $\sum_j q_j\le\sum_j (1/2)^{2^j}<.816422$. Products of the derivative upper bounds are at most $\exp(\sum q_j/8)$ and $\exp((1+1/D_1)\sum q_j/8)$; the real lower products are at least one minus the corresponding sum. For complex derivatives the distance of the composed derivative from one is at most the respective exponential minus one. Because both exponential bounds are $<7/6$ and each correction is real on the real circle, starting at imaginary height $<r/7$ keeps all intermediate imaginary heights $<r/6$. The uniform summability of all value corrections and derivatives gives the two analytic limits on this strip. The real inverses are unique and smooth because of the derivative lower bounds. Letting (3) tend to zero proves the two displayed identities for the true feet.

For actual use, one may have checks in an odd material coordinate $y$ rather than in $u$. Suppose $T_0$ and $E(y)=d(T_0(y))$ are holomorphic in $|\Im y|<b$, with $\Re T_0'(y)\ge m>0$. The straight-segment derivative integral makes $T_0$ univalent on the whole lifted strip. Also $\Im T_0(x+it)\ge mt$ for $t>0$, with the reversed bound below. Thus its image contains $|\Im u|<mb$: apply the argument principle for each smaller strip between two horizontal contours and use period equivariance, or continue the real inverse vertically using $|(T_0^{-1})'|\le1/m$ until either boundary. A true $\|E\|_b\le\epsilon$ now supplies (1) for $r\le mb$. A verified $b=.004$ and $m\ge.15$ would in particular supply $r=.0006$; a finite polynomial's clock bound must be reduced by the full analytic transport error before this test.

The [directed constant calculator](../notes/2026-12-06-e68bc6c3-amplitude-locked-odd-supremum-kam.mjs) and [receipt](../notes/2026-12-06-e68bc6c3-amplitude-locked-odd-supremum-kam-receipt.json) price (1), both final derivative products and both strip losses. The genuine phase bracket, the initial complex input clock and the complete complex defect belong to the same physical foot. A real sampled fit does not certify these premises. This result supplies effective analytic labels once those premises pass; the full mixed-field inverse and the nonlinear closed-surface equations remain separate.

## A sharper finite startup on the actual quadratic target

For the specified $r=.0006$ the complete complex supremum defect may in fact be as large as **$1.549\cdot10^{-9}$**. This larger allowance gives final output and input changes holomorphic in $|\Im z|<r/9$, with real derivative factors at least $.67970$ and $.67789$, respectively, and at most $1.37754$ and $1.38003$. For a smaller measured error the [startup checker](../notes/2026-12-06-e68bc6c3-amplitude-A1693-finite-odd-kam-startup.mjs) can calculate the corresponding multipliers. The real rotation remains an assumption at the very same field; this improvement changes only the allowable analytic defect.

For each of the first four losses $\sigma=.0002,.0001,.00005,.000025$ replace (2) by its exact squared-sum majorants
$$
 D_{0,\sigma}=2\sigma
 \Big(\sum_{n\ge1}e^{-2\sigma n}\csc^2(\pi n\alpha)\Big)^{1/2},\qquad
 D_{1,\sigma}=2\sigma^2
 \Big(\sum_{n\ge1}n^2e^{-2\sigma n}\csc^2(\pi n\alpha)\Big)^{1/2}.
$$
The same Parseval argument gives (2) with these constants. The checker uses all indices $n\le M=20/\sigma$, in total up to $800000$. It obtains the exact nearest integer by enclosing the quadratic root with directed 160-bit arithmetic, reduces the absolute argument to $[0,\pi/2]$, and bounds the sine below by $t-t^3/6$. The exponential recurrence is rounded up at each multiplication. For the remaining $n>M$, use $\csc^2(\pi n\alpha)\le n^2/(4g^2)$ and bound the two decreasing tails by the integrals of $t^2e^{-2\sigma t}$ and $t^4e^{-2\sigma t}$ from $M$ to infinity, divided by $4g^2$. Integration by parts evaluates both explicitly. This includes every denominator beyond the finite startup.

The resulting first four $D_{1,\sigma}$ are below $3.458446,2.035575,1.493931,1.960752$; the four value constants are below $2.451152,2.509558,1.911621,1.567708$. Starting at the exact decimal budget $1.55\cdot10^{-9}$, use $\epsilon_{j+1}=2D_{1,\sigma}\epsilon_j^2/\sigma^2$. In these four steps take the inverse ball $\|L\|\le\sigma/8$; it fits into the unchanged strip loss $5\sigma/4$, as the composition only needs $\sigma/16$ beyond the cohomological loss. The largest actual input shift over $\sigma$ is below $.104259<1/8$ and each input-map derivative error is below $.135$. In step four the normalized majorant for the original all-frequency induction is already $q_4<.258436<1/2$. From there the unmodified proof applies. The two total real derivative products and the complex launch width follow from summing these finite fees and then the same double-exponential tail. Both upper products are below $1.5$, which keeps an initial height $r/9$ inside $r/6$ at every stage. The [directed receipt](../notes/2026-12-06-e68bc6c3-amplitude-A1693-finite-odd-kam-startup-receipt.json) includes every intermediate constant and the exact identity of the target. It is a certificate for the startup gate, not a measurement of the physical defect.

## Pricing the observed strip and two further real derivatives

Use the actual certified input radius $r$, together with any full strip bound $E_{\rm dir}$ and, at a single real constant $a$, bounds $C_{\rm strip},C_{\rm real}$ on $d-a$. The preceding ordering argument gives $|a|\le C_{\rm real}$. Start with $E=\min(E_{\rm dir},C_{\rm strip}+C_{\rm real})$ for the full defect and $C=\min(E,C_{\rm strip})$ for the cohomological estimate; subtracting a constant leaves every nonzero mode unchanged. These two initial budgets may therefore differ.

Write $A_i(s)$ for the complete cohomological multipliers of orders $i=0,1$ at a loss $s$. Each squared sum in the finite startup is a positive exponential sum in $s$. Hölder's inequality proves log convexity of its square root. Thus the unnormalized $A_i$ are bounded at arbitrary intermediate losses by geometric interpolation of the two published end bounds. They also decrease with $s$. Outside that range one may always use $D_i/s^{i+1}$.

At one step set $z=A_0(s)C$ and $b=A_1(s)C$. The correction has norm at most $z$ and derivative at most $b$ on the strip of width $r-s$. On the strip $r-s-E$ its symmetric input shift has norm at most $z$ and derivative at most $b(1+E/s)$, by Cauchy's estimate on the old $d$. If the latter bound is less than one, its genuine inverse is defined at any width below $r-s-E-z$ by the contraction above. The next complete defect costs at most $2bE$; set $C=E$ from this point on. These steps allow smaller exact inverse losses than the fixed $5s/4$ startup. Once the normalized remaining $q$ is below $.01$, the preceding universal induction handles all remaining modes and steps.

The [directed calculator](../notes/2026-12-06-e68bc6c3-amplitude-locked-label-actual-strip-prices.mjs) compares eighty dyadic-direction schedules with halving losses and reports the best certified launch width. Let $S$ be the sum of all strip losses, and let $p_o,p_i$ be the upper bounds on the two sums of step derivative errors. Each real upper multiplier is at most $e^{p_\bullet}$; each lower multiplier is at least $1-p_\bullet$. On the initial strip of width $l=(r-S)e^{-\max(p_o,p_i)}$ all intermediate evaluations stay in their domains by vertical integration from the real axis. The true output and input coordinate *changes* $A,B$ therefore satisfy, with their respective $p_\bullet$,
$$
 \|A'-1\|_l\le e^{p_o}-1,\qquad
 \|A''\|_{\mathbb R}\le (e^{p_o}-1)/l,\qquad
 \|A'''\|_{\mathbb R}\le 2(e^{p_o}-1)/l^2 ,
$$
and the same bounds hold for $B$ with $p_i$. These are derivatives in the normalized angular coordinate. For an existing true label $H$ the final label is $A\circ H$. If $M_k$ bound $|H^{(k)}|$ on the real circle, its second and third derivatives cost $|A''|M_1^2+e^{p_o}M_2$ and $|A'''|M_1^3+3|A''|M_1M_2+e^{p_o}M_3$, respectively. The input formula uses the genuine initial clock and $B$.

As a check of the calculation, using $r=.0006$ and all three error inputs $1.549\cdot10^{-9}$ gives $l>.00012017$ and both real lower multipliers $>.68485$. The [arithmetic receipt](../notes/2026-12-06-e68bc6c3-amplitude-locked-label-actual-strip-prices-receipt.json) records the two higher derivative bounds for these specified inputs. Evaluating the same inequalities at a measured material radius and residual still requires a fully covered physical transport.

## Keeping the real mean and analytic nonconstant errors separate

There is a stronger estimate on the same full rotated return. Use the true real zero-constant comparison at every Newton step instead of charging twice the strip error. Suppose $d-a$ has complex and real norms bounded by $C,C_R$, and the full defect has complex and real norms bounded by $E,E_R$. Initially one may take $E_R=\min(E,2C_R)$. Let $R$ denote the currently available strip width.

For $i=0,1$ the value or derivative of the cohomological correction on width $R-\sigma$ costs at most
$$
 \tfrac12 C[A_i(\sigma)+A_i(2R-\sigma)].
$$
Indeed $\max(|\sin(nz)|,|\cos(nz)|)\le\cosh(n|\Im z|)$; in the paired Parseval proof this replaces $2e^{-n\sigma}$ by $e^{-n\sigma}+e^{-n(2R-\sigma)}$. The triangle inequality in the squared-sum space gives the stated cost. At an actual real argument the derivative fee is $b_R=A_1(R)C$. Denote the complex derivative fee by $b$. In the one-step proof the error before inverting the input shift is $a_*+R_*(u)$ with
$$
 \|R_*\|_{\rm strip}\le bE,\qquad \|R_*\|_{\mathbb R}\le b_RE_R .
$$
The genuine return has the target rotation, so $|a_*|\le b_R E_R$. Precomposing with the true real-preserving inverse thus gives the next *full* fees $bE+b_RE_R$ and $2b_RE_R$, but its next complex *nonconstant* fee is just $bE$ after subtracting $a_*$. The algorithm needs no numerical value for that constant. In particular it never charges the complex supremum twice when the actual real contribution is smaller.

To price real higher derivatives directly, bound $|\zeta'|$ on the middle half-strip by $b_{1/2}$. Cauchy's inequalities at real arguments give $|\zeta''|\le 2b_{1/2}/R$ and $|\zeta'''|\le 8b_{1/2}/R^2$. Also $|d^{(j)}|\le j!\,C/R^j$ there for $1\le j\le3$, since $a$ is constant. Write $f=1+C/R$, $c_j=j! C/R^j$, and let $b_2,b_3$ be those two bounds for $\zeta$. Differentiating the two terms of $K$ on the real axis gives
$$
 |K'|\le b_R f,\quad
 |K''|\le b_2f^2+b_Rc_2,\quad
 |K'''|\le b_3f^3+3b_2fc_2+b_Rc_3 .
$$
Apply the real three-derivative chain rule at each finite step to both complete accumulated coordinate changes. Once the double-exponential remainder has started, its signed derivative products give a small complex derivative difference from one on its own surviving strip. One Cauchy estimate then charges its entire remaining second and third derivatives. Real derivative lower bounds use the real derivative losses, while the analytic launch radius always uses the larger complex losses.

The four extra squared-sum estimates at $\sigma=1/2500,1/1250,1/625,1/312$ follow from the same finite-term and integral-tail method with $M=20/\sigma$; their [source](../notes/2026-12-06-e68bc6c3-amplitude-A1693-wide-cohomology-prices.mjs) and [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-A1693-wide-cohomology-prices-receipt.json) price these larger losses. The [real/complex calculator](../notes/2026-12-06-e68bc6c3-amplitude-locked-label-real-complex-prices.mjs) also uses the four previously proved fine-loss prices. If $r=.0006$ and all three initial error bounds are $6\cdot10^{-9}$, it gives a surviving width $>.00006436$ and both real correction derivatives $>.89159$. At $r=.0012$ and error $2.5\cdot10^{-8}$ the corresponding values exceed $.00011682$ and $.91589$. At $r=.0006$ and $1.549\cdot10^{-9}$ they exceed $.00027769$ and $.98520$; the complete real correction second and third derivatives are then below $151.401$ and $1.102\cdot10^6$. These are sufficient input budgets. The [receipt](../notes/2026-12-06-e68bc6c3-amplitude-locked-label-real-complex-prices-receipt.json) distinguishes them from measured material-flow errors.

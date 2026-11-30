# R1224. The protected ellipse forces a definite area of support normals onto the two free necks

Keep the R1221 material waist, the two complete rounded ends and the mathematically preselected pooled comparison metric of R1221 and R1223. No two free $C^2$ space necks can complete even the initial exact immersion as an embedded closed sphere under these conditions. The conclusion still holds when every material of the ends can move by $.13$ from its original position. A fixed positive reach excludes convergence of the relative metric error to zero in the same class. This compactness conclusion supplies no numerical one-part-per-million error floor.

There are two ways to pay this particular geometric cost in a new input. The positive-curvature material in the ends can move far enough to become a support point, or the once-designed metric can put more positive Gaussian curvature in the necks. Below, a different explicit mathematical comparison metric selected in advance matches the **entire** positive and negative curvature masses of the actual elliptic comparison necks and admits a complete exact circular reference body. The noncircular comparison has the original macro motion and normal radius. Its Gram error on the new target is bounded by $.307$. An exact noncircular return remains open.

## 1. The actual support directions and the exact obstruction

At phase zero the fixed flat waist in R1221 is the ellipse with semiaxes $2,1$ extended vertically through $|z|\le F=.005$. Both $(2,0,0)$ and $(-2,0,0)$ belong to it. Its tangent planes, including its two $C^1$ boundary traces, have horizontal normals. Off the two open necks and this waist the R1221 body consists of the two complete round fillets, plane returns and marked cap charts. Their horizontal radii are at most $1.543$ and their absolute heights are below $1.755$, marks included. These are coordinate bounds for these **specific** materials at this phase. They hold as well for the R1223 remapping. We allow an arbitrary continuous pointwise displacement of size at most $.13$ on this entire end material, and an arbitrary three-dimensional change on the two open necks.

Use unit directions $\nu$ with the azimuth within $.30$ of $0$ or $\pi$ and with $.04<|\nu_z|<.12$. Since the spherical area element in azimuth and vertical component is $d\theta\,d\nu_z$, this open set $\Omega$ has area
$$
 |\Omega|=2(.60)\,2(.08)=.192 .
$$
One of the two fixed waist witnesses gives support at least $2\cos(.30)\sqrt{1-.12^2}>1.89$. Every point of the moved end material has scalar product with $\nu$ at most $1.543+.12(1.755)+.13<1.884$. No point of the waist or its boundary can maximize at a nonhorizontal normal direction. Thus every one of these directions is an outward support normal at some material of the two open necks. This argument allows arbitrary neck shapes and follows the same material subsets. It does not require the necks to be graphs or horizontal convex sections.

At a support point of a $C^2$ closed embedded surface the scalar height has a maximum, so the oriented second fundamental form there is semidefinite. The outward normal is the support direction, including when a supporting plane has several contacts. The area formula for the $C^1$ Gauss map gives
$$
 \int_{\mathrm{two\ necks}} K_+\,dA\ \ge\ .192. \tag{1}
$$
A preimage of zero Jacobian does not add image area. For an arbitrary co-designed invariant metric $E(w)\,dw^2+2B(w)\,dw\,dq+G(w)\,dq^2$, use $\sigma=\int\sqrt{E-B^2/G}\,dw$ and $\tilde q=q+\int B/G\,dw$. Its neck metric becomes $d\sigma^2+f(\sigma)^2d\tilde q^2$, $f=\sqrt G$. The positive-curvature budget of one full neck is exactly $2\pi\int(-f_{\sigma\sigma})_+\,d\sigma$; identical reflected necks double it. This is a necessary budget on the actual metric even when the metric is chosen jointly with the physical word. The $.13$ hypothesis is independently required for (1).

For the specific old pooled metric, $E=1+.11v^2$, $B=0$, $f=R_0-a$, with $v=\lambda'$, $|v|\le1.15$, $|v'|<3.55$, $|a'|\le.000056$, $|a''|<.000308$ and total material length $H-F=1.25$ per neck. Direct differentiation gives
$$
 \int_{\mathrm{two\ necks}} |K|\,dA
 =4\pi\int_F^H \left|\left(\frac{f'}{\sqrt E}\right)'\right|dw
 <4\pi(1.25)[.000308+.000056(.11)(1.15)(3.55)]<.0053 . \tag{2}
$$
The total signed curvature on each neck is zero because $f'$ vanishes at both ends. Inequalities (1) and (2) are already incompatible in absolute mass. A fixed metric with these entries cannot be solved by repairing only the necks while leaving the rest within the stated displacement. These preselected comparison targets are mathematical inputs. They make no assertion that Run156 has frozen its own target. Run156 permits both a prior joint metric design and genuine physical motion of the fillets. This theorem does not obstruct that full search.

## 2. Uniform positive reach and a fixed target under refinement

Suppose, to the contrary, that there is a sequence on the same compact closed material sphere, fixing the waist and satisfying the same end displacement, with reaches at least $r>0$ and relative errors on the old fixed metric $g$ bounded by $\epsilon_j\to0$. It suffices to consider phase zero. Write $d$ for its intrinsic metric distance and $d_j$ for the actual induced distances. Every material path has its length multiplied by a factor between $\sqrt{1-\epsilon_j}$ and $\sqrt{1+\epsilon_j}$. This gives the same bounds for $d_j/d$ using all paths. The position maps have a common translation anchor and a common Lipschitz bound, hence admit a uniformly convergent subsequence $Y_j\to Y$.

For short pairs, take a length-minimizing geodesic of the actual closed $C^2$ surface, parametrized by physical arclength. Its ambient acceleration is normal and has norm at most $1/r$, since each principal curvature obeys that bound under the two-sided reach condition. On a compact boundaryless $C^2$ surface a minimizing curve exists, and the regular local Euler equation gives the stated geodesic acceleration. If $\ell=d_j(x,y)$, integration of its tangent against the middle unit tangent gives
$$
 \ell-\ell^3/(24r^2)\le |Y_j(x)-Y_j(y)|\le\ell
$$
for short $\ell$. Indeed the tangent direction differs from that middle direction by angle at most $|s-\ell/2|/r$, and $\cos u\ge1-u^2/2$. Thus the limit chord equals $d(x,y)+O(d(x,y)^3/r^2)$ uniformly at small distances. No derivative of the varying metrics was used.

On the two necks and across their waist junction the fixed metric in regular charts is $C^{1,1}$. Along any sufficiently short minimizing unit $g$-geodesic through $x$, at the three parameters $-s,0,s$, use the exact identity
$$
 |Y_++Y_--2Y_0|^2
 =2|Y_+-Y_0|^2+2|Y_--Y_0|^2-|Y_+-Y_-|^2.
$$
The chord estimate just proved gives a uniform $O(s^4)$ on the right, since the three intrinsic distances are $s,s,2s$. Locally, uniformly in unit initial direction, such short $g$-geodesics are minimizing, and bounded Christoffel symbols put their endpoints within $O(s^2)$ of the tangent-coordinate endpoints. For these particular neck metrics this is also the ordinary geodesic initial-value system of the uniformly positive warped product, with locally Lipschitz coefficients. The Lipschitz bound of $Y$ transfers the second-difference estimate to straight coordinate lines. Bounded symmetric second differences divided by the squared step give $Y\in C^{1,1}_{\rm loc}$ there: mollify on a smaller chart, bound all directional second derivatives by these same differences, and pass to the limit. The limit chord expansion now gives $(DY)^TDY=g$ pointwise. In particular the two waist boundary planes remain the stated ones.

On each compact regular neck chart the normal $N$ of this limiting immersion is Lipschitz. Its absolute metric Jacobian equals $|K_g|$ almost everywhere. Here is the weak Gauss justification. Orthonormalize the two physical tangents using the fixed metric, obtaining a Lipschitz frame $e_1,e_2,N$. The tangential connection form $\omega=de_1\cdot e_2$ agrees almost everywhere with the intrinsic Levi–Civita form by differentiation of the isometry identities. The distributional exterior derivative of this form is the alternating product of the first derivatives of the two frame vectors, with sign fixed by convention. To see the identity, smooth the vectors on a smaller chart, apply the product rule and pass in every finite $W^{1,p}$ norm; the product of first derivatives converges in $L^1$. Resolving those derivatives in the orthonormal frame leaves the alternating product of the two normal coefficients. Its absolute value is precisely the Jacobian density of $N$. Computing $d\omega$ from the known warped $g$ gives $|K_g|dA_g$. The clock junctions admit the same weak computation and carry zero two-dimensional material area.

The fixed waist and end inequalities pass to the uniform limit. A maximizer in every direction of $\Omega$ still lies in an open neck, where $Y$ is an immersion. Thus $\Omega\subset N(\mathrm{necks})\cup[-N(\mathrm{necks})]$. We allow either normal here without making an additional claim about global injectivity or orientation of the material limit. By the Lipschitz area formula and a countable interior chart exhaustion,
$$
 .192\le 2\int_{\mathrm{two\ necks}}|K_g|\,dA_g <.0106 .
$$
This contradiction excludes a vanishing-error sequence with this fixed $g$ under the stated assumptions. For each fixed positive $r$ it implies a positive infimum of attainable error in this class if the class is nonempty. It does not determine whether that infimum exceeds $10^{-6}$.

## 3. Matching the entire curvature mass of the physical comparison necks

The small quantity in (2) is **intrinsic to the old target**. The R1221 and R1223 physical necks have substantially more actual curvature. In the true normal-angle coordinates of R1221, let
$$
 U=k_w=-vA-a',\qquad A=h-R_0,\qquad m=\sqrt{1+U^2}.
$$
The physical forms of R1221 §3 give $K\,dA=-k_{ww}m^{-3}\,du\,dw$. Define the one fixed real constant
$$
 {\cal A}=2\int_F^H\int_0^{2\pi}
       \left[-\frac{k_{ww}}{(1+k_w^2)^{3/2}}\right]_+du\,dw. \tag{3}
$$
The same constant is the total negative-curvature mass in both true necks, since the signed density is $-\partial_w[U/\sqrt{1+U^2}]$ and both endpoint values vanish. Changing the material angle as in R1223 does not change (3).

For explicit bounds, first drop $a$. On each of the increasing and decreasing parts of the speed, $v$ runs monotonically between zero and $1.15$. Thus, at each $u$, the positive integral of the signed $w$-derivative is exactly $1.15|A|/\sqrt{1+1.15^2A^2}$. We have $|A|\le.543$ and $|A-.5\cos2u|<.043$. The mean of $|A|$ is therefore between $1/\pi-.043$ and $1/\pi+.043$. Restoring $a$ changes the integrand in the mass by at most $.000308+3(3.55)(.543)(.000056)$, since the derivative of $(1+x^2)^{-3/2}$ is bounded by $3$ and the positive part is $1$-Lipschitz. After including both complete necks this yields
$$
 3.34<{\cal A}<5.26 . \tag{4}
$$

Now keep $E=1+.11v^2$ and $\sigma(w)=\int_F^w\sqrt E\,dw$ on the neck. Let $l=\sigma(H)\in[1.25,1.34)$ and, on this whole interval, prescribe
$$
 f_*(\sigma)=R_0+\eta\sin^4(2\pi\sigma/l),\qquad
 \eta=\frac{{\cal A}l}{24\sqrt3\pi^2}. \tag{5}
$$
On the flat waist use $f_*=R_0$. Off the neck use the same complete round reference returns and cap metrics as R1221. The full fixed target equals $d\sigma^2+f_*^2dq^2$ on both necks, with continuity of the necessary jets at the two interfaces. It makes one choice of $\eta$ from (3), independently of any fitted correction or subsequent refinement. In particular $0<\eta<.0173$.

The derivative of one bump in (5) first reaches $M=(3\sqrt3\pi/2)\eta/l$, then $-M$, and returns to zero. Its total downward variation is exactly $2M$. There are two complete bumps on each neck, so their combined positive-curvature mass on both necks is $4\pi(4M)={\cal A}$. The negative mass is identical. Thus (5) pays the total positive and negative masses of the whole actual noncircular comparison, not just the $.192$ lower bound from one selection of support directions. This scalar equality does not equate the Gauss maps or their distributions over directions and materials.

## 4. A closed exact circular reference and the noncircular macro comparison

The metric (5) is realized by a complete physical circular reference. On one neck take
$$
 X(\sigma,q)=(f_*(\sigma)\cos q,f_*(\sigma)\sin q,Z(\sigma)),\qquad
 Z=F+\int_0^\sigma\sqrt{1-f_*'(u)^2}\,du .
$$
Since $|f_*'|=M$ at its positive maximum and $M<5.26/(16\pi)<.105$, this is a single real strictly increasing meridional height. The prime on $f_*$ here means differentiation in $\sigma$. At either end $f_*'=f_*''=0$, $Z'=1$, and $Z''=0$. The lower waist joins the circle cylinder of radius $R_0$; the upper rim joins the actual R1221 round fillet after translating the **entire** fillet and cap by $Z(l)-H$ vertically. Reflect below the waist and include the same upper marks with this translated face. These operations preserve both complete disk metrics and both annulus two-jets. The intrinsic arclength coordinate also joins the old material $w$ with first derivative one and second derivative zero. This gives an embedded $C^2$ closed sphere at the fixed target, with the prescribed angular deck.

Its normal radius is quantitative. Differentiating $\sin^4 y$ twice gives $12\sin^2y-16\sin^4y$, of absolute value at most $4$. Thus $|f_*''|<16\pi^2(.0173)/1.25^2<1.75$, and the two neck curvature magnitudes obey
$$
 |k_{\rm mer}|\le 1.75/\sqrt{1-.105^2}<1.77,\qquad
 |k_{\rm circ}|\le 1/R_0 .
$$
The two actual round fillets obey $|k_{\rm mer}|\le1/.498$ and $|k_{\rm circ}|<1/.99$. For each signed offset of size at most $.495$, the meridian tangent of the parallel is the original meridian tangent times $1\pm r k_{\rm mer}>0$. Its physical height therefore increases through the neck and the turning fillet, its radial coordinate stays positive there, and its planar cap level closes on the same rim circle. Reflection gives the lower half. Each signed unmarked parallel is embedded. The same nearest-point sign argument as in R1221 §3 gives unmarked reach at least $.495$. The old upper marker height, slope, Hessian and minimum support-to-outside chord $.33$ are unchanged for this translated round cap. The R1217 ordered-pair graph estimate therefore gives marked reach greater than $.49$ throughout its cap rotations.

The neck has radius at most $1.543+.0173$ and height below $F+1.34$. In the round fillet the meridian norm including its marker is at most $.498+\sqrt{(1.543-.498)^2+(F+1.34+.0001)^2}+.00000722<2.205$, by its genuine inner-center and round-offset decomposition. Thus the full circular reference has $D_0<4.41$ and radius above $.1D_0$. Its quarter material rotation, together with the same physical rotation of both caps, is a single global rigid motion. It has no material quotient displacement under this motion.

Conversely, on the noncircular R1223 comparison keep all original physical charts, cap positions and material labels. Its full geometry still has $D_0<4.28$, all-phase reach $>.429$ and $\delta_{\rm mat}\ge1$, with $\delta_E>0$. Only the angular entry of the former pooled target changes. The ratio of new to old angular entries lies between $(1.541/(1.541+.00002))^2$ and $(1+.0173/1.541)^2<1.023$. Hence the proven $.290$ error relative to the old target gives full relative error below $.307$ on the new one, at all phases. The comparison and the exact circular reference are different physical fields on one prescribed material target. They do not give an exact noncircular isometry. Full spatial returns, or substantive motion of the previously round end material, still have to be solved; matching an integrated curvature budget alone does not give that solution.

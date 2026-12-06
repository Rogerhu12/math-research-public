# Smooth continuation of the periodic stadium belt at larger negative curvature

Keep the true full material curves and common angular arclength of [the original stadium belt](R940-a-complete-periodic-belt-of-constant-negative-curvature-carries-a-large-marked-and-unmarked-motion-between-two-opposed-stadium-axes.md). This argument permits stronger initial saddle curvature than the previous unweighted derivative comparison. It applies to a general smooth strictly convex full circle with curvature radius between $R_{\min}>0$ and $R_{\max}$.

For $g=dv^2+P(v)^2ds^2,\ P=\cosh(dv)$ and centered geodesic waist, put $\alpha=P'/P,\ p=\tan A,\ q=\tan B$. The true Riemann variables obey
$$
D_+A=\alpha q,\quad D_-B=\alpha p,\quad D_+=\partial_v+(q/P)\partial_s,\quad D_-=\partial_v-(p/P)\partial_s .
$$
Initially $p=q=dR(s)$. Positivity persists for $v\ge0$. Starting from $z_0=dR_{\max}$, comparison along both characteristic families with $z'=\alpha z(1+z^2)$ gives
$$
 dR_{\min}\le p,q\le z(v)=
 \frac{z_0\cosh(dv)}{\sqrt{1-z_0^2\sinh^2(dv)}} .
$$
Consequently the amplitude and strict hyperbolicity are controlled on every compact subinterval of
$$
0\le v < d^{-1}\operatorname{arsinh}(1/z_0).
$$

For the angular derivative set $U=(p+q)A_s,\ V=(p+q)B_s$. Differentiating the actual equations yields
$$
 D_+ U=\alpha[(1+pq)U+(1+q^2)V],\qquad
 D_- V=\alpha[(1+pq)V+(1+p^2)U].
$$
Indeed $D_+q=(1+q^2)(\alpha p+(p+q)B_s/P)$, which cancels the product $A_sB_s$ arising from the derivative of the positive speed. The negative family gives the second identity with the opposite speed. If $M(v)=\max(\|U\|_\infty,\|V\|_\infty)$, integration along both characteristic families gives
$$
 M(v)\le M(0)\exp\left(\int_0^v 2\alpha(1+z^2)\,dv\right)
       =M(0)[z(v)/z_0]^2 .
$$
Division by $p+q\ge2dR_{\min}$ bounds both true angular derivatives. Higher derivatives solve linear characteristic inequalities at their highest order. Local smooth periodic existence and the continuation criterion therefore give a smooth solution on the entire displayed open interval. Reflection gives the lower half. Periodicity of the full initial position and frame gives trivial spatial monodromy after Gauss–Weingarten development, as in the original belt. The bound is a guaranteed interval. The proof makes no assertion that a singularity occurs at its upper endpoint.

For the moving stadium $R_{\min}\ge1,\ R_{\max}\le23$ at every phase. The following entries round in the indicated safe directions.

| $d$ | Guaranteed width on each side exceeds | $z(.30)$ below | $d z(.30)$ below | $d z(.4125)$ below | $d z(.46)$ below |
| ---: | ---: | ---: | ---: | ---: | ---: |
| .12 | 2.956 | 2.776 | .334 | .335 | .336 |
| .18 | 1.329 | 4.254 | .766 | .786 | .797 |
| .20 | 1.078 | 4.795 | .959 | .998 | 1.021 |

The entries for radii up to .46 can be checked rationally by the power series for $\sinh x,\cosh x$: keep through degrees 11 and 10 respectively, and bound the remaining positive tail by $100/99$ times the next term for $0\le x\le.1$. For the width lower bounds it suffices to test $z_0\sinh(d\,v)<1$ at the printed lower endpoints; the same series estimate, with $15/14$ times the next term, applies up to $x=.36$.

On the complete compact belt $|v|\le.30$, the principal curvatures are $d\cot[(A+B)/2]$ and $-d\tan[(A+B)/2]$. Their absolute values are at most one for all three parameters. Moreover $|X_{vv}|=|n|\le d z(.30)$, so the distance to the vertical extrusion is at most $\eta=.30^2 d z(.30)/2<.04316$. Labels with waist-arclength separation at least $\pi$ have full chord at least $2-2\eta>1.9136$. Other labels have an intrinsic minimizing geodesic staying inside the belt with length at most $\sqrt{.60^2+\pi^2\cosh^2(.06)}<3.21$. The unit-curvature short-geodesic and initial conormal estimate of the original proof applies since $3.21<\pi+2\arccos(.95)$. Thus all three new compact belts are embedded and have reach at least $.95$, including the full proximal cones at their edges. Their four original material witnesses are unchanged at the central waist.

The exact negative curvature integral of the full belt is $2Ld\sinh(.30d)$, where $L$ is the fixed waist perimeter. On the $.18$ and $.20$ inputs this increases the available integrated saddle curvature while retaining the strict compact-belt tube. Beyond the proven belt, a spatial return, a closed-surface tube and a fixed metric for both full caps require their own verification.

## Entire radial support after the stronger return

This part uses the actual controlled return on the $d=.18$ and $.20$ inputs with waist half-width $W=.30$, transition width $\delta=.04$ and tail parameter $.06$. It proves the entire closed surface is an embedded radial graph at every phase. The same estimates reduce its positive-reach verification to a principal-curvature bound. They do not assume that the rounded closing pieces share a metric.

Write $j=j(y)$, $Q=j^2$, and $c_0=Q''/2$. Start with $j=y$ through $W$. From $y=W$ change $c_0$ on three consecutive intervals of lengths $\delta,2W,\delta$ from $1$ to $-1$, then constantly $-1$, then from $-1$ to $1$. Each change uses $S(t)=3t^2-2t^3$. At the end $j=W,\ j'=-1$. Descend linearly to $.06$, then set $j=.06(1-z)^3(1+z)$ with $z$ running across a final interval of length $.12$; afterwards $j=0$. This is the clock in source commit dd308d5f ([repository record](https://github.com/Rogerhu12/math-research-public/commit/dd308d5f)). Its maximum squared is $2W^2+2W\delta+.4\delta^2=.20464$, so $J=\max j<.453$. It has $|j'|\le1$: on the rising part $(Q'^2-4Q)'=4Q'(c_0-1)\le0$, and the middle transitions reflect in the maximum. The last polynomial also has $|j'|\le1$. The sign changes at $y=.64$.

Develop the actual saddle to $v=j$ and set $Y=\Gamma+y e_y+\int_0^j(j-t)n(t)N(t)\,dt$. Here $N=E\times V$ is the original inward normal, $E=X_s/P,\ V=X_v$. Set $(a,b,c)=e_y\cdot(E,V,N)$. The true frame equations read $a_v=mc,\ b_v=nc,\ c_v=-ma-nb$. From the preceding comparison, $z(J)<5.10,\ |n|<1.02,\ |N_v|<1.04$ for both $d$ (use the same rational hyperbolic-function bounds given above). Hence
$$
 b\ge1-\tfrac12(1.02j)^2>.893,\qquad |c|\le1.04j,\qquad |a|\le d(1.04)j^2/2<.0214 .
$$
In fact $c\ge0$: the harmonic-mean formula and $p,q\ge d$ give $-n\ge d^2$, so $c_v\ge d^2 b-d|a|>0$.

Put $A=(1-j')a,\ B=j'+(1-j')b,\ C=(1-j')c,\ D=(B^2+C^2)^{1/2}$. The outward normal is $N_Y=(-BN+CV)/D$ and its vertical component is exactly $w=-j'c/D$. Since $B\ge2b-1>.786$, the immersion is regular and $|w|\le1.04(.453)/.786<.600$. At any $0\le t\le j$, the angle from $-N(t)$ to $-N(j)$ is less than $1.04J<.472$. The angle of $N_Y$ from $-N(j)$ is at most $\arctan(|C|/B)<\arctan(1.2)<1$. Their sum is below $\pi/2$. Since $n<0$, the entire displacement integral in $Y$ has nonnegative dot product with $N_Y$.

Let $n_h$ be the unit horizontal projection of $N_Y$. Its angle from the original outward waist normal at the same material station is below $.107$. Indeed the horizontal projection of $E$ turns by at most $dj/\sqrt{1-a_{\max}^2}$ from the original tangent. Its dot product with $n_h$ has magnitude $|aw|/\sqrt{1-w^2}$, since $E\cdot N_Y=0$. Thus the extra angle from its horizontal outward perpendicular is at most $\arcsin(|aw|/(\sqrt{1-a^2}\sqrt{1-w^2}))$, less than $.0162$. Continuity from the waist selects the outward sign.

Each waist support in every horizontal direction is at least $b_* =1+22/65$. To see this for the first curve, write its support $h(\theta)$ in the outward-normal angle (shifted so the curvature radius is $1+22\cos^{64}\theta$). On $[0,\pi/2]$, $u=h'$ vanishes at both endpoints and $-u''-u=-R'(\theta)\ge0$. The Dirichlet Green function is positive on an interval of length $\pi/2$; hence $h$ increases from the short-axis value $b_*$. Rotating the curve and taking the prescribed support mixture preserves the bound throughout the phases. For any one waist point and horizontal direction deflection $\beta$, the difference between its true support and the point's projection on that direction is at most $23(1-\cos\beta)$. This follows by integrating the positive curvature radius against the sine of the remaining angle along the curve to its supporting point. Therefore $\Gamma\cdot n_h>b_*-23(.107)^2/2>1.206$. All these bounds use only the actual curvature radius and the actual tangent of the waist.

On the rising part, $jj'\le.3125$ and $yjj'\le.10625$. On $[0,.30]$ this follows from $j=y$. On $[.30,.34]$ use $jj'=W+\delta(t-2t^3+t^4)$ with maximum first-segment increment $\delta(.3125)$. From $.34$ to $.64$ the product $yjj'=y(.64-y)$ decreases. Since $B\ge b$ on the rising part, $|w|<.365,\ y|w|<.124$. Together these give
$$
Y\cdot N_Y\ge (\Gamma\cdot n_h)\sqrt{1-w^2}+y w>1.206(.93)-.124>.997 .
$$
After the maximum $y\ge.64,\ 0\le w<.600$. The concave function $1.206\sqrt{1-w^2}+.64w$ at either endpoint of $[0,.600]$ is at least $1.206$. Reflection gives the same outward support estimate below the waist. On the retained convex cap the contracted core contains the centered ball of radius $\sqrt{1-\epsilon}(b_*-.996)$, hence the complete parallel surface has support greater than $1.337$ there.

The radial projection and normal-offset argument was used in the [earlier whole moving closed surface](https://github.com/Rogerhu12/math-research-public/commit/8eb4271081b70b2c8dfff5a9b2e8c9aca9f9d984). A compact connected immersed surface with positive outward radial support projects to the unit sphere by a local diffeomorphism, hence by a degree-one covering. This gives global embeddedness of the complete shape. If in addition $|\kappa|\le1/r$ with $r=.95$, every offset with $|t|<r$ has the same regularity and positive support. At fixed unit radial direction $\omega$, its radius increases with derivative $1/(N\cdot\omega)>0$. All offset layers are disjoint, giving reach at least $.95$. The support estimate applies to the whole controlled return continuously. The full closed-surface curvature bound, which is an additional hypothesis of the last implication, is separate from the bounds on the hard saddle collar.


[Exact rational support checks](../scripts/r940_check_the_rational_constants_for_the_global_radial_support_of_the_two_stronger_stadium_returns.py).


## The last polynomial tail crosses the curvature target on the stronger input

The $d=.20$ clock above has a strictly negative normal curvature below $-1/.95$ at phase $\tau=0$. Take $y=1.2344$ in the terminal clock, and choose the characteristic from waist angle $\theta_a=0$ in the $D_+$ family. Its intersection with the level $v=j(y)$ is a genuine point of the complete Cauchy field. Here
$$
 j=.0457949184,\qquad j'=-.960256,\qquad j''=5.28.
$$
The calculation uses inequalities only at this single material point and along its past characteristic triangle.

Let $x,y_1$ denote the two waist-angle feet (so the first is $x=0$ here), and put $\epsilon=B-\arctan(dR(y_1))$ for the minus-family angle at their intersection. The invariant equations give $0\le\epsilon\le d^2 z(j)j^2/2<.000215$ since $dB/dv=\alpha p$, $\alpha\le d^2v$, $p\le z(j)<5.10$. If $\eta=\int^{y_1}\sqrt{1+d^2R(\theta)^2}\,d\theta/(2d)$, the characteristic identity is $v_\eta=\cos B$. To verify it, in any initial feet $x,y_1$ the integrability of $s_{y_1}=qv_{y_1}/P$ and $s_x=-pv_x/P$ gives $v_{xy_1}=-\alpha pqv_xv_{y_1}$. Thus $v_{y_1}/\cos B$ is constant along $y_1=$ constant. Its diagonal value is the stated angle density, using $ds/d\theta=R$ and $p=q=dR$ there. Consequently,
$$
 2d\,v_{y_1}=\cos\epsilon-dR(y_1)\sin\epsilon,\qquad
 2dj\le y_1\le\frac{2dj}{1-\epsilon_{\max}^2/2-4.6\epsilon_{\max}}<.01834 .
$$
On this interval $R(\theta)\ge1+22(1-64(.0184)^2/2)>22.75$ by Bernoulli's inequality. Thus $p\ge4.6,\ q\ge4.55,\ -n=2d/(1/p+1/q)>.9149$.

For the actual vertical frame components $a=e_y\cdot E$, $b=e_y\cdot V$, $c=e_y\cdot N$, the preceding frame bounds give $|a|<.000219,\ b>.99890$ on this ray. The actual angle-coordinate frame equation is
$$
2c_{y_1}=-a(\cos\epsilon-dR\sin\epsilon)+b(dR\cos\epsilon+\sin\epsilon).
$$
The upper bound from the same equation gives $c\le .01834(4.6+.000215+.000219)/2<.04219$, hence $b>.99910$. For $w=2dj$ integrate $R(\theta)\ge23-704\theta^2$ to obtain
$$
 c\ge\frac{.99910(.99999)(.20)(23w-704w^3/3)-.000219(.01834)}{2}>.04194 .
$$

Use the actual immersion $Y$, and let $A=(1-j')a,\ B=j'+(1-j')b,\ C=(1-j')c,\ D^2=B^2+C^2$, and $H=k B+\alpha C$. Resolve its second derivative against the inward normal $(BN-CV)/D$, in the unit tangent direction $(Y_y-AE)/D$. Using $Y_{sy}/P=j'mN+\text{tangential terms}$ and the full orthonormal-frame equations gives the exact value
$$
 S_{22}=\frac{n(j')^2B-j''c-2A j'm B+A^2 H}{D^3}.
$$
In particular $B>.99823$, $B\le1$, $|A|<.000430$, $|m|\le.20$, and $H<1.02$. Also $D^2=1+2j'(1-j')(b-1)-(1-j')^2a^2$, hence $D^3<1.0051$. The numerator is below
$$
 -.9149(.960256)^2(.99823)-5.28(.04194)+2(.000430)(.960256)(.20)+(.000430)^2(1.02)<-1.06339.
$$
It follows that $S_{22}<-1.05798<-1/.95$. This excludes the proposed $.95$ tube for this particular $d=.20$ clock. The stronger negative-curvature collar itself, its phase-dependent spatial bending and the whole-closed-surface radial support bound remain valid. The [full initial diameter estimate](R940-the-stronger-stadium-reference-has-an-entire-initial-diameter-between-9.4634552-and-9.4634604.md) gives $D_0>9.4634552$. Since $9.4634552(1.05798)>10$, the same actual point excludes reach $.1D_0$ for this literal $.20$ initial closed surface. The curvature at that point depends on the chosen terminal clock.

## A directed whole-return curvature certificate for $d=.18$

Use $y$ for the actual clock coordinate, $x=\theta_a$ and $x+\ell=\theta_b$ for the two waist feet. The preceding pointwise characteristic identities hold at every pair of feet, with the waist tangent-angle parameter extended periodically. At a point with $j=v$, put $z_*=z(j)$ and $\epsilon_*=d^2 j^2 z_*/2$. The two field angles differ from their respective waist values by quantities in $[0,\epsilon_*]$, by integration of $dA/dv=\alpha q$ or $dB/dv=\alpha p$. Consequently $\ell\ge w_0=2dj$ and $\ell\le w_1=w_0/(\cos\epsilon_*-23d\sin\epsilon_*)$. Three substitutions of the following valid upper bound improve $w_1$:
$$
 w_1\ \leftarrow\frac{2dj}{1-23d z_* w_1^2/24-z_*^2w_1^4/640}.
$$
Indeed, along the outgoing ray $v(x+u)\le u/(2d)$ from the exact $v_{\theta_b}$ formula. Hence the angle correction is at most $z_*u^2/8$. Integrating $\cos e-dR\sin e\ge1-z_*^2u^4/128-23d z_*u^2/8$ proves the bound. The range of $p$ and $q$ now follows from the corresponding waist angles and $[0,\epsilon_*]$ at $x$ and $x+[w_0,w_1]$. These foot coordinates cover every material station at each depth by periodic smooth characteristics without crossing within one family.

For the vertical components write $M_c=d\sqrt{1+z_*^2}$, $A_*=d M_cj^2/2$, and $C_*=\sqrt{1-M_c^2 j^2}$. Along the complete ray, $0\le c\le M_cj$, $|a|\le A_*$, $b>0$ and $a^2+b^2+c^2=1$. Dividing the exact $c_{\theta_b}$ equation by $\sqrt{1-c^2}$ gives the enclosure
$$
 \frac{ \sqrt{1-(A_*/C_*)^2}\cos\epsilon_*\, dI_- -(A_*/C_*)w_1}{2}
 \ \le\arcsin c\le\
 \frac{dI_++(\epsilon_*+A_*/C_*)w_1}{2},
 \qquad I_\pm=\int_0^{w_{0,1}}R_\tau(x+u)\,du,
$$
where $I_-$ uses $w_0$ and $I_+$ uses $w_1$. This follows from $b/\sqrt{1-c^2}\in[\sqrt{1-(A_*/C_*)^2},1]$ and $0<\cos e-dR\sin e\le1$. Six interval panels per integral suffice. Small-angle sine and cosine inequalities and $v-v^3/3\le\tanh v\le v$ are used with their displayed monotonic branches.

With the symbols of the preceding section, the other orthonormal components are $S_{11}=H/D,\ S_{12}=(j'mB-AH)/D^2$ and $H=kB+\alpha C$. The principal-curvature bound follows from the exact eigenvalues of this symmetric $2\times2$ matrix. Enclosing its diagonal entries separately and bounding $|S_{12}|$ gives rigorous bounds on both extreme eigenvalues by monotonicity in the diagonal entries. The source uses $B/D\le1$ to tighten the first component. For $0\le y\le.30$ the true saddle itself has $|\kappa|\le1$: its trace ranges from $d(1/z_*-z_*)$ to $1-d^2$, its determinant is $-d^2$, and $z_*<1/d$. The cap is a convex parallel body of radius $.996$, so $|\kappa|\le1/.996$ there.

The [complete integer enclosure](../scripts/r940_certify_the_eighteen_hundredths_stadium_return_curvature_by_two_initial_characteristic_angles.js) uses fixed-point endpoints in units of $10^{-18}$, exact integer multiplication and directed division and square roots. Machin's formula encloses $\pi$; a Taylor series bounds cosine on bins of width $1/8192$ before taking its 64th power. The cover is over $x/\pi\in[0,1]$, $\tau\in[0,.95]$ and $y\in[.30,1.34]$. The subdivisions in $y$ include all clock interfaces and stationary points needed for the endpoint ranges of $j,j'$. In a first monotone transition $Z=(j')^2-c_0$ solves $Z'=-2j'Z/j-c_0'$ with zero initial value and $c_0'\le0$. This proves monotonicity of $j'$; reflection and the explicit tail give the other pieces. No samples of a numerical solution of Gauss–Codazzi are used. The run visited 3,096 boxes and accepted 3,045 leaves, with 2,656, 237 and 152 leaves at subdivision depths 0, 1 and 2. Its largest upper bound is exactly $1.046828544742768223$ in the stated fixed-point representation.

It follows that the complete literal $d=.18$ family has reach at least $.95$ at every phase. Its initial diameter is below $9.4634604$, so this is a strict whole-family 10%-of-diameter tube. Together with the established four stadium labels, every phase in $(.94,.95]$ satisfies the required material-displacement threshold. The exact common metric proved here is on the complete hard negative-curvature annulus. Extending one fixed metric across the return and both caps remains open.

The [independent Node and Python replay](https://github.com/Rogerhu12/math-research-public/actions/runs/47692108717), job 146216710647, reproduced exactly 3,096 visited boxes, 3,045 accepted leaves and the stated fixed-point maximum. Its `directed-stadium-return-curvature-and-support` archive is artifact 16004558678, 424 bytes, SHA-256 `34e21b8d845bec15b99fd3da66c2ee8802103a1088f097b79c231758bdee2d8d`.


## Exact initial distance of the two weak waist marks

Let $\Omega_0$ be the original waist domain in the $xz$-plane, $D_0^{\rm core}=\Omega_0\ominus R B^2$ its inner parallel, and $B=3.72,\ R=.996$. This section concerns the complete initial metric, including paths through either closing cap. Write $\operatorname{Rot}_z U$ for rotation of the planar domain $U$ about the weak $z$-axis. The initial rounded convex body contains $\operatorname{Rot}_z\Omega_0$. In fact, $(t,z)\in D_0^{\rm core}$ implies that every rotated point $(t\cos\phi,t\sin\phi,z)$ satisfies the first gauge constraint: its horizontal projection lies in $D_0^{\rm core}$ by reflection and convexity. Its transverse squared gauge is at most $(A-R)^2/B^2<.85$. Thus it satisfies the smoothed maximum constraint too. When the first gauge is within $\epsilon$ of one, the two gauges are separated by more than $\epsilon$, and otherwise both are at most $1-\epsilon$. Adding the radius-$R$ ball gives the claimed solid of revolution. The meridional section of this sum is $D_0^{\rm core}+RB^2=\Omega_0$, by minimizing first over the longitude.

The actual replaced return remains outside that same solid. Its horizontal projection at each $y$ is the projection of the genuine saddle section $X(s,j(y))$. This projected curve turns strictly in a single direction: its signed-turn numerator is $P'c+Pkb>0$ (up to a positive factor), and continuation from the waist gives turning number one. It is therefore simple and convex. At a fixed horizontal outward normal its support velocity with respect to $j$ is $c/|E_{xz}|\ge0$, so it encloses $\Omega_0$ for every $j\ge0$. Reflection treats the lower return. Outside the replacement, the actual surface is the boundary of the convex body containing $\operatorname{Rot}_z\Omega_0$.

The map $(x,y,z)\mapsto(\sqrt{x^2+y^2},z)$ is 1-Lipschitz and sends every path on the complete initial surface to the complement of the interior of $\Omega_0$ in the right half-plane. Nearest projection onto $\Omega_0$ is also 1-Lipschitz. It sends that path to the right half of $\partial\Omega_0$ since the domain is convex and reflection-symmetric. In particular every path between the weak-axis diametrically opposite marks has length at least the right half-perimeter. The original waist arc attains this bound. Hence their true intrinsic distance on the closed surface is exactly $L/2$, about $10.00795$. The same reasoning identifies the exact arc distance of any two waist marks on the same closed $x$-half of the waist. This is an unrestricted path statement; competing paths can cross the opposite side of the closed sphere.

The containment also survives a rotation by $.12$ radians of the transverse cylindrical constraint about $y$, with the planar waist core fixed. In that case
$$
 (x\cos(.12)-z\sin(.12))^2+y^2
 \le (A-R)^2+2(A-R)(b_*-R)\sin(.12)+(b_*-R)^2\sin^2(.12)<12<B^2(1-2\epsilon).
$$
Thus the same exact initial distance protects those two labels after this cap modification. For comparison, the terminal weak-axis chord at phase $.95$ is about $8.507$, and the necessary cost of turning both end tangents away from their initial normal directions adds $2r(\pi/2-1)$. At $r=.95$ the sum is below the true initial intrinsic distance. Other paths and a common metric through the cap require further conditions.

## Capacity of one proposed straight handle

A through-hole of a genus-one reference is not excluded by the stadium collar alone. There is, however, a strict capacity obstruction if the existing top point and whole hard collar are retained and the exterior of a handle must admit every radius-$r$ ball centered on the straight line $(0,y_0,z)$, $z\in\mathbb R$. At the upper edge of the initial hard belt on the weak-axis meridian one has $x=0$, a vertical position at least $.30[1-(1.02\cdot .30)^2/2]>.2859$, and an outward normal with vertical component $-c\le0$. The center of the interior radius-$r$ ball there has $x=0$ by the initial symmetry and has $y\ge.2859$. The upper branch for a line crossing through the upper cap thus requires $y_0>.2859+2r$. A line on the other side of this center would require $y_0\le y_{\rm center}-2r<0$, since $y_{\rm center}\le.30+1.04(.30)r$. At the retained top point $(0,B+R,0)$ with upward normal, the same two-ball argument forces $y_0\le B+R-3r$ for a line on the interior side. Together these bounds require $5r<4.716-.2859$, or $r<.88602$. Keeping both existing top and bottom tips gives a new initial diameter at least $9.432$, hence $r\ge.9432$ under the prescribed diameter fraction, independently of changes to other parts of the caps. At the original $r>.9463455$ the same obstruction has further margin. The statement concerns this straight exterior center line and the specified retained hard data; an off-center line, a bent corridor or a change to the top can change the capacity calculation. A handle attached at two sites on the same side of the waist also leaves the waist separating. Attaching its two sites on opposite sides changes that topology.


### Every linked straight $z$-corridor with the two retained tips

The capacity test does not require a centered or a circular outer roof. Let $\Sigma=\partial\Omega$ be any candidate closed embedded surface of diameter $D\le10$ and reach at least $r=D/10$. Retain the initial hard stadium annulus and the two actual original roof tips $(0,\pm4.716,0)$. Suppose the exterior contains all open radius-$r$ balls with centers on a $z$-parallel line of horizontal position $c=(c_x,c_y)$, and a material loop winds nontrivially around this line. These hypotheses are inconsistent.

First, the bounded side at the waist has the original orientation: reversing it at the two strong $x$-axis marks would put interior balls at opposite centers $\pm(A+r)e_x$. Their union has diameter $2A+4r$ and lies inside the closed convex hull of $\Sigma$, giving $D\ge2A/.6>14$. Here and below take radii slightly below $r$ first and pass to the limit when necessary.

For any $0<r'<r$ push the linking material loop along its inward normal by $r'$. Its winding around the line is unchanged, since the entire homotopy stays inside the solid and the line is in its exterior. At each pushed point the open ball of radius $r'$ is contained in $\Omega$. Its planar projection center has distance at least $2r'$ from $c$: take the exterior ball of radius $r'$ on the line at the same height. The projected loop winds about $c$, so it meets every ray from $c$ at distance at least $2r'$. Its convex hull contains the whole planar disk of that radius by support in every direction. Adding back the interior balls gives
$$
 \overline B^2(c,3r)\ \subset\ \operatorname{conv}\pi_{xy}(\overline\Omega).
$$
The projected convex hull has diameter at most $D$. Applying its width bounds to the two retained strong marks gives $|c_x|\le D-3r-A\le7-A<2.594$.

On the upper compact belt edge $v=.30$ the $x$-coordinates of the interior ball centers run continuously at least from $-A+.30+r$ to $A-.30-r$, since each material meridian has unit speed before offsetting. This covers $[-2.594,2.594]$. Every such center has height between $.2859$ and $.30+1.04(.30)r$. Choose the station at $x=c_x$, and use the lower belt edge instead when $c_y<0$. Comparing with the exterior ball at the same $z$ forces $|c_y|>.2859+2r$. The branch putting $c_y$ on the opposite side of the chosen ball is excluded by $r\ge2A/10>.88$. Compare the projected disk of radius $3r$ with the retained tip on the opposite side:
$$
 D\ge 4.716+|c_y|+3r>5.0019+5r=5.0019+D/2 .
$$
Thus $D>10.0038$. This excludes all horizontal offsets of the proposed linked straight corridor while the specified hard data and diameter budget are preserved. It leaves a bent corridor, released tip or differently directed axis available for a new geometry.

There is also a strict lateral-excursion cost. Suppose instead the exterior sphere centers trace a proper continuous path from negative to positive infinite $z$, with every horizontal position within $\delta$ of $c$, and the material loop winds around the straight line at $c$. If $\delta<r$, the line also lies inside the exterior-ball union, so the same inward push preserves that winding. Both planar distance estimates now lose at most $\delta$ by selecting an exterior sphere center at the same $z$: the projected hull contains the disk of radius $3r-\delta$, and the chosen belt-center comparison gives $|c_y|>.2859+2r-\delta$. For $D\le9.5$ and $\delta\le.125$ the earlier $x$ range still covers $c_x$, since $|c_x|\le .7D-A+\delta<2.37$. Therefore $D>5.0019+D/2-2\delta$, requiring $\delta>.12595$ whenever $D\le9.5$. This last estimate has a winding hypothesis and concerns a corridor spanning all $z$ with a common horizontal reference point.


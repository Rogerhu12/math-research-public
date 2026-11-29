# R857. The two physical fillets on the radius-three-quarters Enneper disk

Consider the actual geometric parameters $T=.75$, $R_b=1.02$, $z_b=-.61$, turn scale $b_0=.083$, ramp fraction $q=.05$, rim radius $R_0=1.021$, parallel-body depth $a_0=.070$ and rim smoothing $c=.003$ of R851. The relative comparison of the two endpoint phases is a quarter turn in the fixed marked world frame. This proof concerns the geometrical rays with the prescribed smooth curvature law and exact arc integrals. It applies to every solution branch of the stated target equation in $[-2.52,1.55]$ with nonnegative straight length. The independently stored finite Hermite–Fourier surface and the later varied coefficients have their own qualification. Section 5 specifies the transfer test.

## 1. The rim formulas and finite fillet errors

Write $s=\cos(2\sigma)$, $H=9/16$, $a=39/64$, $\rho=|T e^{i\sigma}-T^3e^{-3i\sigma}/3|$, and let $\omega$ denote the world azimuth of this horizontal vector. With $b=|\sin\omega|$, the quarter-turned source rim has witness-axis projection bounded by
$$
 \rho^2=.890625^2-.421875s^2,\qquad
 \rho\rho_T=1.3916015625-1.125s^2,\qquad
 b\rho=.75\sqrt{(1-s)/2}\,(1.1875+.375s).
$$
The last function has its maximum at $s=-7/18$, less than $.652$. On $[0,1]$ it decreases. The azimuth $\omega$ increases with $\sigma$, since the real part of $(1+3u)/(1-u)$ is positive for $|u|=.1875$, so $b$ decreases with $s$ in the first quadrant. Reflection and half-period symmetry give the absolute projection on the other three quadrants. The planar starting tangent is proportional to $(\rho_T,1.5s)$. Its angle $\alpha$ satisfies $|\alpha|\le\arccos(.28)<1.287$. Indeed $\rho_T\ge.4375$, by differentiating the first two displayed formulas as a function of $s^2$, and the planar speed does not exceed the full conformal speed $1.5625$.

The omitted horizontal azimuthal speed has magnitude $\le (2T^3/3)/a<.462$. The planar speed squared consequently exceeds $2.22$. The Euclidean second radial derivative has length $\le2.5$; passing to the cylindrical radius adds at most $.462^2/a<.351$ to this bound. The prescribed first planar curvature therefore has magnitude $<1.29$. At the far endpoint the physical radius is $R_e=1.02-(1.02/.22)/512>1.0109$. The cubic material representatives match the true slope and its derivative on both dyadic endpoints used in the finite-shift primitive. Their effective slope is $(1-2^{-5N})(1/512)^4/2$ and their material slope derivative in the mother distance is $2(1-2^{-5N})(1/512)^3$. In particular $0\le\alpha_e<10^{-10}$ and $|k_e|<10^{-8}$. The far height differs from $-.61$ only by the original inward integral of the outer material. The numerical bounds below allow $10^{-5}$. To verify this margin directly, on a true mother cell of size $L$ the source has $|W|\le8L^3$. On each constant-$H$ piece, $|W'|\le80L^2$. On a transition, the mesh width is at most $2L^2/.22$ and $|W'|\le 8L^3[10/L+15(.22)\log(1024/L^2)/(4L^2)]$. The four Hermite–Bernstein controls on a subinterval of length $h$ have absolute value at most $\max|W|+h\max|W'|/3$. These inequalities give $|\bar W|\le(36+20\log(1024/L^2))L^3$ in both cases. Thus the total height from any finite shift is bounded by $(1.02/.22)\sum_{n\ge0}(L_n^4/2)(36+20\log(1024/L_n^2))<2\cdot10^{-8}$, $L_n=2^{-n}/512$. All controls here are evaluated on exact source nodes; arithmetic and quadrature differences of the implemented field are included in §5.

Remove only the two endpoint curvature correction terms from the angle and keep the actual branch angle $\beta$, arc lengths and straight length. Call this the comparison ray. Changes of its position from the ray with the two prescribed curvatures have norm bounded, at every parameter, by
$$
 \tfrac12 q^2(\ell_1^2|k_0|+\ell_2^2|k_e|)<.00017 .
$$
This follows from the unit-circle Lipschitz bound and integration of $x(1-S(x/q))$ on $[0,q]$, where $S=10x^3-15x^4+6x^5$. The first arc length is $\ell_1=b_0\sqrt{(\beta-\alpha)^2+.04^2}<.317$; the second is $<.211$. The bound tracks positions at the same arclength parameter and holds regardless of the location of the true horizontal or vertical tangents.

An uncorrected ramp arc changes angle monotonically with maximum curvature $K=|\Delta|/((1-q)\ell)$. Consequently its signed angular sweep can be integrated with the positive arclength measure
$$
 ds_{\rm arc}= K^{-1}|d\alpha|+d\nu,\qquad \nu(\hbox{whole arc})=q\ell .
$$
The measure has mass $q\ell/2$ in each individual end ramp and zero mass elsewhere. Equivalently one can use the fixed radius $R_*=(1-q)b_0=.07885$ and a positive extra measure of total mass $\ell-R_*|\Delta|<.016$. This second statement also covers a constant angle. These estimates follow from the actual curvature envelope and the integral of $S$ on $[0,1]$.

The source's ghost continuation changes azimuth by at most $.0048$. In fact $0\le h=.60t(1-S(t/.025))\le .0075$ on its support (split $t/.025$ at $1/2$), and $|\omega_T|\le(2(T+h)/3)/(1-(T+h)^2/3)$. To bound witness distance it costs at most $a|\delta\omega|<.0030$ to rotate the witness back about the vertical axis. For an axial projection of the entire shoulder the cost is $\rho|\delta\omega|<.006$, using $\rho\le\max(.890625+.317,1.011+.211)+.00034$.

## 2. The old rim witness against the entire opposite shoulder

Place $P=(a,0,H)$ at the fixed material point $\sigma=0$ of the initial rim. The R851 Enneper polynomial estimate gives $d(P,\hbox{opposite complete disk})>.680$. For a reference meridian at fixed azimuth the squared distance from $P$ is at least
$$
 (\rho-a b)^2+(z-H)^2+a^2(1-b^2).
$$
At the rim this lower bound is itself the actual distance from $P$ to one of the reflected opposite material rim points, hence is $>.680^2$.

For $s\ge0$ the initial distance half-gradient $(\rho-a b,z-H)$ has positive dot product with $(\rho_T,1.5s)$. Explicitly use $\rho_T\ge1.5625-1.2632s^2$ and
$$
 (\rho-a b)\rho_T-1.5H s(1-s).
$$
On $[0,.6],[.6,.8],[.8,.9],[.9,1]$ this exceeds $.19,.06,.06,.035$, respectively. These bounds follow by taking the smaller endpoint radius and the larger endpoint $b$ in each interval; upper bounds for $b$ are $.708,.593,.490,.382$. For example on the last interval the bound is $(.609375-.609375\cdot.382)(1.5625-1.2632)-1.5H(.9)(.1)>.036$. For any tangent angle between $-\pi/2$ and $\alpha$, the same half-gradient has nonnegative dot product. Integrating tangents stays in its supporting half-plane; adding the squared planar displacement gives at least the initial squared distance. At $-.215\le s<0$ the starting height drops along negative slopes and $\rho$ increases as long as the tangent angle stays above $-\pi/2$.

Throughout $s\ge-.215$ one has $\beta<0$. A nonnegative $\beta$ allows negative height displacement only on the first arc, of total length $<.317$, whereas the given targets require more than $.489-o(.001)$ downwards. Until the first vertical tangent the preceding inequalities apply. If $\beta<-\pi/2$, at the first vertical tangent for positive $s$ the height relative to the rim is at most $-\cos\alpha/K+q\ell_1<-.006$, by the arclength decomposition. For negative $s$ this part only descends. After the vertical crossing, the height keeps decreasing down to the final positive tangent sector, whose tiny rise is at most $\ell_2\sin\alpha_e$. The smallest cylindrical radius in the part that folds back is at the last vertical tangent. The radius from there to the far endpoint increases by at most $(1+\sin\alpha_e)/K_2+q\ell_2<.091$, since $|\beta-\alpha_e|\ge\pi/2$. Its cylindrical radius everywhere in the folded sector is thus $>.919$, larger than every rim radius. The original decreasing-height, increasing-radius inequality again applies. If there is no vertical crossing, all first/middle/last tangent directions up to the tiny far slope lie above $-\pi/2$ and move in the original supporting half-plane. For $s\le-.215$ the entire comparison ray has height at most the larger of its initial and far heights plus $\ell_2\sin\alpha_e$. This follows by considering whether $\beta$ is positive: both arcs are monotone in angle, and a transition from a negative to a positive height velocity gives a minimum. The vertical separation from $P$ alone exceeds $.683$ there. With the actual endpoint correction, the shifted comparison endpoint and azimuthal ghost drift paid from §1, the entire opposite shoulder stays farther than $.672$ from $P$. The genuine outer material and static cap are separated by their heights.

## 3. A second actual high-shoulder witness

Use $\sigma=0$, where the azimuthal ghost leaves the horizontal direction unchanged, and $\sin\alpha=.96,\ \cos\alpha=.28$. On this ray $\beta<-.5$: otherwise every tangent is at least $-.5$ and above $-\pi/2$, and $dz\ge-\tan(.5)d\rho$ cannot yield more than $1.17$ of downward displacement from only $.402$ of radial gain. Endpoint correction errors are less than $.00017$. At the parameter where the comparison tangent first reaches zero, define the witness $P'$ using the actual prescribed-curvature ray at that same parameter. This point is in the middle constant-curvature part: at either ramp the accumulated angle is at most $q|\Delta|/[2(1-q)]<.101$, whereas the initial and far angular distances are both greater than $.5$.

Consequently its planar displacement from $P$ is $K^{-1}(.96,.72)$ plus the incoming excess measure of total mass $.025\ell_1$ in unit directions of angles in $(1.18,1.287)$, plus at most $.00017$ position error. Write $P'=P+(\delta,0,k\delta)$. Direct bounds give $\delta>.075$, $k\delta>.0565$ and $.74<k<.86$. For example $K^{-1}\ge.07885$, the excess has nonnegative horizontal component and vertical component at most $.96(.025\ell_1)$; the starting lower ratio before adding excess is $.75$. The excess has slope bigger than $2$, so the stated lower ratio survives the perturbation.

For every point $Y$ of the opposing entire image, $Y_x+kY_z<1$. The true opposite disk obeys this directly: for each radius up to $.75$ the maximal projected horizontal coordinate at its angle increases with radius, as does height for $s\ge0$. At the rim, split $s\ge0$ at $0,.35,.5,.65,.8,1$ in $b\rho+kHs$ to obtain a maximum $<.842$. For $s\le0$ use $b\rho<.652$. For the positive-$s$ comparison first arc, the increase in this linear functional is at most
$$
 R_*\big(b\sin\alpha-k\cos\alpha+\sqrt{b^2+k^2}\big)
 +(\ell_1-R_*|\beta-\alpha|)\sqrt{b^2+k^2}<.147,
$$
using $b\le.708$. Integrate the constant-radius part of the rotating unit tangent, taking the maximum along its arc. For $s\le0$ use the entire first-arc length $<.236$ and $\sqrt{1+.86^2}<1.32$, for a bound below $.964$. The last arc, estimated backwards from its endpoint, costs at most $.211(1.32)$ above $1.011-.74(.61-.00001)$, below $.84$. On the straight segment the functional is linear. The end-curvature error, radius-dependent azimuth drift, and tiny far material height allowance from §1 leave the whole bound strictly below $1$. The stationary part satisfies $Y_x+kY_z\le1.097-.74(.61)<.65$.

Thus
$$
 |P'-Y|^2=|P-Y|^2+2\delta(a+kH-Y_x-kY_z)+\delta^2+(k\delta)^2
 >.672^2+2(.075)(.609375+.74\cdot.5625-1)+.075^2+.0565^2>.681^2 .
$$
The witness follows a real point of the moving shoulder. Both phases use the same stationary marked frame. No independent rigid registration is made. If this bound transfers to an actual field and its all-phase diameter is at most $.068/.03$, it leaves positive slack above the $0.3D$ distance gate.

## 4. A separate obstruction at the opposite valley

At $\sigma=\pi/2$ the starting height is $-.5625$, $\cos\alpha=.28$, $\sin\alpha=-.96$, and $k_0=-.8192$. The far height is near $-.61$. If the installed $\beta\le0$, passing from $\alpha$ to the near-zero terminal tangent incurs at least $R_*(1-.28)$ of downward displacement before the tiny far upturn. If the first segment turns down further, the last segment still has to traverse the whole angular interval. Any excess measure and the straight segment in this case contribute nonpositive height until the far slope. The $.00017$ endpoint correction cannot make this compatible with a net drop of only $.0475$. Hence $\beta>0$.

As this first arc turns upwards to the horizontal tangent, its constant-radius component incurs at least $.07885(.72)=.056772$ of downward displacement. On the first ramp its angle remains $\le\alpha+.02632(1.55+1.287)<-1.211$; there the extra measure contributes at least $.935\cdot.025\cdot.083\cdot1.286>.00249$ of additional descent. The true $k_0<0$ moves this initial tangent further down within $(-\pi/2,0)$ and hence only increases the descent. At the comparison horizontal parameter the actual upper shoulder therefore has $z<-.62175$. Its projected radius lies within the unmarked central part of the stationary bottom disk: it starts at $.609375$ and the first arc has length $<.236$. Its azimuth on this ray is fixed.

The stationary disk under that same horizontal position has height
$$
 z_{\rm bottom}=-.75-.003\int_0^\pi\sqrt{\sin v}\,dv
 \ \ge -.75-.003\sqrt{2\pi}>-.757521 .
$$
If the shoulder has already crossed the bottom, embedding fails. Otherwise the positive vertical separation from this bottom point is less than $.13578$. For the ordered bottom-to-shoulder chord the inward normal ball of radius $.068$ requires the gap to be at least $.136$. The initial ray fails this numerical geometry gate. This is a statement about the original reference ray: moving the shoulder, lowering the bottom, or changing the measured diameter can change the relevant conclusion. In particular it does not exclude the full trial space or the quotient threshold $.03D$.

## 5. Transfer to the actual represented surface

A bound $\varepsilon_{\rm opp}$ on the world-position difference between the compared rays and the entire finite opposite shoulder, and an independent error $\varepsilon_{\rm wit}$ on the represented witness, give $d(P'_{\rm finite},M_{\rm opposite,finite})>.681-\varepsilon_{\rm opp}-\varepsilon_{\rm wit}$. A direct enclosure on the actual same two positions may be sharper. To transfer the specific valley failure, a bound below $.00022$ on its upward height discrepancy suffices while the projected point remains in the unmarked bottom disk; the interval proof already allows larger radius displacements than that. An actual material-sector evaluation can test this single bottom-normal condition directly. These discrepancies include the actual angular root/fillet integrals, radial Hermite and angular Fourier reconstructions. A nodewise near-miss gives no continuous diameter or all-pairs radius certificate. All unproved shoulder–shoulder and shoulder–core reach pairs, diameter, material Gram and time-uniform conditions stay in the full physical search.

### Exact scope at the unresolved floating-point deep end

The two axial witnesses use actual ordinary-radius points of the retained finite central control net and a point of the held bottom disk. Their ordered bottom-normal test is independent of all intervening material. It applies to every continuous completion containing those same physical points, with the stated normal and tested radius.

The original binary64 R851 outer generator does not define a spline on every positive real mother cell. Its first two distinct nominal boundaries have normalized labels $1/2$ and $1/2+L/(2\cdot.22)$. For sufficiently small $L$ their computed binary64 labels coincide. A spline constructor that requires strictly increasing labels can then fail before evaluating the finite-shift primitive. This issue can occur inside the shift to a deeper cell before it occurs in the initial cell. The 10,540 completed units and all original radial labels they actually evaluated retain their original identity. The phenomenon gives no information about a different continuous positive-slope completion.

For the position bounds, fix the entire retained finite shoulder and disk, the whole stationary closure with its three markers, and an explicit enclosing cylinder for the remaining **zero-spatial-coefficient** collar. There are two distinct domains. For a stated continuous completion physically contained in that cylinder, the enclosure applies to its whole image, including every phase of the specified rigid turn; the full spatial displacement on the collar must also be bounded when $q\ne0$. Alternatively, if only the original queried deep circles have been enclosed, it applies to the union of those queried circles with the other covered pieces. A certificate for that union makes no assertion about the intervening radii. The three consumers retain this choice in their outputs. The interval formula for the ordinary-radius finite tensor does not require executing any unseen deep floating-point source.

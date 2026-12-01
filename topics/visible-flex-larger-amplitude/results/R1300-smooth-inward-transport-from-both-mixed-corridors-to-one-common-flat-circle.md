# R1300. Smooth transport from both mixed corridors through the full inward shoulders to one common flat circle

**Proved for the fixed R1291 metric.** Arbitrary smooth second-form Cauchy data sufficiently close to the reference at either true negative end of R1298 propagate over the *entire* adjacent shoulder, through its infinitely flat curvature zero and across the whole closed developable window. The width and the material comparison circle are fixed. The map costs one angular derivative in the unweighted estimates below. It includes smooth dependence on the incoming data and on a smooth phase. In particular both genuine mixed-strip solutions can be propagated to the same material circle. Equality of their two shape coefficients there is necessary and sufficient for equality of all shape data throughout the overlapped window. Position and frame require a single further comparison of actual rigid frames if placements have already been fixed on the other route.

This is propagation *toward* the zero from both sides. R1295 started with one particular ruled family already continued across its two flat boundaries and propagated outward on two strictly hyperbolic rectangles. Here the data on the curved banks are free smooth functions produced from the two mixed cylinders. They need not be analytic in angle and need not arise from the R1292 ruled donor. The construction gives a return function and its exact world test. A nonrigid common zero jointly with both positive shoulder equations, and a motion of the required amplitude, remain open.

## 1. Fixed material domains and data

Use the longitude $q$ modulo $2\pi$, the transverse material coordinate $v$, and the single metric of R1291
$$
 G=E(q,v)^2dq^2+\sigma^2dv^2,\qquad E=W(1-\gamma\cdot y),\quad
 y'=i\sigma e^{i\theta},\quad \theta'=p .
$$
Put $v_*=\pi/4$, $d_{\mathrm{flat}}=1/2048$, and $b_\pm=v_*\pm d_{\mathrm{flat}}$. The scalar $d$ below is a curvature variable, distinct from this fixed material half-width. From the left incoming end $v=-\pi/4$ advance in increasing $v$ through $b_-$ and up to $b_+$. From the right incoming end $v=1$ advance in decreasing $v$ through $b_+$ and up to $b_-$. Both developments therefore contain the same entire window. The reference obeys
$$
 \Delta=K\det G=-EE_{vv}=-p D,\qquad
               D=\sigma WE\,\gamma\cdot e^{i\theta}>.021.             \tag{1}
$$
The last bound follows on these actual compact intervals from R1295, §1. Formula (1) defines a smooth, strictly positive $D$ even where $p=0$. The reference outward normal is $Oe^{i\theta}$, where $O$ is the actual normal frame of the center curve. Write its reference coefficients $L_*= (II_*)_{qq}=WE\gamma\cdot e^{i\theta}>.045$, $M_*=(II_*)_{qv}=0$. Here and below $d_*=1/L_*$ denotes the reference reciprocal curvature; $d_{\mathrm{flat}}$ remains the fixed material half-width. All reference coefficients and their derivatives of each fixed order are bounded. These two strictly positive lower bounds are used throughout.

Let $\tau$ be distance in the *material* $v$ parameter from the respective incoming end, so $v=v_{\rm in}+\epsilon\tau$ with $\epsilon=+1$ on the left and $-1$ on the right. On both intervals
$$
                  (\partial_\tau p)_+\le C p .                      \tag{2}
$$
Indeed, near the first flat boundary encountered the explicit switch $S((|v-v_*|-d_*)/d_*)$ of R1291 increases with distance *away* from that boundary, and is nonincreasing in this time. On the entire window it is zero. On the complementary compact portion of either incoming interval where a positive derivative could occur it is separated from zero and smooth. Thus (2) holds with a single finite constant. In particular it does not use a bound on $|\partial_\tau p|/p$. Reversing this sign argument to start arbitrary smooth data from the zero into positive $p$ would be unjustified.

Write $a=E_v/E,\ e=E_q/E,\ c=EE_v/\sigma^2$. Incoming data consist of $L=(II)_{qq}$ and $M=(II)_{qv}$ on the actual material circle. The third coefficient and the complete Codazzi equations are
$$
 N=(II)_{vv}=(M^2-pD)/L,\qquad
        L_v=M_q+aL-eM+cN,\qquad  M_v=N_q-aM .                      \tag{3}
$$
These follow by computing the Christoffel symbols of $G$, as in R1295, §3. The positive margin of $L_*$ permits a neighborhood with $L>0$. In particular the true negative output of a solution of R1298 gives these data via $II=\nabla^2_GZ/n$, with $n$ the consistently signed vertical normal there. For its southern chart $x=2\pi-v$, the mixed coefficient with a $v$ index changes sign. For its northern chart $x=v$ it retains its sign.

## 2. A symmetric evolution with a one-sided time coefficient

Put $d=1/L$, $z=M/L$, $Y=\partial_v-z\partial_q$, and retain the smooth $D$ in (1). Rewriting (3) gives
$$
 \begin{split}
 Yd+d z_q&=-d[a-ez+c(z^2-pDd^2)],\\
 Yz+pD d\,d_q&=-pD_q d^2-2az+ez^2-cz(z^2-pDd^2).
 \end{split}                                                        \tag{4}
$$
For example the differentiated combination $N_q-2zM_q+z^2L_q$ is exactly $-p(Dd)_q$. This gives the second row after division by $L$ including the indicated $D_q$ term. There is no inverse power of $p$ in (4).

Temporarily replace $p$ by $p_\delta=p+\delta$, $0<\delta\le1$, in every occurrence in (4), keeping the physical $E,a,e,c,D$ fixed. This defines a regularizing system, without claiming that its auxiliary shapes satisfy the physical Gauss equation. Set $w=\sqrt{p_\delta D}\,d$. For fixed $\delta$ this is an invertible change of unknown. Its complete equations are
$$
 \begin{split}
 Yw+wz_q
  &=\left[\frac{(p_\delta)_v}{2p_\delta}
      +\frac{D_v-zD_q}{2D}-a+ez-cz^2+cw^2\right]w,\\
 Yz+ww_q&=-\frac{D_q}{2D}w^2-2az+ez^2-cz^3+czw^2 . 
 \end{split}                                                        \tag{5}
$$
In increasing $\tau$ multiply the original spatial terms and regular sources by $\epsilon$. The full angular principal matrix on the left becomes
$$
            \epsilon\begin{pmatrix}-z&w\\ w&-z\end{pmatrix}.
$$
The exceptional zero-order term is $h_\delta(\tau) w$, with $h_\delta=(\partial_\tau p)/(2(p+\delta))$. It depends only on time, and $h_\delta\le C/2$ by (2). All other right-hand terms are polynomials in $w,z$ with fixed smooth bounded coefficients. In particular commuting with any number of angular derivatives produces no commutator with $h_\delta$. It may have very large *negative* size.

For each $\delta$ use at the entry the given $(d_{\rm in},z_{\rm in})$, or equivalently $(\sqrt{p_\delta D}\,d_{\rm in},z_{\rm in})$. The proper reference for the uniform estimates is $(w_{*,\delta},0)=(\sqrt{p_\delta D}/L_*,0)$ on the full interval. The first-row residual can be computed without differentiating the square root in estimates. Indeed $d_{*,v}=-d_*[a-cpDd_*^2]$ at $z=0$, so the change $p\to p_\delta$ contributes a first-row residual of size $O(\delta\sqrt{p_\delta})$ if $c\ne0$. More explicitly, with the convention left minus right that residual is $-\epsilon c\delta Dd_*^2w_{*,\delta}$ in the $\tau$ equation. Thus it is precisely zero when $c=0$; in all cases it is uniformly $O(\delta)$ in every angular grade. The second residual is also $O(\delta)$: the quadratic terms $w_{*,\delta}(w_{*,\delta})_q+(D_q/2D)w_{*,\delta}^2=p_\delta d_*(Dd_*)_q$ differ by $\delta d_*(Dd_*)_q$ from their reference values. Because $Dd_*=\sigma$ in this particular input those values and this second residual in fact vanish identically. Bounds on true time derivatives of $w_{*,\delta}$ are not assumed in these estimates.

## 3. Uniform full-width estimates and recovery of all unweighted jets

For an integer $j\ge0$ let $\mathcal E_j=\|(w-w_{*,\delta},z)\|_{H^j_q}$. A fixed $j_0=4$ is more than sufficient for the low energy. Work first on a compact set of low norms bounded by the reference low norms plus one. In the difference equation the principal matrix is real symmetric. The difference of matrices multiplying the reference angular derivative is linear in $w-w_{*,\delta},z$ against a uniformly smooth-in-$q$ coefficient. Pair the first $j$ differentiated equations with the corresponding derivatives of the difference and integrate over the whole circle. Periodicity gives at most $\tfrac12\|\partial_q{\mathsf A}\|_\infty$ times the squared energy from the principal term. The singular coefficient gives exactly $h_\delta\sum_{i=0}^j\|\partial_q^i(w-w_{*,\delta})\|_2^2$, bounded above by $(C/2)\mathcal E_j^2$. The reference residual has norm $\le C_j\delta$ in every such grade. All coefficients of the remaining polynomials and the reference angular derivatives have fixed uniform $q$ norms.

The Leibniz formula on the circle, or its product bound $\|fg\|_{H^j}\le C_j(\|f\|_\infty\|g\|_{H^j}+\|g\|_\infty\|f\|_{H^j})$, gives the inequalities
$$
 \frac{d}{d\tau}\mathcal E_{j_0}\le C_0(\mathcal E_{j_0}+\delta),\qquad
 \frac{d}{d\tau}\mathcal E_j\le C_j(\mathcal E_j+\delta),\quad j\ge j_0, \tag{6}
$$
as long as the fixed low bound holds. For the angular commutator the two factors are bounded by $\|\partial_q{\mathsf A}\|_\infty\|\partial_q^jU\|_2$ and $\|\partial_q^j{\mathsf A}\|_2\|\partial_q U\|_\infty$, with $U$ the difference. The high factor in the latter has only a reference term plus $C_j\mathcal E_j$. No constant in (6) depends on $\delta$. A zero energy can be treated by a positive smoothing of its square root.

The two time intervals have fixed length less than two. Choose the entry $H^{j_0}$ distance from the reference and then $\delta$ small enough that Gronwall in the first inequality stays within the low bound throughout. For fixed $\delta$, smooth symmetric hyperbolic existence on a periodic circle and its usual continuation as long as the low Lipschitz norm is finite apply to (5). One direct construction uses Fourier cutoffs in $q$ on the symmetric system, the integrated angular energies just derived on these approximants, compactness at one lower grade, and the difference energy for uniqueness. Fixed $\delta$ makes its time coefficient bounded. The continuation argument across finitely many time charts uses (6); no uniform absolute bound on $h_\delta$ is needed there. The second inequality now gives every higher angular bound on the same full time interval for smooth entry data.

To recover $d$ uniformly, use the first equation of (5) divided back by $\sqrt{p_\delta D}$ *before* taking a limit. It is the ordinary scalar transport
$$
 (\partial_\tau-\epsilon z\partial_q)d
       =\epsilon d[-z_q-a+ez-cz^2+cw^2].                           \tag{7}
$$
It gives $d$ along a real circle flow with bounded derivative, and preserves the sign of the entry. The coefficient and its $k$ angular derivatives require $z$ through grade $k+1$. Comparing with the corresponding equation for $d_*$ gives, for $j\ge j_0$,
$$
 \sup_\tau\|d-d_*\|_{H^{j-1}}
 \le C_j\{\|d_{\rm in}-d_{*,{\rm in}}\|_{H^{j-1}}
       +\sup_\tau\mathcal E_j+\delta\}.                             \tag{8}
$$
Indeed the transport speed difference multiplies $(d_*)_q$. The residual of the reference in (7) is $O(\delta)$ because $w_{*,\delta}^2-pDd_*^2=\delta Dd_*^2$. The angular commutator of $z\partial_q$ obeys the same one-dimensional product estimate; its low $\|(d-d_*)_q\|_\infty$ is controlled at the base grade by (7) and (6). Starting with that grade before higher ones gives (8), with its right side linear in high data. This is the explicit one-derivative cost of estimating *unweighted* reciprocal curvature. The strict positive lower bounds on $d$ and $L=1/d$ on the whole interval follow by (7) and low closeness to the reference, decreasing the original low entry neighborhood once. An estimate for $w$ alone would not establish these bounds on the flat window.

For convergence apply the original regularized equations (4) in $(d,z)$, which now have uniform angular bounds of every prescribed order by (6)--(8). Their time derivatives of first order are uniformly bounded at one lower angular grade; repeated differentiation of these *original* equations gives all fixed mixed grades. It uses only derivatives of $p_\delta$, uniformly bounded because $p_\delta=p+\delta$, and no reciprocals of this factor. Compactness on the closed time interval and the circle, followed by a diagonal subsequence, gives $C^k$ convergence of $(d,z)$ for every fixed $k$ to a physical smooth solution of (4). In particular this gives two-sided continuous limits of all jets at the zero rim and through the entire window. No weak limit of $\sqrt{p_\delta}d$ is used there to infer the unweighted reciprocal. The regularized equations imply the exact physical equations (3) in the limit.

Uniqueness follows on the open interval before the zero by the symmetric hyperbolic difference energy at positive $p$. Take the continuous trace at its first rim. Inside the flat band the system becomes exactly
$$
 Yz=-2az+ez^2-cz^3,\qquad
 Yd=d[-z_q-a+ez-cz^2].                                              \tag{9}
$$
The first row is an independent scalar transport; the second is linear along its characteristics. Smooth solutions with those data are unique, in both time directions on the common existence interval. This proves uniqueness through the second rim and for the whole compactness limit. It also gives an independent description of the finite-width propagation on the window. No second-order data are being assigned freely on its opposite face.

Here are details on stability and dependence on the entry functions. For any two solutions before reaching the rim let their symmetric difference be $\Delta U$ and keep the first solution's principal matrix. The only new principal forcing is a quantity linear in $\Delta U$ multiplied by $\partial_q(w_2,z_2)$. The $h_\delta$ term remains exactly $h_\delta\,\Delta w$. At grade $j$ the product bound controls the additional high term by $C_j\|\Delta U\|_{H^{j_0}}\|(w_2,z_2)\|_{H^{j+1}}$ in addition to terms linear in the high difference, with constants uniform when the two base norms in a fixed low grade are bounded. Equation (7) for the unweighted difference has an additional source proportional to $\Delta z\,\partial_q d_2$. It costs the same finite surplus plus the one derivative needed for $\Delta z_q$; its coefficient bounds and Gronwall are as in (8). This provides continuous dependence in the smooth angular gradings. The estimates apply first at identical $\delta$ and then pass to the unique limits.

For a smooth parameterized family of incoming data on a compact small parameter set one can also differentiate the regularized systems. Each first phase derivative solves the same symmetric principal system, with the sole singular term $h_\delta\,\partial_{\rm phase}w$ again dissipative from above, and a lower product of the unknown variation with the known angular derivative of the state. At the entry $\partial_{\rm phase}w_{\rm in}=\sqrt{p_\delta D}\,\partial_{\rm phase}d_{\rm in}$. Apply the difference estimates in the previous paragraph and differentiate (7). At each higher phase order the principal system on the highest derivative is unchanged; the forcings are products of lower phase derivatives of the states, with at most one additional $q$ derivative. Induction gives uniform bounds in every fixed grade with smooth entry data. Differentiating the original nonsingular system gives the mixed time and angular bounds, still uniformly in $\delta$. Compactness including the phase variable shows that the actual limiting family is smooth in phase as well as material variables. A family merely $C^1$ in phase with values in the smooth material topology has the corresponding $C^1$ conclusion: the first phase variation is the unique linearized solution by the same energy and flat triangular uniqueness. Differences of the linearized solutions obey the preceding difference bounds with the continuous differences of the entries and of the coefficients as sources. This gives continuous phase derivatives and convergence of the phase difference quotients at one fixed higher input grade for each requested grade. This argument does not require a monotone phase or an analytic initial trace. All estimates concern a local data neighborhood; they give no lower bound for a macroscopic deformation parameter.

## 4. Actual positions, both comparison functions, and the other world period

For each pair of physical output functions from (4), set
$$
                 L=1/d,\quad M=z/d,\quad N=z^2/d-pDd .
$$
Gauss is then exact by construction and the two Codazzi equations hold by (4). Use the orthonormal material frame determined by $\partial_qF/E$, $\partial_vF/\sigma$ and the chosen normal, with the consistent orientation of the reference. Their Gauss--Weingarten equations, and $\partial_qF,\partial_vF$ given by these same tangents with the indicated lengths, give a flat Euclidean frame/position connection. Equivalently in coordinates the frame equations are $\partial_i\partial_jF=\Gamma^k_{ij}\partial_kF+II_{ij}\nu$ and $\partial_i\nu=-II_{ij}G^{jk}\partial_kF$. Compatibility is precisely (3) and the Gauss equation already satisfied. Integrating this smooth system from the true incoming frame and point on the longitudinal cover gives a unique physical immersion. The incoming and new second forms agree on the bank, so full second jets agree there. The metric and coefficients are smooth on both sides; the first-order equations even recover higher jets whenever the incoming solution has the material regularity just used. There is no independent choice of a planar extrinsic rim.

The longitudinal position and frame deck of this development is conjugate to that of its true incoming bank by connection flatness. If the incoming loop genuinely closes with its frame, every propagated longitudinal loop closes with frame, including at the flat window. In particular this applies separately to the nonrigid small exact mixed families obtained by imposing the real half-deck condition of R1299. An unclosed R1298 input only gives its developing strip and retains its actual deck. The extension cannot turn a nonrigid parameterized mixed solution into a rigid motion on the larger domain, since restriction would yield a rigid motion of the original mixed solution. For any sufficiently small closed input anchored near the original world point and frame, (6)--(8) and the frame ODEs give spatial $C^2$ closeness of the entire extended strip to the reference. The reference torus had a regular injective signed normal product on $[-.317,.317]$ by R1291. On each extended *individual* closed strip, $C^1$ closeness of its normal maps gives a regular injective product on $[-.316,.316]$: a finite family of local inverse neighborhoods covers close material-normal pairs and compact separation controls the rest. This does not assert injectivity of two differently placed overlapping strips or certify a closed torus for arbitrary input pairs.

There is now a precise test at **one common material circle**, say $v=v_*$. Both oriented original $q,v$ coordinates are retained here. Let the two outputs be $(d_-,z_-)$ and $(d_+,z_+)$. Equality of the two scalar functions $d_--d_+$ and $z_--z_+$ to zero on the circle is necessary for coincidence of their consistently oriented shape tensors and sufficient for their identity on the entire overlapped flat window: apply (9) in both directions, then reconstruct $L,M,N$. The physical metric and connection being the same, at a fixed material $q_0$ a single proper rigid placement makes the points and all three frame vectors agree. Their longitudinal frame ODE then gives agreement all around the real circle, and their two-variable frame system or (9) gives agreement on the whole overlap, with all jets. With freely adjustable placements the two functions therefore give an exact test for attachment across the negative region. With placements already supplied by the central positive patch along another route, the relative proper rigid motion at $(q_0,v_*)$ must also be the identity. Its rotational and translational parts are evaluated from the actual two frames and two points. This last comparison is the transverse Euclidean deck and follows from neither of the two longitudinal decks.

Concretely, start with a genuine R1297 central immersion and put its actual two positive boundary heights into R1298. If the two positive returned normal derivatives match as material functions, the positive seams fix the planar placements and all second jets (R1298, §5). Their two negative outputs are actual data for this theorem. Evaluate their two scalar shape differences and the relative frame/point just described. Vanishing is now necessary and sufficient for the resulting exact constructed pieces to glue through the entire remaining negative region to a closed isometric immersion. Close to the reference, the assembled closed immersion is embedded and inherits a slightly smaller signed product by the same compact stability argument; that statement applies only after all the listed equalities. The reduction neither establishes a nonrigid joint zero nor guarantees continuation to the terminal four-mark position. It reduces the two formerly separate negative Cauchy interfaces to explicit outputs on a single fully covered circle while retaining the complete world period.

**Earlier results.** R1291 fixes the one physical torus. R1292 and R1295 construct the ruled family and the outward continuation for its specific incoming data. R1297 joins the two positive shoulders through their flat window. R1298 supplies the two nonlinear mixed responses and the positive-edge jet matching, and R1299 supplies the one real longitude closure on each mixed response. The inward comparison and the monotone-degeneracy energy above use the full data of that same torus.

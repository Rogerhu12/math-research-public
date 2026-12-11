# R1782. The first nonconstant radius jet obstructs finite tangent slopes

Consider a $C^{j+3}$ isometric immersion on a one-sided neighborhood of a waist of a metric $ds^2+R(s)^2dq^2$ with a positive smooth $R$, $q$ of period $2\pi$, and $j\ge2$. Assume
$$
 R^{(a)}(0)=0\quad(1\le a<j),\qquad R^{(j)}(0)\ne0.
$$
Use the horizontal rotating frame $e_r=(\cos q,\sin q,0)$, $e_q=\partial_qe_r$ and let
$$
 T=F_q/R=\frac{e_q-h e_r+w e_3}{\sqrt{1+h^2+w^2}},
 \qquad w(0,q)=0,\qquad U(0,q)=e_3,\quad U=F_s .
$$
If **only the two traces** $h(0,q)$ and $\partial_s^j h(0,q)$ are trigonometric polynomials, the waist must be a circle. The elevation slope away from the waist can have arbitrary spectrum. In contrast with [R1778](R1778-two-finite-tangent-angles-force-circular-parallels.md), neither direction angle is assumed to have finite spectrum.

## Actual force on the first varying parallel

Put $N=T\times U$, $h_0=h(0,\cdot)$ and $k=1+\partial_q\arctan h_0$. Differentiating the metric gives
$$
 T_q=-R_sU+nN,\qquad T_s=\beta N,\qquad
 U_q=R_sT+R\beta N,\qquad U_s=\gamma N.
$$
Consequently $n(0,q)=-k$, $\beta(0,q)=0$, and comparison of the $T,N$ components of $U_{qs}$ and $U_{sq}$ gives
$$
 n\gamma-R\beta^2=-R_{ss},\qquad R\beta_s=\gamma_q-2R_s\beta .
$$
On a subarc where $k\ne0$ the first equation determines every needed coefficient of $\gamma$ from lower coefficients of $\beta$ and the fixed radius. In detail, for $a=0,\ldots,j-2$, if $\beta$ vanishes through order $a$, the product $\beta^2$ has zero coefficient of order $a$. Given the previous vanishings of $\gamma$, this yields $\partial_s^a\gamma(0)=R^{(a+2)}(0)/k$. The second equation gives $R(0)\partial_s^{a+1}\beta(0)=\partial_q\partial_s^a\gamma(0)$. This advances both vanishings until the last step. Thus $T$ has zero transverse derivatives of orders $1,\ldots,j-1$, and
$$
 \partial_s^j T(0)=\frac{R^{(j)}(0)}{R(0)}
                         \partial_q(1/k)\,N(0).
$$
Since $N(0)$ is the negative horizontal quarter turn of $T(0)$, the azimuth $\theta=q+\pi/2+\arctan h$ has
$$
 \frac{\partial_s^j h(0,q)}{1+h_0^2}
 =-\frac{R^{(j)}(0)}{R(0)}\partial_q(1/k).                        \tag{1}
$$
Indeed the earlier derivatives of $h$ vanish by the preceding identity for $T$ and the nonvanishing component along $e_q$. Such arcs exist since $k$ has mean one.

If $h_0$ is nonconstant, continue (1) as an identity of rational functions of $\xi=e^{iq}$. At any finite nonzero zero of $1+h_0^2$, even a multiple one, $k=1+i\xi h_0'/(1+h_0^2)$ has a simple pole. Its reciprocal is regular there. Elsewhere on $\mathbb C^*$ equation (1) makes $\partial_q(1/k)$ regular, so $1/k$ cannot have a pole there either. At zero and infinity a real nonconstant Laurent series of finite order has poles at both ends, giving $k\to1$. Hence $1/k$ is constant one on the sphere. This contradicts nonconstancy of $h_0$. The resulting tangent at the waist is a constant rotation of $e_q$, as claimed.

## An obstruction away from the waist

There is a second test for slopes $h,w$ of locally bounded finite orders on any regular parallel with smooth transverse dependence. Write $a=e_q-h e_r+w e_3$, $D=a\cdot a$, and
$$
 A=D(a_s\cdot a_s)-D_s^2/4,\qquad T_s\cdot T_s=A/D^2 .
$$
A simple complex zero of $D$ in $\mathbb C^*$ cannot move with nonzero transverse velocity. Otherwise $D_s\ne0$ there and $A$ is nonzero there. On some real interval $T_s$ is nonzero and orthogonal to $U,T$, so $U=\pm(a\times a_s)/\sqrt A$ with constant sign. Continue the identity $U_q=(RT)_s$ along a path avoiding the finite exceptional set to a slit neighborhood of the zero. The left side is regular there. The right side has a nonzero term of order $D^{-3/2}$ because $e_q\cdot a=1$ and $R D_s\ne0$. This contradiction uses bilinear products on continuation and requires no analytic extension of the original unknown immersion in the transverse variable.

## Six complete designs with free meridian

The [source](../scripts/r1782-normalized-direction-design.py) uses the same R1600 reference $r,H,b,z,e$ as R1778. Let $x$ be the reference parameter, $v=\tanh(dx)$ and $a_i,c_i,l$ independent clamped quintic splines on $N$ uniform cells in $1-\operatorname{sech}(k_0 x)$. Use
$$
 R=r e^l,\quad h=\mathrm{head}\,H\sin(2q)+r^2\sum_{i=1}^J a_i\sin(2iq),\qquad
 w=-2eb\sin(2q)/r+v^3\left[r c_1\sin(2q)+r^2\sum_{i=2}^J c_i\sin(2iq)\right].
$$
Integrate $R T$ with zero angular mean, adding the vertical translation $\mathrm{height}\,z$. The horizontal half-turn and vertical oddness of $T$ give closure. Reflect across the waist. Parities give smoothness there and at the poles in coordinates $(R\cos q,R\sin q)$ the horizontal correction is $O(R^3)$ and the vertical term through order two is a constant plus radial and second-harmonic quadratics. The R1778 estimates with two scaled derivatives persist since the normalizing factor differs from one by $O(R^2)$ at a pole.

Target $\operatorname{diag}(\langle E\rangle,R^2)$ in $x,q$ with $E=|F_x|^2$. For an exact solution $ds=\sqrt{\langle E\rangle}\,dx$. At zero $F_x=\mathrm{height}\,L e_3$ since $b=O(x^3)$ and the horizontal data are even. The first spline cell is analytic on its right germ, including the angular primitive and the conversion to $s$. The radius is nonconstant on this germ. Otherwise continue the same polynomial piece in $1-\operatorname{sech}(k_0 x)$ to infinity, where $r\to0$ and the polynomial stays bounded. Thus some finite $j$ applies, and the two $h$ traces in (1) remain finite Fourier sums after the scalar change of parameter. This excludes an exact noncircular stroke at **every fixed order**. It gives no uniform error floor for growing orders.

For each HIGHER_POWER row the inverse design starts at zero coefficients except $l=.035$.

|case|height|$k_0$|$d$|$N$|$J$|head|penalty|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.94|.57|1.4|16|8|.512|.025|
|1|.88|.68|1.7|17|8|.513|.038|
|2|1.01|.57|2.2|20|9|.537|.045|
|3|.92|.48|2.8|21|10|.514|.014|
|4|.97|.44|1.6|18|8|.518|.075|
|5|.86|.73|3.1|19|8|.53|.022|

The quarter-shift opposite-chord contrast targets are $.445,.53,.60,.641,.665$ for cases 0 and 3, $.57,.603,.625,.652,.665$ for 1 and 4, and $.665$ throughout for 2 and 5. The whole phase shift has the same spectral error against this one fitted metric as the unshifted map. Such a shift alone still has congruent images. Each fit changes its target during optimization.

Damped Gauss–Newton uses the analytic local jet differential, $8J+12$ half-turn angles and five levels per cell plus the physical grid. The per-stage budgets are 51, 72, 104, 141, 220, with curvature weights $.50,.38,.61,.93,1.6$ times the listed penalty. Charge curvature magnitude above $3.01$, norm above $1.623$, weighted support below $.024$ at offset $.332$ and $R/r$ outside $[.72,1.27]$. Only individual steps are capped, at $.19$ for the log radius and 4 overall. The Jacobian check uses seed 1782 and centered step $10^{-6}$.

Use the two physical audits of R1778 with 100 and 160 angles per half-turn. Entries in pairs are the coarse and fine maximum spectral errors after each stage. Last are the three final normalized entry errors, using the geometric mean scale for the mixed one.

|case|51c|51f|72c|72f|104c|104f|141c|141f|220c|220f|$xx$|$xq$|$qq$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.00044899108192830717|0.0004483740817284865|0.0016146844557889395|0.0016168184744684844|0.004922439271101364|0.004920662093264916|0.011032120927978228|0.011090149562451801|0.019459092434086278|0.019616600793348482|0.019616600793348482|0.00296777289570522|8.881784197001252e-16|
|1|0.005258173543559064|0.005249875445346497|0.0054939070172483895|0.005529384774845436|0.009799408201733417|0.009791690237626716|0.0180812242380175|0.018016387431486924|0.025602942083868818|0.025535524587775305|0.025535524587775305|0.0038611847153314756|8.881784197001252e-16|
|2|0.01932914804646857|0.01941165232495745|0.014194509058840676|0.014327791978783422|0.019156079271134274|0.019245945887511384|0.022560056983834897|0.022627704326439346|0.02455441552622406|0.024630878254905175|0.024630878254905175|0.0033514309038205803|8.881784197001252e-16|
|3|0.00027086251761199165|0.0002711262022860872|0.0007468825258258871|0.0007535726362639661|0.0035760684638221907|0.0035760684651400254|0.009770687739117712|0.009797109610137023|0.018346183000530925|0.0184532902498189|0.0184532902498189|0.0021623103819378557|8.881784197001252e-16|
|4|0.0031890089158503887|0.003200077406006585|0.0063969377281363204|0.006419289164767417|0.011493129710400396|0.011545506589264898|0.018743701640959287|0.018829641816413334|0.022982216671086908|0.023086289514537173|0.023086289514537173|0.003945383237936494|8.881784197001252e-16|
|5|0.011877101207601326|0.011848097268063018|0.010494271598809668|0.010491355565776406|0.013302427742601042|0.013248690486118875|0.01761578836357658|0.017491734405125525|0.024553711173673554|0.024458243783028077|0.024458243783028077|0.003124333217866871|1.1102230246251565e-15|

On the last fine grid the ratio is the waist contrast divided by twice maximum norm. The product is curvature magnitude times twice maximum norm. The peak location refers to the spectral error. Speed is $\sqrt{\langle E\rangle}/R$ and determinant is relative to the radial target, both minimized. Opposite points realize the diameter formula by central symmetry in the continuum.

|case|curvature|norm|support|gap|$x$|$q$|speed|det|ratio|product|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|3.649982772299607|1.625111251656924|0.12221839691157799|0.6597160988850409|0.21666666666666667|0.0|0.20494571047824944|0.9860370972157853|0.2029756726539215|11.863256143236047|
|1|3.3953275190501793|1.625569533681993|0.11187397500225132|0.6569259782294272|0.16666666666666666|0.0|0.1915869444053632|0.9818676463826853|0.20206025168959038|11.038681943680077|
|2|3.1997048356338476|1.6250463687325962|0.1342865650146621|0.6590207013894654|0.18333333333333332|0.0|0.22002269245025913|0.9829990926611715|0.20276981447103196|10.399337448325825|
|3|3.867742544808717|1.6244397227839573|0.11876988905387635|0.6613045707839146|0.18333333333333332|0.0|0.20068086477348396|0.9872883014896728|0.20354851014433883|12.56582925457758|
|4|3.359495482337892|1.6253235899170884|0.1273885809871557|0.6589232104190855|0.25|0.0|0.1841419021549627|0.982859240741747|0.20270523805437993|10.920534515327326|
|5|3.837423269772204|1.6254974261688468|0.1084260235154536|0.65781239092486|0.13333333333333333|0.0|0.18716732484450457|0.9829773550247703|0.20234187404260165|12.475443296270315|

All six Jacobian checks have maximum absolute discrepancy below $1.9\cdot10^{-9}$. The smallest final fine-grid error is $.01845329$ in case 3. All six exceed the desired stroke on the sampled chord test but also exceed the curvature limit, even case 2 with product $10.3993$. In particular machine-sized angular errors leave substantial transverse errors. These grids neither establish embedding nor certify a tube.

[The six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48704788326) use Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. The untracked projective-tangent-ring-design.npz contains the case, states, training abscissas, knots, history and audits.

|case|job|accepted steps|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149713105727|51/72/90/141/32|16979|4f57c437cf4d0c411bcf9bdfda75966e971471da063563da92d2a2f71e9fc214|
|1|149713105619|51/42/14/16/48|17638|f72194aa1c36aafed0922c107ac14d135d4f7b31f3c5ed58f6da5398b499818a|
|2|149713105735|51/40/38/52/41|21685|9b48420ca2aaafefc297f2cd7b2e9effef60ef6f3600c289a9773ef3c715f9a9|
|3|149713105958|51/72/104/141/220|24617|655610fb01c49d92e4c86ad0a8d8ee97733512366f7a474afe7b674601c7855c|
|4|149713105659|51/72/104/141/153|18407|8ed36b27df2d025e9b3ab876dd187cc18016c5d00cb7962b278607ce9bde0d8e|
|5|149713105275|47/17/41/27/21|18954|d3e4fd05b1418e746865909db4674e5765df697dbcd50309780ea0c6fbc60f4d|

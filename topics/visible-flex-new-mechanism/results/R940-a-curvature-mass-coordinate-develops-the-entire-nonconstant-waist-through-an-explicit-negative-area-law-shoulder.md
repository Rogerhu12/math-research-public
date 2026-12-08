# Developing the whole physical waist across a prescribed negative-curvature shoulder

Let $x$ be periodic arclength on a closed plane curve $\Gamma$ of length $2\pi R$ with $0<\kappa_{\min}\le\kappa(x)\le\kappa_{\max}$. Assume its curvature has two continuous derivatives. Give its exterior strip the metric $J(l)^2dx^2+dl^2$, starting at a literal open cylindrical waist with $J(0)=1,J_l(0)=0$. For the area-depth variable $z$ in this application,
$$
 dz/dl=J,\qquad J(z)^2=1+\lambda^2 z^4/6,\qquad J_l=\lambda^2z^3/3,\qquad K=-d^2=-\lambda^2z^2.
$$
This realizes exactly the quartic $W(A)=R^2+\lambda^2(A_f-A)^4/(96\pi^4R^2)$ with $z=(A_f-A)/(2\pi R)$. It differs from prescribing $K=-\lambda^2l^2$. Starting at $X=\Gamma+he_y$, the complete periodic strip has a classical Gauss–Codazzi development throughout every closed interval on which $J_l<\kappa_{\min}$. No smallness of $\kappa_x$ or distant cap hypothesis enters this assertion.

The earlier [long physical shoulders](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md) give the same scalar envelope for a different arclength law and also certify their own normal tube. Here the area law, its whole-angle mass evolution, the source-faithful nonconstant waist and the subsequent closed polar input are fixed separately.

### Angular transport without a derivative-dependent lifespan

In the orthonormal frame $(T,V)=(X_x/J,X_l)$ use second-form entries $(k,m;m,n)$, oriented by $k(x,0)=\kappa(x)>0$. Then $kn-m^2=-d^2$ and
$$
(Jk)_l=m_x+J_l n,\qquad (J^2m)_l=J n_x.
$$
Put $p=1/k$, $q=m/k$, $r=p+q/d$, $s=p-q/d$. The initial traces of $r,s$ in the construction are both $1/\kappa$. Write $h_1=J_l/J$. In the mass angular coordinate $y_x=Jk$, fix its time-dependent origin by $y_l=qk+E$, $E(0,l)=0$ in the moving $y$ coordinate. The first conservation identity gives $E_y=J_l n/(Jk)=-h_1d^2rs$. One obtains
$$
\begin{aligned}
(\partial_l+(E+d)\partial_y)r
 &=\tfrac{d_l}{2d}(s-r)+h_1s(1+d^2r^2),\\
(\partial_l+(E-d)\partial_y)s
 &=\tfrac{d_l}{2d}(r-s)+h_1r(1+d^2s^2).
\end{aligned}
$$
For a periodic curve of mass period $L$, $L_l=E(L)-E(0)$, not zero in general. Use $\xi=2\pi y/L$ on the fixed circle. The common drift in the $z$ equation has derivative $-(J_z/J)d^2(rs-\overline{rs})$ and vanishes at $\xi=0$. The two additional speeds are $\pm2\pi d/(LJ)$. Thus positivity and the mass-period equation give a two-sided bound for $L$ on every compact interval used below.

The maximum of $r,s$ grows at most like the scalar solution $M'=h_1M(1+d^2M^2)$. The minimum stays at least $1/\kappa_{\max}$, since the off-diagonal relaxation and $h_1$ are nonnegative. The scalar upper bound with $M(0)=1/\kappa_{\min}$ is
$$
M(l)=J(l)/\sqrt{\kappa_{\min}^2-J_l(l)^2}.
$$
This follows by differentiating $J^2/M^2$ and using $J_{ll}=Jd^2$. The $y$ derivative equation for $r_y$ has diagonal coefficient $-d_l/(2d)+3h_1d^2rs$ and off-diagonal coefficient $d_l/(2d)+h_1(1+d^2r^2)$. The same equations with $r,s$ interchanged bound the maximum absolute derivative by $D'\le h_1(1+4d^2M^2)D$. This is the step that controls a steep but smooth nonconstant waist: the angular derivative of the transport velocity contains only bounded values of $r,s$. A second differentiation has the same positive exchange part and remaining coefficients bounded in terms of $M,D,J,d$. Its other terms are bounded by the first-derivative estimate. The classical characteristic and continuation construction from positive initial $z$ therefore reaches every interval in the statement.

For clarity at $z=0$, start at $z=\delta$ with $r=s=p_0(\xi)$, where $p_0=1/\kappa$ expressed in the initial Gauss angle, and choose $L(\delta)=2\pi J(\delta)$ for exact physical perimeter. The scalar bounds from $\delta$ converge on every stated compact interval to the bounds displayed above. The derivative estimate does depend on the finite initial angular derivative through $D(\delta)$. In the fixed $\xi$ coordinate, subtracting the two equations gives $(r-s)_z+(r-s)/z=O(z)$ near zero: the two additional speeds are $O(z)$, all angular derivatives are uniformly bounded, $J_z=O(z^3)$ and the common drift is $O(z^5)$. This bound also holds for the first $\xi$ derivative by the uniform second derivative estimate. Since the difference initially vanishes, $r-s$ and its angular derivative are $O(z^2)$. The equations now bound the individual $z$ derivatives and mixed first-angular derivatives at zero. Compactness in $C^1$ in angle and passage in the equations give a classical solution with the stated trace. Uniqueness with this trace follows from comparison of two solutions in normalized coordinates: the positive singular exchange has nonpositive contribution to the maximum absolute difference. On a common positive interval the remaining terms, including drift and $L$ differences, are bounded by a locally integrable coefficient times that difference and $|\Delta L|$. Grönwall followed by $\delta\downarrow0$ gives equality.

Recover the material coordinate by $x_y=p/J$ and $x_l|_y=-(q+Ep)/J$, where the second formula means the derivative of $x(y,l)$ with $y$ held fixed. Compatibility is $(p/J)_l=-[(q+Ep)/J]_y$, obtained by adding the two transport equations. The circulation of $x_y$ equals $2\pi R$ and remains constant under the evolving mass period. The second form is recovered by
$$
 k=2/(r+s),\quad m=d(r-s)/(r+s),\quad n=-2d^2rs/(r+s).
$$
Integrate $X_l=V$, $T_l=mN$, $V_l=nN$, $N_l=-mT-nV$ from the actual waist frame and $N(0)=\Gamma''/\kappa$. The Gauss–Codazzi identities propagate the three angular frame equations and $X_x=JT$. All initial data and coefficients are periodic, so the resulting world surface closes in angle. The metric is positive and the world two-jets agree with the flat cylinder at $l=0$. This provides an immersion and local principal-curvature bounds. Global normal injectivity requires a separate argument.

### Quantitative design range

The trace $2(1-d^2rs)/(r+s)$ decreases in either positive variable. At $r=s=w$ the principal curvatures are $1/w$ and $-d^2w$. Since the determinant is fixed, the positive curvature is at most $\kappa_{\max}$ and the magnitude of the negative curvature is at most $d^2M$. For the radius-$300$ weak seat, $\lambda=.12$ and $0\le z\le .45$, one has $J_l\le.0004374$ and $d^2M<.883$. This applies to the entire periodic strip under the stated global $\kappa$ interval. The development remains regular through $z=.78$ because $J_l<.00228<1/300$, but the larger interval has a weaker curvature bound. The resulting positive-width core may be used together with an actually movable exterior. A completed second cap, a whole-sphere tube and exact common metric on that exterior remain separate requirements.

### The changed complete physical input and the nineteenth primitive

The first execution (48156365812) stopped at depth zero. A Fourier primitive of the sampled, strictly positive reciprocal curvature had a negative cell increment. The replacement uses the positive differences of the actual inverse initial Gauss map to initialize the finite-volume masses. A positive quadrature is used in each subsequent inverse, and both positive characteristic fields are interpolated separately. Run **48157145272**, job **147799500520**, completed in 66.35 seconds. Archive **16213227272**, 33295835 bytes, SHA-256 **07bde891b0a26508febc8374ee2e50fa9f241d4c46820d44ed458ff933423fa0**. Driver blob 540768719018a2f5bcb2702576152560f9efae00, corrected mass kernel 3de3168b1c5b686fbcb16eac47c8d3023506eb94, trigger afbc8ceb8cfe321157095aa2a025ea8020184f02.

The complete nominal polar sphere uses its actual tenth cap, the new exact-law development up to $z=.43$, and a smooth position blend beyond it reaching inside the previous cap rim. Of 12 actual blending/height choices the smallest sampled curvature with the position and support checks was 1.49747305 for outer blend endpoint .60 and zero height shift. The sampled circumradius diameter bound was 9.48910510, sampled support .13661529, and regular sampled area Jacobian remained positive. This fails the desired focal bound even as a finite test. The 2048/4096 Gauss-angle grids differed in position by .00039832 and in $X_{uu}$ by 3.378. The reported world-jet diagnostics are not a continuous certificate. In [the two target-independent orbit calculations](R940-an-orthogonal-area-evolution-from-the-physical-open-waist-tests-every-possible-rotational-metric-on-the-same-hemisphere.md) the first 0.01 residual occurred at $A=11.06882$ and the 0.10 crossing at $A=10.04293$ on both independent grids. The finer mean-curvature flux discrepancy there was .0007734. The late near-pole values lost that identity. A more general movable outer region must remove the true strain and focal defects.

The same run separately used the independent nineteenth-waist primitive 06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98 and its literal height 1.092, with 8192 mass angles, 1024 physical angles and 1200 time steps to $z=.45$. The archive member `actual-nineteenth-waist-quartic-area-development-through-045.npz` has $X,X_u,X_z,X_{uu},X_{uz},X_{zz}$ in that order. The period error was $3.397\,10^{-5}$ and the frame orthogonality error $1.47\,10^{-14}$, but direct angular differentiation gave errors .00351339 for $X_u$ and .02746210 for $V_u$. Independently interpolating these six slots does not make them derivatives of one physical function. The exact mathematical Cauchy solution and its numerical approximations should be distinguished. The concentrated-grid refinement uses 65536 and 131072 Gauss angles and evolves independent fixed-material variations for the same *area* law. Source 7cf77a29e953d53f218a2a261ba5ed598a361387, blob 7ca05a3d032b2fa1415c5b00f5c616d764c8a021, trigger 099c4a871f19a475f5d8debbaf4c0ddab5460e3a.


### Eight actual changes of the exterior and the full polar disk

The outer-chart computation restored the saved nominal shoulder and polar world. Its numerical shoulder is now one position function. Subtract the literal waist and the vertical coordinate, interpolate the displacement and its two depth derivatives by quintic Hermite polynomials, and then differentiate that same periodic displacement in angle. For this finite world approximation the six evaluated slots are derivatives of one map. The exact Cauchy solution still needs its own approximation bound.

On every complete sampled material circle the target is the angular mean of all three actual Gram entries. With a fixed smooth circle action the Haar average of the pullback physical tensor is positive, is invariant, agrees with any invariant open collar and has the regularity of the original tensor at the pole. If any invariant tensor gives log error at most $e$, its inequalities with every pullback also hold for their average, so the log error against the average is at most $2e$. Thus no prescription of a single radial scalar precedes this shape solve. The moving exterior functions cross the former literal polar seam. A signed independent differential test of the full mean-relative eigenvalue and principal-curvature derivatives gave absolute errors below $9.3\,10^{-12}$.

Run 48159365215, job 147807402124 (32.58 seconds), made eight actual position changes in 882 real ambient coefficients. The independent complete-ring log maximum fell from .7070356012 to .2778853020 and its RMS from .17961015 to .11212443. With $r=.955$ the sampled $r\max|\kappa_i|$ fell from 1.42992441 to 1.15403915. The last sampled point-diameter bound and positive-flow support were 9.51876699 and .13694235. The physical focal bound and complete radial metric are both still outstanding. Source a86b5b89175817b33a314be17533852cd2ed32d1, blob 01553de2810dc4fdb42c355f530d42fb6f83796a, trigger 573aeba43dc09350a4f988323596f614a0a1640e, artifact 16212674652, 26417 bytes, SHA-256 fad67915b38647cfaa1a5d97afd739598da6bfa22d7ca94a8d775f48148dd67e.


### Independent concentrated nineteen-waist calculation

Run **48158130571**, job **147803008066**, took 562.10 seconds. Artifact **16213413331**, 15486652 bytes, SHA-256 **6d754b8bc81f98a353d1b74d5f7eac19cbf6d275cb97a83e09c078debafb3d83**, contains `actual-nineteenth-waist-concentrated-area-law-131072.npz` and its 65536-angle counterpart. Each records the same fixed 1024 material angles and the complete grid from $z=0$ to $.45$, including $.43$, with the six slots $X,X_u,X_z,X_{uu},X_{uz},X_{zz}$. The physical arclength array is `physical_l`.

At 131072 concentrated Gauss angles, 6772 time steps gave a maximum circumference error $1.92\,10^{-13}$. Independently advancing the first material variations along each fixed material ray gave maximum residuals $7.61\,10^{-10},5.65\,10^{-7},4.45\,10^{-8},5.67\,10^{-7}$ for $X_s-JE$, $JE_s-X_{ss}$, $V_s-X_{sl}$ and $N_s+JkE+JmV$. At $z=.45$ the second of these was $8.54\,10^{-8}$. Between the two concentrated grids the world six-slot discrepancies were respectively $2.07\,10^{-9},2.87\,10^{-7},1.68\,10^{-7},.003720,.0002340,.001040$. Direct angular Fourier differentiation on the retained 1024 material angles gave larger differences .00036657, .120986 and .008835 for the first and second world derivatives. These are three distinct tests. A Cauchy-to-physical-cap connection must differentiate its own single position interpolant and account for the difference from the ideal development. Neither empirical refinement nor the independent variation residual is a directed whole-parameter enclosure.

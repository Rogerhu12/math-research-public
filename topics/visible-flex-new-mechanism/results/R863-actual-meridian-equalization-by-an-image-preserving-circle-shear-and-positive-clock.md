# R863. Equalizing the actual marked meridian lengths without changing either full physical image

## 1. A finite periodic shear on a given real shell

Let $X:[0,1]\times\mathbb S^1\longrightarrow\mathbb R^3$ be a regular $C^2$ immersion of the *physical* moving annulus, with its hard material two-jets and actual circumferential labels. Other parts of a closed shell are left in their given places. All norms and derivatives below are formed from $X$ itself. Let $H_0(\phi)=\int_0^1 |X_t(t,\phi)|\,dt$ and fix the same target length $L>\max H_0$. This condition must be checked on the chosen source. The all-angle seed in R862 §5 is one source for which it is proved at the original central length. Its curvature remains the curvature of that input.

Choose a nonzero $C^2$ bump $\chi$ supported in the open interval. With $N$ a positive integer write $b_N=\chi(t)\sin(2\pi Nt)/(2\pi N)$, and define the length at a constant amplitude $a$ by
$$
 H_N(\phi,a)=\int_0^1|X_t(t,s)+a b'_N(t)X_s(t,s)|\,dt,\qquad s=\phi+a b_N(t).
$$
On any compact amplitude interval all integrands are bounded above. Their speeds are bounded below by the positive minimum singular value of $[X_t,X_s]$ on the given compact annulus, since the first coefficient in $(1,a b'_N)$ is one. Lift angle derivatives periodically. Uniformly in $(\phi,a)$ on each such compact set one has
$$
 H_N\longrightarrow \bar H,\qquad (H_N)_a\longrightarrow \bar H_a,\qquad
 \bar H(\phi,a)=\int_0^1\int_0^1|X_t(t,\phi)+a\chi(t)\cos(2\pi u) X_s(t,\phi)|\,du\,dt .
$$
Indeed $|s-\phi|=O(1/N)$ and $b_N'=\chi\cos(2\pi Nt)+O(1/N)$. The derivative of the vector in the norm with respect to $a$ is
$$
 b_N X_{ts}+b_N'X_s+a b_N' b_N X_{ss}.
$$
All discarded summands tend uniformly to zero, including the angular shifts in the unit tangent. For the remaining continuous periodic integrand with parameters in a compact set, partition $[0,1]$ into $N$ intervals. Replacing $t$ by each left endpoint while retaining its fast phase changes the integral by at most the common modulus of continuity at $1/N$. The integral on that cell now equals precisely the phase average times its length. Undoing the replacement after averaging costs the same modulus. Apply this also to the derivative integrand; it proves the two claims without assuming differentiability of $X$ above order two. Moreover $(H_N)_\phi$ is bounded independently of $N$ on every compact parameter set, by $\int(|X_{ts}|+|a b_N'|\,|X_{ss}|)$.

The averaged norm is even in $a$ by phase translation. With $V=X_t+a cX_s$, $c=\chi\cos(2\pi u)$, its second derivative is
$$
 \bar H_{aa}=\int\!\!\int \frac{c^2 |X_t\times X_s|^2}{|V|^3}\,du\,dt>0 .
$$
It is bounded below on compact amplitude sets by compactness and the nonzero support of $\chi$. The lower bound $\bar H\ge |a|(2/\pi)\int|\chi|\,\min|X_s|-\max H_0$ is coercive uniformly in $\phi$. Thus there is one positive averaged root $\bar a(\phi)$ with $\bar H=L$. Take constants $0<a_-<\min\bar a\le\max\bar a<a_+$ and a margin $\delta>0$ so $\bar H(\phi,a_-)\le L-\delta$, $\bar H(\phi,a_+)\ge L+\delta$ at every angle. On this strip $\bar H_a\ge c_*>0$. For every sufficiently large finite $N$, the corresponding height gaps have their signs and $(H_N)_a\ge c_*/2$ throughout the strip. There is exactly one root **in this strip**, all around the circle; roots outside that strip are irrelevant to the branch. Its derivative $a_N'=-(H_N)_\phi/(H_N)_a$ has a uniform bound $C_*$. Hence
$$
 \partial_\phi[\phi+a_N(\phi)b_N(t)]\ge1-C_*\|\chi\|_\infty/(2\pi N)>0 .
$$
This degree-one periodic angular map is a diffeomorphism on every material circle; it is exactly the identity in both hard collars. The length construction uses an actual finite $N$, not a limiting oscillatory surface.

For the second derivatives of this root no third derivative of $X$ is needed. For parameters $y=(\phi,a)$ set $f(t,y)=X(t,\phi+a b_N(t))$, $n=f_t/|f_t|$, $P=I-nn^T$. The Hessian of length at a fixed upper endpoint $u$ is
$$
 \partial_{ij}\int_0^u |f_t|dt
 =[n\cdot f_{ij}]_0^u+
 \int_0^u\frac{(P f_{ti})\cdot(P f_{tj})-(P f_{tt})\cdot f_{ij}}{|f_t|}\,dt .
$$
Differentiate a smooth approximation and integrate the term $n\cdot f_{tij}$ once. With $u$ fixed all displayed quantities converge uniformly under $C^2$ approximation on compact parameter sets and the uniform positive speed bound persists. The limiting derivatives are continuous, which proves the formula and $H_N\in C^2$. This is also the mixed-parameter formula for smooth deformations of the world. The implicit function theorem now gives $a_N\in C^2$. The possibly large $N$-dependent bound on $a_N''$ has not been used to establish positivity.

## 2. A common material clock and the other two metric equations

Write $f(t,\phi)=X(t,\phi+a_N(\phi)b_N(t))$ and $s(t,\phi)=\int_0^t |f_u|du$. The preceding mixed formula, now applied to the composed $f$, gives $s_{\phi\phi}$ for this single map. Set $\ell(r)=\int_0^r m$, with $m>0$ of class $C^1$ and $\ell(1)=L$. There is a unique positive radial inverse $T$ given by $s(T,\phi)=\ell(r)$. Its derivatives through second order are the implicit derivatives in R862 §4. The new position $Y(r,\phi)=f(T,\phi)$ is exactly $C^2$. The composition of the two circle/cylinder diffeomorphisms covers the entire original image exactly. On each endpoint $T=0$ or $1$, $T_\phi=T_{\phi\phi}=0$. If the speed and its first radial derivative on both hard ends agree with $m,m'$, and the hard speed there is constant around the circle, the identities give $T_r=1$, $T_{r\phi}=T_{rr}=0$. Thus the hard positions, all five physical derivatives, the stationary marks, and the same closed-shell assembly remain the given ones. This is an equality at the original world positions; choosing a different rigid placement at each phase is unnecessary.

For a fixed target $g=m^2 dr^2+D^2d\phi^2$ one obtains $|Y_r|^2=m^2$. Let $P_\perp=I-nn^T$ at $(T,\phi)$, $n=f_t/|f_t|$. The exact two remaining equations are
$$
 \frac{Y_r\cdot Y_\phi}{m}=n\cdot f_\phi-s_\phi,\qquad
 |Y_\phi|^2=|P_\perp f_\phi|^2+(n\cdot f_\phi-s_\phi)^2 .
$$
Both quantities involve the whole marked material flow. Their values need not be small at large $N$. If a parent is a physical body with quarter-phase action $QX(r,\phi-\pi/2)$ on its moving annulus and fixed marks on its stationary body, the two new complete phase images equal their respective old complete images. Each principal curvature, reach, diameter, true Hausdorff distance and exact normal-ball statement is invariant under this relabeling. An old finite-lattice value is not a continuous certificate and its new list of material labels generally changes. If the input body already fails a physical condition, this map retains the very same failing image. Spatial search directions must then change its geometry.

## 3. A finite, globally invertible representation for both labels

A numerical amplitude represented by one real finite Fourier series $\hat a$ gives a strict circle diffeomorphism whenever $\|b_N\|_\infty \sum_k |k\hat a_k|<1$. The absolute value test includes both positive and negative frequencies. One can instead enclose the actual minimum of $1+b_N\hat a'$ by directed trigonometric bounds. The signed residual $H_N(\phi,\hat a(\phi))-L$ is independently observable. Nodal length zeros by themselves do not prove it vanishes in the intervening arcs.

For the radial clock use $M\ge4$ and the single positive density, here written for a direct physical-to-source map $t=B(r,\phi)$,
$$
 B_r=\sum_{j=0}^M \binom Mj r^j(1-r)^{M-j}p_j(\phi),\quad
 p_0=p_1=p_{M-1}=p_M=1,\qquad
 p_j=(M-3)\frac{\exp g_j}{\sum_{k=2}^{M-2}\exp g_k},\quad 2\le j\le M-2 .
$$
Choose any finite real Fourier representations for the $g_j$. The four end coefficients plus the $M-3$ remaining positive coefficients sum to $M+1$, so $B(r,\phi)=\int_0^r B_r$ has the exact endpoints zero and one. It has $B_r=1$, $B_{rr}=0$ there. Its angular, mixed, and second angular traces are the identity traces as well. Bernstein positivity yields $B_r>0$ on the entire cylinder without interpolation of independently stopped root iterates. The same construction on a smaller material segment after affine rescaling can be joined to the identity on a whole end collar. Additive common changes of all $g_j$ do not change $p_j$; fix one as zero in a numerical solve. At $M=4$ the only interior coefficient is one, giving the identity.

The two finite maps define a *single actual position*
$$
 \widehat Y(r,\phi)=X\bigl(B(r,\phi),\ \phi+\hat a(\phi)b_N(B(r,\phi))\bigr).
$$
Let $t=B$, $\gamma(t,\phi)=\phi+\hat a b_N(t)$, $v=\gamma(t,\phi)$. At fixed $(r,\phi)$, $v_i=\gamma_t t_i+\gamma_\phi\,\mathbf 1_{i=\phi}$ and
$$
 v_{ij}=\gamma_t t_{ij}+\gamma_{tt}t_it_j+
 \gamma_{t\phi}(t_i\mathbf1_{j=\phi}+t_j\mathbf1_{i=\phi})
 +\gamma_{\phi\phi}\mathbf1_{i=\phi}\mathbf1_{j=\phi}.
$$
Consequently the physical derivatives are $\widehat Y_i=X_t t_i+X_s v_i$ and
$$
 \widehat Y_{ij}=X_{tt}t_i t_j+X_{ts}(t_i v_j+t_j v_i)+X_{ss}v_i v_j+X_t t_{ij}+X_s v_{ij}.
$$
The transformation Jacobian is $B_r(1+\hat a'b_N)>0$ wherever the stated circle guard holds. This finite clock may have radial metric error, so *all three* actual Gram rows are retained. It preserves the complete images and hard six traces exactly irrespective of that error. This arrangement permits a solver to adjust spatial directions in the genuine world $X$ and material directions in $(\hat a,g_j)$ together, with expensive invariant geometry attached only to the actual world whose image is being used. New physical material rows, material-dependent sampling, angular extrema, and every numerical transfer still require their own identity and cost.

## 4. A mixed metric obstruction on every sufficiently rapid shear of one fixed surface

Keep the same $X,\chi,L$ and the positive branch in §1. After reversing the sign of $\chi$ if necessary there is a closed interval $I$ of positive length inside $(0,1)$ on which $\chi\ge\chi_0>0$. For all large finite $N$, choose consecutive points $t_+=k/N$, $t_-=t_++1/(2N)$ in $I$. This choice is independent of $\phi$. Write $a=a_N(\phi)$. At both points $b_N=0$, the original angle is exactly $\phi$, and $f_\phi=X_s$. In the unit tangent $n$ the coefficient of $X_s$ is respectively $+a\chi(t_+)$ and $-a\chi(t_-)$. Put
$$
 V(t,c)=X_t(t,\phi)+cX_s(t,\phi),\qquad M(t,c)=V(t,c)\cdot X_s(t,\phi)/|V(t,c)|.
$$
Over the compact strip $|c|\le a_+\|\chi\|_\infty$ there is a constant
$$
 \delta_0=\frac{\min_{I\times S^1}|X_t\times X_s|^2}
                 {\max_{I\times S^1,\,|c|\le a_+\|\chi\|_\infty}|V(t,c)|^3}>0,\qquad
 M_c=\frac{|X_t\times X_s|^2}{|V(t,c)|^3}\ge\delta_0 .
$$
Here $M_t$ at fixed $c$ is uniformly bounded using only two derivatives of $X$ and the uniform speed lower bound. Comparing the two $M$ values at $t_+$ first and then changing the time of the negative argument to $t_-$ gives
$$
 [n\cdot f_\phi]_{t_+}-[n\cdot f_\phi]_{t_-}
 \ge 2 a_-\chi_0\delta_0-\|M_t\|_\infty/(2N).
$$
The order of this estimate matters. Differentiating $M(t,a b'_N(t))$ in time would introduce a factor $N$.

At fixed original $\phi$ and for $s$ the partial arclength from §2, $\partial_t s_\phi=n\cdot f_{t\phi}$.
If $\gamma=\phi+a_N b_N$, then
$$
 f_{t\phi}=(X_{ts}+X_{ss}\,a_N b'_N)(1+a_N'b_N)+X_s a_N' b'_N .
$$
Its norm has an upper bound $K$ independent of $N$ since $\|a_N'\|\le C_*$ and $b_N,b'_N$ are bounded. Thus for the actual $r_\pm$ uniquely defined by $\ell(r_\pm)=s(t_\pm,\phi)$, formula (in §2) gives
$$
 \frac{Y_r\cdot Y_\phi}{m}(r_+,\phi)-\frac{Y_r\cdot Y_\phi}{m}(r_-,\phi)
 \ge 2a_-\chi_0\delta_0-\frac{\|M_t\|_\infty+K}{2N}.
$$
For each $\phi$, at least one of these two *physical material labels* has normalized mixed Gram magnitude
$$
 \frac{|Y_r\cdot Y_\phi|}{mD}
 \ge\frac{a_-\chi_0\delta_0-(\|M_t\|_\infty+K)/(4N)}{\max D}.
$$
Consequently the supremum of the ordinary normalized metric operator error on these shears has a strictly positive lower limit for this fixed immersed $X$ and this fixed positive length gap. No frequency budget, angular grid or averaged weak limit is used for the two specified material labels. The constants depend on the source, the prescribed length and the bump. They do not give a common lower bound on varying spatial inputs, a prescribed numerical tolerance without evaluating the constants, or all possible relabelings.

## 5. Approximation of every positive radial clock with the prescribed second traces

Let $B$ be any degree-one radial clock of §3 with $B\in C^2$, $B_r\ge\epsilon>0$, and the identity two-jet at both boundaries, for every angle. The finite positive densities there approximate $B$ in the complete $C^2$ norm. The statement concerns the radial clock for each angle. The one chosen oscillatory angular shear remains the specified family in §§1–4.

First put $G=B-r$. Its full two-jet vanishes at the endpoints. On width $h$, $\|D^jG\|\le C h^{2-j}\omega(h)$ for $j=0,1,2$, using the common modulus of continuity of the second derivatives and integration of signed derivatives along a radial segment. Cut $G$ to zero within distance $h$ of each rim by a smooth cutoff supported away from the boundary with derivative of order $j$ bounded by $C_j h^{-j}$. The error in $C^2$ is $O(\omega(2h))$. Extend by zero and mollify with a periodic angular kernel and a radial kernel smaller than $h/2$. This produces a smooth $B^*$ equal to $r$ on the two end collars and with $B_r^*\ge\epsilon/2$, arbitrarily close in $C^2$.

Write $v=B_r^*$, so $\int_0^1v(r,\phi)\,dr=1$. With $r_j=j/M$ take the four hard coefficients of §3 and, internally, set
$$
 p_j(\phi)=\frac{(M-3)v(r_j,\phi)}{S_M(\phi)},\qquad
 S_M=\sum_{j=2}^{M-2}v(r_j,\phi).
$$
For all sufficiently large $M$, the four end samples are already identically one. The composite trapezoidal rule with uniformly bounded second radial derivative gives
$\sum_{j=0}^{M}v(r_j,\phi)=M+1+O(M^{-1})$, uniformly also after one or two angular derivatives of the discrepancy. Hence $(M-3)/S_M=1+O(M^{-2})$ in $C^2_\phi$. The unmodified Bernstein polynomials of the samples converge uniformly to $v$ and its first two angular derivatives by continuity and concentration of the binomial distribution. Their radial derivatives use the Bernstein polynomials of $M(v(r_{j+1})-v(r_j))$, uniformly close to the corresponding samples of $v_r$. Changing the interior ordinates by $O(M^{-2})$ preserves these conclusions: the extra radial derivative is bounded by $2M\,O(M^{-2})$. This last estimate accounts for the joins to the hard coefficients.

The antiderivatives from zero consequently converge in $C^2$ to $B^*$. The interior normalization is exactly a softmax with $g_j=\log v(r_j,\phi)-\log v(r_{M-2},\phi)$. At each fixed $M$ these smooth periodic functions can be approximated in $C^2_\phi$ by real trigonometric polynomials, keeping the reference log identically zero. Finite-dimensional differentiation of the softmax and the Bernstein antiderivative is continuous on a compact range. First take $M$ large and then make the angular approximations sufficiently accurate. All the finite radial clocks remain strictly positive and have the two prescribed hard jets, including the angular and mixed traces. This yields convergence at every positive radial clock under the stated boundary hypothesis; it gives no rate for a varying physical world and does not remove the mixed defect in §4.

## 6. A quantitative mixed row on the ideal broad two-axis shoulder

Use the **raw ideal** R862 §6 surface, including its exact common outer collar, with no vertical length bump. The target is the zero-design material in that section. Use the finite wave of the accompanying source: on $1/8<t<7/8$ put $\chi=64[u(1-u)]^3$ for $u=(t-1/8)/(3/4)$ and extend by zero. For every sufficiently large integer $N$, the exact positive-length branch and exact radius clock of §§1–2 satisfy
$$
  \sup_{r,\phi}\frac{|Y_r\cdot Y_\phi|}{mD}>7\,10^{-4}.
$$
This is an obstruction on an actual marked direction of the same fixed physical image. It uses no sampled mixed rows.

Work on the high reflection axis $\phi=0$. In the central band $x=t/T_0$, write the horizontal map as $a(x)e^{i\phi}+b(x)e^{-3i\phi}$, with the notation of R862 §6. There $b\le0$, $T\le a\le R_e<1.05$: $a'>0$ follows by adding the strict bounds on $a'+b'$ and $a'-b'$. From the initial $b=-T^3/3$, the inner cut of width $h=1/3$, $|A_{0,3}|<.277$, $|B_{0,3}|<.365$ and the exact cutoff integrals $h/2,h^2/7$, one has $|b|<.194$. The high angular tangent is purely horizontal and perpendicular to the high meridian. Hence $X_t\cdot X_s=0$ and $.75\le |X_s|=a-3b<1.64$ on the whole central high axis. The outer collar has angular speed below $1.05001$. R862 §6 gives the high central length $<1.335$; target central length is the original binary $1.52$. The identical true outer length is added to both. At $\phi=0$ the averaged length at amplitude $1/10$ is at most $H_0(0)+.1(1.64)(2/\pi)<H_0(0)+.105$. Strict increase of the averaged branch and uniform convergence in §1 give $a_N(0)>.1$ for all sufficiently large finite $N$. This estimate involves the high angular tangent of the actual source, independently of how fast either height varies on the other meridians.

A bound for the high meridian speed follows directly from its true height equation. Write $q(p)=p/\sqrt{1-p^2}$, and let $\lambda$ denote its middle slope parameter. With the notation of R862 §6 the horizontal gap is above $.430$, the two turn widths add to less than $.2095$, and the constant middle length exceeds $.2205$. The physical height change is greater than $-1.013$. The inner kick is confined to $A=0$, where $|p-.96|<(.1385)(2.93)(.002)<.00082$. The outer kick is likewise confined to its endpoint constant, with $|p|<10^{-8}$ there by the original collar bounds. Elsewhere $p$ is an interpolation between the corresponding endpoint and $\lambda<-.91$. Therefore $q(p)<3.5$ everywhere. Subtracting the maximal turn contribution from the end height gives
$$
 q(\lambda)>\frac{-1.013-.210(3.5)}{.2205}>-8 .
$$
Off the two small kicks $p\ge\lambda$; on either kick the stated endpoint bounds imply the same inequality. Thus $|q(p)|<8$. On the central high ray, the horizontal derivative $\rho_x$ is a convex combination of $C_\rho<.657$ and the local hard linear velocities. The inner velocity is at most $u_0(1-T^2)<.216$ with nonpositive quadratic correction, and the outer velocity is constant $<.05$. Consequently $|X_t|=\rho_x\sqrt{1+q(p)^2}/T_0<6.6$ throughout the central band.

Choose $I=[.45,.55]$ inside this band, where $\chi>1/2$. Use the consecutive zeroes of $b_N$ from §4. The two unclocked signed projections on the high axis are opposite in sign. At each one their absolute value is
$$
 \frac{|c|\, |X_s|^2}{\sqrt{|X_t|^2+c^2|X_s|^2}}
 \ \ge\ \frac{.05(.75)^2}{\sqrt{6.6^2+(.05)^2(.75)^2}}>.0042,\qquad
 |c|=a_N(0)\chi(t_\pm)>.05 .
$$
Here the fraction is increasing separately in $|c|$ and $|X_s|$. Both terms already refer to their own true $t_\pm$, so the comparison only pays the variation of $s_\phi$. The bound $|\partial_t s_\phi|\le K$ from §4 is uniform in $N$. For sufficiently large $N$ its contribution $K/(2N)$ is below $.0042$. The difference of the two actually clocked mixed rows divided by $m$ is then greater than $.0042$. At least one has absolute value greater than $.0021$.

Finally $D<3$ on the frozen zero-design material. Its central circumferential-radius controls are the degree-five Hermite controls in actual arclength on $[0,L_*]$. At the two ends $D<1.2$, $|D_\ell|<2$, $|D_{\ell\ell}|<1$ by the original formulas $(1+3T^2)/(1+T^2)$, $4T/(1+T^2)^3$, $1/\sqrt{1+v^2}$ and $vv_1/[S(1+v^2)^2]$. Every control is below $1.2+2(1.521)(2)/5+(1.521)^2/20<3$; the outer radius is below $1.05001$. Division gives the asserted strict lower bound. The proof selects no numerical cutoff for $N$. A finite two-axis spline, a different vertical graph, a finite approximate clock or a changed spatial coefficient defines a different assertion. Its actual amplitude and speeds, its two signed projections and the partial-length derivative must be paid or independently bounded before applying these constants to it.

## 7. The R855 intrinsic distance test on the unchanged two-axis image

The R855 length comparison applies to the same raw ideal R862 §6 world at **every** reparametrization, including all finite frequencies. This application uses a short path that already lies on that world. Let $Y=X\circ\Psi$, where $\Psi$ is any $C^1$ diffeomorphism of the entire moving annulus mapping each of its two end circles onto itself. The target is the same zero-design material as in §6. Normalize the full Gram error by $g=\operatorname{diag}(m^2,D^2)$ and call its supremum $\eta$. Then
$$
 \eta>.78 .
$$
The high-frequency estimate in §6 gives an individual signed *mixed* row on the high axis. This different bound applies to the complete quadratic form and needs no preserved angular label, axis or intermediate circle.

Indeed take the original low meridian from the true inner Enneper circle through the ideal two-axis central graph, then along the common radial positive collar to the real outer rim. Its physical length is less than $.706+\ell_o$ by R862 §6. The same collar appears in the target. Its length obeys
$$
 0\le \ell_o=S\int_0^{d_*}\sqrt{1+W(d)^2}\,dd
 \le S(d_*+M)<.0094 ,
$$
where $d_*=1/512$, $0\le W$, $M=\int_0^{d_*}W(d)\,dd$, $SM<2.1\,10^{-8}$ and $S=R_b/.22<4.78$. The pullback by $\Psi^{-1}$ of this path joins the two material rims and has $g$-length at least $\int m=L_*+\ell_o$, since its length dominates the total variation of the material arclength coordinate. This holds even if its radial coordinate backtracks. If $\eta<1$, its observed physical length is at least $\sqrt{1-\eta}$ times this target length. Thus
$$
 \eta>1-\left(\frac{.706+\ell_o}{L_*+\ell_o}\right)^2
 \ge 1-\left(\frac{.706+.0094}{1.5199+.0094}\right)^2>.78 .
$$
For $\eta\ge1$ the assertion follows at once. When the radial Gram holds exactly, one of the normalized mixed error $|Y_r\cdot Y_\phi|/(mD)$ and angular error $\big||Y_\phi|^2/D^2-1\big|$ must somewhere exceed $.48$. Indeed the operator norm of a symmetric matrix with zero radial diagonal and both other entries bounded by $.48$ is at most $.48(1+\sqrt5)/2<.78$.

For a finite two-axis participant, its original whole low path can be bounded independently from its actual root and the cellwise slope controls. If its central length upper bound is $U$, the same comparison uses $U$ in place of $.706$. This paper does not assign the ideal bound to the neighboring-angle native input. The positive *vertical* bump in the R862 solve and its three-dimensional shape directions change the path's spatial image; their true lengths and target must be checked on each new field. The unchanged-image obstruction also leaves other target metrics open.

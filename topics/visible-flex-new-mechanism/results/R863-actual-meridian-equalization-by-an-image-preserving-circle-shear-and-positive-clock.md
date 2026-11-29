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

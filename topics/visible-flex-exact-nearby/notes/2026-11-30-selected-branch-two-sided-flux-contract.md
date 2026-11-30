# Forward and backward true signed flux on the actual positive residual segment

2026-11-30, Astra-exact-e4c2051d-20261130. Consider the original $s=0$ positive branch of R151/R159, starting at the selected $Q_b$ and reducing all three original residuals by $1-t$. Every assertion below applies on the proved genuine branch up to its first actual exit or $t=1$. Let $p=T(t)-Q_b$, $e^2=w\langle H_b p,p\rangle$ be the charged R156 bulk density, and $\Phi=w\langle Q_b p,p\rangle$ its signed flux at each radius. Here $Q_b$ in the bilinear expression denotes the R156 multiplier, with the separate scalar entry $q$; the notation $T(0)=Q_b$ elsewhere denotes the actual selected trial. Set $\lambda=.768$ and $j(r)$ to the pointwise charged witness upper for the actual ordinary source $g_b$ from the [complete source receipt](../results/R168-actual-selected-source-in-the-charged-dual.md). Because the body source difference is exactly $-tg_b$, the charged moving-chord estimate and its pointwise Cauchy inequality give
$$
 \Phi'\ge\lambda e^2-2|t|e j.
 \tag{1}
$$
The original whole even root is fixed, hence $\Phi(a)=|p_{2,0}(a)|^2/2\ge0$. Put $Y=\|P_\perp p_2(R)\|_2$ in the original moving-angle coordinates. The genuine exterior estimate is $\Phi(R)\le w_R[-.20Y^2+B^2]$, with $B=.007F_B+37D_B+34D_C$, and includes the true independent physical mean and Robin. The complete OHR and FHC source estimates give $D_B\le1.01\,10^{-14}|t|$, $D_C\le2.1\,10^{-19}|t|$, including the selected background height at $Q_b$. The differing true heights satisfy
$$
 F_B\le .11(10^9 2^{-31223222})\,2\cdot10^5
 \left[E/\sqrt{.00488912(3.55\,10^{-13})}+7.044651\,10^{-8}|t|\right].
$$
Integration of (1) yields $E\le2|t|J_b(g_b)/.768+\sqrt{w_R/.768}\,B$. Substituting the preceding estimate and $w_R<2.95\,10^{-11}$ gives $E<3.00\,10^{-8}|t|$, $F_B<10^{-100}|t|$, $B<4\,10^{-13}|t|$ for $t\ne0$. Indeed the self-return coefficient is less than $10^{-1000}$, and $2(1.149889912\,10^{-8})/.768<2.995\,10^{-8}$. At $t=0$ all differences vanish exactly.

## The two signed directions on each original row

Write $h,g,V$ for R156's independent infinite high and finite low lower bounds and its completed-square shear, $\mu=1$ on the body and 27 on the collar, and $q_+$ for the known row upper (uniform $.825182$ on the body suffices). Put $L_2=1/g+(V/g)/\mu$. On the collar use $h=g=.83,V=0,q_+=.500576,w=1$. The charged row implies
$$
 e^2\ \ge\ -k_- \Phi,\qquad e^2\ \ge\ k_+\Phi,\quad
 k_-^{-1}=\max(1/h,L_2),\quad
 k_+^{-1}=\max((9/8)/h,(9/8)L_2+q_+/\mu).
 \tag{2}
$$
For the first, $Q_b\ge-I$ on all nonmean pairs and its mean coefficient is nonnegative; the low state extraction from the finite square has norm $\le\sqrt{L_2}$ and the high square is an orthogonal reserve. For the second, the nonmean multiplier norm is at most $9/8$ and the true mean costs at most $q_+/\mu$ in the *finite* summand. Thus these bounds retain the correct signs and include both possible flux signs throughout. An overestimate of $\sqrt{V/g}$ is used in denominators to give lower rates.

For $t\ne0$ write $X=\Phi/t^2$. On any subinterval where $j^2,k_\pm$ have constant certified bounds, Young's inequality with $0<\theta\le\lambda$ gives
$$
 X'+(\lambda-\theta)k_-X\ge -j^2/\theta,\qquad
 X'-(\lambda-\theta)k_+X\ge -j^2/\theta .
$$
Therefore a lower bound $X(l)\ge-D$ propagates forward to $X(r)\ge-D'$ using $k_-$, and an upper $X(r)\le D$ propagates backward to $X(l)\le D'$ using $k_+$. For $\Delta=r-l$, $x=(\lambda-\theta)k\Delta$, one may take
$$
 D'=\min_\theta\{D/(1+x+x^2/2)+\Delta j^2/\theta\}.
 \tag{3}
$$
Both input $D$ and $j^2$ here are nonnegative. This is a directed bound because $e^{-x}\le(1+x+x^2/2)^{-1}$ and the source convolution length is at most $\Delta$. The minimum compares entire valid scalar propagation inequalities on the same state. The free root mean permits initializing the forward pass with zero; on the uncertain root bracket that first forward transition simply spends its full length times $j^2/\lambda$. The reverse pass starts at $2.95\,10^{-11}(4\,10^{-13})^2$. All reported interior windows start strictly to the right of the bracket.

Let $D_-(l),D_+(r)$ denote the resulting two envelopes, $J_I$ the local $L^2$ norm of the upper $j$ on $I=[l,r]$. Integrating (1) on precisely that window gives
$$
 \frac{E_I}{|t|}\le
 \frac{J_I+\sqrt{J_I^2+\lambda(D_-(l)+D_+(r))}}{\lambda},\quad
 \frac{\|p\|_{L^2(I)}}{|t|}\le
 \frac{E_I/|t|}{\sqrt{\inf_I w_-\sigma}}.
$$
At the regular endpoint the independent positive terminal weight bound gives
$$
 \frac{Y}{|t|}\le
 \sqrt{\{(4\,10^{-13})^2+D_-(R)/w_{R,-}\}/.20}.
$$
On the full three-piece cut ramp contained in $[c-2/40000,c+2/40000]$, R159's localized cutoff and norm-square proof uses only the state and ordinary forcing on that interval. It gives $\|p_2(c)\|/|t|\le2\,10^5[\|p\|_{L^2(I)}/|t|+\|g_b\|_{L^2(I)}]$. This cut norm includes its moving mean. The terminal even norm is a raw trace; the terminal $A^3$ admission and the physical cut $A^0$ admission require their respective stronger bounds. No extension of the selected value map is made.

The [new reader](../scripts/fourfold_codazzi_selected_branch_two_sided_flux.py) consumes the same whole original signed moment and Gram carriers via the admitted source receiver. It forms the actual common refinement with five windows, evaluates (3) independently in each direction using 22 positive choices including $\theta=\lambda$, and rounds majorants upward to $2^{-180}$. It outputs the two terminal/cut bounds, five local state and source estimates and their actual envelope values, with a complete canonical JSON digest. It executes no previous scientific producer or prior numerical target.

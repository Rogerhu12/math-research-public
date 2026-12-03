# Exact embedded development of the complete original wide waist to material depth .18

**状态：已证明。全角真实等距发展及嵌入达到材料深度 .18；所附更远八侧屏障是尚待验证的明确充分条件。**

Take the physical wide waist with $R=.31,b=.21,\epsilon=.15$ and the original (uncut) material $dt^2+p(t)^2du^2$ of the signed single-moment return. The natural exact solution exists on the whole periodic circle for $0\le t\le .18$ and is embedded there. Joining both reflected shoulders to the original entire cylinder gives one genuine connected annulus across the waist. The result uses the actual varying acceleration, including the short gate between the quartic inlet and the sinusoidal velocity law. It uses no fitted workspace field. Its purpose is to enlarge the exact development of the same marked initial data behind the [continuous small-error finite position](R938-a-whole-circle-signed-Gram-estimate-for-the-returned-physical-shape-moment.md).

We also give an a posteriori continuation test for the full saved domain $t_*=.326517005228893$ or any compact positive-$p''$ subinterval. It needs eight differential inequalities of explicitly chosen scalar functions and a lower bound on their sum. This part describes what must still be verified to extend the exact conclusion beyond the proven time.

## Exact continuation with some negative variation in the coefficient

Write $v=p'$, $q=\sqrt{p''/p}$, $L=p\ell$, $r=(1+m/q)/L$, $s=(1-m/q)/L$ for the oriented circumferential, mixed and radial second-form entries $\ell,m,n$. Physical time is used throughout. For $t>0$ in the negative region the diagonal equations are
$$
 (\partial_t+qs\partial_u)r=f(r,s),\quad
 (\partial_t-qr\partial_u)s=h(r,s),
\quad f=-D(r-s)/2+Br^2s,\quad h=D(r-s)/2+Brs^2 ,
$$
where $D=(\log(p^2q))'$ and $B=vp''$. The regular quartic inlet solution starts with $r=s=1/\kappa(u)$ and $m/q=O(t^2)$, $L=\kappa+O(t^2)$ in every fixed smooth angular norm. See [the exact inlet](R938-an-exact-negative-entrance-for-the-full-marked-near-stadium-waist.md) and [the transported derivative equations](R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md). Equivalently the equations above follow by substituting these definitions in $L_t=m_u+vn$, $m_t=n_u/p-2vm/p$, $Ln-pm^2=-p''$. On the initial gate-free polynomial piece $p=1+ct^4$ exactly for this physical material. The construction works there for this positive $c$ and this smooth strictly convex waist.

Let $J(t)=\int_0^t\max\{-D,0\}$, $U(t)=\max_u\max(r,s)$ and $l(t)=\min_u\min(r,s)$. While both fields are positive and $v,p''\ge0$, upper/lower Dini comparison along the respective characteristics gives
$$
 U'\le J' U/2+ B U^3,\qquad l'\ge J'(l-U)/2.
$$
For example at a maximum the term with $D\ge0$ is nonpositive; if $D<0$ its contribution is at most $J'U/2$. At a minimum the cubic term is nonnegative and the possible loss is at most $J'(U-l)/2$. Apply the first inequality to $e^{-J/2}U$ and use $2B=(v^2)'$. For any endpoint $t_1$ let $J_1\ge\sup J$ and $v_1\ge\sup v$ up to that time. If the displayed denominator is positive, then
$$
 U\le U_1=\sqrt{\frac{e^{J_1}}{b^2-e^{J_1}v_1^2}},
 \qquad
 l\ge R-(U_1-R)(e^{J_1/2}-1).
$$
The second comparison integrates the linear lower inequality with $U_1$ fixed. Both estimates pass from positive inlet times to zero since $J$ vanishes near zero. Positive strict bounds bootstrap without assuming the exact solution already exists at the far end.

Here are bounds on $J$ for this material. Put $x=t/T$, $.33<T<.332$, $c_0=\mathrm{peak}/\mathrm{unit}$ and $.97<c_0<49/44$. Indeed the denominator is at most one and at least $.045/12+.045/4+.82+.09/2=.88$. The terminal $.09$ piece has integral $.09/2$ since the complementary smoothstep has mean one. In the gate $z=(x-.045)/.045\in[0,1]$, $g=35z^4-84z^5+70z^6-20z^7$ and $H=(1-g)(1+z)^2/4+g$, so $1/4\le H\le1$ and $H'\ge0$. The material angle $a$ satisfies $a_z=.045c_0 H$ and $a(1)\le c_0(.045/12+.045)<.055$. Apart from the positive constant $bc_0/T$, the physical acceleration is
$$
 F=H[1-g(1-\cos a)]-\frac{g'}{.045c_0}(a-\sin a).
$$
Since $g'\le 140/64<2.188$, this gives $F>.248$ by $1-\cos a\le a^2/2$ and $a-\sin a\le a^3/6$. Its total downward variation is bounded by
$$
 \int_0^1(F')_-\,dz
 \le 3(.055)^2/2+\frac{2.188(.055)^3}{6(.045)(.97)}
 <.00594 .
$$
Indeed the differentiated positive $H'$ term may be discarded, the two terms $-Hg'(1-\cos a)$ together integrate to at most $2(1-\cos a(1))$, and the term with $-Hg\sin(a)a_z$ integrates to at most $1-\cos a(1)$. The sole remaining possible loss is $(g'')_+(a-\sin a)/(.045c_0)$, with integral of $(g'')_+$ equal to $\max g'$ by its single maximum. Because $D=(3/2)v/p+(1/2)(\log p'')'$, this entire gate costs less than $.00594/(2\cdot.248)<.012$ in $J$. The earlier quartic piece costs zero.

In the next piece $H=1$, $g=1$, $p''=(bc_0/T)\cos a$ and $a$ increases. Up to $t_1=.18$ we have
$$
 a<c_0(.18/.33-.04125)<.562,\qquad v=b\sin a<.112 .
$$
It follows that $J<.012-\tfrac12\log(\cos .562)<.097$. These decimal bounds can be checked with alternating Taylor bounds through degree six for cosine and five for sine, and $e^{.17}>1+.17+.17^2/2+.17^3/6$. In the maximum estimate $e^{.097}<1.102$, $U_1<6.06$, $e^{.0485}<1.05$. Therefore $l>.31-(6.06-.31)\cdot.05>.022$ and $U<6.06$. The two exponential upper bounds also follow by summing the Taylor series through order three and bounding the remaining positive tail by a geometric series.

For clarity, bounds on the *values* suffice here. Put $w_0=r+s$, $P=w_0r_u$, $Q=w_0s_u$. Direct differentiation gives
$$
 (\partial_t+qs\partial_u)P=[(f+h)/w_0+f_r]P+f_sQ,\qquad
 (\partial_t-qr\partial_u)Q=h_rP+[(f+h)/w_0+h_s]Q .
$$
There is no quadratic gradient term. On every positive-time compact interval $w_0$ has a fixed positive lower bound and all the coefficients are bounded, so both gradients remain bounded. Subsequent differentiated diagonal energy estimates are linear in each highest norm with bounded low derivatives. Local hyperbolic continuation and the inlet give the solution through $.18$, with all angular derivatives and piecewise smooth time dependence across the material breakpoints. Gauss–Weingarten integration from the actual marked waist frame gives a single-valued periodic isometric immersion because the flat connection's trivial Euclidean monodromy persists.

## The whole physical position is embedded there

Use $e=X_u/p$, $T=X_t$ and $N=T\times e$. We have $e_t=mN$, $T_t=nN$, $|m|=q|r-s|/(r+s)\le q$, $|n|=2p''rs/(r+s)\le p''U_1$. Thus the spherical turning of $T$ from the upward vertical is at most $U_1v<.679$. Also
$$
 |e-e_0|\le\int_0^{.18}q\le\sqrt{.18\int_0^{.18}p''/p}<.143,\qquad
 |X_h-\gamma(u)|\le .18\sin(.679)<.114 .
$$
Here $\gamma$ is the original planar waist, and $h$ denotes horizontal projection. The actual planar boundary has inside rolling radius $R=.31$ by its support radius $\rho\ge R$, and exterior rolling radius arbitrarily large by convexity. Consequently the closest point $\pi(X_h)$ is uniquely defined in the $.114$ collar. For two boundary points with outward normals $n_1,n_2$, subtract their respective $Rn_i$ to obtain support points of the eroded convex body. Support-plane monotonicity gives
$|\gamma_1-\gamma_2|\ge R|n_1-n_2|$. The same angular difference bound holds for their positive unit tangents. As $|\pi(X_h)-\gamma(u)|<.228$, its foot tangent $e_f$ obeys $|e_f-e_0|<.736$.

Let $\omega$ be the positive arclength of this planar foot modulo $2\pi$. Projection differentiation in the distance collar shows $\omega_u$ has the sign of $e_f\cdot e_h>1-.736^2/2-.143>.58$. At the waist the foot has winding one. Each full time slice therefore uses each foot once. At fixed foot, the actual vertical velocity is
$$
 \partial_t X_z\big|_\omega=T_z-e_z\,\frac{T_h\cdot e_f}{e_h\cdot e_f}
   \ \ge\ \cos(.679)-.143\sin(.679)/.58>.60.
$$
Thus $(\omega,X_z)$ globally separates the points of the whole developed shoulder, including its boundary. Its height is strictly above the upper seam for $t>0$. The reflected lower shoulder and the original full cylinder join along their true two-jets, have disjoint interiors by height, and are embedded together. This proves existence and embedding for the specified original material range. No global normal radius for the full shoulder at $.18$ has been deduced from these coarse state bounds.

## Continuing toward the returned end using the fixed finite potential

Choose the exact finite cosine/time field $F$ of the fine physical single-moment definition. Its exact time primitives give $\bar L=\kappa+(\int F/p^2)_{uu}+\int(v/p)F_t$, $\bar m=F_u/p^2$, $\bar n=F_t/p$. Wherever $\bar L>0$ put $w=\bar L\bar n-p\bar m^2+p''$, $n_*=\bar n-w/\bar L$ and $\bar r,\bar s=(1\pm\bar m/q)/\bar L$. The forced evolution of $\bar L,\bar m$ relative to the exact Gauss reconstruction $n_*$ has defects
$$
 E_L=v w/\bar L,\qquad E_m=p^{-1}\partial_u(w/\bar L).
$$
In the two diagonal equations the defects are
$$
 E_r=-\bar r E_L/\bar L+E_m/(q\bar L),\qquad
 E_s=-\bar s E_L/\bar L-E_m/(q\bar L).
$$
This follows either from the diagonal change of unknown or directly by substitution of the defining potential. The derivatives are piecewise radial at the time knots. The proof uses the actual signed scalar and its angular derivative, beyond what an integrated metric certificate alone bounds.

For a verifiable comparison choose continuous, piecewise $C^1$ periodic functions $R_\pm,S_\pm$ with $R_-<R_+$, $S_-<S_+$, $R_-+S_-$ uniformly positive, and all four bounded. For each $\epsilon,\delta\in\{-1,+1\}$ require
$$
 \epsilon[(\partial_t+qS_\delta\partial_u)R_\epsilon-f(R_\epsilon,S_\delta)]>0,\qquad
 \delta[(\partial_t-qR_\epsilon\partial_u)S_\delta-h(R_\epsilon,S_\delta)]>0. 
$$
Take the actual initialized solution strictly between the four sides. The eight tests suffice: for fixed side the expression is affine in the other unknown, hence has the required sign on the entire interval. At a hypothetical first contact move with the characteristic of the exact solution; the strict outward speed of the corresponding barrier rules out the contact. Piecewise time collars restart by continuity. The preceding weighted-gradient equations imply high regularity and continuation wherever their coefficients are finite. Only the positive sum $r+s$ is required on this interior interval, so an individual Riemann invariant may pass through zero. The barriers may be centered at $\bar r,\bar s$ to use the residual formulas above. To start at zero, the frozen polynomial has exactly $F(0)=F_t(0)=0$. Write $q=q_1t+O(t^2)$ at the first quartic, with $q_1>0$. Then $\bar r,\bar s=1/\kappa\pm t\,\partial_u F_{tt}(0)/(2q_1\kappa)+O(t^2)$, while the true inlet has $r,s=1/\kappa+O(t^2)$. Widths of at least $ct$ suffice near zero if $c>\sup|\partial_u F_{tt}(0)|/(2q_1\min\kappa)$. This also covers dyadic bubble rounding that leaves a nonzero initial second derivative. The comparison applies from there and never divides by $q(0)$.

If the tests succeed, every recovered material field lies in the corresponding explicit interval for $m=q(r-s)/(r+s)$ and $n=-2p''rs/(r+s)$. Let $e_m,e_n$ bound $|m-\bar m|,|n-\bar n|$ at a fixed material label. The moving orthonormal frames start identically and their radial coefficient matrices are skew. Variation of the two orthogonal propagators gives a frame operator error at most $A(t,u)=\int_0^t\sqrt{e_m^2+e_n^2}\,dt$. Consequently the exact immersion obeys $|X-\bar X|\le\int_0^t A$, $|X_t-\bar X_t|\le A$, $|X_u-\bar X_u|\le pA+|\bar X_u-p\bar e|$ relative to the signed finite position. Its last term already has the published full-domain bound. This identifies an actual route to embedding and to testing the exact negative shoulder against the outside boundary. The eight pointwise barrier signs through the returned endpoints and a closing cap remain to be established.
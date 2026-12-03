# R938: a single Cartesian cap clamped to all of the certified wide shoulder

Take the original marked wide waist $(R,b,\epsilon,h)=(.31,.21,.15,.01)$ and the fixed fine single-moment potential `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`. Write $C=.326517005228893$ to displayed precision for its **last original material station**. It is the rational binary time in the [continuous annular theorem](R938-the-fixed-fine-wide-annulus-has-continuous-Gram-error-below-one-millionth.md). Its actual position $Y^-$ on $[0,C]$ is defined by the meridian Cartesian ODE from the true waist and the specified potential. The earlier shutdown entrance $B=.30912791102249393$ belongs to the separate seed used by the [old closed position](R938-the-entire-quarter-phase-metric-of-a-single-fixed-wide-waist-position.md). The old seed, the finite angular interpolant of our new boundary and $Y^-$ are distinct objects.

**Conclusion.** The construction below gives a $C^2$ closed position with the *entire* map $Y^-$ as its protected upper annulus, its horizontal reflection as the lower annulus and the original cylinder between them. The outer cap can change all three coordinates of a latitude. Its first form is tested against one common material that equals $dt^2+p(t)^2du^2$ throughout the protected annulus. For the continuum version the two-jet matches identically at $C$. For the finite implementation the boundary correction interpolates the archived numerical evaluations of three position functions. The error incurred by omitting the continuum remainder has the explicit bounds below. Neither small error on the new cap nor immersion or reach of the entire surface is asserted.

## Why the position has to change

The restored old candidate has 188 previously fitted constants, SHA-256 `b69ebc1838ae1625e5b3363d910aa21c7faeb7f3d6bd1bad9f23f830fbf44c6c`. In the [official zero-fit recovery](https://github.com/Rogerhu12/math-research-public/actions/runs/47058176406), three fixed validations gave maximal sampled quarter-phase relative errors $.50039135,.51093331,.51074416$. At the fine witness $t=.5566279110$ the two angular labels $5.59596191,.24543693$ gave the first-form entries $(1.02724042,-.10682766,1)$ and $(1.41871437,.09942194,1)$ in the same original orthonormal material coordinates. Their largest generalized eigenvalue was $1.51074416$. Even an arbitrary common positive form on that pair requires a relative error at least $(1.51074416-1)/(1.51074416+1)>.2034$ at the displayed precision. The extrema are numerical. The sample also has absolute principal curvature above $7$ near $t=.0092$ on the high axis. The two measured old fits are not part of the proposed new solve.

The new protected map is a different position on the real waist. The continuous annular theorem gives its common-metric error at most $7.711594597450042\,10^{-7}$ all the way to $C$, uniformly for its every angular translate. The [fine physical position reading](../notes/R938-the-actual-three-physical-time-moment-reconstructions.md) gave a sampled maximum absolute principal curvature $3.26244133$ over the retained domain. This curvature is a finite reading. Comparison against the *actual initial* first form can instead use $2\epsilon/(1-\epsilon)$, which by itself gives a weaker bound on the whole annulus.

## Cartesian construction

Let $U_k(u)=\partial_t^k Y^-(C,u)$ for $k=0,1,2$. These are smooth periodic vector functions of $u$ from one position, with the true material registration. Smoothness in $u$ follows by differentiating the linear meridian ordinary differential equations and the smooth initial waist; the one-sided terminal value of $\partial_t^2Y^-=nN$ suffices. Choose a fixed smooth-in-angle exterior base $V(t,u)$ on $[C,T]$ with the two mirror symmetries and a regular physical Cartesian pole. In the finite experiment its angular representation is fixed once for every $t$ by interpolating the actual old Cartesian position on 3840 labels; radial derivatives commute with this fixed interpolation. The old position's pole has an ordinary regular Cartesian two-jet. The leading linear and quadratic Cartesian terms at the pole have angular frequencies at most two, hence this fixed angular interpolation preserves them and their radial derivatives. The smooth higher angular remainders of the transition functions in the old chart vanish to third order or higher in the pole radius. Taking the same finite angular interpolation therefore also preserves the $C^2$ pole. All fields are evaluated in one fixed ambient frame.

Let $U_k^h$ be the real trigonometric interpolant of the **archived floating Cartesian values** at the complete stored terminal labels (use the real cosine convention at the even Nyquist frequency). The error $U_k-U_k^h$ includes the radial evaluation error at the nodes as well as the angular interpolation error between them. For a mode $m$ define $L_{km}(s)=d_{km}^k P_k(s/d_{km})$ on $0\le s\le d_{km}$ and zero beyond, with
$$
\begin{split}
 P_0(x)&=1-10x^3+15x^4-6x^5,\\
 P_1(x)&=x-6x^3+8x^4-3x^5,\\
 P_2(x)&=\tfrac12x^2(1-x)^3,\qquad
 d_{km}=\min(d_k,(3+2k)/(1+|m|)),\quad d=(.53,.32,.18).
\end{split}
$$
For $j=0,1,2$ one has $L_{km}^{(j)}(0)=\delta_{jk}$ and $L_{km}^{(j)}(d_{km})=0$. Apply these scalar multipliers to each Fourier coefficient of the three discrepancies $U_k^h-\partial_t^kV(C,\cdot)$ and sum over $k$. Here $\partial_t^kV$ is already in its own fixed finite angular representation. Add the resulting vector $D(s,u)$ to $V$ at $s=t-C$. The physical numerical exterior is
$$
 Y^{\rm fin}=V+D+\sum_{j,\ell} a_{j\ell}B_j(t)H_\ell(u)+Z_{\rm pole}(t,u).
$$
Each $B_j$ is a compactly clamped radial spline, zero to second order at $C$ and $T$. Choose $\cos(mu)$ in the $x$ coordinate and $\sin(mu)$ in the $y$ coordinate for $m=1,3,5,7,9$. In $z$ use $\cos(mu)$ for $m=0,2,4,6,8$. These are precisely mirror-compatible choices; arbitrary coefficients alter the actual latitude. Additional pole corrections have the form $\chi(t)[c_0+r^2(c_1+c_2\cos2u)]e_z$, $r=T-t$, with $\chi=1$ near the pole and zero near $C$. In polar Cartesian coordinates their nonconstant terms are $c_1(x^2+y^2)+c_2(x^2-y^2)$, so the new pole is $C^2$ and retains its old independent first derivatives.

There is a simple **exact continuum clamp**. Choose widths $0<w_k<T-C$, for example $(.14,.10,.06)$, put $A_k(s)=w_k^k P_k(s/w_k)$ on $[0,w_k]$ and zero beyond, and set
$$
 Y^+(t,u)=Y^{\rm fin}(t,u)+
      \sum_{k=0}^2 A_k(t-C)\,(U_k-U_k^h)(u).
$$
Then $\partial_t^kY^+(C,u)=U_k(u)$ for every material label. Differentiating these identities in $u$ gives all six required Cartesian traces $X,X_t,X_u,X_{tt},X_{tu},X_{uu}$. The correction vanishes before the pole and has the same two mirrors. Consequently the upper annulus and $Y^+$ form one $C^2$ position. Reflect the entire joined cap in the cylinder midplane. The original annulus is issued from the real planar waist with $X_t=e_z$, $X_{tu}=X_{tt}=0$ at the upper seam. Reflection at the lower seam gives its corresponding true cylinder two-jet. This proves the asserted closure, including both polar coordinate singularities. It is a statement about a parametrized position, and can hold even where a candidate loses rank.

## Common material and what the numerical experiment measures

Choose a smooth radial transition $0\le\omega\le1$ that vanishes to second order at $C$ and near $T$, and equals one in the main freely varying region. Take a positive comparison radius $p_b(t)$ that matches the original $p,p',p''$ at $C$ and the old regular radius near the pole. In the program it is the old radius plus three explicitly clamped scalar Hermite corrections; its positivity is a condition on its range, checked numerically at the sampled stations. For the stronger unconditional existence statement one may always use any smooth positive profile with the same boundary jets by interpolating its logarithm away from the pole. Let $\langle\cdot\rangle$ mean the average over the **same 48 fixed material labels for every realization of the numerical representation**. Given a frozen candidate, choose
$$
 \lambda^2(t)=1+\omega(t)(\langle|Y^{\rm fin}_t|^2\rangle-1),\qquad
 P^2(t)=p_b^2(t)+\omega(t)(\langle|Y^{\rm fin}_u|^2\rangle-p_b^2(t)).
$$
Where the selected functions are positive they prescribe one common material $\lambda^2dt^2+P^2du^2$, independent of phase. On the protected side use the certified original material. On the exterior fit the three entries $|Y_t|^2/\lambda^2-1,\ Y_t\cdot Y_u/(\lambda P),\ |Y_u|^2/P^2-1$. Keeping the same material after adding the continuum clamp makes the following perturbation estimates directly applicable. In addition the experiment separately checks the first-form change under every sampled ordered phase pair relative to its actual starting first form.

For $a+b\le2$ and $s\ge0$ the difference $D_*=Y^+-Y^{\rm fin}$ satisfies
$$
 |\partial_t^a\partial_u^bD_*|
 \le \sum_{k=0}^2 w_k^{k-a}\|P_k^{(a)}\|_{\infty,[0,1]}
                \|\partial_u^b(U_k-U_k^h)\|_\infty .
$$
In particular write $J=DY^{\rm fin}\operatorname{diag}(\lambda^{-1},P^{-1})$ and let $\eta$ be an upper bound for the operator norm of $DD_*\operatorname{diag}(\lambda^{-1},P^{-1})$, obtainable from the two first-derivative estimates by their Euclidean sum of squares. Expanding the two Gram matrices shows their difference has operator norm $\le 2\|J\|_{\rm op}\eta+\eta^2$. If $\eta<\sigma_{\min}(J)$, rank is preserved there. Bounds on the second derivatives above are separately needed for shape comparisons. A small first-form error alone does not control normal chords.

The reported finite exterior derives every Cartesian angular derivative from its own position or radial velocity using the same interpolation. It measures its difference from the independent six physical terminal traces. Unresolved between-label errors and $D_*$ are not silently set to zero. An all-angle bound on the protected position's first form is available from the cited certificate, but it does not bound the higher angular tails of its three terminal functions. The controls, finite shape-cone and chord tests, and held-out measurements do not certify full reach or establish convergence to a fixed-metric isometry.

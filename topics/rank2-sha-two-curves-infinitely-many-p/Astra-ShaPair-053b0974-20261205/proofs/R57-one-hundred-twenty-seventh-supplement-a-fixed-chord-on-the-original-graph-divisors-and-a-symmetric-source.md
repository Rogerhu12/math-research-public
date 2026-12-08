# A fixed chord on the original graph divisors and a symmetric source with the same marked readings

Work on $E=E_{219}$ with $P,Q,\Phi=-\pi$, the degree-sixteen cover $g:Z\to E$, and the full functions $F(t,z),\mathcal M(t,X)=\operatorname{Nm}_{1\times g}F$ of R57.121. We use the original auxiliary ray and a positive-density refinement of the Frobenius class certified in R57.125. Put $N=\#E(\mathbf F_q)$ and $h=f_{N,Q}$, so $\operatorname{div}h=N([Q]-[O])$. The two graph lists of R57.122 gave $\mathcal T(Q)=L_q^{-16(q-a-b)}$ and $L_q^{-16}$ respectively, with $\mathcal T(O)=1$ on that class. Our first formula retains every point of the moving divisors in the two Lang terms of R57.125. Our second construction preserves both complete graph readings after replacing the two-variable function by a symmetric one.

## A universal chord with the original marking

For $\sigma=1,i$ set $D=\sigma^{-1}P$ and $t_0=Q+\sigma^{-1}g(z)$. Let $l(A,B)(u)$ be the usual Weierstrass line through $A,B$, with common leading coefficient at $O$. Define the rational function
$$
 L_D(u,v)=\frac{l(v+D,-D)(u)}{l(v-D,D)(u)}
 \quad\text{on } E_u\times E_v .
$$
The third point of either line is $-v$. The divisor on the full surface is
$$
 [u=v+D]-[u=v-D]+[u=-D]-[u=D]+[v=D]-[v=-D].                    \tag{1}
$$
Indeed the generic $u$-divisor is supplied by the two lines. At $v=D$ the denominator slope has a simple pole, since its first argument tends to $O$ and its second stays at $D$; at $v=-D$ the numerator has the corresponding pole. Both slopes have simple poles with the same leading coefficient at $v=O$. In the invariant differential parameter $s$ there, the abscissas of $v\pm D$ differ from those of $\pm D$ to first order by $\pm2y(D)s$, and the respective ordinate differences from $\mp D$ are $\pm2y(D)+O(s)$. Tangent lines at $v=\pm2D$ are ordinary limits. This proves (1), $L_D(O,v)=L_D(u,O)=1$, and
$$
 L_D(u,v)L_D(v,u)=1,\qquad
 \frac{h(u-D)}{h(u+D)}=\frac{h(-D)}{h(D)}L_D(u,Q)^N .            \tag{2}
$$
For the first identity the transposed divisor is the negative of (1); for the second compare divisors on $E_u$ and evaluate at $O$. The points used in (2) are distinct outside a fixed finite set. At $\sigma=i$, $D=-iP$ and the constant is the original $h(iP)/h(-iP)$ of R57.107. No reduction-dependent choice of an $N$th root enters.

## The zero-cycle on the elliptic curve over the function field of the cover

Write $\Delta_z=\operatorname{div}_v F(v,z)$ at the generic point of each component of $Z$. There is a direct description on the original square, including the support of each signed row. For row $\beta$ of R57.121 choose a lift $B_\beta$ of $e_\beta\beta'\widetilde X$ under $\delta_i:J\to E^+\times E^-$ over the algebraic closure of that function field; for the base row choose a lift of $\widetilde X$ under $\delta_{++}$. For each of the nine kernel elements $K$ set $A=B_\beta+K-Y_{\phi_2R}$. For each genuine old root $R_0$ and $l\in L$, take the entire degree-two fibre
$$
 \phi_1R'=\phi_{1*}(A-jR_0-l)+\phi_1W,\qquad
 \psi(0,v)=jR'+jR_0+l-A.                                          \tag{3}
$$
There is exactly one $v$ for each point of the fibre, with its scheme multiplicity. Indeed $\ker\phi_{1*}$ is exactly the copy $\psi(0,E)$. Writing an arbitrary point as $\psi(A_1,A_2)$ shows this directly: $2A_1=0$ on that kernel, and subtracting the graph-of-$F$ kernel element with first coordinate $A_1$ gives a unique representative with first coordinate zero. Thus the second equation of (3) inverts an isomorphism. The fibre is the Cartier pullback of the translated theta curve by this elliptic coset; projection by $\phi_{1*}$ gives its degree two with the same ramification multiplicities. The offset $\phi_1W$ records $jR'=R'-W$.

Give these points coefficient $4\lambda(c(R_0))\lambda(l)\lambda_\beta$ in a sphere row and $-2a\cdot4\lambda(c(R_0))\lambda(l)$ in the base row. Their sum over all the rows, old roots, dyadic marks and kernel elements is $\Delta_z$. This follows from $\delta_i^*\operatorname{Nm}_{\delta_i}H_\lambda=\prod_{K\in\ker\delta_i}H_\lambda(\cdot+K)$ and the literal $jC+jR_0+l$ divisor in R57.119(5). A different lift permutes the kernel summands. This gives a Galois-invariant cycle of degree zero; the products below are field norms over closed points with their multiplicities, and include inseparable multiplicities when present.

Write $H_D(u,z)=F(u-D,z)/F(u+D,z)$ and put
$$
 K_D(u,v)=L_D(u,\Phi v)/L_D(u,v)^q.
$$
With all products taken on the same fixed $Z$, one has
$$
 \frac{H_D(t_0,\operatorname{Fr}_Zz)}
      {H_D(\Phi t_0,\operatorname{Fr}_Zz)}
       =\prod_{v\in\Delta_z} K_D(t_0,v),                              \tag{4}
$$
where the exponent at $v$ is its coefficient. In fact
$H_D(u,z)=(F(-D,z)/F(D,z))\prod_{\Delta_z}L_D(u,v)$ by the generic divisors and normalization at $O$. Both fixed-$t$ restrictions are generically nonzero and finite: above $g=P$ the nine arguments have centres $Y_{\pm D\pm Q}$ up to dyadic marks and three-division shifts, and the rational noncanonical-divisor argument of R57.121 applies, since those centres are fixed nontorsion. Equivalently one can use this argument separately on every component, each of which dominates $E_X$. On Frobenius pullback the old scalar cancels, $\Delta_{\operatorname{Fr}z}$ has roots $\Phi v$ with the original multiplicities, and $L_D(\Phi u,\Phi v)=L_D(u,v)^q$. This proves (4).

The divisor of $K_D$ has *no* $v$-axis terms: $\Phi^*([D]-[-D])=q([D]-[-D])$ since $D$ is rational over $\mathbf F_q$. Its $u$-axis terms are $(1-q)([u=-D]-[u=D])$, whose entire contribution in (4) vanishes since $\deg\Delta_z=0$. On the normalizations of the correspondences (3) the remaining pullbacks are exactly
$$
 [t_0=\Phi v+D]-[t_0=\Phi v-D]
            -q[t_0=v+D]+q[t_0=v-D].                                \tag{5}
$$
Push these divisors to $Z$ with the indicated weights. To take this formula for the net divisor of (4), first combine common components of $\Delta_z$. The two identity-graph coincidences cannot hold identically on a retained component: both complete functions $F(t_0\pm D,z)$ are nonzero on the two original separable graphs. The Frobenius coincidences cannot hold identically either, since $t_0$ is separable and $\Phi v$ has zero differential, or, after inseparable extensions, directly by the nonzero complete Frobenius-graph norms of R57.125. Equivalently one can first perform the norms in the common function field and take the divisor of the resulting rational function. At a point where a branch is vertical in an affine presentation, use its proper normalization over $Z$. This procedure retains every leading term; it does not replace a coincident evaluation by zero.

For clarity about its place in the global comparison, put $A_\pm=F(t_0\pm D,\operatorname{Fr}_Z z)/F(\Phi t_0\pm D,\operatorname{Fr}_Z z)$. The plus and minus norms in $W_\sigma$ are respectively the norms of $A_-$ by $t_0-D$ and $A_+$ by $t_0+D$. Their ratio on the common cover, $A_-/A_+$, is exactly (4). The two tests pulled back from $h$ differ by (2). These statements are equalities in the function fields before any divisor pairing. Where individual divisors meet a zero or pole of a test, their common-parameter leading values retain the corresponding tame sign to both sides. The formulas therefore specify the original products without asserting that independently regularizing different factors gives the pairing of the product.

## A symmetric source on the same Frobenius packet

In this part take $\sigma=i$, $D=-iP$ and $H(u,v)=\mathcal M(u,i(v-Q))$. Both original axes required for symmetrization are exact. R57.125 gave $\mathcal M(O,X)=1$. Also
$$
                             \mathcal M(t,O)=1 .                       \tag{6}
$$
Indeed above $X=O$ the two markings satisfy $r^2=-2,\ s=0$, so $\phi_2R=O$. The involution of R57.121 sending $(U,R,T')$ to $(-U,\iota R,-T')$ restricts there to negation of both elliptic arguments with $R$ fixed. Compose it with $j_0$. On this fibre the composite sends $U$ to $U+T_+$, $R$ to $cR$ and $T'$ to $T'$. It translates $\widetilde X$ by $\delta_{++}l_{T_+}$ and leaves $Y_t$ unchanged. Every $\beta$ fixes the true old two-torsion $L$, and $H_\lambda$ is inverted by translation by $l_{T_+}$. Therefore all nine factors in each row norm are inverted as a product, as is the base norm. No geometric point is fixed by the translation of $U$, and the multiplicities of the two paired branches agree. At generic $t$ these are units: the varying elliptic axis is not contained in any translate of the old genus-two curve. This proves (6) as a rational-function identity, including the negative possible base exponent.

Define $h_0(u)=H(u,O)$ as a one-variable function and let $e_0=h_0(O)$. The generic restriction exists by the rowwise check below. Inversion $\mathcal M(-u,X)=1/\mathcal M(u,X)$ implies $\operatorname{ord}_O h_0=0$ and $e_0=\pm1$. Put
$$
 S_q(u,v)=\frac{e_0 H(u,v)H(v,u)}{h_0(u)h_0(v)} .                 \tag{7}
$$
It is symmetric and $S_q(O,v)=S_q(v,O)=1$ as rational functions. For each original endomorphism $\rho$ in either graph list take $v=Q\pm D+i^{-1}\rho(u-Q)$, and replace the corresponding $\mathcal M(u,\pm P+\rho(u-Q))$ by $S_q(u,v)$. On the packet specified below this new product of graph ratios has exactly the original values at $O$ and $Q$ for both lists. The arithmetic checks exclude a basepoint of an added factor at an individual graph; an axis identity alone would be insufficient.

We use $q_0=220018333$, $w^2=2$ and the finite-field conventions and code of R57.125. At $X=O$ one has $V=\phi_2R=O$ and the following geometric fibre data:
$$
 r=34917289w,\quad k_0=203428801+12435004w,\quad x(T')=219914090.
$$
Both $x(U)=219\pm k_0$ give points over $k_2$, and both satisfy $[(\pi^2-1)/3]U\ne O$. The second $r$ is treated by the $T_+$-translations and the sign changes of R57.125. The $T'$ ordinates lie in $k_2$. These assertions can be verified with the same square root, group addition and endomorphism test as in the R57.125 certificate, substituting $r^2=-2$ for the formula with finite $x(X)$. Thus for any rational centre $t$, the isotropic reduction of $\delta_i(0,t)$ and the anisotropic image of the $U$-coordinate exclude $L'$ on every row at $(t,O)$. The base row has the same test. All its three-division lifts are in $k_6$ and the old four-cycle excludes the translated theta curves as in R57.125.

At $X=-iQ$ a fibre is given by
$$
 r=192653722w,\quad k_0=184991113+41516058w,\quad
 T'=(136331932,105694715w),\quad V=(1233,87164718w).
$$
The two $U$'s can be taken to be
$$
 \begin{split}
 &(184991332+41516058w,\ 138400264+199562829w),\\
 &(35027439+178502275w,\ 185926749+79939141w).
 \end{split}
$$
Coordinate conjugation sends $w$ to $-w$. Addition on $y^2=x^3-219^2x$ gives
$$
 U+\Phi U=T_+,\qquad T'+\Phi T'=O,\qquad V+\Phi V=O.                \tag{8}
$$
Negations and the replacements $U\mapsto T_+\pm U$ preserve (8). For a direct check, $k_0\bar k_0=95922=2\cdot219^2$, and addition of each displayed $U$ to its coordinate conjugate gives $(219,0)$. The sign of the ordinate of $V$ and of $T'$ can be reversed. The abscissas and denominators avoid the ramification loci. The independent BigInt certificate [r127-independent-symmetric-source-check.mjs](../scripts/r127-independent-symmetric-source-check.mjs) reconstructs both displayed fibres, tests all curve and fibre equations, verifies both nonzero three-division quotients at $X=O$, and checks (8), its negations and its $T_+$-translations. It uses the field operations and group law directly, independently of the author's computation. These finite checks certify the witness, not the original infinitude claim.

The tests at these two fibres persist on the Frobenius class of the witness after adjoining the two fixed characteristic-zero fibres, their elliptic coordinates and their three-division fibres to the field used in R57.125. In (8) the conjugation of $k_0$ is constrained already in characteristic zero by $r\mapsto-r$ and $k_0\mapsto\pm2d^2/k_0$. At the witness the two options are distinct. Once the abscissas are matched the two ordinate options are distinct as well. Thus (8) determines an action on the geometric points themselves. The elliptic addition formulas identify the unique lift, and the same permutation gives (8) at each good prime in this class. The old conditions are unchanged; any further large primary congruence remains available by the ray intersection argument of R57.125.

For a fixed nontorsion rational $t$, every row above $(t,-iQ)$ is a unit outside a fixed finite set of primes of this class. If its split-surface argument belonged to the old two-torsion image $L'$, apply $1+\Phi$. Equation (8) makes the image of the moving $\widetilde X$ a two-torsion point, and kills the $V$-shift. What remains is $\delta_iY_{2t}$ modulo two-torsion. The latter cannot be two-torsion for large $q$: $\delta_i$ is a $3$-isogeny in each direction with dual composite $[3]$, and $Y:E\hookrightarrow J$ is injective, so this would annihilate $[12]t$ on reduction. The same reasoning works for the base row. Once outside $L'$, the old four-cycle and the $k_6$ argument apply again.

At $u=Q$ all plus or minus graphs have $v=Q\pm D$. Their added factor in (7) has the common, per-sign value $e_0/(h_0(Q)h_0(Q\pm D))$ by (6) and the just-proved pointwise regularity over $X=O,-iQ$. In the ratio of the two signs the multiplier is independent of $\rho$, and its power is $\sum n_\rho=0$. At $u=O$, the values of $v$ are $\pm D,\ Q\pm D,\ Q\pm D+iQ$ in the two lists; the extra $\alpha_\ell$ term kills $Q$ because $\Phi Q=Q$. These are fixed nontorsion points, as are $Q$ and $Q\pm D$, by the Gaussian independence of $P,Q$. Only this finite set of centres is needed for (8). For the original $H(O,v)$ factors use exactly the regular fibres of R57.125, including $X=\pm P$. At the transposed factors and frame $h_0(v)$ use (8). The remaining $u$-only frame $h_0(u)$ is a one-variable unit at $O$ by inversion; no independent two-variable regularity at $(O,-iQ)$ is assumed. Hence each graph value at $O$ is $1$. This proves the asserted preservation of the entire marked product. Raising, dividing or taking a square root of $L_q$ was unnecessary.

## Exchange on the actual Frobenius graphs

The separable pair for $\rho=i$ is now an exact translation difference. If $B(u)=S_q(u,u-D)$, its graph ratio is $B(u+D)/B(u)$. There is also a global comparison on the two graphs for $\rho=i\Phi$. Let $s=u+\Phi u\pm D$ and let $N_\pm(s)$ denote the norms of $S_q(u,\Phi u\pm D)$ by these maps. Both maps have degree $\deg(1+\Phi)=q+1-2a$ and are separable. At the generic point of the $s$-curve the following identity includes every point of the indicated finite fibre:
$$
 \frac{N_-(\Phi s)}{N_+(s)}=
 \prod_{u+\Phi u+D=s}
 \frac{S_q\big(u+(\Phi-1)s,\Phi u+D\big)}
      {S_q(u,\Phi u+D)} .                                         \tag{9}
$$
Indeed $u'=\Phi u+D$ maps this full fibre bijectively to $u'+\Phi u'-D=\Phi s$ over algebraically closed coefficients. The second argument of that minus graph is $\Phi^2u=u+(\Phi-1)s$. Symmetry in (7) permits its interchange with the first argument. At every rational $s$ where all these evaluations are units, $N_+(s)=N_-(s)$ exactly. All the $u$ there belong to $k_2$, since $(\Phi^2-1)u=(\Phi-1)s$. Formula (9) neither identifies the orders of the two norms at colliding fibres nor equates their separate leading coefficients there. The actual odd-primary comparison of $\mathcal B_q$ and $C_q$ remains open.

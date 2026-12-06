# R138 supplement. The shared unary division polynomial as a product on the nontrivial two-isogeny coset

Keep $K=\mathbf Q(i)$, $E_1:y^2=x^3-x$, $T_0=(0,0)$, the original signed section $P_{137}$ and the rigidified $U=\Sigma\sqrt{x}$ of R138. The fixed marked R113 data are on $E_{137}$ and their images on $E_1$ over the plus residue field will be denoted by the same letters $P,T$. The sign of the chosen square root of $137$ changes both points by $[-1]$. Their coordinates $x_\pm=x(P\pm T)$ on $E_1$ are reductions of fixed elements of $K$ obtained by dividing the corresponding $E_{137}$ coordinates by $137$. Put
$$
     X_\pm=x_\pm^{-2},\qquad v_\pm=(x_\pm-1/x_\pm)^2,\qquad
     m(V)=c^8(x_+/x_-)^2\,\frac{V-v_+}{V-v_-}.
$$
This expression can be evaluated before reduction at any $Q$ where its denominators are units. Retain the exclusions for colliding marked points or points of order two from R113. The formula below also holds by direct evaluation when the reductions of $v_+$ and $v_-$ happen to agree, as no $v_\pm$ belongs to the product set.

Take a sufficiently large $Q=\pi\bar\pi\equiv1\bmod8$ with $(137/Q)=1$, using the actual R42 markings at $\bar\pi$. Write $\alpha=\bar\pi-1$, $N=\mathrm N\alpha$ and $n=(Q-1)/4$. If $\bar\pi=a+bi$ is primary, $Q\equiv1\bmod8$ implies $4\mid b$ and $a\equiv1\bmod4$. Thus $\alpha\in4\mathbf Z[i]$ throughout this progression. Define
$$
 B_\alpha(X(z))=\frac{U(\alpha z)}{U(z)^N},\qquad X(z)=1/x(z)^2,\qquad
 \mathcal V_Q=\{v\in\mathbf F_Q:\ v^n=-1,\quad (v+4)^{2n}=-1\}.
$$
This is the same polynomial entering $U_{\rm ar}(t)^{N-(a_Q-1)^2}= B_{a_Q-1}(X(t))/B_\alpha(X(t))$ on the original opposite division kernel in R138 (1). The full marked value satisfies
$$
 B_\alpha(X)\bmod\bar\pi=\prod_{v\in\mathcal V_Q}\big((1-X)^2-vX\big),
 \quad |\mathcal V_Q|=N/8,\qquad
                         Z_Q=\prod_{v\in\mathcal V_Q}m(v).                    \tag{1}
$$
The first product has value one at $X=0$, as dictated by the original rigidification. It holds for the whole range of $Q$ above; the stronger ray in R138 is used for its separate trace of the fixed old Legendre poles.

## The phase on the even division kernel

The quotient $B_\alpha$ is invariant under $[i]$, descends to $E_1$ since $\alpha\in4\mathbf Z[i]$, and has only the pole of order $N$ at $T_0$. The function $X$ has pole order four there and gives the quotient by $\mu_4$, so $B_\alpha\in K[X]$ has degree $N/4$ and constant coefficient one. At the good place $\bar\pi$, $[\alpha]=\mathrm{Fr}_Q-1$ is étale. Its fibre above $T_0$ has $N$ distinct simple points, none equal to $T_0$. Its rigidified quotient has the same divisor and pole degree after reduction: the closures of the fibres over $O,T_0$ are disjoint there and the value at $O$ is one. In particular there is no vertical scaling.

Let $s=\Sigma/U$ on the doubled R85 frame. Its square is $1/x$, so translation through a deck point $h$ of the double-period lattice cover acts by a constant sign $e(h)$, since the quotient of the two functions has square one. These signs form a character. At $s(O)=0$ the derivative in the fixed invariant differential is one. For $u\in E_1[\alpha]$ define $e_\alpha(u)=e([\alpha]u')$, where $u'$ is any lift to the doubled frame. This is a character independent of the lift because $\alpha$ kills the deck kernel. These identities and the sign character specialize at any of the indicated odd places. For $u\notin E_1[2]$, comparing in
$$
   W_\alpha(z)=B_\alpha(X(z))\frac{s(\alpha z)}{s(z)^N},
       \qquad W_\alpha=\frac{\Sigma(\alpha z)}{\Sigma(z)^N},
$$
at its simple zero $u$ gives
$$
           D W_\alpha(u)=\alpha e_\alpha(u)x(u)^{N/2} B_\alpha(X(u)).
$$
One can take the leading term after reduction, or first take the unique étale lifts of the special division points and then reduce. The original characteristic-zero Mordell–Weil markers need not be $\alpha$-torsion. On the reduction $P,T\in E_1[\alpha]$, and $e_\alpha(P+T)=e_\alpha(P-T)$ because their difference is $2T$. R138's exact ratio of the two leading coefficients yields
$$
                 Z_Q=c^N(x_+/x_-)^{N/2}
                                   \frac{B_\alpha(X_+)}{B_\alpha(X_-)}.        \tag{2}
$$
This keeps the R113 torus coordinate $c$ and also accounts for the relative sign before squaring.

## The two characters and the isogeny coset

A geometric root of $B_\alpha$ corresponds to $\mathrm{Fr}_Q(z)=T_0+z$. For finite $z=(x,y)$ with $xy\ne0$, translation by $T_0$ sends it to $(-1/x,y/x^2)$. No point of order two lies in the fibre since $E_1[2]$ is rational. Thus
$$
      x^{Q+1}=-1,\qquad y^{Q-1}x^2=1.
$$
The first condition is $X^{2n+1}=-1$. Consequently $X^Q=X^{-1}$, and $v=(1-X)^2/X=X+X^{-1}-2\in\mathbf F_Q$. Using $y^2=x(x^2-1)$ gives
$$
     y^{Q-1}x^2=X^{-3n-1}(1-X)^{2n}=-v^n .
$$
The possible fixed points under inversion are absent: $X=1$ violates the first equation and $X=-1$ gives $v=-4$ with $v^n=1$ by $Q\equiv1\bmod8$. Hence $X$ and its inverse are distinct. Their quadratic equation has discriminant $v(v+4)$, a nonsquare. Since $v^n=-1$ implies $(v/Q)=+1$, this gives $(v+4\,|\,Q)=-1$.

Conversely for $v\in\mathcal V_Q$, the polynomial $X^2-(v+2)X+1$ is irreducible over $\mathbf F_Q$ from that discriminant. A root satisfies $X^Q=X^{-1}$ and $X\ne\pm1$. From $v+4=(X+1)^2/X$ it follows that $(v+4)^{2n}=X^{-(2n+1)}$, hence $X^{2n+1}=-1$. The calculation of $y^{Q-1}x^2$ now gives $1$, independent of the choice over this geometric $X$. Thus both roots occur in $B_\alpha$. Each of its $N/4$ roots accounts for one four-element orbit. Pairing inverses and using the constant term gives the first two identities of (1). In (2) each quadratic factor is $X_\pm(v_\pm-v)$. Its ratio contributes $X_+/X_-=(x_-/x_+)^2$, occurring $N/8$ times. This proves the last equality of (1).

There is an intrinsic description on the fixed degree-two isogeny
$$
 \phi:E_1\longrightarrow E^+:\ y'^2=x'^3+4x',
 \quad (x',y')=(x-1/x,\ y(1+1/x^2)).
$$
The trivial coset of $\phi E_1(\mathbf F_Q)$ consists of $O,(0,0)$ and the points with $x'$ a nonzero square. Indeed $x'=(y/x)^2$ on its image, and $(0,0)$ is the image of $(1,0)$. Conversely if $x'=r^2\ne0$, $x'^2+4=(y'/r)^2$ gives both roots of $x^2-x'x-1=0$ over the residue field. Taking $y=rx$ gives a point of $E_1$, since $x'=x-1/x$; choose one of the signs and roots to get the specified $y'$. Thus the complement is precisely $(x'/Q)=-1$. The nonzero $2$-torsion abscissas $\pm2i_0$ are squares, since $Q\equiv1\bmod8$. On the complementary coset, $v=x'^2$ satisfies the two conditions in (1); conversely they give exactly one four-element $\mu_4$-orbit there. The two marked $v_\pm$ are $x'(\phi(P\pm T))^2$ on the trivial coset, hence all factors in the marked formula are regular and nonzero. This realizes the common polynomial on a specified isogeny coset using the original marks. Comparing its product with the original $J_Q$ positive fibre in R136 remains an additional step.

## Review and exact checks

The root and the independent global reviewer read the full argument: the even-kernel sign character, good reduction with no vertical scaling, the inverse-pair normalization, the factor $c^8$, and the exact isogeny image criterion were each checked. The root also compared the displayed two-character product with the independent Miller addition in the existing [Miller certificate](../scripts/miller137-certificate.mjs) at $Q=313,617,641,881,1249$. The coset sizes were respectively $36,82,74,104,160$, and both computations gave $Z_Q=277,134,531,342,293$. These finite checks verify the normalization in examples; the all-prime identity is proved above. The equality to the original angular positive-fibre product is not asserted.

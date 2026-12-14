# R3642 — Every negative Rubin weight on one inert CM orbit and the first wrapped carry in its genuine high toric derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md)。以下保留全部证明正文。

# Every negative Rubin weight on one inert CM orbit and the first wrapped carry in its genuine high toric derivatives

Write $K=\mathbf Q(\omega)$, $p\equiv2\bmod3$, $L=p+1$ and $q=19$ or $37$. Let $\nu$ be the original rank-two cubic marking and $\eta=\bar\nu$ its rank-zero companion. All assertions about $p$ are for sufficiently large primes. Fix the original embedding of the old frame and the physical local torus $\Delta\times\Gamma$ of the [first-orbit comparison](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md). Write $\rho(u)=u/\bar u$, $\theta_p$ for its residual Teichmüller character, $\mathcal R=\mu_\nu/\mu_\eta$ for the bounded, equally normalized quotient with the two old primes deleted, and $P_l$ for the average with coefficients $\rho(\delta)^{-l}$ on $\Delta$. In particular the choice of place in what follows is fixed.

At every integer $1\le k\le p$ this gives an actual higher-weight central value for the original measure:
$$
 \mathcal R(\rho^{-k})=
 e_{\nu,\eta,p}
 \frac{L_{Np}(\Xi_{\nu,k},k)}{L_{Np}(\Xi_{\eta,k},k)},\qquad
 \Xi_{\alpha,k}((\lambda))=
    \bar\lambda^{2k-1}\epsilon(\lambda)\alpha((\lambda))
                               \theta_p(\lambda)^k.                 \tag{1}
$$
Here $N=3\cdot19\cdot37$, $\epsilon(\lambda)\lambda=D((\lambda))$ is the original conductor-$27$ CM character and $e_{\nu,\eta,p}$ is the same quotient of old marking units as at $k=1$. The reference in (1) is nonzero for **all** the indicated $k$, including weights growing linearly with the varying conductor $p$. In the actual divided-derivative frame its valuation is $k/L$. The numerator in that frame has valuation $k/L+v_p(\mathcal R(\rho^{-k}))$.

For $k=L/2$ the extra tame twist is the quadratic Dirichlet character $\chi_{p^*}\circ N_{K/\mathbf Q}$, $p^*=(-1)^{(p-1)/2}p$. For $p\equiv8\bmod9$ and $k=L/3$ it is the inverse cubic residue symbol $(\lambda/(p))_3^{-1}$. Both of these characters in (1) have values in $K$, with the algebraic factor $\bar D^{2k-1}\alpha$ multiplied by the indicated twist. In particular the rank-zero comparison supplies unconditionally nonzero central values for these explicit varying-weight quadratic and cubic families. Their low weight-two specializations need not have positive sign. If the original central order is at least four, (1) has valuation at least $4(1+v_p(k))$ for **every** $k$ in its range.

There is further information on the other angular components of each of these very same derivatives. When the derivative first crosses the angular boundary, its initial binomial factor can vanish modulo $p$. Formula (7) below computes its next digit, including the change from the exact horizontal coordinate to the integral one. At the top shift $k=p$ this still reads fixed nonzero classical coefficients at low angular labels. The higher-weight $L$-values in (1), their reference valuations and the wrapped first carry extend the weight-one calculations of the [marked first-digit estimate](../notes/2026-12-14-only-doubly-logarithmically-many-exactly-zero-marked-first-orbit-fermat-values-on-each-logarithmic-scale.md).

## The opposite horizontal Taylor coordinate

Put $a=u(y^3)$, $b_1=yv(y^3)$, $s=b_1/a$, $w=1/s$, and $g_\alpha=b_1H_\alpha(y^3)$. Use the same old algebraic Hodge sections and the actual first CM neighbors $y_t$ of the preceding comparison. Each is a simple zero of $a$ on which $b_1$ is nonzero. The Schwarz Wronskian gives the operator
$$
 \mathcal D=\partial_w=-b_1^2\sqrt{1-y^3}\,\partial_y,\qquad
 \mathcal D=-s^2\partial_s.                                           \tag{2}
$$
The square root is the one with value one at the origin. Indeed $ds/dy=(1-y^3)^{-1/2}/a^2$ with the normalization $s'(0)=1$. This makes (2) a regular analytic derivation at every actual neighbor, although $s$ has a pole there.

Set $j=k-1$. At one chosen neighbor $y_*$ define
$$
 B_{\alpha,k,j}=P_k(\mathcal D^j g_\alpha/j!)(y_*).
$$
Since $w(h y)=\rho(h)^{-1}w(y)$, taking the $j$-th Taylor coefficient at $w=0$ in the crossed identity
$P_1g_\nu=(\rho^{-1}\mathcal R)*P_1g_\eta$ gives
$$
     B_{\nu,k,j}=\mathcal R(\rho^{-k}) B_{\eta,k,j}.                 \tag{3}
$$
The pro-$p$ group fixes the point. Taylor expansion of each translate on a small closed neighborhood and bounded integration commute degree by degree. Equivalently, at this point the $j$-th Taylor functional has exactly character $\rho^{-j}$ for translation. On the tame group the same coordinate change replaces the original angular label $1$ by $1+j$. This proof of (3) by jets also holds for every $j\ge0$ without a nonvanishing assertion for its denominator outside the stated range.

We give the archimedean identification of these jets. Use quotient lattices $L_t\subset\mathcal O_K$ of index $p$ with common isogeny $z\mapsto pz$. Transport the two source de Rham eigenvectors through this isogeny on rational de Rham cohomology. Under comparison with the horizontal crystal the transport is common to all these marked lines: every isogeny has the specified reduction equal to relative Frobenius and its map on the common rational crystal is that Frobenius. At each actual lifted quotient the two eigenvectors are the two CM eigenlines. In complex period coordinates transport multiplies the common $dz$ and $d\bar z$ frames by the same factor $p$ for the maps $z\mapsto pz$ on the chosen lattices. A fixed scalar in each horizontal frame is consequently independent of the line. The parameter $w$ is a scalar multiple of the Cayley coordinate in this transported frame and $b_1$ gives its weight-one normalization. This statement uses both transported vectors. Fixing the Hodge vector alone would allow a shear in which a higher Taylor coefficient mixes lower ones.

Explicitly, uniformize the complex marked deformation with periods $\lambda+c w\bar\lambda$ for $\lambda\in L_t$, with one common constant $c\ne0$ from the two frames. Normalize the weight-one Hodge factor by the coefficient of $\lambda$, so that its value at $w=0$ has exactly the old lattice normalization. This description follows by writing a horizontal Hodge line as the span of the two transported de Rham vectors with period ratio $w$. The normalized old Eisenstein kernel in this gauge has $j$-th coefficient
$$
 \frac{(-c)^j}{6}\,
 \left.\sum_{\lambda\in L_t\setminus0}
   \overline{c_\alpha(\lambda)}
   \frac{\bar\lambda^{j}}{\lambda^{j+1}|\lambda|^{2z}}\right|_{z=0}
$$
times the same quotient scaling as at $j=0$. Here $c_\alpha=\overline{\epsilon\alpha}$ on old units, extended by zero. One way to verify the regularized derivative is to insert the usual factor $\operatorname{area}(L)^z/|\lambda|^{2z}$ before differentiating. Keeping the antiholomorphic variable fixed at the CM point, the area factor in Cayley coordinates is constant there, since the area pairing of $d\bar z$ with itself is zero. The holomorphic denominator contributes $(1+z)_j/j!$ rather than $1$, which becomes $1$ at $z=0$. The continued Hecke series at this point is regular: each residue-class lattice sum after a derivative has nonzero angular degree $2j+1$, hence its theta Mellin transform has no constant polar term there. Equivalently, the scalar weight-one Eisenstein row is holomorphic and its normalized CM Taylor coefficients are its Shimura--Maass coefficients. For this Taylor expansion see [Voight and Willis, section 2](https://jvoight.github.io/articles/ModFormPaper-090317.pdf). The analytic formula is insensitive to the common nonzero change of scale $c$.

The old frame is conjugated by the reduction of the isogeny, so its test is $\overline{c_\alpha}$ times the old scalar of the first-orbit comparison. The action on physical lines is $t\mapsto u^{-1}t$. Thus summing over the lines after the derivative weights each $p$-unit vector by $\theta_p(\lambda)^k$. The $p$-divisible vectors, common to all the lines, cancel since $1\le k<L$. Multiplying the summand by $N(\lambda)^k$ gives precisely (1). For $u_0\in\mu_6$ the factor on changing the ideal generator is $u_0^{-(2k-1)}u_0^{-1}u_0^{2k}=1$. For the two indicated small tame orders, $3\mid k$, hence $\epsilon^{2k}=1$. On $p$-units $\theta_p(\lambda)^{L/2}$ is the lift of $\lambda^{-(p^2-1)/2}$, the quadratic character of $N\lambda\bmod p$. Similarly $\theta_p(\lambda)^{L/3}$ is the lift of $\lambda^{-(p^2-1)/3}$. These equalities give the twists with their stated orientations.

The comparison with primitive values is uniform in $k$. The restriction of the old ray factor to units at the prime above $3$ is the original $\epsilon$ in the ideal-generator convention (the corresponding local-unit convention uses its inverse). It has conductor $(3)$: reduction on $(\mathcal O_K/(3))^\times=\mu_6$ gives $\epsilon(u)=u^{-1}$. Both cubic old marks are locally trivial there because $q\equiv1\bmod9$ is a cube in $\mathbf Q_3$. In the two small-order cases $\bar\epsilon^{\,2k-1}=\epsilon$. The quadratic twist is unramified there and its value on a uniformizer $\sqrt{-3}$ is $(3/p)$ by its norm. In the cubic case the twist is trivial at $3$: cubic reciprocity on primary generators identifies it with the inverse Kummer character of $-p$, and $-p\equiv1\bmod9$ is a cube in $\mathbf Q_3$. Equivalently the same uniformizer has residue ratio $-1$ at $p$, and $k=L/3$ is even. This keeps the local type on the original row through the two different branches. All the characters of (1) are ramified at $p$ because $0<k<L$.

At an old prime $(\lambda)$ unramified for the row in question, with any permitted generator prime to the old tests (or by the local character of the primitive row if this is the passive deleted split prime), its reciprocal Euler root at the center reduces to
$
 \frac{\Xi_{\alpha,k}((\lambda))}{N(\lambda)^k}
             \equiv\frac{\epsilon(\lambda)\alpha((\lambda))}
                            {\bar\lambda}\pmod p.
$
Indeed $\theta_p(\lambda)\equiv\lambda/\bar\lambda$ in the physical embedding. This fixed number has complex absolute value $1/\sqrt{N(\lambda)}$. Thus the deleted Euler factors are units at all sufficiently large study primes, simultaneously for the entire weight range. The primitive ratio in (1), with the same complex period canceled between the two rows, has exactly the displayed local valuation. Both reference forms have nonzero primitive central values. When using the frame with $k!$ instead of $(k-1)!$, both evaluations are divided by $k$ and their ratio is unchanged. The reference valuation in that frame is $k/L-v_p(k)$, which differs at the endpoint $k=p$.

## Uniform integral coefficients through the full first orbit

Write $t=L^{-1}\sum_{\delta\in\Delta}\rho(\delta)^{-1}\delta y$ for the integral linearizing coordinate with leading coefficient one, $t_*=t(y_*)$, and $z=t^L$. Its inverse is integral. One has $v_p(t_*)=1/L$, $s=t(1+O(t^L))$ formally, and
$$
              \mathcal D=-t^2 B(t^L)\partial_t,\qquad B(0)=1.
$$
The displayed shape follows from tame equivariance. We use the following uniform bounds up to the boundary. In $v(y^3)=b_1/y$, the coefficient of $y^i$ has valuation at least $-\lfloor i/(p^2-1)\rfloor$. Indeed the $p$-level of its Pochhammer ratio has no deficit: in a partial block the upper root in $12h+5$ precedes the lower root in $3h+4$ in both inert classes mod $12$. Each $p^e$ with $e\ge2$ costs at most one in the partial block, and only if $i+1\ge p^e$. If $h$ levels can cost, $i\ge p^{h+1}-1\ge h(p^2-1)$. Full blocks have balanced numerator and denominator multiplicities. This bound also holds for products and for substitution of an integral series vanishing to order one, by superadditivity of the floor function in the available degrees. The extra factors $\sqrt{1-y^3}$, $(y/t)^2$, $dt/dy$ and $H_\alpha$ are integral. Consequently $[t^i]B(t^L)$ and $[t^i](g_\alpha/t)$ satisfy the same bound.

Differentiation and multiplication in (2) show that the coefficient of $t^{1+j+i}$ in $\mathcal D^j g_\alpha/j!$ has valuation at least $-\lfloor i/(p^2-1)\rfloor$ for $j<p$. At each step the least degree increases by one and no new denominator arises; $j!$ is a unit in this whole range. The same proof starting at degree $r$ applies to $\mathcal D^j(P_r g_\alpha)/j!$ for $1\le r\le L$, with the bound $-\lfloor(r-1+i)/(p^2-1)\rfloor$ in degree $r+j+i$. The lower powers selected by $P_r$ are absent. In particular the tail $i=nL$ with $n\ge2$, after division by $t_*^{r+j}$, has valuation at least two: for $n=2$ the bound is integral, and for $n\ge3$ one has $n-\lfloor(r-1+nL)/(p^2-1)\rfloor\ge2$. All the series used here converge on the closed first circle.

The fixed horizontal expansion is $g_\alpha=\sum_{h\ge0} D_\alpha(h)s^{3h+1}$, formally at the original origin. For $k\le l<L$ with $l-k\equiv0\bmod3$, (2) gives
$$
  t_*^{-l}P_l(\mathcal D^{\,j}g_\alpha/j!)(y_*)
       \equiv(-1)^j {l-1\choose j}D_\alpha((l-k)/3)\pmod p.          \tag{4}
$$
In fact the first coefficient before evaluation involves $s^{l}$ and earlier powers cannot change it in the $t$ coordinate. A correction first raises degree by $L$. The tail bound just proved shows that all later degrees in this projection are higher by an integral valuation. Taking $l=k$ and $\alpha=\eta$ proves the asserted reference valuation because $D_\eta(0)$ is a fixed nonzero unit away from finitely many primes. If the central order of $\mathcal R$ is $d$, the original integral power series has a factor $T^d$ and $v_p(\rho(\gamma)^{-k}-1)=1+v_p(k)$ for a topological generator $\gamma$. This gives the final divisibility in the introduction.

## The first carry after the angular label wraps

Let $r\equiv1\bmod3$, $1\le r<p$, $0\le j<p$, and assume $l=r+j-L$ lies strictly between zero and $j$ and $r+j<2p-1$. The last strict bound keeps all shifted factorials away from a second endpoint. Suppose $v_p(D_\alpha((r-1)/3))=0$. Then the exact valuation on the very same physical orbit is
$$
           v_p\!\left(P_l(\mathcal D^{\,j}g_\alpha/j!)(y_*)\right)
                            =\frac lL+2.                              \tag{5}
$$
Write $b=[z]B$. Integrating $dw/dt=-t^{-2}B(z)^{-1}$ gives
$$
 w=t^{-1}\left(1+\frac{b}{p}z+
        \sum_{n\ge2}\frac{-[z^n]B(z)^{-1}}{nL-1}z^n\right),
 \qquad b\,t_*^L/p\equiv-1\bmod p.                                   \tag{6}
$$
The integration constant is zero by the tame character. To see the endpoint congruence, the coefficients of $B^{-1}$ satisfy the same floor bound as $B$. For $2\le n<p-1$ the denominators $nL-1$ are units, and the terms at $z_*$ have valuation at least two. For $n\ge p-1$ their valuations are at least $n-\lfloor n/(p-1)\rfloor-\log_p(nL-1)>1$ at large $p$. Since $w(y_*)=0$ the congruence follows. This use of the true zero matters in the carry.

Put $D_0=D_\alpha((r-1)/3)$ and $C(s')=\binom{s'+j-1}{j}$. In $t$ the input $P_r g_\alpha$ is $t^r(D_0+d z+O(z^2))$, with $d$ integral. From $s=t(1-(b/p)z+O(z^2))$ and $\mathcal D=-s^2\partial_s$ the coefficient in degree $r+j+L$ after applying $(-1)^j\mathcal D^j/j!$ is
$$
 d C(r+L)+\frac bp D_0\{r C(r+L)-(r+j)C(r)\}.
$$
Both $C(r)$ and $C(r+L)$ have valuation one. Across the $j$ factors in the two numerators the sole multiples of $p$ are $p$ and $2p$ respectively. Stripping these gives
$C(r+L)/C(r)\equiv2(r+j)/r\bmod p$ by the telescope from the shift $L\equiv1\bmod p$. Thus the initial two coefficients and (6) give the next digit
$$
 \frac{(-1)^j}{t_*^{r+j}}P_l(\mathcal D^{\,j}g_\alpha/j!)(y_*)
       \equiv -l\,C(r)D_0\bmod p^2.                                  \tag{7}
$$
Here $1-(r+j)\equiv-l\bmod p$. The $d$ term gains the further factor $z_*$, and the remaining tail has valuation at least two by the uniform estimate above. Since the initial valuation in (7) is one, (5) follows. This calculation only needs the first two coefficients in the integral $t$ coordinate even though the corresponding horizontal change of coordinates involves $1/p$.

For instance at $k=p$, take a fixed positive $l\equiv5\bmod6$ and $r=l+2$. Once $p$ is sufficiently large all range conditions hold. The degree $(r-1)/3=(l+1)/3$ reads the fixed central weight $l+1$, a multiple of six. For all sufficiently large fixed $l$ the classical value is nonzero for both old original rows by Greenberg as in the [fixed table comparison](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md). It is then a unit away from finitely many $p$. Thus the corresponding angle of that high derivative has valuation exactly $l/L+2$. If $(l,L)=1$ the angle lies in the Galois orbit of the marked one at $k=p$: choose $a\equiv lp^{-1}\bmod L$, so $a\equiv1\bmod3$. The rationally transported CM derivative values transform (up to common scaling and the old character) by permuting lines, as for the previous weight-one comparison, since the two de Rham eigenvectors are carried by the same quotient isogeny. This gives exact marked nonvanishing in that case. The congruence (7) itself concerns the specified physical place at label $l$. Transferring an exact zero round this Galois orbit does not transfer an integral valuation bound to label $p$. A bound below $4(1+v_p(k))$ in (1) at a marked $k$ would exclude central order four or greater for that original Fermat curve.

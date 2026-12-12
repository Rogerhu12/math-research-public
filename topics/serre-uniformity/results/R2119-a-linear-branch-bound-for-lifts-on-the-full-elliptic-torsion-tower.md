# A lower bound for the number of branch values of any further cover

Use the balanced odd scalar graphs and the notation of [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md). Write $X_{ij}$ for the compatible sixteenth roots of [the equivariant root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), so $X_{ij}^{16}=R_i/R_j$ and $X_{ij}X_{jk}=X_{ik}$. These are functions in the marked elliptic source. Let $(a_1,a_2,a_3)$ be a fixed nonzero integer vector of sum zero and put
$$
              Y_p=\prod_{i\ne j}X_{ij}^{a_i},\qquad
              g=\gcd_i|a_i|,
$$
where $j$ is held fixed in the product and the result is independent of $j$. Thus $Y_p^{16}=\prod_i R_i^{a_i}$.

**Theorem (proved).** For all sufficiently large $p$, suppose a connected finite complex cover $\pi:C\to\mathbf P^1$ from a smooth projective curve admits a lift of $Y_p$ on some further full elliptic torsion level. Then either $\pi$ is isomorphic over its target to $z\mapsto z^d$ with $d\mid g$, or it has $\gg_a p$ distinct branch values. The same conclusion for $\prod_iR_i^{a_i}$ has $d\mid16g$. The implied constant is independent of the profile, the extra level, the degree of the cover and its choice, which may all vary with $p$. All listed power covers do lift. For a primitive vector, every connected cover of the root coordinate with sufficiently few branch values remains connected after pullback to the full elliptic torsion tower.

In particular the result applies to each pair quotient and each $R_i^2/(R_j R_k)$. The assertions concern modular functions on the complex source and allow no conclusion about a single arithmetic specialization.

## 1. A criterion using local inverse branches

Suppose a meromorphic function $X$ on a domain has a holomorphic right inverse on a connected open subset of the sphere containing every branch value of a finite connected cover $\rho$. If $X$ admits a holomorphic lift through $\rho$ on that domain, then $\deg\rho=1$. Indeed the right inverse gives a section over the open set. Inside it choose an embedded finite tree joining all branch values and take a small disk neighborhood. Loops in this disk avoiding the branch values generate the full monodromy, since the complementary disk adds no new generator. The section provides a fixed sheet, and transitivity proves the claim. An unbranched cover is already trivial.

We will construct such a right inverse for any prescribed set of at most $cr^2$ points, where $c>0$ is sufficiently small. The coordinate $X$ will be a local $a_2$-th root of $Y_p$ when $a_2\ne0$. We can permute which label plays the role of 2.

## 2. An exact Poisson strip

Use [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md) §§1–2 including (1). In particular fix the labels $1,2,3$ in the order $[0,0],[0,e_0],[e_0,0]$. Take the trace-zero matrix of the prescribed rotation in the elliptic Tate frame to have zero diagonal and $(2f\gamma)^{-1}=mr\bmod p$. These frames and any specified label order are simultaneous on one marked component, as in [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md). We use
$$
  N=f,\quad \epsilon r\le m\le 2\epsilon r,\quad mr\in\mathbf Z,
  \qquad \rho_0=m/\Lambda_p,\quad A=4f^2\rho_0^2/r,
  \qquad \Lambda_p=fp/r^2\in[625f,2500f].
$$
Here $\epsilon>0$ is a sufficiently small absolute constant. In particular $0<mr<p$. For the integer $b_{\rm sh}$ in the original mixed entry $nb_{\rm sh}$ impose
$$
        mfb_{\rm sh}\in\mathbf Z+d_m,\qquad |d_m|\le\delta,
$$
where $\delta>0$ is a sufficiently small fixed constant after $\epsilon$. There are $\gg r^2$ such choices, since $(fb_{\rm sh},r)=1$ by the determinant relation and the profile conditions. Indeed each complete residue interval of length $r$ for $mr$ gives all fractions with denominator $r$ modulo one.

Set
$$
 \tau=it,\quad \Re t>0,\qquad
 T=t+A/t,\quad v=\rho_0/t,\quad L=r/(f^2t),\quad
 Z=2\pi v-\pi(2N+1)T .
$$
The variable $T$ here is a complex Gaussian coefficient. Set $\eta=\exp(2\pi i z_0)$ with $z_0=z_1/(2f)$, so $\eta$ is a primitive $f$-th root of unity and $\eta^N=1$.

With the shear $y=Y+k_0x$ and $h=Y-(s/r)x$ of [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md), the exact angular factor is $\exp(\pm4\pi i z(mrh/p+d_m x))$. Indeed $mry/p=mrh/p+mfb_{\rm sh}x$ and $2z$ is integral at all three marks. The sign-independent Poisson normalization of [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md) gives
$$
 \sum_{x,Y\in\mathbf Z,\ u\in\mathbf Z-\beta/2}
   \exp\left(-\pi t(\Lambda_p x^2+h^2)
             -\pi L\big[(u\mp (2 f^2\rho_0/r)h\mp 2fd_m x)^2-\beta/4\big]
                +4\pi i u z_0(Y+k_0 x)\right).                    \tag{1}
$$
The bits $\beta=0,1$ give the first and second marks respectively. This follows by substituting the angular factor in [the Poisson calculation](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md) (1), using $r^2/(fp)=1/\Lambda_p$. For the third mark, by [the individual evaluation](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md), take $\beta=0$ and multiply by $(-1)^u$ since the vertical summation is translated by one half. In particular no estimate in (1) presupposes $m$ bounded. For $x=0$ its exponent simplifies to
$$
           -\pi T Y^2-\pi L(u^2-\beta/4)+4\pi i u z_0Y\ \pm 4\pi u v Y .
$$

For $j=N,N+1$ let
$$
 t_j=\sqrt{\rho_0/j-A},\qquad
 T_j=T(t_j)=\frac{\sqrt{\rho_0/j}}{\sqrt{1-4f^2 j\rho_0/r}},
 \qquad Z_0=-\pi T_N,\quad Z_1=\pi T_{N+1}.
$$
The $t_j$ are positive, and $v(t_j)=jT_j$, so $Z(t_N)=Z_0$ and $Z(t_{N+1})=Z_1$. On the rectangle
$$
        Z_0-10<\Re Z<Z_1+10,\qquad |\Im Z|<6\pi                       \tag{2}
$$
we use the inverse
$$
  t=(-Z+\sqrt{Z^2+4ab})/(2a),\qquad
  a=\pi(2N+1),\qquad b=2\pi\rho_0-aA ,
$$
with the square root positive on the real axis. Indeed $Z=b/t-at$ and $b\asymp r>0$. On (2) we have $\Re t\asymp\sqrt r$, $|\Im t|=O(1)$ and $\Re T\asymp\sqrt r$. With $W=\pi\Re T$, we may impose
$$
 \frac{\Re L}{\Re T}\ge10^5(N+2)^2,\quad
 \frac{\Re t}{\Re T}\ge\frac12,\quad
 N-O(r^{-1/2})\le\frac{\Re v}{\Re T}\le N+1+O(r^{-1/2}),\quad
 |(\pi T)'(Z)|\le 1/4,\quad |T''(Z)|\ll r^{-1/2}.                  \tag{3}
$$
To verify these, on $[t_{N+1},t_N]$ one has $v/T=\rho_0/(t^2+A)$ and $L/T=r/(f^2(t^2+A))$, while $A/t^2=O(\epsilon)$ with bounded $f,N,\Lambda_p$. Choose $\epsilon$ sufficiently small. The derivative of $\pi T$ with respect to $Z$ on this real interval is
$$
   -\frac{1-A/t^2}{2\rho_0/t^2+(2N+1)(1-A/t^2)} .
$$
It has magnitude at most $1/(2N+1)$. The inverse formula shows uniformly bounded first derivatives and second derivatives $O(r^{-1/2})$ of $t,T,v,L$ on the enlarged rectangle, by scaling $Z,t$ by $\sqrt r$. This gives (3) there. All implicit constants may depend on the fixed choice of $\epsilon$. The same estimates with the indicated slack hold on any fixed enlargement of the rectangle for sufficiently large $p$, with constants allowed to depend on that enlargement.

## 3. Uniform errors in the strip

In (1), the terms outside $u=0$ for $\beta=0$, and outside $u=\pm1/2$ for $\beta=1$, sum to $O(e^{-200W})$. In fact $\Re L/\Re T$ is also bounded above for fixed $\epsilon$, so choose $\delta$ such that $4f|d_m|\Re L\le\Re T$. Dropping the negative square of the shift alone, the exponent in absolute value is bounded above by
$$
 -\pi\Re t(\Lambda_p x^2+h^2)-\pi\Re L(u^2-\beta/4)
              +4\pi |u|\Re v |h|+\pi |u|\Re T |x| .
$$
Absorb the last two terms into half of the first Gaussian at cost at most $(16(N+2)^2+1)Wu^2$ by (3). The remaining $Y$-sum of a translated Gaussian and the $x$-sum are uniformly bounded. Here $u^2-\beta/4\ge(8/9)u^2$ on the indicated tails, so (3) suffices. For minimal frequencies the $x\ne0$ terms are also $O(e^{-200W})$, because the remaining $x$ Gaussian costs at least $(\Lambda_p/4)Wx^2$ and $\Lambda_p/4-4(N+2)^2-1>200$ for $N=f\in\{3,5,7,17\}$.

Thus the first and third marks have the same nonzero main term $C_0(t)=\sum_Y\exp(-\pi T Y^2)=1+O(e^{-W})$ for both signs. For the second mark the two minimal frequencies agree after negating $Y$ at $x=0$. Divide the series by
$$
                       2\exp(-\pi TN^2+2\pi vN).
$$
Its modulus is bounded below by one by (3). In the remaining terms shift $Y=N+l$. The two normalized sums are therefore
$$
       \sum_{l\in\mathbf Z}\eta^{\pm l}
                    \exp(lZ-\pi T l(l-1))+O(e^{-200W}).             \tag{4}
$$

The coordinate $X_{21}$ is the quotient of these two sums times the inverse ratio for the first mark. In addition, $X_{31}=1+O(e^{-200W})$ is nonvanishing and holomorphic throughout (2). With $a_2\ne0$ define there
$$
             X=X_{21}\exp\big((a_3/a_2)\log X_{31}\big),
             \qquad Y_p=X^{a_2},
$$
using the logarithm near one. We can write $X=P_+/P_-$ with $P_\pm$ given by (4), now with error $O_a(e^{-100W})$. Indeed the first-mark ratio differs from one by $O(e^{-200W})$ and the sums in (4) have size $O(e^W)$ since $|\Re Z|\le W+O(1)$ by (3) and the endpoint equalities. The common normalization of the roots is the one on the compatible charts in [the equivariant root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md) §1. For real $Z$ the signs in each original theta series are complex conjugate, so $X$ maps the real axis into the unit circle wherever defined.

## 4. The central annulus and two end models

Use the Möbius coordinate
$$
       V=\frac{X-1}{\eta-\eta^{-1}X}=\frac{U}{D},\quad
       U=\frac{P_+-P_-}{\eta-\eta^{-1}},\quad
       D=\frac{\eta P_- -\eta^{-1}P_+}{\eta-\eta^{-1}}.
$$
It takes real values for real $Z$. Put $z=e^Z$, $q=e^{-\pi T}$. From $l=-1,0,1,2$ in (4) we have
$$
 \begin{split}
 U&=z-q^2/z+(\eta+\eta^{-1})q^2 z^2+O_a(e^{-3W}),\\
 D&=1+(\eta+\eta^{-1})q^2/z-q^2 z^2+O_a(e^{-3W}).                 \tag{5}
 \end{split}
$$
The omitted terms are bounded by a geometric tail since $|\Re Z|\le W+O(1)$.

Take a sufficiently large fixed $C>0$. On $Z_0+C\le\Re Z\le Z_1-C$, $|\Im Z|\le5\pi$ we have
$$
              U/z=1+O_a(e^{-C}),\qquad D=1+O_a(e^{-C}).
$$
Indeed $W+\Re Z$ and $W-\Re Z$ both exceed $3C/4-O(1)$ by (3) from the respective endpoints. Hence $Z+\log((U/z)/D)$ differs from $Z$ by less than $1/10$. Rouché on circles of radius $1/4$ gives a holomorphic inverse branch for this last map throughout
$$
 Z_0+C+1<\Re Z'<Z_1-C-1,\qquad |\Im Z'|<3\pi .
$$
Uniqueness of its zero in each circle and simplicity give holomorphic dependence. Taking a logarithm of the target yields an inverse for $V$ on the annulus
$$
                    e^{Z_0+C+1}<|V|<e^{Z_1-C-1}                    \tag{6}
$$
slit along any one radial ray other than the positive one. Take the logarithm real on the positive radius, so its imaginary part is bounded by $2\pi$. The inverse is real there by uniqueness.

At the two ends put respectively
$$
  s=Z-Z_0,\quad V_0=e^{-Z_0}V,\qquad\text{or}\qquad
  s=Z_1-Z,\quad V_1=e^{Z_1}/V .
$$
Write $\sigma_0=1$, $\sigma_1=-1$. On each fixed complex box in $s$, using also the allowed enlargement of (2), (5) gives
$$
  V_j=F_j(s)+O_a(e^{-c\sqrt r}),\quad
  F_j(s)=e^s-\exp\big(-s-2\pi(T(Z_j+\sigma_j s)-T(Z_j))\big).
                                                                    \tag{7}
$$
For example at the first end $D=1+O(e^{-W})$ and the two leading terms of $e^{-Z_0}U$ are $e^s$ and $-e^{-s-2\pi(T-T_N)}$. At the second end use $U/z=1+O(e^{-W})$ and the leading terms of $D$ equal $1-q^2 z^2$. In particular these end maps are holomorphic on the boxes. All estimates hold also for derivatives on smaller boxes by Cauchy's formula. By (3),
$$
       F_j(s)=F_{\lambda_j}(s)+O(r^{-1/2}),\quad
       F_{\lambda}(s)=e^s-e^{-\lambda s},\quad
       \lambda_j=1+2\sigma_j(\pi T)'(Z_j)\in[1/2,3/2].              \tag{8}
$$

## 5. Lifting a finite tree at the two ends

We claim that in each end chart one can join any finite set of prescribed points $|V_j|\le e^{C+2}$ to the central chart by one inverse branch, provided those points avoid the critical values of $V_j$ on a sufficiently large fixed box. This box depends only on $C$. Here the points at $V=0$ or $\infty$ are covered by the corresponding end chart at zero.

For details take $R=e^{C+3}$. The central inverse at $V_j=R$ is real and gives $s$ within $1/4$ of $C+3$. Join this target to all the prescribed points by straight segments from a generic common center near zero. The resulting star is embedded, each segment avoids the finitely many critical values in the box, and each path from $R$ to the other tips has length at most $3R$. Indeed choose the center off the finitely many forbidden lines. The base $R$ itself is not a critical value in this box for large $p$, since the critical values of (8) are uniformly bounded by $4$ as seen below.

Here is a uniform choice of box justifying continuation of the inverse along the star. First take $B_1$ large depending on $R$ so that $|F_{\lambda}(s)|>3R$ on $\Re s=\pm B_1$ for all the stated $\lambda$. On the strip $|\Re s|\le B_1$, the derivative of $F_{\lambda}$ has absolute value bounded below by an absolute positive constant depending on $B_1$ outside the bands
$$
             \left|\Im s-\frac{(2l+1)\pi}{1+\lambda}\right|<1/10,
                         \qquad l\in\mathbf Z .
$$
This follows by factoring $F'_{\lambda}=e^{-\lambda s}(e^{(1+\lambda)s}+\lambda)$. Choose $B_2$ sufficiently large so that this lower bound times $B_2/4$ exceeds $3R$. On the fixed box $|\Re s|\le B_1$, $|\Im s|\le B_2$, (7)–(8) and their derivative estimates give at least half that lower bound off the bands for large $p$. A lift cannot reach the vertical sides by the value bound. To reach a horizontal side from a real starting point it would have to traverse a total vertical displacement outside the bands of at least $B_2/2$, by their spacing. The length of its projected path would exceed $3R$. Thus the lift cannot leave the box. Absence of critical values on the path now gives continuation by local inverses and compactness. This proves the claim along the star, hence in some open neighborhood by taking small disks at vertices and thin tubes along its edges.

For gluing, restrict (6) by replacing $C+1$ with $C+2$ on both sides and, if needed, perturb this latter cutoff by less than $1/4$ to avoid prescribed points exactly on the boundary. Use the same cutoff in the assignment of points to end charts. The center of each star can be chosen sufficiently close to zero that its segment from $R$ stays off the chosen slit wherever it meets the restricted annulus. All other edges lie strictly inside the assigned end disk. Therefore the already chosen central inverse supplies the initial part of the lifted segment, and agrees on the overlap. Narrow the neighborhoods so that each overlap is connected. This gives a single inverse over a connected open set containing all prescribed points, provided the end critical values were avoided. The argument allows the cutoff perturbation since every end target still has modulus less than $R$ and the path bound $3R$ is unchanged.

## 6. Avoiding critical values by the choice of frame

On each fixed box the critical points of $F_\lambda$ are simple and among
$$
       s_l(\lambda)=\frac{\log\lambda+(2l+1)\pi i}{1+\lambda}.
$$
Their critical moduli are $\lambda^{1/(1+\lambda)}+\lambda^{-\lambda/(1+\lambda)}$, bounded above by $4$ and bounded away from zero. Choose a fixed finite range of $l$ covering the box of §5 with a margin, uniformly in $\lambda$, and enlarge the box again to contain all these model points and fixed small disjoint disks about them. The uniform simplicity, separation and derivative bounds off the disks imply by Rouché that all critical points of $V_j$ in the original box are accounted for by the perturbed critical points near this list. More precisely let $s_{jl}^*$ be the unique critical point of $F_j$ near $s_l(\lambda_j)$. By (7)–(8) the corresponding critical values of $V_j$ are
$$
                     F_j(s_{jl}^*)+O_a(e^{-c\sqrt r}).
$$
Indeed the critical points of $F_j$ stay uniformly simple and applying Rouché to the derivatives gives exponential accuracy for their locations as well.

Allow $m$ to vary continuously on $[\epsilon r,2\epsilon r]$ in the smooth model $F_j$. The logarithm of the modulus of $F_j(s_{jl}^*)$ has derivative $O(1/r)$ with respect to $m$. To see this, $T(Z)=\sqrt r\,\mathcal T(Z/\sqrt r,m/r)$ and $Z_j=\sqrt r\,\mathcal Z_j(m/r)$ for smooth functions with bounded derivatives on compact parameter ranges, by the inverse formula in §2. Here $f$ and $\Lambda_p$ are fixed for the profile. Consequently
$$
      \partial_m\big(T(Z_j+\sigma_j s)-T(Z_j)\big)=O(1/r)
$$
for bounded $s$, by taking the difference before differentiating or by the mean-value estimate. The simple critical point depends smoothly on $m$ and its derivative makes no contribution to the derivative of its critical value. This proves the assertion.

In the unscaled $V$-coordinate a prescribed finite nonzero point could therefore be an end critical value only if
$$
    \log|V|=Z_j(m)+\sigma_j\log|F_j(s_{jl}^*)|+O_a(e^{-c\sqrt r}) .
$$
The function on the right before its error term is strictly monotone with derivative of magnitude $\asymp r^{-1/2}$ by the formula for $T_N,T_{N+1}$ in §2 and the preceding estimate. Thus for each $j,l$ this excludes at most one $m$ on the mesh $1/r$ for large $r$. Neither zero nor infinity needs to be excluded. The total number of exclusions per target is bounded independently of $p$. Since there were $\gg r^2$ available frames, for any $\le cr^2$ prescribed points with sufficiently small $c>0$ we can choose a frame avoiding these obstructions. Choose the radial slit to miss the finite prescribed set and the positive axis. The preceding construction gives the desired inverse criterion. All the charts used are in a common enlarged rectangle (2), on which the change of variable to the elliptic source $fp\tau/r$ is holomorphic.

## 7. Conclusion

Suppose now a lift $y$ of $Y_p$ through $\pi$ exists at some elliptic torsion level. It pulls back to the upper half-plane and thus to the strip. For the nonzero exponent $a_2$, take the normalized components of
$$
                             \pi(y)=X^{a_2}.
$$
Their finite maps to the $X$-sphere are unramified away from the inverse image of the branch set of $\pi$, since base change preserves étaleness. Use this inverse image as the prescribed set above. It has cardinality at most $|a_2|$ times the number of branch values of $\pi$. The actual lift and $X$ on the strip give a map into one of these normalized components, by nonconstancy and normality of the source. If the prescribed set is small enough, §1 forces that component to have degree one over $X$. Hence $\pi$ is an intermediate cover of $X\mapsto X^{a_2}$. By cyclic Galois theory it is a power cover of degree dividing $|a_2|$. Reorder the marks and repeat for each nonzero exponent. Since $r^2\asymp p$ this proves the quantitative claim. Replacing every $a_i$ by $16a_i$ proves the version for the original ratios. Conversely the stated powers lift by [the equivariant root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md).

Finally, for a primitive vector and a connected cover of the root coordinate, consider the Galois closure with group $G$. If the monodromy image after pullback were a proper subgroup $H<G$, the intermediate connected cover corresponding to $H$ would admit a lift. Its branch set is contained in that of the original cover. This contradicts the theorem when that set is sufficiently small. The same argument applies to the union of finite torsion levels, since any such intermediate lift is defined at a finite stage.

## 8. Exponential concentration and arithmetic cost

There is also a location statement. For a lift of $Y_p$ through any cover other than the listed powers, choose a nonzero exponent, relabeled $a_2$, such that $\pi$ is not a power cover of degree dividing $|a_2|$. For **each** of the $\gg r^2$ frames in §2, the inverse-image branch set of §7 must contain one of the end critical values of §§5–6. Otherwise §1 gives an impossible power factorization using that frame. Each such target accounts for only $O(1)$ frames. In the $V$ coordinate the corresponding moduli are $\exp(Z_0+O(1))$ or $\exp(Z_1+O(1))$. As
$$
                      X=\frac{1+\eta V}{1+\eta^{-1}V},
$$
these points are at distance $\exp(-\Theta(\sqrt r))$ from either $1$ or $\eta^2$, with upper and lower bounds. Raising to $a_2$ has bounded multiplicity and nonzero derivative there. Consequently $\gg_a p$ distinct branch values $b$ of $\pi$ satisfy
$$
                         0<|b^f-1|\le e^{-c_a p^{1/4}} .
$$
The same argument applies to the original monomial by multiplying the exponents by sixteen.

In fact all branch values are algebraic. The map of marked modular curves given by $Y_p$ on the chosen finite torsion level is algebraic over $\overline{\mathbf Q}$ by [the equivariant root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), and every branch value of $\pi$ is one of its branch values by composition and surjectivity. Here any initial rational lift between projective curves extends to a morphism. For an arbitrary embedding of the field generated by the branch values into $\mathbf C$, extend it to an automorphism of $\mathbf C$ and conjugate the entire diagram of algebraic curves and maps. The source still has an admissible graph and labeling, since the scalar at $f$ is unchanged and the nonsplit rotation at $p$ is merely transported, with its prescribed square. A possible interchange of the signs only negates all the exponents. Thus the concentration assertion holds at every archimedean place of the field of branch values.

Write $B$ for the finite branch values excluding $f$-th roots of unity and $P(z)=\prod_{b\in B}(z-b)$. Applying the product formula at all those places gives
$$
        p^{5/4}\ll_a \sum_{b\in B} h(b^f-1)
             \le f\sum_{b\in B}h(b)+|B|\log2
             \le f h(P)+f\log(1+\deg P)+(\deg P)\log2 .
$$
Here the first bound sums the archimedean contributions to the heights of $(b^f-1)^{-1}$. In the last bound $h(P)$ is the projective coefficient height. It follows by multiplicativity of the Gauss norm at finite places and the bound for the Mahler measure by $(1+\deg P)$ times the coefficient sup norm at archimedean places. In particular
$$
                          h(P)+\deg P\gg_a p^{5/4}.
$$

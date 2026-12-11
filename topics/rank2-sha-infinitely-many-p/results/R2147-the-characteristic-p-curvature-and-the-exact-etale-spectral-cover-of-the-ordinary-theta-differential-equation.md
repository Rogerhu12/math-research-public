# R2147 — The characteristic-p curvature and the exact étale spectral cover of the ordinary theta differential equation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-characteristic-p-curvature-and-the-exact-etale-spectral-cover-of-the-ordinary-theta-differential-equation.md)。以下保留全部证明正文。

# The characteristic-p curvature and the exact étale spectral cover of the ordinary theta differential equation

Let $E:y^2=x^3+1$, $d=90$, $C=s_{225}=\sigma^d R_C$, and let $D$ be the invariant derivative for $dx/(2y)$. On the good complement of the zero divisor of $C$, put
$$
     g=-d x+D(D\log R_C),\qquad W=D+g\partial_h,\qquad P=W+h .
$$
Here $h$ is the fiber coordinate on the universal vector extension in [the original logarithm from one differential equation](../notes/2026-12-11-the-original-ordinary-logarithm-from-one-algebraic-differential-equation-on-the-universal-vector-extension.md). The function $\mathcal L=\partial_h\mathcal J$ is the solution of $P\mathcal L=1$ at fiber infinity, with
$$
 \mathcal L=\sum_{n\ge0}(-1)^n B_n(Y)h^{-n-1},\qquad
 B_0=1,\ B_1=0,\ B_{n+1}=D B_n+n g B_{n-1}.
$$
In characteristic zero this solution is transcendental over the two-variable function field. At every sufficiently large good ordinary prime of the strong split ray it reduces to one rational function. Its geometrically irreducible pole cover is *exactly* the degree-$p$ étale CM isogeny, with every branch present and with its normalized theta residue.

Write $F=[\pi]$, $V=[u]$, $u=\bar\pi$, $q=\pi/u$ and $e=\eta_C/u$ at the ordinary prime. For $X$ upstairs and $Y=VX$ set
$$
     a(X)=\frac{C(\pi z_X)}{C(u z_X)},\qquad \delta=u^{-1}D_X.
$$
We use the equal-degree rigidification, so $a$ is a rational function, and the global trace identity reads $e\operatorname{Tr}_V(a)=1$. The reduction $\bar a$ is a nonzero rational function on the source: away from the two pullback zero divisors the ratio of model norms is one, for example on infinitely many distinct reductions of opposite $p$-power points. Its divisor on the special fiber is $F^*\operatorname{div}_0\bar C-V^*\operatorname{div}_0\bar C$. Equivalently specialize the two integral pullback sections in their common line, with the normalization of vertical order zero. In formulas on the geometric special fiber $k=\overline{\mathbf F}_p$ we suppress bars on operators and coefficients.

## Curvature and the rational solution

Write $D^p=A D$ for the nonzero ordinary Hasse scalar in the chosen differential. Indeed $D^p$ is an invariant derivation and its scalar is the Hasse scalar; in this convention it is nonzero precisely in the ordinary case. The horizontal differential on the surface satisfies
$$
                    D^{p-1}g=A g,\qquad W^p=A W .                      \tag{1}
$$
For the first identity the potentially nonexact term is $x$. In $k(E)$ the derivative of $D^{p-1}x-Ax$ vanishes, so this rational function is a $p$th power. Its only possible pole is at $O$, with order at most $p+1$: the invariant derivative increases a pole order by at most one. Its $p$th root would therefore have at most one simple pole, impossible for a nonconstant function on an elliptic curve. The resulting constant is zero by the order-three automorphism. In fact $x$ transforms by the nontrivial character $\zeta^{-2}$ and $D^{p-1}x$ has that same character since $p\equiv1\bmod3$. For the term $D(D\log R_C)$ the identity follows directly from $D^p=A D$ on the rational function $D\log R_C$. To prove the second assertion in (1), compare the two derivations on the base field and on $h$, using $Wh=g$.

Define the monic polynomial and its numerator
$$
        \kappa(Y,h)=h^p-Ah+D^{p-2}g(Y),\qquad
        N(Y,h)=P^{p-1}(1)-A .
$$
Here $P^j$ denotes successive application of the differential operator, including all differentiations of coefficients. The characteristic-$p$ identity is
$$
                     P^p-A P=\kappa(Y,h)                               \tag{2}
$$
as a multiplication operator. Indeed the commutator of $P^p$ with multiplication by $f$ is multiplication by $W^p f$, so $P^p-W^p$ is multiplication by $P^p(1)$. The complete derivative polynomial for $P^p(1)$ equals $h^p+W^{p-1}h$: in its partition formula the coefficient $p!/\prod_j (j!)^{m_j}m_j!$ is divisible by $p$ except for the partitions $1+\cdots+1$ and $p$. By (1), $W^{p-1}h=D^{p-2}g$, yielding (2). In particular the derivative correction has order $p-2$ on $g$, one less than in the test for $p$-closedness. One has $W\kappa=0$ and $\partial_h\kappa=-A$.

Applying $P^{p-1}-A$ to $P\mathcal L=1$ now gives
$$
                           \overline{\mathcal L}=N/\kappa.             \tag{3}
$$
This identity initially in $k(E)((h^{-1}))$ is an equality of rational functions. Equivalently homogenize the affine equation by setting $\nabla_W(y,t)=(P y-t,Wt)$ on a rank-two bundle along $W$. The curvature $\nabla_W^p-\nabla_{W^p}$ is the matrix
$$
                        \begin{pmatrix}\kappa&-N\\0&0\end{pmatrix}.
$$
It is linear in the functions. Apply the two operators to $(1,0)$ and $(0,1)$ to see both entries, using $\nabla_{W^p}=A\nabla_W$.

## Geometric identification of all poles

Over $Y=VX$ in characteristic $p$ put $\rho_X=-\delta\log a(X)$. Differentiation along this cover agrees with $D_Y$ since $V^*\omega=u\omega$, and $\delta^p=A\delta$ since $\bar u\in\mathbf F_p^\times$. Reduction of $\delta^2\log a=q^2g(FX)-g(Y)$ gives
$$
                             \delta\rho_X=g(Y).
$$
Substitution $h=\rho_X$ consequently respects $W$ and $\delta$. There $P$ acts as $\delta+\rho_X=a\,\delta\,a^{-1}$. Its curvature vanishes by conjugation, so (2) gives $\kappa(Y,\rho_X)=0$.

For $0\ne T\in\ker V(k)$ the other root $\rho_{X+T}$ is distinct as a rational function. Otherwise the logarithmic derivative of $a(X+T)/a(X)$ vanishes and this ratio is a $p$th power in $k(E_X)$. Its divisor comes only from the numerator of $a$, since $V(X+T)=VX$. Write $F^*\operatorname{div}_0\bar C=pD_0$ with $\deg D_0=d$: $F$ is purely inseparable of degree $p$. The divisor of the ratio divided by $p$ is then $t_T^*D_0-D_0$. Its elliptic divisor class is $-dT\ne O$ since $p\nmid90$. A $p$th power would make this divisor principal. This proves distinctness. The $p$ translations transitively permute the $p$ roots, so the irreducible polynomial $\kappa$ has splitting field $k(E_X)$ over $k(E_Y)$ and its normalized cover is exactly $V:E_X\to E_Y$. This describes the cover of the base function field and its smooth projective normalization; the displayed affine equation is used on the open where its coefficients are regular.

In characteristic zero, differentiate the universal-extension distribution formula in $h$ to obtain
$$
 \mathcal L(Y,h)
   =\frac e q\sum_{VX=Y} a(X)
                \mathcal L\!\left(FX,\frac{h+\delta\log a(X)}q\right).
                                                                         \tag{4}
$$
Expanding in the fiber coordinate before reducing is essential since $q$ is divisible by $p$. The $n$th contribution on the right is
$$
        e(-q)^n\operatorname{Tr}_V
              \frac{a(X)B_n(FX)}{(h+\delta\log a(X))^{n+1}} .
                                                                         \tag{5}
$$
The good generic coefficients have integral reduction, so only $n=0$ survives modulo $p$. Thus (3) has the full partial fractions
$$
            \frac{N(Y,h)}{\kappa(Y,h)}
                    = e\sum_{VX=Y}\frac{a(X)}{h-\rho_X}.              \tag{6}
$$
Every numerator $e a(X)$ is generically nonzero. The cover in (6) has no extraneous factors and the residue in the fiber differential $\overline{\mathcal L}\,dh$ at its branch $X$ is the actual normalized theta ratio $e a(X)$. In particular on the divisor of poles $N(Y,\rho_X)=-A e a(X)$, so the augmented curvature has nonzero nilpotent off-diagonal entry there. The same evaluation in the gauge $a\,\delta\,a^{-1}$ gives the projection identity
$$
                (1-A^{-1}\delta^{p-1})(a^{-1})=e .                    \tag{7}
$$
Indeed $N(Y,\rho_X)=a\delta^{p-1}(a^{-1})-A$. The operator on the left of (7) is the projection onto $\ker\delta$: $\delta^p=A\delta$, and it fixes constants of derivation. The equality specifies the actual constant value, not just membership in $\ker\delta$.

## Higher precision off the same spectral cover

Let $\Delta(Y,h)=\operatorname{Norm}_V(h+\delta\log a(X))$ in characteristic zero. It is monic of degree $p$ and reduces to $\kappa$. Take a good integral base open on which $g$ and the pullback-functions involved are regular, $a$ is invertible upstairs, and their good-model bounds hold. Restrict its integral $h$-chart to $|\Delta|_p=1$. Then every $h+\delta\log a(X)$ has norm one on the finite covering, and $B_n(FX)$ are integral by their recurrence. Formula (5) thus converges there, with its first $m$ terms giving the full continued derivative modulo $p^m$. They have common denominator $\Delta^m$ in $h$. The formula agrees with the original Laurent germ at infinity through the same expression (4), which converges for $|h|_p\ge1$ wherever all $|h+\delta\log a(X)|_p\ge1$. The fiber primitive on the good finite chart is obtained by replacing the $n=0$ terms of (5) by $e a(X)\log_p(h+\delta\log a(X))$ and using the convergent integrated $n\ge2$ correction with numerator $e(-1)^{n+1}q^n a B_n/n$. Its constant is the one enforced by the distribution formula. The derivative is single-valued as a rigid function even where the individual logarithms require local branches.

## Characteristic-zero comparison

Over any algebraically closed constant field of characteristic zero there is no rational solution of $P L=1$ in $k(E)(h)$. At any finite pole in $h$, split its irreducible factor in an algebraic extension of $k(E)$ and write a root as $\beta$. If $D\beta\ne g$, differentiation under $W$ raises the pole order by one, which $hL$ cannot cancel. Thus a finite pole entails $D\beta=g$. Taking the field trace divided by the field degree gives a rational primitive for $g\omega$ on $E$. This is impossible: $g\omega=-d x\omega+d_{\rm ext}(D\log R_C)$, where $d_{\rm ext}$ is the exterior derivative, and $x\omega$ has a double pole at $O$ and no others. A rational primitive would have just one simple pole on $E$. Consequently a rational solution would have to be a polynomial in $h$, whose highest degree increases by one in $hL$ and cannot be canceled by $WL$. No such solution exists. An algebraic solution would give a rational one by the normalized field trace, since derivations extend uniquely through separable algebraic extensions. This proves the characteristic-zero transcendence.

## The horizontal Galois group and independence in the fiber direction

The constant field of $(k(E)(h),W)$ in characteristic zero is the algebraically closed ground field $k$. A finite pole in $h$ of a $W$-constant would give $D\beta=g$ as above. For a polynomial of degree $m>0$, its leading coefficient must be in $k$; comparison one degree lower then requires a rational primitive of a nonzero constant multiple of $g$. A degree-zero constant of derivation on $E$ is in $k$. The same pole argument applies to $Wc=b$ for $b\in k^\times$. A polynomial of degree at least two again requires a primitive for a nonzero multiple of $g$. A polynomial $c=c_1h+c_0$ with constant $c_1$ would require $(b-c_1g)\omega$ to be exact on $E$. The two de Rham classes of $\omega$ and $g\omega$ are independent: after removing the exact term in $g\omega$, any combination with a nonzero $x\omega$ coefficient would force a lone simple pole for its primitive, whereas a nonzero holomorphic differential is not exact on a proper curve. This also treats $c_1=0$. In particular
$
                      Wc=b\in k^\times
                         \quad\text{has no rational solution}.         \tag{8}
$

The homogeneous horizontal equation $P y=0$ has no nonzero algebraic solution. Its norm from a finite differential extension would be a nonzero rational function $f$ with $Wf/f=-m h$ for a positive integer $m$. For rational $f$ the logarithmic derivative $Wf/f$ is bounded at generic fiber infinity: write $f=c(Y)h^j(1+O(h^{-1}))$ and use $Wh=g$. This excludes the required pole. Thus the multiplicative part of the Picard–Vessiot group is the full $\mathbf G_m$. The group of the homogenized affine equation acts by affine transformations on particular solutions, with translations in $\mathbf G_a$. If its translation kernel were zero it would be a torus and have a fixed point on that affine line, giving a rational particular solution in the base differential field. Equivalently a torus representation in characteristic zero splits the displayed extension of lines. The preceding section excludes this. As a nontrivial algebraic subgroup of $\mathbf G_a$ in characteristic zero is $\mathbf G_a$, the full horizontal group is $\mathbf G_a\rtimes\mathbf G_m$.

In contrast to the first-order *horizontal* equation, all the functions
$
                1,\ \mathcal L,\ \partial_h\mathcal L,\
                     \partial_h^2\mathcal L,\ldots
$
are linearly independent over $k(E)(h)$. Nonrationality proves the base case. Set $L_i=\partial_h^i\mathcal L$. The commutator $[\partial_h,P]=1$ gives $P L_i=-i L_{i-1}$ for $i\ge1$. If $L_n=b+\sum_{i<n}c_i L_i$ were a first relation, apply $P$ and compare the coefficient of $L_{n-1}$ using independence of all earlier terms and $1$. Only $Wc_{n-1}$ contributes on the right, since $PL_0=1$. Thus $Wc_{n-1}=-n$, contradicting (8). This rules out a finite linear differential system in the fiber variable containing the generic continued derivative. It permits the horizontal rank-two system used in (2)–(7).

The split special-fiber curvature, its true theta residues, and their integral lifts describe the derivative of the fixed fiber primitive. The continued old-point value of the primitive still contains the constant that detects the entire usual primary; the curvature calculation alone does not determine its nonvanishing for infinitely many study primes.

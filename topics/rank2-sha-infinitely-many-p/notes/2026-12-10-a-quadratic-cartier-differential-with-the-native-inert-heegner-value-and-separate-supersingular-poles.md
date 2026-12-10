# A quadratic Cartier differential with the native inert Heegner value and separate supersingular poles

Use the seven maps $f_i:W\to X$ in [the inverse-branch monodromy calculation](2026-12-10-the-seven-independent-quaternionic-periods-in-the-original-hyperelliptic-cartier-test.md). Use the representatives $T\mapsto\zeta_7^iT$; their images under the fixed projected elliptic map $F=\Phi_C-\Phi_C(x_0)$ agree. In particular
$$
   \alpha=dG=7a T^6\,dT/Y,\qquad Y^2=1+225a^6T^{42}
$$
is the same pullback of the original invariant differential in all seven terms. Write $x$ for the common marked point above $T=0$, $Z_i(T)=Z(\zeta_7^iT)$ for the developing coordinates, and $H_m=[Z^m]G$ on the original disk. We treat the sufficiently large inert primes, where the reduction of $\alpha$ has Cartier zero because the coefficient-$225$ elliptic curve is supersingular. Residue fields can be taken algebraically closed.

We construct actual quadratic differentials $\Delta_i$ on $W$ in the study characteristic with
$$
        \left(\frac{\Delta_i}{(dT)^2}(x)\right)^p
                   =-12\,\zeta_7^{\,2ip}\,\bar H_{p+2}^{\,2}.        \tag{1}
$$
A nonzero value is the [native sufficient condition](2026-12-10-one-primitive-hermite-ratio-at-the-first-weight-above-either-study-prime-and-the-complete-ordinary-horizontal-row.md) for the vanishing of the entire usual $p$-primary group. At relative density one among the inert primes, for any prescribed fixed $M$, the seven differentials can simultaneously be chosen so that each has $M$ double poles where the other six are regular. The double-pole coefficient comes from the characteristic-zero Schwarzian of the corresponding quaternionic uniformization in the actual elliptic differential. The value in (1) is independent of these choices. In particular independence away from $x$ here concerns forms which also realize the original coefficient at $x$.

## A rational lift of the reciprocal projective parameter

Choose a rational frame $e_i$ of the pulled-back Morita Hodge line, regular and nonzero at $x$. Write $h_i=\mathrm{Ha}_i/e_i^{p-1}$ for the Hasse invariant in that frame. The algebraic Kodaira–Spencer differential $\kappa_i$ of $e_i^2$ can equivalently be taken as the Wronskian of its two components in a horizontal frame with marked constant alternating pairing. The sign convention for the Wronskian is absorbed in a scalar below. At an unramified supersingular point where the frame is regular, $h_i$ has a simple zero and $\kappa_i$ is a unit differential.

We recall why the period-quotient differential there is given, to the requisite order, by $\kappa_i/h_i^2$. Choose a complementary de Rham vector $v$ with $\langle e_i,v\rangle=1$. Relative Frobenius on de Rham cohomology kills the Frobenius pullback of the Hodge line and sends $v^{(p)}$ to a horizontal vector $v_F$; the pullback connection on this Frobenius vector has zero derivative. By duality of Frobenius and Verschiebung, $\langle e_i,v_F\rangle=h_i$ in compatible polarizations. These are the rank-two Hodge and conjugate filtrations; equivalently the scalar is the linear coefficient of Verschiebung in the Hodge frame. At a supersingular point $v_F$ is nonzero and its pairing with $e_i$ vanishes simply. Thus $h_i$ is the period of the horizontal vector in the unique annihilating direction. At $x$ the true characteristic-zero period $Y_{1,i}$ vanishing there, in $Z_i=Y_{1,i}/Y_{0,i}$, reduces through degree $p-1$ to a nonzero constant times $h_i$. Indeed the regular horizontal recursion through degree $p-1$ is integral and unique for the given initial vector. The Wronskian of the two periods is a constant times $\kappa_i$. Consequently a nonzero scalar $b_i$ in the residue field, fixed by matching the coefficient of $T^{-2}dT$, gives the comparison with
$$
                          D_i=b_i\,\kappa_i/h_i^2.                   \tag{2}
$$
For the coefficients of $d(Z_i^{-1})$ through degree $p-4$ this means taking its Wronskian expression first, before division: $Y_{1,i}^{-2}$ is needed only through that degree and its denominator has a simple zero before squaring. All relevant period coefficients are in degrees less than $p$. At other unramified supersingular points the same argument to any fixed small degree works with the local vanishing period and an arbitrary independent complementary period. In particular $D_i$ has a double pole of nonzero leading coefficient and zero residue there: the derivative of a meromorphic reciprocal parameter has no residue. This last statement also follows immediately from the second-order Picard–Fuchs equation and its Wronskian.

Choose a separating function $u_i$ with a simple zero at $x$; an additional choice for its other zeros is specified below. Set $\gamma_i=\mathcal C(D_i)$, and choose a rational $K_i$ satisfying
$$
                 dK_i=D_i-
                   \left(\frac{\gamma_i}{du_i}\right)^p
                              u_i^{p-1}du_i .                        \tag{3}
$$
The two terms have the same Cartier image by the local rule $\mathcal C(u^{p-1}du)=du$. Their difference has a primitive in the function field of the curve, since the kernel of Cartier consists of exact rational differentials. This follows directly by expanding in the $p$-basis $1,u_i,\ldots,u_i^{p-1}$ over the $p$-th powers. Every choice differs by the $p$-th power of a rational function. At $x$ the double pole and zero residue of $D_i$ make $\gamma_i$ regular. The correction term in (3) has order at least $p-1$ there. Locally subtract a $p$-th power to discard any additional polar principal part and choose the constant term to match that of $1/Z_i$. Such a normalization can also be achieved by rational approximation at this one place. The resulting Laurent expansion agrees with $1/Z_i$ in degrees $-1$ through $p-5$: (2) and (3) give the derivative in this range and all the positive indices to be divided by are strictly below $p$. This comparison only uses integral coefficients of $1/Z_i$ in that range.

## The first three Cartier moments and the value at the CM point

Write
$$
        m_{i,j}=\mathcal C(K_i^j\alpha),\qquad
        \Delta_i=4m_{i,1}m_{i,3}-3m_{i,2}^{\,2}.                   \tag{4}
$$
Here products of differentials are in the square of the canonical bundle. Since $m_{i,0}=0$, replacing $K_i$ by $K_i+b^p$ leaves $m_{i,1}$ unchanged, adds $2b m_{i,1}$ to $m_{i,2}$ and adds $3b m_{i,2}+3b^2m_{i,1}$ to $m_{i,3}$. Thus (4) is unchanged as a global rational quadratic differential. These identities also hold for local $p$-th powers, so poles coming only from such a choice may be removed in local calculations.

Use the normalized primitive at $x$. All three forms in (4) are regular there since $\operatorname{ord}_x\alpha=6$ and $K_i$ has a simple pole. The first value $m_{i,1}(x)$ is zero. Indeed its coefficient to the $p$-th power is $[T^{p-1}](\alpha/dT)K_i$, which can be computed with $1/Z_i$ by the degree-six zero of $\alpha$. The latter differential $\alpha/Z_i$ is invariant under the original sixth-root rotations. A term $T^{p-1}dT$ has nontrivial character because $p\equiv-1\bmod6$. This uses the old uniformizer at $3$ as well as the cubic character.

For the second value, the residue change and integration by parts at the original CM point give
$$
     2\bar H_{p+2}=\zeta_7^{-ip}
                    [T^{p-1}](\alpha/dT)K_i^2
                  =\zeta_7^{-ip}
                     \left(\frac{m_{i,2}}{dT}(x)\right)^p .         \tag{5}
$$
Indeed $(p+2)H_{p+2}=\operatorname{Res}_0\alpha/Z_i^{p+2}$ in this parameter because $G(\zeta_7^iT)=G(T)$. Pulling out $T^{-p}$ leaves $(T/Z_i)^p$ with constant term $\zeta_7^{-ip}$; through the remaining degrees its positive terms vanish modulo $p$. For $K_i^2$ the degree bound needed from $K_i$ is at most $p-6$. Now (1) follows from (4) and (5). This computation also proves that modifications of the separating functions away from $x$ preserving the simple zero there have no effect on (1).

## The Schwarzian at the separate supersingular points

The fixed rational function
$$
                    S_i=\{Z_i,t\},\qquad dt=\alpha                 \tag{6}
$$
is defined wherever $\alpha$ and $df_i$ do not vanish or have poles. The derivative in (6) is the rational derivation dual to $\alpha$; only an analytic additive primitive $t$ is needed in characteristic zero. The Schwarzian is rational since the Schwarzian of a ratio of two solutions of the rank-two Picard–Fuchs equation is expressed in its algebraic coefficients. It is independent of a change of basis by a constant fractional linear map. It is not identically zero: otherwise $Z_i$ would locally be such a transform of $t$, and its projective monodromy would be contained in a conjugate of the translation group of the elliptic periods. The non-elementary quaternionic uniformizing monodromy rules this out.

Use [the separate supersingular fibers at the study characteristic](2026-12-10-the-independent-igusa-towers-at-the-study-characteristic-of-the-original-seven-heegner-branches.md) with arbitrarily many prescribed points per factor. In choosing the characteristic-zero auxiliary points for each finite collection of CM fields, exclude zeros and poles of $\alpha$, $S_i$, the frames and the critical points of the $f_i$, and fix a separating function $z$ with $dz$ a unit at the points selected. The same excluded divisors can be avoided in making each of the subsequent finite choices. Thus for relative density one among inert primes, the required reductions exist with $\bar S_i(y)\ne0$ on the supersingular factor. All assertions about finitely many chosen points below are over the geometric fiber. One may for example take
$$
                         u_i=h_i(z-a_i)
$$
with $a_i$ a residue-field constant. At $x$ and at all the selected zeros of $h_i$, require $z-a_i$ to be a unit; take $z$ regular there. At each selected point where $h_i$ is a unit require $du_i=(z-a_i)dh_i+h_i dz$ to be a unit. Each requirement excludes at most one value; if $dh_i=0$ at a point in the latter set, none is excluded. This gives a single choice working simultaneously. It makes (3) regular in each of the other six factors at every specified point for $i$. On those other factors a regular local primitive can be used after subtracting a local $p$-th power. Their quadratic differentials (4) are therefore regular there.

At a specified point $y$ for $i$, one may use a local parameter $t$ with $t(y)=0$ and $dt=\alpha$ in the special fiber as well. Indeed $\mathcal C(\alpha)=0$ and $\alpha(y)$ is a unit; normalize a rational primitive locally by removing a $p$-th power principal part. Its jet in degrees $<p$ agrees with the good reduction of the ordinary Taylor integral at the characteristic-zero auxiliary point. By (2), (3) and the simple zero of $u_i$,
$$
             K_i=A/t+B+Ct+O(t^2),\qquad A\ne0,\qquad
                           -6C/A=\bar S_i(y),                        \tag{7}
$$
up to addition of a local $p$-th power. To see the last equality, take the horizontal solution vanishing at $y$ with period proportional to $h_i$ and any independent local solution. Their quotient in reciprocal order has derivative proportional to $\kappa_i/h_i^2$ through the needed degree. Through the linear term it is an affine transform of the representative in (7), because the correction in (3) has order at least $p-1$. The quotient has Schwarzian $S_i$, as does its reciprocal. Expanding the reciprocal of $A/t+B+Ct+\cdots$ gives Schwarzian $-6C/A$ at zero, independently of $B$. Only the first few terms of the integral differential equation are used.

The residues of $K_i\,dt,K_i^2\,dt,K_i^3\,dt$ at $y$ are respectively $A$, $2AB$ and $3A^2 C+3AB^2$. Cartier takes their $p$-th roots as residues; these Cartier forms have at most simple poles since $p>3$. The coefficient of $(dt/t)^2$ in $\Delta_i$, raised to the $p$-th power, is therefore
$$
       4 A(3A^2 C+3AB^2)-3(2AB)^2
                    =12 A^3 C=-2A^4\bar S_i(y)\ne0.                \tag{8}
$$
This proves the double-pole assertion and shows precisely where the global nonvanishing comes from. In particular, for any fixed degree bound, taking sufficiently many such points shows independence of the seven $\Delta_i$ over rational coefficients of that bounded pole degree: at the separate double poles, away from the coefficient poles, the coefficient of the selected factor must vanish. More zeros than its pole degree make it zero. The number of required points depends on the degree bound.

There is also a canonical primitive for each chosen equation (3). Since $m_{i,1}$ has nonzero residues at the selected points, put
$$
        K_i^\natural=K_i-
                 \left(\frac{m_{i,2}}{2m_{i,1}}\right)^p .
$$
It is unchanged by the ambiguity in the primitive and satisfies $\mathcal C((K_i^\natural)^2\alpha)=0$. At the old point $x$ let $l_i=\operatorname{ord}_x m_{i,1}\ge1$. Then $\bar H_{p+2}\ne0$ precisely when $K_i^\natural$ has a pole of order $p l_i$ at $x$. This follows from (5): a nonzero second value gives the quotient a pole of order $l_i$; a zero second value gives pole order at most $l_i-1$. The original normalized $K_i$ has pole order one. This describes the original marked reading of the global forms. Their nonzero poles away from $x$ do not yet establish a nonzero value (1) at infinitely many primes.

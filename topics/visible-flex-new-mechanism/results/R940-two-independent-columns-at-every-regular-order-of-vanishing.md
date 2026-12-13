# Two independent columns at every regular order of vanishing

**Proved.** Use the setting of the [first fractional column](./R940-every-vanishing-order-of-a-regular-polar-stress-has-an-explicit-high-frequency-column.md), with $K_\delta\ne0$, $\delta=10/3$, and any $0<\mu<1$. Suppose that two regular Codazzi variations vanish through order $n-1$, $n=2d\ge0$, and that their leading homogeneous tensors of order $n$ are independent. Take the two radial stress coefficients at degrees
$$
                              n+\delta,\quad n+2\delta.
$$
At each sufficiently large positive angular frequency $2m$ their two by two matrix is nonsingular. Its entries are bounded by $C(1+m)^C\mu^m$, and its inverse by $C(1+m)^C\mu^{-m}$. These coefficients are fixed by the leading tensors, $A,K_\delta,K_{2\delta}$ and the metric normalization at zero alone. Thus lower nonzero jets of the shape in the moving phase calculation do not enter the two diagonal coefficients attached to a fixed leading order of the regular variation.

The calculation also works with a noninteger $\delta>3$ and $2\delta$ noninteger, for the same analytic radial germ in the variables $r^2,r^\delta$. Constants can depend on the exponent. We give a proof by isolating the first branch term of the second column on the side where the first column vanishes.

## Relative expansion at order $n$

Use the notation of the first-column calculation. In coordinates $z=\zeta$, $y=\bar\zeta$, viewed as independent in complex expansions, the frozen shape matrix in the real coordinates $(\Re\zeta,\Im\zeta)$ is the identity. Write $p=\delta+2$ and $q=2\delta+2$. The fractional parts at $\delta,2\delta$ of the shape are Hessians of $H,G$ respectively, of degrees $p,q$. For the regular fields complexify their leading span and use potentials $P=z^{n+2}$ and $P=y^{n+2}$. For the first choice denote the two corresponding potentials at orders $n+\delta,n+2\delta$ of the variation by $J,W$, of degrees $n+p,n+q$.

Here are the details ensuring that these coefficients are isolated even for large $n$. For the shape, through degree $2\delta$ the only possible degrees are the even integers and $\delta$ plus even integers, and $2\delta$ itself. The same list shifted by $n$ works for the variation. To justify the latter statement use the relative argument of the first-column calculation. The coefficients of its frozen first-order system differ from the principal constants by terms of order at least two. Lower-order coefficients start at order one. Thus expansion of the field through a noninteger remainder order gives the source through the remainder order plus one, with the shape expanded to the required relative precision. The Cauchy integral estimate there allows the next remainder order to be raised by any amount less than two. For the shape the identical induction is applied first, with the unfrozen coefficients expanded by the nonvanishing first diagonal entry. The initially available remainder after its constant is of order two. At each step retained terms are either regular Taylor polynomials or have one of the nonintegral degrees just listed, since products add degrees and one differentiation in a source is made up in inversion. Integer increments up to this height come only from polynomials, and half turn removes odd increments. Stop with remainder slightly above $2\delta$ or $n+2\delta$, respectively, before the next possible degree. No integer resonance with a fractional product is encountered. This argument requires only finite regularity to start, with the scaled annular derivative estimates supplied by the systems.

The connection has its first fractional term at $\delta+1$, and its second at $2\delta+1$ or higher, with even increments after the indicated terms. Hence at the four stated fractional orders the curl is ordinary, and the metric factor in the radial stress component makes no contribution. The Hessian assertion now follows by homogeneous integration. In the determinant equation the metric multiplier likewise has no term at either pure fractional order. In real coordinates of $\zeta$ the trace of a Hessian of $h$ is $4h_{zy}$ and its determinant is $4(h_{zy}^2-h_{zz}h_{yy})$. Write $D=\det A$ in the original coordinates, and
$$
 R^2=\frac{(z-\mu y)(y-\mu z)}{C^2(1-\mu^2)^2}.
$$
Here $R$ is the original Cartesian radius. Comparing the pure fractional degrees gives
$$
 \begin{split}
 H_{zy}&=K_\delta R^\delta/(4D),\\
 G_{zy}&=K_{2\delta}R^{2\delta}/(4D)+H_{zz}H_{yy}-H_{zy}^2,\\
 J_{zy}&=P'' H_{yy},\\
 W_{zy}&=P'' G_{yy}+H_{zz}J_{yy}+J_{zz}H_{yy}-2H_{zy}J_{zy}.
 \end{split}                                                           \tag{1}
$$
In particular
$$
                             J_z=P''H_y.                                \tag{2}
$$
Indeed the difference has zero $y$ derivative and is single-valued and homogeneous of degree $n+p-1$ on the real punctured plane of $\zeta$. Such a holomorphic function is zero by its noninteger degree. These formulas give unique homogeneous potentials of the required degrees for the same reason applied to both holomorphic and antiholomorphic terms. They depend only on the data in the statement.

## Continuation of the homogeneous terms

Put $u=e^{2i\theta}$ on the original unit circle. There
$$
                z=C(u+\mu)u^{-1/2},\qquad
                y=C(1+\mu u)u^{-1/2}.
$$
The angular functions of the four potentials are single-valued and holomorphic on $\mu<|u|<1/\mu$. They extend locally across each boundary circle except possibly at $-\mu$ and $-1/\mu$, respectively. One way to see this is to set $h=y^a F(z/y)$ for degree $a$ in (1). With $s=z/y$, the equation for $h_{zy}$ becomes
$$
              y^{a-2}\{(a-1)F'(s)-s F''(s)\}.
$$
It is ordinary at nonzero finite $s$, and the first two forcing powers in (1) are regular on the circle continued in $u$ since $R^2=1$ there. Start with the periodic real solutions, which are analytic by these ordinary equations. Continue successively along the annulus. Single-valuedness follows from the original period and continuation around its generating loop. The same argument with variables interchanged applies near the other boundary.

Near $u=-\mu$ use $z$ small and $y$ nonzero. Powers of $y$ have a local analytic branch, and the powers of $z$ use continuation from the annulus. The first forcing in (1) is analytic and nonzero at $z=0,y\ne0$ since $\mu>0$. Thus
$$
                      H=H^a+c z^p
$$
with $H^a$ analytic there and $c\ne0$. To see the form, integrate the analytic forcing term by term, adding the two homogeneous solutions. To see nonvanishing, the angular coefficients of $H$ are $U\mu^{|m|}/c_m(p)$ in the notation of the fractional pole calculation cited in the first-column proof, with $U\ne0$. The negative tail therefore has inner radius exactly $\mu$. Analyticity across $-\mu$ would extend the angular function across the full inner circle. Let
$$
 H^a=h z^j y^{p-j}+O(z^{j+1}),\qquad h\ne0.
$$
Then $j=0$ or $1$, since the first derivative in each variable in (1) has nonzero value at $z=0$. In particular the coefficients written below do not vanish from differentiation in $y$.

The products in (1) have convergent ordinary power series times fixed fractional powers at these two branch points. More explicitly, a source monomial $z^b y^{a-2-b}$ in $h_{zy}$ gives $z^{b+1}y^{a-1-b}/((b+1)(a-1-b))$. The analytic series give analytic particular solutions for the noninteger degrees in (1). In $G_{zy}$ the sole fractional source at $z=0$ starts at exponent $p-2$ in $z$, with integer increments. In $J$ equation (2) gives only an analytic series at this point, since $H_y=H^a_y$. Thus in $W_{zy}$ the noninteger powers are in $p+\mathbb Z$ and $q+\mathbb Z$, the latter from the homogeneous $z^q$ in $G$ and killed by the two $y$ derivatives. For the $p$-series the other exponent in the integrated term differs from an integer by $\delta$ and no denominator vanishes. At $y=0$ one can also have products of singular factors. Termwise integration of the ordinary differential equation then gives at worst finitely many convergent power series times fixed powers and finite powers of a logarithm. Indeed the equation factors into a first-order Euler equation for $F'$ and a primitive, each with at most one resonant index in each series. In particular growth at the outer circle is at most polynomial in inverse distance. This suffices there.

## The missing side is present at second order

Let $\ell=(n+2)(n+1)$, $b=p-j$ and $T=c p(p-1)$, all nonzero. At $z=0$ the analytic function $J$ has a free coefficient $J_0 y^{n+p}$ at power zero. If $J_0\ne0$, the first nonanalytic term in $W_{zy}$ is
$$
          T J_0(n+p)(n+p-1)\, z^{p-2} y^{n+p-2}.
$$
It comes from $H_{zz}J_{yy}$. All $G_{yy}$ terms with a fractional power of $z$ start at least at $p-1$, and the other two products are analytic. Thus the first noninteger power of $z$ in $W$ is $p-1$, strictly below the homogeneous exponent $n+q$.

If $J_0=0$, (2) gives
$$
       J=\frac{\ell h b}{n+1+j}\ z^{n+1+j} y^{b-1}
                +O(z^{n+2+j}).
$$
The leading nonanalytic term in $G_{zy}$ is
$T h b(b-1) z^{p-2+j} y^{b-2}$. First integrating in $z$ and then differentiating in $y$ gives the corresponding term
$$
        \frac{T h b(b-1)(b-2)}{p-1+j}\ z^{p-1+j} y^{b-3}
$$
in $G_{yy}$. The two nonanalytic sources $P''G_{yy}$ and $H_{zz}J_{yy}$ in the last equation of (1) therefore give the following term in their sum:
$$
 T\ell h b(b-1)(b-2)
      \left(\frac1{p-1+j}+\frac1{n+1+j}\right)
                   z^{p-1+n+j}y^{b-3}.                                 \tag{3}
$$
Both contributions have the same sign after the common complex factor is removed. The remaining products in that equation are analytic. The coefficient in (3) is nonzero and gives the first noninteger power $p+n+j$ in $W$, again below $n+q$ since $\delta>j$. Thus in both cases the angular function of $W$ at $u=-\mu$ has a first noninteger power
$$
                       \beta=p-1\quad\text{or}\quad p+n+j
$$
with nonzero coefficient. Indeed $z$ has a simple zero there and $y$ is a unit.

It follows that
$$
                  |W_{-m}|\asymp \mu^m m^{-1-\beta}
                         \qquad(m\longrightarrow+\infty).               \tag{4}
$$
Here the subscript denotes the angular coefficient of the potential itself. To justify this transfer, use $v=-\mu/u$, so the inner circle becomes $|v|=1$ and the sole branch point is $v=1$. Subtract sufficiently many terms from the convergent local fractional series, each as a constant times $(1-v)^\nu$ with its branch in the unit disk. The coefficient for the least exponent $\beta$ is nonzero. The remaining function on the circle is $C^k$ for any prescribed integer $k>1+\beta$ if enough terms were taken. Local analytic terms require no subtraction. Integration by parts gives Fourier coefficients $O(m^{-k})$ for the remainder. The binomial coefficients for a nonintegral exponent $\nu$ are asymptotic to a nonzero constant times $m^{-1-\nu}$, by the product recursion or the gamma quotient. This proves (4) after the change of variable. A pole at zero in the $v$ coordinate is not required to be absent, since only Laurent coefficients in an annulus are being compared. On the outer side the polynomial growth proved above and the coefficient integral on $|u|=(1-1/m)/\mu$ give $|W_m|\le C(1+m)^C\mu^m$.

For the stress multiply the two coefficients of $W$ by $n+q-4m^2$. Consequently the magnitude of the negative-side entry of the second column for $P=z^{n+2}$ is comparable to $\mu^m m^{1-\beta}$. The other leading potential $P=y^{n+2}$ reverses the signs of the indices by reflection. For $P=z^{n+2}$ the first column has positive-side magnitude comparable to $\mu^m m^{-\delta}$ and negative-side entry exactly zero for all sufficiently large $m$, by (2)–(3) of the first-column calculation. Its proof uses only nonintegrality of $\delta$ and applies to the additional exponents stated here. Thus the determinant in this complex basis has magnitude comparable to
$$
                         \mu^{2m}m^{1-\beta-\delta}.
$$
The entry bounds and the inverse bounds follow, also after any fixed nonsingular change of the two leading tensors. This proves the assertion.

## Consequence for choosing stationary observations

Suppose a finite-dimensional real subspace of regular half-turn invariant stresses on the positive disk is given, with no identically zero nontrivial combination. Filter it by the orders of vanishing at the pole. This filtration terminates by finite dimensionality and the finite order assertion. Every nonempty grade has dimension at most two by the leading harmonic polynomials. In a basis adapted to the filtration, take the two degrees of the theorem at each two-dimensional grade and only the first degree at each one-dimensional grade. At a one-dimensional grade the coefficient at the first degree is nonzero for high frequency by the first-column result for real stresses. At either selected degree for grade $n$ every strictly higher grade contributes zero. This follows from the relative expansion above and the nonintegrality of $\delta,2\delta$. Thus the stationary system is triangular and invertible at all sufficiently large frequencies. For this last rank conclusion, coefficients of a lower grade need only be taken after all its row coefficients are eliminated. Equivalently, to check that a combination whose entire radial projection vanishes is zero, use its first nonempty grade and (1)–(4) above. This formulation needs no expansions past the two indicated degrees relative to its own order. The uniform estimates for a moving system with several grades are a separate step.

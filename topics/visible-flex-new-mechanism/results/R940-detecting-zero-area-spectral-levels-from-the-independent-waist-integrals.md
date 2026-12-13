# A zero-area spectral level on actual spline cells by retaining the waist integrals

**Proved.** The original nonpolynomial waists permit an exact test for the absence of an open patch of constant principal stretch. The test survives arbitrary additive Cartesian spline refits. There is no bound on their coefficients or number of pieces in this assertion, provided the partition is finite at each step.

## Independent waist coordinates

On an open real angle interval put $z=\exp(i\theta)$, working locally with germs. For a finite set of distinct nonzero real vectors $w_p$ (extend by zeros to one common length) put
$$
 P_p(z)=\sum_{j\ge1}\frac{w_{p,j}}{4j}(z^{2j}-z^{-2j}),\quad
 L_{p,\pm}=x_p\pm i y_p,\quad
 (x_p',y_p')=C_p(-\sin\alpha_p,\cos\alpha_p)
$$
where $C_p>0$, primes here are in $\theta$, and
$\alpha_p=\theta+\sum_j w_{p,j}\sin(2j\theta)/(2j)$.
All the $L_{p,\pm}$ are algebraically independent over
$$
           K=\mathbb C(z,\theta,\exp P_p:\text{all }p).
$$
The integration constants may be chosen arbitrarily. Opposite vectors $w_p=-w_q$ are allowed.

Indeed let $\Gamma$ be the free abelian group generated additively by the Laurent polynomials $P_p$ inside the real vector space of anti-reciprocal even Laurent polynomials. It is free of finite rank by the structure theorem for finitely generated abelian groups. For any finite list of distinct elements $\gamma$ the functions $\exp\gamma$ are linearly independent over $\mathbb C(z)$. On a ray to infinity avoid the finitely many arguments making the real leading term of any difference zero. Every nonzero difference has a positive power of $z$. One exponential then dominates all the others by more than any power, contradicting any relation with nonzero rational coefficients after analytic continuation. In particular the exponentials of a group basis are algebraically independent.

Write $K_0=\mathbb C(z,\exp P_p:\text{all }p)$. In the variables given by the basis exponentials expand its rational functions as iterated formal Laurent series over $\mathbb C(z)$. This embeds the field, by expanding one variable at zero at a time over the field in the previous variables. With $D=d/dz$ the coefficient at the monomial indexed by $\gamma$ differentiates as
$$
                   R_\gamma\longmapsto DR_\gamma+(D\gamma)R_\gamma .
$$
The operation is well defined on the iterated series since no exponent shifts and products have finite coefficient sums recursively. It agrees with the derivative on the generators and hence the subfield. The constants of $K_0$ are just $\mathbb C$, also immediate from its realization by meromorphic functions.

The derivatives in $z$ of our proposed primitives, now including $\log z$, are
$$
    C_p\exp P_p,\qquad -C_p z^{-2}\exp(-P_p),\qquad 1/z .
$$
No nonzero constant linear combination is the derivative of an element of $K_0$. The zero index would require a rational primitive of a nonzero multiple of $1/z$ if the last term occurs. At a nonzero index with a nonzero right side one would need
$$
                   DR+(D\gamma)R=a+bz^{-2},\qquad R\in\mathbb C(z).
$$
This also covers opposite vectors, since at a given index there is at most one derivative of each type. No pole of $R$ in $\mathbb C^*$ is possible by its highest order in $DR$. For a nonzero Laurent polynomial $R$ with lowest and highest exponents $l,m$ and $\gamma$ of highest exponent $n\ge2$ and lowest $-n$, the left side has lowest and highest exponents $l-n-1,m+n-1$. This requires $l\ge n-1$ and $m\le 1-n$, impossible.

For clarity this proves algebraic independence of the primitives over $K_0$ as follows. Choose a polynomial relation with least leading monomial in graded lexicographic order, normalized to leading coefficient one. Differentiate formally, using the given derivatives in $K_0$ for the variables. The differentiated polynomial is another relation with smaller leading monomial unless identically zero. Thus it is identically zero, and the coefficients of the highest homogeneous part are constants. At degree one less, a coefficient coming from a nonzero partial derivative of this homogeneous part then expresses a nonzero constant linear combination of the primitive derivatives as a derivative in $K_0$, impossible. Adjoining $\theta=(\log z)/i$ locally up to a constant gives the assertion.

## A detector on a material element

Use real analytic Cartesian patches $X,H$ in $(v,\theta)$. At fixed $v$ suppose that the following representations hold on each open element.

* $X_+=X_1+iX_2=\sum b_p(v)L_{p,+}+R_+$ and $X_-=\sum b_p(v)L_{p,-}+R_-$, with real analytic real weights. The remainder coordinates and $X_3$ and all their first derivatives belong to $K$ as functions of the angle. Zero turns can be absorbed in the remainder since their primitives are rational in $z$.
* For some $p$ with $b'_p$ not identically zero on the radial interval, all entries of the comparison tensor $G$ at fixed $v$ belong to the field generated over $K$ by the other primitives. For example $G$ may be the first form of $H$ with that waist absent.
* $X_{\theta,-}$ is not identically zero on the element.

Then for **every real constant** $s$ the level
$$
          \det\big((dX)^t dX-sG\big)=0
$$
has area zero in the element. Indeed choose a radial value with $b'_p\ne0$ and $X_{\theta,-}$ not identically zero in angle. These conditions coexist by analyticity. Every angular derivative of $X$ belongs to $K$. The squared radial derivative contains the product $X_{v,+} X_{v,-}$ and the square of the vertical derivative, hence has degree at most one in $L_{p,+}$. The mixed entry contains $b'_p X_{\theta,-} L_{p,+}/2$ with all remaining terms independent of this primitive. The determinant therefore has nonzero quadratic coefficient
$$
                  - (b'_p X_{\theta,-})^2/4 .
$$
Independence rules out the identity. The tensor $G$ is taken real analytic on the element. For a real analytic function nonzero somewhere in a rectangle take a fixed angle where it is nonzero for some radius. The exceptional radii with identically zero angular slice are among the isolated zeros at that angle. All other slices have isolated zeros, so Fubini gives area zero. Cover a connected element by countably many rectangles and use analytic continuation. Finitely many smooth seams can be discarded.

## Checking the third condition without a numerical derivative bound

Suppose the horizontal part for that waist is a positive constant times
$$
 E(v)L_{p,+}+B(v)J_p(\theta)\exp(i\alpha_p),\qquad
 E(v)=1-10v^3+15v^4-6v^5,\quad
 J_p=C_p\,k(\theta)/\alpha_p'
$$
in the plus coordinate, with real $B$, $k$ a real trigonometric polynomial, and positive turning rate. Besides such terms at distinct waists allow arbitrary trigonometric polynomials and ordinary polynomials in the angle with radial coefficients, including products. In the angular derivative the coefficient of $z\exp P_p$ up to the positive constant is
$$
             iC_p E(v)+B(v)(J'_p+i C_p k).
$$
No other term can cancel this coefficient. Indeed the distinct exponentials including one are linearly independent also over $\mathbb C(z,\theta)$, by the independence of $\log z$ above. If $k$ is nonconstant, the imaginary part cannot be identically zero in angle at any $0<v<1$. If $k$ is constant, the real part or the imaginary part must still be nonzero as a function of angle, since $\alpha_p'$ is nonconstant for nonzero $w_p$ and $E(v)>0$. Thus $X_{\theta,+}$ is not identically zero, and neither is its complex conjugate on the real interval. This works equally after collecting repeated waists with identical $J_p,C_p$ and nonnegative weights, keeping at least one positive.

In particular, with $b_p$ proportional to $E$ and nonzero, $E'=-30v^2(1-v)^2$ never vanishes inside. No special treatment of the short radial spans of the clamped quintic is needed. The argument rules out constant spectral levels in two dimensions even in the presence of straight segments or of contacts on entire material seams. It gives no quantitative upper bound on the measure of an almost-active region.

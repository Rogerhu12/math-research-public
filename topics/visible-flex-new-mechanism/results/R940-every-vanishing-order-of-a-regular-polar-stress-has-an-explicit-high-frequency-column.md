# Every vanishing order of a regular polar stress has an explicit high-frequency column

**Proved.** Use the positive pole and symmetry assumptions of the [fractional calculation](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md) with arbitrary unequal $\lambda_1>\lambda_2>0$, $\delta=10/3$ and $K_\delta\ne0$. Let $L$ be a real half-turn invariant Codazzi field perpendicular to $\operatorname{cof}_g B$, regular on the disk and not identically zero there. We prove the following.

* It has a finite even order $n=2d\ge0$ at the center. Its leading Cartesian term is the Hessian of $P=b\zeta^{n+2}+\bar b\bar\zeta^{n+2}$ with $b\ne0$ in the coordinates below.
* In the radial stress pairing the first possible noninteger degree is $n+\delta$. At this degree the coefficient at angular frequency $2m$ has absolute value comparable to $\mu^m m^{-\delta}$ for all large positive $m$. **The power of $m$ is independent of the order of vanishing.** The part from $\bar b$ vanishes exactly for $m>d-1$ (for $d=0$, use $m>0$).
* For a meridian-even field the leading degree $n$ already has nonzero radial mean. For $d\ge1$ the degree $n+\delta$ also has nonzero mean. The finite order and first of the two mean conclusions hold for an ordinary smooth positive pole with unequal principal values as well.

We give the exact coefficient by a finite sum with one-sided geometric expansions. Then we apply it to the four stationary tests of a large sphere. The stationary statement does not assume a uniform bound on the possible vanishing order.

## Order and first fractional term

Use $w=x_1+i x_2$, $C=(\sqrt{\lambda_1}+\sqrt{\lambda_2})/2$,
$\mu=(\sqrt{\lambda_1}-\sqrt{\lambda_2})/(2C)$,
$\zeta=C(w+\mu\bar w)$ and $A=B(0)=\mathrm{diag}(\lambda_1,\lambda_2)$.
For the finite order assertion write $u=(L_{11},L_{12})^t$. Eliminate the other entry using
$$
                  L_{22}=(-B_{22}L_{11}+2B_{12}L_{12})/B_{11}.
$$
Clearing the metric determinant gives this exact relation. The two Codazzi equations take the form
$$
 \partial_2 u = M\partial_1 u+N u,\qquad
 M=\begin{pmatrix}0&1\\-B_{22}/B_{11}&2B_{12}/B_{11}\end{pmatrix}.
$$
Here $N$ uses the first derivatives of $B$ and the connection. The eigenvalue $\alpha=(B_{12}+i\sqrt{\det B})/B_{11}$ has positive imaginary part. For a local smooth-in-$B$ left eigenvector $p$ the map $u\mapsto v=pu$ is a real isomorphism onto the complex numbers. It transforms the system into
$$
        (\partial_2-\alpha\partial_1)v=b_1 v+b_2\bar v.
$$
A local complex coordinate $z$ killed by the principal operator can be chosen with leading linear term proportional to $\zeta$. Indeed on shrinking and rescaling a disk the operator is a small $C^{1,\nu}$ coefficient perturbation of its constant value. That value, a nonzero multiple of a Cauchy–Riemann operator after a linear change, has a bounded right inverse from $C^{1,\nu}$ to $C^{2,\nu}$ by the constant Dirichlet inverse of its product with the conjugate operator. Correct the linear coordinate by contraction using this inverse on the difference of the operators. It is still a coordinate by $C^1$ smallness. Subtract its value at the center. The eigenvalue is even, so taking the odd part preserves the equation and gives the asserted linear term.

In this chart $v_{\bar z}=a v$ with $a$ bounded measurable, by division where $v\ne0$ and zero otherwise. On a smaller disk solve $h_{\bar z}=a$ by convolution of the cutoff right side with $1/(\pi z)$. The solution is Hölder of every order below one by splitting the difference integral at twice the distance between its arguments. It is locally $H^1$, since the other derivative has a Fourier multiplier of modulus one on $L^2$ by the two complex derivative symbols. Thus $e^{-h}v$ is distributionally holomorphic and hence holomorphic, as also follows by local mollification. This proves local uniqueness across a zero open set on the positive disk and gives a leading nonzero homogeneous polynomial in the original variables for any nonzero solution. By parity its degree $n$ is even. The error is $O(r^{n+\nu})$ for a small $\nu>0$, with the corresponding scaled interior derivative bounds on annuli. For the latter assertion subtract the leading solution of the frozen system and apply the interior first-order Hölder estimate after rescaling. The difference in principal coefficients is $O(r^2)$ and the scaled lower term is $O(r^2)$.

The leading polynomial tensor has zero ordinary curl and satisfies the constant cofactor constraint. Thus it is $D^2P$ as stated, by homogeneous integration and harmonicity in $\zeta$. The smooth-pole assertion about its mean follows already here. In the radial pairing of $\operatorname{cof}_g L$ with $dr^2$, using $r\,dr\,d\theta$, the leading term is the angular unit component of this Hessian. Its mean coefficient is
$$
             (n+2)\,2\Re b\, C^{n+2}
                    {n+2\choose d+1}\mu^{d+1}.
$$
The even symmetry makes $b$ real.

For clarity about higher vanishing orders, the expansion needed for $B$ itself is always just its constant, quadratic and degree-$\delta$ terms. The last of them is $D^2H$ with
$$
       \mathcal L H=K_\delta r^\delta,\qquad
                \mathcal L=(\operatorname{cof} A):D^2.
$$
Apply the frozen first-order estimate of the fractional calculation to $u$ relative to its initial order $n$. The principal coefficient increment begins in degree two and the lower matrix begins in degree one. From the order $n+\nu$ error obtain the polynomial correction at $n+2$ with error of order $n+2+\nu'$ for $0<\nu'<\nu$. In detail the degree $n+1$ source is polynomial, the remaining sources have order at least $n+1+\nu$, and the homogeneous Taylor additions have even degree. Substituting once more leaves the first fractional source at $n+\delta-1$, with remaining order at least $n+3$ if the expansion of $B$ is taken through its quartic term. Here a degree-$\delta$ increment in the matrix or degree-$(\delta-1)$ increment in its derivative acts on the leading term only. The frozen inversion with any noninteger target strictly between $n+\delta$ and $n+4$ gives the desired expansion. The Cauchy kernel subtraction proof in the fractional calculation applies at every fixed target order by taking the Taylor polynomial through its integer part; parity excludes a cubic increment. Reconstructing $L_{22}$ preserves these degrees.

At degree $n+\delta$ the original curl is still ordinary because the first fractional connection term has degree $\delta+1$. The metric density factor in the radial projection has its first fractional term only at $\delta+2$. As in the [quadratic-jet proof](./R940-a-fifth-polar-observation-from-a-quadratic-regular-jet.md), the required part of $L$ is $D^2J$ with
$$
    \mathcal L J=-(\operatorname{cof}D^2P):D^2H.                          \tag{1}
$$
There is no homogeneous ambiguity at this noninteger potential degree.

## Laurent formula for all orders

Introduce two symbols $\xi,\eta$ and the following coefficient transform on homogeneous angular terms:
$$
  w^k\bar w^l\ \longmapsto\
       \Gamma(k+1)\Gamma(l+1)\xi^{-k-1}\eta^{-l-1}.
$$
The powers on the left mean $r^{k+l}e^{i(k-l)\theta}$. Only nonintegral $k,l$ from the fractional term and its integer shifts occur. This is an algebraic rule on Fourier coefficients. At even angular indices $2m$ and fixed degree $D$ its multiplier is
$$
        G_m(D)=\Gamma(1+D/2+m)\Gamma(1+D/2-m).
$$
The product formula in the fractional calculation gives $|G_m(D)|\asymp (1+|m|)^{D+1}$ at each of the potential degrees used here. The two sides therefore have the same rapid-decay class of angular coefficients. Intermediate shifts by one variable or derivative cost only fixed powers by the gamma recursion.

Under this rule $\partial_w,\partial_{\bar w}$ become multiplication by $\xi,\eta$, and $w,\bar w$ become $-\partial_\xi,-\partial_\eta$. This follows on each term by the recursion, hence on the smooth series. Put $Q=\xi-\mu\eta$, $Q_*=\eta-\mu\xi$ and $a=1+\delta/2$. The symbol of $\mathcal L$ is $4C^2 QQ_*$. The transform of $H$ is
$$
                 \widehat H=\frac{K_\delta\Gamma(a)^2}{4C^2}
                             \frac{(\xi\eta)^{-a}}{QQ_*}.
$$
Division is legitimate since both linear symbols are nonzero on the dual circle $\xi=e^{-i\theta},\eta=e^{i\theta}$. First use $P=\zeta^{n+2}$. Its rank-one Hessian gives the right side of (1) as
$$
        4C^2(n+2)(n+1)\zeta^n
                       (\partial_{\bar w}-\mu\partial_w)^2 H .
$$
After the two derivatives, $Q_*$ is in the numerator of $Q_*^2\widehat H$. Crucially, $D_*=\partial_\xi+\mu\partial_\eta$ kills $Q_*$. Consequently
$$
 \widehat J=
     K_* Q^{-1} D_*^n\left(\frac{(\xi\eta)^{-a}}{Q}\right),\qquad
 K_*=\frac{(n+2)(n+1)C^n K_\delta\Gamma(a)^2}{4C^2}.
$$
Here $n$ is even. Restrict to the dual circle and set $u=\eta/\xi$. Writing $(a)_i=a(a+1)\cdots(a+i-1)$ with $(a)_0=1$, we obtain exactly
$$
 \frac{\widehat J}{K_*}=
 \sum_{i+j+k=n}
    \frac{n!}{i!j!}(a)_i(a)_j\mu^j(1-\mu^2)^k
           \frac{u^{d+1-j}}{(1-\mu u)^{k+2}}.                            \tag{2}
$$
Indeed the factors acted on are $\xi^{-a},\eta^{-a},Q^{-1}$ in that order, and $D_* Q=1-\mu^2$. The monomial after setting $\xi\eta=1$ contributes exactly $u^{d+1-j}$. The sole sign $(-1)^n$ equals one. This derivation uses convergent geometric series on the circle.

Let $V_m$ be the coefficient of $u^m$ in (2). It vanishes for $m<1-d$, and is strictly positive at every other integer by the $j=n$ term. In particular $V_0>0$ if $d\ge1$. For $m\to+\infty$, the term $k=n$ alone gives the leading order
$$
      V_m=\mu^{m-d-1}
       \left[\frac{(1-\mu^2)^n}{n+1}m^{n+1}+O((1+m)^n)\right].
$$
For example the coefficient of $u^q$ in the last denominator expanded as a reciprocal is $\binom{q+k+1}{k+1}\mu^q$ for $q\ge0$. The other choice of homogeneous polynomial, $\bar\zeta^{n+2}$, reverses all indices. Thus with $D=n+\delta+2$ the exact desired radial coefficient for real $L$ is
$$
            (D-4m^2)\,\frac{K_*}{G_m(D)}
                        (b V_m+\bar b V_{-m}).                           \tag{3}
$$
The factor $D-4m^2$ comes from the angular unit entry of the Cartesian Hessian. This proves the nonvanishing and the asymptotic. For independent complex coefficients of the two polynomials the bound from above holds on both signs with a constant times the sum of their absolute values.

## Application to the stationary tests on one large sphere

In the setting of the [single-interval pole tests](./R940-one-scalar-test-at-the-pole-after-the-finite-closed-sphere-inverse.md) keep the bordered kernel test, the pole-column rank and the fractional germ. Suppose the regular even observation vanishes at the center but is not identically zero on the positive polar disk. At the **fixed** real reference the four observations on compact punctured meridian-entry profiles have rank four at every frequency $2m>0$, and the two allowed means have rank two.

Indeed for fixed $m>0$ restrict a complex linear combination to that angular projection. If it vanishes for every smooth compact radial test, the projected distribution is zero on the punctured disk. The orders $-4,\delta-4$ remove both singular coefficients by the [singular pair theorem](./R940-the-singular-polar-pair-separates-at-every-mode-including-a-radial-mean-test.md). For the regular odd row the angular derivative of the background gives a nonzero mixed central tensor. At degree $\delta$ formula (3) with $d=0$ gives a nonzero coefficient since $V_m>0$ and $V_{-m}=0$. The even row of positive order has no term at $\delta$. Hence the odd coefficient vanishes. Finally the even row has real $b\ne0$ in (3) and $V_m+V_{-m}>0$ for every $m>0$. Its coefficient also vanishes. These extractions are successive in the asymptotic expansion of the zero function, so lower polynomial terms need no separate nonvanishing test. The same argument at zero uses the even singular mean of the singular pair theorem and the degree-$n$ mean above. For a fixed frequency real mirror-compatible controls suffice by reflection and reality after taking the odd rows in imaginary coordinates.

For the original smooth case the regular even radial test for the preliminary change to a fractional germ also follows for **any** finite order by the leading mean above. The nontriviality of that regular stress passes through a small preliminary change by testing on any one fixed annulus with nonzero response and continuous projection off the polar columns. Order need not be preserved under that change.

The stationary rank result uses no uniformity of the punctured supports in $m$. In particular the first fractional formula does not estimate the leakage of lower jets of a varying stress into the higher-order equation. The [extra exterior observation](./R940-an-exterior-displacement-integral-replaces-a-missing-central-stress-on-the-large-sphere.md) provides a moving result at order two.

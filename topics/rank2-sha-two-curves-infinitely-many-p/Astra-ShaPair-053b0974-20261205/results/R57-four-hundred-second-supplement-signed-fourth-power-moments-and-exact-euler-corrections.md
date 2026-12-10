# R57.402. Signed fourth-power moments on every ordinary branch and the original augmentation order

Use the four **signed integers** $Y_a(j)$ of R399, R401, with $a=1,3,137,219$. For every sufficiently large $p\equiv1\bmod4$, there is one unit $\lambda_p$ and there are integral measures $\mu_{a,p}$ on $\mathbf Z_p$, supported on the set of fourth powers (including zero), such that
$$
       \int y^j\,d\mu_{a,p}(y)=\lambda_p^j\,Y_a(j)/a
                                     \qquad(j=0,1,\ldots).              \tag{1}
$$
The coefficients may be taken in the completed unramified integers. The normalization is independent of the row. The fourth powers and the single signs are both essential.

Put $h=(p-1)/4$. For $0\le r<h$ let
$$
 P_{a,r}(W)=\int_{\mathbf Z_p^\times} y^r(y^h)^W\,d\mu_{a,p}(y)
            =\mathcal P_{a,r}((1+p)^W-1),\qquad
                       \mathcal P_{a,r}\in O[[T]].
$$
Then at $j=r+hn$
$$
  \lambda_p^j Y_a(j)/a=P_{a,r}(n)+O(p^{4j}),                           \tag{2}
$$
where the error is in the indicated ideal. On the central branch **both references are units** $\mathcal P_{b,0}\in O[[T]]^\times$ and
$$
       \operatorname{ord}_{T=0}\mathcal P_{d,0}=m_{d,p},                \tag{3}
$$
with $m_{d,p}$ as in R398, for both $d=137,219$. Thus under failure of G1 these two measures simultaneously annihilate the constant and the logarithm on the units, for every large split $p$. The claim includes actual divided differences of the signed samples on the *short* step $h$, not just congruences for their squares.

## 1. The integral functional

In upper half-plane notation let $\vartheta=\vartheta_3$, $g=\vartheta^2$, $f_a(\tau)=\Theta_a(-i\tau)$ in R401, with $f_1=\vartheta,\ f_3=2\eta$, $\nu_a=1$ for $a=1,137$ and $2$ otherwise. Put $D=q\,d/dq,\ q=\exp(2\pi i\tau)$. The exponents of $f_a$ are $k^2/(8a)$, with $k=2m+2\epsilon_b$; use $b=a$ for a reference. Its coefficients are integral away from fixed primes. We will evaluate the integral-weight expressions
$$
                           \vartheta(8aD)^{2j} f_a                     \tag{4}
$$
as $p$-adic modular forms on a fixed fine full tame level. There is no differentiation of the first factor.


Here are the modularity and period details. Each $f_a$ is a finite linear combination of theta series on rational cosets in a positive rational line, by periodicity of its coefficients. Use the classical theta transformation law with rational characteristics (e.g. D. Mumford, *Tata Lectures on Theta I*, 1983, Chapter I, theta transformations). On a common sufficiently deep principal congruence subgroup these have the weight $1/2$ theta multiplier up to quadratic characters killed by the level; hence after multiplication by $\vartheta$ the remaining multiplier is trivial. Explicitly, splitting the index into its finitely many progressions gives terms $\sum_n\exp(\pi i A\tau(n+\alpha)^2)$ with $A>0$ rational, $\alpha$ rational. On a deep enough level conjugating by ${\rm diag}(A,1)$ preserves the required integral theta subgroup and fixes the characteristic with trivial translation phase. The change of the zero-characteristic multiplier is the quadratic symbol of the dilation, trivial on a deeper fixed level. Equivalently the products are the theta series of cosets of even positive binary lattices, with discriminant character trivialized there. They are holomorphic at all cusps.

Write $E_2$ for Ramanujan's series. Iterating the identity $D F=(D-k E_2/12)F+k E_2 F/12$ on a modular form of weight $k$, and $D E_2=(E_2^2-E_4)/12$, writes $\vartheta D^n f_a$ as a polynomial in $E_2$ with integral-weight modular coefficients, of total weight $1+2n$. The Serre derivative in parentheses preserves modularity with weight raised by two by the transformation law, also for half-integral $k$. The coefficients are integral at the chosen cusp away from fixed primes **uniformly in $n$**: only powers of the fixed level and 2,3 and the original finite coefficient denominators can occur in this recursion. Replacing $E_2$ with $E_2^*=E_2-3/(\pi\Im\tau)$ gives exactly $\vartheta\delta^n f_a$ by the Leibniz rule and the completed Ramanujan identities as in R399.


Use N. Katz, [*p-adic interpolation of real analytic Eisenstein series*](https://web.math.princeton.edu/~nmk/old/padicinterp.pdf), Ann. of Math. **104** (1976), §§2.2, 5.2 (5.2.1–2), 5.7 (Lemma 5.7.8). The classical coefficients have their indicated algebraic meaning by the expansion principle. Substituting instead the integral weight-two $p$-adic form with expansion $E_2$ gives (4) with its literal expansion on trivialized ordinary elliptic curves. In particular **any** linear combination whose expansion is divisible by $p^M$ has value divisible by $p^M$ at our ordinary CM point, by the saturated expansion principle 5.2.1. Fix the mark from $i$ and a formal group trivialization $\iota$ over $O$. No extension of the tame level depending on $j$ is made. At this point the $p$-adic $E_2$ vanishes: it is level one of weight two, and the CM automorphism $i$ acts on the trivialization by a square root of $-1$ in $\mathbf Z_p^\times$. The archimedean completion also vanishes at $i$.

Let $g_p=g(E_1,\iota)$. For the homogeneous weight $1+2n$ term free of $E_2$, divide by $g^{1+2n}$; this weight-zero ratio at the fixed algebraic point is the same in both frames. The denominator is a unit for large $p$: at the algebraic differential $\omega=dx/(2y)$ its square is $(2\pi i/\Omega)^2 C^4=-8$ by the Tate differential convention and R389, and the change to $\iota$ is a unit. Hence
$$
 \frac{(\vartheta D^n f_a)(E_1,\iota)}{g_p^{1+2n}}
                =\frac{\delta^n f_a(i)}{C^{1+4n}}.                    \tag{5}
$$
Here equality means the chosen embedding of the algebraic ratio. This argument uses neither a choice of $p$-adic half-weight period nor an assertion of a numerical period modulo prime powers.

By R399 (the centered derivative formula), R401 (2) and $\sqrt\Phi=\pi C^4/(2\sqrt2)$, equation (5) at $n=2j$ gives
$$
 \frac{\sqrt{\nu_a}}{g_p}(\vartheta(8aD)^{2j} f_a)(E_1,\iota)
                   =\left(\frac{g_p^4}{2}\right)^j\,Y_a(j)/a .         \tag{6}
$$
The same computation at the two references uses R399. In particular $\lambda_p=g_p^4/2$ really is common.


For a polynomial $Q(y)$ over the coefficient field form the same linear combination of (6) as of the powers $y^j$. On the expansion of $f_a$ its action before multiplication by $\vartheta$ is exactly multiplication by $Q(k^4)$. Hence the functional on these polynomials has norm at most 1 for the supremum norm on fourth powers: clear scalar denominators, use the expansion principle just proved, and divide back. Polynomials are dense in continuous functions on this compact subset by extending residue-class approximations to $\mathbf Z_p$ and applying Mahler's theorem. This proves (1). On nonunits the support is in $p^4\mathbf Z_p$, proving (2); on units $y^h\in1+p\mathbf Z_p$, giving the Iwasawa series by the binomial expansion with exponent $\log(y^h)/\log(1+p)$.

## 2. The unit references

We justify the constant term at $W=0$; the error in (2) cannot be dropped there. Put $g_b=f_b^2$ and $u_b=g_b(E_1,\iota)$. Then $u_1=g_p,\ u_3=2g_p$, since $4\eta(i)^2=2C^2$. Write $Z_b$ for the evaluation of the nonunit part before multiplying by $\sqrt{\nu_b}/g_p$ in (6), at $j=0$. This evaluation is the limit of (4) combined using $1-y^{(p-1)p^k}$ as $k\to\infty$. Its expansion extracts exactly the $p$-multiple indices on the theta factor, while leaving $\vartheta$ unchanged. For $f_1$ this gives $f_1(p^2\tau)$, and for $f_3$ it gives $(12/p)f_3(p^2\tau)$, since $h_3(m)$ on $2m+1$ is the character of discriminant 12. Squaring the limiting expansion therefore gives $g(q)g_b(q^{p^2})$. Since $g_b$ has rational integral expansions this is $g(q)g_b(q)^{p^2}$ modulo $p$. Saturation gives
$$
                         Z_b^2\equiv g_p u_b^{p^2}\pmod p .             \tag{7}
$$


Write the differential of the trivialization as $c\omega$. Modulo $p$ the Hasse invariant has value 1 in the formal multiplicative frame and $a_p(E_1)$ at $\omega$, so $c^{p-1}\equiv a_p(E_1)$. For instance the latter value is the coefficient of $x^{p-1}$ in $(x^3-x)^{(p-1)/2}$, by the Cartier operator on $dx/(2y)$; the elementary point count gives the same residue. Since $g_b(E_1,\omega)^2$ is a fixed nonzero rational, we obtain $u_b^{p^2-1}\equiv a_p(E_1)^{-2}$. This is not 1 at large $p$: Hasse's bound would give $a_p=\pm1$, impossible by full rational two-torsion. Thus (7) differs modulo $p$ from the square $g_p u_b$ of the full value, proving the unit assertions.

## 3. Exact Euler correction, with its sign fixed

For $r=0$ refine the measure by the disjoint strata $v_p y=4l$, defining
$$
  B_a(W,Z)=\sum_{l\ge0}Z^l
       \int_{v_p y=4l}((y/p^{4l})^h)^W\,d\mu_{a,p}(y).
$$
Its coefficients in $Z$ are uniformly bounded by 1 and integral series in $T=(1+p)^W-1$; $B_a(W,0)=P_{a,0}(W)$. For $n>0,j=hn,s=4j$ we have
$$
                   B_a(n,p^s)=\lambda_p^j Y_a(j)/a.
$$
An atom at zero contributes nothing. Let $\alpha_a=\psi_a(\mathfrak p)$ on the common unit-root side and put
$z_a(W)=\alpha_a^{-1}\langle\alpha_a\rangle^{-2(p-1)W}$
using the principal part of the unit. Then
$$
 \frac{P_{d,0}(n)}{P_{b,0}(n)}
     =\frac{Y_d(j)/d}{Y_b(j)/b}
                   \frac{1-z_d(n)p^s}{1-z_b(n)p^s},\qquad n>0 .        \tag{8}
$$
In particular the correction has the displayed positive relative sign simultaneously at every weight.


Indeed the squared quotient of the two uncorrected moments at $n$ is $(d/b)^s R_d(j)^2$. R372 (4) and its individual Katz comparison as used in R391 (3a) and R398 give an analytic function $K(W)$ on the closed unit disk, of order $2m_{d,p}$ at zero, with
$$
 B_d(n,p^s)^2(1-z_d(n)p^s)^2
     =K(n) B_b(n,p^s)^2(1-z_b(n)p^s)^2 .
$$
Here the old analytic units are included, as is $((d/b)^{p-1})^W$; the two individual study multipliers are squares since the unitarized character has values $\alpha_a^{2s+1}/p^s$ and $p^{1+s}/\alpha_a^{2s+1}$. No claim that $p^s$ itself interpolates in $W$ is needed.

Replace $n,p^s$ by independent $W,Z$. The identity holds coefficientwise: first take positive $n$ tending to any given $W\in\mathbf Z_p$ while tending to infinity in the ordinary sense. Then $p^s\to0$, giving the constant coefficient by uniform boundedness. The identity theorem gives its vanishing as an analytic difference. Divide by $Z$ and repeat. At $Z=0$ this proves (3) since the denominator is a unit. Cross multiply the squared identity with its constant term. The two sides before squaring agree, since the ring of these power series is a domain and their constant terms are identical and not identically zero. Specialize back to obtain (8).

Thus the order in (3) concerns the ordinary, usual Kummer condition by R398. In particular the linear coefficient vanishes precisely when that primary is infinite. It equals the integral of $\log(y^h)/\log(1+p)$ on the units. This gives a simultaneous signed constraint on a fixed integer sequence at every ordinary prime. We have not shown a surviving first moment at infinitely many different primes.

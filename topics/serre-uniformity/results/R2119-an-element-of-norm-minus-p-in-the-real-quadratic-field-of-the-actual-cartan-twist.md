# An element of norm minus p in the real quadratic field of the actual Cartan twist

**Theorem (proved).** Let $p\equiv3\bmod4$ be a sufficiently large nonsplit-normalizer prime of a non-CM rational elliptic curve. Write $K$ for its **actual** Cartan quadratic field, of fundamental discriminant $-d$, and
$$
       J=A/B^p,\quad B>0,\quad (A,B)=1,\quad
       k=\frac{p^2-1}{24},\quad T=\mathbf Q(\sqrt{pd}).
$$
Then $T$ has fundamental discriminant $pd$. Write $\mathfrak p$ for the ramified prime over $p$. We construct from the marked curve an element $\rho\in T^\times$ with
$$
       N_{T/\mathbf Q}\rho=-p,\qquad
       (\rho)=\mathfrak p\prod_{q\mid B}
                   (\mathfrak q/\mathfrak q')^{k v_q(B)} .              \tag{1}
$$
Every such $q$ splits in $T$, with one of the two orientations selected by the actual point. Thus
$$
      B^k\rho=\frac{pX+Y\sqrt{pd}}2,\qquad
      \boxed{\ dY^2-pX^2=4 B^{(p^2-1)/12},\quad
                        X,Y\in\mathbf Z,\quad (XY,B)=1.\ }              \tag{2}
$$
In particular for integral $J$ the ramified prime above $p$ must be principal with a generator of **negative** norm. In every case there is a class-group condition below, also retaining all the multiplicities and denominator genus symbols. No hypothesis on class numbers, the other ramified primes, or the sign of $J$ is required.

## 1. A product on the oriented plane

The normalizer character is imaginary by complex conjugation, which is split nonscalar. Also $p$ is unramified in $K$ by [the two-torus argument, §1](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md). Thus $(-p)(-d)$ is a product of relatively prime fundamental discriminants and defines the asserted real quadratic field.

In the marked plane $\mathbf F_{p^2}$ fix a multiplicative generator $z$, let $a=N(z)$ and take $v_j=z^j$, $0\le j\le p$, representatives of all projective lines. For the half-system of nonzero vectors on a line, put $s=(p-1)/2$ and, in a fixed full-level frame, define
$$
         L(v)=\prod_{t=1}^s g_{2t\tilde v/p},\qquad
         r=\prod_{j=0}^p L(v_j)^{(-1)^j}.                              \tag{3}
$$
Here $g$ is the Siegel function and $\tilde v$ is an integral lift. The exponents on lines are $\chi(Nv)$ with $\chi=(\cdot/p)$. Keeping the two signs of the norm separate is essential when $\chi(-1)=-1$.

We give the transformation details. Use the Siegel-function formulas of A. Bajolet, Y. Bilu, B. Matschke, [*Computing integral points on $X_{\rm ns}^+(p)$*](https://arxiv.org/pdf/1212.0665), 2020 version, Propositions 4.1 and 5.4 and Theorem 5.1, as in [signed descent, §1](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md). Changing $\tilde v$ by $p$ times an integral vector gives even shifts and a total multiplier one since $\sum_{1\le t\le s}t^2=0\bmod p$. Also
$$
                           L(cv)=\chi(c)L(v).
$$
Indeed reducing the multiples $ct$ to the signed half-system uses shifts parallel to the vector, which have trivial multiplier, and negations give Gauss's lemma. In (3) the total weight is zero. The quadratic sums vanish modulo $p$ even line by line, and the even lifts give the parity conditions. Thus $r$ is a full-level modular function. The action on (3) transports the vectors with no extra multiplier: the common modular transformation factor cancels, and the determinant action on cyclotomic coefficients multiplies the second coordinate. For the latter one can also check the initial phases in the Fourier products: terms involving $t^2/p^2$ combine to a $p$-th root since $\sum t^2=0\bmod p$, and the even coordinates make the remaining phases $p$-th roots. Consequently the value has the usual marked Galois action. It is a modular unit, defined at the original point.

Multiplication by $z$ shifts the lines once, reversing the exponents. The last vector maps to $z^{p+1}=a$, producing the sign $-1$. Thus this generator sends $r$ to $-r^{-1}$. Field conjugation $v\mapsto v^p$ fixes the first vector and sends $z^j$ for $1\le j\le p$ to $a^{j-1}z^{p+1-j}$. It preserves the exponents and its sign is $(-1)^{p(p-1)/2}=-1$. These two generators have determinants $a,-1$. Therefore for a Galois element $\sigma$, writing $\chi_p$ for the quadratic character of $\mathbf Q(\sqrt{-p})$ and $\chi_K$ for the actual outer character, we have
$$
             \sigma(r)=\chi_p(\sigma)\,
                          r^{\,\chi_p(\sigma)\chi_K(\sigma)}.            \tag{4}
$$
Indeed the determinant is cyclotomic and the exponent records the quadratic class of the norm multiplier. This formula is insensitive to using inverse actions. Set $\rho=\sqrt{-p}\,r$. Now (4) gives $\rho\in T$ and its conjugate equals $\sqrt{-p}/r$, proving the norm in (1).

## 2. Exact orders

For the full-level parameter $Q^{1/p}$ at a cusp, with $Q=e^{2\pi i\tau}$, there is one line with first coordinate zero. Its order in $L$ is $ps/12=p(p-1)/24$. Each other line has order
$$
              \frac p2\sum_{t=1}^s B_2(\{2t x/p\})
                     =-\frac{p-1}{24}\qquad(x\ne0).
$$
Here $B_2(u)=u^2-u+1/6$ and the equality follows by pairing the $p-1$ nonzero residues and summing. The signed multiplicities of all lines sum to zero. Hence the order of $r$ is $k$ or $-k$ according to the exponent of the exceptional line. The leading coefficients are units away from $p$, by the product expansions.

Away from $p$ there is no vertical contribution. For instance one can take the $12p$-th powers, use the integral full-level Siegel units away from $p$, then divide the valuations back. At noncuspidal reduction the value is a unit. At a pole $q$ the Tate parameter has valuation $-v_q(J)=p v_q(B)$ for the valuation normalized by $v_q(q)=1$, giving
$$
                         v_q(\rho)=\pm k v_q(B)
$$
at any chosen embedding. The nonzero orders and norm $-p$ imply that $q$ splits in $T$, with opposite valuations. At $p$ the norm already forces order one at the unique ramified prime. This proves (1).

In particular $B^k\rho$ is integral, with ideal $\mathfrak p\prod_{q\mid B}\mathfrak q^{2k v_q(B)}$. Its trace is divisible by $p$ since both conjugates belong to $\mathfrak p$. The integral basis of discriminant $pd$ gives the expression in (2), and its norm yields that equation. At an odd $q\mid B$, divisibility of either $X$ or $Y$ by $q$ would force both to vanish modulo $q$ since $q\nmid pd$. This contradicts the ideal, supported at just one prime there. All poles are odd, giving the claimed primitivity.

## 3. The narrow class and a denominator constraint

Let $\mathcal C=\operatorname{Cl}^+(T)$ in additive notation and let $\eta$ be the narrow class of $(\sqrt{pd})$. It has order two: a unit of norm $-1$ would reduce to a square root of $-1$ at $\mathfrak p$, impossible. Every principal ideal of a mixed-sign generator has class $\eta$. Consequently (1) gives
$$
                  \eta-[\mathfrak p]=
                           2k\sum_{q\mid B}v_q(B)[\mathfrak q] .         \tag{5}
$$
Both terms on the left have order dividing two, since $(p)=\mathfrak p^2$. For $B=1$ this is the exact signed principality assertion. Otherwise let $g=\gcd_{q\mid B}v_q(B)$, $e=v_2(2kg)=v_2(p+1)-1+v_2(g)$ and $B_0=B^{1/g}$. If the left side is nonzero, the two-primary part of $\mathcal C$ must contain an element of order at least $2^{e+1}$. In particular if $p\equiv7\bmod8$ or $B$ is a square, the left side lies in $4\mathcal C$ and its nonvanishing requires an element of order at least eight.

There is a further constraint even when the left side vanishes. For any character $\Psi$ of $\mathcal C$ with $\Psi^{2^e}$ a quadratic genus character associated to a fundamental discriminant factor $d_1$ of $pd$ (with complementary fundamental discriminant), one has
$$
                  \Psi(\eta-[\mathfrak p])=(d_1/B_0).                  \tag{6}
$$
Indeed the quadratic character on each $\mathfrak q$ equals the Kronecker symbol $(d_1/q)$ since $q$ is split and prime to $pd$. In (5) the odd factor of $2kg$ does not change any quadratic value. Thus (6) retains information independent of the choice between the two orientations at each pole.

These are necessary conditions in the field determined by the given representation. Signed principality alone need not fail as $p$ varies. The particular generator in (3) and its compatibility with $J$ remain essential.

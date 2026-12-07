# The diagonal Gaussian coordinates on the negative-square $c_4$ locus

Let $E/\mathbf Q$ be non-CM with $c_4(E)\in-\mathbf Q^{\times2}$, and write
$$
 J=j(E)=\frac{1728U^2}{U^2+V^2},\qquad \gcd(U,V)=1,\qquad U,V\ne0.
$$
This follows from $J/(J-1728)=c_4^3/c_6^2$. Signs of $U,V$ only interchange the two diagonal conditions below. Let $P>1$ be any product of actual exceptional nonsplit-normalizer depths $p^{b_p}$ at distinct primes $p>37$ of this same curve. For **each** $e>1$ dividing $P$, each of
$$
                         U,\quad V,\quad U+V,\quad U-V
$$
has a prime divisor $r$ for which
$$
                        4e\mid r-\left(\frac{-4}{r}\right).
$$
All $4(\tau(P)-1)$ witnesses so obtained are different. In particular one prime on each diagonal pays for the full product at once. The integral $J=864$ is already excluded in R2100 for every exceptional $p>37$.

## A second parameter for the original denominator

Put $a=v_2(U^2+V^2)\in\{0,1\}$. Since $3\nmid U^2+V^2$ and the two parameters are coprime, the reduced denominator is $n=(U^2+V^2)/2^a$. The original Tate criterion gives $n=B^P$. We may assume $n>1$ by the integral case above, so $U\ne\pm V$.

Apply the general primitive-divisor theorem of R2100, §1, to this very $n$, first with $t=2(U^2-V^2)/2^a$, then with
$$
                             t'=\frac{4UV}{2^a}.
$$
Both parameters are integers, strictly between $-2n$ and $2n$, and coprime to $n$. Indeed $n$ is odd, coprime to $UV$, and an odd prime dividing both the sum and difference of the squares would divide both parameters $U,V$. The two quadratic discriminants satisfy
$$
 t^2-4n^2=-\left(\frac{4UV}{2^a}\right)^2,\qquad
 (t')^2-4n^2=-\left(\frac{2(U^2-V^2)}{2^a}\right)^2 .
$$
In each instance the field is $\mathbf Q(i)$ with class number one. Thus R2100 gives the two distinct primitive-divisor sequences for every $e\mid P$, $e>1$. The first choice is exactly the pair of axes already treated in R2100, §2. For the second choice we have
$$
                           2n\pm t'=2^{1-a}(U\pm V)^2.
$$
The primitive primes are odd, so they must divide the indicated individual diagonals. Within each application the primes at different indices and different signs are distinct by R2100. Across applications an odd prime dividing two of the four linear forms would divide $U$ and $V$ since their pairwise determinants have absolute value one or two. Finally $r-(-4/r)$ is a multiple of four for every odd $r$; as $e$ is odd the displayed modulus follows. This uses the joint bound at the original denominator and introduces no exceptional-image hypothesis for a second curve.

The general two-parameter primitive-divisor theorem and its original two-axis application are in [the source of R2100](2026-12-07-the-original-intermediate-quadratic-field-and-two-primitive-divisors-at-each-exceptional-depth.md). Its input is Bilu, Hanrot and Voutier, Theorem 1.4. [Authors' paper](https://oskar-bordeaux.fr/handle/20.500.12278/166397)

## An unrestricted family of original curves

For $Y^2=X^3+3A^2X+C$ with integral $AC\ne0$, the signed ratio is $U/V=2A^3/C$. Consequently for each actual $P$ there must be an odd prime divisor of $2A^3-C$ satisfying the displayed congruence with $e=P$, and another such divisor of $2A^3+C$. The cases $C=\pm2A^3$ give the integral value previously excluded. In particular fix a nonzero integer $B$ for which, for every odd prime $r\mid B$, $r-(-4/r)$ has no prime factor exceeding $37$. Then, for all integers $A$ and either choice of sign, all nonsingular non-CM members of
$$
                         Y^2=X^3+3A^2X+(2A^3\pm B)
$$
have surjective mod-$p$ representation for every $p>37$. So do all their quadratic twists, since the projective representations coincide and R1 applies to each twist. The exponents and number of prime divisors in $B$ are unrestricted subject to the stated support condition.

For instance take $B=1$, the plus sign and $A\ge1$. The pair $U=2A^3,\ V=2A^3+1$ is primitive and $U-V=-1$. Its denominator $U^2+V^2>1$ is coprime to six, so $J$ is nonintegral and hence non-CM. Its reduced numerator $1728\cdot4A^6$ is never a cube, and the invariant $c_6=-864(2A^3+1)$ has valuation five at two and is never a cube. Thus the original cube-numerator obstruction and the cube-$c_6$ criterion do not give this family.

Even the large-prime requirement on both original axes can hold at a prescribed $p>37$ in this family. Choose distinct rational primes $r,s$ splitting completely in $\mathbf Q(\zeta_{4p},\sqrt[3]{2})$ away from $2p$. Pick $A\equiv0\bmod r$ and $2A^3+1\equiv0\bmod s$ by the Chinese remainder theorem. The latter congruence is soluble since $2$ is a nonzero cube modulo $s$. Then the two axes have distinct witnesses $r,s\equiv1\bmod4p$ to the previously stated divisibility conditions, while their difference still excludes the exception. This verifies the difference in scope without making any assertion about the primitive orders of those prescribed two axis primes.
# The cubic Frobenius characters of the primitive contacts and the two original cubic fields

Let \(p>37\), \(p\equiv2\bmod3\), and suppose that the coprime positive endpoints of the original negative-square-pole curve are \(u=a^D,\ v=b^D\), where \(D=2^k3^s p^h\), \(s,h\ge1\); they are prime to \(6p\). Put \(S=u^2-v^2\). The original Tate condition at each prime \(r\mid ab\) is \(r\equiv\chi_{-3}(r)\bmod p\). A contact is active if it divides \(S\) to an exponent prime to three. Write \(M=\mathbf Q(\omega)\), \(\omega^2+\omega+1=0\).

Consider any subset of the orders \(n=2^j3^ip^t,\ 0\le j\le k+1,\ 1\le i\le s,\ 1\le t\le h\), each having an active prime \(q\) with \({\rm ord}_q(a/b)=n\). Let \(N\) be the number selected. There is a single family of independent rational cubic Dirichlet characters \(\chi_n\), each having conductor exactly the product of **all** active primes of that one order. For arithmetic Frobenius and a consistent identification of the target with \(\mu_3\), put \(L(r)=(\chi_{-3}(r)r-1)/3\bmod3\). Then
\[
 \chi_n(2)=\chi_n(p)=1,\qquad
 \chi_n(r)=
 \begin{cases}\omega^{-L(r)}&r\mid a,\\ \omega^{L(r)}&r\mid b.\end{cases}       \tag{1}
\]
Every prime different from 2,3 and \(p\) dividing \(a^2-b^2\) splits completely. For \(p\equiv11\bmod12\) this includes every such prime dividing \(a^4-b^4\). For \(p\equiv5\bmod12\) splitting at every additional prime of \(a^2+b^2\) costs at most one common linear equation on products of the characters. All the characters are unramified at 3. They split there if \(i\ge2\), or if \(9\mid p+1\). Imposing splitting there in general costs at most one common linear equation.

These genus characters give the following marked class-group constraint. Let \(F_C=\mathbf Q(\sqrt[3]{(u+v)/(u-v)})\) be the actual cubic two-division field of the source, and let \(F_A=\mathbf Q(\sqrt[3]{b_A})\) for its actual marked comparator \(A:y^2=x^3+b_A^2\). For either field let \(T_F\) consist of all primes over \(2,3,p\) and the prime divisors of \(ab(a^4-b^4)\). The two class groups of the rings of \(T_F\)-integers have a **common elementary cubic quotient of rank at least**
\[
 N-1-[p\equiv5\bmod12]-[\text{some selected }i=1\text{ and }9\nmid p+1].       \tag{2}
\]
The common quotient is realized by composing both fields with the same rational abelian extension. In particular these primary ideals can generate the entire 3-class quotient in either field only if the displayed lower bound is nonpositive. The ordinary, unmarked class groups already have genus classes from the ramified split primes. The simultaneous Frobenius restrictions in (1) and (2) account for arbitrarily many original places without a loss per prime in (2).

## The characters and all their local ramification

For \(j=0\) let \(m=3^{i-1}p^{t-1}\) and take \(x=a^m,\ y=b^m\). For \(j>0\) take \(m=2^{j-1}3^{i-1}p^{t-1}\), \(x=a^m,\ y=-b^m\). Set \(z=x/y\) and
\[
 \alpha=(x^p-\omega y^p)/(x-\omega^2y),\qquad
 \beta=\alpha/(\omega^2\bar\alpha).
\]
Here \(\alpha\) is integral and \(N\alpha=\Phi_{3p}(x,y)\). The primes dividing its norm are prime to \(6pab\); the order of \(z\bmod q\) is exactly \(3p\). Each such \(q\) splits in \(M\); only the prime at which \(z^p=\omega\bmod q\) divides \(\alpha\). Its valuation is \(v_q(S)\), since the remaining multiplier in the top exponent has support in \(2,3,p\). Conversely, the primes of the prescribed order \(n\) divide the norm. These assertions and the order indexing are proved in [the oriented Eisenstein factor calculation](2026-12-08-an-eisenstein-unit-at-every-split-order-of-the-three-power-pole-tower.md).

The Kummer group of the elements \(\beta\) has rank \(N\) over \(\mathbf F_3\) by their distinct active carriers. Conjugation acts by inversion on each \(\beta\). Choose the complex cube roots with absolute value one; conjugation acts on those roots by inversion and on \(\mu_3\) by inversion. Thus the Kummer extension of \(M\) is Galois over \(\mathbf Q\), with group \(C_2\times C_3^N\). Its real subfield gives the rational characters with the indicated orientation. Away from 3 a unit radicand gives an unramified local Kummer extension, and a valuation prime to three gives tame ramification of order three and conductor exponent one.

At 2, \(\alpha\bmod2=-\omega\) gives \(\beta\equiv1\bmod2\). At \(p\), \(z=\pm1\bmod p\) by the original Tate condition, and the identity
\[
 g(z)=(z-\omega)/(z-\omega^2),\qquad \beta=g(z^p)/g(z^{-1})                    \tag{3}
\]
gives \(\beta\equiv1\bmod p\). All the denominators at \(p\) are units. Hensel's lemma gives local cubes in both cases. Being split after extending the rational local field to \(M\) suffices since the rational cubic extension and the quadratic extension have coprime degrees.

At 3 normalize valuations by \(v(3)=1\). The identity (3) gives
\[
 \beta-1=\frac{(\omega-\omega^2)(z^p-z^{-1})}
 {(z^p-\omega^2)(z^{-1}-\omega)} .
\]
The numerator has valuation at least \(1/2+i+v_3(p+1)\), since \(z=\pm(a/b)^m\) and \(3^{i-1}\mid m\). The denominator has valuation at most one: each factor has valuation \(1/2\) for a rational unit congruent to \(1\bmod3\), and zero otherwise. Thus \(\beta\in1+(1-\omega)^3\mathcal O_{M,3}\), with valuation of \(\beta-1>3/2\) under either stated splitting hypothesis. In the latter case the local logarithm and exponential give a cube. In the boundary case put \(\lambda=1-\omega,\ \beta=1+d\lambda^3\). The equation for a cube root \(1+\lambda Y\) reduces to \(Y^3-Y-\bar d=0\), since \(\lambda^2=-3\omega\). It is separable and splits over an unramified residue extension of degree dividing three, and Hensel lifts its roots. Thus the local Kummer extension, and its rational cubic subextension, are unramified even in the boundary case. At that one rational place all unramified characters factor through one Frobenius.

At \(r\mid b\), \(\beta\bmod r=\omega\), and at \(r\mid a\) it equals \(\omega^2\) by reduction of the integral expression. For split \(r\), a chosen Frobenius evaluates the radicand by the power \((r-1)/3\). For inert \(r\) the corresponding power is \((r^2-1)/3\), and arithmetic Frobenius at the prime of \(M\) is the square of the rational one. Since \(2(r^2-1)/3\equiv(-r-1)/3\bmod3\) when \(r\equiv-1\bmod3\), this proves (1) with the same orientation at both ends.

At a prime \(r\ge5,\ r\ne p\), dividing \(a^4-b^4\), the ratio \(z\) reduces to a fourth root of unity. If \(z=\pm1\), or if \(p\equiv3\bmod4\), (3) gives one. In the remaining case \(z=\pm i_r,\ i_r^2=-1\); the two values in (3) are mutual inverses. Relative to the fixed choice \(i_r=a/b\bmod r\) at each \(r\mid a^2+b^2\), a given index either has \(z=\pm1\), or chooses \(i_r\) or \(-i_r\) by its one exponent \(m\bmod4\) and sign, independently of \(r\). Thus this whole family of places costs at most one equation. This argument includes inert \(r\) by testing the local cube in \(M\).

## Ordinary descent and a marked conductor test

Every active carrier \(q\) above is totally ramified in \(F_C\): the two odd factors \(u\pm v\) are coprime away from 2, so the valuation of their ratio is prime to three. It is also totally ramified in \(F_A\), because comparison of true cubic inertia gives \(v_q(b_A)\equiv\pm v_q(S)\bmod3\); see [the actual two-division comparison](../results/R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md). Both fields are thus genuine non-Galois pure cubics when \(N>0\). The rational \(C_3^N\)-extension is disjoint from either field. After passage to \(MF_C\) or \(MF_A\), all local valuations of every \(\beta\) are multiples of three at the tame carriers. The residual unit gives an unramified extension there. Descent across the quadratic extension preserves absence of inertia in an extension of 3-power degree. At every real place the rational characters are even. Finally taking the kernel of the single equation that the exponents sum to zero kills (1) at all poles; the other possible two equations were handled above. Ordinary class field theory with the indicated local splitting proves (2).

There is also a direct test for a proposed marked CM conductor which does not require a class group calculation. At each \(q\equiv1\bmod3\) in that conductor use either nontrivial cubic Dirichlet character \(\psi_q\) modulo \(q\). On a given slot call \(Q_n\) the candidate split primes with the required multiplicative order modulo \(q\). For any list of rational primes \(r\) away from these candidates the vector of prescribed values of \(\chi_n(r)\), in additive \(\mathbf F_3\)-notation, must belong to the span of the vectors \((\psi_q(r))_r,\ q\in Q_n\). Only original data for which the above calculation specifies the value are used. This follows from the Chinese remainder theorem and the proved conductor, and the actual coefficients on its support are all nonzero. For instance, if a pole \(r\not\equiv\pm1\bmod9\) divides \(ab\), the corresponding vector is nonzero in **every** slot. If \(r\) is a cube at every candidate of a single slot, that mark is impossible, however numerous the candidates. A single actual active carrier \(q\) in a slot must have both 2 and \(p\) cubic residues; it also has all the split conditions in the preceding proof at that one prime. Conversely, using only the already factored actual contact and its mandated support supplies arithmetic identities, not a bound on unrestricted exceptional \(p\).

# Shared weight-one families for both original curves at every large ordinary prime, with logarithmic tame level

R57 Supplement 348. We use the [accepted text of Castella, *Generalised Kato classes on CM elliptic curves of rank 2*](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf), pp. 3–5, Theorems A and B, including (T). The fixed construction uses R229 and a suggestion of literature_audit. The small prime construction uses the method of R282 at a **split auxiliary** prime; the study prime need not occur in the complex nonvanishing argument.

For every sufficiently large \(p\equiv1\bmod4\) we give two **common** weight-one inputs to the CM diagonal construction for \(E_{137}\) and \(E_{219}\). The weight-two forms are quadratic twists of each other. One can take their levels and even the least common multiple of all the tame levels to be \(O(\log p)\). The two auxiliary levels can be taken equal to \(4q\), with a single prime
\[
                         q\le (4+o(1))\log p.                       \tag{1}
\]
For each of the original curves the two-variable big diagonal class is nontorsion. Its specified original projection and weight-one specialization \(\kappa_{d,p}\) satisfies
\[
 \kappa_{d,p}\ne0\quad\Longleftrightarrow\quad
              \mathrm{Sha}(E_d/\mathbf Q)[p^\infty]\text{ is finite}.             \tag{2}
\]
The numerical bound in (1) concerns \(q\), not \(4q\). It gives no assertion of nonvanishing of a ground class.

## The common construction and a fixed choice on three quarters of the split primes

Write \(K=\mathbf Q(i)\), \(c\) for conjugation and \(\psi_d\) for the Gaussian character in Castella's convention. Given two finite characters \(\lambda_i\) put
\[
 \phi_i=\lambda_i/\lambda_i^c,\qquad
 \lambda_{0,d}=\psi_d/(\lambda_1^c\lambda_2^c).
\]
The four products with one conjugation choice in each finite slot are exactly
\(\psi_d,\psi_d\phi_1,\psi_d\phi_2,\psi_d\phi_1\phi_2\).
The first gives (1.1) of that paper since the finite conjugations are invisible on rational ideals. The weight-two forms induced from \(\lambda_{0,d}\) differ by the Dirichlet twist \(\chi_{137\cdot219}\) (understood as newforms). We use the known positive even order at the center for the original curves; alternatively their signs are positive and their analytic nonvanishing is excluded by rank two and the rank-zero theorem. The other three products will have nonzero central values. Since all four products \(\xi\) satisfy \(\xi\xi^c=\mathrm N\) and are interchanged with their complex conjugates by conjugation of ideals, \(L(\xi^{-1},0)=L(\xi,1)\) by reindexing and continuation. Thus (1.5) and the four signs in Theorem A(ii) hold.

On the fixed ray construction let \(s=89,569\), take \(\pi_s=5+8i,13+20i\) respectively and let \(\rho_s\) cut out \(\sqrt{\pi_s}\). These are primes of the indicated norms and are \(1\bmod4\). The quadratic characters are unramified over 2: the generator \((1+\sqrt{\pi_s})/2\) has monic integral equation with discriminant \(\pi_s\). They have conductor exactly \((\pi_s)\) by tame ramification. Their ratios to their conjugates are the characters \(m_s\) of \(K(\sqrt{s})/K\). Among \(\rho_{89},\rho_{569},\rho_{89}\rho_{569}\) take as \(\lambda_1,\lambda_2\) the two whose ratios to their conjugates are \(-1\) on Frobenius at \(\mathfrak p\mid p\). These exist unless both rational symbols are \(+1\). Such usable primes have relative density \(3/4\) among split primes by independence of the three quadratic fields. The three nontrivial ratios are always \(m_t\) with \(t=89,569,89\cdot569\) in some order. The six central values required here are exactly those for \(E_{137t},E_{219t}\) in R229 §1 (its table with \(d=137\) in the first column of counts, and \(d=73\) in the second). At either odd auxiliary prime the finite theta levels have exponent at most one. At 2 both inducing characters are unramified. This verifies (T), including when the two finite characters share an odd conductor prime.

## One varying auxiliary prime

For \(q\equiv1\bmod4\) large, choose one of its two Gaussian primes \(\mathfrak q\). Put \(M=(q-1)/4\) and take a faithful character \(\chi\) of \(\mathbf F_q^\times/\mu_4\). Define
\[
 \lambda((x))=\chi(x\bmod\mathfrak q),\qquad
 \phi=\lambda/\lambda^c,\qquad
 \rho(a)=\chi((a/\bar a)\bmod\mathfrak q)\quad
                (a\in(\mathbf Z[i]/q)^\times).
\]
The character \(\lambda\) is well-defined since \(K\) has class number one and the units act trivially. It has conductor \(\mathfrak q\); \(\phi\) has conductor \((q)\) and order \(M\). The same conductors hold for their powers of exponents \(j=1,2,3,4\) when \(M>4\). We claim that for each \(\epsilon>0\), apart from \(O_\epsilon(X^\epsilon)\) such \(q\le X\), simultaneously for both curves, **every** faithful \(\chi\) and all these \(j\),
\[
                           L(\psi_d\phi^j,1)\ne0.                 \tag{3}
\]

### Central signs and algebraic transport

At a pair of old split places the two unramified twisting factors in the epsilon constants cancel (equal conductor and different exponents, inverse twist values). At an old inert odd place \(\phi\) is trivial since the rational prime generates the prime ideal. At 2 its unramified value on \(1+i\) is trivial since \((1+i)/(1-i)=i\). At the pair over \(q\) the unramified unitary parts of \(\psi_d\) have reciprocal uniformizer values. The two primitive residue Gauss factors are inverse-character Gauss sums divided by \(\sqrt q\), whose product is \(\chi^j(-1)=1\); the unramified parts of the twist also cancel because it is trivial on rational ideles. These statements also hold with exponent \(ju\) for any \(u\) prime to \(M\). Thus the root number remains \(+1\), and the induced primitive form has level \(4\mathrm N(f)q^2\), where \((f)\) is the old conductor of \(\psi_d\).

For the transfer of nonvanishing in each orbit use R282 (6), with its same Robert function, smoother \(c_0\), lattice generator \(\Omega\) and logarithmic derivative \(h\), but now \(P=-\Omega/q\) and
\[
 V_e=\sum_{a\in(\mathbf Z[i]/q)^\times}\rho(a)^{-e}h([a]P)
       = \frac{fq}{\Omega}(c_0^2-c_0)\rho(-f)^e
                         L_{fq}(\overline{\psi_d\phi^e},1).         \tag{4}
\]
Here the **plus** sign is necessary: write \(\psi_d((x))=\varepsilon(x)x\). In the Kronecker sum use \(x=qb-fa+fqk\), \(k\in\mathbf Z[i]\), where the \(b\bmod f\) run through the kernel of \(\varepsilon\). Now \(\varepsilon(q)=\chi_{-4}(q)=1\), so \(\varepsilon(x)=1\) and \(x=-fa\bmod q\). Conversely each ideal prime to \(fq\) has just one generator with \(\varepsilon(x)=1\) and its two residue classes recover \(b,a\). Thus the weight is \(\rho(-f)^e\phi((x))^{-e}\). As in R282, do this reindexing in the absolutely convergent region before continuation; rational smoothing preserves the weight and permutes the units. This proves (4), with both places at \(q\) deleted, as appropriate to the primitive character. No assertion of supersingular reduction at \(q\) enters it.

Over \(K\), \(h\) is rational and every automorphism sends \(P\) to \([b]P\) for some unit \(b\bmod q\), since \(P\) is a free generator for the CM \(q\)-torsion. Hence \(V_e\) is sent to \(\rho(b)^{eu}V_{eu}\) when the action on \(\mu_M\) has exponent \(u\). The exponents obtained are all units modulo \(M\) congruent to 1 modulo \(\gcd(4,M)\), by the cyclotomic description of \(K\). Denote this subgroup by \(\mathcal U\). Its index is at most two. There are at most two cosets \(u_0\mathcal U\) to treat for the choice of a faithful \(\chi\).

### A split orbit average

Average the central values with \(e=ju_0u\) over \(u\in\mathcal U\). As in R282 (8), Mellin splitting gives twice the sum over ideals prime to \(fq\), weighted by
\[
 \frac{\psi_d(\mathfrak a)}{\mathrm N\mathfrak a}
 e^{-c_d\mathrm N\mathfrak a/q}\ \rho(\psi_d(\mathfrak a))^{ju_0u},
                 \qquad c_d=2\pi/\sqrt{4\mathrm N(f)} .
\]
The factor from \(\rho\) has this value since it is trivial on Gaussian units. The projective directions of **units** modulo \(q\) correspond bijectively to \(\mathbf F_q^\times\) by \(x/\bar x\bmod\mathfrak q\): the two isotropic directions are omitted. The unweighted sums \(B_l\) in each remaining direction satisfy
\[
              |B_l|\ll_d \log(q)/\lambda_l+q^{-1/2},
\]
where \(\lambda_l\) is the first minimum in its index-\(q\) lattice. This is exactly the lattice estimate R282 (9), which only uses the determinant and one shortest vector. For \(z\) of order \(h\mid M\), the average of \(z^u\) has absolute value \(\le2/\varphi(h)\) by R282 (10), by separating the odd part and the prescribed class modulo 4. The direction map \(l\mapsto \rho(l)^{ju_0}\) has fibres of size at most \(4j\). The sum over directions of the absolute values of their averaging coefficients is therefore at most \(8j\,\tau(M)=q^{o(1)}\).

Take \(X/2<q\le X\). Choose \(0<2a<b\), \(2a+2b<\epsilon\) with \(a,b<1/4\). Exclude the primes for which a nonzero Gaussian integer \(v\) of size at most \(X^a\), \(v/\bar v\notin\mu_4\), has \(v/\bar v\) of order at most \(X^b\) modulo either prime above \(q\). They divide
\[
       \prod_v\prod_{1\le n\le X^b}\mathrm N(v^n-\bar v^n),
\]
a nonzero integer of logarithm \(O(X^{2a+2b}\log X)\). This costs \(O(X^\epsilon)\) primes even after dyadic summation. For the other primes, directions with \(\lambda_l>X^a\) cost \(O(X^{-a+o(1)})\). Every short direction apart from the axes and diagonals gives order at least \(X^b/(4j)\) in the averaging coefficient. Their entire contribution is \(O(X^{2a-b+o(1)})\). Here short vectors have norm smaller than \(q\), so there is no exceptional zero-divisor issue.

In the four remaining directions any vector off its true rational line has length \(\gg q\), so its contribution is exponentially small. The diagonals are excluded by the dyadic conductor. Ideals along the two axes are counted once by \((n)\), \(n>0\), with \(\psi_d((n))=\chi_{-4}(n)n\). The limit of the average is therefore
\[
                    2 L_{(2d)}(1,\chi_{-4})>0
\]
by partial summation as in R282 (11). This holds separately for every stated \(j\), both cosets if present and both curves. Now (4) transports the resulting nonvanishing throughout each orbit, proving (3).

## Choosing a small common pair and applying the theorem

Write \(p=a^2+b^2\) and \(\mathfrak p=(a+bi)\). Take the set \(\mathcal Q\) of large split auxiliary primes satisfying (3). For \(q\in\mathcal Q,\ q\ne p\),
\[
 \phi(\mathfrak p)=1
 \quad\Longleftrightarrow\quad
 ((a+bi)/(a-bi))\bmod\mathfrak q\in\mu_4
 \quad\Longleftrightarrow\quad q\mid ab(a-b)(a+b).
\]
The last equivalence follows by solving the four linear congruences; the integer is nonzero because \(p\) is an odd prime. Its absolute value is at most \(p^2\). By the prime number theorem in progressions and (3),
\(\sum_{q\le y,\,q\in\mathcal Q}\log q=(1/2+o(1))y\).
Thus for every fixed \(\delta>0\) and all sufficiently large \(p\) there is a usable \(q\le(4+\delta)\log p\), proving (1).

Take \(\lambda_1=\lambda,\ \lambda_2=\lambda^r\), with \(r=2\) if \(\phi(\mathfrak p)\) has order greater than two and \(r=3\) if it has order two. The other three products have exponents \(1,r,1+r\) in (3). The finite theta series are cuspidal since their characters differ from their conjugates. Their tame levels are \(4q\) by the one-sided conductors; \(\lambda_{0,d}=\psi_d(\lambda^c)^{-1-r}\) has conductor the old conductor times \(\bar{\mathfrak q}\), and theta level \(4\mathrm N(f_d)q\). This is the benefit of using ray characters in the slots and ring class characters in the products. Condition (T) holds: the exponent of \(q\) in the gcd is only one, and both finite characters are unramified over 2. The levels have the asserted lcm bound.

In either construction the ratios of values at the two primes above \(p\) in both finite slots are nontrivial of order prime to \(p\) (in the varying construction \(M<p\)), hence nontrivial on reduction. In the weight-two slot the two valuations are 0 and 1, since the finite characters multiply by units. Thus Theorem A(i) holds. The tame conductors avoid \(p\), the class number is one, and the other checks above give all remaining hypotheses. Use the two CM families in these slots for both curves. Theorem A supplies nontorsion and Theorem B applies to the conjugate-conjugate summand at the weight-one specialization. The restriction map in its converse is nonzero since an infinite-order rational point has nonzero local elliptic logarithm (the kernel on the compact local group consists of torsion). The Selmer dimension is two exactly when the usual \(p\)-primary Tate–Shafarevich group is finite by the Kummer sequence, known rank two and cofiniteness. This proves (2). The constructions share the two weight-one inputs; the old test data and the resulting global classes need not be identified. Nothing in (3) rules out simultaneous vanishing of both ground projections as \(p\) varies.

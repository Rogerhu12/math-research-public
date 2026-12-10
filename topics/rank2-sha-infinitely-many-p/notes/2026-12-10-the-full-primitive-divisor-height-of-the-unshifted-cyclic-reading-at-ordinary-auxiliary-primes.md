# The full primitive-divisor height of the unshifted cyclic reading at ordinary auxiliary primes

Let \(q=\pi a\) be a sufficiently large ordinary split prime for the coefficient-225 section. At depth \(s\ge2\) use the original quotient \(Y=Y_0=B_0/b_0\), defined by the physical primitive masses in the [cyclic primitive construction](2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md). Put \(d=(q-1)/6,\ L=K(E_1[a^s])^{\mu_6}\) and \(n=[L:K]=dq^{s-1}\). Choose a generator \(G\bmod q^s\) of the quotient by \(\mu_6\) whose tame part obeys
\[
                      (G^6-1)^{12}\ne1\bmod q.
\]
This is possible whenever \(\varphi(d)>12\): the \(G^6\) range over all generators of the order-\(d\) subgroup of \(\mathbf F_q^\times\), and at most twelve of them are excluded. A primitive wild lift can be chosen simultaneously at every depth. No section, individual mass, or orbit is changed. Assume that \(Y\) is integral at \(a\), as is the case for every sufficiently large \(s\) if both original tangents vanish.

Write \(\Phi_m\) for a cyclotomic polynomial. Fix any rational prime \(r\), allowing \(r=q\), and let \(k\) tend to infinity with this depth and orientation fixed. For a finite place \(w\) of \(L\), let \(\operatorname{ord}_w\) denote the integral valuation and \(\mathrm Nw\) its residue cardinality. Restrict to places \(w\) over rational primes \(\ell\) split in \(K\), whose underlying oriented prime \(\lambda\) of \(K\) splits completely in \(L/K\), and for which the residue of \(Y\) has exact order \(r^k\) in \(\mathbf F_\ell^\times\). Then
\[
 \lim_{k\to\infty}
 \frac{\displaystyle\sum_{w\ \mathrm{restricted}}
     \max(0,\operatorname{ord}_w\Phi_{r^k}(Y))\,\log\mathrm Nw}
      {[L:\mathbf Q]\varphi(r^k)}
                            = h(Y)>0.                                 \tag{1}
\]
All other finite places together contribute \(o(\varphi(r^k))\) to the numerator sum, with \(L\) fixed. Thus at every sufficiently large \(k\) there are ordinary auxiliary primes with \(\ell\equiv1\bmod r^k\) at which the **unshifted original** \(Y\) has exact multiplicative order \(r^k\). This differs from prescribing only its \(r\)-primary part. Different \(k\) give infinitely many rational primes, since one fixed rational prime has only finitely many prolongations in \(L\).

## Conjugates over both CM lines

The [true first two local coefficients](2026-12-10-a-uniformizer-from-the-actual-ordinary-cyclic-primitive-and-its-exact-auxiliary-power-residues.md) show that \(Y-y_0\) is a uniformizer over \(a\), where \(y_0=1/(G^6-1)\). Thus \(Y\) generates \(L/K\). The only roots of unity in \(L\) are the six in \(K\); in particular \(Y\) is not a root of unity and has positive height. Distinct conjugates \(Y_i,Y_j\) over \(K\) are multiplicatively independent. Indeed any dependence between two numbers of the same positive height forces either \(Y_i/Y_j\) or \(Y_iY_j\) to be a root of unity. Every conjugate has the same residue \(y_0\) at the unique place over \(a\). In the ratio case the root of unity must be one. In the product case \(y_0^{12}=1\bmod q\), contrary to the actual generator choice.

The conjugates over \(K\) on opposite CM lines are also pairwise multiplicatively independent. The same-line fields \(L\) and \(\bar L\) are exchanged by conjugation. A root-of-unity ratio or product between their two readings would put a positive power of \(Y_i\) in their intersection. This intersection is unramified at \(a\), since \(\bar L\) is. No positive power can even belong to the immediately smaller \(a\)-ray field. Otherwise the last order-\(q\) inertia acts on \(Y_i\) by a root of unity. All roots of unity in \(L\) are fixed, and a character from that inertia to \(\mu_6\) is trivial. This would place \(Y_i\) in the smaller field, although it generates \(L\). This reasoning works in the compositum even if the hypothetical root of unity initially belongs to that larger field, by taking one further power to remove it.

## The full height and the discarded primes

For any fixed nonzero algebraic \(x\) that is not a root of unity, the unrestricted expression on the left of (1) tends to \(h(x)\) with \(L\) any field of definition. At a denominator place one has exactly
\(\operatorname{ord}_w\Phi_{r^k}(x)=\varphi(r^k)\operatorname{ord}_w x\);
at an integral place the polynomial is integral. The product formula reduces the asserted limit to the normalized archimedean logs. For \(|x|\ne1\) use
\(\Phi_{r^k}(x)=(x^{r^k}-1)/(x^{r^{k-1}}-1)\). At the finitely many embeddings with \(|x|=1\), the lower bound for a nonzero linear form in two logarithms gives \(\log|x^m-1|\ge-O_x(\log(2m))\): take the branches of \(\log x,\log(-1)\), and choose the nearest multiple of \(2\pi i\) to \(m\log x\). These logs divided by \(\varphi(r^k)\) tend to zero. [Baker and Wüstholz, Logarithmic forms and group varieties](https://doi.org/10.1515/crll.1993.442.19).

Apply the number-field gcd theorem to each distinct pair of absolute conjugates of \(Y\) in the normal compositum \(E=L\bar L\). In detail, for multiplicatively independent \(u,v\), enlarge a fixed finite set of places so they are units outside it. Apply Proposition 2 of Corvaja and Zannier to \((u^m,v^m)\). These pairs lie on no proper one-dimensional subgroup. Letting the error coefficient tend to zero proves
\[
       \sum_{w\ \mathrm{finite}}\min\{
                 (\operatorname{ord}_w(u^m-1))_+,
                 (\operatorname{ord}_w(v^m-1))_+\}\log\mathrm Nw=o(m)
\]
over the fixed field \(E\). Here \(x_+=\max(0,x)\). The fixed field factors in the normalized local heights do not affect this asymptotic. We use \(m=r^k\), for which \(m/\varphi(m)=r/(r-1)\) is bounded. [Corvaja and Zannier, A lower bound for the height of a rational function at S-unit points, Proposition 2](https://arxiv.org/pdf/math/0311030).

Remove the finitely many ramified or exceptional rational primes. At any fixed remaining place away from \(r\), a positive valuation of \(\Phi_{r^k}(Y)\) requires a unit with residue order exactly \(r^k\); it therefore occurs for at most one \(k\). This also discards the finitely many exceptional primes away from \(r\). At a place over \(r\), if the unit has residue of nontrivial order prime to \(r\), there is no contribution; if the residue is one, repeated raising to \(r\)-th powers enters the domain on which the principal logarithm is isometric, and then the valuation of \(\Phi_{r^k}(Y)\) is eventually \(\operatorname{ord}_w(r)\). Nonunits contribute no positive valuation. This fixed-prime cost is \(O(1)\).

At a place of \(E\) above a rational inert \(\ell\), arithmetic Frobenius exchanges the CM lines. Consequently it takes \(Y\) to one of its multiplicatively independent opposite-line conjugates and preserves the valuation at that place. At a place above a split \(\ell\) whose oriented \(\lambda\) is not completely split in \(L\), Frobenius acts on \(L\) as a nontrivial element of \(\operatorname{Gal}(L/K)\). Since \(Y\) generates \(L\), its image is then a distinct same-line conjugate. In either case the positive valuation of \(\Phi_{r^k}(Y)\) is at most the minimum of the two positive valuations of \(u^{r^k}-1\) for this pair. There are only finitely many possible pairs at fixed depth. Their bound above discards \(o(\varphi(r^k))\), and descent of the valuation sum from \(E\) to \(L\) divides by a fixed degree. At every remaining place the residue field is exactly \(\mathbf F_\ell\), proving (1).

In particular, even under vanishing of the two central tangents, primitive divisors with orders \(q^k\) account for the full height of this actual algebraic quotient on ordinary auxiliary primes. Formula (1) does not identify its residue as the auxiliary toric or Robert symbol whose nontriviality would imply finiteness of the original \(q\)-primary group.
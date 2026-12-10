# R1664 — A uniformizer from the ordinary cyclic primitive

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-uniformizer-from-the-actual-ordinary-cyclic-primitive-and-its-exact-auxiliary-power-residues.md)。以下保留全部证明正文。

# A uniformizer from the actual ordinary cyclic primitive and its exact auxiliary power residues

Let \(q=\pi a\) be an ordinary split prime for the marked degree-ninety section \(C=\sigma^{90}P_{225}(x^3)\) on \(E_1:y^2=x^3+1\). Work outside the fixed old exceptional set and take \(q>19\). Put \(N=q^s,\ s\ge2,\ n=\varphi(N)/6,\ d=(q-1)/6\). Choose any generator \(G\) of \(H_s=(\mathbf Z/N)^\times/\mu_6\), lifted to a positive integer. Use the [normalized mean-zero primitive](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md)
\[
 b_r=m_{G^r},\qquad B_r=\frac1n\sum_{i=0}^{n-1}i\,b_{r+i},\qquad Y_r=B_r/b_r .
\]
This note concerns the single original primitive \(Y_0\). Its normalization uses its own first mass, with no reference section.

Write \(L_s=K(E_1[a^s])^{\mu_6}\), \(K=\mathbf Q(\sqrt{-3})\). These quotients \(Y_r\) belong to \(L_s\) itself. In fact their common factor \((\eta_\pi/a)^s\) cancels. The opposite sigma at a connected division point belongs to its CM point field by the three division-function identities, equivariantly over \(K\). The polynomial \(P_{225}\) is rational and the original section is invariant under \(\mu_6\). The extension \(L_s/K\) is cyclic of degree \(n\): already locally at \(a\) the ordinary connected CM division line has the full unit action, and globally the CM representation takes values in the same unit group. It is totally ramified over \(a\) and unramified over \(\pi\), where this line is étale. In particular \(\mu_q\not\subset L_s\). All roots of unity of \(L_s\) have order prime to \(q\), so are fixed by the entire inertia group at \(a\) and lie in \(K\). [Opposite-ray algebraicity and orientations](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

## The second term and the full local ring

Suppose that \(Y_0\) is integral over \(a\). For instance when both actual first tangents vanish this holds at every sufficiently large depth. With \(v_a(q)=1\) one has
\[
          v_a\left(Y_0-\frac1{G^6-1}\right)=\frac1n.                 \tag{1}
\]
Thus \(Y_0\) generates \(L_s\) over \(K\); after the indicated translation it is a uniformizer over \(a\), and \(\mathcal O_{L_s,a}=\mathbf Z_q[Y_0]\) in the completion. The element \(Y_0\) itself is a unit there and is not a \(q\)-th power even locally.

Here is the calculation retaining the second coefficient of the target. At the primitive point \(Q\) use the full division field before taking the quotient by \(\mu_6\). An integral parameter \(w=x^{-1/2}=z+O(z^7)\) is uniformizing there, with \([\epsilon]^*w=\epsilon w\) for \(\epsilon\in\mu_6\). The additive logarithm through degree twelve has integral coefficients, since \(q>19\); use its polynomial truncation for \(z\). Then \(z=w+O(w^7)\), and multiplication by \(G\) replaces \(z\) with \(Gz\) to this precision. These statements concern jets in the local ring at \(Q\); the untruncated elliptic logarithm vanishes at \(Q\) and is not used in (1). The full field has ramification index \(\varphi(N)>12\). Its residue ring modulo the thirteenth uniformizer power therefore has characteristic \(q\). Since inertia fixes its residue field and \(\mu_6\) acts linearly, \(Y_0=y_0+y_6z^6+O(z^{12})\) in this computation.

The exact recurrence \(B_1-B_0=b_0\) and the common mass normalization give
\[
      (CY)([G]Q)-(CY)(Q)=C(Q)
\]
in the same opposite connected frame. The additive coefficients of the actual numerator are \(c_6=35,\ c_{12}=-1300\), so that its first two terms are \(c_6 z^6+c_{12}z^{12}\). These coefficients follow by expanding the fixed polynomial \(P_{225}\) and the reduced sigma at the origin. Thus modulo \(q\)
\[
      y_0=\frac1{G^6-1},\qquad
      y_6=\frac{c_{12}}{c_6}\left(\frac1{G^{12}-1}-\frac1{G^6-1}\right)
                =\frac{260G^6}{7(G^{12}-1)} .
\]
The class of \(G^6\) has order \(d>2\). The displayed coefficient is nonzero for all the primes considered. Since changing the lift of \(y_0\) in \(\mathbf Z_q\) changes it by valuation at least one, the first nonconstant term has valuation \(6/\varphi(N)=1/n\). This proves (1). The translated element has Eisenstein minimal polynomial of degree \(n\); writing elements in its power basis, all valuations of the \(n\) summands are distinct modulo \(\mathbf Z\), which also proves the integral basis assertion. Finally let \([y_0]\) be the Teichmüller lift of the residue. Then \(Y_0/[y_0]-1\) has valuation \(1/n\). For any principal unit \(1+v\) in this field the binomial expansion gives
\[
           v_a((1+v)^q-1)\ \ge\ \min(1+1/n,q/n)>1/n.
\]
This proves the nonpower assertion for the marked unit.

## Positive-density auxiliary primes for every prescribed depth

Fix an integer \(k\ge1\). There is a positive-density set of degree-one primes \(\lambda\) of \(K\), over rational ordinary primes \(\ell\), such that \(\lambda\) splits completely in \(L_s\),
\[
 v_q(\ell-1)=k,\qquad
 v_q\big(\operatorname{ord}_{\mathbf F_\ell^\times}(Y_0\bmod\Lambda)\big)=k
                                                                    \tag{2}
\]
at a chosen prolongation \(\Lambda\mid\lambda\). One may also prescribe complete splitting in a fixed finite abelian extension \(A/K\), provided the inclusion
\[
 \mu_{q^{k+1}}\not\subset A L_s(\mu_{q^k})
\]
holds. For \(A=K\) it holds for every \(k\), by ramification at \(\pi\). For each fixed \(A,L_s\) it holds for all sufficiently large \(k\).

Indeed \(T^q-Y_0\) is irreducible over \(L_s\) by the prime-degree binomial criterion; (1) excludes the \(q\)-th powers. Adjoining one root gives a non-Galois degree-\(q\) extension: otherwise it contains \(\mu_q\), whose degree over \(L_s\) is \(q-1\) by the unramified condition at \(\pi\). Hence this root cannot lie in any abelian extension of \(K\) containing \(L_s\). Over \(M=A L_s(\mu_{q^k})\), its Kummer extension has degree \(q\) and is independent of \(M(\mu_{q^{k+1}})/M\). Were the two degree-\(q\) fields equal, the root would belong to an abelian extension of \(K\). Select Frobenius nontrivial in both factors over \(M\). Extending this choice to a normal closure and applying Chebotarev over \(K\) gives a positive density of primes with the stated prolongations. Primes of \(K\) of residue degree greater than one contribute zero to this density. Remove the finitely many bad, ramified, or nonunit places. The cyclotomic condition yields the first equality in (2); the Kummer condition says \(Y_0\) is not a \(q\)-th power in the cyclic group \(\mathbf F_\ell^\times\), which gives the second. The oriented place is relevant: simultaneous splitting in both conjugate CM division lines can already force deeper cyclotomic splitting.

Consequently the hypothesis that both original tangents vanish still supplies an explicit nonpower at every sufficiently deep marked layer, with arbitrary prescribed \(q\)-primary order at suitable ordinary auxiliary places. To use this as a contradiction one would need a reciprocity statement forcing the particular quotient \(B_0/b_0\) to be a power at those places. The integrality of \(B_0\) at the native place alone does not give that statement.

## 补证：The full primitive-divisor height at ordinary auxiliary primes

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-full-primitive-divisor-height-of-the-unshifted-cyclic-reading-at-ordinary-auxiliary-primes.md)。以下保留全部证明正文。

# The full primitive-divisor height of the unshifted cyclic reading at ordinary auxiliary primes

Let \(q=\pi a\) be a sufficiently large ordinary split prime for the coefficient-225 section. At depth \(s\ge2\) use the original quotient \(Y=Y_0=B_0/b_0\), defined by the physical primitive masses in the [cyclic primitive construction](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md). Put \(d=(q-1)/6,\ L=K(E_1[a^s])^{\mu_6}\) and \(n=[L:K]=dq^{s-1}\). Choose a generator \(G\bmod q^s\) of the quotient by \(\mu_6\) whose tame part obeys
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

The [true first two local coefficients](../notes/2026-12-10-a-uniformizer-from-the-actual-ordinary-cyclic-primitive-and-its-exact-auxiliary-power-residues.md) show that \(Y-y_0\) is a uniformizer over \(a\), where \(y_0=1/(G^6-1)\). Thus \(Y\) generates \(L/K\). The only roots of unity in \(L\) are the six in \(K\); in particular \(Y\) is not a root of unity and has positive height. Distinct conjugates \(Y_i,Y_j\) over \(K\) are multiplicatively independent. Indeed any dependence between two numbers of the same positive height forces either \(Y_i/Y_j\) or \(Y_iY_j\) to be a root of unity. Every conjugate has the same residue \(y_0\) at the unique place over \(a\). In the ratio case the root of unity must be one. In the product case \(y_0^{12}=1\bmod q\), contrary to the actual generator choice.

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
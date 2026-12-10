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

## 补证：Logarithmic digits on every fixed native stride

完整补证原稿见 [来源笔记](../notes/2026-12-10-fixed-stride-unit-digits-of-the-unshifted-logarithmic-directions-on-the-original-native-ray.md)。以下保留全部证明正文。

# Fixed-stride unit digits of the unshifted logarithmic directions on the original native ray

Fix a sufficiently large ordinary prime \(q=\pi a\) for \(K=\mathbf Q(\sqrt{-3})\), using the native completion at \(\pi\). Fix once an integer \(G>1\) generating \((\mathbf Z/q^s)^\times/\mu_6\) for every \(s\). A primitive root modulo \(q^2\) suffices. The numerator is the actual degree-ninety coefficient-225 section \(C=\sigma^{90}P_{225}(x^3)\) on \(E_1:y^2=x^3+1\). At \(N=q^s,\ n=\varphi(N)/6\), use \(b_{s,r}=\mu_{\pi,C}(G^r+N\mathbf Z_q)\) and its [mean-zero primitive](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md) \(B_{s,r}\), normalized by
\[
          B_{s,r+1}-B_{s,r}=b_{s,r},\qquad \sum_rB_{s,r}=0 .
\]
All \(B_{s,r}\ne0\) by transitivity of the CM action on the orbit up to its common fixed scalar: a single zero would make them all zero, although their successive differences are nonzero. Write \(m_\pi\) for the original first logarithmic moment on the units using \(1+q\), and take \(\log_\pi(q)=0\). The direction of stride \(e\ge1\) is the unshifted quotient \(U_{s,r,e}=B_{s,r+e}/B_{s,r}\).

If \(m_\pi\ne0\), then at every sufficiently deep layer
\[
 v_\pi(\log_\pi U_{s,r,1})=s-1-v_\pi(m_\pi)
 \quad\text{for all }r,\qquad
 v_\pi(\log_\pi U_{s,r,e})\ge s-1-v_\pi(m_\pi)
 \quad(e\ge1).                                                       \tag{1}
\]
If \(m_\pi=0\), then for every fixed \(e\ge1\) there are integers \(J(q,G,e)\) and \(s_0(q,G,e)\) such that for every \(s\ge s_0\) and every \(r\), at least one of the \(J\) consecutive stride-\(e\) steps beginning at \(r\) satisfies
\[
                   v_\pi(\log_\pi U_{s,r+ie,e})=1.                  \tag{2}
\]
In particular (2) holds inside each fixed congruence class on taking \(e\) equal to the modulus. The constants can depend on the stride. The finite sums and logarithms in (1) and (2) use the same physical masses.

For (1) the native approximation gives \(v_\pi(B_{s,r})=v_\pi(m_\pi)-(s-1)\) at every deep layer and all \(r\). Every \(b_{s,r}\) is a unit there by its opposite étale torsion evaluation and the fixed six-kernel divisor of \(C\). Thus \(U_{s,r,1}=1+b_{s,r}/B_{s,r}\); its logarithm has the valuation of the correction. Summing \(e\) consecutive corrections before division gives the second assertion. When \(m_\pi=0\), every \(B_{s,r}\) is integral at \(\pi\).

## A fixed space for all the torsion markings

Use the punctured dual of the rigidified line \(\mathcal L=\mathcal O([O])\) on \(E_1\); denote it by \(X\). Pairing the degree-ninety section with the ninetieth tensor power of the dual vector makes \(C\) a regular function on \(X\), homogeneous of degree 90 in the fiber. Every primitive \(Q\in E_1[a^s]\) has its actual mark on \(X\): the evaluation of the canonical section of \(\mathcal L\) in that vector is \(\sigma_a(Q)\). The division identities give an algebraic mark defined over \(K(Q)\), equivariantly over \(K\). The latter field is unramified at \(\pi\); the point is étale there and has nonzero reduction. The model norm of its sigma is a unit, so the mark reduces on the punctured line. Denote the marked lift by \(x_Q\). For any integer \(G\) as above, the cubical map \(F=[G]^\sharp\) on \(X\) covers \([G]\), raises the fiber to the power \(G^2\), and sends \(x_Q\) to \(x_{GQ}\). Likewise the CM Frobenius endomorphism at \(\pi\), whose norm is \(q\), gives a cubical map \(\phi\) with fiber exponent \(q\). The normalized multiplication identity for sigma shows that it acts on the actual marked points as their unramified arithmetic Frobenius. The cubical identifications extend over the good model. [Physical opposite-ray formula and the descent of sigma](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

The reductions of all these \(x_Q\) at the fixed native place are Zariski dense in the special fiber of \(X\), even after discarding finitely many layers. Here is the geometric fact used for this and below. Over any algebraically closed extension of the residue field there is no periodic curve in \(X\) dominating \(E_1\) for a positive iterate of \(F\). Compactify the punctured line by its zero and infinity sections. The cubical power map extends to this ruled surface and preserves, with their full inverse images, each of these two boundary sections. The normalization of a periodic curve dominating \(E_1\) has genus at least one. The induced self-map on it for \(F^j\) has degree \(G^{2j}\) by comparing both maps to \(E_1\). Its degree is prime to \(q\). Riemann–Hurwitz therefore gives genus one and an étale self-map. A finite nonempty boundary preimage on the curve cannot be preserved under inverse image by this map of degree greater than one. The complete normalized curve would hence lie in the punctured line, giving a nowhere zero trivialization of the pullback of a degree-one line under a finite nonconstant map, which is impossible. The density assertion follows by taking the closure of the union of the full primitive marked orbits: the finite map \(F\) permutes each orbit, their projections on \(E_1\) have unbounded order, and a proper invariant closure would have a periodic curve dominating \(E_1\).

For the fixed stride put
\[
        C_e=\sum_{j=0}^{e-1}(F^*)^j C,\qquad
        J_e=(\phi^* C_e-C_e^q)/q\bmod\pi .
\]
The second expression is a regular function on the special fiber. Indeed both terms in its numerator are integral and reduce equally on every true marked torsion lift by unramified Frobenius. The density just proved, on a reduced smooth special fiber, gives divisibility by the uniformizer \(q\) in each integral affine chart. This argument retains the original action on the theta fiber. In particular \(J_e\) requires no arbitrary scalar adjustment of a Frobenius frame.

## The native first digit as an algebraic condition

Assume \(m_\pi=0\). Scale all the \(B_{s,r}\) at depth \(s\) by the same native unit \((a/\eta_\pi)^s\), and write the results as \(B^\circ_r\); their logarithmic direction ratios are unchanged. At a mark \(x=x_{G^rQ}\) the exact differences are \(B^\circ_{r+e}-B^\circ_r=C_e(x)\). All the \(B^\circ_r\) lie in an unramified extension of \(\mathbf Q_q\). For a nonzero element \(z\) there the value \(q^{-1}\log_\pi z\) is integral even when \(v_\pi(z)>0\), since the branch kills \(q\) and the prime-to-\(q\) Teichmüller part. Write \(b=\overline{B^\circ_r}\). If \(v_\pi(\log_\pi U_{s,r,e})\ge2\), the two endpoints have the same first logarithmic digit. Write \(c\) for the \(q\)-th power of that common residue digit, allowing any element in the algebraic closure of the residue field.

When both endpoints are units, they are respectively \([\beta](1+q\tilde c)\), \([\beta'](1+q\tilde c)\) modulo \(q^2\), where brackets denote Teichmüller lifts and \(\bar{\tilde c}^{\,q}=c\). Subtract them and apply arithmetic Frobenius to their difference. Using \(\beta'=\beta+\bar C_e\), comparison modulo \(q^2\) gives
\[
          J_e=c\,\bar C_e^q+
             \frac{(b+\bar C_e)^q-b^q-\bar C_e^q}{q}.
\]
The fraction denotes reduction of the integral binomial polynomial in two variables. If either endpoint is a nonunit, \(b=0\) or \(b+\bar C_e=0\). Therefore all cases satisfy the closed condition
\[
 b(b+\bar C_e)
       \left[J_e-c\bar C_e^q-
          \frac{(b+\bar C_e)^q-b^q-\bar C_e^q}{q}\right]=0 .         \tag{3}
\]
We do not assign a Teichmüller unit expansion to a nonunit. In an interval of successive stride-\(e\) steps on which every logarithm vanishes modulo \(q^2\), the same parameter \(c\) works throughout, since the adjacent endpoints share their actual logarithmic digits.

## Excluding an infinite interval with the same digit

Over \(k=\overline{\mathbf F}_q\) impose (3) as a closed set \(Z\) in \(X\times\mathbf A^2_{b,c}\) and use the finite map
\[
        H(x,b,c)=(F^e x,\ b+\bar C_e(x),\ c).
\]
The descending intersections \(Z_j=\bigcap_{i<j}H^{-i}Z\) stabilize by Noetherianity. At stabilization \(H(Z_j)\subset Z_j\). Its projection to \(E_1\) is finite. We give the details because the parameter \(c\) can vary between intervals.

If the projection were infinite, among the components dominating \(E_1\) choose those of maximal dimension. The finite map sends each of these onto another such component; passing to the finite forward orbit gives a periodic one, \(T\). If \(c\) is constant, work over \(k\); otherwise work over an algebraic closure of \(k(c)\), passing to a periodic geometric component of the generic fiber under a further iterate. If the projection of the generic fiber to \(E_1\) were finite, \(H\) fixing \(c\) would give a finite periodic set of generic points on \(E_1\) under \([G]^e\). A further positive iterate would fix a point, forcing it into a fixed finite kernel \([G^{ej}-1]\) defined over \(k\). This contradicts the original dominance over \(k\). Thus the periodic component under consideration dominates \(E_1\) over the current algebraically closed base.

Its projected closure on the surface \(X\) is periodic and cannot be a curve by the geometric fact above. It therefore dominates \(X\). Write \(K_0=k'(E_1)(t)\) for the function field of \(X\) over the current base \(k'\), choosing a rational fiber coordinate \(t\). In \(K_0\) the function \(\bar C_e\) is nonzero: its terms have distinct fiber degrees \(90G^{2j}\) and the original reduced section is nonzero. By (3) the function field of the component is \(K_0(b)\); either \(b=0\), \(b=-\bar C_e\), or \(b\) satisfies the third factor of degree \(q-1\) with nonzero top coefficient. Its extension degree \(d_0\) over \(K_0\) is thus between \(1\) and \(q-1\).

Take a return time \(l\) for the component. On its function field the induced map \(\theta^*\) has \(\theta^*b=b+S\), with \(S=\sum_{j<el}(F^*)^j\bar C\in K_0\), and acts as \((F^*)^{el}\) on \(K_0\). We have \(K_0\,\theta^*K_0(b)=K_0(b)\), since adjoining \(b+S\) recovers \(b\). The degree of the compositum over \(K_0\) is the same \(d_0\) as that of the pulled-back field over \(\theta^*K_0\), so trace commutes with this scalar extension. Since \(q\nmid d_0\), the rational element \(R=d_0^{-1}\operatorname{Tr}_{K_0(b)/K_0}b\) would satisfy
\[
                     (F^*)^{el}R-R=S.                                \tag{4}
\]

To rule this out, expand \(R\) on the generic fiber at \(t=0\). The action of \(F\) on this coordinate is \(t\mapsto u(P)t^{G^2}\) for a nonzero rational function \(u\) on \(E_1\). Negative order in (4) is impossible because the pullback would multiply its pole order by \(G^{2el}\) whereas \(S\) has positive order. The constant coefficient of \(R\) is invariant under \([G]^{el}\), hence constant, by degrees of rational functions on \(E_1\). Subtract it and iterate (4) in the \(t\)-adic topology. The unique remaining solution is
\[
                        -\sum_{j\ge0}(F^*)^j\bar C .
\]
Its terms are nonzero monomials of the distinct degrees \(90G^{2j}\) over \(k'(E_1)\). Its coefficients have arbitrarily long zero intervals followed by a nonzero term, which is impossible for a rational function regular at zero: after the initial polynomial part its coefficients satisfy a fixed linear recurrence. This excludes the periodic component and proves finiteness of the projection.

Now choose \(J\) at stabilization. All the points of the finite projected set have bounded order on \(E_1(k)\), whereas a primitive \(Q\) at layer \(s\) has exact order \(q^s\) even after reduction at \(\pi\). For sufficiently large \(s\), any interval of \(J\) steps with all logarithmic digits zero would supply a point of \(Z_J\) projecting to this \(Q\). This is impossible. The logarithms at \(\pi\) always have valuation at least one, so (2) follows.

The result detects the native additive tangent using the first digit of genuine multiplicative directions on all sufficiently deep layers. It gives no unconditional choice between (1) and (2) for infinitely many different study primes.

## 补证：The residue fields of all native logarithmic digits

完整补证原稿见 [来源笔记](../notes/2026-12-10-residue-field-growth-of-every-original-first-logarithmic-digit-at-a-vanishing-ordinary-tangent.md)。以下保留全部证明正文。

# Residue-field growth of every original first logarithmic digit at a vanishing ordinary tangent

Use the [native fixed-stride construction](../notes/2026-12-10-fixed-stride-unit-digits-of-the-unshifted-logarithmic-directions-on-the-original-native-ray.md) with its fixed integer \(G>1\) generating \(H_s=(\mathbf Z/q^s)^\times/\mu_6\) for every \(s\), the marked degree-ninety section \(C\), and the normalized mass primitive \(B^\circ_{s,r}=(a/\eta_\pi)^s B_{s,r}\). Denote by \(\mathrm{Fr}\) arithmetic Frobenius at the native split place \(\pi\), acting on these opposite-division values in their unramified completion. With the branch \(\log_\pi q=0\) put
\[
              z_{s,r}=\overline{q^{-1}\log_\pi B^\circ_{s,r}}.
\]
This is defined even if \(B^\circ_{s,r}\) is a nonunit, by extracting the uniformizer power before taking the logarithm.

When \(m_\pi=0\), one has a constant \(c(q,G)>0\) for which, at every sufficiently large depth and every index,
\[
           [\mathbf F_q(z_{s,r}):\mathbf F_q]\ \ge\ c(q,G)s.          \tag{1}
\]
In particular every native Frobenius quotient has exactly
\[
       v_\pi\log_\pi\!\left(\frac{\mathrm{Fr}B^\circ_{s,r}}
                                      {B^\circ_{s,r}}\right)=1 .
                                                                    \tag{2}
\]
When \(m_\pi\ne0\), the valuation in (2) is at least \(s-1-v_\pi(m_\pi)\) for all \(r\) at large depth, and then every \(z_{s,r}\) belongs to \(\mathbf F_q\). This follows from the unshifted direction formula: Frobenius permutes the actual \(B^\circ_{s,r}\) by a cyclic shift, and the deep-layer estimate applies to any finite number of successive increments, even when the shift depends on \(s\).

## Frobenius, the pole at the origin and a two-step constraint

Write \(\alpha=\psi_{E_1}(\pi)\) for the CM Frobenius scalar, using arithmetic orientation. Its image in the \(a\)-adic unit group is not a root of unity, since its complex norm is \(q\). Its closed subgroup is open in the full unit group up to the finite tame factor. Fix \(e_0=e_0(q,G)\) with \(G^{e_0}\) in the closure of its image modulo \(\mu_6\). If \(f=[\mathbf F_q(z_{s,r}):\mathbf F_q]\), then on the entire stride-\(e\) orbit with \(e=e_0f\) the native valuation of \(B^\circ\) and the digit \(z\) are constant. Indeed each finite-level shift by \(G^e\) is a power of \(\mathrm{Fr}^f\), up to a sixth root which preserves the masses and the primitives. Lifts from the quotient to the full punctured theta line may add such rotations; the scalar functions used below are unchanged by them. The points \(Q\) projected onto \(E_1\) all have exact order \(q^s\) on the étale line. Their residue degrees over \(\mathbf F_q\) are at least \(c_q q^s\). In fact the order of \(\alpha\bmod a^s\) has this lower bound by the ordinary lifting law for a non-torsion local unit.

Let \(X=(\mathcal L^\vee)^\times\) be the punctured theta line, \(F=[G]^\sharp\), \(\phi\) the cubical Frobenius lift, and set \(J=(\phi^*C-C^q)/(q C^q)\bmod\pi\) as a rational function. Both terms in the numerator have fiber degree \(90q\), so \(J\) is a rational function on \(E_1\). It has a pole of order exactly \(q-1\) at \(O\). To check this, trivialize the line integrally there, using a parameter \(t\) defined over \(\mathbf Z_q\). The coefficient of \(C\) is \(t^6 u(t)\) for an integral unit \(u\). The Frobenius lift acts by \(\phi^*t=t^q+qv(t)\), where \(v(0)=0\) and \(v'(0)=\alpha/q\) is a unit. The fiber multiplier is an integral unit; after combining with \(\phi^*u/u^q\) the unit factor in \(\phi^*C/C^q\) reduces to one, by the correctly normalized Frobenius congruence on \(X\). Its first correction is therefore regular at \(O\). The remaining factor \( (1+qv(t)/t^q)^6\) contributes \(6\bar v(t)/t^q\) to \(J\). This proves the pole assertion.

For the stride \(e\), let \(C_0=\sum_{j<e}(F^*)^j C\) and \(C_1=(F^*)^e C_0\) on the special fiber, with the summation starting at zero. Let \(J_i\) denote the respective reductions of \((\phi^*C_i-C_i^q)/q\), using the integral lifts of these same sums. On a marked point of our orbit, if \(B^\circ\) is everywhere a nonunit, \(C_0=0\). Otherwise all endpoints are units. With \(b=\bar B^\circ_{s,r}\) and the constant \(c=z_{s,r}^q\in\mathbf F_{q^f}\), the two successive Witt equations hold:
\[
   J_0=cC_0^q+\mathcal D(b,C_0),\qquad
   J_1=cC_1^q+\mathcal D(b+C_0,C_1),\qquad
   \mathcal D(U,V)=((U+V)^q-U^q-V^q)/q \bmod q .                    \tag{3}
\]
Here \(C_i=0\) is allowed, since (3) is polynomial. All quantities are evaluated on the actual punctured line.

For each constant \(c\) these equations cut out a proper locus on \(X\) after eliminating \(b\). On its generic fiber use a coordinate \(t\) and its valuation at infinity, trivial on \(\overline{\mathbf F}_q(E_1)\). Both \(J_i/C_i^q\) are bounded at infinity, with respective leading residues
\[
               ([G]^{(i+1)e-1})^*J,\qquad i=0,1 .
\]
Indeed the highest fiber term in \(C_i\) is \((F^*)^{(i+1)e-1} C\), all its other terms have strictly smaller degree, and \(\phi,F\) commute by their cubical multiplication isomorphisms. Applying the Frobenius subtraction does not increase the other terms to the top degree. In an extension of this valuation the first equation forces \(b/C_0\) bounded, since \(\mathcal D(U,1)\) is monic of degree \(q-1\). The fiber degree of \(C_1\) exceeds that of \(C_0\), whence \((b+C_0)/C_1\) has positive valuation at infinity. The second equation would force \(c=([G]^{2e-1})^*J\) in the residue field. This is impossible for a constant, by the pole just proved. Therefore the resultant in \(b\) is nonzero.

## Bounding the étale order of any orbit in this locus

Compactify \(X\) by the two boundary sections of its ruled surface. Choose a fixed very ample divisor as a degree scale. Each of \(C_i,J_i\) is regular off infinity on the total line and has a pole there of order at most \(90qG^{4e}\). The two equations (3) have degrees at most \(q-1\) in \(b\); each coefficient has pole order \(O(qG^{4e})\). The Sylvester determinant of the two polynomials therefore defines a divisor of degree \(O_q(G^{4e})\), with constants independent of \(c,e,s\). Including the divisor \(C_0=0\) takes care of the nonunit case. We obtain a proper closed locus \(Z_e(c)\) of degree \(M\le C_qG^{4e}\) defined over \(\mathbf F_{q^f}\) and containing the whole marked orbit under \(F^e\).

If any point of that orbit lies on a vertical component of \(Z_e(c)\), its base point has degree at most \(O(fM)\) over \(\mathbf F_q\), since the full finite set of bases of vertical components is defined over \(\mathbf F_{q^f}\). Otherwise track the horizontal components that contain successive orbit points. No horizontal component is periodic under \(F^e\), by the complete-curve argument on the punctured line in the fixed-stride source. There must therefore be a transition from a component \(T\) to a component \(T'\) with \(F^e(T)\ne T'\): otherwise successive image components in this finite set eventually repeat, producing a periodic one. At such a transition the orbit meets the finite part \(T\cap(F^e)^{-1}T'\). The union of these finite parts over all horizontal component pairs is defined over \(\mathbf F_{q^f}\) and has size \(O(M^2G^{2e})\). For the degree bound, the pullback of a fixed ample numerical class by \(F^e\) is \(G^{2e}\) times that class: this holds on a fiber class by \(\deg[G]^e=G^{2e}\), and on the boundary section by the fiber power map. Bézout on the ruled surface then bounds the sum of proper intersections by a constant times \(M^2G^{2e}\). One can remove any boundary components from \(Z_e(c)\), since all marks are in \(X\).

In both cases some base point of order \(q^s\) on the original orbit has degree at most \(C_q f G^{10e}\) over \(\mathbf F_q\). The Frobenius lower bound consequently gives
\[
                         c_q q^s\le C_q f G^{10 e_0 f}.
\]
Taking logarithms proves (1). For sufficiently large \(s\) it gives \(z_{s,r}^q\ne z_{s,r}\) at every index. Since unramified Frobenius acts on the logarithm and induces \(q\)-th power on residues, (2) follows. The constants concern one study prime and do not give a bound on the number of study primes realizing the vanishing case.
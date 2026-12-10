# Fixed-stride unit digits of the unshifted logarithmic directions on the original native ray

Fix a sufficiently large ordinary prime \(q=\pi a\) for \(K=\mathbf Q(\sqrt{-3})\), using the native completion at \(\pi\). Fix once an integer \(G>1\) generating \((\mathbf Z/q^s)^\times/\mu_6\) for every \(s\). A primitive root modulo \(q^2\) suffices. The numerator is the actual degree-ninety coefficient-225 section \(C=\sigma^{90}P_{225}(x^3)\) on \(E_1:y^2=x^3+1\). At \(N=q^s,\ n=\varphi(N)/6\), use \(b_{s,r}=\mu_{\pi,C}(G^r+N\mathbf Z_q)\) and its [mean-zero primitive](2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md) \(B_{s,r}\), normalized by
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

Use the punctured dual of the rigidified line \(\mathcal L=\mathcal O([O])\) on \(E_1\); denote it by \(X\). Pairing the degree-ninety section with the ninetieth tensor power of the dual vector makes \(C\) a regular function on \(X\), homogeneous of degree 90 in the fiber. Every primitive \(Q\in E_1[a^s]\) has its actual mark on \(X\): the evaluation of the canonical section of \(\mathcal L\) in that vector is \(\sigma_a(Q)\). The division identities give an algebraic mark defined over \(K(Q)\), equivariantly over \(K\). The latter field is unramified at \(\pi\); the point is étale there and has nonzero reduction. The model norm of its sigma is a unit, so the mark reduces on the punctured line. Denote the marked lift by \(x_Q\). For any integer \(G\) as above, the cubical map \(F=[G]^\sharp\) on \(X\) covers \([G]\), raises the fiber to the power \(G^2\), and sends \(x_Q\) to \(x_{GQ}\). Likewise the CM Frobenius endomorphism at \(\pi\), whose norm is \(q\), gives a cubical map \(\phi\) with fiber exponent \(q\). The normalized multiplication identity for sigma shows that it acts on the actual marked points as their unramified arithmetic Frobenius. The cubical identifications extend over the good model. [Physical opposite-ray formula and the descent of sigma](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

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
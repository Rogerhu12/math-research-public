# The split Eisenstein part of the Gaussian contact at eleven modulo twelve

Let \(u,v>0\) be relatively prime, with \((uv,6)=1,\ u\ne v\). Set
\[
  S=u^2-v^2,\quad D=u^2+v^2,\quad t=D/S,\qquad
  J=-432S^2/(uv)^2,\qquad
  D_+=\prod_{\substack{q\mid D\\q\equiv1\ (12)}}q^{v_q(D)}.
\]
Write \(\delta=(3/uv)\) (Jacobi symbol), \(I=\mathbf Q(i)\), \(M=\mathbf Q(\sqrt{-3})\). The model \(E_t:y^2=x^3-3x+2t\) has invariant \(J\) and square \(c_4\). All statements concern every non-CM rational curve of this invariant and its actual exceptional nonsplit-normalizer primes \(p>37\).

**Theorem.** Suppose \(p\equiv11\bmod12\) is exceptional of depth \(h\ge1\). Then one can choose a primitive Eisenstein integer \(\beta\) of norm \(D_+\) such that
\[
        \left(\frac{\beta}{\bar\beta}\right)^3=\delta
                           \pmod {p^h\mathcal O_M}.                    \tag{1}
\]
Here primitivity means \((\beta,\bar\beta)=1\). If \(D_+=1\), (1) forces \(\delta=1\). If \(D_+>1\), it gives
\[
 D_+\ \ge\
 \begin{cases}3p^{2h}/4,&\delta=1,\\ p^{2h}/4,&\delta=-1.\end{cases} \tag{2}
\]
The product of the depths \(p^h\) over all such exceptional primes divides a fixed nonzero integer defined below from \(D_+\) and \(\delta\), when \(D_+>1\). The norm in (1) includes the full exponents of the primes \(1\bmod12\); there is no bound on the complementary product or on either list of factors of \(uv\).

In particular every \(p>37\) is surjective on the original curve if \(D_+=1\) and \(\delta=-1\). More generally one can use (2) for all the \(11\bmod12\) primes and the earlier denominator sign for the \(5\bmod12\) primes. These are the only possible residue classes by the positive-square-\(c_4\) theorem. [The \(5\bmod12\) sign](2026-12-07-two-quadratic-signs-on-the-same-denominator-of-a-square-c4-curve.md), [the full-depth Eisenstein comparison](2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md).

## Matching the two ordinary reductions

Every odd \(q\mid D\) splits in \(I\), since \(q\nmid uv\) and \((u/v)^2=-1\bmod q\). It is prime to \(3Sp\), as \(D=2\bmod3\) and \(p=3\bmod4\). At this true good place \(E_t\) reduces to \(A_3:y^2=x^3-3x\). For \(A_0:y^2=x^3-x\) denote by \(\pi_q\) a Gaussian Frobenius of norm \(q\). Its real coordinate is odd and its imaginary coordinate is even: full rational two-torsion gives \(\pi_q=1\bmod2\mathcal O_I\). In the same Gaussian orientation the Frobenius of \(A_3\) is \(\varepsilon_q\pi_q\), where the quartic twisting factor satisfies \(\varepsilon_q^2=(3/q)\). Consequently its eigenvalue ratio differs from \(\pi_q/\bar\pi_q\) by the factor \((3/q)\).

By the full-depth comparison the actual Cartan field is \(M\) (here \(v_2J=4+2v_2S\ge10\)), and there is a single sextic twist of \(y^2=x^3+1\) over \(\mathbf Q\) with module isomorphic to \(E_t[p^h]\). At all the \(q\) above it has good reduction: the finite inertia of this potentially good curve is detected on its mod-\(p\) torsion. If \(q=5\bmod12\), the outer Frobenius at the original point has trace zero modulo \(p^h\), so its unit eigenvalue ratio is \(-1\). Here \((3/q)=-1\), giving
\[
           \pi_q/\bar\pi_q=1\pmod {p^h}.
\]
This part uses the same Gaussian normalization as the earlier calculation.

If \(q=1\bmod12\), then \(q\) also splits in \(M\). The good reduction on the Eisenstein comparator has a Frobenius in \(\mathcal O_M\) of norm \(q\). For any choice of a generator \(\gamma_q\) of either prime of \(M\) above \(q\) this element is a sixth root of unity times \(\gamma_q\) or \(\bar\gamma_q\). Here \((3/q)=1\). Identify \(\mathcal O_{I,p}\) with \(\mathcal O_{M,p}\) once and for all using either square root of 3 in \(\mathbf Z_p\); both are the unramified quadratic algebra. Then
\[
 \frac{\pi_q}{\bar\pi_q} =
   \eta_q\left(\frac{\gamma_q}{\bar\gamma_q}\right)^{e_q}
               \pmod {p^h},\qquad \eta_q\in\mu_3,\quad e_q\in\{1,-1\}. \tag{3}
\]

Here is the precision in (3) even for Frobenius nearly scalar. Both ordinary CM lifts act by multiplication on free rank-one lattices over their respective maximal unramified local order. Their matrices are similar modulo \(p^h\) by the actual \(G_{\mathbf Q}\)-module comparison. Subtract half their common trace modulo \(p^h\) using \(p>2\). Under the fixed algebra identification their trace-zero parts have the form \(b i,b'i\), and the two multiplication matrices are similar. If these parts vanish modulo \(p^h\), the eigenvalues coincide. Otherwise their contents are equal, say \(p^j,\ j<h\), since multiplication by \(i\) is an integral automorphism. Dividing the similarity by \(p^j\) preserves similarity modulo \(p^{h-j}\); squaring gives equality of the squares of the units \(b/p^j,b'/p^j\) modulo \(p^{h-j}\). These units agree up to one sign at that same precision. Restoring the common scalar part gives unlabelled eigenvalue agreement modulo \(p^h\), and conjugation interchanges the two orientations. A sixth root of unity has eigenvalue ratio in \(\mu_3\). This proves (3) with a choice of sign at each \(q\).

## The primitive norm and a simultaneous divisor

In \(\mathbf Z[i]\) factor the original element
\[
              \alpha=\frac{u+iv}{1+i}
                      =\frac{u+v}{2}+\frac{v-u}{2}i .
\]
It is coprime to its conjugate: an odd common prime divides \(u,v\), and \(D/2\) is odd. Use the generators \(\pi_q,\bar\pi_q\) in this factorization, with all their actual multiplicities. Their product is \(1\bmod 2\mathcal O_I\). The remaining Gaussian unit has eigenvalue ratio \(\chi_{-4}(uv)=(-1/uv)\), as one sees by testing whether the real coordinate \((u+v)/2\) is odd. At every denominator prime \(r\mid uv\), the actual Tate-line relation is \(r=\chi_{-3}(r)\bmod p^h\). Multiplication on the two sides gives \(u/v=\chi_{-3}(uv)\bmod p^h\), hence
\[
 \frac{\alpha}{\bar\alpha}
       =-i\,\frac{u+iv}{u-iv}=\chi_{-3}(uv)\pmod {p^h}.
\]
Dividing by the Gaussian unit ratio leaves the real sign \(\delta\). The primes \(5\bmod12\) make no contribution. For each remaining \(q\), select one of \(\gamma_q,\bar\gamma_q\) according to (3) and the prime of \(I\) occurring in \(\alpha\), then raise it to \(v_q(D)\). Their product \(\beta\) is primitive and has norm \(D_+\). Cubing removes the residual third roots and leaves \(\delta\), proving (1).

Since \(p\ne3\) is inert in \(M\), the only cube roots of 1 modulo \(p^h\) are the reductions of \(\mu_3\). Multiplying \(\beta\) by a global sixth root of unity one may therefore arrange \(\beta/\bar\beta=\delta\bmod p^h\). Write the rotated element as \((x+y\sqrt{-3})/2\) with \(x,y\in\mathbf Z\). For \(\delta=1\) one has \(p^h\mid y\); for \(\delta=-1\) one has \(p^h\mid x\). When \(D_+>1\), neither coordinate can vanish: the ideal of a real or purely imaginary nonzero element is conjugation invariant, whereas this ideal has positive norm and is coprime to its conjugate. Taking \(4D_+=x^2+3y^2\) gives (2). For \(D_+=1\) any \(\beta\) is a unit and (1) gives the claimed positive sign.

For \(D_+>1\), take one generator of every primitive norm-\(D_+\) ideal up to conjugation. There are \(2^{\omega(D_+)-1}\) choices. For each take the absolute value of \((\beta^3-\bar\beta^3)/\sqrt{-3}\) when \(\delta=1\), or of \({\rm Tr}(\beta^3)\) when \(\delta=-1\). These are ordinary nonzero integers. Indeed either vanishing would again make the ideal conjugation invariant; choices of unit and conjugation preserve the absolute value. Their product is independent of all choices. Every exceptional \(p^h\) in the theorem divides at least one factor by (1), so the product of all the attained depths in this class divides this integer. This last argument allows distinct orientations at different primes \(p\).

## An unbounded surjective family

Choose two distinct Gaussian prime ideals of residue degree one with generators \(\pi_r,\pi_s\) satisfying
\[
        \pi_r,\pi_s=1\bmod4,\qquad
        \pi_r,\pi_s=1+i\bmod3 .
\]
The prime ideal theorem in ray classes of \(\mathbf Q(i)\), whose class number is one, supplies infinitely many choices with arbitrarily large distinct rational norms. Degree-two prime ideals have density zero among prime ideals. The norms \(r,s\) are \(5\bmod12\). Write \(U+iV=(1+i)\pi_r\pi_s\) and \(u=|U|,\ v=|V|\). Odd common rational factors of \(U,V\) would require both conjugate Gaussian primes over one of \(r,s\), which is excluded. The two integers are odd and prime to three. Modulo four, \(U=V=1\); modulo three the product of the two Gaussian primes is \(2i\), so \(U,V\) are opposite units. The even character \(\chi_{12}\) is unchanged on replacing signed \(UV\) by its absolute value, hence \(\delta=-1\). Now \(D=2rs\) and \(D_+=1\), so every \(p>37\) is surjective. One can take \(uv>1\); then the reduced denominator is \((uv)^2>1\), which also guarantees non-CM.

The example can avoid both earlier cubic and fourth-power contact tests, and one need not impose any small pole. Given a finite bound, prescribe the two generators to be \(1\) modulo the odd primes up to that bound other than 3. This forces \(U,V\) to be units there. At a separate prime \(\ell>17\) prescribe their product to be \(1+\ell i\bmod\ell^2\); the CRT realizes this by prescribing the individual unit residue classes. Then \(v_\ell(S)=1\). The other contact has \(v_r(D)=v_s(D)=1\). Both reduced contact numerators have an exponent two away from six, and the positive squarefree kernels of the signed \(S,D\) include a prime above 17. This comparison only concerns the stated contact criteria. It does not assert that every other local condition holds for a chosen candidate modulus.

# A translation product of the two original Robert functions gives the actual angular Kato radical

Put \(a=137,b=219,D=ab,I=\mathbf Q(i)\) and \(E=E_1\) with uniformization \(\mathbf C/\Omega\mathbf Z[i]\), \(dz=dx/(2y)\). Use the **original** marked functions \(R_a,R_b\) with the labeling of #14 R15 §1; write \(\lambda=(1+i)^3,\ C_0=\Omega/\bar\lambda,\ T_0=2C_0=(0,0),\ H_0=\Omega/2=(1,0)\). The two original signed marks are
\[
 P_{d,u}=\frac{\Omega(1+\bar\lambda u)}{d\bar\lambda},\quad
 h_{d,u}=\left(\frac{N(1+\bar\lambda u)}{d}\right),\quad
 \nu_d=\tfrac12\sum_u h_{d,u}([P_{d,u}]-[-P_{d,u}]).
\]
Terms with zero Jacobi symbol are omitted. All translations below are on this one curve. Define the rational unit by actual translates of one row with weights from the divisor of the other:
\[
 \mathcal C(Z)=\prod_A
 \left(\frac{R_b(Z+H_0+A)}{R_b(H_0+A)}\right)^{2\nu_a(A)}.
 \tag{1}
\]
The denominator values are defined and nonzero because the odd parts of the marked supports have different coprime orders. **Interchanging \(a,b\) gives exactly the same normalized rational function.**

Let \(p\) be a sufficiently large ordinary split prime, \(N=p^n\), choose the formal Gaussian prime \(\mathfrak p\), and \(Z_n\) a compatible generator of \(E[\mathfrak p^n]\). Write \(w\) for a unit in \(\mathcal O_I/\mathfrak p^n=\mathbf Z/N\). Over the full marked field containing these points, the tame marks, and \(\mu_N\), the genuine Kato translation extension \(M_n\) of [R15](R15-the-physical-robert-radical-of-the-integral-angular-kato-class.md) is cut out by the single radical
\[
  \sqrt[N]{\,\prod_w \mathcal C([w]Z_n)^{[w^{-2}]_N}\,}.          \tag{2}
\]
It has degree \(N\) there. No uncomputed Fay remainder occurs in (1) or (2). The translations by \(H_0+A\), and the weight \(w^{-2}\), are essential.

## The primitive dyadic conductor for the squared CM character

For \(t\in(\mathbf Z[i]/2D)^\times\) put \(T_t=\Omega t/(2D)\) and
\[
  m_t=\epsilon_2(t)\left(\frac{Nt}{D}\right),\qquad
 \epsilon_2(1\bmod 2)=1,\quad \epsilon_2(i\bmod 2)=-1 .
\]
The usual primary Gaussian unit correction in \(\psi_1\) has square precisely \(\epsilon_2\): units \(\pm1\) agree modulo 2 and have square \(+1\), while \(\pm i\) agree modulo 2 and have square \(-1\). Thus \(\Psi=\psi_1^2\chi_D\) has dyadic conductor \(2=(1+i)^2\), with the indicated finite character. The odd conductor is \(D\) since its primitive norm-Jacobi character ramifies at each Gaussian factor of \(D\). We use this fixed \(2D\) marking also in forming the raw one-sided Kato unit.

For the additive convolution of the signed marked divisors, the exact equality on \(E\) is
\[
 \mu=\tau_{H_0}(\nu_a*\nu_b)=\frac{e}{2}\sum_t m_t[T_t],
 \qquad e=\left(\frac2D\right)=-1 .                              \tag{3}
\]
Indeed \(sP_{a,u}\) has dyadic component \(sC_0\), and \(t'P_{b,v}\) has dyadic component \(-t'C_0\), for \(s,t'=\pm1\), since \(a,b\equiv1,-1\bmod4\). For equal signs the sum translated by \(H_0\) has dyadic component \(H_0\), and the two occurrences have total weight \(+1/2\). For unequal signs it has dyadic component \(H_0+T_0=iH_0=(-1,0)\), with total weight \(-1/2\). At the odd primes the new CRT numerator modulo \(a\) or \(b\), in denominator \(2D\), is respectively \((2/\bar\lambda)sb(1+\bar\lambda u)\) or \((2/\bar\lambda)t'a(1+\bar\lambda v)\). Norms of the signed rational factors are squares, while \(N(2/\bar\lambda)=1/2\) contributes exactly \(e\) to the combined Jacobi character. For each sign pair the odd labels run bijectively through the primitive CRT labels. This proves (3). In particular \(\mu\) is symmetric under \([-1]\). In contrast, #14 R15's translation by \(-C_0\) produces its primitive **weight-one** \(D\)-mark.

By #14 R15(1), \(\mathcal F_d=\sum_A\nu_d(A)E_1^*(z+A)=-\tfrac14\partial_z\log R_d\). Its residues give \(\operatorname{div}R_d=4\nu_d\). As \(H_0=-H_0\), taking the divisor of (1) and replacing \(A\) by \(-A\) gives \(\operatorname{div}\mathcal C=-8\mu\). This and the value \(1\) at zero prove the asserted interchange identity. They also give the exact second differential
\[
 \tfrac18\partial_z^2\log\mathcal C(z)
  =W(z)=\sum_{A,B}\nu_a(A)\nu_b(B)\wp(z+H_0+A+B)
  =-\sum_A\nu_a(A)\partial_z\mathcal F_b(z+H_0+A).
 \tag{4}
\]
The same equation holds with \(a,b\) interchanged. Here the holomorphic derivative of the completed \(E_1^*\) is \(-\wp\) on the square lattice. The archimedean center in this normalization is
\[
 W(0)=2e(2D/\Omega)^2 L(\bar\Psi,2)\ne0.
\]
To check the factor, write \(L(\bar\Psi,s)\) as one fourth of the sum over nonzero Gaussian generators, with weight \(m_u\bar u^2|u|^{-2s}\). Group the sum by the labels modulo \(2D\). Their total weight vanishes; for \(s\ge2\) near \(2\) the resulting grouped tail is dominated by \(O(|h|^{-3})\) over lattice translates \(h\). At \(s=2\) subtracting the common summand \(1/h^2\) therefore gives precisely the defining series for \((\Omega/(2D))^2\wp(\Omega t/(2D))\). Now apply (3) and #55 R2's nonvanishing. This central calculation is also a check on the dyadic character in (3).

## A rational-function identity before any evaluation or projection

Let \(\alpha=-1+2i\) be the primary associate of \(2+i\), \(\mathfrak a=(\alpha)\), \(s=\chi_D(5)=-1\). Let \(u_\alpha={}_{\mathfrak a}\theta_E^{-1}\), whose divisor is \(-5[O]+\sum_{U\in E[\alpha]}[U]\) by Kato §15.4. On the primitive \(2D\) labels define
\[
 \mathcal H(Z)=\prod_t
   \left(\frac{u_\alpha(Z+T_t)}{u_\alpha(T_t)}\right)^{m_t}.
\]
At all the denominators the odd order contains the primes of \(D\), which are prime to 5. Then
\[
 \boxed{\quad \mathcal H(Z)^4
     =\mathcal C(Z)^{5e}\,\mathcal C([\alpha]Z)^{-es}.\quad}      \tag{5}
\]
Indeed (3) and symmetry of \(\mu\) give
\(\operatorname{div}\mathcal H=2e(-5\mu+[\alpha]^*[\alpha]_*\mu)\).
The primary element \(\alpha\) fixes the dyadic character and relabels the odd quadratic weight by \(s\); hence \([\alpha]_*\mu=s\mu\). This gives equal divisors in (5); both sides equal one at zero. In particular the smoothing on the second jet is \(5W(Z)-s\alpha^2W([\alpha]Z)\). The arithmetic-center factor \(5-\Psi(\mathfrak a)=5-s\alpha^2=2-4i\) has norm 20.

## The same-depth finite Kummer class

One can choose the CRT frame for the one-sided primitive point at modulus \(\mathfrak p^n(2D)\) to be \(Z_n+T_1\). Other choices of generators relabel the full ray orbit by an invertible weight. At each depth this frame change raises the weighted unit to a unit exponent modulo N, preserving its radical field. The displayed identity (6) uses the frame just specified. Work in the full abelian marked division field over \(I\), enlarged by \(\mu_N\); the \(\mathfrak p^n\) part here uses only the one formal axis. By the CM main theorem, or the canonical CM-pair description in Kato §15.3, the conjugates of \(u_\alpha\) are evaluated at \([w]Z_n+T_t\), with simultaneous scalar-unit relabeling. The theta function itself is invariant under the four scalar units, by the uniqueness of Kato §15.4 or functoriality under CM-pair isomorphism. For \(\beta=\Psi_p^{-1}\) the complete labels carry exponents \(w^{-2}m_t\bmod N\). Indeed for any prime-to-modulus principal Gaussian generator \(h\), its homological \(\psi_1\) value is its unit correction times \(h\). Its inverse square modulo \(\mathfrak p^n\) is \(w^{-2}\epsilon_2(t)\), and the \(D\)-twist gives \((Nt/D)\). The simultaneous unit action fixes this weight. Each ray-class term has exactly four representatives in the full two-factor residue group, with no unit stabilizer. Accordingly the full-label product of the raw \(u_\alpha([w]Z_n+T_t)\), with these exponents, equals the fourth power of the physical one-sided radical \(w_n^+\) modulo \(N\)th powers.

We may normalize each \(u_\alpha(Z+T_t)\) by \(u_\alpha(T_t)\) in that product: \(\sum_{w\in(\mathbf Z/N)^\times}w^{-2}=0\bmod N\), by multiplication by any unit whose square is not \(1\bmod p\). Thus in the multiplicative Kummer quotient of the full marked field
\[
 (w_n^+)^4=\prod_w\mathcal H([w]Z_n)^{[w^{-2}]_N}.
\]
Substitute (5). Changing \(w\) to \(\alpha w\) multiplies the exponent of the resulting \(\mathcal C\)-product by \(\alpha^2\bmod\mathfrak p^n\). With \(\mathcal W_n=\prod_w\mathcal C([w]Z_n)^{[w^{-2}]_N}\) this proves
\[
 (w_n^+)^{16}=\mathcal W_n^{\,e(5-s\alpha^2)}
            \quad\bmod (\text{marked field}^{\times})^N .         \tag{6}
\]
Both exponents are units mod \(N\) for the primes under consideration. The full marked field is abelian over \(I\); [R15](R15-the-physical-robert-radical-of-the-integral-angular-kato-class.md)'s primitive translation already surjects on \(G_{I^{\rm ab}}\), so passage to the marked field cannot decrease its order \(N\). Equations (5), (6) prove (2) at every \(n\), with the same actual normalized Kato extension.

In particular some of the translated original values contributing to (2) genuinely have a nonzero \(p\)-primary Kummer component at every depth. The two rank hypotheses on the separately marked, untranslated \(R_d\) in #55 R25 control their **own** finite-character projections. Equation (6) changes both the opposite tame divisor and the formal weight from \(w^{-1}\) to \(w^{-2}\). An implication from simultaneous original Selmer excess to vanishing of this mixed projection would close the problem; it has not been proved here.

## Sources and review

The two original functions and their exact signed divisors are [#14 R15 §1](../../Astra-TwoSha-421b40c0-20261203/results/R15-original-four-character-fay-identity-and-primitive-remainder.md). The angular Kato normalization, primitive full depth and one-sided Euler removal are proved in [R15](R15-the-physical-robert-radical-of-the-integral-angular-kato-class.md). The theta function is the published Kato §15.4 unit with its stated divisor and norm normalization; all isogeny norms used here have degree prime to its smoothing ideal. The new identities (3) and (5) were independently checked from the literal signed CRT marks, the two dyadic classes, the actual rational-function divisors and normalization at zero.

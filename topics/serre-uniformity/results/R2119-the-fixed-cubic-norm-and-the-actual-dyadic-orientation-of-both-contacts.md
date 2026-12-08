# R2119 — The fixed cubic norm and the actual dyadic orientation of both contacts

Let \(d=11,19,43,67,163\), \(k=\mathbf Q(\sqrt{-d})\). Use one non-CM actual record on the five-field simultaneous branch, after the common quadratic normalization. Thus \(A/\mathbf Q\) is the fixed maximal-order CM curve with \(\Delta_A=-d^3\), and \(E\) is the actual curve with
\[
 \Delta_E=-d^{3+6h}B^{2m},\quad h\in\{0,1\},\quad
 w=d^{3h}B^m>0,\quad D=[w]=[d^hB].
\]
Here \(m\) can be the whole odd product of the attained original prime powers above 37, or a single such power as in the five-field normalization; \(B=\prod_q q^{-v_q j(E)/(2m)}\) over the genuine poles. The integral model, pair of references and positive square root \(w\) are kept fixed. The [exact simultaneous CM level](../results/R2119-the-exact-largest-simultaneous-cm-level-in-the-five-fields.md) is \(N=\gcd_{q\ {\rm pole}}(-v_qj(E))\), with \(2m\mid N\) and one actual \(E[N]\simeq A[N]\). The two signed contacts are \(C_\epsilon=c_6(E)-\epsilon wc_6(A)\). We write short models explicitly, without changing their invariant discriminants. The rational fourth roots are used only in §4.

Let \(r_1,r_2,r_3\) be the roots of \(X^3+\alpha X+\beta\) for \(A\), where \(\alpha=-c_4(A)/48,\ \beta=-c_6(A)/864\). Let \(e_i\) be the roots of the short cubic of \(E\) matched by its actual two-torsion isomorphism. The common group on the three roots is \(S_3\), by the five-field two-division theorem (also follows from inertia of order three for good supersingular \(A\) at two, and the nonsquare discriminant). Its centralizer in \(S_3\) is trivial. Thus the matching is unique. Define
\[
 \omega=\prod_{i<j}(e_i-e_j)/(r_i-r_j)=\eta w,\qquad \eta\in\{\pm1\}.
\]
A simultaneous permutation cancels in this ratio. It is rational by equivariance, and its square is the ratio of the two elliptic discriminants. It uses the same \(w\) as in \(C_\epsilon\).

## 1. Explicit fixed fields and actual norm elements

Put \(F=\mathbf Q(r_1)\) and \(K=k(A[2])=kF\), the \(S_3\)-closure over \(\mathbf Q\) and a cyclic cubic extension of \(k\). There exist unique rational \(t,z\) such that, for all three labels,
\[
       e_i=t r_i+z(r_i^2+2\alpha/3),\qquad
       \omega=t^3+\alpha t z^2+\beta z^3 .
\]
Indeed the stabilizer of \(r_1\) fixes \(e_1\); its fixed field in the common splitting field is \(F\). Both \(\operatorname{Tr}(e_1)\) and \(\operatorname{Tr}(r_1)\) are zero, while \(\operatorname{Tr}(r_1^2)=-2\alpha\). The displayed traceless basis is independent by irreducibility of the cubic. Conjugation gives the other two values, and \(e_i-e_j=(r_i-r_j)(t-zr_l)\) proves the determinant formula. Here \(z\ne0\), since \(z=0\) gives the same \(j\) as \(A\).

On this precise matching the two certificates are
\[
\begin{split}
 C_{-\eta}&=N_{F/\mathbf Q}\left(12(tr_1+\alpha z/3)\right)
          =N_{K/k}\left(12(tr_1+\alpha z/3)\right),\\[2mm]
 C_{\eta}/z&=N_{k/\mathbf Q}\left(24\alpha
     \left(t+z\left(\frac{3\beta}{2\alpha}+
                         \frac{d\sqrt{-d}}{24\alpha}\right)\right)\right).
\end{split}                                                    \tag{1}
\]
Both are nonzero. The second ratio is positive, and every inert rational prime of \(k\) has even valuation on it. The fixed cyclic cubic in the first equality enforces \(3\mid v_{\mathfrak s}(C_{-\eta})\) at every unramified degree-three prime in \(K/k\). All claims remain exact at primes dividing their displayed denominators by interpreting valuations of fractional elements.

For a direct verification write \(\beta_E=-\prod e_i\). Multiplication in the cubic gives
\[
   -\beta_E=-\beta t^3+(2\alpha^2/3)t^2z+\alpha\beta tz^2+
                    (\beta^2+2\alpha^3/27)z^3 .
\]
Use \(c_6(E)=-864\beta_E,\ 16(4\alpha^3+27\beta^2)=d^3\), and \(N_{F/\mathbf Q}(u+tr_1)=u^3+\alpha t^2u-\beta t^3\). In particular \(1728=12^3,\ 1728\alpha^2/3=(24\alpha)^2\). These constants refer to the stated short \(x\)-coordinates. Isomorphic coordinate scalings alter the two \(C\)'s by a common rational sixth power.

## 2. Even valuations do not hide a degree-three constituent

At every rational \(s\nmid6dB\,c_4(A)c_6(A)\) with \(s\mid C_\epsilon\), reduction of the short models is smooth and their \(j\)'s are equal with neither equal to 0 or 1728. Write \(v=c_4(E)/c_4(A)\) in \(\mathbf F_s^\times\). The invariant identity \(c_4(E)^3-w^2c_4(A)^3=C_+C_-\) gives \(v^3=w^2\). Then \(u=w/v\) satisfies \(u^3=w,\ u^2=v\). The short twist is given by \(e_i=(\epsilon u)r_{\sigma(i)}\) over \(\overline{\mathbf F}_s\) for a uniquely determined \(\sigma\in S_3\). Specialization of the common labeled étale two-torsion is legitimate at this place. Multiplying differences gives
\[
                         \operatorname{sgn}(\sigma)=\epsilon\eta.
\]
Frobenius commutes with \(\sigma\) on the three reference roots because both matchings, the rational two-marking and the reduction scalar, are defined over \(\mathbf F_s\). In particular at a prime of \(C_{-\eta}\) the permutation \(\sigma\) is a transposition. Its centralizer contains just that transposition and the identity. If \(s\) splits in \(k\), the reference Frobenius is even, so it is identity. Consequently
\[
 s\mid C_{-\eta},\ s\text{ split in }k
           \quad\Longrightarrow\quad A[2]\subset A(\mathbf F_s)
\]
under the displayed good-prime hypotheses. This holds for **every** valuation of the contact, even or odd, and for either local twist sign. If \(s\) is inert, its square acts trivially on the three roots. Thus in either case every prime of \(k\) above such a divisor of \(C_{-\eta}\) splits in \(K/k\). It is not necessary to assume that the quaternion class ramifies at \(s\) to obtain this.

There is a converse constraint on the other slot at inert \(s\). The reference Frobenius is a transposition; if \(\epsilon=\eta\), the commuting permutation \(\sigma\) is even and hence identity. At the fixed point of the Frobenius and also at both quadratic-conjugate points, the actual marked root individually equals \(\epsilon u r_i\). Subtracting this scalar identity from \(e_i=t r_i+z(r_i^2+2\alpha/3)\) yields \(z\equiv0\bmod s\) and \(t\equiv\epsilon u\bmod s\). Here \(t,z\) are \(s\)-integral: the evaluation matrix on the three roots for \(1,r,r^2\) has discriminant a unit at \(s\), and all \(e_i\) are integral. More precisely, (1) gives \(v_s(C_\eta)=v_s(z)\) at every inert \(s\) under the good-prime hypotheses, even when the valuation is greater than one. Indeed the quadratic coefficient \(3\beta/(2\alpha)+d\sqrt{-d}/(24\alpha)\) has unit imaginary coefficient there. If its linear expression had a zero in \(\mathbf F_{s^2}\) then \(t,z\) would both vanish modulo \(s\), contradicting \(\omega\) a unit. The factor \(24\alpha\) is a unit there as well.

## 3. The extra dyadic factor at the shallow signed contact

Now suppose \(2\Vert N\), and \(s\) splits in \(k\) at a contact on side \(-\eta\) under §2. Assume the local comparing twist is nonsquare, equivalently \((-\eta D/s)=-1\), since \([u]=[w]\) locally. The good traces are then \(a_s(E)=-a_s(A)\). Their common linear \(N\)-module and \(s\nmid N\) imply \(N/2\mid a_s(A)\); here \(s\nmid N\) also follows from the inertness of every prime factor of \(N\). By §2 the full two-torsion is rational, so \(a_s(A)\equiv s+1\bmod4\). Therefore
\[
       N\mid a_s(A),\qquad
       s=3\bmod4\ \Longrightarrow\ 2N\mid a_s(A).
\]
At \(s=1\bmod4\) the two-valuation of the trace is exactly one. Since \(A\) is ordinary, its noninteger Frobenius \(\pi\in\mathcal O_k\) has nonzero trace. The condition that \(\pi\) is identity on \(A[2]\) gives \(\pi=1+2\theta\in\mathbf Z[\sqrt{-d}]\). Write \(\pi=x+y\sqrt{-d}\), so \(x,y\) have opposite parity, \(a_s=2x\), \(s=x^2+dy^2\), and \(y\ne0\). Consequently \(s\ge N^2/4+d\), strengthened to \(s\ge N^2+d\) at \(s=3\bmod4\). This consumes the actual two-marking even though a wrong twist alone has identical mod-two character.

The signed norm also works at the small ordinary place omitted from the étale short-coordinate argument. If \(d=11\), then 3 splits in \(k\); \(A\) is ordinary there and \(a_3(A)=\pm1\) since the CM norm equation is \(12=1+11\). Good reduction and \(a_3(A)\) odd imply that mod-two Frobenius is a three-cycle, so \(K/k\) is inert at both primes over 3. The fixed norm in (1) gives \(3\mid v_3(C_{-\eta})\). In the specified normalization \(E,A\) have good reduction at 3 and the original \(p>37\) identifies their integer traces there by Hasse. For any integral model with ordinary reduction in characteristic 3 we have \(a_3\equiv b_2\bmod3\) and \(c_6\equiv-b_2^3\bmod3\). The first identity follows by counting points on the completed-square cubic: its quadratic coefficient is \(b_2/4\), and the sum of its values mod 3 is \(-b_2/4\). Hence \(c_6(E)\equiv c_6(A)\not\equiv0\bmod3\). The unique contact sign divisible by 3 is \(\epsilon\equiv w\bmod3\); \(w\) is a unit here. If \(-\eta=\epsilon\), its contact has valuation a positive multiple of three, in particular \(c_6(E)\equiv\epsilon w c_6(A)\bmod27\). A valuation congruent to one or two modulo three on that observed contact instead gives \(\eta=\epsilon\). This calculation requires the actual normalized model at 3.

## 4. Automatic sign at a true level four

When \(4\mid N\), the sign is already fixed by earlier two-to-four torsion results:
\[
                                  \eta=(-1)^h .
\]
In particular a putative branch with the opposite orientation at level four supplies no additional exclusion. Here is the normalization argument. A symplectic level-four isomorphism makes the oriented ratio \(\omega\) a rational square by the functorial fourth-root and square-to-level-two identity of [Fukuda–Yoshikawa, Corollary 4.5, Remark 4.9 and Theorem 5.1](https://arxiv.org/abs/1503.06449); see the general torsor argument in [the earlier oriented discriminant result, §1](../results/R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md). If the multiplier is three, use the rational isogeny \(A\to A^{(-d)}\) descended from multiplication by \(\sqrt{-d}\) over \(k\). Both the twist identification and \(\sqrt{-d}\) are negated by conjugation, hence their composite descends. It has degree \(d=3\bmod4\) and changes the multiplier to one. Since \(\sqrt{-d}=1\bmod2\mathcal O_k\), the new matched short roots are exactly \((-d)r_i\), so the oriented ratio becomes \(\omega/(-d)^3\). Thus \([\omega]\) is either \(1\) or \([-d]\). Every exponent in \(B\) is even when \(4\mid N\) and \(m\) is odd; hence \([w]=[d^h]\). Independence of the rational square classes \([-1],[d]\) gives the asserted sign.

For completeness the local conjugator gives the same assignment. At a wrong split contact with \(4\mid N\), the two Frobenius matrices are conjugate modulo four after changing sign. In the unramified Cartan \(\mathcal O_k/4\), trace zero modulo two first forces \(\pi=1\bmod2\), as the only trace-zero unit of \(\mathbf F_4\) is 1. Write \(\pi=1+2Z\). Any conjugator to \(-\pi\) sends \(Z\bmod2\) to \(1+Z\bmod2\). It follows that \(Z\) is a nonscalar element of \(\mathbf F_4\); the conjugator normalizes this field, acts nontrivially on it and is a transposition in \(S_3\). Its reduction on the two-roots is the comparison of the original marking with the quadratic twist isomorphism in §2 (the geometric twist identifies Frobenius with its negative). Accordingly \(\epsilon=-\eta\). With \(\eta=(-1)^h\), this agrees with \([D]=[d^h]\) on \(k\): the other slot already has square local twist at every split place. No level-four sign is added to the count by this check.

The two explicit norm elements and the permutation constraints apply whenever the genuine two-marking and the displayed \(S_3\) reference are given. In particular a curve already supplied by the symplectic six-level family has those structural identities before any additional comparison at \(p>37\). The shallow trace divisibility uses the original linear comparison, and the exact local congruence at three uses its good-trace consequence.

## Root review and dependency boundary

The frozen source is blob `b1a3ab79ee75434a9877dfdc0086a973ac1d5a18`, 12,076 characters. Root and height_recover independently read the entire text. Root independently expanded the product of the three actual roots and both field norms: the constants 1728=12 cubed and 1728 alpha squared/3=(24 alpha) squared agree, and the discriminant identity supplies precisely the remaining term in the quadratic norm. The proof uses the unique original S3 matching throughout, so the transposition and Frobenius-centralizer statements retain the same root labels at every place.

The small-place calculation for d=11 was separately checked by reducing the completed-square cubic modulo three. It supplies the stated c6 congruence and the genuine positive multiple-of-three contact valuation; it is not an extension of the prime-to-six étale-coordinate argument to a place where that argument fails. At level four, the sign is already forced by the registered oriented-discriminant theorem and the rational degree-d twist isogeny. That automatic sign is explicitly not a new exclusion. The new shallow-contact consumer is the extra complete dyadic factor in the trace when only 2 divides N, with the additional factor at primes congruent to three modulo four.

The two norm certificates themselves already hold on genuinely two-marked curves, including the established six-level families. They supply exact fields, elements and labeled contact conditions, not an obstruction that is automatically nontrivial on every input. For an actual nonzero contact quaternion class on genuine six-level curves and its precise local depths, see [the four-family calibration](./R2119-nonzero-contact-brauer-classes-on-four-genuine-level-six-families.md). The absolute original exceptional-prime bound is not proved by these identities.

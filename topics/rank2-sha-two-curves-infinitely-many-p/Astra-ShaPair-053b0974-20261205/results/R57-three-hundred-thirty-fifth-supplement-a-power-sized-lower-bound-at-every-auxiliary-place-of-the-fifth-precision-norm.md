# A power-sized lower bound at every auxiliary place of the fifth-precision norm

R57 Supplement 335. In R329 keep the positive rational number \(z_d=(Z_{32}/Z_1)^{1/4}\) of the fifth-precision norm comparison for \(E_d,\ d=137,219\). An auxiliary place in this statement means a rational prime \(\ell\ne p,\ \ell\equiv3\bmod4\), at which \(e=|v_\ell z_d|\) is odd. For \(p=-1\bmod 28\) the dyadic norm condition proved there shows that an odd \(v_p z_d\) forces at least one such auxiliary place. We use its two exact restrictions
\[
   \ell\nmid p+1,\quad \ell^e=-1\bmod p(p+1), \qquad
   \ell^e=p^2+p-1\bmod p(p^2-1)\quad\hbox{if }\ell\nmid p^2-1. \tag{1}
\]
They follow from the norms through \(\mathbf Q(\sqrt p)\), the fixed field of exponent \(p\) on \(\mathbf Q(\mu_{p^2-1})\), and the conjugation-fixed subfield of \(\mathbf Q(i,\mu_p)\). The condition \(7\mid p+1\) supplied the full dyadic norm from \(\mathbf Q_2(i)\) at every place in that proof.

Fix \(0<\alpha<5/12\) and \(\epsilon>0\). In each sufficiently large interval \((X,2X]\) there are
\[
                          \gg X^{1-\alpha-\epsilon}/\log X
\]
study primes \(p\) with the following simultaneous property for both curves. At **every** auxiliary place above, with no upper restriction on \(e\),
\[
       \ell\nmid p(p^2-1),\qquad \ell\gg p^\alpha,\qquad
       \ell^e\equiv p^2+p-1\bmod p(p^2-1),\qquad \ell^e\gg p^3\log p. \tag{2}
\]
One may require any fixed coprime odd-modulus progression on \(p\) compatible with \(p=-1\bmod7\). In particular this includes the common quaternionic study ray \(p\equiv7\bmod8,\ (137/p)=(219/p)=-1\), by taking \(p\equiv-1\bmod3\) and nonsquare residues at 137 and 73. All auxiliary primes eventually lie outside any fixed set. No representation of \(p-1\) by a quadratic form is assumed.

**Excluding divisors of \(p-1\).** Write \(Q=2^k\) and first prescribe \(p\equiv Q-1\bmod 2Q\), so \(v_2(p+1)=k\). The odd exponent \(e\) makes raising to \(e\) an automorphism on the 2-group \((\mathbf Z/Q)^\times\). Equation (1) gives \(\ell\equiv-1\bmod Q\). If \(\ell\mid p-1\), its cofactor \(t=(p-1)/\ell\) is \(2\bmod Q\). The case \(t=2\) is impossible since it would give \(v_2(\ell+1)=k-1\). Thus
\[
             p-1=(Q a-1)(Q b+2),\qquad a,b\ge1,\quad ab\ll X/Q^2 .
\]
There are \(O(X\log X/Q^2)\) candidate pairs in \((X,2X]\), even allowing composite first factors and composite \(p\). The same upper bound works when a larger power of two is prescribed with its exact valuation.

This already removes the shifted-sum-of-squares condition by an elementary divisor count and the classical Siegel–Walfisz theorem. For example choose \(Q\asymp (\log X)^B,\ B>2\), include the fixed odd study congruences and use Siegel–Walfisz to count \(\gg X/(Q\log X)\) primes. All but \(o(X/(Q\log X))\) of the progression satisfy the full CRT in (1) at every auxiliary place, and \(\ell\ge Q-1\). With \(Q\asymp X^\alpha\) and the same fixed odd part of the modulus, (3.2) of Thorner–Zaman gives the identical argument with \(\ell\gg p^\alpha\), preserving \(\gg X^{1-\alpha}/\log X\) primes. The remaining construction strengthens the size of the prime power itself.

**Eliminating consecutive representatives of the CRT class.** Let \(D\) be a fixed odd modulus incorporating 3, 7 and all required odd constraints, with the indicated reduced residue selected by CRT. For \(j\ge0\) write
\[
             f_j(x)=x^2+x-1+jx(x^2-1).
\]
Choose integers \(T_0,T_1\ge4\) divisible by 4 and by every prime of \(D\) other than 3, with \(T_0=0,\ T_1=1\bmod3\). Their values \(f_j(T_i)\) are prime to \(2D T_i\). Indeed they are \(-1\bmod T_i\), and at 3 they are respectively \(-1,+1\). In both cases they are \(3\bmod4\). For \(J\ge1\) define \(M_i=\operatorname{lcm}_{0\le j<J} f_j(T_i)^2\). The linear growth in \(j\) gives
\[
                 \log(M_0M_1)\le C_D J \tag{3}
\]
for a constant fixed by these two integers: each least common multiple divides the square of \(\operatorname{lcm}(1,\ldots,\lceil C'J\rceil)\), to which the elementary Chebyshev upper bound applies.

Imposing \(p\equiv T_i\bmod M_i\) forces every \(f_j(p)\), \(j<J\), to have the same valuation as \(f_j(T_i)\) at every prime of \(f_j(T_i)\). Since \(f_j(p)>f_j(T_i)>1\), this precludes a prime power. It is enough to retain just one such prime at each \(j\). In particular, for any designated \(b>3\) prime one can delete the entire \(b\)-part from a suitable \(M_i\) without losing any of these conclusions. Choose \(i\) such that \(f_j(T_i)\bmod3\) differs from \(b\bmod3\). None of these integers can equal \(b^a\): its residue \(3\bmod4\) would force \(a\) odd, incompatible with the two residues modulo 3. At least one remaining prime divisor of each \(f_j(T_i)\) now has its valuation fixed. This choice addresses uniformity of the prime count when the odd part of the desired modulus grows.

**Uniform study-prime count.** We give the details for \(Q=2^{\lfloor\alpha\log_2 X\rfloor}\) and \(J=\lfloor c\log X\rfloor\), with \(c>0\) a sufficiently small fixed constant. Start with \(q_0=2QD M_0 M_1\). By the zero-free region used in Thorner–Zaman §1, at most one primitive real character of conductor dividing \(q_0\) can have the exceptional zero in their range \(\beta\ge1-1/(13\log(3q_0))\). Real primitive conductors supported on primes of \(2D\) form a finite set because fundamental discriminants have bounded valuations at all primes. Their \(L\)-functions are nonzero at one and hence, for sufficiently large \(X\), none contributes such a zero. If the exceptional character is present, choose any prime \(b\mid{\rm cond}(\chi)\) outside \(2D\), choose \(i\) as above and remove the full \(b\)-part from \(M_i\). Otherwise choose \(M_0\) unchanged. Call the resulting odd integer \(M'\).

Enlarge the 2-part of \(2QDM'\) until the modulus \(q=2Q'DM'\), \(Q'\ge Q\) a power of two, lies in \([q_0,2q_0)\). The set of possible primitive real characters for \(q\) is a subset of that for \(q_0\), since the 2-part of any primitive real character has conductor at most 8. An imprimitive real character introduces no new zero near 1 from its removed Euler factors. The exceptional range for \(q\) is contained in that for \(q_0\), and its one possible conductor was excluded. Therefore this actual modulus has no exceptional zero. Prescribe the class \(p\equiv Q'-1\bmod 2Q'\), the fixed class modulo \(D\), and \(p\equiv T_i\bmod M'\). These are compatible, and the resulting residue is a unit.

Write \(d(q)={\rm rad}(q)\). By (3), for a fixed \(C\) and large \(X\),
\[
 q\ll X^{\alpha+Cc},\qquad \log d(q)\le Cc\log X .
\]
Choose a fixed \(\eta>0\) with \(1-\alpha>7/12+2\eta\), and then \(c\) small enough that \(\alpha+Cc<5/12-\eta\), \(Cc<\min(\epsilon,\alpha)/2\). Use J. Thorner and A. Zaman, *Refinements to the prime number theorem for arithmetic progressions*, Math. Z. 306 (2024), article 54, Corollary 3.1, with \(x=2X,h=X,\lambda=1,\theta=7/12\). Here \(h/\varphi(q)\ge (2X)^{7/12+\eta}\). In its relative error bound the denominator in the exponential is
\[
 \log d(q)+O((\log(2q))^{3/4}(\log\log(3q))^{3/4}
                  +(\log X)^{3/7}(\log\log X)^{3/7}).
\]
Thus the relative error is at most \(1/2\) for large \(X\) on reducing \(c\) further in terms of the absolute constants at \(\eta\). This gives \(\gg X/(q\log X)\) primes in the selected progression. The previous factor-pair count is \(O(X\log X/Q^2)=o(X/(q\log X))\). Removing it and the finitely many fixed exceptions leaves the claimed number.

For every surviving \(p\), every auxiliary place satisfies the unrestricted CRT in (1). The least positive representative is \(f_0(p)=p^2+p-1\), below its modulus \(p(p^2-1)\). Since none of the next representatives \(f_j(p),\ 0\le j<J\), is a prime power, necessarily \(\ell^e\ge f_J(p)\gg p^3\log p\). Also \(\ell\ge Q'-1\gg p^\alpha\). This proves (2). Source: https://doi.org/10.1007/s00209-023-03414-3 (author version https://arxiv.org/pdf/2108.10878, §3.1).

All counts concern the original study primes \(p\); the existence of auxiliary \(\ell\) is still conditional on the indicated odd fifth-precision norm valuation. The conclusions admit large moving auxiliary prime powers on the right of the required norm. They do not by themselves force a bound on either original usual Tate–Shafarevich group.

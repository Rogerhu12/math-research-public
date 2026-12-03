# R31 supplement. One absolute cycle on X0(32) for the two original quadratic Hall moments

**已证明（中间结果）。**

Use the same good inert auxiliary \(q\equiv3\bmod4\), ordinary study prime \(p\mid q-1\), and \(p\)-quotient \(P\) of \(\mathbf F_q^\times\) as in [the original cyclotomic Hall–Mazur–Tate identity](R31-the-original-cyclotomic-robert-projection-and-mazur-tate.md). Put \(A=137\cdot219\), \(D_1=137,D_2=-219\), \(t_i=|D_i|\), \(\eta_i=(D_i/\cdot)\). These two primitive quadratic characters of odd coprime conductors have signs \(\epsilon_1=+1,\epsilon_2=-1\). The twist of \(E_1:y^2=x^3-x\) by \(D_i\) is the actual \(y^2=x^3-D_i^2x\) in both cases.

Choose \(g=[Nr]\) as in the Hall identity and use \(\operatorname{ind}\) for the corresponding log to \(\mathbf F_p\). Define the single class
\[
 C_{q,p}=\sum_{a\in(\mathbf Z/Aq)^\times}(\eta_1(a)+\eta_2(a))
             {\operatorname{ind}(a)\choose2}\{\infty,a/(Aq)\}
                    \in H_1(X_0(32)(\mathbf C),\mathbf F_p).                  \tag{1}
\]
Every endpoint \(a/(Aq)\) represents the same cusp \(0\), since \((Aq,32)=1\). Each quadratic-character sum on the prime-to-\(q\) CRT factor vanishes while the \(q\) coordinate stays fixed. Hence each of the two summands \(C_i\) is itself an absolute class. Conjugation on the paths replaces \(a\) by \(-a\). The \(P\) coordinate stays fixed; hence \(C_1,C_2\) are the opposite eigenspace components.

Working outside fixed prime exceptions, one has
\[
 C_{q,p}\ne0\quad\Longleftrightarrow\quad B_{137,q,2}\not\equiv0\bmod p
                   \ \text{or}\ B_{219,q,2}\not\equiv0\bmod p.                 \tag{2}
\]
In particular this certifies that one of the two original usual \(\Sha[p^\infty]\) is zero. Infinitude of the successful study primes is not proved.

## The exact common-conductor comparison

Let \(\Theta_{1,Aq}\) be the classical \(E_1\) Mazur–Tate element using its rational symbols of both signs; the imaginary period convention includes \(i\). Push down by the ring map \(\operatorname{pr}_i([a])=\eta_i(a)[a\bmod q]\). Write \(\sigma_r=[r\bmod q]\). Then
\[
 \operatorname{pr}_i(\Theta_{1,Aq})
 =\prod_{r\mid A/t_i}
     \bigl(a_r(E_1)-\eta_i(r)(\sigma_r+\sigma_r^{-1})\bigr)\,
 \eta_i(q)\tau_{t_i}(\eta_i)
      \frac{\Omega_{d_i}^+}{\Omega_1^{\epsilon_i}}\,[t_i]\;\Theta_{d_i,q}.    \tag{3}
\]
Indeed at \(t_iq\) and each nontrivial \(\chi\) on \(P\), \(\eta_i\chi\) is primitive and \(\tau_{t_iq}(\eta_i\chi)=\eta_i(q)\chi(t_i)\tau_{t_i}(\eta_i)\tau_q(\chi)\). Birch–Stevens and \(L(E_1\otimes\eta_i\bar\chi,1)=L(E_{d_i}\otimes\bar\chi,1)\) give the identity there. At the trivial \(P\)-character the Mazur–Tate norm relation gives zero from \(L(E_{d_i},1)=0\). Character separation proves the exact group-ring formula at \(t_iq\). Applying the norm formula successively at the remaining primes gives all the displayed Euler factors. For these normalization and norm formulas see Bullach–Honnor, *On the refined ‘Birch–Swinnerton-Dyer type’ conjectures of Mazur and Tate*, Remark (2.3)(c), Prop. (2.4), Remark (2.5), https://dominikbullach.github.io/MazurTate.pdf .

Their augmentations are \(a_r(E_1)-2\eta_i(r)\). For \(i=1\) the extra primes are 3,73 with \(a_3=0,|a_{73}|=6\); for \(i=2\) the extra prime is 137 with \(|a_{137}|=22\), by \(73=3^2+8^2,\ 137=11^2+4^2\) and the primary Gaussian Frobenius. Thus the factors are units outside a fixed finite set. The Gauss sum and period ratio are fixed nonzero algebraic factors; in the square lattice \(\Omega_1^-/(i\beta)\) and \(\sqrt{d_i}\Omega_{d_i}^+/\beta\) are nonzero rational constants. Using the negative odd discriminant for 219 avoids adding the repeated bad prime 2 to the common conductor.

Both original \(\bar\Theta_{d_i,q}\) lie in \(I^2\) by their exact functional equation and vanishing augmentation. Thus on \(I^2/I^3\) the factors in (3) act only by their nonzero augmentations. By the binomial expansion in \(g-1\) the indicated coefficient on the left equals the normalized period pairing against \(C_i\); opposite parity cancels between \(a\) and \(-a\). For \(X_0(32)\), the index is \(32(1+1/2)=48\), the number of cusps is \(1+1+2+2+1+1=8\), and there are no elliptic fixed points of order two or three. The modular genus formula gives \(1+48/12-8/2=1\). Its unique normalized weight-two eigenform is the CM form of \(E_1\); the modular parametrization \(\phi:X_0(32)\to E_1\), with origin the rational cusp, is an isogeny. Away from its fixed degree and the period-normalization constants the pairing on each of the one-dimensional sign lines is nonzero. This proves (2) by the original cyclotomic Hall identity.

Equivalently replace (1) by the actual point
\[
 P_{q,p}=\tfrac1p\int_C\phi^*\omega_1\pmod{\Lambda_1}\in E_1[p].
\]
An integral absolute lift \(C\) is obtained by using integer lifts of the binomial weights depending only on \(a\bmod q\); the same exact CRT sums cancel each boundary. Replacing it by another absolute lift changes the quotient integral by a period. This is the point of the fixed elliptic curve associated to the period lattice modulo \(p\); away from the isogeny degree its nonvanishing is equivalent to (1). No Frobenius formula for this point is assumed.

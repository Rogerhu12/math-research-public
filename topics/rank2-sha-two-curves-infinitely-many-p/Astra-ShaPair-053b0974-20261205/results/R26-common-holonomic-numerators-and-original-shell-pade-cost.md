# R26. Common holonomic numerators and the genuine two-row Pade minor cost

**Proved intermediate result.** We give the complete fixed differential systems, prove a zero estimate for the actual two numerator functions, and determine the denominator growth of the same original coefficient prefix and its two-row minors. This cost is unconditional: it is not extra divisibility forced by an infinite usual primary group. Neither the infinitude goal nor finiteness of the full Sha group is proved.

The original local conditions and complete old marking lists are those of R6, R8, R22 and R25 in this session. R25 was committed in e64aa7e06a37f02e8dc83506fa35c2bcc09072d9; the R22 primitive and projected-pole comparison was completed in 007c66d019ed0a7959b919341669bf924835e616.


For \(d=137,219\) let \(b_d(t)={\bf D}_{d,\sigma}(0,0,0,t)\) be the actual three-zero slice with the slot assignment of the [R22 supplement](R22-supplement-first-shell-residues-of-the-complete-fixed-germs.md). The old Frobenius action \(\sigma\) may be any of the fixed branches for the respective row. We determine the whole numerator \(Z^2b_d\), its two parts under fourth-root rotation, and the order and pole set of a common differential system. Its values and first derivatives on the genuine first connected shell give the original negative moments. The zero estimate below concerns actual simultaneous Hermite–Padé forms built from these same functions.

## The complete numerator

On \(E:y^2=x^3-x\) put \(t=-x/y,\ s=\sqrt{1+4t^4}\) with \(s(O)=1\), \(a=1/s,\ w=t^4=(s^2-1)/4,\ x=(1+s)/(2t^2)\), and \(q=y/x,\ u=Dq\), where \(D=d/\omega_E,\ \omega_E=dx/(2y)=dt/s\). Let \(Z=\int_O^P\omega_E\). Define
\[
 f_d^0(P)=\tfrac14\sum_{\epsilon\in\mu_4} f_d([\epsilon]P),\quad
 K_d=\int_O^P f_d^0\omega_E,\qquad J_d=\int_O^P K_d\omega_E .
\]
All primitives have zero constant. R8 gives \(f_d=D\log R_d=2\sum_Q\gamma_Q q(Q+P)\) and \(f_d(O)=0\). For \(c_Q=q(\sigma Q)\) set
\[
 A_d(P)=\sum_Q\frac{\gamma_Q}{8}
 \left[-3q(Q+P)^3-3c_Qq(Q+P)^2-21c_Q^2q(Q+P)+19c_Q^3\right].
\]
Then the complete identity is
\[
 b_d(t)=\frac a4(x-Z^{-2})J_d-\frac a{12}Z^2A_d(P),\qquad
 G_d:=Z^2 b_d/a=(xZ^2-1)J_d/4-Z^4A_d/12 .                          \tag{1}
\]
Indeed, in R22 (4) the inner \(\mathfrak T\) vanishes at zero, while \({\bf a}={\bf b}=1,\ {\bf w}=0,\ {\bf e}=q-c\). Its second term is \(H I^3 A_3(u/2)\) with the full marking. After one invariant integration the marked sector becomes \(f_d^0/4\), since \(\sum_Q\gamma_Q u(Q+P)=Df_d(P)/2\) and the initial value of \(f_d^0\) is zero. The outer endpoint is \(-aZ^2 A_d/12\). Before collecting its coefficients the endpoint input is
\(-(q-c)^3/8+3q^2(q-c)/4-Du/2-9c^2(q-c)/4\), and \(Du=2q^3\). This proves (1) including its regular endpoint.

The map \(P\mapsto T_0-P\), \(T_0=(0,0)\), fixes \(t\) and negates \(s\). It negates \(f_d^0\), by evenness of \(f_d\), the sign of \(q\) under translation by \(T_0\), and commutation with fourth roots of unity. Thus \(r_d(w)=f_d^0/s\) is rational in \(w=t^4\), over the fixed marking field. More explicitly \(R_d(P)\) is a rational function \(R_d(t)\) by the minimum Robert construction in [#17 R6 (3)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md), and
\[
 K_d(t)=\tfrac14\sum_{\epsilon\in\mu_4}\epsilon^{-1}
                 \log R_d(\epsilon t),\qquad K'_d(t)=r_d(t^4).        \tag{2}
\]
Consequently all poles of the rational differential \(r_d(t^4)dt\) are simple. They lie in the fourth-root orbits of the true old zeros and poles. There is at least one pole for each \(d\): a rational differential \(d\log\) combination without poles on \(\mathbf P^1_t\) is zero, whereas \(D^4 f_d^0(O)=D^4 f_d(O)\ne0\) by the two-column calculation following [R19 (8)](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md). The two polar sets are disjoint. Their lifts to \(E\) have primitive odd part of order \(d\), because the original norm Jacobi sign is nonzero exactly on units at the odd conductor. Negation, fourth-root rotation and translation by \(T_0\) preserve this odd order.

Put \(U=Z/t,\ V_d=K_d/t,\ W_d=J_d/t^2,\ c=s/(2(s^2-1))\). These are invariant under \([i]\), and \(c=(dt/ds)/t\). In the coordinate \(s\) they satisfy
\[
 U'=c(1/s-U),\qquad
 V_d'=c\big(r_d((s^2-1)/4)-V_d\big),\qquad
 W_d'=c(V_d/s-2W_d).                                                   \tag{3}
\]
Here primes denote \(d/ds\). Take the following seventeen entries for both curves together:
\[
  U^j\ (0\le j\le4),\qquad U^j V_d,\ U^jW_d\ (0\le j\le2).
                                                                        \tag{4}
\]
Their rational first-order system follows without elimination. For \(j\) in the indicated ranges, with the \(jU^{-1}\) terms interpreted as zero for \(j=0\), it reads
\[
 \begin{aligned}
 (U^j)'&=-jcU^j+(jc/s)U^{j-1},\\
 (U^jV_d)'&=-(j+1)cU^jV_d+(jc/s)U^{j-1}V_d+c r_d(w) U^j,\\
 (U^jW_d)'&=-(j+2)cU^jW_d+(jc/s)U^{j-1}W_d+(c/s)U^jV_d .
 \end{aligned}
\]
It is Fuchsian. The only possible finite poles are \(s=\pm1\) and the fixed images of the old logarithmic poles. The map \(s\mapsto w\) has no ramification at an old logarithmic pole: \(s=0\) lifts to dyadic points of order four, disjoint from the old divisors. There is no pole of \(r_d\) at either point over \(w=0\) or at infinity; the latter lifts to the two dyadic points with \(x=\pm1\), where the original rational units are regular and nonzero. All entries at \(s=\infty\) are \(O(1/s)\). The matrix also gives elementary coefficient bounds: in \(t\), the algebraic inputs are integral power series after a fixed rescaling (allowing fixed Laurent shifts). Each invariant integration introduces at most one factor of \(\operatorname{lcm}(1,\ldots,n+C)\) in the common denominator through degree \(n\). Products use at most four such integrations; the functions in (4) and the numerator in (1) therefore have, after fixed rescaling, an exponential bound on all conjugate coefficients and a common denominator dividing \(C_1^{n+1}\operatorname{lcm}(1,\ldots,n+C_2)^4\) through \(t\)-degree \(n\). This follows directly from the power-series products and the integrals with \(a=1/s\), using the coefficient bound on a smaller complex disk. For the invariant \(w\)-series take \(n=4j+O(1)\); the change \(w=(s^2-1)/4\) at \(s=1\) has algebraic integral coefficients after a fixed rescaling. These are G-functions in their regular expansion coordinates.

To give the exact outputs, note that \(A_d(-P)=A_d(P)\), since \(Q\mapsto T_0-Q\) preserves the marking and \(c_Q\). Write \(A_d=A_{d,0}+A_{d,2}\), with \(A_{d,k}=\tfrac14\sum_\epsilon\epsilon^{-k}A_d([\epsilon]P)\). Then \(A_{d,0}\) and \(B_{d,2}=t^2 A_{d,2}\) belong to the rational field of \(E/\mu_4\), namely the \(s\)-line. With \(b_d^0=\tfrac14\sum_\epsilon b_d(\epsilon t)\), equations (1) and (3) give
\[
 \begin{split}
 U^2 b_d^0&=\frac1{4s}\left(\tfrac{1+s}{2}U^2-1\right)W_d
                           -\frac1{12s}U^4B_{d,2},\\
 U^2 (b_d-b_d^0)&=-\frac{t^2}{12s}U^4 A_{d,0}.                       \tag{5}
 \end{split}
\]
In particular the first output retains the complete endpoint in the sector of the R25 coefficients \(b_{p^h-1}\). The second gives the entire other sector. Thus the single rank-seventeen system over the rational \(s\)-line supplies both full numerators after the stated algebraic prefactors. Equivalently (1) uses a rank-seventeen system over the elliptic function field, or at most rank thirty-four on the \(t\)-line by restriction of scalars. Its smaller subsystem \((1,V_{137},V_{219},W_{137},W_{219})\) has rank five and gives the two torsion probes below.

## Independence and a zero estimate on the original rows

The following seventeen functions on the universal cover away from the old poles are independent over \(\mathbf C(E)\):
\[
 {\cal B}=\{Z^j:0\le j\le4\}
          \ \cup\ \{Z^jK_d,Z^jJ_d:0\le j\le2,\ d=137,219\}.           \tag{6}
\]
To prove this, a putative relation has the form \(A(Z)+\sum_d(B_d(Z)K_d+C_d(Z)J_d)=0\) with polynomials over \(\mathbf C(E)\). On the universal abelian coordinate plane write \(z=Z\). At a lift \(z_Q\) of one old simple pole of \(dK_d\), take a loop around it and return to the initial germ. The other logarithm, its primitive, \(Z\) and the elliptic coefficients return unchanged. The increments of \(K_d,J_d\) are \(b\ne0\) and \(b(z-z_Q)\). Indeed, locally \(K_d=(b/(2\pi i))\log(z-z_Q)+\) a holomorphic function; integrating against \(dz\) gives exactly this increment of \(J_d\), including its constant. Thus \(B_d(Z)+(Z-z_Q)C_d(Z)=0\). Loop now around the different lift \(z_Q+\lambda\), for a nonzero period \(\lambda\); the local calculation has the same residue and the new center. Subtraction forces \(C_d(Z)=B_d(Z)=0\). Use a pole exclusive to the other row in exactly this argument. Finally \(Z\) is transcendental over \(\mathbf C(E)\), since its translates \(Z+n\lambda\) give infinitely many values over a regular point of any purported nonzero polynomial. This proves (6). Multiplying its members by their powers of \(t^{-1}\) gives independence of (4) over \(\mathbf C(s)\) as well.

Take polynomials \(P_0,P_{137},P_{219}\) of degree at most \(N\) and set
\[
 L=P_0(s)U^2+\sum_d P_d(s)\,U^2 b_d^0 .                                 \tag{7}
\]
A nonzero triple gives \(L\ne0\): in (5) each \(W_d\) contributes its own nonzero \(U^2W_d\) coefficient, and then \(P_0U^2\) remains. We give a bound \(\operatorname{ord}_{s=1}L\le17N+C\) with a specified fixed divisor cost. In the basis (6), let \(D_0\) be the coefficientwise maximum of the pole divisors of the three fixed coefficient vectors of (7), including zero as the minimum pole bound. Let \(S\) be the union of its support with that of \((s)_\infty\) and \((f_d^0)_\infty\) for the two rows, and put \(D_*=D_0+16\sum_{P\in S}[P]\). These divisors are explicitly determined by (1),(2),(5). They may be enlarged by union over the finite old actions.

Order (6) by increasing integration length, assigning \(Z,K_d\) length one and \(J_d\) length two, and breaking ties arbitrarily. The operator \(D\) on monomials strictly lowers this order, since \(D Z=1,\ D K_d=f_d^0,\ D J_d=K_d\). For a row of elliptic coefficients, its differentiation also differentiates each coefficient. Identify a row with its evaluation on (6) by independence. Let \(r\) be the dimension over \(\mathbf C(E)\) of the span of all derivative rows \(D^jL\). Its first \(r\) rows are a basis: the first relation expresses the next row in the span of its predecessors, and differentiating this relation shows that this span is closed under \(D\). Thus \(r\le17\). The coefficient rows for \(0\le j<r\) have common pole divisor bounded by \(N(s)_\infty+D_*\). At each step \(D\) is a regular vector field and increases the order of an existing pole by at most one. The only new multipliers with poles are \(f_d^0\), with pole orders at most one. This proves the bound by induction.

In that stable row space choose a nonzero vector with the smallest possible *largest* nonzero basis index, and divide by its leading coefficient. The derivative of the resulting vector lies in the same space. Its leading coefficient differentiates to zero, and every differentiated monomial has smaller index. Its derivative must consequently be the zero row by minimality. Evaluation is a constant, nonzero by (6). The coefficients expressing this normalized vector in the first \(r\) derivative rows can be taken concretely as cofactors over a single nonzero \(r\)-minor \(B\): pivot the column indices in decreasing order, then solve to make the first \(r-1\) pivots zero and the last pivot one. All nonpivot columns preceding this last pivot are combinations of the preceding pivot columns as column vectors, so this solution has the minimal largest index just used. Hence \(c B=\sum_{j<r} B_jD^j L\) with \(c\in\mathbf C^\times\) and \(B_j\) signed \((r-1)\)-minors. Now \(\deg(s)_\infty=4\), \((s)_\infty\) avoids \(O\), and \(s-1=2t^4+O(t^8)\) at \(O\). We have \(\operatorname{ord}_O B\le4rN+r\deg D_*\), while \(\operatorname{ord}_O B_j\ge-(r-1)\operatorname{mult}_O D_*\). The derivative \(D^j L\) has order at least \(\operatorname{ord}_O L-j\). It follows that
\[
 \operatorname{ord}_{s=1}L
 \le rN+
 \frac{r\deg D_*+(r-1)\operatorname{mult}_O D_*+(r-1)}4,\quad r\le17.
                                                                        \tag{8}
\]
For a polynomial linear form in the five functions \(1,V_d,W_d\) the same proof with the subbasis \(1,K_d,J_d\), its own coefficient divisor and \(4\) in place of \(16\) in \(D_*\), gives \(r\le5\). This is an order bound on fixed characteristic-zero forms, including forms from simultaneous Hermite–Padé approximation. It does not require any assumption on the arithmetic of the study primes.

## Genuine first-division values, derivatives, and the cost of polynomial weights

Let \(p=\pi\bar\pi\) be an allowed ordinary prime, \(m=p-1,\ T_a=[a]\iota(\zeta_p-1)\), and use \(g_j,\omega,\Omega,M\) of R25 (12), with \(\chi=\omega^{-1}\). At each nonzero \(T_a\), \(Z=0\) and the other terms of (1) are analytic. Thus
\[
 G_d(T_a)=-J_d(T_a)/4,\qquad
 (D G_d)(T_a)=-K_d(T_a)/4 .
\]
By (2) and invariant integration, \(K_d\) and \(J_d\) are respectively the weight-one and weight-two rotation projections of \(\log R_d\) and \(I\log R_d\). Reindexing the connected points under fourth roots in the two sums yields
\[
 M(-1)=-\frac{4g_1}{p\Omega}\sum_{a\ne0}\chi(a)(D G_d)(T_a),
 \qquad
 M(-2)=-\frac{4g_2}{p\Omega^2}\sum_{a\ne0}\chi(a)^2G_d(T_a).           \tag{9}
\]
The same jets are obtained from \(G_d^0=Z^2b_d^0/a\). The extra endpoint in (1) is retained as a function and vanishes to order at least four on this shell.

There is a class of polynomial weights for which the two tests in (9) stay on the original rows through the fourth-valuation thresholds. Suppose the coefficients of \(P(s)=c_0+(s-1)^L B(s)\) are integral at the chosen prime, including those of \(B\), and \(L\ge m-1\). Then
\[
 \begin{aligned}
 v_p\left(\sum_a\chi(a)^2(PG_d)(T_a)-c_0\sum_a\chi(a)^2G_d(T_a)\right)
   &\ge4+2/m,\\
 v_p\left(\sum_a\chi(a)D(PG_d)(T_a)-c_0\sum_a\chi(a)D G_d(T_a)\right)
   &\ge4+1/m.                                                           \tag{10}
 \end{aligned}
\]
Indeed \(v_p(s(T_a)-1)=4/m\) and \(D s=8t^3\). Also \(v_p K_d(T_a)=5/m,\ v_p J_d(T_a)=6/m\) for all sufficiently large \(p\). For \(K_d\) this is the original simple-residue computation (10) in the R22 supplement. For \(J_d\) its first term is \(D^4 f_d(O)t^6/6!\) with unit coefficient; only degrees \(2\bmod4\) occur, and its coefficient at degree \(\nu\) has valuation at least \(-v_p(\nu)-\lfloor\log_p((\nu-1)/3)\rfloor\), by (2) and \(R_d-1\in t^3\mathcal O[[t]]\). The three tail ranges used in R25 (5) prove the strict leading estimate here. The errors in (10) thus have termwise valuations at least \((4L+6)/m\) and \((4L+5)/m\), respectively. The second bound includes \((D P)G_d\). Any \(P_0(s)Z^2\) term has both value and first derivative zero there, without a flatness requirement. Consequently one can use these genuine polynomial weights in (9) and the two R22 shell estimates. This establishes a sufficient common-contact degree, without asserting optimality or treating arbitrary nonconstant weights as native moments.

## The original divided derivative and the special fiber

The integral good-open operator in [#86 R42 (1)–(4)](../../Astra-ShaPair-c9c9d1e4-20261205/results/R42-a-global-integral-operator-for-both-original-cls-digits.md) has an exact reading on this same \(J_d\). For \(a_p=p+1-\#E(\mathbf F_p)\) it uses
\[
 \frac{(-5D^{4m+2}+18a_p D^{3m+2}-21a_p^2D^{2m+2}
                         +8a_p^3D^{m+2})J_d(O)}{(p!)^2}.               \tag{11}
\]
Indeed \(D^2J_d=f_d^0\), and \(D^{jm}f_d^0(O)=D^{jm}f_d(O)\) by the fourth-root projection. Thus R42's integral congruence and its fourth-divisibility test apply to (11), with their stated common unit and their original two digits. This uses orders up to \(4(p-1)+2\).

For comparison consider the integral algebraic differential module with basis \(1,K_d,J_d\) for both rows. Its connection is \(D K_d=f_d^0,\ D J_d=K_d\), as above. On the ordinary special fiber the operator \(\Psi=D^p-\alpha D\), \(\alpha=\bar\pi\bmod\pi\), is linear over the rational function field because the underlying derivation satisfies \(D^p=\alpha D\). On the indicated basis,
\[
 \Psi K_d=-(f_d^0)^p,\qquad
 \Psi J_d=D^{p-2}f_d^0-\alpha K_d,\qquad
 \Psi^2J_d=\alpha(f_d^0)^p,\qquad \Psi^2K_d=\Psi^3J_d=0.              \tag{12}
\]
To see the first formula, for a nonzero rational \(u\) put \(g=D\log u\). Conjugation by \(u\) gives \((D+g)^p=u^{-1}D^pu=\alpha(D+g)\). The differential-operator identity \((D+g)^p=D^p+D^{p-1}g+g^p\) follows by acting on \(1\): \((D+g)^k1\) is the complete Bell polynomial in \(g,Dg,\ldots\), whose terms of total weight \(p\) have combinatorial coefficients \(p!/\prod_j(j!)^{m_j}m_j!\); only the single block and the \(p\) singleton blocks survive modulo \(p\). The difference \((D+g)^p-D^p\) is scalar since its commutator with any multiplication is zero. This proves \(D^{p-1}g-\alpha g=-g^p\). Apply it to (2) using the functions \(R_d(\epsilon t)\) and their coefficients \(\epsilon^{-1}/4\), in the prime field at this split place. The other identities follow immediately from the connection and field-linearity. At \(O\), \(f_d^0(O)=0\), and \(D^{p-2}f_d^0(O)=0\) by its fourth-root sector. Therefore \(\Psi J_d\) specializes as a module vector to \(-\alpha K_d\); evaluating the original distinguished initial data \(K_d(O)=0\) gives zero. The square specializes to the zero vector. It is a nonzero rational function at the generic point because \(f_d^0\ne0\) outside a finite set. The ordinary low-order special-fiber computation is compatible with (11), but supplies no upper bound for the selected \(\pi\)-adic valuation.

The linear zero estimate (8) supplies nonvanishing of characteristic-zero Hermite–Padé forms outside its prescribed order bound. Formula (10) supplies the cost of preserving the original local valuation probes when using such polynomial weights. A height bound for a chosen nonzero determinant and an additional \(p\)-adic divisibility of that very determinant under simultaneous ordinary failure would still be required for a horizontal argument. No such divisibility or infinitude conclusion is claimed here.

## Prefix denominators in the genuine constant minor

Fix either original curve and any fixed old branch. Use \(x_0=s-1\) as coordinate near \(s=1\), temporarily writing \(\tau=t(T_1)\), \(\tau_a=t(T_a)\) to distinguish the torsion coordinate from \(s\). Let \(D_L\) be the least positive rational integer clearing the coefficients of \(b_d^0\) in degrees \(0,\ldots,L-1\) in \(x_0\), in the ring of integers of the fixed coefficient field. Then
\[
                         \log D_L=2L\log L+O(L).                        \tag{13}
\]
The same estimate holds for the common denominator of both rows. All implicit constants may be made uniform in the finitely many old branches.

First use \(w=t^4\). The first \(L\) coefficients in \(w\) and \(x_0\) have the same denominator at every odd prime: \(w=x_0(2+x_0)/4\) and \(x_0=\sqrt{1+4w}-1\) give inverse integral triangular substitutions with unit linear coefficients. For every sufficiently large split \(p\) at *every* place of the fixed field above it, the single-shell expansion of R25 (12) at this branch gives, for \(n=4j\),
\[
 b_{d,n}=\sum_{a\ne0}\tau_a^{-n}
         \left(-\frac{r_a}{\tau_a}+\frac{(n+1)B_a}{\tau_a^2}\right)
                              +e_n,\quad b_{d,n}=[t^n]b_d(t).           \tag{14}
\]
There are no other poles through the radius \(R=p^{-1/(2m)}\), with \(m=p-1\). The simple and double coefficients, in the parameter \(t-\tau_a\), are respectively
\(r_a=-K_d(T_a)/4\) and \(B_a=-J_d(T_a)/(4a(T_a))\). This follows from (1) and \(dZ/dt=a\): equivalently the polar part of the differential is that of \(-J_d\,dZ/(4 Z^2)\). Put \(h_d=D^4 f_d(O)/5!\), a unit at every such place. The estimates used in (10) give
\(K_d(T_a)=h_d\tau_a^5+\) terms of larger valuation and
\(J_d(T_a)=(h_d/6)\tau_a^6+\) terms of larger valuation. Also \(\tau_a/\tau\equiv a\bmod\mathfrak m\) in the connected division field and \(a(T_a)\equiv1\bmod\mathfrak m\). In formulas where the same symbol \(a\) labels a point, \(a(T_a)\) here always denotes \(Z'(t(T_a))\).

The error in (14) admits the uniform estimate \(|e_n|_p\le C p^2 R^{-n}\) with an absolute constant \(C\) after the fixed exclusions. In fact \(r<R<r_2\) with \(r=|\tau|_p,\ r_2=p^{-1/(pm)}\), so subtraction of the indicated single and double parts gives an analytic function on the closed radius \(R\). Use the multiplicative Gauss seminorm at this radius on the meromorphic fraction field (or the outer annulus). No analytic inverse of \(Z\) on the disk is asserted. At this boundary, \(a,A_d\) have norm at most one, \(x\) has norm at most \(R^{-2}\), and \(\|Z^{-1}\|=\|Z\|^{-1}\le R^{-1}\) by the linear coefficient of \(Z\) and multiplicativity of the Gauss norm on its fraction field. The coefficients of \(Z\) have absolute value at most their index, and those of \(J_d\) at most the square of their index, by the integral differential and (10)'s logarithmic estimate. Thus \(\|Z\|\le\sup_{k\ge1}kR^k\ll p\) and \(\|J_d\|\ll p^2\), by maximizing the real functions. Formula (1) now bounds the boundary norm of \(b_d\) by \(C p^2\). Each subtracted part has boundary norm at most a fixed constant since \(\|t-\tau_a\|=R\) and \(r_a,B_a\) have positive valuation. Only after all first-shell principal parts have been subtracted, the ultrametric boundary bound applies to an analytic remainder on the closed disk. Its Cauchy coefficient estimate proves the stated error bound. This reasoning is uniform over all the places: the old torsion coordinates are regular in the formal disk outside a fixed finite set, the initial coefficients are fixed algebraic units there, and the reductions of every labeled \(\tau_a/\tau\) are intrinsic to the chosen connected line.

For \(n\ge6m\) and \(p\) sufficiently large, \(v_p(\tau^n e_n)>4/m\). After multiplying (14) by \(\tau^n\) and dividing by \(\tau^4\), the principal part has residue
\[
             \frac{\bar h_d(5-n)}{24}
                         \sum_{a\in\mathbf F_p^\times}a^{\,4-n}.
\]
In particular
\[
 v_p(b_{d,n})=-\frac{n-4}{p-1}
 \quad\text{if }n\ge6(p-1),\quad n\equiv4\bmod(p-1),\quad
                            n\not\equiv5\bmod p.                        \tag{15}
\]
Changing the old Frobenius action affects only the analytic endpoint in (14). For every sufficiently large split prime \(p\le L/3\), among the last \(O(p)\) indices \(n=4j,\ 0\le j<L\), two consecutive candidates in the congruence class \(4\bmod(p-1)\) differ by \(p-1\), and cannot both be \(5\bmod p\). Consequently the prefix denominator exponent at every place above \(p\) is at least \(4L/(p-1)-O(1)\) with an absolute error. The prime number theorem in the fixed progression \(1\bmod4\) and partial summation give the lower bound \(2L\log L-O(L)\). For precision, the prime sum used here is
\(\sum_{p\le X,\ p\equiv1\ (4)}\log p/(p-1)=\tfrac12\log X+O(1)\).
It follows by Stieltjes partial summation from the fixed-modulus prime number theorem with its classical error term. Alternatively the Dirichlet GRH input already verified and used in [R17](R17-full-precision-polylogarithmic-source-generators.md) gives
\(\vartheta(X;4,1)=X/2+O(X^{1/2}\log^2 X)\); integrating the error against \(X^{-2}dX\) is bounded, and replacing \(p^{-1}\) by \((p-1)^{-1}\) changes the sum by a bounded amount. One only needs the first shell at split primes for this bound.

For the upper bound at any sufficiently large rational prime \(q\), write \(H=1\) at ordinary split \(q\), \(H=2\) at supersingular inert \(q\). Good reduction of this CM curve gives these formal heights. The coefficients of \([q](t)\) below degree \(q^H\) except the tangent term are divisible by \(q\); the tangent is \(q\), and the coefficient at degree \(q^H\) is a unit. Thus the smallest valuation-radius distance of a nonzero \(q\)-division point from zero is \(q^{-1/(q^H-1)}\), by the first segment of the Newton polygon. There is likewise no higher \(q\)-power division point in the strictly smaller disk: on it \(|[q](t)|=|q t|<|t|\). The log has no zero on that punctured disk, since iterating \([q]\) enters the small disk where log is an isometry. It follows that \(Z/t\) and its inverse have Gauss norm one on every strictly smaller radius. Indeed they are both analytic units there with constant one and the Gauss norm is multiplicative. Taking radii up to the boundary gives
\[
 v_q([t^\nu](t/Z)^2)\ge-\frac{\nu}{q^H-1}.
\]
The other factors in (1), including fixed Laurent shifts, have denominators through degree \(n\) bounded by a fixed power of \(\operatorname{lcm}(1,\ldots,n+C_0)\) at all good primes. For \(q>n+C_0\) the whole prefix, including the reciprocal, is integral by direct power-series inversion. Thus for the remaining good \(q\) and the \(w\)-prefix, the denominator exponent is at most \((4L+C_0)/(q^H-1)+O(\lfloor\log_q(4L+C_0)\rfloor)\). Summed with weights \(\log q\), the height-two contribution from the first term is \(O(L)\) by convergence and the height-one contribution is \(2L\log L+O(L)\). The floor-logarithm terms are \(O(L)\) by the Chebyshev bound on the log of the least common multiple. At each excluded prime the fixed germs have a positive radius of convergence over its completions, which bounds its contribution by \(O(L)\), also after the fixed coordinate change. This proves (13).

There is a sharper two-row statement. The positive integer clearing all \(2\times2\) minors of the true two-row prefix has logarithm
\[
                              4L\log L+O(L).                            \tag{16}
\]
For its local lower bound work first with \(w=t^4\). Apply a fixed change on the two rows, invertible over the local integers for all sufficiently large \(p\), which keeps the first row and replaces the second by a linear combination killing \(D^4 f(O)\). The \(D^4,D^8\) minor in the two-column calculation following [R19 (8)](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md) proves that \(D^8 f(O)\) for the new second row is nonzero and a unit outside a fixed set. For these two rows take \(k=4,8\) respectively. Their primitives \(K\) have leading terms \(h_k t^{k+1}\), \(h_k=D^kf(O)/(k+1)!\); their \(J\) have leading terms \(h_k t^{k+2}/(k+2)\). The earlier degree-five contribution is absent in the second row. Lower terms of other fourth-root weights cannot enter these projections. The logarithm bound for \(K\) and the bound on \(J\) from (10), now applied to the fixed linear combination with integral coefficients, ensure strict leading valuations at \(\tau_a\) also for \(k=8\). Explicitly the remaining powers in \(K\) are at least \(k+5\), with denominators bounded by \(\lfloor\log_p(\nu/3)\rfloor\); those in \(J\) are at least \(k+6\), with the additional \(v_p(\nu)\), and its first possible index divisible by \(p\) in this sector is \(2p\). The same three tail ranges as in (10) apply for all sufficiently large \(p\).

For either row, (14) after multiplication by \(\tau^n\) has valuation at least \(k/m\). For \(n\ge10m\), the remainder has strictly larger valuation and the reduction after dividing by \(\tau^k\) is
\[
 \frac{\bar h_k(k+1-n)}{4(k+2)}
                               \sum_{a\in\mathbf F_p^\times}a^{k-n}.
\]
For \(p\le L/4\) choose two actual indices \(n_4,n_8\), both among the last \(O(p)\) indices \(4j,\ j<L\), with \(n_k\equiv k\bmod m\), \(n_k\not\equiv k+1\bmod p\). This is possible by two consecutive candidates as before, and their sizes are at least \(10m\). On the column \(n_k\) the \(k\)-row has exact normalized valuation \(k/m\); at the other column it has strictly larger valuation by the character sum. The determinant on these *same two columns* therefore has valuation
\[
              -\frac{n_4+n_8-12}{p-1}=-\frac{8L}{p-1}+O(1),           \tag{17}
\]
at every place above \(p\). Returning to the original two rows changes this by zero at all the primes in question. The \(w,x_0\) prefix changes are integral invertible at odd primes, so by Cauchy–Binet their complete sets of two-minors generate the same fractional ideal locally. Summing (17) gives the lower bound in (16). Every two-minor denominator divides the square of the common single-row prefix denominator of (13), which gives the matching upper bound.

Here is the consequence for the *same* proposed Hermite–Padé constant minor. Take two forms (7), indexed by \(i=1,2\), with **all three** polynomials of each row integral over the chosen coefficient field in the sense that their coefficients belong to its ring of integers. Suppose \(\operatorname{ord}_{s=1}L_i\ge L\) and \(P_{i,d}(s)=c_{i,d}+O((s-1)^L)\) for each of the two numerator weights. Since \(U^2(1)=1\), division as a characteristic-zero formal series shows that
\[
                   P_{i,0}+\sum_d c_{i,d}b_d^0=O((s-1)^L).
\]
Writing \(C=(c_{i,d})\) and \(B^{<L}\) for the two-row coefficient prefix, we therefore have \(CB^{<L}\) integral. On every pair of columns its determinant is \((\det C)\) times the two-minor of \(B^{<L}\). If \(\det C\ne0\), (17) now gives at every place above each sufficiently large split \(p\le L/4\)
\(v_p(\det C)\ge8L/(p-1)-O(1)\). For any number field \(k\) containing the fixed inputs and the integral coefficients, it follows that
\[
         \frac1{[k:\mathbf Q]}\log|N_{k/\mathbf Q}(\det C)|
                                          \ge4L\log L-O(L).             \tag{18}
\]
Even without using uniformity, one may first fix an arbitrary finite set of split primes, let \(L\) go to infinity in the local bounds, and only then increase the set. This already proves superlinear growth by divergence of the weighted prime sum. The uniform calculation gives the leading budget in (18). At least one complex embedding of this actual nonzero minor has logarithmic absolute size bounded below by (18). In particular linear logarithmic height in \(N\) is impossible for a nonzero integral minor of this type with \(L\) a fixed positive proportion of \(N\).

The leading lower denominators in (13),(16) use the classes \(4,8\bmod(p-1)\) of (15),(17). The native one-slot amplitude in R25 (12) uses indices \(0\bmod(p-1)\). This unconditional same-minor cost is not an additional determinant divisibility from infinite usual primary groups, and establishes no nonzero native digit.

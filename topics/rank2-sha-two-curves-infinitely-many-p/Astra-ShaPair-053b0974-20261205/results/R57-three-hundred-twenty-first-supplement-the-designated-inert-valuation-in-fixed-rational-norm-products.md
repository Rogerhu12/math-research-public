# The designated inert valuation in fixed rational norm products

R57 Supplement 321. Fix \(E=E_d:y^2=x^3-d^2x\), \(d=137,219\), \(K=\mathbf Q(i)\), a sufficiently large good \(p\equiv3\bmod4\), \(N=p^2-1\), and \(f=8d\). We use \(v_p(p)=1\). Write \(P=-\Omega_d/p\) in the complex uniformization by the real period lattice \(\Omega_d\mathbf Z[i]\). It generates \(E[p]\) over \(\mathbf F_{p^2}\) and is fixed by complex conjugation. Use the study embedding to identify the Gaussian residues with their Teichmüller lifts \(\omega(a)\). The original toric mark is \(a_Q=\bar\varepsilon_d(c)/(4f)\) on \(Q=c\Omega_d/f\) for \(c\) a unit. Write \(D_z\) for invariant differentiation with \(dz=dx/(2y)\) and \(B=\sum a_Q(e_Q+(y-y_Q)/(x-x_Q))\) as in R303. Define
\[
  X_j={1\over N}\sum_{a\in\mathbf F_{p^2}^{\times}}\omega(a)^j
                         (D_z^j B)([a]P),\qquad j=1,2.
\]
Let \(t_1\) be the strict Honda coordinate of this very point, \(z=b\ell(t)\), \(t_1^N=p\tau\), with \(b,\tau\) unramified units and \(\tau=1\bmod p\). The R312 comparison for the full marked packet, in its Robert normalization, reads
\[
  X_j={t_1^{N-j}\Lambda_{j+1}\over f b^{j+1} M_j},\qquad
  M_j=c^2-c^{j+1}\omega(c)^{-j}.                                       \tag{1}
\]
The fixed smoother \(c\equiv1\bmod f\) is chosen with \(M_1,M_2\) units, as in R309 and R312. An overall fixed power of the unit multiplies both logarithmic readings by the same factor. The values \(\Lambda_{j+1}\) are nonzero in the unramified Gaussian coefficient ring. For \(j=2\) the true marked cubic \(L\)-value is in absolute convergence, and for \(j=1\) R314's elementary boundary argument applies to the infinite-order unitary twist of \(\bar\psi^2/\mathrm N\). Write \(k_j=v_p(\Lambda_{j+1})\), an integer. The original usual residual dimension is at most each of these valuations by R309 and R312 (the latter's \(W_1\) comparison following (6)). R312's fifth-precision appendix further gives the following necessary condition for an infinite original usual \(\mathrm{Sha}(E/\mathbf Q)[p^\infty]\):
\[
 k_1,k_2\ge4,\qquad (M_1/M_2)\Lambda_3+32\Lambda_2\in p^5O.            \tag{2}
\]
Here \(M_1/M_2=1\bmod p\). We give exact fixed rational norm tests for (2).

## The fields and the coefficient involution

Put \(m_j=N/j,\ F_j=\mathbf Q(\mu_{m_j})\), for \(j=1,2\). Both \(m_j\) are multiples of four. The order of \(p\bmod m_j\) is precisely two. The prime over \(p\) in \(K\) splits completely in \(F_j/K\), and we write
\[
 H_j=F_j^{\langle p\rangle},\qquad L_j=F_j K(E[p]).
\]
Here \(p\) in the superscript means the cyclotomic automorphism of exponent \(p\). Then \(p\) splits completely in \(H_j/\mathbf Q\), \(H_j\cap K=\mathbf Q\), and \(F_j=H_jK\). The local Lubin–Tate inertia has the full order \(N\) on \(E[p]\); the global CM group over \(K\) has order at most \(N\). Thus \(K(E[p])/K\) is totally ramified at the unique study prime, of degree \(N\), and intersects \(F_j\) exactly in \(K\). Every study place in \(F_j\) has a unique extension to \(L_j\), totally ramified of degree \(N\).

The functions \(D_z^j B\) are defined over \(\mathbf Q\). Over \(K\), the Galois multipliers of the marked torsion have the form \(\varepsilon_d(\beta)\beta\bmod f\), preserving all old weights because \(\varepsilon_d(\mu)=\mu^{-1}\) on \(\mu_4\). The derivatives kill the additive \(e_Q\). Under complex conjugation \(Q_c\mapsto Q_{\bar c}\) and \(\varepsilon_d(\bar c)=\overline{\varepsilon_d(c)}\) from the primary Gaussian generator and the real quadratic twist. The chords and the invariant differential have the corresponding real structure. These facts prove the assertion over \(\mathbf Q\).

There is an involution \(\sigma\) of \(L_j\) which acts as the exponent \(p\) on \(F_j\) and as complex conjugation on \(K(E[p])\). The two restrictions agree on their intersection \(K\). This involution belongs to the decomposition group at the chosen study place: it fixes the place of \(F_j\), which has only one extension. It acts on the residue field \(\mathbf F_{p^2}\) by its nontrivial Frobenius. On the geometric points \(\sigma([a]P)=[a^p]P\); on the coefficients it raises \(\omega(a)^j\) to its \(p\)-th power. Thus \(\sigma X_j=X_j\) by the change of variable \(a\mapsto a^p\). It also fixes every rational function of \(P\) defined over \(\mathbf Q\). In particular a \(\sigma\)-invariant local unit in \(L_j\) has residue in \(\mathbf F_p\). On putting \(J_j=L_j^{\langle\sigma\rangle}\), we have \(J_jK=L_j,\ J_j\cap K=\mathbf Q\), and
\[
 \mathrm N_{L_j/K}(z)=\mathrm N_{J_j/\mathbf Q}(z)\in\mathbf Q
       \qquad(z\in J_j).                                                  \tag{3}
\]
This uses ordinary base change of a field norm, irrespective of whether \(J_j/\mathbf Q\) is normal.

## Distinct valuations of the conjugate roots

Let
\[
 A_j=(N X_j)^{m_j}.
\]
The factor \(N\) clears the finite Fourier denominator. On replacing \(P\) by \([b']P\), \(X_j\) is multiplied by \(\omega(b')^{-j}\), so \(A_j\in F_j\). It is fixed by \(\sigma\), hence belongs to \(H_j\). The conjugates over \(K\) in \(F_j\), equivalently the conjugates in \(H_j/\mathbf Q\), can be indexed by the reduced residues \(1\le u<m_j,\ u=1\bmod4\) by applying coefficient exponent \(u\). At the fixed study embedding we may hold \(P\) unchanged when extending this automorphism, by disjointness over \(K\). The integral Taylor expansion of \(D_z^j B\) at the formal origin is regular there. Substituting \(t=\omega(a)t_1\) in the finite sum keeps precisely degrees \(N-ju+b'N,\ b'\ge0\). Every following such power adds the factor \(p\tau\). The leading coefficient after factoring \(t_1^{N-ju}\) is an element of the unramified Gaussian ring: the function \(D_z^jB\) is defined over \(\mathbf Q\), and the strict comparison and its invariant scale can be taken over the unramified quadratic ring. Alternatively a fixed unramified coefficient extension gives the same integer valuations. We conclude
\[
 v_p(A_j^{(u)})=m_j-u+m_j h_{j,u},\qquad h_{j,u}\in\mathbf Z_{\ge0},
       \qquad h_{j,1}=k_j.                                                \tag{4}
\]
The last equality uses the exact normalizing factors (1). Nonvanishing for all \(u\) follows from conjugacy and the original nonzero value.

The residues in (4) are pairwise distinct mod \(m_j\). Thus \(\mathbf Q(A_j)=H_j\), and every positive integral power generates the same field, since the ordinary valuations of all its conjugates remain distinct. The polynomial
\[
             P_j(T)=\mathrm N_{H_j/\mathbf Q}(T-A_j)
\]
is the actual minimal polynomial. All slopes (counted as root valuations) occur with multiplicity one. The valuation of each elementary symmetric coefficient is exactly the sum of the appropriate number of smallest root valuations; the smallest term is unique. Its sole root valuation congruent to \(-1\bmod m_j\) is \(m_j-1+m_j k_j\). These assertions explain the loss of the designated valuation in an undifferentiated total norm, and rule out descending the value itself to a proper subfield of \(H_j\) by taking powers.

## An exact rational product for each absolute valuation

For an integer \(e\) put \(T_j(e)=\mathrm N_{H_j/\mathbf Q}(A_j^2+p^{2e})\). It is nonzero since every \(p\)-adic completion of \(H_j\) equals \(\mathbf Q_p\) and \(-1\) is a nonsquare in its residue field. It is positive: \(H_j\) is totally imaginary for all sufficiently large \(p\), since complex conjugation does not belong to \(\langle p\rangle\subset{\rm Gal}(F_j/\mathbf Q)\). The same definition works at negative \(e\) with rational denominators. With \(e_h=m_j-1+m_j h\) set
\[
  B_j(h)={T_j(e_h)^2\over T_j(e_h-1)T_j(e_h+1)}\in\mathbf Q_{>0}.
\]
Then exactly
\[
             \boxed{\quad v_p B_j(h)=2\,{\bf1}_{\,k_j=h}.\quad}           \tag{5}
\]
Indeed \(v_p(A^2+p^{2e})=2\min(v_p A,e)\) for every conjugate \(A\), including ties, by the nonsquare observation. For an integer valuation \(v\), the second difference \(2\min(v,e)-\min(v,e-1)-\min(v,e+1)\) is one exactly at \(e=v\) and zero otherwise. Only \(u=1\) can satisfy this condition at \(e_h\), by (4). In particular
\[
             v_p\{B_j(2)B_j(3)\}=2 \quad\Longleftrightarrow\quad
                       k_j\in\{2,3\}.                                    \tag{6}
\]
Either \(j\) satisfying (6) proves in fact **triviality of the whole usual primary**. By the residual comparison in R309–312 the usual residual Selmer dimension is at most three. It is at least two and even by the rank and parity statement of R280, so is two; the ordinary Kummer sequence gives \(\mathrm{Sha}[p]=0\), which rules out every nonzero element of the primary. The products can be obtained directly from \(P_j\) by evaluating its resultant with \(T^2+p^{2e}\). There is no choice of a root of a residual auxiliary polynomial in (5).

## A fixed rational product for the fifth-precision cancellation

Here use \(L=L_1,\ J=J_1\) and the rational function
\[
       W(P)=-x(P)/y(P).
\]
This rational function differs from the square-root parameter \(x^{-1/2}\) in the fixed-sequence calculation and from the variable of the pure-weight reader. Its only poles are the two nonzero two-torsion points of \(x\)-coordinates \(\pm d\). For \(c_*\in\mathbf Z\) prime to \(p\), put
\[
  Y_{c_*}=N(W(P)X_2+c_* X_1),\qquad Z_{c_*}=\mathrm N_{L/K}(Y_{c_*})
          =\mathrm N_{J/\mathbf Q}(Y_{c_*})\in\mathbf Q^\times .
\]
The equality is (3), since the real point \(P\) and both readings are fixed by \(\sigma\). To check nonvanishing, a zero would imply \(W([a]P)=\omega(a)W(P)\) on all nonzero division points, by applying the full tame group and using \(X_1X_2\ne0\). In a complex embedding all these absolute values would be the same; the actual mesh contains points approaching \(O\) and points approaching one of the simple poles. This excludes a zero for sufficiently large \(p\).

Take two distinct constants \(c_*,d_*\) with \(p\nmid c_*d_*(c_*-d_*)\). At each study place indexed by \(u\ne1\) in \(F_1\), the two summands of \(Y_{c_*}\) have distinct fractional valuations \((1-2u)/N,-u/N\bmod\mathbf Z\); their minimum is independent of \(c_*\). At the selected place \(v(W(P))=1/N\). By R319, the actual Taylor series is
\[
 W(P(t))=b t+(2d^2/5)b^5t^5+O(t^9).
\]
In fact \(w'=x^{-1/2}\) gives \(W=w'/\sqrt{1-d^2(w')^4}\) and \(z=w'+d^2(w')^5/10+\cdots\); through this bounded degree \(z=bt\). These statements concern Taylor coefficients of the integral group parameter. Evaluating the resulting integral Taylor series at \(t_1\) yields \(v_p(W(P)/(bt_1)-1)=4/N\).

Put \(\vartheta=(M_1/M_2)\Lambda_3/\Lambda_2\). Its valuation is \(k_2-k_1\). When it is a unit its residue is in \(\mathbf F_p^\times\): indeed \(W(P)X_2/X_1=(W(P)/(bt_1))\vartheta\) is a unit fixed by \(\sigma\) and has the same reduction. At the selected place (1) yields
\[
 v_p(Y_{c_*})=1-1/N+k_1+
 \min\{v_p(\vartheta+c_*),\,v_p(\vartheta)+4/N\}.                       \tag{7}
\]
The alternatives in the minimum have different fractional parts. All other study places have already canceled in the ratio \(Z_{c_*}/Z_{d_*}\). A totally ramified local norm of degree \(N\) multiplies normalized valuation by \(N\). Hence
\[
 \boxed{\ 
 v_p(Z_{c_*}/Z_{d_*})=
 \begin{cases}
 4\big({\bf1}_{\bar\vartheta=-\bar c_*}
            -{\bf1}_{\bar\vartheta=-\bar d_*}\big),&k_1=k_2,\\
 0,&k_1\ne k_2 .
 \end{cases} \ }                                                        \tag{8}
\]
In particular, if the two absolute tests (5) give \(k_1=k_2=4\) and the usual group is infinite, then \(v_p(Z_{32}/Z_1)=4\). A different valuation proves finiteness at this boundary even though both absolute readings have valuation four. If one of \(k_1,k_2\) is four and the other is larger, (2) already proves finiteness. For \(k_1,k_2\ge5\), condition (2) imposes no restriction on the ratio of the two leading units, and one must not demand the value four in (8).

## Size at infinity

For the cubic position all complex conjugates satisfy \(|A_2^{(u)}|\le(C_dp^3)^{m_2}\), by the fully marked cubic endpoint (R319 (11)) and its absolutely convergent Euler product. For \(h\ge3\) the ratio \(B_2(h)\) approaches one over the reals, uniformly in the following explicit sense. For each complex root \(\alpha\),
\[
 {(\alpha^2+p^{2e})^2\over
   (\alpha^2+p^{2(e-1)})(\alpha^2+p^{2(e+1)})}
 ={(1+x)^2\over(1+p^2 x)(1+p^{-2}x)},\qquad x=\alpha^2p^{-2e}.
\]
At \(e=e_h\) we have \(|x|\le p^2(C_d/p^{h-2})^{2m_2}\). The absolute value of the difference of this factor from one is \(O(p^2|x|)\) once \(p^2|x|<1/2\). Multiplying over all \([H_2:\mathbf Q]\) roots gives, for example,
\[
 |B_2(h)-1|\ll [H_2:\mathbf Q]\,p^4(C_d/p^{h-2})^{2m_2}.
\]
This precision coexists with both possible \(p\)-adic valuations in (5), because the denominators of the rational norm quotient vary with \(p\). In particular neither this estimate nor the exact elimination of all other \(p\)-places proves that (6) or the boundary exclusion in (8) occurs for infinitely many original study primes.

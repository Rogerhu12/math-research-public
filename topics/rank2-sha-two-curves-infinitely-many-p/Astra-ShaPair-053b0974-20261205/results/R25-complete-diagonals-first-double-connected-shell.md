# R25. The first double connected shell of the complete ordinary diagonals

**Proved intermediate properties of the complete original sequences.** The requested infinite-prime nonvanishing and usual Tate–Shafarevich conclusions remain unproved.

Let \(d=137\) or \(219\). For one of the finitely many old marking actions \(\sigma\), put
\[
 d_n=[t_1^nt_2^nt_3^nt_4^n]{\bf D}_{d,\sigma},\qquad
 \Delta_{d,\sigma}(X)=\sum_{n\ge0}d_nX^n
\]
using the **complete** [four-variable expression R22 (4)](R22-fixed-four-variable-coefficients-of-the-complete-original-ordinary-digits.md). Its coefficient with \(n=p-1\) is the normalized original first digit on the corresponding Frobenius branch. For every sufficiently large split \(p\), the radius of this entire diagonal series, at every place above the connected \(\pi\) on the fixed marking field, is
\[
                         p^{-2/(p-1)}.                                 \tag{1}
\]
The series satisfies no nonzero linear differential equation with polynomial coefficients over its number field. The proof uses actual poles of the simultaneous coefficient extraction and excludes a polynomial recurrence of the full coefficient sequence. The arithmetic digit comparison at \(p-1\) still uses the specified \(\sigma\). Formula (1) as a statement about radii holds for every one of the fixed germs at all such \(p\), since the term giving its double pole is independent of \(\sigma\).

## The only term carrying both poles

Retain \(t=-x/y,\ Z'=a(t)=(1+4t^4)^{-1/2},\ q=y/x\), the intrinsic derivative \(D\), and \(F_1=\log_p R_d,\ F_2=I F_1\), with \(I g=\int_O^P g\omega\). The original relation is \(D F_1=f_d=2\sum_Q\gamma_Q q(Q+P)\). Use the slot assignment of the R22 first-connected-shell supplement, with outer operator in slot four, and the second \(\mathfrak T\) in slot three. All such assignments give the same simultaneous diagonal. Write \(T=\iota(\zeta_p-1),\ T_a=[a]T,\ s_a=t(T_a)\) for \(a\ne0\), \(s=s_1,\ m=p-1,\ r=|s|_p=p^{-1/m}\). The formal logarithm has simple zeros at these points. By the integral ordinary formal isomorphism with \(\widehat{\mathbf G}_m\), all remaining nonzero logarithm zeros have absolute value at least \(r_2=p^{-1/(pm)}>r\).

Fix \(r<R<r_2\) in the algebraic value group and, if needed, shrink it strictly inside that interval. The only term of R22 (4) with poles in **both** the third and fourth slots on this polydisk is \(a(t_1)a(t_2)K(t_3,t_4)\), where
\[
                     K(v,w)=-\tfrac12\sum_Q\gamma_Q
                              (\mathfrak T_w\mathfrak T_v q)(Q).        \tag{2}
\]
Indeed the factor \(H=Z'(x-Z^{-2})\) has poles there at the \(s_a\) of order two. Its pole at zero is removable. Every other elementary factor in R22 (4), apart from such \(H\), is analytic when all its bookkeeping variables have absolute value \(<1\). Translation by formal points leaves the reduction of each old \(Q\) fixed, away from the poles of the marked translates of \(q\). The algebraic formal group law is integral. A fixed number of integrations preserves convergence on every strict subdisk, since division by the integration indices has subexponential cost. This holds coefficientwise on strict polydisks as well. In the \(\mathfrak S({\bf M})\) term only slot four has an \(H\); the endpoint \(\mathfrak V_3({\bf C})\) is analytic in all four slots. The functions \(a(t)\) in the two passive slots are analytic for \(|t|<1\).

At each pair \((s_a,s_b)\), denote the four coefficients of the double principal part of \(K(v,w)\,dv\,dw\) by \(C_{ij}^{ab}\) for \(1\le i,j\le2\), using \((v-s_a)^{-i}(w-s_b)^{-j}dv\,dw\). This specifies each coefficient completely through the original numerator:
\[
 C_{ij}^{ab}=
 \left.\frac{\partial_v^{\,2-i}\partial_w^{\,2-j}}
                 {(2-i)!(2-j)!}
       \big[(v-s_a)^2(w-s_b)^2K(v,w)\big]\right|_{(s_a,s_b)}.          \tag{3}
\]
For \(C_{11}^{ab}\) there is an intrinsic value,
\[
 C_{11}^{ab}= -\tfrac1{64}\sum_{\epsilon,\eta\in\mu_4}
           \epsilon^{-1}\eta^{-1}F_2(T_{\epsilon a+\eta b}).           \tag{4}
\]
For a function \(g\) with invariant primitive \(G\), the unweighted residue of \(\mathfrak T g\,dt\) at \(s_a\) is
\(-\tfrac14\sum_\epsilon\epsilon^{-1}G(Q+[\epsilon]T_a)\).
In local coordinate \(z=Z(t)\) this is the contribution of
\(-dz/z^2\) in \(Hdt\), by differentiation of \(I^2 A_0g\). The term linear in \(Z(T_a)=0\) and the constants multiplied by \(\sum\epsilon^{-1}=0\) disappear. The two \(\mathfrak T\) commute on the base variable, as they are averages and integrations of commuting translations. Apply this residue calculation twice in (2), with \(D^2(F_2/2)=\sum\gamma_Q q(Q+P)\), to obtain (4). Equivalently one can apply the unweighted primitive formula before the additive character grouping in R22's supplement (15).

Here \(C_{11}^{11}\) denotes \(C_{11}^{a b}\) at \(a=b=1\). It has
\[
 C_{11}^{11}=-\frac{3D^4f_d(O)}{6!}\,s^6
               +\text{terms of valuation strictly greater than }6/m,
 \qquad v_p(C_{11}^{11})=6/m .                                         \tag{5}
\]
To prove this, use the series (4) at \(a=b=1\), replacing \(T\) by \(P(t)\) with \(t\) indeterminate. Under \(t\mapsto it\) that series transforms by \(i^2\), so only degrees \(\nu\equiv2\bmod4\) occur. The even \(f_d\) vanishes at zero. In the logarithmic coordinate \(F_2(z)=D^2 f_d(O)z^4/4!+D^4 f_d(O)z^6/6!+\cdots\), and \(Z=t+O(t^5)\). Weighting \((\epsilon+\eta)^6\) by \(\epsilon^{-1}\eta^{-1}\) sums to \(16(6+6)=192\). R6 (1), or the proof following R19 (8), gives \(D^4 f_d(O)\ne0\), hence it is a unit outside finitely many primes.

For the tail, if \(k=\epsilon+\eta\), differentiation of \(F_2([k]P)\) gives \(k\log_p R_d([k]P)\,\omega\). The series \(R_d([k]P)-1\) is integral of order at least three after the fixed exclusions, and \(\omega=Z'(t)dt\) is integral. The coefficient of degree \(\nu\ge4\) in \(F_2([k]P(t))\) therefore has valuation at least
\[
              -v_p(\nu)-\lfloor\log_p((\nu-1)/3)\rfloor.
\]
For \(10\le\nu<2p,\ \nu\equiv2\bmod4\), there is no denominator \(p\). For \(2p\le\nu<3p\) one loses at most one. For \(\nu\ge3p\), the real function \(\nu/m-\log_p\nu-\log_p((\nu-1)/3)\) increases and its value at \(3p\) is greater than \(1-\log_p 3>6/m\) for sufficiently large \(p\). Evaluation at \(s\) now proves the strict estimate throughout (5).

## Separating pole products using the first two formal coefficients

For an integer lift \(a\in\{1,\ldots,p-1\}\),
\[
 t([a]P(t))=a t+\tfrac25(a^5-a)t^5+O_{\rm int}(t^9).                 \tag{6}
\]
This follows from \(Z=t-2t^5/5+O(t^9)\), \(Z([a]P)=aZ(P)\), integrality of the formal group, and its \(i\)-equivariance. If \((s_a s_b)^4=(s_c s_d)^4\), write \(s_a s_b=\epsilon s_c s_d\) for \(\epsilon\in\mu_4\). The coefficient of \(s^2\) in (6)'s product first gives \(ab\equiv\epsilon cd\bmod\pi\). These coefficients are in the unramified Gaussian base, so their difference has valuation at least one. As \(4/m<1\), comparing the \(s^6\) terms next gives \(a^4+b^4=c^4+d^4\) in \(\mathbf F_p\). Their fourth-power products also agree. The unordered pairs \(\{a^4,b^4\}\) and \(\{c^4,d^4\}\) coincide, including multiplicity. In particular
\[
             (s_a s_b)^4=s^8\quad\Longleftrightarrow\quad
                               (a,b)\in\mu_4^2\ \text{in }\mathbf F_p .
                                                                        \tag{7}
\]
For the reverse implication, \([a]T=[\epsilon]T\) when \(a\equiv\epsilon\bmod\pi\), and \(t([\epsilon]T)=\epsilon s\) exactly.

## Exponential terms of the actual diagonal

Remove the finitely many principal parts at \(s_a\) in \(v\) and \(w\) successively on a disk of radius between \(r\) and \(r_2\). This expresses \(K\) as a sum of the four product principal parts at every \((a,b)\), terms with one polar slot and coefficients analytic in the other slot, and a function analytic in both. For example multiply by \(\prod_a(v-s_a)^2\prod_b(w-s_b)^2\) first to obtain an analytic numerator, then subtract the usual polar interpolation in \(v\) and \(w\). These operations commute and give the product coefficients (3). The disks in the passive slots and the regular slots of the other summands may be taken arbitrarily close to radius one. Cauchy's coefficient estimate thus bounds the \(n\)-th simultaneous coefficient of all remaining terms by \(O_p(\rho^{-n})\) with a real number \(\rho>r^2\). Specifically one can choose any sufficiently close approximation from below to a product with one factor \(r\), another \(R>r\), and the other two factors arbitrarily near one. Fixed pole orders add only the factors \(\binom{n+i-1}{i-1}\) with \(i=1,2\), of \(p\)-adic absolute value at most one. These estimates are for a fixed \(p\) as \(n\) increases.

Put \(c_j=\binom{2j}{j}^2\) and \(\Lambda_{ab}=(s_a s_b)^4\). Since \([t^{4j}]a(t)=(-1)^j\binom{2j}{j}\), the double-polar contribution to the simultaneous diagonal is supported on \(4\mid n\). At \(n=4j\) we obtain
\[
 d_{4j}=c_j\sum_{\Lambda}P_\Lambda(j)\Lambda^{-j}
                             +O_p(\rho^{-4j}),\quad
 P_\Lambda(j)=
 \sum_{\Lambda_{ab}=\Lambda}\ \sum_{i,k=1}^2
  \frac{(-1)^{i+k}C_{ik}^{ab}}{s_a^i s_b^k}
  \binom{4j+i-1}{i-1}\binom{4j+k-1}{k-1}.                           \tag{8}
\]
All \(|\Lambda|_p=r^8\), and \(\deg P_\Lambda\le2\). This includes the terms with a pole of order two in either or both slots. The \(\mu_4\)-invariance of \(\mathfrak T\) in its formal variable gives \(K(\epsilon v,\eta w)=K(v,w)\); in particular \(C_{11}^{\epsilon a,\eta b}=\epsilon\eta C_{11}^{ab}\). At \(j=-1/4\) the binomial with upper index \(4j+1\) in (8) vanishes. Consequently (5) and (7) give
\[
                     P_{s^8}(-1/4)=16\,C_{11}^{11}/s^2\ne0.           \tag{9}
\]
In particular the full residue polynomial survives even in the presence of the higher-order poles.

Here is the elementary separation fact needed for (8). For distinct units \(u_\nu\) in a finite extension of \(\mathbf Q_p\), if \(\sum_\nu A_\nu(j)u_\nu^j\) with polynomial \(A_\nu\) of fixed finite degree tends to zero \(p\)-adically as the ordinary integer \(j\to+\infty\), then all the polynomials vanish. Indeed let \(L\) be a common multiple of the residue orders of the \(u_\nu\). For each integer \(j_0\ge0\), evaluating along \(j=j_0+Lp^e\) shows that the sum is exactly zero at \(j_0\). Apply the shift \(S:h(j)\mapsto h(j+1)\). The operator \((S-u_\nu)^{1+\deg A_\nu}\) annihilates the \(\nu\)-term and is invertible on each of the other polynomial-exponential spaces of bounded degree, by triangularity in polynomial degree. This gives the assertion. The proof also permits polynomial coefficients in a larger complete field. For the units of interest it suffices that all ratios \(\Lambda_0/\Lambda\) lie in a finite extension, as they are division-point coordinates.

The upper bound on growth in (8) and the better bound for \(4\nmid n\) give radius at least \(r^2\). If the radius were larger, multiply (8) by \((s^8)^j/c_j\). The left and the error would both tend to zero geometrically. Division by \(c_j\) has only subexponential cost since \(v_p\binom{2j}{j}=O(\log(2+j))\), by the factorial valuation formula. The separation fact would then imply \(P_{s^8}=0\), contradicting (9). This proves (1).

## The complete diagonal has no polynomial recurrence

Suppose the series were D-finite. Its coefficient sequence would be P-recursive, as would the arithmetic subsequence \(d_{4j}\). The last closure follows, for example, by advancing a first-order companion system for a scalar recurrence over the rational function field four times and eliminating the finitely many companion coordinates. Thus there are polynomials \(R_k(j)\) over a fixed number field, not all zero, with \(\sum_{k=0}^l R_k(j)d_{4(j+k)}=0\) for all sufficiently large \(j\).

Substitute (8) and multiply by \(\Lambda_0^j/c_j\) with \(\Lambda_0=s^8\). The error still tends to zero geometrically. Clear a fixed polynomial denominator of all rational functions \(c_{j+k}/c_j\); polynomial evaluations on the integers are \(p\)-adically bounded. By exponential-polynomial separation with units \(\Lambda_0/\Lambda\), each fixed \(\Lambda\) gives the rational-function identity
\[
           \sum_{k=0}^{l}R_k(j)\frac{c_{j+k}}{c_j}
                               \Lambda^{-k}P_\Lambda(j+k)=0.            \tag{10}
\]
Take \(\Lambda=s^8\), where \(P_\Lambda\ne0\). The formal leading term of \(c_{j+k}/c_j\) at the rational-function point \(j=\infty\) is \(16^k\), as follows from \(c_{j+1}/c_j=(2(2j+1)/(j+1))^2\). For \(D_0=\max_k\deg R_k\), extracting degree \(D_0+\deg P_\Lambda\) at infinity in (10) gives
\[
 \sum_{\deg R_k=D_0}\operatorname{lc}(R_k)(16/s^8)^k=0.                \tag{11}
\]
The polynomial on the left before evaluation is nonzero and independent of \(p\). All its nonzero roots are units away from finitely many places, whereas \(v_p(16/s^8)=-8/(p-1)\) at every sufficiently large split \(p\). This contradicts (11). The argument applies to each of the two original curves and each fixed old action. It excludes in particular any realization of this entire characteristic-zero sequence as the complete diagonal of a fixed rational function regular at the origin over a number field. Neither (1) nor (11) establishes nonvanishing of the particular coefficient \(d_{p-1}\bmod\pi\) across primes.

## A residue limit in the coefficient denominators

For the actual slot assignment above put
\[
 b_n=[t^n]{\bf D}_{d,\sigma}(0,0,0,t),\qquad
 N_h=p^h-1,\quad j_h=N_h/4,\quad \chi=\omega^{-1}.
\]
Here \(b_n\) and \(d_n\) are coefficients of the fixed characteristic-zero germs. For each allowed \(p\), let \(r_a\) be the simple residue of the one-slot slice at \(s_a\), using the normalization in the [R22 shell supplement, (10), (15)–(16)](R22-supplement-first-shell-residues-of-the-complete-fixed-germs.md). Put \(g_k=\sum_{a\ne0}\omega(a)^k\zeta_p^{-a}\), and retain \(M(s),\Omega\) of R8. There are exact limits
\[
 \begin{split}
 \lim_{h\to\infty}s^{N_h}b_{N_h}
    &=-s^{-1}\sum_a\chi(a)r_a
      =\frac{p\Omega}{4s g_1}M(-1),\\
 \lim_{h\to\infty}\frac{s^{2N_h}}{c_{j_h}}d_{N_h}
    &=s^{-2}\sum_{a,b}\chi(a)\chi(b)C_{11}^{ab}
      =-\frac{p\Omega^2 J(\chi,\chi)}{4s^2g_2}M(-2).                 \tag{12}
 \end{split}
\]
Indeed the one-slot principal parts give
\(b_n=\sum_a s_a^{-n}(-r_a/s_a+(n+1)B_a/s_a^2)+O_p(R^{-n})\)
for some \(R>r\), where \(B_a\) is the coefficient of its double pole. In (8), \(4j_h+1=p^h\) tends to zero. All terms containing a double pole in either active slot vanish in the limit, and the remainders tend to zero geometrically after the indicated scaling. The integers \(c_{j_h}\) are \(p\)-adic units because each base-\(p\) digit of \(j_h\) equals \((p-1)/4\), so doubling \(j_h\) has no carry. The ratio \(s/s_a\) has residue \(a^{-1}\), so \((s/s_a)^{p^h}\to\omega(a)^{-1}\) and
\((s/s_a)^{N_h}\to\chi(a)s_a/s\). This yields the sums in (12). Formula (10) of the supplement gives \(-4\sum_a\chi(a)r_a=\sum_a\chi(a)F_1(T_a)\); its (15) and (16) identify both sums with the displayed negative moments.

Since \(M(-1)\ne0\) by R8, \(b_{N_h}\ne0\) for all sufficiently large \(h\) at each \(p\). Dividing the limits eliminates the chosen torsion parameter, both Gauss normalizations and the ordinary period:
\[
       \lim_{h\to\infty}\frac{d_{N_h}}{c_{j_h}\,b_{N_h}^2}
                         =-4\,\frac{M(-2)}{M(-1)^2}.                  \tag{13}
\]
In fact \(g_1^2/g_2=J(\omega,\omega)\) by grouping the Gauss product by the sum of the inputs, and \(J(\omega,\omega)J(\chi,\chi)=p\) by the ordinary Jacobi-sum norm formula (or the Gauss product with conjugate). No nonzero value of \(M(-2)\) is needed.

Both prefactors multiplying the moments in (12) have valuation zero, by \(v_p(s)=1/(p-1)\), \(v_p(g_k)=1-k/(p-1)\), and \(v_p J(\chi,\chi)=0\). Thus the integer
\(v_p(b_{N_h})+N_h/(p-1)\) eventually equals \(v_p(M(-1))\).
In particular its eventual lower bound four is equivalent to the original CLS fourth divisibility. The corrected valuations
\(v_p(d_{N_h})+2N_h/(p-1)\) eventually equal \(v_p(M(-2))\) if this is finite and tend to \(+\infty\) otherwise. For the usual infinite primary group they are eventually at least four, by the supplement's (18). All limits here let \(h\) increase at one fixed \(p\). They read the same two character amplitudes repeatedly; the different \(h\) supply no independent rank defects in a common determinant.


## Independence of the two original rows

For arbitrary respective fixed old actions and algebraic constants \(\lambda_{137},\lambda_{219}\), not both zero, the same radius (1) and non-D-finiteness hold for \(\lambda_{137}\Delta_{137}+\lambda_{219}\Delta_{219}\), outside a finite set of primes depending on the constants. Indeed use (2)–(5) with \(f=\lambda_{137}f_{137}+\lambda_{219}f_{219}\) and the same linear combination of the \(F_2\). If \(D^4f(O)\ne0\), the proof is unchanged. If \(D^4f(O)=0\), the fixed minor from [R19, (8) and the following two-column proof](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md) gives \(D^8 f(O)\ne0\). Each formal logarithmic monomial \(Z(t)^k\) has degrees congruent to \(k\bmod4\). The terms of degrees four and eight in \(F_2(z)\) disappear under the same sector projection. The degree-six coefficient is zero by the assumed relation. The degree-ten coefficient after (4) is
\[
       -\frac{68D^8f(O)}{10!},\qquad
       68=\tfrac14\left(\binom{10}{1}+\binom{10}{5}+\binom{10}{9}\right).
\]
The tail estimate starting at degree fourteen is strict against \(10/m\) for all sufficiently large \(p\), by the same three ranges as in (5). This supplies (9) and then (10)–(11) for the combination. Thus the two complete diagonals are linearly independent over \(\overline{\mathbf Q}\) modulo D-finite series.

The same full markings give a separate independence statement at each sufficiently large ordinary \(p\). Write \(u_{d,a}=R_d([a]T)\) and use the chosen logarithms at the same place for both curves. Then
\[
  \lim_{h\to\infty}\frac{b_{137,p^h-1}}{b_{219,p^h-1}}
       =\frac{M_{137}(-1)}{M_{219}(-1)}
                         \notin\overline{\mathbf Q}.                    \tag{14}
\]
The equality follows from the first line of (12) with the same \(T,\Omega,g_1\) and from R8's nonzero denominator. To prove the transcendence assertion set \(K=\mathbf Q(i)\), \(F=K(E_1[\pi])\). The field \(F\) is unramified away from \(2p\) by good reduction and prime-to-residue-characteristic torsion. Each of \(K(\sqrt{137}),K(\sqrt{219}),K(\sqrt{137\cdot219})\) ramifies at one of \(3,73,137\), away from \(2p\). These are the three quadratic subextensions of their biquadratic compositum. Hence this compositum has trivial intersection with \(F\) over \(K\), and in the combined field we may negate either old square root while fixing \(F\) and the other root. R8's actual descent and normalization then invert every \(u_{d,a}\) of that row and fix the values of the other row.

By R8 the \(u_{d,a}\) all belong to \(U^3\) at the selected place, where \(\log_p\) is injective. Any rational linear relation on their logarithms therefore gives, after clearing denominators, a global multiplicative relation equal to one. Apply the preceding field automorphism to this algebraic equality and take logarithms again at the original place. Addition and subtraction show that the two rows of the initial relation vanish separately. The two rational spans of logarithms are consequently in direct sum. Take rational bases of the spans and apply [A. Brumer, *On the units of algebraic number fields*, Theorem 1](https://doi.org/10.1112/S0025579300003703) to their union. Its elements remain linearly independent over \(\overline{\mathbf Q}\), as in R8. Each \(\sum_a\omega(a)^{-1}\log_p u_{d,a}\) is nonzero by R8 and belongs to its respective extended span. Their ratio is transcendental over \(\mathbf Q\). R8 (4) gives the common nonzero normalization to \(M_d(-1)\), proving (14). This proves independence at the level of the full characteristic-zero amplitudes; it gives no upper bound on either of their \(p\)-adic valuations across primes.

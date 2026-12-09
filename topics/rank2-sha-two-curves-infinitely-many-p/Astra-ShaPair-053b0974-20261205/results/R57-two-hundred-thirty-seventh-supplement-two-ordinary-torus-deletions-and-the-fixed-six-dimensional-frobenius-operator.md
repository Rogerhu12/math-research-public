# R57 Supplement 237 — Two torus deletions on the same Gaussian coordinate at ordinary primes, with a fixed six-dimensional Frobenius operator

Keep \(e=e_d=\psi_d\theta,\ e'=e'_{d,t}=\psi_{dt}\theta\), \(d=137,73\), the fixed norm-cell seeds \(\Phi=\Phi_{d,t}\) of R229 (2), and \(Z=Z_{d,t}\) of R232 (8),(9). Here \(t=89,569,50641\), the two curves tested are \(E_{137},E_{219}\), respectively, and the common positive-norm eigenfunction comes from \(E':y^2=x^3+3x\). Set \(S(n)=Z(n)^2\) exactly as in R233. All six sequences are fixed Gaussian numbers, before choosing a study prime. We give an ordinary-prime comparison at every sufficiently large split \(p\) for all three \(t\), including the valuations on both sides of the Gaussian split. Together with R233 this gives a single family of honest Frobenius polynomials on \(S\) at both prime types.

For a sequence indexed by \(n p^r\), \(p\nmid n\), write \(V\) for the backward shift of \(r\), putting negative-index terms equal to the identity; a polynomial acts on additive sequences by sums and on multiplicative ones by products with signed integer powers. Write \(a_m=[q^m]f_{E'}^{[S']}\) in the common tame deletion convention; \(a_1=1\). Put \(\epsilon=\epsilon_{\rm loc}=-1,\ M=CC'\), the two fixed clearing factors from R232, including its full rational proper Hecke polynomial. At split \(p\), choose \(\mathfrak p=(\pi)\) and the Gaussian embedding at \(\mathfrak p\); the opposite evaluates a norm-one number to its inverse. Denote by \(\alpha\) the unit root of \(E'\), \(\beta=p/\alpha\), and by \(D=(\Theta_{e})'(0)\) the ordinary directed first derivative of R195 in this embedding. At inert \(p\) use \(D^-=(\Theta^-_e)'(0)\), \(s_p=\log((1+ip)/(1-ip))\), as in R210/R233. These derivatives are the original usual-group tests: an infinite usual \(p\)-primary part implies the corresponding vanishing, without a converse finiteness hypothesis.

**1. Ordinary integral filters.** Assume \(p\) split, large, coprime to every fixed lattice denominator, old level and Hecke index. In the old compact rational torus let \(\xi=e(\pi_{S'}),\xi'=e'(\pi_{S'})\) and \(\tau=\xi+\xi^{-1},\tau'=\xi'+\xi'^{-1}\). Both characters are trivial on the rational center, so \(\bar\pi\) has the inverse phase. Put
\[
              P_e=1-\tau V+V^2,\qquad P_{e'}=1-\tau' V+V^2.         \tag{1}
\]
In particular their coefficients are rational integers even when a phase is imaginary. At indices \(r\ge3\) we have the unconditional assertions
\[
 \begin{split}
   (P_eP_{e'} S)(np^r)&\text{ is a unit at both Gaussian primes over }p,\\
 \log_{\mathfrak p}(P_eP_{e'} S)(np^r)
    &\equiv \frac{48M\epsilon\log(1+p)}{i(1-p/\alpha^2)}\,
            a_n\,\alpha^{r-2}(\alpha^2-\tau'\alpha+1)\,D
                                                   \pmod {p^{r-2}} .   \tag{2}
 \end{split}
\]
Logarithms of units kill the residues; the full directed result below also treats those residues. In (2) the \(D\) is taken for each \(d\) separately. The denominator \(1-p/\alpha^2\) is a \(p\)-unit. The complex roots of \(X^2-\tau'X+1\) are roots of unity while \(|\alpha|_{\mathbf C}=\sqrt p\); there is no zero in the multiplier, even if its \(p\)-valuation is positive.

We first prove a local indicator identity for the actual two-sided seed. Work in the integral split matrix frame
\[
               x=\begin{pmatrix}X&-3Y\\\bar Y&\bar X\end{pmatrix}.
\]
Here the first and second Greek-conjugate coordinates are evaluated at the same chosen Gaussian embedding, giving all integral \(2\)-by-\(2\) matrices at \(p\). For each normalized R229 cell \(Nx=A n p^r\), \(p\nmid An\), \(x\) is integral at \(p\). Multiplication on either side by \(\pi\) and \(\bar\pi\) divides out the appropriate row or column in this frame, up to a diagonal integral unit. For \(A_0,B_0\subset\{1,2\}\) impose simultaneous divisibility by the chosen Gaussian row multipliers on the left and the chosen column multipliers on the right, meaning that their inverses applied to \(x\) yield an integral matrix. The alternating indicator is
\[
 I(x)=\sum_{A_0,B_0}(-1)^{|A_0|+|B_0|}
     \prod_{i,j}{\bf1}_{\,v_p(x_{ij})\ge
                         {\bf1}_{i\in A_0}+{\bf1}_{j\in B_0}} .       \tag{3}
\]
We compute (3) for \(r\ge3\).

If \(x\) is primitive (its entries have no common \(p\)), the residual matrix has rank one. Its nonzero support is a rectangle \(I\times J\) of nonempty sets of rows and columns. A divided row or column must be a missing one. If there is both a missing row and a missing column, the opposite pivot is a unit and the two off-pivot entries are divisible by \(p\). Since the determinant is \(0\bmod p^2\), the common missing corner is divisible by \(p^2\). Thus all combinations of available row and column deletions occur. The alternating sum is one when there is no missing row or column, and zero otherwise. If \(x=p y\) with \(y\) primitive, its determinant exponent is \(r-2\ge1\), so the support of \(\bar y\bmod p\) is another nonempty rectangle \(I\times J\). A term of (3) is allowed precisely when \((A_0\cap I)\times (B_0\cap J)=\varnothing\). Any index outside \(I\) or \(J\) gives an unrestrained choice and cancels. With both \(I,J\) full, the allowed choices are \(A_0=\varnothing\) or \(B_0=\varnothing\); their signed sum is \(0+0-1=-1\). Finally \(p^2\mid x\) entrywise allows every summand and gives zero. Consequently (3) is one on the primitive matrices with all four entries units, minus one on their rational central \(p\)-multiples, and zero otherwise. The statement is for these determinants; a primitive matrix of determinant exponent one admits a different simultaneous-corner condition and an invertible \(y\) at \(r=2\) need not have rectangle support.

Now integrate (3) on the full signed global norm cells. Before taking imaginary parts keep the Gaussian weights \(C\Phi(x_{S'}^{-1})\) in \(\mathbf Z[i]\otimes K^\times\), with additive notation on the group. Real as well as imaginary weights can be kept integral: choose the common \(C\) clearing the fixed finite Gaussian table as allowed in R232, or use that the old quartic character at 3 sends some unit to \(i\) and hence interchanges the real and signed imaginary parts of the complete table. Every individual term of (3) is a bijection \(x=L y R\) from a lower norm cell, with all old support conditions transformed by actual unit multipliers at \(S'\). Away from \(p,S'\) these multipliers are Gaussian units; the positive constants \(A\) in \(N x=A n p^r\) are unchanged, including the two signed lifts. On the old labels the weights acquire \(e(L_{S'})e'(R_{S'})\), because \(\Phi\) has left type \(e'^{-1}\), right type \(e^{-1}\), and its argument is \(x^{-1}\). The \(Y\)-coordinate is multiplied by \(L\bar R\). These Gaussian scalars add no constant to the tensor sum: the complete lower weight sum is zero, as summing the two lifts gives \(2C P\Phi=12Cw^0_e\) and the complete good spherical Hecke operator of its norm acts on the zero unmarked mass. This remains valid at all lower exponents including zero, and the deleted axes have zero old coefficients by R232. Negative lower exponents contribute no matrices.

Writing \(L_r\) for the full weighted tensor value of \(Y/\bar Y\), and \(O_r\) for its primitive, all-four-entries-unit subsum, (3) gives the exact characteristic-zero identity
\[
                      P_e(V)P_{e'}(V)L_r=O_r-O_{r-2}
                                            \qquad(r\ge3).             \tag{4}
\]
Indeed the central rational \(p\) fixes both the old projective argument and \(Y/\bar Y\). All summands in \(O\) are local units even though the full original shell can contain poles. Taking the imaginary coefficient, the fixed tame Hecke polynomial of R232, and doubling for \(S=Z^2\), proves the unit assertion in (2). No evaluation of a logarithm of a nonunit was used.

**2. Comparing the two outgoing angles.** For primitive \(x\) of positive exponent, call the output open if its image line modulo \(p\) is neither coordinate axis, and its input open if the same holds for its projective inverse (the adjugate). These conditions together are exactly that all four entries are units. On an open output there is a canonically defined slope \(z\in(\mathbf Z/p^r)^\times\) by writing the image line modulo \(p^r\) as the span of \((z,1)\). On both-open matrices put \(z'\) equal to the analogous output of the adjugate \(\bar x=\bar X-Yj\); then
\[
                   z=X/\bar Y,\quad z'=3Y/X,\quad
                   z z'=3 Y/\bar Y \pmod {p^r}.                      \tag{5}
\]
For the second equality take the second column of the adjugate, whose denominator is \(X\), a unit. Thus (5) holds even at the ordinary primes where \(-3\) is square.

We detail how to remove the two input-closed legs from the open-output period. For an additive function of \(z\bmod p^r\) compatible on reduction, use either the value \(1\) for mass, \(\log_p z\bmod p^r\), or \(z\bmod p\) with the latter residue unit group written additively. For the logarithm choose any lift of the unit; precision \(p^r\) is independent of that choice. Let \(B_r\) be its full open-output sum with the Gaussian weights above. Let \(E_r^\pm\) be the sums with open output but input reducing to the two axes, the plus label chosen to mean right divisibility by \(\pi\). Write \(B_r^{\rm oo}=B_r-E_r^+-E_r^-\). For \(r\ge2\),
\[
    E_r^+\equiv\xi'(B_{r-1}-E_{r-1}^-),\qquad
    E_r^-\equiv\xi'^{-1}(B_{r-1}-E_{r-1}^+)
                                                       \pmod {p^{r-1}}. \tag{6}
\]
The congruences are equalities for the mass and the residue-group sum. Indeed each \(x=y\pi\) is primitive precisely when the surviving column of \(y\) is primitive, or equivalently its input is outside the opposite closed leg when \(r-1\ge1\). The surviving column still determines the full output of \(y\) modulo \(p^{r-1}\); its nonzero image determines the identical reduction of the output of \(x\), so that the open-output condition is exactly preserved. Conversely these conditions recover the unique integral lower element \(y\) and the true old phase \(\xi'\). The other equality is identical with \(\bar\pi\). For \(r=1\) a lower invertible matrix has no output line and (6) has not been invoked. Substituting (6) for two steps yields
\[
           (1-V^2)B_r^{\rm oo}\equiv P_{e'}(V)B_r\pmod{p^{r-2}}
                                                      \qquad (r\ge3).  \tag{7}
\]
It is exact for the other two coefficient groups. The original values at \(r=1\) are retained by that formula, without treating an invertible matrix as having one image line.

Under the global adjugate involution the norm, parity scaling and signed count are preserved. For its outgoing direction the old seed is \(\Phi^\vee\), its input phase becomes \(\xi\), and its complete periodization at every output vertex is zero by R229 (2). Hence its full open-output \(B_r\) vanishes, both for each individual residue and for the logarithm lifted consistently on each line. Formula (7) eliminates its contribution at the stated precision. For the original forward mass the full open-output \(B_r\) also vanishes at each depth: total mass zero by spherical Hecke, each closed-output sector has zero mass by the ordinary left-\(\pi,\bar\pi\) recurrences at the end of R212 §2, starting from zero unmarked mass. That proof of the mass recurrences applies with \(\xi^2=+1\) as well as \(-1\); only its later simplification of the polynomial requires one sign. Thus the constant \(3\) in (5), weighted over the difference of the two both-open shells, vanishes exactly. Combining (4),(5),(7), the forward open-output sum is the only term, with operator \(P_{e'}\). In particular the reversed angle and the logarithm of 3 do not leave an unknown \(r=1\) correction for \(r\ge3\).

We spell out its normalization. For a fixed underlying open output line and degree \(np^r\) the two signed lifts sum to \(2C P\Phi=12C w^0_e\) after the full periodization. The away sum, with all imprimitive ideals, multiplies its value by \(a_n\). The compact unit sum for \(w^0_e\) uses the full old set \(H_0\), which counts twice the ring class packet in R195. Its normalized idelic coordinate is \(\epsilon\log z/\log(1+p)\) modulo \(p^{r-1}\); subtracting the half-translate makes no contribution because the full open mass is zero. Consequently the forward logarithm with the imaginary weights is, modulo \(p^r\),
\[
             24 C\epsilon\log(1+p)\,a_n S_{e,r},\qquad
        i S_{e,r}\equiv\frac{\alpha^r D}{1-p/\alpha^2}
                                              \pmod {p^{r-1}} .        \tag{8}
\]
The first formula concerns \(\log z\), not \(\log z^2\); compare R212 (7). The second is R195 (9) and applies at \(r\ge2\). At \(r=1\) both sides of the needed first formula after multiplication by \(\log(1+p)\) agree modulo \(p\) trivially. Starting from (7), the shift loss is at most two powers of \(p\). The fixed proper Hecke combination with its full divisors in R232 (9) multiplies (8) by \(C'\): it is good away from \(p\), and on the away-index eigenvector \(a_n\) its value equals one after division by \(C'\). Doubling for \(S\) now proves (2), with the indicated sign and factor \(48M\).

For the full directed tame value write \(B_{e,p}\) for the element of \(\mathbf F_p^\times\) given by the open depth-one product of \(z^{\operatorname{Im}w^0_e}\) over the norm-\(p\) ideals, using exactly the full old compact weight. No assumption about its order is needed. At fixed residue direction the forward depth-\(r\) weight equals \(a_{p^{r-1}}\) times its depth-one weight. Indeed the first step uses the zero unmarked predecessor, and subsequently the tree recursion is \(b_{r+1}=a_p b_r-pb_{r-1}\), as in R212 §3 at every ordinary \(p\). Applying the exact residue version of (7) with the reverse zero and the mass cancellation gives for \(r\ge3\)
\[
           (P_eP_{e'} S)(np^r)
                  \equiv B_{e,p}^{\,24 M a_n
                         (P_{e'}(V)a_{p^{r-1}})} \pmod{\mathfrak p}.   \tag{9}
\]
All old multiplicities here precede taking the characteristic-zero logarithm. In particular (9) does not identify a Gaussian number with its principal part.

**3. Six fixed Frobenius eigenvalues.** Let \(P_{x,p}(V)\) denote the local Artin polynomial on \(\operatorname{Ind}_{K}^{\mathbf Q}x\), with arithmetic Frobenius normalized to have character values \(x(\mathfrak p),x(\bar{\mathfrak p})\) at a split prime. Since a principal Gaussian idele has trivial total character and the infinity character is trivial, these two values are the inverse pair of the old \(\pi\)-phases, giving (1) independent of ordering. At an inert prime the polynomial is \(1-V^2\): the induced trace is zero and the square of Frobenius has value \(x((p))=1\) at the unramified prime of \(K\), because \(p\) is rational. Put
\[
    Q_p(V)=1-p a_p(E')V+p^3 V^2,\qquad
    {\cal F}_{d,t,p}(V)=Q_p(V)P_{e,p}(V)P_{e',p}(V).                 \tag{10}
\]
This is the polynomial of the direct sum of those two fixed Artin inductions and the two-dimensional realization of \(E'\) with its usual two Hecke Frobenius roots each multiplied by \(p\). Thus the Tate-twist convention in (10) specifies the roots without an ambiguity. It is one fixed six-dimensional system for each of the six original fixed sequences.

At split primes and \(r\ge5\), (9) at its three depths has no remaining residue after applying \(Q_p(V)\). In fact on the integer exponents modulo \(p-1\) this polynomial equals \(1-a_p V+pV^2\). It annihilates \(P_{e'}(V)a_{p^{r-1}}\) in the indicated range by the weight-two recurrence. More explicitly the least power index where the unshifted recurrence is applied is \(r-3\ge2\). The resulting filtered Gaussian number is a unit with residue one at both split primes. Equation (2) gives
\[
 \log_{\mathfrak p}({\cal F}_{d,t,p}(V)S)(np^r)
 \equiv
 \frac{48M\epsilon\log(1+p)}{i(1-p/\alpha^2)}\,
 a_n\alpha^{r-2}(\alpha^2-\tau'\alpha+1)Q_p(1/\alpha)D
                                             \pmod {p^{r-4}}.          \tag{11}
\]
Here \(Q_p(1/\alpha)=(1-p)(1-p\beta/\alpha)\) is a \(p\)-unit. A sharper loss is possible from the explicit \(p,p^3\) coefficients; (11) suffices uniformly. Since its left side is the logarithm of a principal unit, it gives the multiplicative congruence by exponentiation. At the other embedding conjugate the field values, equivalently invert the left side. The characteristic-zero logarithms of individual nonunits are not needed in this passage.

At an inert prime the full filter is \((1+p^3V^2)(1-V^2)^2\). R233 (5) already gives a principal unit for \((1-V^2)S\) at every positive depth. Applying the remaining \((1+p^3V^2)(1-V^2)\) gives, at all \(r\ge5\), a principal unit and
\[
 \log({\cal F}_{d,t,p}(V)S)(np^r)\equiv
 \begin{cases}
 -48\epsilon i M(s_p/p)\,a_n(-p)^{r/2}
           (1-p^2)(1+1/p)D^-,&r\ {\rm even},\\
 0,&r\ {\rm odd}
 \end{cases}
                                      \pmod {p^{r-4}}.                 \tag{12}
\]
The factor in parentheses of valuation \(-1\) is retained. It is the evaluation of those remaining shifts at \(V^2=-1/p\); here an even \(r\ge5\) is at least six. Congruences (11),(12) show at every sufficiently large good prime that
\[
  \Sha(E_{d_{\rm orig}}/\mathbf Q)[p^\infty]\text{ infinite }
  \quad\Longrightarrow\quad
       ({\cal F}_{d,t,p}(V)S)(np^r)\equiv1\bmod p^{\,r-4}
         \quad (p\nmid n,\ r\ge5).                                   \tag{13}
\]
At split primes the modulus is interpreted in the two Gaussian completions; at inert primes it is in \(\mathcal O_{K_p}\). Conversely the congruences with \(n=1\) and all sufficiently large even \(r\) force the corresponding original signed or ordinary \(D\) to be zero. For split primes the fixed nonzero multiplier in (11) has finite valuation independent of \(r\), and \(\alpha\) is a unit. For inert primes the valuation in the nonzero leading term of (12) is \(r/2-1+v_p(D^-)\), strictly less than \(r-4\) eventually. A violation thus proves finiteness for the corresponding original curve at that prime. The inequalities do not assert a horizontal supply of such violations.

**4. Which split valuations have been controlled.** Already on the primitive character rows the \(Y\)-slot ratio is \(\eta_Y/\eta_Y^c=\psi_t\), including after all old twists. At every good split prime \(l\) with \((t/l)=+1\), extraction of \(v_{\mathfrak l}(Y/\bar Y)\) from those ideals gives the zero series, by R236 (2),(3). Hence every coefficient \(S_{d,t}(n)\) is a unit at every such \(l\), even when \(l\nmid n\). For any split \(l\) at least one of \(89,569,50641\) has symbol \(+1\). For \((t/l)=-1\), (4) is instead a filter for the two prime valuations at the controlled depths, not a claim that an individual coefficient is a unit at every split place. Indeed writing \(v_r=v_{\mathfrak l}Z_{d,t}(nl^r)\), (4) gives \(P_eP_{e'}v_r=0\) for \(r\ge3\). Here \(e'(\pi_{S'})=-e(\pi_{S'})\), and \(P_eP_{e'}=(1-\kappa(\mathfrak l)V^2)^2\), with \(\kappa(\mathfrak l)=\chi_{-3}(l)\). Thus the local valuation generating function has that explicit denominator with numerator of degree at most two. The initial values, particularly at \(l\nmid n\), are retained. Allowing a different \(t\) at each place covers all split primes by three local charts, but it does not give a single scalar sequence integral at all of them. The comparison in (13) is for every one fixed \(t\) at every good \(p\), and it uses the exact single-coordinate values of R232, rather than the quadratic input expression of R212/R213.

**5. A CM-cuspidal comparison model with the same Frobenius congruences.** Even (13) at all good primes, (2) at all split primes with vanishing derivative, the full residue condition, and the split unit charts can occur on a transcendental norm-one sequence with independent moving poles. We include the low-depth check because merely inserting unrestricted independent values at square-prime indices would not respect the endpoint \(r=5\).

Fix a choice of \(t,e\), and let \(b_m=[q^m]\Theta(e)\), the weight-one coefficients of the actual first Artin induction in (10). These are ordinary integers of modulus at most \(\tau(m)\): the order-four ideal character is anticyclotomic, so its coefficients are Gaussian integers fixed by conjugation. The form is cuspidal since \(e/e^c=e^2=\kappa\) is nontrivial. At every good unramified prime the corresponding Euler recurrence is exactly \(P_{e,p}\).

Choose a sequence of good split seed primes \(l\) growing at least geometrically with disjoint intervals \([l/2,l]\). For each seed choose \(k=O(\log l)\) distinct good split auxiliary primes \(w\in[l/2,l)\) with \((t/w)=-1\), avoiding all seed primes. There are enough by the prime number theorem in a fixed arithmetic progression; one may, for example, impose one nonsquare symbol at a selected factor of \(t\), square symbols at the other factors, and \(w\equiv1\bmod4\). Write \(\rho_w\bar\rho_w=w\). Subset products of \(\rho_w/\bar\rho_w\), reduced in \((\mathbf Z/l^2)^\times\) at a selected Gaussian place of the seed, take fewer than \(l^2\) values. Take \(2^k>l^2\); two different subsets give the same residue. Their ratio \(u_l\in K^\times\) has norm one, is \(1\bmod l^2\) at both places, and has some nonzero valuation, because all the auxiliary primes are distinct. At its places of support the valuations are \(1\) or \(-1\), and different seeds have disjoint supports.

Now put
\[
                    S_*(n)=\prod_{l^2\mid n}u_l^{\,2 b_{n/l^2}} .
\]
At \(l^2\) its value is \(u_l^2\); these values on square indices are linearly independent in \(K^\times\otimes\mathbf Q\). For a fixed active place above \(w\) in the block of \(l\), the **entire** valuation series, with a sign, is the single genuine cusp form \(2\Theta(e)(l^2 z)\). At each index the two conjugate valuations have opposite signs; these signs may vary with the index. No single Gaussian place is asserted to be pole-free for the whole sequence. At every split place with \((t/w)=+1\) there is no pole at any index. The greatest support prime for a nontrivial term is at most \(\sqrt n\), and the primes over \(w\) giving poles at \(n=l^2\) do not divide that index.

For an inert good \(p\), \(1-V^2\) annihilates the local additive Euler sequence of every contributing seed at every positive exponent, so the corresponding multiplicative filter is identically one, odd or even. At a split good \(p\) not itself a seed, \(P_{e,p}\) again makes the multiplicative filter identically one at every positive exponent. For \(p\) equal to a seed, the only extra impulse after this filter is \(u_p^{2b_n}\) at exponent two, with \(p\nmid n\). The other seed contributions can survive the first filter at exponent zero only, as usual. After \(P_{e',p}\), all the exponent-zero terms are supported at depths at most two. The one extra impulse can remain at depths three and four, as \(u_p^{-2\tau' b_n}\) and \(u_p^{2b_n}\), respectively; both are \(1\bmod p^2\). Hence the high-depth unit and zero-derivative conclusion of (2) and the tame conclusion (9) with reference one hold over their full range \(r\ge3\). After \(Q_p\) the only possible extra terms for \(r\ge5\) are at \(r=5,6\); these carry coefficients divisible by \(p\), respectively \(p^3\), so are \(1\bmod p^{r-4}\) at the required endpoints. Later levels equal one. Thus even the global six-dimensional Frobenius condition (13) holds at both types with its exact lower threshold. One can do this for every fixed \(t\), preserving its own split valuation chart.

For comparison with R236, \(h(S_*(n))\ll n^{o(1)}\): the absolute exponent cost of each seed is at most twice the divisor bound, and its auxiliary support has total logarithm \(O((\log l)^2)\). Up to \(X\) there are \(O(\log X)\) such seed blocks, with all logarithms \(O(\log X)\), whence the logarithm of the common denominator of the first \(X\) terms and their conjugates is \(X^{o(1)}\) as well. The graph is \(A\)-analytic: at a support place \(w\) belonging to \(l\), the possible denominator in degree \(l^2m\) has valuation at worst \(-2\tau(m)\ge-2m\). The triangular graph change is admissible on a ball of radius \(w^{-2/(l^2-1)}\); the logarithm of all losses is bounded by a convergent sum \(O(\sum_l(\log l)^2/l^2)\). Nevertheless its series is transcendental by Eisenstein's finite-denominator-support theorem, using the infinite independent poles at \(l^2\). This comparison supplies a boundary for (13); the actual \(Y\)-slot valuations are products of two cusp forms after finite operations, and the original geometric test is the specified proper projection. Those features are not supplied by the single theta dilation in this model.

**Sources and earlier normalizations.** R195 (3b),(4),(5),(8),(9) for the complete ordinary packet and initial mass; R199 (4) for its fixed vector; R210 (7) for the inert usual-group implication; R212 §§1–3 for the ordinary output stars and their depth-one counts; R225 §2 and R229 (2) for the two exact periodizations; R232 (8)–(10) and R233 (4),(5) for this fixed Gaussian single-slot number and its signed comparison. The double deletion (3)–(7) is what permits use of exactly the latter number at ordinary places.

## Root audit and relation to the two original targets

Root fully read the actual 25,229-byte contributor blob
\(\texttt{0ad9b6587316e33bc955d10c09a45c793050b923}\).
The fixed scalar sequence is exactly that of R232 and R233. The ordinary formula therefore applies to the same characteristic-zero Gaussian numbers as the previous inert formula; it does not change the sequence after seeing the study prime. R236, committed at
[c8bc8530a36c04fd9bec517bd2eb39343ff6c22d](https://github.com/Rogerhu12/math-research-public/commit/c8bc8530a36c04fd9bec517bd2eb39343ff6c22d), supplies the earlier height, split-valuation and analyticity scope.

The four deletion indicators require \(r\ge3\). In the imprimitive case \(x=py\), this ensures that the primitive residual matrix \(y\bmod p\) still has determinant zero, and hence rectangular support. The low-depth cases have not been inferred from that indicator formula. They enter separately through the genuine initial outgoing period and the residue recurrence. Likewise, the \(Q_p\) factor removes the full tame value by its action on the actual integer exponents modulo \(p-1\); it does not replace the original number by its \((p-1)\)-st power.

For the fixed six-dimensional realization, the local polynomial is specified by its roots. The last two are \(p\alpha,p\beta\), which fixes any convention concerning the notation of a Tate twist. At the two split Gaussian embeddings, the norm-one values are reciprocal, so both the unit assertion and the logarithmic congruence refer to the original complete number. The scalar \(\alpha^2-\tau'\alpha+1\) is nonzero in characteristic zero, since its possible vanishing would make a Frobenius root of complex absolute value \(\sqrt p\) a root of unity. It need not be a local unit; its finite valuation is retained in the all-depth converse.

The comparison sequence in §5 is not asserted to be the original quaternionic shell. Its valuation series is one weight-one CM cusp form with a varying dilation, whereas the original valuation series has the two-theta and geometric projection structure described in R236. What it proves is limited and useful: the full displayed Frobenius congruences, split unit charts, cusp valuation sequences, small heights and \(A\)-analyticity by themselves do not force a horizontal violation. An argument using the actual two-theta structure or the original proper projection remains possible and must supply additional information. The conjugate valuations in that model are opposite at each index; the root has made explicit that their signs may change with the index.

At ordinary primes, R243–244 subsequently identify the original first-derivative test more sharply:
\[
 D_{\lambda,p}\ne0
 \quad\Longleftrightarrow\quad C_{d,p}=0
 \quad\Longleftrightarrow\quad
 \Sha(E_d/\mathbf Q)[p^\infty]\ \hbox{is finite},
\]
with \(C_{d,p}\) the actual canonical residual usual-Selmer module. Thus an ordinary all-depth violation here tests that same residual module. At inert primes the already proved R210 implication remains in its recorded direction. Neither the six-dimensional filter nor the comparison model proves such violations for infinitely many different study primes. Both original goals remain open.

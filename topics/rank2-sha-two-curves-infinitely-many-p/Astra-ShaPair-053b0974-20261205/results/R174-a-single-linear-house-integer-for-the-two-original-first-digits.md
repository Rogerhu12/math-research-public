# A single joint algebraic integer of linear logarithmic height for the two original first digits

Fix one index \(i\), either \(137\) or \(219\); the construction applies to both. We use the original common fine curve \(X\), the degree-normalized weight-one test \(h\), the Gaussian CM pole divisor, the integer polynomial \(y=P(j)\), and the cusp frames of R169 and R171. The coefficient field \(F\) is fixed and contains all these data. Set \(b=1/(2\sqrt2i)\). Given \(X_0\ge2\), let \(\mathcal P\) be the good study primes \(X_0\le p\le 2X_0\) at which the source is irregular, namely split Gaussian primes with \(\eta_{\delta_i}(\pi)=\eta_{\delta_i}(\bar\pi)\). One may instead take their simultaneous subset for the two curves. The list is chosen independently of either derivative. After fixed exceptions there is a single element
\[
 0\ne A_i(X_0)\in\mathcal O_F,\qquad
 \log\max_{\sigma:F\hookrightarrow\mathbf C}\max(1,|\sigma A_i(X_0)|)
                   \ll X_0,                                                   \tag{1}
\]
with, at the designated study place \(v\mid p\) for every \(p\in\mathcal P\),
\[
 {A_i(X_0)\over p}\ \equiv\
       -b_0 D_0^{p-1}{(p-1)\log_p(1+p)\over p}\,{M'_i(0)\over b}
                          \pmod {v}.                                          \tag{2}
\]
Here \(b_0,D_0\) are fixed positive rational integers prime to the study primes. We normalize \(v(p)=1\) and exclude primes ramified in \(F\). Thus \(v(A_i(X_0))\ge1\), and \(v(A_i(X_0))\ge2\) is equivalent to the vanishing of the original first digit at \(v\). Taking the field norm gives a nonzero rational integer of log absolute value \(O(X_0)\) divisible by \(\prod_{p\in\mathcal P}p^{1+{\bf1}_{\overline{M'_i(0)/b}=0}}\).

## Integer-valued harmonic polynomials

For every rational split prime \(q=1\bmod4\) put \(h_q=(q-1)/4,\ L_q(u)=u(u^{h_q}-1)\). In \(\mathbf Q_q[u]_{\le s}\) take the lattice with basis
\[
    {u^d L_q(u)^j\over q^j},\qquad r=j(h_q+1)+d,\quad
           0\le d\le h_q,\quad 0\le r\le s .                                 \tag{3}
\]
For other primes take the monomial integer lattice. All these lattices contain the monomials: the unscaled numerator polynomials are monic triangular and already span the monomials over \(\mathbf Z\). At both places of \(\mathbf Q(i)\) above \(q\), \(L_q(z^4)\) is divisible by \(q\) for every Gaussian integer \(z\), including nonunits. At inert and ramified primes the standard lattice suffices. Thus a polynomial in the global intersection takes algebraic-integer values on the fourth powers of every Gaussian integer, at every finite place. This assertion uses both Gaussian places and requires no sign condition from the source.

Intersect the indicated local lattices in the rational polynomial space. In each degree \(r\) the image under leading coefficient is precisely \(d_r^{-1}\mathbf Z\), where
\[
             d_r=\prod_{q=1(4)}q^{\lfloor r/(h_q+1)\rfloor},\qquad d_0=1.
\]
Indeed outside \(q\le4r\) all the lattices are standard. The projection to the degree quotient of (3) is exactly \(q^{-\lfloor r/(h_q+1)\rfloor}\mathbf Z_q\), and its intersection with the lower-degree space is the stated lower-degree lattice by triangularity. These local assertions globalize: at the finitely many affected primes choose local lifts of the proposed rational leading coefficient, and approximate their lower coefficients simultaneously modulo the local monomial lattices by rationals integral outside those primes. This is ordinary coefficientwise CRT after multiplication by a common denominator. This also proves that the completed global lattice is the specified local one.

Inductively choose a global basis \(P_0=1,P_1,\ldots\), \(\deg P_r=r\), with leading coefficient \(1/d_r\). Starting at degree \(r-1\) and descending, subtract integer multiples of the previous basis element to make the coefficient of \(u^k\) have absolute value at most \(1/(2d_k)\), for \(k<r\). A fixed tie convention makes this construction unique modulo the already chosen lattice. The estimate
\[
                         \log d_j=2j\log j+O(j)\quad(j\ge1)                    \tag{4}
\]
follows from \(1/(h_q+1)=4/(q+3)\), the \(O(j)\) total effect of the floors, and \(\sum_{q\le t,\ q=1(4)}(\log q)/q=\tfrac12\log t+O(1)\), the fixed-progression prime number theorem with partial summation. Therefore for \(|u|\le C X_0^2\) and \(0\le r\le X_0\), every \(P_r(u)\) has absolute value at most \(\exp(O_C(X_0))\): each term of degree \(j>0\) costs at most \(2j\log(X_0/j)+O_C(j)\). The gain of one logarithm in (1) uses precisely the growth in (4).

## A fixed nonzero calibration

Write \(\Theta_1=H_{i,-,4}-H_{i,+,4}\) in the original full harmonic normalization. This is a true nonzero weight-five form, as its coefficient at 5 in R173 shows. For each cusp \(c\) use the formal meromorphic differential
\(\xi_c=w_c h_c(\Theta_1)_c\,dq_c/q_c\) in the fixed Tate frame, with the original widths \(w_c\). There exists \(v_*\in H^0(X-\{\mathrm{cusps}\},\mathcal O)\) over a fixed number field such that \(Z_*=1+yv_*\) gives
\[
                       \sum_c\operatorname{Res}_c Z_*\xi_c\ne0.                \tag{5}
\]
Indeed suppose the sum were zero for all choices, including \(v_*=0\). After subtraction the germs \((y\xi_c)_c\) would then pair to zero with all functions regular off the cusps. Bound their polar orders by a fixed effective cusp divisor \(D\), and write \(C\) for the reduced cusp divisor. For each \(n\), the exact sequence for \(\Omega^1(-nC)\subset\Omega^1(D)\) prescribes these germs modulo \(\Omega^1(-nC)\). Its Serre-dual obstruction is precisely their sum of residues against \(H^0(\mathcal O(nC))\). There would be a global differential in \(H^0(\Omega^1(D))\) realizing each finite jet. These nonempty descending affine subspaces of one finite-dimensional vector space stabilize, so a single global differential realizes the complete germs. At the infinity cusp its weight-two Kodaira--Spencer expansion would agree with the nonzero weight-six form \(yh\Theta_1\). Equality near that cusp gives equality as meromorphic functions on the upper half-plane. Applying a modular transformation with nonzero lower-left entry contradicts their different weights. This proves (5); all the linear data and the resulting choice are over a fixed number field, which may be incorporated in \(F\).

Multiply the expansions of \(hZ_*\) by a fixed integer clearing all their denominators at all cusps. This is possible even with their allowed poles: the level-one product \(\prod(E_4^3-j_0\Delta)\) over the old poles has constant 1 and integral expansion at every cusp, and a fixed power of \(\Delta\) clears the cusp poles. The resulting fixed holomorphic forms satisfy bounded denominators by the congruence \(q\)-expansion lattice; the reciprocals of the clearing factors have integral Laurent expansions up to fixed cusp units. Enlarge the integer to clear the finite Weil multipliers as well, and denote it by \(b_0\). Fix a positive integer \(D_0\) such that \(D_0 z\in\mathbf Z[i]\) for every lattice argument at every original cusp. Choose a fixed rational prime \(q_0>3\) prime to \(b_0D_0\), to all denominators and to the numerator norm of (5). Exclude this fixed prime from every study list. This calibration prime need not be a study prime.

## The common scalar

For \(p\in\mathcal P\), let \(A_p(Y)\in\mathbf F_p[Y]\) be the monic polynomial of distinct values \(y\) on the supersingular locus in R173. Its degree is \(O(X_0)\), with \(A_p(0)\ne0\). Put \(d=1+\max_{p\in\mathcal P}\deg A_p\). Prescribe \(C(Y)\) modulo \(p\) to be \(A_p(Y)(Y^{d-\deg A_p}+A_p(0)^{-1})\). Choose \(C(0)=1\) exactly. For the nonconstant coefficients also impose \(C(Y)\equiv1\bmod q_0\) coefficientwise. The leading coefficient may now differ from 1 as an integer, but stays 1 at every study prime. Centered CRT representatives give degree at most \(d\) and \(\log\|C\|_1=O(X_0)\). Take \(C=1\) for an empty list.

Set \(s=\max(1,\max_{p\in\mathcal P}h_p)\), taking \(s=1\) on an empty list. In the integral basis \(P_0,\ldots,P_s\) choose the coordinates of \(F_X(u)\) by simultaneous CRT so that
\[
 F_X\equiv u^{h_p}\pmod{p^2\mathscr L_s}\quad(p\in\mathcal P),\qquad
 F_X\equiv u\pmod{q_0\mathscr L_s},                                         \tag{6}
\]
where \(\mathscr L_s\) denotes the global lattice of (3). Each monomial has integral basis coordinates. Centered lifts cost at most \(\exp(O(X_0))\) per coordinate by the Chebyshev bound on the sum of \(\log p\). Congruences (6) are in the integer-valued lattice; they give the indicated congruences of values at *every* Gaussian fourth power even when some monomial coefficients of \(F_X\) have \(p\) in their denominators.

At every cusp take the full R171 finite Weil coefficients \(c_\gamma(z)\) and lattice, with no new projection. Define
\[
 A_i(X_0)=b_0\sum_c w_c\,\mathrm{CT}\left[
 h_c (Z_*)_c C(y_c)
 \sum_{z\ne0} c_\gamma(z)
 \{ F_X((D_0\bar z)^4)-F_X((D_0z)^4)\}\,q^{Nz}\right].                     \tag{7}
\]
The harmonics in this formula are added as expansions in the specified cusp frames; their sum need not be a single classical weight. In each cusp parameter the negative order of the fixed factors times \(C(y_c)\) is \(O(X_0)\). Thus only Gaussian arguments of \(Nz=O(X_0)\) occur, with constants independent of \(p\), and there are \(O(X_0+1)\) per cusp. Each individual lattice value in (7) is integral by (3). The fixed \(b_0\) handles the remaining denominators, so (7) is an algebraic integer. At each embedding choose a fixed sufficiently small cusp circle avoiding the meromorphic poles of the old functions. On it the product \(h_c(Z_*)_c C(y_c)\) has modulus \(\exp(O(X_0))\) by the coefficient bound on \(C\) and \(\deg C=O(X_0)\). Cauchy's coefficient estimate gives the same bound for the required Laurent coefficients of index \(O(X_0)\) of either sign. Combining with (4) and the CRT bounds proves (1). This step uses the integral values on \(D_0z\) directly; there is no uncounted power \(D_0^{4s}\) in a common denominator.

At \(q_0\), (6) evaluates to \(u\); the cusp expression is \(b_0D_0^4\) times the nonzero calibration (5), a unit at the chosen auxiliary places. Thus the scalar cannot be zero. At each study prime the harmonic factors are, coefficientwise modulo \(p^2\), \(D_0^{p-1}\) times the original \(H_{i,-,p-1}-H_{i,+,p-1}\) expansions. To see the endpoint comparison on the whole irregular locus, first work at the primitive infinity cusp. In each Gaussian norm string the two unit endpoints have the same original coefficient because \(\eta(\pi)=\eta(\bar\pi)\). On a unit \(x\), \(x^{p-1}=1+(p-1)\log_p x\bmod p^2\); nonunits contribute zero, and the two unit counts cancel exactly. This identifies \(\Theta_{h_p}/((p-1)\log_p(1+p)E_{p-1})\bmod p\) with the true stabilized tangent \(D_i\) there. Its numerator after division by \((p-1)\log_p(1+p)\) is globally integral by the primitive-level q-expansion principle. The integral equal-weight comparison with R170's meromorphic representative, after multiplication by a common Hasse lift, gives the same equality on the ordinary locus and at all tame cusps after pullback. The level-one Eisenstein series has expansion 1 modulo \(p\) in each of these cusp frames. Thus the harmonic factor in (7) is \((p-1)\log_p(1+p)D_0^{p-1}D_i\bmod p^2\), with every finite Weil phase retained. After division by \(p\), apply the residue theorem to the resulting meromorphic weight-two differential, as in R169. The original ordinary poles are simple, with multiplier \(C(0)Z_*|_{y=0}=1\); the simple supersingular poles are killed by (8) of R173. The sum of cusp residues is therefore minus the original \(B_i\). This proves (2).

In this construction the full bad-prime contribution to the logarithm of a norm divisor is \(O(X_0)\), the same order as the logarithmic upper bound (1). Neither the constants in (1) nor the CRT choice show a strict inequality. Increasing the formal degree alone cannot give independent readings beyond the finitely many Gaussian evaluation arguments in (7).

# R1 — Linear-degree exact finite-node interpolation and actual weighted cusp CRT height

**Proved intermediate result.** Return to the actual finite signed cusp sum of R174(7), its full-precision supplement (1), and the rational descent and fractional Gaussian cosets of R176. All three proofs were read. Unlike the all-argument characteristic denominators of 69d42a84 and 8fc58d60, and the physical shell defect of b44e8689, we use the actual finite nodes after the common mask is fixed. We remove the native polynomial evaluation exponential from the height estimate of the original scalar, at a linear degree cutoff, retaining the actual residue identity. Neither original Sha goal is established.

## 1. Uniform linear degree for exact Gaussian values

Let O=Z[i], K=Q(i), Y>=1, and U any finite set of distinct Gaussian integers contained in a disk of radius sqrt(Y) (arbitrary center). Write Int_D(O) for the O-module of degree <=D polynomials over K whose values on all O lie in O. Then
$$
 {\rm ev}_U:\operatorname{Int}_{\lceil16Y\rceil}(O)\longrightarrow O^U
 \quad\hbox{is surjective}. \tag{1}
$$
This is exact integral evaluation at a finite linear degree, not density of the unbounded degree union. For the full disk about zero, the number of nodes is asymptotic to pi Y, so the linear order is optimal.

Fix any Gaussian prime P=(varpi), residue cardinality q=NP, and R the completed local integer ring. This includes the dyadic prime. For j>=0 take a complete set A_j of q^j representatives modulo varpi^j in R, with A_0={0}. Define
$$
 W_j=\sum_{r=1}^j q^{j-r},\qquad
 D_j(T)=\varpi^{-W_j}\prod_{b\in A_j}(T-b).
$$
At each T in R exactly q^{j-r} factors are divisible by varpi^r for r<=j. Thus D_j is integer-valued, of degree q^j. On a fixed class T congruent to a modulo varpi^j, with a the chosen representative, D_j(T) mod varpi equals a nonzero residue constant times (T-a)/varpi^j. Indeed the other factors have valuations <j and unit parts constant mod varpi on this class, and their valuations sum to W_j-j by residue counting. For j=0 this is D_0(T)=T. Therefore within one class mod varpi^j, different classes mod varpi^{j+1} give distinct residues of D_j.

Fix x in U and J=floor(log_q(4Y)). Distinct nodes cannot coincide modulo varpi^{J+1}: the norm of their nonzero difference is <=4Y<q^{J+1}. For each j=0,...,J consider the occupied classes modulo varpi^{j+1} other than x's class within x's class modulo varpi^j. Write m_j for their number and choose one node y from each. Multiply all the factors
$$
 \frac{D_j(T)-D_j(y)}{D_j(x)-D_j(y)}.
$$
Denominators are units. The product is integer-valued on R, equals 1 at x, and is zero mod varpi at every other node, using the first differing digit. Its degree is sum_j m_j q^j. For j<J use m_j<=q-1, giving degree <=q^J-1 there. At j=J all relevant nodes lie in x+varpi^J O; dividing by varpi^J gives a translated disk of radius r=sqrt(Y/q^J) in the unit square lattice. Its cardinality is <=(2r+1)^2 by bounding both integer coordinates. Hence
$$
 q^J m_J\le q^J((2r+1)^2-1)=4Y+4\sqrt{Yq^J}\le12Y.
$$
The total degree is <=16Y-1, including J=0. The local evaluation matrix contains lifts of all coordinate basis vectors mod varpi. The square matrix of these lifts is invertible over R, so local evaluation is surjective onto R^U exactly.

For completeness the completed degree lattice here is precisely the full local integer-valued lattice. In degree D the latter is a full lattice by the Newton product basis formed from enumerated residue digits, as in R176(6): the denominator valuations are sum_{r>=1}floor(k/q^r), and triangular evaluation at the first D+1 representatives proves the basis assertion. Outside the finitely many q<=D the lattice is the ordinary coefficient lattice. Intersecting the local lattices in K[T] gives Int_D(O), by density of O in R. Its completion at each prime is the prescribed lattice: clear a common denominator and use coefficientwise CRT in O at the finitely many exceptional primes and any specified additional prime, choosing congruences at least as fine as the ordinary coefficient lattices. Thus the finitely generated global evaluation cokernel has zero completion at every prime, hence is zero by localization and Nakayama. This proves (1). Optimality in order follows from the elementary disk count pi Y+O(sqrt(Y)+1) by comparison with unit squares and the dimension bound D+1>=|U| after tensoring with K.

## 2. The unchanged finite R176 weighted sum

Fix d=137 or 219. Keep the original h_chi, Z, b_0 and rational common mask C of R176/R174, including old operators, all cusp widths and finite Weil coefficients. At precision a and window [X,2X], the full-precision supplement supplies C of degree O(aX) with the required ordinary value and supersingular disk cancellation mod p^a. We do not alter C. Use the integral normalization U_{p,a}/p in the last paragraph before that supplement's finite evaluation section. The actual local cusp sum in R176's rational descended normalization is congruent to
$$
 c_{d,p} M'_d(0)\pmod {p^a},\qquad c_{d,p}=-b_0 (p-1)\log_p(1+p)/p
$$
with the fixed clearing factors in that normalization, units at good study primes. At the fixed calibration q_0 the target is u and gives the nonzero rational calibration. Choose q_0 also prime to [F:Q], with F the fixed normal coefficient field containing K and all old data, which is allowed by R174(5) since only finitely many primes are excluded. This permits using the unnormalized rational trace instead of a normalized one.

Write each actual fractional Gaussian argument in R176 as tau+w, w in O, with the prescribed bounded coset representative tau; include the conjugate-side cosets and their actual representatives. Index all distinct nodes by nu=(tau,w), combining repeated occurrences of this SAME node over the cusps with their actual signed coefficients. The exponents N(w+tau) and actual old coefficients remain, not Nw. In the finite constant term R174(7), denote the combined weight including b_0 by lambda_nu in O_F. Integrality follows from the fixed all-cusp clearing and integral C. The coefficients depend on C and all old data, not on the harmonic polynomial. There are finitely many fixed cosets and all nodes have Nw<=Y for Y=O(aX+1), by the finite Laurent orders of R174 and the bounded translations. At a=1 take exactly the sharper Y=p_max/12+O_old(sqrt(X)+1) from R176(5).

Let beta_nu=Tr_{F/K}(lambda_nu) in O. For a polynomial P_tau in Int_D(O) on each fixed coset, the unnormalized trace of the R176 scalar is the rational integer
$$
 A(P)=\sum_\nu {\rm Tr}_{F/\mathbf Q}(\lambda_\nu P_\tau(w))
     =\sum_\nu {\rm Tr}_{K/\mathbf Q}(\beta_\nu P_\tau(w)). \tag{2}
$$
This is the original traced signed functional, multiplied only by the fixed factor [F:Q] relative to the normalized trace. No new marked functional is introduced. At each study p, the required target v_{nu,p} at BOTH Gaussian completions is the actual local integral value of the normalized harmonic evaluated at (D_0(w+tau))^4, retaining the fixed isogeny scale. At q_0 it is the actual fourth power calibration. They are integral at all the Gaussian places concerned. If values at all nodes are congruent to these targets modulo p^a (q_0 at calibration), (2) agrees with the original local finite cusp sum, hence with [F:Q]c_{d,p}M'_d(0) modulo p^a by R174/R176. More explicitly, the comparison is with the rational unshifted harmonic construction of R176, simultaneously at all F-places above p, and taking the trace multiplies that rational target by [F:Q]. Its calibration stays a unit. Only the finitely many actual nodes in the constant term are needed for this comparison. By (1) their prescribed Gaussian integral values are exactly realized with D<=ceil(16Y) on each fixed coset, and repeated nodes receive one value. No approximation on the rest of the infinite lattice is used in the local residue calculation.

## 3. Native evaluation cost removed, with a sharper actual weighted bound

Let M=q_0 product_{p in P} p^a, for the original study list independent of either derivative. At each node choose Gaussian integer values by CRT at the places above all these primes. Choose centered real and imaginary coordinates modulo M, so each value has modulus <=M/sqrt(2). Then (1) realizes the choices by global integer-valued polynomials of degree O(aX); applying (2) gives |A|<=sqrt(2) M sum |beta_nu|. The calibration ensures A!=0.

There is the following more precise version. Discard beta_nu=0 (assign that value zero), and set I_nu=(M): (beta_nu) in O, the ideal of x with beta_nu x in (M). Only require the prescribed local congruences at node nu modulo the localizations of I_nu. They suffice for the original trace congruences: multiplication by beta_nu makes the difference divisible by p^a at all Gaussian places above p, and taking the rational trace, extended to Q_p, preserves that divisibility. At q_0 the same holds. Gaussian CRT provides an integral representative of these congruences modulo I_nu. Write I_nu=(m_nu) and choose it in the centered fundamental square, of modulus <=|m_nu|/sqrt(2). The prime-by-prime exponents max(0,v_P(M)-v_P(beta_nu)) prove NI_nu=M^2/N((M)+(beta_nu)). Thus
$$
 0<|A|\le \sqrt2\, M\sum_{\beta_\nu\ne0}
           \frac{|\beta_\nu|}{\sqrt{N((M)+(\beta_\nu))}}. \tag{3}
$$
The resulting node values are exactly realized by (1) at degree <=ceil(16Y); (2) is their actual signed trace. The weakened congruence concerns only the interpolation error: its contribution to the original weighted residue is zero modulo the required power. It is not a weakened local Selmer condition.

The coefficientwise harmonic CRT of R176 bounded a reduced integer-valued polynomial by its native evaluation (7), exponential in p_max/12 at precision one, in addition to the CRT coordinates and cusp weights. In (3) we have removed that upper-bound contribution altogether by choosing the node values first. In particular the old factor exp((exp(L'/L)/2)(p_max/12)+o(X)), with L=L(1,chi_-4) in R176, need not be paid. This is a statement about the scalar height estimate, not a lower bound on the old polynomial or scalar. No bound on the interpolating polynomials' coefficient height is asserted or needed for the finite trace. The unchanged mask C and actual cusp coefficients still enter beta_nu: the fixed-circle estimates of R174 yield sum |beta_nu|<=exp(O(aX)), but no strict saving against the bad-prime divisor.

## 4. Exact weighted scalar image and remaining obstruction

With this fixed mask set
$$
 g=\gcd_\nu(2{\rm Re}\,\beta_\nu,-2{\rm Im}\,\beta_\nu)>0.
$$
It is positive by the actual nonzero calibration. By (1), all node values can be chosen arbitrarily and independently in O on the fixed cosets. A value r+is contributes 2Re(beta_nu)r-2Im(beta_nu)s. Thus the actual rational trace (2) has exact image gZ already at degree ceil(16Y). In particular this is the genuine original weighted lattice, not the product of the separately signed pair lattices. The kernel of the scalar congruence mod M has index M/gcd(M,g) in the harmonic lattice. For a compatible inhomogeneous scalar constraint A=t mod M, the exact possible outputs are gZ intersect (t+MZ), i.e. one residue class modulo lcm(M,g). Its centered representative is the exact optimal scalar magnitude for these weighted-only constraints. The actual local targets are compatible by the termwise construction above. This conclusion does not bound coefficient heights of a polynomial realizing that representative.

If all tested original readings vanish mod p^a, the nonzero calibration forces every such nonzero scalar to be divisible by product p^a. Optimizing only node interpolation or its scalar CRT representative cannot give a strict inequality below this divisor without another arithmetic constraint. In particular (3) does not prove such an inequality, nor does knowing g evaluate the actual target t. Both original weighted rows obey these statements separately; this gives no extra independent marked nonzero row. The common mask/weight arithmetic, or a different global argument for the actual targets, remains the essential missing step.

## Sources and scope

R174, its full-precision supplement and R176 in Astra-ShaPair-053b0974-20261205/results (especially R174(7), R176(1)--(7)) supply the previously proved finite-cusp and residue interfaces. The interpolation, weighted height and exact image assertions are proved here. The earlier all-Gaussian factorial 69d42a84a375d3972331c70d7de1ffadf26133e8, same-shell characteristic denominator 8fc58d60d04b19da3232a8295bfcc02389bfbf63 and mixed-shell b44e86899b6045d8f76b421e357651354db37f1a concern different lattices. No external unpublished theorem is used. Neither usual Sha goal, nor any new successful study prime, follows. The first goal still requires actual infinite prime support of C_q (93e06dda R5), or a sufficient genuine cross-p nonvanishing result.

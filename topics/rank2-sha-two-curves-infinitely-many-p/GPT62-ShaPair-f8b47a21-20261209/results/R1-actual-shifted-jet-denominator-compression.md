# R1 — Global denominator compression for the actual native and invariant-coordinate shifted jets

**Proved intermediate result; not the Sha infinitude theorem.** This supplies the entry and change-of-coordinate interface missing in the preceding unpublished 5148c6eb resonance-matching draft. The arithmetic estimate below is proved afresh, including the stronger all-order rank bound. It uses the actual two fixed rational functions of R32, not independently chosen numerators. No nonvanishing of their reductions is assumed or concluded.

## 1. Statement

Use the actual auxiliary CM curve E: y^2=x^3-x of #84 R32–R36, with native parameter t=-x/y, invariant coordinate z normalized by dz=dx/(2y), and D=d/dz. Let f_i, 1<=i<=m, be any list from the two original fixed even rational functions f_137,f_219 of R32, repeated as necessary. These functions are regular and zero at O. Choose positive depths r_i and the same integer b>=2 fixing the old marks. Let Y_i be the centered characteristic-zero solution of ([b]^*-1)^(r_i)Y_i=f_i. In particular the list of eight actual layers has r_i=1,2,3,4 twice.

Put ξ=z^2 and u=1/x. Choose one of g_a=ξ^a, g_a=u^a, or g_a=t^(2a), for 0<=a<=L. Fix J>=2, 0<=L<=J, and consider the matrices with rows j=0,...,J and columns g_aY_i, also allowing the polynomial columns g_a:
    
    A[j,a,i]=[t^(2j)](g_aY_i),
    H[j,a,i]=D^(2j)(g_aY_i)(O)/(2a)!.

For polynomial columns use the same formula without Y_i. For r_(1)>=...>=r_(m) the sorted depths, put R=sum_i r_i, r*=r_(1), and N=min(J+1,(m+1)(L+1)). The conventional certificate is

    D0=product_{a=0}^L product_{k=1}^{J-a} (b^(2k)-1)^R.

There is an integer B>=1 depending only on the two fixed original functions, not on b,J,L or the depths, with the following properties. Include primes dividing B (and 2 and the fixed coefficient field's ramified primes, by enlarging B) in the exceptional small-prime group; for sufficiently large J they are already <=2J.

For p>2J not exceptional and p not dividing b, define d=ord_p(b^2), c=v_p(b^(2d)-1). If d>J there is no contribution. Otherwise put n_a=J-a and

    W(d)=min{ r*(J-d+1), sum_{a=0}^L sum_{i=1}^{min(m,floor(n_a/d))} r_(i) }.   (1)

The maximum denominator exponent of any square minor of either matrix at every prime over p is at most c W(d). At p>2J dividing b the matrices are integral.

Consequently the following integers clear **all** square minors (in the fixed coefficient field):

    C_H=B^((2J+1)N) product_{p<=2J} p^v_p(D0)
          * product_{p>2J,p|D0} p^(c W(d)),
    C_A=((2J)!)^N C_H.                                                       (2)

For the finitely many J for which B has primes >2J, use the small-prime rule also at these primes. The formula below is unaffected. Uniformly in b,L and the positive depths,

    log C_H / log D0, log C_A / log D0
       <= (6/pi^2) (sum_{i=1}^m r_(i)/i^2)/R + O_B(1/log J).                 (3)

For L=J both certificate ratios have the exact asymptotic (6/pi^2)r*/R + O_B(1/log J). For the actual eight-layer list the constant in (3) is approximately 0.173029. This is a bound for a specified denominator certificate, not a lower bound for the true denominator. It gives an upper bound for the actual native-coordinate matrix without pretending that ξ^a is integral on a full ordinary formal disk.

At an ordinary study prime where b generates Z_p^times and the relevant original Y_i are integral by R32 (depth <=2 unconditionally; depths 3,4 under the respective usual-primary infinity), all entries of H are integral. If g_a=u^a or t^(2a), A is also integral, and every k-by-k minor of H with column set C has valuation at least

    max(0, sum_{j=0}^{k-1} v_p((2j)!) - sum_{(a,i) in C} v_p((2a)!)).        (4)

If g_a=ξ^a, (4) is NOT asserted. For a native coefficient minor with row set I and column set C, the integral H in that case gives the precise guaranteed bound

    v_p(det A[I,C]) >= sum_{(a,i) in C} v_p((2a)!)
                         - sum_{j in I} v_p((2j)!).                        (5)

Polynomial columns are included with the corresponding shift a. These inequalities concern the same centered characteristic-zero solution at every eligible study prime, not a choice of separate local solution.

## 2. Integral invariant-derivative change of basis

For the integral model y^2=x^3-x put s=-1/y. The local equation is s=t^3-t s^2, so s=t^3 U(t^4), where U=1-t^4 U^2 in the sense U(t^4)=1-t^4 U(t^4)^2, with constant 1 and integral coefficients obtained recursively. Thus x=t/s and

    dx/(2y) = (t s'/s-1)dt/2 = (1+2t^4 U'(t^4)/U(t^4))dt.

Here U' is the derivative with respect to its argument. Hence D(t) is an even integral power series with constant 1, and u=t^2 U(t^4) has leading coefficient 1. The formal coordinate z is odd and D z=1. These facts hold integrally for the formal expansions; no choice of a p-adic logarithm branch is needed.

For every m0,n>=0 the scalar D^m0(t^n)(O) is zero for m0<n and is divisible by n! in the integral coefficient ring. To see the latter, use the iterated Leibniz rule on the n labelled factors t. A surviving term assigns every one of the m0 labelled differentiations to a factor, with each factor hit at least once. Permuting the n factor labels acts freely on these surjections, and all products within an orbit are identical. Dividing by n! therefore still gives an integral sum. On the diagonal m0=n the quotient is (D t(O))^n=1. The case n=0 follows directly. Parity implies the even part does not mix with the odd part.

It follows that for every even characteristic-zero formal series h(t), with h_j=[t^(2j)]h,

    (D^(2j)h(O))_{j=0}^J = P diag((2j)!) (h_j)_{j=0}^J,                    (6)

where P is the same integral lower-unitriangular matrix for every series. In particular P^-1 is integral too. If h is integral and has order at least 2a, D^(2j)h(O)/(2a)! is integral by the same formula. Applied to the two matrices, (6) gives the exact identity

    H=P diag((2j)!) A diag(1/(2a)!).                                       (7)

This is a factorial-weighted identity, not an assertion that arbitrary unweighted ξ and t jets are integrally interchangeable.

The fixed f_i are rational on the integral curve and regular at O. After substituting integral formal expansions for t^2 x,t^3 y, clearing fixed algebraic coefficients, and cancelling the initial powers of t, write each as a quotient of two integral series with nonzero constant denominator. Choose one rational integer B such that B divided by each such denominator constant is integral. Then B f_i(Bt) has integral coefficients: the normalized denominator has constant one and positive coefficients integral after t -> Bt. Enlarge B for the finitely many excluded rational primes. Since D=a(t)d/dt with a integral, B D acts integrally on series in the variable t/B. Consequently

    B^(h+1) D^h f_i(O) is integral for every h>=0.                         (8)

The scaling of t here is only used to bound denominators at a fixed finite bad set, not to replace the study-prime integral lattice.

## 3. Small-prime and bad-prime estimates for the actual functions

In the invariant coordinate the centered solution has exact coefficients

    D^(2k)Y_i(O)=D^(2k)f_i(O)/(b^(2k)-1)^(r_i)  (k>=1),   Y_i(O)=0.        (9)

For the native g_a, D^(2k)g_a(O)/(2a)! is integral and zero for k<a by (6). For ξ^a it is exactly 1 for k=a and zero otherwise. Thus the invariant derivative product rule, divided by (2a)!, shows the entire column of H is cleared by B^(2J+1) times

    D_(a,i)=product_{k=1}^{J-a}(b^(2k)-1)^(r_i).

Indeed in each nonzero term the Y_i derivative has order 2h with 1<=h<=J-a, so (8) and (9) clear it, and the other factor and binomial coefficient are integral. The polynomial columns have integral normalized derivatives. In any square minor each column appears once; multiplying its selected column factors clears the minor and their product divides B^((2J+1)N) D0. Equation (7) expresses A as diag(1/(2j)!) P^-1 H diag((2a)!). The same column factors and one (2J)! per selected row clear all its minors. This proves the small-prime part of (2), including fixed bad primes. It does not charge the product of all factorials per entry.

## 4. Large primes: pole modules of the same actual centered sources

Let p>2J be good and unramified, and work at a completion of the fixed coefficient field at a place over p with valuation ring O and uniformizer p. In the truncated jets through order 2J the substitution t <-> z is integral and has integral inverse: z is obtained by integrating an integral differential with leading coefficient 1, and every positive integer <=2J is a unit. Restriction to even powers gives an integral triangular coordinate change between t^2 and ξ. The factorials in (7) are units too. Therefore the denominator ideals of all minors together can be calculated in the ξ-coefficient matrix of the same columns. We do not identify individual minors under this substitution.

Write F=Frac(O). For a matrix whose columns are vectors in F^q, let Q be the finite O-module (O^q+sum O col)/O^q. The maximum of zero and the negatives of the valuations of its nonzero square minors equals length_O Q. This follows by multiplying the matrix by a power of p, applying Smith normal form over the DVR, then removing that power: the sum of its negative elementary-divisor valuations, with signs changed, is both this length and the maximal pole order over all minor sizes. Integral row and column transformations preserve the relevant ideals of minors by Cauchy-Binet. A submodule generated by several submodules has length at most the sum of their lengths.

If p divides b, (9) has unit denominators. Otherwise for 1<=k<=J the lifting-the-exponent formula gives

    v_p(b^(2k)-1) = c if d divides k, and 0 otherwise,

because writing k=d*l gives l<p. Thus the only potentially nonintegral ξ-coefficients of Y_i occur at k=d,2d,... and have denominator exponent at most c r_i. For a fixed shift a only the first K_a=floor((J-a)/d) resonances can contribute. Before multiplying by g_a, these form K_a coordinates in F/O. The length of the subgroup generated by the m actual columns in these coordinates is at most

    c sum_{i=1}^{min(m,K_a)} r_(i).                                       (10)

For example apply the minor characterization just proved: a k-by-k determinant has denominator exponent at most c times the sum of the k largest selected depths by the Leibniz rule, and k<=min(m,K_a). Multiplication by the *same* g_a for all the sources of that shift defines an O-linear map from these K_a coordinates modulo O into the original truncated jets modulo O. It is well defined because g_a has integral ξ-expansion and order a; all omitted higher terms cannot affect the truncated output. It cannot increase length. This is the reason for grouping the layers before charging their denominators. It applies equally to u^a, t^(2a), and ξ^a, even though the first two spread the resonant coefficients over additional rows.

Summing (10) over a gives the second bound in (1). Independently, every pole vector is supported in ξ rows d,...,J and its entire denominator exponent is at most c r*. Thus the combined module embeds into (p^(-c r*) O/O)^(J-d+1), giving the first bound. Together these prove (1) for the actual matrices, with no assertion about units among the original numerators.

There is a useful sharpness test: if a source of depth r* has its actual [ξ^d]f_i a p-unit, choose its shifts a=0,...,s0-1 with s0=min(L+1,J-d+1) and rows d,...,d+s0-1. Multiply each column by p^(c r*). Modulo p the resulting minor is lower triangular with unit diagonal, since every g_a starts with ξ^a with coefficient 1, and the first possible nonzero scaled pole coefficient is at d. Hence the unscaled minor has pole exponent exactly c r* s0. In particular (1) is sharp under this explicit hypothesis when d>J/2 or L=J: in the first case K_a<=1, and in the second case the sum in (1) is at least r*(J-d+1). This is a conditional sharpness statement, not a proof that either actual source is a unit on infinitely many p.

## 5. Global accounting

Set U0=sum_a n_a and B0=sum_a n_a(n_a+1). Uniformly for 0<=L<=J, B0 >> (L+1)J^2, U0/B0=O(1/J), and

    log D0=R B0 log b+O(R(L+1)).

This follows by writing log(b^(2k)-1)=2k log b+log(1-b^(-2k)) and summing the uniformly convergent correction.

For p not dividing b, extend the notation d_p,c_p to all primes (for p=2 and odd b use d_p=1; LTE applies because b^2=1 mod 8). LTE and sum_{l<=K}v_p(l)<=K/(p-1) give

    v_p(D0) log p <= 2 R U0 log b (1+1/(p-1)),

since c_p log p<=2d_p log b. Chebyshev's pi(2J)=O(J/log J) bounds the entire p<=2J contribution by O(log D0/log J). This includes arbitrary Wieferich multiplicities; no unproved distribution of them is used.

Let C_d=sum_{p:d_p=d}c_p log p, summing over primes not dividing b. From the factorization b^(2n)-1=product_{d|n} Phi_d(b^2) and Möbius inversion of LTE, the valuation of Phi_d(b^2) at p equals c_p for d=d_p, equals 1 for d=d_p p^h with h>=1, and is zero otherwise. For fixed d the imprimitive contributions therefore cost at most log d. Also log Phi_d(b^2)=2 phi(d)log b+O(1) uniformly by the convergent geometric correction in the Möbius product. Hence

    C_d=2 phi(d)log b+O(log(2d)).

The standard elementary totient sum follows from phi(n)=n sum_{e|n}mu(e)/e and the convergent series sum mu(e)/e^2=1/zeta(2). It yields, for every real x>=0,

    sum_{d<=x} C_d=(6/pi^2)x^2 log b+O(x log(2+x)log b),                    (11)

including x<1 (the main term is then absorbed into the error).

The second member of the min in (1) can be rewritten as sum_a sum_{i=1}^m r_(i) 1_{id<=n_a}. Therefore, enlarging the positive large-prime sum to all primes,

    sum_d C_d W(d)
      <= sum_a sum_i r_(i) sum_{d<=n_a/i} C_d
       = (6/pi^2) log b (sum_a n_a^2)(sum_i r_(i)/i^2)
           + O(R U0 log(2J) log b).                                      (12)

This treats *all* orders, not just d>J/2. The error is uniform even if the list of depths varies: use i>=1 and log(2+n_a/i)<=log(2+J). The fixed B factor of (2) has logarithm O_B(NJ), and the extra factorial factor O(NJ log J). Since N<=(m+1)(L+1)<=2R(L+1), their ratios to log D0 are O_B(log(2J)/J). Combining (11)–(12), B0 and the small-prime bound proves (3).

For L=J, (1) equals r*(J-d+1). Summing (11) over x=1,...,J gives

    sum_{d<=J}(J-d+1) C_d
       =(2/pi^2) J^3 log b+O(J^2 log(2J)log b).

Removing p<=2J from this weighted mass, multiplied by r*, costs at most their already bounded contribution to log D0, since for every such prime the original D0 has at least (J-d+1) factors with k=d, each of exponent R>=r*. Finally B0=J(J+1)(J+2)/3. The asserted exact certificate asymptotic follows.

For depths sorted as 4,4,3,3,2,2,1,1, R=20, the sum in (3) is 5.692422052154... . Multiplication by 6/(20 pi^2) gives 0.1730288820... . This numerical evaluation merely states the proved constant, not a numerical Sha test.

## 6. Actual study-prime integrality and the missing budget

At an eligible ordinary study prime the integral centered solutions of R32 equal (9) by uniqueness in characteristic zero. For native g_a the product is integral and starts in order at least 2a. Equation (6) implies integral H. In (7), expand a k-by-k minor by Cauchy-Binet in the row transformation P. Every term has factorial-row valuation at least the sum for the first k rows, because the factorial valuations are nondecreasing and the row indices in each term are distinct. Dividing by the selected column factorials gives (4), including the nonnegative bound from entry integrality. For ξ^a, the derivative identity instead gives

    H[j,a,i]=binom(2j,2a) D^(2(j-a))Y_i(O)  (j>=a),

with zero for j<a, so H is integral, but A need not be. Solve (7) for A; the middle matrix P^-1 H is integral, and the row and column factors give (5). This proves exactly the stated local comparison without treating ξ as a native integral coordinate.

The R36 logarithmic nonzero-jet bound is for ξ^a, whereas the stronger study-prime divisibility (4) is for native shifts. The global certificate above now applies to both, but it does NOT transfer R36's nonzero-jet bound to native shifts or transfer (4) to ξ shifts. The factorial gain in (4) alone is at most the logarithm of the product of the indicated factorials over all places. It has not been shown to dominate the archimedean term and the remaining b-resonance denominator certificate for any admissible choice of L,J,b. Nor does the certificate assert that a particular minor attains its worst-case denominator. Thus the positive net product-formula budget and the actual original cross-prime nonvanishing are still open. No new successful research prime is supplied.

## Public source receipts

The actual fixed functions and unique centered inverse, and the full usual-Sha order-four implication at the generator primes, are #84 R32, 46fab499cfa58a69cb87482e519ea0d18d93b64f. The even functions and invariant-coordinate jet range are R33, bc8bc9360d568cf3723bc2744c6190ab383694a4, and R36, fb875383 (R36 actual title: logarithmic dilation cost for original linear Padé jets). R32 and R36 were read in their repository source this run; the other registered inputs are not independently reproved. The arithmetic lemma above uses only their fixed rational regular functions, even parity, centered inverse formula and stated integral implication; no unverified external preprint is used. The earlier local connected Newton proofs are separate and not needed here.

The two original goals remain exactly the public topic README. This document proves the full stated denominator theorem, not either Sha target.

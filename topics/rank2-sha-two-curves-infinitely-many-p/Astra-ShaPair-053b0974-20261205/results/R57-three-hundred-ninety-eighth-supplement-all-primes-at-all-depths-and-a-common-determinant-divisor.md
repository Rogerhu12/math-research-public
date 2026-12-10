# R57.398. One rational test, at every large prime and all depths, and the other ordinary residue classes

Use $R_d(j)$ from R392 and $d=137,219$ with donors $b=1,3$, respectively. For every sufficiently large odd prime define
$$
        N_p=p-\chi_{-4}(p),\qquad h_p=N_p/4,\qquad
        c_d(p)=\operatorname{corank}_{\mathbf Z_p}
                               \mathrm{Sha}(E_d/\mathbf Q)[p^\infty].
$$
There is a positive integer $m_{d,p}\ge1+c_d(p)/2$ such that
$$
 \begin{split}
 v_p R_d(h_p n)&\ge m_{d,p}(1+v_p n)\qquad (n>0),\\
 v_p R_d(h_p p^t)&=m_{d,p}(1+t)+b_{d,p}\quad(t\gg_{p,d}1),
                      \qquad b_{d,p}\in\mathbf Z_{\ge0}.                \tag{1}
 \end{split}
$$
Moreover $m_{d,p}=1$ **if and only if** $c_d(p)=0$. Thus for either splitting type a witness at a **single** $n$ that $v_p R_d(h_p n)<2(1+v_p n)$ proves the original primary finite, and finiteness guarantees such a witness on the powers of $p$. In particular G1 fails precisely if for every sufficiently large $p$, every positive integer $n$ and both $d$, one has
$$
                         v_p R_d(h_p n)\ge 2+2v_p n .                  \tag{2}
$$
All the values here are nonzero rationals. This is a condition on two fixed sequences whose positive integer values are specified before choosing $p$.



## The central branch

For inert $p$ take $2m_{d,p}=\operatorname{ord}_T\mathscr L_d$, using the signed integral Rubin generator in R396. R306's ground control inequality and the rank-two Kummer sequence give $2m_{d,p}\ge2+c_d(p)$. R396 proves the parity, nonidentity and the equivalence of order two with finiteness. Its equality (1) now gives (1) above: the denominator generator is a unit, the argument has valuation $1+v_p(n)$ and at sufficiently high valuation the first nonzero Taylor term has strictly the least valuation. Its leading coefficient is integral. The left side of (1) is a valuation of a rational root, so the constant after division by two is an integer.

For split $p$ take $m_{d,p}=a_d(p)$ of R372. R243–244 identify $2a_d(p)$ with the length at the augmentation of the anticyclotomic module; by R244 (2) it is at least $2+c_d(p)$ and equals 2 exactly for $c_d(p)=0$. To record why the upper specialization in (1) holds, take the same individual comparisons as in R391 (3a). The quotient of the Katz functions has numerator of order $2a_d(p)$ and unit denominator. The two copies of each study multiplier are units at every positive $s=(p-1)n$, since the correction is a unit times $p^s$. The old correction factors are units at sufficiently large $p$ on the entire ground component: each of their ground values is a nonzero fixed algebraic number, and the unramified weight powers reduce to the ground ones. In the common CM frame the weight argument is a unit multiple to first order of $(1+p)^{2s}-1$, with valuation $1+v_p(n)$ (R372). Inversion of the parameter does not change this. Therefore the first nonzero coefficient controls the valuation for all sufficiently large $t$ at $n=p^t$, just as in the inert case. All these calculations concern the primitive ratio $R_d(s/4)^2$, and the $p^s$ factors were treated **only in valuation**. This proves (1) and (2), including the converse on an unbounded sequence. In R395 (2) the forced gcd divisor under failure becomes the square of the entire product in R395 (1).

## Integral interpolation on the other split branches, with the exact size of the discarded terms

Here is a complementary assertion giving a common normalization on **all** split branches, not only multiples of $p-1$. It avoids assuming that a study Euler factor involving $p^s$ is analytic at zero. In R391 write
$$
                  V_a(s)=2^{s/2} I_a(s)/a^{s+2}.
$$
Up to a common geometric unit $\lambda_p^s$, these numbers are actual moments of integral measures on $\mathbf Z_p$. Concretely there are bounded measures $\mu_{a,p}$ with values in the integers of the completed maximal unramified extension such that
$$
       V_a(s)=\lambda_p^s \int_{\mathbf Z_p} u^s\,d\mu_{a,p}(u),
                      \qquad a=1,3,137,219,\qquad 4\mid s.               \tag{3}
$$
For $s=r+(p-1)n>0,\ 0\le r<p-1$, it follows that
$$
 \lambda_p^{-s} V_a(s)= J_{r,a}(n)+E_{a,s},\qquad v_p E_{a,s}\ge s,
 \quad
 J_{r,a}(W)=\int_{\mathbf Z_p^\times}u^r(u^{p-1})^W\,d\mu_{a,p}(u).
                                                                          \tag{4}
$$
One has $v_p([W^h]J_{r,a})\ge h-v_p(h!)$ by the exponential series, uniformly in $r$. At zero the term $E_{a,0}$ need not be small.

To prove (3) use the marked Legendre disk of R389, $x=\lambda-1/2$, at the ordinary lift. With the fixed prime-to-$p$ marking this is a deformation parameter: over a coefficient ring containing the marking, the three distinct two-torsion roots normalize the model up to the chosen trivialization, and the extra old torsion lifts uniquely. The canonical CM point has Serre–Tate coordinate $1$. Let $1+Z$ be the multiplicative deformation parameter defined by a pair of Tate bases of the étale parts for the special curve and its dual. Then $Z=Z(x)$ and its inverse are integral with unit linear terms, and
$$
                    \log(1+Z(x))=\lambda_p U(x)                         \tag{5}
$$
for a unit $\lambda_p$. We recall why the *logarithmic* proportionality is exact here.



Choose $\alpha=1+iM$, where the integer $M>2$ is divisible by the full fixed marked level; omit the primes dividing $N(\alpha)$. The prime-to-$p$ kernel lifts uniquely, so the quotient, identified at the center by $[\alpha]$, defines an endomorphism of the deformation space fixing its canonical lift. By Serre–Tate functoriality it acts on $1+Z$ by exponentiation by the ratio of the two étale scalars of the dual and original maps. This is the ratio of the conjugate embeddings of $\alpha$ in one order and is not a root of unity. Here we use N. Katz, [*Serre–Tate local moduli*](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf) (1981), §2, the ordinary deformation theorem and homomorphism criterion, parts 2 and 4. The CM lift is canonical since all its endomorphisms lift, in particular $i$, whose two actions differ by a unit.

On $U(x)$ this same endomorphism acts by a scalar. Indeed R389 §4 identifies $U$ with a constant times the ratio of the two CM components of the moving differential in a horizontal basis, as can also be seen by taking the two periods in the $(1,i),(1,-i)$ basis. Pullback is horizontal, hence constant in those bases, and is diagonal since its central value is $[\alpha]^*$. The resulting scalar on the ratio agrees with that on $\log(1+Z)$ by the tangent action, since both coordinates have unit linear coefficient up to units. Their quotient, a unit series invariant under a non-torsion homothety, is constant by comparing powers. This proves (5).

The even hypergeometric period $A(x)$ in R389 is integral as an ordinary power series at a split prime: in $\prod_{i<j}(4i+1)^2/(2j)!$, for each $p^l\equiv1\bmod4$ the first multiple occurs at $i=(p^l-1)/4$, so twice the count up to $i<j$ is at least $\lfloor2j/p^l\rfloor$. The marked sections $G_a(x)$ are integral power series for all sufficiently large good primes by finite étale lifting of their prime-to-$p$ marks and the torsion addition formulas of R389. Namely all finitely many chord and tangent denominators used there are units at the origin after a fixed exclusion, and the torsion orders are units. Thus
$\sqrt a A(x(Z))G_a(x(Z))=\sum_{k\ge0}b_k Z^k$
is a bounded integral series for each $a$. Define a measure by the binomial moments $\int\binom uk\,d\mu=b_k$, using the Mahler basis of continuous functions. Its transform is the displayed series. Substitute $Z=\exp(\lambda_p U)-1$ as formal series; the coefficient of $U^s/s!$ on the transform side is $\lambda_p^s\int u^s\,d\mu$, while R391 (2) gives $V_a(s)$ on the section side. This proves (3) and hence (4).



## A single determinant at all primes

Let $P_1,\ldots,P_l$ be arbitrary homogeneous integral polynomials of the same degree $D$ in the four entries of $V=(V_a)_a$. At a sufficiently large split prime let $s_i=r+(p-1)n_i>0$ be distinct multiples of four in one branch. Then
$$
 v_p\det(P_j(V(s_i)))_{i,j}\ \ge\
 \min_{B\subset\{1,\ldots,l\}}\left(
      \sum_{i\notin B}s_i+\sum_{i<j,\ i,j\in B}(1+v_p(n_i-n_j))\right).
                                                                    \tag{6}
$$
Indeed after removing the row units, each entry is the value of an integral series in $T=(1+p)^n-1$, up to a term of valuation at least $s_i$. This follows from (4) by integrating the binomial expansion in $T$ with exponent $\log(u^{p-1})/\log(1+p)\in\mathbf Z_p$. Expand in rows and then in minors along the rows of errors. Every complementary minor of series values is divisible in valuation by the Vandermonde in its arguments, by polynomial truncation and continuity; $v_p(T_i-T_j)=1+v_p(n_i-n_j)$. This proves (6). In particular $B$ the entire set minimizes it if $s_i\ge\sum_{j\ne i}(1+v_p(n_i-n_j))$ for each $i$.

For a global consequence use the integer rows
$$
 W_a(s)=(A_*/a)^{s+2} I_a(s),\qquad A_*=\operatorname{lcm}(1,3,137,219).
$$
For **every** $H$ and $H$ such polynomials, the determinant
$$
              \Delta=\det\big(P_j((W_a(4m))_a)\big)_{1\le m,j\le H}
$$
has a common positive integer divisor independent of the polynomials and of $D$, with log at least
$$
                            2H^2\log H-O(H^2).                           \tag{7}
$$
Indeed $W_a(s)/V_a(s)=A_*^{s+2}/2^{s/2}$ is a row unit for all large primes (understood as a scalar identity also at a zero). For inert primes R397 (1) gives $W_a(s)=A_*^{s+2}C_p(s)a^{-2}v_{a,p}J_{r,a}(n)$, with $C_p(s)$ integral. The common scaling is essential: $a^{p+1}$ need not be 1 modulo $p$.

Take each sufficiently large prime $p\le H$ separately. Group rows by $m\bmod h_p$, and use Laplace expansion into the row groups, with all column choices allowed. At inert primes keep all rows. At split primes first expand along the first $\lceil 2H/(p-1)\rceil+1$ rows (omit all of them from the bound). In each remaining group the $n_i$ are consecutive and its size $l\le 4H/(p-1)+1$; thus each removal cost in (6) is at most $l-1+v_p((l-1)!)\le (l-1)p/(p-1)$, below the remaining $s_i$. This follows by bounding the product of distances from one point by divisibility into $(l-1)!$. Hence (6) and R397 (3) both give at least $(1-8/(p-1))\binom l2$ per group. R397 applies verbatim to homogeneous polynomials by multilinearity. Taking the ceiling of the sum of these bounds at each prime gives integer exponents.

There are $H-O(H/p+1)$ retained rows; the sum of the binomial coefficients is at least $H^2/(2h_p)-O(H^2/p^2+H)$ by Cauchy–Schwarz. Thus the log of the divisor is bounded below by
$$
 \sum_{p_0\le p\le H}\left(\frac{2H^2}{p}-O(H^2/p^2+H)\right)\log p,
$$
giving (7) by the classical Mertens estimate and Chebyshev bound. This is a simultaneous constraint on high differences across the entire weight range. It does not suffice for G1: even for monomials the elementary upper estimate from the factorial alone costs $2D H^2\log H+O(DH^2)$ (R391 (1), Stirling; the central series of coefficients in the local parameter is bounded on a fixed small complex circle). With only four coordinates, independent columns of this form require growing degree. Neither a nonzero determinant nor a comparison that detects the extra powers in (2) is being assumed.

# A meromorphic pole test for the support of the unmodified physical Hankel numerator

Fix $90\mid L$ and the actual tail numerator ideal $J_m(L)$ of the degree-ninety theta derivatives $R_n=h_n(s_{225})/h_n(a_{5625}/a_{5625}(0))$. The entries on the integer grid are $R_{L(x+y)}/(x+y)^2$, with $x+y\ge2m$. As in the original definition use only admissible lists, for which the reference derivatives in all entries are nonzero. No correction, auxiliary parameter or change of ideal occurs here. Write $v(q)=1$ at a fixed coefficient place of good prime $q$ outside the usual fixed finite set. Let $r=q-\chi_K(q)$ and $e=r/\gcd(L,r)$.

For every $i\in L\mathbf Z/r$ there is an actual meromorphic germ on the closed integer weight disk, denoted
$$
          \Phi_{i,L}(z)= \frac{A_{i,U}(Lz)}{z^2 A_{i,V}(Lz)} .
                                                                    \tag{1}
$$
Here $A_{i,U},A_{i,V}$ are analytic interpolations after the same inert exponential normalization, or the two ordinary unit-part interpolations. The argument $Lz$ denotes the additive **weight**; at a nonnegative integer $k$ one reads the $i$ sector only when $Lk\equiv i\bmod r$. The two cases below exhaust the possibilities:
$$
\begin{array}{ll}
 \text{some }\Phi_{i,L}\text{ has a nonremovable pole in }\mathbf Z_q
   &\Longrightarrow\quad v(J_m(L))=0\quad\text{for every }m,\\[2mm]
 \text{every }\Phi_{i,L}\text{ is regular at every point of }\mathbf Z_q
   &\Longrightarrow\quad \displaystyle\liminf_m m^{-2}v(J_m(L))>0 .
\end{array}                                                         \tag{2}
$$
Poles at $q$-adic integer points belonging only to a proper algebraic extension are excluded from the first condition. They affect the radius in the second. This classifies precisely the places with positive lower quadratic rate, and hence the places occurring in the support in all sufficiently large matrix sizes. In the finite normalization setting the common support bound of the original ideal is already known. The criterion supplies a characterization also at its possible nonnative places.

## All angular branches and the center of the ratio

At ordinary $q$, in its CM marking take the common ordinary period $\Omega$ and the two true measures $\mu_U,\mu_V$. The numerator and denominator unit-part functions at $i$ are the Mellin transforms on $\mathbf Z_q^\times$ with weights $\omega(x)^i\langle x\rangle^n$. They converge on a slightly enlarged closed $n$ disk. For sufficiently large integers $n$ in the indicated angular class, (1) times the quotient of the two genuine Euler correction factors equals the actual value. For those weights the quotient is $1+O(q^{-n})$ in ordinary notation for the $q$-adic norm, uniformly in $n$, and the factor $\Omega^n$ cancels between the two rows. The action and the nonzero spherical eigenvalues for both actual rows are those in [the Euler separation formula, (2)](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Only the ordinary unit component was used in defining (1).

At inert $q$ take the representative $0\le i<r=q+1$. For either section $S_0$ use the analytic function
$$
 A_{i,S_0}(n)=\sum_{j\ge0}((n-i)/r)_j c^{-j}
                        [z^{jr+i}]\exp(-cz^r) S_0(z)
$$
where $c=90[z^r]\log(\sigma(z)/z)$, $v(c)=-1$. Its coefficients have geometrically decaying Gauss norms on the closed integer disk by the [corrected exponential estimate, (5)](2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md), since $j-\lfloor(jr+i)/(5(q-1))\rfloor$ tends linearly to infinity. The same estimate tolerates a sufficiently small enlargement. The factorial factor in the evaluation at positive weights in this class is identical in numerator and denominator, so (1) is exact.

In each branch the reference in (1) is not the zero function. Indeed the projection of its entire section to indices $n\equiv i\bmod r$ is not a polynomial. Normalize a sum $\sum_{\epsilon^r=1}\epsilon^{-i} V(\epsilon z)$ by the common Gaussian and use the mean-square orthogonality of incommensurable marked lattices as in [the magnetic translation proof](2026-12-10-infinite-hankel-rank-on-every-native-column-of-the-original-rational-theta-ratios.md). The class of the original lattice contributes $6V$ since $6\mid i$; this gives positive mean square, whereas a Gaussian times a polynomial has zero mean square. At ordinary $q$ the unit-part Euler factor at sufficiently large positive $n$ is nonzero. Thus every reference analytic interpolation is nonzero. Its zeros on the closed disk, over an algebraic closure as well, form a finite set by Weierstrass preparation. Common zeros are canceled when referring to a pole of (1).

In particular positive lower rate requires that at every accessible angle the numerator have order at zero at least two more than the denominator, and that its zeros cover all other reference zeros on the additive-weight set $L\mathbf Z_q$ with their multiplicities. The criterion depends on $L$ only through $\gcd(L,r)$ and $v_q L$, as a criterion for positive rate; it does not give the same positive rate at different strides. At an ordinary place the necessary vanishing of the first two numerator coefficients gives the following true constraints: on **each** coset of $\mu_{\gcd(L,r)}$ in the Teichmüller units, the total mass of the associated collection of first residue balls and its moment weighted by $\log\langle x\rangle$ both vanish. This follows by Fourier inversion on the finite group, since all characters with exponents divisible by $\gcd(L,r)$ occur. It uses only the original target measure at this point.

## A pole gives negative actual minors in every size

Suppose there is a pole at $z_0\in\mathbf Z_q$ in the $i$ sector. Choose positive integers $k_b$ in the required class modulo $e$, tending $q$-adically to $z_0$ while tending to $+\infty$ as ordinary integers. They can be taken to have $v(k_b-z_0)$ increasing strictly by the Chinese remainder theorem. Choose a punctured disk about $z_0$ with no further poles of (1) or further zeros of the analytic reference. For fixed $m$, take a step $a$ divisible by $e$ and by a sufficiently high power of $q$ so that $z_0+da$ lies in that disk for $0<|d|<m$. In the Hankel block with sums $k_b+(i'+j'-m+1)a$ the off-center analytic entries then stay bounded and their original reference denominators are defined for all sufficiently large $b$. The central analytic values tend to infinity in norm. At a split prime the true Euler quotient tends to one along every one of these integer sequences, so both statements hold for the unmodified physical entries. Use nonnegative integer lists realizing the sums far enough along to satisfy the original tail restriction. There is a unique permutation using the central term in every row and column. Its valuation is eventually strictly smaller than those of all other terms and negative. This proves the first part of (2).

## A pole-free integer locus gives a quadratic lower bound

Now assume all the meromorphic functions (1) are regular at all rational integer points of the local field $\mathbf Q_q$. There exist an integer $s\ge0$, $\eta>0$ and $C$ such that on each disk $a+q^s\mathbf Z_q$, $0\le a<q^s$, each branch extends in the scaled variable $Y=(z-a)/q^s$ to $|Y|\le q^\eta$ with Gauss norm at most $q^C$. To see this remove all canceled poles before shrinking. Each remaining geometric pole is a positive distance from the compact set $\mathbf Z_q$. Use the finite list of branches and poles, and decrease $\eta$ if needed to remain inside their analytic neighborhoods. Translations of the center by elements of $q^s\mathbf Z_q$ preserve this same bound.

Put $D=e q^s$ and split nonnegative row and column nodes into their residue classes modulo $D$. For each choice of a pair of classes $a,b$, the angle of their sum is fixed, and the analytic entries have a double expansion in $Y=(x-a)/q^s$, $Z=(y-b)/q^s$ with
$$
                v(c_{a,b;j,k})\ge \eta(j+k)-C.
$$
Indeed substitute $Y+Z$ into the one-variable expansion at $a+b$; all binomial multipliers are integral. The coefficient matrix between the row basis $\mathbf1_a Y^j$ and column basis $\mathbf1_b Z^k$ has this same lower bound. Both evaluation matrices have integral entries on the actual integer lists, with the corresponding indicator imposed. In the Cauchy–Binet expansion of any $h$-minor of the analytic kernel one chooses $h$ distinct row basis indices $(a,j)$ and $h$ distinct column basis indices $(b,k)$. The minimum of the sum of the selected $j$'s is $\sum_{\ell=0}^{h-1}\lfloor\ell/D\rfloor$, and the identical bound holds on the other side. Passing from finite truncations to the convergent determinant consequently gives
$$
 v(\det_{\rm an})\ \ge\
   2\eta\sum_{\ell=0}^{h-1}\left\lfloor\frac{\ell}{D}\right\rfloor-Ch
       \ \ge\ (\eta/D)h^2-O_{q,L}(h).                              \tag{3}
$$
This bound works on all integer lists, including lists surrounding an individually canceled reference zero whenever the original entries are defined.

At inert $q$ no further term enters. At a split prime the analytic entries are uniformly bounded by the compactness just used. Multiplication by the exact Euler quotient therefore changes an admissible entry with $k=x+y$ by an error of valuation at least $Lk-O_{q,L}(1)$. For all sufficiently large $m$ the tail gives $k\ge2m$. In the actual determinant, a term using $j$ error entries has one analytic minor of size $m-j$ and has valuation at least
$$
       (2Lm-C')j+(\eta/D)(m-j)^2-O_{q,L}(m).
$$
Take $\eta$ smaller if necessary so that $0<\eta/D\le L$. This proves $v(J_m(L))\ge(\eta/D)m^2-O_{q,L}(m)$ and the second part of (2). Existence of admissible nonzero minors in all sizes is supplied by the fixed $89$ witness of [the original numerator ideal](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md).

The existing [negative tame elliptic-unit line and its prime exclusion](2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md) and [shifted-prime tame averages](2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) can supply individual accessible poles. At an inert negative tame character the complex first derivative enters there through Gross–Zagier, Kolyvagin and the strict elliptic-unit comparison before it gives a statement about the physical local branch. It is not itself the additive weight derivative in (1).

The test includes all the true branch values and possible reference zeros at a given place. It does not bound the sum of the resulting positive local lower rates as the stride grows. At a native place the known double-zero alternative gives regularity of the physical branch, while a simple zero supplies the pole at the origin.
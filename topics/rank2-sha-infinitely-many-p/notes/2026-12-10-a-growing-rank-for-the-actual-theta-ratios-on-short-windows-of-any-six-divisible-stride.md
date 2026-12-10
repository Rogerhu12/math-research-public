# A growing rank for the actual theta ratios on short windows of any six-divisible stride

Let $U=s_{225}$ be the original section on $E_1:y^2=x^3+1$, $V=a_{5625}/a_{5625}(0)$ its individual rank-zero reference, and $B=(x\sigma^2)^{45}$ the algebraic reference of the signed graph. The sections have degree $90$ in the Néron parameter $z=\int dx/(2y)$ and are fixed by the six rotations. Put $h_n(W)=W^{(n)}(0)$. We consider the two characteristic-zero ratios
$$
              r_n^{(V)}=h_n(U)/h_n(V),\qquad
              r_n^{(B)}=h_n(U)/h_n(B) .                              \tag{1}
$$
The signed-graph numerator called $C$ differs from $U$ by a fixed nonzero algebraic factor; the degree-360 change $z\mapsto2z$ on both sections cancels. The second ratio thus gives the actual values used in the [linear window of binomial returns](2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). The first uses the physical $E_{5625}$ column with its opposite quinary cubic and high ternary character. The theorem below keeps both columns.

There is a fixed number field $F$ of definition and a fixed finite set $S$ with the following property. Take $Q\ge3$, $6\mid s$, an integer $1\le d\le\sqrt Q$, and write $\tau(s)$ for the number of positive divisors. Outside a set of rational primes of total logarithmic weight
$$
        \sum_{q\ {\rm exceptional},\ q\le Q}\log q
             \ll \tau(s)d\sqrt Q\,\log(2Q),                           \tag{2}
$$
at **every** coefficient place above $q\le Q$ the following holds. In every interval of $\lceil(Q+1)/6\rceil$ consecutive positive integers $h$, each of the two lists $r^{(V)}_{s h}$ and $r^{(B)}_{s h}$ has at least $d$ distinct finite residue values. The witnessing denominators have unit reductions after the original common column normalization, including the inert factorials. The intervals and coefficient places may be chosen after the exceptional primes have been removed. More precisely, for an individual retained $q$ only $(q-\chi_K(q))/\gcd(s,q-\chi_K(q))$ consecutive integers $h$ are needed, where $K=\mathbf Q(\sqrt{-3})$.

Thus for $s\le Q^A$, any fixed $\epsilon>0$, and $d=\lfloor Q^{1/2-\epsilon}\rfloor$ at least one, the excluded prime weight is $o(Q)$ uniformly in $s$. Here one uses the elementary divisor bound $\tau(s)=s^{o(1)}$ and the prime number theorem. This gives relative density one in the interval up to $Q$, also separately in the split and inert prime classes. For a window of $m$ rows in the fixed matrix one may take $Q=6m-1$. For each list, evaluating $1,X,\ldots,X^{d-1}$ at the actual reduced values gives rank $d$ by the Vandermonde determinant. These are powers of the numbers in (1). No identification of these powers with separately chosen theta derivatives is required.

## Exact characteristic-zero witnesses from the known prime

Use the [physical signed-graph comparison at 89](2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md) and [the complete Rubin ideal](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). In the identical old line the tame coordinates for $U,V,B$ have respective constants $0,90,90$ up to the one fixed numerator scaling. Along $90\mid n$, where these expressions are defined, the Hermite eigenfunctional gives
$$
     r_n^{(W)}=\Phi_W(n),\qquad
     \Phi_W(x)=(D_U/D_W)\big(\exp(x\log g_{89})-1\big),
                      \qquad W=V,B.                                  \tag{3}
$$
Here $g_{89}$ is the marked generator of principal norm-one units at $89$. The common factorials, signed period and the factor $2^n$ cancel. The original comparison includes both seven tests and the original $2,3,5$ components. The previously certified finiteness of the whole usual $89$-primary group implies that $(D_U/D_B)'(0)\ne0$. The second denominator has the same nonzero constant at zero, so $(D_U/D_V)'(0)\ne0$ as well. All three coordinates converge on a fixed neighborhood of zero, even if a coefficient field scaling is first used for the physical reference. Both primitive denominator coefficients in (1) are nonzero at all sufficiently deep positive weights in (3): the unit-frame eigenfunctional is nonzero there by the full Newton comparison, and both $D_W$ remain nonzero near zero.

Each $\Phi_W$ has nonzero linear coefficient. On a sufficiently small fixed disc it is injective, with
$$
       v_{89}(\Phi_W(x)-\Phi_W(y))
          =v_{89}(\Phi_W'(0))+v_{89}(x-y)\qquad(x\ne y).              \tag{4}
$$
Indeed shrink the disc until all higher terms in the divided difference have norm strictly less than the linear coefficient, using convergence on a larger disc. Choose once and for all a positive integer $c_0=90\cdot 89^t$ so that both assertions hold for $x\in c_0\mathbf Z_{89}$. For every positive integer $g$ and every $M$, the $M$ indices
$$
                i_j=c_0gj,\qquad 1\le j\le M,                        \tag{5}
$$
therefore give $M$ distinct finite values for each ratio. This proof uses the simple zero at the one known prime. It imposes no hypothesis on the other usual primary groups.

We use a fixed set $S$ containing ramified primes, the fixed small primes of the two local comparisons, and the denominators of the Néron sections. Write $V_{j,W}=h_{i_j}(W)$ and
$$
  D_{ij,W}=h_{i_i}(U)h_{i_j}(W)-h_{i_j}(U)h_{i_i}(W)
                    \qquad(1\le i<j\le M).
$$
All these are nonzero algebraic $S$-integers. Their logarithmic heights are $O(Mg\log(2Mg))$. For clarity, $w=x^{-1/2}$, $Y=\sqrt{1+w^6}$, $v=(1+Y)^{-1}$, $Z=\zeta(z)-1/w$ and $L=\sigma(z)/w$ obey the fixed polynomial system
$$
    D(w,Y,v,Z,L)=(Y,\,3w^5,\,-3w^5v^2,\,w^4v,\,(Z-w^5v)L).
$$
Its initial point is $(0,1,1/2,0,1)$. Each of $U,V,B$ is $L^{90}$ times a fixed polynomial in $w^6$, by the description of the [degree-ninety pencil](2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). Applying the polynomial field $n$ times raises the degree by $O(n)$, multiplies each archimedean coefficient norm by at most $O(n+1)$ per step and creates at most $O(n+1)$ powers of fixed denominator primes. Hence the derivative heights are $O((n+1)\log(n+2))$ at every embedding. The same bound for a cross product follows by height inequalities, including its two terms. In particular the weight of all primes outside $S$ at which any particular one of these algebraic integers reduces to zero at **some** place is bounded by its absolute height times $[F:\mathbf Q]$. This is the numerator-ideal inequality for an $S$-integer.

## Counting the disappearing values on one group of primes

For each $q\notin S$ write $r=q-\chi_K(q)$ and $g=\gcd(s,r)$. Thus $g\mid s$, $g\le Q+1$ for $q\le Q$, and $q\equiv1$ or $-1\bmod g$. Use (5) with $M=4d$. First exclude $q\le 2c_0Mg+20$ in this group. There are $O_{c_0}(M)$ such primes by their two residue classes, of weight $O(M\log(2Q))$. For every remaining $q$, all $i_j<r/2$ and $i_j!$ is a unit.

Fix $W=V$ or $B$. At one chosen coefficient place either at least $M/4$ denominators $V_{j,W}$ vanish modulo $q$, or more than $3M/4$ indices remain usable (the equality case may be included with the first alternative). If the usable indices take fewer than $d$ distinct ratios, partition them by their values. There are at least a constant times $M^2/d$ unordered colliding pairs. This follows from Cauchy–Schwarz on the class sizes and $M=4d$. Each colliding pair gives $D_{ij,W}\equiv0$ at the chosen place. The case $d=1$ has no colliding alternative if any index remains usable.

Sum over rational primes where a failure occurs at any place, choosing one failing place per such prime. The sum of the log weights of the primes in the denominator alternative is at most
$$
 \frac{4}{M}\sum_{j=1}^M [F:\mathbf Q]h(V_{j,W})
             \ll Mg\log(2Mg).
$$
In the collision alternative it is at most
$$
 \frac{O(d)}{M^2}\sum_{1\le i<j\le M}[F:\mathbf Q]h(D_{ij,W})
             \ll dMg\log(2Mg).
$$
Taking both $W$ and adding the initial small primes yields $O(d^2g\log(2Q))$ for this $g$. Independently the two residue classes allow at most $O(Q/g+1)$ primes. Therefore its exceptional log weight is
$$
     \ll \min(d^2g,Q/g+1)\log(2Q)\ll d\sqrt Q\,\log(2Q).
$$
Here $M=4d\le4\sqrt Q$ and $g\le Q+1$. Summation over divisors of $s$ proves (2), with $S$ absorbed. This counts the failure of reduction for the actual original numbers at the witnesses, including denominators.

## Transport to the actual columns

For each retained $q$, multiplication of $h$ by $s$ modulo $r$ visits every multiple of $g$ once per block of $r/g$ consecutive values. All indices (5) are multiples of $g$ and are distinct modulo $r$. Thus every block contains a representative $n=sh$ congruent to each $i_j$ modulo $r$. A selected representative can lie below its witness, but since $0<i_j<r$ and $n>0$, one always has $n=i_j+br$ with $b\ge0$.

At an ordinary $q$, the integral Amice transform of each of $U,V,B$ in the Néron height-one frame gives
$$
                \Omega_q^n h_n(W)\equiv
                \Omega_q^{i_j}h_{i_j}(W)\pmod q .
$$
Both exponents are positive; the nonunit part of the measure is retained on both sides and contributes zero modulo $q$. At an inert $q$ put $\kappa=90[z^{q+1}]\log(\sigma/z)$ and $\widetilde W=e^{-\kappa z^{q+1}}W$. The corrected radius bound for this same degree gives, for all $i_j<r/2$,
$$
        \frac{b!\kappa^{-b}}{n!} h_n(W)
              \equiv h_{i_j}(W)/i_j!\pmod q .
$$
Indeed the terms after the first in the exponential expansion have valuations at least $a-\lfloor(a(q+1)+i_j)/(5(q-1))\rfloor\ge1$ for all $a\ge1$. These proofs are the local column formulas (4) and (5) in [the full pencil calculation](2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). The bound just checked allows the low index here to grow with $q$. Both normalizing multipliers are common to the three rows, so each usable ratio at a witness is a finite residue of the actual ratio at its corresponding $sh$. This proves the asserted ranks and denominator statements.

The study prime whose entire stride is a multiple of its own angle has $g=r$. Its local transport visits just one residue in a block. The exceptional set of (2) allows such primes. Consequently the growing rank here is an estimate for primes external to the chosen stride's angular condition, in precisely the same row indices used by the native binomial comparison. A lower bound for the first derivative on that one native branch has yet to be obtained.

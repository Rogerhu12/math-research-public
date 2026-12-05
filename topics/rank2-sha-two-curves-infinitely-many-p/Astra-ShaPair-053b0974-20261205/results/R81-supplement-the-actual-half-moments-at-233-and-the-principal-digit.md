# The actual half moments at 233 and the original principal digit

At $p=233$ the two original Jacobi factors of R43 satisfy
$$
 P_{137,116}\equiv209,\qquad P_{219,116}\equiv225\pmod{233}.
$$
Both are units. With $i=89\bmod233$, one has $i^2=-1$, and the four residues
$$
 137^{116},\quad73^{116},\quad(-3)^{116},\quad(1+i)^{116}
$$
are all $-1\bmod233$. Thus 233 lies in the quadratic sign family underlying R81. The unit assertion here is obtained by the exact computation below, independently of the sufficiently-large-prime threshold in that theorem.

On these same original functions the previously proved [R43 certificate](R43-supplement-the-two-actual-principal-digits-and-hankel-ranks-at-233.md) gives
$$
 P_{137,232}\equiv9934887=183\cdot233^2,\qquad
 P_{219,232}\equiv2497294=46\cdot233^2\pmod{233^3}.
$$
Consequently both $P_{d,232}/233$ vanish modulo 233. The same existing certificate proves $v_{233}(M'_d(0))=1$ in characteristic zero for each original principal measure. The present example rules out the implication from two half-moment units to a unit in at least one of these original first principal digits. It is consistent with characteristic-zero nonvanishing, which actually holds at this prime. No extra finite-prime computation is claimed to supply infinitely many primes.

## Exact verification of the new half moments

The [standalone verifier](R81-p233-half-moment-certificate.mjs) reads the complete registered integral $A_{137},A_{219}$ tables in the [fixed-polynomial source](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md). It applies the identical integral Hurwitz recurrences
$$
 s''=-2s^3,\quad s(0)=0,\ s'(0)=1,\quad V'=s^2,\ V(0)=0,
 \qquad (U^d)'=dVU^d,\quad U^d(0)=1
$$
and the exact original formulas $P_{137}=U^{137}A_{137}(s^4)$, $P_{219}=U^{219}s'A_{219}(s^4)$. Binomial convolution computes derivatives directly, so no division by factorials or by 233 occurs. Only orders through 116 are computed. Run with Node from any directory; source paths are relative to the verifier itself. The assertions check the two displayed residues, the chosen $i$, and the four sign conditions. Root and original independently ran the new computation and obtained the same residues. The already registered order-232 and full principal-derivative calculations are cited above rather than repeated.

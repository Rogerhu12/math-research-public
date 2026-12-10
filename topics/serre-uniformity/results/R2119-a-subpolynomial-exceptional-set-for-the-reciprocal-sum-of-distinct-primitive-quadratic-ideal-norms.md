# A lower bound for the reciprocal sum of distinct primitive ideal norms in a moving quadratic shell

**Proved.** Let $\chi$ be the primitive quadratic character of the imaginary quadratic field of fundamental discriminant $-D$ used by the quartic cusp argument, with $D=p$ or $3p$, up to a bounded dyadic factor. Let $p$ tend to infinity. Write $L=L(1,\chi)$ and
$$
 {\cal H}(p)=\sum_{\substack{p^{.26}<a<p^{.48}\$a,6D)=1\\
                  a\ {\rm is\ a\ primitive\ integral\ ideal\ norm}}}\frac1a .
$$
Each rational integer in this sum occurs once. For any fixed $0<c_1<c_2$, let $N(p;c_1,c_2)$ count the same distinct eligible integers in $[c_1\sqrt p,c_2\sqrt p]$. The cusp window uses $c_1=1/10,c_2=1/5$. There are absolute constants $c>0,C>0$ such that, putting
$$
 z=p^c,\qquad u=\exp\!\sum_{\substack{\ell\le z\\\chi(\ell)=-1}}\frac1\ell
$$
with $\ell$ running over primes, one has
$$
  {\cal H}(p)\gg Lu,\qquad
  {\cal H}(p)\gg (\log p)\exp\{-Cu\log(2u)\}\quad(1\le u\le\log\log p). \tag{1}
$$
The count in the fixed square-root window satisfies
$$
              N(p;c_1,c_2)\gg_{c_1,c_2}\frac{\sqrt p\,L u}{\log p}.       \tag{1a}
$$
For any $0\le\kappa<1/2$ and $\varepsilon>0$, at most $O_{\kappa,\varepsilon,c_1,c_2}(P^\varepsilon)$ primes of $[P,2P]$ satisfy $N(p;c_1,c_2)\le\sqrt p(\log p)^{-1+\kappa}$. The same bound holds if that threshold is multiplied by a fixed constant. In particular ${\cal H}(p)$ tends to infinity along every sequence with
$$
             \frac{L(1,\chi)\log\log p}{\log\log\log p}\longrightarrow\infty. \tag{2}
$$
If the reciprocal sums stay bounded along a sequence then
$$
 u\gg\frac{\log\log p}{\log\log\log p},\qquad
 L(1,\chi)\ll\frac1u\ll\frac{\log\log\log p}{\log\log p}.                \tag{3}
$$
The constants in (3) may depend on the bound for the reciprocal sums. These estimates hold in the presence of a real exceptional zero.

## Removing the ideal multiplicities

Let $r(a)$ count the primitive ideals of norm $a$, setting $r(a)=0$ at integers divisible by $2,3,p$. For $(a,6D)=1$, the support consists of integers whose prime factors split, and $r(a)=2^{\omega(a)}$ on this support. At a split prime $\ell$ the local series is $(1+\ell^{-s})/(1-\ell^{-s})$. The full primitive-ideal series is $\zeta(s)L(s,\chi)/\zeta(2s)$, with the indicated finitely many Euler factors deleted in $r$.

For $p^{.255}\le x\ll_{c_1,c_2}\sqrt p$ there is a fixed $\eta>0$ such that
$$
         A(x):=\sum_{a\le x} r(a)=c_\chi x L+O(xp^{-\eta}),\qquad
                                       c_\chi\asymp1.                     \tag{4}
$$
Here and below a smaller positive absolute power saving is used when necessary. To see (4) first count $1*\chi$. Take $U=p^{1/4+.001}$. In the convolution terms with character variable at most $U$, removing the floors costs $O(U)$. Burgess's estimate for the cubefree odd conductor and the bounded factor at two gives $\sum_{n\le t}\chi(n)\ll t p^{-\eta_0}$ for $t\ge U$, with a fixed $\eta_0>0$ (for $t\ge p$ one may use periodicity). Partial summation, using periodicity in the far tail, extends $\sum_{n\le U}\chi(n)/n$ to $L$ with a power saving. Summing the complementary hyperbola over its other variable costs $O(xp^{-\eta_0}\log p)$. This holds already for $x\ge p^{.253}$. Convolve with the square-supported coefficients of $1/\zeta(2s)$, truncating the square root at a sufficiently small fixed power of $p$. The absolute contribution of the tail is $O(x(\log p)p^{-\eta_1})$ since $(1*\chi)(n)\le\tau(n)$. The same argument removes the factors at $2,3,p$ by geometric series supported on powers of these primes, whose tails are power-saving. This proves (4).

For squarefree $d$ built of the good split primes the local series for $\ell\mid a$, divided by the unrestricted local series, is $2\ell^{-s}/(1+\ell^{-s})$. Thus there are fixed $\eta_2,\delta>0$ such that for $p^{.27}\le x\ll_{c_1,c_2}\sqrt p$ and $d\le p^\delta$,
$$
 \sum_{\substack{a\le x\\d\mid a}}r(a)
 =c_\chi xL\,g(d)+O\left(xp^{-\eta_2}d^{-1+o(1)}\right),\qquad
              g(d)=\prod_{\ell\mid d}\frac2{\ell+1}.                    \tag{5}
$$
Indeed the left side equals $2^{\omega(d)}\sum_{k\mid d^\infty}(-1)^{\Omega(k)}A(x/(dk))$. For $dk\le p^{.01}$ apply (4). In the tail, $A(t)\ll t\log(2t)$ and
$$
 \sum_{\substack{k\mid d^\infty\\k>Y}}\frac1k
 \le Y^{-1/2}\prod_{\ell\mid d}(1-\ell^{-1/2})^{-1}
 \ll_\varepsilon Y^{-1/2}d^\varepsilon .
$$
Choose $\delta$ sufficiently small. The same estimates apply to $(x,2x]$ in the indicated interior range. The error sums in (5) over $d\le p^\delta$ save a power. Siegel's theorem $L\gg_\varepsilon p^{-\varepsilon}$ suffices to absorb them in what follows.

Choose $c>0$ sufficiently small relative to $\delta$. For any subset $T$ of the good split primes $\ell\le z=p^c$, the lower-bound fundamental lemma of the combinatorial sieve, applied to (5) at level $p^\delta$, gives
$$
 \sum_{\substack{x<a\le2x\$a,\prod_{\ell\in T}\ell)=1}}r(a)
 \gg x L\prod_{\ell\in T}(1-g(\ell)).
$$
This is uniform in $T$. Its sieve dimension is at most two by $g(\ell)\le2/\ell$ and Mertens' theorem. The ratio of the logarithms of level and cutoff is the fixed, sufficiently large number $\delta/c$. In particular a fixed positive proportion of the product suffices.

Include each of these primes independently in $T$ with probability $1/2$, and average. The left becomes $\sum r(a)2^{-\omega_{\le z}(a)}$, where the count ranges over $x<a\le2x$. For $r(a)>0$ every remaining prime factor exceeds $p^c$, so each nonzero summand is at most $2^{1/c}$. On the right the expected product is $\prod_{\ell\le z,\,{\rm split},\,\ell\nmid6D}(1-1/(\ell+1))\asymp u/\log p$ by Mertens. Taking the difference of (5) at $c_2\sqrt p$ and $c_1\sqrt p$ and using the identical sieve and expectation gives (1a), with $x$ on the right replaced by $(c_2-c_1)\sqrt p$. Every dyadic interval in the interior range therefore contains $\gg xLu/\log p$ distinct eligible integers. Summing their reciprocals over $\gg\log p$ such intervals proves the first part of (1).

## Products of small split primes

We may further decrease $c$ in the preceding argument. Assume $u\le\log\log p$. For each good split prime $\ell\le z$ independently take a Bernoulli variable $X_\ell$ with odds $e^{\lambda h_\ell}/\ell$, where $h_\ell=(\log\ell)/\log p$, and set $Z=\sum h_\ell X_\ell$. At $\lambda=0$ its mean is at most $c+o(1)$ by the prime harmonic sum with logarithmic weights. Let $y=p^{c/(C_0u)}$, where $C_0$ is a fixed sufficiently large constant. The good split primes in $(y,z]$ have reciprocal sum at least one for large $p$: the sum over all these primes is $\log(C_0u)+o(1)$, and the inert contribution is at most $\log u$. Put $h_0=c/(C_0u)$. At $\lambda_0=h_0^{-1}\log(4/h_0)$ the odds on this interval are $\le1$, because $e^{c\lambda_0}=e^{O_c(u\log(2u))}=o(y)$ in the asserted range. The mean of $Z$ there is at least
$\frac12 h_0e^{\lambda_0h_0}\sum_{y<\ell\le z,\ {\rm good\ split}}1/\ell\ge2$.
By continuity some $0<\lambda<\lambda_0$ gives mean $0.37$. Its variance is at most $0.37c$. With $c$ small enough, Chebyshev's inequality gives $\Pr(0.26<Z<0.48)\ge1/2$.

The Bernoulli choices uniquely produce squarefree integers of split prime support, whose reciprocal weights before normalization are $e^{\lambda Z}/a$. Consequently
$$
 {\cal H}(p)\ge \tfrac12 e^{-.48\lambda}
       \prod_{\substack{\ell\le z\\{\rm good\ split}}}(1+e^{\lambda h_\ell}/\ell)
 \gg e^{-.48\lambda_0}\frac{\log p}{u}.
$$
This implies the second bound in (1). If ${\cal H}(p)$ is bounded, that bound forces $u\log(2u)\gg\log\log p$ whenever $u\le\log\log p$. The same inequality holds directly for larger $u$. The first bound in (1) now proves (3) and (2).

## The non-exceptional alternative

If $L(s,\chi)$ has no exceptional real zero in the classical region, Ramaré's comparison of $L(1,\chi)$ with its Euler product through the conductor gives
$$
    L\asymp\prod_{\ell\le z}(1-\chi(\ell)/\ell)^{-1}
           \asymp \frac{\log p}{u^2}.
$$
Changing the cutoff to $p^c$ costs only an absolute factor depending on $c$, by Mertens. The first bound in (1) gives ${\cal H}(p)\gg\sqrt{L\log p}$. In particular a bounded reciprocal sum in this alternative entails $L\ll 1/\log p$ and a bounded reciprocal sum of the split primes themselves through $p^c$. More precisely, for every fixed $0<d_0<.48$ one has, without any zero hypothesis,
$$
   {\cal H}(p)\le \prod_{\substack{\ell\le p^{.48}\\{\rm good\ split}}}
                    (1-1/\ell)^{-1}
   \ll_{d_0}\exp\!\sum_{\substack{\ell\le p^{d_0}\\{\rm good\ split}}}1/\ell .
$$
In the non-exceptional case the reverse inequality, up to a constant depending on $d_0$, follows from $Lu\asymp(\log p)/u$ and Mertens. An unconditional assertion ${\cal H}(p)\to\infty$ for all these discriminants would in particular force the small split-prime reciprocal sum to diverge for every $d_0>0$. On the branch $D=p,\ p\equiv3\bmod4$, quadratic reciprocity identifies $\chi_{-p}(\ell)$ with $(\ell/p)$. Consequently such an assertion would yield the $p^{o(1)}$ bound for the least prime quadratic residue along this branch, even after excluding any fixed finite set of primes. This explains the connection with Vinogradov's least-prime-quadratic-residue problem. The upper estimate by itself makes no assertion about how frequently this obstruction occurs.

When the exceptional real zero $\beta$ exists, set $\eta_\chi=\min(1,(1-\beta)\log p)$. Set $\eta_\chi=1$ in its absence. The comparison, keeping its exceptional term, is
$$
                   L\asymp \eta_\chi\,(\log p)/u^2.                      \tag{5a}
$$
Indeed, write $\sigma_1=1+1/\log D$. The local logarithmic derivative formula and zero count in Ramaré, equations (10)–(12), give $L'/L(\sigma,\chi)-1/(\sigma-\beta)\ll\log D$ on the real segment $[1,\sigma_1]$, with the pole term omitted in its absence. To check the uniformity, subtract the local explicit formulas at $\sigma$ and $\sigma_1$ after deleting this zero. All remaining zeros within the fixed disk have distance $\gg1/\log D$ from 1 and their count at distance at most $r$ is $O(1+r\log D)$. Dyadic summation bounds the difference by $O(|\sigma-\sigma_1|(\log D)^2+\log D)$. At $\sigma_1$ both the original logarithmic derivative and the deleted pole are $O(\log D)$. Integration supplies the ratio $(1-\beta)/(\sigma_1-\beta)\asymp\eta_\chi$. At $\sigma_1$, the Euler factors above $p^c$ change the logarithm by $O_c(1)$ by the upper bound for prime reciprocals and partial summation. Replacing the exponent $\sigma_1$ by 1 below $p^c$ also costs $O(1)$. This proves (5a).

Consequently, if ${\cal H}(p)\le K$ and $L\ge(\log p)^{-\kappa}$ for some fixed $0\le\kappa<1$, then all sufficiently large such $p$ carry a zero satisfying
$$
                       1-\beta\ll_K \frac1{L(\log p)^2}
                                   \ll_K(\log p)^{-2+\kappa}.             \tag{5b}
$$
Indeed $Lu\ll_K1$ and (5a) give $\eta_\chi\ll_K1/(L\log p)=o(1)$. For distinct such primes $p<p'$, the Landau–Page separation of two primitive real characters gives
$\log p'\gg_{K,\kappa}(\log p)^{2-\kappa}$. Thus the number of these primes up to $X$ is $O_{K,\kappa}(1+\log\log\log(20X))$: for sufficiently large successive primes the logarithm of $\log p$ grows by a fixed factor greater than one. This estimate permits a very sparse sequence of exceptional zeros.

## A subpolynomial number of bounded sums

For every fixed $K>0,\epsilon>0$,
$$
 \#\{P\le p\le2P:\ {\cal H}(p)\le K\}\ll_{K,\epsilon} P^\epsilon.        \tag{6}
$$
Fix the absolute zero-free-region constant sufficiently small. The Landau–Page theorem gives at most one primitive character in the family of conductors $\ll P$ with a zero in this region. Away from it, the Euler comparison just proved bounds $\sum_{\ell\le p^c,\ {\rm split}}1/\ell\le C_K$. The argument works for each of the finitely many fixed multipliers $D/p$, with dyadic conventions absorbed locally.

We give a stronger version that also proves the square-root-window assertion following (1a). It suffices that
$$
               \sum_{\ell\le p^c,\ {\rm good\ split}}1/\ell
                         \le \kappa\log\log P+O(1),\quad 0\le\kappa<1/2. \tag{7}
$$
Indeed this holds for the bounded sums in (6) with $\kappa=0$. In the non-exceptional case, (1a) and $L\asymp(\log p)/u^2$ imply (7) whenever $N(p;c_1,c_2)\ll\sqrt p(\log p)^{-1+\kappa}$. These estimates likewise apply if ${\cal H}(p)\ll(\log p)^\kappa$.

Fix $2\kappa<\tau<1$, and choose $\gamma,b_0>0$ both smaller than $\varepsilon/20$, with $b_0<c/2$. Take consecutive prime intervals $(P^{a_i},P^{b_i}]$, where $a_i=b_i e^{-\gamma}$, $b_1=b_0$ and $b_{i+1}=a_i$. Stop when $b_{i+1}<(\log P)^{-\tau}$. There are $M=(\tau/\gamma)\log\log P+O(1)$ intervals. Their prime reciprocal masses are $\gamma+o(1)$, uniformly, since every lower endpoint exceeds $\exp(e^{-\gamma}(\log P)^{1-\tau})$. By (7), one interval has split mass at most $(\kappa/\tau+o(1))\gamma$, so that $\left|\sum_\ell\chi_p(\ell)/\ell\right|\ge d$ on that interval, for some fixed $d=d(\gamma,\kappa,\tau)>0$.

Fix an interval, put $a=a_i,b=b_i,y=P^a$ and $k=\lfloor1/b\rfloor\le(\log P)^\tau$. Write $x_\ell=\chi_p(\ell)/\ell$, $S=\sum x_\ell$ and $P_j=\sum x_\ell^j$ on the interval. The squarefree part of the $k$-fold product still detects every prime with $|S|\ge d$. Indeed, if $e_k$ is the elementary symmetric function of the $x_\ell$, Newton's formal identity is
$$
 \prod_\ell(1+t x_\ell)
 =\exp(St)\exp\left(\sum_{j\ge2}\frac{(-1)^{j-1}P_jt^j}{j}\right).
$$
Coefficient comparison with $\exp(St)$, using $k!/(k-m)!\le k^m$, gives
$$
 \left|\frac{k!e_k}{S^k}-1\right|
 \le\exp\left(\sum_{j\ge2}\frac{|P_j|(k/d)^j}{j}\right)-1
 \ll_{\gamma,d}k^2/y=o(1).
$$
Here $|P_j|\ll_\gamma y^{1-j}$ and $k/d<y/2$ uniformly. The resulting polynomial $k!e_k=\sum_n c_n\chi_p(n)$ is supported on odd squarefree $n\le P^{kb}\le P$. Its coefficients satisfy
$$
          \sum_n |c_n|^2
            \le k!\left(\sum_{y<\ell\le P^b}\ell^{-2}\right)^k
            \le P^{-ka+o(1)}.
$$
The $o(1)$ in the exponent is uniform in the chosen interval because $k\log(2k)=o(\log P)$. The detection threshold $\tfrac12d^k$ is $P^{-o(1)}$.

Quadratic reciprocity, after fixing $p\bmod4$, absorbs the fixed discriminant multiplier and its reciprocity sign into the coefficients. Heath-Brown's quadratic large sieve over all odd squarefree $m\le2P$ bounds the sum of squares of this polynomial over the detected primes by
$$
                         \ll_\varepsilon P^{1+\varepsilon/4-ka+o(1)}.
$$
Since $ka\ge e^{-\gamma}-b_0>1-\varepsilon/4$, division by the square of the detection threshold and summation over $O(\log\log P)$ intervals prove all the counting assertions, after including the possible Landau–Page character.

The argument also gives, for each fixed $A>1/2$,
$$
 \#\left\{P\le p\le2P:\ 
      N(p;c_1,c_2)\le \frac{\sqrt p}{\sqrt{\log p}(\log\log p)^A}\right\}
                         \ll_{A,\varepsilon,c_1,c_2} P^\varepsilon.        \tag{8}
$$
In the non-exceptional case the bad count forces the split prime reciprocal sum through $p^c$ to be at most $\frac12\log\log P-A\log\log\log P+O(1)$. Choose $1<B<2A$. Use the same intervals, now stopping when $b_{i+1}<(\log\log P)^B/\log P$. Their aggregate prime harmonic mass is $\log\log P-B\log\log\log P+O(1)$, by Mertens applied once between the extreme endpoints. Consequently some interval has negative character sum of magnitude at least $d\gg_{A,\gamma}(\log\log\log P)/(\log\log P)$. There are $O_\gamma(\log\log P)$ intervals. Now $k\le(\log P)/(\log\log P)^B$ and $y\ge\exp(e^{-\gamma}(\log\log P)^B)$. The preceding coefficient comparison has error $O_\gamma(k^2/(d^2 y))=o(1)$, the threshold $d^k=P^{-o(1)}$, and $k\log(2k)=o(\log P)$. The large-sieve argument therefore proves (8).

One obtains a larger growing lower bound outside a set controlled by powers of the logarithm. For fixed $A>1$ take $y=(\log P)^{A+2}$, and fix $0<b<c$ with $b<1/2$. On summing the square of the character sum over $y<\ell\le P^b$ over all integers $P\le m\le2P$, the diagonal is $O(P/y)$ and the off-diagonal is $O(P^b\log P)$. For distinct primes the latter uses Pólya–Vinogradov for the product character of modulus $\ell\ell'$, followed by summing the weights $1/(\ell\ell')$. Thus, outside $O_A(P/(\log P)^A)$ primes, the character sum is bounded by one. The smaller primes can contribute at worst $-\log\log y+O(1)$ to the complete character sum. The non-exceptional Euler comparison therefore gives $L(1,\chi_p)\gg_A1/\log\log P$. The part from $P^b$ up to $p^c$ has bounded absolute prime reciprocal mass. It follows that
$$
             {\cal H}(p)\gg_A\sqrt{\frac{\log P}{\log\log P}}
$$
outside this exceptional set, also allowing for the Landau–Page character. Equation (1a) simultaneously gives $N(p;c_1,c_2)\gg_{A,c_1,c_2}\sqrt p/\sqrt{(\log P)\log\log P}$ there.

### References

- D. A. Burgess, *On character sums and L-series. II*, Proc. London Math. Soc. (3) 13 (1963), 524–536.
- J. Friedlander and H. Iwaniec, *Opera de Cribro*, AMS Colloquium Publications 57 (2010), fundamental lemma of the sieve.
- O. Ramaré, [*Comparing $L(s,\chi)$ with its truncated Euler product and generalization*](https://ramare-olivier.github.io/Maths/EulerProduct.pdf), theorem on non-exceptional characters.
- D. R. Heath-Brown, [*A mean value estimate for real character sums*](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf), Acta Arith. 72 (1995), 235–275, Theorem 1.
- H. Davenport, *Multiplicative Number Theory*, 3rd ed., Chapter 14, the Landau–Page theorem.
- J. Pintz, [*Elementary methods in the theory of L-functions. VI. On the least prime quadratic residue (mod p)*](https://matwbn.icm.edu.pl/ksiazki/aa/aa32/aa3227.pdf), Acta Arith. 32 (1977).


## Application to the fixed marked systems on the original curve

For the two discriminants $D=p$ and $D=3p$ in [the off-diagonal theorem](R2119-an-off-diagonal-weil-sum-forces-primitive-rotations-at-a-pole-with-only-a-divisor-count-cost.md), take $c_1=1/10$ and $c_2=1/5$ in (8). For every fixed $A>1/2$, there is $c_A>0$ such that outside $O_{A,\varepsilon}(P^\varepsilon)$ primes $p\in[P,2P]$, the condition
$$
                \omega(p+1)\le c_A\sqrt{\log p}/(\log\log p)^A
$$
forces **both** the primitive order and the primitive ring class quotient order on every indicated system of an actual exceptional point, with the prescribed auxiliary labels of that theorem. Indeed (8) gives $S_p\ge p/(10\sqrt{\log p}(\log\log p)^A)$ outside this set. For a pole, omission contradicts (1) of the off-diagonal theorem, since $\log\operatorname{den}(J)\ge p\log(2p-1)$ and $c_A$ can be chosen sufficiently small. For integral $J$ use its integral case. This argument is uniform in $J$.

Without imposing the condition on $\omega$, the possible exceptions in the dyadic interval number at most
$$
               O_A\left(P\exp\left\{-c'_A
                \frac{\sqrt{\log P}}{(\log\log P)^{A-1}}\right\}\right).
$$
In fact choose $k$ the integer part of $(c_A/2)\sqrt{\log P}/(\log\log P)^A$. The number of integers $n\le2P+1$ with $\omega(n)\ge k$ is at most $(2P+1)(\sum_{\ell\le 2P+1,\ \ell\ {\rm prime}}1/\ell)^k/k!$ by counting divisors with $k$ distinct prime factors. Stirling's bound gives the estimate and absorbs the $O(P^\varepsilon)$ error with, for example, $\varepsilon=1/2$.

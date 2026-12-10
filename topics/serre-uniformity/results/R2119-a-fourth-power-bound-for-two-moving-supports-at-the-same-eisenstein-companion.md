# A fourth-power bound for the product of two moving supports at the same Eisenstein companion

Let $E/\mathbb Q$ be non-CM and $J=j(E)$. Suppose $P>1$ is a product of attained powers of distinct original nonsplit-normalizer primes $p>37$ with rotation field $k=\mathbb Q(\sqrt{-3})$. Require a **single** rational companion $A_c:y^2=x^3+c$ with actual $E[2P]\simeq A_c[2P]$. The common binary image is $S_3$. Write

$$
 U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q,\qquad
 T_b=\prod_{q\ge5,\ v_qJ<0,\ v_2(-v_qJ)=b}q.

$$
Use $b\ge1$ for which all poles have order divisible by $2^b$, $T_b>1$, and $E[2^b]\simeq A_c[2^b]$ with this same companion. For $b=1$ with a pole of order two modulo four there is **no additional marking assumption**. Then, effectively for every $\epsilon>0$,

$$
                     \boxed{ U T_b\gg_\epsilon P^{4-\epsilon}. }        \tag{1}

$$
There is no relative size restriction on $U,T_b$. No pole at a deeper stratum is counted. For $b=1$ one may also use (1) with $T_1=1$, even for integral $J$, if the normalized oriented square class of the [denominator theorem](R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison.md) is $[-1]$.

Write $J=1728-3(M/N)^2,\ (M,N)=1,\ N>0$, and $W=(24N+M)/(24N-M)$. When $W$ is not a cube over $\mathbb Q_3$ and $N$ is not square, (1) holds with $b=1$ on the product of **all individually matched powers**, even if they were initially compared with different $A_c$'s. This uses the [unique companion theorem](R2119-one-normalized-eisenstein-companion-for-all-matched-levels-at-a-wild-three.md) and $T_1=\operatorname{sf}(N)$, the squarefree kernel. The same applies when a split local noncube fixes the unique companion by that theorem. Without any local assumption, let $P_{\rm mat}$ be the product of all individually matched powers with $N$ nonsquare. Then

$$
          P_{\rm mat}\ll_\epsilon
             (UT_1)^{1/4+\epsilon}\,U^{\,3/(8\exp(2/3))}.                \tag{2}

$$
The fixed-small-cubic-support bounds for a discrepant stratum can give a better exponent on $T_b$. Here the issue is the simultaneous exponents when both inputs move, including the regime where $U$ is not a small power of $P$. Neither input is bounded absolutely.

## 1. Separating the two conductors before applying a short sum

The common binary extension over $k$ is $k(\sqrt[3]W)$. Let $\omega$ be one of its two nontrivial cubic characters. At $q\ge5$, the nontrivial ramification is exactly $q\mid U$, with conductor exponent one at every prime of $k$ above $q$. Indeed $W$ has nontriple valuation exactly there, by the coprime endpoint expressions away from six; at a pole it is a unit. This applies also at the original coefficient primes. The character is trivial on rational ideals prime to its conductor by anticyclotomic conjugation and its odd order.

Take the [scalar coordinate of the first dyadic difference](R2118-all-original-depths-and-the-first-dyadic-pole-stratum.md), §2. To specify it, identify the two integral two-adic frames by an arbitrary lift of the given level $2^b$ marking. The difference

$$
             \rho_E(g)\rho_A(g)^{-1}=I+2^b X_g\pmod {2^{b+1}}

$$
has $X_g\in\mathfrak{sl}_2(\mathbb F_2)$ by equality of determinants. The three nonzero rank-one nilpotents give a permuted basis; applying the sum of their coordinates to the conjugation cocycle $X_g$ gives a quadratic character $\lambda_{\mathbb Q}$ in sign notation. Changing the lift adds a coboundary for the full matrix module; for $b=1$ use a **symplectic** lift and the normalized companion of the denominator theorem. The latter choice identifies the scalar character with that of $\delta N$ by [the oriented comparison](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md), §1. For larger $b$ keep one lift throughout; no independence of the full character under arbitrary changes of marking is needed.


We need the **exact** moving conductor of $\lambda=\lambda_{\mathbb Q}\circ N_{k/\mathbb Q}$, rather than a bound by the product of both supports. At $b=1$ this follows from $[\delta N]$. For $b\ge2$ twist both curves by $c$, leaving their relative action unchanged. The reference now has coefficient $c^4$, so at every $q\ge5$ its geometric inertia has order dividing three. At a nonpole the original curve is potentially good. Its finite two-adic inertia injects under reduction modulo four (the principal level-four subgroup is torsion-free). The common marking implies both local actions factor through the same odd-order inertia quotient. The quadratic scalar character is therefore unramified there. At a pole the reference is good: $W\equiv-1\bmod q$ implies $v_q(c)\equiv0\bmod3$. The other curve is multiplicative up to unramified twist, since any ramified quadratic Tate sign is visible already on its diagonal modulo four. In a Tate basis its upper-right inertia entry is $(-v_qJ)$ times the surjective tame two-adic character. After division by $2^b$ it supplies a nonzero rank-one nilpotent precisely at $q\mid T_b$. Thus at $q\ge5$ the quadratic conductor is exactly $T_b$, at **both** components above a split prime, or via the surjective residue norm above an inert one. In particular $\lambda\ne1$; in the extra case $T_1=1$ use $\sqrt{-1}\notin k$. All character conductor exponents above six are bounded absolutely by their bounded orders over fixed local fields.

Put $T=T_b,\ H=20+UT$. The three nontrivial Hecke characters $\omega,\lambda,\nu=\omega\lambda$ have respective rational moduli away from six

$$
                             U,\qquad T,\qquad UT.                     \tag{3}

$$
They are primitive at every component there; $\nu$ has order six and is nonreal. The supports of $U,T$ are disjoint.


At a prime ideal outside $6UT$ with $\omega\ne1,\lambda=-1$, the rational prime $q$ splits in $k$ (inert prime ideals are rational). It is not a pole by the local cube test and is not a coefficient prime. On a lift $g$ of degree-one Frobenius the common binary action is a three-cycle $V$. On trace-zero matrices the scalar bit is exactly $\operatorname{tr}(XV)$, since the two three-cycles differ by $I$ and the functional is invariant and nonzero at $I$. Consequently the trace difference is $2^b\bmod 2^{b+1}$, and is also divisible by $P$. The traces are integers bounded by $2\sqrt q$ in absolute value by simultaneous potentially good specialization on the chosen lift, as in the [odd trace test](R2119-an-odd-trace-test-for-the-signed-denominator-at-every-split-prime.md). Thus

$$
                       2^b P\le 4\sqrt q.                              \tag{4}

$$
Only the mod-two marking and the lift at four must be used when $b=1$.

## 2. Short sums with the three separate lengths

A star deletes all prime ideals above $6UT$. For each $\xi$ in (3) let $m$ be its own displayed modulus. For any fixed $0<d<1/50$, with $Y_m=m^{1/2}H^d$, we have uniformly

$$
 \sum_{N\mathfrak a\le y}^{*}\xi(\mathfrak a)\ll_d y H^{-c_d}
       \quad(Y_m\le y\le H^{30}),\qquad
 \sum_{N\mathfrak a>Y_m}^{*}\frac{\xi(\mathfrak a)}{N\mathfrak a}
                     \ll_d H^{-c'_d}                                  \tag{5}

$$
for some effective $c_d,c'_d>0$.

Here are the parameter details needed to use [R2094 §3, Short ideal sums on quadratic fields](R2094-positive-numerator-support-and-the-first-escaping-dyadic-stratum.md) with both supports large. First delete only the primes above six, with the ramified factors understood to be zero. In the fixed Eisenstein lattice every ideal has a generator unique up to the six units, so one can use a disk, dividing by six, and split into residues modulo a fixed power of six. For modulus $m$, the long finite character is primitive on $\mathcal O_k/m\mathcal O_k$. At each split prime both residue-field factors are nontrivial, and at inert primes the quadratic-residue-field character is nontrivial. The moment proof in R2094 applies without any common order assumption: a tuple with a singleton shift gives a zero or pole of multiplicity one in the rational function, not a power for either order two or order three. The two split-field Weil estimates together save the rational prime, as does the one degree-two estimate. The exceptional local factors, counted by divisors of the differences of the singleton from the other shifts, are the very same. All remaining lattice, ratio multiplicity and boundary estimates use only $Q=m^2$ and the fixed small modulus. Thus for large $m$ R2094 gives a relative saving by a power of $m$ for $(20+m)^{1/2+d/4}\le y\le(20+m)^{30}$.


For all $m$ trivial completion by disks in residue classes modulo a fixed multiple of $m$ gives $O(m\sqrt y+m^2)$ for the sum, since the volume cancels for the nonprincipal character. In particular if $m<H^{d/10}$ this estimate saves a power of $H$ throughout $y\ge m^{1/2}H^{d/2}$. For the other $m$, the preceding power saving in $m$ is one in $H$, its lower threshold is met there for large $H$, and the disk estimate covers $y>(20+m)^{30}$. Now delete the remaining primes by ideal Möbius inversion. For terms of norm $\le H^{d/2}$ in this inversion use the preceding estimates, and for larger divisors use the trivial $O(y/N\mathfrak d)$ count of ideals. There are $H^{o(1)}$ divisors. This proves the first claim. Partial summation to $H^{30}$, then the disk estimate with the same deletions, proves the second.

Also

$$
  \sum_{N\mathfrak a\le y}^{*}1
       =\kappa_* y+O\big(H^{o(1)}(1+\sqrt y)\big),\qquad
            \kappa_*\gg H^{-o(1)}.

$$
This is ordinary disk counting and the same Möbius inversion. We record an elementary effective lower bound $|L_k^*(1,\nu)|\gg H^{-o(1)}$. Completion as above, and ideal counting up to $H^{30}$, give $|L_k^*(\sigma,\nu^2)|\ll\log H$ and $|(L_k^*)'(\sigma,\nu)|\ll\log^2 H$ for $1\le\sigma\le2$; $\nu^2$ is nonprincipal too. For $\sigma>1$, positivity of $3+4\cos x+\cos(2x)$ gives

$$
      \zeta_k^*(\sigma)^3 |L_k^*(\sigma,\nu)|^4
                         |L_k^*(\sigma,\nu^2)|\ge1 .

$$
At $\sigma=1+(\log H)^{-16}$ this gives $|L_k^*(\sigma,\nu)|\gg(\log H)^{-49/4}$; moving to one loses $O((\log H)^{-14})$, proving the claim for large $H$.


## 3. Comparing Euler factors and using the product of lengths

Compare over $k$

$$
      A(z)=\zeta_k^*(z)L_k^*(z,\nu),\qquad
      B(z)=L_k^*(z,\omega)L_k^*(z,\lambda).

$$
At every undeleted prime ideal where either character is trivial the two pairs of local parameters agree as multisets. Thus **all** local prime-power coefficients agree there. This is the fixed-field variant of the [virtual Euler comparison](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md), with a separate variable quadratic character.

Fix $0<e<1/20,\ X=H^{1/2+e}$, and $0<d<e/4$ in (5). The key point is

$$
                   Y_UY_T=(UT)^{1/2}H^{2d}< XH^{-e/2}.

$$
In the convolution for $B$ through norm $X$, first take the pairs with $N\mathfrak a>Y_U$ in the cubic variable. For each quadratic ideal use (5) at both endpoints of the inner interval and sum the reciprocals of its outer norms. This costs $O(XH^{-c_d}\log H)$. Next take $N\mathfrak a\le Y_U$ but $N\mathfrak b>Y_T$ in the quadratic variable and reverse the roles, at the same cost. The remaining rectangle costs $O(Y_UY_T)$ by ordinary ideal counting. This is why estimating one character as an arbitrary residue weight modulo the whole of the other conductor would lose the simultaneous range.

In $A$ truncate the $\nu$ variable at $Y_{UT}$ at the same cost by (5). Sum the principal coefficient and restore the tail of $L_k^*(1,\nu)$ by (5). The lattice error is

$$
              \ll H^{o(1)}(Y_{UT}+\sqrt{X Y_{UT}}).

$$
Hence the two partial sums differ by

$$
                     X\kappa_* L_k^*(1,\nu)+O_e(X H^{-\gamma_e})

$$
for some effective $\gamma_e>0$. They cannot be equal for large $H$. There must therefore be an undeleted prime ideal through $X$ with both values nontrivial. By (4), $P^2\ll X$. Taking $e$ sufficiently small in terms of $\epsilon$ gives (1). Bounded $H$ entails only finitely many possible characters of (3). For each, their coprime orders imply joint nontriviality on some group element, and Chebotarev gives a prime; finite search bounds those cases effectively.

Finally, in the setting of (2), the unique companion theorem gives at most two groups. The larger is bounded by (1) with arbitrarily small loss. For the smaller, apply [R229, Theorem 229.1](R229-cubic-hecke-burgess-and-stronger-conductor-growth.md) to $\omega$ over the fixed field $k$, deleting just the primes over $6U$. Its conductor norm is comparable to $U^2$, and it vanishes as a detector on inert rational prime ideals. This gives a split prime $q$ with $W$ locally noncube and $q\ll_\eta U^{3/(4\exp(2/3))+\eta}$. Part 2 of the unique companion theorem gives the smaller group $<2\sqrt q$. Multiplication, with losses chosen below $\epsilon$, proves (2).

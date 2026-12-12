# A quantitative bound for the entire sign rank from any class-number-one level

Use the notation and assumptions of [the bounded-field theorem](R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level.md), now allowing $F$ to be **any** actual field of ordinary class number one. Write $r_{\rm all}$ for the rank over $\mathbf F_2$ of the group of all chosen rotation characters. Set
$$
                     A=1+\frac{\log U}{\log(2P_F)},\qquad U=10+V .
$$

**Theorem (proved).** With absolute implied constants and arbitrary denominators,
$$
                            r_{\rm all}\ll A\log(2A).                 \tag{1}
$$
In particular the number of distinct actual quotient fields is $\le 2^{O(A\log(2A))}$. The theorem applies to all the exceptional coefficients on one curve at once.

For a noncube $J$, put $T=\prod_{q\ge5,\ 3\nmid v_qJ}q$ and $P=\prod_K P_K$. If the **combined** product over all class-number-one fields is at least $P^\kappa$ with fixed $\kappa>0$, then for some $b=b(\kappa)>0$ one has
$$
                            VT\gg_\kappa P^{2+b}.                    \tag{2}
$$

## 1. The fixed fields

The possible absolute discriminants $D$ of $F$ are $3,4,7,8,11,19,43,67,163$, by the class-number-one theorem (H. M. Stark, [*A complete determination of the complex quadratic fields of class-number one*](https://doi.org/10.1307/MMJ/1028999653), 1967). Thus constants depending on any one of them are absolute.

At every split $q>3$ with $4q^6<P_F$, every Frobenius lift on a residue-degree-one good model has a true nonzero trace of an element of $\mathcal O_F$ of norm $q$. Indeed a pole would imply $q\equiv1\bmod P_F$ by the Tate criterion, and $q$ cannot be a coefficient for $F$ by inertness. Take $\pi$ generating the chosen prime above $q$. Apply [the principal ideal theorem (2)](R2118-full-depth-inertia-and-principal-ideals.md) at each attained level to this prime. Inertia ambiguity disappears on raising to the twelfth power. The integer traces of twelfth powers agree modulo $P_F$, hence agree exactly by the bound $4q^6$. The Frobenius roots $\alpha,\bar\alpha$ can therefore be ordered to have $\alpha^{12}=\pi^{12}$. This power is nonrational by its ideal, so $\mathbf Q(\alpha)=F$, since $\alpha$ has degree at most two. It is integral and has norm $q$. Its trace is nonzero since otherwise $\alpha^2=-q$. This also excludes $q$ as a coefficient with any other field by own-prime supersingularity, as in [the short split sieve](R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs.md).

Consequently that sieve applies unchanged for every $F$ here. In the norm equation take $4q=t^2+Db^2$. At $r\ge5$ split in $F$ and prime to $t$, the equation in $b$ again has two roots modulo $r$. The split primes give the same fixed-progression estimates by summing the reduced classes with the required character value. The real trace $t$ is divisible by the whole product of all levels with negative sign on the chosen lift.

The planar ideal count of the bounded-field theorem also applies unchanged with $B=24V$. To check the local norm image in the additional cases, an odd ramified prime divides $B$ exactly once and the unit norms modulo it are precisely the squares. Indeed the residue algebra is the dual numbers and the norm reduces to the square of the constant coefficient. At two in discriminant $-8$ the unit norms modulo eight are exactly $1,3$ by $x^2+2y^2$. These are the kernels prescribed by the corresponding fundamental characters. This proves (3) of that theorem for each of the fields here.

## 2. Keeping track of the rank

We may assume $U$ sufficiently large. If $P_F\le(\log U)^{1200}$, the crude rank bound $\omega(24V)+2\ll\log U$ already proves (1), since then $A\log(2A)\gg\log U$. Otherwise take
$$
      z=U^\eta,\qquad \eta=\min\left(\tfrac1{100},
                       \frac{\log P_F}{12\log U}\right),\qquad
      k=\lceil10/\eta\rceil .
$$
Thus $z\ge(\log U)^{100}$ for sufficiently large $U$, $4z^6<P_F$, and $k\asymp A$. Take an integer $r=\lceil C k\log(2k)\rceil$ with a sufficiently large absolute $C$, and
$$
                   W_0=C' r(\log\log(10+r))^2 .
$$
For sufficiently large absolute $C'$, the uniform sieve gives (1) of the bounded-field theorem for any $r$ characters from fields with $P_K\ge W_0$. Indeed $m/\varphi(m)\ll\log\log(10+m)$ by Mertens' estimate (separate primes up to $\log m$ and the remaining prime divisors), and summing the dyadic estimate on $(y,y^2]$ gives $O((\log\log(10+W_0))^2/W_0)$ per character, uniformly in $y$.

If these $r$ characters are independent modulo the character of $F$, repeat the two bounds in §§2–3 of the bounded-field theorem. The upper bound $O(2^{-r}\rho_*\log U)$ is uniform as written, since the relative lattice error is independent of the subset of residue classes and $z\le U^{1/100}$. In the lower bound the split interval still has allowed mass at least an absolute $c>0$, since deletion of $B$ costs $O(\log U/\sqrt z)=o(1)$ and the bad-prime bound can be taken below $(\log 2)/8$. In forming ordered products each prior selection removes at most $k/\sqrt z=o(1)$ reciprocal mass, so unordered products give at least $(c/2)^k/k!$. The cofactor bound uses just the fixed split progression and retains $\gg\rho_*\log z$ uniformly. The same norm ranges and uniqueness hold because $10\le k\eta\le10+\eta$. Thus
$$
                         \eta(c/2)^k/k!\ll2^{-r}.
$$
Taking logarithms contradicts the choice of $C$. Hence the large fields contribute rank at most $r$ including the possible extra character of $F$. The smaller products each use a distinct coefficient below $W_0$, so add at most $\pi(W_0)\ll r$ to the rank by the prime upper bound. This proves (1).

## 3. The mixed product

Choose $F$ with $P_F\ge P^{\kappa/9}$. We may assume $V T\le P^3$, so (1) bounds the sign rank in terms of $\kappa$. For the short-prime minorant of [the bounded-rank octahedral theorem](R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md), use split primes of $F$ as in §1. If three splits in $F$, require $q\equiv1\bmod3$. A pair of units modulo three with product one has nonzero trace. If three is inert require $q\equiv2\bmod3$, since the nonzero trace-zero elements of $\mathbf F_9$ have norm one. If three ramifies every unit has nonzero trace. These conditions have fixed positive density by the fixed progressions, at least $1/4$. They imply nonzero trace on the ternary module, hence coefficient at least one at the undeleted primes. The range $4q^6<P_F$ contains all these primes up to $(10+VT)^{\eta'}$ with $\eta'>0$ depending only on $\kappa$ for large $P$. All the other inputs to that theorem are unchanged, giving (2).

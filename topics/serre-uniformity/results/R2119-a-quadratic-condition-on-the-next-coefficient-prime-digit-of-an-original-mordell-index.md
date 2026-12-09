# A quadratic condition on the next coefficient-prime digit of an original Mordell index

Use the four fixed curves $M:y^2=x^3+(3d)^3$, integral generators $G$, denominators $B_s$, and coefficient prime $p>37$ of [the signed denominator theorem](R2119-signed-denominator-residues-at-the-coefficient-prime-of-an-original-mordell-power.md). Assume $p\nmid6d$ and $t=\operatorname{ord}(\bar G)\ge3$ on the good reduction of $M$ at $p$. Let

$$
 L=\operatorname{lcm}(6,t),\qquad h=v_p B_L,\qquad
 D_s=B_{|s|}(B_{|s|}/d),\quad(s,6)=1.

$$
In particular $h\ge1$. One has $p\nmid L$: the rational two-torsion point makes $\#M(\mathbf F_p)$ even, and the Hasse upper bound is strictly smaller than $2p$. An index in an *admissible residue class* here means $(s,6)=1,\ t\nmid s$, so the relevant division values are $p$-units. Every actual index lies in one of these classes. The whole-index reconstruction in [the composite-index theorem](R2119-the-whole-composite-mordell-index-and-the-spacing-of-all-its-divisors.md) also supplies these hypotheses for the odd part $a$ of every sufficiently large-exponent bare perfect power; the argument below does not require the index to be prime. For $p$-adic units set $q_p(U)=(U^{p-1}-1)/p\bmod p$; this is additive on products.

For every original index power $B_r=Z^p>1$ with its actual mod-$p$ marking, write $r=s+kL$. There are a single computable unit $C$ and two integers modulo $p$ for each $s\bmod L$,

$$
       a_s=q_p(D_s),\qquad b_s=q_p(D_{s+L}/D_s),\qquad c=q_p(C),

$$
such that necessarily

$$
               a_s+k b_s+\binom{k}{2}c=0\quad\text{in }\mathbf F_p .          \tag{1}

$$
Thus a nonzero polynomial in (1) allows at most two residues for $k\bmod p$, or one when its quadratic coefficient vanishes. If $c\ne0$, this works on every admissible class. If $h=1$, at most $O(t^{2/3})$ of the admissible classes modulo $L$ can have an identically zero polynomial, whether or not $c$ vanishes. The constants in this count are absolute. These tests use the same $r,p$ for arbitrarily large $r/p$, with no lower bound on the overlap of $r^2-s^2$ and $p-1$.

At greater attained depth $P=p^e$, suppose $B_r=Z^P$ and each actual pole satisfies $q\equiv(q/d)\bmod P$. The identical count of at most $O(t^{2/3})$ unrestricted classes and at most two residues of $k\bmod p$ on each other class holds whenever $h<2e$. The statement at $e=1$ retains the exceptional case $h\ge2,\ c=0$. No distribution of elliptic Wieferich primes is assumed.

## The second difference on an entire class

With the usual short Weierstrass normalization $\psi_2=2y$, write $\phi_m=x\psi_m^2-\psi_{m-1}\psi_{m+1}$. For all signed indices prime to six the signed denominator theorem gives the exact rational equality

$$
 D_s=(-1)^{(s-1)/2}\psi_s(G)/C_s,\qquad
 C_s=(3d)^{(s^2-1)/2}2^{(s^2-1)/3}3^{(s^2-1)/4}.

$$
For admissible $n$, Ward's identity for the usual division polynomials gives

$$
 \frac{\psi_{n+L}(G)\psi_{n-L}(G)}{\psi_n(G)^2}
   =\psi_L(G)^2\big(x([L]G)-x([n]G)\big)
   =\phi_L(G)-\psi_L(G)^2x([n]G).

$$
This sign also follows by taking $L=1$ in the addition formula for the abscissa. Since $G$ is integral on a good model, $v_p\psi_L(G)=h$, $\phi_L(G)$ is a unit, and $x([n]G)$ is integral. The two normalization signs cancel. Since $C_{n+L}C_{n-L}/C_n^2=(3d)^{L^2}2^{2L^2/3}3^{L^2/2}$, we obtain

$$
 \frac{D_{n+L}D_{n-L}}{D_n^2}\equiv C
 :=\frac{\phi_L(G)}{(3d)^{L^2}2^{2L^2/3}3^{L^2/2}}\pmod {p^{2h}}.

$$
First differences are therefore geometric and for every $k\in\mathbf Z$

$$
 D_{s+kL}\equiv D_s (D_{s+L}/D_s)^k C^{k(k-1)/2}\pmod {p^{2h}}.           \tag{2}

$$
Negative $k$ are covered by the inverse recurrence in units.

The original signed pole condition gives $D_r\equiv1\bmod p$, and $D_r$ itself is a signed $p$-th power. Its signed $p$-th root is $1\bmod p$ and $D_r\equiv1\bmod p^2$. In particular $q_p(D_r)=0$; the latter also follows from the power alone. Applying $q_p$ to (2) gives (1). Testing its polynomial for a specified class requires only $D_s,D_{s+L},C$ modulo $p^2$. Changing a representative of $s\bmod L$ translates the polynomial's argument. The mod-$p$ condition from (2) depends on $k\bmod 2(p-1)$; the $k\bmod p$ restriction in (1) can be imposed independently by the Chinese remainder theorem. On any specified compatible residue class from these modulus-$p$ tests, the nonzero polynomial rejects at least $p-2$ out of the $p$ further lifts. This is a statement about residue classes of integers, without a prime-density assertion.

## How many identically zero polynomials can occur

We prove the higher-depth bound at the same time. The actual signed root of $D_r$ is $Z(Z/d)=\prod_{q\mid Z}(q(q/d))^{v_qZ}$. The pole hypothesis at level $P$ makes this root $1\bmod p^e$. Its $P$-th power is consequently $1\bmod p^{2e}$. In fact the following argument only needs $D_r^{p-1}\equiv1\bmod p^{h+1}$. Bare power without the pole congruences beyond the first level guarantees $D_r^{p-1}=1\bmod p^{e+1}$, which suffices if $h\le e$.

Assume this modulus-$p^{h+1}$ condition. Formula (2) applies to that modulus since $2h\ge h+1$. For a unit $U$, put $l(U)=\log(U^{p-1})\in p\mathbf Z_p$. The logarithm is additive and has $v_p(l(U))=v_p(U^{p-1}-1)$ for finite valuation. Thus a necessary condition is

$$
 l(D_s)+k\,l(D_{s+L}/D_s)+\binom{k}{2}l(C)=0\bmod p^{h+1}.               \tag{3}

$$
All logarithms here are computable from the units modulo $p^{h+1}$. If the smallest valuation of the three coefficients is $j\le h$, divide by $p^j$ and reduce modulo $p$. The three polynomials $1,k,\binom{k}{2}$ are independent in $\mathbf F_p[k]$, so the resulting nonzero polynomial permits at most two residues. If $l(C)\not\equiv0\bmod p^{h+1}$, every class is handled.

It remains to count classes when $l(C)=0\bmod p^{h+1}$. By (2), the residue

$$
                 l(D_{s+L}/D_s)\bmod p^{h+1}                               \tag{4}

$$
is periodic in $s$ with period $L$. Work in one of the two classes $s=1,5\bmod6$. Its $n=L/6=t/(6,t)$ positions modulo $L$ map to distinct points $[s]\bar G$. Let $S$ be the set of admissible positions where (4) vanishes; this set contains all positions where all three coefficients of (3) vanish. We show $|S|\ll 1+n^{2/3}$.

Take three distinct offsets $0=u_1<u_2<u_3<L$, each divisible by six. Give them integer weights

$$
 (w_1,w_2,w_3)=(u_3-u_2,-u_3,u_2)/\gcd(u_2,u_3).

$$
Their sum and their first moment are zero. The divisor $\sum_i w_i([-u_i]G)$ is principal over $\mathbf Q$ by the elliptic curve group law. Choose a rational function $f$ with precisely that divisor. The exact identity from [the section on three translated values](https://github.com/Rogerhu12/math-research-public/commit/9c66ad7) gives

$$
     \frac{f([s+L]G)}{f([s]G)}
       =\prod_{i=1}^3\left(\frac{D_{s+L+u_i}}{D_{s+u_i}}\right)^{w_i}.      \tag{5}

$$
For completeness this is the standard division-function sigma identity: the product of $\sigma(z+u_i z_G)^{w_i}$ is elliptic by the two zero sums and has the stated divisor; in the ratio at $(s+L)z_G, s z_G$ the powers of $\sigma(z_G)$ cancel by those same sums. The factors $C_j$ and the signed normalizations cancel as well, since the weighted difference of the corresponding squares is zero. The equality is independent of the choice of the scalar multiplying $f$.

The three support sections have distinct reductions: their pairwise differences are nonzero multiples of six strictly smaller than $L$, hence cannot be multiples of $t$. On the proper smooth integral elliptic model at $p$, rescale $f$ by a power of $p$ to remove its vertical divisor. Its special-fibre function $\bar f$ has precisely the indicated divisor of three distinct reduced points. The differential $d\bar f/\bar f$ has only simple poles, among these same three points, with residues $w_i\bmod p$. At least one residue is nonzero since $\gcd(w_1,w_2,w_3)=1$. Thus it is a nonzero differential with at most three zeros counted with multiplicity on the genus-one special fibre.

Suppose the three positions $s+u_i$ all belong to $S\bmod L$. Admissibility keeps $[s]\bar G$ off the support, so both values on the left of (5) are units with the same reduction. The periodic vanishing (4) and (5) show their quotient has logarithm zero modulo $p^{h+1}$ after the $(p-1)$-st power. The quotient is already $1\bmod p$, so it is $1\bmod p^{h+1}$. Translation by $[L]G$ has exact formal parameter depth $h$. Expanding the unit $f$ in the group parameter at $[s]G$, writing $z=z([L]G)$, gives

$$
 \frac{f([s]G+[L]G)}{f([s]G)}
   =1+\left(\frac{df}{f\omega}\right)([s]G)z+O(z^2).

$$
Here $\omega$ is normalized to have leading coefficient one at the identity; the quotient is regular at this section and the expansion has integral coefficients. Since $v_pz=h$ and $2h\ge h+1$, (5) forces $d\bar f/\bar f$ to vanish at $[s]\bar G$. Consequently at most three starting positions in this class modulo six give the three prescribed offsets inside $S$.

Count all triples by their least representative in the cyclic class, using integers from $0$ to $n-1$ in its parametrization $s=s_0+6i$. Each pair of positive offset differences allows at most three starting positions, and there are fewer than $n^2$ such pairs. Hence $\binom{|S|}{3}\le3n^2$, as claimed. Applying this in both classes proves the count, including the ordinary as well as supersingular case. At first depth $h=1$ the reductions of $l(U)/p$ are exactly $q_p(U)$.

For instance, when $h=1$, among all admissible geometric classes and all choices of the extra digit $k\bmod p$ there are $O(t+p t^{2/3})$ compatible pairs even before applying other tests. The unfiltered count has order $pt$ as $t\to\infty$. For arbitrarily large $r/p$ the same conclusion holds along an actual higher-layer reconstruction whenever $h<2e$. These bounds do not force the remaining zero, one, or two residue classes to contain an actual index.
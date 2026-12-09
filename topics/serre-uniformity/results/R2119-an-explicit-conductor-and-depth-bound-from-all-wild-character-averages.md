# An explicit conductor and depth bound from all wild-character averages at the actual Eisenstein prime

**Status: proved.** Session Astra-serre-272e3495-20261206.

Write $M=\mathbf Q(\sqrt{-3})$ and $\delta=\chi_{-3}$. For $p>37$ inert in $M$, put $L_j=H_{p^j}(M)^{C[2]}$, the subfield of index two in the conductor-$p^j$ ring class field of $M$. Write $w_j=p^{j-1}$ and $t=(p+1)/6$. Over $M$ its Galois group is the product of a fixed tame group of order $t$ and a cyclic wild group of order $w_j$. No condition on $\omega(p+1)$ is made.

Let $B/\mathbf Q$ be any rational sextic twist of $y^2=x^3+1$, let $\phi$ be its Hecke character over $M$ and let $f\in\{0,1\}$ be the local conductor exponent of $\phi$ at the inert $p$. Put $N'=N_B/p^{2f}$, $C=\sqrt{N'}$ and $D=1+\log\log(3N')$. There is an absolute effective $A>1$ with the following property. Set
$$
       X(B,p)=\max\{A C p^2 D^2,\ (A p D^2)^{\varphi(p+1)}\}.         \tag{1}
$$
For every $j\ge2$ satisfying
$$
             p^j>X(B,p),\qquad (-1)^{j-f}W(B)=+1,                    \tag{2}
$$
the exact conductor-$p^j$ part of $B(L_j)\otimes\mathbf Q$ is zero. The same threshold works for every one of the $t$ fixed tame characters, including either coefficient type when the tame order is divisible by three. The estimate allows $B$ to have bad reduction at $p$. It uses elementary lattice estimates for the CM Hecke series and does not require an ineffective lower bound on a first nonzero value or the enumeration of the tame characters.

For a non-CM $E/\mathbf Q$ with nonintegral $J$, let $p>37$ be an actual nonsplit-normalizer prime with rotation field $M$, and write $h_p$ for its attained depth. Set $B_\epsilon:y^2=x^3-1728\Delta^\epsilon$, $\epsilon=\pm1$, and write $f_\epsilon$ for its exponent as above. If one of the following conditions holds, use its indicated curve:
$$
 \begin{array}{c|c}
     (-1)^{f_+}W(B_+)=+1 & B=B_+,\quad j\text{ even},\\
     (-1)^{f_-}W(B_-)=-1 & B=B_-,\quad j\text{ odd}.
 \end{array}
$$
Then
$$
                             p^{h_p}\le p\,X(B,p).                     \tag{3}
$$
In particular the right side is explicit up to an effective absolute constant, uniformly as $p$, the sextic twist and its positive and negative contact supports vary. When both sign conditions hold take the smaller bound. If $J$ is a rational cube the targets are rationally isomorphic, hence one parity works. The opposite sign pattern supplies no positive-sign layer by this argument. Formula (3) addresses depth; it does not give an absolute bound on residual primes.


For arbitrary rational $J$, including integral invariants, let $P_0$ be the absolute twelve-term threshold of [the entire-modulus short-sum theorem](R2119-fields-of-short-sums-on-the-entire-attained-cartan-modulus-and-wild-rank-for-integral-invariants.md). Under either same sign condition the conclusion is
$
                 p^{h_p}\le p\max\{X(B,p),P_0\}.                       \tag{3'}
$
The analytic constant $A$ and the nonintegral bound (3) are effective. No effectiveness of $P_0$, or consequently of this additional geometric threshold, is asserted. All constants remain independent of the original curve and its height.

## 1. The fixed-tame average

Give the ideals at primes dividing $N'p$ weight zero, write $m=\operatorname{rad}(N'p)$, $P=p^j$, $u=2\pi/(C P)$ and $\Phi=\varphi(p+1)$. The identity
$$
 \operatorname{Gal}(L_i/M)\simeq
  (\mathcal O_M/p^i)^\times/
           \langle(\mathbf Z/p^i)^\times,\mathcal O_M^\times,\sqrt{-3}\rangle
$$
holds for $i\ge1$. Its tame factor is identified with the one at $i=1$. Fix a tame character $\theta$ arbitrarily. Every wild character $\rho$ of exact order $w_j$ gives $\phi\theta\rho$ conductor exponent $j>f$ at $p$, and conductor $N'P^2$ over $\mathbf Q$. All have sign $+1$ under (2), by [the ring class trace theorem, §§3–4](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md). The local assertion includes arbitrary twists at 2 and 3; the class of $\sqrt{-3}$ is killed in $L_j$. The normalized primitive mean is
$$
   \mathcal M_j(\theta)=\frac{1}{w_j}
         \sum_{\operatorname{ord}(\rho)=w_j} L(1,\phi\theta\rho).
$$
Mellin inversion gives twice the smoothed series $\sum \phi(\mathfrak a)(\theta\rho)(\mathfrak a)(N\mathfrak a)^{-1}e^{-uN\mathfrak a}$ at this conductor and this sign. For purposes of orthogonality use exactly the same series, at exactly the same $u$ and with the same primes deleted, at the imprimitive labels as well. They cancel from the final answer. If $S(R)$ denotes the average of this series including its factor two over all wild labels modulo $R$ with fixed tame $\theta$, then
$$
                          \mathcal M_j(\theta)=S(P)-p^{-1}S(P/p).     \tag{4}
$$
Here $S(p)$ has just the trivial wild label. Its definition is by the smoothed series, so (4) remains valid even when the old Hecke character at $p$ could have tame cancellation and a different root number.

By orthogonality, at a principal ideal $(a)$, prime to $p$, the contribution to $S(R)$ equals zero unless the class of $a$ modulo $R$ has trivial wild projection. In that case the surviving weight is the single root of unity $\theta((a))$. This condition selects exactly $p+1$ primitive projective lines over $\mathbf Z/R$ for every $R=p^i$. Indeed the quotient by rational units before dividing by the central order six is cyclic of order $(p+1)p^{i-1}$; it has exactly $p+1$ Teichmüller classes. Equivalently
$$
                  (a/\bar a)^{p+1}=1\pmod {R\mathcal O_M}.           \tag{5}
$$
The map taking $a$ to $a/\bar a$ identifies projective units with the norm-one residue torus since $p$ is odd and unramified. The projective lines for (5) are disjoint on the $p$-primitive vectors. Elements divisible by $p$ have weight zero.

## 2. Uniform estimates for the two conductors in (4)

The inverse image $\Lambda$ of each selected projective line is a lattice of index $R$ in the Eisenstein lattice. Let $a$ be a shortest nonzero vector and $\lambda=|a|$. It is primitive in $\Lambda$, even when it is divisible by $p$ in $\mathcal O_M$. On removing $\Lambda\cap\mathbf Q a=\mathbf Z a$, the number of remaining vectors of length at most $H$ is $O(H^2/R)$ uniformly in all data. For $H\ge\lambda$, the noncentral parallel rows have spacing $R\sqrt3/(2\lambda)$ and number at most $2H\lambda/(R\sqrt3/2)$; each has at most $1+2H/\lambda$ points. For $H<\lambda$ there are no points. Integration of this bound gives
$$
            \sum_{z\in\Lambda\setminus\mathbf Q a}
                  |z|^{-1}e^{-u|z|^2}\ll (R\sqrt u)^{-1}.            \tag{6}
$$
If $a$ is divisible by $p$ the entire shortest line contributes zero. If $a$ is prime to $p$ and otherwise eligible, then the shortest line contributes absolutely at most $O(D/\lambda)$ **after summing along the line**. In fact the projective weight is constant on the $n a$ for $(n,m)=1$, $\phi((n))=n\delta(n)$, and
$$
       \left|\sum_{(n,m)=1}\frac{\delta(n)}{n} e^{-v n^2}\right|
                         \ll\prod_{\ell\mid m}(1+1/\ell)\ll D
                         \quad(v>0).
$$
The first estimate follows from inclusion and exclusion and bounded partial sums of $\delta$; the second follows from the elementary Mertens product up to $\max(3,\log^2(3N'))$ and direct estimation at the remaining prime divisors of $N'$, with a factor at most two from $p$. These proofs use the same coprimality deletion for both $R$ in (4). They do not presume that a shortest vector in a general index-$p^i$ lattice survives modulo $p$.

Suppose the shortest vector is a $p$-unit and (5) holds. The multiplicative order $d$ of $a/\bar a$ modulo $p$ divides $p+1$. The factors $\Phi_{d'}(Z)$ of $Z^{p+1}-1$ are pairwise coprime modulo $p$. Thus
$$
                  R\mid \Phi_d(a,\bar a) \quad\text{in }\mathcal O_M,
$$
where the homogeneous cyclotomic polynomial is the product of $a-\zeta_d^b\bar a$ over $b\in(\mathbf Z/d)^\times$. If this algebraic integer is nonzero, then
$$
                      R\le |\Phi_d(a,\bar a)|
                       \le (2\lambda)^{\varphi(d)}
                       \le (2\lambda)^\Phi.                            \tag{7}
$$
Here each nonzero Eisenstein integer has absolute value at least one and $\varphi(d)\le\varphi(p+1)$ for divisors $d$. If the polynomial is zero, then $a/\bar a$ is a root of unity in $M$. These are precisely the six central directions given by the unit multiples of the rational and imaginary lines. On those six residue lines the vectors of least length are the unit multiples of $1,\sqrt{-3}$ respectively, since reduction modulo $p>37$ already distinguishes all candidates of norm at most three. The imaginary shortest lines are all deleted by the prime over $3$. The three real shortest lines and their unit multiples give exactly the ideals $(n)$, $n>0$, $(n,m)=1$, after dividing the generator count by six. Their common tame weight is one for every $\theta$.

The contribution of these rational ideals is
$$
        M_0+O(p^{-j/2}),\qquad
        M_0=2L(1,\delta)\prod_{\ell\mid m}(1-\delta(\ell)/\ell)
                    \gg D^{-1}.
$$
Indeed the smoothing removal costs $O(2^{\omega(m)}\sqrt u)$ by partial summation against $(1-e^{-u x^2})/x$, and $2^{\omega(m)}\ll (N')^{1/4}$. The bound for $M_0$ follows by the same elementary Euler product estimate, with the known factor $L(1,\delta)=\pi/(3\sqrt3)>0$.

There are $p+1$ lines in each modulus. Sum (6) and the estimate $O(DR^{-1/\Phi})$ from (7), and take their weighted difference as in (4). For the plane error, $(1/p)\cdot(p/P)=1/P$ at the old modulus. For the line error $p^{-1}(P/p)^{-1/\Phi}\le P^{-1/\Phi}$. This gives the effective estimate
$$
  \mathcal M_j(\theta)=(1-1/p)M_0+
        O\left(P^{-1/2}+p\sqrt{C/P}+pD\,P^{-1/\Phi}\right),          \tag{8}
$$
with the same absolute constants for every $p,j,\theta,B$ in the theorem. For (1)–(2) enlarge the absolute $A$ so that each error is smaller than one quarter of the leading term. This proves nonvanishing of at least one primitive-wild summand for **every** fixed tame character.

## 3. From orbitwise nonvanishing to a forbidden actual depth

For fixed $\theta$, embeddings fixing $M(\mu_t)$ act transitively on the exact order-$p^{j-1}$ characters, since $p\nmid 3t$. All the values of $\phi$ lie in $M$. Thus for a fixed $\theta$ the modular factor of a nonzero summand in (8) accounts for the coefficient conjugates with every primitive wild label. The rank-zero theorem for the weight-two CM modular factor gives rank zero over $\mathbf Q$ and over $M$ by the quadratic CM self-twist. Including $\theta^{-1}$ as well accounts for the other CM embedding. Applying this to every tame $\theta$ shows that the entire conductor-$p^j$ component of $B(L_j)\otimes\mathbf Q$ is zero. This uses the Weil-restriction and isogeny decomposition of the ring class trace theorem, §3. It requires only nonvanishing in each coefficient orbit.

At an attained depth $j$ of the original $E$, the true eta target is $B_\epsilon$ with $\epsilon=(-1)^j$. If $J$ is nonintegral the actual $C[6]$-trace has nonzero last-wild component in $B_\epsilon(L_j)$, by [the small trace at a genuine pole, §§1–3](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md). Notice that the nonzero component comes from the trace of true marked neighbors, not from a general lower bound on the genus or rank of a ring class field. Select a sign parity in the statement. Let $j$ be the least integer of that parity with $p^j>X(B,p)$. Since $X>p^2$ one has $j\ge2>f$. This depth is forbidden by (8). All lesser depths form an initial segment. Thus $h_p<j$ and $p^{h_p}\le pX(B,p)$, proving (3). For cube $J$, $\Delta$ is a rational cube by $J=c_4^3/\Delta$, so $\Delta^2$ is a sixth power, the rational twists are isomorphic, and the even and odd sign tests are complementary.


For integral $J$, replace $X(B,p)$ in this first-forbidden-parity argument by $\max\{X(B,p),P_0\}$. The entire-modulus theorem proves that $(1-v)\operatorname{Tr}_{C[6]}Y$ is non-torsion at every attained $p^j>P_0$, where $v$ generates the last wild subgroup; its twelve signed labels are distinct. It is a new-wild point in the same $B_\epsilon(L_j)$ even without a genuine pole. The rank-zero contradiction and the inequality $p^{j-2}\le\max\{X(B,p),P_0\}$ give (3'). The logarithmic version below then has the additional entry $\log P_0/\log p$ inside the maximum.

For example, (3) gives the uniform logarithmic form
$$
 h_p\le \max\left\{\frac{\log(A\sqrt{N'}\,p^2D^2)}{\log p},
           \ \varphi(p+1)\left(1+\frac{\log(A D^2)}{\log p}\right)
                \right\}+1.
$$
For fixed $p$, this grows at most linearly in $\log N'$ as the sextic twist varies. For fixed $B$, it is at most $\varphi(p+1)(1+O_B(1/\log p))+1$ for large inert $p$ on a permitted parity. In the discriminant squareclass $[-3]$ one may replace $\sqrt{N'}$ up to bounded factors by the product away from $p$ of the positive cubic-contact primes and the poles whose orders are not divisible by three, as in [the horizontal central-value theorem, variable support appendix](R2119-a-horizontal-central-value-average-for-the-eisenstein-rotation-field.md). This explicit use of the conductor is additional to the fixed-character eventual nonvanishing theorem of Li–Xu and Jia. It bounds the full attained power on the stated parities without a bounded-prime-divisor assumption on the tame rotation.
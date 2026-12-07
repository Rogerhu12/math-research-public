# Simultaneous noncommon Cartan quotients from the two-division permutation and the Gaussian sign

Let $E/\mathbf Q$ be non-CM, with rational $J=j(E)$. For each exceptional prime $\ell>37$ let $\varepsilon_\ell$ denote the original nonsplit Cartan quotient and $\ell^{b_\ell}$ its highest actual integral normalizer level. As usual the set is finite by the open image theorem. Let $\delta$ be the sign of the action on the three nonzero two-division points and $k$ its field, with $k=\mathbf Q$ if $\delta=1$. Write $D=|\operatorname{disc} k|$, $D=1$ in the trivial case, and
$$
 U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q,\qquad H=3DU .
$$
Let $T$ be the compositum of $k$ and any collection of actual quadratic Cartan fields $K_\ell$. For $s\in\operatorname{Gal}(T/k)$ put $P_s=\prod_{\varepsilon_\ell(s)=-1}\ell^{b_\ell}$, restricting the product to the collection under consideration. For every $\eta>0$,
$$
                   P_s^2\ll_\eta (3DU)^{1+\eta}.                     \tag{1}
$$
No even-valuation pole of $J$ occurs in $DU$. All signs and the product in (1) concern one and the same curve. The constant for quadratic $k$ is allowed to be ineffective by Siegel's theorem.

In particular let $P_{\ne k}$ be the product over all quotients $K_\ell\ne k$. When $k$ is real or trivial the complex conjugation fixes $k$ and is negative on every $K_\ell$, giving
$$                  P_{\rm all}^2\ll_\eta (3DU)^{1+\eta}.
                                                                    \tag{2} $$
When $k$ is imaginary, (2) still holds for $P_{\ne k}$ if $k$ is not contained in the compositum of the other quotient fields. Indeed prescribe complex conjugation on that compositum and the identity on $k$. If $k$ is contained in their compositum, averaging (1) over $\operatorname{Gal}(T/k)$ gives
$$                        P_{\ne k}^2\ll_\eta (3DU)^{2+\eta}.       \tag{3} $$
Each individual quotient different from $k$ is nontrivial on this group and hence negative on half the elements. One may use (1) itself whenever the given character relations permit a better simultaneous choice.

## The four-dimensional detector

First suppose $k$ is quadratic. The genuine two-division Galois group is $S_3$, by transitivity of the action on three points. Denote its standard representation by $\tau$, and the Gaussian quadratic Dirichlet character by $\iota=\chi_{-4}$. Use the genuine representation
$$                         W=1\oplus\delta\oplus(\iota\tau).
$$
Since $\delta\tau\simeq\tau$, we have $W\delta\simeq W$. For every quadratic character $\psi$ of $\operatorname{Gal}(T/\mathbf Q)$ the conductor is
$$                               Q(W\psi)\ll H^2 .                  \tag{4}$$
Here is the local computation. At $q\ge5$ the two-division inertia is trivial, a transposition, or a three-cycle. A transposition occurs only at $q\mid D$, and every odd prime of ramification of an original Cartan quotient divides $3D$ by [R1318 §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Thus $\psi$ can ramify at such $q$ only when $\delta$ does. On the tame inertia at a transposition the four eigenvalues are two of each sign. A ramified twist multiplies them by the same sign, and their invariant dimension stays two. If the quadratic twist is ramified there it arises from the unique tame quadratic inertia quotient, with no extra independent local inertia. Three-cycle inertia is possible only in $U$, and all the quadratic characters are then unramified. The nontrivial pair from $\tau$ alone has codimension two in the invariant-space calculation. At $2,3$ the individual representation $W\psi$ factors through $\mathbf Q(E[2],i)$ times a single quadratic extension, of bounded degree; the different bound gives effective bounded exponents. This proves (4), including all prime divisors of the exceptional levels.

Away from $6DU$ the Euler factor for $W$ has no odd coefficients at a transposition: its eigenvalues are $1,-1,1,-1$ in either Gaussian sign. At a prime splitting completely in the two-division field with $\iota(q)=-1$ the eigenvalues are also $1,1,-1,-1$. Consequently an odd prime-power coefficient can be nonzero only if the two-division Frobenius is a three-cycle, or if it fixes all of $E[2]$ and $q\equiv1\bmod4$. At a potentially good prime choose a totally ramified good extension preserving the original Frobenius lift, as in [R2040 §3](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). In the first case the good trace over $\mathbf F_q$ is odd. In the second, all four two-division points are rational over $\mathbf F_q$, hence $4\mid(q+1-a_q)$ and $a_q\equiv2\bmod4$. In either case $a_q\ne0$. For $q>3$ such a prime therefore differs from every exceptional prime of $E$, since the latter have supersingular reduction with zero good trace over their prime residue field.

## Removing poles with an absolute congruence

Put $P=P_{\rm all}$ for this curve. Every prime $q$ of potentially multiplicative reduction satisfies
$$                               P\mid q^2-1.                      \tag{5} $$
Indeed $q\ne\ell$ for each exceptional $\ell$. Up to quadratic twist the Tate module at $\ell$ has a Galois-stable primitive cyclotomic line at each level. A Cartan element on the free rank-one unramified quadratic algebra over $\mathbf Z/\ell^{b_\ell}$ preserving such a line must be scalar: if $v$ spans the line and $\omega$ reduces to a generator of $\mathbf F_{\ell^2}/\mathbf F_\ell$, then $v,\omega v$ are a basis by reduction. Thus if Frobenius is inside the Cartan its two Tate eigenvalues $\pm1,\pm q$ (with common sign) agree modulo $\ell^{b_\ell}$, giving $q\equiv1\bmod\ell^{b_\ell}$. If outside, its integral trace is zero modulo this power, so $q\equiv-1\bmod\ell^{b_\ell}$. The argument allows a ramified quadratic twist and uses no assumption on the Tate extension parameter. Multiplying the prime-power congruences proves (5).

For every $X\ge2$, (5) gives the uniform bound
$$
 \sum_{\substack{q\le X\\ q\ {\rm pole}}}\frac1q
 \ll 2^{\omega(P)}
           \left(P^{-1/2}+\frac{\log(2X)}P\right),\qquad P>1.     \tag{6}
$$
Indeed $q\ge\sqrt{P+1}$ and there are at most $2^{\omega(P)}$ root classes of $x^2=1\bmod P$, since all primes dividing $P$ are odd. For each class bound its first possible term by $P^{-1/2}$; the positive reciprocals after the first are bounded by the harmonic sum in step $P$. This removes every potentially multiplicative prime at once. It permits a subpower lower bound for the residue.

## Fourier projection and the common integer

Use all characters of $G=\operatorname{Gal}(T/\mathbf Q)$, including $\delta$. Its order is $\ll_\nu H^\nu$ for every $\nu>0$ by the ramification support and the bound for the number of fundamental discriminants on that support. For $s$ as in the statement, average $L^{(6DU)}(z,W\psi)$ with weights $\psi(s)/|G|$. Only $\psi=1,\delta$ have a pole at one. Their residues agree because $W\delta\simeq W$; both weights are positive. In the remaining factors the twisted standard representation is an irreducible monomial two-dimensional Artin representation. If $k$ happens to be $\mathbf Q(i)$, the identity $\iota\tau\simeq\tau$ causes no further one-dimensional constituent or pole.

The full pole residue of $W$ is $L(1,\delta)L(1,\iota\tau)\gg_\nu H^{-\nu}$. For the first factor this is Siegel's bound. For the second, use the normal field $\mathbf Q(E[2],i)$ of uniformly bounded degree with discriminant $\ll (3DU)^C$. All its irreducible Artin factors are entire except the trivial summand (they are linear or twists of the monomial standard representation). The residue bound from the fixed-degree Brauer–Siegel theorem in [R1325 §2](../results/R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md), and individual $|L(1,\chi)|\ll_\nu H^\nu$, give the asserted lower bound for this real factor. Alternatively its multiplicity two permits a direct effective Stark bound. The deleted factors at one cost at most $H^\nu$ for any fixed $\nu>0$.

For clarity, if $k$ is trivial the transitive two-division field is cyclic cubic. One can replace $W$ by $1\oplus\iota\theta$, where $\theta$ is either faithful cubic character of that field. When the Frobenius fixes all two-torsion and $\iota(q)=-1$, the Euler factor again has only even coefficients. Every other nonidentity two-division action is a three-cycle. The pole is simple only at $\psi=1$, all other factors are Dirichlet functions, and the order-six character has nonzero $L(1)$ with the same subpower bound. At odd $q\ge5$ its tame conductor divides $U$ and the Cartan signs are unramified. Thus (4) and all subsequent estimates remain valid.

Take $X=C_\eta H^{1+\eta/4}$ and a fixed smooth nonnegative nonzero $w$ supported in $(1/2,1)$. The functional equation of each full $L(z,W\psi)$ on the line $\Re z=-1/(100\log H)$ gives $O(H\log^4(3H)(1+|\Im z|)^8)$ by (4). Deleting the Euler factors in $6DU$ costs $\exp(O(\log H/\log\log(3H)))\ll_\nu H^\nu$ on this line, uniformly in $\psi$. Mellin inversion and the positive residue therefore give, on taking $\nu$ sufficiently small in terms of $\eta$,
$$
 \left|\sum_{\substack{m\ge1,\ (m,6DU)=1\\\mathrm{Frob}_T(m)=s}}
                       a_W(m)w(m/X)\right|\gg_\nu X H^{-\nu}
$$
for all sufficiently large $H$. This expression comes from exact character orthogonality on integers prime to the deleted support. The average over the twists introduces no factor $|G|$ into the error. The choice of $\nu$ absorbs the group order and all residue losses by initially applying their bounds with correspondingly smaller exponents.

If $P\le H^{1/3}$, (1) is immediate. Otherwise (6), $2^{\omega(P)}\ll P^{1/8}$, and $|a_W(m)|\le d_4(m)$ show that all terms with at least one pole among their prime divisors have total absolute contribution
$$
   \ll X\log^3(2X)\sum_{\substack{q\le X\\q\ {\rm pole}}}q^{-1}
   \ll XH^{-1/9}
$$
for large $H$ (enlarge the constant for bounded $H$). Here $d_4(qm)\le4d_4(m)$, and the exponent $1/9$ is smaller than $(1/2-1/8)/3$. Thus there is one $m\le X$ in the prescribed class with $a_W(m)\ne0$ and with no pole prime divisor. Every $\ell$ counted in $P_s$ has an odd-exponent prime divisor $q$ of $m$ with $\varepsilon_\ell(q)=-1$. The odd Euler coefficient there is nonzero, so the same nonzero genuine $\mathbf F_q$ trace from the first section is divisible by $\ell^{b_\ell}$. If several original levels select the same $q$, their powers are coprime and may be multiplied. Hasse now gives
$$                    P_s\le2^{\omega(m)}\sqrt m .
$$
Absorbing the subpower factor proves (1), with a harmless rechoice of the initial $\eta$ if necessary. For bounded $H$ the uniform coarse polynomial bound for all $K_\ell\ne k$ in [the first-escaping-level note](2026-12-07-a-fourth-power-obstruction-on-even-nonquartic-poles-in-the-common-cartan-field.md) handles the finite small range without controlling $P_k$.

For comparison, [R1325](../results/R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) supplies a stronger exponent for one distinct field. Formula (2) covers all distinct fields simultaneously for real $k$, including the two imaginary fields inside $k(i)$, and all rational denominators. [R1837](../results/R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) pays all poles; [R2045](../results/R2045-all-original-cartan-depths-and-the-simultaneous-tate-prime-sieve.md) is restricted to the full projective three-image and pays non-cubic pole valuations. Even pole valuations contribute to neither $D$ nor $U$ here. Under a square reduced denominator and real $k$ (equivalently $J>1728$ in the nontrivial-sign case), the odd parts of $D$ away from $3$ come only from positive odd valuations of $J-1728$. Both these numerator supports can still grow.
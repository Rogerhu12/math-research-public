# A uniform quarter-power cost for the first two-adic denominator stratum

Let $J=j(E)$ for an arbitrary non-CM $E/\mathbf Q$, $D=|\mathrm{disc}\,\mathbf Q(\sqrt{J-1728})|$ (use $D=1$ for trivial sign), $U=\prod_{v_qJ>0,\ q\ge5,\ 3\nmid v_qJ}q$, and $P=\prod_{p>37}p^{h_p}$ over the genuine exceptional primes at their full nonsplit Cartan normalizer depth. For nonintegral $J$ with square reduced denominator put
$$
 b=\min_{v_qJ<0}v_2(-v_qJ),\qquad T=\prod_{v_qJ<0,\ v_2(-v_qJ)=b}q.
$$
In the other cases put $T=1$. For every $\eta>0$ there exist effective absolute constants $c_\eta,C_\eta$ such that
$$
                    P\le c_\eta(6DU)^{C_\eta} T^{1/4+\eta}.       \tag{1}
$$ 
The exponent on the single true shallow stratum is independent of the sign discriminant and the cubic contact support. All deeper poles, without a bound on their count or size, have disappeared. The factors $DU$ and $T$ still need not be bounded.

## 1. Reducing the variable input to one genuine companion and first difference

Use [the same-CM product theorem](../results/R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md) at its full quantifiers. For integral $J$ it already bounds $P$ by $c(6DU)^C$. Otherwise it bounds by the same polynomial the entire product outside its exact simultaneous CM congruences. A matching prime implies an even denominator. The five fields other than $k=\mathbf Q(\sqrt{-3})$ have $U=1$ in every matching case and are covered by the fixed-small-field shallow-support proof. For every other sign field no matching prime can occur. It remains to treat just $k=\mathbf Q(\sqrt{-3})$ with $U$ and the original cubic two-division field both allowed to vary. Here $R=1$, and the previous theorem supplies one common quadratic normalization $E_0$ and absolutely boundedly many candidate rational CM curves $A_i$ for this particular $E$. Their sixth-power twist parameters have prime factors only over $6U$, up to sixth powers: the two cube classes are prescribed by the original $W=k(E[2])$ and have representatives $b_0^2,b_0^4$ with $b_0$ supported on $6U$, and after the common normalization the possible accompanying quadratic twists have support only $2,3$ and the sign. This absolute bound on the number of groups is independent of $U$.

Assign every matching prime power to one actual candidate, obtaining by CRT group products $P_i$ and isomorphisms $E_0[P_i]\simeq A_i[P_i]$. All have the same $S_3$ two-division field $W$ and same original quotient $k$. View all $A_i$ as rational twists of $y^2=x^3+1$ by six-element automorphism cocycles. Over $k$ the ratios become honest $\mu_6$-valued characters. If the ratio of two restrictions is trivial then the entire relative cocycle descends to $\mathrm{Gal}(k/\mathbf Q)$. Conjugation acts by inversion, so $H^1(C_2,\mu_6)=\mu_6/\mu_6^2$ has order two and its nontrivial class is represented by $-1$, the $k$-quadratic self-twist. The latter is rationally isogenous by multiplication by $\sqrt{-3}$ after identifying models over $k$; the sign change of that endomorphism under conjugation exactly supplies descent to the twist. This degree-three isogeny is invertible at two and all original primes $p>37$. Group these classes together.

For any two remaining distinct groups use their nontrivial character ratio $\psi$ and the nontrivial cubic character $\omega$ of $W/k$. The union of the two proper kernels in $G_k$ cannot be all of $G_k$, so choose an element with both values nontrivial. All the characters have conductor dividing $cU\mathcal O_k$ for an absolute integer $c$ supported on $2,3$: finite orders divide six and ramification at $q\mid U$ is tame, with fixed local bound at $2,3$. Include $\mathbf Q(\zeta_{cU})$ in the joint abelian extension over $k$, increasing the fixed factor to exclude $2,3$. The modulus is stable under conjugation, and all needed characters are conjugation-stable up to inversion. Apply Thorner–Zaman Theorem 1.1 to the normal extension over $\mathbf Q$ with abelian subgroup the Galois group over $k$, as in the same-CM proof §2. The base $k$ is fixed and the maximum individual conductor norm is bounded by $(6U)^C$ also after the cyclotomic inclusion. There is a genuine split rational prime $r\nmid6U$, $r\ll(6U)^C$, with $\omega,\psi$ both nontrivial. Its two-torsion is a three-cycle so $E_0$ has good reduction: it cannot be a pole, and all remaining bad primes outside the pole set divide $6U$. It cannot be a matching representation prime since those are inert. The two CM Frobenius values at a prime above $r$ have the form $\pi,v\pi$ for a common choice of CM type, with $v=\psi(\mathfrak r)\in\mu_6$ nontrivial. Both generate the same prime above $r$ by the CM Hecke formula. If their integer traces agreed, these two non-equal roots of a common quadratic with determinant $r$ would be conjugate, contradicting their equal prime ideals at a split prime. Thus both $P_i,P_j$ cannot exceed $4\sqrt r$, by congruence to the same integer $a_r(E_0)$. As the number of groups is absolute, all but one have **whole group product** bounded by $(6U)^C$. Together with the discarded nonmatching product we may henceforth bound
$$
                   P\ll(6DU)^C P_A
$$
for one actual companion $A$ with $E_0[P_A]\simeq A[P_A]$. This did not count individual small primes and did not divide by any group size.

For $b\ge4$ the unconditional level-sixteen estimate gives $P\ll(6U)^C$ since $T_{16}=1$. For $b=1,2,3$, both $E_0[2^b]$ and $A[2^b]$ are unramified outside $6U$. For $E_0$ use its multiplicative Tate exponents at poles and the common normalization good everywhere else off $6U$. Their common residual module is absolutely irreducible. As in the fixed-field proof, equality of traces everywhere over $\mathbf Z/2^b$ implies equality after an integral change of basis by the four group matrices and perfect trace pairing. For unequal traces put both representations in their bounded-degree joint extension, enlarged by $\mathbf Q(\zeta_{24})$ and a rational quadratic extension ramified at every $q\mid U$ (use $\mathbf Q(\sqrt U)$ when $U>1$). The local different bound and fixed degree imply discriminant $\ll(6U)^C$. Choose a lift of a detecting class; the effective bounded-degree least-prime theorem gives $r_1\ll(6U)^C$. Enlarge by $\mathbf Q(\sqrt{r_1})$ and lift the class again; degree is still bounded, the discriminant is still polynomial in $6U$, and $r_2$ is distinct and of the same bounded size since $r_1$ ramifies. Both rational primes are away from $6U$ by construction. Assign every factor of $P_A$ to one of the two witnesses different from its base prime. The product assigned divides $r_i-\chi_k(r_i)$ at a pole, or a nonzero integer trace difference bounded by $4\sqrt{r_i}$ at good reduction. This gives $P_A\ll(6U)^C$ in the differing-representation case. Otherwise we have a single true joint marking on $E_0[2^b]$ and $A[2^b]$ for the remaining case, also at $b=1$.

## 2. True local data with a growing cubic contact

Take the actual first difference modulo $2^{b+1}$. Exactly the nilpotent-line basis computation in the fixed-field proof gives an additive scalar projection and rational quadratic character $\lambda_{\mathbf Q}$ of square class $\kappa T$ supported away from $T$ only at primes dividing $6U$ and the real place. At each $q\mid T$ its ramification is nontrivial, and at all deeper poles it is trivial. The sets of $q\mid U$ and poles are disjoint by the signs of the valuations. Write $\lambda=\lambda_{\mathbf Q}\circ N_{k/\mathbf Q}$ and $\nu=\lambda\omega$. At each undeleted prime $\mathfrak r\nmid 6UT$,
$$
         \omega(\mathfrak r)\ne1,\quad N\mathfrak r<P_A^2/16
                          \quad\Longrightarrow\quad\lambda(\mathfrak r)=1.  \tag{2}
$$
Indeed it is a degree-one prime above a split three-cycle, never a pole and never any original $p$ in the group. At all those primes the actual residue trace difference is $2^b$ times the scalar bit modulo $2^{b+1}$. Congruence on the single $P_A$ and Hasse give integer equality. At $q\mid T$ both varying characters have the nontrivial quadratic component on each residue field above $q$, by the same tame norm calculation as before. All their other conductor exponents divide a uniform modulus $m_0\mathcal O_k$, $m_0=cU$, coprime to $T$. Here $c$ is fixed, chosen divisible by $6$ and all required ramification powers there. The modulus can be increased with a fixed absolute factor at $2,3$.

A coarse effective comparison holds with no size restrictions:
$$
                             P_A\ll(6UT)^{C_0}.                     \tag{3}
$$
The two nontrivial characters $\omega,\lambda$ have relatively prime exact orders $3,2$; the latter is nontrivial since $T>1$ ramifies unavoidably away from $6U$. Thus they have a simultaneous nontrivial value. Use the abelian-over-$k$ least rational prime estimate as above, now with modulus $cUT\mathcal O_k$, requiring all its rational prime divisors to ramify in the auxiliary cyclotomic extension (the factor $c$ is divisible by $24$). All single-character conductors are $\ll(6UT)^{C_0}$ independently of the number of primes. The resulting rational prime is split and violates (2) unless it is $\ge P_A^2/16$.

## 3. Quantitative transfer of the short-sum argument

Fix $0<\delta<1/10$. There is an effective $\alpha=\alpha(\delta)>0$ for which the argument of the fixed-field shallow-support theorem works uniformly for $m_0\le T^\alpha$, with $Y=T^{1/2+\delta}$, $X=T^{1/2+3\delta}$. The following details keep all modulus losses polynomial even though $\omega$ and the auxiliary $S$-part of $\lambda$ vary.

All ideal characters are on the fixed Eisenstein lattice, with finite units. On elements prime to $m_0T$, the full finite-order character factors by CRT into a residue weight modulo $m_0\mathcal O_k$ and the quadratic factors modulo $T\mathcal O_k$; extend by zero for the common deletions. For the latter the complete moment at rational shifts is identical to the fixed-field proof, with constants independent of $m_0$ so long as the shift step is coprime to $T$. There are at most $m_0^2$ residue classes for the fixed weight, which is bounded by one. Absolute values permit summing their estimates. We detail permissible losses in the Burgess average to avoid assuming uniformity in the external modulus.

First use the fixed proof at the smaller required threshold exponent $\delta/2$ to choose $j$ large and a small $\kappa>0$, for example $\kappa=\delta/300$. Put $V=\lceil T^{1/j}\rceil$; choose $j$ so $2/j<\delta/4$. For each residue class modulo $m_0$ average multipliers $u$ prime to $T$ of norm up to
$$
 A=\min\{\,y/(C V^2 m_0^2 T^{2\kappa}),\ T^2/(Cy)\,\}.
$$
Use shifts $m_0uv$, preserving the residue class, and the same complete moment for the $T$-part. Geometry, multiplier count, and the upper bound for multiplicative energy, with a residue class imposed or ignored in taking the upper bound, hold as before uniformly. The boundary translation has size $O(\sqrt y\,T^{-\kappa})$ and costs $O(yT^{-\kappa})$ per class. For $T^{1/2+\delta}\le y<T^{1+\kappa}$ and $m_0\le T^\alpha$, choose $\alpha<\delta/40$. Then both options for $yA$ are $\gg T^{1+3\kappa}$ for sufficiently large $T$, and $A$ grows as a fixed positive power. Hölder gives per-class relative error (relative to $y$, disregarding the smaller class size)
$$
 O(T^{-\kappa})+T^{o(1)}
       ((T+T^2/V^j)/(yA))^{1/(2j)}\ll T^{-c_1(\delta)}
$$
for an effective positive $c_1$, uniformly in $m_0$. For $T^{1+\kappa}\le y\le (m_0T)^8$ use $u=1$ and $O(1+y/T^2)$ multiplicity per class, again independent of $m_0$; boundary from $m_0V$ is $O(yT^{-\kappa})$ after further decreasing $\alpha$ and enlarging $j$. The same moment saves a power $c_2(\delta)>0$. Choose $\alpha$ also smaller than $\min(c_1,c_2)/10$. Summing the at most $m_0^2$ class errors preserves a fixed positive power saving. Above $(m_0T)^8$ use complete period modulo $m_0T$ on the full lattice; the nontrivial $T$-factor gives zero mean and disk tiling gives
$$
 S_{\lambda,\nu}(y)\ll m_0T\sqrt y+(m_0T)^2 .
$$
This proves uniform short sums and the summable $L^*(1,\mu)$ truncation tail for $\mu=\lambda,\nu$, by partial summation as in the fixed proof. No dependence exponential in $m_0$ was introduced.

The principal star coefficients count ideals prime to $6UT$ with mean $c_{T,U}\gg_\gamma(m_0T)^{-\gamma}$ effectively. The fixed-field trivial ideal count and Möbius deletion give error $O_\gamma((m_0T)^\gamma(1+\sqrt y))$. For the cubic character, zero-extend already modulo $m_0$; its full mean is zero and its disk sum is $O(m_0\sqrt y+m_0^2)$. Möbius deletion of $T$ gives error $O_\gamma(T^\gamma(m_0\sqrt y+m_0^2))$ for the star sum. These give, in the hyperbola where the varying ideal norm is $\le Y$, an error bounded by
$$
 O_\gamma((m_0T)^\gamma(m_0\sqrt{XY}+m_0^2Y)).
$$
Since $Y/X=T^{-2\delta}$, this saves a power with $\alpha,\gamma$ sufficiently small. The complementary hyperbola portion saves another uniform positive power by the preceding short-sum estimate.

Finally $\nu^2=\omega^2$ is nontrivial. Although it can now vary, $|L(\sigma,\omega^2)|\ll\log(2m_0)$ for $1\le\sigma\le2$ by absolute summation to $(2m_0)^8$ followed by its primitive complete-period tail $O(m_0\sqrt y+m_0^2)$. Similarly $|L'(\sigma,\nu)|\ll\log^2(2m_0T)$. The nonnegative trigonometric Euler-product inequality from the fixed proof gives
$$
 |L(1+t,\nu)|\gg t^{3/4}(\log(2m_0))^{-1/4},\qquad 0<t<1.
$$
Taking $t=(\log(2m_0T))^{-16}$ yields an effective positive lower bound $\gg(\log(2m_0T))^{-13}$ at one: the derivative error is $O(\log^{-14}(2m_0T))$. Positivity uses $\nu^c=\bar\nu$ as before. The star deletion of factors over $6U$ which were originally unramified costs at most $(m_0T)^\gamma$ in the reciprocal lower bound. After decreasing $\gamma$, the same two hyperbola sums have a nonzero difference at $X$ uniformly in $m_0\le T^\alpha$, whereas (2) makes all coefficients equal at all norms $<P_A^2/16$. Consequently $P_A\le4T^{1/4+3\delta/2}$ in this range for all effectively sufficiently large $T$.

For $m_0>T^\alpha$, (3) bounds $P_A$ by a fixed effective power of $6U$, with exponent depending on $\alpha$, since $T<m_0^{1/\alpha}$. This also absorbs bounded ranges. Combine with the nonmatching factors and the five fixed fields, and take $3\delta/2\le\eta$ to obtain (1).

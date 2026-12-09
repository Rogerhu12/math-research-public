# A horizontal central-value average for the Eisenstein rotation field of an original curve

**Status: proved.** Let $M=\mathbf Q(\sqrt{-3})$. Let $B/\mathbf Q$ be a rational sextic twist of $y^2=x^3+1$, with conductor $N_B$ and global root number $W(B)=-1$. For each inert $p>37$ prime to $N_B$, put $t=(p+1)/6$ and let $L_p$ be the unique subfield of index two in the ring class field $H_p(M)$. Write $T_p=\operatorname{Gal}(L_p/M)$, a cyclic group of order $t$. Let $\phi$ be the algebraic Hecke character of $B$ over $M$. The central point is $1$ and ideals at the conductor contribute zero.

**Theorem.** There is an absolute effective constant $c$ such that, whenever
$$
                     p>c\sqrt{N_B}\,(1+\log(2N_B))^2,                \tag{1}
$$
at least one nontrivial character $\chi$ of $T_p$ satisfies $L(1,\phi\chi)\ne0$. In fact the mean normalized by $t$ is positive and differs from
$$
             2L(1,\chi_{-3})\prod_{v\mid N_Bp}
                       \big(1-\chi_{-3}(v)/v\big)                    \tag{2}
$$
by the effective error in (5) below. In (2) the product is over rational primes. This is a horizontal estimate with the conductor of $B$ visible; it is independent of any threshold in a fixed-prime anticyclotomic tower.

Suppose $E/\mathbf Q$ is non-CM with nonintegral $J$, rational discriminant $\Delta$, and take its actual marked-neighbor target $B:y^2=x^3-1728/\Delta$. If $W(B)=-1$ and $p$ is as above with $t$ prime, **$p$ cannot be an original nonsplit-normalizer prime with rotation field $M$**. In particular, under these hypotheses a true $M$-prime with prime $(p+1)/6$ must divide $N_B$ or satisfy
$$
                     p\le c\sqrt{N_B}(1+\log(2N_B))^2.              \tag{3}
$$
This applies to an isolated coefficient, to all denominator depths and all positive-contact supports; it does not require a large height of $J$ or a common auxiliary marking. It does not assume there are infinitely many primes $p$ with $(p+1)/6$ prime.

For arbitrary $t$ prime to $3$ (equivalently $9\nmid p+1$) and any original $M$-prime satisfying (1) with $p\nmid N_B$, there must be a missing nontrivial rotation on the residual marked orbit. Hence
$$
     \log\operatorname{den}(J)\le\tfrac14 p(p-1)\log(p+1),\qquad
     h(J)\le \tfrac14 p(p-3)\log\!\big((p^2-1)/(p-3)\big)
                        +O(p\log(2p)).                                \tag{4}
$$
A pole of order at least $p^2$ is excluded; for sufficiently large such $p$, $E$ cannot attain three prime layers at coefficients at least $p$, counted with multiplicity. The height conclusion for a missing character also applies to integral $J$ if the remaining hypotheses on the true prime and target hold; the prime-order exclusion (3) uses the nonintegral hypothesis.

## 1. Orthogonality and the two families of principal ideals

The ring class trace theorem identifies $T_p$ with
$$
 (\mathcal O_M/p)^\times/
    \langle(\mathbf Z/p)^\times,\mathcal O_M^\times,\sqrt{-3}\rangle .
$$
Indeed the residue torus has order $p+1$. Global units modulo rational units remove the subgroup of order three. The class of $\sqrt{-3}$ has order exactly two in the quotient: it is the nonidentity involution in the residue torus and is not in its order-three unit subgroup. Class number one then gives the displayed description. Thus a principal ideal $(\alpha)$ prime to $p$ is trivial in $T_p$ precisely when, after multiplying $\alpha$ by a global unit, its residue is rational scalar or a scalar times $\sqrt{-3}$. This describes fixed lines in the actual Eisenstein lattice, as opposed to an arbitrary index-$t$ residue condition.

Let $C=\sqrt{N_B}$, $u=2\pi/(Cp)$, and let $m$ be the squarefree product of the rational primes dividing $N_Bp$. Every nontrivial $\chi$ of $T_p$ has exact conductor $p$ over $M$. All the forms $\theta_{\phi\chi}$ have conductor $N_Bp^2$ and sign $+1$, by good reduction at $p$ and the common-sign computation in [the ring-class trace theorem, §§3–4](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md). Their Fourier coefficients are real, owing to conjugate self-duality. Mellin inversion and the weight-two functional equation give twice the exponentially smoothed Dirichlet series for the central value, with $\exp(-uN\mathfrak a)$ as weight on ideals. The following formula is uniform whenever $u\le1$:
$$
 \begin{split}
 \frac1t\sum_{1\ne\chi\in\widehat T_p} L(1,\phi\chi)
 &= 2L(1,\chi_{-3})\prod_{v\mid m}(1-\chi_{-3}(v)/v)\\
 &\quad +O\!\left(2^{\omega(m)}\sqrt u+
      (1+Cp)\exp(-\pi p/(2C))+\sqrt{C/p}\right).                    \tag{5}
 \end{split}
$$
All implied constants are absolute and effective. To prove it, temporarily include the sum for the trivial character with the *same* exponential weight and the primes $p$ omitted. No functional equation for this artificially smoothed term is invoked. Its absolute value is $O(1/\sqrt u)$. In fact $|\phi(\mathfrak a)|=\sqrt{N\mathfrak a}$ and the number of ideals of $M$ of norm at most $X$ is $O(X)$ with absolute effective constant: choose a generator in the fixed Eisenstein lattice and count the lattice points of squared modulus at most $X$. Partial summation against $x^{-1/2}\exp(-ux)$ gives the asserted bound. Deleting the artificial term after division by $t$ costs $O(\sqrt{C/p})$.

Character orthogonality retains exactly the ideals in the two congruence families just described. If $N\mathfrak a<p^2/4$ then its generator, after multiplication by a unit, lies on the corresponding line **over the rationals already**. For the first family $\alpha-\bar\alpha\in p\mathcal O_M$ has absolute value less than $p$ and hence is zero. For the second family $\alpha+\bar\alpha\in p\mathbf Z$ likewise vanishes; a trace-zero Eisenstein integer is an integral multiple of $\sqrt{-3}$. The latter ideals are all omitted, because the local restriction of the unitary $\phi$ to $\mathbf Q_3^\times$ is the ramified character $\chi_{-3,3}$, so $\phi$ is ramified at the unique prime over $3$. The remaining small ideals are exactly $(n)$ with positive $n$ prime to $m$ and norm $n^2<p^2/4$. Their Hecke value is $n\chi_{-3}(n)$: this is the rational-idele restriction, or the equality of the central character of the CM theta newform with the trivial Dirichlet character after the factor $\chi_{-3}$ is removed. Each such ideal is counted once, regardless of the number of possible global-unit generators.

The total error from all the remaining ideals of norm at least $p^2/4$, including the harmless extension of the rational-ideal sum to infinity, is $O((1+Cp)e^{-\pi p/(2C)})$. Indeed the number of ideals at integer norm $b$ is at most $\tau(b)\le 2\sqrt b$; the absolute sum at that norm before smoothing is at most $2$. This leaves
$$
                         2\sum_{(n,m)=1}\frac{\chi_{-3}(n)}{n}e^{-un^2}.
$$
The partial sums of $\chi_{-3}(n)1_{(n,m)=1}$ are bounded by $2^{\omega(m)}$ by inclusion-exclusion and the bounded partial sums of this fixed character. The function $(1-e^{-ux^2})/x$ has supremum and total variation $O(\sqrt u)$: after scaling it increases to its single positive maximum and then decreases to zero. Partial summation therefore permits deletion of the smoothing at cost $O(2^{\omega(m)}\sqrt u)$. The resulting conditionally convergent Dirichlet series has the Euler value in (5).

Finally $2^{\omega(m)}\le 2\,2^{\omega(N_B)}\ll N_B^{1/4}$ by separating the finitely many primes less than $16$. Thus its error after multiplying by $\sqrt u$ is $O(p^{-1/2})$. The positive main term is bounded below by an effective absolute constant divided by $1+\log(2N_B)$. Indeed the factor at $p$ is $1+1/p$, the factor at $3$ equals one, and if the distinct primes of $N_B$ are $r_i$ in increasing order then $r_i\ge i+1$ gives $\prod(1-1/r_i)\ge1/(1+\omega(N_B))$. Here $L(1,\chi_{-3})=\pi/(3\sqrt3)>0$. For an effective, sufficiently large absolute $c$ in (1), all three errors of (5) total less than half this lower bound. For the exponential error, set $x=p/C$; then $(1+C^2x)e^{-\pi x/2}$ decreases faster than the required inverse logarithm once $x\ge c(1+\log(2N_B))^2$. This proves the horizontal nonvanishing statement.

## 2. Passing from an analytic mean to the original prime

For an actual $M$-prime at $p$, the mark of the residual degree-$p$ neighbors is on this $B$ because $p=-1\bmod6$. The $C[6]$-trace theorem supplies a nonzero free point of exact nontrivial tame character type in $B(L_p)$. Its construction uses a true pole: the five other finite coordinates in the order-six orbit of its missing line are $0,\pm u,\pm3u$ and its leading logarithm is a unit times $X^{-3}\Phi_5(X)\Phi_6(X)$ for a primitive $p$-th root. There is positive rank in the new part over $L_p/M$. This point is independent of any analytic nonvanishing criterion.

Take the character $\chi$ found in (5), of order $b>1$. If $(3,b)=1$ then $M\cap\mathbf Q(\mu_b)=\mathbf Q$. The values of $\phi$ on ideals lie in $M$, by complex multiplication by the full Eisenstein order over $M$; equivalently the rational CM newform has coefficient field $\mathbf Q$ and its CM character has field $M$. The embeddings fixing $M$ act transitively on the exact order-$b$ characters in a cyclic group. Consequently all factors of the form $\phi\chi'$ for $\chi'$ of this same order, including both inverse rotations, belong to the coefficient orbit of $\phi\chi$. On restriction to $M$, the modular factor $A_{\phi\chi}$ and its copies therefore account for the complete order-$b$ part of $B(L_p)$, as in the finite Weil-restriction argument of the ring-class trace theorem. The central nonvanishing for $\phi\chi$ gives zero rank on this whole part by Gross–Zagier–Kolyvagin–Logachev and the CM self-twist. This does not assume parity or finiteness of Tate–Shafarevich groups in higher analytic rank. If $3\mid b$ the two inverse CM types may have different coefficient orbits, so that a single nonzero central value cannot be used for this inference.

If $t$ is prime, every nontrivial character has this same order $t$ and $t>3$. Thus rank cannot increase from $M$ to $L_p$, contradicting the true $C[6]$-trace. If $(t,3)=1$ but $t$ is composite, choose any nonzero contribution to (5); its exact order $b$ is still prime to three. To lift the resulting missing character from $L_p$ to the original orbit, the map $C\to T_p$ has kernel $C[6]$. On an inflated order-$b$ character the unnormalized subgroup sum over $C[6]$ acts by six. Thus if the marked orbit in $D_p$ had this character, its $C[6]$-trace into $L_p$ would have it too. This last implication does not require a pole. The two height bounds and the exclusion of three sufficiently large layers now follow from [the full residual rotation theorem, (1)–(2) and §4](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md). For a single pole of order at least $p^2$, its size $q\ge2p-1$ contradicts (4) directly.

The effective conductor in (1) is the true conductor of $y^2=x^3-1728/\Delta$, so it can vary with the original discriminant. Qualitative boundedness with fixed discriminant in cases already covered by full-depth ideal comparisons, and the previous four-CM reduction for cube $J$, are not inputs to the mean (5). In particular (3) supplies a conductor-explicit restriction also in the outstanding geometric branch with squareclass $[\Delta]=[-3]$, nonintegral $J$ with even pole orders and an original two-label compatible with an Eisenstein CM curve. A proof of the existence of a non-CM curve with the additional exceptional $p$-label would be a different assertion.

## 3. The sign on a nonintegral family with the Eisenstein two-label

Here is a direct check that the discriminant squareclass and the even pole orders in this branch do not themselves rule out $W(B)=-1$. It involves no choice or search of original coefficient primes. Start with the short equation
$$
                       y^2=x^3-6x-57/7,
        \qquad \Delta_0=-432(41/7)^2.
$$
For the same fixed $\Delta_0$, the positive target $Y^2=X^3-1728\Delta_0$ is isomorphic by scaling by six to
$$
                    C:y^2=x^3+b_0^2,\qquad b_0=164/7.
$$
The initial invariants give $R=(8,228/7)$ there. This point has infinite order. At $5,11$ the model has good reduction and point counts $6,12$ since cubing is a permutation in both residue fields. These bound rational torsion by six (and exclude any exceptional primary part at either of the two primes by reduction at the other). There is no rational two-point since $b_0^2$ is not a rational cube. The rational three-points are just $\pm T$ with $T=(0,b_0)$, by the division polynomial $3x(x^3+4b_0^2)$ and the fact that $2b_0$ is not a cube. Thus $R$, with nonzero $x$, is non-torsion.

The negative target has square constant with square root $14/41$. Multiplication of this square root by $41^3$ gives the cubefree representative $c=2\cdot7\cdot41^2$ of its class, so it suffices to compute the root number of $y^2=x^3+c^2$. In the formula of [Várilly-Alvarado, Lemma 4.1 and Proposition 4.4](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11), the sign at $2$ is minus because $v_2(c^2)=2$, and that at $3$ is plus because $c^2=1\bmod9$. At $7$ the valuation is $2$ and $(-3/7)=+1$; at $41$ it is $4$ and $(-3/41)=-1$. All other finite signs are plus. Including the archimedean sign gives $W(B)=-1$.

More precisely, for every fixed finite set $S$ of rational primes there are infinitely many non-CM rational $J$ with this same discriminant class, with every pole outside $S$ and of order a multiple of six, and with one fixed Eisenstein two-division module. Enlarge $S$ to contain $2,3,7,41$. For a sufficiently divisible fixed positive $k$, all $P_n=T+[3kn]R$ remain as close to $T$ as desired at each prime of this enlarged set. This follows from the finite index of any fixed open subgroup of the compact local elliptic group. Put $c_4=6^2x(P_n)$ and $c_6=6^3y(P_n)$. The equation $c_4^3-c_6^2=1728\Delta_0$ gives a rational curve with these invariants, of discriminant $\Delta_0$, via its standard short Weierstrass equation. Since $x(T)=0$, the invariant $J=c_4^3/\Delta_0$ may be made integral at all primes of $S$. Outside $S$ the constant and scalings are units, and negative valuations of an $x$-coordinate in this integral Weierstrass model are even. All pole orders are therefore divisible by six. The $J$ are infinitely many since the nonconstant map $P\mapsto J(P)$ has finite fibres. Only finitely many of these $J$ can be integral, by Siegel's theorem on $S$-integral points on the fixed $C$; nonintegral rational $J$ are non-CM.

For the two-label, the class of $y+b_0$ in $\mathbf Q^\times/\mathbf Q^{\times3}$ defines the usual three-isogeny descent homomorphism on $C$. This also follows by intersecting $C$ with $y=mx+s$: the three intersection values of $y+b_0$ have product $(s+b_0)^3$, and the values at inverse points multiply to the cube $-x^3$. At $T$ the class is $[2b_0]$, and every $P_n$ has that class. Cardano's two radicands for the short two-division cubic are $(c_6\pm\sqrt{c_6^2-c_4^3})/1728=(y(P_n)\pm b_0)/8$. Their product is a cube and $2b_0$ is noncubic. Thus the splitting field is exactly $M(\sqrt[3]{2b_0})$ for every such $n$, with its natural $S_3$ action on three roots. It gives the same two-module as $y^2=x^3-2b_0$. This calculation verifies sign and label compatibility on the geometric family; it does not assert that any member realizes a large coefficient label or that its pole orders have an additional variable prime factor.

The mean (5) alone permits vanishing at other character orders when $t$ is composite. It also leaves open the forced-odd-sign family $W(B)=+1$, and it gives no uniform control when the conductor in (1) is too large compared with $p$.
## 4. A bound in terms of the variable positive cubic support

Keep the original non-CM curve with nonintegral $J$, and now suppose its discriminant squareclass is $[-3]$ (so the quadratic field of its nontrivial discriminant sign is $M$). In particular the rational model can have $\Delta=-3t_0^2$ with $t_0\in\mathbf Q^\times$, and $B=B_-:y^2=x^3+(24/t_0)^2$. Define two coprime squarefree integers
$$
 U=\prod_{q\ge5,\ v_q(J)>0,\ 3\nmid v_q(J)}q,
 \qquad D_{\rm pole}=\prod_{q\ge5,\ v_q(J)<0,\ 3\nmid v_q(J)}q .
$$
These are respectively the **positive** cubic-contact support away from $2,3$ and the part of the genuine denominator support with pole order prime to three in the sense of not divisible by three. Empty supports have product one. Then
$$
            U D_{\rm pole}\le \sqrt{N_B}\le c_0 U D_{\rm pole}       \tag{6}
$$
with an absolute effective constant. Indeed for $q\ge5$ one has $v_q(\Delta)\in2\mathbf Z$ and $v_q(J)=3v_q(c_4)-v_q(\Delta)$. On $B$, $v_q(-1728/\Delta)=-v_q(\Delta)$. If it is zero modulo six, scale by a rational power of $q$ to obtain an integral unit constant, hence good reduction. Otherwise it is two or four modulo six. On passing to a sixth root of the constant one obtains the good curve $y^2=x^3+1$, and the resulting nontrivial inertia is tame cyclic of order three, with no fixed line of eigenvalue one on a prime-to-$q$ Tate module. Its conductor exponent is exactly two. This gives the prime-to-six factor of (6), and the two excluded local conductor exponents are bounded effectively: $\mathbf Q_v^\times/\mathbf Q_v^{\times6}$ is a fixed computable finite group for $v=2,3$, so only finitely many sextic twists have to be tested there.

Consequently suppose an actual $p>37$ with rotation field $M$ satisfies $t=(p+1)/6$ prime, $p\nmid N_B$ and $W(B)=-1$. Then
$$
        p\ll U D_{\rm pole}\,\bigl(1+\log(2U D_{\rm pole})\bigr)^2. \tag{7}
$$
The implied constant is absolute and effective. If $D_{\rm pole}>1$, any of its prime divisors $q$ is a genuine pole and already satisfies $q\ge2p-1$. The first genuinely different support-only conclusion is therefore the following: if **every pole away from $2,3$ has order divisible by three**, then
$$
                          p\ll U(1+\log(2U))^2.                        \tag{8}
$$
Here $U$ and the discriminant class may vary with the original input. For an actual large coefficient there are no genuine poles at $2$ or $3$ by the same Tate inequality. In particular, in the even-denominator branch (8) applies if all pole orders are multiples of six. Evenness alone would not justify deleting $D_{\rm pole}$.

If $t$ is composite and $3\nmid t$, (6) can instead be inserted in the horizontal threshold of (1): above an absolute effective constant times the right-hand side of (7), there is a missing rotation character and hence the height and higher-layer conclusions (4). The nonzero small trace then need not have that missing character; this last assertion does not exclude the isolated coefficient. The previous fixed-class, integral and four-CM reductions retain their earlier scope.

## Sources

The horizontal estimate (5) is proved directly by finite-character orthogonality and elementary counting in the fixed Eisenstein lattice. The CM modular rank-zero implication and the exact local sign are the published inputs stated in [the ring-class trace theorem](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md).

For the explicitly constructed geometric family, the local signs were checked against Anthony Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces*, Algebra & Number Theory **5** (2011), no. 5, [Lemma 4.1 and Propositions 4.3–4.4](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf). The use of Siegel's theorem is only to remove finitely many integral invariants from that fixed positive-rank family. The family proves compatibility of the discriminant, sign and two-label conditions, not the existence of an exceptional residual prime.

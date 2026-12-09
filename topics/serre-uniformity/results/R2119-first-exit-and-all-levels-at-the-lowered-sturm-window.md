# First escape with deep poles removed and the product of every attained Cartan level

状态：已证明。会话 Astra-serre-272e3495-20261206。§§1–3保留own-p二次扭好化，§4逐式处理全部原潜好类型及所有实际素数的最高层乘积；费用仍随原导子与浅极点变化。

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and let $p>37$ have image in a nonsplit Cartan normalizer. Write $K$ for its quadratic field, $\chi$ for its character, $h$ for the greatest lifted normalizer depth and $P=p^h$. Assume $E$ has a quadratic twist good at $p$. Choose one rational twist $E_0$ good at $p$ and multiplicative at every pole of $J$, as in [R2118, §§1–2](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md). Put

$$
 N_0=N^{(p)}(E_0[p]),\quad
 T=\{q:v_qJ<0,\ v_p(-v_qJ)=h\},\quad L=N_0\prod_{q\in T}q^2,\qquad
 B(L)=\left\lfloor\frac{L}{6}\prod_{\ell\mid L}(1+1/\ell)\right\rfloor .

$$
The normalization at 2, including any resulting change of conductor, is included in $N_0$. Every pole is prime to $pN_0$. Every pole outside $T$ has order divisible by $p^{h+1}$.

There is an actual rational prime $r\le B(L)$, inert in $K$, coprime to $pL$, satisfying one of the following two conditions.

* $E_0$ has good reduction at $r$, and $v_p(a_r(E_0))=h$. In particular $r\ge P^2/4$.
* $r$ is an original pole outside $T$, and $v_p(r+1)=h$. In particular $r\ge2P-1$.

Consequently $2P-1\le B(L)$. If all the inert poles outside $T$ at most $B(L)$ have $r\equiv-1\bmod p^{h+1}$, then $P^2\le4B(L)$. An empty set satisfies this hypothesis. When all pole orders are divisible by $p^{h+1}$, both bounds use $L=N_0$, with no factor from any denominator prime. In particular if also the poles are all split in $K$, the quadratic bound uses only the potentially-good conductor. The result with $T\ne\varnothing$ charges exactly the primes at which the original inertia first escapes, with the indicated square level cost.

## 1. Saturated integral forms at tame level

Work over a sufficiently large finite extension of $\mathbf Q_p$ with ring of integers $\mathcal O$, uniformizer $\pi$, and residue field $k$. At every level $M$ below, $p\nmid M$. Use the lattice of characteristic-zero cusp forms with integral $q$-coefficients at the standard cusp. In a characteristic-zero subspace $U$ use its intersection with this lattice. It is saturated for coefficientwise division by $\pi$ within $U$: if the coefficients of $f$ all lie in $\pi\mathcal O$, then $f/\pi$ is still in that lattice and that same subspace. Reductions of this lattice are geometric cusp forms. To see the integrality assertion, pull back to fixed-determinant full tame level divisible by $M$ and at least three, adding prime-to-$p$ roots of unity to the coefficient ring if necessary. The compactified fine modular curve has smooth geometrically connected special fibre. An otherwise generically holomorphic section can have vertical poles only on this fibre, whose order is detected by its expansion at one smooth cusp. A cusp section that is integral after division remains a cusp section at all cusps by the same argument applied to the cuspidal line bundle. One may work after a faithfully flat unramified extension. Equality of forms with their $q$-expansions uses the $q$-expansion principle on this connected component; all the forms under discussion descend from $\Gamma_0(M)$.

On such weight-two mod-$p$ cusp forms $\Theta=q\,d/dq$ is injective. Indeed, in Katz's description of the kernel one has $f=A^j g^p$, $0\le j<p$, $j+2\equiv0\bmod p$ and $p\,\mathrm{wt}(g)+j(p-1)=2$, with $g$ still holomorphic. Thus $j=p-2$ and $\mathrm{wt}(g)=3-p<0$; the line bundle has negative degree on the compactified modular curve. This proves the assertion also upon restricting to $\Gamma_0(M)$. See N. Katz, *A result on modular forms in characteristic p*, LNM 601, pp. 53–61, particularly p. 56, (5) and (6), [author's PDF](https://web.math.princeton.edu/~nmk/old/modformcharp.pdf#page=4). It follows by induction that two integral weight-two forms at a common tame level whose coefficients at **all** $p$-prime indices agree modulo $\pi^b$ have all coefficients equal modulo $\pi^b$: reduce the difference, apply injectivity, divide the characteristic-zero difference by $\pi$ in the saturated lattice, and repeat. This induction asserts no characteristic-zero derivative identity.

We also need to apply this fact to finite Hecke systems. Take distinct embedded normalized weight-two eigenforms at level $M$, allowing the common stabilizations with $U_q=0$ described below. Enlarge coefficients to contain all systems and let $\mathscr H\subset\prod_i\mathcal O$ be the integral algebra of their simultaneous full Hecke eigenvalues. It is spanned as an $\mathcal O$-module by the tuples $T_n=(a_n(f_i))_i$, by the Hecke product relations, including the $U$ operators. Its generic fibre is the product algebra by separation of the systems. Its dual lattice is the lattice of integral $q$-expansions in the span of these forms: a generic linear functional yields $\sum_{n\ge1}\lambda(T_n)q^n$, and integrality of every coefficient is exactly $\lambda(\mathscr H)\subset\mathcal O$. This identification works for a list with just one representative of equal systems. If a linear functional on $\mathscr H/\pi\mathscr H$ vanishes on every $T_n$ with $p\nmid n$, lift it integrally using freeness over the DVR; its form has reduction supported on $p$-multiple indices. By the preceding paragraph the reduction is zero, so the functional is zero. Nakayama therefore proves that $\mathscr H$ itself is spanned by the $T_n$ for $p\nmid n$. In particular a ring map on the algebra generated by these tuples determines a full normalized system, including its $T_p$ value. Its associated $q$-expansion modulo any $\pi^b$ lifts to a characteristic-zero integral cusp form, since the ring map is in particular a linear functional on a free lattice. This lifting of a linear functional does not assert a characteristic-zero eigensystem lift of the given point.

## 2. Two genuine finite points and their coefficient at $p$

The two integral representations to compare are $E_0[p^{h+1}]$ and its true quadratic twist $E_1[p^{h+1}]$, where $E_1=E_0^\chi$. They have isomorphic residual representation since a trace-zero unit in the residual Cartan intertwines the sign twist; $\chi$ is unramified at $p$ and at every pole. Both curves are good supersingular at $p$, multiplicative at the same poles, and satisfy the same minimal finite-inertia conditions at all remaining primes away from $p$. At a potentially good prime this follows from the faithful $p'$-inertia quotient and residual isomorphism. At an omitted pole their inertia is trivial modulo $p^{h+1}$ by the Tate valuation criterion. At the primes in $T$ use the unrestricted determinant-fixed condition.

Use the integral $R^T=T^T$ argument in [R2118, §2, items 1–5](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md), which checks the hypotheses of [Diamond–Flach–Guo, §§3.1–3.2](https://www.numdam.org/article/ASENS_2004_4_37_5_663_0.pdf#page=53). It supplies finite-point trace maps for these two **actual** representations to $\mathcal O/p^{h+1}\mathcal O$. After undoing the common minimal Dirichlet twist, its characteristic-zero systems are normalized weight-two forms with trivial character, exact conductor exponents $v_\ell N_0$ at $\ell\mid N_0$, and exponent at most two at $q\in T$. In particular the tuples of good Hecke traces for $r\nmid pL$ belong to the coefficient order of the DFG universal traces. The two finite points send each such tuple to the trace of the corresponding actual Frobenius modulo $p^{h+1}$.

At $\ell\mid N_0$ the residual finite inertia is nontrivial, of order prime to $p$ and determinant one; some element has no fixed vector. The lifts have the same finite inertia character and no invariants, so the local Euler factor is one. Hence $a_{\ell^j}=0$ for every $j\ge1$ on the characteristic-zero newforms. At each $q\in T$ remove the local Euler factor from each form. At conductor exponent zero use $f-a_q f(qz)+qf(q^2z)$, with $f(mz)$ the usual degeneracy translate; at conductor exponent one use $f-a_q f(qz)$; at exponent two the Euler factor is one for a newform of trivial character. (Here $z$ is the upper-half-plane variable.) The resulting simultaneous eigenforms have $U_q=0$, retain every coefficient coprime to $\prod_{q\in T}q$, and have levels dividing $L$. Use them all at $L$; distinct underlying newform systems remain distinct away from $pL$. By the first section their full integral Hecke algebra is generated by the good $T_r,\ r\nmid pL$: all bad $U$ values are zero and powers at good primes use the determinant $r$. Thus it is contained in the universal trace order after the Teichmüller untwist, and restricting the two actual trace maps yields two full finite $q$-expansions $f_0,f_1$ at level $L$. In particular we have not tacitly assumed that finite-ring level lowering gives an individual newform modulo $p^{h+1}$.

For each $i$, compare $f_i$ with the weight-two form of the genuine elliptic curve $E_i$. At all $r$ away from $p$, the two levels and the actual bad primes, their coefficients coincide modulo $p^{h+1}$; the good Hecke recursions and multiplicativity give this at all indices coprime to that finite set and $p$. At each of the bad primes of either level or curve deplete **both** forms, preserving all coefficients at indices prime to that prime and setting the others to zero. This integral operation is available at a higher level still prime to $p$: use $1-V_rU_r$ after first viewing at a level divisible by $r$. It acts on any lift of the finite expansion. The two depleted forms now agree at all $p$-prime indices. The induction of §1 at this common level proves equality at $p$ to the full precision. Removing these depletions does not change that coefficient. Consequently

$$
                         a_p(f_0)=a_p(E_0)=0=a_p(E_1)=a_p(f_1)
                            \pmod{p^{h+1}} .

$$
Passing to the high common level in this paragraph establishes just the coefficient at $p$; the two forms to which the final bound applies remain at $L$.

## 3. The prime detecting the trace

On a good prime $r\nmid pL$ the two lowered coefficients are $a_r(E_0)$ and $\chi(r)a_r(E_0)$ modulo $p^{h+1}$. At an omitted pole they instead equal $\epsilon_r(1+r)$ and $\chi(r)\epsilon_r(1+r)$, with the common multiplicative splitting sign $\epsilon_r=\pm1$, by the actual Tate module. At places dividing $L$ both coefficients vanish. Every prime dividing the discriminant of $K$ divides $N_0$, since scalar-trivial residual inertia cannot ramify its defining quotient. At all outer elements the original trace vanishes modulo $P$; in particular at inert good $r$ and inert omitted poles we have $P\mid a_r(E_0)$ and $P\mid r+1$, respectively.

Suppose there is no indicated prime through $B(L)$. The finite systems agree at every prime through $B(L)$, including $p$. The full Hecke recurrences imply equality of all their coefficients through $B(L)$. The weight-two Sturm bound at $\Gamma_0(L)$ gives equality of the two entire expansions modulo $p^{h+1}$. For clarity, apply the prime-ideal version to the difference of two integral cusp-form lifts, divide the difference by $\pi$ in the saturated lattice after each mod-$\pi$ vanishing, and repeat $v_\pi(p^{h+1})$ times. Equivalently the residual vanishing-order bound is $\operatorname{ord}_\infty\le [\mathrm{SL}_2(\mathbf Z):\Gamma_0(L)]/6$. See J. Sturm, *On the congruence of modular forms*, [original theorem](https://doi.org/10.1007/BFb0072985), and [W. Stein, Theorem 9.18 and its complete norm proof](https://wstein.org/books/modform/modform/newforms.html#sturm-s-theorem). The latter proof explicitly normalizes the bounded denominators at each cusp and does not assume the residue characteristic is prime to the level.

By [R2118, §3](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md), the maximality of $h$ gives an element outside $G_K$ with trace of $E_0$ of exact $p$-valuation $h$. In brief the first off-diagonal class is equivariantly onto the two-dimensional complement on the projective kernel, and the matrix trace paired with an outer element detects a nonzero entry. Chebotarev in the finite characteristic-$p^{h+1}$ representation gives a good rational prime outside $pL$ with that class, where the two finite $q$-expansions consequently differ. The contradiction proves the claim. In the second alternative $r+1$ is even and $P$ is odd, giving $r+1\ge2P$; in the first the Hasse bound gives $r\ge P^2/4>2P-1$.

For an integral invariant and a single residual prime, direct trace comparison at the genuine conductor was already used by Zywina, [*On the surjectivity of mod ell representations attached to elliptic curves*, Theorem 1.10](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf), with a sharper constant in its stated setting. The [short Sturm bounds](./R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md) compare other original fields or use an independent auxiliary residual prime. The calculation here evaluates the two finite points at the very same first escaping layer $p^{h+1}$. It retains the distinction between a small nonzero good trace and an omitted, deeper pole and does not charge any other deep pole to the level. The conductor and shallow-pole contribution may grow with the original curve.

## 4. The full product in the complex-conjugation fibre

Write $\mathcal P$ for *all* attained primes $s>37$ of the non-CM curve and

$$
 \mathcal N=\prod_{s\in\mathcal P}s^{h_s},\qquad
 N_{\rm pg}=\prod_{\ell:\,v_\ell J\ge0}\ell^{f_\ell(E_0)} .

$$
Here $E_0$ is a single rational quadratic twist multiplicative at the genuine poles and good at the selected $p$ if a good quadratic twist exists there. The other factors of $N_{\rm pg}$ use its actual conductor after this choice. The finite set $\mathcal P$ exists by the open image theorem. For this section the selected $p\in\mathcal P$ need **not** have a good quadratic twist. Put

$$
 T_p=\{q\text{ a pole}:v_p(-v_qJ)=h_p\},\quad
 L_p=N_{\rm pg}\prod_{q\in T_p}q^2,\qquad B_p=B(L_p).

$$
In the quadratic-good case $L_p=L$ from the first three sections. Otherwise the conductor at $p$ in $N_{\rm pg}$ is exactly $p^2$.

The total product satisfies

$$
                              \mathcal N < B_p .                                      \tag{1}

$$
If every pole $q\notin T_p$ with $q\le B_p$ is split in every attained $K_s$, then

$$
                        \mathcal N \le 2^{\omega(\mathcal N)}\sqrt{B_p}.               \tag{2}

$$
For a single $K$, writing $\mathcal N_K=\prod_{K_s=K}s^{h_s}$, one also has

$$
 2\mathcal N_{K_p}-1\le B_p,\qquad
 \mathcal N_{K_p}^2\le4 B_p
 \quad\text{if all inert }q\notin T_p,\ q\le B_p,\text{ satisfy }
                               v_p(q+1)\ge h_p+1.                                    \tag{3}

$$
These estimates may be minimized over the selected primes and eligible twists. In particular (1) gives a single conductor bound for the entire product, even for one field and arbitrary denominator support, as soon as one selected $p$ has $T_p=\varnothing$. No assumption on an auxiliary coefficient prime on the other side of that test is necessary.

Let $H=\prod_{s\in\mathcal P}K_s$ denote the compositum and $A=\operatorname{Gal}(H/\mathbf Q)$. Every $K_s$ is imaginary; write $c\in A$ for simultaneous complex conjugation. For every character $\eta$ of $A$, use the actual curve $E_0^\eta$. At a pole every $\chi_s$, hence $\eta$, is unramified. At every other $\ell$ the characteristic-zero finite inertia character is invariant under twisting by $\eta$. Indeed for $\ell\ne s$ the residue self-twist on $E_0[s]$ implies that any inertia element with $\chi_s=-1$ has trace zero modulo $s$ on the corresponding $s$-adic lattice. Its characteristic-zero trace is an integer of absolute value at most two (finite geometric inertia, determinant one), so is exactly zero. Equivalently use the character of the potential-good geometric finite inertia group, common to all auxiliary primes. At $\ell=s$ this particular $\chi_s$ is unramified by the local nonsplit-normalizer theorem. Thus each generator $\chi_s$ fixes the entire finite inertia character at every potentially good place. The product does too; the character determines the inertia representation and its conductor, with its restriction to the higher ramification groups. At the selected $p$, in the good case this says all these characters are unramified and all twists are good; in the remaining case it preserves the finite inertial type of the potentially Barsotti–Tate representation. All these actual twists can therefore use the same $L_p$. This argument does not assume they belong to the same residual modular component.

When $p^2\mid N_{\rm pg}$, use the corresponding integral finite points furnished by [R2118, §9](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md), whose proof verifies the Conrad–Diamond–Taylor and Savitt tame-type hypotheses. The characteristic-zero factors have local conductor two and trivial character at $p$, hence $a_{p^j}=0$ for $j\ge1$. Elsewhere deplete at $T_p$ as in §2. Here the full Hecke order is generated by good traces directly because **all** bad $U$ operators, including $U_p$, are zero. Its dual consists of the saturated integral Fourier lattice as in §1 by the characteristic-zero Hecke pairing. No Katz injectivity at $p$-divisible level is required. Sturm's characteristic-zero integral congruence theorem at the level $L_p$ applies even if $p\mid L_p$, and coefficientwise division within the saturated lattice gives its prime-power version as before. Thus in both local cases there is a finite normalized Fourier system $f_\eta$ at $L_p$ modulo $p^{h_p+1}$ with the genuine twist traces at all $r\nmid pL_p$. At every $r\mid L_p$ its $U_r$ is zero. In the good case $a_p(f_\eta)=0$ by §2 applied to that twist and its full finite point.

Project their sum by $c$:

$$
                  f_c=|A|^{-1}\sum_{\eta\in\widehat A}\eta(c)f_\eta .

$$
Its prime-to-$pL_p$ coefficients pick out exactly the $n$ with Artin sign $c$ in $A$, and there equal $a_n(f_1)$, where $f_1$ here denotes the trivial-character term. More explicitly use the integral unramified Euler coefficients $b_{r^j}$ of $E_0$ for a good prime: $b_1=1,\ b_r=a_r(E_0),\ b_{r^{j+1}}=a_r(E_0)b_{r^j}-r b_{r^{j-1}}$. At an omitted pole use $b_{r^j}=\epsilon_r^j(1+r+\cdots+r^j)$, with the actual unramified multiplicative splitting sign. Extend multiplicatively. At indices prime to $pL_p$ the DFG trace formula and the common determinant recurrence give $a_n(f_\eta)=\eta(n)b_n$ modulo $p^{h_p+1}$, including all powers of omitted poles. In the good-$p$ case it holds also at $p$-multiple indices prime to $L_p$: the odd $p$-power coefficients vanish and the even ones equal $(-p)^i$ at exponent $2i$. In the other case all $p$-multiple coefficients vanish. The denominator $|A|$ is a power of two and $p$ is odd.

This form is nonzero at that precision. Let $F$ be the selected residual projective field. The first off-diagonal homomorphism $G_F\to W$ from [R2118, §3](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md) remains onto on $G_{FH}$, since $[FH:F]$ is a power of two and the image is an elementary $p$-group. Start with actual complex conjugation $\gamma$; its residual matrix is exterior to the selected Cartan and $\gamma|_H=c$. Exactly the matrix-trace computation of that section allows multiplication by $u\in G_{FH}$ to give an outer trace of precise valuation $h_p$ while leaving the restriction to $H$ unchanged. More explicitly, the differing traces of $u\gamma$ and $\gamma$, after accounting for the residual scalar of $u$, detect a nonzero trace pairing with the off-diagonal class; $\operatorname{tr}(\gamma)=0$ exactly. Chebotarev in the compositum of the finite linear field with $H$ now gives a good prime in the required fibre with nonzero projected coefficient. Thus Sturm at $L_p$ gives some $n\le B_p$ whose projected coefficient is nonzero modulo $p^{h_p+1}$. It is prime to $L_p$ and satisfies $\chi_s(n)=-1$ for every $s$. Discarding an even power of a good selected $p$ from $n$ does not change these signs. If an attained prime $s$ divides $n$ to odd order and is good for $E_0$, then $a_s(E_0)=0$ by supersingularity, and its good odd-prime-power coefficient is zero. Such a prime cannot occur to odd order in this nonzero coefficient.

Assign to every $s\in\mathcal P$ a prime factor $r$ of $n$, of odd exponent, with $\chi_s(r)=-1$; such a factor exists by the sign. Write $M_r$ for the product of the $s^{h_s}$ assigned there and omit unused factors. At a good $r$ the integer $a_r(E_0)$ must be nonzero: otherwise every odd-exponent coefficient at $r$ is zero by the Hecke recurrence. No $s=r$ is assigned to such an $r$, by the preceding paragraph. Therefore $M_r\mid a_r(E_0)$, and $M_r\le2\sqrt r<r$; the last strict inequality follows since $M_r\ge41$. At an omitted pole $M_r\mid r+1$ from the actual Tate lines at the assigned primes. All these powers are odd, so $M_r\le(r+1)/2<r$. The selected-prime good finite trace and the original Tate traces thus use the same integer factorization at the assigned places. Multiplying proves (1). Under the hypothesis of (2) every assigned prime is good, so their product bounds give (2), as at most $\omega(\mathcal N)$ distinct factors are used. For (3) project just to the nontrivial sign in $K_p$. The argument of §3 gives a single prime $r$ with the precise selected-$p$ trace valuation. All same-field powers divide its nonzero trace or the even integer $r+1$, respectively, proving (3). The result in the nonquadratic case uses $p^2$ in the level, with $U_p=0$ as above.

The sign projection and the assignment at Fourier indices also occur in [the earlier short Sturm bounds](./R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md). Here its nonzero coefficient is supplied by surjectivity of the **selected first exit over the joint sign field**, even when every potentially useful auxiliary residual representation already has a Cartan self-twist. The bound uses only the shallow poles at that one chosen actual prime, allows the single-field case and charges the genuine own-prime conductor when necessary.

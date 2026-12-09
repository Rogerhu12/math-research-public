# Rotation frequencies that survive removal of one character row at a genuine pole

Let $E/\mathbf Q$ be non-CM and $p>37$ an actual nonsplit-normalizer prime. Suppose $j(E)$ has a finite pole. Write $n=p+1$, $D=\mathbf Q(\mathbf P E[p])$, $C=\operatorname{Gal}(D/K)=\langle\sigma\rangle=C_n$ for its actual rotation group, and $M=\mathbf Q(\sqrt{-3})$. We use the marked neighbors $Y_U$ on

$$
            B:y^2=x^3-1728\Delta^\epsilon,\qquad \epsilon\equiv p\bmod6,\quad
                         \epsilon\in\{-1,1\}.

$$
All the $Y_U$ are defined over $D$. The following assertions concern their original rotation, and give no restriction on $K$, the sixth class of $\Delta$, pole depth, $h(j(E))$, or the number of prime factors of $n$.

Identify $\widehat C$ additively with $\mathbf Z/n$ by a choice of generator and roots of unity. In the $\mathcal O_M$-span of the true marked orbit over $DM$, write $S_\iota\subset\widehat C$ for the characters present after choosing **one** coefficient embedding $\iota:M\hookrightarrow\mathbf C$. Here the rotation acts trivially on the added CM coefficients. The natural identification $\operatorname{Gal}(DM/KM)=C$ holds also when $K\ne M$: the two other quadratic subfields of $D$ are the cyclotomic quadratic field of conductor $p$ and its product with $K$, both ramified at $p$, whereas $M$ is unramified there. Statements are valid for either choice of $\iota$, keeping it fixed throughout each assertion. For $m\mid n$ let

$$
              S^{(m,k)}=\{b\in S_\iota:b\not\equiv k\bmod m\}.

$$
For $A\subset\widehat C$, $jA-jA$ denotes sums of $j$ elements minus sums of $j$ others, allowing repetition.

**Theorem.**

1. If $m\ge4$ divides $n$, then $2S^{(m,k)}-2S^{(m,k)}$ contains every character of $C$ outside at most three complete residue classes modulo $m$. In particular

$$
         |S^{(m,k)}|\ge\big(n(1-3/m)\big)^{1/4}.
 \tag{1}

$$
If $\varphi(m)>3$, the covered set includes a character of exact order $n$. Thus up to four surviving characters have orders with least common multiple $n$.
2. If $3\mid n$, for each $k\bmod3$ one has

$$
          3\,\widehat C\ \subset\ 3S^{(3,k)}-3S^{(3,k)},\qquad
          |S^{(3,k)}|\ge(n/3)^{1/6}.                                \tag{2}

$$
In particular each pair of the three cubic orientations carries polynomially many characters even in a single CM type.
3. For each odd prime $\ell\mid n$ let $L=\ell^{v_\ell(n)}$. Put $h=4$ for $\ell\ge5$, and $h=6$ for $\ell=3$. There are $h$ actual supported characters in the fixed CM type, **each having full $\ell$-part $L$**, whose orders have least common multiple $n$. In particular at least one has order $v$ satisfying

$$
            v\ge L(n/L)^{1/h},\qquad n/v\le (n/L)^{1-1/h}.          \tag{3}

$$
For example when $\ell\ge5$ and $L>n^{1/3}$, (3) forces a character of order strictly greater than $\sqrt n$ specifically in the full-$\ell$ part. For $L\ge n^{1/3+\delta}$ the lower bound is $n^{1/2+3\delta/4}$. If $\ell=3$, the analogous threshold is $L>n^{2/5}$.

The [one-pole two-sum theorem](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md) gives a bound on the *whole* orbit from $S-S=\widehat C$. It allows all but very few characters to concentrate in one congruence class, and an lcm covering by a pair may use a character whose $\ell$-part is small or trivial. In (1)–(3) all the terms of the representation lie outside the specified class. No assumption that $S_\iota$ is invariant under negation is made.

## 1. One fixed coefficient embedding at a true pole

Fix a true pole $q\mid\operatorname{den}(j(E))$. The original Tate calculation gives $q\equiv\pm1\bmod p$ and $q\ge2p-1>n$. We recall the leading function from the [actual marking at the degree-$p$ neighbors](../notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md). The rotations act regularly on the $n$ true lines. Use the multiplicative line for the identity $1\in C$. At the other lines choose a Tate affine coordinate $x\in\mathbf F_p$. Goodize the common Mordell curve using one sixth root. Divide its formal logarithms by the common leading parameter of valuation $-v_q(j(E))/(6p)>0$ and reduce. Up to one common nonzero scalar the resulting function on $C$ is

$$
       f(1)=0,\qquad f(t)=\zeta_p^{a x(t)+b}\quad(t\ne1),
                   \qquad a\in\mathbf F_p^\times .
 \tag{4}

$$
Here $\zeta_p$ has exact order $p$ in $\overline{\mathbf F}_q$. Distinct nonzero entries of $f$ have ratios which are nonidentity $p$-th roots. The involution in the projective normalizer fixing the identity line sends $t$ to $t^{-1}$. It is a nonidentity affine involution fixing the omitted point at infinity, hence acts on $x$ by $x\mapsto c_0-x$. Consequently there is a single $c\ne0$ such that

$$
                       f(t)f(t^{-1})=c\quad(t\ne1).                  \tag{5}

$$
This proof uses the formula only on the $p$ nonmissing entries.

In a chosen algebraic closure at $q$, identify the prime-to-$q$ roots of order dividing $n$ with their reductions, and embed the coefficient field $M(\mu_n)$ compatibly with the fixed CM type. If a Fourier frequency is absent from the characteristic-zero CM orbit, the corresponding idempotent acts by zero on the marked orbit tensored with this field. To pass to the local logarithm, multiply the idempotent by $n$, and extend the logarithm of the actual group of formal points $\mathcal O_M$-linearly using the embedding given by its tangent action. All the marked points at the chosen place are formal and torsion is killed. Thus the corresponding weighted sum of logarithms is zero. Reduction after division by the common leading parameter gives the same vanishing on $f$. One can use $\sum_{u\in C}\xi(u)^{-1}u$ for the projector, so the coefficient is exactly that of $\xi$ in the Fourier expansion $f(t)=\sum_\xi a_\xi\xi(t)$. If the initial choice of character coordinate uses its inverse, reindex every row and every projector together. The conjugate embedding is obtained by conjugating coherently the place and roots. In particular

$$
          S_q:=\{\xi:a_\xi\ne0\}\ \subset S_\iota .
 \tag{6}

$$
Passing to $t^{-1}$ below reverses the support of this *same function*.

## 2. Four different translates and a cross ratio

Put $s=\sigma^{n/m}$ and choose $u$ primitive of order $m$ so that the character $b$ takes value $u^b$ on $s$. For $i=0,1,2,3$ define

$$
 U_i(t)=u^{-ki} f(s^it),\qquad
 V_i(t)=u^{ki} f((s^it)^{-1})/c .                                   \tag{7}

$$
Every difference $U_i-U_j$ has Fourier support contained in $S^{(m,k)}$: its multiplier on the character $\xi$ is
$(\xi(s)u^{-k})^i-(\xi(s)u^{-k})^j$. Likewise $V_i-V_j$ has support contained in $-S^{(m,k)}$. If $s^it\ne1$, $U_i V_i=1$. Whenever the two entries $U_i,U_j$ are nonzero they are distinct: equality would make a nonidentity $p$-th root an $m$-th root, and $(p,m)=1$.

Write $U_{ij}=U_i-U_j$ and $V_{ij}=V_i-V_j$. Consider

$$
     P(t)=U_{01}U_{23}V_{02}V_{13}-V_{01}V_{23}U_{02}U_{13}.         \tag{8}

$$
Where all four entries are nonzero, the two cross ratios agree under $x\mapsto1/x$, hence $P=0$. At each $t=s^{-i}$ the $i$-th pair is $(0,0)$ and the other three consist of distinct nonzero reciprocal pairs. Both quadruples have distinct entries. Thus $P\ne0$: equality of their cross ratios would give a projective transformation over $\overline{\mathbf F}_q$ sending all four $U_j$ to $V_j$. The other three pairs uniquely specify the inversion, and inversion sends $0$ to infinity. This also treats $m=4$, when the four exceptional arguments form a whole coset. There are exactly four arguments in the support of $P$.

Its Fourier coefficient at $\xi$, multiplied by $n$, is $\sum_{i=0}^3 P(s^{-i})\xi(s)^i$, a nonzero polynomial of degree three evaluated at $\xi(s)$. Thus it can vanish on at most three of the $m$ possible values. On the other hand its Fourier support by (7)–(8) is contained in $2S^{(m,k)}-2S^{(m,k)}$. This proves (1) by counting at most $|S^{(m,k)}|^4$ ordered choices. If $\varphi(m)>3$ choose a primitive $m$-th root not among the three possible zeros. It is the value at $s$ of a character of exact order $n$, by the surjection $(\mathbf Z/n)^\times\to(\mathbf Z/m)^\times$. This proves the lcm assertion in part 1.

## 3. Three different translates

For $m=3$ retain (7) with $i=0,1,2$ and put $d_i=U_i-U_0,\ e_i=V_i-V_0$ for $i=1,2$. Use the polynomial

$$
      P_3=d_1d_2e_1e_2(e_2-e_1)(d_1-d_2)-(e_1d_2-e_2d_1)^2.         \tag{9}

$$
When none of the entries vanishes set $x=U_0,y=V_0$. Then $xy=1$ and $xe_i+yd_i=-d_ie_i$. With $\delta=e_1d_2-e_2d_1$, multiplication and subtraction of the two equations give $x\delta=d_1d_2(e_2-e_1)$ and $y\delta=e_1e_2(d_1-d_2)$. These equalities also hold when $\delta=0$ and prove $P_3=0$ there.

At $t=1$ the zeroth pair is zero. With $R=U_1/U_2$ direct substitution in (9) gives

$$
          P_3(1)=-\frac{(R-1)^2(R^2+R+1)}{R^2}\ne0 .

$$
Indeed $R$ is the product of a third root and a nonidentity $p$-th root. The same nonzero value occurs at $1,s,s^2$. The first term of (9) is, up to a fixed sign, the product of the two alternating three-point Vandermonde determinants. The second is the square of the alternating area determinant of the three planar points $(U_i,V_i)$. Therefore (9) is invariant under simultaneous permutations, and under rescaling all $U_i$ by a common scalar and all $V_i$ by its inverse. Replacing $t$ by $st$ in (7) makes just such a cyclic permutation and two opposite scalings. Thus $P_3$ is a nonzero constant times the indicator of $\langle s\rangle$. Its Fourier support is precisely $3\widehat C$, since $q\ne3$. The support of the first term in (9) is contained in $3S^{(3,k)}-3S^{(3,k)}$, that of the second in $2S^{(3,k)}-2S^{(3,k)}$. The set $S^{(3,k)}$ is nonempty by (9); padding with one equal positive and negative summand includes the second difference set in the first. This proves (2).

## 4. Orders, central values and ordinary class components

Take $m=\ell$ and $k=0$. Every input character in the difference sets of §§2–3 has full $\ell$-part $L$, since its restriction to the order-$\ell$ subgroup is nontrivial. For $\ell\ge5$ apply part 1 to a target of order $n$. For $\ell=3$ apply (2) to a generator of $3\widehat C$, of order $n/3$. In this case the lcm of the six input orders is a multiple of $n/3$ and contains the entire $3$-part $L$, so it is $n$ as well. In either case write the input orders as $Lx_i$, where $(x_i,\ell)=1$. Their lcm being $n$ implies $\prod_{i=1}^h x_i\ge n/L$. Taking the largest $x_i$ proves (3). The fact that **all** $h$ inputs carry $L$, and not just one of them, is needed for the power of $L$ in that formula.

For the actual Eisenstein rotation $K=M$, let $\phi=\phi_B$ be the CM Hecke character of $B$ in the fixed embedding. There is an immediate finite analytic obstruction for every rational $\Delta$ and every nonintegral $J$ in this rotation case. For each odd $\ell\mid n$ the following set must contain a central zero:

$$
 \big\{L(1,\phi\chi):
       \chi\in\widehat{\operatorname{Gal}(D/M)},\
       v_\ell(\mathrm{ord}\chi)=v_\ell(n),\
       \mathrm{ord}\chi\ge L(n/L)^{1/h}\big\}.                       \tag{10}

$$
The character here is transferred from the **actual dihedral field**. A consistent inverse Fourier convention changes every $\chi$ to $\chi^{-1}$ and preserves the stated order and full-part condition. Indeed the genuine nonzero marked component given by (3) precludes rank zero. The rank-zero theorem for the weight-two CM modular factor of $\operatorname{Ind}_M^{\mathbf Q}(\phi\chi)$ implies $L(1,\phi\chi)=0$, as detailed in [the faithful cubic orientations, §1](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md). The induction has trivial character by generalized-dihedral transfer and CM central character, and is its own quadratic twist by $\chi_M$; this rank-zero implication applies to the specified CM coefficient orbit. It has no dependence on the number of prime divisors of $n$. A sign $-1$ makes the corresponding vanishing automatic. A positive-sign analytic theorem may be inserted for the orbits and range where it is actually proved; (10) does not predict their signs or give a horizontal mean over an arbitrary power-sized cofactor.

One may use (1) or (2) as stronger set tests than just comparing the largest order. For example, take any set of ruled-out characters in *one fixed CM type* certified by rank-zero or nonvanishing computations. Delete these and the single specified $m$-row from $\widehat C$. For $m\ge4$ the input is impossible if the complement of the two-positive/two-negative sumset of what remains **meets** four distinct classes modulo $m$: every frequency in all but at most three entire classes must be covered. For $m=3$ it suffices that some multiple of $3$ be absent from the three-positive/three-negative sumset. This test permits a nonzero primitive projection to remain unproved, and certifies an exclusion only after the indicated missing characters have actually been established.

There is also an arithmetic consequence at deep denominator primes for every $K$. We state it to specify how the frequency filter survives the change of coefficient prime in the ordinary class-group test. In the notation of [the deep-pole class theorem, §§1–4](R2119-rotation-character-quotients-of-ordinary-class-groups-at-deep-original-poles.md), take $F=DM,\ F_0=KM,\ X_q=F(B[q^{k_q}])$, and $Q=\prod q^{k_q}$ over any selected nonempty collection of deep poles. For a fixed odd $\ell\mid n$, at each such $q$ retain only the prime-to-$q$ Hall isotypic summands of $\mathrm{Cl}(X_q)[q^\infty]$ with character $\alpha\chi^{-1}$, where $\alpha$ is a torsion character of $B[q]$, $\chi$ is inflated from $C$, $\mathrm{ord}\chi>18$, and $\ell^{v_\ell(n)}\mid\mathrm{ord}\chi$. Take their sum over coefficient conjugates and denote its $q$-rank by $r_{q,\ell}$. As in the cited proof its two ordinary norms to $F$ and $F_0(B[q^{k_q}])$ vanish. Different $\ell$ may give overlapping summands.

Let $R_\ell$ be the rational rotation rank of $(1-\sigma^{n/\ell})Y_U$. It is at least $(n/3)^{1/6}$ for $\ell=3$ and $(n(1-3/\ell))^{1/4}$ for $\ell\ge5$, by (1)–(2) and (6). Moreover it is at least $\varphi(v)$ for an order $v$ satisfying (3): the actual $\mathbf Q[C]$-span contains the full rational orbit of any character of its complexification; a nonzero component in its $\mathcal O_M$-span in a specified CM type cannot be present if absent from that rational span. In particular $R_\ell\gg L(n/L)^{1/h}/(1+\log\log(3n))$, using the elementary totient bound. For every $m'\le R_\ell-\sum_{d\le18}\varphi(d)$ and box size $a\ge2$ satisfying

$$
 m'(a-1)\sqrt{1+h(J)+\log p}< c_1' Q

$$
with absolute $c_1'>0$, the weighted bound is

$$
             m'\log a\le 2\sum_q r_{q,\ell}\log(q^{k_q}).             \tag{11}

$$
Indeed in the deep-pole proof use the points

$$
        \left(\prod_{d\le18}\Phi_d(\sigma)\right)
                  (1-\sigma^{n/\ell})Y_i .

$$
Their rank is at least $R_\ell-\sum_{d\le18}\varphi(d)$. The extra difference multiplies the canonical norm upper bound by at most two independently of $n,\ell$, preserves formal depth at every pole, and annihilates precisely the rotation characters with nonfull $\ell$-part. As $q>p+1$, the same integral group-ring action on the Kummer maps over the full $q^{k_q}$ level excludes all those components. The stated double-relative summands therefore contain the detecting class-group arguments. The absolute canonical height lower bound and the box injection give (11).

For instance, if every pole has $v_q(\operatorname{den}J)\ge7p$, $h(J)\ll1+\log\operatorname{den}J$ with fixed implied constant, and $Q\ge p^2$, then for each odd $\ell\mid p+1$,

$$
 \max_q r_{q,\ell}\gg
 \min\left\{\sqrt p,\frac{L(n/L)^{1/h}}{1+\log\log(3n)}\right\}       \tag{12}

$$
for sufficiently large $p$. Choose $m'$ to be a small fixed fraction of the right side and $a=\lfloor Q^{1/4}\rfloor$ in (11), using $\log\operatorname{den}J\le12p\log Q$ and $Q\ge p^2$. The pole realizing the maximum may depend on $\ell$. In contrast with the unrestricted class-rank lower bound, (11)–(12) require an actual rotation character with the designated full primary part in every counted class component. The frequency-covering assertions themselves hold at shallow poles as well. They do not treat integral $J$ without a further source of the one-omission relation (5).

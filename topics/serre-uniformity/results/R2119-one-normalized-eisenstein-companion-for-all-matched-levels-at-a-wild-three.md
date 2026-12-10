# A single normalized Eisenstein companion for every matched level at a wild three, and a one-sided exclusion on the original curve

Let $E/\mathbb Q$ be non-CM, and take the actual Eisenstein comparison setting of the [oriented denominator theorem](R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison.md). Thus $k=\mathbb Q(\sqrt{-3})$, the original two-division image is $S_3$ with sign field $k$, and

$$
 J=1728(1-y^2)=1728-3(M/N)^2,\quad y=M/(24N),\quad
 (M,N)=1,\quad N>0,\quad W=(1+y)/(1-y).

$$
Fix either sign of $M$ throughout, and one rational short equation for the original $E$, with nonzero constant coefficient $B$. For $c\in\mathbb Q^\times$ write $A_c:v^2=u^3+c$. Consider any finite collection of nonempty, pairwise coprime products $P_i$ of attained prime powers, each coefficient $p>37$ having original rotation field $k$. At each $i$ assume the two actual rational Galois-module isomorphisms

$$
                E[2]\simeq A_{c_i}[2],\qquad E[P_i]\simeq A_{c_i}[P_i].

$$
The companions can be different, and can initially be chosen independently even at individual prime powers. A simultaneous quadratic twist used to find a comparison can be undone on both curves before making these choices. The assertions below concern this actual comparison branch.

**Theorem.** Normalize each companion by the choice between $A_{c_i}$ and its rationally three-isogenous companion $A_{-27c_i}$ for which $v_3(-s_i B/(y c_i))$ is even. Here $s_i\in\{1,-1\}$ is the unique sign with $[c_i]_3=[W]^{s_i}_3$, with brackets denoting rational multiplicative classes. Then the following hold.

1. If $W\notin\mathbb Q_3^{\times3}$, **all** normalized companions are isomorphic over $\mathbb Q$. There is one strictly symplectic rational module isomorphism $E[2\prod_iP_i]\simeq A_c[2\prod_iP_i]$. There is no size condition on the active contact product or the denominator.
2. For arbitrary $W$ the normalized list contains at most two rational isomorphism classes. If there are two, their coefficients are $c$ and $1/c$ modulo sixth powers. For any split $q\ge5$ with $W\notin\mathbb Q_q^{\times3}$, let $P_+$ and $P_-$ be the products of the given levels belonging to the two different realized classes. Then

$$
                         \min(P_+,P_-)<2\sqrt q.                     \tag{1}

$$
Thus a single such $q$ with $2\sqrt q\le\min_i P_i$ also gives the conclusion of part 1. At $q=7$ noncubeness suffices for the entire collection of levels $p>37$.
3. In particular fix $M\equiv N\equiv1\bmod7$. Suppose a prime $\ell\equiv1\bmod3$ satisfies

$$
               v_\ell(M+24N)>0,\quad 3\nmid v_\ell(M+24N),\quad
               \left(\frac N\ell\right)=-1 .                         \tag{2}

$$
Then the original $J$ admits no such marked comparison at any $p>37$. There is no condition on the other endpoint $M-24N$, on the size of $\ell$, or on the local cube class at three. This conclusion also holds for every rational quadratic twist of the original curve.

The earlier [distance theorem](R2119-distinct-actual-eisenstein-cubic-twists-and-a-compulsory-nonprincipal-prime.md), §1, compares two different cubic characters at a split Frobenius by $4\sqrt q$, and §2 gives $2\sqrt q$ for the whole reversed group at a split active contact. The factor two at a split Frobenius in (1) uses the common two-mark, including at an unramified cubic witness. The new all-level collapse in part 1 can hold for arbitrarily large difference-support input in the preceding test. The one-sided test (2) pays the selection of the actual orientation before testing the contact; the preceding oriented denominator exclusion required a failing contact on each endpoint.

## The two global labels

The oriented denominator theorem gives $(N,6\prod_iP_i)=1$ and, after the stated normalization, for each individual pair

$$
  [-s_i B/(y c_i)]_2=[\delta_i N]_2,\qquad \delta_i\in\{1,-1\}.

$$
It gives strictly symplectic markings at $2P_i$ and gives
$\delta_i=(N/3)$ whenever $W\notin\mathbb Q_3^{\times3}$.
In particular the normalizing choice is intrinsic at each individual level, and requires no initial choice of a global isomorphism at four. The two square and cube identities determine the sextic class:

$$
                 [c_i]_6=[c_{s_i,\delta_i}]_6,\qquad
          c_{s,\delta}=\left(\frac{-sB}{y\delta N}\right)^3 W^{4s}.  \tag{3}

$$
Indeed this expression has the stated square and cube classes. For an abelian group, intersection of the subgroup of squares with that of cubes is the subgroup of sixth powers, by Bézout. Nontriviality of the cubic class follows from the $S_3$ hypothesis. Changing the short equation scales $B$ by a sixth power. Changing $E$ by a quadratic twist $d$ scales the expression in (3) by $d^9$, which equals $d^3$ modulo sixth powers, as required for the same simultaneous twist.

For fixed $\delta$ the two values in (3) have product $-1$ modulo sixth powers. For fixed $s$, changing $\delta$ multiplies the coefficient by $-1$. Changing both labels replaces $c$ by $1/c$ modulo sixth powers. These possibilities are statements over $\mathbb Q$; rational isomorphism of short $j=0$ models is exactly equality of their sextic classes.

## A universal test at seven

Seven is never a true pole of a matched original level: it splits in $k$, and the actual pole criterion would give $7\equiv1\bmod p$ for every coefficient of that level. All curves being compared are consequently potentially good there. Fix one arithmetic Frobenius lift $g$ at seven for all of them. For a potentially good elliptic curve at a prime $q$, the trace of any such fixed lift on every prime-to-$q$ Tate module is a common integer of absolute value at most $2\sqrt q$. For clarity, in the local absolute Galois group modulo the common kernel of finite inertia the closed subgroup generated by this lift maps isomorphically to the unramified $\widehat{\mathbb Z}$: the lift defines a continuous section from the procyclic group. The subgroup has finite index and trivial intersection with the remaining finite inertia. Its inverse image gives a finite totally ramified good field by Néron–Ogg–Shafarevich. Frobenius on its degree-one good fibre realizes the chosen lift. This also covers a companion which is a ramified sextic twist.

At $q=7$, write $\pi,\bar\pi\in\mathcal O_k$ for the Frobenius eigenvalues of the good ordinary $A_1$, with compatible CM orientation. They generate different prime ideals over seven. All of $\mu_6$ is rational over $\mathbb Q_7$. On $A_c$ the two eigenvalues of $g$ are $u\pi,u^{-1}\bar\pi$ for one $u\in\mu_6$, obtained by the sixth-root trivialization of the twist. On changing $c$ multiplicatively, the phase changes by the corresponding multiplicative Kummer character (using its inverse throughout gives the same formulas). The phase for $-1$ is $-1$, since a sixth root of $-1$ is a square root of $-1$, and the nontrivial unramified quadratic character at seven acts on it by sign. Therefore the traces of $g$ on $A_c$ and $A_{-1/c}$ differ by

$$
             (\pi+\bar\pi)(u+u^{-1})\ne0.                            \tag{4}

$$
Here $u+u^{-1}\in\{-2,-1,1,2\}$, and $\pi+\bar\pi\ne0$ since the two conjugate prime ideals differ. The traces for $A_c$ and $A_{-c}$ are also different. They are negatives of one another, and $u\pi+u^{-1}\bar\pi\ne0$ by the same prime-ideal argument.

At every level the common trace on $E$ is congruent to the trace on its own companion modulo $P_i$. Since $4\sqrt7<37$, these are equalities of integers. Thus the two changes of just one label in (3) are impossible for any two realized classes. Only the simultaneous change of both labels is possible. This proves the assertion of at most two, as well as uniqueness for the entire collection when the wild-three sign fixes every $\delta_i$. Given one rational class, identify all companions by rational isomorphisms, which preserve the Weil pairing. The strictly symplectic odd-primary markings and the unique two-marking then combine by the primary decomposition. The Weil pairing on a coprime product is determined by its primary restrictions with the usual unit powers, so the assembled marking is strictly symplectic.

## A split cubic witness

For the remaining possibility $A_c,A_{1/c}$, let $q\equiv1\bmod3$ with $W\notin\mathbb Q_q^{\times3}$. No coefficient prime is $q$: the original Eisenstein coefficients are inert in $k$. Nor can $q$ be a pole. Indeed for $q\mid N$, $W=(24N+M)/(24N-M)\equiv-1\bmod q$, a cube in $\mathbb Q_q$ by Hensel since $q\ge5$. At this split $q$, $A_1$ has good ordinary reduction and the original $E$ is potentially good.

There is an arithmetic Frobenius lift $g$ whose phase $u$ for $A_c$ satisfies $u^2\ne1$. The cubic character of $c$ is nontrivial since its class is that of $W$ or its inverse. If the cubic extension of $\mathbb Q_q$ is unramified, every Frobenius lift has nontrivial cubic phase. If ramified, multiplying a chosen lift by inertia allows every cubic phase. Formula (3) makes this choice simultaneously for both curves. With $\pi,\bar\pi$ the two distinct-prime Frobenius values of $A_1$ at $q$, their two traces differ by

$$
                       (\pi-\bar\pi)(u-u^{-1})\ne0.

$$
The trace of the same $g$ on $E$ is the common integral Hasse-bounded trace described above. For each group of equal rational companions the odd-level congruences combine modulo its entire product $P_\pm$. The global two-mark supplies in addition equality modulo two. A nonzero trace difference is therefore at least $2P_\pm$ and at most $4\sqrt q$. At least one difference is nonzero. As $q$ is a prime, $2\sqrt q$ is irrational, yielding (1). At split $q\equiv7\bmod12$ one can instead use the [single-companion odd-trace test](R2119-an-odd-trace-test-for-the-signed-denominator-at-every-split-prime.md): under the same size threshold it forces the same $\delta$ for the two groups, already sufficient by (4).

## Selecting the actual endpoint before testing one contact

Work with the rational model $E_*:v^2=u^3-3k_0u-2k_0$, $k_0=J/(J-1728)$. All rational curves with this $J$ differ by quadratic twist; it suffices to rule out the marked pairs for this model, since twisting back a pair gives a pair. Under $M\equiv N\equiv1\bmod7$,

$$
              y=5,\quad W=2,\quad J=3,\quad k_0=6,\quad B=2
                                   \pmod7.

$$
The nonzero cubes modulo seven are $\pm1$, so $W$ is not a local cube. The odd-trace test just cited forces $(\delta N/7)=1$ at every $p>37$, hence $\delta=1$, independently of any triadic condition. Equation (3) gives $c_{+,1}=2$ and $c_{-,1}=3\bmod7$; each is a unit, so these displayed representatives have good reduction there. The trace of $E_*\bmod7:v^2=u^3+3u+2$ is $-1$: at $u=0,\ldots,6$ the quadratic signs are $+,-,+,-,+,+,-$. The traces of $A_2,A_3$ are respectively $-1,-5$, since the values of $u^3$ have multiplicities $1,3,3$ at $0,1,-1$. Thus every actual marked level must have $s=+1$. Its direct side is $v_\ell W>0$, namely the prime divisors of $M+24N$ away from six. For such a prime in (2) the other factor $24N-M$ is a unit, so it is a genuine direct contact. The [original direct-contact criterion](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md) gives $(\delta N/\ell)=1$ there. With the forced $\delta=1$ this contradicts (2).

The congruences allow both wild and nonwild triadic inputs, deep true poles and arbitrarily large testing contacts. For instance take any fixed intended coefficient $p>37$ inert in $k$, any depth $h\ge1$, and any $\ell\equiv1\bmod3$ outside $2,3,7,p$. Choose by Dirichlet a prime $r\equiv1\bmod21p^h$ with $(r/\ell)=-1$ and put $N=r^{p^h}$. It satisfies the full coefficient pole congruence and $v_rJ=-2p^h$ once $r\nmid M$. Choose $M\equiv1\bmod7r$, prescribe $M+24N\equiv\ell\bmod\ell^2$, and choose $M\equiv1\bmod3$ or $M\equiv0\bmod27$, by CRT. In the first case $W+1$ has valuation one at three and $W\equiv-1\bmod3$, which excludes a cube; in the second $W\equiv1\bmod9$, a cube in $\mathbb Q_3^\times$. In both cases (2) holds and no marked level survives, whatever the other contact endpoint. Finitely many CM invariants may be discarded. This nonemptiness illustrates the local test; the proof of the exclusion applies directly to each original curve meeting (2).
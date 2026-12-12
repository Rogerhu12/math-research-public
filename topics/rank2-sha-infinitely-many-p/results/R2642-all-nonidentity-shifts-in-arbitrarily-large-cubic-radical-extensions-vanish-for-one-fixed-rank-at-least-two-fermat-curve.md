# R2642 — All nonidentity shifts in arbitrarily large cubic radical extensions vanish for one fixed rank-at-least-two Fermat curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-nonidentity-shifts-in-arbitrarily-large-cubic-radical-extensions-vanish-for-one-fixed-rank-at-least-two-fermat-curve.md)。以下保留全部证明正文。

# All nonidentity shifts in arbitrarily large cubic radical extensions vanish for one fixed rank-at-least-two Fermat curve

There is a fixed Fermat curve $E=C_n:x^3+y^3=n$ of rational rank at least two, a sequence of pairwise coprime square-free integers $Q_1,Q_2,\ldots$ supported on split primes of $K=\mathbf Q(\sqrt{-3})$, and nested sets $\Sigma_t$ of rational primes of positive upper natural density, with the following property. For $p\in\Sigma_t$ write
$$
       E_{h,b}=C_{n p^{h_0}\prod_{i=1}^t Q_i^{h_i}}^{(p^b)},\qquad
       h\in\mathbf F_3^{t+1},\quad b=0,1 .
$$
Use cube-free representatives for cubic exponents and let the superscript denote a quadratic twist. For every $(h,b)\ne(0,0)$,
$$
  \operatorname{Sel}_3(E_{h,b}/\mathbf Q)=0,\qquad L(E_{h,b}/\mathbf Q,1)\ne0,
  \qquad \operatorname{Sel}_{p^\infty}(E_{h,b}/K)=0.                          \tag{1}
$$
At each finite stage remove the finitely many study primes necessary for the last equality. In
$$
       K_t=K(\sqrt[3]{Q_1},\ldots,\sqrt[3]{Q_t}),\qquad
       M_{t,p}=K_t(\sqrt[6]p)
$$
all $6\cdot3^t-1$ nonidentity characters give (1). Consequently the entire ordinary $p$-Selmer and $p$-primary Tate–Shafarevich groups of $E$ over $M_{t,p}$ are the restrictions of the original ones over $K$. The curve $E$ and all the earlier $Q_i$ stay fixed when $t$ increases. The construction also yields
$$
             E\left(\bigcup_tK_t\right)=E(K).                                    \tag{2}
$$
For each prime $l\ne3$, the maximal divisible subgroup of $\Sha(E/\bigcup_tK_t)[l^\infty]$ is the restriction of the one over $K$. This is an infinite extension result including primes $l$ outside the study-prime sets.

One can select a sequence of distinct $p_j$, $p_j\in\Sigma_j$, such that for **every** pair $j,t$ all nonidentity twists in $M_{t,p_j}$ have zero rational $3$-Selmer and analytic rank zero. For $j\ge t$, (1) holds with the full actual $p_j$-primary vanishing as displayed. In particular the exact full-group restriction comparison holds over extensions of degree $6\cdot3^j$ for $p=p_j$ on the same fixed curve. No assertion of positive density for the intersection of all $\Sigma_t$ is needed.

## The initial descent and the induction invariant

Use the curve $C_n$ from [R2638](R2638-five-native-sextic-shifts-vanish-at-the-study-prime-of-one-fixed-fermat-cubic-of-rational-rank-at-least-two.md), so $n$ is cube-free, its only inert prime is $5$, $v_{13}(n)=1$, and its $3$-adic unit class is $65$ modulo cubes. Write $\phi:C_m\to A_m$ for the rational isogeny with kernel $\mu_3$, $A_m:y^2=x^3+16m^2$. At a split prime $v\mid m$ with $v_v(m)\not\equiv0\bmod3$, the local image in $\mathbf Q_v^\times/\mathbf Q_v^{\times3}$ is the line of $m$. All rational $\phi$-Selmer candidates are supported on the rational primes dividing $m$. These assertions follow from the two factors $y\pm4m$ and their product $x^3$, including at $2,3$, as detailed in [R2626](R2626-eight-ninths-of-growing-cubic-radical-packets-vanish-at-the-actual-study-prime-of-a-fixed-rank-two-fermat-curve.md).

For a pure cubic twist with parameter $m=n p^{h_0}\prod Q_i^{h_i}$, first multiply the candidate by a power of the torsion class $m$ so its $13$-valuation is zero. Take one variable for the actual valuation exponent modulo three at *every other prime dividing $m$*, and one row for *every split prime dividing $m$*, including $13$. This is a square system: removing $13$ from the columns accounts for the single inert prime $5$ omitted from the rows. At a row $v$, the equation is given by the cubic symbol of the unit part of $d/m^{v_v(d)/v_v(m)}$, for candidate $d$. All exponents in this test are read in $\mathbf F_3$. Orient the additive cubic symbol $[x]_v$ by a choice of prime over $v$. For normalized exponents and this choice of row units let $A_h$ be the resulting square matrix.

Let $s$ be the number of split primes dividing the fixed $n$, so $A_0$ is $s$ by $s$. It is the same matrix at every stage for the zero exponent vector. The $s$ base columns correspond to primes dividing $n$ other than $13$. The $s$ base rows correspond to all the split primes dividing $n$. Choose orders for these rows and columns. For $h\ne0$ we maintain invertibility of $A_h$, a stronger induction invariant than the pure Selmer conclusion alone. At stage zero (only the study direction), R2638 proves exactly this invertibility for $h_0=1,2$ on a set $\Sigma_0$ of positive upper density. It also proves the vanishing of both rational isogeny Selmer groups for *all* the quadratically twisted choices $b=1$, including $h_0=0$. The two rational isogeny modules in that case are $\mathbf F_3(\chi_p)$ and $\mathbf F_3(\chi_{-3p})$.

We add $Q=Q_{t+1}$ with all prime factors congruent to $1\bmod9$ and with $Q$ a local cube at every prime dividing $6nQ_1\cdots Q_t$. For retained study primes it will also be a cube at $p$. Denote its exponent by $e=\pm1$ for new twists. At old primes the pure descent matrix on its old candidate variables remains $A_h$. For $b=1$, impose $(p/\ell)=-1$ at **every** new $\ell\mid Q$. Both twisted kernel modules and their duals then have nontrivial unramified quadratic character at $\ell$ because $\ell$ splits in $K$. Both local $H^1$ vanish there. At $p$ both ramified quadratic modules already have zero $H^1$. At the old bad places the aggregate local cube condition preserves the local Selmer spaces, and the other places retain their good unramified conditions. Hence both global isogeny groups for all the mixed curves after the twist remain zero. It remains to arrange invertible pure descent for every $h$ and $e$, including $h=0$.

## Realizing arbitrary new rows and columns by cubic symbols

Take distinct split primes $\ell_0,\ell_1,\ldots,\ell_k$, put $Q=\prod_{i=0}^k\ell_i$, and write $y_i=v_{\ell_i}(d)\in\mathbf F_3$. Let $m$ denote the old parameter $n p^{h_0}\prod Q_j^{h_j}$. At a new prime the equation is
$$
  \sum_{r\ {\rm old},\,r\ne13}[r]_{\ell_i}x_r
  +\sum_{j\ne i}[\ell_j]_{\ell_i}(y_j-y_i)-[m]_{\ell_i}y_i/e=0 .                \tag{3}
$$
Only active old primes occur among the $x_r$. In an old split row $v$, the entry in the new column $y_i$ is $[\ell_i]_v$. The old block is unchanged if $\sum_i[\ell_i]_v=0$. Specify every $[\ell_i]_v=0$ at primes of old $Q_j$ and at $p$, and choose the entries freely for $v\mid n$ split and $i>0$, with the balancing entries $[\ell_0]_v=-\sum_{i>0}[\ell_i]_v$. This gives the aggregate cube condition at every such $v$. At $3$ use $\ell_i\equiv1\bmod9$, and at $2,5$ cubing is bijective on units.

At $\ell_0$ require $[13]_{\ell_0}=1$ and all other old prime symbols zero, including $[p]_{\ell_0}$, together with $[\ell_j]_{\ell_0}=0$ for $j>0$. As $v_{13}(n)=1$, (3) gives $y_0=0$ for every $h,e$. After eliminating $y_0$ the remaining mutual-prime terms in the new rows give an **arbitrary** matrix $J\in M_k(\mathbf F_3)$. For $i\ne j$, $i,j>0$, set $[\ell_j]_{\ell_i}=J_{ij}$. Set
$$
          [\ell_0]_{\ell_i}=-J_{ii}-\sum_{j\ne i,\,j>0}J_{ij}.
$$
This realizes the diagonal in (3); these symbols are independent of the conditions $[\ell_j]_{\ell_0}=0$ in the reverse direction. The remaining diagonal terms in (3) are $-[m]_{\ell_i}/e$.

At the new primes with $i>0$ one may specify all $[r]_{\ell_i}$ for old normalized base columns $r$, as well as those for the old $Q_j$ prime divisors and the study prime. Set $[13]_{\ell_i}$ separately so $[n]_{\ell_i}=0$ for every $i>0$. This adjustment does not enter the old candidate columns, precisely because the $13$-valuation was normalized to zero. Thus one can control simultaneously the readings of the old variable columns, the readings of the twist parameters in the diagonal, and the old row entries of the new columns in the directions stated above.

Here and below the symbol conditions involving the *variable* $p$ are imposed as an event on study primes **after** choosing the fixed list $\ell_i$. All other prescriptions are obtained recursively by Chebotarev over $K$. For a fixed split $r=\alpha_r\bar\alpha_r$ with primary Eisenstein generators the two directed cubic symbols $[\ell]_r,[r]_\ell$ are the difference and sum of $[\alpha_r]_\ell,[\bar\alpha_r]_\ell$ up to fixed choices of orientation, with change-of-basis determinant $\pm2$. These two radicals for every previously fixed split prime, the inert prime $5$, and the unit $\omega$ are independent by valuations and units in $K^\times/K^{\times3}$. Splitting for the unit ensures $\ell=1\bmod9$. This permits all the mutual-prime and old conditions above, with all new primes arbitrarily large and away from any finite forbidden set. This is the directed reciprocity calculation of R2626. Specifying additional Legendre signs at finitely many fixed odd primes is possible via disjoint quadratic extensions over $K$.

## An interpolation over $\mathbf F_{27}$ which preserves all previous invertible systems

Use $k=5s(t+1)$ remaining primes. For each base column $u$ give it a chain of $t+1$ successive blocks, indexed by $j=0,\ldots,t$, each with five primes. At every prime of the $j$th block impose the following readings. For $j=0$ set $[p]_{\ell_i}=1$ and the readings of every prime dividing the old $Q_j$ zero. For $j>0$ set $[p]_{\ell_i}=0$, and choose one distinguished prime of $Q_j$ whose reading is one; the readings of all other primes in the old $Q$'s are zero. As each old $Q_j$ is square-free, these conditions and $[n]_{\ell_i}=0$ imply
$$
               [m]_{\ell_i}/e=h_j/e=:\tau_j
$$
throughout this block. If $h_j=0$ its old prime variables are of course absent. Every extra old column coming from $p$ or the old $Q$'s enters its new block as a multiple of the all-ones vector or as zero. This last property is needed because specifying the diagonal through a prime symbol also specifies the candidate column for the same prime.

In the five-dimensional coordinate space of each block fix a decomposition $U\oplus V$ of dimensions $3,2$ with the all-ones vector lying in $V$. On $U$ take $L$ to be multiplication by an element $\alpha$ of degree three over $\mathbf F_3$, identifying $U$ with $\mathbf F_{27}$. On $V$ take $L'$ to be multiplication by an element of degree two in $\mathbf F_9$. Both $L-\tau$ and $L'-\tau$ are invertible for all $\tau\in\mathbf F_3$. Choose any nonzero vector $v\in U$. The three vectors $(L-\tau)^{-1}v$ for $\tau=0,1,-1$ are a basis: multiply a putative relation by $\prod_{\tau}(\alpha-\tau)/v$ to obtain a polynomial of degree at most two in $\alpha$. Its vanishing makes it identically zero, and evaluation at each of the three $\tau$ forces the corresponding coefficient zero. There is therefore a functional $\lambda$ on $U\oplus V$, vanishing on $V$, such that
$$
           \lambda((L-\tau)^{-1}v)=
                   \begin{cases}1,&\tau=0,\\0,&\tau=\pm1.\end{cases}               \tag{4}
$$

Set the diagonal five-by-five blocks of $J$ equal to $L\oplus L'$. In successive blocks of each chain set the subdiagonal block to $-v\lambda$; all other blocks of $J$ are zero. In the first block of the chain for base column $u$, prescribe the readings $[r]_{\ell_i}$ of the normalized base primes to supply the vector $v x_u$. In the subsequent blocks give them all reading zero. The separately adjustable prime $13$ ensures $[n]_{\ell_i}=0$ at every such prime, including in the first block. Extra active old columns supply terms in $V$ only by the preceding paragraph. With $y^{(j)}$ denoting the five candidate variables in the $j$th block of this chain, equations (3) now give
$$
       \lambda(y^{(t)})=
                    -x_u\prod_{j=0}^t \mathbf1_{\{h_j=0\}}.                       \tag{5}
$$
Indeed the first block is solved by applying the inverse of $(L\oplus L')-\tau_0$ to minus its old column vector. Its $V$ part contributes zero under $\lambda$. Each subsequent block applies the same rule to the input $v\lambda(y^{(j-1)})$ and another term in $V$. This proves (5) and uniquely determines every new variable once the old variables are set.

Finally prescribe the old split-base-row entries $[\ell_i]_r$ so that their combined contribution from the new columns (after $y_0=0$) is
$$
                (A_0-I_s)\,(\lambda(y^{(t)}_u))_{u=1}^s .
$$
This uses only the last five primes of each chain as columns, and the earlier balancing choice at $\ell_0$ allows every linear combination displayed. Rows coming from $p$ or old $Q_j$ receive zero by their individual symbol prescriptions. For $h\ne0$ equation (5) gives zero in every old row, so the remaining system is precisely the invertible $A_h$. For $h=0$ the only remaining old rows and columns are the $s$ base ones. Their matrix is
$$
                        A_0-(A_0-I_s)=I_s.                                       \tag{6}
$$
All new variables are uniquely recovered in either case. The enlarged square matrix is therefore invertible for both $e=1,2$ and *every* $h$. Since the only new prime factors are split, the isogeny Selmer dimension difference is still one by Satgé's formula (the only inert prime is $5$ and the $3$-adic class is unchanged). Invertibility leaves only the actual torsion line on the $\mu_3$ side; the opposite group is zero. This proves the pure full $3$-Selmer conclusions and reestablishes the matrix induction invariant.

## Retaining study primes while fixing all new radicands

For each candidate $Q$ the required event for $p$ at each of its primes is
$$
           (p/\ell_i)=-1,\qquad [\ell_i]_p=0,\qquad [p]_{\ell_i}=
             \begin{cases}1&\text{in a block indexed by }0,\\0&\text{otherwise.}\end{cases}
                                                                                \tag{7}
$$
The zero case includes $\ell_0$. Relative to rational primes split in $K$, (7) has density $18^{-(k+1)}$. Directed cubic reciprocity gives two independent third-power coordinates at each $\ell_i$, and $\sqrt{\ell_i^*}$ gives the independent quadratic sign by quadratic reciprocity, with $\ell_i^*=(-1)^{(\ell_i-1)/2}\ell_i$. The events are invariant under conjugation at $p$, since the condition in its variable orientation is $[\ell_i]_p=0$. Candidate packets with disjoint supports have mutually independent events for any finite collection, by the same valuation calculation. Their fixed internal cubic-symbol patterns do not change this independence of the *new* Frobenius as $p$ varies.

Let $\gamma>0$ be the upper density of the previously retained $\Sigma_t$. Choose enough disjoint candidates, each with exactly $k+1$ prime divisors, that the density of split primes avoiding all their events is less than $\gamma/2$. This is possible because $k$ depends on $n,t$ only. At least one fixed candidate then meets $\Sigma_t$ on positive upper density: the union of the intersections has upper density at least $\gamma/2$ and is finite. Select this $Q_{t+1}$, intersect with its event, and discard the finite support of the parameters and any finite exceptions for (1). This gives $\Sigma_{t+1}$. This step never treats $\Sigma_t$ as independent of any newly constructed event. Independence is used only to bound the density of the complement of the union.

The rational analytic rank-zero statements follow from the rank-zero CM converse at $3$. For the finitely many fixed directions and coefficients at any given stage, the twists involving $p$ with nontrivial sextic $p$-exponent are represented by $y^2=x^3+Bp^j$, $1\le j\le5$, with $B$ fixed independently of $p$. Over $K$ their rank-zero BSD orders are $\ll_{\eta,t}p^{1+j/3+\eta}$ by convexity, the rational $-3$ isogeny and the period estimate as in R2638. Nonzero $p$-primary $\Sha$ over $K$ would have order $\ge p^4$ by the two isogenous rational components and their alternating pairings. The fixed nonidentity twists with zero $p$-exponent have finite $\Sha$ independently of $p$, hence zero $p$-part outside a finite set. This proves the full actual study-primary vanishing (1) at each fixed stage. [Burungale–Tian](https://annals.math.princeton.edu/2026/203-1/p01) · [Burungale–Flach](https://arxiv.org/abs/2206.09874)

For the optional sequence $p_j$, at each stage choose a new $p_j\in\Sigma_j$ outside all previous data. In constructing every later candidate packet impose (7) also at each of the finitely many previously selected $p_j$. Unlike the future variable study prime, these are now *fixed*. Their two cubic coordinates and quadratic signs are independently prescribable as the new $\ell_i$ are chosen. They are distinct split primes away from other fixed radicands, and the quadratic signs can be prescribed even after fixing the exponent-three radicals. More explicitly one can choose $\ell_i=1\bmod4$ as well and prescribe the Frobenius signs on $\sqrt{p_j}$; then $(p_j/\ell_i)=(\ell_i/p_j)$. All balancing entries at $p_j$ are zero as required. Thus each previously selected prime retains the full $3$-Selmer and analytic conclusions in every future layer. The finite exclusions for the *study-primary zero* at a new stage need not spare these smaller earlier primes. Since $\Sigma_j\subseteq\Sigma_t$ when $j\ge t$, the stronger exact statement for that range follows already from (1).

## The infinite extension of fixed cubic radicals

The $Q_i$ are pairwise coprime, are prime to $3n$, and each has square-free nonempty support. Their classes are independent in $K^\times/K^{\times3}$, so $\operatorname{Gal}(K_t/K)=(\mathbf Z/3)^t$ and every nontrivial subextension ramifies at some prime dividing one of the $Q_i$. The same applies to the finite layers after adjoining the independent sextic radical of $p$, with ramification at $p$ for any character with nontrivial study component. The integral tame idempotents over $\mathcal O_K\otimes\mathbf Z_p$ for $p\in\Sigma_t$ identify the pieces of the full ordinary Selmer over $M_{t,p}$ with the Selmer of the descended CM twists. On the two CM slots the characters are mutually conjugate, which permutes the twists in (1). This gives the asserted restriction comparisons for ordinary Selmer and $\Sha$. All nonidentity old characters already have analytic rank zero over $\mathbf Q$ and rank zero over $K$ by the isogeny to their $-3$ twists. Thus $E(K_t)$ and $E(K)$ have the same rank for every $t$.

For (2) reserve two places of distinct good residue characteristics away from $3$ and exclude them from all new supports. Any $K_t$ is unramified at both places and has local residue degree at most three there, since its Galois group has exponent three. The two reduction maps, each injective on prime-to-residue-characteristic torsion, give an a priori bound $B$ on the exponent of all possible torsion over the union. It depends just on the two finite residue groups over their degree-three extensions. From the start exclude any ramified prime of the fixed division field $K(E[B])$ as well (one may use a common multiple of the two reduction group orders for $B$). Since every nontrivial subextension of $K_t$ is ramified at a fresh prime, $K(E[B])\cap K_t=K$. Thus all torsion is already downstairs. For a point $P$ upstairs its Galois differences are torsion by rank equality, and they give a homomorphism into downstairs torsion. The exponent-three Galois group implies $3P\in E(K)$. The $3$-division field of this point is unramified at each fresh prime by good reduction and finite étaleness. Its intersection with $K_t$ is trivial over $K$, and $P$ is downstairs. This proves (2).

Fix any prime $l\ne3$ and take the maximal divisible subgroup of the $l$-primary Tate–Shafarevich group. At any finite old level the $\mathcal O_K\otimes\mathbf Z_l$-idempotent decomposition is integral, and every nontrivial character contributes only a finite group by the CM rank-zero theory. Restriction to successive levels retains the old summands as direct summands by prime-to-$l$ restriction and corestriction. The direct limit of the nontrivial summands is a direct sum of finite groups and has zero divisible subgroup, as is seen by projecting to each finite factor. The ordinary $l$-primary $\Sha$ over the infinite union, defined by the full set of local conditions, equals this direct limit together with the original summand. Indeed global torsor classes over the union descend to finite level; equivalently use continuity of $H^1$ on finite $l$-power coefficient modules and Kummer. On an $l$-primary class restriction to every finite local $3$-extension is injective by corestriction, so a class locally trivial in the union was locally trivial already at the finite level where it was represented. If one uses completed local fields at the infinite places above a finite place, a smooth torsor having a point over the completion of the henselian algebraic local union has a point over that union by smooth approximation and Hensel's lemma. This proves the maximal divisible subgroup assertion without needing uniform bounds on the finite groups in these infinitely many twists. The same proof gives the maximal-divisible-subgroup comparison over $(\bigcup_t K_t)(\sqrt[6]{p_j})$ for $l=p_j$, since for this particular sequence all nonidentity twists in every finite layer have analytic rank zero and $p_j$ is prime to the extension degrees.

The construction leaves just the identity character of the original fixed positive-rank curve in all the finite comparisons. Its $p$-primary corank over $K$ is not bounded by (1) or (2).

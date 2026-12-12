# Coincidences of all the normalizer systems and a two-step bound on the lifted eigenfunctions

Keep $p>37$, $h=(p-1)/2$, $K=\overline{\mathbf F}_p$ and the notation of [the pure-powers theorem](R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts.md) and [the full lift theorem via Hu–Wang](R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set.md). Label the good systems from the positive symmetric degrees in [the normalizer coefficient calculation](R2119-no-degree-system-and-an-exact-factor-count-for-full-normalizer-cohomology.md) by
$$
\begin{array}{ll}
 A_d: & \ell^d T_\ell\text{ on } M_{p+1-2d},\qquad 1\le d<h,\\
 B_e: & \ell^{-e}T_\ell\text{ on } M_{2e+2},\qquad 1\le e\le h .
\end{array}                                                       \tag{1}
$$
At weight $p-1$ the notation means cusp systems together with the abstract boundary $1+\ell^{p-2}$ before twisting. These labels describe possibilities before the multiplicities, cancellations, parabolic condition, and cohomological sign are imposed. In particular the boundary of $A_1$ has already been excluded from the normalizer target.

**Theorem (proved).**

* For ordinary systems, including the boundaries, the only possible matches across labels are within $A_d,B_{d-1}$ for $2\le d<h$, or within $B_{h-1},B_h$. For globally irreducible systems any match between the two labels in such a pair requires a **split** local representation. The label $A_1$ is isolated.
* For nonordinary systems the coincident labels are precisely $A_d,B_d$ for the same $1<d<h$. Every such system on either side occurs on the other side before the normalizer multiplicities are imposed. There is no coincidence with an ordinary system.
* Each system of (1) other than degree occurs on the pure lift space $P_{p-1}$ with a unique eigenline. Its degree is $d$ for $A_d$, also $d$ for ordinary $B_{d-1}$ ($2\le d\le h$) except for the abstract boundary of $B_{h-1}$, and $h+1$ for $B_h$ including that common boundary. For nonordinary $B_d$ use the rule for $A_d$.
* On **all** scalar lifts impose the following hypotheses. In the ordinary case take a globally irreducible system of $A_d$ or $B_{d-1}$ whose local representation at $p$ is nonsplit. In the nonordinary case no extra hypothesis is needed. Write
$$
 D=\begin{cases}
             p+1-d &\text{in the ordinary case},\\
             p-d &\text{in the nonordinary case}.
   \end{cases}
$$
For either case every nonzero simultaneous eigenfunction has total degree $d$ or $D$ in $s,\bar s$. An unavailable degree above $p-1$ is discarded. The operator
$$
                   \mathcal L=\partial_s\partial_{\bar s}
$$
preserves the eigenspace and satisfies $\mathcal L^2=0$ there. Its kernel there is exactly the two pure lines, exchanged by Frobenius. Thus each Frobenius sign has eigenspace dimension one or two. A vector of degree $D$ requires $D>d+2$ and a nonzero mixed coefficient at $s^{d+1}\bar s$ or $s\bar s^{d+1}$. In particular the eigenspaces in both signs consist only of pure combinations whenever $D\le d+2$ or $D>p-1$.

The last assertion concerns genuine eigenvectors. The system comparisons and the pure-space assertions also cover local split and globally reducible cases. We make no assertion about the full lifted eigenspaces in those remaining cases or for $B_h$.

## 1. The inertia test

Use arithmetic Frobenius for Galois representations. The normalized eigenforms underlying (1) give representations with the indicated cyclotomic twist and determinant $\omega$, for $\omega$ the mod-$p$ cyclotomic character. Use the level-one lifting and trace argument of [the full target disjointness theorem](R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre.md) and the Fontaine and Deligne inertia descriptions in weights through $p+1$ as in the full lift theorem. For the boundaries use the two cyclotomic characters directly. Chebotarev restores any omitted finite set of good primes and identifies semisimplifications from equal systems.

The ordinary inertia characters at $A_d$ are $\omega^d,\omega^{1-d}$ and at $B_e$ they are $\omega^{-e},\omega^{1+e}$. The first character displayed in each case is the quotient character for the modular ordinary filtration, since the untwisted quotient is unramified. The unordered pairs yield exactly the possible ordinary matches stated above, with quotient and subcharacter interchanged between the two labels. In the globally irreducible case the local representation itself is identified, so the two distinct filtrations would force splitting.

For a nonordinary form the two exponents of a fundamental character of niveau two are, modulo $p^2-1$,
$$
             p+d(p-1),\qquad 1-d(p-1)
$$
at $A_d$, and the same pair in reverse order with $d=e$ at $B_e$. These characters are of strict niveau two. Equality of the unordered pairs forces equality of indices, since distinct indices in the given range cannot sum to $p$. These systems are absolutely irreducible globally since their local representations already are.

## 2. The nonordinary pairs

We give the companion argument including both endpoints. Let $f$ be a normalized nonordinary eigenform in weight $k=p+1-2d$ with $1\le d<h$. The same computation will apply to $B_e$ with the auxiliary index $d=h-e$ when $e<h$. Such a form is cuspidal and
$$
                            \Theta^{p-1}f=f
$$
on expansions, since $a_p(f)=0$ implies the vanishing of every coefficient at an index divisible by $p$. Here the good eigenform in these weights is unique by the prime-to-$p$ coefficient test and so is an eigenform also for $T_p$.

Start at weight $k$ and iterate modular theta, increasing weight by $p+1$ and removing all factors of $H$ after each application. No drop is possible until the input weight is divisible by $p$, by the simple supersingular zero test. The first such input is at step $2d-1$, of weight $2dp$. The next output has weight
$$
                 (2d+1)p+1-b(p-1)
$$
for some $b\ge0$. If $b\le2d$, the residue at that step is $1+b$ and all remaining input residues through step $p-2$ are nonzero. The final weight would exceed $k$ and differ from it by a positive multiple of $p-1$. This contradicts the expansion identity, since the final form was made indivisible by $H$. On the other hand $b\ge2d+2$ makes the weight at most $2d+3-p\le0$, impossible for a nonzero cusp form. Thus $b=2d+1$ and $\Theta^{2d}f$ is represented by a cusp form of weight $2d+2$. It is nonordinary since it has no coefficients at multiples of $p$, and its twist by $-d$ has precisely the original $A_d$ system. Starting at weight $2e+2$ and applying the same argument with $d=h-e$ gives the reverse companion, now after $2(h-e)$ steps. For $d=1$ the purported companion is cuspidal of weight four, impossible. The weight $p+1$ endpoint admits no nonordinary eigenform either, since the theta iteration from weight $p+1$ has no drop in the first $p-1$ steps and would contradict $\Theta^{p-1}f=f$.

## 3. The first possible degree and the pure line

The coefficient of $s^m$ in $P_m/P_{m-1}$ has weight $(p-1)m$ and the raw quotient action. By the complementary evaluation argument in §5 of the full lift theorem, its systems for $1\le m\le h$ are
$$
       \ell^m T_\ell\text{ on the image of }M_{p+1-2m},
           \qquad \ell^{1-m}T_\ell\text{ on } S_{2m}.               \tag{2}
$$
At $m=1$ the first image is $S_{p-1}$, and at $m=h$ the first term is zero. At $m=h+1$ one obtains exactly $B_h$ on $M_{p+1}$, and at $m>h+1$ one obtains the same systems as in degree $p+1-m$ by conjugating the special frames.

In (2) the second term is restricted to cuspidal systems. The missing boundaries of $B_{m-1}$ with $2\le m<h$ nevertheless occur in the first term via the boundary of $A_m$. The missing boundary at $m=h$ is the quadratic twist of degree and occurs in $B_h$. Here and in the statements of pure degree above the abstract boundary of $B_{h-1}$ uses the $B_h$ rule. There is no actual cusp eigenform of weight $p-1$ giving that boundary, by the degree exclusion at weight $p-1$ after untwisting. The ordinary $B_h$ cusp systems do not occur in $B_{h-1}$ either. Indeed equality would give an untwisted weight $p+1$ system of the form $\ell T_\ell$ on $S_{p-1}$, excluded in the full target disjointness theorem. Thus the endpoints here are unambiguous.

The ordinary and nonordinary comparisons now give the least possible degrees asserted above. None of these systems other than degree occurs on $V_0$, by the same weight comparisons with $M_{p+1}$ in the full target disjointness theorem. Apply the pure-powers theorem for the existence and uniqueness of the pure eigenline. In particular if a system comes from a normalized form $f$ of weight $p+1-2d$ at $A_d$, that line is explicitly
$$
                         \frac{\mathfrak d^d f}{\beta}.
$$
Its scalar weight and Hecke operator follow from the quotient rule and $\beta_C=\ell\beta$, and its leading coefficient is nonzero since the successive factors $p+1-2d+i$ for $0\le i<d$ are prime to $p$ and $f$ is indivisible by $H$.

## 4. The global hypotheses at the generic local labels

For the final assertion let $R$ be the globally absolutely irreducible representation with arithmetic Frobenius traces equal to the system. Put $\bar r=R(-1)$ for the Hu–Wang convention. The good geometric Frobenius traces of $\bar r$ are the same system, and $\omega\det\bar r=1$.

We check irreducibility on $G_{\mathbf Q(\mu_p)}$. Otherwise, as in §3 of the full lift theorem, $R$ is induced by a character of the quadratic subfield $L$ of $\mathbf Q(\mu_p)$. Its image would have order prime to $p$, being monomial with diagonal entries of finite order prime to $p$. In the ordinary case inertia is then tame and semisimple with distinct characters of niveau one. Frobenius preserves both lines, forcing a split local representation. In the nonordinary case the order of the tame projective inertia generator must be two since it interchanges the two inducing lines. The exponents from §1 give this order as $(p+1)/\gcd(p+1,2d+1)$. Hence $2d=h$, in particular $p\equiv1\bmod4$ and $L=\mathbf Q(\sqrt p)$.

In this last case write $R=\operatorname{Ind}\xi$ and let $\sigma$ denote the nontrivial automorphism of $L$. The character $\xi/\xi^\sigma$ is unramified at all finite places. At the unique ramified prime above $p$ this follows by local reciprocity since the characters are tame and the residue action of $\sigma$ is trivial. It is odd at both real places by oddness of $R$. This is impossible on a unit of norm $-1$. To see existence of such a unit directly, choose the least $x>1$ with $x^2-py^2=1$ in integers. By $p\equiv1\bmod4$, $x$ is odd and $y$ even. The adjacent integers $(x-1)/2,(x+1)/2$ are respectively a square and $p$ times a square in some order. The order with $(x+1)/2$ a square would give a smaller positive Pell solution, so the other order gives a solution of norm $-1$.

For a nonordinary pair use the $A_d$ representative. The Hu–Wang integer $r$ is $p-1-2d$ for $A_d$, and $2d-2$ for $B_{d-1}$. Thus in the ordinary nonsplit case condition (C2) holds and in the nonordinary case (C1) holds. The other global hypotheses, the auxiliary tame pullback, and the inclusion of genuine eigenvectors in the definite representation are exactly as in §§1–3 of the full lift theorem via Hu–Wang. The proofs there use the global and local hypotheses just checked and the same central character and level.

## 5. Degrees from the graded module

By §4 of the full lift theorem all top terms of a genuine eigenfunction are pure, so the total degree is at most $p-1$. In the ordinary case (2) and §1 already give $d,p+1-d$ as the only possible degrees. In the nonordinary case (2) would give $d,d+1,p-d,p+1-d$. We now remove two of them.

In the torsor identification with the adelic level choose the base marking to have its underlying marked lift fixed by the Teichmüller subgroup $k^\times$. Such a choice exists since its action on the marked lift coordinate at a fixed frame is affine and its order is invertible, so we can average an orbit. Then the right action by $k^\times$ on the adelic space changes only the special frame, as follows by acting first on the chosen base marking and then transporting. In particular every scalar function is invariant.

Use Y. Hu and H. Wang, *On some mod $p$ representations of quaternion algebra over $\mathbf Q_p$* (2024), [Proposition 6.1(i-a), Definition 6.13, and Theorem 6.14](https://arxiv.org/pdf/2201.01464). In the nonordinary case their parameters for $R$ are $r=p-1-2d$ and $s+1=d$. With $\alpha(u)=u^{p-1}$ in one residue embedding, the set of quaternionic weights is
$$
                       \{\alpha^{\pm d},\alpha^{\pm(d+1)}\}.
$$
Indeed $\xi^r\zeta^d=\alpha^{d+1}$ in their notation. In the augmentation graded dual the summands mapping onto it are
$$
                 \chi^\vee K[y,z]/\mathfrak a(\chi)
$$
for these characters. Here $y$ has character $\alpha$ and $z$ has inverse character by their (2.7)–(2.8). The ideal kills $y$ if $\chi\alpha^{-1}$ is another listed character, and kills $z$ if $\chi\alpha$ is another listed character. It always kills $yz$.

A scalar eigenfunction of degree $m$ requires the trivial character in degree $m$ of this graded dual. Indeed its evaluation on the dual annihilates the $(m+1)$st augmentation power, but does not annihilate the $m$th power by taking the $m$ differences detecting a nonzero leading coefficient. This is the finite subrepresentation argument of the full lift theorem, and taking invariants under $k^\times$ is exact. The trivial character on a pure $y^m$ requires $\chi=\alpha^m$, and on $z^m$ it requires $\chi=\alpha^{-m}$. For $m=d+1$ and $m=p+1-d$ the preceding ideal rule kills the indicated direction in both cases. This leaves exactly the two possibilities $d,p-d$.

## 6. The differential operator

On each fixed frame differentiate the unique representative in bidegrees below $p$. The product $\mathcal L$ of the two partial derivatives commutes with every normalized quotient, since each variable is translated independently. It preserves scalar functions, since the scaling characters of the variables are inverse, and commutes with the Frobenius permutation which exchanges them. Its kernel on the full function space is precisely $P_{p-1}+\iota^*P_{p-1}$ by the bounds on the separate degrees.

On a genuine eigenspace the two allowed degrees are $d,D$. A nonzero application of $\mathcal L$ lowers total degree by at least two. In fact it lowers it by at least three since the highest terms are pure. Consequently its square vanishes there and its image is in the two-dimensional pure kernel from the pure-powers theorem. If a degree-$D$ vector exists, its image is nonzero by the least-degree rule and pure uniqueness, and must have degree $d$. This requires $D>d+2$, and the two possible leading terms in that image require the asserted mixed coefficients in the original vector. The kernel has dimension one in each Frobenius sign, so the same holds as an upper bound for the image. This proves the two-step assertion.

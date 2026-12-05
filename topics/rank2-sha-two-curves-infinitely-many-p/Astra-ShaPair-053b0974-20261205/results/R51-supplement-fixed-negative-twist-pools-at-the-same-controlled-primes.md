# Fixed negative-twist pools at the same controlled auxiliary primes

**已证明（中间结果）。** This supplements [R51](R51-density-one-split-study-primes-with-both-original-finite-kummer-rows.md). It supplies actual finite local Kummer classes on fixed rank-one negative twists, together with the two original positive rows, at the same controlled auxiliary prime. It does not assert nonvanishing of the original global Heegner/Kato class or finiteness of either original rank-two Tate–Shafarevich group.

## 1. Fixed rank-one twists and the statement

For each $d\in\{137,219\}$ there are two distinct negative fundamental discriminants $D_{d,1},D_{d,2}$ such that:

1. Every prime dividing $2N_{137}N_{219}$ splits in all four fields $J_{d,j}=\mathbf Q(\sqrt{D_{d,j}})$, where $N_d$ is the conductor of $E_d$.
2. $E_d^{D_{d,j}}/\mathbf Q$ has analytic and algebraic rank one, and its usual Tate–Shafarevich group is finite.
3. All four discriminants can be chosen pairwise coprime.

Fix non-torsion rational points $R_{d,j}$ on these twists. Fix independent rational points $P_d,Q_d$ on each original curve as in R51. Let $M$ be a fixed positive integer divisible by $8\cdot137\cdot219$ and all four $|D_{d,j}|$. Enlarge $M$ by any further fixed finite set of bad primes if needed.

Fix $1/2<\beta<17/32$ and put $X=P^{1/\beta}$. Except for
$$
 O\left(\frac{P}{(\log P)^2}+\frac XP\right)                         \tag{1}
$$
primes $p\in(P,2P]$, $p\equiv1\pmod M$, every such $p$ admits
$$
                              \gg\frac{X}{P\log X}                 \tag{2}
$$
distinct primes $q\in(X,2X]$ for which all of the following hold:

- $q\equiv-1\pmod{Mp}$ and $v_p(q+1)=1$;
- both original finite rows
  $\langle P_d,Q_d\rangle\longrightarrow E_d(\mathbf Q_q)/pE_d(\mathbf Q_q)$
  are nonzero;
- for each $d$, at least one of the two actual classes
  $R_{d,j}\in E_d^{D_{d,j}}(\mathbf Q_q)/pE_d^{D_{d,j}}(\mathbf Q_q)$
  is nonzero.

All implicit constants depend only on the fixed curves, points, twists, $M$ and $\beta$. In particular the surviving study primes have relative density one in this fixed progression.

There are also one fixed choice $j_d\in\{1,2\}$ for each curve and four fixed original rational points forming two unimodular changes of the original bases, for which all six individual local classes are nonzero at $\gg X/(P\log X)$ common auxiliary primes for infinitely many of the study primes. The choices are made once, independently of those subsequently retained $p,q$.

## 2. The published existence input

The sign of each original $E_d$ is $+1$, as recorded in R32. Apply the opening theorem, part (i), of Bump–Friedberg–Hoffstein, *Nonvanishing theorems for L-functions of modular forms and their derivatives*, Invent. Math. **102** (1990), 543–618, [printed pp. 543–544](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf). For a fixed finite set of primes containing the level primes, that theorem supplies fundamental discriminants $D$ with $\varepsilon D<0$, splitting at the prescribed primes, for which the quadratic-twist central zero is simple. Here $\varepsilon=+1$, so $D<0$. We include the primes of both conductors and $2$ in the prescribed splitting set.

To obtain the four pairwise coprime discriminants, choose them successively, adding every prime dividing an earlier discriminant to that finite splitting set. Such a prime cannot ramify in the next quadratic field. This also ensures that later discriminants differ from earlier ones. Splitting at $2$ makes each discriminant odd.

For these modular elliptic curves, analytic rank one implies algebraic rank one and finiteness of the usual Tate–Shafarevich group by the Gross–Zagier–Kolyvagin theorem. One precise published statement usable here is S. Zhang, *Heights of Heegner points on Shimura curves*, Ann. of Math. **153** (2001), 27–147, [Theorem A, printed p. 28](https://arxiv.org/pdf/math/0101269). Its base field is $\mathbf Q$ in this application, so the odd-degree hypothesis is satisfied. These are accepted theorems in their stated rank-one scope; no rank-two consequence is being assumed.

The congruences now give, for each of our four negative discriminants,
$$
 \left(\frac{D_{d,j}}p\right)=1,\qquad
 \left(\frac{D_{d,j}}q\right)=\chi_{D_{d,j}}(-1)=-1.               \tag{3}
$$
The first equality uses $p\equiv1\pmod M$; the second uses
$q\equiv-1\pmod M$ and $D_{d,j}<0$.

## 3. Put each pair of negative points on the same curve

Fix $d$ temporarily and abbreviate $D_j=D_{d,j}$ and $R_j=R_{d,j}$. Let
$$
 F=\mathbf Q(\sqrt{D_1},\sqrt{D_2}).
$$
This is a fixed biquadratic field. The usual quadratic-twist isomorphisms over $F$ give points
$$
                       S_j=\iota_j(R_j)\in E_d(F).
$$
They lie in distinct nontrivial quadratic-character eigenspaces of
$\operatorname{Gal}(F/\mathbf Q)$. They are independent modulo torsion: a torsion relation $aS_1+bS_2$ can be subtracted from its conjugate under the automorphism negating $S_1$ and fixing $S_2$, giving a torsion multiple $2aS_1$. Since $S_1$ is non-torsion, $a=0$, and then $b=0$.

At a prime $q$ in the stated progression, choose any prime of $F$ above $q$. Its residue field is $\mathbf F_{q^2}$: the Frobenius in the biquadratic group negates both square roots and has order two. On both reduced points,
$$
                       \operatorname{Fr}_q(\overline S_j)
                                         =-\overline S_j.       \tag{4}
$$
This is the same Frobenius on the same reduction of $E_d$, not a comparison of unrelated finite groups.

Since $q\equiv3\pmod4$, the original equation has $a_q(E_d)=0$ by the character-sum argument in R51. The anti-invariant group
$$
 G^-_q=\{T\in E_d(\mathbf F_{q^2}):\operatorname{Fr}_q T=-T\}
$$
has order $q+1$. Indeed it is the kernel of the separable endomorphism
$\operatorname{Fr}_q+[1]$, whose degree is $q+1+a_q=q+1$; its points are defined over $\mathbf F_{q^2}$ because $F_qT=-T$ implies $F_q^2T=T$. The twisting isomorphism identifies each $E_d^{D_j}(\mathbf F_q)$ with this same group.

Write $q+1=ph$. For large $P$, $P^2>2X+1$, so $(p,h)=1$ and
$h\le(2X+1)/P$. Vanishing of the usual local Kummer class of $R_j$ is equivalent to
$$
                                \overline S_j\in pG^-_q.       \tag{5}
$$
Here reduction identifies the usual quotient over $\mathbf Q_q$ with the quotient of the good-reduction group, as in R51; the formal group is uniquely $p$-divisible. The group $pG^-_q$ has order $h$.

If both negative classes vanish, the $(L+1)^2$ points
$aS_1+bS_2$, $0\le a,b\le L$, with
$L=\lfloor\sqrt h\rfloor+1$, cannot all have distinct reductions in $pG^-_q$. Thus some
$$
 T=aS_1+bS_2\ne O,\qquad
 (a,b)\ne(0,0),\quad |a|,|b|\le C\sqrt{X/P}                     \tag{6}
$$
reduces to the origin at the chosen prime above $q$. Independence modulo torsion ensures that this is a non-torsion point.

## 4. The simultaneous exception budget

The fixed-number-field version of the denominator estimate is just as effective as the rational one. For $T\in E_d(F)$, $T\ne O$, reduction to $O$ at a good prime above $q$ forces that prime to divide the denominator ideal of $x(T)$. Therefore
$$
 \sum_{\substack{q\ {\rm good}\\
       T\ {\rm reduces\ to}\ O\ {\rm at\ some}\ \mathfrak q\mid q}}
            \log q
 \ \le\ \log N_{F/\mathbf Q}\operatorname{den}(x(T))
 \ \le\ [F:\mathbf Q]\,h(x(T)).                               \tag{7}
$$
Repeated occurrences of the same rational prime in the ideal only increase the right side. The canonical-height comparison and its quadratic form on the fixed two-point lattice give
$$
                    h(x(aS_1+bS_2))\ll a^2+b^2+1.             \tag{8}
$$
Summing (7)–(8) over the box in (6) bounds the total logarithmic mass of simultaneous negative failures by
$$
                                  O((X/P)^2).                 \tag{9}
$$
Consequently there are $O(X^2/(P^2\log X))$ such $q\in(X,2X]$, for each $d$ and hence for both combined. The bound is unchanged if we also remove the two original positive-row failure sets, already bounded in R51.

Apply Fouvry's published Lemma 7 exactly as in R51, with fixed modulus factor $M$ replacing $8\cdot137\cdot219$. Apart from $O(P/(\log P)^2)$ exceptional $p$, there are at least $cX/(P\log X)$ candidate $q$ for each $p$. A $q$ in this interval can belong to at most one study prime $p\in(P,2P]$, since the product of two such primes is larger than $q+1$.

If a study prime loses at least half its candidate set to any of the four failure types, it consumes $\gg X/(P\log X)$ of the total $O(X^2/(P^2\log X))$ bad auxiliary primes. There are therefore at most $O(X/P)$ further exceptional $p$. The remaining auxiliary primes satisfy all the assertions in §1. Since
$$
 \frac{P/(\log P)^2+P^{1/\beta-1}}{P/\log P}\longrightarrow0,
$$
the prime number theorem in the fixed progression, followed by dyadic summation, gives the relative-density-one assertion.

## 5. Fixed individual points and their actual finite pairings

Use R51's five simultaneous unimodular changes
$$
 A_{d,k}=P_d+kQ_d,\qquad B_{d,k}=P_d+(k+1)Q_d,\qquad 0\le k\le4.
$$
At each retained $(p,q)$, at least one common $k$ makes all four positive classes nonzero, and at least one $j_d$ works for each negative pool. Thus each auxiliary prime can be assigned one of at most $5\cdot2\cdot2=20$ triples
$(k,j_{137},j_{219})$. For every surviving $p$, some triple works at at least one twentieth of its auxiliary primes. A further finite pigeonhole argument fixes one triple for infinitely many $p$. This proves the fixed-six-point assertion; it does not claim density one for an individual triple.

There is a concrete nonzero pairing on the original reduction at each such pair. For either $A=A_{d,k}$ or $B_{d,k}$ and the selected negative point, set
$$
 u=[h]\overline A,\qquad
 v=[h]\overline{\iota_{d,j_d}(R_{d,j_d})}.
$$
Then $u,v$ are nonzero elements of $E_d[p]$ satisfying
$F_qu=u$ and $F_qv=-v$. The two eigenvalues are distinct because $p$ is odd, so $u,v$ span the two-dimensional $\mathbf F_p$-space $E_d[p]$. The Weil pairing is alternating and nondegenerate; hence
$$
                                  e_p(u,v)\ne1.               \tag{10}
$$
Its value is a primitive $p$th root of unity. This statement is independent of changing the sign of a twisting isomorphism.

Finally, for every sufficiently large $p$, each fixed negative twist has
$$
 \operatorname{Sel}_p(E_d^{D_{d,j}}/\mathbf Q)
                    =\mathbf F_p\,\kappa(R_{d,j}).             \tag{11}
$$
Indeed its rank is one and its usual Tate–Shafarevich group is finite; discard the finite set dividing that group's order, the torsion order, or the index of the chosen point in the free rank-one group. Whenever the corresponding local class in §1 is nonzero, (11) gives the actual strict-kernel vanishing
$$
 \ker\!\left(\operatorname{Sel}_p(E_d^{D_{d,j}}/\mathbf Q)
           \longrightarrow E_d^{D_{d,j}}(\mathbf Q_q)/
                                   pE_d^{D_{d,j}}(\mathbf Q_q)\right)
                                 =0.                          \tag{12}
$$
The target is understood through the usual Kummer identification. Equations (10) and (12) pay real local and residual inputs. Passing to a conductor-$q$ Gaussian eigenfactor requires its separate integral local-condition comparison; extracting the original rank-two global class further requires its actual comparison scalar. Neither passage is inferred from this local pairing alone.

For $\beta=33/64$ this retains $q\asymp p^{64/33}$ and
$h^2\log q=o(p^2)$. It does not improve this to $h=o(p^{1/2})$, nor does it prove that an already nonzero characteristic-zero point survives the first $\lambda=\zeta_p-1$ layer of a moving eigenfactor.

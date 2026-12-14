# Every mixed center on one silent split ray and the exact change of the entire primary across its anticyclotomic diagonal

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p\equiv1\bmod360$ be sufficiently large. Use one ordinary CM line. On $D=\mathbf F_p[[S]]$ write the original residual alternating differential in nonunit blocks as $A=\bigoplus_i JS^{b_i}$, with $J$ alternating of size two, $b_1\ge\cdots\ge b_k>0$, and $B=\sum_i b_i$. Let $M=\operatorname{coker}A$, with alternating linking pairing from $A^{-1}$. Take a good inert rational prime $q$ with $v_p(q+1)\ge a\ge1$, and an anticyclotomic character $\eta$ of exact order $p^a$ at $q$. The actual relaxed Selmer graph supplies a column $x$ at $q$. Put $e=[x]\in M$, $R=\operatorname{length}De$, and $M'=e^\perp/De$.

Fix $m\ge1$. There are positively many split rational primes $\ell=v\bar v$, $\ell\equiv1\bmod p^m$, with the following properties. Both old CM residual Frobenius eigenvalues at $\ell$ differ from $1$, and the rational integer $q$ is a generator of the order-$p^m$ ray quotient at $v$, also at $\bar v$. Transport the generator between the two places by conjugation. The two angular characters $\chi_1,\chi_2$ on the two cyclic quotients of order $p^m$ may be arbitrary, including trivial. Write their product under the transported identification as $\beta=\chi_1\chi_2$. This is now regarded as a **one-sided** character supported at $v$. The difference between the actual two-sided character $\xi=(\chi_1,\chi_2)$ and this one-sided character is the anticyclotomic character $\alpha=(\chi_2^{-1},\chi_2)$. In particular $\alpha((q))=1$ and $\beta((q))$ generates its image.

Take any primitive wild anticyclotomic character $\nu$ of order $p^t$, where
$$
                          p^{t-\max(a,m)}>2B+2.
 \tag{1}
$$
Put $O_t=\mathbf Z_p[\zeta_{p^t}]$, $\pi=\zeta_{p^t}-1$, and $n=p^{t-a}$. For $\beta\ne1$ of order $p^j$ put $w=p^{t-j}$. Denote by $G$ the entire usual discrete Selmer on the indicated coefficient line of $\psi\eta\xi\nu$. A finite $D$-module of bounded exponents in this statement specifies an $O_t$-module by the same elementary exponents, sending $S$ to $\nu(\gamma)-1$. We use $G$ up to isomorphism of $O_t$-modules.

**Theorem.** On the anticyclotomic diagonal $\beta=1$, the genuine CM component has point rank one and its entire finite primary is $M'$. At every other pair of ray characters its point rank is zero, its entire usual primary is finite of length
$$
                        2B+(w-n)_+,
 \tag{2}
$$
and its CM central value is nonzero. More precisely:

* For $j>a$, the full group is $M$.
* For $j<a$, the full group is $M'\oplus O_t/(\pi^{\,w-n+2R})$.
* For $j=a$, the full group is the cokernel of
$$
                         A+u x x^t \qquad (u\in D^\times)
 \tag{3}
$$
in elementary-divisor coordinates. Its isomorphism type is independent of $u$. Put $M_h=M/S^hM$, $R_h=\operatorname{length}D[e\bmod S^hM]$, and $k_h=\operatorname{length}M_h=2\sum_i\min(h,b_i)$. Then for all $h\ge1$,
$$
          \operatorname{length}G[\pi^h]
                       =k_h-\max(2R_h-h,0).
 \tag{4}
$$
Its largest exponent is exactly $\max(b_1,2R)$. If $R=b_1$, it replaces one pair $(b_1,b_1)$ in $M$ by one cyclic factor of exponent $2b_1$ and preserves all other factors. If the largest block pair has multiplicity $d$, this last replacement occurs whenever $R=b_1$, an event of relative density $1-p^{-2d}$ among eligible inert $q$ before choosing $\ell$.

Let $\Theta$ be the usual Katz interpolation with fixed minimal CM periods. For every off-diagonal pair its primitive value has exact valuation
$$
              v_\pi\Theta(\psi\eta\xi\nu)=w+2B .
 \tag{5}
$$
Vanishing holds on the entire diagonal. Thus the one-sided valuations hold on all two-sided pairs with the same character product, including pairs whose two primitive characters nearly cancel. In (5) the wild interpolation factor at the study prime is retained. The full group and modulus in (3)–(4), including the possible doubling of the largest elementary exponent at equal angular orders, are not determined by the valuation (5). The [calibrated odd-inert mixed-ray theorem](2026-12-13-an-odd-inert-strong-axis-forces-exact-central-values-on-the-entire-mixed-cm-character-table-and-removes-all-mixed-mordell-weil-rank.md) uses independent localization marks determined by the old Selmer dimension. Here one arbitrary inert mark suffices, and one silent split ray tests all three changes of its uncalibrated primary simultaneously.

## The actual rays and the unchanged deep anticyclotomic graph

Use Chebotarev over $K(\mu_{p^m})$. At a prime above $q$ the rational integer $q$ has valuation one in this field. It gives a nonzero Kummer class modulo $p$, and a nontrivial Frobenius in the extension by $q^{1/p}$ ensures that its residue is not a $p$th power at $\ell$. This degree-$p$ extension is disjoint from the old residual division extension over the same base since the latter has degree prime to $p$ for the split CM Cartan. One can choose old determinant one with both eigenvalues different from one, for instance $-1$ on the old module: the residual Cartan over $K$ contains the independent split inertia factors and the determinant is cyclotomic. The higher cyclotomic extension over $\mu_p$ is of $p$-power degree, disjoint from the prime-to-$p$ division extension there. The Frobenius prescription has positive density including after restricting to degree-one primes. In the class-number-one field the two ray quotients of exponent $p^m$ are the two residue-unit quotients, since the global units have order six. This proves the prime assertion. The same construction makes any finite set of distinct inert rational primes simultaneously generators, using independence by their distinct valuations.

At any tame character on these split places the residual local complexes are acyclic: their residue cardinality is one modulo $p$ and the old eigenvalues and Tate-dual eigenvalues differ from one. The full complexes continue acyclic by derived Nakayama. Thus a change of ray character introduces no local discrepancy there. At the study places the ordinary conditions are complementary full and zero and commute with finite coefficient change by nonanomalousness. At old additive places prime-to-$p$ nontrivial inertia gives zero. The other good places have the usual unramified complexes.

On the diagonal $\alpha$ does not change the Frobenius at $q$. Up through any coefficient precision $H\le p^{t-\max(a,m)}$ both tame characters disappear from the global coefficient, while at $q$ the finite condition is inertia with zero Frobenius coordinate. The same graph
$$
                     C=\begin{pmatrix}A&x\\-x^t&0\end{pmatrix}
 \tag{6}
$$
computes each such finite truncation. See the [finite coefficient and local comparison](2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md). The argument of the [single-mark symplectic quotient](2026-12-14-the-entire-shafarevich-tate-group-of-each-deep-single-inert-rank-one-twist-as-a-symplectic-quotient-and-a-density-test-for-the-original-curve.md) thus gives one divisible factor and finite module $M'$. For arbitrary $a$ the local inertia difference has $\pi$-valuation $n$ and the same residual transverse condition follows since $v_\pi(q+1)-n\ge n$. Anticyclotomicity gives odd alternation before truncation just as for the original single mark. The rank-one CM converse and Gross–Zagier–Kolyvagin give the asserted point realization as in that theorem. If the inert mark is omitted as well, the anticyclotomic graph computes $M$. The old positive Katz measure has scalar content zero and residual order $2B$. Its value at $\nu$ has exact $\pi$-valuation $2B$ under (1).

## One mixed difference for the strict determinant and the Katz value

Keep $\alpha,\nu$ fixed and vary the angular character at $q$ and the one-sided character at $v$ independently. Work before specialization over the product of their finite cyclic group rings over $O_t$. The ordinary Selmer complex with **strict** compact condition at $q$ has a square two-term presentation on this ring. This follows on reducing to the residue field as in the [strict determinant and primitive point calculation](2026-12-14-the-exact-local-index-and-absolute-cyclotomic-height-of-a-primitive-point-at-its-own-inert-conductor.md). In detail, it is perfect with degree-zero and degree-three invariants zero and Euler rank zero. At the silent split places full cohomology vanishes, and the other conditions just described commute with base change. Fix an actual determinant $d$, defined up to a single unit in the whole group ring. For either this determinant or the integral Katz measure $f$ on the same two tame quotients, with their possible places omitted in the partial Katz array, one has
$$
    f(\eta,\beta)-f(\eta,1)-f(1,\beta)+f(1,1)
                              \in \pi^{n+w}O'_t .
 \tag{7}
$$
Here $O'_t$ allows the customary unramified Katz coefficients. Indeed this difference lies in the product of the two augmentation differences upon evaluating a polynomial representative. For the Katz measure this is the native tame group-ring measure before character decomposition, with the ordinary fixed-period evaluation at the wild character; see the [integral Coleman comparison](2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md). No division by a partial Euler factor is involved.

The value $f(\eta,1)$ is zero for both functions. For the determinant this follows from diagonal rank one and the rational acyclicity of the ramified local term at $q$. For Katz it follows from the negative sign of the self-dual single-inert branch; the added anticyclotomic split-prime pair has inverse characters and preserves that sign. Alternatively the rank-one converse gives a simple zero of the complex central value. At $(1,\beta)$ the missing local factor at $q$ has valuation $w$: its value is an old Frobenius unit congruent to $1$ to depth $v_\pi(q+1)$, times a primitive root of order $p^j$, minus one, up to units and simultaneous inversion. For the determinant this factor is supplied by the triangle inserting the two-term unramified local complex at $q$. For Katz it is the usual omitted Euler factor. At $(1,1)$ the same factor has valuation $v_\pi(q+1)>w$.

After removing this factor, both remaining values have valuation $2B$. To see this for the determinant, reinsert the unramified condition before varying the silent characters, and specialize at trivial split characters. The old determinant at $\nu$ has valuation $2B$ by its residual alternating graph. Variation by $\alpha$ and $\beta$ preserves its reduction modulo $\pi^{2B+1}$ by (1). For Katz use the old positive valuation at $\nu$ and the same integral group-ring congruence on the split ray. The omitted split Euler factors at trivial or partially trivial characters are units, by the choice of the two old eigenvalues. Thus they have no effect on these valuations. Formula (7), with $n>2B$, proves
$$
                   v_\pi d(\eta,\beta)=v_\pi\Theta(\psi\eta\xi\nu)
                                        =w+2B .
 \tag{8}
$$
In particular the strict complex has zero rational cohomology at this specialization. The usual complex also does: the local inertia difference at $q$ is nonzero in the coefficient field, so rational local cohomology vanishes there. This gives rank zero and finiteness independently of central-value interpolation.

For clarity the usual group length must remove the actual component at $q$. The compact local degree-one group is the full finite cohomology, of length $\min(n,w)$, since the tame Koszul parameters are the inertia and Frobenius differences of valuations $n,w$. Its truncation through degree one is represented by $[O_t\to O_t]$ with Smith exponent $\min(n,w)$. Its generator is obtained by dividing the pair of differences by their common divisor in $O_t$. The strict-to-usual triangle now subtracts this length from the strict terminal length in (8): compact global degree one is zero, since the rational group is zero and there is no residual global invariant. This proves (2) for the degree-two module. The latter is dual to the usual group on the dual determination; conjugation and inversion of the angles preserves the indicated orders. The finite degree-one Selmer groups of the line itself also give the structure calculation below. The result applies on either determination.

## The three full modules

Write $g=\eta(\tau)-1$ and $c_q$ for the old Frobenius difference at $q$ after including the one-sided character. Their valuations are $n,w$. The inertia value of the local degree-one generator and its Frobenius value are proportional to $g,c_q$. These coordinates are meaningful modulo the corresponding coboundaries. The compact finite line generates the finite Kummer image at every truncation: it is the connecting image of the invariants in the associated discrete coefficient, since the local rational cohomology vanishes. There are no global residual point-torsion corrections.

For $w<n$, normalize the Frobenius coordinate to one. The inertia coordinate has valuation $n-w$. All relevant tame changes disappear globally through any fixed precision $H\le 2B+1$, and $n-w>2B+1$ because $w,n$ are distinct powers of $p$ satisfying (1). Thus the finite local line is the old unramified line through this precision. The true finite groups there coincide with those of $M$; since all exponents of $M$ are shorter, the two entire finite groups have these elementary divisors.

For $w>n$ normalize inertia to one. Compare with the true **ramified diagonal** $\psi\eta\alpha\nu$, retaining its possibly nontrivial coefficients at every other place. At $q$ the new Frobenius-to-inertia ratio differs from the diagonal ratio by an element of valuation $w-n$. The global coefficients agree through $\pi^{w-n}$ because the one-sided character has difference of valuation $w$. The remaining local conditions agree at that precision, with the silent places acyclic. Hence the full finite-coefficient Selmers through $\pi^{w-n}$ on and off the diagonal are the same. Here the inertia itself can be nontrivial at that precision; the computation uses the integral cocycle $(1,c_q/g)$ and its coboundaries, not a further assumption that $\eta$ disappears. Since $w-n>b_1$, exactly one off-diagonal factor has length at least $w-n$, while all shorter factors are just $M'$. Subtracting $\operatorname{length}M'=2(B-R)$ from (2) gives the exact stated long exponent.

For $w=n$, the local slope $c_q/g$ is a unit. Through $H=2B+1$ it is a nonzero scalar after identifying $O_t/\pi^H$ with $D/(S^H)$: the two roots at $q$ have the same order, their ratio of generator differences is an angular scalar unit in $\mathbf Z_p[\mu_{p^a}]$, and the old $q+1$ contribution has higher precision. All global tame changes disappear there. The graph (6) now has its lower-right entry changed from zero to a unit $\delta$, by imposing Frobenius equal to the local slope times inertia. Independent local basis changes may multiply this slope by a unit of $D_H$. Eliminating the last coordinate gives (3); a sign is absorbed into $u$. Its determinant is $\det A$, by $x^t A^{-1}x=0$. The total length is $2B$ and this truncation distinguishes every elementary factor.

To compute (4), fix $D_h=D/(S^h)$. The first graph equation $Ay+xc=0$ has a solution exactly for $c\in S^{R_h}D_h$. One solution has $x^t y=0$. On each block with $b_i<h$ choose lifts of $c$ such that $S^{b_i}$ divides $cx_i$ and put $y_i=-(J S^{b_i})^{-1}cx_i$; alternating contraction is zero. On blocks $b_i\ge h$ the equation already forces $cx_i=0$ in $D_h$, so use $y_i=0$. The other solutions differ by $\ker A_h$, of length $k_h$. On this kernel $y\mapsto x^t y$ has image of length $R_h$, because the Frobenius-ring dual of $\operatorname{coker}A_h$ is $\ker A_h^t$ and evaluation on the cyclic submodule generated by $e$ is onto its dual. Equivalently this follows at once block by block using the two Smith coordinates. Thus the image ideal in $D_h$ is $S^{h-R_h}D_h$. The last equation $x^t y=\pm\delta c$ is attainable exactly when $c$ also belongs to this latter ideal. Counting admissible $c$ and the remaining kernel gives
$$
     k_h-R_h+\min(R_h,h-R_h)=k_h-\max(2R_h-h,0).
$$
This applies to all $h$ for the module in (3); its length $2B$ transfers it to the entire genuine group. For $h\ge b_1$, $R_h=R$, $k_h=2B$. For $h<b_1$, $k_h<2B$. These two observations imply the largest-exponent formula. If $R=b_1$, one of the largest block coordinates of $x$ is a unit, so $R_h=\min(h,b_1)$. Subtracting the two old length-$b_1$ contributions and adding a length-$2b_1$ contribution gives exactly (4) for every $h$. The independent uniform rows of the finite graph give the stated probability.

The one-mark formula determines the full rank-one diagonal and every mixed primary, even when $2k>2$. It supplies no independent upper bound for the original number of blocks as $p$ varies.
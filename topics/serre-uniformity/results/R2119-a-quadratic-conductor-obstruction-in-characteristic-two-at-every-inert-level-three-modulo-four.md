# A quadratic conductor obstruction in characteristic two at every inert level three modulo four

**Theorem (proved).** Fix an imaginary quadratic field $K$ ramified at two. Suppose an actual non-CM exceptional pair at a sufficiently large $p\equiv3\bmod4$ has Cartan field $K$. Take a rotation character $\psi$ of order at least $N/6$ for $N=p+1$, and the binary permutation sign $\delta$. Suppose
$$
                \theta=\delta|_{G_K}\psi
$$
is unramified at two and has unit characters of order dividing two everywhere away from $2p$. Write $U$ for its order conductor primes away from $2p$, including three if present. Put $n=(p-1)/2$, fix a character $\xi$ of order $n$ modulo $p$ and a joint reduction at two. Let $L_1=\log p$, $L_{i+1}=\log L_i$ and $A_*=\exp(L_2^2)$.

At each $s\bmod n$ with $(s,n)\le A_*$ use the complex weight-two lines of exact level $4p^2$, trivial central character, binary sign type and principal pair $\xi^s,\xi^{-s}$, with one line per system as in [the Hurwitz class module](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md). Count the number $e_s$ of lines for which **at least one** $q\in U$ satisfies
$$
 \begin{cases}
        \bar a_q=0 & (q\text{ inert in }K),\\
        \bar a_q=z+z^{-1}\ \text{for some }z^N=1
                    & (q\text{ split in }K).
 \end{cases}                                                       \tag{1}
$$
Then
$$
                  \sum_{(s,n)\le A_*}e_s
                          \ge p^2\exp(-C_K L_2L_3).                  \tag{2}
$$
This counts labelled lines, including reducible residual representations. It applies in particular to rows 2 and 3 of [the contact theorem](R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md). In row 3 the set $U$ outside three consists exactly of odd-depth true poles away from $6p$. In row 2 it is contained in the binary sign support away from $2p\operatorname{disc}K$. The possible quadratic inertia at three is tame in both rows. No odd ramified prime of $K$ occurs in $U$: its residue units are rational and its principal units are pro-odd. Each prime of $U$ has order conductor exponent one.

## 1. The two-primary labels

Write $\theta=\chi\psi_2$ with $\chi$ of odd order $d$ and $\psi_2$ of two-power order. These are the **global** characters. Both orders divide $N$; the local angular character of $\theta$ at $p$ has index at most $36$ by the inertia argument in §1 of the contact theorem. Put $P=2^{v_2(N)}$, and take any $4\mid B\mid P$ with $B$ a power of two. Write
$$
          \nu=\psi_2^B,\qquad H=\operatorname{ord}\nu,\qquad
                        \Theta=\chi\nu .
$$
This is a ring character at order conductor dividing $p$. The order of $\theta$ on the ideal idèle at two divides two since the square there is a rational scalar times a local unit. Thus $\Theta$ kills that idèle. With $\kappa=\Theta_p^{-1}$ we have
$$
           B\mid |\ker\kappa|,\qquad N/(dH)\le|\ker\kappa|\le36B .
$$
In particular the hypotheses of [the characteristic-two graph lemma](R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md) hold for $B\ll_K\log^2 p$.

Use $\Gamma=\{u\in(\mathbf Z/N)^\times:u\equiv1\bmod4\}$. At a unit exponent $a\bmod d$ and a fixed $u_0\equiv1\bmod4$ modulo $B$ the distinct actual characters are
$$
                      \chi^a\psi_2^{u_0}\nu^j,\qquad j\bmod H ,
$$
by the Chinese remainder theorem. All retain $\delta$ since the exponents are odd. The low character $\eta$ of the Hurwitz class module can be fixed independently of these choices at ramified two. The good systems at each exponent have common size $t_s\ll_K\log p$ and simultaneous permutation symmetry, exactly by [the stacked argument, §1](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md). Indeed the principal index is $2(s,n)\le 2A_*=p^{o(1)}$, and the fields of the $n$th and $N$th roots are disjoint. The original binary comparison applies to each product with the sign and the rotation. A positive count forces integrality and $1+h(J)\ll p^2\log p/t_s$ by the short operator, while R2065 gives $1+h(J)\gg_K p^2$. Restriction to $\Gamma$ preserves the simultaneous symmetry and surjects onto the units modulo $d$. The two residue lines have identical eigenpackets, so no Galois condition on the choice of a generator of the dyadic residue characters is needed.

## 2. Lowering the conductor with the correct units

At the full conductor form full Hurwitz unit sums on the left and dual sums on the right, using raw angular functions with values of absolute value one. Use the normalization by base units of [the graph lemma, §1](R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md). Fourier inversion in $j$ is made **before reduction**, exactly as in [the angular fibre argument](R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md). Termwise the inverse transform multiplies the $j=0$ term by an indicator. Thus these columns are integral, and over characteristic zero are supported only on systems good at some allowed exponent by the toric period and dihedral comparisons of the Hurwitz class module. The opposite transform on the dual side retains the same indicator convention.

After reduction the surviving angular phase and the indicator are the odd part to the $a$th power and the original two-part of the full label $c_i\kappa(x)$, with $c_i=\Theta(t_i)^{-1}$ and $t_i$ the class representative at the relevant order, taken trivial at $p$. The residue line at two survives. These reductions are independent of $u_0$. To compute their Hecke recursion one can use at **all** intermediate orders the auxiliary characters $\chi^a\nu^j$ in characteristic zero and Fourier invert again. At the full order these give the same reductions termwise, since the omitted two-primary phases reduce to one. At the maximal base order these auxiliary characters kill global units in the angular model; this is important if the original $\theta_p$ alone did not kill a Gaussian unit.

Specifically, the auxiliary sums at order conductor $pm$ for $m\mid\prod_{q\in U}q$ are taken over marked classes with only signs as units. At $m=1$ the angular fibre over a base class is the torus modulo the base units. Its projection uses a sum over the Hurwitz units modulo the stabilizer of size $w$, with no division on the reduced functions. At $m>1$ the base units are only signs. When $w=2$ and $m=1$, multiplication by $i$ at an odd $q$ has no fixed descending lines: the only invariant lines are the two horizontal lines when $q$ splits. Thus each descending orbit of two combined with a sum over unit cosets gives precisely a full unit sum at the next order. Horizontal terms preserve the stabilizer. Equivalently, the ordinary multiplicity-one descending calculation uses the marked classes throughout, before angular projection. This verifies the change of normalization without cancelling a nonunit after reduction.

It follows for $q\in U$ with $q\nmid m$ that the vector of indicator columns changes by $T_q$ at an inert prime, and at a split prime by
$$
                         T_q-z^a S_r-z^{-a} S_{-r},
              \qquad z=\bar\chi(\mathfrak q),\
                         \nu(\mathfrak q)=\zeta_H^r ,
$$
where $S_r$ is the corresponding cyclic shift of indicators. Interchanging the ideal and its conjugate gives the same formula. This uses the unramified auxiliary character, so the displayed values make sense even at a prime of the original conductor. The shift is unipotent in characteristic two. Consequently all factors invert simultaneously on the primary summands not counted by (1).

With any spherical insertion prime to $2p$, the reduced initial pairing on arbitrary two collections of these angular rows and columns has rank at most
$$
              e_s+\#\{\text{systems good at some allowed exponent
                                   on each side}\}.                 \tag{3}
$$
Indeed the integral divided pairing descends as proved in the graph lemma. Project away from the failing primary summands of the finite integral Hecke algebra over a sufficiently large complete coefficient ring. The discarded space has dimension $e_s$ after reduction, by lifting the idempotents and counting the characteristic-zero lines. The opposite space is paired by the same spherical characters, as the central character is trivial. On the remaining summands invert the displayed factors by polynomials in the Hecke operators and shifts, and lift these polynomials integrally. This expresses the remaining reduced pairing by reduction of a characteristic-zero pairing on the allowed supports. The argument of §2 of the angular fibre proof applies with this integral pairing. In particular no factor $H$ or $|U|$ multiplies the error.

## 3. The all-level rank bound

We give the parameter details for the use of [the all-level proof](R2119-unconditional-in-the-inert-level-nearly-quadratic-singular-multiplicity.md). Take the three fixed indices of the graph lemma, $M$ an upper bound for their numbers of graphs, $l=4M$ and $D$ the product of the primes $\le l$ dividing $d$. Use progression starts one modulo $D$ and all indicator labels. For the successful index the off-normalizer middle rank is $\gg_K p$. The angular label multiplicity per graph is at most $36BD$, and each radial fibre has size at most four per graph. The cyclic Fourier groups of order $d/D$ and the radial group of order $n$ are both odd. Hence the interpolation and submodular sampling in §1 of the all-level proof work with radial indices uniform modulo $n$. In detail one separates the indicator labels by independent nonzero scalings of the compressed odd labels on each indicator, interpolates on at most $l$ nodes per radial block, then uses the translated Fourier basis separately on each indicator. The two expansion factors are $\gg_K\rho/B,\sigma/B$ for progression start densities $\rho,\sigma$ in $\mathbf Z/d$. Independent lists with product of lengths $\ll_K B^2/(\rho\sigma)$ thus give expected stack rank $\gg_K p$. We use the formal off-normalizer expression at omitted indices too.

If $d\ge\sqrt p$, take $B=4$. In the cyclic quotient construction of [the small-primary-part proof, §§1–2](R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md), adjoin to the forbidden ratios the kernel of restriction from unit exponents modulo $d$ to unit exponents modulo the local odd order and its negative. This adds at most $72$ elements, since the ratio of the two orders is at most $36$. Normalizer terms now vanish by the first criterion of §3 of the graph lemma. Put $W=\exp(c_0 L_2L_3/3)$ as there. For all $(s,n)\le H_0=\exp(bL_2L_3)$, with sufficiently small $b>0$, the same two sets of progressions have
$$
 \rho\ge W^{-1/16} L_2^{-C_1},\qquad \sigma\ge L_2^{-C_1}/2 .
$$
The proof uses at most $H_0$ principal indices, transitivity at each index, and the Carmichael lower bound from $\log d\gg\log p$. Every common system in (3) has stabilizer size at least $W^{1/2}$ in $\Gamma$, giving $O_K(N\log p/W^{1/2})$ such systems per block. For $(s,n)>H_0$ pay at most $l\rho dH$ per block. The gcd tail for $n$ gives total expected omitted cost $O_K(N L_2^{C_1}\exp(-c_b L_3L_4))=o(N)$, while the list length product is $\le W^{1/8}$. Applying (3) and uniformity of each sampled sum gives $\sum e_s\gg_K p^2 W^{-1/8}$.

If $d<\sqrt p$, then $P\gg\sqrt p$. Take $B\asymp_K\log^2p$ a power of two exceeding $32(1+t_s)^2$ for every retained $s$. Any subgroup of $\Gamma$ of size less than $P/B$ is trivial modulo $B$: for $u\equiv1\bmod4$ of valuation $v_2(u-1)<v_2(B)$ its order modulo $P$ is $P/2^{v_2(u-1)}$ by successive squaring. As in [the two-class argument](R2119-a-high-three-part-obstruction-in-each-individual-principal-series.md), the ratios for the smaller stabilizers occupy at most $t_s^2$ classes modulo $B$. Choose the two classes $1,v\equiv1\bmod4$ avoiding them. The common count is $O_K(N B\log p/P)$. The choice of $v$ may depend on $s$ since the initial reduced matrix is independent of it. Normalizer terms vanish now by $8\mid B$. Use all primitive odd exponents on both sides. Progression densities are at least $L_2^{-C_1}$ by the same product count, also for bounded $d$ with repeated positions. The product of list lengths is $\ll_K\log^4 p\,L_2^{2C_1}$. The gcd tail at $A_*$ is $\le\exp(-c' L_2L_3)$, so even charging $O(N)$ per omitted block costs $o(N)$ in expectation. The common counts also total $o(N)$. Applying (3) gives (2) in this case as well.

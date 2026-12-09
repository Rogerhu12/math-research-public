# Large fields of definition of short sums of the actual marked neighbors

**Status: proved.** Let $E/\mathbf Q$ be non-CM and let $p>37$ be an actual nonsplit-normalizer prime. Put $n=p+1$, let $D$ be the actual projective division field, and choose a generator $\sigma$ of its rotation subgroup $C_n$. For each $U\subset E[p]$ of order $p$, write $Y_U\in B(D)$ for the rational eta-normalized point, where $B:y^2=x^3-1728\Delta^\epsilon$ and $\epsilon\in\{-1,1\}$ is congruent to $p\bmod6$. Write $V=\mathbf Q[C_n]Y$ for the span of the orbit in the rational Mordell--Weil group. The statements apply at integral and nonintegral $j(E)$ and have no height hypotheses.

**Theorem.** Fix $r\ge1$, nonzero integers $a_1,\dots,a_r$, and $\delta>0$. There is a constant depending only on these data such that for any distinct actual $p$-lines $U_1,\dots,U_r$, with group sum $W=\sum_i[a_i]Y_{U_i}$,

$$
                   [\mathbf Q(W):\mathbf Q]\gg_{r,\mathbf a,\delta}p^{1-\delta}.       \tag{1}

$$
The coordinate field of the identity has degree one. In particular a sum of bounded length and bounded nonzero coefficients is non-torsion for all sufficiently large $p$.

For every fixed $k$, all sufficiently large $p$ have the following property. For any set $S$ of at most $k$ distinct prime divisors of $n$, some single character present in $V$ has order divisible by all the **entire** $\ell^{v_\ell(n)}$ for $\ell\in S$. In particular $\omega(p+1)\le k$ forces the whole primitive character orbit $\mathbf Q(\zeta_{p+1})$ to occur. Without any restriction on $p+1$,

$$
                 \dim_\mathbf Q V\gg_A(\log p)^A\qquad\text{for every fixed } A>0.   \tag{2}

$$
There is also a quotient version: for fixed $d,k$, if $d\mid n$ and $\omega(n/d)\le k$, the whole character orbit of order $n/d$ occurs for sufficiently large $p$. Constants in these assertions need not be effective. The number of prime factors or summands is fixed before the counting theorem is applied.

## 1. Counting with the common rational source as a variable parameter

Use $B_1:y^2=x^3+1$ and $f:B_1\to\mathbf P^1,\ f(P)=-1728x(P)^3$, $f(O)=\infty$. Adjoin one sixth root $u^6=-1728\Delta^\epsilon$. Dividing the coordinates of *all* points by $u^2,u^3$ transports the group law to $B_1$ and sends the actual marks to points $P_i$ satisfying $f(P_i)=j(E/U_i)$. Denote the image of $W$ by $w$. Define the closed algebraic subset

$$
  V_w=f^r\{(P_1,\ldots,P_r)\in B_1^r:\ \textstyle\sum_i[a_i]P_i=w\}\ \cap Y(1)^r.

$$
The first image is taken in $(\mathbf P^1)^r$, under a finite morphism. As $w$ ranges over $B_1(\mathbf C)$ this is one algebraic family, in particular definable by real and imaginary parts in finitely many charts. All fibers and components are included, even if the $a_i$ have a common factor. The actual tuple lies on $V_w$ over $\mathbf Q(W,u)$, a field of degree at most $6[\mathbf Q(W):\mathbf Q]$.

The $p+1$ different quotients have different $j$'s. Indeed the group of geometric homomorphisms from $E$ to any isogenous curve has rank one, and two degree-$p$ homomorphisms to the same target differ by sign. The full normalizer theorem says the rotations are simply transitive on the $p$-lines. Thus each individual $j(E/U_i)$ has absolute degree $p+1$. Over $\mathbf Q(W,u)$ at least $(p+1)/(6[\mathbf Q(W):\mathbf Q])$ conjugates of the full tuple lie in this fiber and have the original common source $j(E)$. Between any two distinct coordinates the minimal cyclic isogeny degree is $p^2$: compose the first dual isogeny with the second. A noncyclic kernel of order $p^2$ would be all the $p$-torsion and force identical quotient $j$'s. In a rank-one Hom group any cyclic isogeny must be primitive, since multiplication by an integer greater than one gives a noncyclic subgroup in its kernel. This also gives uniqueness of that cyclic degree.

Write $\mathcal F$ for a semialgebraic standard half-open fundamental domain with the boundary representatives selected once. Choose one $z_0\in\mathcal F$ above $j(E)$. For all the indicated conjugates, take standard lifts $z_i\in\mathcal F$ of the target coordinates. By [Habegger--Pila, Compositio 148 (2012), Lemma 5.2](https://people.maths.ox.ac.uk/pila/BeyondAO.pdf#page=19), there are integer matrices $A_i$ of positive determinant $p$ and height at most $c p^{10}$, with $z_i=A_i z_0$ in the fractional-linear action; $c$ is absolute. In particular we use the same $z_0$ for every conjugate, independently of the height of $j(E)$.

Use the definable family with real parameters $z_0,w$, matrix coordinates $\mathbf A$, output coordinates $\mathbf z$, and conditions

$$
              z_i=A_i z_0\in\mathcal F,\qquad
              A_i\in\mathrm{GL}_2^+(\mathbf R),\qquad
              (j(z_1),\ldots,j(z_r))\in V_w .

$$
The restriction of $j$ to $\mathcal F$ is definable in $\mathbf R_{\rm an,exp}$. For each fixed $z_0$, $\mathbf A\mapsto\mathbf z$ itself is semialgebraic. The quoted matrix bound concerns the first projection alone. The second projection has at least $(p+1)/(6[\mathbf Q(W):\mathbf Q])$ distinct elements, with no height constraint on $z_0,w,\mathbf z$.

Apply [Habegger--Pila, *O-minimality and certain atypical intersections*, Ann. Sci. ENS 49 (2016), Theorem 7.1 and Corollary 7.2](https://people.maths.ox.ac.uk/pila/Atypical.pdf#page=25), with degree $1$ in the first projection. For each positive $\eta$, the constant in that corollary is uniform over all $z_0,w$. If the number of distinct outputs just described exceeds $C_{r,\mathbf a,\eta}(c p^{10})^\eta$, there is a continuous definable path in this fiber starting at an actual output in the selected set. Its first projection is semialgebraic and real analytic on the open interval, and its second projection is nonconstant. The latter is also semialgebraic, by the fractional-linear formula with fixed $z_0$. The nonconstant arc has a complex algebraic continuation in the inverse image of $V_w$ in $\mathbb H^r$: analytic semialgebraic coordinate germs are algebraic over the parameter, and one continues the equations defining $V_w$. The endpoint also lies in the closure of that continuation. Equivalently take a Nash subarc starting arbitrarily close to the endpoint; the entire open interval is analytic and its closure contains the actual tuple. The [modular Ax--Lindemann theorem of Pila, Ann. of Math. 173 (2011), Theorem 6.8 and preceding definitions](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p11-p.pdf#page=30) puts this continuation in a maximal algebraic component of the inverse image. Its image has positive-dimensional weakly special Zariski closure contained in $V_w$ and containing the actual conjugate tuple. We next rule this out. The use of the family and of the specified starting output is essential here.

## 2. No moving modular block through the specified tuple

A weakly special subvariety of a product of modular lines consists of constant coordinates and modular blocks in independent variables. In a varying block the coordinate functions can be written $j(g_i z)$ with $g_i\in\mathrm{GL}_2^+(\mathbf Q)$. Select one varying block, holding the others fixed at their actual coordinates. If it has two or more entries, the minimal generic cyclic degree between each pair is $p^2$. Indeed the linked modular functions satisfy $\Phi_M=0$ with their primitive degree $M$. Specialization at the given non-CM tuple preserves the existence of this cyclic isogeny (including at elliptic points on $Y(1)$); there the only cyclic degree for two distinct targets is $p^2$. Thus the generic degree is exactly $p^2$ for every pair. For a one-entry block the sum on any lift of the variable curve cannot be constant, because that entry is nonconstant, all its companions are constant and its integer coefficient is nonzero.

For a block of size $s\ge2$, represent the rational matrices by the homothety classes of their rank-two commensurable lattices in $\mathbf Q^2$ in the modular parameter. The cyclic degree between two generic classes is the product of the prime powers whose exponents are their local tree distances. This follows from the elementary divisors of a pair of lattices: after rescaling one lattice to be primitive inside the other, their quotient is cyclic of the indicated order. Away from $p$ all the local classes therefore coincide; at $p$ they are distinct vertices pairwise at graph distance two. In the tree of homothety classes of $\mathbf Z_p$-lattices they all have one common neighbor. For two vertices take the midpoint of the unique path. Any third vertex at distance two from both lies in another branch of the same midpoint, so the conclusion follows for all of them. Taking this middle lattice at $p$ and the fixed lattices away from $p$ gives a global lattice: intersect the corresponding local lattices in $\mathbf Q^2$, after fixing actual representatives differing from $\mathbf Z_q^2$ at only finitely many $q$. A rational change of basis makes this common center the standard modular lattice. The block is then formed by $s$ different $p$-neighbors of one moving elliptic curve.

Take $p>r$. The usual $p+1$ neighbor functions are $j(pz)$ and $j((z+b)/p)$, $b\bmod p$. The action of $\mathrm{SL}_2(\mathbf Z)$ on the $p+1$ lines is transitive. Choose a change of basis at the center carrying an unused line to the first one. At the resulting cusp, all the functions in the chosen block are $j((z+b_i)/p)$ for distinct $b_i\bmod p$. Write $q=e^{2\pi iz}$. As $q$ tends to zero these functions have leading terms $\zeta_p^{-b_i}q^{-1/p}$.

Membership of the moving block in $V_w$ means that on a finite cover of this parameter curve we can lift its coordinates to $B_1$ and the indicated sum is constantly $w$. To see this without making separate incompatible choices at the cusp, take the finite inverse image of the parameter curve under $f^r$, intersect with the closed sum condition, and take an irreducible component dominating the curve. Such a component exists by dominance of the finite map onto the whole parameter curve. On it the lifts of all fixed coordinates are constant. Any branch over the cusp has the same $q$-expansions for its $j$-coordinates, after the finite ramified parameter change.

Each variable lift tends to $O$. For the local elliptic logarithm $\log_{B_1}$ at $O$, the leading Laurent term of $f$ is a fixed nonzero constant times $\log_{B_1}^{-6}$, since $x$ has pole order two. For each lift the leading logarithm is therefore

$$
          c\,\xi_i\,\zeta_p^{\,6^{-1}b_i}q^{1/(6p)}, \qquad
          \xi_i\in\mu_6 ,

$$
where $6^{-1}$ is taken modulo $p$, and $c\ne0$ is common. Any choice of the root of the local parameter can be absorbed in a common factor and the displayed units. The sum of the variable points is constant and all tend to $O$, so their small logarithms have identically zero integer-weighted sum. Its leading coefficient would give

$$
                  \sum_{i\ {\rm in\ block}}a_i\xi_i
                                  \zeta_p^{\,6^{-1}b_i}=0 .

$$
This is impossible. The exponents are distinct, the coefficients are nonzero and in $\mathbf Q(\zeta_6)$, and fewer than $p$ of the $p$ monomials occur. Over this field the cyclotomic polynomial $\Phi_p$ is irreducible of degree $p-1$, since its cyclotomic conductor is coprime to $6$. A polynomial of degree at most $p-1$ with any missing coefficient cannot be a nonzero multiple of $1+X+\cdots+X^{p-1}$.

This excludes all moving blocks through the actual tuple. Thus the number of outputs in §1 is at most $C_{r,\mathbf a,\eta}(cp^{10})^\eta$. Taking $\eta=\delta/10$ proves (1), upon decreasing the constant for finitely many $p\le r$. The torsion consequence uses the exponent $72$ for $B(D)_{\rm tors}$, proved in [the faithful rotation theorem, §1](R2119-faithful-rotation-on-the-actual-marked-neighbors-including-integral-invariants.md). Such a point has at most $72^2$ conjugates on the same rational model, including when that model varies with the original curve. The proof does not bound the order of a torsion point by a varying power of $p$.

## 3. Full depths at any fixed number of rotation factors

For $S\ne\varnothing$ consider the genuine integer group-law combination

$$
                        Z_S=\prod_{\ell\in S}
                          (1-\sigma^{n/\ell})Y .

$$
Its expansion has $2^{|S|}$ different labels and every coefficient is $1$ or $-1$. In fact the elements $\sigma^{n/\ell}$ have different prime orders and generate the direct product of their subgroups in $C_n$. Since the action on the labels is free, two subsets cannot give the same label. For $|S|\le k$ the list of possible coefficient vectors is finite independently of $p$, and (1) makes $Z_S$ non-torsion for large $p$. Over the complex numbers the product acts on a character by the corresponding product of scalars. It is nonzero exactly when the character is nontrivial on each of the order-$\ell$ subgroups selected, equivalently when its order contains the exact $\ell$-power of $n$ at each of them. Rationality of the orbit includes all conjugates of such a character. Consequently

$$
          \dim V\ge\max_{|S|\le k}\prod_{\ell\in S}
                                    \varphi(\ell^{v_\ell(n)})

$$
for all sufficiently large $p$. The primitive-order assertion follows on taking all prime divisors when there are at most $k$.

For the quotient of order $n/d$, first form the trace $Y'=\sum_{g\in C[d]}gY$, where $C[d]$ is the subgroup of order $d$, and work in the quotient group. The same product of differences there now expands into at most $d\,2^k$ different actual labels, with no repeats since the selected cosets are distinct. Every coefficient remains $1$ or $-1$. The resulting point is thus non-torsion, supplying a character of exact order $n/d$ in the original module. More generally the same argument forces simultaneous full depths at any chosen $k$ primary factors of this fixed-index trace quotient.

Finally, if $n$ has fewer than $k$ distinct prime divisors, its primitive character suffices for (2), since $\varphi(n)\ge\sqrt{n/2}$. Otherwise take the largest $k$ prime-power factors $\ell^a\parallel n$. If the largest exceeds $2(\log n)^k$, its totient alone exceeds $(\log n)^k$. In the remaining case deleting the largest $k-1$ reduces $\log n$ by only $O_k(\log\log n)$. If the largest remaining factor is $x$, the remaining product divides $\operatorname{lcm}(1,\dots,\lfloor x\rfloor)$, whose logarithm is $O(x)$ by Chebyshev's estimate. Hence the $k$-th largest factor is $\gg_k\log n$. Multiplying the $k$ totients proves (2) by choosing $k\ge A$. This controls actual characters and fields without choosing a reduction place. It gives no quantitative dependence on the number of summands that would allow $k$ to be taken to grow with $p$.


## Sources and remaining quantifier

The proof uses the following published results with their stated parameter uniformity. No large-Galois-orbit conjecture or general unlikely-intersection conjecture is used: the required orbit is the original degree-$p+1$ orbit and its common rational source.

- P. Habegger and J. Pila, *Some unlikely intersections beyond André--Oort*, Compositio Mathematica **148** (2012), 1–27, Lemma 5.2, [author manuscript](https://people.maths.ox.ac.uk/pila/BeyondAO.pdf).
- P. Habegger and J. Pila, *O-minimality and certain atypical intersections*, Annales scientifiques de l'École Normale Supérieure **49** (2016), 813–858, Theorem 7.1 and Corollary 7.2, [published record](https://www.numdam.org/articles/10.24033/asens.2296/). Only the first projection has a rational-height bound; the corollary is uniform in all the real parameters, and its path starts above one of the selected outputs.
- J. Pila, *O-minimality and the André--Oort conjecture for $\mathbf C^n$*, Annals of Mathematics **173** (2011), 1779–1840, Definition 6.5 and Theorem 6.8, [published paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p11-p.pdf). The use here is the modular description of maximal algebraic components; a positive-dimensional component may have arbitrary constant coordinates, which are held at the actual tuple in §2.

The bounds in (1) are uniform in the original $E,\Delta,K$ and their heights. They retain a dependence on the fixed number and coefficients of summands. Consequently the primitive-$(p+1)$ conclusion has a threshold depending on the fixed bound for $\omega(p+1)$; the proof gives no threshold uniform over an unbounded number of prime factors. The rank lower bound (2) alone still requires an incompatible upper bound or an absent compulsory character to exclude the original prime.

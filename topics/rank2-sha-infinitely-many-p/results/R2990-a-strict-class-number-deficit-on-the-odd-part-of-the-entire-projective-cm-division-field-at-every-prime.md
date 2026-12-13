# R2990 — A strict class number deficit on the odd part of the entire projective CM division field at every prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-strict-class-number-deficit-on-the-odd-part-of-the-entire-projective-cm-division-field-at-every-prime.md)。以下保留全部证明正文。

# A strict class number deficit on the odd part of the entire projective CM division field at every prime

Put $K=\mathbf Q(\sqrt{-7})$. There exists a fixed elliptic curve $E/\mathbf Q$ of rank at least two with CM by $\mathcal O_K$ for which the following holds. In fact the class estimates apply to every quadratic twist of the same CM curve. At a sufficiently large prime $p$ put
$$
       m=p-\left(\frac{-7}{p}\right),\qquad d=m/2.
$$
The full projective division field $R/K$ of $E[p]$ is cyclic of degree $m$. If $z$ is its unique involution, put $S=R^{\langle z\rangle}$. Write $A^-_p$ for the direct summand of the ordinary ideal $p$-class group of $R$ on which $z$ acts as $-1$. There is an absolute $c>0$ for which, uniformly at every sufficiently large split or inert $p$,
$$
               \log_p |A^-_p|\ \le\ d-(c+o(1))\,d/\log p.                \tag{1}
$$
One can take $c=\log\big((2\pi/\sqrt7)\,e\log(9/2)/6\big)-\log(\pi^2/8)$. This gives $\gg p/\log p$ zero geometric characters **within the odd half containing the actual faithful adjoint character**. All these zeros persist through the entire ordinary two-axis or inert wild division tower. For each splitting type separately, $\gg X/(\log X\log\log X)$ primes in $[X,2X]$ have $\gg p/\log p$ such zero characters of **exact order $m$**. A separate primitive determinant estimate below gives $\gg\varphi(m)/\log p$ faithful all-depth vanishings on a set of positive natural density for each splitting type.

R2143 and R2376 bound individual rational character packets in the single ordinary CM division field, whose one moving conductor has norm $p$. R2974 and R2978 obtain strict deficits on full ray class groups. Here the field is the whole projective angular field, its moving conductor has norm $p^2$, and the bound is on its odd summand. Merely counting zero characters in the whole angular field would allow every one of them to be even. The assertion on exact-order characters does not isolate the original adjoint character, nor does (1) identify the original elliptic Selmer component.

## The curve and the full projective field

Take the curve of CM discriminant $-7$ given by $y^2=x^3-35x-98$. Its $j$-invariant is $-3375$. Translating the root $7$ gives $y^2=f(x)=x(x^2+21x+112)$. Here is a rank-two specialization argument so the curve can be fixed without a numerical rank computation. Put
$$
       x_1=-21/(1+t^2),\qquad x_2=t^2x_1,\qquad D=f(x_1).
$$
The generic quadratic twist $Dy^2=f(x)$ has the points $(x_1,1),(x_2,t)$, since $x_1+x_2=-21$ makes the quadratic factors equal. Both points are nontorsion: on untwisting over $\sqrt D$ their $x$-coordinates are nonconstant on the covering curve, whereas torsion on the constant curve has algebraic constant coordinates. The automorphism $t\mapsto-t$ fixes the first point and negates the second, proving independence. The twist is geometrically nonconstant as a quadratic twisting class since $D$ has a pole of order three at either root of $1+t^2$. Its constant trace is zero: over the quadratic function field it is constant, while the nontrivial deck transformation acts on that elliptic curve by $[-1]$ and cannot fix a nonzero homomorphism from a constant abelian variety. The specialization theorem for the canonical height pairing therefore gives independent specialized rational points for rational parameters of sufficiently large height outside the singular fibers. Fix such a specialization.

For every large good $p$, the projective CM character over $K$ on a principal prime $(\alpha)$ away from the conductor is the class of $\alpha$ in
$$
          (\mathcal O_K/p)^\times/\mathbf F_p^\times.
$$
Indeed the finite CM correction is a global unit of $\mathcal O_K$, hence $\pm1$, and every quadratic twist correction is also scalar. The ring has class number one. The displayed character is the Artin map to the ring class field of the order $\mathbf Z+p\mathcal O_K$ and is surjective: any chosen invertible residue has an integral lift prime to a fixed old conductor by the Chinese remainder theorem. This identifies the full projective field and its cyclic group of order $m$ in both splitting types. Equivalently the faithful angular character acts by $\alpha/\bar\alpha$; this map on the residual Cartan has exactly the scalar kernel. At each prime of $K$ over $p$ the inertia surjects onto the cyclic angular group, whether there are two split primes or a single inert one. Old primes are unramified.

The discriminants consequently satisfy
$$
           |D_R|=7^m p^{2(m-1)},\qquad |D_S|=7^d p^{2(d-1)}.          \tag{2}
$$
The conductor-discriminant formula gives the same result since every nontrivial character in either angular field has conductor $p\mathcal O_K$. By transfer and norm, $v_p(h(R)/h(S))=\log_p|A_p^-|$. The ratio $h(R)/h(S)$ is an integer: every ideal class of $S$ is represented by a prime split in $R$, because the quadratic extension is ramified at $p$ and is disjoint from the Hilbert class field of $S$. Thus its archimedean size bounds its $p$-part without an unknown denominator.

## A lower bound for the actual relative regulator

The prime $3$ is inert in $K$. Its prime ideal $(3)$ is a rational principal ideal, so is totally split in the ring class extension $R/K$. Hence $3$ is unramified in $R$ and every residual field there is $\mathbf F_9$. For any unit $u$ of $R$ which is not a root of unity, $u^8\equiv1\bmod3$ at every place over $3$, and cubing gives $u^{24}\equiv1\bmod9$. The nonzero algebraic integer $u^{24}-1$ thus satisfies
$$
       \log 9\le h(u^{24}-1)\le24h(u)+\log2,\qquad
                      h(u)\ge h_0:=\log(9/2)/24 .                     \tag{3}
$$
For the first inequality take its nonzero absolute norm, a multiple of $9^{[R:\mathbf Q]}$. This argument is independent of $p$.

There are $2d$ complex places of $R$ over the chosen embedding of $K$; use coordinates $2\log|\sigma u|$. Pair them by $z$. In the minus lattice the log vectors are $(y_1,\ldots,y_d,-y_1,\ldots,-y_d)$ and
$$
                         \sum_i|y_i|=4d\,h(u).
$$
Write $\Lambda^-$ for the lattice of the first $d$ coordinates of all such minus log vectors. Its shortest nonzero $\ell^1$ length is at least $4dh_0$. The $\ell^1$ ball of radius $2dh_0$ injects into its torus off its boundary. Its exact volume gives
$$
               \det\Lambda^-\ \ge (4dh_0)^d/d!
                                  =\exp(d\log(4e h_0)+o(d)).          \tag{4}
$$

Write $\Lambda_R,\Lambda_S$ for the full log lattices and embed $\Lambda_S$ by repeating its coordinates. The index of the product of the embedded lower lattice and the minus lattice in $\Lambda_R$ is at most $2^{d-1}$. Indeed the norm on logarithms has the minus kernel and image inside $\Lambda_S$, while the embedded lower lattice maps to $2\Lambda_S$. With standard coordinate regulators the covolume of this product, divided by $\sqrt{2d}$, is exactly $2^{d-1}R_S\det\Lambda^-$: the two orthogonal repeated and opposite embeddings scale lengths by $\sqrt2$ in dimensions $d-1$ and $d$, and the lower hyperplane lattice already has Euclidean covolume $\sqrt d\,R_S$. It follows that
$$
                       R_R/R_S\ \ge\det\Lambda^- .                    \tag{5}
$$
No individual unit generator or relative unit index is estimated heuristically.

## The odd Euler product and its archimedean bound

Let $P(s)=\zeta_R(s)/\zeta_S(s)$, the product of the $d$ odd abelian Hecke factors of $K$. All are nontrivial. The product of their completed functions is entire of order at most one and symmetric about $1/2$ up to the constant root number, since the multiset is closed under inversion. Its logarithmic derivative is nonnegative on the real interval $s\ge1$. For example, pair its noncentral zeros $\rho,1-\rho$ in its Hadamard product centered at $1/2$; functional symmetry removes the linear exponential, and conjugate pairing gives the real parts of $1/(s-\rho)$, all positive for real $s\ge1$ in the critical strip. A central zero contributes its nonnegative multiplicity divided by $s-1/2$. There are no poles or trivial zeros in the completed product, and $P(1)>0$ by the class number formulas. The gamma factors are those of $d$ characters of the same imaginary quadratic field. By (2), comparison at $1$ and $1+\eta$ therefore yields
$$
                 \log P(1)\le\log P(1+\eta)+O(\eta\,d\log p)
$$
for $0<\eta<1/2$.

At an unramified prime power the average of the odd characters is $1$ at trivial Artin, $-1$ at Artin $z$, and zero elsewhere. The terms with average $-1$ only help the upper bound. The moving ramified Euler factors cancel, since all the characters in $P$ ramify there. In the remaining positive terms the prime-power ideal has a generator in the lattice $\mathbf Z+p\mathcal O_K$. Rational generators of powers of an inert rational prime $\ell$ give in total at most $-\log(1-\ell^{-2})$. At the ramified rational prime $7$ the rational generators come from the even powers and give $-\frac12\log(1-7^{-2})$. A power of a single prime over a split rational prime never has a rational generator. The units of $K$ are just $\pm1$, so there are no further unit rotations. Write $A$ for the sum of these inert and ramified upper bounds. Since $2$ splits in $K$,
$$
                   A\le\log\zeta(2)-\log(4/3)=\log(\pi^2/8).         \tag{6}
$$

Every remaining generator has nonzero imaginary part of size $\gg p$, hence norm $\gg p^2$. The number of lattice points of $\mathbf Z+p\mathcal O_K$ with nonzero imaginary part and norm at most $T$, for $T\gg p^2$, is $O(T/p)$: there are $O(\sqrt T/p)$ choices of nonzero imaginary row and $O(\sqrt T)$ entries per row. Majorize all the remaining prime-power terms by these integral generators with the weights $N^{-(1+\eta)}$. Dyadic summation costs $O(1/(p\eta))$. Taking $\eta=p^{-1/3}$ proves
$$
                         d^{-1}\log P(1)\le A+o(1).                   \tag{7}
$$
This bound holds at every retained prime, without a zero-density exception.

The ratio of the two class number formulas, (2), (4), (5), and (7) give
$$
 \frac{\log(h(R)/h(S))}{d}
      \le \log p+\log(\sqrt7/(2\pi))+A-\log(4e h_0)+o(1).
$$
The contribution of roots of unity is $o(1)$ after division by $d$, since the order of the roots of unity of a field of degree $O(d)$ has logarithm $O(\log d)$. The constant $c$ in (1) is positive. For example $\log(9/2)>3/2$ implies $(2\pi/\sqrt7)4e h_0>e\pi/(2\sqrt7)>\pi^2/8$. This proves (1).

## Faithful characters and wild levels

The unramified coefficient ring $\mathbf Z_{p^2}$ splits all angular characters since $m\mid p^2-1$. Tensoring a finite $\mathbf Z_p$-module of length $l$ with this ring preserves length when measured over the new discrete valuation ring. Thus each nonzero odd geometric component costs at least one in the sum in (1), at either splitting type. At an ordinary prime every nontrivial angular character reads both tame axes nontrivially; in the wild steps the matching entire tame inertia is in the stabilizer of each ramified prime. The elementary norm-coinvariant calculation of R2978 therefore preserves zero along both axes. At an inert prime there is one prime over $p$, totally ramified in the full division tower, and no new old ramification in its wild steps. The singleton-prime norm calculation gives the same propagation (R2974). Prime-to-$p$ transfer first identifies the projected tame components of the full division field with the components in $R$. This establishes the all-depth assertion.

To get faithful geometric components, fix either sign $\varepsilon=(-7/p)$ and consider $m=p-\varepsilon$. Use a residue class modulo $28$ forcing this sign with $p\not\equiv\varepsilon\bmod7$. For example use residues $2\bmod7$ for $\varepsilon=1$ and $3\bmod7$ for $\varepsilon=-1$, and choose an odd invertible residue modulo four. There are
$$
                   \gg X/(\log X\log\log X)
$$
such primes in $[X,2X]$ for which $m$ has no odd prime divisor at most $z=(\log X)^3$. Indeed sieve the shifted primes by the forbidden residue $p\equiv\varepsilon\bmod\ell$ away from $2,7$. The local proportion $1/(\ell-1)$ has dimension one and its product of surviving proportions is $\asymp1/\log z$. Take level $z^{10}$ in the lower linear sieve, with fixed ratio $s=10>2$. The prime number theorem in progressions of polylogarithmic modulus with arbitrary logarithmic saving (Siegel–Walfisz) handles the sum of the errors over all squarefree moduli up to this level, including the fixed factor $28$. The lower sieve function is strictly positive. The excluded fixed prime $7$ cannot divide $m$ by construction.

A character in the odd half has exponent coprime to the full $2$-part of $m$. Among odd exponents at most $O(m\sum_{\ell\mid m,\ \ell>z}1/\ell)$ fail faithfulness on these primes. There are $O(\log X)$ prime divisors of $m$, so this is $O(m/(\log X)^2)$, smaller than the deficit in (1). This proves the faithful count at each of the asserted primes. The existence of the zeros of maximal order leaves open which exponent in that order the elliptic representation selects.

## A strict bound in the full faithful angular packet on positive-density sets

The count just proved applies to a rough shifted-prime sequence. There is also a **positive natural density** set of primes of each splitting type with a strict deficit inside the faithful packet itself. More precisely, putting $t=\varphi(m)$ and $A_*$ for the sum of the exact-order-$m$ geometric components, one has for each sign on such a set
$
          \log_p|A_*|\le t-c_*'t/\log p,\qquad c_*'>0.                \tag{8}
$
Here the length on the left is the length over $\mathbf Z_p$ of the primitive rational summand, equivalently the sum of the geometric lengths after scalar extension. In particular $\gg\varphi(m)/\log p$ weights with the same exact order as the faithful adjoint weight vanish at every wild depth, on sets of positive natural density.

We give the details since a subtraction of total class numbers with an uncontrolled denominator would not establish (8). Use the strong ambiguous integer of R2143 for the cyclic extension $R/K$ of order $m$. For each squarefree $j\mid m$, let $B_j$ be the subgroup of classes of $R$ admitting an ideal representative fixed under the order-$j$ subgroup. The Möbius product $\prod_j |B_j|^{\mu(j)}$ is a positive integer with $p$-valuation the prescribed primitive length. This is R2143's group-theoretic identity: at each rational prime of localization all other order-prime subgroups permit averaging of ideal representatives, and the factor at the remaining prime is an actual subgroup index. Its strong ambiguity formula and the exact determinant cancellation there yield, with $D_*$ the Euclidean covolume of the full log-unit lattice intersected with the faithful real Fourier subspace,
$
 \frac{\log\prod_j|B_j|^{\mu(j)}}{t}\le
 \log p+\log\frac{\sqrt7}{2\pi}
 +\frac12\sum_{\ell\mid m}\frac{\log\ell}{\ell-1}
 +\frac1t\sum_{\chi\ {\rm faithful}}\log|L_K(1,\chi)|
 -\frac{\log D_*}{t}+o(1).                                           \tag{9}
$
For the application of that calculation, all faithful conductors have norm $p^2$ by total inertia at the study primes, hence the root-conductor term here is $p$. The logarithmic ramification-index factor at each place is nonpositive by R2143 (6). The square-root cyclotomic discriminant factor is exactly the displayed prime sum. The $j^{-1}$ terms contribute $O(\log m)$ even for prime-power $m$, and all root-of-unity terms cost $O(2^{\omega(m)}\log m)=o(t)$ since $w_R\ll m^2$. The archimedean signature is exactly that of R2143. In each cyclic subfield the complex places are indexed by its relative Galois group over $K$, so its unit determinant cancellation applies unchanged.

The exact Euclidean volume of the ball improves the inscribed-cube estimate in that calculation. By (3) the ordinary doubled log vector of any nontorsion unit has $\ell^1$ length at least $4m h_0$, hence Euclidean length at least $4h_0\sqrt m$. The ball of half that radius injects in the faithful $t$-dimensional lattice torus, and Stirling gives
$
               \frac{\log D_*}{t}\ge
                       \log(2h_0\sqrt{2\pi e\,m/t})+o(1).              \tag{10}
$

Outside $O_\nu(X^\nu)$ primes in $[X,2X]$ for each fixed $\nu>0$ we have the sharper primitive Euler upper bound
$
 \frac1t\sum_{\chi\ {\rm faithful}}\log|L_K(1,\chi)|
       \le A_*^{\infty}+o(1),\qquad
 A_*^{\infty}=\sum_{\ell\ \mathrm{inert}}-\log(1-\ell^{-2})
                                  -\log(1+1/7)\le\log(7\pi^2/64).      \tag{11}
$
Indeed apply Thorner–Zaman's Theorem 1.2 over $K$, in the short Euler product form proved in R2970, uniformly to all faithful characters of conductor $p\mathcal O_K$ simultaneously. Even when their number grows, each exceptional $p$ consumes a distinct primitive character in the zero-density sum up to conductor norm $4X^2$. The contour shift there has $o(1)$ error. Keep prime-power norms at most $Y^2$ for $Y=(\log X)^B$ with a sufficiently large fixed $B$, the rest having negligible exponential tail. The normalized faithful character sum at a group element of order $k$ is $\mu(k)/\varphi(k)$, by the cyclic Ramanujan sum. A generator $\alpha$ of a prime-power ideal of norm at most $Y^2$ has $|\alpha|\le Y$. If $\alpha/\bar\alpha$ is not a root of unity and its angular order modulo $p$ is $k$, the nonzero algebraic integer $\alpha^k-\bar\alpha^k$ is divisible by $p$. Its complex absolute value is at most $2Y^k$ and at least $p$, so $k\gg\log X/\log\log X$. Therefore $1/\varphi(k)\ll(\log\log X)^2/\log X$, using $\varphi(k)\gg k/\log\log(3k)$ and $k\le m$. Even multiplied by the total harmonic prime-power weight $O(\log\log Y)$, these terms cost $o(1)$ in the normalized sum.

The only roots of unity in $K$ are $\pm1$. For a single prime-power ideal whose generator is real or purely imaginary, the ideal equals its complex conjugate. Thus it lies over an inert rational prime or over $7$. Inert primes supply the sum in (11). The generator $\sqrt{-7}$ of the prime over $7$ is nonscalar modulo every sufficiently large $p$, but its square is scalar. Its angular Frobenius is exactly the involution, which every faithful character evaluates as $-1$. Its complete local logarithm tends to $-\log(1+1/7)$; the smoothing tends to one on fixed powers and their tail is absolutely summable. Finally $2$ splits and omitting its rational Euler factor bounds the inert sum by $\log(\pi^2/8)$. This proves (11).

Since $m/t\ge2$ for even $m$, (9)–(11) give
$
 \frac{\log\prod_j|B_j|^{\mu(j)}}{t}\le\log p-b+
              \frac12\sum_{\substack{\ell\mid m\\\ell>2}}
                     \frac{\log\ell}{\ell-1}+o(1),\qquad
 b=\log\left(\frac{2\pi}{\sqrt7}\,2h_0\sqrt{2\pi e}\right)
                               -\log(7\pi^2/64)>0.                    \tag{12}
$
The factor $\sqrt2$ in the denominator gain from $m/t$ cancels the prime $2$ term in (9). For a simple strict check, $2h_0>1/8$ and $\sqrt{2\pi e}>4$ give more than $\pi/\sqrt7>7\pi^2/64$ inside the comparison. The negative local factor at the ramified rational prime is retained at full strength.

For either designated sign $\varepsilon$ there is a positive natural density subset on which the odd sum in (12) is less than $b$. To see this, first exclude divisibility of $p-\varepsilon$ by every odd prime up to a sufficiently large fixed $B_0$, choosing one compatible progression with the prescribed splitting modulo $7$ as above. Every additional odd prime leaves at least one allowed invertible residue. On this fixed progression the conditional mean of the tail above $B_0$ has upper limit
$
          \ll \sum_{\ell>B_0}\frac{\log\ell}{(\ell-1)^2}=o_{B_0}(1)
$
with absolute implied constant. Apply Brun–Titchmarsh with the fixed progression modulus multiplied by $\ell$ for $\ell\le X^{1/3}$, and divide by the prime number theorem in the initial progression. For large $X$ the uniform $\log(X/(M\ell))$ denominator is at least a fixed multiple of $\log X$ for that fixed $M$. Larger divisors contribute $O(\log X/X^{1/3})$ per prime. For natural density rather than lower density, finite truncations of this additive sum have limiting laws on the progression by Dirichlet's theorem. The same tail estimate beyond any further cutoff tends to zero in mean, so the full sum has a limiting law (or use independent Bernoulli divisibility at the remaining primes with probabilities $1/(\ell-1)$). Choose a continuity point between $b/2$ and $b$. The mean estimate and Markov's inequality give positive limiting mass below this point by the choice of $B_0$. Removing the zero-density analytic exceptions preserves natural density. Inequality (12), the positive-integer valuation bound, and the same wild control now prove (8), for instance with any $c_*'<b/2$ sufficiently close to $b/2$.


Sources: J. Thorner and A. Zaman, [An unconditional GLn large sieve](https://doi.org/10.1016/j.aim.2020.107529), Theorem 1.2. J. H. Silverman, [Heights and the specialization map for families of abelian varieties](https://doi.org/10.1515/crll.1983.342.197). H. Iwaniec, [Rosser's sieve](https://www.impan.pl/shop/publication/transaction/download/product/102606?download.pdf=), Theorem 1. For the CM curve of conductor $49$ and discriminant $-7$, see J. Coates, Y. Li, Y. Tian and S. Zhai, [Quadratic twists of elliptic curves](https://arxiv.org/abs/1312.3884).

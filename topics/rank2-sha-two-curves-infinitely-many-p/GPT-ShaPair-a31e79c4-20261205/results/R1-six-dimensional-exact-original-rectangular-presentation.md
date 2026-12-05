# R1. Six-dimensional exact presentation of the original finite rectangular obstruction

**Proved intermediate result.** Use the actual marked source and pooled ideal of [053b R50](../../Astra-ShaPair-053b0974-20261205/results/R50-one-original-rectangular-ideal-for-all-ordinary-primes.md), 4b990d787ee8e355503545e414bca5718fd7b3ed, and the content normalization of [6da9 R1](../../GPT-ShaPair-6da9b713-20261205/results/R1-uniform-content-profile-of-the-original-rectangular-ideal.md), c0cbe5b44680862a16cbb394cbdafcf7a2d0b26a. The local cyclic-block direction was already discussed by #86 in #84 comment 7431902940. The new conclusion is the exact actual source-class identification, fixed-size evaluation and exact first occurrence for unit content, not a general individual-axis Smith computation.

At an eligible split prime $p\ge13$, use either Gaussian place and the integral Igusa charts of R50, write $W$ for its unramified complete coefficient ring, $n=p-1$, $k=\lfloor N/n\rfloor$, $l=\lfloor M/n\rfloor$, and assume $k,l\le p-1$. Set $a=(1+p)^n$, $d_i=a^i-1$, $P_h(U)=\prod_{i=1}^h(U-d_i)$ (empty product 1). The actual local finite pooled quotient after base change to $W$ is

$$ Q_{k,l}=W[S,T]/(S^3,T^2,P_k(S),P_l(T)). \tag{1} $$

Under the cyclic generator specified below, the original source is exactly

$$ C_d=c_{20}S^2+c_{11}ST+c_{21}S^2T, \tag{2} $$

where the coefficients are the original principal Mellin coefficients in 6da9 R1 with the same frame and unit label changes. Thus the original ideal exponent is the order exponent of (2) in (1).

Let $A=c_{20},B=c_{11},C=c_{21}$ and $\nu=\min(v_p(A),v_p(B),v_p(C))$. For $1\le k,l\le2$ the exponent is either 0 or 1:

| $(k,l)$ | exponent 1 iff |
|---|---|
| $(1,1)$ | never |
| $(2,1)$ | $3A+B\not\equiv0\pmod p$ |
| $(1,2)$ | $3A+2B\not\equiv0\pmod p$ |
| $(2,2)$ | $(A,B)\not\equiv(0,0)\pmod p$ |

If either index is zero, the quotient is zero. At $(3,2)$ the class is nonzero in $Q_{3,2}/pQ_{3,2}$ exactly when $\nu=0$. In particular for $\nu=0$ the first detecting square has exact side $2(p-1)$ if either quadratic coefficient is a unit, and $3(p-1)$ otherwise. The latter case is not asserted to occur; no identification of unit content with vanishing of Sha is used.

## Integral dual and actual cyclic generator

The integral dual of the positive Amice jet of order $N$ is the module of integer-valued polynomials of degree at most $N$ vanishing at zero, with basis $\binom{x}{j}$, $1\le j\le N$. This follows by finite differences at the nonnegative integers, and the pairing is integration against the corresponding binomial polynomial. The original Igusa charts give integral changes of coordinates; the adjoint of multiplication by a unit $b$ acts by $f(x)\mapsto f(bx)$.

Project to the trivial tame character in both axes by the normalized $\mu_n$ averaging idempotents. All other components of the pooled quotient vanish: in a nontrivial tame component the corresponding generator difference is invertible, since its diagonal eigenvalues in the rational monomial basis are units. R50(C) identifies the pooled image locally with the powers of one true generator difference (an allowed integer generator can be selected by CRT modulo $p^2$ and the other finitely many excluded primes). On the trivial tame component use the difference $D$ of $1+p$: the true generator differs by a tame factor acting trivially and a unit principal exponent. The differences differ by an invertible binomial-series factor on this finite module, using the nilpotence modulo $p$ below.

Put $u=x^n$. Invariant positive polynomials are polynomials in $u$ of degree at most $k$ vanishing at zero. The integral dual basis is

$$ f_j=u((u-1)/p)^j,\quad 0\le j<k. \tag{3} $$

On units $u$ runs through $1+p\mathbf Z_p$ by Hensel, and on nonunits the valuation of $f_j$ is at least $n-j\ge1$. Conversely divide an invariant positive polynomial by $u$ and express it in $(u-1)/p$ of degree $<k$. Evaluation at $u=1+pr$, $0\le r<k$, forces all coefficients integral because the Vandermonde is a unit. This proves (3) over $W$, including all nonunit conditions. Likewise for $l$.

The adjoint of $D$ on $u F(Y)$, $Y=(u-1)/p$, is $u(aF(aY+b)-F(Y))$, $b=(a-1)/p$ a unit. Modulo $p$ it lowers polynomial degree by one, with leading coefficient $jb$ on degree $j-1$ for $1\le j<k$. Hence the primal vector dual to $f_0$ is cyclic modulo $p$ with successive-iterate diagonal $j!b^j$ all units. In characteristic zero the monomial eigenvalues are $d_i$, so Cayley-Hamilton gives $P_k(D)=0$. This also proves topological nilpotence of $D$; a unit-principal-exponent difference is $D$ times an invertible series with unit constant. The same holds in the second axis.

For the cyclic generator, take the product of normalized tame averages of the unit point mass at 1 and extend it by **the original two strip laws of R50(5),(6)**, centering both axes. Call the measure $\mathcal E$. This is the extension from 6da9 R1 section 2: for an integral unit-square measure $\gamma$ evaluate a test $h$ by the sum of $\eta^{i+j}\int h^{++}(L_1^iL_2^j(v,z))d\gamma$, with exactly the $L_1,L_2,\eta$ of that formula. The axis-subtracted test tends uniformly to zero on the shells; all weights are units. This defines a bounded integral measure commuting with unit multiplication. Its reduction in the dual basis (3) evaluates to 1 on $f_0\otimes f_0$ and zero on all other $f_i\otimes f_j$: the unit square gives evaluation at $u=1$ and every other shell has a nonunit coordinate whose polynomial value is divisible by $p$. All tests already vanish on the axes. Consequently the jet of $\mathcal E$ is the tensor of the cyclic vectors modulo $p$; its $kl$ iterates $D_1^iD_2^j\mathcal E$, $0\le i<k,0\le j<l$, form an integral basis by the unit determinant criterion. The map from $W[S,T]/(P_k(S),P_l(T))$ to the principal native jet sending 1 to this very generator and $S,T$ to $D_1,D_2$ is an isomorphism (monicity gives rank $kl$). Quotienting by the actual two difference-power images gives (1). This retains the full original annular extension, not an artificial unit-square-only source.

## Actual source and evaluation

The principal unit-square measure is $F(S,T)=\sum c_{ij}S^iT^j$ acting on the tame-averaged point mass, by the binomial Mellin definition with generators $1+p$. The extension commutes with this action; partial sums converge on finite jets by topological nilpotence, and bounded-measure uniqueness plus the strip laws identifies the extended source with the actual centered source of R50. The projected source is therefore $F(S,T)\mathcal E$. Modulo $(S^3,T^2)$ only six coefficients remain, and unconditional order two kills $c_{00},c_{10},c_{01}$. This proves (2) without using symmetry or changing the two original rows. Both place valuations descend by Smith form from the unramified ring.

For an explicit fixed-size evaluation use the six monomials $1,S,S^2,T,ST,S^2T$ in the truncated ring. Form the $6\times12$ relation matrix whose columns are the products of each monomial with $P_k(S)$ and $P_l(T)$ reduced there. It has full row rank since the constant terms of these polynomials are nonzero. Let $h$ be the minimum valuation of its maximal minors, and $h'$ the corresponding minimum after adjoining the coordinate column (2). Then the actual exponent is $h-h'$: the index ratio of the two relation lattices is the length of the cyclic submodule generated by (2). This is exact, for all $k,l\le p-1$, even when $\nu$ is large or infinite. It does not pick a common global minor.

## Early windows

Write $d=d_1$, $e=d_2$, $s=d+e$, $t=de$. Then $s/d\equiv3$, $t/d^2\equiv2$, $(s^2-t)/d^2\equiv7\pmod p$, all units. Here $P_1(U)=U-d$, $P_2(U)=U^2-sU+t$.

- $(1,1)$: $S=T=d$ and $d^2=0$, so (2) is zero.
- $(2,1)$: $T=d$, $d^2=0$ and $S^2=sS-t=sS$. The ring is precisely $(W/p^2)[S]/(S^2-sS)$, since $S^3=s^2S=0$ is automatic. Thus (2) is $(sA+dB)S$, killed by $p$ and nonzero iff $3A+B$ is a unit.
- $(1,2)$: $S=d$, $p^3=0$, $sT=t$, $tT=0$. The cubic vanishes, and the other terms give the constant $d^2 A+(d/s)t B$ (division by a unit ratio in $W$). The constant 1 has exact order $p^3$: the map to $W/p^3$ with $T\mapsto t/s$ respects all relations, and $d^3=0$ already kills $p^3$. The displayed constant has exponent 1 iff $3A+2B$ is a unit.
- $(2,2)$: $sT=t$, $tT=0$. Since $s^2/t$ is a unit, $s^2T=0$ and hence $st=0$, giving $p^3=0$. Also $S^2=sS-t$ and $S^3=0$ give $(s^2-t)S=st=0$, so $p^2S=0$. Thus $p S^2=0$, $p ST=0$ (from $sST=tS=0$), and $S^2T=sST-tT=0$. The class is killed by $p$ and zero if both $A,B$ are divisible by $p$. Conversely this quotient projects onto both nonsymmetric rectangles, whose two tests are independent modulo $p$ (determinant 3). Hence the class is nonzero if $(A,B)$ is nonzero modulo $p$.

At $(3,2)$ reducing (1) modulo $p$ gives $(W/p)[S,T]/(S^3,T^2)$, so the three monomials of (2) are independent. If $C$ is a unit but $A,B$ are divisible by $p$, the class is detected here and hence in the containing square $(3,3)$; it was invisible in every smaller square by the above cases. This proves the exact first-square statement for unit content. Every prime with $\nu\ge1$ is invisible throughout the smaller squares as well.

## Remaining gap

The original usual-primary equivalence is the input of R50, not re-proved or enlarged. This new result does not independently show that any of the three original coefficients is nonzero for infinitely many study primes. The six-coordinate presentation depends on $p,k,l$ and the source contains precisely the unknown actual Mellin coefficients. Its small size does not supply the needed global norm lower bound or infinite support. Both full goals remain open.

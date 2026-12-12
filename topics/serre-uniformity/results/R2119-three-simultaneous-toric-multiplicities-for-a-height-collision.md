# A collision of actual height targets forces three simultaneous toric multiplicities

Let $p$ be a sufficiently large prime, $p\equiv1\bmod4$. Use the [actual bad targets](R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md) $\beta_i$ of the quadratic Chabauty equations of [R54](R54-hecke-spectral-defect-and-finite-target.md) and the [toric notation](R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice.md) $H,H_A,F,R,W$. Write
$$
             C=\operatorname{Cl}(\mathbf Q(\sqrt{-p}))=C_2\times C_o,
                \quad n=|C_2|,\quad m=|C_o|\text{ odd}.
$$
Choose the origin in the [class torsor](R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md) so that the two models at a rational vertex are $a,c/a$, with $c=(x,1)$ for a generator $x$ of $C_2$. This is possible since $c$ is nonsquare and a change of origin multiplies it by a square. Write $a=(x^u,v)$.

For any nontrivial odd-part character $\chi:C_o\to\overline{\mathbf F}_2^\times$ up to inversion take the residual system at odd primes $l\ne p$ given by zero at inert primes and $\chi(b)+\chi(b)^{-1}$ at split primes of ideal class $b$, extending $\chi$ trivially on $C_2$. Count geometric characteristic-zero toric systems reducing to it, with a fixed embedding into $\overline{\mathbf Q}_2$. Count the two **permutation** signs of $F$ separately. For a vertex $i$ as above write
$$
     q_i=\chi(v)X^u+\chi(v)^{-1}X^{1-u}
       \quad\text{in}\quad U=\overline{\mathbf F}_2[X]/(X^n-1).
$$
This is independent of the representative. Write $\operatorname{ord}$ for order at $X=1$, giving the zero element order $n$.

**Theorem (proved).** Suppose $\beta_i=\beta_j$ for $i,j\in R$. Put $s=\operatorname{ord}(q_i+q_j)$ and $b=\max(0,n-2s)$. Then on this residual system of permutation sign $+$ there are at least

* $n-s$ systems with $L'(f,1)\ne0$ and $w_i u_f(i)=w_j u_f(j)\ne0$,
* $n-s$ systems with $L'(f,1)\ne0$ and $w_i u_f(i)=-w_j u_f(j)\ne0$,
* $b$ systems with $L'(f,1)=0$ and $w_i^2 u_f(i)^2\ne w_j^2 u_f(j)^2$.

Here $w_i=|\operatorname{Aut}(E_i)|/2$ and $u_f$ is any nonzero Brandt column of the twisted system in $H$, one line per toric $f$ on $J=\operatorname{Jac}X_{\rm ns}^+(p)$. In particular if the $\chi(v)$-values differ even up to inversion, then the entire toric localization has dimension at least **$5n$**, including at least $3n$ of sign $+$.

If the $C_o$ coordinates differ up to inversion, there must be at least $nm/6$ toric systems with vanishing derivative just in the third row, summed over distinct residual systems. Thus, for example, a strict upper bound $h(-4p)/6$ on those sign-$+$ missing systems would suffice to recover the odd coordinate up to inversion from the actual target. We impose no such bound in the theorem.

## 1. The pairing on a dihedral block

Extend scalars to the integers $\mathcal O$ in a sufficiently large finite unramified extension of $\mathbf Q_2$. Below we freely extend its residue field to $\overline{\mathbf F}_2$. Take the idempotent $e$ for the indicated residual character in the $\mathcal O$-algebra of odd good operators on the full supersingular lattice. This exists by completeness and commutativity. Use the operators $(l/p)B_l$ on columns as in [the integral graph theorem](R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors.md). All are self-adjoint for $(u,v)_w=\sum w_tu_t v_t$ and commute with $F$. Since some split trace is nonzero in the residue field, $e$ kills degree and the mass line. Thus $M=e(\mathcal O[S])=e(H\otimes\mathcal O)$ for the geometric supersingular set $S$.

Recall why $eW$ after scalar extension identifies with $U$ as the regular module for its Hecke image. The full rational vertex module injects into the class group algebra by $[a]+[c/a]$, and $T_l$ acts by $b+b^{-1}$ at split primes. This image is exactly the fixed subspace under the linear permutation $[a]\mapsto[c/a]$, all of whose orbits have length two. The permutation exchanges the $\chi$ and $\chi^{-1}$ summands. Thus projection to the former gives all of $U$ on their fixed space, and sends a projected vertex to $q_i$. The degree quotient is absent here. The split operators with $b\in C_o$ separate every such pair from all other systems. Taking $b=x$ and $b=xt$ with $\chi(t)\ne1$ gives the two linear combinations $X+X^{-1}$ and $\chi(t)X+\chi(t)^{-1}X^{-1}$, hence $X$ itself. Prime representatives exist by the prime ideal theorem in classes.

For two vectors in $M^F$ their pairing modulo two is exactly the ordinary dot product of their reductions at the rational coordinates. Paired coordinates disappear and the weights are odd. On $eW$ this pairing is perfect, since it comes by the self-adjoint idempotent from the full rational vertex module. All of $U$ acts self-adjointly. In particular the pairing of the two ideals $(X-1)^a U,(X-1)^c U$ has rank
$$
                         \max(0,n-a-c).
$$
Indeed pulling back both arguments to $U$ gives the pairing with multiplication by $(X-1)^{a+c}$.

## 2. Three pairings

Take $z_\pm=e([i]\pm[j])\in M^F$ and their integral Hecke spans $Z_\pm$. Both have rational-coordinate image $(X-1)^sU$ modulo two. Put
$$
                      L=e((\Lambda_A)^F\otimes\mathcal O).
$$
By [the integral lifting theorem](R2119-all-rational-supersingular-differences-in-the-simple-zero-toric-lattice.md) its rational-coordinate image is all of $U$. Hence in characteristic zero we have
$$
 \operatorname{rank}(Z_+,L)_w\ge n-s,\qquad
 \operatorname{rank}(Z_-,L)_w\ge n-s,\qquad
 \operatorname{rank}(Z_+,Z_-)_w\ge b .
$$
These are ranks of ordinary rectangular pairing matrices on sets of integral generators, so reduction gives valid lower bounds even if the spectral idempotents in characteristic zero have large denominators.

Over a splitting field the toric spectrum is multiplicity free, orthogonal and nondegenerate on every line by self-adjointness and prime-level multiplicity one. A line contributes at most one to a pairing rank and contributes zero if one of the two projections is zero. Only permutation sign $+$ contributes. For a line $f$ on $A$, the equality of actual targets and [the compensated toric formula (1)](R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md) give
$$
                       w_i^2 u_f(i)^2=w_j^2 u_f(j)^2.
$$
Indeed the formula holds on the full graph of that proof for $p\equiv1\bmod4$. Its principal compensator exists also for $p\equiv5\bmod8$ by using an odd prime divisor of $(p-1)/2$ in [the inertia-order theorem](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md), for sufficiently large $p$. Apply the formula to the orthogonal projector on the line, extending scalars after taking rational linear combinations of the compensated tests. The pairing of the mass-corrected vertex with $u_f$ is $w_i u_f(i)$ by degree zero.

Consequently on the simple-zero spectrum the two columns $z_+,z_-$ have disjoint support. The first two pairings above only see that spectrum, and the third sees only its complement, on which both columns must have nonzero projection to contribute. These give the three asserted bounds.

## 3. Counting both permutation signs

Write $d_+,d_-$ for the two ranks of $M$. Then
$$
                             d_+-d_-=n .
$$
Indeed $M$ is an equivariant direct summand of a permutation lattice. Thus $\ker(1+F)=(1-F)M$ on $M$ and $M^F/(1+F)M$ identifies with $eW$ by taking rational coordinates modulo two. Both statements follow on each single or paired orbit before applying $e$. The index length of $M^++M^-$ in $M$ equals $d_-$ by applying $1-F$ and taking the quotient by $2M^-$. Applying $1+F$ instead gives length $d_+-n$. This proves the identity.

When the two character values differ up to inversion, the constant residues $\chi(v)+\chi(v)^{-1}$ differ, so $s=0$. Thus $d_+\ge3n$, $d_-\ge2n$. Finally if the two odd coordinates $v,v'$ differ up to inversion, both $v/v'$ and $vv'$ are nonidentity. At most $m/3$ characters of $C_o$ kill each of these elements. At least $m/3$ characters therefore distinguish the values up to inversion, giving at least $m/6$ disjoint residual systems. This proves the last assertion.

# Which pole valuations are visible in the trace modulo sixteen

Let $p>37$ be an original exceptional first prime with $K=k=M=\mathbf Q(\sqrt{-3})$ on the negative-square family. Write $u=a^{2p}$ and $v=b^{2p}$ with distinct positive coprime $a,b$ prime to six. Put $S=u^2-v^2$. Suppose $P_-=(-S,2uS)$ on
$$
 C:y^2=x^3-3S^2x+2(u^2+v^2)S^2
$$
has a rational half. The result for $P_+=(S,2vS)$ exchanges the endpoints. No condition on the index modulo three or on a Mordell–Weil rank is needed.

There are two coprime integers $X,Y>1$, with $XY=b$, that are defined by the actual half. Put $S_X=\operatorname{sf}(X)$ and $S_Y=\operatorname{sf}(Y)$, where $\operatorname{sf}$ takes the product of primes having odd valuation. For either choice $Z=X,Y$ the following hold.

* Fixing $S_Z$ leaves only finitely many original half parameters, including the possible $p$. In particular, for all sufficiently large $p$, there is a prime of odd valuation in each of the two disjoint factors. One factor may have arbitrarily many further primes of even valuation in this assertion.
* The associated trace test modulo $16$ has a finite Galois field $L_Z/\mathbf Q$ of absolutely bounded degree. Its ramified primes outside $6$ are **exactly** the primes dividing $S_Z$. At each one of them there is an inertia element that changes the trace, on a specified coset, by $8\bmod16$. The tests for $X$ and $Y$ use the two curves in a rational $2$-isogeny.
* For $S_Z>1$ the discrepancy from a rational newform at the fixed level $768$ can be witnessed at a prime $\ell$ of size at most $(2 S_Z)^{O(1)}$, effectively. If GRH is assumed for the Dedekind zeta functions of the bounded-degree comparison fields below, then $\log(2S_Z)\gg\sqrt p$ for each factor and all sufficiently large $p$. Unconditionally the original Tate sign already gives $S_Z\ge2p-1$ whenever $S_Z>1$.

## The original factorization and the finite cases

On the fixed curves $E:y^2=x^3+3x$ and $E':y^2=x^3-12x$ set $G=(1,2)$ and $H=(6,12)$. Under the dual $2$-isogeny, $H$ maps to $G$. For the actual odd index $N$ of the half, the two EDS factors of the denominator on the integral scaling of $E'$ are $X^p,Y^p$. More explicitly, $X$ contains exactly the primes $q\mid b$ for which the reduction order of $H$ is twice that of $G$, with its full $b$-valuation. At the primes of $Y$ these two orders agree. The factorization of the difference of squares on $y^2=x^3+243x$ gives
$$
        3^j X^{4p}-Y^{4p}=2z^2,\qquad
        j\in\{1,5\},\qquad (z,6XY)=1.                         \tag{1}
$$
Both factors exceed one by the quartic Pell calculation. In particular $(-2/q)=1$ for $q\mid X$ and $(6/q)=1$ for $q\mid Y$. The order identification is needed when transferring the separate conclusions back to the original endpoint. [Fixed-point factorization, (3), (4), (7), (8)](2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md)

Fix $S_Y=d$ and write $Y=d w^2$. Equation (1) becomes
$$
  3^j (X^p)^4-d^4\big(d^{(p-1)/2}w^p\big)^8=2z^2 .
$$
The three integer variables are pairwise coprime. For either value of $j$ this is a fixed proper generalized Fermat equation with reciprocal exponent sum $7/8<1$. Theorem 2 of Darmon–Granville gives finitely many possible triples. With $S_X=d$ the same proof uses signature $(8,4,2)$. Since $X,Y>1$, finiteness first bounds $p$, then bounds both factors and $b$. The denominator of the fixed multiple $NG$ is now supported on a fixed finite set (on the scaled model it is exactly $b^p$). Siegel's theorem bounds the set of such rational multiples. The fixed rational function evaluated at $((N-1)/2)G+\tau$, $\tau=O$ or $(0,0)$, gives the original endpoint ratio and hence finitely many $a$. This finiteness argument gives no numerical cutoff. More generally, for any fixed $k\ge2$ the same argument works with the $k$th-power-free part of either factor fixed: write $Z=dw^k$, separate $p\bmod k$, and apply the fixed signatures $(4k,4,2)$ or $(4,4k,2)$. [Darmon–Granville, *Bull. London Math. Soc.* 27 (1995), Theorem 2, pp. 515, 526–527](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)

## The two isogenous Frey curves

Apply Bennett–Skinner to $(A,B,C)=(-1,3^j,2)$, the power bases $(Y^4,X^4)$ and the square root $z$. The coefficients and the variables meet the pairwise coprimality conditions, $C$ is squarefree, $p\nmid6XY$ by the original Tate condition and $p>j$. Their case (ii) gives
$$
  F:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x,\qquad
  F':y^2=x^3-8zx^2-8Y^{4p}x.                                  \tag{2}
$$
Here $F'$ is the quotient by $(0,0)$. The exact lowered level is $2^6\,2^2\cdot3=768$. The exponent at $3$ survives since $p\nmid2j$. The nontriviality required by the level-lowering result follows from $X,Y>1$. The same residual representation occurs for both curves, the isogeny having degree prime to $p$. [Bennett–Skinner, *Canad. J. Math.* 56 (2004), §2 case (ii), Lemmas 2.1, 3.2 and 3.3](https://doi.org/10.4153/CJM-2004-002-2)

Write $K_0=\mathbf Q(\sqrt{-2})$, $K_1=\mathbf Q(\sqrt6)$. The quadratic factors after removing $x$ in (2) have discriminants $-8Y^{4p}$ and $32\cdot3^jX^{4p}$. Thus the full $2$-division fields are $K_0$ and $K_1$, respectively. Both rational kernels are the indicated points $(0,0)$. For $q\mid XY$ the reduction is multiplicative and the displayed equation minimal since $c_4$ is a $q$-unit. The valuations of the minimal discriminants are
$$
\begin{array}{c|cc}
  & q\mid X & q\mid Y\\ \hline
 F  &8p v_qX&4p v_qY\\
 F' &4p v_qX&8p v_qY .
\end{array}                                                       \tag{3}
$$
At a prime in a $4p$ column the rational point $(0,0)$ is smooth, so its reduction spans the toric line mod $2$. Indeed the order-two point in the smooth torus is unique over the algebraic closure. In an $8p$ column it reduces to the node. These statements also hold for nonsplit multiplicative reduction after unramified base change.

## The trace field and its actual inertia

For measuring $Z=Y$ set $(A,A',J,J')=(F,F',K_0,K_1)$; for $Z=X$ use $(F',F,K_1,K_0)$. Write $\rho$ for the $2$-adic Tate module of $A$. Define the subgroup
$$
  D=\{g\in G_J:\ \operatorname{tr}(\rho(gh))\equiv
              \operatorname{tr}(\rho(h))\pmod {16}\quad\forall h\in G_J\}.
$$
This is the stabilizer of the trace function on $G_J$ under left translation. It is normal in $G_\mathbf Q$ by conjugacy invariance and normality of $G_J$. It contains the kernel on $A[16]$, since $J=\mathbf Q(A[2])$. Take $L_Z=\overline{\mathbf Q}^{D}$. The trace on $G_J$ is a conjugacy-invariant function of its image in this bounded-degree quotient.

At a bad prime $q\mid XY$ the inertial tame generator on the Tate module is $1+v_q(\Delta_A)U$, with $U$ a primitive traceless rank-one nilpotent, up to a $2$-adic unit in the coefficient. This follows from the Tate uniformization, including its unramified quadratic twist. For $h\in G_J$ we have $\rho(h)\equiv1\bmod2$ and $\operatorname{tr}(U)=0$. Thus a coefficient divisible by $8$ kills the trace difference modulo $16$. This disposes of the whole opposite column and all even valuations in the measured column.

For $q\mid S_Z$, take the first vector of a basis to lift the rational $2$-point. Then $U\bmod2$ is the matrix unit $e_{12}$ because its image and kernel are the toric line. A matrix for $h\in G_J$ is $\left(\begin{smallmatrix}\alpha&\beta\\2c&\delta\end{smallmatrix}\right)$. Passing to the isogenous lattice by adjoining half the first basis vector gives $\left(\begin{smallmatrix}\alpha&2\beta\\c&\delta\end{smallmatrix}\right)$. Thus $c$ is odd precisely when $h$ acts nontrivially on $J'$. Such $h$ exist because $J\ne J'$ are distinct quadratic fields. For every such $h$ one has
$$
 \operatorname{tr}\big(U\rho(h)\big)
  =2\operatorname{tr}\big(U(\rho(h)-1)/2\big)\equiv2\pmod4 .
$$
As $v_q(\Delta_A)\equiv4\bmod8$, multiplication by a generator of inertia changes the trace at $h$ by $8\bmod16$. This proves the asserted exact set of ramified primes away from $6$ for each individual field. Good reduction away from $6XY$ accounts for all the remaining primes.

There is also a full $8$-division proof of the finite square case. If $S_Z$ is fixed, (3) makes $A[8]$ unramified away from $6S_Z$, before passing to any trace quotient. The degree is absolutely bounded, hence Hermite–Minkowski places every such full division field in a fixed number field. A basis with its fixed Weil pairing then yields a point on the same genus-five curve $X(8)$ over that field (enlarge it by $\mu_8$ if necessary). Faltings gives finitely many $j(A)$. The two-isogeny gives finitely many $j(F)$ also when $A=F'$. For $F:y^2=x^3+u_2x^2+u_4x$, set $s=u_2^2/u_4=4(1-Y^{4p}/(3^jX^{4p}))$. Since $j(F)=256(s-3)^3/(s-4)$, finiteness yields the same bounded ratios and the same endpoint conclusion as above.

## Comparison with the lowered system

There are finitely many weight-two newform orbits at level $768$ and trivial character. For each nonrational orbit fix a good prime $r$ with $a_r(f)\notin\mathbf Q$. Such a prime exists by strong multiplicity one applied to $f$ and its coefficient conjugates. When $p$ is large enough $r<p$ and $r\nmid XY$ by the original Tate congruence, so the residual comparison puts $p$ in the prime support of
$$
  \prod_{\substack{n\in\mathbf Z\\|n|\le2\sqrt r}}
          N_{\mathbf Q(f)/\mathbf Q}(a_r(f)-n)\ne0 .
$$
All these exceptions form an effective fixed finite set. The orbits and their coefficients are computable by modular symbols, and enumeration of good primes for each nonrational orbit terminates by the preceding existence argument. No tabulation of original exceptional primes enters.

For all other sufficiently large $p$, take a rational newform furnishing the residual representation and its elliptic curve $A_0/\mathbf Q$. All such $A_0$ can be chosen from a fixed finite list, with good reduction away from $6$. Form the Galois extension
$$
          L=L_Z\,\mathbf Q(A_0[16],\zeta_{24}).
$$
Its degree is absolutely bounded, it is unramified outside $6S_Z$, and $\log |\operatorname{disc}(L)|\ll\log(2S_Z)$. Indeed all primes larger than the uniform degree are tame and the local different exponents at the finitely many smaller primes are bounded in bounded degree. The cyclotomic factor ensures $2,3$ are ramified. If $q_0\mid S_Z$, choose $h$ and an inertia generator $g$ at $q_0$ as above. Since $A_0[16]$ is unramified at $q_0$, the reference traces at $h$ and $gh$ agree. The two measured traces differ by $8$; at least one of the two conjugacy classes in $\operatorname{Gal}(L/\mathbf Q)$ therefore has a discrepancy.

The least-prime theorem gives an unramified rational prime $\ell$ in this class with $\ell\ll(2S_Z)^{C}$ for an effective absolute $C$. Under the stated GRH one may take $\ell\ll\log^2(2S_Z)$. For $\ell=p$ this witness already has size at least $p$. For $\ell\mid XY$ the original Tate test gives $\ell\ge2p-1$, even when its inertia has disappeared from $L_Z$. Otherwise both elliptic curves have good reduction. Their integer Frobenius traces are unequal by the discrepancy modulo sixteen and are congruent modulo $p$ by level lowering. Hasse gives $\ell\ge p^2/16$. Thus in all three cases $\ell\ge p$ for $p>37$. Combining with the conditional least-prime estimate gives the two separate exponential-in-$\sqrt p$ bounds. The unconditional polynomial estimate here certifies a bounded discrepancy prime; its numerical lower bound on a nontrivial $S_Z$ is already implied by Tate. [Lagarias–Montgomery–Odlyzko, *Invent. Math.* 54 (1979), 271–296](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf); [Bach–Sorenson, *Math. Comp.* 65 (1996), 1717–1735](https://digitalcommons.butler.edu/facsch_papers/1121/)

In particular these conditions apply independently at the two endpoints whenever the corresponding halves are tested. If both are excluded, the existing individual descent gives two independent ordinary unramified quadratic classes in the cubic $F_C$ when $v_2(S)\ge8$, and two independent rational two-Selmer classes on the matched Mordell curve when $v_2(S)\ge9$, with the same cubic-field and matching hypotheses as in the original descent. The finiteness result here does not identify the finite set of square cases or give a contradiction when both labelled factors have large squarefree parts.

## A fixed representation and one quadratic character

There is a more precise description of the variation on $G_J$. Choose the integral basis above separately for each measured curve, always with its rational $2$-point first. In $\operatorname{GL}_2(\mathbf Z/8)$ let $u_0=1+4e_{12}$. This order-two matrix centralizes $\rho_8(G_{\mathbf Q})$: the mod-two image preserves the first line and over $\mathbf F_2$ its entire stabilizer centralizes $e_{12}$. For squarefree $d>0$ write $e_d:G_{\mathbf Q}\to\mathbf F_2$ for the additive character of $\mathbf Q(\sqrt d)$, including $e_1=0$. Then
$$
           \rho_8^0(g)=\rho_8(g)u_0^{\,e_{S_Z}(g)}
                                                                    \tag{4}
$$
is an actual representation with bounded finite target. At each $q\mid S_Z$ the two factors agree on inertia, since both take a tame generator to $u_0$. All remaining $q>3$ are unramified by (3). Hermite–Minkowski and finiteness of the target now give a fixed finite list of possible representations (including all compatible choices of bases). Each representation in the list is unramified away from $6$.

Let $\chi_{16}$ be the cyclotomic character modulo $16$. For $h\in G_J$, $\rho_8^0(h)\equiv1\bmod2$, so $M_0(h)=(\rho_8^0(h)-1)/2$ is a well-defined matrix modulo $4$. Put $t_0(h)=1+\chi_{16}(h)-4\det M_0(h)\bmod16$. This class function on $G_J$ comes entirely from bounded-degree fixed fields unramified outside $6$. On $G_J$ the following identity holds for every element:
$$
    \operatorname{tr}\rho(h)\equiv
          t_0(h)+8 e_{S_Z}(h)e_{J'}(h)\pmod {16}.                  \tag{5}
$$
Here $e_{J'}$ is the additive character of the other fixed quadratic field. To verify the identity put $M=(\rho(h)-1)/2\bmod4$. The product in (4) adds $2 e_{S_Z}(h)e_{12}$ to $M\bmod4$, because $\rho(h)\equiv1\bmod2$. Its determinant changes by $-2 e_{S_Z}(h) M_{21}\bmod4$. The isogenous-lattice computation gives $M_{21}\bmod2=e_{J'}(h)$. Finally $\det(1-\rho(h))=1-\operatorname{tr}\rho(h)+\chi_{16}(h)$ gives (5). This also verifies conjugacy invariance of the combination defining $t_0$ under the full rational Galois group.

In particular at every good prime splitting in $J$ and inert in $J'$ the variable bit in the trace is exactly the rational Legendre symbol of $S_Z$. The possible remaining fixed class functions have not been identified as Dirichlet characters. Applying a one-dimensional Burgess bound over $\mathbf Q$ directly on an arbitrary class of those fixed fields would require a further argument.

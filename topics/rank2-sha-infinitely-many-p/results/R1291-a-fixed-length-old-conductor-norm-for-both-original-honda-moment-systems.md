# R1291. A single fixed-length old-conductor norm for both actual Honda moment systems

**Proved.** A single fixed cyclic subgroup gives an exact, fixed-length norm for both original Honda moment systems on a positive-density set of inert primes. Its trace annihilates every translated norm displacement occurring in the formula. The remaining normalized sum is the original moment, whose required nonvanishing remains open.

Let $K=\mathbf Q(\sqrt{-7})$, $E=E_1$ be the CM curve, $\mathfrak f=(2024\sqrt{-7})$, and $F=K(E[\mathfrak f])$. Write $\Phi=\Phi_+$ or $\Phi_-$ in the original normalized physical marking, and $\mathscr T$ for the entire set of 992 nontorsion points in the divisor of the normalized squared Jacobi quotient on $E$ in R1281. Their multiplicities $m_T$ are $+2,-2$. In the relative first-shell calculation let $T^\circ$ be the unique prime-to-$p$ torsion lift of $\bar T$ and let
$$
 \mathcal N^\circ(Y)=\prod_{T\in\mathscr T}\Phi(Y+T^\circ)^{m_T},
 \qquad \mathcal J^\circ(Y)=\Phi(Y)^{-8}\mathcal N^\circ(Y).
$$
All equalities in the relative variable use the actual old level structure and its étale lifts, including the lifts of $T^\circ$. These products and the two actual moments $J_{\pm,k}$ are those of [the relative collision calculation](R1287-the-two-relative-jacobi-collision-pairs-and-the-actual-honda-moment-identity.md) and [R1277](R1277-the-honda-corank-rows-as-complete-systems-of-coleman-logarithmic-moments.md). The central data and their nontorsion assertion are proved in [R1276](R1276-the-reciprocal-original-jacobi-sections-and-all-their-nontorsion-zeros.md) and [R1281](R1281-the-original-jacobi-quotient-its-ordered-tame-boundaries-and-the-exact-norm-defect.md).

Fix $\ell=11$ and one of the two split primes $\lambda\mid11$ of $K$. There exist a fixed integer $C\ge1$, fixed nonzero $U_T\in E[\lambda^C]$ for all $T\in\mathscr T$, and a positive-density Chebotarev set of **rational primes inert in $K$**, with an embedding of the algebraic data at each, for which one cyclic group of order $11^C$ has the following properties. It fixes all the original level. Its generator $b_p$ acts by $T^\circ\mapsto T^\circ+U_T$, fixes $U_T$, and is an actual Galois action on the prime-to-$p$ torsion marks. On the whole marked base disk one has
$$
 \prod_{j=0}^{11^C-1}(\mathcal N^\circ)^{b_p^j}=1,\qquad
 \prod_{j=0}^{11^C-1}(\mathcal J^\circ)^{b_p^j}=\Phi^{-8\cdot11^C}.
 \tag{1}
$$
Here and below the conjugate means the rational product formed after the indicated action on its algebraic markings. In particular every original moment is exactly
$$
 8J_{\pm,k}=-\frac1{11^C}
   \sum_{j=0}^{11^C-1}\mathfrak M_{\pm,k}
       \bigl(m_{(\mathcal J^\circ)^{b_p^j}}\bigr).
 \tag{2}
$$
The length and the translating points are common to the two signs and all the moments. The moment and any transcendental period in it are evaluated at the original $p$-adic embedding after forming each conjugate rational product. A global field automorphism need not act continuously on those periods.

## A simultaneous nonzero one-sided Kummer displacement

Choose a finite Galois extension $L/\mathbf Q$ containing $F$, all actual points in $\mathscr T$ and the finite coefficients of the central markings. Enlarge $\mathscr T$ to its finite Galois orbit for this paragraph if necessary. The elliptic curve is defined over $\mathbf Q$, and every endomorphism by $\mathcal O_K$ is defined over $L$. Choose an actual complex conjugation $c\in G_{\mathbf Q}$. It interchanges the $\lambda,\bar\lambda$ components of $T_\ell E$, both free of rank one over $\mathbf Z_\ell$.

Let $H=\mathrm{Gal}(L(E[\ell^\infty])/L)$. Its image in the split Cartan is open. For this curve this follows directly from the original Hecke character of conductor $(\sqrt{-7})$: principal ideals $(a)$ with $a\equiv1\bmod\mathfrak f$ act by $a$ on prime-to-characteristic torsion. Chinese remaindering away from $\mathfrak f$, and congruence $1$ at the fixed $\ell$-part of $\mathfrak f$, give an open split Cartan over $F$ at every finite $\ell$-power level and on taking the inverse limit. Passing from $F$ to the fixed finite $L$ preserves openness. This is the CM reciprocity normalization of the [two original signed divisors](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md).

For each $T$, choose compatible points $[\ell^n]^{-1}T$. Restriction of the simultaneous Kummer cocycles to $G_{L(E[\ell^\infty])}$ is a homomorphism to $(T_\ell E)^{\mathscr T}$ independent of the choices. Its image $N$ is compact, hence a closed $\mathbf Z_\ell$-submodule. For every $T$, the projection of $N$ to its $T,\lambda$ coordinate is nonzero. To see this, the ordinary Kummer map embeds $E(L)\otimes\mathbf Q_\ell$ into $H^1(G_L,V_\ell E)$ by the finite Kummer sequences and finite generation of $E(L)$. The $\lambda$ projection $e_\lambda T$ in the source is nonzero: the source is obtained from the $K$-space $E(L)\otimes\mathbf Q$ by the two embeddings in $\mathbf Q_\ell$, and every $T$ has infinite order. If the restricted class were zero it would inflate from $H^1(H,V_\lambda E)$ by inflation-restriction. This group vanishes. Namely choose a central $h\in H$ with $\lambda$ scalar $u\ne1$; commuting $h$ with any group element in the cocycle identity shows that $(u-1)$ annihilates cohomology, and $u-1$ is invertible over $\mathbf Q_\ell$.

The span $N_{\mathbf Q}=N\otimes\mathbf Q_\ell$ is stable under $H$ acting on the vector coordinates, because conjugation of a restricted Kummer homomorphism cancels the affine translation part. Choose a Cartan element with distinct two scalars. Polynomial interpolation between them gives $e_\lambda N_{\mathbf Q}\subset N_{\mathbf Q}$. In this one-sided space the kernel of each $T$ coordinate is proper. The finite union of these kernels cannot cover a vector space over $\mathbf Q_\ell$. Choose a vector outside their union and multiply by a power of $\ell$ to put it in $N$. Lift this vector to a genuine $\tau\in G_{L(E[\ell^\infty])}$. Its Kummer displacement at every $T$ has zero $\bar\lambda$ coordinate and nonzero $\lambda$ coordinate, of valuation $t_T$. Fix
$$ C=1+\max_T t_T,\qquad g=\tau c. $$
The element $g^2=\tau(c\tau c)$ fixes $L$ and $E[\ell^\infty]$. In its Kummer action at $T$, the second factor contributes only in the $\bar\lambda$ coordinate since $c$ interchanges the two coordinates and sends $T$ to a label in the chosen finite set. Thus the $\lambda$ coordinate of $g^2$ at depth $\ell^C$ is a fixed point $U_T$ of order exactly $\ell^{C-t_T}$. The cocycle at this depth respects addition of rational labels. In particular on the original set it respects inversion and two-torsion translations, whose extra Kummer values are zero.

## The rational study primes and a bounded-order torsion automorphism

Take the finite normal extension over $\mathbf Q$ generated by $L$, $E[\ell^{C+1}]$, and all the $\ell^{C+1}$ division points of the finite set of labels just used. Chebotarev applied to the conjugacy class of $g$ gives positive natural density, after the fixed finite exclusions. At each such rational prime choose a place realizing $g$ itself in this quotient. The prime is inert in $K$. Its squared Frobenius fixes $L$ and all $\ell^{C+1}$-torsion. On the supersingular special fiber of this rational CM curve Frobenius squared is $[-p]$ by its elliptic Frobenius polynomial $X^2+p$. Consequently $e=v_\ell(p+1)\ge C+1$, all $\bar T$ are defined over $\mathbf F_{p^2}$, and $\mathbf F_{p^2}$-rational points are killed by $p+1$. Uniqueness of étale lifting puts $T^\circ$ in $E[p+1]$.

Set $D_p=F(E[p+1])$. On $(\mathcal O_K/(p+1))^\times$ specify the $\lambda$ component
$$
 1-(p+1)/\ell^C\bmod\lambda^e
$$
and specify $1$ at all other primes. The displayed scalar is $1\bmod\lambda$, since $e>C$. It thus agrees with the identity at the common part of the old conductor, whose $\lambda$ exponent is exactly one. The Chinese remainder theorem gives a representative congruent to $1\bmod\mathfrak f$. The CM reciprocity just used realizes this residue as an automorphism $b_p$ of $D_p/F$ (one can choose a representative generating a principal ideal prime to the finite bad levels). Its order is $\ell^C$: at the designated odd split prime the valuation of the scalar minus $1$ is precisely $e-C$, and every other component is the identity.

To identify the shift, choose $Q$ with $[\ell^C]Q=T$ and reduce at the specified place. The $\lambda$ projection of $(g^2-1)Q$ is $U_T$. On the special fiber the same point is the $\lambda$ projection of $[-(p+1)]\bar Q$, namely the $\lambda$ component of $[-(p+1)/\ell^C]\bar T$. This projection is defined on the tame torsion of the special fiber, and the result lies in $E[\lambda^C]$. The last expression is exactly the reduction of $(b_p-1)T^\circ$. Prime-to-$p$ points lift uniquely, proving the identity with the fixed $U_T$ in characteristic zero. Also $b_p$ fixes $U_T$ if $e-C\ge C$. We can and do impose this last inequality by including $E[\ell^{2C+1}]$ in the same finite Chebotarev extension instead of merely $E[\ell^{C+1}]$. The element $g^2$ fixes the entire torsion there. We then have $(b_p^j-1)T^\circ=jU_T$ for every integer $j$.

For comparison the full extension $D_p/F$ also has degree prime to $p$. Its group embeds in $(\mathcal O_K/(p+1))^\times$. Each underlying rational prime $v\mid p+1$ satisfies $v\le(p+1)/2$ since $p+1$ is even and composite for odd $p>3$. The Cartan-unit orders have prime factors dividing $v(v-1)(v+1)$ at split or inert primes and $v(v-1)$ at ramified primes. Each of $v,v-1,v+1$ is strictly less than $p$ for $p>3$. This proves the stated prime-to-$p$ degree irrespective of any extra fixed bad level.

## Primitive old norm and the exact original moments

Let $H_\lambda=E[\lambda]$, a group of odd order eleven, with its actual old marking. The original normalized unit satisfies
$$ \prod_{Q\in H_\lambda}\Phi(Z+Q)=1. \tag{3} $$
Indeed addition of $H_\lambda$ varies only the $\lambda$-coordinate in the old primitive set. In each fiber the other coordinates stay fixed, and the signed multiplicities in that coordinate are the nontrivial quadratic character on $\mathbf F_{11}^\times$, extended by zero at zero. Their sum is zero for either sign. Thus the divisor of the product is zero. At $Z=O$ none of these $11$ points is an old primitive pole or zero. Its value is $\Phi(O)\prod_{Q\bmod\{\pm1\},\,Q\ne0}\Phi(Q)\Phi(-Q)=1$ using $\Phi(O)=1$ and $\Phi(-Q)=\Phi(Q)^{-1}$. This determines the constant without a square-root choice.

The same identity holds on the whole marked deformation disk. The finite group $H_\lambda$, the old marked points and their additive incidences lift étale, and the fiberwise divisor calculation and the evaluation at the zero section are unchanged. No split CM endomorphism on the generic deformation has been used. Likewise $b_p^jT^\circ=T^\circ+jU_T$ lifts as an identity of torsion sections.

For a single actual $T$, the cyclic subgroup generated by the nonzero $U_T\in E[\lambda^C]$ contains $H_\lambda$, since $E[\lambda^C]$ is cyclic (the prime is split). The product of $\Phi(Y+T^\circ+jU_T)$ over $0\le j<\ell^C$ therefore splits into full $H_\lambda$ cosets, with a common integer multiplicity. Equation (3) gives one on every coset. Raising to the actual $m_T$ and multiplying proves the first equality of (1). Since $b_p$ fixes $\Phi$, the second follows. Each conjugate product is individually norm-compatible along $[-p]$: every conjugated torsion mark has order dividing $p+1$ and is fixed by $[-p]$, and the original $\Phi$ has its exact norm identity. Taking the physical invariant logarithmic derivative on the fibers at $Y=0$ in (1) gives the identical sum of bounded Hodge coefficients. Applying the same tame projections and the same linear Coleman functional with unit tangents in $t,1-t$ as in R1277 proves (2), including all endpoint terms. This determines a single genuine joint trace; its nonvanishing at the low logarithmic orders forced by an infinite usual primary group remains open.

## The trace of every positive displacement derivative

There is a corresponding exact identity for the nonzero mixed-period functions of the division tower. On the fixed central CM fiber put $\eta_T=T-T^\circ$. For all sufficiently small $a$ and each $j$ form the rational-analytic product
$$
 D_j(Y,a)=\prod_{T\in\mathscr T}
 \left(\frac{\Phi(Y+T^\circ+jU_T+\exp_E(a\log_E\eta_T))}
 {\Phi(Y+T^\circ+jU_T)}\right)^{m_T}.
$$
One has $\prod_{j=0}^{11^C-1} D_j(Y,a)=1$. Indeed for each fixed $T$, both products over $j$ split into complete cosets of $E[\lambda]$ and (3) applies for every translated argument $Y$. On the central fiber the expression at $j=0$ is the actual interpolated norm displacement; substituting $a=(-p)^{hn}$ gives the actual norm tower, since $[-p]$ fixes every $T^\circ$ here. The first logarithmic derivative in $a$ at zero is $V_p(Y)$ for $j=0$. At general $j$ the same elliptic logarithms occur in the coefficients, while $T^\circ$ in the argument of the original $D\log\Phi$ is replaced by $T^\circ+jU_T$. The sum of these derivatives is zero as a function of $Y$. The same argument kills every higher positive logarithmic derivative. This is a statement about keeping the same displacements while translating the arguments. It uses no action of $b_p$ on an elliptic logarithm. Thus the prior nonzero division-point values of the interpolated norm displacement lie in a family whose complete cyclic sum vanishes, whereas the zeroth-order products in (1) retain the original source.

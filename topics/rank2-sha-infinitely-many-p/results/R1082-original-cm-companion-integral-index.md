# R1082：指定Gaussian伴随与原全局椭圆单位的精确整指标

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

原CM线和指定伴随是同一完整Robert单位系统上的两个实际特化。这里把非零中心值变成指定整H¹线上的有限非零指标，并证明它等于H²长度；尚未给该指标在无穷p上的上界。只用适用于惰p的JLK非等变主猜想Th5.2。

Keep $I=\mathbf Q(i)$, $E=E_{137}$, $\mathfrak f=(1+i)^3(137)$, $\psi$, and the prime $p$ of the [specified companion theorem](R1082-canonical-cm-density-one-nonvanishing.md). We take $p>137$ on its proven relative-density-one set. Set $\mathcal O=\mathbf Z_{p^2}$, $m=p+1$, $h=\psi\eta_p$, $g=\theta(h)$, and use the distinguished embedding giving $\bar\rho_g=E[p]$. Work over $I$ throughout. For a continuous $\mathcal O^\times$-character, brackets denote its Teichmüller part and angle brackets its principal-unit part. For the covariant CM Tate character write
$$
 T_0=\mathcal O(\psi_p),\quad
 \rho=\langle\bar\psi_p/\psi_p\rangle,\quad
 T_1=T_0(\rho)=\mathcal O(\bar\psi_p\eta_p^{-1}).
$$
This orientation makes $T_1=V(h)(1)_{\mathcal O}$ in Kato's cohomological convention, namely the dual of the $h_p$ line tensored by $\mathbf Z_p(1)$. The lattice is specified by these scalar characters. No modular parametrization lattice or comparison-period unit is presumed.

Let $s$ be the usual rational $p^\infty$-Selmer corank of $E$ over $\mathbf Q$. There is an actual nonzero smoothed elliptic-unit class
$$
 z_1\in H^1(G_{I,S},T_1),\qquad S=\{v:v\mid 2\cdot137p\},
$$
and the following equalities and bounds hold for the lattice just specified:
$$
\begin{split}
&H^1(G_{I,S},T_1)\simeq\mathcal O,\qquad H^2(G_{I,S},T_1)\ \text{finite},\\
&v_p\bigl([z_1]_{\rm line}\bigr)=\operatorname{length}_{\mathcal O}H^2(G_{I,S},T_1),\\
&\dim_{\mathbf F_{p^2}}H^2(G_{I,S},T_1)/p
=\dim_{\mathbf F_{p^2}}H^2(G_{I,S},T_0)/p\ \ge s-1 .
\end{split}
$$
The valuation on a free line means the valuation of its coordinate in any integral basis. In particular $z_1\in p^{s-1}H^1(G_{I,S},T_1)$. Rank at least two already gives one factor of $p$. A bound of two on the displayed dimension, or on the length, would suffice for finiteness of the usual $\Sha(E/\mathbf Q)[p^\infty]$ at this $p$, using the $p$-parity theorem as below.

## The same integral element at the two points

Write $\Gamma$ for the maximal torsion-free pro-$p$ quotient of the full $\mathfrak fp^\infty$ ray group. It is $\mathbf Z_p^2$: $I$ has class number one and only four global units, and the local principal units at the single inert prime form a free $\mathbf Z_p$-module of rank two. All the finite prime-to-$p$ ray factors have order dividing $4\cdot136^2(p^2-1)$. Hence the selected tame character has an integral character summand after extending unramified coefficients if necessary. Equivalently one can directly use the character-coefficient formulation of Johnson-Leung--Kings. The factor $\rho$ goes through $\Gamma$ and takes values in $1+p\mathcal O$; at $p$ its anticyclotomic image has nonzero logarithm. The local Tate CM character has full units as its inertia by the local CM reciprocity law (on the units its quotient by field conjugation is $u/\bar u$ up to reciprocity convention). In particular the principal anticyclotomic coordinate can be chosen with $v_p(\rho(\gamma)-1)=1$.

In the completed universal cohomology take the Robert units smoothed by the actual ideal $\mathfrak a=(5)$. Choosing compatible scalar generators in the rank-one twists fixes the Soulé twist at all finite layers. The two specializations are evaluation at the original point and at the principal character $\rho$ in the same $\mathcal O[[\Gamma]]$ complex (or $\rho^{-1}$ in the tautological inverse convention). Johnson-Leung--Kings, Lemmas 4.7 and 6.1, transport the smoothed *element* with the generator and not only its characteristic ideal. The ray systems for $h$ and for the original curve use exactly the same cofinal conductors $\mathfrak fp^n$, including the full local ray at $p$. The smoothed factor is an integral unit in the localized completed ring: at the original point the factor for $(5)$ is $25-5=20$, and at the partner it is the same since $\rho((5))=\eta_p((5))=1$. A differing reciprocity convention for the group symbol gives the same specialized factor in Kato's normalization. Characterwise this also makes the smoothing ideal the unit ideal, so the smoothed Robert symbol generates the same determinant line up to a unit. At primes above $2,137$ the finite inertia of the coefficient line is nontrivial of order prime to $p$, a property preserved by the universal unramified-at-these-primes principal twist. Inertia invariants and local inertia cohomology vanish: use the prime-to-$p$ inertia character after removing the trivial pro-$p$ tame factor, whose $H^0,H^1$ are still multiplied by the same nontrivial inertia character. Thus enlarging the open set of removed primes from $p$ to $S$ introduces no local term on this character component.

Kato, Prop. 15.9 and (15.9.1), for $r=1$, $K'=I$, conductor modulus $\mathfrak fp$ and trivial additional character, identifies the dual exponential of the specialized smoothed class $z_1$ under the period map with
$$
 (25-h((5)))L_{\mathfrak fp}(\bar h,1)\,\gamma
  =20L(g,1)\,\gamma
$$
for the corresponding Betti generator $\gamma$. The identification of $h_p^{-1}(1)$ with $T_1$ is precisely the choice made above. An $\mathcal O$-basis can be chosen by a scalar at the distinguished place, and the nonvanishing is independent of this scalar. Both primes above $137$, the prime above $2$, and the prime above $p$ divide the conductor of $h$, so the incomplete Hecke value here is the full one. The equality $L(\bar h,s)=L(h,s)$ follows by conjugating ideals. Thus $z_1\ne0$; the period formula is a rational comparison, and its use here makes no assertion on the period's valuation. In particular the original curve's zero central value has not been replaced by a putative unit-period comparison with $J_0(Np^2)$.

## The integral complex

Take the original variable centered at $T_0$ by the twisting lemma above. The single-character main theorem of Johnson-Leung--Kings, Th. 5.2, identifies the Robert generator with the determinant generator over the regular ring $\Lambda=\mathcal O[[\Gamma]]$. This characterwise theorem applies at the inert prime; the extra $\mu$ hypothesis of their equivariant theorem for a general non-semisimple finite group is not needed here. The scalar center and twisting preserve the integral determinant and its rational generic cohomological map. The usual Galois complex is perfect with amplitude $[1,2]$: the residual $H^0$ is zero (the $p$-inertia Tate character is nontrivial), the $p$-cohomological dimension is two, and derived base change gives the minimal free presentation. Its Euler characteristic is minus one for a rank-one coefficient at a single complex place. Thus we may represent it by
$$
                 \Lambda^{d+1}\overset D\longrightarrow\Lambda^d .
$$
The torsion statement for generic $H^2$ in the same theorem makes the generic differential full row rank. In these bases the image of a determinant generator in $H^1$ is the vector of signed maximal minors, up to a unit of $\Lambda$. This is an identity before specializing: it follows by deleting each column in the alternating determinant contraction, or after inverting a nonzero minor and then embedding the free source into its fraction space. The preceding smoothed unit class has exactly this property.

Let $D_j$ be $D$ at $T_j$, for $j=0,1$. Every entry of $D_1-D_0$ lies in $p\mathcal O$. Hence the two cokernels have the same residue dimension. Since the specialized vector of minors at $T_1$ is the nonzero $z_1$, $D_1$ has full rational row rank. Integral Smith normal form gives a free kernel of rank one and a finite cokernel, and says that the ideal generated by the coordinates of that vector is the product of the $d$ Smith entries. This proves the asserted index equality without transferring an augmentation-ideal divisibility from $H^1$ to a potentially nonsaturated quotient.

For the lower bound, restriction from $\mathbf Q$ to $I$, of degree two, identifies the $c=+1$ usual rational Selmer subspace over $I$ with that over $\mathbf Q$. Multiplication by $i$ exchanges its two $c$-signs; consequently the $\mathbf Q_{p^2}$-dimension of the full usual Selmer space over $I$ equals $s$. The same dimension holds for the conjugate CM line. The usual condition is zero rationally at all finite primes outside $p$ and has $\mathbf Q_{p^2}$-dimension one at the single $p$-adic prime, by the formal logarithm over $I_p$. Thus the strict subspace of the dual line has dimension at least $s-1$. Poitou--Tate duality for the open complex gives $\operatorname{rank}_{\mathcal O}H^2(G_{I,S},T_0)\ge s-1$; equivalently, the dual strict group embeds in the Pontryagin dual of $H^2$, and possible local $H^2$ terms can only enlarge its rank. Reducing a finitely generated module modulo $p$ gives at least this dimension. This finishes the proof. In the stated finiteness criterion, the root number of $E$ is $+1$, so $p$-parity makes $s$ even. The two independent rational points give $s\ge2$. Hence $s\le3$ implies $s=2$, and the usual Kummer sequence and cofiniteness give finite $\Sha[p^\infty]$.

## What cyclic change of level contributes

For a single anticyclotomic coordinate write $U=\gamma-1$, and at the companion write $u=\rho(\gamma)-1$ with $v_p(u)=1$. For the subgroup generated by $\gamma^{p^n}$, put $U_n=(1+U)^{p^n}-1$. The exact norm of $U^j$ in the group-algebra extension is $U_n^j$ for $p$ odd. Indeed its conjugate factors are $\zeta(1+U)-1$ for all $\zeta^{p^n}=1$. Evaluating at the same $u$ gives $v_p(U_n(u)^j)=j(n+1)$, of which *exactly* $jn$ comes from the nontrivial roots. This example makes the transfer cost explicit even when the source is divisible by the full $j$th augmentation power at the center. Additional divisibility of this one fixed partner under genuine change of level would require controlling the nontrivial conjugate factors or a different operation. The result proved above is a finite, nonzero, measurable index; no upper bound of two has been obtained for infinitely many $p$.

Primary references: J. Johnson-Leung and G. Kings, *On the equivariant and the non-equivariant main conjecture for imaginary quadratic fields*, [Th. 5.2 and Lemmas 4.7, 6.1](https://arxiv.org/pdf/0804.2828); K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, [Prop. 15.9, (15.9.1), (15.16.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf). The parity and passage from usual Selmer corank two to finiteness use the same good-supersingular parity input as in the previously published fixed-curve Selmer criterion.

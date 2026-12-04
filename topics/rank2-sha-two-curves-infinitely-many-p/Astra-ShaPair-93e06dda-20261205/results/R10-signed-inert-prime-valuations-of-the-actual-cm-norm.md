# R10 — Signed inert-prime valuations of the actual Gaussian CM norm

**Status: proved intermediate result. No original power-residue nonvanishing at unbounded study primes is established.** Use the genuine fixed Borcherds divisor of #86 R4, the characteristic-zero normalized norm $V_Q$ of #86 R7, and the split-prime coordinate $J_Q$ of [R9](R9-signed-split-prime-valuations-of-the-actual-cm-norm.md). We derive a formula for the remaining exponents at good rational primes inert in $\mathbf Q(i)$. It keeps the actual fixed Heegner correction coefficients. R4 proves their existence via a finite rational system and does not supply their numerical values.

Enlarge the fixed finite exceptional set $S$ as in R9. In particular remove the primes dividing the fixed level, polarization, fixed isogeny, norms of all the marked trace-zero endomorphisms in the finitely supported divisor of $\Psi$, all fixed denominators and scalar corrections, and all fixed vertical components of $\operatorname{div}\Psi$ on a good open Siegel model. Let $\ell\equiv3\bmod4$ be outside $S\cup\{Q\}$. Work over $W=W(\overline{\mathbf F}_\ell)$; the fields of definition of the fixed data and the $Q$-kernels embed, place by place, in $\operatorname{Frac}W$, since all level and kernels are prime-to-$\ell$. Use normalized $\ell$-adic valuations.

## A local weight for each genuinely occurring marked divisor

Write $E=E_i$, normalized with its given $\mathbf Z[i]$-action, $K=\mathbf Q(i)$, $\bar E=E_{\overline{\mathbf F}_\ell}$, and $\mathcal R=\operatorname{End}(\bar E)$. The latter is a maximal order in the definite quaternion algebra of discriminant $\ell$. Its Rosati involution is quaternion conjugation. For each embedding of the fixed data and each $Q$-kernel $B$, reduce the map $h_B:E^2\to Y_B$ and complementary $k_B$ of R9. Put $d_B=cQ$; for the source $h_*=f$ put $d_*=c$.

For each geometrically distinct local branch of the actual fixed divisor at the reduction $\bar Y_B$, take the integral trace-zero Rosati-selfadjoint mark $T_0$ of that branch, its positive integer $t$ with $T_0^2=[t]$, and its signed divisor multiplicity $e=e_{B,T_0}$. The residue class for a mark uses its given old level, which is prime-to-$\ell$. Equivalently use the finite list of fixed indices and integral classes modulo eight in #86 R4 and count marked endomorphisms of these indices/classes with their fixed divisor coefficients and the same unoriented convention as in its divisor. Coincident germ labels receive their total divisor coefficient. This also includes corrections which can meet this supersingular reduction even though they miss the characteristic-zero targets. Define
$$
 M=\bar k_B T_0\bar h_B,\qquad x=M_{12}\in\mathcal R,\qquad
 u=x+i x i.
$$
Use the transported Gaussian $i$ on $\bar E$. Its sign does not affect $u$. The reduced norm in the rational quaternion algebra is denoted $N$. The weight is the nonnegative integer
$$
 \rho_\ell(B,T_0)=
 \begin{cases}
 v_\ell(|\operatorname{Im} x|),& u=0,\$$2pt]
 \bigl(1+v_\ell(Nu)\bigr)/2,&u\ne0 .
 \end{cases}                                                     \tag{1}
$$
In the first line $x\in\mathbf Z[i]$ and its imaginary part is nonzero. In the second line $Nu$ is a positive rational integer, of odd positive $\ell$-adic valuation. The same definition applies to the source. **Theorem.** With the actual signed divisor coefficients,
$$
 v_\ell(V_Q)=
 \sum_{\sigma:F\hookrightarrow\overline{\mathbf Q}_\ell}
 \left(\sum_{B,T_0}e_{\sigma,B,T_0}\rho_\ell(\sigma,B,T_0)
  -(Q^2+Q)\sum_{T_0}e_{\sigma,*,T_0}\rho_\ell(\sigma,*,T_0)\right).
                                                               \tag{2}
$$
Those summands of the first line of (1) give exactly $v_\ell(J_Q)$. All the extra prime factors after the Gaussian-coordinate product are therefore explicitly indexed by supersingular marks with nonzero $x+i x i$. If one such mark contributes length $r$, then
$$
                \ell^{2r-1}\le Nu\le4N(x)
                     \le 4d_B^2 t/73.                            \tag{3}
$$
In particular all good primes in the fractional ideal of $V_Q$ are $O(Q^2)$; the good split ones are $O(Q)$. The place $Q$ itself is a unit by R7. No stronger dyadic refinement on $Q$ is used in this local calculation.

## Smooth fixed-label branches at these good primes

At each point with the mark $T_0$, its degree-two algebra is étale over $\mathbf Z_\ell$, since $\ell\nmid 2t$. Over $W$ the two roots of $X^2-t$ differ by a unit. On the polarized rank-four crystal of the abelian surface there are two rank-two eigensummands, perpendicular for the alternating pairing, with perfect alternating restrictions. The ranks follow from the fixed characteristic polynomial $(X^2-t)^2$, which is part of the horizontal special endomorphism moduli and can also be read from the quaternionic Hermitian representation. The rank-two Hodge Lagrangian stable under $T_0$ meets each eigenplane in a line: the alternatives would make the perfect symplectic plane isotropic. For any square-zero divided-power thickening in the Grothendieck–Messing deformation problem, the two lines lift independently, and the graph of a lifted $T_0$ is unique when its crystalline endomorphism preserves the lifted filtration. Consequently the deformation space carrying this mark is formally smooth of relative dimension two in the smooth relative-dimension-three polarized Siegel deformation space. In charts on the flag varieties the one independent forbidden direction is the mixed entry of a symmetric tangent matrix between the two eigenlines. Equivalently this is the unramified Hilbert moduli local model $\mathbf P^1\times\mathbf P^1$ in the Lagrangian Grassmannian. Square-zero small extensions of Artin $W$-algebras have the trivial compatible divided powers on the kernel at the odd prime, so the lifting criterion establishes formal smoothness. The prime-to-$\ell$ refinement lifts uniquely. For the real-quadratic field case see C.-F. Yu, *On reduction of Hilbert–Blumenthal varieties*, Ann. Inst. Fourier 53 (2003), §2.14, equation (2.14.1) and Proposition 2.15, printed p. 2121, which identify the rank-one Rapoport condition with the smooth locus ([original text](https://numdam.org/item/10.5802/aif.2002.pdf#page=18)). The two eigenplane argument given here also covers a split quadratic marking algebra; no assertion that Yu's globally real-quadratic hypothesis includes that case is needed.

As in the split-prime argument the fixed marked endomorphism parameter space is finite over its image in open abelian moduli (fixed Rosati norm bounds graph degree, rigidity gives finite fibres, and homomorphisms extend over a DVR at good reduction). The completed local branch with its mark has just the flat smooth local ring described above. Thus each geometric marked germ through the special point has the same prime-to-$\ell$ class and fixed multiplicity as its proper horizontal component. To see the embedding in the ambient completed ring directly, the functor that the specified special endomorphism lift is a closed deformation condition, since, in the finite marked scheme completed at this marked point, the forgetful functor is a monomorphism by rigidity. The finite formal monomorphism is a closed immersion. Its codimension and regularity give a single reduced local equation $g_{T_0}$. These arguments can be applied to each of the finitely many marks before combining equal divisor equations. The fixed ambient function in the regular completed ring is a unit times the full product of these equations to their genuine signed multiplicities: all vertical components of the **fixed ambient** function were excluded in $S$. In particular no hypothesis about the absence of vertical components on auxiliary Hecke curves is required.

## New special-fibre marks and the lifting length

The completed formal group of $E/W$ is the level-zero canonical lifting of its height-two special fibre for the embedded unramified quadratic order $O=\mathbf Z_\ell[i]$: it already has the full $O$-action, and the lift with its specified CM type is unique. This is the inertia-case CM canonical lift of the one-dimensional formal group. Let $D_\ell=\mathcal R\otimes\mathbf Q_\ell$ and $R_\ell=\mathcal R\otimes\mathbf Z_\ell$, the maximal order of the quaternion division algebra. The endomorphism ring of the formal group of the reduction is $R_\ell$. For $n\ge1$, Gross's proposition on level-zero reduction gives, as subrings of $R_\ell$,
$$
       \operatorname{End}\big(\widehat E\otimes W/\ell^n\big)
                       =O+\ell^{\,n-1}R_\ell .
 \tag{4}
$$
Here the index $n-1$ is essential, so at $n=1$ every special endomorphism lifts modulo $\ell$. See [B. Gross, *On canonical and quasi-canonical liftings*, Prop. 3.3 and its unramified description, original text](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf#page=74) and [K. Keating, *Lifting endomorphisms of formal A-modules*, pp. 234–235](https://www.numdam.org/article/CM_1988__67_2_211_0.pdf#page=25). The special algebraic endomorphism lifts over $W/\ell^n$ exactly when it lifts on the $\ell$-divisible group, by full faithfulness of Serre–Tate deformation theory, and here that group is formal. For $Y_B$, prime-to-$\ell$ isogeny identifies its $\ell$-divisible group with that of $E^2$. In particular $T_0$ lifts along the given CM section modulo $\ell^n$ precisely when every entry of $M/d_B$ belongs to the ring (4).

Selfadjointness gives
$$
 M_{11},M_{22}\in\mathbf Z,\quad M_{21}=73\overline{x},\quad
                  M_{11}^2+73N(x)=d_B^2t .
 \tag{5}
$$
The rings in (4) are invariant under quaternion conjugation, while 73 and $d_B$ are units here. Hence just $x$ needs to be tested. Locally $R_\ell=O+O\Pi$ with $\Pi a=\bar a\Pi$ and $v_\ell(N\Pi)=1$. Write $x=a+b\Pi$, $a,b\in O$. Then $x+i x i=2b\Pi$. If $b\ne0$, the maximal $n$ in (4) is $1+v_\ell(b)$, which is $(1+v_\ell(Nu))/2$. The image of $g_{T_0}$ on the $W$-valued CM section is divisible by $\ell^n$ precisely when that section lies on the marked divisor over $W/\ell^n$. Its valuation equals this maximal $n$. In particular it is a nonzero constant in characteristic zero on the section. The valuation of the initial in any transverse elliptic deformation, as a series based at this section, is just this same value, with $x$-parameter order zero. Finally $u/2$ is the orthogonal projection of $x$ to the anticommuting complement of $K$ for the definite real reduced norm, giving $Nu\le4N(x)$. Together with (5) this proves (3).

If $b=0$, the centralizer of $i$ in the global quaternion algebra is $K$, so $x\in\mathcal R\cap K=\mathbf Z[i]$. Formula (4) or the full CM action then supplies the mark in characteristic zero on the same CM section. More explicitly the compatible formal lifts exist for every $n$, and algebraize over $W$ for abelian schemes, or transport the global rational Gaussian matrix $M/d_B$ and check the prime-to-$\ell$ quotient-kernel integrality on the same finite torsion as in R9. Rigidity gives the inverse identification by reduction for the original characteristic-zero marks. If $\operatorname{Im}x=0$, all four entries in (5) are rational integers and the same endomorphism persists on a whole characteristic-zero elliptic branch; this is excluded by R7 at each marked branch, as in R9.

## Integral first derivative on the section when the mark lifts

Let $w$ be a smooth parameter of the elliptic curve of deformations at the given $W$-section, centered there. This parameter has unit Kodaira–Spencer derivative, since the elliptic curve with its original prime-to-$\ell$ marking is versal and smooth. The rank-two de Rham module of $E/W$ is a sum of the two integral $O$-eigenlines; its Hodge line is one, and its quotient is the other. Choose bases of these lines which are paired by the elliptic principal polarization. Along the elliptic square the first-order graph from the Hodge plane to its quotient is a scalar unit times the identity on the two identical factors. The tangent comparison is available integrally, regardless of ordinarity, by the first-order deformation (Kodaira–Spencer) description on the good moduli scheme. Prime-to-$\ell$ isogenies identify deformation problems on the square and the target via units on de Rham modules; the pulled-back polarization is $sH,\ s=2Q$ or $2$, whose entries are units.

Let $T_F,T_{D/F}$ be the actions on the two planes of the canonical section. In the square bases they are the two conjugate Gaussian embeddings of $M/d_B$ or their transposes, according to the covariant convention. The obstruction for a tangent graph $L$ is the linear map
$$
                       T_{D/F}L-L T_F .
$$
This is an **integrally normalized conormal calculation**. In symplectically paired eigenbases of $T$ the eigenvalue difference $2\sqrt t$ is a unit. The two off-diagonal obstruction entries for a symmetric tangent matrix are its mixed entry times this unit, up to sign, and the diagonal entries vanish. Thus, for any integral tangent, the ideal generated by the obstruction entries equals the ideal generated by the derivative of the reduced local equation $g_{T_0}$ on that tangent. This equality of ideals is unchanged under the integral invertible basis changes already made. It can also be checked over $W/\ell^n$ for each $n$ by the square-zero thickening with dual-number parameter: a deformation is on the divisor exactly when its tangent preserves the marked filtration. For $L$ the scalar-unit identity, the difference of Gaussian embeddings has diagonal entries zero and off-diagonal entries equal up to units to $2i\operatorname{Im} x/d_B$ and $146i\operatorname{Im}x/d_B$. This proves that the derivative along the chosen elliptic branch has valuation $v_\ell(|\operatorname{Im}x|)$. Since this imaginary part is nonzero, the equation has order one in $w$ over $\operatorname{Frac}W$, giving the first line of (1). This computation keeps the contribution from a CM section contained in an ambient divisor, which cannot be evaluated as a separate nonzero special value.

Multiplying the integral unit and the actual local equations with their multiplicities now gives the two types of leading terms furnished by (1). R7 gives total $w$-order zero for the full restricted norm ratio, so its regular value has the signed sum of those valuations. The local corrections $c_y$ are units and the field norm sums over embeddings, yielding (2).

This gives all the good-prime valuations of the actual characteristic-zero norm in terms of fixed-label, finite marked endomorphism calculations, along with the companion split formula. Determining signed quantitative distributions of these counts or proving nontrivial $p$-power residues at the moving auxiliary $Q$ is a separate unproved step. The finite excluded places and the unknown numerical R4 correction coefficients are retained.

## Sources and scope

The exact fixed Borcherds divisor, including its signed correction terms, is [#86 R4](../../Astra-ShaPair-c9c9d1e4-20261205/results/R4-avoiding-cm-heegner-corrections-and-borcherds-lift.md). The actual normalized norm, all old markings and the regular value with total elliptic-parameter order zero are [#86 R7](../../Astra-ShaPair-c9c9d1e4-20261205/results/R7-full-hecke-value-at-a-fixed-gaussian-cm-point.md), commit d461ca109b8295e8e20787b2b358d282720fe2b9. The split-prime calculation and its notation are R9. B. H. Gross, *On canonical and quasi-canonical liftings*, Invent. Math. 84 (1986), 321–326, Proposition 3.3, is used with the level-zero unramified quadratic lift. K. Keating, *Lifting endomorphisms of formal A-modules*, Compositio Math. 67 (1988), 211–239, pp. 234–235, records the same endomorphism lifting order. This is a computation of the actual fractional ideal at the good primes. It is not the missing estimate preventing cancellation of the original residue at the moving auxiliary prime.

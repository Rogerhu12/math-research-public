# R5 — The complete four-colour product from the full ordinary Siegel Hecke norm

状态：已证明，中间结果。会话 Astra-ShaPair-c9c9d1e4-20261205，2026-12-05（Asia/Taipei）。

This continues the [fixed Siegel tangent construction](../notes/toric-fixed-siegel-humbert-tangent-norm.md) and uses exactly the product of [R3](R3-the-four-colours-and-original-219-brandt-product.md). Use the conjugate-Gaussian Hurwitz CM surface $A$, the type-$(1,2)$ polarization, the level-eight marking, the signed divisor $D=4Z_0-Z_{\rm all}$, and the 48 quaternionic branch forms $F_J$. For every permitted $Q=1\bmod 8$ outside a fixed finite set, choose the R3 place $i\mapsto s\in\mathbf F_Q$. Write $x_\beta=\ker_L\rho(\beta)$ for the row annihilating the image of the normalized norm-$Q$ generator and $\mathcal B_Q=\prod_\beta R_{h(\beta)}(x_\beta)$. Write $S$ for the fine Siegel threefold and $s,t$ for source and target of its full $(Q,Q)$-isogeny correspondence. Set $N_Q f=\mathrm{Nm}_s(t^*f)$. Over characteristic zero the generic degree is $(Q+1)(Q^2+1)$.

## Statement and normalization

There is a single fixed rational function $f$ on $S$ for which
$$
  \operatorname{in}_{\mathrm{Ver},A}(\overline{N_Q f})(X)
  = R_0(X)^{Q+Q^2}\mathcal B_Q .                                      \tag{1}
$$
The bar denotes reduction *before* taking the initial on a generic rank-one tangent $X^\top X$. This distinction matters. Extra divisors of $f$ away from the finitely many marked CM targets are permitted.

All targets of the mixed Gaussian-linear characteristic-zero isogenies identify with $A$, as do the two scalar Gaussian isogeny targets. Their level-eight markings run through a finite set independent of $Q$. Work over a fixed common number field of definition of these data. The Cartier equations of $D$ form an invertible module on the semilocal ring of this set; this module is free. Its rational generator gives an equation near all those points. By the Chinese remainder theorem we can multiply it by a unit with separately assigned nonzero values in the residue fields. At a target $y=(A,\eta_\beta)$ the preceding tangent note identifies the Veronese initial up to scalar with $R_{h(\beta)}$. Normalize to this particular value. The two scalar target values are $R_0$, since right Gaussian multiplication commutes with the operators $T_J=L_JR_i$.

For consistency when presentations of a marked target are isomorphic, any polarized automorphism $u$ commutes with right $i$. Conjugation preserves both the integral trace-zero Rosati-selfadjoint lattice $iO^0$ and the sum-of-three-squares norm, hence acts on its three coordinates by a signed permutation. Under $X\mapsto Xu$ each determinant $F_J$ acquires a common matrix determinant, whose total exponent is zero. Reorienting transported quaternions to the chosen positive first coordinate introduces a sign for each orientation reversal, independently of which colour occurs since all exponents are odd. A signed permutation reverses 0, 24, or 48 such orientations: if the new first coordinate comes from the second or third, its signs occur equally often. The total sign is therefore positive. Marked colour transport identifies the remaining factors. This proves consistency of the fixed normalization. Spread all fixed data, equations and local units out away from finitely many primes. The normalized forms $R_h$ are defined over $\mathbf F_Q$ at the prescribed split place even when the marked models require a larger residue field.

## The ordinary fibre with all its lengths

Over an algebraic closure $k$ of $\mathbf F_Q$, the Gaussian surface is ordinary and $A[Q]=\mu_Q^2\oplus(\mathbf Z/Q)^2$, with the two factors in perfect duality. A maximal isotropic subgroup is specified by its étale projection $W$ of dimension $r$ and its connected part, the annihilator of $W$. Indeed finite group schemes over the perfect field split into connected and reduced factors here, and there are no nonzero morphisms from an étale group to $\mu_Q$. There are respectively $1,Q+1,1$ geometric points for $r=0,1,2$. The scalar Gaussian kernels give the two extremes. The $Q+1$ mixed kernels reduce to all middle choices: on the étale Gaussian factor their distinct lines are the kernels of the split determinant-$Q$ norm matrices. These supply the identifications of the special targets and transported markings with the reductions of the targets used above.

At the source and target choose symmetric polarized multiplicative Serre–Tate parameters $q_{ij}$ and $q'_{ij}$. The polarization degree is prime to $Q$. In integral Smith bases on the étale Tate modules the special isogeny has matrix $P=I,\operatorname{diag}(Q,1),QI$ respectively; relative to the paired bases its dual has matrix $P^\dagger=QP^{-1}$. The existence and uniqueness criterion for lifting the isogeny is
$$
 q'(Pu,v')=q(u,P^\dagger v').
$$
This is the bilinear lifting criterion of [Katz, *Serre–Tate local moduli*, Theorem 2.1(4)](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf). In these bases the three possible completed Hecke local rings are given by

| $r$ | Equations | Rank over completed source |
|---|---|---:|
| 0 | $q'_{ij}=q_{ij}^Q$ | $1$ |
| 1 | $(q'_{11})^Q=q_{11},\ q'_{12}=q_{12},\ q'_{22}=q_{22}^Q$ | $Q$ |
| 2 | $(q'_{ij})^Q=q_{ij}$ for all symmetric entries | $Q^3$ |

Each extracted coordinate gives a monic distinguished equation of degree $Q$ in $q'_{ij}-1$; these formal rings are finite free, also in mixed characteristic. Isogeny rigidity and the polarized Serre–Tate equivalence include the lifted kernel and transported level. Summing their ranks gives $1+(Q+1)Q+Q^3=(Q+1)(Q^2+1)$. Thus all characteristic-zero kernels enter, including the many that are not Gaussian-stable there. Finite free determinant norms commute with reduction for local numerator and denominator separately; their special images are nonzero in these rings. We use this order of operations below.

## Middle factors

Put $z=q-1,z'=q'-1$. In characteristic $Q$ the mixed fraction-field extension is purely inseparable of degree $Q$. The norm is the $Q$th power and
$$
 ((z'_{11})^Q,(z'_{12})^Q,(z'_{22})^Q)
 =(z_{11},z_{12}^Q,z_{22}^{Q^2}).
$$
On a generic rank-one source arc $z_{ij}=\epsilon X_iX_j+O(\epsilon^2)$, written in the source Smith basis, the three target coordinates have orders $1/Q,\ge1,\ge Q$; the first normalized target direction is $e_1^\top e_1$. The row $e_1$ annihilates the image of $P\bmod Q$. In the fixed coordinates it is $x_\beta$: both the Hodge kernel $U$ and the ordinary étale Tate module tensored with $k$ are the Gaussian character opposite to the connected Lie character. The left split quaternion algebra acts on that two-dimensional multiplicity space by its simple column representation. The integral ordinary comparison can be made via the unit-root étale subspace on the canonical lift; reduction identifies it with the étale eigenspace of de Rham homology and hence with the Hodge kernel of the map to the connected Lie space. The Serre–Tate first-order pairing and the Hodge tangent use the same polarized covariant modules, up to a common scale (also see Katz, loc. cit., §§3–4). Thus the covector killing the image is the row killing $\rho(\beta)$, independent of any scale.

For every mark, $F_J(x_\beta)\ne0$ because $J^2=-219$ and $-219$ is nonsquare in $\mathbf F_Q$. The initial linear equation of each branch is nonzero at this direction. Higher terms of any local branch equation do not affect the leading ratio. The target numerator and denominator have equal total degree. The middle norm therefore contributes $R_{h(\beta)}(x_\beta)^Q=R_{h(\beta)}(x_\beta)$. Generic $X$ works for all mixed branches simultaneously.

## The two axes and arbitrary fixed scalar choices

For $r=0$, $z'_{ij}=z_{ij}^Q$, and the norm has degree one. The true Gaussian scalar map differs in the étale bases from the chosen Smith matrix by a scalar unit, changing just the overall tangent scale. Its factor is $R_0(X^Q)=R_0(X)^Q$. For $r=2$, the norm has purely inseparable degree $Q^3$ and acts on the target initial with direction $X^{1/Q}$. Its contribution is $R_0(X^{1/Q})^{Q^3}=R_0(X)^{Q^2}$. Multiplication proves (1).

If instead a fixed global rational form $\Psi$ has local divisor $mD$ and leading functions $c_yR_h^m$, its special full norm has in addition the factor
$$
 \bar c_{y_0}\,\bar c_{y_2}^{\,Q^3}\prod_\beta\bar c_{y_\beta}^{\,Q}.
$$
Here $y_r$ denotes the corresponding scalar target and the reductions may live in $\overline{\mathbf F}_Q$. The same formula holds with the right side of (1) raised to $m$ and multiplied by this factor. Semilocal normalization of $f$ does not force these constants to be 1 for any separately specified global Borcherds product. Formula (1) establishes the full norm interface, while the arithmetic distribution of its residual constant over the auxiliary primes remains open.

# R1282 — The complete ordered tame boundary for the cubic pair and its weight-one tangent

**Proved.** For the two complete primitive conductor-$72$ rows of the signed systems for $E_{-648}$ and $E_{-72}$, the smoothed ordered tame boundary is exactly $2592(r_1^2-1)(r_2^2-1)u_6 e_\eta(\sqrt[3]{9}-2)$, with $u_6$ the specified sixth root of unity from the full Gauss transforms. Both basic local logarithmic directions are nonzero in characteristic zero for every sufficiently large inert prime. They cancel for the actual ordinary tangent of the cubic weight-one form. The comparison of the independently moving signed cup with this boundary at infinitely many primes remains open.

Retain the two genuine CM curves $E=E_{-648}$ and $A=E_{-72}$, the field $D=K(s)$ with $K=\mathbf Q(\omega)$ and $s^3=3$, and $\epsilon=s^2-2$ of the [fixed cubic cup](R1280-two-genuine-signed-elliptic-units-over-one-fixed-pure-cubic-field.md). In this note $r_1,r_2$ are distinct rational primes greater than three used for the two Kato smoothings. The character $\eta$ below is the cubic old character of the two ordered rows, with its complex conjugate if the conjugate Tate embedding is used.

## The old conductors and two primitive transforms

Both elliptic conductors are $15552=3\cdot72^2$. For $E$ this follows from its rational $3$-isogeny to $E_{24}$ and the original conductor computation of R1257. For $A$ the local calculation is in the cubic cup note. The CM conductor formula for an induced Hecke character, the factorization of $2$ (inert) and $3$ (ramified) in $K$, and its norm then give exactly $(72)$ for each primitive CM conductor. Write $\psi_B((a))=a\gamma_B(a)$ for $B=A,E$ at good principal ideals, so that $\gamma_B$ is its complete primitive finite character on $\mathcal O_K/(72)$. Under the isomorphism $j$ of the two complex tori the fixed normalized lattices may both be written as $\mathcal O_K$. The complete finite rows for the ordered tensor are
$$
 \mu_A=\sum_{a\bmod72}^*\gamma_A(a)[a/72],\qquad
 \mu_E=\sum_{b\bmod72}^*\gamma_E(b)^{-1}[b/72].
$$
These orientations correspond to the conjugated first elliptic unit and the unchanged second one. Reversing the CM embedding conjugates the finite characters throughout. The joint character $\gamma_A/\gamma_E$ or its inverse is the cubic character of $D/K$, by the fixed isomorphism. It is trivial on the six global units. On a prime-to-$3$ rational integer $m$ it takes value one: conjugation sends this character to its inverse and fixes the ideal $(m)$.

The field $F=\mathbf Q(s)$ has full discriminant $-243$: the polynomial has no other discriminant primes, and at $3$ its Eisenstein root is a uniformizer of this totally ramified local field, hence generates the integer ring. The permutation representation for the cubic field is $1\oplus\operatorname{Ind}_{K}^{\mathbf Q}\eta$. The Artin conductor-discriminant and induction formulas yield $N\mathfrak f_\eta=243/3=81$, so $\mathfrak f_\eta=(9)$. In particular the joint character is unramified and trivial on Frobenius at $(2)$, also seen by the full splitting of $X^3-3$ in the residue field $\mathbf F_4$.

Use the additive Fourier transform on the finite group of $72$-torsion, with the frequency-$1$ pairing primitive; one may take the character $\exp(2\pi i\operatorname{Re}(\overline{2\ell/\sqrt{-3}}\,z))$ at frequency $\ell$. On each of the two primitive rows its transform vanishes off the units and is its frequency-one Gauss sum times a multiplicative character on units. Their product at a unit frequency for the ordered convolution $[-1]_*\mu_A*\mu_E$ therefore transforms by the old cubic character only. Write $\mu_{\eta,9}=\sum_{b\bmod9}^*\eta_0(b)[b/9]$ for the primitive cubic row chosen to have this same law on frequencies; $\eta_0$ is one of the two cubic characters. Regard it as a vector on the full torus. Fourier inversion gives the exact identity
$$
 [-1]_*\mu_A*\mu_E=C\left([0]-\tfrac14\sum_{S\in E[2]}[S]\right)*\mu_{\eta,9}.       \tag{1}
$$
Indeed the additional Fourier multiplier is $1-\mathbf1_{2\mid\ell}$; the primitive $9$-transform already supplies the condition at $3$. The scalar $C$ is the product of the two actual frequency-one Gauss transforms divided by $\tau$, the primitive $9$-transform at one. The spatial supports with and without a nonzero two-torsion translate are disjoint; their coordinates identify $C$ as an element of $K$. The three absolute Gauss norms are respectively $72,72,9$, so $|C|=576$. This keeps the original dyadic marks even though the joint character is unramified there.

## The ordered boundary as one actual cubic unit

Let $\theta_r$ be the Kato distribution with divisor $r^2[O]-\sum_{s_0\in E[r]}[s_0]$ and exact norm relation under isogenies prime to $r$. For the functions defined by the full rows and these two smoothings translate the second argument by $W$ before evaluating it on the divisor of the first. This gives $H(W)^{r_1^2}/H([r_1]W)$ at $W=0$ in multiplicative tensor notation, since multiplication by $r_1$ on the old joint row has character value one. Here $H(W)$ denotes the evaluation of $\theta_{r_2}$ on $W$ plus the full convolution in (1). This identity at the origin suffices; in the numerator and denominator every point of the $r_1$-kernel in the first divisor was included by the exact norm. All products involving exponents in $K$ mean coordinatewise bilinearity followed by extension of scalars. In the uncombined presentation two equal old marks can collide. The right-hand side of (1) is supported on nonzero primitive $9$-marks and their two-torsion translates; in particular the total coefficient of the collision is zero. Thus the complete translated product is regular and nonzero at the origin, with no arbitrary tangent or discarded coincident term.

Define $u_\eta=\prod_{b\bmod9}^*\theta_{r_2}(b/9)^{\eta_0(b)}$. The two-torsion norm in (1) replaces the product over $S$ by $\theta_{r_2}(2b/9)$; multiplication by $2$ has cubic character value one. It follows that
$$
 H(0)=u_\eta^{3C/4},\qquad
 \text{complete ordered boundary}=u_\eta^{(r_1^2-1)3C/4}.           \tag{2}
$$
CM reciprocity identifies $u_\eta$ as a primitive cubic eigenvector in $D^\times\otimes K$: the normalized Kato function is invariant under the six automorphisms and the primitive ray marks have the ray class action. At points over $3$, even though the $9$-marks can meet $O$, the divisor in the $\eta$-part vanishes since there is a unique prime over $3$ in $D$: $v_{\sqrt{-3}}(3)=2$ gives total ramification of adjoining its cube root. At every finite prime away from $3$ the surviving $9$-primary part does not meet the $r_2$-primary divisor after potential good reduction, and any common vertical constant cancels in the nontrivial character. Thus $u_\eta$ lies in the global unit tensor. Dirichlet's logarithmic representation on the three complex places of $D$ is the regular cyclic permutation representation minus the trivial character. Its $\eta$-eigenspace over $K$ has dimension one. Denote by $e$ the projector to the character in which $u_\eta$ lies.

## Exact normalization, including the regulator

The class number of $F$ is one. The Minkowski bound is $8\sqrt3/\pi<5$, its degree-one prime above $2$ is generated by $s-1$ of norm two, the other prime at $2$ is generated by $2/(s-1)$, and $(s)$ is the prime above three. Also $\epsilon$ is a fundamental unit. Put $B=-\log\epsilon$ at the real embedding; $2.52<B<2.53$. For odd prime $r\ge11$, an equality $w^r=\epsilon$ would give the integer
$$
 0<|N(1-w)|\le(1-e^{-B/r})(1+e^{B/(2r)})^2<1.
$$
The last inequality follows from $B<2.53$, $r\ge11$. For $r=2,3,5,7$ take the tuples $(r,\ell,s_0,\epsilon_0,\epsilon_0^{(\ell-1)/r}\bmod\ell)$
$$
 (2,5,2,2,4),\quad (3,61,4,14,13),\quad (5,11,9,2,4),\quad(7,29,18,3,23).
$$
Each $s_0^3=3\bmod\ell$ gives a degree-one place. The indicated nontrivial residues rule out the respective powers. Since the torsion of $F$ is $\{\pm1\}$, a minus sign can be absorbed for odd $r$ and the positive real value excludes a negative even power. Dirichlet's rank-one theorem now proves the claim. The regulator is $R_F=B$.

The area of $\mathbf C/\mathcal O_K$ for the usual Euclidean metric is $\sqrt3/2$ and its dual lattice under $\operatorname{Re}(\bar l z)$ is $(2/\sqrt{-3})\mathcal O_K$. Hence the Fourier coefficient of $\log|\theta_{r_2}|$ at nonzero frequency $(2/\sqrt{-3})\ell$ is
$$
 -\frac{\sqrt3\,r_2^2}{4\pi N\ell}(1-\mathbf1_{r_2\mid\ell}).
$$
This follows by applying the distributional Laplacian $\Delta\log|f|=2\pi\operatorname{div}(f)$ with normalized Haar measure. Summing at the regular primitive $9$-marks against their Gauss transform kills the constant coefficient. There are six generators per ideal, and the multiples of $r_2$ contribute $1/r_2^2$ of the Hecke sum since $\eta((r_2))=1$. Abel regularization by $e^{-uN\ell}$ is legitimate: heat convolution tends to the function at regular marks, and Mellin inversion for the nontrivial primitive character identifies the Abel limit of the Hecke sum with $L_K(\eta,1)$. Its conjugate character has the same $L$-function by conjugating ideals. With compatible signs for the two transforms,
$$
 \log|u_\eta|=-\frac{3\sqrt3}{2\pi}(r_2^2-1)\tau L_K(\eta,1).
$$
For a tensor, the logarithm here acts on the unit factor and leaves the external coefficients unchanged. Artin formalism gives $L_K(\eta,z)=\zeta_F(z)/\zeta(z)$; the analytic class number formula thus gives $L_K(\eta,1)=2\pi B/(9\sqrt3)$. The real logarithms of the three conjugates of $\epsilon$ are $-B,B/2,B/2$. Consequently $\log|e\epsilon|=-B/2$ and equality on the one-dimensional eigenspace proves
$$
 u_\eta=\tfrac23(r_2^2-1)\tau\, e\epsilon
$$
in additive tensor notation. The Gauss integer $\tau$ belongs to $K$: the automorphisms of $\mathbf Q(\zeta_9)$ fixing $K$ multiply the primitive additive frequency by a rational unit on which the cubic character is trivial. Therefore $C\tau$ is in $K$ and is an algebraic integer as the product of the two full primitive Gauss sums. Its norm is $5184^2$. Since $2$ is inert and $3$ ramified in $K$, this forces
$$
 u_6=C\tau/5184\in\mu_6.
$$
The formula defines its exact orientation from the frequency-one Gauss transforms and tolerates a simultaneous change of primitive additive pairing. In particular (2) gives in the full unit tensor the fixed exact identity
$$
 \text{complete ordered boundary}=
 2592(r_1^2-1)(r_2^2-1)u_6\,e\epsilon .                                  \tag{3}
$$
The factor $2592=|(\mathcal O_K/72)^\times|$ is the number of original marked points. All sufficiently large inert primes see a unit coefficient in (3). For the local cyclotomic Bockstein at the cubic degree-one place the physical trace of $e\epsilon$ is $\epsilon$, since conjugation fixes $\epsilon$ and switches its two primitive idempotents. Thus (3) gives a nonzero full-precision Bockstein for the actual ordered *fixed* boundary. The central change of both oriented tame boundaries in the Weil commutator is the same, so equality of the ordered fixed boundary with the independently moving second anticyclotomic cup coefficient is not deduced from Weil reciprocity. To use it for the original goal one still needs a nonzero comparison of the latter coefficient on infinitely many primes.

## The two local logarithms of the fixed boundary

At the chosen degree-one place of $F$ put $\ell_i=\log_p(\tau^i\epsilon)$, where $\tau$ generates $\mathrm{Gal}(D/K)$. Write $c$ for the physical conjugation on $K_p$. It fixes $s$ and exchanges the two nonreal embeddings of $F$. Thus $c\ell_0=\ell_0$, $c\ell_1=\ell_2$, and $\ell_0+\ell_1+\ell_2=0$. The value $\ell_0$ is nonzero because $\epsilon$ has infinite order. The difference $\ell_1-\ell_2$ is also nonzero. A complex embedding of $(\tau\epsilon)/(\tau^2\epsilon)$ sends its absolute value to $|\epsilon|^{\pm3/2}\ne1$, excluding roots of unity.

Take $e=3^{-1}\sum_{i=0}^2\eta(\tau)^{-i}\tau^i$. Extend the two local homomorphisms $z\mapsto\log z$ and $z\mapsto\log(cz)$ linearly in the external coefficients, and write $L,L'$ for their values on $e\epsilon$. Then
$$
 L+L'=\ell_0,\qquad
 L-L'=\frac{\eta(\tau)^{-1}-\eta(\tau)^{-2}}{3}(\ell_1-\ell_2).
$$
Both are nonzero and lie in $\mathbf Q_p$. Indeed physical conjugation changes the sign of each factor in the second product. The usual cyclotomic and anticyclotomic characters of $K$ have local restrictions proportional to $\log z+\log(cz)$ and $(\log z-\log(cz))/\sqrt{-3}$. These are genuine independent Bockstein comparisons for the fixed boundary at the specified place, with respective images on the $\mathbf Q_p$ and $\sqrt{-3}\mathbf Q_p$ lines. The scalars used to normalize the two characters can be chosen in $\mathbf Q_p^\times$.

There is also an actual arithmetic deformation on the same two elliptic summands. Put $g=\theta_\eta$ and $B=E_{-8}$. The complete marked finite characters above identify $\rho_B=\rho_E\eta^{-1}$ after fixing the chosen Tate embedding. Induction from $K$ and the identity $\eta^c=\eta^{-1}$ give
$$
 V_p(B)\otimes V_g=V_p(E)\oplus V_p(A)
$$
over a coefficient field containing $K_p$. The induced cubic Artin representation has distinct Frobenius roots $+1,-1$ at an inert prime. Its actual Hida tangent at either root is computed by Darmon–Lauder–Rotger, *First order $p$-adic deformations of weight one newforms*, §2.2, equations (18), (21), (24) and (25), after extending the coefficient field. The external coefficients in these equations are fixed when one conjugates the argument of the local logarithm. Up to sign of the refinement, the off-diagonal global class for the two distinct Tate characters restricts to
$$
 \kappa(z)=\frac{L'\log(z)-L\log(cz)}{L'-L}.
$$
Here the two components may be interchanged by replacing $\eta$ with $\bar\eta$. The projective field of $g$ is $D$. The $\eta$- and $\bar\eta$-parts of a generator can be taken to be the corresponding projections of $\epsilon$, since its conjugates span the two-dimensional unit representation and $\epsilon$ is fixed by $c$. Formula (21) is precisely the condition that this character of local units kills the image of the global unit of its prescribed character. In particular $\kappa(e\epsilon)=0$. Thus the two individually nonzero cyclotomic and anticyclotomic values in this section cancel in the prescribed ordinary weight-one tangent. Studying a deformation of the full pair would require its actual varying Euler classes. This fixed boundary alone supplies neither their derivatives nor the coefficient of the original cup.

The factor $(r_1^2-1)(r_2^2-1)$ in (3) was computed on the fixed finite character row. At a moving ray-class level the two Kato smoothing distributions act separately by their norm-minus-isogeny operators, with the original CM Tate twists. One cannot replace those group-ring operators by the scalar at the fixed tame character without computing their actual action at that level.

[The two signed reciprocity maps, BKO, §3.3](https://doi.org/10.1017/S147474802300021X). [The weight-one tangent, DLR, §2.2](https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf).


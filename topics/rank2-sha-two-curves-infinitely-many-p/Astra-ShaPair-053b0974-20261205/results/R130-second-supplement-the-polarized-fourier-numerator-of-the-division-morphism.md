# R130 second supplement: the polarized integral Fourier numerator of the first-division morphism

Use R130, its Hecke-orientation correction, and its coefficient-trace supplement. The following statements about Weil pairings use the **complete** integral old type and the actual product principal polarization. Let $H=\langle h\rangle$ be the deck group of the degree-$p$ cover $f:Y\to X$ at $\ell$ for $p\parallel\ell+1$, where the study prime is split in $K=\mathbf Q(i)$. Let $J_Y,J_X$ denote the componentwise Jacobians and $E=E_{137}$ with its principal polarization. Let $r:J_Y\to E$ be an integral Hom in the active Hecke, old and Galois/deck lattice, with $r^\sigma=r h$ in the original orientation, where $\sigma$ generates the new ring-class field over the fixed old field. In particular $\sum r h^a=0$. Include all coefficient conjugates when a statement uses both Gaussian places; an optimal rank-one map at one place need not be primitive at the other. Write $\dagger$ for the adjoint of actual polarized morphisms. For $1\le j<p$, let $x=\zeta_p^j$ and put
$$
 C(X)=\sum_{a=0}^{p-1}[r h^a r^\dagger]X^a\in\mathbf Z[i][X],\qquad
 D(x)=C(x),\qquad \Delta(x)=(1-x)(1-x^{-1}).
$$
Brackets denote the endomorphism of $E$ in its actual Gaussian order. One has $C(1)=0$, and $D(x)$ is fixed by simultaneous conjugation on $K,\zeta_p$, by $c_{-a}=\bar c_a$. In the complex CM realization $e_x=p^{-1}\sum x^a h^a$ is a Hermitian idempotent. Thus the finite-level polarized norm $r e_x(r e_x)^\dagger$ is exactly $D(x)/p$. Changing the active Fourier direction uses $x^{-1}$ throughout.

## The same numerator on the original two descended arms

For any place $\lambda\mid(p)$ of $S=\mathbf Z[i,\zeta_p]$, the quotient $D(x)/\Delta(x)$ is integral at $\lambda$. Fix the Gaussian place underlying $\lambda$, and take $v,w$ in the corresponding and complementary $p$-adic CM lines of $T_pE$ with unit Weil pairing, using compatible Tate twists. Put $V=T_pJ_Y$, $V_0=T_pJ_X$. There exist integral $u_v,u_w\in V$ such that
$$
           r^\dagger v=(h-1)u_v,\qquad r^\dagger w=(h-1)u_w.
$$
Indeed $\ker N_H=(h-1)V$. One direct proof embeds the field in $\mathbf C$ and uses homology comparison. On every component the cover is connected and unramified, by R130. For the corresponding epimorphism from the surface group to $C_p$, a symplectic change of marking puts $a_1\mapsto h$, all other surface generators including $b_1$ mapping to $1$. This follows from the surjectivity of the symplectic integral group on its reduction and the usual symplectic marking of the surface. In the lifted one-vertex surface cell complex over $R=\mathbf Z_p[C_p]$ the two boundary maps have their only nonzero entries $h-1$ in the $a_1$-row of the first boundary, respectively $h-1$ up to sign in the $b_1$-row of the second. Thus $H_1\cong \mathbf Z_p^2\oplus R^{2g-2}$ as a deck module. The claimed kernel follows on both the trivial and free summands. The original characteristic-zero CM trace-zero identity puts both inputs in this kernel.

Weil functoriality gives the actual polynomial evaluation
$$
 \frac{D(x)}{\Delta(x)}\,(v,w)_E
         =\sum_{a=0}^{p-1}x^a(h^a u_v,u_w)_Y.                         \tag{1}
$$
Indeed on expanding the two factors $h-1$ the cyclic coefficient at $a$ is $2b_a-b_{a+1}-b_{a-1}$. All rings of coefficients in this formula use the fixed embedding of $\mathbf Z[i]$ on $v$. In particular reduction at $\lambda$ in (1) gives the actual scalar
$$
       (f_*u_v,f_*u_w)_X/(v,w)_E\pmod p.                               \tag{2}
$$
Here $f^* f_*=N_H$ and $f^*$ is adjoint to $f_*$. Formula (1) itself is independent of the choices; adding an invariant to either $u$ changes the right side by zero since $x\ne1$. One may localize the fixed non-Eisenstein Hecke and complete old types before interpreting (2). In these components R130 proves that $f^*$ identifies the two descended residual arms with their primitive pullbacks and is injective. The complementary kernel of $f^*:J_X[p]\to J_Y[p]$ is a deck-character (Eisenstein) module. Its pairing with the localized original components is zero, and its pairing with itself is zero on each geometric component (the kernel is cyclic for this cover). Thus (2) has the same value if one first uses the original Hecke projections.

For clarity (2) is genuinely on the original R130 arms. In its physical Fourier convention $Q_r=x^{-1}(x-1)^{-1}\sum x^{-a}r h^a$ for the embedding at $x$. On applying its Hermitian adjoint to $v$, substituting $r^\dagger v=(h-1)u_v$, the factor $h-1$ cancels the denominator and gives
$$
              Q_r^\dagger v=-x^2\sum_{a=0}^{p-1} x^{-a}h^a u_v
                 \equiv- f^*f_*u_v\pmod\lambda .
$$
The same identity with external scalars conjugated has the same reduction. The two Gaussian inputs on the elliptic Tate module are dual under the Weil pairing. Hence the two descended classes in (2) are the actual inclusions for the original and conjugate columns from R130 on these two inputs, with whatever integral coefficients the chosen Hom has there. Coordinates defined at just one Gaussian place cannot replace this pair.

## The crossed uniformizer and the separate signs

Let $W$ be the original geometric division normalizer. It is a level automorphism preserving the product polarization (so $W^\dagger=W^{-1}$), commutes with the covering map in the form $f W=W_X f$, and $W h W^{-1}=h^{-1}$ on the norm-one quotient. Right translation by the chosen division idele is an action on the Shimura canonical tower, commuting with the CM-field Galois action once the fixed old labels are retained. Its square is the central idele at $\ell$; on the R130 type its scalar is $\chi_{137}(\ell)=1$. If a new normalizer is multiplied by a fixed central diamond, the same calculation uses the actual diamond on both levels; here the normalization is that of R118/R130.

For the *unprojected* integral Hom let $d_a=r h^a W r^\dagger\in\mathbf Z[i]$. Since $\sigma$ fixes the Gaussian endomorphisms of $E$ and both polarizations, $d_a=d_{a+2}$ by conjugating with $\sigma$, using $r^\sigma=rh$ and $(r^\dagger)^\sigma=h^{-1}r^\dagger$. These endomorphisms sum to zero; as $p$ is odd all $d_a=0$. To extract the implication after division, pair them with $v,w$, expand the two factors $h-1$ using $W(h-1)=(h^{-1}-1)W$, and take the cyclic Fourier transform. The nonzero scalar is $(1-x^{\pm1})^2$, up to a Fourier unit, on every nontrivial character. Hence
$\sum_a x^a(h^a W u_v,u_w)_Y=0$. Reducing at $\lambda$ proves the other exact identity
$$
                   (W_X f_*u_v,f_*u_w)_X=0\pmod p .                   \tag{3}
$$
In checking any ambiguity before non-Eisenstein localization, $W_X$ preserves the cyclic deck kernel and the two polarized original old components.

On the localized residual arms $W_X^2=1$, $W_X$ is self-adjoint there and its two eigenspaces are orthogonal. Set $L_\nu=((1+\nu W_X)f_*u_v/2,f_*u_w)_X/(v,w)_E$ for $\nu=\pm$. Equations (2),(3) say
$$
              L_+=L_-,\qquad D(x)/\Delta(x)\equiv 2 L_\nu\pmod\lambda
                    \quad(\nu=+,-).                                   \tag{4}
$$
With the fixed R195 identifications each $L_\nu$ contracts the actual two scalar coefficients of the Hom's R130 opposite Gaussian inclusions with $s_\nu=q_{f,\nu}i_{g,\nu}$ on the indicated Frobenius/CM input and output pairing. This statement keeps those coefficients, which may vanish. Formula (4) comes from the two Fourier pairings of **this Hom**, including a globally zero integral crossed endomorphism. R195's adjoint Galois classes concern the two normalized copies before inserting this Hom. In particular if both $s_\nu=0\bmod p$, or one of the necessary Hom arms is zero on either side for either sign, then the valuation of $D(x)$ at $\lambda$ is at least three. No vanishing or nonvanishing of an $s_\nu$ is assumed.

## Local factors in the period comparison

In the actual R130 sum, putting $P=r(D')$ and $\gamma^2=\sigma$ as in the coefficient-trace supplement, the complete unaveraged varying torus sum for the active $r e_x$ is $p\,r e_x(D')$, equal to $\sum_a x^a\gamma^a P$. In terms of $\sigma$ this is the Fourier component of $P$ with the doubled index, with all old weights as in $D'$. There is no residual division by a cyclotomic different in this equality. In the integral geometry $D(x)/p$ is the finite-level degree of this Hermitian projection. In Cai–Shu–Tian pp. 2529–30 and (2-4), pp. 2550–51, the invariant Hom pairing is the finite-level composition divided by the area of the level curve. The R130 level area is $c_{\rm old}p(\ell-1)$: the cover degree is $p$, and the discriminant-$2\ell$ maximal division factor contributes $\ell-1$ relative to fixed level, by their Lemma 2.2. The mass-one normalized local toric factor on the matching division eigenline is $1-\ell^{-1}$. Indeed the two Weil–Deligne factors over the unramified quadratic extension are the unramified sign character and that character times the nontrivial $\theta^{\pm2}$; its uniformizer has sign $-1$ in unitary normalization. Thus the local Rankin, adjoint and quadratic values used in the normalized factor are all $(1+\ell^{-1})^{-1}$, while $\zeta_\ell(2)=(1-\ell^{-2})^{-1}$. The matching matrix-coefficient integral equals one. The product of these three explicitly identified moving geometric factors in the raw height is consequently
$$
       p^2\frac{D(x)/p}{c_{\rm old}p(\ell-1)}(1-\ell^{-1})
                         =\frac{D(x)}{c_{\rm old}\ell}.                 \tag{5}
$$
This calculation is homogeneous in the geometric map and its Rosati adjoint. To use a parametrization into the $\mathbf Q$-simple automorphic variety in the full height formula, its two complex CM summands and the transported polarizations must be identified; (5) does not provide a Hida/Hecke congruence period comparison.

On a packet where R59 also applies, its genuine fixed quartic toric construction pays the raw moving geometric factor $\ell$ and tests $\sum_b x^{2b}\sigma^b y_{137}$. It contains the same active derivative $L'(\rho\tau\theta^{2j},1)$, but its other factor is $L(\rho\tau(\epsilon_{-311}\circ N)\theta^{-2j},1)$. R130's other Rankin value is the fixed $L(E_1,1)$ and the adjoint denominator of the moving representation remains in the normalized Gross–Zagier expression. Thus cancelling the common complex derivative compares the moving geometric factors through $D(x)/\ell^2$, while still retaining the two old tests, the negative central $L$-value, and the actual adjoint and Néron periods. The present result supplies (1)–(4) on the physical numerator of that comparison. Without an integral comparison for the remaining factors it gives no equality of the two point indices and no horizontal nonvanishing.


Primary formula reference: Cai–Shu–Tian, [Explicit Gross–Zagier and Waldspurger formulae](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), Algebra & Number Theory 8 (2014), 2523–2572, Theorems 1.5–1.6, Lemma 2.2 and (2-4). The actual orientation, primitive descent, and full old components are those of R130 and its [coefficient-trace supplement](R130-supplement-the-coefficient-trace-of-the-integral-division-homomorphism.md). The original comparison point and its height factor retain the priority of R59. The distinct split Hecke congruence calculation is in the [R195 second supplement](R195-second-supplement-the-ordinary-hecke-trace-on-the-full-cm-packet.md); no integral polarization comparison between those two realizations is assumed.

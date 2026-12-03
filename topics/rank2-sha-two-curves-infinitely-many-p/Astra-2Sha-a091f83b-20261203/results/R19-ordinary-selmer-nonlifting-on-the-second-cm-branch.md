# R19: Ordinary Selmer non-lifting on a second CM branch through the four fixed elliptic factors

Put $a=137,\ b=219,\ c=ab,\ K=\mathbf Q(i),\ k=\mathbf Q(\sqrt{-c})$, and $N=Kk$. Let $E=E_a:y^2=x^3-a^2x$, and write $V_d=V_pE_d$. Fix the two independent rational points $P_1,P_2\in E_a(\mathbf Q)$ and the two independent rational points $\widetilde Q_1,\widetilde Q_2\in E_b(\mathbf Q)$ used in [R16](R16-four-independent-mixed-cm-heights-on-the-original-mordell-weil-groups.md). In $E(N)$ put
$
 Q_j=(\gamma^2x(\widetilde Q_j),\gamma^3y(\widetilde Q_j)),
 \qquad \gamma=\sqrt{a/b},\qquad R_j=[i]Q_j .
$
Then $P_i\in E(k)^+$ and $R_j\in E(k)^-$, for the signs of $\mathrm{Gal}(k/\mathbf Q)$. In particular, all four are genuine $k$-rational points. The two signs span $E(k)\otimes\mathbf Q$ because the two original rational ranks are two.

## Theorem

For every sufficiently large rational prime $p$ splitting completely in $N$ there is a weight-one cuspidal theta specialization admitting both a $K$-CM and a $k$-CM Hida family. Fix the $k$-CM family and keep the other two modular factors described below at weights $2,1$. Its centrally twisted triple tensor has a rank-four direct summand $\mathcal W$ over the completed local parameter ring $A=L_p[[T]]$, for a finite coefficient extension $L_p/\mathbf Q_p$. As a representation with its ordinary local condition it is isomorphic on the entire formal germ to
$
 \mathcal W \simeq
 \operatorname{Ind}_{G_k}^{G_\mathbf Q}
     \bigl(V_a|_{G_k}\otimes\Theta^-\bigr),\qquad
 \mathcal W/T\mathcal W \simeq V_a\oplus V_b.       \tag{1}
$
The character $\Theta^-$ is the tautological anticyclotomic character of $k$ up to an invertible change of parameter. Here and below extend the elliptic Tate modules to the coefficient field as required.

Use the $f$-dominant Greenberg Selmer complex of this summand, where $f$ is the weight-two form; its specialization is the usual Selmer group on each of the two elliptic factors. Fix an embedding $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_p$. Under Shapiro's identification of its residual Selmer group with the usual $p$-adic Selmer group of $E/k$, the image of
$
 \widetilde H^1_{\rm ord}(\mathbf Q,\mathcal W/T^2)
       \longrightarrow H^1_f(k,V_a)
 \tag{2}
$
meets $\overline{\mathbf Q}\langle P_1,P_2,R_1,R_2\rangle$ only in zero, allowing extension of the $p$-adic coefficients on both sides. Here a point denotes its Kummer class. The first Bockstein has rank at least two over $\overline{\mathbf Q}_p$, already detectable from pairings between the two original Mordell–Weil groups. This asserts a first-order non-lifting for algebraic-coefficient combinations on a fixed density-$1/4$ set of study primes. Its statement about the intersection does not extend to all $p$-adic-coefficient combinations by this proof.

## A cuspidal weight-one form with two genuine theta families

Let $r_a,r_b$ be finite-order anticyclotomic characters of $K$ with $r_d^{1-j}=\chi_d|_{G_K}$ for $d=a,b$, where $j$ is conjugation over $\mathbf Q$. Here is a direct construction. At split 137 use a primitive quartic character of $(\mathcal O_K/137)^\times/\mathbf F_{137}^\times$ (order 136). At inert 3 and split 73 use primitive quartics on the corresponding groups (orders 4 and 72), and multiply their product by the nontrivial character of $(\mathcal O_K/2)^\times$ (order 2). The first recipe is $r_a$, the second is $r_b$. Each product is trivial on the Gaussian units, since the characters evaluate at $i$ to $+1$ at 137 and to $-1,+1,-1$ at $3,73,2$, respectively. The class number of $K$ is one. The characters are conjugate-inverse. On squaring, their local inertia characters are the pullbacks of the two quadratic discriminant characters by norm: at split primes the residue ratios and products have the same square class, and at 3 the unique nontrivial quadratic of $\mathbf F_9^\times$ is the quadratic of $\mathbf F_3^\times$ composed with norm. At 2 use $\chi_b|_{G_K}=\chi_{-219}|_{G_K}$, which is unramified there. Equality on inertia everywhere suffices again by $h_K=1$.

Set $r_c=r_ar_b$. Write $\psi_a$ for the CM character giving $V_a$ by induction. We put
$
 \lambda_0=\psi_a(r_a^jr_c^j)^{-1},\quad
 f=\theta_K(\lambda_0),\quad g=\theta_K(r_a),\quad
 h=\theta_K(r_c).
$
The characters are written in the Tate-module convention. The alternate convention changes all the characters to their duals and uses the corresponding critical twist. In this convention the fixed weight-$(2,1,1)$ central tensor has four induced characters defined by $\lambda_0r_a^{e_1}r_c^{e_2}$ with $e_i\in\{1,j\}$. Starting from $(j,j)$, their labels are $\psi_a,\psi_1,\psi_b,\psi_c$ upon changing neither, only the first, only the second, or both conjugations. In particular the central tensor decomposes into $V_a,V_b,V_1,V_c$, each with multiplicity one.

Let $\rho_h=\operatorname{Ind}_K^\mathbf Qr_c$. This is an irreducible odd Artin representation, since $r_c^{1-j}=\chi_c|_{G_K}\ne1$. It admits the quadratic self twist $\chi_{-4}$ by induction, and the quadratic self twist $\chi_c$ since $r_c\chi_c|_{G_K}=r_c^j$. Hence it admits their product, the character of $k$. An intertwiner for this last twist commutes with $G_k$, anticommutes with an element outside $G_k$, and has scalar square by irreducibility. After enlarging the algebraic coefficient field it has two distinct eigenspaces exchanged by the outside element. Consequently $\rho_h=\operatorname{Ind}_k^\mathbf Q\sigma$ for a finite-order character $\sigma$. Automorphic induction for weight-one theta series (or equality of their unramified Hecke eigenvalues and multiplicity one) shows that the associated primitive modular form is the same $h$.

Both imaginary fields split at the primes in question. For each such field the usual ordinary CM theta construction gives a family through this $h$. In more detail, choose a prime $\mathfrak v$ of $k$ above $p$, let $\Xi_{\mathfrak v}$ be the universal pro-$p$ ray character varying in the one-dimensional extension unramified away from $\mathfrak v$, trivial at the center, and write $\Xi_{\mathfrak v}^{j'}$ for its conjugate over $\mathbf Q$. Discard the finite primes dividing the fixed conductor and class number. The theta series with coefficients $\sigma(\mathfrak a)\Xi_{\mathfrak v}(\mathfrak a)$ on ideals prime to $\mathfrak v$ and the tame conductor is the ordinary CM Hida family. On its arithmetic weights $\ge2$ the series is the ordinary stabilization of the classical algebraic Hecke theta series. The construction and induced representation are described for an arbitrary split imaginary quadratic field in [Castella, §3.1]. In particular its Galois representation is $\operatorname{Ind}_k^\mathbf Q(\sigma\Xi_{\mathfrak v})$. At weight one it gives the ordinary stabilization of $h$. In fact $\rho_h(\mathrm{Frob}_p)$ is scalar: $p$ splits in $K$, and $r_c/r_c^j$ evaluates to $\chi_c(p)=1$. Thus the two CM constructions have the same central stabilization. The explicit induced representations and their actual specializations are available here even though an eigencurve regularity theorem at a simple $U_p$-root would not apply. This phenomenon for Klein-four projective image is also described in [Dimitrov–Ghate, §7.4] as referenced below; the direct character construction supplies what is needed here.

Put $\Delta=\det(\operatorname{Ind}_k^\mathbf Q(\sigma\Xi_{\mathfrak v}))/\det\rho_h$, a character of $G_\mathbf Q$ equal to 1 at the origin. Its square root, constant term 1, exists uniquely in $A$. The critical normalization while varying only $h$ multiplies the triple by $\Delta^{-1/2}$, keeping the Kummer similitude fixed. Since $\Delta|_{G_k}=\Xi_{\mathfrak v}\Xi_{\mathfrak v}^{j'}$, the varying normalized factor is exactly
$
 H_T=\operatorname{Ind}_k^\mathbf Q(\sigma\Theta^-),
 \qquad \Theta^-=(\Xi_{\mathfrak v}/\Xi_{\mathfrak v}^{j'})^{1/2}.       \tag{3}
$
The split local-units description of the ray group shows that the linear coefficient of this character is nonzero, has opposite logarithmic slopes at the two primes over $p$, and is unramified away from $p$. Up to a nonzero change of the tangent parameter it gives the anticyclotomic $\mathbf Z_p$-direction of $k$. Over the formal germ the corresponding change is an isomorphism, since the two universal parameters are related by $1+T\mapsto(1+T)^u$ with $u\in\mathbf Q_p^\times$.

## The exact representation and its local conditions

The tensor $V_f\otimes V_g$ has as one direct summand $B=\operatorname{Ind}_K^\mathbf Q(\lambda_0r_a^j)$; this decomposition is independent of $T$. The corresponding summand $\mathcal W=B\otimes H_T$ of the true triple tensor is, by the tensor identity for induction,
$
 \operatorname{Ind}_k^\mathbf Q(U\otimes\Theta^-),\qquad
 U=B|_{G_k}\otimes\sigma .
$
At $T=0$ it is $V_a\oplus V_b$ by the two conjugations of the last character above. The restriction of $V_a$ to $G_k$ is irreducible: its CM induction over $N/k$ still has distinct inducing characters, because the quotient of $\psi_a$ by its conjugate has infinite order even on $G_N$. The inclusion $V_a\hookrightarrow\operatorname{Ind}_k^\mathbf Q U$ gives a nonzero map $V_a|_{G_k}\to U$ by Frobenius reciprocity. This is an isomorphism by irreducibility and dimensions. Keeping this fixed isomorphism after tensoring with $\Theta^-$ proves (1) at every order. The complementary triple tensor summand similarly specializes to $V_1\oplus V_c$.

At $p$ the ordinary $f$-dominant submodule of the triple tensor is $F^+V_f\otimes V_g\otimes H_T$; this local condition makes no choice between the two weight-one eigenlines of $h$. Since $p$ splits in $K$, the two CM lines in $V_f$ have different Hodge–Tate weights, and $F^+V_f$ is the line of the Tate module corresponding to its formal group. In the summand $B$ the induced decomposition at $p$ selects exactly the line $F^+V_f$ tensored with the corresponding weight-zero line of $V_g$. After twisting by $\sigma$, the fixed isomorphism $U\simeq V_a|_{G_k}$ takes this to $F^+V_a$, since it is the unique line with the formal-group Hodge–Tate weight in this split representation. The isomorphism after (3) tensors this line with $\Theta^-$ at both places of $k$ over $p$. Shapiro's lemma therefore takes the whole local subcomplex to the ordinary elliptic subcomplex at these two primes. Away from $p$ the family character is unramified. Rational-coefficient unramified local conditions agree under induction, including at the primes ramified in $k/\mathbf Q$: this follows either by Shapiro on inertia followed by residue Galois cohomology, or by the equivalent kernel-of-restriction-to-inertia definition (with finite inertia quotient killed by averaging). The same argument applies over $A/T^2$, where the tame inertia action is fixed, so local invariants commute with reduction.

Thus the Selmer complex in (2) is identified with the ordinary Selmer complex of $V_a|_{G_k}\otimes\Theta^-$. At its central fiber the extended ordinary group has no extra local $H^0(V_a/F^+V_a)$: the ordinary unit Frobenius root has complex absolute value $\sqrt p$ and hence differs from one. For the dual one has the same absence of exceptional invariants by self-duality. At the tame primes $E$ has potentially good reduction, and on inertia invariants the Frobenius eigenvalues also have weight one, hence have no eigenvalue 1. These are the usual nonexceptional good ordinary local conditions, giving the Bloch–Kato Selmer group on the central fiber.

## The crossing Bockstein

Let $\ell_k$ be the first derivative of $\Theta^-$ at the origin. In the Selmer complex over $k$ the connecting morphism for
$
 0\to V_a\otimes (T)/(T^2)\to V_a\otimes(A/T^2)(\Theta^-)
       \to V_a\to0
$
is the ordinary anticyclotomic Bockstein. Pairing it by global duality against $H_f^1(k,V_a)$ gives the ordinary height in direction $\ell_k$, up to a common sign (depending on the involution convention). Here are the exact hypotheses and the sign in the comparison. In [Nekovář 2006, §11.3.1] the group $\Gamma=\operatorname{Gal}(k_\infty/k)$ is any $\mathbf Z_p^r$, $r\ge1$. Conditions 11.3.1.1–11.3.1.5 require finite dimensional continuous $\mathbf Q_p$-representations $X,Y$ of $G_{k,S}$; an equivariant perfect pairing $X\otimes Y\to\mathbf Q_p(1)$; the mutually orthogonal Greenberg submodules at $v\mid p$, extended by zero at the other finite places of $S$; $H^0(k_v,X)=H^0(k_v,Y)=0$ for all finite $v\in S$; and $H^0(k_v,X_v^-)=H^0(k_v,Y_v^-)=0$ for $v\mid p$. Take $r=1$ with the anticyclotomic tower, $X=Y=V_a|_{G_k}$ and the Weil pairing, and then extend scalars. The formal-group line is its own orthogonal complement. At $p$ the unit root is not 1 and the other line is a ramified cyclotomic twist of an unramified line, so neither $X$ nor $X^-$ has invariants. At any remaining finite place of $S$, potential good reduction and purity give no Frobenius-invariant vector: if necessary restrict to a good-reduction finite extension, where a Frobenius eigenvalue on the Tate module has complex absolute value the square root of the new residue cardinality. As explained in §11.3.2, the away-from-$p$ zero and unramified complexes then agree after tensoring with $\mathbf Q_p$.

Theorem 11.3.9 under precisely these five conditions identifies the ordinary Bockstein pairing $\widetilde h_{\pi,1,1}$ with $-h_\pi^{\mathrm{norm}}$ in the book's augmentation convention. Explicitly, for a Selmer cocycle $(x,(x_v^+),(\lambda_v))$ its Bockstein is represented by $(-z\cup x,(-z_v\cup x_v^+),(z_v\cup\lambda_v))$, with $z:G_{k,S}\to\Gamma$ the tautological projection. In 11.3.5.3 local class field theory gives $\operatorname{inv}_v(z_v\cup u_v)=\ell_v(u_v)$, where $\ell_v$ is local reciprocity followed by the projection to $\Gamma_v$. Formula 11.3.12 sums the negative of these local terms, giving exactly $-h_\pi^{\mathrm{norm}}$. Applying the differential $\Gamma\otimes\mathbf Q_p\to L_p$ of (3) gives the same equality in the scalar direction $\ell_k$; using the opposite tautological action changes the sign, as in 11.2.9. Neither this cochain formula nor the theorem requires the cyclotomic tower.

For the identification with the de Rham height, [Nekovář 1993, §6.2] allows an arbitrary local $\mathbf Z_p$-extension. Theorems 6.9 and 6.11(2), together with the ordinary description 6.10, identify its universal-norm local splitting with the canonical Pančiskin de Rham splitting for crystalline mixed extensions. Here the representation is crystalline ordinary at both places over $p$. The local extensions defined by $\ell_k$ are ramified since their ramified logarithmic slopes are nonzero; none of the Frobenius powers for $V_a$ or its Weil dual has eigenvalue 1, by purity. Thus the Frobenius conditions in 6.9 hold; its additional condition for an unramified infinite local tower does not arise. For our fixed point divisors one may take disjoint reductions at $v\mid p$ after finitely many exclusions, so their good-reduction mixed extensions are crystalline there. The dual de Rham complement is the unit-root line. Away from $p$ the height uses the unramified local logarithm. Besser, Theorem 1.1, identifies the resulting global mixed-extension height on Kummer classes with the Coleman–Gross height for this same idèle class character and splitting. The only sign needed below is the common sign just described.

Let $\lambda_N$ be the normalized character in R16. Its restriction in the sense of base change is
$\lambda_N=t_p\,\ell_k\circ\mathrm{Norm}_{N/k}$ for a nonzero $p$-adic number $t_p$, since the local logarithmic slopes agree after a common rescaling and global unramified additive characters vanish on the finite class group. Hence on $E(k)$ one has $h_{\lambda_N,N}=2t_p h_{\ell_k,k}$: this is the base-change formula for an idèle character pulled back by norm, or follows from the places-over-a-place formula for local heights. The factor 2 is $[N:k]$. Complex conjugation on $k$ acts by $-1$ on $\ell_k$, so both same-sign blocks of this height vanish. By R16 and functoriality under CM,
$
 h_{\lambda_N,N}(P_i,R_j)
   =h_{\lambda_N,N}(P_i,[i]Q_j)
   =-h_{\lambda_N,N}([i]P_i,Q_j).
$
The four values in the last expression are linearly independent over the embedded $\overline{\mathbf Q}$. Thus the ordinary Bockstein pairing on the four residual points is, up to one common nonzero scalar, a block matrix with diagonal blocks zero and off-diagonal blocks the R16 height matrix and its transpose. In particular its rank is at least two (no determinant of the mixed $2\times2$ block has been assumed nonzero).

Suppose $x=\sum u_iP_i+\sum v_jR_j$ with $u_i,v_j\in\overline{\mathbf Q}$ comes from (2). Exactness forces $\beta(x)=0$, so its height against every one of the four points vanishes. Pairing with $R_1$ gives $u_1=u_2=0$ by the linear independence. Pairing with $P_1$ gives $v_1=v_2=0$ by the same argument for the other off-diagonal block. This proves the asserted intersection. This computation is on the ordinary Selmer complex of a specific nonconstant CM Hida family. It gives no nonvanishing for the central or derived specializations of a diagonal Euler-system class, and no upper bound for either usual Tate–Shafarevich corank.

## Sources

- J. Nekovář, *Selmer complexes*, Astérisque **310** (2006), §§11.1–11.3. [Full text](https://www.numdam.org/item/AST_2006__310__R1_0.pdf).
- J. Nekovář, *On p-adic height pairings*, Séminaire de Théorie des Nombres, Paris, 1990–91, Prog. Math. **108** (1993), 127–202, §§6.2, 6.9–6.11. [Author text](https://webusers.imj-prg.fr/~jan.nekovar/pu/height.pdf).
- A. Besser, *The p-adic height pairings of Coleman–Gross and of Nekovář*, Israel J. Math. **140** (2004), Theorem 1.1. [Author preprint](https://arxiv.org/abs/math/0209006).
- F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, author version of 13 February 2026, §3.1 (CM theta families) and §4.3 ($f$-dominant local condition). [Author PDF](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).
- M. Dimitrov and E. Ghate, *On classical weight one forms in Hida families*, J. Théor. Nombres Bordeaux **24** (2012), 669–690, §7.4 (citing Hida, Theorem 7.1 for the existence of both CM families). [Full text](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.816.pdf). The self twists, fields and character family required in this proof were specified explicitly above.


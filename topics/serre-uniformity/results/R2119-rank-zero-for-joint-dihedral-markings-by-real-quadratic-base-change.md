# A rank-zero criterion for a product of two actual dihedral markings

Let $I,K$ be distinct imaginary quadratic fields, $L=IK$ and $R=L^+$ the real quadratic subfield. Let $\xi$ and $\nu$ be finite-order idele class characters of $I$ and $K$, respectively, both different from their conjugates in the corresponding quadratic extension of $\mathbf Q$. Use **arithmetic** reciprocity to regard these as characters on Galois groups, so a uniformizer maps to arithmetic Frobenius. We switch explicitly to geometric reciprocity when applying Nekovář. Put
$$
 G=\operatorname{Ind}_{G_I}^{G_{\mathbf Q}}\xi,\qquad
 H=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\nu,\qquad W=G\otimes H.
$$
Write $g,h$ for the associated cuspidal weight-one theta series. Their central characters are $\det G,\det H$ in this convention. Take a non-CM cuspidal weight-two newform $f/\mathbf Q$ of character $\omega=\det G\det H$ and Hecke field $E_f$ with a fixed embedding in $\overline{\mathbf Q}$. Its modular abelian variety is $A_f$, with the Hecke action on points normalized so that at a good prime $q$ arithmetic Frobenius on the indicated Tate factor has polynomial $X^2-a_q(f)X+q\omega(q)$. For a point module with $E_f$-action all multiplicities below are taken after extension along this embedding.

**Theorem (proved).** If
$$
 L(f\otimes W^\vee,1)\ne0,
 \tag{1}
$$
then
$$
 \operatorname{Hom}_{G_{\mathbf Q}}\!\left(W,A_f(\overline{\mathbf Q})\otimes_{E_f}\overline{\mathbf Q}\right)=0.
 \tag{2}
$$
Here and below $A_f(\overline{\mathbf Q})$ in a tensor over $E_f$ denotes its rationalization. A sufficient condition for (1) is a nonzero Petersson product of an $f$-vector with the holomorphic product of a $g$-vector and an $h$-vector. Finite adelic translates and finite linear combinations of these vectors are allowed. There is no coprimality condition on the conductors of $g,h,f$. The theorem can equally be applied to their conjugates with all labels conjugated together. Equation (2) for the chosen coefficient embedding suffices for the corresponding joint point projection; independent pairings of embeddings require the corresponding separate nonvanishing statements.

**Proof.** There is a single double coset $G_I\backslash G_{\mathbf Q}/G_K$, since $I\ne K$ and $G_IG_K=G_{\mathbf Q}$. Restriction, the tensor identity for induction, and transitivity of induction give
$$
 W=\operatorname{Ind}_{G_L}^{G_{\mathbf Q}}\theta,\qquad
 \theta=(\xi\circ N_{L/I})(\nu\circ N_{L/K}).
 \tag{3}
$$
In (3), restrictions of Galois characters correspond to the two idele norms. The identity includes multiplicities and remains valid when the four-dimensional induction is reducible.

Write $\epsilon_I,\epsilon_K,\epsilon_R$ for the three quadratic characters of $\mathbf Q$. The determinant formula for index-two induction (transfer times the sign of the permutation representation) gives
$$
 \xi|_{\mathbf A_{\mathbf Q}^\times}=(\det G)\epsilon_I,\qquad
 \nu|_{\mathbf A_{\mathbf Q}^\times}=(\det H)\epsilon_K.
$$
For $a\in\mathbf A_R^\times$ embedded in $\mathbf A_L^\times$, both $N_{L/I}a$ and $N_{L/K}a$ are the diagonal embeddings of $N_{R/\mathbf Q}a$ in the corresponding quadratic ideles. This follows at all places from the action of either involution on $R$, including at split and archimedean places. Thus
$$
 \theta|_{\mathbf A_R^\times}=
 ((\det G)(\det H)\epsilon_R)\circ N_{R/\mathbf Q}
 =\omega\circ N_{R/\mathbf Q}=:\omega_R.
 \tag{4}
$$
The last equality uses the global norm kernel of $\epsilon_R=\epsilon_I\epsilon_K$. In particular, for $\varphi=\theta^{-1}$ and $c\in\operatorname{Gal}(L/R)$,
$$
 \varphi|_{\mathbf A_R^\times}\omega_R=1,\qquad
 \varphi\,{}^c\varphi=(\omega_R\circ N_{L/R})^{-1}.
 \tag{5}
$$
This is exactly Nekovář's relative central-character condition. It applies even if the individual determinants or $\omega$ have order greater than two.

Let $f_R$ be cyclic base change to $R$. It is a cuspidal Hilbert form of parallel weight two and finite totally even character $\omega_R$. Non-CM $f$ cannot have a quadratic self-twist. Moreover $f_R$ is itself non-CM: a two-dimensional representation of a dihedral Hilbert cuspidal form decomposes on an index-two extension, whereas an auxiliary Tate representation of a non-CM $f$ has a nonabelian connected derived algebraic monodromy group and stays absolutely irreducible on every finite extension. For this assertion choose an auxiliary prime at which the quaternion algebra controlling the inner twists splits. The open-image theorem of Momose and Ribet then gives absolute irreducibility on every finite-index subgroup. The Hilbert representation of $f_R$ is the restriction of the representation of $f$ by base change and Chebotarev. See [J. Arthur and L. Clozel, *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula* (1989), Chapter III](https://www.math.toronto.edu/arthur/pdf/30.pdf) and [D. Loeffler, *Images of adelic Galois representations for modular forms* (2017), §2, for the Momose–Ribet theorem with inner twists](https://arxiv.org/abs/1411.1789).

Induction of local Weil–Deligne parameters and (3) identify the complex $L$-functions
$$
 L(f\otimes W^\vee,s)=L((f_R)_L,\varphi,s),
 \tag{6}
$$
in the classical weight-two normalization (the unitary central point is $1/2$). This follows at finite places also with ramification from Artin formalism for the tensor-induced parameter and local Langlands compatibility. At the real places it follows from the same induction of archimedean parameters. Alternatively equality away from the finitely many ramified places suffices for nonvanishing at $s=1$, since tempered local factors in unitary normalization there are finite and nonzero at $1/2$.

To pass to the arithmetic point convention take the complex conjugate of (6) at $s=1$. Thus $L((\overline{f_R})_L,\theta,1)\ne0$. Use the character $\theta$ as an idèle character and denote its geometric-reciprocity Galois version by $\theta_{\rm geom}$. By construction $\theta_{\rm geom}=\theta^{-1}$ on Galois groups in the arithmetic convention of (3). The relative character condition for this conjugate application is the conjugate of (5).

Apply J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), §§0.1–0.9, Theorem A, with totally real base $R$, imaginary quadratic extension $L/R$, relative character $\theta$ and Hilbert eigenform $\overline{f_R}$. The auxiliary coefficient field contains the Hecke field and the character values. His theorem supplies a positive-density choice of coefficient primes $\lambda$ for which an element of $G_R$ fixes the central-character field, acts on $V_\lambda(\overline{f_R})(1)$ with eigenvalues $\lambda_1,\lambda_2$ satisfying $\lambda_1^2=1\ne\lambda_2^2$, and acts nontrivially on $L$. There is no CM-field exception for $f_R$ here. Equations (1) and (6) now give
$$
 H_f^1\!\left(L,V_\lambda(\overline{f_R})(1)\otimes\theta_{\rm geom}\right)=0.
 \tag{7}
$$
Nekovář permits common ramification in the three conductors under (5); see his §0.12. [Theorem A and hypotheses](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf)

For completeness, finite descent in (7) does not require that the splitting field of the induced character over $\mathbf Q$ be abelian. Let $L_\theta/L$ be the finite abelian extension cut out by $\theta$. Then the $\theta$-part of $A_f(L_\theta)\otimes_{E_f}\overline{\mathbf Q}_\lambda$ embeds by Kummer into (7) after scalar extension. Indeed the Tate module factor in our arithmetic normalization is $V_\lambda(\bar f)(1)$ in the cited cohomological convention. At a good prime $q$ its arithmetic Frobenius eigenvalues are $q$ divided by the geometric Frobenius eigenvalues for $\bar f$, giving precisely the two arithmetic roots for $f$ since $\overline{a_q(f)}=a_q(f)/\omega(q)$. Chebotarev and semisimplicity give the identification. Restriction to $G_L$ agrees with that from $\overline{f_R}$. Inflation–restriction and the characteristic-zero averaging idempotent give the twist by $\theta^{-1}$, as in Nekovář §§0.8 and 0.10. Any $G_L$-map from $\theta$ to the rationalized geometric point group has image in the rationalization of $A_f(L_\theta)$ after scalar extension, by finite Galois averaging. Frobenius reciprocity and faithful extension of coefficient fields now give (2). This argument uses the known rational modular quotient $A_f$ and requires no independent existence theorem for a Hilbert modular abelian variety of dimension $[E_{f_R}:\mathbf Q]$.

Finally use the three unitary representations $\pi_f,\widetilde\pi_g,\widetilde\pi_h$, whose central characters multiply to one. An invariant trilinear period on the split quaternion algebra is the integral of an $f$-vector against the complex conjugate of the product of a $g$-vector and an $h$-vector. On weight $(2,1,1)$ holomorphic vectors this is their Petersson pairing up to a nonzero normalization. Ichino's triple-product formula with dual test vectors identifies the absolute square with the central value of these three representations times a finite product of finite normalized local integrals and a nonzero constant. The formula is multilinear for arbitrary finite sums by polarization, or one can first extract a pure tensor with nonzero period. Thus a nonzero period implies (1), with the stated contragredients. [A. Ichino, *Trilinear forms and the central values of triple product L-functions*, Theorem 1.1, Duke Math. J. 145 (2008), 281–307](https://doi.org/10.1215/00127094-2008-052)

## The original four- and $p$-markings

The linear four-frame supplies the two-dimensional dihedral representation $G$ cut out by $\mathbf Q(i,\sqrt[4]{\Delta_E})$ when that extension is dihedral of order eight. Its usual faithful representation is induced from a quartic character $\xi$ over $I=\mathbf Q(i)$, and $\det G=\epsilon_I$. The actual full linear Cartan marking for $p$ supplies $H$ from a regular character of the Cartan on $G_K$ for the actual imaginary Cartan quadratic field $K$. For odd central exponent on $\mathbf F_{p^2}^\times$ one has $\det H=\omega_p=\nu_{\mathrm{Cartan}}|_{\mathbf F_p^\times}$ viewed via the determinant on $E[p]$. On an element outside the Cartan the induced determinant is $-\nu_{\mathrm{Cartan}}(Nz)$ and the elliptic determinant is $-Nz$, which verifies the sign. Here $\nu$ in (3) means the actual arithmetic composition on $G_K$. With $I\ne K$ the theorem thus applies to non-CM $f$ of nebentype $\epsilon_I\omega_p$. For [the joint linear-marking height estimate](R2119-short-joint-correspondences-on-linear-markings-with-unbounded-artin-fields.md) one must still supply the chosen $f$- and $W$-projections; a scalar identity on the abstract Artin representations alone does not ensure this geometric occurrence.

When $K$ differs from the three quadratic subfields of the four-frame splitting field and the order of $\nu/\nu^c$ over $K$ is greater than four, $W$ is irreducible. In fact $(\xi/\xi^c)|_{G_L}$ is a nontrivial quadratic: the extension of $I$ it cuts out lies in that dihedral splitting field and would equal $IK$ if it were killed on $G_L$. The order of $(\nu/\nu^c)|_{G_L}$ exceeds two, since restriction to a degree-two field divides the order by at most two. The three nonidentity elements of $\operatorname{Gal}(L/\mathbf Q)$ change $\theta$ by one of these two nontrivial ratios or by their product, up to inversion. All three changes are nontrivial. Mackey's irreducibility criterion gives the assertion. The proof of the theorem also applies when $W$ splits, but central nonvanishing then requires nonvanishing on every constituent. For example [the coincident-sign four-frame comparison](R2119-the-signed-denominator-character-and-the-odd-four-frame-parity-at-all-eisenstein-levels.md) already gives negative individual root numbers on its matched toric branch.

This reduces the arithmetic part of the four-dimensional test to (1). For an actual uniformity exclusion one still needs nonzero low-level Petersson projections with sufficient geometric multiplicity or a pointwise nonvanishing differential; no uniform bound on their number for variable $I,K,\xi,\nu$ follows from the theorem.

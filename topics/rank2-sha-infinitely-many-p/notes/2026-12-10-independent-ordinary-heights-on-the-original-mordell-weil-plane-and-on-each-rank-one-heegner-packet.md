# Independent ordinary heights on the original Mordell–Weil plane and on each rank-one Heegner packet

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and $\omega=(-1+\delta)/2$. Fix a good ordinary prime $p>5$ and a marking $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. All ordinary heights below use the unit-root splitting and the cyclotomic logarithm normalized by $\log_p p=0$. We use the scalar height in logarithmic units, so a change between degree-normalized and unnormalized heights is rational. Put
$$
  \mathcal L=\overline{\mathbf Q}+
          \operatorname{span}_{\overline{\mathbf Q}}
          \{\log_p u:u\in\overline{\mathbf Q}^{\,\times}\}
                      \subset\mathbf C_p .
$$
Only finite linear combinations occur. We show the following two statements.

* If $P,Q\in E(\mathbf Q)$ are independent modulo torsion, then $h_p(P),b_p(P,Q),h_p(Q)$ are linearly independent over $\overline{\mathbf Q}$ in $\mathbf C_p/\mathcal L$, where $b_p$ is the symmetric polarization of the cyclotomic height.
* Every nontrivial branch in the [fixed three-conductor Rankin product](2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md) has exact cyclotomic $p$-adic order two for **every good ordinary study prime** $p\nmid89q_1q_2q_3$. This extends the [single-place argument](2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md), which assumed $p$ generated the group of units modulo $89^b$. The new statement comes from independence of all embedded cyclotomic heights of the true Heegner line when the Hecke field has several places over $p$.

## An independence assertion for several geometric theta functions

We first give the common argument. Let $B$ be an abelian subvariety of a power of $E$ over $\overline{\mathbf Q}$, stable under simultaneous coordinatewise multiplication by $\omega$. Let $x\in B(\overline{\mathbf Q})$ generate a Zariski-dense cyclic subgroup. For $1\le i\le t$ take finite lists of nonzero homomorphisms $v_{ik}:B\longrightarrow E$ commuting with $\omega$ and define
$$
  D_0=[(0,15)]+[(0,-15)],\quad D_i=\sum_k v_{ik}^*D_0,\quad
  \Theta_i(z)=\prod_k \theta_0(dv_{ik}(z)),\qquad
                   \theta_0(s)=x_E(s)\sigma(s)^2 .
$$
Here $s$ is the additive coordinate for $dx_E/(2y_E)$, and $\sigma$ is the normalized sigma germ. It is the ordinary sigma in this coordinate: the quadratic correction is zero for the cubic CM action, as in [the original mixed-height theorem](2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). The germ $\theta_0$ has value one at zero, and is invariant under $s\mapsto-s,\omega s$. Choose a common positive multiple of $x$ small enough for every evaluation below, call this point $x_0$, and set $z=\log_Bx_0$. Zariski density implies that each $v_{ik}(x_0)$ is nontorsion. Thus the rational functions used below can be evaluated away from their zeros and poles after making the multiple small enough. Define
$$
  e_i=-\phi_{D_i}(x_0)\in B^\vee(\overline{\mathbf Q}),
   \qquad h_i=\log_p\Theta_i(z).
$$
If the $2t$ classes
$$
                 e_1,\ldots,e_t,\ [\omega]^*e_1,\ldots,[\omega]^*e_t
                                                                     \tag{1}
$$
are independent in $B^\vee(\overline{\mathbf Q})\otimes_\mathbf Z\mathbf Q$, then the $h_i$ are $\overline{\mathbf Q}$-linearly independent modulo $\mathcal L$.

Here are details for several classes and one arbitrary linear relation. Form the extension $G\longrightarrow B$ by $\mathbf G_m^t$, the fiber product over $B$ of the extensions of classes $e_i$. Use for coordinate $i$ the rational section of the dual of $T_{x_0}^*\mathcal O(D_i)\otimes\mathcal O(-D_i)$, with its rigidification at the origin. The normalized cube expression gives the rational multiplication factor
$$
 \mathcal C_i(a,v,w)=
 \frac{\Theta_i(a+v+w)\Theta_i(a)\Theta_i(v)\Theta_i(w)}
      {\Theta_i(a+v)\Theta_i(a+w)\Theta_i(v+w)} .
$$
It is a product of the corresponding normalized cube functions pulled back from $E$; rationality over $\overline{\mathbf Q}$ follows from the theorem of the cube with the specified divisors and rigidifications, as in the mixed-height proof. On the common formal neighborhood an analytic group splitting has coordinates $\Theta_i(z+v)/(\Theta_i(z)\Theta_i(v))$ over $\exp_B(v)$. Let $v_0$ be the logarithm of its value at $v=z$. The value of its logarithm at $v=\omega z$ is $\omega v_0$ by linearity; the differential of $[\omega]$ on $B$ is scalar multiplication by the marked $\omega$.

The quantities $r_i=\Theta_i(2z)/\Theta_i(z)^4$ are algebraic. For an elliptic factor this is the rational value $x_E([2]S)(2y_E(S))^2/x_E(S)^4$ at $S=v_{ik}(x_0)$. Also $1+\omega=-\omega^2$ and both symmetries of $\Theta_i$ give the analytic splitting value $\Theta_i(z)^{-1}$ at $\omega z$. In the same algebraic sections take the two algebraic points
$$
               a=(x_0,(r_i)_i),\qquad b=([\omega]x_0,(1)_i).
$$
They are in the logarithm domain, since they differ from their analytic lifts by principal units in the kernels after the chosen shrinking. With $e_{T,i}$ the standard algebraic torus tangents, their logarithms satisfy
$$
              \log_G b-\omega\log_G a
                          =\delta\sum_i h_i e_{T,i}.                 \tag{2}
$$
Indeed the respective logarithms are $v_0-2\sum_i h_i e_{T,i}$ and $\omega v_0+\sum_i h_i e_{T,i}$.

Assume $\sum_i c_i h_i=b_0+\sum_j b_j\log_p u_j$ is a relation with algebraic coefficients and some $c_i\ne0$. Divide each algebraic $u_j$ by an algebraic rational power of $p$ to make it a $p$-adic unit without changing its logarithm. In $G^2\times\mathbf G_m^r\times\mathbf G_a$ take the point $(a,b,(u_j),1)$. Fix an algebraic linear form $\ell$ on $\operatorname{Lie}G$ whose restriction to the torus has coefficients $c_i$, and let $\pi_B$ denote projection to $\operatorname{Lie}B$. By (2) the logarithm of this point belongs to the algebraic linear space given by
$$
 \pi_B(v_2-\omega v_1)=0,\qquad
        \ell(v_2-\omega v_1)=\delta(b_0t_0+\sum_j b_jt_j).
$$
It is nonzero by its projection $z$. Apply the [algebraic-point $p$-adic analytic subgroup theorem, Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768). The identity component $H$ of the provided subgroup contains a positive multiple of the algebraic point and has its Lie algebra in this linear space. The image in $B^2$ lies in the graph of $[\omega]$ by the first equation and connectedness. It is all that graph because $x_0$ generates a dense cyclic subgroup.

Pull the ambient group back to the graph. Its torus is $\mathbf G_m^{2t+r}$, and its additive factor is split. The classes of the first $2t$ torus coordinates are precisely (1). Let $S$ be the torus in the connected affine kernel of $H\to B$. For every integer character of the full torus killing $S$, extension by zero across the additive group makes its pushout class torsion: the character kills the entire connected affine kernel, and the image of $H$ in the pushout gives a splitting after pulling back along the isogeny $H/H_{\rm aff}\to B$. Pullback on $\operatorname{Pic}^0$ by an isogeny has finite kernel. By (1) every such character has zero first $2t$ entries. The character lattice then forces $S$ to contain the complete first $2t$ coordinate tori. For an $i$ with $c_i\ne0$, the tangent with $v_2=e_{T,i}$ alone violates the displayed Lie relation. This proves the asserted independence.

## The three original height entries

Take $B=E^2$, with $x=(P,Q)$. Independence over $\mathbf Z$ of the two rational points implies independence over $K$: apply complex conjugation to any cleared relation and use that the real and imaginary parts on rational points are rational relations after scaling by elements of $K^\times$. This gives Zariski density of $x$. Use the three single maps $v_1(X,Y)=X$, $v_2(X,Y)=Y$, $v_3(X,Y)=X+Y$. Under the product principal polarization, their divisor homomorphisms are twice the matrices
$$
   \begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
   \begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
   \begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
These matrices are independent over $K$. On the dual, $[\omega]^*$ is coordinatewise $\bar\omega$. Thus a rational relation in (1) would give a $K$-matrix of this span killing a multiple of $x$, hence the zero matrix by density. This verifies (1).

For a rational point $S$ taken into the small formal neighborhood, the ordinary cyclotomic height equals a nonzero rational multiple of $\log_p\sigma(\log_ES)$ plus logarithms of algebraic numbers in the same logarithmic normalization. This is the Mazur–Stein–Tate formula, also given in its number-field form in [Balakrishnan–Çiperiani–Stein, §4.1, (4.1)](https://web.ma.utexas.edu/users/mirela/HeightsRegulators.pdf#page=16). Multiply all points by the same integer to satisfy the local component conditions, and divide all heights by its square. Multiplication by $2$ converts the sigma term to $\log_p\theta_0$ up to $\log_p x_E(S)$. The coefficient is common to the three terms. We obtain independence of $h_p(P),h_p(Q),h_p(P+Q)$ modulo $\mathcal L$, and polarization gives the first assertion. In particular no substitution of a nonzero algebraic slope can express one of these three entries in terms of the other two and algebraic logarithms. The condition $\det(h_p(P_i,P_j))=0$ would be a quadratic relation, which this conclusion does not exclude.

## Height components in the original Heegner packets

For each actual rank-one constituent $f_\theta$ of a nontrivial third character, retain the notation of the ordinary comparison. Its cyclic field $D/K$ is dihedral over $\mathbf Q$, $D^+$ denotes the fixed field of one reflection, $d=\operatorname{ord}\theta$, and $B$ is the rational exact-order factor of $\operatorname{Res}_{D^+/\mathbf Q}E$. The Hecke field is $M=(K(\mu_d))^+$, $B$ is $\mathbf Q$-simple and $B(\mathbf Q)_\mathbf Q$ is a line over $M$. Choose an actual rational nontorsion Heegner generator $P$ after a rational isogeny and clearing denominators. Its positive multiples are Zariski dense in $B$: the identity component of the closure of the rational cyclic subgroup is defined over $\mathbf Q$ and is nonzero. Over $\overline{\mathbf Q}$ the variety $B$ embeds in the product of $d$ copies of $E$, with coordinate maps $v_\tau$ indexed by embeddings $\tau:D^+\hookrightarrow\overline{\mathbf Q}$. Simultaneous multiplication by $\omega$ preserves $B$ since it preserves the trace kernel. It commutes with the Hecke action, being central in the endomorphism algebra of the ambient power over $\overline{\mathbf Q}$ and on its isotypic subfactors.

Choose $u_1,\ldots,u_t\in M$, $t=[M:\mathbf Q]$, whose squares form a rational basis of $M$. Squares span $M$ since $4u=(u+1)^2-(u-1)^2$. A common integer clears endomorphism denominators. In the general assertion use the list $(v_\tau u_i)_\tau$ for each $i$; all coordinate maps are nonzero on the exact-order factor, and each $u_i$ is an isogeny. If $\lambda_B$ is the restriction of the product principal polarization, then
$$
                    \phi_{D_i}=2\lambda_B u_i^2 .
$$
This uses the trivial Rosati involution on the totally real rational endomorphism field $M$. Under $\lambda_B$ the dual action of $\omega$ is multiplication by $\bar\omega$. The two commuting fields $K,M$ embed as their compositum in $\operatorname{End}^0_{\overline{\mathbf Q}}B$: their tensor product is a field since $M$ is totally real and $K$ imaginary quadratic, and the multiplication map is unital. Hence the $u_i^2$ are independent over $K$. Any relation in (1) would force $\lambda_B$ times a nonzero isogeny in this field to send $x_0$ to torsion. This proves (1).

The height transfer here includes all embeddings of the point field. Indeed, apply the same number-field formula (4.1) to the point $u_iP$ on the original $E$ over $D^+$, or over its Galois closure and divide out the common repetition. The term at $p$ is the logarithm of the product of all the $\sigma_p(\tau u_iP)$, with every $\tau$ occurring once. Grouping the embeddings above a place gives precisely the corresponding local norm. The terms away from $p$ are rational multiples of logarithms of residue cardinalities, and multiplying by the $x_E(\tau u_iP)$ in passing to $\theta_0$ contributes only algebraic logarithms. One common multiple meets the nonsingular reduction conditions at all bad places and the smallness conditions above $p$. Local changes of Weierstrass coordinates or differentials for minimal models have algebraic scaling and away-from-$p$ corrections of the same allowed kind. At the good ordinary places use the original rational differential. Equivalently on the restriction of scalars the product polarization gives the sum of the conjugate cyclotomic heights. Consequently the $t$ rational scalar heights $h_{\rm cyc}(u_iP)$ are independent modulo $\mathcal L$; there is no complete-splitting requirement on $p$ in the point field.

Write $H_\sigma$ for the embedded components of the $M\otimes\mathbf Q_p$-valued height of $(P,P)$, as $\sigma:M\hookrightarrow\overline{\mathbf Q}_p$ ranges over all embeddings, including all places over $p$. The trace construction for this pairing, using Rosati adjunction, gives
$$
                h_{\rm cyc}(u_iP)=\sum_\sigma \sigma(u_i^2)H_\sigma.
$$
The matrix of embeddings of a rational basis is nonsingular, with entries algebraic in the fixed marking. Its inverse proves that the $H_\sigma$ themselves are independent modulo $\mathcal L$, hence every individual component is nonzero. The ordinary Gross–Zagier argument in the [cyclotomic comparison](2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md) now applies in each completion separately: an auxiliary quadratic field split at $p$ has nonvanishing rank-zero twist, and its two true Heegner traces span the rational rank-one lines; the local unit-root factors are nonexceptional. It follows that $L_p'(f_{\xi\chi},1)$ and $L_p'(f_{\chi^{-1}},1)$ are both nonzero for each nontrivial $\chi$, with the primitive cyclotomic product and the exact trivial branch as in that comparison. This establishes the second assertion at every indicated ordinary prime. The trivial Fourier coefficient still contains $L_p''(E,1)$. No nonzero height determinant on the original Mordell–Weil plane, or infinitude of study primes with finite usual primary group, is inferred from linear independence of its height entries.

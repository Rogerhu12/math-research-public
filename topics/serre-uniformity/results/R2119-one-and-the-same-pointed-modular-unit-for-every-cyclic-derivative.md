# One and the same pointed modular unit for every cyclic derivative

Use the hypotheses on $p,r$ and the curve $Y$ of [the pointed unit test](R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve.md). Take $p$ sufficiently large for the [fundamental Eisenstein system](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md), and fix the identification of its residual submodule with $\mathbf F_p$ by a generator $D_r$. As in [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md) write
$$
            0\longrightarrow \mathbf F_p D_r\longrightarrow M
                   \longrightarrow\mu_p\longrightarrow0
$$
for the actual summand on $J_r$, the Jacobian for a nonsplit-normalizer marking at $p$ and a line at $r$.

On $Y$ fix $\zeta=\zeta_p$ after base change, and for each cyclic subgroup $D$ of order $p^m$ containing $P$ set
$$
  \phi_D:E\longrightarrow E_D=E/D,\qquad Q_D=\phi_D Q,\qquad
                   e_p(P,Q)=\zeta .
$$
The point $Q_D$ is independent of $Q$. On $E_D[p]$ take any $R_D$ satisfying $\widehat\phi_D R_D=P$. Such choices form a torsor under $R_D\mapsto R_D+Q_D$ since the dual has cyclic kernel. Write $\sigma_D$ for this translation. In the frame $(R_D,Q_D)$ use any fixed nonsplit-normalizer marking, and take the actual point with transported $r$-line $C_D=\phi_D C$, subtracting the average over all $r+1$ lines. Denote the corresponding degree-zero class projected to the completed summand by $X_D$. The averaging denominator is a $p$-unit. Write $\kappa$ for residual Kummer.

**Theorem.** There is a scalar $b_{p,r}\in\mathbf F_p$, independent of $m$, such that, over any characteristic-zero field where all the indicated data are defined,
$$
 \boxed{\displaystyle
       \sum_{D\supset\langle P\rangle,\ |D|=p^m}
              (\sigma_D-1)^{p-2}\kappa(X_D)
          =\iota_\zeta\big(b_{p,r}\,e_2 e_r[V_C(P)]\big).}                  \tag{1}
$$
Here $\iota_\zeta$ converts $\zeta$ to $D_r$ and maps into $M$, and the operator on the left translates the marking before evaluating. It need not be realized by a field automorphism at the specialization. The formula applies to differences of $r$-lines by subtraction. In particular it also applies on an intermediate curve of an isogeny path.

If an actual exceptional pair at $p$ with good reduction at $r$ and full mod-$r$ image exists, then **$b_{p,r}\ne0$**. This nonvanishing suffices for applications to every such pair. There is no assumption of good reduction over $\mathbf Q_p$.

## 1. Independence of the marking

The finite cuspidal type implies $N_{\sigma_D}X_D=0$ integrally, as in §3 of the first cyclic derivative. We give details of a further lattice issue. Work initially on the full geometric $p$-level curve with one determinant, variable $r$-line, and the same centered divisors. Their projected maps, as the marking varies, span a torsion-free $\mathbf Z_p$-lattice $\mathcal T$ of rank at most $p-1$. Indeed taking homomorphisms on the Jacobian gives the bound by the finite type, exactly as in §4 of [the fixed-distance rank theorem](R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance.md). Constants in the kernel disappear since we have subtracted the average. Equivalently one can use the homomorphisms on a further full $r$-level curve evaluated on the difference from the average. This gives the same bound on each determinant component. Relations of the homomorphisms in the integral completion can be evaluated on these divisors over any field of definition.

Let $U=\langle\sigma\rangle$ be the order-$p$ unipotent subgroup in the frame. Projection of the Kummer classes to $\mu_p$ sends **every** marking to the same nonzero class on the full geometric curve. It is the centered modular unit $u_r$ up to a fixed nonzero scalar, by the cusp pairing in §2 of the first cyclic derivative. Indeed the product over lines is constant, and the order at a cusp downstairs is $\pm(r-1)$ up to the fixed normalization. A nontrivial geometric cyclic cover of degree $p$ cannot be killed on full $p$-level, whose deck group $\mathrm{PSL}_2(\mathbf F_p)$ is perfect. Further full $r$-level has degree prime to $p$.

In particular $\mathcal T\ne0$. The zero unipotent trace makes it a torsion-free module over $\mathbf Z_p[\zeta_p]$ by $\zeta_p\mapsto\sigma$, hence free of rank one by the bound. Its quotient by $\sigma-1$ is a line, detected by the preceding common projection since all its generators map to the same class. Thus any two of the centered maps differ by $(\sigma-1)S$ with $N_\sigma S=0$. For the integral evaluation assertion one may view these maps as the projected homomorphisms from the full $p$-level Jacobian before applying to the centered divisor. A zero relation on centered maps differs at most by a map through forgetting the $r$-line, which annihilates that divisor. This argument involves no division by $p$.

It follows that $(\sigma-1)^{p-2}\kappa(X)$ is unchanged by altering the marking, since $(\sigma-1)^{p-1}=N_\sigma$ modulo $p$. These identities pull back through any of our isogenies. They hold arithmetically as well: in the frame all marking maps are defined over the base with the given level, and homomorphism relations are checked after geometric extension. On replacing the generator by $\sigma^a$ the derivative is multiplied by $a^{p-2}=a^{-1}$.

## 2. Canonical descent on the open curves

Work over $\mathbf Q(\zeta)$. Over $Y$ take the cover $Y_m$ choosing $D$, followed by the cyclic cover $\widetilde Y_m$ choosing $R_D$. All covers in this paragraph are finite étale on the open curves. Geometric connectedness follows from full geometric level monodromy: the stabilizer of $P$ is transitive on its cyclic lifts, and a lower elementary matrix with entry $p^m$ translates the last outward continuations transitively in a basis beginning along the chosen lift. This can also be checked by lifting a primitive vector of $(\mathbf Z/p^m)^2$ to a determinant-one basis with prescribed reduction. The $r$-level is independent by the Chinese remainder theorem.

On each cover continue to apply $e_r$. It acts by subtracting the normalized trace to the curve with $C$ forgotten, commutes with these base changes and corestrictions, and kills constants. The class
$$
                    (\sigma_D-1)^{p-2}\kappa(X_D)
$$
on $\widetilde Y_m$ is invariant under $\sigma_D$ by zero trace, and has zero projection to $\mu_p$ since the unit is independent of $R_D$. The Kummer class here is the class of the finite étale division torsor of the section, projected by the residual idempotent. It lies in the image of $H^1(\widetilde Y_m,\mathbf F_p D_r)$, uniquely in the $e_r$ part because the ambiguity from $H^0(\mu_p)$ is constant. The invariant lift descends uniquely in the $e_r$ part to $Y_m$. Indeed in inflation-restriction the kernel and obstruction come from the degree-one and degree-two cohomology of the translation group on constant coefficients. Both are pulled back from the identical cover without $C$, so $e_r$ kills both. This argument works also after the indicated field extensions.

Identify $D_r$ with $1$, and corestrict the descended class from $Y_m$ to $Y$, writing the result as $\lambda_m$. In the fiber of this corestriction the restriction is exactly the sum in (1) after mapping the coefficients into $M$. This follows by étale base change and summing over the split fiber, with arbitrary choices of the lifts $R_D$ by invariance.

Changing $\zeta$ to $\zeta^a$ scales the generator by $a$ and the derivative by $a^{-1}$. Changing $P$ to $aP$ with $\zeta$ fixed replaces $(R_D,Q_D)$ by $(aR_D,a^{-1}Q_D)$ and scales the generator in the old coordinates by $a^{-2}$. Any simultaneous marking change drops out by §1. Consequently $\zeta\otimes\lambda_m$ is Galois invariant with $\mu_p$ coefficients, and has diamond pullback $a^2$. It descends to a unique
$$
                  \Lambda_m\in e_2 e_r H^1(Y,\mu_p)
$$
over $\mathbf Q$ since the cyclotomic extension has degree prime to $p$.

## 3. The transfer is stationary

Over $\mathbf Q(\zeta)$ use the correspondence of triples with a further point $P'$ on $E'=E/\langle P\rangle$ satisfying $\widehat\phi P'=P$ for the quotient $\phi$. Let $\alpha$ forget $P'$ and let $\beta$ send the data to $(E',P',\phi C)$. This correspondence is defined over $\mathbf Q$. We have
$$
                     \Lambda_{m+1}=\alpha_*\beta^*\Lambda_m .                \tag{2}
$$
Indeed a cyclic subgroup of order $p^{m+1}$ determines the first outward line on $E'$ and hence a unique generator $P'$ with the given image. The remaining subgroup is cyclic of order $p^m$ containing $P'$. Conversely every such choice gives a cyclic lift since the line is transverse to the reverse edge. The generator in the new calculation is unchanged:
$$
                  e_p(P',\phi Q)=e_p(\widehat\phi P',Q)=\zeta ,
$$
and the composite dual condition is the original one. This identifies the translation torsors, the centered divisors and their descents. Transitivity and base change of trace prove (2).

At any multiplicative cusp the residue of $\Lambda_m$ is zero. Indeed Galois acts transitively on the $\zeta_p^a$ up to sign for a fixed $r$-type. The $r$-type has one cusp for each choice of canonical or noncanonical subgroup by the coprime widths. A rational residue with $\mu_p$ coefficients is invariant, whereas the diamond action prescribes the nontrivial character $a^2$.

At a component cusp take $P=q^{a/p}$. The $p$ choices of $P'$ lie above a single cusp of $\alpha$, totally ramified of degree $p$, since $E'$ has parameter $q^{1/p}$ and one choice is $P'=q^{a/p^2}$. The width at the source downstairs is $p$ or $pr$ according to the $r$-type, so the ramification assertion holds in both cases. Under $\beta$ this cusp goes to the same component label $a$ and same $r$-type, with local degree one: the new Tate parameter is $q^{1/p}$ and the upstairs width relative to $q$ is $p$ times the downstairs width. Corestriction sums geometric residues without a ramification factor, and the pullback by $\beta$ has ramification index one. Hence (2) leaves every such residue unchanged.

All $\Lambda_m$ are therefore equal by compact vanishing in the pointed unit test. That theorem gives their expression $b_{p,r}\,e_2e_r[V_C(P)]$, proving (1).

## 4. Nonvanishing in the exceptional case

Take $m=1$, an actual pair as in the statement, and use sibling differences at the first $r$-level. The restriction of the additive derivative to the translation extension is nonzero for some difference by §§3–4 of the first cyclic derivative, also in full $M$ cohomology there. Passing from the projective data to the actual frames used in (1) preserves this fact. One can adjoin the full initial $p$-frame by a prime-to-$p$ extension (the remaining action is scalar). Once the projective outgoing lines and the initial frame are known, $R_D$ is uniquely specified on its chosen transverse line by the dual condition. Restriction is injective by corestriction. Thus (1) at $m=1$ has a nonzero left side and $b_{p,r}$ is nonzero.

The equality concerns the last translation derivatives summed over each rooted subtree. It does not identify the individual points in characteristic zero.

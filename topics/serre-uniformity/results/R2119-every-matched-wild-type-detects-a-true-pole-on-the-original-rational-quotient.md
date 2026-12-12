# Every matched wild type detects a true pole on the original rational quotient

**Theorem (proved).** Suppose the non-CM actual pair $E,p$ has Cartan normalizer depth at least $n\ge1$. Use $K$, $m=p^n$, $L=m^2$, the actual $G_K$-character $\psi$ and the primitive $H$-character $\widetilde\lambda$ of [the doubled-depth theorem](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md). Put $F=\mathbf Q(E[2L])$ and let $\delta$ be the binary sign. For $a=1$ or $2$ put
$$
           M=aL,\qquad \theta=\psi\,(\delta|_{G_K})^{a-1}.
$$
Let $f$ be any normalized weight-two newform of trivial nebentype at exact level $M^2$ with the matched local type $V_\lambda$ there at $p$, and the binary sign type at two if $a=2$. Write $A_f$ for the rational optimal newform quotient of $J_0(M^2)$, and $e_f$ for the specified complex embedding projector of its Hecke field. Then
$$
             J=j(E)\notin\mathbf Z
       \quad\Longrightarrow\quad
        e_f(A_f(F)\otimes\mathbf C)^{\theta^{\pm1}}\ne0 .            \tag{1}
$$
Both indicated characters occur. This is for the **joint** choice of $f$ and $\lambda$. There is no size bound on the Cartan discriminant, no local good reduction assumption at $p$, and no restriction on the order of a pole at $q$. In particular it includes $q=2m+1$ with pole order exactly $m$.

## 1. Actual markings and the rational maps

Use the whole modular curve $Y$ of ordered full $M$-bases, without fixing the Weil pairing, over $\mathbf Q$. Its geometric components are permuted by determinants. Changes of basis are rational automorphisms; write $R(g)$ for right multiplication on the marking. The pullbacks $R(g)^*$ form a representation. For $a=2$ include $\mathrm{GL}_2(\mathbf F_2)$ by the Chinese remainder theorem, and for $a=1$ omit this factor. In the following $H'$ is $H$ times this optional group and $\Lambda$ is $\widetilde\lambda$ times the optional sign.

For a basis $(A,B)$ define $\pi:Y\to X_0(M^2)$ by the chain
$$
               E/\langle B\rangle\longrightarrow E
                                 \longrightarrow E/\langle A\rangle
$$
with the dual quotient first. The composite kernel is cyclic of order $M^2$ by complementarity of the two lines. This rational map is invariant under the split diagonal group. Denote by $\Phi$ the resulting map to $A_f$ after subtracting the rational cusp infinity and applying the optimal quotient. Write $\Phi_g=\Phi\circ R(g)$. On differentials use the normalized form $f$ pulled back from the optimal quotient; its expansion at infinity is $\sum_{k\ge1} a_k(f)x^{k-1}dx$, $a_1(f)=1$.

Recall why the $p$-orbit of this differential on $Y$ has precisely the finite type of the doubled-depth theorem. The chain moves the newvector to the middle vertex: the congruence condition on the lower-left entry modulo $p^{4n}$ is conjugated by $\operatorname{diag}(p^{2n},1)$ to divisibility of **both** off-diagonals by $p^{2n}$. This gives the split diagonal fixed vector in principal kernel invariants. Equivalently the pullback is the degeneracy map given by the middle lattice in the ordered chain. In the adelic realization on all components, the $p$-translates lie in the $p$-factor of the cuspidal representation of $f$ with the other vectors fixed. By §4 of the doubled-depth theorem this factor at the indicated kernel is the irreducible $V_\lambda$, and its diagonal fixed line is unique. At two the same conjugation for exponent two gives the finite sign vector in case $a=2$. In particular the same statements for $f^\sigma$ use the finite type with character $\lambda^\sigma$. One can also see this conjugation directly since the full disconnected curve and the translate maps on differentials are defined over $\mathbf Q$.

## 2. Why one embedding suffices on the optimal quotient

Suppose the space in (1) is zero for one of the two characters. They are exchanged by an element over the nontrivial element of $\operatorname{Gal}(K/\mathbf Q)$, which commutes with the rational Hecke operators. Thus both are zero. Their simultaneous coefficient conjugates with $f$ are also zero.

Take any actual basis point $P$ on $Y$, transporting $H$ and its character with the basis. For any translate $g$ consider
$$
                      Z_g=\frac1{|H'|}\sum_{h\in H'}
                             \Lambda(h)^{-1}\Phi_{hg}(P).
                                                                    \tag{2}
$$
The coefficients are treated as scalars. Writing $\sigma P=P\rho(\sigma)$ for $\sigma\in G_K$ shows by left multiplication on the summation index that this has point character $\theta$. All points belong to $A_f(F)$.

In fact $Z_g=0$ in the rationalized module with coefficient scalars. To see this for an embedding $f^\tau$, there are two cases. If $\lambda^\tau=\lambda^{\pm1}$, vanishing is exactly the simultaneous conjugate already obtained, using the optional sign's rationality and the two inverse characters. Otherwise the average of the pullback differential of $f^\tau$ is zero identically, since it applies the $\Lambda$-projector to a translate and the finite-type criterion of the doubled-depth theorem excludes that character. This latter argument applies to the homomorphisms from $\operatorname{Pic}^0(Y)$, taking the product of the connected Jacobians over the geometric components. In detail, the maps on Jacobians and the Hecke field action on the quotient are defined over $\mathbf Q$. The map from the rational Hom space to linear maps on rational differentials is injective in characteristic zero and remains injective after extending scalars. The embedding projector on $A_f$ pulls differentials back to the single line of $f^\tau$. Hence the projected average homomorphism is zero. Evaluate it on $P-C$ for a cusp $C$ in the same component. The images of $C$ vanish after rationalization by Manin–Drinfeld, giving the same conclusion for (2). This proves vanishing for every embedding, without requiring an integral Hecke embedding projector.

## 3. The chosen cusp and the first differential

Fix a true pole $q$. In a Tate chart after at most a quadratic twist, take the basis $A=\zeta_M,\ B=q_E^{1/M}=x$ in multiplicative notation. This is a geometric marking of the given $E$, and an isomorphism differing by the common sign has the same moduli point. The matching data are transported to this basis. On the full curve it specializes to the cusp $C$ of this chart; all these cusps are defined over $\mathbf Q(\mu_M)\subset F$. The parameter $x$ is a uniformizing parameter **on the curve**; its value at the point can have arbitrary positive valuation. In the chain of §1 the source is $\operatorname{Tate}(x)$ with full multiplicative kernel $\mu_{M^2}$. Thus the expansion for the unshifted pullback is exactly the expansion in §1. The $p$-unipotents acting trivially on the optional binary basis multiply $x$ by the $L$th roots of unity, since they add multiples of $a A$ to $B$. Measure additive digits by this actual rotation of $x$. With this convention the additive projector $e_1$ on differentials keeps the term of index one. All other primitive projectors have zero coefficient there.

Choose a simultaneous conjugate of the data so the inducing progression contains digit one, as in §3 of the doubled-depth theorem. The marking and the measuring root remain fixed. The assumed vanishing persists for this simultaneous conjugate; the additive averaging coefficients are chosen **after** that choice. In (2) now average also over $g$ in this unipotent group with the coefficients of $e_1$. The resulting differential is
$$
               P_\Lambda e_1\,\pi^* f
$$
with coefficient $1/m$ at $dx$ in the cusp chart, by the projector formula in that theorem. The optional binary projector acts identically on the binary factor. The coefficient is a $q$-unit. All averaging denominators are units at $q$, since $q\ge2m-1>p+1$ and the full marking group has no such prime divisor.

## 4. From torsion to first order, without a logarithm radius

In the last average replace each $\Phi_{hg}(P)$ by $\Phi_{hg}(P)-\Phi_{hg}(C)$. Denote the resulting linear combination by $Z$. It vanishes after rationalization by §2 and Manin–Drinfeld. Choose a finite local coefficient ring $\mathcal O$ (the integers of a finite extension of $\mathbf Q_q$) containing all averaging coefficients and Fourier coefficients. By [the no-torsion theorem](R2119-no-true-pole-torsion-in-a-wild-supercuspidal-quotient-over-the-original-marking-field.md), $A_f(F)[q]=0$. Hence $Z=0$ already in $A_f(F)\otimes_{\mathbf Z}\mathcal O$. Indeed the prime-to-$q$ torsion tensors to zero, and the torsion-free part injects after inverting $q$. This does not require $C$ to transform by the character of the point.

The differential $f$ is integral on the optimal quotient at $q$. To justify the lattice assertion, $X_0(M^2)$ has good reduction there and the normalized expansion at infinity is integral. The $q$-expansion principle, or reduction of a minimal integral multiple on the smooth geometrically connected special fibre, gives integrality on the modular curve and its Jacobian. The quotient has connected kernel. By Bosch–Lütkebohmert–Raynaud, [*Néron Models* (1990), §7.5, Theorem 4(iii)](https://www.math.stonybrook.edu/~kamenova/homepage_files/Bosch_Raynaud_Neron_Model_tc.pdf#page=194), the exact sequence extends to abelian schemes over $\mathbf Z_q$ since $1<q-1$. Thus pullback of differentials is saturated. This is applied before ramified coefficient extension and remains true afterwards.

Pass to a common finite local extension containing the point, the chart and the coefficients. The individual differences in $Z$ belong to the subgroup of points reducing to zero modulo the ideal $(x)$: the marking maps extend at the prime-to-level cusp, and specialization at $x=0$ gives the individual cusp images. Tensoring this subgroup inclusion with $\mathcal O$ preserves injectivity by flatness over $\mathbf Z$. In local parameters of the abelian scheme, reduction modulo $(x)^2$ is additive on that subgroup. Evaluate its first-order class against the integral differential just established, multiplying the scalar coefficients in the common local ring. The result is zero since $Z=0$. But the differential computation of §3 gives
$$
                             x/m\bmod(x)^2\ne0 .
$$
This contradiction proves (1). It uses neither a lower bound on the valuation of $x$ beyond positivity nor a division by a Hecke congruence ideal.

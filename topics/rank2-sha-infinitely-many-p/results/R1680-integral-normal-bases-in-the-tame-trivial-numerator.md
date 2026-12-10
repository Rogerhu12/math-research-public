# R1680 — Integral normal bases in the tame trivial numerator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-integral-normal-bases-in-every-deep-cylinder-of-the-original-tame-trivial-numerator.md)。以下保留全部证明正文。

# Integral normal bases in every sufficiently deep cylinder of the original tame-trivial numerator

Let \(q=\pi a\) be a sufficiently large split ordinary prime of \(K=\mathbf Q(\sqrt{-3})\), with native place \(\pi\). Use the degree-ninety section \(C=\sigma^{90}P_{225}(x^3)\) on \(E_1\) and the native measure with this numerator. On the group of units push the measure forward by the quotient by the **whole** Teichmüller group \(\mu_{q-1}\). Write \(u_{s,r}\) for its mass at the image of \(G^r\bmod q^s\), where \(G>1\) is a primitive root modulo \(q^2\). The index is periodic modulo \(q^{s-1}\). The sum defining \(u_{s,r}\) uses all \(q-1\) unit classes above that image. Write \(P_s=K(E_1[a^s])^{\mu_{q-1}}\) for the resulting wild division field, in the equivariant sigma normalization, and use its completion at the chosen native place. Fixed native scalars in the Fourier formula are units and are retained in the mass. See the [opposite-ray Fourier formula](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) and the [cyclic primitive](../notes/2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md).

For every fixed finite Laurent polynomial \(D\) of shifts with integral native coefficients fixed by a finite power of Frobenius and with nonzero reduction, one has
\[
                      v_\pi((D\,u_s)_r)=0
              \quad\text{for all } r,\ s\ge s_0(q,G,D).
\tag{1}
\]
Here each monomial shifts \(r\) by its exponent. Formula (1) also holds for any fixed nonzero integral section of the same rigidified power whose reduction is nonzero and whose mass formula uses the same marked lifts. In particular it holds for the actual reference in this frame.

The total augmentation of the numerator on the units is zero. Denote its Iwasawa element by \(U(T)\) in a coordinate for the wild generator given by \(G\). Thus \(U(T)/T\) is integral. If the actual native first logarithmic moment \(m_\pi\) vanishes, then its augmentation also vanishes. In this case all the cylinder masses of \(U(T)/T\) are units at every sufficiently deep layer. In the cyclic-difference convention one can reverse the generator and translate the indices. The primitive used here satisfies
\[
               x_{s,r+1}-x_{s,r}=u_{s,r},\qquad \sum_r x_{s,r}=0 .
\tag{2}
\]
It is the unique solution with zero mean in characteristic zero. It agrees, up to the fixed convention above, with the projection of \(U(T)/T\), since this projection satisfies the difference equation and has zero augmentation. In particular the \(x_{s,r}\) are compatible on pushing down in \(s\).

Both assertions have an integral basis consequence. Fix \(s_0\) sufficiently large for the assertion being used and for the native decomposition group to contain \(\operatorname{Gal}(P_s/P_{s_0})\) for every \(s\ge s_0\). Above **each** cylinder at \(s_0\), the \(q^{s-s_0}\) masses of the deeper cylinders give an integral normal basis of the corresponding unramified local extension over the completion at \(s_0\). This holds for \(u\), for \(D u\) with coefficients in the base completion, and, under \(m_\pi=0\), for \(x\). If fixed coefficients require a larger unramified constant field, take that base change and choose \(s_0\) beyond its intersection with the tower. In particular this is a statement about the actual reduction of all the conjugates inside a cylinder.

## The simultaneous marking of the tame orbit

Use the rigidified punctured dual theta line \(X=(\mathcal O([O])^\vee)^\times\) and its marked points \(x_Q\) over the opposite étale \(q\)-power torsion. The cubical map \(F=[G]^\sharp\) sends \(x_Q\) to \(x_{GQ}\) and raises a fiber to the power \(G^2\). The original degree-ninety section evaluates as a function on \(X\), homogeneous of degree 90. These markings and their integral good reduction are those of the [fixed-stride construction](../notes/2026-12-10-fixed-stride-unit-digits-of-the-unshifted-logarithmic-directions-on-the-original-native-ray.md). Choose representatives \(\epsilon_1,\ldots,\epsilon_d\) for \(\mu_{q-1}/\mu_6\), \(d=(q-1)/6\), in the opposite \(q\)-adic scalar ring. The original full tame mass, after the common native unit normalization, is
\[
                  6\sum_{i=1}^d C(x_{\epsilon_i Q}).
\tag{3}
\]
The lifts of the \(q-1\) labels in this formula are their actual actions on the étale division line. Only the six physical CM rotations have been combined. Shifting \(r\) by \(j\ge0\) amounts to pulling back each summand by \(F^j\). A Laurent polynomial can first be shifted so that its exponents are nonnegative.

Work over the algebraic closure \(k\) of the native residue field. Let \(A\subset E_1^d\) be the Zariski closure of the subgroup
\[
            Q\longmapsto(\epsilon_1 Q,\ldots,\epsilon_d Q)
\]
of all étale \(q\)-power torsion. It is a connected abelian subvariety since the image of the divisible group in the finite component group is trivial. Each projection to \(E_1\) is surjective and every projection to a pair of distinct coordinates is surjective onto \(E_1^2\). Otherwise an elliptic subgroup in that pair yields a nonzero endomorphism relation between its two components, by passing to the isogeny category of \(E_1\). The reduction is ordinary with geometric endomorphism ring \(\mathcal O_K\). On the étale division line this would give \(\epsilon_i/\epsilon_{i'}\in K\); a root of unity in \(K\) belongs to \(\mu_6\), contrary to the choice of representatives.

Consider any sequence of primitive starting points of unbounded depths and the full orbits under a fixed stride \(G^e,\ e>0\). The base projections of these orbits have dense union in \(A\), even on discarding finitely many depths. Indeed the closure of the powers of \(G^e\) in \(\mathbf Z_q^\times\) contains \(1+q^b\mathbf Z_q\) for a fixed \(b\). On layer \(s\) the orbit then contains a coset of the entire diagonally marked subgroup of order \(q^{s-b}\). More precisely the whole projected orbit is a union of such cosets, and its tail closure is invariant under translation by the whole divisible marked subgroup. The stabilized tail closure therefore equals \(A\).

## Linear independence on a periodic component

Restrict the product of the \(d\) punctured lines to \(A\). If a fixed polynomial \(D\) as above gives zero on complete native Frobenius orbits at arbitrarily deep layers, it gives zero on complete fixed-stride orbits of tuples in this product. Indeed the native Frobenius scalar \(\psi_{E_1}(\pi)\) in \(\mathcal O_{K_a}^\times\) is not a root of unity (its complex norm is \(q\)). The closure of a fixed power of it is open in the unit group. Choose \(e\) so that \(G^e\) lies in this closure. Including a power that fixes the coefficients does not affect this argument. The common normalizing scalar in (3) lies in the native ground field. The zero set of \(D u\) contains the stabilized tail closure of the resulting lifted orbits. Since the diagonal cubical map \(F^e\) is finite and permutes each finite orbit, this closure is invariant with surjective action. It has a periodic irreducible component \(Z\) dominating \(A\). This follows by following the dominating components under the finite map on the finite set of components, or by taking a dominating component of largest dimension. Write \(l>0\) for an iterate of \(F^e\) preserving \(Z\), using \(F^l\) for this iterate.

Choose rational frames on the bases of the punctured lines and let \(t_i\) be the corresponding nonzero fiber coordinates. The functions
\[
                    t_i^{90G^{2j}}\quad(1\le i\le d,\ [X^j]D\ne0\bmod\pi)
\tag{4}
\]
are pairwise nonproportional on a geometric generic component over \(k(A)\). Here is the divisor argument. If the ratio of two of them is algebraic over \(k(A)\), adjoining that ratio defines a finite extension and a rational section of the pullback of the corresponding difference \(\mathcal M\) of the two powered theta lines to the normalization \(Y\) of \(A\) in that extension (changing both line signs has no effect). Under \(F^l\) the ratio is carried to its \(G^{2l}\)-th power times the cubical frame factor from \(k(A)\). The finite field extension is therefore preserved under pullback, inducing a finite self-map \(g\) of \(Y\) over \([G^l]\) on \(A\). Explicitly on affine sets the lift follows from integral closure. It is proper with finite fibers because \(Y\to A\) is finite and \([G^l]\) is finite. For the divisor \(D_Y\) of the rational section the exact cubical law gives
\[
                  g^*D_Y=G^{2l}D_Y .
\]
For every prime divisor of \(Y\) the ramification index of \(g^n\) is bounded by \([k(Y):k(A)]\) uniformly in \(n\): compare the two sides of \(Y\to A\) composed with \(g^n\) or \([G^{ln}]\), and use étaleness on \(A\). The maximum absolute coefficient of \(D_Y\) now gives \(D_Y=0\). The pullback of \(\mathcal M\) is trivial on normal \(Y\), so \(\mathcal M\) is numerically trivial on \(A\). For equal \(i\) and distinct \(j\) this contradicts the positive degree in that coordinate. For distinct \(i\) restrict to a curve in a fiber of one coordinate mapping onto the other, using the pairwise surjectivity proved above. This proves the assertion for any algebraic generic constants, since proportionality over them implies algebraicity of the ratio over \(k(A)\).

Use the following power independence observation on the function field \(H\) of a geometric generic component with algebraically closed constant field \(k_0=\overline{k(A)}\). If \(f_1,\ldots,f_t\) are nonzero and pairwise nonproportional, then in any progression \(r=u+bj>0\) some powers \(f_i^r\) are linearly independent over \(k_0\). Take independent generic points \(z_1,\ldots,z_t\). The products \(\lambda_\tau=\prod_i f_{\tau(i)}(z_i)\), indexed by permutations, have distinct \(b\)-th powers since the ratio for two distinct permutations varies in at least one independent coordinate. The determinant of the evaluations of \(f_i^r\) is \(\sum_\tau\operatorname{sgn}(\tau)\lambda_\tau^r\). A Vandermonde matrix on \(\lambda_\tau^b\) shows it cannot vanish for the whole progression. Furthermore a finite set independent over \(k_0\) is independent over \(H^{q^v}\) for some \(v\). Indeed ranks over these decreasing subfields stabilize, and the normalized coefficients of a minimal dependent set would then be unique and belong to their intersection, which is \(k_0\). It follows that all exponents congruent to this \(r\bmod q^v\) give independence over \(k_0\): each factor \(f_i^{r'-r}\) lies in \(H^{q^v}\).

The powers of \(G^{2l}\) contain \(1+q^{b'}\mathbf Z_q\) in their closure. Take the progression \(r\equiv1\bmod q^{b'}\) in the preceding observation, applied to (4). Some actual exponent \(G^{2ln}\) therefore gives linearly independent powers over \(k_0\). But the vanishing equation for \(D u\) on \(Z\), pulled back by \(F^{ln}\), is precisely a linear combination of these powers with coefficients in \(k(A)\). Every coefficient is nonzero because the projection to its own \(E_1\) is surjective, the section has nonzero reduction and the cubical frame factors are nonzero. This contradiction proves (1).

## The primitive and its full relative trace

If a coefficient in (2) is a nonunit at arbitrarily deep layers with \(m_\pi=0\), then so are all its conjugates under the decomposition group; the sum in (2) fixes the solution equivariantly. As above this group contains a fixed-stride orbit at every layer. The difference between two such coefficients separated by that stride is the sum of the intervening \(e\) masses. This contradicts (1) with \(D=1+X+\cdots+X^{e-1}\). This proves the assertion for \(x\).

Finally take any fixed coarse cylinder at the chosen \(s_0\). Local Galois transitivity on all its refinements follows from the same open Frobenius subgroup. For \(z\) equal to the mass of a chosen refinement, the trace down to \(s_0\) equals the original coarse mass, by compatibility. It is a unit by the preceding results. In a finite cyclic residue extension of degree \(q^k\), the conjugates of an element give a normal basis exactly when its trace is nonzero. Indeed every nonzero ideal of the group algebra in characteristic \(q\) contains the norm element \((\sigma-1)^{q^k-1}\), so the map taking a group element to the conjugate has zero kernel. Reduction and the determinant criterion lift this to an integral normal basis. The argument applies equally to the shifted masses and to the compatible primitive under its stated hypothesis.

The reference inverse in the physical quotient is an Iwasawa convolution of unbounded length. A fixed Laurent polynomial in (1) gives the stated unit and basis results on the marked numerator. Extending them to that inverse would require estimates for the whole convolution at increasing depths.

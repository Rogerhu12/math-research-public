# R4167 — A fixed weight-two supersingular pairing and a unit inverse-square trace for the original Fermat first digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-weight-two-supersingular-pairing-and-a-unit-inverse-square-trace-for-the-original-fermat-first-digits.md)。以下保留全部证明正文。

# A fixed weight-two supersingular pairing and a unit inverse-square trace for the original Fermat first digits

Let $X=X_0(27)$, and write $f_0=\theta(D)$ for its normalized weight-two cusp form. Fix a sufficiently large inert prime $p$ and work in characteristic $p$. Let $A$ denote the weight-$p-1$ Hasse invariant normalized to have Fourier expansion one. The differential associated to $f_0$ is nowhere zero on the compact genus-one curve $X$. On its function field write $\partial$ for the invariant derivation with expansion $(q\,d/dq)/f_0$, and put $H=A/f_0^{(p-1)/2}$. In the open modular curve the simple zeros of $H$ are precisely the supersingular points. All sums below are over the geometric supersingular points, with one point per $\Gamma_0(27)$ class. Their common stack stabilizer factor can be omitted in a ratio.

There is an unconditional unit in $\mathbf F_p$,
$$
                         \sum_{H(P)=0}\frac{1}{\partial H(P)^2}\ne0.      \tag{1}
$$
The [short integral Hecke calculation](../notes/2026-12-14-a-short-integral-hecke-projection-and-a-positive-integer-supported-on-small-primes-for-each-original-fermat-first-digit.md) supplies, before projection, two actual Fourier-expansion forms $F_{q,p}$ of weight $p+3$ for the old colors $q=19,37$. Their normalization is specified below. Write $R_{q,p}=F_{q,p}/f_0^{(p+3)/2}$ as rational functions on $X$. These have poles only at the cusps. The signed readings of the two original Fermat curves satisfy
$$
 \frac{U_{q,p}}p
   =-\frac{\displaystyle\sum_{H(P)=0}
                         R_{q,p}(P)/\partial H(P)^3}
                {\displaystyle\sum_{H(P)=0}1/\partial H(P)^2}
                              \quad\text{in }\mathbf F_p.              \tag{2}
$$
The same fixed weight-two differential gives the test for both colors. The sums use the complete supersingular divisor of the fixed modular curve, including its nonrational points.

## The whole classical block and its restriction to supersingular points

Put $k=p+3$ and $f=\theta(D^{p+2})$. Its classical Fourier expansion reduces exactly to $\Theta f_0$, with $\Theta=q\,d/dq$. Indeed for every integral ideal $\mathfrak a$ prime to $3p$, $D(\mathfrak a)^p\equiv\overline{D(\mathfrak a)}$ at the inert place and hence $D(\mathfrak a)^{p+2}\equiv N\mathfrak a\,D(\mathfrak a)$. Contributions at indices divisible by $p$ vanish on both sides by inertness, and there is no coefficient at multiples of $3$.

On the full classical space $S_k(\Gamma_0(27))$ the generalized residual good Hecke eigenspace of $f$ has dimension one for large $p$. We give details since a perfect pairing on the supersingular set by itself does not give a unit norm on a single eigenvector. The residual system of $f$ is a cyclotomic twist of that of $f_0$. Its Artin conductor exponent at $3$ is three: $f_0$ has finite inertia there of fixed order, and for large $p$ its inertial representation and the ranks of invariants of all ramification groups survive reduction. Thus forms old from levels below $27$ cannot contribute, since reduction does not increase the prime-to-$p$ conductor. A newform of trivial central character and conductor exponent three at $3$ is discrete series. Regular principal series with unramified central character have even conductor exponent, and special representations and their twists have exponent one or an even exponent. Hence each relevant characteristic-zero form transfers to the definite algebra of discriminant three.

For completeness allow *all* conductor-three local types in the transfer at $3$, including both allowed unramified twists. They give finitely many irreducibles of $B_3^\times/\mathbf Q_3^\times$ through a fixed finite quotient. For each use its multiplicity space, taking invariants after tensoring with its dual. This counts a local representation once. The exactness of these old operations and of the finite stabilizer invariants holds in large residue characteristic. Use at $p$ the normalized high coefficient $\det^{-(p+1)/2}\operatorname{Sym}^{p+1}$ with its Legendre determinant twist, or its dual. Undo the corresponding good-prime normalization on all constituents together, as in the [integral extreme transfer](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md). The three residual coefficient weights are the trivial module, $\det\operatorname{Sym}^{p-3}$ and $\det^{-1}\operatorname{Sym}^2$ up to duality. The last two are excluded for every old type: the norm-one inertia element of order three has trace $2$ there, as follows from the ordinary and nonordinary inertia formulas in classical weights $p-1$ and $4$. The marked old trace is $-1$. For the trivial coefficient, the sum of the old multiplicities in this residual system is one, since $S_2(\Gamma_0(27))$ has dimension one. Automorphic characters on the definite algebra have reducible good residual system and do not contribute. Reindexing the local types by the finite unramified-at-$3$ norm twist permutes the list. Exactness now gives total localized rank one, already attained by $f$. This proves the claimed dimension on any full integral Fourier lattice after reduction. The same weight-four inertia computation excludes $S_4(\Gamma_0(27))$ from the classical marked system: multiplication by $A$ changes no good Hecke normalization modulo $p$ between weights $4$ and $p+3$.

Write $\omega$ for the Hodge bundle, $\mathcal C$ for the cusp divisor and $Z$ for the supersingular divisor. Restriction of $\omega^k(-\mathcal C)$ to $Z$ is surjective on global sections. Its kernel on global sections is $A\,S_4$, and the possible obstruction is $H^1(X,\omega^4(-\mathcal C))=0$ by Kodaira–Spencer and Serre duality, since its dual is $H^0(X,\omega^{-2})$. Classical forms lift these sections in the good characteristic by the same vanishing for $\omega^k(-\mathcal C)$. The good-prime Hecke operators preserve the exact sequence. Thus on the entire space of functions on $Z$ of weight $k$ the generalized marked eigenspace is a single line, spanned by $f|_Z$. This argument uses the fixed $\Gamma_0(27)$ curve throughout.

## The characteristic-$p$ pairing

Let $\kappa=\mathrm{KS}^{-1}(dA)|_Z$, with the derivative of the section taken at its zeros. It is a nowhere-zero section of $\omega^{p+1}|_Z$ and is independent of the connection used to express that derivative. If $\phi:E\to E'$ is an isogeny of good degree $l$, use compatible differentials $\phi^*\omega'=\omega$. Then the numerical values satisfy
$$
                       \kappa(E',\omega')=l\,\kappa(E,\omega).
$$
Indeed $\phi$ commutes with Verschiebung and transports $A$ with the compatible Hodge frames. For Kodaira–Spencer, the value attached to a differential $\eta$ is the cup product $\langle\eta,\nabla\eta\rangle$. On the isogeny correspondence the value for the source frame is $l$ times the value for the target frame since pullback multiplies the polarization pairing by $l$. Comparing the derivatives of the equal Hasse functions at their zeros gives the displayed factor. This argument applies over the étale good isogeny correspondence and includes the cyclic level structure.

For $F,G$ of weight $k$ on $Z$, set
$$
         B(F,G)=\sum_{x\in Z}\frac{F(x)\,G(x)^p}
                          {\kappa(x)^k|\operatorname{Aut}(x)|}.
$$
The weights cancel for every choice of differential. The pairing is perfect, linear in the first variable and Frobenius-semilinear in the second. For good primes $l$, $T_l$ is self-adjoint. In the convention $T_l=l^{-1}\sum_{\phi}(\text{value with compatible differential})$, the summand for the reverse isogeny takes the original differential divided by $l$. Its second value therefore gains $l^{kp}$ and its denominator gains $l^k$. These agree in characteristic $p$. The reverse level structure is the original cyclic subgroup, and the stabilizer factors give matching isogeny masses. All good Hecke operators are consequently self-adjoint. Since the marked eigenvalues are in $\mathbf F_p$, its line is orthogonal to every other generalized eigenspace: for each such space choose a good Hecke operator whose residual eigenvalue differs, and apply a sufficient power of the corresponding difference. Perfection and dimension one imply $B(f,f)\ne0$.

As $X$ has genus one, its nonzero invariant differential trivializes its canonical bundle. In the open curve it is represented by $f_0$. The rational identity
$$
           \Theta f_0=c\,f_0^{(p+3)/2}\partial H,\qquad
                                 c=-\frac{2}{p-1}
$$
follows from the Fourier expansions of $A$ and $f_0$. At $Z$ one has $\kappa=f_0^{(p+1)/2}\partial H$, since differentiating the factor $f_0^{(p-1)/2}$ contributes a multiple of $H$. It follows that $f|_Z=c f_0\kappa$. In the norm $B(f,f)$ this gives $c^{p+1}\sum_{P\in Z}1/(\partial H(P)^2|\operatorname{Aut}(P)|)$. The modular group $\Gamma_0(27)$ has no elliptic points and all geometric stabilizers on the open curve have order two for large $p$. For example, any additional automorphism would preserve a cyclic $27$-subgroup and have order $3,4$ or $6$. At good characteristic $p>3$ these correspond to embeddings of the quadratic orders of discriminant $-3$ or $-4$ preserving a cyclic submodule of order $27$, excluded by the same congruences for elliptic points, independently of $p$. This proves (1), and Galois invariance gives its stated field.

## The coefficient of the original divided test

Use the averaged integral seed of the short Hecke calculation, with raw reduction $\phi_0(i)L_s$ in each fixed definite component, and its old scalar passive value one. Let $\lambda$ on the integral classical Hecke algebra be evaluation of the true divided active high test on the Hecke transform of this seed, applying the normalization from the classical to the definite algebra. Thus
$$
 a_n(F_{q,p})=\lambda(T_n^{\rm cl})
 = (n/p)n^{(p+1)/2}\,
 \left\langle d_q^{\rm high}/p,T_n^{\rm def}\,\mathrm{seed}\right\rangle
                    \pmod p,\qquad (n,3p)=1 .
$$
The test includes the real phase and all fixed old averages. The linked calculation proves its divisibility in every raw old component, the integrality of $\lambda$ on the full classical Hecke algebra of this packet, and Fourier duality with its $q$-expansion lattice. It therefore gives an actual residual form, viewed inside the full $S_k$, and the indicated good coefficients determine it. Extend the projector to the full space using its unique marked block. If $\epsilon$ is the projector and $e$ the common marked character, coefficient evaluation gives $T_n \epsilon F_{q,p}=\lambda(\epsilon)e(T_n) f$, equivalently $\epsilon F_{q,p}=\lambda(\epsilon)f$. The local transfer gives $U_{q,p}/p=-2\lambda(\epsilon)$ modulo $p$ with the chosen seed.

Restrict to $Z$ and apply the perfect pairing. We have $\lambda(\epsilon)=B(F_{q,p},f)/B(f,f)$. In the numerator insert $f=c f_0\kappa$ and $F_{q,p}=R_{q,p}f_0^{(p+3)/2}$. The resulting scalar integrand is $c^p R_{q,p}/(\partial H)^3$. Dividing by the previous norm and multiplying by $-2$ gives (2), since $-2/c=p-1=-1$ in the residue field. This computes the marked projection by a geometric trace; it does not assert that either signed numerator is nonzero on infinitely many inert primes.

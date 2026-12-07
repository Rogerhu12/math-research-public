# The complete residual angular quotient and the integral first moment in the Igusa tower

Retain the fixed split study prime \(p\), \(k=\mathbf F_s\) with \(s=p^t,\ p\nmid t\), the framed points and the original two sections of R172. Put \(m=p^a\), \(a\ge1\). Take an auxiliary split prime \(Q\equiv1\bmod 8m\), and a surjection \(j:\mathbf F_Q^\times\to\mathbf Z/m\) with \(j(r_Q)\) a unit. The existence at every \(a\), including an optional reference-unit gate, is proved below. Use \(k_m=\mathbf F_{s^m}\). Two different calculations use this same integer \(m\).

## The full angular quotient in characteristic \(p\)

Keep the level-one Igusa mark of R172, its functions \(f_d\), and the effective \(k_m\)-divisor \(D_Q^0(m)=\sum_{j(v)=0}[y_v]\), using geometric labels with multiplicity. Write \(\sigma x=x^s\), \(\Delta=\sigma-1\), and
\[
 \alpha_d=\sum_{j(v)=0} f_d(y_v)\in k_m,\qquad
 U=\sigma^{\,j(r_Q)^{-1}\bmod m}.
\]
The \(m\) coset sums are \(U^l\alpha_d\) for \(0\le l<m\): Frobenius carries one label to \(r_Q v\). Equivalently \(\alpha_d\) is the Artin symbol of \(D_Q^0(m)\) in \(z^{s^m}-z=f_d\) over \(k_m\). At a closed orbit the residue-field trace, with the pushforward multiplicity if its image has shorter orbit, is exactly the corresponding summand in this geometric sum.

Over \(\mathbf F_p\), \(\sum_{l=0}^{m-1}X^l=(X-1)^{m-1}\). Its \(k\)-th Hasse derivative, multiplied by \(X^k\), gives the exact angular divided moment
\[
 \sum_{l=0}^{m-1}\binom{l}{k}U^l\alpha_d
   =\binom{m-1}{k}U^k(U-1)^{m-1-k}\alpha_d,\quad 0\le k<m.
\]
Here \(\binom{m-1}{k}\equiv(-1)^k\bmod p\) and \(U-1\) is \(\Delta\) times a unit in \(\mathbf F_p[\sigma]/(\Delta^m)\). Consequently the projected star array belongs to \(I^b\) in \(k_m[C_m]\) if and only if \(\Delta^{m-b}\alpha_d=0\), for \(1\le b\le m\). Indeed its coefficient of \(([1]-[0])^k\) in the generator expansion is precisely the divided moment. The last condition is vanishing of the Artin symbol of the same divisor for \(\Delta^b z=f_d\), by applying \(\Delta^{m-b}\) to a lift for \(\Delta^m=\sigma^m-1\). R168 gives the same test for the Hamilton array where its reference augmentation is a unit. The group has order \(m\) here, while all coefficients in this paragraph have characteristic \(p\). No usual rank inequality for arbitrary \(b\) is needed. The original usual-primary hypothesis is used only for its proved first-moment implication; it is not asserted here to force all these higher augmentation conditions.

## A fixed ground field for the actual \(p^a\) coefficients

Over the ordinary locus of the same fixed tame curve, use the twisted Igusa curve
\[
 I_a^*=\underline{\mathrm{Isom}}\big(E_1[p^a]^0,E[p^a]^0\big).
\]
The first group is the base change of the connected part of the fixed ordinary Gaussian curve over \(k\). After Cartier duality this is an isomorphism torsor for rank-one finite étale groups, with group \((\mathbf Z/p^a)^\times\). At \(a=1\) it is identified with R172's Igusa curve on using its chosen mark on \(E_1\). The identity on the source \(E_1\), and its transport by \(V_v V_0^{-1}\) on these connected kernels, are defined equivariantly over the original \(k\); \(\sigma\) still sends the point labelled \(v\) to the point labelled \(r_Q v\). In particular the base residue degree \(t\) is unchanged.

Over the perfection of the ordinary base take the canonical lift of the universal elliptic curve over length-\(a\) Witt vectors. One can use Borger and Gurney, [*Canonical lifts of families of elliptic curves*](https://arxiv.org/pdf/1608.05912), Nagoya Math. J. **233** (2019), 193–213, [doi:10.1017/nmj.2017.34](https://doi.org/10.1017/nmj.2017.34), §4 (with §3.2 for étale base change and §7.1 for the classical comparison), whose theorem gives a functorial canonical lift over Witt vectors even before restricting to perfect bases. The prime-to-\(p\) tame data lift uniquely. The two connected height-one groups are of multiplicative type, so the indicated isomorphism of their level \(p^a\) subgroups lifts uniquely by the étale lifting theorem applied to Cartier duals. Restriction of invariant differentials from the curve to its connected \(p^a\)-kernel is an isomorphism over \(W_a\): on the full kernel the conormal sequence gives \(\omega_E/p^a\omega_E\), and its étale quotient leaves the differentials at identity unchanged. The fixed Néron differential \(\omega_1\) on the canonical lift of \(E_1\) thus prescribes a unique invariant differential on the universal canonical lift over \(W_a\). Evaluation of the original \(\Psi_d\) in this frame gives a Witt function \(g_{d,a}\) on the ordinary base, compatible on truncation. A finite étale cover of a perfection corresponds uniquely to one on the original base by invariance of the étale site under universal homeomorphisms.

At every R172 Hecke point this is the actual characteristic-zero evaluation reduced modulo \(p^a\). Indeed the ordinary CM \(E_1\) at a good split study place is its canonical lift (its CM idempotents split its \(p\)-divisible group), and its prime-to-\(p\) quotient isogenies preserve canonical lifts. The transported connected-group isomorphism lifts to the restriction of those same isogenies. The differential prescribed by it therefore satisfies exactly \(V_v^*\omega_v=V_0^*\omega_1\). The fixed old \(4d\)-quotient is already in \(\Psi_d\). Thus \(g_{d,a}(y_v)=F_{u_d v,d}\bmod p^a\); here the \(y_v\) carry the lifted twisted Igusa level and the harmless graph shifts are those of R172. In particular \(g_{d,1}=c^{-1}f_d\) at level one in the conventions of R172.

## Artin–Schreier–Witt evaluation and geometric monodromy

Use \(\Delta=\operatorname{Frob}^t-1\) on the additive group \(W_a\) in characteristic \(p\), with Frobenius the coordinatewise \(p\)-power. Over \(k_m\) take the two covers \(\Delta^2 z_d=g_{d,a}\). These additive isogenies are finite étale: on the first Witt coordinate they are separable additive equations, and successively the same holds in each higher coordinate after the preceding coordinates have been fixed. Their constant translation group \(V_a=\ker\Delta^2\) lies in \(W_a(k_m)\); on it \(\sigma^m=1+m\Delta=1\). There is a short exact sequence of \(W_a(k)\)-modules
\[
 0\longrightarrow W_a(k)\longrightarrow V_a
        \xrightarrow{\Delta} W_a(k)\longrightarrow0.
\]
Surjectivity follows by solving the triangular separable equations over \(\bar k\), the solutions already lying in \(W_a(k_m)\) as just shown. This sequence splits as modules, giving rank two. Reduction onto \(V_1\) is surjective, either by successive separable lifting of the Witt coordinates of \(\Delta^2 z=0\), or from the split sequence and lifting its degree-one constant term. Its kernel is \(pV_a\).

The two covers have geometric group \(V_a^2\) also over the twisted Igusa curve at level \(p^a\). Over level one their residual covers have full group \(V_1^2\) by R172. The geometric Igusa tower at level \(p^a\) over level one has cyclic \(p\)-group as deck group, centralized by the lift of the tame Igusa diamond \(-1\). On the two residual covers the same diamond sends each level-one weight-one function to its negative and lifts by \((z_1,z_2)\mapsto(-z_1,-z_2)\); its conjugation action on translations is \(-1\). For precision, compare the two normal extensions over the function field of the quotient of level one by this diamond. Any connected component of the higher Igusa torsor is fixed by the diamond: it centralizes the cyclic odd-order deck group, whose quotient acts transitively on the components, so an equivariant involution cannot translate this set nontrivially. On a common abelian \(p\)-quotient, the action of a lift of the diamond is independent of its choice, since inner conjugation is trivial. That action would be both the identity and minus the identity. Thus the common quotient with the Igusa tower is trivial since \(p\) is odd. This proves the residual surjectivity after the Igusa pullback (and after perfection). The geometric subgroup at level \(a\) therefore maps onto \(V_a^2/pV_a^2\), hence is \(V_a^2\).

On this level of \(I_a^*\) take \(D_Q^0(m)\) with the indicated level structure at each original point. If \(n=\mathrm{ord}(r_Q)\), then \(m\mid n\), and a full orbit of labels again contributes one closed label of degree \(n/m\) over \(k_m\). For \(x=g_{d,a}(y_v)\) at its representative with \(j(v)=0\), put \(T=\sum_{i=0}^{n-1}\sigma^ix,\ U_1=\sum_{i=0}^{n-1}i\sigma^ix\) in the Witt additive group. On a lift, iteration gives
\[
 \sigma^n z_d-z_d=n\Delta z_d+(n-1)T-U_1=-T-U_1.
\]
The contribution to the weighted moment is \(j(r_Q)U_1\). Shorter image-point degrees receive the pushforward multiplicity as in R172. The total of \(T\) is zero at this full precision by the algebraic zero mass of R168. It follows that
\[
 \boxed{\ 
 \sum_{\bar x}j(x)H_{Q,d}(\bar x)
  =-\frac{b_0\bar\pi}{2Q A_de_Qs_{d,Q}c_{d,Q,1}c_{h,Q,1}}\,
      j(r_Q)\operatorname{Art}_{\Delta^2z_d=g_{d,a}}\big(D_Q^0(m)\big)
                                      \pmod {p^a}. \ }
\]
All coefficients and the field norm of a closed label on the right are now at Witt precision \(a\). The normalization \(c\) of R172 was absorbed in the fixed Néron frame defining \(g_{d,a}\). The first-cover projection is again zero. This is the original integral first moment to which the usual-bad all-primary implications apply.

## Auxiliary primes at every fixed precision

For \(r_Q\) use \(R=A/\bar A\) or its inverse as in R172. Over \(K(\mu_p)\) the cyclic extension by \(R^{1/p}\) has degree \(p\), since the valuation at a study prime is \(\pm t(p-1)\). Its Galois group over \(K\) has nontrivial cyclotomic action on this kernel (every automorphism of \(\mu_p/K\) fixes \(R\)), hence has no abelian quotient containing the kernel. Over \(K(\mu_p)\) its intersection with the compositum of the abelian Gaussian ray fields used below, including \(K(\mu_m)\), is therefore the base. Adjoining the fixed old normal field afterwards has prime-to-\(p\) degree for large \(p\); the residual degree \(p\) is preserved. Chebotarev gives positive density of primes \(Q\) split in the fixed old field with \(Q\equiv1\bmod 8m\) and \(R\) a non-\(p\)-power in its residue field. This suffices for the integral first moment.

For the full residual-quotient equivalence one can in addition prescribe the two residues of a primary Gaussian generator at the two primes over \(p\) to be \(b,b^{-1}\bmod m\), with \(b\bmod p\ne\pm1\), so that both reference augmentations are units. Choose residue \(1\) at the fixed dyadic and old ray moduli. These prescriptions are compatible by the Chinese remainder theorem. They can be imposed while splitting the fixed old field: its intersection with the abelian ray field is unramified at both study primes, and adding its fixed abelian conductor to the old congruences makes the chosen ray class trivial on the intersection (equivalently use the product description of ray inertia at the coprime moduli over the class-number-one field). The norm prescription gives \(Q\equiv1\bmod m\). The same degree-\(p\) Kummer independence permits a nonzero Kummer Frobenius above this ray class, and its conjugate gives the opposite orientation. All conditions concern degree-one prime ideals of \(K\); their rational primes have positive density upon taking the conjugacy closure.

The genuine nonvanishing question is whether the specified partial Hecke divisors have nonzero images in the two remaining translation coordinates for unbounded study primes. Geometric surjectivity of the covers concerns all divisors and supplies no distribution theorem for these particular ones.

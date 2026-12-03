# R35 — Finite augmentation Shafarevich–Tate groups and the original cubic Hall test

Let \(K=\mathbf Q(i)\), \(d=137,219\), \(E_d:y^2=x^3-d^2x\), and \(s_d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)\). Let a primary Gaussian prime \(\lambda\) of rational split prime norm \(\ell\) be one of the [large-factor auxiliaries](../notes/large-factor-hall-traces-share-a-primitive-residual-place.md). Use primes outside the fixed exceptional set there, with \(p>5\), \(\ell-1=hp,\ p\nmid h\), \(J\) the Hall subgroup of order \(h\), and
\[
 A=A_\lambda,\qquad P=\operatorname{Gal}(A/K)=\langle\sigma\rangle=C_p,\qquad
 L=K(\zeta_p),\qquad \varpi=\zeta_p-1 .
\]
Here \(A/K\) is unramified outside \(\lambda\) and totally ramified there. The nonanomalous condition is that \(p\nmid \#E_d(\mathbf F_\ell)\). At these auxiliaries it holds for both curves by [the large-factor theorem](../notes/large-factor-hall-traces-share-a-primitive-residual-place.md) and [R33, including its nonanomaly proof](R33-common-primitivity-of-actual-prime-to-p-hall-traces.md): the actual CM eigenvalue is a unit times \(\lambda\) and its norm is \(\ell\equiv1\bmod p\). Congruence to 1 in one split axis forces the other axis; in either color \(p^2\) would divide \(N(\lambda-e)<p^2\) for a fourth root of unity \(e\). Also \(E_d(K)[p]=0\) outside a fixed finite set.

Define the abelian variety
\[
 T=\operatorname{Res}_{A/K}(E_d)_A,\qquad B=\ker(N:T\longrightarrow E_d).
\]
The results below prove that each \(B(K)\) and the *whole usual* \(\Sha(B/K)\) are finite. The \(\varpi\)-torsion of the latter recovers the original usual Selmer group over \(K\). At each residue place \(w\) over \(p\) its full length is the valuation of an explicit original Fourier resolvent. In particular the original first Hall moment vanishes at every such auxiliary. If the original second **or third** moment survives at any study place, then \(\Sha(E_d/\mathbf Q)[p^\infty]=0\).

## Exact recognition of the finite characters

Use \(\beta\) for the positive real period of \(dx/(2y)\) on \(E_1\), write \(F=d\overline{(1+i)^3}\) as a Gaussian number, and use torus coordinate \(z\bmod\mathcal O_K\), so \(\omega=\beta\,dz\). Our generator of \(E_1[\lambda]\) is represented by \(S=1/\lambda\); an arbitrary generator changes a resolvent by a root of unity. Let \(R_d\) be the original marked rational function and \(f_d=d\log R_d/\omega\). Its signed divisor is the one in [the original Robert identity, (4)](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md). Put \(u_d=(C/\sqrt d)\sum_{j\in J} f_d(jS)\in A\), where \(C\) is the fixed integral denominator. The [Frobenius marking](../notes/one-artin-schreier-test-for-many-actual-hall-orbits.md) gives the tame scalar descent; the characteristic-zero large-factor peak gives \(u_d\ne0\) for both curves at the same auxiliary. The full trace of \(u_d\) is zero. A finite character \(\theta:P\to\mu_p\) is viewed on the multipliers \((\mathcal O_K/\lambda)^\times\). On ideals prime to the character conductor it takes the value of a primary generator, well-defined since it kills \(\mu_4\).

The completed zeta function \(Z_1(z)\) of the square lattice has principal part \(1/z\) at zero and constant antiholomorphic derivative. For example take the entire continuation at \(s=1\) of the lattice functions \(Z_s\) in [the original second Mellin order](../notes/triple-gaussian-pullback-differences-and-the-original-second-mellin-order.md). To see this normalization directly, off the lattice \(\partial_{\bar z} Z_s=(1-s)\sum |w|^{-2s}\) under continuation. The shifted Epstein series has a simple pole at 1 of residue \(\pi\), independent of the shift, by the Gaussian Poisson formula. Removing the \(w=z\) term proves the stated principal part. With \(n_V=\operatorname{ord}_V R_d\), the functions \(\beta f_d(z)\) and \(\sum_Vn_V Z_1(z-V)\) have the same principal parts and their difference is constant (the antiholomorphic parts cancel). A nontrivial character annihilates that constant.

For \(\theta\ne1\) this gives the exact identity
\[
 \rho_d(\theta):=\sum_{j=0}^{p-1}\theta(\sigma)^j\sigma^ju_d
 =-\frac{4 C\lambda F}{\beta\sqrt d}\,
        \chi_d(N\lambda)\,\theta(F)^{-1}
        L_K(\overline{\psi_d}\theta,1).                              \tag{1}
\]
Here \(\chi_d(b)=(b/d)\) on norms and \(\psi_d\) is the CM Hecke character of \(E_d/K\) with the primary-generator convention. Indeed for each positive tame label \(g/F\) with dyadic numerator 1 and unit \(g\bmod d\), sum \(\theta(v)Z_1(v/\lambda-g/F)\) over \(v\ne0\bmod\lambda\). The negative label doubles the sum by oddness under \(v\mapsto-v\), as \(\theta(-1)=1\); divisor (4) already contributes its factor two. Expanding \(Z_s\) first in absolute convergence replaces the combined lattice by all numerators \(\alpha=\lambda g-Fv\bmod F\lambda\), with the negative sign from oddness. These are precisely the primary numerators prime to \(F\lambda\). Their weights obey \(\chi_d(Ng)=\chi_d(N\lambda)\chi_d(N\alpha)\) and \(\theta(v)=\theta(F)^{-1}\theta(\alpha)\). The scale \(N(\lambda F)^s/\overline{\lambda F}\) specializes to \(\lambda F\) at \(s=1\). Continuation proves (1) with its full dyadic and odd marking.

The extensions \(A\) and \(L\) are disjoint over \(K\) by their degrees. If one \(\rho_d(\theta)\) were zero, Galois conjugation on \(\zeta_p\) would kill every nontrivial resolvent. Together with \(\operatorname{Tr}u_d=0\), Fourier inversion would force \(u_d=0\). Consequently every value on the right of (1) is nonzero. Ordinary complex conjugation of the values supplies the other CM character with inverse \(\theta\). Thus both original curves have no new analytic rank in \(A/K\); their analytic rank over \(A\) is four, using the exact rank-two calculation over \(\mathbf Q\) in the cited Mellin note.

## The finite relative factor and the original local conditions

Over \(A\), \(B\) is the product \(E_d^{p-1}\) with the descent lattice \(I=\ker(\mathbf Z[P]\to\mathbf Z)=(\sigma-1)\mathbf Z[P]\). This follows by eliminating the last coordinate from the sum map \(E_d^p\to E_d\). Multiplying by \(\sigma-1\) identifies \(\mathbf Z[P]/(\sum P)=\mathbf Z[\zeta_p]\) with \(I\). As all endomorphisms of \(E_d\) are already defined over \(K\), the full endomorphism ring over \(K\) is the centralizer of this cyclic action on \(\mathcal O_K\otimes I\), namely
\[
 \operatorname{End}_K B=\mathcal O_K[\zeta_p]=\mathcal O_L.
\]
The last equality uses the coprime discriminants of \(K\) and \(\mathbf Q(\zeta_p)\). We have \([L:\mathbf Q]=2\dim B\). The Serre–Tate characters, under all embeddings of \(L\), are the two CM characters times the nontrivial cyclic characters, as follows either by diagonalizing \(I\) on the Tate module or from Artin formalism. All their central values are nonzero by (1). The published theorem of Burungale and Flach therefore gives finiteness of \(B(K)\), \(\Sha(B/K)\) and the full equivariant rank-zero BSD formula. [*Cambridge Journal of Mathematics* **12** (2024), 357–415, Theorem 1.2 and Definition 1](https://doi.org/10.4310/CJM.2024.V12.N2.A2). [Authors' full text](https://arxiv.org/pdf/2206.09874).

The diagonal and inclusion give an isogeny \(E_d\times B\to T\) with kernel \(E_d[p]\). Thus \(E_d(A)\) has the same rank four as \(E_d(K)\). Via Shapiro, the cokernel of \(\Sha(E_d/K)\to\Sha(E_d/A)\) is finite. Indeed isogeny on usual Shafarevich–Tate groups has finite kernel and cokernel: the two maps in an isogeny and its quasi-inverse compose to an integer, only finitely many primary components are involved, and each primary group has finite cokernel for multiplication by that integer by Selmer cofinite generation.

The identification \(B[\varpi]=\operatorname{diag}E_d[p]\) identifies their *usual* Selmer local conditions. For a place \(v\) of \(K\) put \(k=K_v\) and write \(A_v=A\otimes_K k\). The norm \(E_d(A_v)\to E_d(k)\) is onto. This is immediate at split places; at \(\lambda\) multiplication by \(p\) is already bijective on \(E_d(k)\) since \(p\ne\ell\) and the reduction has order prime to \(p\). At other finite places the extension is unramified. Norm on the formal group is onto by successive approximation on its filtration, with residue-field trace on each additive quotient, including at \(v\mid p\). Norm on the connected special fiber is onto by Lang's theorem (on an extension of residue degree \(p\), \(H^1\) vanishes and Tate norm is onto for finite modules, or use the surjective Lang isogeny). The original bad component groups have order prime to \(p\) outside the fixed finite exceptions, so multiplication by \(p\) on rational components covers the remaining quotient. At complex places the algebra splits.

Tate local duality identifies the kernel of restriction on \(H^1(k,E_d)\) with the dual of the norm cokernel for its dual curve. This is zero by the preceding paragraph. The sequence \(0\to E_d\to T\xrightarrow{\sigma-1} B\to0\) and Shapiro now imply \(T(k)\to B(k)\) is onto. If \(Y\in T(k)\), \(N Y=Q\), and \(pU=Q\), then \(W=Y-\operatorname{diag}U\in B(\bar k)\), \(\varpi W=(\sigma-1)Y\), and its Kummer cocycle is \(-\operatorname{diag}dU\). Surjectivity of both local maps proves equality of the two local Kummer images. As \(B(K)[\varpi]=E_d(K)[p]=0\) and \(B(K)\) is finite, we obtain
\[
 \operatorname{Sel}_p(E_d/K)
     =\operatorname{Sel}_{\varpi}(B/K)
     =\Sha(B/K)[\varpi].                                             \tag{2}
\]
Restriction from \(\mathbf Q\) gives the plus and minus components from \(E_d\) and its \((-1)\)-twist, which is the same rational equation. Thus the dimension over \(\mathbf F_p\) in (2) is \(2s_d\). The \(\mathcal O_K/p\)-rank is \(s_d\): for inert \(p\) this follows by the residue degree two; at a split \(p\), complex conjugation on the *identified original Selmer group* interchanges the two axes. The identification respects \(\mathcal O_K\) under diagonal scalar multiplication.

## The period and component groups at the study prime

At \(v\mid p\), \(B\) has good reduction because \(E_d\) does and \(A_v/k\) is unramified. At \(v=\lambda\), inertia acts through \(P\) on \(I\) and trivially on \(T_pE_d\), so
\[
 H^1(\mathcal I_v,T_pB)_{\rm tors}\simeq E_d[p]
\]
as far as Frobenius invariants are concerned: after passing to the kernel of \(\mathcal I_v\to P\), its \(H^1\) with trivial coefficients is torsion-free, while \(H^1(P,I\otimes T_pE_d)=(I/(\sigma-1)I)\otimes T_pE_d\). Arithmetic Frobenius acts trivially by conjugation on \(P\), since the entire extension is abelian; any lift's factor in \(P\) acts trivially on coinvariants. Therefore the invariants vanish by nonanomaly. The usual component group identification \(\Phi_v(\bar k_v)[p^\infty]\simeq H^1(\mathcal I_v,T_pB)_{\rm tors}\) gives \(p\nmid|\Phi_v(k_v)|\). At old bad places \(E_d\) is potentially good, with finite inertia of order prime to all sufficiently large \(p\); \(I\) is unramified there. Again torsion in \(H^1(\mathcal I_v,T_pB)\) vanishes by inflation-restriction. All other places have good reduction. The same holds for the dual. The dual descent lattice is \(I^\vee=\mathbf Z[P]/(\sum P)\), integrally isomorphic to \(I\) by multiplication by \(\sigma-1\), hence \(B^t(K)\) too has no \(p\)-primary torsion.

We spell out the \(p\)-part of the period to avoid treating an equivariant period as a rational fixed number. Choose \(x\in A\) whose conjugates form a normal integral basis of \(\mathcal O_A\otimes\mathcal O_{K_v}\) for every \(v\mid p\), by the unramified normal basis theorem (also for split étale products) and weak approximation at the finitely many places. Its trace is a unit at every such \(v\), by reduction of the normal basis or by surjectivity of trace on the normal basis lattice. In split coordinates over \(A\) let
\[
 \omega_x=\left.\sum_{j=0}^{p-1}\sigma^j(x)\operatorname{pr}_j^*\omega_d\right|_B,
 \qquad \omega_d=dx_d/(2y_d).
\]
Order the split factors so this form is invariant under descent (reversing the order interchanges \(\theta\) and \(\theta^{-1}\)). At every \(v\mid p\), Néron differentials descend through the unramified algebra. On \(T\) the normal basis gives a free rank-one \(\mathcal O_{K_v}[P]\)-module generated by the form before restriction. Restriction is the quotient by its diagonal norm line: this holds on the split abelian schemes by the sum map and hence follows by faithfully flat étale descent. Accordingly \(\omega_x\) generates the integral differential lattice of \(B\) over \(\mathcal O_L\otimes_{\mathcal O_K}\mathcal O_{K_v}\). The inverse different of \(K/\mathbf Q\) in Burungale–Flach Definition 1 is a unit here.

For Betti cohomology the restriction of the zeroth coordinate gives an integral generator \(b_0\) over \(\mathcal O_L=\mathcal O_K\otimes\mathbf Z[P]/(\sum P)\): on the elliptic real period lattice \((\beta/\sqrt d)\mathbf Z[i]\) choose the primitive integer functional \((\beta/\sqrt d)(a+bi)\mapsto a\). On the product take this coordinate in the zeroth position. The dual lattice \(I^\vee\) is integrally the quotient by the diagonal sum; in particular no division by \(\varpi\) occurs. Definition 1 integrates with complex-to-real trace \(2\operatorname{Re}\). The resulting scalar taking \(b_0\) to the period of \(\omega_x\), at an embedding over the chosen embedding of \(K\), is
\[
 \Omega_\theta=2(\beta/\sqrt d)\sum_{j=0}^{p-1}\sigma^j(x)\theta(\sigma)^{\pm j}.
\]
Its conjugate complex components are prescribed by real trace. Each algebraic sum displayed is a \(p\)-unit, because modulo \(\varpi\) it is \(\operatorname{Tr}x\). It is also nonzero in every component, so the form is a global rational basis over \(L\). For this choice the fractional period ideal of Definition 1 is a unit at all places above \(p\) by the two integral bases. Formula (1) differs from the corresponding BF normalized \(L\)-value at a study place by only a \(p\)-unit (all of \(2,C,\lambda,F,d\) and the finite-character factors are prime to \(p\)). BF Theorem 1.2 consequently gives, after matching the CM and dual-character convention,
\[
 \operatorname{length}_{\mathcal O_{L,w}}\Sha(B/K)_w
       =v_\varpi(\rho_d(\theta)).                                    \tag{3}
\]
The valuation on \(AL\) at a prolongation is normalized by \(v_\varpi(\zeta_p-1)=1\); extending from \(L\) is unramified at the study places. Inverting \(\theta\) does not change the valuation, by the totally ramified cyclotomic Galois action over \(A\). Under the conjugate convention at the split Gaussian axes their labels can be interchanged; (2) has the same residue dimension on both.

## The extra original critical coefficient

At a fixed study place define \(B_k=\sum_{j=0}^{p-1}\binom jk\sigma^ju_d\bmod p\), with the actual Hall generator as above. These reduce to the complete multiplier-circle moments for that generator by grouping into Hall cosets. For \(0\le m<p-1\), the binomial expansion of \(\rho_d\) at \(\theta(\sigma)=1+\varpi\) and unramified integral coefficients give
\[
 v_\varpi(\rho_d)>m\quad\Longleftrightarrow\quad B_0=\cdots=B_m=0 .
\]
Indeed a coefficient divisible by \(p\) has \(\varpi\)-order at least \(p-1\) and the first integral unit coefficient below degree \(p-1\) determines the valuation. Equation (2) implies that (3) is at least \(s_d\). Since \(s_d\ge2\), the first moment \(B_1\) is always zero here. If \(s_d\ge4\), then both \(B_2\) and \(B_3\) must also vanish. Conversely, if either survives at any place, \(s_d\le3\). The original curves have rational rank two and even \(p\)-Selmer dimension by the usual parity and alternating Cassels–Tate inputs already recorded in [R19](R19-two-layer-ray-class-bounds-for-both-original-usual-selmer-dimensions.md) and [R22](R22-local-and-compact-parts-of-the-angular-class-group-defect.md), outside their fixed exceptions. Thus \(s_d=2\), \(\Sha(E_d/\mathbf Q)[p]=0\), and the full usual \(\Sha(E_d/\mathbf Q)[p^\infty]=0\).

The argument provides the extra genuine cubic test and exact finite arithmetic lengths. It does not establish that \(B_2\) or \(B_3\) survives for either curve at infinitely many study primes. A finite relative Shafarevich–Tate group and the absence of rank growth allow a base group of positive divisible corank.

For split \(p\) the two Gaussian axes in (3) in fact have the same length and the same elementary divisors. To see this, take a \(K\)-isomorphism \(j:B^t\to B\) furnished by the integral lattices \(I^\vee\simeq I\). Fix any \(K\)-polarization \(\Lambda:B\to B^t\), for example the restriction of the product polarization of \(T\). Since \(j\Lambda\in\operatorname{End}_K^0(B)^\times=L^\times\) and \(L\) is commutative,
\[
 j a^t j^{-1}=(j\Lambda)(\Lambda^{-1}a^t\Lambda)(j\Lambda)^{-1}
              =\bar a\qquad(a\in L).
\]
The Rosati involution is complex conjugation on the CM field \(L\); alternatively the product polarization sends the two generators \(i,\sigma\) to \(-i,\sigma^{-1}\). The finite Cassels–Tate pairing of \(B\) with \(B^t\) is perfect and adjoint for \(a,a^t\). Via \(j\), its component at \(w\) is the perfect Pontryagin pairing with the component at \(\bar w\), with coefficients conjugated. Their elementary divisors coincide over the conjugate DVRs. Conjugation takes \(\varpi\) to a unit times \(\varpi\), so the first nonzero moment below \(p-1\) occurs in the same degree at both ordinary axes whenever it occurs at one. This assertion uses the finite relative Shafarevich–Tate group, not a symmetry assertion for auxiliary class groups.


## All nonanomalous split Gaussian auxiliaries

The critical vanishing assertions do not require the large-factor size hypothesis. Let instead \(\lambda\) be any good split Gaussian prime, \(p\mid N\lambda-1\), and let \(A/K\) be its degree-\(p\) ray quotient. Let \(J\) be the entire kernel of the quotient on multipliers; it may itself have order divisible by \(p\). Assume the same fixed exceptional primes are omitted and \(p\nmid\#E_d(\mathbf F_{N\lambda})\). Define \(u_d\), the resolvents and the moments using this actual \(J\).

If \(u_d=0\), all its moments are zero. If \(u_d\ne0\), disjointness of \(A/K\) and \(K(\zeta_p)/K\), Fourier inversion and (1) again make every nontrivial central value nonzero. Every local, integral-lattice and period argument above uses only the degree-\(p\) quotient, unramifiedness away from \(\lambda\), and this nonanomaly. Thus (2) and (3) hold in this case as well. Consequently the actual \(B_1\) always vanishes; if \(s_d\ge4\), both \(B_2\) and \(B_3\) vanish. The large-factor theorem supplies an infinite simultaneous nonzero-unit family, rather than a restriction on this implication. This extension asserts nothing about anomalous auxiliaries.

# R28 supplement: the exact principal ideal of the raw ordinary angular resolvent

**Proved intermediate result.** 2026-12-05. This identifies the integral ideal for each actual auxiliary; it does not supply infinitely many study primes with a shallow original coefficient.

Use the notation, inverse tautological action and differential of [R28](R28-full-usual-fitting-of-the-raw-resolvent-at-all-scalar-auxiliaries.md). In particular \(A=A_Q\), \(P=\mathrm{Gal}(A/K)\), \(R=\mathbf Z_p[P]\), \(v\) is the connected place for \(\xi\), and \(T=T_{\bar v}E_d\) is the étale line there. Let \(N_R\) be the square matrix formed by appending the actual localization row to the global differential. Write \(Y_A=\mathrm{coker}(N_R)\). For every auxiliary in that theorem, including scalar residual Frobenius, one has
\[
       (W_{d,a})O[P]=(\det N_R)O[P]
          = \mathrm{Fitt}^0_R(Y_A)O[P].
\]
This equality includes components on which the determinant vanishes. It gives an integral identification at each fixed study prime and auxiliary.

## The lattice at the formal study place

Each completion \(F=A_w\) at \(w\mid v\) is an unramified extension of \(\mathbf Q_p\) of \(p\)-power degree. Put \(T'=T^*(1)=T_vE_d\). Both residual lines have zero invariants over \(F\). For the connected line this follows on inertia. For the étale line its residual Frobenius is different from one by the rational two-torsion and the Hasse bound, and raising to a \(p\)-power preserves that property. Local Tate duality then gives \(H^2(F,T)=H^2(F,T')=0\), since absence of invariants on residual torsion implies their absence on all \(p\)-power torsion. Both integral \(H^1\)'s are torsion free. The finite Tate pairings at every \(p^n\) therefore pass to a perfect pairing of the two integral \(H^1\) lattices over \(\mathbf Z_p\). Indeed their quotients modulo \(p^n\) compute the cohomology of their reductions by the vanishing of \(H^2\).

The connected Kummer lattice is all of \(H^1(F,T')\). Its quotient, from the inverse limit of the Kummer sequences, is the corresponding axis of \(T_p H^1(F,E_d)\), which is torsion free. The quotient has rational rank zero since the connected rational Kummer subspace has dimension \([F:\mathbf Q_p]\), the entire local \(H^1\) by the Euler characteristic and duality. The group \(E_d(k_F)\) has order prime to \(p\) by the same residual Frobenius computation. The formal elliptic logarithm thus identifies this connected lattice, in the Néron coordinate, with \(p\mathcal O_F\). By adjointness of the Bloch–Kato exponential and dual exponential under the field trace, the lattice \(\exp^*H^1(F,T)\) equals the full trace dual \(p^{-1}\mathcal O_F\omega_d\). Here the different of \(F/\mathbf Q_p\) is trivial. The canonical duality of the two CM axes and a change of integral Tate basis affect the identification by a unit. This makes \(p\exp^*\) an isomorphism of the semilocal \(R\)-lattices (with the fixed differential on the target).

## The full marked resolvent

Let \(B=\prod_{w\mid v}\mathcal O_{A_w}\). For an embedding on a chosen factor, the original map is
\[
      \mathcal R(b)=\sum_{h\in P}\iota(hb)[h]^{-1}.
\]
An \(R\)-basis of \(B\) is provided by a vector supported on the chosen factor, where it is an integral normal basis element. The augmentation of its resolvent is precisely the local field trace of that element, as only its decomposition group contributes. The reduction of the trace is nonzero since the conjugates of a normal element of a finite field form a basis. After adjoining the unramified evaluation coefficients, the group ring of the finite \(p\)-group is local. Thus this resolvent is a unit. Every other \(R\)-basis differs by an \(R\)-unit.

The cofactor identity in the main theorem gives the actual localized smoothed class in a free basis as \(\pm u_R\det N_R\), with \(u_R\in R^\times\). The full old-character sum and the full kernel of the ratio quotient have already been corestricted in this class, including every \(p\)-part of that kernel. The primitive one-sided comparison then removes the opposite-study norm by its group-ring unit. The first formal-layer formula removes \(\pi-\varphi^{-1}\), an integral \(R\)-linear automorphism on the marked unramified lattice, and \(\pi/p\) is a unit. On the fixed quadratic marking eigenspace the same operator is conjugated by its fixed differential unit. The physical smoothing multiplier has augmentation \(5-\chi_d(5)(-1+2i)\) of norm \(20\) or \(40\). Its inverse, the fixed prime-to-\(p\) old normalizations and the possible group translation all preserve generators. These identities are precisely the raw computation before the two final study Euler operators in the “Which integral central section is read” paragraph of [the original paired-orbit theorem](../../Astra-ShaPair-371d49f5-20261204/results/R17-integral-augmentation-and-arbitrarily-deep-actual-paired-points.md). It follows that \(W_{d,a}\) is \(\det N_R\) times a unit after the unramified coefficient extension needed to form all evaluations. Faithful flatness contracts the equality of ideals to the stated coefficient ring.

## The finite local terms in this cokernel

Let \(D=T'\otimes\mathbf Q_p/\mathbf Z_p\) and \(X_A=\mathrm{Sel}_{\mathrm{usual}}(A,D)^\vee\). With the actions fixed above there is an exact sequence
\[
 0\longrightarrow X_A\longrightarrow Y_A\longrightarrow
 \bigoplus_{q\in\{\lambda,\bar\lambda\}}
       \mathbf Z_p/(\xi(\mathrm{Fr}_q)-1)\mathbf Z_p
 \longrightarrow0 .
\]
The last two modules have trivial \(P\)-action. To see this, use Shapiro on the cone for localization at every place of \(A\) over \(v\). Under Poitou–Tate its \(H^2\) is dual to \(H^1\) of the complementary cone for \(D\), imposing zero at the places in \(S\) away from \(v\). Use the finite places in this description, with modified Tate cohomology zero at the complex places. The long exact sequence on the complementary side records the cokernel of the map on \(H^0\) followed by a surjection onto the kernel on \(H^1\). The latter kernel is the usual discrete Selmer group. At \(w\mid v\) the connected rational Kummer condition is all of \(H^1\), and \(H^2(A_w,T')=0\) gives surjectivity onto \(H^1(A_w,D)\). At the other study places the étale Kummer condition is zero. At finite places away from \(p\), the local point group tensored with \(\mathbf Q_p/\mathbf Z_p\) is zero. Away from \(S\), the unramified condition is already zero because the nonidentity characteristic-zero Frobenius acts on the divisible line with surjective \(\mathrm{Fr}-1\).

Global \(H^0(A,D)\) vanishes by connected inertia at \(v\). In the remaining local \(H^0\)-terms the opposite study places give zero by non-anomalous reduction and the old bad places give zero by their nontrivial prime-to-\(p\) inertia. Each of \(\lambda,\bar\lambda\) is totally ramified in \(A/K\), as each inertia subgroup surjects separately to the ratio quotient. Its residue degree is one and \(\xi\) is unramified there. Thus its invariant subgroup is \(D[\xi(\mathrm{Fr}_q)-1]\), with trivial \(P\)-action, giving the displayed terms on dualizing. Either Frobenius convention yields the same ideals. If both local factors are units then \(Y_A=X_A\) canonically, and the displayed principal ideal reads the Fitting ideal of the true usual finite-level Selmer dual. At scalar auxiliaries the displayed extension retains both terms.

The fixed study-prime and auxiliary ideal equality does not bound its augmentation depth as the study prime varies. At scalar auxiliaries the last two local terms are retained, and no multiplicativity of Fitting ideals in that extension is assumed. The original infinitude problem remains open.

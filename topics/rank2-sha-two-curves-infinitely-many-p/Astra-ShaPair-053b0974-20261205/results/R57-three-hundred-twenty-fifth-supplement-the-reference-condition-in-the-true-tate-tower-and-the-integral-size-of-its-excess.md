# The reference condition in the true Tate tower and the integral size of its excess

R57 Supplement 325. We pass from R324 to all powers of the same sufficiently large good inert prime \(p\), on \(E=E_d,\ d=137,219\). The finite-image character of R323 is used only at depth one. Let
\[
 K=\mathbf Q(i),\quad k=\mathbf F_{p^2},\quad O=W(k),\quad
 O_n=O/p^n,\quad V_n=E[p^n],\quad F_n=K(V_n),\quad
 \Delta_n=\operatorname{Gal}(F_n/K).
\]
Here \(O\) means the unramified quadratic integer ring. The actual division character \(\rho_n\) identifies \(\Delta_n\) with \(O_n^\times\), by CM and the full local Lubin–Tate image. In particular there is a unique prime \(w_n\mid p\). Use compatible primitive points with transition \([-p]\) and \(P_1=P_\star\) of R323. For a compact abelian pro-\(p\) module with \(\Delta_n\)-action write
\[
             M[\rho_n]_{\rm quo}=O_n\otimes_{\mathbf Z_p[\Delta_n]} M
\]
using \(\rho_n\) on the first factor. This denotes a quotient, not a wild idempotent. All tensor products here can equivalently be taken after reduction modulo \(p^n\).

Let \(\mathfrak X_n\) be the Galois group of the maximal abelian pro-\(p\) extension of \(F_n\) unramified away from \(w_n\); put \(U_n=\mathcal O_{F_{n,w_n}}^\times\widehat\otimes\mathbf Z_p\). Take the actual old reference \(u_n^\star\) of R323 at \(P_n\), using the local twist isomorphism to \(E_1\) and the same fixed full smoothed old product. Define
\[
 A_n=(\mathrm{Cl}(F_n)\otimes\mathbf Z_p)[\rho_n]_{\rm quo},\qquad
 B_n=(\mathfrak X_n)[\rho_n]_{\rm quo}/O_n\,\mathrm{rec}_{w_n}(u_n^\star)
\]
where reciprocity is followed by the quotient map. Write \(r_n,b_n\) for the lengths of \(A_n,B_n\) over \(O\), and
\[
 h_n=\operatorname{length}_{\mathbf Z_p}\mathrm{Sha}(E/\mathbf Q)[p^n],
 \qquad a_n=\operatorname{length}_{\mathbf Z_p}
 \frac{E(\mathbf Q_p)/p^n E(\mathbf Q_p)}
      {\operatorname{loc}_p(\mathrm{Sel}_{p^n}(E/\mathbf Q))}.
\]
The denominator of the last expression is read using the ordinary Kummer identification. Our conclusions are
\[
 \boxed{\qquad r_n=n+h_n+a_n,\qquad b_n=n+h_n+2a_n.\qquad}        \tag{1}
\]
There are canonical norm transition maps inducing
\[
 A_{n+1}/p^n A_{n+1}\simeq A_n,\qquad
 B_{n+1}/p^n B_{n+1}\simeq B_n.                                   \tag{2}
\]
In particular \(B_1\) here is the **modulo \(p\)** quotient of the Artin module of R323, not that entire finite-character module.

Write \(c=\mathrm{corank}_{\mathbf Z_p}\mathrm{Sha}[p^\infty]\), \(h\) for the length of its quotient by the divisible part and \(t\) for the index exponent of the localization of the full integral \(T_pE\)-Selmer group in \(E(\mathbf Q_p)^\wedge_p\). Then \(t\) is finite, \(a_n\) stabilizes at \(t\), and
\[
 \begin{aligned}
 A_\infty:=\varprojlim A_n &\simeq O^{1+c}\oplus A_{\rm tor},
       &\operatorname{length} A_{\rm tor}&=h+t,\\
 B_\infty:=\varprojlim B_n &\simeq O^{1+c}\oplus B_{\rm tor},
       &\operatorname{length} B_{\rm tor}&=h+2t .
 \end{aligned}                                                       \tag{3}
\]
Every finite elementary divisor of \(B_\infty\) occurs with even multiplicity. If the usual primary is finite, \(t\) is the ordinary local index exponent of the rational point lattice. Formulas (1)–(3) account for the whole divisible part when it is not known to be finite.

## Genuine descent at depth \(n\)

Use the same relaxed and strict conditions as in R324, over \(K\) or over \(\mathbf Q\), with coefficients \(V_n\). At the excluded old finite places the groups still vanish by the filtration with factors \(V_1\). The allowed classes are unramified at every good place outside \(p\). The same inflation-restriction computations remain valid over the full division field despite the wild degree. In fact the central element \(-1\) acts as minus one on \(V_n\), and acts trivially on group cohomology by the simultaneous inner action. Hence both \(H^1(\Delta_n,V_n)\) and \(H^2(\Delta_n,V_n)\) vanish, as do the local versions with the same group. Restriction identifies global relaxed classes with \(\Delta_n\)-equivariant homomorphisms on \(\mathfrak X_n\), i.e.
\[
 \operatorname{Hom}_{O_n}((\mathfrak X_n)[\rho_n]_{\rm quo},V_n).
\]

Similarly the local classes are
\(\operatorname{Hom}_{O_n}(U_n[\rho_n]_{\rm quo},V_n)\).
The valuation factor contributes nothing: the valuation sequence splits equivariantly after applying the prime-to-\(p\) involution's minus projector, which kills the trivial quotient. The strict classes are therefore \(\operatorname{Hom}_{O_n}(A_n,V_n)\). Indeed unramified homomorphisms on the class group kill the last possible local Frobenius since the unique prime \(w_n\) is fixed by \(\Delta_n\) and \(-1\) acts by minus one on \(V_n\). We do not assume its ideal class has prime-to-\(p\) order in the wild tower. The class groups and the unit modules in these computations are finite after the specified operations, by finiteness of ideal class groups, local finite generation, and the idèle sequence. Taking the dual into \(V_n\), a free \(O_n\)-module of rank one, preserves length and is an exact duality on these modules (equivalently use the \(p^n\)-torsion in \(\mathrm{Frac}(O)/O\)).

The local module \(H_n=H^1(K_p,V_n)\) is free of rank two over \(O_n\). Indeed \(H^0,H^2\) vanish by the same involution and local duality; successive reduction and injection in the coefficient sequences are surjective and injective, respectively, on \(H^1\). In particular \(H_n/pH_n=H_1\), and the length is \(2n\), proving freeness. Its conjugation-fixed vectors give \(H^1(\mathbf Q_p,V_n)\), free of rank two over \(\mathbf Z/p^n\), by unramified quadratic descent. The same descent applies to invariant submodules and to global classes by restriction and corestriction. Concretely any stable \(O_n\)-module is the sum of its fixed and negative parts via the two idempotents of conjugation, and multiplication by \(i\) interchanges them. Its \(O\)-length equals the \(\mathbf Z_p\)-length of its fixed part.

Write \(C_n\) for the ordinary Kummer submodule. It is a free line, since the local curve has no \(p\)-torsion and its completed point group is free of rank one over \(O\). Let \(I_n\) be the global relaxed localization image. By Poitou–Tate as in R324 for multiplication by \(p^n\), its fixed part is its own annihilator in the perfect symmetric plane over \(\mathbf Z/p^n\), and it has length \(n\). The full image is isotropic for the local pairing over \(K_p\) by reciprocity. No primitivity is yet asserted about \(I_n\).

## The marked reference is primitive at every depth

The first use of the reference in R324 extends to the tower. Over \(K_p\) the fields of \(E_d[p^n]\) and \(E_1[p^n]\) agree by the same marked twist isomorphism, which carries the action and the full \(8d\) reference to their counterparts on \(E_1\). On that curve the unit is global, in the nontrivial tame part. To check this, the old smoothed divisor is defined over \(K\) by the old orbit argument of R318, and one may normalize at zero. Outside a fixed set of primes and \(p\) the point of exact \(p^n\)-order has reduction different from every point of the fixed old divisor. At \(p\) it reduces to the origin where the normalized function is a unit. At a fixed other prime the decomposition group acts nontrivially already on the **residual** division character for large \(p\), by dyadic inertia or by the fixed nonidentity Gaussian Frobenius as in R318. The local valuation permutation module thus has zero component for the faithful tame character: the image of the decomposition group in the subgroup of order \(p^2-1\) is nontrivial, and raising a lift to its wild group order sees this subgroup inside the decomposition group. This argument applies to either coefficient conjugate. Exactness after the tame projection proves integral global unitality on that part.

Under the adjacent local norm, the reference is taken to the previous one up to a constant killed by the tame projection. Indeed \([-p]P_{n+1}=P_n\), all \(p^2\) preimages make up the full relative orbit, and the complete product over this fiber is the Robert distribution: multiplication by \(-p\) permutes the old reference marks and is coprime to the smoothing ideal. Comparing divisors proves the formula up to a constant, which belongs to the base by rationality of the normalized functions. If the initial point at the next depth is chosen using another compatible basis, its multiplication label acts by a unit in the quotient. The transition via \([-p]\) fixes conventions throughout.

Evaluation at \(u_n^\star\) on local \(H_n\) is surjective onto \(V_n\). To see this modulo \(p\), descend a local class to the lower coefficient module \(V_1\) by multiplication by \(p^{n-1}\). On restriction to the higher division field it is the restriction of the corresponding homomorphism from the depth-one field and so evaluates by the norm. The resulting first-level evaluation is onto by R324, and the local coefficient reduction \(H_n\to H_1\) is onto. This proves the claim by Nakayama. More generally for \(j\le n\) the evaluation followed by \(V_n\to V_j\) agrees with evaluation at depth \(j\) of the reduced class, by the same calculation. Its kernel \(C^\star_n\) is a primitive free line compatible with reduction.

For \(E_1\) the relaxed localization lies on that line by global reciprocity for the projected reference unit. Both have length \(n\), so there is equality. It follows that the line is isotropic and conjugation-stable over \(K_p\). Transport to \(E_d\) preserves these two properties by the same sign and polarized-isomorphism argument as in R324. Its fixed line is complementary to the ordinary one, since this is true modulo \(p\). On the ground plane the two primitive isotropic generators form a basis with cross-pairing a unit by perfection. Normalize the pairing in that basis to have matrix with diagonal zero and cross-entries one.

## The possibly nonfree localization

Work on the ground plane with coefficients \(R=\mathbf Z/p^n\). Let \(a\) be the least first-coordinate valuation in the relaxed image, taking zero to have valuation \(n\). If \(a<n\), choose \((p^a,y)\) in that image. Isotropy gives \(p^a y=0\), so \(y\in p^{n-a}R\). Pairing with this vector forces the second coordinate of every element to lie in \(p^{n-a}R\), since every first coordinate is already in \(p^aR\). For \(a=n\) this inclusion holds automatically. The resulting rectangle has length \(n\), hence exhausts the image. After descent back to \(K_p\) this says
\[
             I_n=p^a C_n\ \oplus\ p^{n-a}C_n^\star .                \tag{4}
\]

The ordinary localization is the intersection with \(C_n\), so \(a=a_n\); the opposite intersection has length \(a_n\). The ordinary Selmer length over the ground field is \(2n+h_n\) by Kummer and rank two, while the opposite group over \(K\) is \(\operatorname{Hom}_{O_n}(B_n,V_n)\) by definition. Adding the common strict length \(r_n\) yields
\[
                  2n+h_n=r_n+n-a_n,\qquad b_n=r_n+a_n,
\]
proving (1).

The coefficient injection \(V_n\hookrightarrow V_{n+1}\) identifies the global relaxed group at depth \(n\) with the \(p^n\)-torsion at depth \(n+1\), and likewise locally. Indeed the degree-zero groups vanish and multiplication by \(p^n\) factors through the quotient \(V_1\) and its inclusion, which is injective on \(H^1\). The strict condition is preserved in both directions. For the opposite condition the homomorphism of an included class is restricted to the higher division field and evaluates at the norm of the higher reference, hence the condition on the included class is precisely the lower one. Under reciprocity these injections are dual to the norm maps in (2), using compatible bases of the \(V_n\)'s with multiplication by \(p\) as transition. Norms on the abelian groups mean the idèle norms, equivalently the maps induced by inclusion of absolute Galois groups and abelianization. These maps pass to the quotients since the characters reduce compatibly and the old reference norms agree there. Duality for finite \(O\)-modules gives (2).

## Integral growth and paired torsion

The inclusions and reductions on ordinary Selmer groups send local Kummer points to \(p\) times a lift and to their reduction respectively. Thus \(a_n\le a_{n+1}\le a_n+1\). A single non-torsion rational point has nonzero image in the completed local point group: for good reduction the kernel of passage to the pro-\(p\) completion is finite of order prime to \(p\). Its index exponent in that rank-one group bounds all \(a_n\), so they stabilize. The eventual exponent is exactly \(t\). Indeed the inverse limit of the local images is \(p^{\lim a_n}E(\mathbf Q_p)^\wedge_p\), and any compatible sequence in the images lifts to a compatible sequence of global Selmer classes by compactness of the product of finite preimage sets. If the usual primary is finite, the inverse limit of its \(p^n\)-torsion under multiplication by \(p\) vanishes, leaving just the completed rational point lattice by the Kummer sequences.

By (2), compatible lifts of generators at depth one generate each level by Nakayama and generate the inverse limit by compactness. The limit reduces to the specified finite module at every depth (apply the same compactness argument to preimages under multiplication by \(p^n\) in the kernel of projection to depth \(n\)). Now \(h_n=cn+h\) for all sufficiently large \(n\) by cofiniteness. Comparing lengths of reductions in the structure theorem for finitely generated \(O\)-modules proves (3).

The corank \(c\) is even by the same original parity as R280. The finite quotient of the usual primary by its divisible part has a perfect alternating Cassels–Tate pairing. Thus \(h_n\) is even for every \(n\): the divisible part contributes \(cn\) and the finite part has paired elementary divisors. The length formula for \(B_n\) gives \(b_n\equiv n\bmod2\). Set \(b_0=0\). The integers
\[
        b_n-b_{n-1}=\dim_k p^{n-1}B_n
\]
are therefore odd. They are nonincreasing and eventually \(1+c\) by (2)–(3). Their successive drops are the multiplicities of each finite elementary divisor of \(B_\infty\), proving the asserted evenness.

In particular, for a fixed study prime,
\[
 \begin{split}
  \mathrm{Sha}(E/\mathbf Q)[p^\infty]\text{ finite}
  &\ \Longleftrightarrow\ (\exists n\ge1)\;\dim_k p^{n-1} B_n=1\\
  &\ \Longleftrightarrow\ (\exists n\ge1)\; b_n<3n .
 \end{split}
\]
Indeed a first difference of one persists and forces \(c=0\); if \(c=0\) then \(b_n=n+O(1)\), whereas positive \(c\) gives \(b_n\ge3n\) at every depth. Equivalently \(c=\inf_{n\ge1}(b_n-b_{n-1}-1)\).

The usual strict-kernel comparison in isolation and the elementary criterion by bounded excess over linear growth are not new principles. The assertion here concerns the specific full marked reference quotient, its exact integral control and paired invariant factors. In particular an estimate for the first, finite-character R323 determinant controls only its residual generator count in this argument. It is not a bound at all depths on \(b_n-n\). The occurrence of the finite test on an infinity of different primes, and the stronger cofinite conclusion, remain open.

For comparison, Hiranouchi and Ohshita, *Asymptotic behavior of class groups and cyclotomic Iwasawa theory of elliptic curves*, J. Théor. Nombres Bordeaux 35 (2023), [Theorem 6.16 and its proof](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1258.pdf), compare two copies of a fine Selmer group at a moving cyclotomic base to the dual of a division-field class quotient with uniformly bounded kernel and cokernel, under their hypotheses. We have not applied their comparison to a different base. Above the base is fixed, the CM division group has its central involution, and the additional quotient by the actual old reference in the ramified group is essential in (1)–(4).

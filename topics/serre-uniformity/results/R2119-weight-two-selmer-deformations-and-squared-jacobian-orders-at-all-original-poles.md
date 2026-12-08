# The weight-two Selmer deformation at a multiplicative coefficient prime, and square divisibility of one Jacobian order

**Status and scope.** Proven at every indicated original prime power in the five-field branch, including non-flat multiplicative reduction at its own coefficient prime. The square Jacobian divisibility applies at every true pole, split or inert. Source 062ddabaeee1ba14d47d56cf9e6ab8d52714dd12, 18338 characters, was read completely by root and global; height independently checked §§2–3. Root read the precise Selmer condition, local types, level construction and enlargement theorem in Wiles's original article. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC.

Retain the five actual fields and curves, the full marked level $N$, the single rational auxiliary $B=B_\xi$, and the residual-conductor radicals

$$

 D_m=\prod_{\ell\ {\rm odd},\ m\nmid v_\ell(\Delta_{B,\min})}\ell
       =\prod_{\ell\ {\rm odd},\ m\nmid v_\ell(dI^2V^2)}\ell .

$$

Here the second equality uses semistability and minimality at every odd prime. The fixed model, its behavior at every true pole, and Lemos's full ${\rm GL}_2(\mathbf F_p)$ on $B[p]$ for all original $p>37$ were proved in the two-isogeny theorem, [with full actual-curve verification](R2119-a-rational-two-isogeny-at-the-original-poles-and-mandatory-residual-conductor-primes.md). We use the full Hecke obstruction at the coefficient-flat layers and the split ordinary ring-class theorem, [proved at all coefficient-flat layers](R2119-one-full-lowered-hecke-integer-and-the-ring-class-obstruction-at-every-split-pole.md).

For any finite set $S$ of odd rational primes put $D_S=\prod_{s\in S}s$ and $L=2^{20}D_S^2$. Let $\mathcal P$ be a nonempty finite set of distinct original exceptional primes, and choose any $P_p=p^{h_p}\mid N$ at each. The only residual-support restriction in this paper is

$$

             D_{P_p}\mid D_S\quad(p\in\mathcal P),\qquad
             M=\prod_{p\in\mathcal P}P_p .                              \tag{1}

$$

In particular a coefficient prime $p\in S$ may be a multiplicative prime of $B$ with $p^{h_p}\nmid v_p(\Delta_{B,\min})$. The proof handles this case even when $p\mid v_p(\Delta_{B,\min})$ but its valuation is insufficient at the chosen higher layer.

Let $g=\dim S_2(\Gamma_1(L))$, and, for a prime $q\nmid 2D_S$, let $H_q(X)\in\mathbf Z[X]$ be the characteristic polynomial of the Hecke operator $T_q$ on this space. Put

$$

                  \mathscr H_{q,S}=\prod_{\zeta^8=1}H_q(\zeta(q+1)).
                                                                          \tag{2}

$$

If $q\notin\mathcal P$ is **any** actual multiplicative prime of $B$ outside $2S$, then

$$

       M\mid\mathscr H_{q,S},\qquad
       0<|\mathscr H_{q,S}|\le(q+1+2\sqrt q)^{8g}.                     \tag{3}

$$

The rational Hecke action on differentials of $X_1(L)$ and the integrality of all its eigenvalues give $H_q\in\mathbf Z[X]$; the product in (2) is Galois invariant and integral. The bound for absolute values follows componentwise from the weight-two Weil bound at the good prime $q$. In particular a container omitting $d$, or omitting any single applicable fixed split probe of the two-isogeny theorem, gives an effective bound for the **full** original supported modulus (1). Every such compulsory prime differs from all the original coefficient primes: $d$ ramifies in $k=\mathbf Q(\sqrt{-d})$, the ordinary probes split, while each $p\in\mathcal P$ is inert. The prime $d$ is always multiplicative for $B$, since $v_d(\Delta_{B,\min})=1+2v_d(I)>0$.

There is a second nonzero integer which applies to every true pole $r$ of the *original* $J$, of either splitting type:

$$

 M^2\ \Big|\ 
 \#J_1(2^{20}D_{S_r}^2)(\mathbf F_{r^8}),\qquad
              S_r=S\setminus\{r\},                                    \tag{4}

$$

where $J_1(n)$ is the whole modular Jacobian. At a true pole $B$ is good, so all radicals $D_{P_p}$ still divide $D_{S_r}$; the Jacobian in (4) has good reduction there. These poles never divide $2\prod_{p\in\mathcal P}p$. If each layer further satisfies $p\nmid D_{P_p}$, there is a smaller alternative,

$$

 M^2\ \Big|\ \#J_0(2^{10}D_{S_r}^2)(\mathbf F_{r^2}).                  \tag{5}

$$

If $r$ is split and the full Frobenius on all the marked primary factors has the same sign $\epsilon$, one may replace $\mathbf F_{r^2}$ on the right of (5) by the $\mathbf F_r$-points of the Jacobian itself for $\epsilon=1$, or its quadratic twist by $[-1]$ for $\epsilon=-1$. No common-sign convention is needed for (4) or (5). All divisibility assertions can be intersected by integer greatest common divisors over any chosen finite set of actual test primes. We prove them without attributing an arbitrary prime-power eigensystem to a single characteristic-zero newform.

## 1. The Selmer deformation and its dyadic twist

Suppose first that $P=p^h$ has $p\mid D_P$. Then $p\in S$ and $B$ is multiplicative at $p$, because $B$ is semistable there and the good discriminant valuation would be zero. Use the **covariant** $P$-torsion $B[P]$, of determinant the cyclotomic character, in this case. Its restriction at $p$ is a possibly nonsplit upper triangular extension with diagonal $\mu\chi_p,\mu$, where $\mu$ is an unramified sign. The residual characters are distinct on inertia since $p>37$. We will twist by one Dirichlet character $\kappa$ of conductor dividing $32$, order dividing eight. Its value group is regarded as Teichmüller lifts in a sufficiently large coefficient DVR $\mathcal O$; at $p$ it is unramified. Consequently both the residual representation and the actual Artinian deformation

$$

                   \rho_h=B[P]\otimes\kappa
                          \quad\hbox{over }\mathcal O/P\mathcal O       \tag{6}

$$

meet the precise **Selmer** condition of Wiles, Chapter 1, §1 (i)(a), p.456. There is an unramified quotient lifting the chosen unramified residual quotient, and on inertia the determinant equals $\chi_p$, equal to $\chi_p\omega^{-1}$ times the Teichmüller residual determinant there. This is the fixed-weight-two deformation problem, not an inference from the existence of a possibly different characteristic-zero lift. It permits a finite-flat residual representation as well as a non-flat residual one. A tame or wild Tate-extension entry at $p$ does not change these two conditions.

Here and below the primary references for the deformation argument are A. Wiles, *Modular elliptic curves and Fermat's last theorem*, Ann. of Math. 141 (1995), 443–551, Chapter 1, §1, (1.1)–(1.6); Chapter 2, §3, Theorem 2.14, (2.24)–(2.25), and Theorem 2.17; Chapter 3, Theorem 3.3. [Original paper, printed pp.455–459, 503–505, 515 and 525](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf). Theorem 3.3 uses the existence of a minimal datum for a residual representation of local types (A), (B), or (C) at its ramified non-coefficient primes. The proof and Theorem 2.17(i), printed p.515, then allow every enlargement of its finite set and removal of the local restrictions at auxiliary primes. We verify existence of such a minimal datum directly for the twist in (6).

At an odd $\ell\ne p$ the twisting character will be unramified. If the residual torsion is ramified, semistable multiplicative reduction gives the unramified diagonal characters with ratio the residual cyclotomic character and a nonzero inertia transvection. Its fixed space is one-dimensional. This is Wiles's residual type (A). At $\ell=2$ the following choices suffice, after enlarging the residue field when necessary.

* If $B$ is potentially multiplicative, its local Tate representation is a quadratic twist of a split Tate curve. Cancel the restriction of this quadratic character on inertia with a global dyadic Dirichlet character. The resulting local character multiplying the Tate curve is unramified. Thus a ramified residual is of type (A), and an unramified one needs no condition in the minimal datum. The same argument includes multiplicative reduction already defined over an unramified extension.
* Suppose $B$ is potentially good and the local residual representation is absolutely irreducible. Take the trivial twist. Put $W=\operatorname{Ad}^0\bar\rho$. Schur's lemma and $p\ne2$ give $H^0(\mathbf Q_2,W)=0$. A nonzero $H^0(\mathbf Q_2,W(1))$ would induce a nonzero homomorphism between two absolutely irreducible two-dimensional representations differing by the mod-$p$ cyclotomic character. Such a homomorphism is an isomorphism. Equality of determinants would give $\bar\chi_p^2=1$ on the whole local group, whereas arithmetic Frobenius has $\bar\chi_p^2({\rm Frob}_2)=4\ne1\bmod p$. The trace pairing identifies $W$ with its dual. Local duality and the local Euler characteristic formula at a prime different from $p$ give $H^1(\mathbf Q_2,W)=0$. This is residual type (C), exactly with $W$ as in Wiles's (1.6).
* Suppose $B$ is potentially good and the local residual is reducible after a finite scalar extension. A stable residual line has a one-dimensional decomposition-group character $\lambda$. Potential good reduction makes its inertia image finite: it embeds through origin-preserving automorphisms of the good special fiber, of order dividing 24 in characteristic two, on any prime-to-two Tate module. Reduction mod $p>37$ therefore has semisimple inertia. Local abelian class field theory identifies the restriction $\lambda|_{I_2}$ with a character of $\mathbf Z_2^\times$. Its order is a power of two dividing 24, hence at most eight. Extend its inverse as the corresponding Dirichlet character ramified only at two. The inertial semisimplification is now $\operatorname{diag}(1,\lambda')$. It is the actual inertial representation since the order is prime to $p$. If $\lambda'\ne1$ this is Wiles's type (B); otherwise the twist is unramified at two, even if the lifted Artinian deformation has extra ramification there. This also covers scalar residual inertia.

The Dirichlet extensions in both cases can be made with conductor dividing 32. Indeed $\mathbf Z_2^\times=\{\pm1\}\times (1+4\mathbf Z_2)$, the second factor is procyclic, and its eighth powers form $1+32\mathbf Z_2$. A character of order dividing eight factors through $(\mathbf Z/32)^\times$. The identification of local and global inertia can use inverse reciprocity conventions by choosing the inverse Dirichlet character accordingly. We assert equality on inertia, sufficient here; the local uniformizer may acquire an unramified twist. When $B$ already has good reduction and unramified residual at two we may choose the trivial character.

Globally $\bar\rho$ is modular since the rational elliptic $B$ is modular and Dirichlet twisting preserves modularity. Its determinant is odd since $\kappa(c)^2=1$ at complex conjugation. Its restriction to $\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$ remains absolutely irreducible. Before twisting the image contains ${\rm SL}_2(\mathbf F_p)$ upon restriction to every index-two subgroup, by the full residual image and commutator subgroup of ${\rm GL}_2$. A scalar twist retains irreducibility. Theorem 3.3 now applies to its minimal type just checked; equivalently its proof via Theorem 2.17 yields $R_\mathcal D=\mathbb T_\mathcal D$ for the enlargement of the minimal datum to $\mathcal D=(\mathrm{Se},\{2,p\}\cup S,\mathcal O,\varnothing)$. At primes away from $2,p,S$ the actual (6) is unramified: its possible Tate inertia entry is killed by $P\mid v_\ell(\Delta_{B,\min})$, and the twist is unramified. Thus (6) itself induces a map to $\mathcal O/P\mathcal O$ from this Hecke ring. Local types (A)–(C) were used to start from a minimal datum. The final set with no auxiliary local restrictions includes residual-unramified places where (6) need not be unramified.

## 2. A single integral ambient space

Write $a_\ell(\bar\rho)$ for the prime-to-$p$ Artin conductor exponents, and $n_\ell$ for the dimension of residual inertia-invariants. With $\mathcal M=\varnothing$, the exact level (Wiles (2.24), printed p.504) is

$$

                  p\,\prod_{\ell\in(\{2\}\cup S)\setminus\{p\}}
                                  \ell^{a_\ell(\bar\rho)+n_\ell} .

$$

The factor $p$ occurs because the residual is ordinary. For odd $\ell\ne p$ we have $a_\ell+n_\ell=2$, by the vanishing of Swan for the original semistable lift there. At 2, before twisting, $a_2(\bar\rho_B)\le8$: Swan agrees with the elliptic lift, since wild inertia is pro-two and averaging commutes with reduction, and the residual invariant space has dimension at least that of the lift. The elliptic conductor exponent at two is at most eight. The inequality $a_2(V\otimes\kappa)\le a_2(V)+2a_2(\kappa)$ follows from the Artin conductor formula: on ramification groups where $\kappa$ is trivial no codimension changes, and each other elementary contribution increases by at most twice the codimension contribution of $\kappa$. The same argument works in the upper-numbering description if the tame image has a unipotent part. Therefore $a_2(\bar\rho)+n_2\le8+2\cdot5+2=20$. As $p\in S$, the whole displayed level divides $L=2^{20}D_S^2$.

The fixed-weight Hecke algebra in (2.25) is built from weight-two cusp forms, with prime-to-level operators, as a localization and an integral coefficient extension of the good Hecke algebra of the group $\Gamma_H$ at that level. It is a reduced finite torsion-free algebra over $\mathcal O$, as is also seen from Wiles's description after Proposition 2.15 of the good-operator ring inside the product of distinct characteristic-zero coefficient orders. The case of two residual unramified characters at $p$, for which a further $U_p$ choice would be needed, does not occur, since one of our diagonal characters is ramified. Every characteristic-zero eigenvalue system occurs in $S_2(\Gamma_1(L))$ by the divisor-level inclusion. This use of the full $\Gamma_1$ space allows all permitted diamond characters. We do not take a quotient by an idempotent with denominator divisible by $p$. For $q$ in (3), every component of $T_q$ is therefore annihilated by $H_q$. Under the map for (6), the value is $\kappa({\rm Frob}_q)\epsilon_q(q+1)$ where $\epsilon_q$ is the local multiplicative sign of $B$; the local representation is unramified modulo $P$ by (1). All these root-of-unity factors have order dividing eight. Embed the eighth roots in $\mathcal O$ if necessary. Evaluating (2) proves $P\mid\mathscr H_{q,S}$ for every such $p\mid D_P$. For the coefficient-flat factors $p\nmid D_P$, the earlier theorem gives the same conclusion from their trivial-character components of levels dividing $2^{10}D_S^2$, which also occur in $S_2(\Gamma_1(L))$. In each case divisibility of a rational integer by $P$ after extending coefficient DVRs is divisibility over $\mathbf Z_p$. The different coefficient primes are coprime. This proves (3).

## 3. Integer lengths and the modular Jacobian

Fix a single tested $P=p^h$, and omit $r$ from $S$ when applying the deformation problem for (4). At a true original pole $r$, the auxiliary elliptic curve has good reduction. At a split pole its actual Frobenius on $B[P]$ is scalar $+1$ or $-1$. At an inert pole its trace on the good model is zero and $r\equiv-1\bmod P$, so Cayley–Hamilton gives $\rho_{B[P]}({\rm Frob}_r)^2=I$ in this case also. For the twist in (6) Frobenius to the eighth power acts as identity modulo $P$, irrespective of the splitting type. For a coefficient-flat factor use the covariant dual of Dimitrov's universal representation, and the exponent two is already sufficient without a twist.

Let $\mathbb T$ be the corresponding local Hecke ring over $\mathcal O$, enlarge the coefficient DVR so all characteristic-zero systems in use are split, and put $U=\mathbb T^2$. View $U$ as a lattice over $\mathcal O$. It is finite free there, since $\mathbb T$ is a finite torsion-free order over a DVR. Let $A\in{\rm GL}_2(\mathbb T)$ be the matrix of arithmetic Frobenius at $r$ on the covariant universal representation. Take $a=8$, or $a=2$ without any twist. The actual Artinian map $\varphi:\mathbb T\to\mathcal O/P\mathcal O$ is surjective as an $\mathcal O$-algebra map, since constants already give every element. Coordinatewise projection gives a surjection

$$

       U/(A^a-I)U\ \longrightarrow\
                        (\mathcal O/P\mathcal O)^2,                     \tag{7}

$$

because $A^a=I$ on the right. Every eigenvalue of characteristic-zero Frobenius has complex absolute value $\sqrt r>1$. Consequently $A^a-I$ has nonzero determinant over $\operatorname{Frac}(\mathcal O)$, and the source of (7) is a finite-length $\mathcal O$-module. Its length is precisely the $\mathcal O$-valuation of the ordinary linear determinant on the $\mathcal O$-lattice $U$, and is at least $2h\,v_{\mathcal O}(p)$. This is a statement about the DVR length of a genuine rank-two quotient; no norm inequality over an abstract non-domain is used.

Over the fraction field, the good-operator Hecke ring splits as a product of the embedded normalized eigensystems contributing to the indicated localization. Each occurs once in its reduced order. The determinant on $U$ over $\mathcal O$ is correspondingly the product of the ordinary rank-two determinants $\det(1-{\rm Frob}_r^a\mid V_f)$ of those systems. If a coefficient ring is first extended, use the chosen embedding of its unramified coefficient field in the new DVR; this selects embedded eigensystems, without duplicating an eigensystem for distinct embeddings of the same base. Equivalently, after scalar extension one may work directly with the product-indexed order for the residual embedding of the actual representation. In the entire $H^1$ of $X_1(2^{20}D_{S_r}^2)$, the listed embedded eigensystems each occur with at least this multiplicity, including via degeneracy maps from their exact levels. All other Frobenius determinants, over a common splitting DVR, are integral and of nonnegative valuation. The Eichler–Shimura description at the good prime $r$ and the formula for point counts on the Jacobian identify this whole product with $\#J_1(2^{20}D_{S_r}^2)(\mathbf F_{r^a})$. Its valuation is thus at least $2h\,v_{\mathcal O}(p)$; division by $v_{\mathcal O}(p)$ gives divisibility by $P^2$ over the rational integers. For (4) use $a=8$ for all primes so that the target Jacobian integer is literally the same integer. For (5) all coefficient-flat systems belong to the indicated $\Gamma_0$ space and one uses $a=2$ throughout. For the asserted common-sign split variant apply the same proof to $A-\epsilon I$, whose characteristic-zero factors describe the untwisted Jacobian for $\epsilon=1$, or its sign twist for $\epsilon=-1$. Multiplication over the distinct $p$'s finishes the proof.

## Quantifiers retained

The finite support $S$ contains the actual failure-of-divisibility sets $D_{p^{h_p}}$; its size and primes are not asserted to be bounded over all original curves. Removing a true pole from $S$ in (4) and (5) is valid because the same actual auxiliary curve is good there. The proof uses an Artinian specialization of a reduced Hecke order and a DVR length on its full rank-two lattice. It does not identify an arbitrary specialization with one characteristic-zero form, or replace a nonzero point-count integer by a possibly zero trace test. These necessary conditions do not themselves settle absolute Serre uniformity.

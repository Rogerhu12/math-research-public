# R1352 — 四阶环面商的原旧测试中两个 CM 域的共同来源

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md)。以下保留全部证明正文。

# Both CM fields in the actual old test for the fourth-order toric quotient

Use \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), \(F=\mathbf Q(\sqrt{-2})\), \(M=KF\). Keep \(R=E_{-45000},D=E_{-648},D'=E_{-200}\) and their reference curves \(E_{81},E_{25}\). Write \(q=\chi_{-8}\circ N_{K/\mathbf Q}\), and let \(\xi(g)=(g\sqrt[3]{15}/\sqrt[3]{15})^{-1}\). We use the two complete tests for \(\xi,\xi q\) on the one definite Jacquet–Langlands representation \(\Pi\) of the rational newform of \(R\) on the quaternion algebra of discriminant five. All primes under consideration are sufficiently large \(p\equiv 11,17\bmod24\). They are inert in \(K\) and split in \(F\). The [fourth-order quotient](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md) defines the actual numerator sphere, the unit reference at the first layer and the two whole-primary criteria.

We identify a common second CM field in **every contributing unary slot of one kind** for a finite theta expansion that projects back to the actual numerator. The proof includes the nonunit residue strata, the uniformizer at three and the fixed old Hecke projection. The same two Artin representations realize a two-character induction identity over \(M\). The first- and third-order \(K\)-angular coefficients at the fixed good prime seven distinguish the directions of the two CM fields in the individual unary slots.

## The order-four character and its two inductions

Put \(T_s=(\mathbf Z_2+2^s\mathcal O_{K,2})^\times/\mathbf Z_2^\times\) for \(s\ge1\), \(T=\mathcal O_{K,2}^\times/\mathbf Z_2^\times\), \(\omega=(-1+\delta)/2\). In \(T/T_4\), the classes of \(\omega,\delta,u=1+4\omega\) have respective orders \(3,2,4\). Indeed \(\delta=1+2\omega\) lies in \(T_1\setminus T_2\), \(\delta^2=-3\), and \(u^2=-15-8\omega\) belongs to \(T_3\setminus T_4\). Since \(|T/T_s|=3\cdot 2^{s-1}\), these give the full direct product. The \(2\)-component of \(q\) takes the value one on \(\omega,\delta\) and minus one on \(u\), by their norms \(1,3,13\). It is trivial on \(T_4\). Define \(\nu(\omega)=\nu(\delta)=1,\ \nu(u)=i\). This gives a global ring class character of conductor \(16\) over \(K\): the ordinary ideal class group is trivial, the character is trivial on all global units and rational local units, and its restriction is nontrivial on \(T_3\). Its square is \(q\), including the values at primes away from two, by the same class-number-one description. Write \(c\) for the nontrivial element of \(\operatorname{Gal}(K/\mathbf Q)\). We have \(\nu^c=\nu^{-1}\).

Let \(g=\operatorname{Ind}_K^{\mathbf Q}\nu\) and \(h=\operatorname{Ind}_K^{\mathbf Q}(\nu\xi)\) in Galois notation. The corresponding automorphic inductions are weight-one forms. The field cut out by \(g\) is a dihedral extension of degree eight: complex conjugation of order two acts by inversion on the cyclic quartic extension of \(K\). Its quadratic pairs include \(K\) and \(F\), since \(q=\chi_F|_{G_K}\). More explicitly \(g\otimes\chi_F\simeq g\) by \(\nu q=\nu^c\); the corresponding index-two subgroup over \(F\) is a Klein four group, since the distinct rotation subgroup fixes \(K\). Clifford theory gives
\[
                   g=\operatorname{Ind}_F^{\mathbf Q}\beta,\qquad
                   \beta^2=1.                                      \tag{1}
\]
Choose one of the two inducing characters so that \(\beta|_{G_M}=\nu|_{G_M}\); both restrictions agree on \(G_M\) since this restriction of \(\nu\) has order at most two. The other factor \(h\) has projective torus ratio \(q\xi^2\) of order six and does not have this same second-field self-twist.

For any characters \(\psi\) of \(G_F\) and \(\theta\) of \(G_K\), with \(\theta\) anticyclotomic, write \(g_\psi=\operatorname{Ind}_F^{\mathbf Q}(\beta\psi)\), \(h_\theta=\operatorname{Ind}_K^{\mathbf Q}(\nu\xi\theta)\). Mackey, or explicitly the action on the four cosets, gives the exact identification
\[
 g_\psi\otimes h_\theta =
 \operatorname{Ind}_M^{\mathbf Q}(\psi_M\xi_M\theta_M).              \tag{2}
\]
Subscripts \(M\) denote restriction. Here the two factors \(\beta_M,\nu_M\) disappear by (1). At \(\psi=1\) the right side is \(\operatorname{Ind}_K^{\mathbf Q}(\xi\theta)\oplus\operatorname{Ind}_K^{\mathbf Q}(\xi q\theta)\), since \(G_M\) is the kernel of \(q\) in \(G_K\). After tensoring with \(V_R=\operatorname{Ind}_K^{\mathbf Q}\varphi_R\), it can also be written as the direct sum of the two inductions to \(\mathbf Q\) from \(M\) of
\[
 (\varphi_D)_M\,\theta_M\,\psi_M,\qquad
 (\varphi_{D'})_M\,\theta_M^{-1}\,\psi_M .
 \tag{3}
\]
In the second summand conjugate by the nontrivial element of \(\operatorname{Gal}(M/F)\). It fixes the restriction of \(\psi\), exchanges the two CM characters above \(K\), and inverts \(\xi,\theta\); the identities \(\varphi_R\xi=\varphi_D,\varphi_R\xi^{-1}=\varphi_{D'}\) now give (3). At \(\theta=1\) this is precisely
\(\operatorname{Ind}_F^{\mathbf Q}((V_D|_{G_F}\oplus V_{D'}|_{G_F})\otimes\psi)\).
For finite-order characters the primitive complex Rankin functions factor accordingly with all Euler factors by equality of the actual representations. At \(\psi=1\) their product is the numerator in the previous note times its reference, so it differs from the original quotient by the *square* of the reference. The normalized original reference has nonzero unit specialization in the signed ratios, as proved there. We will keep the quotient and its first-sphere normalization when taking a \(p\)-adic reading.

At the indicated primes \(g\) has the two distinct Frobenius eigenvalues at a reflection of its dihedral group. It therefore has the ordinary CM families for the split field \(F\) with the usual choice of prime over \(p\). The ordinary family varies a character supported at one prime over \(p\); an anticyclotomic finite character ramified at both primes is not itself an ordinary specialization just by (2). At an inert \(p\) in \(K\), a sufficiently ramified primitive \(K\)-anticyclotomic character \(\theta\) gives a ramified induced parameter for \(h_\theta\), with both local characters ramified and exchanged by Frobenius. For the odd-order wild characters here they are distinct (\(\theta\ne\theta^{-1}\)); the primitive theta newform is supercuspidal at \(p\), with \(U_p=0\). The two unramified weight-one refinements of \(h\) do not make these wild specializations part of an ordinary \(K\)-CM Hida family. Thus (2) is an identity of the representations for both character variables, including the true wild characters, without asserting an ordinary two-variable reciprocity theorem at those characters.

## A left and a right old character on the actual numerator

We use the isometric algebraic model of \(\Pi\) on the class-number-one order \(\mathcal R=\mathcal O_K+\mathcal O_K\delta^{-1}(1+j)\), \(j^2=-5\), from the previous note. Write \(\Gamma=\mathcal R^\times=\mu_6\), \(G=\prod_{v=2,3,5}\mathcal R_v^\times\), and give \(G\) Haar mass one. Let \(f\) be the original nonzero old numerator test: it has the full right \(\xi^{-1}\) torus character at the three old primes in the convention \(\int f(t)\xi(t)\,dt\). All other finite components are spherical. Set \(\lambda=\xi q\) and \(T^0=\prod_{v=2,3,5}\mathcal O_{K,v}^\times\). Take the shell \(\mathcal S\) of integral matrices with Smith factors \((1,4)\) at two and units at three and five. Define
\[
 c(z)={\bf1}_{\mathcal S}(z)\int_{T^0}\lambda(t) f(tz)\,dt .
\]
Thus \(c(sz t)=\lambda(s)^{-1}\xi(t)^{-1}c(z)\) for \(s,t\in T^0\). This is an actual nonzero coefficient function. At \(h=(\mathrm{diag}(1,4),1,1)\) the integral is the basal \(\lambda\)-period of the translate of \(f\), up to the common torus volume: \(h_K=1\) permits all valuations to be removed by a global element of \(K^\times\). At two the projection onto the \(\lambda\)-line after this translation is nonzero, since the six-vertex test has \(v'(h)=1\) in (4) of the previous note and the reference functional is evaluation at the base vertex. The other two local tests coincide with the reference. The basal Rankin value is \(L(D_0,1)L(D'_0,1)\ne0\). Waldspurger with these actual local tests gives \(c(h)\ne0\).

Define on the old units
\[
 c_{\rm eff}(x)=\frac{1}{6}
     \sum_{\substack{y\in\mathcal R,\ {\rm Nrd}(y)=4\\
                     y\ {\rm primitive\ at}\ 2}} c(yx).
\]
There are six unit-cosets, each with six global generators. The left action of \(\Gamma\) on \(x\) permutes those generators on the right. Hence \(c_{\rm eff}\) defines an automorphic vector at a fixed tame level using the class-number-one chart. It has the same right character on \(T^0\). With compatible counting and Haar measures the original vector satisfies
\[
 \langle c_{\rm eff},f\rangle_G
       =\int_{\mathcal S} c(z)\overline{f(z)}\,dz
       =\int_{\mathcal S}|c(z)|^2\,dz>0 .                         \tag{4}
\]
For the first equality write the six cosets as \(yG\), using invariance of \(f\) under the global left element \(y^{-1}\) and its good spherical components elsewhere. The six choices of generator give the same integral by left \(\Gamma\)-invariance. The last equality is orthogonality of the left compact torus projector on the torus-stable shell. This gives the analogue of [the weight-two dyadic return](R1297-one-constant-weight-ordinary-tangent-on-the-native-dyadic-annulus.md) for the different definite algebra and the different original numerator.

Let \(e_R\) be the self-adjoint projector to the whole Hecke packet of the rational newform of \(R\) at this fixed level, and \(P_\xi\) the complete right old toric projector. The latter includes the uniformizer at the ramified place three. Compactness modulo the center permits a common sufficiently deep principal level for the finite collections of old translates. The good Hecke algebra is semisimple on the fixed level; finitely many good operators isolate the packet by strong multiplicity one. Their polynomial may be taken over \(\mathbf Q\) since the packet is Galois invariant. The complete toric eigenspaces at all three old places have dimension one. Consequently their common line in the packet, spherical elsewhere, is the line of \(f\), and
\[
                  P_\xi e_R c_{\rm eff}=k f,\qquad
        k=\|c\|_{\mathcal S}^2/\|f\|_G^2>0 .                       \tag{5}
\]
The scalar is fixed and algebraic by the finite definite model. In using (5) one must not infer right equivariance under the uniformizer from the compact-unit equivariance of \(c_{\rm eff}\). Indeed conjugation by \(\delta\) can change \(a\equiv b\bmod\delta\) into \(a\equiv-b\bmod\delta\) in this particular order. Instead, in the complete toric period with its wild translate supported only at \(p\), right translation by an old torus element acts on the period by its prescribed inverse character by global Haar change of variable. The complete period of \(P_\xi v\) is therefore exactly that of \(v\), also with a nontrivial wild character. This computes the moment of (5) using \(e_R c_{\rm eff}\). The period may then be written using old unit representatives by the global class number one. The same equality holds for the polynomial on the whole finite wild quotient: it follows by finite Fourier inversion, including imprimitive characters on the same chosen sphere. Thus it holds for the coefficient moments in that quotient, not just the complex squared primitive norm.

The scalar good projector, written as a fixed finite linear combination of the integral Hecke operators \(T_d\), introduces only finitely many fixed integers \(d\) prime to \(2,3,5\). We omit study primes dividing them or the fixed denominators. To see exactly which angle it preserves, glue the norm-\(d\) local ideals, the primitive norm-four ideal at two and the chosen primitive norm-\(p^m\) ideal at \(p\). The coprime primary factors determine the local ideal independently, and class number one gives a global generator up to one group \(\Gamma\). Passing to the adjugate \(\alpha=\delta^{-1}(a+bj)\), the reindexed shell has
\[
 Na+5Nb=12d p^m,\qquad a\equiv b\bmod\delta,\qquad
 p\nmid ab,\qquad \alpha\text{ primitive at }2.                    \tag{6}
\]
At primes dividing \(d\) **all** integral ideals used by \(T_d\) are included. This uses the standard integral weight-two normalization; central lower layers from Hecke products are included when reexpressing their polynomial as a linear combination of \(T_d\). The local evaluations at \(2,3,5\) are exactly the function \(c\) at the displayed \(\alpha\). More explicitly the disjoint norm-four left factors in \(c_{\rm eff}\) reindex the integral norm-\(dp^m\) pairs by (6). Multiplication on the left by any such \(2\)- or good-prime adjugate factor is a unit at \(p\), so it preserves the kernel line modulo \(p^m\). Equivalently the \(p\)-part of the glued ideal is still the original vertex. Both ways give the same exponent
\[
 i(a,b)\equiv
 -{\log_p(a/\bar a)-\log_p(b/\bar b)\over
                               2\log_p(\gamma/\bar\gamma)}
                         \pmod {p^{m-1}} .
\]
In this argument \(c\) depends on reduction at a fixed finite modulus only, and includes the full old torus average. Central factors of the integral norm act trivially. The group of six simultaneous units is divided out only once. Thus the linear combination of (6), with its fixed Hecke coefficients, \(1/6\), and \(1/k\) from (5), computes the actual first-layer second and third raw angular moments of the preceding note. It also gives the actual finite toric polynomial on each specified sphere. It does not replace those coefficients by the norm of a single projected point.

## Every surviving second unary slot has the same extra self-twist

Take a finite old residue modulus large enough for \(c\) in (6). Extend \(c(\delta^{-1}(a+bj))\) by zero off the actual integral congruence and shell. On each independent unit orbit of the two residues, expand the extended function in characters \(A(a)B(b)\) of the two copies of the finite old unit group \(U\). More formally choose representatives of the valuation strata and evaluate the characters on the unit multipliers from those representatives. Fourier components are allowed only if the stabilizers act trivially on the corresponding characters. This applies also to a zero residue, where the entire stabilizer must act trivially. The congruence modulo \(\delta\) need not be invariant under *independent* multiplications; the extension by zero is invariant under its required correlated left and right transformations. In fact left \(s\) changes \((a,b)\) into \((sa,sb)\) and right \(t\) into \((at,b\bar t)\). These preserve integrality, the old unit conditions and the Smith factors at two. The projections onto simultaneous eigenspaces for the independent abelian unit actions commute with the correlated action. Consequently every surviving term satisfies as characters of \(U\)
\[
        A B=(\xi q)^{-1},\qquad A B^c=\xi^{-1},\qquad
                       B/B^c=q.                                    \tag{7}
\]
The last equality need not read \(B^2=q\) for a single univariate row, as its restriction to rational units may be nontrivial. It gives the precise self-twist needed below. It holds on all the residue strata, including both coordinates nonunit where allowed.

Here the two variables are genuinely separable in each finite Fourier component. After the extension by zero the remaining global norm condition is extraction of the coefficient of degree \(12dp^m\) from a product of unary series of norms \(Na\) and \(5Nb\). The primitive-at-\(p\) condition amounts to excluding the \(p\)-multiples in each unary series. At first layer the logarithmic difference in (6) is \(p\)-integral after the displayed normalization. Its second and third powers expand by the binomial theorem into a finite sum of products with the corresponding individual logarithmic moments. For a higher finite character use the separated norm-one ratios \(a/\bar a,\ b/\bar b\) with inverse exponents. Each separate theta sum kills a character nontrivial on any of the six global units: the element sum can be reindexed by that unit, its norm is unchanged and the \(p\)-adic logarithm and the pro-\(p\) character kill roots of unity. Thus in any term that contributes, both \(A\) and \(B\) are genuine finite ray characters of \(K\), defined from principal ideals. Taking inverse conventions for the ideal labels conjugates both characters and leaves the self-twist \(q\) unchanged.

The nonunit strata do not change this conclusion. At \(2,3,5\) the prime of \(K\) is unique. If its valuation is fixed below the modulus exponent, factor out that fixed power of a generator and impose a unit condition on the remaining element. If the residue is zero, factor out the modulus power and impose no further unit condition there; the character at that factor is then trivial. One may use the generators \(2,\delta,5\); their ratios with their conjugates are roots of unity. The factorization produces old shifts of the norm, fixed constants, and old Euler depletions of the normalized unary series, without adding a moving logarithmic term. The finitely many good Hecke indices \(d\) in (6) change only the extracted coefficient, not these identities of unit characters.

Choose the ideal-label convention agreeing with (7) and put \(\kappa=B\nu\). Since \(\nu/\nu^c=q\), (7) implies \(\kappa^c=\kappa\). Every invariant finite character of \(G_K\) extends to \(G_\mathbf Q\): take its values on \(G_K\) and assign a sign to the actual complex conjugation of order two, using invariance to check the group law. In idele terms the character on \(K\) is therefore a norm pullback of a Dirichlet character. It follows that \(B=\nu^{-1}\kappa\) and \(A=(\nu\xi)^{-1}\kappa^{-1}\). Automorphic induction does not distinguish a character from its \(c\)-conjugate. Therefore the weight-one unary sources for \(B,A\) are \(g,h\) respectively, up to reciprocal finite Dirichlet twists. All the \(B\)-rows retain the additional \(F\)-CM presentation (1), and the reciprocal Dirichlet factors cancel in their product tensor (2). This proves the second-field assertion for the components that occur in the actual projected test (5). It uses neither an independent choice of one input point nor the unprojected value of the rank-zero row alone.

Finally the fixed splitter of the dyadic return is seven. In the primitive norm-four shell the order formula reduces to \(Na+5Nb=12\); \(b=0\) would be central-imprimitive at two, so \(Nb=1,\ Na=7\). The ratio \(a/b\) is \(3+\omega\) or its conjugate times a sixth root of unity. Both conjugate classes occur: exactly half of the choices of the two unit factors satisfy \(a\equiv b\bmod\delta\), giving the 36 generators of the six vertices. Write \(\varpi=3+\omega\) and \(\mathfrak l=(\varpi)\). The prime \(7\) splits in \(K\) and is inert in \(F\), so (7) gives \(B(\bar{\mathfrak l})=-B(\mathfrak l)\). In the normalized \(B\)-unary series, after stripping its displayed fixed shifts and constants, multiply the ideal weight by the \(K\)-angular character with exponent \(z\) and local logarithm of \(b/\bar b\). The first and third derivatives of its coefficient at seven are exactly
\[
       2B(\mathfrak l)\bigl(\log_p(\varpi/\bar\varpi)\bigr)^j,
                         \qquad j=1,3.                              \tag{8}
\]
Use the standard ideal normalization; the corresponding element sum has an additional factor six. Formula (8) is a finite two-ideal calculation, and both values are nonzero for every study prime: \(\varpi/\bar\varpi\) is a \(p\)-unit with unequal valuations at the two primes over seven and hence cannot be a root of unity. The local logarithm on units of \(K_p\) has roots of unity as its kernel. By contrast the coefficient at seven vanishes identically throughout the \(F\)-CM family of (1), since no ideal of \(F\) has norm seven. This distinguishes the two directions on the very same normalized row even after all its Dirichlet twists.

The nonzero fixed coefficient in (8) is before extraction at \(12dp^2\) and before the complete Hecke linear combination in (5)–(6). It neither proves that the complete numerator moment survives nor identifies the \(F\)-ordinary variable with the \(K\)-angular derivative. The two whole-primary criteria continue to require the latter complete reading. Equation (2) gives the common two-character arithmetic source in which a further comparison could be tested.

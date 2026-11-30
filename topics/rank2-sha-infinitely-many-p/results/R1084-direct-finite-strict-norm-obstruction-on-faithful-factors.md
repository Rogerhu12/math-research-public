# A direct finite-level strict norm obstruction on the genuine faithful factors

**会话核验：2026-11-30。** 接续[完整单循环 Heegner 压缩](R1084-single-cyclic-whole-heegner-binomial-compression.md)、[同一循环塔的真实 faithful Sha](R1084-single-cyclic-tower-heegner-nonvanishing-and-faithful-sha.md)、[同一物理 p-log](R1084-single-physical-p-adic-logs-of-full-heegner-sums.md)及[exact compact norm 的成本](R1084-exact-local-cost-of-a-strict-cyclic-selmer-norm.md)。根核有限 Selmer 类经真正 abelian morphism 的像，不先假设它能提升为 compact 类；末节的局部范数限制独立于 faithful Sha 与 Newton 多边形。

Let \(C_j/K\) be a cyclic ring-class quotient of order \(n=p^j\) from the prescribed-line ordinary construction, with generator \(\sigma\), unique predecessor \(C_{j-1}\), and \(A_j=\ker(\operatorname{Res}_{C_j/K}E\to\operatorname{Res}_{C_{j-1}/K}E)\) for the actual norm map. Include \(j=1,\ C_0=K\). Let \(X=\sigma-1,\ O_j=\mathbb Z_p[\zeta_{p^j}]\), with uniformizer \(\varpi_j=\zeta_{p^j}-1\). We use levels for which the full \(\varpi_j\)-Selmer of \(A_j/K\) is one-dimensional and \(A_j(K)\) has positive rank over \(O_j\). The preceding true Heegner sums supply this at the ordinary levels specified below. Then the faithful \(p\)-adic Mordell--Weil lattice has \(O_j\)-rank one and \(\Sha(A_j/K)[p^\infty]=0\), by the Kummer sequence. There is no global \(p\)-torsion in \(E(C_j)\), by the large residual image and solvability of the ring-class Galois group. These arguments impose no finiteness assumption on \(\Sha(E/K)[p^\infty]\).

Suppose \(s_B\) is an actual usual \(\operatorname{Sel}_{p^B}(E/C_j)\) class, strictly zero at every place above \(p\), and its corestriction reduced modulo \(p\) is some nonzero \(y\in\operatorname{Sel}_p(E/K)\). Different classes and different higher corestriction values are allowed at different \(B\). The morphism
\[
 g=\sigma^{n/p}-1:\operatorname{Res}_{C_j/K}E\longrightarrow A_j
\]
is defined over \(K\); its composite with the inclusion of \(A_j\) in the restriction of scalars is the displayed difference endomorphism. Indeed the sum over the last degree-\(p\) subgroup kills the difference. Finite-coefficient Shapiro and functoriality of the usual local Kummer images give \(g_*s_B\in\operatorname{Sel}_{p^B}(A_j/K)\), still strictly zero at every place above \(p\). As the faithful Sha vanishes it is the Kummer class of an actual \(w\in A_j(K)\otimes\mathbb Z_p\) modulo \(p^B\).

In \(\mathbb F_p[\langle\sigma\rangle]\) we have \(g=X^{n/p}\) after inclusion and \(X^{n-1}=\sum_{a=0}^{n-1}\sigma^a\). Put \(\phi=n-n/p\). Therefore
\[
 X^{\phi-1}\,\iota_*g_*s_1
       =X^{n-1}s_1=\operatorname{res}_{C_j/K}y\ne0 .
\]
The nonzero assertion follows from inflation--restriction and \(E[p](C_j)=0\). If \(w\) were \(\varpi_j\)-divisible, \(X^{\phi-1}w\) would be divisible by \(p\) on this faithful lattice, since \(p\) has uniformizer valuation \(\phi\). This contradicts the displayed finite Kummer equality. Thus every actual Mordell--Weil lift \(w\) is an \(O_j\)-generator. Its localization at all \(p\) places belongs to \(p^B\) times the completed local group, by the local Kummer injection. This argument first applies a true abelian morphism to the finite class; it makes no lift of \(s_B\) to the compact Selmer over \(C_j\).

For the degree-\(p\) data of the exact strict norm theorem, write \(\Lambda=\ker(N:L_C\to L_C)\) and \(\ell=\operatorname{loc}_p(u)\) for its integral global faithful generator. If \(e=\max\{i:\ell\in\varpi^i\Lambda\}\), saturation of \(\Lambda\) in the torsion-free local lattice gives
\[
                        (p-1)B\le e.
\]
Here \(w\) is a unit multiple of \(u\) since both generate the same faithful Mordell--Weil lattice. This necessary finite-level bound requires only nonzero corestriction modulo \(p\); no exponent of a base finite quotient of Sha appears. The stricter exact-compact norm bound for a fixed strict target remains the one previously proved.

At all the completely \(p\)-split ordinary levels, use the fixed finite layer in the physical logarithm theorem, with \(p\) split in \(K\) and \(a_p\not\equiv1\pmod p\). There is an equally direct bound from the actual primitive \(\chi\)-point for any character of exact order \(p^j\) having unit labels in all the selected conductor coordinates. Let \(t\) be their number and let \(Z_\chi\) be the complete signed Heegner sum. Choose the auxiliary division depth large enough that every \(a_{q_i}\) is in \(p^D\) with \(D(p-1)>t\). Then
\[
 W_\chi=Z_\chi/\varpi_j^t\in E(C_j)\otimes O_j
\]
is integral and primitive. Indeed the multivariate expansion of \(\prod_i(1+\varpi_j)^{a_i s_i}\) through degree \(t\) has every term with a missing variable multiplied by a full genuine norm \(a_{q_i}\); it vanishes modulo \(\varpi_j^{t+1}\). The only remaining degree-\(t\) term equals the original full derivative times \(\prod_i a_i\), which is a unit. That raw derivative is residually nonzero by the prescribed ordinary core and Zhang primitivity. Exact division descends to \(C_j\) by torsion-freeness as in the cyclic compression result. This argument works for \(t\ge p\) and every \(j\ge1\). In particular every such \(A_j\) has genuine positive Mordell--Weil rank and the preceding hypothesis on its Sha holds.

For clarity, the eigenline carries no rational projector denominator. The faithful part inside \(E(C_j)\otimes\mathbb Z_p\) is exactly \(A_j(K)\otimes\mathbb Z_p\): the kernel of the norm consists of the \(K\)-points of the abelian norm kernel, and is saturated after tensoring because \(E(C_{j-1})[p]=0\). Flat extension to \(O_j\) preserves this statement. The eigenvector \(W_\chi\) is in that kernel (the last subgroup sum is zero on its faithful character). Use the actual generator \(w\) above to identify the extended lattice with \(O_j[T]/(\Phi_n(T))\), \(T=\sigma\) on the point factor. If \(\xi=\chi(\sigma)^{-1}\), the kernel of \(T-\xi\) is generated over \(O_j\) by the monic integral polynomial
\[
 D_\xi(T)=\frac{\Phi_n(T)}{T-\xi}.
\]
Indeed divisibility by this monic polynomial follows in the integral polynomial ring upon cancelling \(T-\xi\); in degrees below \(\phi\) the quotient is a constant. Primitivity of \(W_\chi\) in the full lattice therefore gives \(W_\chi=u_\chi D_\xi(\sigma)w\) for \(u_\chi\in O_j^\times\). Strictness of the finite top now implies, in any single genuine \(p\)-split frame,
\[
                     \lambda(W_\chi)\in p^B O_j .
\]
All Galois translates of the localization of \(w\) have the stated divisibility because the finite top is strict at the full set of places over \(p\). No factor \(p^j\) has been inverted.

To apply the physical bound, one may prescribe any primitive compact positive base class \(Y'\in T_K\) whose localization at the chosen split \(p\)-place is nonzero. Write \(d'=v_p(\lambda(\operatorname{loc}Y'))\). The usual local condition at every level is the finite Kummer image, so the inverse limit defines the same element of the completed local point group, hence the stated normalized logarithm without assuming \(Y'\) comes from a global point. In the binomial compression proof the actual local \(t\)-th coefficient has valuation \(d'\) once the core is taken at precision greater than \(d'\); all lower coefficients can be made divisible by \(p^{M_0}\) with \(M_0\ge\max(m,d'+t+1)\). Choose \(k\ge M_0+\lfloor\log_p t\rfloor\) and the auxiliary division depth as in the physical logarithm theorem. The same Newton polygon proof there gives, for all but at most \(d'\) values \(1\le j\le k\),
\[
                    v_p(\lambda(Z_\chi))\le d'+t/\phi(p^j)
\]
in the fixed frame and unit direction. Consequently \(v_p(\lambda(W_\chi))\le d'\), and every strictly localized finite top at any such level with nonzero corestriction modulo \(p\) satisfies \(B\le d'\). In particular start with a primitive strict \(Y\), and use \(Y'=Y+pP\) for any actual non-torsion positive \(P\). This retains \(y\bmod p\), with \(d'=1+v_p(\lambda(P))\) independent of \(j,k\). The bound controls all finite tops with nonzero residual trace along the specified tower, irrespective of which higher lifts of that trace were chosen. It does not construct any top of depth \(B>d'\) for the same conductor family.

## Local norm restriction at the layers above the logarithmic depth

In the family just used, the selected primes \(q_i\) are totally ramified in each \(C_j/K\) with exact degree \(p^j\), and are good places of residue characteristic distinct from \(p\). Let the auxiliary construction give a genuine core \(H(Q,m)=\langle Y'_m\rangle\) with \(m>d'\). Reduction or the same primitive-core comparison gives \(H(Q,b)=\langle Y'_b\rangle\) for every \(b\le m\). If a finite top at level \(B\) has nonzero residual trace and is strict at \(p\), put \(b=\min(B,j,m)\) and \(b_K=\operatorname{cor}(s_b)\). At each \(q_i\) the localization of \(b_K\) is the Kummer image modulo \(p^b\) of a norm of local points. At good reduction the formal kernel at \(q_i\) is uniquely \(p\)-divisible. Total ramification fixes the entire residue field: summing all \(p^j\) conjugates of a reduced point gives \(p^j\) times that point. Thus the local norm has zero Kummer class modulo \(p^b\). At all other places the usual local conditions are maintained by the true norm, and the original \(p\)-local class is zero. In particular \(b_K\) belongs to the modified \(H(Q,b)\), since zero also satisfies each transverse condition. Its reduction is nonzero, so it is a unit multiple of \(Y'_b\). Localizing at the chosen split study prime, where \(\lambda(\operatorname{loc}Y')\) has valuation \(d'\), proves
\[
                         \min(B,j,m)\le d' .
\]
For \(j>d'\) and \(m>d'\) this already forbids \(B>d'\) at *every* layer, regardless of the exceptional Newton slopes or the faithful arithmetic. The direct faithful-logarithm bound still applies on each individual layer. Only the levels \(1\le j\le d'\) admit the proposed deeper strict top without violating this elementary local norm test. The possible exceptional set of at most \(d'\) Newton weights can contain all those levels. Nothing here supplies a deeper top on any of them.

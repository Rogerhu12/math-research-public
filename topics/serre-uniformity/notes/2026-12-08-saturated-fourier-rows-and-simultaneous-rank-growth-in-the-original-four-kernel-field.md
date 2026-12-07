# Saturated Fourier rows, the entire original denominator, and simultaneous growth in the actual two- and four-isogeny fields

Let \(E/\mathbf Q\) be non-CM, with a nonsplit-Cartan normalizer prime \(p>37\), \(J=j(E)=a/n\) in lowest terms, \(n>0\). Write \(h(J)=\log n+\log^+|J|\). Let \(\alpha\) have order \(d>4\) on \(\mathbf F_p^\times\). The systems in one **unordered** type \(\{\alpha,\alpha^{-1}\}\) are normalized weight-two complex eigenforms \(g\) of conductor \(p^2\), trivial center, with that reciprocal principal-series inertial pair. Conjugate eigensystems within this fixed type are counted individually. Put \(s_\alpha\) for their number.

Use one of the following actual rational neighbor maps, with transported \(p\)-orientation, or the plus quotient when \(\alpha\) is even. The first is the augmentation of the three original two-kernels. The second takes the difference of the two original four-kernels over each two-kernel. The third, when the hypotheses of the [two eight-line summands](2026-12-07-the-second-octahedral-summand-and-the-fixed-even-scalar-at-four-and-eight.md) hold, uses either one of the two rational four-point signed sums over the cyclic eight-kernels. Write \(m=2,4,8\), respectively. For a single indicated map, let \(r\) be the number of systems of the given type for which its **entire actual image is torsion**. Then
\[
                r\log n\ll p^2\log(2p).                                      \tag{1}
\]
For \(d\ge8\sqrt p\,2^{\omega(d)}\) one has the full-height inequality
\[
                r\bigl(1+h(J)\bigr)\ll p^2\log(2p).                           \tag{2}
\]
All constants are absolute. A positive fraction of all the systems in a type satisfying the torsion condition forces \(n^{1/p}\le p^{C}\), with \(C\) depending only on the fraction. This conclusion about the entire original denominator in (1) holds for every \(d>4\). The result applies to the actual abelian quotients and every original quadratic Cartan field, regardless of its ramification at \(p\). No lower bound on the absolute size of the complex \(J\) occurs in (1).

For a concrete consequence, suppose \(J>1728\) and the two-division image is \(S_3\). The four-line difference \(W_4\) is irreducible and the mod-four image is full by R1933; the two-line augmentation \(W_2\) is the standard representation of \(S_3\). Let \(F_6\) be the field of one original cyclic four-kernel, \(F_2\subset F_6\) the field of the two-kernel below it, and \(\epsilon\) the actual quadratic Cartan character at \(p\). Put \(G=g\epsilon^j\), \(j=0\) for even \(\alpha\), \(j=1\) for odd \(\alpha\). In each type in (2), at least
\[
        s_\alpha-\frac{C p^2\log(2p)}{1+h(J)}                                \tag{3}
\]
systems have both \(W_2\) and \(W_4\) in the Mordell–Weil representation of the **same** \(A_g^{\epsilon^j}\). They have two successive strict rank increases, over \(\mathbf Q\subset F_2\subset F_6\), and
\[
              \operatorname{ord}_{s=1} L(G/F_6,s)\ \ge 5.                      \tag{4}
\]
These simultaneous conclusions need no correlation estimate between the two additive frequencies at a pole. The fields, the original rational point and the two maps all remain fixed as \(g\) varies.

## The characteristic-zero row matrix

Twist by the primitive mod-\(p\) character \(\alpha\) with either consistently chosen labelling. Each \(g\) gives a normalized newform \(h_g\) of level \(p\), character \(\alpha^2\), with \(a_t(h_g)=\alpha(t)a_t(g)\) for \(p\nmid t\). The level follows from the local pair with exactly one ramified entry after twisting. This is a bijection onto the new systems of that nebentypus; the character \(\alpha^2\) has conductor \(p\) and there are no old systems from level one. The weight-two dimension formula consequently gives \(s_\alpha=p/12+O(1)\), uniformly for \(d>4\). The usual elliptic and cusp corrections at prime level are bounded independently of the character. Equal systems at all primes away from \(2p\) are identical by multiplicity one.

For each of the \(r\) torsion systems remove all even coefficients of \(h_g\) by
\[
 h_g^{[2]}(z)=h_g(z)-a_2(h_g)h_g(2z)+2\alpha^2(2)h_g(4z).
\]
These lie at level \(4p\) with the same character, are independent by their eigensystems away from \(2p\), and have Sturm bound \(\lfloor [\mathrm{SL}_2(\mathbf Z):\Gamma_0(4p)]/6\rfloor=p+1\). Among the odd indices through \(p+1\) the sole multiple of \(p\) is \(p\). Removing this one row costs at most one dimension. Thus if \(r\ge2\), the matrix of rows \(A_t=(a_t(g))_{g}\), over odd \(1\le t<p\), has rank \(k\ge r-1\), since \(\alpha(t)\) is a common nonzero scalar. For \(r=1\), \(A_1=(1)\), and put \(k=1\). The case \(r=0\) is immediate.

Choose \(n_1<\cdots<n_k\) by admitting an odd row exactly when the rank over characteristic zero increases. Set \(A=(A_{n_j})_{j=1}^k\) and
\[
                     D=\det(AA^{\mathsf t}).
\]
The rows of \(A\) have real algebraic integer entries; this uses the forms \(g\) with trivial nebentypus. The selector of torsion systems is stable under all coefficient automorphisms fixing the unordered type, since it tests the zero of the images over \(\mathbf Q\) on the whole rational Hecke factors, and the geometric neighbor sums and the orientation twist are rational. Automorphisms permute the columns. The same pivot indices work for every conjugate type, and \(D\) is a totally positive algebraic integer in \(F=\mathbf Q(\alpha+\alpha^{-1})\), meaning the maximal real subfield of \(\mathbf Q(\mu_d)\). Deligne bounds and Hadamard give
\[
                \log |N_{F/\mathbf Q}D|\ll [F:\mathbf Q]\, k\log(2p),          \tag{5}
\]
since \(r\le s_\alpha\ll p\) and all entries at \(n_j<p\) are \(p^{O(1)}\) in every conjugate. This matrix and its pivot indices were selected before any denominator prime or valuation.

## Saturation at one prime

Take any \(q\mid n\). The original Tate criterion gives \(p\mid v_q(n)\), \(q\equiv\pm1\bmod p\), \(q\ge2p-1\). For each type embedding fix an embedding of the coefficient fields and the full marking into a finite extension of \(\mathbf Q_q\); valuations below use \(v(q)=1\). Let \(\mathcal O\) be its DVR. Starting with \(V_1=\mathcal O^r\), put \(V_{j+1}=V_j\cap\ker A_{n_j}\). Each \(V_{j+1}\) is saturated in \(V_j\), with rank-one free quotient. Write \(I_j=A_{n_j}V_j\) and take \(w_j\in V_j\) giving a generator \(\lambda_j\) of that nonzero ideal. Set \(e_j=v(\lambda_j)\). The \(w_j\) together with a basis of \(V_{k+1}\) form an integral basis of \(\mathcal O^r\). In this basis the first \(k\) columns give a triangular matrix with diagonal \(\lambda_j\), and the remaining columns are zero. Hence the ideal generated by all \(k\)-row maximal minors is \(\prod_j I_j\). By Cauchy–Binet, \(D\) is the sum of the **squares** of the original maximal minors. In particular
\[
                     2\sum_{j=1}^k e_j\le v(D).                                \tag{6}
\]
This calculation permits a different saturated basis at every \(q\) and every coefficient embedding. Only the single nonzero integer (5), fixed over \(F\), will be normed. Every earlier odd row \(A_t,\ t<n_j\), lies in the characteristic-zero span of the earlier pivots, hence annihilates the same \(w_j\) exactly. Congruences between the forms at \(q\) are included in (6).

## The common coefficient for every frequency below \(p\)

At the chosen pole use the genuine transverse Tate branches of the indicated map, with \(t_b=\zeta_m^{b/p}Q^{1/(mp)}\), \(Q\) the actual original Tate parameter, \(1/p\) in the exponent of \(\zeta_m\) taken modulo \(m\). The branches use the common transported diagonal \(p\)-frame, since \(t_b^m=Q^{1/p}\). Their depth \(s_q=v_q(n)/(mp)\) is at least \(1/2\) for \(m=2\), \(1/4\) for \(m=4\), and \(1/2\) for \(m=8\): the actual normalizer mod four in the third case forces \(4\mid v_q(n)\). The signed sums specialize to zero at the marked cusp. At two, respectively four, the scalar in frequency \(l\) is zero for even \(l\) and is twice a root of unity for odd \(l\). At eight the two scalar possibilities for odd \(l\) are twice a root of unity times \(1\pm i^{cl}\) with \(c\) odd; both are \(q\)-units. These assertions hold for either \(p\)-orientation parity via the actual map of R2113. See [the four-line map](../results/R1932-original-four-isogeny-monomial-full-height.md) and [the eight-line signed sums, (4)](../results/R1936-original-eight-line-projectors-and-full-height.md).

For a fixed nonsquare \(d_0\bmod p\), use
\[
          S_\alpha(b)=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d_0)\zeta_p^{bx}.
\]
On a given cusp one rescales the nonsquare by a square, or translates \(x\); this replaces \(b\) with \(ab\), for some fixed \(a\in\mathbf F_p^\times\), and introduces a unit phase. In the finite induced representation take a split-Cartan-fixed reference vector \(v_s\). In the affine model it is supported on the open split-torus orbit \(\mathbf F_p^\times\) with entries a fixed multiplicative character \(\alpha(x)^{\pm1}\). Thus its projection on every nontrivial unipotent frequency \(l\) is a Gauss sum times a root of unity, divided by \(p\) if the projection is normalized, and is a unit at \(q\). The nonsplit-Cartan-fixed vector \(v_C\) has coefficient \(S_\alpha(al)\) at the same frequency up to units of the same kind. The nontrivial unipotent spaces have dimension one. Identify \(v_s\) with the split reference differential obtained from normalized \(g(z/p)\), whose frequency \(l\) coefficient is \(a_l(g)\) up to the common harmless differential scale. The ratio of the two vector entries in this space is independent of \(g\). Consequently the \(l\)-th coefficient of the actual signed differential, for odd \(l<p\), is
\[
                    u_l\,S_\alpha(al)\,a_l(g),\qquad v_q(u_l)=0,                \tag{7}
\]
with a common \(u_l\) at all the \(r\) systems. The higher coefficients are integral, including those at multiples of \(p\) where (7) was not used. Indeed one transports the integral split vector by the finite group and reconstructs \(v_C\) by matrix coefficients, with denominators supported on \(p|\mathrm{PGL}_2(\mathbf F_p)|\), prime to \(q\); full marked translates are integral there. This is the normalized \(a_1=1\) construction of [the original two-neighbor height proof](2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md) applied in each nontrivial additive frequency. The geometric retrieval of the signed sums precedes the choice of \(w_j\).

For every system in the \(r\) columns the associated integral across these branches is zero because the actual signed abelian point is torsion. Finite linear combinations with coefficients in \(\mathcal O\) still integrate to zero; they are used here only in the given completed field. The combination with coefficients \(w_j\) has all odd terms below \(n_j\) equal to zero by (7), all even terms zero by the signed branch calculation, and coefficient \(u_{n_j}S_\alpha(an_j)\lambda_j\) in degree \(n_j\). At degree \(l\ge n_j+2\) its primitive coefficient contributes valuation at least \(ls_q-v_q(l)\ge(n_j+2)s_q\). For \(q\mid l\) use \(l\ge q\ge2p-1,\ n_j<p,\ s_q\ge1/4\); for \(q\nmid l\) the claim is direct. Thus vanishing and \(q\nmid n_j\) give
\[
                2s_q\le e_j+v_q(S_\alpha(an_j)).                              \tag{8}
\]

## One physical norm for all \(j\) and all poles

The \(k\) residues \(n_j\in[1,p)\) are distinct even up to sign modulo \(p\): all are odd, while \(p-n_j\) is even. Also \(S_\alpha(b)=S_\alpha(-b)\). Put
\[
             B_\alpha=\prod_{b\in\mathbf F_p^\times/\{\pm1\}}S_\alpha(b)
                         \in\mathcal O_{\mathbf Q(\mu_d)}.
\]
Every factor is nonzero, since \(\Phi_p\) is irreducible over \(\mathbf Q(\mu_d)\) and the coefficients \(\alpha^{-1}(x^2-d_0)\) are not all equal. Their arguments have \((p+1)/2\) distinct values and cannot all belong to one coset of \(\ker\alpha\). Parseval and the nontrivial quadratic Jacobi sum at zero give \(|\sigma B_\alpha|\le p^{(p-1)/4}\) for every complex embedding, as in [the one-system calculation](2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md). At our single \(q\) and fixed type embedding, the product of the \(k\) factors in (8) divides \(B_\alpha\) in the ring of algebraic integers, even though the common \(a\) can change from pole to pole. With (6) this gives
\[
        2k\,s_q \le \tfrac12 v_q(D)+v_q(B_\alpha).                              \tag{9}
\]
Apply (9) to every embedding of \(\mathbf Q(\mu_d)\), extend it to the full coefficient fields keeping the same marking, and sum over \(q\mid n\) after multiplying by \(\log q\). The conjugates of \(D\) lie in the real type field and are counted with their correct multiplicity, while those of \(B_\alpha\) are taken in \(\mathbf Q(\mu_d)\). All are algebraic integers and all valuations summed are nonnegative. Divide by \(\varphi(d)\) to obtain
\[
    \frac{2k}{mp}\log n
         \le \frac{\log |N_{F/\mathbf Q}D|}{2[F:\mathbf Q]}
                          +\frac{p-1}{4}\log p
         \ll k\log(2p)+p\log p .                                                \tag{10}
\]
Since \(k\ge\max(1,r-1)\) and \(r\ll p\), this proves (1). Varying local kernels and varying cusp frames have supplied no extra denominators.

## The complex place and the two successive increases

For completeness, in a fixed type the torsion condition holds on a union of full rational packets (letting the type and row condition be conjugated together). The rational integral Hecke construction on the original marked \(p\)-curve of R1928 and R1947 isolates nonzero torsion packets with logarithmic operator norm \(O((p/r)\log(2p))\). Indeed their fraction in the orbit of this type is \(r/s_\alpha\); the integral spectral projector pigeonhole proof gives this ratio's reciprocal in its logarithm. At the oriented curve use the rational map through the split-\(p\) marked ordered pair, the normalizer involution and the Cartan average as in R2113. The finite sums defining the two-, four- and eight-line images have bounded total variation and definition-field degree bounded independently of \(p\), since the original orientation only adds its quadratic field. The product of the good 5 and 7 Eichler–Shimura torsion annihilators (take the common exponent to be the least common multiple of the positive integers up to the fixed field-degree bound) kills the full torsion by prime-to-residue-characteristic reduction injectivity. A complex Tate path for the signed difference has Hodge norm \(O(|Q|^{1/(mp)})\); the target period lattice of the full Jacobian has minimum \(\gg p^{-O(1)}\). These are the whole-Jacobian bounds of R1928, applied to the specified maps, as in [R1936 §§3–4](../results/R1936-original-eight-line-projectors-and-full-height.md).

At the actual archimedean frame the fixed-frequency second moment in [the two-neighbor proof, (4)](2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md) gives an embedding of each surviving rational packet with \(|S_{\alpha^u}(a)|\ge\sqrt{p/2}\) whenever \(d\ge8\sqrt p\,2^{\omega(d)}\). The extra signed factors in frequency one have fixed positive absolute size at \(m=2,4,8\). The polynomial Cauchy bound on the half-radius circle for the normalized transported differentials and the path comparison therefore give \(r\log^+|J|\ll p^2\log(2p)\). Adding (1) proves (2).

For \(J>1728\), apply (2) independently to the real two-line augmentation and the four-line difference. In each fixed type the two exceptional sets have total cardinality at most \(Cp^2\log(2p)/(1+h(J))\); the complement in the same set of \(s_\alpha\) systems gives (3). The maps are equivariant on the actual rational Hecke quotient over the common splitting field, with the same twist \(\epsilon^j\) on the \(p\)-orientation. The permutation-module identity
\[
       \operatorname{Ind}_{G_{F_6}}^{G_{\mathbf Q}}1
         ={\bf1}\oplus W_2\oplus W_4,\qquad
       \operatorname{Ind}_{G_{F_2}}^{G_{\mathbf Q}}1={\bf1}\oplus W_2
\]
shows both strict relative ranks, over the Hecke field in the corresponding fixed spaces, since \(W_4\) has no \(F_2\)-fixed vector. For every such system the real-quadratic toral selection and rank bridge of [R2113](../results/R2113-unconditional-real-toral-spanning-and-every-original-two-neighbor-central-zero.md) force \(L(GW_2,1)=0\). The monomial \(W_4=\operatorname{Ind}_{F_2}^{\mathbf Q}\psi\) and Zhang's theorem over that same totally real cubic, as in the [four-line paper](2026-12-07-the-second-octahedral-summand-and-the-fixed-even-scalar-at-four-and-eight.md), force \(L(GW_4,1)=0\). Both are holomorphic and of sign \(+\); for either parity \(G\) has sign \(-\). The degree-six permutation identity now proves (4) for the original \(F_6\). No independence of two unrelated residue-field supports is used.

Across all types the excluded small orders number at most \(p^{1/2+o(1)}\) and contribute \(p^{3/2+o(1)}\) forms. In particular, along families satisfying the stated real two-division hypotheses, if \(h(J)/(p\log p)\to\infty\) then all but \(o(p^2)\) systems have the two simultaneous rank increases and (4). This includes any family with \(\log n/(p\log p)\to\infty\), regardless of \(\log^+|J|\). In the \(K=\mathbf Q(\sqrt{-3})\) branch the three-dimensional lower bound of R2063 gives \(h(J)\gg p^{4/3}\) for all rational \(J\); hence this implication there needs no archimedean-size premise. More generally one may insert any proved whole-height lower bound in (3). The inequalities impose a restriction in the presence of torsion systems; the uniform exclusion of an isolated exceptional prime remains open.

## Every system at a second exceptional layer

There is also a one-system consequence with a numerical coefficient for all three maps. If any one actual neighbor map is torsion in one system, use just the first normalized row at each of its type conjugates. Its pivot entry is \(1\), so \(D=1\) in the single-row argument irrespective of the number of other systems. Equation (9) and the fixed Parseval product give the following necessary inequality:
\[
                  \log n\ \le\ \frac{mp(p-1)}{8}\log p .                        \tag{11}
\]
At \(m=2\) this is the earlier bound of the two-neighbor theorem. At \(m=4,8\) the same estimate uses the unit odd-frequency pair differences on the four or eight actual branches. In the eight-line case it holds separately for each of the two signed maps.

For an original nonintegral point whose genuine normalizer depth at \(p\) is at least two, the Tate condition gives \(p^2\mid v_q(n)\) at every pole. If instead the same original curve has a larger exceptional prime \(p'>p\), it gives \(pp'\mid v_q(n)\). In either case \(n\ge(2p-1)^{p^2}\), which exceeds the bound in (11) even for \(m=8\). Every system of every indicated type \(d>4\), in either parity, consequently detects every applicable map simultaneously. In the real \(S_3\) case of (3) this proves both successive strict rank increases and (4) for **every** such \(g\), including types below the order cutoff in (2). This deduction does not require a lower estimate for \(|J|\) at infinity.


The same denominator estimate also gives a fixed first-layer threshold. Uniformly in the pivot indices \(n_j<p\), Deligne gives \(|a_{n_j}(g)|\le\sqrt p\,p^{o(1)}\), since the divisor function through \(p\) is \(p^{o(1)}\). The Euclidean length of each row is at most \(\sqrt r\,p^{1/2+o(1)}\). Hadamard in (5) therefore gives
\[
          \frac{\log |N D|}{2[F:\mathbf Q]}
                 \le k\bigl(\tfrac12\log r+(\tfrac12+o(1))\log p\bigr)
                 \le (1+o(1))k\log p .
\]
For \(M=\log n/(p\log p)\), if \(M\ge M_0>m/2\), (10) yields
\[
                  \frac r{s_\alpha}\le \frac{3}{2M_0/m-1}+o(1).                \tag{12}
\]
The error is uniform for fixed \(M_0\), for all \(d>4\) and for every actual curve. At \(m=2,4\) the two upper bounds have sum \(3/(M_0-1)+6/(M_0-2)\), strictly below one as soon as \(M_0>6+\sqrt{22}\). Thus for the real \(S_3\) case, \(n^{1/p}\ge p^{11}\) gives both successive relative ranks and (4) for at least \((1/30-o(1))s_\alpha\) systems in **every** indicated unordered type, in both parities. This includes original first-layer denominators for which the integer \(n^{1/p}\) has at least eleven prime factors counted with multiplicity. Every such factor is at least \(2p-1\). Here the estimate uses the individual finite-place inequality (10) and does not require the high-order condition for the complex estimate.
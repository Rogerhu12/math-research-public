# A primitive quartic Fourier coefficient after changing the torus of the original inert shell

**已证明。** 在原完整惰性邻点壳换用第二个环面的真实两根后，其纯 \(p\) 幂角的全部和为零。固定一个四次角，则可在原许可的辅助素数射线上再加一个高斯射线条件，使其与每个本原 \(p\) 次角之积所读出的换基系数的 \(p\) 估值严格小于一。这个系数属于原有号权重函数。上层 Hilbert 自守形式在同一角的值及所有角的最终收缩仍待决定。

Use the [original twisted Hilbert model](R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md) and its [finite Fourier functional](R1082-a-fixed-finite-fourier-functional-on-the-inverse-reference-angular-shells.md). Work in the class-number-one \(-7\) experiment with its full 136 flags. Thus \(I=\mathbf Q(i), K=\mathbf Q(\sqrt{-7}), F=\mathbf Q(s), s^2=7\). Write \(D=(-1,-7)\), \(i^2=-1,\ j^2=-7,\ ji=-ij\). Take the large study primes \(p\equiv7\bmod 8\) split in \(K\), with \(\chi_{137}(p)=-1\); fix any \(m=p^M,\ M\ge1\). The allowed ring primes \(q\) are inert in \(K\), split in \(I\), with \(m\parallel(q+1)\); the original study-prime Artin coordinate at \(q\) is primitive, and one can retain the fixed dyadic zero displacement. Use the subray \(\chi_{137}(q)=+1\). Put \(k=\mathbf F_q,\ E=\mathbf F_{q^2}\). Write \(d:E^\times/k^\times\twoheadrightarrow\mathbf Z/m\) for the actual digit. Conjugating the oriented coordinates changes \(d\) by its corresponding unit and does not change the conclusions below.

### The two actual axes

In \(D\) take \(i'=5i+4j,\ j'=ij\). Their squares are \(-137,-7\) and they anticommute. Thus \(H'=F(i')=F(\sqrt{-959})\), with \(I'=\mathbf Q(i')\) and \(K'=\mathbf Q(si')\). In the same rational space the point \(v=(a+b'si')+(u+v'i')j'/s\) has old plane coordinates
\[
 X=28b'-5v'+iu,\qquad y=a+(5b'+4v')si .
\]
The determinant on the two mixed coordinates is \(137\) up to sign. In particular the old powers of \(X\), the original quartic mark in \(y\) at \(137\), and the lattice at \(2\) are to be transported by this actual isometry whenever the shell values are written in the new frame. The following computation uses precisely the same shell values and only changes their index.

At \(q\) use the first model's matrices \(i=\operatorname{diag}(\epsilon,-\epsilon), j=(\begin{smallmatrix}0&-7\\1&0\end{smallmatrix})\). Choose \(\delta^2=-137\) in \(k\). The two eigenlines of \(i'\) have column coordinate
\[
 A=(5\epsilon+\delta)/4,\qquad B=(5\epsilon-\delta)/4,\qquad AB=7.
\]
They belong to \(k^\times\) and are distinct. Choose the new projective coordinate \(w\) so that \(z=(Aw+B)/(w+1)\). On the full old shell \(\mathbf P^1(E)\) the original weight extends to \(d(0)=d(\infty)=0\); the old torus parameter \(t\) gave \(z=-s/\bar t\), hence exactly \(d(z)=d(t)\). The reindexed weight is
\[
 K(w)=d(w-a)-d(w-b),\qquad a=-B/A,\quad b=-1.
 \tag{1}
\]
Use zero for either occurrence of \(d(0)\) and set \(K(\infty)=0\). Formula (1) also holds at \(0,a,b\) since \(a,b,a-b\in k^\times\). In particular the two new fixed axes \(0,\infty\) have zero weight. The transformation reindexes each and every marked neighbor. No averaging of the automorphic function or of the 137 flags is involved.

### The Hall average and one fixed nontrivial Hall character

Put \(U=\ker d\subset E^\times,\ h=|U|\); it contains \(k^\times\), and \(p\nmid h\). On a coset \(w_0U\ne U\), the product of \((w-a)/(w-b)\) is 1 since \(a^h=b^h=1\). On \(U\), after omitting \(a,b\), its product is \(-(a/b)^{h-1}\in k^\times\), by differentiating \(X^h-1\) at the two roots. The two omitted terms in (1) have zero weight. Thus the unnormalized sum of \(K(w)\) over *each* coset of \(U\) is zero in \(\mathbf Z/m\). This proves the assertion for all \(p\)-primary angular Fourier components simultaneously.

Choose a quartic character \(\omega\) of \(k^\times\), and put \(\chi=\omega\circ N_{E/k}\). Its restriction to \(k^\times\) is the quadratic character. As \(q\equiv1\bmod4\) and \(q\) is inert in \(K\), the Legendre symbol of \(7\) is \(-1\). Consequently \(\chi(a/b)=(AB\mid q)=-1\), so \(\chi(a)-\chi(b)\) is a \(p\)-unit. Write \(O\) for a finite unramified extension of \(\mathbf Z_p\) containing the fourth and \(q\)-th roots of unity, and write \(R=O[C_m]\) with generator \(Z\). Choose any nontrivial additive character \(\psi\) of \(k\) and put
\[
 T_\chi(Z)=\sum_{w\in E^\times}\chi(w) Z^{d(w)}\psi(\operatorname{Tr}_{E/k} w).
\]
The augmentation is a Gauss sum of complex absolute value \(q\) whose product with its inverse-character Gauss sum is \(q^2\); it is a \(p\)-unit. Hence \(T_\chi\) is a unit of \(R\) by reduction to the local algebra of the cyclic \(p\)-group. In \(R/mR\) the derivation \(\mathscr D=Z\,d/dZ\) is well defined. The complete signed Fourier element in this Hall character is
\[
 \mathcal A_\chi(Z):=\sum_{w\in E^\times}\chi(w)Z^{d(w)}K(w)
   =(\chi(a)-\chi(b))\,\frac{\mathscr D T_\chi(Z)}{T_\chi(Z)}
       \quad\bmod m.                                           \tag{2}
\]
Indeed scaling by \(a,b\) in (1) reduces its left side to \((\chi(a)-\chi(b))\sum\chi(w)Z^{d(w)}d(1-w)\). In the two-variable integral group algebra take
\[
 J(Z,Y)=\sum_{w\ne0,1}\chi(w)Z^{d(w)}Y^{d(1-w)}.
\]
Grouping the two-variable product of Gauss sums by the sum of the two arguments gives
\[
 J(Z,Y)T_\chi(ZY)=T_\chi(Z)\left(q-\frac{q+1}{m}\sum_{i=0}^{m-1}Y^i\right).
\]
The zero-sum orbit in the product vanishes by the nontrivial restriction of \(\chi\) to \(k^\times\). For the second Gauss sum, each nonzero trace-zero element lies on one \(k^\times\)-line of order at most two in \(E^\times/k^\times\), with digit zero. Every other line has additive sum \(-1\); this proves the full expression including the trivial character. At \(Y=1\) it equals \(-1\), and \(J(Z,1)=-1\) as well. Its logarithmic derivative at \(Y=1\) vanishes modulo \(m\) since \(m\) is odd. This gives (2) with its positive sign.

### The determinant at the first \(p\)-quotient

Push to \(O[C_p]\) by the canonical quotient. The determinant of multiplication by \(T_\chi\), in the regular integral lattice, is the product of its \(p\) true Fourier specializations. Write \(t=T_\chi(1)\) and \(R_q=\det(T_\chi)/t^p\). If the image of (2) is zero modulo \(p\), then in the basis \(1,Z,\ldots,Z^{p-1}\) the derivative shows that every coefficient of \(T_\chi\) away from 1 is zero modulo \(p\). Hence \(t^{-1}T_\chi=1+pB\) over \(O[C_p]\). The regular trace of \(B\) is \(p\) times its coefficient of 1. Expanding the determinant gives \(R_q\equiv1\bmod p^2O\).

With \(\tau\) denoting Gauss sums on \(E\), the Davenport–Hasse product formula gives
\[
 \det(T_\chi)=\chi(p)^{-p}\tau(\chi^p)
             \prod_{1\ne\eta\in\widehat{C_p}}\tau(\eta)
 =\chi(p)^{-p}\tau(\bar\chi)\,q^{p-1}.
\]
All \(\tau(\eta)=q\) for \(1\ne\eta\) by the trace-line calculation above. Here \(\chi^p=\bar\chi,\ \chi(-1)=1,\ \chi(p)\in\{\pm1\}\). The product formula uses the additive character through the trace and the same additive character in every factor. See Davenport and Hasse, [Die Nullstellen der Kongruenzzetafunktionen in gewissen zyklischen Fällen](https://resolver.sub.uni-goettingen.de/purl?GDZPPN002173123), and the identical product normalization in [McCarthy–Tripathi, Theorem 3.1, p. 6](https://arxiv.org/pdf/2404.17678).

Take the standard additive character if desired; replacing it by another simply scales the quartic Gauss sum by a real sign in this degree-two lift. Write \(J_k=J_k(\omega,\omega)\). The lifted sum is \(t=-\tau_k(\omega)^2=-J_k\tau_k(\omega^2)\). The first equality follows by comparing the two counts of arguments of trace \(u\) and norm \(v\) with the count of ordered pairs of sum \(u\) and product \(v\) in \(k\); their sum is two, including discriminant zero. The second equality is the usual sum by the sum of the two arguments. Orthogonality gives \(J_k\bar J_k=q,\ \tau_k(\omega^2)^2=q\). It follows that
\[
 R_q^2=\left(\frac{\bar J_k}{J_k}\right)^{p+1}
       =\left(\frac{\bar\pi_q}{\pi_q}\right)^{\pm(p+1)},       \tag{3}
\]
where \(\pi_q\) is either primary Gaussian prime over \(q\). Indeed \(J_k\in\mathbf Z[i]\) has norm \(q\), and all possible Gaussian-unit corrections disappear since \(4\mid p+1\).

In particular whenever the right side of (3) differs from 1 to *exactly* first \(p\)-adic order, \(\mathcal A_\chi\ne0\bmod p\) in \(O[C_p]\). More precisely its value at **each** primitive \(p\)-th root of unity is nonzero modulo \(p\) in \(O[\zeta_p]\). The kernel of \( (O/p)[C_p]\longrightarrow O[\zeta_p]/p\) consists of the norm line spanned by \(1+\cdots+Z^{p-1}\), as \(O/\mathbf Z_p\) is unramified. If \(\mathscr D T_\chi/T_\chi\) belonged to this line, \(\mathscr D T_\chi\) would belong as well. Its coefficient of 1 is zero, forcing it to vanish, contrary to (3). All the primitive evaluations have the same valuation. The conclusion \(v_p<1\) is unambiguous for any integral lift of (1); changing a digit representative adds a multiple of \(p^M\).

The same argument controls the entire given tower. In \((O/p)[C_m]\) write \(U_0=Z-1\), and let \(e\) be the first nonzero \(U_0\)-degree of \(\mathcal A_\chi\). The primitive order-\(p\) evaluation proves \(e\le p-2\). Frobenius \(w\mapsto w^q\) fixes both \(\chi(w)\) and its additive trace and reverses \(d(w)\). Thus \(T_\chi(Z)=T_\chi(Z^{-1})\), and (2) changes sign under inversion. As \(U_0\mapsto-U_0/(1+U_0)\), its first nonzero degree \(e\) is odd, in particular positive. For every \(1\le j\le M\) the map to \(O[\zeta_{p^j}]/p\) is the quotient by \(U_0^{\varphi(p^j)}\). All coefficients of lower degree than \(e\) in an integral lift are divisible by \(p\); its degree-\(e\) term is a unit times \((\zeta_{p^j}-1)^e\) and every higher term has strictly greater valuation. In the normalization \(v_p(p)=1\) this gives
\[
       v_p\bigl(\mathcal A_\chi(\zeta_{p^j})\bigr)
                    =\frac{e}{\varphi(p^j)}
       \qquad(1\le j\le M,\quad 1\le e\le p-2,\ e\ \mathrm{odd}).
\]
The integer \(e\) may depend on the original prime \(q\) and on \(p\). All branches above this same \(q\) share it.

### Imposing the first Gaussian digit on the original ray

For each fixed \(p,M\) this subray has positive Chebotarev density. Here are the compatibility details. In \(\mathcal O_{I,p}\), prescribe a Teichmüller unit of norm \(-1\) with nonzero residual trace. There are \(p+1\) candidates and at most two have trace zero. With norm \(-1\), this also excludes residual eigenvalue \(+1\) or \(-1\) for the degree-two Frobenius square. Multiply by \((1+pi)/(1-pi)\), a norm-one unit. The norm-one Fermat slope in (3) now has valuation one, since its residual Teichmüller part has order dividing \(p+1\), and the first digit of the multiplier is \(2i\). A further rational principal unit changes the norm to \(-1+p^M\pmod {p^{M+1}}\) without altering the ratio to its conjugate, by invertibility of 2. These are genuine residues of primary Gaussian generators modulo \((2+2i)p^{M+1}\); the Gaussian field has class number one. Impose split at \(\chi_{137}\) and inert at \(K\) using the tame residues at \(137,7\). The factor at 2 may fix the desired primary convention. The resulting rational norm is \(q\equiv1\bmod4\) for a prime split in \(I\). If needed, one may prescribe \(q\equiv1\bmod8\) by strengthening the Gaussian dyadic ray independently.

For detail on the root conditions, let \(L_0\) be the compositum of \(I,K,\mathbf Q(\sqrt{137}),\mu_{p^{M+1}}\) and any rational cyclotomic tame factors used for the residue prescriptions at 2, 7 and 137. In particular the whole of this base is abelian over both \(I\) and \(K\). The dihedral field of the fixed quartic character \(\nu\) is not included: \(q\) is inert in \(K\), and its degree-two ideal is the principal ideal \((q)\), where every anticyclotomic character trivial on rational ideles takes value one. No choice of Frobenius in that dihedral field is required by the ring-prime prescription. Over \(L_0\) adjoin the \(p^M\)-th roots of the original ratios of the generators of the study-prime and dyadic ideals in \(K\). Their respective disjoint valuations at the split prime pairs above \(p,2\) give the original Kummer coordinates; the usual cyclotomic extension does not make either ratio a \(p\)-th power (a nontrivial pure \(p\)-root of a \(K\)-element cannot lie in an abelian extension of \(K\) when \(\mu_p\not\subset K\), as seen after adjoining \(\mu_p\)). This argument applies also to every nontrivial residual linear combination by the split valuations in \(K\), giving the full coordinates over \(L_0\). These extensions and the Gaussian ray extension can be imposed jointly. Over \(I\) choose an element of \(\operatorname{Gal}(L_0/I)\) fixing \(K\) and acting by a scalar \(c\ne1\bmod p\) on \(\mu_p\). Its commutators with the Kummer translations fill their entire \(p\)-group, since \(c-1\) is a unit. The compositum of \(L_0\) and the Gaussian ray field is abelian over \(I\); its intersection with the Kummer extension over \(L_0\) is therefore exactly \(L_0\). Thus the original prescription of the primitive study-ideal and fixed dyadic displacement survives. For a prime inert in \(K\) with \(q=-1\bmod m\), Frobenius inverts both each norm-one ideal ratio and \(\mu_m\); its square varies by twice a Kummer translation. This gives the requested oriented residue digit after normalization, independently of the Gaussian ray digit. Use Chebotarev over \(I\); degree-two primes over \(\mathbf Q\) have density zero there. Conjugating a chosen degree-one prime in \(I\) merely conjugates the two Gaussian coordinates as in (3).

The estimate concerns the coefficient of the true change of toric coordinates, including the Hall factor. The original signed moment pairs that function with all actual Hilbert-neighbor values. It still requires their global projection. Replacing that pairing by a single local coefficient, or treating the old 137 mark as a function of the new \(K'\)-coordinate alone, would lose data from the original problem.

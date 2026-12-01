# A single positive surviving transverse line reaches the full permutation norm on the pure field of the small pencil

Use [the one-parameter full-socle pencil](R1082-every-maximal-block-socle-capitulates-and-is-spanned-by-genuine-mixed-usual-norms-on-one-small-pencil.md) of the original \(A_C\), with \(b\) the largest paired length, old \(b\)-slot bottom \(R\), and pure degree-\(p\) parameter field \(L=K_\chi\). In the mixed fields the old construction gives the finite norm lines
\[
 W(a)=\sum_{k=0}^r a^{bk} e_{2k}
                   +\sum_{k=0}^{r-1}a^{bk+1}e_{2k+1}.
\]
The remaining pure complement \(L\) also supplies an actual nonzero usual norm on the same original variety. It is the point at infinity of this polynomial line:
\[
 \operatorname{cor}_{L/K}\operatorname{Sel}_{z_C}(A_C/L)=k e_{2r}
          \quad\text{in }H^1(K,E[p]),\qquad
 D_C(e_{2r})\in
 \operatorname{cor}_{L/K}\Sha(A_C/L)[z_C].
 \tag{1}
\]
The class \(D_C(e_{2r})\ne0\) also capitulates on \(L\), by the already proved all-complements socle statement in the same small plane. This is a genuine source at the pure complement; its elliptic conditions over \(L\) are transverse at the old inert branches.

## The split regular edge and all its later finite lifting tests

Let \(V=E[p]\), \(H\) the all-positive residual Selmer space with old transverse condition at \(t_0\), and \(s\) the truncated logarithmic parameter for the regular label. In [the marked order-\(b\) construction](R1082-the-whole-usual-group-of-the-original-fixed-short-inert-norm-kernel-capitulates-over-a-finite-purely-regular-compositum.md), the pure regular transverse edge is carried on all \(H\). Its defects at orders below \(b\) are zero; the order-\(b\) defect is the prescribed alternating form \(V_1\), read on the \(\mu^{b-1}\nu\) edge of \(\chi=\mu+\nu\). In the full-socle pencil its restriction to \(R\) is \(\sum e_{2k}^*\wedge e_{2k+1}^*\), with radical \(k e_{2r}\). Extend it to \(H\) by a nondegenerate alternating summand on a complement of \(R\), of even dimension by the original paired lengths. This extension was free in the marked construction and does not change the mixed pencil. For the pure transverse regular label the genuine \((b+1)\)-slot bottom is thus exactly \(k e_{2r}\). We prove that this line survives through length \(p\).

Here is a finite-coefficient proof, also covering the transition from \(p-1\) to \(p\). Write \(M_j=V\otimes k[s]/s^j\), \(1\le j\le p\), with action \(\exp(s\chi)\) times the elliptic action. All exponential terms used have denominator dividing \((p-1)!\), and \(M_p\) is the genuine regular permutation coefficient. At \(t_0\) the character splits and the local condition is the given transverse self-orthogonal plane tensored by the coefficient. At split study or old exceptional places use the usual finite subspace tensored by the coefficient, and at each ramified regular prime all local cohomology vanishes. Elsewhere use good unramified conditions. The labels may, as in the marked construction, be chosen split at the fixed study and exceptional support. These local conditions are their exact annihilators under the reciprocal Weil pairings. For each of the consecutive coefficient sequences, the quotient condition is the image of the middle local condition and the submodule condition is the preimage. This is direct on split coefficient places. At unramified good places the quotient is surjective on unramified \(H^1=M/(\mathrm{Fr}-1)M\); the inclusion reflects unramified classes since inertia acts trivially on the labels and the inclusion is injective on homomorphisms from inertia. At residual-zero regular places the assertion is automatic. The corresponding comparison of global \(H^1\) with submodule coefficients is injective because every quotient has a filtration by \(V\) with no global invariants.

Let \(\mathcal T_j=\operatorname{Sel}(M_j)\) with these conditions and \(K_j^t=\operatorname{im}(\mathcal T_j\to\mathcal T_1)\). Define
\[
 F_j(X)(Y)=[s^{j-1}]\langle X(s),Y(-s)\rangle_{\rm Weil}.
\]
This identifies \(M_j\) with its Cartier dual and \(F_j^t=(-1)^jF_j\). For \(1\le j<p\) consider the exact finite Selmer sequences
\[
 E_j:\quad 0\to M_1\xrightarrow{s^j}M_{j+1}\to M_j\to0,\qquad
 E'_j:\quad 0\to M_j\xrightarrow{s}M_{j+1}\to M_1\to0 .
\]
Use the finite Cassels–Tate pairing, kernel, duality and functoriality of Morgan–Smith, Theorem 1.3 and the duality identity ([primary paper](https://arxiv.org/abs/2103.08530)). For \(v,w\in K_j^t\), lift \(v\) to \(X\in\mathcal T_j\) and put
\[
                   h_j(v,w)=\mathrm{CTP}_{E_j}(X,F_1w).
\]
The exact right kernel of \(\mathrm{CTP}_{E_j}\), under \(F_1\), is \(K_{j+1}^t\), since \(E'_j\) identifies with its dual sequence as below. The definition is independent of the lift \(X\): any difference is \(sX'\) with \(X'\in\mathcal T_{j-1}\), by the reflected local conditions and zero global invariants. The morphism \(E_{j-1}\to E_j\) with identity on the left and multiplication by \(s\) on the middle and right gives \(\mathrm{CTP}_{E_j}(sX',F_1w)=\mathrm{CTP}_{E_{j-1}}(X',F_1w)=0\) since \(w\in K_j^t\). The case \(j=1\) needs no lift choice. As \(X\) ranges over \(\mathcal T_j\), its reduction ranges over \(K_j^t\); hence the right radical of \(h_j\) is exactly \(K_{j+1}^t\).

For the symmetry signs, \(E'_j\to E_j^\vee\) is the triple of isomorphisms \(F_j,F_{j+1},(-1)^jF_1\). Indeed moving \(s^j\) into the second Weil argument inserts \((-1)^j\), and the dual of projection corresponds to multiplication by \(s\) on the first argument. The duality identity and \(F_j^t=(-1)^jF_j\) therefore give
\[
 \mathrm{CTP}_{E_j}(X,F_1w)=\mathrm{CTP}_{E'_j}(w,F_jX).
\]
Now use the morphism \(E_j\to E'_j\) given by \(s^{j-1}\) on the left, identity on the middle and projection to \(M_1\) on the right. For \(Y\) lifting \(w\), \((s^{j-1})^\vee F_jX=(-1)^{j-1}F_1v\); functoriality yields \(h_j(v,w)=(-1)^{j-1}h_j(w,v)\). Under complex conjugation the parameter changes sign. It acts on the leftmost residual copy in \(E_j\) by \((-1)^jc_V\) and on reductions in the right module by \(c_V\). The Weil dual identification and the sum of local invariants are equivariant. Consequently \(h_j(cv,cw)=(-1)^j h_j(v,w)\).

Starting at \(K_{b+1}^t=k e_{2r}\), every remaining \(h_j\) on this positive line is zero: for even \(j\) it is skew-symmetric in odd characteristic, and for odd \(j\) it changes sign under conjugation. Its exact radical then gives \(K_{j+1}^t=K_j^t\) for every \(b+1\le j<p\), including \(j=p-1\). Thus \(K_p^t=k e_{2r}\).

At permutation length \(p\), Shapiro identifies \(\mathcal T_p\) with the true transverse elliptic Selmer over \(L\), that is \(\operatorname{Sel}_{z_C}(A_C/L)\): the old \(t_0\)-branches are all split in \(L/K\) and use the original faithful transverse plane, and all the other ramified regular, split and good unramified conditions are as above. Projection to the residual coefficient of the regular module is genuine elliptic cohomological corestriction. This proves (1); the physical diagonal commutes with transfer. In fact the transverse group over \(L\) is \(k[\operatorname{Gal}(L/K)]\oplus(k[s]/s^b)^{\dim H-1}\): the first \(b\) bottom spaces are \(H\), and every later one through \(p\) is the single surviving line. The inclusions of truncated labels identify their Selmers with the corresponding \(s^j\)-kernels by the global injection and the same local comparison. The regular parameter in this assertion is distinct from the original inert faithful \(z_C\).
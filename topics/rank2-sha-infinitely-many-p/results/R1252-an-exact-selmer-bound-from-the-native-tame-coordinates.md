# R1252 — An exact ordinary Selmer bound from the two native tame coordinates

Let \(E_j:y^2=x^3+37^j\), \(j=1,3,5\), and let \(p\) be a sufficiently large good inert prime of \(K=\mathbf Q(\sqrt{-3})\). Use the **original** \(5\)-smoothed Kato–Robert unit and the normalized prime-to-\(p\) norm to
\[
 F'=K(E_j[p]),\qquad L=F'_p=\Phi(\pi),\quad
 \Phi=K_p,\quad q=p^2,\quad M=q-1,\quad \pi^M=p.
\]
The same normalization works on every good inert ray, by the full character descent in [R1250](R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md). Write \(\mathcal O=\mathcal O_\Phi\), \(k=\mathbf F_q\), and \(\chi=\operatorname{Teich}(\psi_j\bmod p)\). Let \(u\) be the original unit's \(\chi\)-component in the completed full global unit lattice.

For the exact logarithm coordinates
\[
 x(u)={p\over\pi}P_1\log u,\qquad
 y(u)=\phi\!\left({p\over\pi^p}P_p\log u\right),
 \qquad
 \beta(u)={x(u)-(1+p)y(u)\over p^2},
 \tag{1}
\]
the local field involution \(\phi\) acts **before** the external coefficients. Both \(y\) and \(\beta\) are integral linear functionals on the local unit lattice. Define \(v_p(0)=+\infty\).

**Theorem.** If
\[
 s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_j/\mathbf Q),
\]
then
\[
 \boxed{\quad
 s\le
 \min\{v_p(y(u)),\,v_p(\beta(u))+1\}.
 \quad}
 \tag{2}
\]
There is no upper restriction on \(s\) or on the precision of this inequality.

For the fixed rank-at-least-two pair \(j=1,3\), an infinite **whole usual** primary Tate–Shafarevich group therefore forces
\[
 \boxed{\quad
 x(u),y(u)\in p^4\mathcal O,\qquad
 x(u)-(1+p)y(u)\in p^5\mathcal O.
 \quad}
 \tag{3}
\]
Failure of any of these congruences implies rank exactly two and \(\Sha[p^\infty]=0\) for the corresponding curve, as shown below. The coupled fifth-digit test is retained; the low coordinate now requires the fourth digit.

For the auxiliary curve \(j=5\), both \(x(u)\) and \(y(u)\) are units for every sufficiently large good inert \(p\). Its finite character at \(37\) differs from those of both targets, so this last assertion does not transfer its nonzero value to them.

## 1. The exact local lattice and an adapted residual basis

By R1250, the logarithm is injective on the completed \(\chi\)-unit component and has image
\[
 \mathcal I=\{(x,y)\in\mathcal O^2:x-(1+p)y\in p^2\mathcal O\}.
 \tag{4}
\]
Its possible kernel consists of roots of unity; the only \(p\)-power roots in the tame field \(L\) are \(\mu_p\), whose character is \(\chi^{p+1}\ne\chi,\chi^p\). Prime-to-\(p\) roots vanish on completion. The map
\[
 (x,y)\longmapsto (y,\beta)
\]
is an **exact** isomorphism \(\mathcal I\simeq\mathcal O^2\), with inverse
\((y,\beta)\mapsto((1+p)y+p^2\beta,y)\).

Put \(c=p(p+1)=q+p\), and use the Artin–Hasse exponential
\[
 E_{\rm AH}(X)=\exp\!\left(\sum_{r\ge0}{X^{p^r}\over p^r}\right).
\]
Let
\[
 A=e_\chi E_{\rm AH}(\pi),\qquad
 B=e_\chi E_{\rm AH}(\pi^{c-1})
\]
in additive tensor notation. Their actual logarithm columns satisfy
\[
 (x(A),y(A))=(1+p,1)+O(p^{p-2}),\qquad
 (x(B),y(B))=(0,p^2)+O(p^{p-2}).
 \tag{5}
\]
Indeed \(p^r\bmod M\) alternates between \(1,p\), while \(c-1\equiv p\pmod M\). In the first column the contributing leading powers are \(r=0,2\) for \(x\) and \(r=1\) for \(y\). In the second, the first contribution to \(y\) is \(p^2\), and the first to \(x\) has valuation \(p+1\). The subsequent geometric exponents give the displayed bounds. The determinant has valuation exactly two, so (4) proves that \(A,B\) are an integral basis.

We use (5) only **modulo \(p\) in the integral \((y,\beta)\)-coordinates**. There \(A\) has \(y=1,\beta=0\), and \(B\) has \(y=0,\beta=-1\). In particular
\[
 kB=\ker(y:\mathcal I/p\mathcal I\longrightarrow k).
 \tag{6}
\]
No truncation in (5) will be used at the possibly much larger precision \(p^s\).

## 2. The actual finite Kummer line is \(kB\)

The local finite Kummer image for the good CM curve is one-dimensional over \(k\). We identify it by its ramification.

Choose a point \(P\) in the formal group over \(\Phi\) whose parameter has valuation one, and choose \(V\) with \([p]V=P\). Newton polygons for the height-two multiplication series give \(v_\Phi(t(V))=1/q\). The class of \(P\) is nonzero in \(E(\Phi)/p\): the formal logarithm on the base unramified field identifies its first maximal-ideal layer with \(p\mathcal O\), and multiplication by \(p\) carries this into \(p^2\mathcal O\). All of \(E[p]\) lies in the formal group, and restriction to \(L\) is injective on this Kummer class because \([L:\Phi]=M\) is prime to \(p\).

The nonzero subgroup \(\operatorname{Gal}(L(V)/L)\subseteq E[p]\) is stable under the full tame scalar group \(k^\times\). Since its additive action on \(k\) is irreducible over \(\mathbf F_p\), this subgroup is all of \(E[p]\), of order \(q\). The valuations of \(t(V)\) and \(\pi\) already force total ramification of this degree. In normalized valuation on \(L(V)\),
\[
 v(t(V))=M,\qquad v(\pi)=q.
\]
Thus \(z=\pi/t(V)\) is a uniformizer. For a nonidentity translation \(\sigma\) by a \(p\)-division point, formal addition gives
\[
 v(t(\sigma V)-t(V))=q,\qquad
 v(\sigma z-z)=q+q-2M=2.
\]
Every nontrivial cyclic quotient consequently has the single upper ramification break one.

For a local field containing \(\mu_p\), a nontrivial unit Kummer class at its last nonzero filtration level \(i\), with \(0<i<pe/(p-1)\) and \(p\nmid i\), gives a cyclic extension with break \(pe/(p-1)-i\). Here \(e=M\), so this is \(c-i\). This can also be checked directly: if \(\alpha^p=1+a\pi^i+\cdots\), then \(v_L(\alpha-1)=i/p\); choose integers \(a_0,d_0\) with \(a_0i+d_0p=1\), and use \((\alpha-1)^{a_0}\pi^{d_0}\) as uniformizer in the degree-\(p\) extension. Its quotient under \(\alpha\mapsto\zeta_p\alpha\) has difference from one of valuation \(c-i\), giving the asserted break.

In the two coefficient-extended \(\chi\)-unit directions, the low Artin–Hasse vector has nonzero level \(1\); the other has nonzero level \(c-1\). These are both prime to \(p\). Tame projection preserves their nonzero leading graded components; the second coefficient embedding gives the conjugate residual character. Their breaks are therefore \(c-1\) and \(1\), respectively. The finite Kummer classes of \(P\), after pairing with the \(p\)-torsion and applying the Weil twist, lie exactly in \(kB\).

This argument covers the whole finite local image. The reduction of the curve over \(\mathbf F_q\) has \((p+1)^2\) points, prime to \(p\), so \(E(\Phi)/p\) is supplied entirely by the formal group used above. For the general filtration statement see [Dalawat, *Further remarks on local discriminants*, §1](https://arxiv.org/pdf/0909.2541); its notation \(pe_1\) equals \(c\) here.

## 3. Global virtual units and their unique local line

The full image of \(\psi_j\bmod p\) is \(k^\times\), already attained by inertia at \(p\). Thus \([F':K]=M\), there is a unique prime of \(F'\) above \(p\), and the extension is totally ramified there. The Weil pairing puts \(\mu_p\) in \(F'\).

Let \(\mathcal V\) be the virtual units
\[
 \mathcal V=\{a\in F'^\times/F'^{\times p}:
                      \operatorname{div}(a)\in p\operatorname{Div}(F')\}.
\]
Components in this paragraph mean extension of scalars from \(\mathbf F_p\) to \(k\), followed by the indicated idempotent; all dimensions are over \(k\). Write \(\psi=\psi_j\bmod p\) and \(\xi=\psi^p\). If \(r\) is the dimension of \(\operatorname{Cl}(F')[p]^\xi\), then the global unit and ideal-class exact sequence gives
\[
 \dim_k\mathcal V^\xi=1+r.
 \tag{7}
\]
The unit component has dimension one, and roots of unity have no such character.

The kernel of localization at the unique \(p\)-place consists exactly of everywhere unramified Kummer classes. Away from \(p\), valuations divisible by \(p\) give the unramified condition. Conversely an unramified abelian \(p\)-extension splits at that prime: its ideal class is killed by \(M\), since its \(M\)-th power is \((p)\). Class field theory identifies the kernel with the reflected ideal-class character
\[
 \chi_{\rm cyc}\xi^{-1}=\psi.
\]
Its dimension equals \(r\), because coefficient Frobenius interchanges \(\psi\) and \(\psi^p\) in the original \(\mathbf Z_p\)-class group. Hence
\[
 \dim_k\operatorname{loc}_p\mathcal V^\xi=1.
 \tag{8}
\]
The conjugate component used in (1) has the same statement.

The precise Weil twist is
\[
 E[p]=k(\psi)
 \simeq(\mu_p\otimes_{\mathbf F_p}k)\otimes_k k(\psi^{-p}).
 \tag{9}
\]
Since the order of \(\Delta=\operatorname{Gal}(F'/K)\) is prime to \(p\), restriction and Kummer theory identify \(H^1(K,E[p])\) with the \(\xi\)-component of the scalar Kummer classes over \(F'\). This explains why the class in the Selmer comparison first has character \(\xi\), whereas the logarithm coordinates use \(\chi=\operatorname{Teich}\psi\). External coefficient conjugation interchanges them and preserves the filtration lines.

At good places away from \(p\), the local finite condition is the unramified condition, and the division field is unramified there. At the fixed bad places \(2,3,37\), the groups \(E(K_v)[p]\) vanish for all sufficiently large \(p\). Local duality and the local Euler characteristic away from \(p\) then give \(H^1(K_v,E[p])=0\). At \(p\) the valuation direction has trivial character and does not occur in \(\xi\). Thus the Selmer group restricts into \(\mathcal V^\xi\). Its subgroup with zero localization at \(p\) injects into
\[
 \operatorname{Hom}_{\Delta}(\operatorname{Cl}(F')/p,E[p]),
\]
whose dimension is \(r\) by the same coefficient conjugation.

Complex conjugation is \(k/\mathbf F_p\)-semilinear on \(\operatorname{Sel}_p(E/K)\). Restriction across \(K/\mathbf Q\), of degree prime to \(p\), identifies its invariant subspace with the usual Selmer group over \(\mathbf Q\). Semilinear descent therefore gives
\[
 \dim_k\operatorname{Sel}_p(E/K)=s.
 \tag{10}
\]
In particular, if \(r=s-1\), localization of this Selmer group is nonzero. It then equals both the finite local line \(kB\) and the entire line in (8).

## 4. From the exact elliptic-unit index to (2)

The finite Gras theorem, with the integral comparison for this specific smoothing already proved in R1250, writes
\[
 u=p^\ell v,\qquad
 \ell=\operatorname{length}_{\mathcal O}\operatorname{Cl}(F')^\chi,
 \tag{11}
\]
where \(v\) is a generator of the full global unit line, after absorbing an \(\mathcal O\)-unit. The norm from \(K(\mathfrak f p)\) preserves this constituent and its index: its degree is prime to \(p\), and norm followed by extension is the group average on invariants. No elliptic-unit representative is substituted for a root in the full global lattice.

The character is nontrivial on \(\mu_6\), so its relative and ordinary ideal-class components agree. [De–Majumdar–Mondal, Theorem 3.2](https://arxiv.org/pdf/2412.13022#page=9) gives
\[
 r\le s\le r+1,\qquad \ell\ge r\ge s-1.
 \tag{12}
\]
If \(\ell\ge s\), the integrality of both \(y\) and \(\beta\) proves
\(v_p(y(u))\ge s\) and \(v_p(\beta(u))\ge s\).

If \(\ell=s-1\), then \(r=s-1\). By §3 the reduction of the global generator \(v\), including a possible zero localization, lies in the finite line \(kB\). By (6), \(y(v)\in p\mathcal O\). Thus
\[
 y(u)\in p^s\mathcal O,\qquad
 \beta(u)\in p^{s-1}\mathcal O.
\]
This proves (2). Notice that it only uses the reduction of an exact integral functional to identify its kernel. It does not extend the approximation (5) to depth \(s\).

For \(j=1,3\), an infinite whole usual primary group implies \(s\ge4\), by the Kummer sequence and the already established \(p^\infty\)-parity with root number \(+1\). Equation (2) gives \(y(u)\in p^4\) and \(\beta(u)\in p^3\). Then \(x(u)=(1+p)y(u)+p^2\beta(u)\in p^4\), proving (3). Rank at least two alone gives the useful unconditional calibration
\[
 x(u),y(u)\in p^2\mathcal O,\qquad
 x(u)-(1+p)y(u)\in p^3\mathcal O.
 \tag{13}
\]

For \(j=5\), the original rank-zero calculation and the rank-zero CM theorem give \(s=0\) for sufficiently large \(p\). Consequently \(r=\ell=0\): a nonzero finite \(p\)-group cannot have zero \(p\)-rank. The original unit is a global generator and its local class is nonzero by (7)–(8). Its line cannot be the finite Kummer line, since the good- and bad-place conditions in §3 would then give a nonzero Selmer class. Equation (6) shows that \(y(u)\) is a unit; (4) then makes \(x(u)\) a unit as well. This argument does not require an explicit Hilbert pairing matrix.


### Corollary: a bound of three gives triviality of the entire primary group

For \(j=1,3\), if the right side of (2) is at most three, then
\[
 \operatorname{rank}E_j(\mathbf Q)=2,\qquad
 \Sha(E_j/\mathbf Q)[p^\infty]=0,\qquad s=2.
 \tag{15}
\]
The same conclusion holds whenever any congruence in (3) fails. Indeed (2) gives \(s\le3\), while the two independent rational points give rank at least two. The previously established \(p^\infty\)-parity and root number \(+1\) imply that an infinite whole usual primary group would force \(s\ge4\); hence this primary group is finite. With the divisible part absent, the same parity says that the Mordell–Weil rank is even, and so it is exactly two. The Kummer sequence now gives
\[
 \dim_{\mathbf F_p}\Sha(E_j/\mathbf Q)[p]=s-2\le1.
\]
For odd \(p\), the Cassels–Tate pairing on a finite primary group is perfect and alternating. Its elementary divisors occur in equal pairs, so its \(p\)-torsion dimension is even. It must therefore be zero. A nonzero finite \(p\)-group has nonzero \(p\)-torsion, proving (15).

In particular, the successful original third-digit test in R1251 and its exact short recovery in R1253 yield this stronger conclusion. No separate upper bound on Mordell–Weil rank was assumed in this implication.

## 5. The exact fourth-digit computation still keeps its high terms

The coefficients \(C_k\) here refer to the complete normalized original unit germ
\[
 X\,{U_T'(X)\over U_T(X)}=\sum_{k\ge1}C_k(T)X^k
\]
with the correct full tame array, and the raw second array uses the conjugate coefficient convention before \(\phi\). R1250 gives
\[
 y(u)\equiv\phi\!\left(
 C_p+{p^2 C_{q+p-1}\over q+p-1}
     +{p^3 C_{2q+p-2}\over2q+p-2}
 \right)\pmod{p^4},
 \tag{14}
\]
with its common actual tame normalization retained. It is the **entire** right side that must be tested for the new fourth digit. R1251 removes the correction at the previous precision using \(h_{p+1}=0\); that argument does not remove its next divided value or the last term in (14).

The stronger local test and the explicit rank-zero low coordinate are proved. To complete the topic one must still prove that one of the original rank-two tests succeeds at infinitely many different study primes, or complete another fixed-curve route. A finite computation, the rank-zero projection alone, or a uniformly bounded but unspecified logarithm depth does not supply that assertion.

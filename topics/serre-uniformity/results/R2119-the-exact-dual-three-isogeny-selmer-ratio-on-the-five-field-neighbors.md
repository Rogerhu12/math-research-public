# R2119 — The exact dual three-isogeny Selmer ratio on the five-field neighbors

Full frozen source: blob `b7aa9b48cbc04a18f887ac1744e47188a4eed25c`, 27,229 characters. Root and height independently read all six sections; global independently checked the complete local calculation and the Cassels formula against the authors' primary papers. The first matrix theorem's unit test and excluded simultaneous split primes are removed below by new explicit local conditions and the exact ratio.

Fix a non-CM rational elliptic curve with an attained nonsplit-normalizer prime \(p>37,\ p=5\bmod12\). Assume its genuine quadratic field is \(K_p=\mathbf Q(\sqrt{J-1728})=k=\mathbf Q(\sqrt{-d})\), with \(d=11,19,43,67,163\), and \(E[2p]\simeq A[2p]\) over \(\mathbf Q\) for one rational elliptic curve with CM by \(\mathcal O_k\). Use the common twist, the actual discriminant and notation from [the preceding cubic-residue calculation](./R2119-cubic-residue-matrices-for-an-isolated-exceptional-prime.md):
\[
 \Delta=-d^{3+6r}B^{2p},\qquad
 B=\prod_{v_q(J)<0}q^{-v_q(J)/(2p)},\qquad (B,6pd)=1,\quad r=0,1 .
\]
These formulas and the normalization at \(2,3,p,d\) use [the five-field comparison, §1](../notes/2026-12-08-the-dyadic-lifts-and-odd-class-numbers-of-five-simultaneous-cm-comparisons.md); they apply to both residues \(5,17\bmod24\). Write
\[
 F_+=\mathbf Q(\sqrt{3pd}),\quad F_-=\mathbf Q(\sqrt{-pd}),\qquad
 c_+=(3pd)^3B^2,\quad c_-=-(pd)^3B^2,\quad C_i:y^2=x^3+c_i .
\]
The isolated-prime construction places a point of infinite order on \(y^2=x^3-1728p^3/\Delta\), including for a cube \(J\). Its coefficient divided by \(c_+\) is \(\big(2/(d^{1+r}B^{(p+1)/3})\big)^6\). In particular the rational three-isogenous curves \(C_+,C_-\) have positive rational rank. This is the only rank lower bound used here and needs no additional exceptional prime. [R2119, §7](../results/R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md)

Use the **active** actual pole set \(T=\{q\mid B:3\nmid v_q(B)\}\). Write \(A_0,B_0,C_0,D_0\) for its disjoint subsets according to the representation fields:
\[
\begin{array}{c|cc|cc}
 &q\bmod3&\chi_k(q)& F_+&F_-\\\hline
 A_0&2&-1&\mathrm{split}&\mathrm{inert}\\
 B_0&2&+1&\mathrm{inert}&\mathrm{split}\\
 C_0&1&+1&\mathrm{split}&\mathrm{split}\\
 D_0&1&-1&\mathrm{inert}&\mathrm{inert}
\end{array}
\]
Indeed \(q\equiv\chi_k(q)\pmod p\) at every true pole, hence \((p/q)=(q/p)=1\) because \(p=1\bmod4\). Let \(a=|A_0|,\ b=|B_0|,\ c=|C_0|\). Put \(\eta=-1\) for \(p=5\bmod24\) and \(\eta=1\) for \(p=17\bmod24\). Put \(e=1\) if \(d=11,\ c_-=5\bmod9\), and \(e=0\) otherwise. There is no assumption on either ordinary class group, the real fundamental unit, the sign or cardinality of any pole set, or the depth above \(p\).

Let \(\mathcal S_+\) denote the Selmer group for the isogeny \(C_-\to C_+\) with kernel the two nonzero points of abscissa zero and the origin. Let \(\mathcal S_-\) denote that for its dual \(C_+\to C_-\), using the rational change of variables with \(-27c_+=3^6c_-\). The signs specify which curve's rational points supply the Kummer classes. Put \(s_\pm=\dim_{\mathbf F_3}\mathcal S_\pm\).

**Theorem.** For the original prime and its entire true pole divisor one has
\[
  s_+-s_-=t,\qquad t=a-b+\eta+e,\qquad 1\le s_++s_-.                 \tag{1}
\]
Section 2 computes each \(s_i\) as \(\dim V_i-\mathrm{rank}D_i\) by a finite matrix over its own quadratic field. In particular each of the following is a necessary **one-sided** test:
\[
  2\,\mathrm{rank}D_- \le 2\dim V_-+t-1,\qquad
  2\,\mathrm{rank}D_+ \le 2\dim V_+-t-1.                              \tag{2}
\]
When \(t=0\), **each** matrix has a nonzero kernel. This necessary condition for an isolated original prime also holds for nontrivial ordinary three-class groups and arbitrary simultaneous split poles.

If \(3\nmid h(F_-)\), the two especially small matrices below give the following formulas. Let \(M_-\) for \(p=5\bmod24\) have \(a+c+e\) rows and \(b+c+1\) columns, and \(M_+\) for \(p=17\bmod24\) have \(b+c+1-e\) rows and \(a+c+2\) columns. They are made solely from the specified prime-ideal generators and, in the second case, one fundamental unit. Then
\[
\begin{array}{ll}
 2\,\mathrm{rank}M_-\le a+b+2c+e,&p=5\bmod24,\\
 2\,\mathrm{rank}M_+\le a+b+2c+2-e,&p=17\bmod24 .
\end{array}                                                           \tag{3}
\]
Neither assertion requires a residue test on the fundamental unit at two. In the first case \(M_-\) must be singular whenever \(a+e=b+1\). In the second case \(M_+\) must be singular whenever \(b+1-e=a+2\). The term \(c\) cancels from these balance conditions even when arbitrarily many active primes split in both fields.

## 1. Global cubic classes with the permitted valuations

The usual Mordell three-isogeny sends the curve of coefficient \(u\) to that of coefficient \(-27u\). The descent into the curve of coefficient \(c_i\) takes a point to \(y-\sqrt{c_i}\), viewed in the norm-cube subgroup of \(F_i^\times/F_i^{\times3}\). The origin maps to one; on a split quadratic algebra interpret this in its two components and use the usual exceptional-point convention at the two torsion points. In a chosen component their classes are \(2\sqrt{c_i}\) and its inverse, up to the cube \(-1\). There are no rational kernel points for either direction, since neither radicand is a rational square. Over any completion, the degree-two restriction and the Kummer sequence identify the cohomology group with this norm-cube subgroup; in a split algebra one coordinate suffices. Equivalently the kernel character for the isogeny into \(C_i\) is the product of the mod-three cyclotomic character with the character of \(F_i\), as is also clear from \(-27\) on the opposite coefficient. [Cohen–Pazuki, Definition 1.3 and Propositions 1.4 and 2.2](https://arxiv.org/pdf/0903.4963); [Bhargava–Klagsbrun–Lemke Oliver–Shnidman, Proposition 4.1](https://arxiv.org/pdf/1709.09790)

For \(i=+,-\) let \(S_i\) consist of the primes of \(T\) split in \(F_i\), together with two if it splits there. Let \(V_i\) be the norm-cube classes with valuations \(0\bmod3\) outside the pairs above \(S_i\). The two valuations in a split pair sum to zero modulo three. To compute this space, choose one prime \(\mathfrak l\) for every split pair and write \(F=F_i\). There is an exact sequence of \(\mathbf F_3\)-spaces
\[
 0\longrightarrow V_{\rm unr}\longrightarrow V_i\longrightarrow
 \ker\left(\mathbf F_3^{S_i}\longrightarrow\mathrm{Cl}(F)/3,\ 
       (n_\ell)\longmapsto\sum n_\ell[\mathfrak l/\bar{\mathfrak l}]\right)
 \longrightarrow 0,\qquad
 0\longrightarrow \mathcal O_F^\times/\mathcal O_F^{\times3}
 \longrightarrow V_{\rm unr}\longrightarrow\mathrm{Cl}(F)[3]\longrightarrow0. \tag{4}
\]
Here \(V_{\rm unr}\) is defined by valuations divisible by three at every finite prime; the subscript imposes no additional condition at the primes over three. For a vector in the indicated kernel, multiply \(\prod(\mathfrak l/\bar{\mathfrak l})^{n_\ell}\) by an ideal cube to obtain a principal ideal. Its generator has rational cube norm (the sign is itself a cube). This gives the lift. For the second sequence take a cube of an ideal representing a class killed by three and use its generator. The kernels follow by taking ideals of two generators with the same valuations. In particular this construction accommodates class groups with elements of order \(9\) or higher through the stated two separate groups. Generators may be made exactly norm one: if \(N(z)\) is a cube then \((z/\bar z)^2\) represents the class of \(z\) and has norm one. At a place where the valuation is \(0\bmod3\), a local unit representative is obtained by removing a uniformizer cube power. At split places choose the opposite adjustment in the other component. All the matrices below are defined independently of these changes.

## 2. The two local-condition matrices

Take any \(\mathbf F_3\)-basis of \(V_i\) as columns. Omit identically zero rows. The following tests give all the rows of \(D_i\); a test given by a root of unity can be read as its logarithm in any chosen basis of \(\mu_3\).

* At an active \(q\) inert in \(F_i\), reduce a local unit representative modulo \(q\) in \(\mathbf F_{q^2}\) and raise to \((q^2-1)/3\). With norm-one representatives the row vanishes identically if \(q=1\bmod3\), since the residue has order dividing \(q+1\).
* At an active \(q\) split in \(F_i\), take one component, \(m=v_q(B)\) and \(g_i=2\sqrt{c_i}\) in \(\mathbf Q_q^\times\). Here \(v_q(g_i)=m\) and \(3\nmid m\). If \(q=1\bmod3\), use the test on a column \(w\)
\[
          \left(\overline{w^m/g_i^{v_q(w)}}\right)^{(q-1)/3}\in\mu_3.
                                                                       \tag{5}
\]
The argument in parentheses is a unit. For \(q=2\bmod3\) every unit of \(\mathbf Q_q\) is a cube, so no row is needed. The sign of the radical only contributes the cube \(-1\).
* At two the side with inert \(F_i\) has one row: reduction of the unit modulo two in \(\mathbf F_4^\times\). The split side has no row. For \(p=5\bmod24\) the inert side is positive; for \(p=17\bmod24\) it is negative.
* At three, if \(e=1\), place the row \((w^8-1)/3\bmod3\) on the negative side, in the trace-zero line of \(\mathbf F_9\); it uses a norm-one unit. There is no positive row. If \(e=0\), instead place the row
\[
                 \lambda_3(w)= (w^2-1)/\rho\bmod\rho,\qquad
                 \rho=\sqrt{3pd}                                      \tag{6}
\]
on the positive side with \(w\) a local unit representative. It is a uniformizer at the unique prime over three. No negative row is needed in this case. These homomorphisms on cube classes are additive in their additive targets. For example multiplying a unit by a unit cube does not change (6) since the sixth power of every unit is \(1\bmod\rho^2\).
* No other place adds a row.

The kernel of \(D_i\) is exactly \(\mathcal S_i\). At \(q\nmid 6pdB\) both curves have good reduction. For a good prime different from three the admissible local classes are exactly the norm-cube unit classes by the prime-to-degree good-reduction Kummer calculation. At \(q\mid B\) with \(3\mid v_q(B)\), divide out \(q^{2v_q(B)}\), a sixth power, to obtain the same good case. At \(p,d\) the quadratic algebra on each side is a ramified field. Its norm-cube subgroup is trivial: valuation times residue degree is divisible by three; after scaling off a cube the residue of the norm is the square of the residue, which therefore is a cube, and principal units are cubes at these primes. At a real place every element of the real or complex algebra is a cube. These assertions prove the omission of the unlisted places, including every inactive pole. [Bhargava–Klagsbrun–Lemke Oliver–Shnidman, Proposition 6.1 and §7](https://arxiv.org/pdf/1709.09790)

At an active odd \(q\), write \(c_i=q^{2m}u\) for a unit \(u\). If \(3v(x)<2m\), then \(2v(y)=3v(x)\) and
\[
       (y/x)^3=y(1+c_i/x^3),\qquad
       (y-\sqrt{c_i})/(y/x)^3\in 1+\mathfrak m .
\]
Thus the class is trivial. Equality \(3v(x)=2m\) cannot occur. If \(3v(x)>2m\), the leading square of \(y/q^m\) forces \(u\) square in the residue field. This is impossible on the inert side. On the split side precisely one of \(y-\sqrt{c_i},y+\sqrt{c_i}\) is \(2\sqrt{c_i}\) times a sign and a principal unit, and their product is \(x^3\). The image is exactly the line generated by \(g_i\), since the local points with \(x=0\) realize a generator under the kernel convention. When \(q=1\bmod3\), the equation (5) describes precisely that line (apply \(m^{-1}\bmod3\) after canceling valuations); otherwise the line is the full local group. This also proves the new pair of rows at the primes \(C_0\). In the biquadratic compositum \(g_+/g_-=\pm\sqrt{-27}\) is a cube, consistent with the two conjugate line conditions.

At two the coefficient on the inert side is \(5\bmod8\). For integral points \(x\) is odd, \(y\) even and \(y-\sqrt{c_i}\) reduces to one in \(\mathbf F_4\), so is a cube. For nonintegral points the preceding \((y/x)^3\) comparison gives a principal unit, again a cube. The infinity point contributes one. The split side has odd coefficient \(1\bmod8\); at \(x=0\) the local Kummer image contains a class of valuation one, \(2\sqrt{c_i}\). As all \(\mathbf Q_2\)-units are cubes, this is the entire split target. The valuations at two on the inert side are multiples of three by the norm condition.

## 3. Both local images at three

The field \(F_-\) is unramified quadratic at three when \(d=11\) and split otherwise; \(F_+\) is ramified. For \(d=11\), \(c_-=2,5,8\bmod9\). For \(d\ne11\), the normalized original \(E\) has good supersingular reduction at three since \(a_3(E)=a_3(A)=0\) by the comparison and the Hasse bound. Thus the minimal integral invariants satisfy \(3\mid b_2,c_4,\ 27\mid c_6\). The relation \(64\Delta=(c_4/3)^3-27(c_6/27)^2\) gives \(\Delta=\pm1\bmod9\), whence \(B^2=1\bmod9\) and \(c_-=1\bmod9\). In particular the four other fields cannot be treated as arbitrary coefficients of square residue modulo three. On every actual \(e=0\) branch,
\[
                            c_-+3\not\equiv\pm1\bmod9.                  \tag{7}
\]

On \(C_-\) the local classes have unit representatives. In the split case this follows from the two factors with unit difference at integral points, and from \(v(y)=-3s\) at nonintegral points; the two kernel points produce unit classes as well. In the inert case it also follows immediately from the norm. In the split case \(c_-=1\bmod9\). At \(x=0\) the local generator \(2\sqrt{c_-}\) reduces to \(\pm2\bmod9\). This generates the unit classes of \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\).

For the unramified quadratic case, the relative norm-cube unit classes form a line. The residue units of \(\mathbf F_9^\times\) have order eight, and the test \((w^8-1)/3\bmod3\) identifies unit cube classes with the additive \(\mathbf F_9\); on norm-one representatives the image is the trace-zero line. When \(c_-=5\bmod9\), reductions of integral points force \(y=\pm2\bmod9\). With \(z=y-\sqrt{c_-}\) one finds \(z^4=-1,\ z^8=1\bmod9\), hence every such point maps to a cube. Nonintegral points have \((y-\sqrt{c_-})/(y/x)^3=1\bmod27\) and again yield cubes. This is exactly the \(e=1\) row. When \(c_-=2\bmod9\), take \(y=1\); when \(c_-=8\bmod9\), take \(y=3\). In both cases \(x^3=y^2-c_-\) is a rational local cube since it is a unit \(\pm1\bmod9\). Writing \(s=\sqrt{c_-}\), in the first case \((1-s)^8=1+6s\bmod9\). In the second case \((-s)^8=1\bmod9\) but \((3-s)^8=(-s)^8(1-3/s)^8\ne1\bmod9\). The resulting classes generate the entire relative unit line for \(e=0\).

On the positive side the relative local norm-cube group is entirely represented by units: the valuation is a multiple of three since the residue degree is one. In the ramified quadratic field \(L=F_{+,3}\) the relative norm-cube unit space has dimension one if \(d=11\), two otherwise. Indeed the principal units have \(\mathbf Z_3\)-rank two and contain one additional cubic torsion line precisely when \(L=\mathbf Q_3(\zeta_3)\). This last condition is equivalent to \(-pd\) square in \(\mathbf Q_3\). The rational unit classes of dimension one embed and are mapped by the norm to their squares, so subtract one for the kernel. This uses the usual convergent 3-adic logarithm on sufficiently deep units; its finite kernel is exactly the group of 3-power roots of unity. The local row (6) is surjective on the relative space: the norm-one unit \((1+\rho)/(1-\rho)\) has nonzero row. An equivalent ordinary-class construction starts with norm-one virtual global units and computes the displayed row after removing a local cube.

Suppose \(e=0\). For \(v_3(y)=0\) the positive value \(y-B\rho^3\) is a rational unit times \(1+O(\rho^3)\). If \(v_3(y)<0\), its valuation in \(\mathbf Q_3\) is \(-3s\) and multiplication by \(3^{3s}\) gives the same conclusion. If \(3\mid y\), then \(3\mid x,\ 9\mid y\), including a possible \(y=0\). Writing \(x=3x_1,\ y=9y_1\) gives \(x_1^3=c_-+3y_1^2\); (7) forces \(3\mid y_1\). Dividing \(y-B\rho^3\) by the cube \(\rho^3\) therefore produces \(-B+O(\rho^3)\). It follows that (6) vanishes on every positive local class. For \(d=11\) its kernel is already zero. For \(d\ne11\) it has dimension one. Take \(y=1,\ x^3=1+27c_-\), which is indeed a unit cube in \(\mathbf Q_3\). The Kummer class \(1-B\rho^3\) is nonzero in \(L=\mathbf Q_3(\zeta_3)\). In this field \(\pi=\sqrt{-3}\) is a uniformizer and \(\rho/\pi\) a unit. A putative cube root is \(1+\pi Z\) by reduction. Substituting gives
\[
             Z^3-\pi Z^2-Z=-B(\rho/\pi)^3.
\]
Its right side is nonzero modulo \(\pi\) while \(Z^3-Z\) is identically zero in the residue field \(\mathbf F_3\). This proves that the full kernel is attained.

Finally \(e=1\) has \(d=11,\ c_-=5\bmod9\) and the positive relative space is a line. Take \(y=9,\ x=3x_1,\ x_1^3=c_-+3\). Its right side is \(8\bmod9\), hence a rational local cube. Dividing \(9-B\rho^3\) by \(\rho^3\) gives \(-B+9/\rho^3\), whose second summand has \(\rho\)-valuation one. Its square has nonzero row (6); this unit is a noncube and generates the full positive local group. Thus precisely one row is imposed across the two fields at three in all cases. The smooth real and finite Kummer calculations now prove the full matrix description in §2.

## 4. Exact local ratio, one-sided rank loss and the class-number-free test

Choose the isogeny \(\phi:C_-\to C_+\). Its local Selmer ratio is
\[
       c_v(\phi)=\frac{|C_+(\mathbf Q_v)/\phi C_-(\mathbf Q_v)|}
                       {|C_-(\mathbf Q_v)[\phi]|}.
\]
At a place \(v\) its denominator is three exactly when \(c_-\) is locally square, and is one otherwise. For a split real quadratic algebra at infinity the cube map is surjective on both real components. Here \(c_-<0\), hence \(c_\infty(\phi)=1\). At good places away from three the ratio is one; at \(d,p\) both local groups in the ratio are trivial. At an active \(q\), the numerator has size three precisely where \(F_+\) splits, since the nonzero-valuation generator of the preceding local line is nontrivial. The denominator has size three where \(F_-\) splits. Thus
\[
 \operatorname{ord}_3 c_q(\phi)=
 \begin{cases}
  1&q\in A_0,\\
 -1&q\in B_0,\\
  0&q\in C_0\cup D_0.
 \end{cases}
\]
At two the two local dimensions in §2 give \(\operatorname{ord}_3 c_2(\phi)=\eta\). At three, for \(d\ne11\) both numerator and denominator have size three. For \(d=11\) the denominator is one and the numerator has size \(3^e\). Therefore \(\operatorname{ord}_3 c_3(\phi)=e\).

Cassels' isogeny formula equates the product of the local ratios to \(|\mathcal S_+|/|\mathcal S_-|\) because neither rational kernel is nontrivial. For this particular isogeny on the rational Mordell curves it is equation (21) of Bhargava–Elkies–Shnidman; their Proposition 28 gives an independent local table. The integer \(t\) in (1) follows immediately. The product of the sizes of the two rational Kummer images equals \(3^{\operatorname{rank} C_+(\mathbf Q)}\) by Cohen–Pazuki, Proposition 2.2. Every rational class satisfies all the local conditions and the actual neighbor has positive rank; hence \(s_-+s_+\ge1\). Substituting the ratio and the separate exact matrices proves (2). [Bhargava–Elkies–Shnidman, Proposition 28 and equation (21)](https://arxiv.org/pdf/1610.05759); [Cohen–Pazuki, Proposition 2.2](https://arxiv.org/pdf/0903.4963)

In particular neither the class-group-free case of (2) nor the separate nonvanishing of both signs at \(t=0\) demands a conjectural bound on Tate–Shafarevich groups. Formula (4) makes each one-sided test effective using ordinary quadratic ideal classes and units, arithmetic in finite residue fields, one 2-adic residue and at most one 3-adic digit. The contribution of a class group of exponent divisible by nine is retained in (4). No prime-by-prime search for original exceptions enters the statement.

## 5. The smaller matrices when the ordinary three-class group is zero

Assume \(3\nmid h(F_-)\); Scholz reflection gives \(3\nmid h(F_+)\) as well. For a split support prime \(\ell\) on the selected side \(F\), choose either \(\mathfrak l\mid\ell\) and let \(w_\ell=\gamma_\ell/\bar\gamma_\ell\) with \(\mathfrak l^{h(F)}=(\gamma_\ell)\). It has valuations \(\pm h(F)\) at the pair. These columns form a basis of the allowed valuation space, and (4) adds a fundamental unit \(\epsilon\) on the real side only. Replacing the generator of a real ideal can add a multiple of the unit column; changing these choices does not affect the rank.

For \(p=5\bmod24\) choose \(F_-\). The columns are the \(w_\ell\) with \(\ell\in\{2\}\cup B_0\cup C_0\). The rows are the cubic residues over \(A_0\), the split line tests (5) over \(C_0\), and the extra row at three exactly when \(e=1\). At \(B_0\) the residue units of the split field have no cubic quotient, and at \(D_0\) the inert norm-one residue has no cubic quotient. Thus \(D_-=M_-\) with the sizes in the theorem. Apply (2), obtaining the first inequality of (3), including \(e=1\) without any preliminary unit test. For \(p=17\bmod24\) choose \(F_+\). The columns are the real unit and the \(w_\ell\) with \(\ell\in\{2\}\cup A_0\cup C_0\). Its rows are the cubic residues at \(B_0\), the split line tests over \(C_0\), and (6) exactly when \(e=0\). Now \(D_+=M_+\); (2) gives the second inequality. In both cases genuinely noncubic exponents at completely split primes add one column and one row. No complete-splitting assumption on the true pole support remains.

There is an independent local check on the real fundamental-unit column. Under \(3\nmid h(F_-)\), \(\lambda_3(\epsilon)\ne0\). In fact every global unit of \(F_+\) has norm \(+1\): norm \(-1\) would be a nonsquare in the residue field at its ramified place over three. If (6) vanished then \(\epsilon=\pm(1+u\rho^2)\pmod{\rho^3}\) with \(u\in\mathbf F_3\) lifted to a rational integer. Its conjugate has the same expansion; norm one forces \(2u=0\bmod3\). Thus \(\epsilon\in\pm(1+\rho^3\mathcal O)\). Let \(H=F_+F_-=F_+(\zeta_3)\). The nontrivial cubic Kummer extension \(L=H(\sqrt[3]\epsilon)\) is unramified away from three because the radicand is a unit, and is unramified also at each prime over three: writing \(\pi=\sqrt{-3}\), a cube root of \(1+\pi^3 u'\) is obtained over an unramified extension by lifting a solution of \(Z^3-\pi Z^2-Z=u'\) with separable reduction. The global class cannot have become a cube in the quadratic extension \(H/F_+\), by taking norms and using that a fundamental unit is a noncube. Conjugation on \(\mathrm{Gal}(L/H)\) by the nontrivial element over \(F_-\) is trivial, since it inverts both \(\epsilon\) and the cubic roots of unity. Thus \(L/F_-\) has abelian group of order six and a cyclic cubic subextension. At each finite place its inertia has order at most two since \(L/H\) was proved unramified and \([H:F_-]=2\). The cubic subextension is everywhere unramified, contradicting the ordinary class hypothesis on the imaginary field. This proves the unit check without assuming a special residue at two.

For \(p=17\bmod24,\ e=0,\ a=c=0,\ b=1\), the two columns are \(\epsilon,w_2\) and the two rows are \(\lambda_3\) and the cubic test at the unique \(q\in B_0\). Since \(\lambda_3(\epsilon)\ne0\), the norm-one class
\[
                 v=w_2\,\epsilon^{-\lambda_3(w_2)/\lambda_3(\epsilon)}
\]
must be a cube in \(\mathbf F_{q^2}\) for the actual isolated prime. This class is independent modulo cubes of the chosen real ideal generator in the line cut out by \(\lambda_3=0\); reversing the chosen prime over two inverts it modulo cubes. The displayed constraint is imposed at the actual \(q\) irrespective of its size.

## 6. Independent nonvacuity of the opposite-dyadic matrix

For fixed \(d,p\) with \(p=17\bmod24\) and \(3\nmid h(F_-)\), the signature and exact CM-companion congruence conditions alone allow auxiliary parameters with a nonsingular matrix of arbitrary size when \(c=0\). To see this, first choose \(a\) different primes in \(A_0\), all \(-1\bmod9p\) and nonsquare modulo \(d\). These congruences impose \(\chi_k=-1\) and the required inert-pole determinant. Form \(H=F_+F_-\) and the independent real classes \(\epsilon,w_2,(w_q)_{q\in A_0}\). Independence persists in \(H\) by the individual valuation pairs and degree-two norm on the unit. Their simultaneous cubic radical extension \(L/H\) has group \(V\cong\mathbf F_3^{a+2}\). The action on \(V\) in \(L/\mathbf Q\) is by the character of \(F_-\), because the real norm-one radicals are acted on by the sign of \(F_+\), and conjugation also acts on \(\mu_3\). Let \(D\) be the compositum of \(H,\mathbf Q(\zeta_{9pd})\) and the field of \(A[2p]\) of the normalized CM reference. It is abelian over \(k\), since the reference's Galois action over its CM field consists of commuting Cartan multiplications. Then \(L\cap D=H\). Indeed otherwise \(\mathrm{Gal}((L\cap D)/H)\) would be a nonzero quotient of \(V\), acted on by a minus sign by an element of \(G_k\): the restriction of the character of \(F_-\) to \(G_k\) is the nontrivial character of \(\mathbf Q(\sqrt p)\) over \(k\). This contradicts the abelian property of \(D/k\); more explicitly, every element of \(V\) has a lift in \(G_{Hk}\), since \([Hk:H]\le2\) and \([L:H]\) is a power of three. This lift and the chosen element of \(G_k\) commute on \(D\), contrary to their actions on a nonzero quotient of \(V\).

Prescribe Frobenius at a new prime to be the identity on \(A[2p]\), to have an arbitrary prescribed residue \(2\bmod3\) in \((\mathbf Z/9)^\times\), and to split on \(\mathbf Q(\zeta_{pd})\). This is compatible: the subfield generated by \(A[2p]\) and \(\zeta_{pd}\) is unramified at three, whereas all nontrivial subfields of \(\mathbf Q(\zeta_9)\) ramify there. This determines an element of \(\mathrm{Gal}(D/\mathbf Q)\) acting nontrivially on \(F_+\), trivially on \(F_-\), and as inversion on \(\mu_3\). On \(V\) that restriction acts trivially. A lift to \(L\) of order two exists: for any lift \(j\), \(j^2\in V\), and replacing \(j\) by \(jv\) replaces the square by \(j^2v^2\). Its further translates have arbitrary squares in \(V\). The intersection just proved permits prescribing either such lift together with the chosen element on \(D\). Chebotarev supplies new primes of type \(B_0\) with any specified cubic-residue row, up to simultaneous inversion. Indeed their residue degree in \(H\) is two, so that the Frobenius of the cubic radical extension acts by the square of a rational Frobenius. The actual reference is simultaneously split at the full level \(2p\), meeting its genuine scalar requirement at such a split CM pole.

Take every new prime \(-1\bmod9\) for \(e=0\); for \(B\) the squarefree product of all selected primes one has \(B^2=1\bmod9\). The nonzero fixed row (6) admits a basis completion by \(b=a+1\) independent residue rows. This yields nonsingular square matrices. For \(d=11,\ e=1\), choose \(b=a+2\) independent rows, modifying the modulo-nine residue of one selected prime to arrange \(B^2=4\bmod9\); this makes \(c_-=5\bmod9\). Both constructions allow arbitrary \(a\). They test independence of the auxiliary residue conditions only. No original exceptional \(E\) is claimed to realize any such nonsingular matrix; the theorem proves that it cannot. The preceding source gives an independent parameter construction on the other dyadic branch. Neither construction enumerates possible original exceptional primes.


## 7. Independent normalization and local arithmetic checks

Root checked the isogeny direction against [Bhargava–Elkies–Shnidman, arXiv:1610.05759v1, Proposition 28, (17), and (21)](https://arxiv.org/pdf/1610.05759). In that notation the coefficient \(k\) is \(c_-\), the target coefficient is exactly \(-27c_-=c_+\), and both global kernels have one point. Therefore the exponent of the product of the local ratios is \(s_+-s_-\). At three the source coefficient is a unit, so its only nontrivial ratio occurs at residues \(5\) or \(7\) modulo nine. The actual source coefficients here admit \(5\) only in the specified \(d=11\) branch; for the four supersingular-at-three comparisons they have residue \(1\), proved above from the original invariants. The good-reduction local image and the norm-cube cohomology model agree with [Bhargava–Klagsbrun–Lemke Oliver–Shnidman, Propositions 4.1 and 6.1 and (9.2)](https://arxiv.org/pdf/1709.09790).

As an independent exact check of the nontrivial local generators in §3, in the ring \((\mathbf Z/9)[s]/(s^2-c_-)\) the four computations are
\[
\begin{array}{c|c|c}
 c_-\bmod9&y&(y-s)^8\bmod9\\\hline
 2&1&1+6s\\
 5&2&1\\
 5&-2&1\\
 8&3&1+6s .
\end{array}
\]
Root executed these by repeated multiplication of coefficient pairs modulo nine. The proof also gives generators for both positive local images, including the extra cubic-root-of-unity line; the table alone is not being used in place of those arguments.

The one-sided bound has no assumption that the three-isogeny class of the particular infinite-order neighbor is itself nonzero: positive rank only gives a nonzero class in at least one of the two rational Kummer quotients. Cassels' exact formula transfers this information to the separately computable Selmer dimensions. When \(t=0\), both dimensions are equal and positive. The small balanced square matrices in (3) are therefore forced to be singular without a residue assumption on the real unit, and remain so after adjoining any number of poles in \(C_0\). Class groups with nonzero three-primary part use the full spaces (4); they are not discarded or bounded by the hypotheses of the earlier theorem.

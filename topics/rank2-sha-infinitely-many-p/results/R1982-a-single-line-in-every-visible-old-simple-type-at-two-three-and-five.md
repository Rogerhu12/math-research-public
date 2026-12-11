# R1982 — A single line in every visible old simple type at two, three and five

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-line-in-every-visible-old-simple-type-at-two-three-and-five.md)。以下保留全部证明正文。

# A single line in every visible old simple type at two, three and five

Use the actual all-component inertia operators of R1947 and R1950,
\[
 B_n=C\ (n=q),\qquad B_n=\mathcal M_r\ (n=qr).
\]
The second case retains its original negative two-factor arithmetic qualification. Both operators contain one \(V=E[p]\otimes k\) coordinate. Keep the auxiliary center \(A\) and take an algebraically closed coefficient field \(k\) of characteristic \(p>11\), or descend the final finite calculations to a sufficiently large finite splitting field. Write \(R(g)=u_g^*\) for pullback by the old right change of basis \(e\mapsto eg\), so \(R(g)R(h)=R(gh)\). All the old group orders in this note have prime factors in \(\{2,3,5\}\), and their projectors act over \(A\).

We prove a simultaneous old projection formula for true traces. The resulting projector has rank zero or one in each irreducible representation of the three old finite groups. This is a statement about local old simple types. Distinct simple types and distinct global Galois constituents can still contribute to the same trace.

## 1. The accessible coset and a descent of the old level at two

Begin at \(M_0=96N=2^7 3^6 5^2\), \(N=24300=2^2 3^5 5^2\). Choose the cyclotomic action \(v\) equal to three at \(2^7\), one at \(3^6\) and two at \(5^2\), while fixing \(E[p]\). This Galois element exists. At five the substitution \(x=t^2 x',\ y=t^3 y'\), \(t^3=5\), gives the good model \(y'^2=x'^3+9\). Over the maximal unramified base the inertia image on \(E[p]\) therefore has order dividing three. Adding \(\mu_{3^6}\) does not enlarge inertia at five. Its order is coprime to the degree twenty of the totally ramified cyclotomic extension at \(5^2\). Thus we may prescribe the indicated five-coordinate independently. For the two-coordinate use the disjointness argument in Section 6 of R1968. In detail, the representation \(E[p]\) is tame at two, since the conductor exponent of \(E\) there is two and its inertia invariants vanish. Adding the odd roots of unity preserves tameness. Every nontrivial subextension of \(\mathbf Q(\mu_{128})\) is ramified with nontrivial two-power ramification index. Thus the intersection with the preceding tame extension is trivial. The same argument that gives the coset with two-coordinate seven gives the present coset with two-coordinate three.

Take a diagonal old test \(D\) of determinant \(v\). At two its diagonal difference has valuation one and its trace has valuation two, since every odd \(a\) satisfies \(a^2\equiv1\bmod8\). At three and five use difference valuations one and zero, respectively. These conditions are nonempty, for example by taking the first diagonal unit one at two and five and two at three and the second determined by the determinant. All equalities below allow every diagonal test satisfying these conditions.

Use the original matched undeformed Galois factor \(P=\tau\), so \(R(D^{-1})P\) preserves the old pairing components. With the geometric convention this factor is the inverse of the indicated arithmetic action. The same convention is used for all matching tests. The old ordinary argument of R1935 applies to every such diagonal \(D\). The two-adic difference valuation is one, the trace is nonzero modulo eight and the full old precision forces the old split marking. Indeed, at each old prime the off-diagonal errors are divisible by the full level, and after division by the diagonal difference the eigenprojector gives the specified cyclic \(N\) marking. At two the relative error in the discriminant has valuation at least \(2+2\cdot7-2>2\). At three and five the corresponding relative errors have positive valuation. These are the same horizontal original packets as in the diagonal case of R1966. Therefore the original bad-Selmer hypothesis, with the common-inertia insertion, gives
\[
            \operatorname{tr}_{\mathcal H}
                    \bigl(B_n R(D^{-1})P\bigr)=0.                 \tag{1}
\]
Here and below the two-auxiliary assertion uses its genuine two-factor fixed-point comparison. No product of Kummer deformations is involved.

Write \(G=D^{-1}\) and take the direct summand of invariants under the kernel of reduction from \(2^7\) to \(2^3\) in the old group at two. Denote it by \(H\). It is the cohomology at the old level
\[
                           2^3 3^6 5^2 .
\]
The equivalence with invariants follows by the finite prime-to-\(p\) covering projector. The original cyclic marking and the maps defining \(B_n\) descend to this level, and the Galois action commutes with the old changes.

The analogue of (1) on \(H\) follows by averaging over that kernel. A summand whose determinant does not match the Galois factor has zero trace on all components together, since it permutes them without a fixed component. For a matching summand its matrix at two is congruent to the original diagonal modulo eight. It is conjugate by a change congruent to the identity modulo four to a diagonal matrix of the same determinant. Indeed its off-diagonal entries have valuation at least three and the diagonal gap has valuation one. The two eigenlines are graphs with slopes divisible by four, by the elementary calculation in Section 2. The conjugating change therefore preserves the original cyclic subgroup and commutes with \(B_n\). The new diagonal is still admissible in (1).

This argument works for every reduced diagonal with the required two-adic difference and the matching determinant modulo eight. Such a reduced diagonal lifts to one with the required exact determinant at \(2^7\) by choosing its first unit and solving for the other. At the reduced level a nonmatching determinant again gives zero automatically. We have proved the actual trace vanishing on \(H\) also after any of the following independent diagonal changes,
\[
   G_\ell\longmapsto G_\ell\operatorname{diag}
              (1+\ell^{c_\ell}a,\ 1+\ell^{c_\ell}b),             \tag{2}
\]
where the parameters are
\[
\begin{array}{c|ccccc}
 \ell& m_\ell&e_\ell&j_\ell&c_\ell&d_\ell\\ \hline
 2&3&2&1&2&1\\
 3&6&5&1&3&3\\
 5&2&2&0&1&1
\end{array}
\qquad
 d_\ell=m_\ell-c_\ell .
\]
Here \(m_\ell\) is the reduced old level exponent, \(e_\ell\) the original cyclic marking exponent and \(j_\ell\) the valuation of the diagonal difference. The determinant distinction is essential in (2). We only use arithmetic vanishing for matching terms. The other diagonal terms disappear on the direct sum of components.

## 2. An old conjugate with a different terminal marking

The following local calculation uses the given marked \(Y\), regardless of a Selmer hypothesis. Fix one old prime \(\ell\), and suppress its subscript in \(m,e,j,c,d\). Write
\[
              X=\begin{pmatrix}u&v'\\ z&w\end{pmatrix}
                         \in M_2(\mathbf Z/\ell^d),
            \qquad n(X)=1+\ell^c X.
\]
The subgroup \(N_c\) of these \(n(X)\) is abelian since \(2c\ge m\). For arbitrary lifts write
\[
  T=G_\ell n(X)=
     \begin{pmatrix}a'&b'\\c'&d'\end{pmatrix}.
\]
The diagonal gap has valuation \(j\), and \(b',c'\) have valuation at least \(c>j\). There is an exact diagonalization over \(\mathbf Z_\ell\)
\[
 T=hG' h^{-1},\qquad
 h=\begin{pmatrix}1&\beta\\\lambda&1\end{pmatrix},
 \qquad
 G'=\operatorname{diag}(a'+b'\lambda,d'+c'\beta).
                                                                  \tag{3}
\]
For instance, \(\lambda=(c'-b'\lambda^2)/(a'-d')\) is the unique fixed point of a contraction on \(\ell^{c-j}\mathbf Z_\ell\). The analogous equation for \(\beta\) has numerator \(b'-c'\beta^2\) and denominator \(d'-a'\). The resulting valuations are
\[
              v_\ell(\lambda)=v_\ell(c')-j,\qquad
              v_\ell(\beta)=v_\ell(b')-j
\]
with infinite valuation in the zero cases. The determinant of \(h\) is a unit. In particular \(v_\ell(\lambda)=c+v_\ell(z)-j\) up to the precision needed below.

Consider the trace with \(R(T)\) at this old prime, other old factors left unchanged. Move \(R(h)\) around the trace. The Galois factor commutes with every old basis change, so the inertia operator now uses the marking given by \(h^{-1}e_1\). The column is proportional to \(e_1-\lambda e_2\). This assertion is at the level of the actual point operator. A change of the old basis carries each supersingular disc to the corresponding marked disc, and in the double-auxiliary case the line identifications and \(\Phi_r\) are equivariant. Conjugation thus only changes the old marking in the displayed point formula.

The diagonal group at \(\ell\) centralizes \(G'\). Averaging the conjugate inertia operator over this group replaces \(-\lambda\) by its complete orbit under multiplication by units, with a constant multiplicity. The following equalities of points determine that average.

* If \(v_\ell(\lambda)\ge e\), the marking is unchanged.
* If \(v_\ell(\lambda)=e-1\), the orbit consists of the \(\ell-1\) other terminal choices over the same length-\((e-1)\) chain as \(e_1\). Their sum is \(-Y\) of the original choice.
* If \(v_\ell(\lambda)<e-1\), the orbit is a union of complete terminal fibers. Its sum is zero.

For the last two assertions, write the markings as \(e_1+t e_2\) modulo \(\ell^e\). A fixed residue of \(t\) modulo \(\ell^{e-1}\) gives exactly \(\ell\) lifts. The sum of \(Y\) on each such fiber vanishes by newness at \(\ell\) and the normalization killing the cusps. This is the terminal version of the old newness identity of R1960, obtained by the degeneracy map forgetting the final edge, or by reversing the chain with Fricke. The same equality holds after every transported auxiliary quotient because the auxiliary degree is prime to \(\ell\). Thus the point sum is taken before the remaining linear angular operation.

In the first two cases \(v_\ell(\lambda)\ge e-1\). Both corrections to the diagonal in (3) have valuation at least \(c+e-1\ge m\), using equal valuation of \(b'\lambda\) and \(c'\beta\) when they are nonzero. In the last case their exact values are immaterial since the trace is zero. Consequently at each of the three primes the trace with the factor \(R(G_\ell n(X))\) equals the trace with the diagonal entries from (2), multiplied by
\[
 W_\ell(z)=
   \begin{cases}
      1,& z=0\bmod\ell^d,\\
      -1/(\ell-1),& v_\ell(z)=d-1,\\
      0,&v_\ell(z)<d-1 .
   \end{cases}                                                    \tag{4}
\]
Indeed \(c+d-j=m-j=e\) in each row of the table. The upper entry \(v'\) has disappeared. One can apply this calculation successively at the three independent old primes. None of the conjugating matrices outside the original cyclic stabilizer has been assumed to lift to the Kummer deformation.

## 3. Individual congruence-character traces

For each old prime use a primitive \(\ell^d\)-th root of unity in \(k\). For
\[
                Z=\begin{pmatrix}a&x\\y&b\end{pmatrix}
                       \in M_2(\mathbf Z/\ell^d)
\]
let \(e_Z\) be the character projector of \(N_c\) for the character
\[
                       n(X)\longmapsto
                       \zeta_{\ell^d}^{\,\operatorname{tr}(ZX)} .
\]
Use \(\mathcal Z=(Z_2,Z_3,Z_5)\) as the list of three character labels and \(e_{\mathcal Z}=\prod e_{Z_\ell}\).

By cyclicity of the trace, the projected expression
\[
                  \operatorname{tr}_{H}
                   (e_{\mathcal Z}B_nR(G)P)                        \tag{5}
\]
is a finite Fourier combination of precisely the \(G_\ell n(X)\) terms just computed. The upper entry is free in (4), so the projected trace is zero unless \(y=0\) at each prime. The normalized transform of the lower-entry weight is
\[
 \frac1{\ell^d}\sum_z
            \zeta_{\ell^d}^{-xz}W_\ell(z)
     =
 \begin{cases}
      1/\varphi(\ell^d),&x\in(\mathbf Z/\ell^d)^\times,\\
      0,&\ell\mid x.
 \end{cases}                                                     \tag{6}
\]
This follows by summing the additive character on the last digit over the nonzero elements of \(\mathbf F_\ell\).

Thus (5) is identically zero unless at each prime
\[
                    Z_\ell=\begin{pmatrix}a&x\\0&b\end{pmatrix},
                          \qquad x\text{ a unit}.                 \tag{7}
\]
For those labels it equals
\[
 \begin{split}
 &\left(\prod_{\ell=2,3,5}\varphi(\ell^{d_\ell})^{-1}\right)
  \frac{1}{\prod_{\ell=2,3,5}\ell^{2d_\ell}}
  \sum_{(u_\ell,w_\ell)}
    \left(\prod_{\ell=2,3,5}
       \zeta_{\ell^{d_\ell}}^{-a_\ell u_\ell-b_\ell w_\ell}\right)
       \operatorname{tr}_{H}\bigl(B_n R(G(u,w))P\bigr),          \tag{8}
 \end{split}
\]
where \(G(u,w)\) is the actual matrix in (2) with the indicated diagonal changes. Formula (8) is an unconditional old-level identity for \(P\) equal to the matched undeformed Galois factor. Section 1 makes every term on its right zero under the original arithmetic hypothesis. The extraction is compatible with the full auxiliary center and uses only unit denominators.

In particular this calculation does not require a component projector to commute with natural Hecke operators. In the unweighted all-component trace, different determinants in the diagonal Fourier transform contribute zero by component permutation. Some of the diagonal label choices can therefore give the same numerical test.

## 4. The two remaining characters at two

Let \(h_2=\left(\begin{smallmatrix}1&0\\2&1\end{smallmatrix}\right)\) modulo eight at two, trivial elsewhere. It changes the terminal marking modulo four to the unique other lift of the same order-two marking. The same exact terminal newness identity therefore gives
\[
          R(h_2)B_n R(h_2)^{-1}=-B_n .                           \tag{9}
\]
Conjugating \(h_2\) by \(G_2\) inverts it modulo eight, because the ratio of the diagonal units is \(-1\bmod4\). The element \(h_2^2\) is the lower unipotent with entry four. On every space \(e_{\mathcal Z}H\) from (7) it acts by \(-1\). The element \(h_2\) centralizes the character subgroup \(N_2=1+4M_2(\mathbf F_2)\) modulo eight. Hence it preserves that space, and its eigenvalues are \(i,-i\), with \(i^2=-1\) in \(k\).

The trace with one additional \(R(h_2)\) is identically zero,
\[
             \operatorname{tr}_{H}
                 (e_{\mathcal Z}R(h_2)B_n R(G)P)=0.               \tag{10}
\]
To see this, expand the projector and move the factor at two to the right of \(R(G)\) using cyclicity and commutation with \(P\). The new two-adic matrix is
\[
                          G_2 n(X) h_2 .
\]
Its lower-left entry has valuation one and its upper-right entry has valuation at least two. Its diagonal gap has valuation one. The diagonalization (3) still works, now with lower slope \(\lambda\) a unit and upper slope \(\beta\) even. Indeed the fixed-point equation for \(\lambda\) maps \(\mathbf Z_2\) to itself with contraction coefficient divisible by two. The equation for \(\beta\) is a contraction on \(2\mathbf Z_2\). Their two columns have unit determinant. The diagonal centralizer then averages the marking over the two odd slopes modulo four, a complete terminal fiber. Its sum is zero, proving (10).

On the support (7), define the projectors
\[
                   e_{\mathcal Z,\pm}
                      =\tfrac12 e_{\mathcal Z}
                           (1\pm i^{-1}R(h_2)).
\]
They are idempotents on the whole module, since \(e_{\mathcal Z}\) commutes with \(R(h_2)\) and the latter squares to \(-1\) on its image. Equations (5) and (10) give
\[
 \boxed{\quad
    \operatorname{tr}_{H}(e_{\mathcal Z,\pm}B_nR(G)P)
       =\tfrac12\operatorname{tr}_{H}(e_{\mathcal Z}B_nR(G)P).
 \quad}                                                        \tag{11}
\]
Each individual sign thus has the exact trace supplied by (8). Although the two numerical readings agree, each projector will select only a single line in the relevant old simple representation.

## 5. One line in the old simple types at three and five

For \(\ell=3,5\), write \(G_m=\mathrm{GL}_2(\mathbf Z/\ell^m)\) and retain the corresponding row of the table. Here \(m=2c\) and \(d=c\). Let \(W\) be a simple \(k[G_m]\)-module containing the character \(Z\) from (7). Its character space \(W_Z\) is a simple module of the stabilizer \(I_Z\). Indeed the distinct translates of that character space belong to distinct characters. A proper nonzero stabilizer submodule would generate a proper nonzero submodule by taking the direct sum over its translates.

The vector \(e_2\) is cyclic for \(Z\) since the upper-right entry \(x\) is a unit. It follows by applying a commuting endomorphism to \(e_2\) and \(Ze_2\) that the centralizer algebra is the commutative algebra of polynomials in \(Z\). The same holds for any lift \(\widetilde Z\) to the larger modulus. The units of the lifted centralizer surject onto the units of the original one, by lifting the polynomial coefficients. Thus
\[
              I_Z=N_c\,C_{\widetilde Z},\qquad
              C_{\widetilde Z}=Z_{G_m}(\widetilde Z).
\]
The character of \(N_c\) is invariant under \(C_{\widetilde Z}\). Its restriction to the intersection extends to a character of this finite abelian centralizer over the splitting field. Combining the two characters gives a character of \(I_Z\) extending the chosen one on \(N_c\). After twisting by its inverse, \(W_Z\) is a simple module of the abelian quotient \(I_Z/N_c\). Consequently
\[
                            \dim_k W_Z=1                         \tag{12}
\]
whenever that space is present. No classification of all local irreducibles is needed.

## 6. The simple types at two

Let \(G_3=\mathrm{GL}_2(\mathbf Z/8)\) in this section, \(K_1=\ker(G_3\to\mathrm{GL}_2(\mathbf F_2))\), and \(N_2=1+4M_2(\mathbf F_2)\). This use of the subscript three denotes the exponent of two. For a simple \(G_3\)-module \(W\), a nonzero character space \(W_Z\) with
\[
                  Z=\begin{pmatrix}a&1\\0&b\end{pmatrix}
                                      \in M_2(\mathbf F_2)
\]
is again simple for its stabilizer \(I_Z=K_1 C_{\widetilde Z}\). The same cyclic-vector argument proves this stabilizer description. Its quotient by \(K_1\) is the centralizer in \(\mathrm{GL}_2(\mathbf F_2)\), of order one for distinct \(a,b\) and two for \(a=b\).

The commutator pairing on \(K_1/N_2=M_2(\mathbf F_2)\) in this space is
\[
              (X,Y)\longmapsto
                   (-1)^{\operatorname{tr}(Z[X,Y])}.             \tag{13}
\]
Indeed the commutator of \(1+2X\) and \(1+2Y\) is \(1+4[X,Y]\) modulo eight. The radical of (13) is the two-dimensional centralizer algebra of \(Z\), by nondegeneracy of the matrix trace form. Its inverse image in \(K_1\) acts by scalars on \(W_Z\). To verify the latter assertion, the inverse image is
\[
                     (K_1\cap C_{\widetilde Z})N_2
\]
by polynomial lifting. Its action commutes with \(K_1\) by the radical property. It also commutes with \(C_{\widetilde Z}\), since that group is abelian and \(N_2\) acts by its invariant character. Apply simplicity for \(I_Z\).

The element \(h_2\) is outside the radical because \(E_{21}\) does not commute with \(Z\). Choose another element of \(K_1\) pairing with it by \(-1\). Modulo scalar operators these two generate the image of \(K_1\), since the quotient by the radical has dimension two over \(\mathbf F_2\). Their squares are scalars, and they anticommute. They generate a full two-by-two matrix algebra. Explicitly, the second element interchanges the two eigenspaces of the first, and the two eigenprojections together with these interchanges give matrix units after scalar rescaling.

Write \(W_Z=k^2\otimes P_Z\) for this matrix algebra action. The quotient \(I_Z/K_1\) is cyclic of order at most two. A lift of a generator normalizes the matrix algebra, and after an inner automorphism of its first factor is removed it acts only on \(P_Z\). Thus its action has the form \(U\otimes V'\). An eigenline for \(V'\) would give a proper nonzero \(I_Z\)-submodule if \(\dim P_Z>1\). In the trivial quotient case simplicity gives the same conclusion directly. Therefore \(\dim W_Z=2\), and \(h_2\) has the two eigenvalues \(i,-i\) each once.

It follows from (12) and this calculation that on every simple representation of
\[
    \mathrm{GL}_2(\mathbf Z/8)\times
    \mathrm{GL}_2(\mathbf Z/3^6)\times
    \mathrm{GL}_2(\mathbf Z/25)
\]
each \(e_{\mathcal Z,\pm}\) in (11) has rank zero or one. The statement follows by the tensor product decomposition of the simple representations of a finite direct product over a splitting field of good characteristic.

## 7. Separating the simple types further by actual admissible insertions

The preceding rank statement alone does not separate distinct simple old types. There is a further separation on this coset. At five it is complete. At three it leaves at most six possibilities, and at two at most two.

For a label satisfying (7), denote its stabilizer at the three old primes by \(I_2,I_3,I_5\) respectively. Use the following subgroups.
\[
 \begin{split}
      J_2&=K_1\subset I_2,\\
      J_5&=I_5,\\
      J_3&=
        \begin{cases}
        \{s\in I_3:s\bmod9\text{ is scalar}\},
                             &a_3-b_3\not\equiv0\bmod3,\\
        \{s\in I_3:s\bmod3\text{ is scalar}\},
                             &a_3-b_3\equiv0\bmod3.
        \end{cases}
 \end{split}                                                     \tag{14}
\]
In each case \(N_{c_\ell}\subset J_\ell\). We prove the genuine arithmetic implication
\[
       \operatorname{tr}_{H}(R(s)B_n R(G)P)=0
               \qquad(s\in J_2\times J_3\times J_5)             \tag{15}
\]
under exactly the original input for (1). The same assertion then applies to any group-algebra combination of these insertions. We do not deduce (15) from the vanishing of an unprojected total.

Move \(R(s)\) around the trace. This puts \(Gs\) in the old factor, since \(P\) commutes with the old changes. Discard the terms of nonmatching determinant by the component permutation. For the others the following reductions apply simultaneously.

**At five**, the stabilizer consists of matrices upper triangular modulo five, by the polynomial description of the centralizer of \(Z_5\). The product \(G_5s_5\) still has nonsquare determinant modulo five. Its two diagonal units are therefore distinct modulo five. It diagonalizes as in (3), with lower slope divisible by five and upper slope integral. In fact the equation for the lower slope is a contraction on \(5\mathbf Z_5\), and the one for the upper slope is a contraction on \(\mathbf Z_5\). The marking average in Section 2 gives either the unchanged marking or the factor \(-1/4\). The new diagonal has the original difference valuation zero and the original determinant.

**At three**, every member of \(I_3\) is upper triangular modulo \(27\) and is a polynomial in \(Z_3\) to that precision. In either case of (14), the two diagonal entries of \(s_3\) agree modulo nine. In the second case write its reduction as \(u+v'Z_3\). Scalar reduction modulo three forces \(3\mid v'\) because \(x_3\) is a unit, and \(3\mid a_3-b_3\) supplies the other factor of three. Hence the diagonal gap of \(G_3s_3\) still has valuation one, its lower-left entry is divisible by \(27\), and its upper-right entry is divisible by three. The notation \(G_3\) here means the three-coordinate of \(G\). Equation (3) gives an integral diagonalization with lower slope divisible by nine and upper slope integral. Indeed the lower fixed-point equation is a contraction on \(9\mathbf Z_3\), and the upper one on \(\mathbf Z_3\). The same old marking average is either zero, the original point operator, or \(-1/2\) times that operator. The new diagonal satisfies the original difference and determinant conditions.

**At two**, put \(T=G_2 s_2\). Both off-diagonal entries are even and the determinant is three modulo eight. Its diagonal units differ by exactly one power of two. If the lower-left entry is divisible by four, (3) gives an even lower slope and integral upper slope. The lower equation is a contraction on \(2\mathbf Z_2\) and the upper one on \(\mathbf Z_2\). The two terminal choices give the original point operator or its negative. The new diagonal retains the prescribed determinant. If the lower-left entry has valuation one, write \(a'\) for the upper-left entry and use
\[
                        h=1+(T-a'I).
\]
This matrix is the identity modulo two, commutes with \(T\) and has first column \((1,T_{21})^t\). Its inverse changes the original marked line to the other lift of its reduction modulo two. Conjugating the trace by this centralizing matrix thus negates the point operator by terminal newness. The trace is zero.

In every nonzero reduction just described the diagonal matrix is an actual permitted one in Section 1. Thus (15) follows from the same arithmetic test, together with the independent point identities. No new all-component CM assertion with a noninvariant original marking is needed.

## 8. The resulting bound on remaining old types

At five take the character projector for any character of \(I_5\) extending the selected congruence character. Exactly one simple \(G_m\)-type can contain that specified extension. To verify this directly, induce that one-dimensional representation to \(G_m\). The congruence-character spaces of the induced module form its separate coset lines, with distinct characters indexed by \(G_m/I_5\). Any nonzero submodule contains one of these lines and hence contains them all. The induced module is simple, and Frobenius reciprocity identifies every simple type containing the specified extension with that one.

The same argument at three applies after extending a given character of \(J_3\) to \(I_3\). For every character that actually occurs, its competing extensions differ by a character of \(I_3/J_3\). If \(a_3-b_3\) is a unit, the cyclic centralizer modulo nine is the split invertible diagonal group up to conjugacy. Its quotient by scalar units has order six. Indeed \(Z_3\) has two distinct diagonal eigenvalues modulo three and hence a diagonalizing basis modulo nine. If \(3\mid a_3-b_3\), the centralizer modulo three is the group of units in the algebra of dual numbers over \(\mathbf F_3\). Its quotient by scalar units has order three. The lifting argument of Section 5 gives the asserted quotients. Thus the projected character lies in at most six three-adic simple types, and at most three in the second case.

At two one can choose the central projector for a specified simple \(K_1\)-type that occurs on \(W_Z\), then the \(i\) or \(-i\) line projector of Section 4. The argument in Section 6 shows that \(W_Z\) itself is already simple under \(K_1\). Two extensions to \(I_2\) of the same such module differ by a character of \(I_2/K_1\), by Schur's lemma. There are at most two, and just one if \(a_2\ne b_2\). Inducing the stabilizer module gives a unique simple full group representation for each such extension, by the same decomposition into distinct congruence-character spaces. In this case the coset spaces have dimension two and simplicity within each follows from the stabilizer action.

All of the indicated projectors are in the product group algebra of (14). At two the central \(K_1\)-type projector commutes with the \(h_2\) projector. The congruence label is fixed by these groups. Consequently (15) grants the actual projected trace vanishing, with a single line in each remaining simple old type. There are at most
\[
                               2\cdot6\cdot1=12
\]
such old types for a fixed choice of these projectors.

This bound counts old representation types. It places no bound on the number of global Galois constituents, or on the number of copies of a fixed global constituent. Nor does it establish nonvanishing of a projected point operator on a global diagonal. No arithmetic vanishing with an arbitrary global Hecke projector is being inferred.

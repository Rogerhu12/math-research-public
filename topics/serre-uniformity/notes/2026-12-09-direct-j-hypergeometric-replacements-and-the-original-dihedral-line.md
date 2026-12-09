# Direct j-hypergeometric replacements and the original dihedral line

**Status: proved route boundary, not a new exclusion of an original exceptional prime.**

A proposed way to replace a surviving CM comparison is to attach a higher-dimensional hypergeometric representation directly to the original $J=j(E)$, remove ramification at the original positive contacts, and apply a theorem requiring an absolutely irreducible residual representation. For the following precisely specified family, this cannot produce a new representation of rank at least three with that property.

Put $t=1728/J$. Consider an irreducible hypergeometric local system attached to
$$
 \left[\vartheta^n-t\prod_{i=1}^n(\vartheta+\alpha_i)\right]f=0,
 \qquad \vartheta=t\frac d{dt},\qquad
 \alpha_i\in\mathbf Q\setminus\mathbf Z.                       \tag{1}
$$
Thus all lower parameters, including the usually suppressed one, equal one. Denote the local monodromies at $0,1,\infty$ by $M_0,M_1,M_\infty$. Suppose
$$
             M_\infty^3\text{ is scalar},\qquad
             M_1^2\text{ is scalar}.                          \tag{2}
$$
These are the required projective conditions for removing arbitrary contact orders divisible by three at $J=0$ and by two at $J=1728$ by rank-one twists. They are hypotheses on this proposed construction, not assertions that every contact of every original curve has those divisibilities.

Then $n\le3$. If $n=3$, its upper parameters modulo integers, as a multiset, are necessarily
$$
                  \{1/6,\ 1/2,\ 5/6\}.                       \tag{3}
$$
The corresponding geometric rank-three system is, up to a quadratic rank-one twist, the symmetric square of the original elliptic system over the $j$-line. At every original exceptional $p>37$, its residual specialization is absolutely reducible. In particular it cannot supply the irreducible rank-three residual input for a minimal-ramification compatible-system argument.

## 1. The rank and the unique rank-three parameters

We recall the relevant elementary content of the companion-matrix description. For an irreducible hypergeometric group, put $A=M_\infty$, $B=M_0^{-1}$ with peripheral generators ordered so that $M_1=A^{-1}B$. Then
$$
 \operatorname{rank}(B-A)=1,\quad
 \det(X-B)=(X-1)^n,\quad
 \det(X-A)=\prod_i(X-e^{2\pi i\alpha_i}).                       \tag{4}
$$
Moreover $A$ is cyclic. To see the last assertion, put $W=\ker(B-A)$ and choose a nonzero vector in $\bigcap_{i=0}^{n-2}A^{-i}W$, which has dimension at least one. Its first $n$ iterates under $A$ are independent: an earlier relation would give a nonzero proper $A$-invariant subspace contained in $W$, hence invariant under $B$, contrary to irreducibility. These iterates are a cyclic basis. This is the linear algebra in Levelt's description; the local exponents and the reflection statement giving (4) are Beukers–Heckman, *Monodromy for the hypergeometric function $\,{}_nF_{n-1}$*, Invent. Math. **95** (1989), 325–354, Proposition 2.10 and Theorem 3.5, pp. 330–332. [Original article](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf#page=6).

Write $A^3=cI$. The minimal polynomial of the cyclic matrix $A$ has degree $n$ and divides $X^3-c$. This proves $n\le3$, including the case of repeated upper parameters; repeated eigenvalues cannot evade the conclusion by replacing their finite monodromy by a nontrivial Jordan block.

For $n=3$, the characteristic polynomial of $A$ is $X^3-c$, and $\det A=c$. The matrix $M_1$ is a nonidentity reflection. Because it has eigenvalue one and its square is scalar, its square equals $I$. In characteristic zero it is diagonalizable, with eigenvalues $1,1,-1$, so $\det M_1=-1$. On the other hand (4) gives $\det M_1=1/c$. Therefore $c=-1$, and the eigenvalues of $A$ are the roots of $X^3+1$. This gives (3). Integer shifts of the upper parameters leave the irreducible monodromy representation unchanged.

## 2. The square is the whole local system

The rank-three operator in (3) is the symmetric-square operator of
$$
       \left[\vartheta^2-t(\vartheta+1/12)(\vartheta+5/12)\right]y=0.
                                                                    \tag{5}
$$
This is an identity of differential equations, not just an equality of one distinguished solution. For an equation $y''+P y'+Qy=0$, direct differentiation shows that each product of two solutions satisfies
$$
 z'''+3Pz''+(P'+4Q+2P^2)z'+(2Q'+4PQ)z=0.                     \tag{6}
$$
In (5),
$$
        P=\frac{1-3t/2}{t(1-t)},\qquad
        Q=-\frac{5}{144t(1-t)}.
$$
Substitution in (6) gives (1) with (3), after division by its leading coefficient. If $y_1,y_2$ are independent, their three products $y_1^2,y_1y_2,y_2^2$ are independent: a constant quadratic relation would force the nonconstant analytic ratio $y_1/y_2$ to take finitely many values. Thus they give the entire rank-three solution space. The normalized solution identity is the special case $a=1/12,b=5/12$ of Clausen's identity, [NIST DLMF, (16.12.2)](https://dlmf.nist.gov/16.12.E2).

For clarity, the relation with the original elliptic curve can also be read from monodromy matrices. With
$$
 T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
 \qquad S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
$$
the matrices $\operatorname{Sym}^2 T$ at the cusp and $-\operatorname{Sym}^2 S$ at the elliptic point of order two have respectively a single unipotent block of size three and eigenvalues $1,1,-1$. Their inverse product at the elliptic point of order three has cube $-I$ and characteristic polynomial $X^3+1$, since $(ST)^3=-I$ and $\operatorname{Sym}^2(-I)=I$. The representation is irreducible: $S,T$ generate the Zariski-dense modular group and its symmetric square is irreducible in characteristic zero. The companion uniqueness in §1 identifies this triple with (3). The extra minus signs at $1,\infty$ are the quadratic Kummer system of $1-t$.

Equivalently, an elliptic family with $j=1728/t$ has periods equal, up to an algebraic scalar factor, to the solutions of (5); squaring that factor produces precisely this quadratic system. This also gives the geometric étale identification by comparison. The explicit elliptic family and this comparison are written out in Hoffman–Li–Long–Tu, *Traces of Hecke Operators via Hypergeometric Character Sums*, arXiv:2408.02918v2 (2025), §3.2, pp. 18–19; the passage from geometric to arithmetic sheaves is discussed in §3.5. [Author version](https://arxiv.org/pdf/2408.02918#page=19).

No extra arithmetic irreducibility follows from a different normalization of the hypergeometric motive. Indeed two arithmetic realizations of this same geometrically absolutely irreducible system differ by a character of the base number field: the one-dimensional space of geometric intertwiners is stable under arithmetic Galois, and its action is the required character. This is just Schur's lemma applied to the geometric normal subgroup. Consequently any such normalization at a rational fiber has the form
$$
        \operatorname{Sym}^2 V_p(E)\otimes\chi                 \tag{7}
$$
for a rank-one character, after including the quadratic factor just described and using either dual convention for $V_p$. Two elliptic curves with the same rational $j\ne0,1728$ differ by a quadratic twist; that twist disappears in their symmetric squares.

## 3. The line at every actual exceptional specialization

Let $V=E[p]$ and let $\varepsilon_K$ be the actual quadratic character of its nonsplit Cartan normalizer. Over $\overline{\mathbf F}_p$ choose eigenvectors $e_1,e_2$ for the Cartan. Its normalizer preserves the line
$$
                   \ell=\langle e_1e_2\rangle
                         \subset\operatorname{Sym}^2V.        \tag{8}
$$
A diagonal matrix $\operatorname{diag}(a,b)$ acts on it by $ab$, its determinant. An antidiagonal matrix with entries $a,b$ also acts by $ab$, whereas its determinant is $-ab$. Thus the character of (8) is
$$
                      \det(V)\,\varepsilon_K.                \tag{9}
$$
The line is defined over the original finite field: scalar-field Frobenius interchanges the two Cartan eigenlines and hence preserves their product. In the dual cohomological convention (9) is replaced by its inverse, which has the same reducibility consequence.

Every character twist of (8) is still a nonzero proper stable line. The conclusion is also independent of the stable lattice chosen in the $p$-adic realization of (7): semisimplified reductions of two stable lattices are isomorphic, and the symmetric-square lattice already has the one-dimensional constituent (9). This proves absolute reducibility at the actual original exceptional $p$. Removing the line leaves a dihedral rank-two constituent, not an irreducible rank-three replacement.

This argument uses the actual normalizer of $E[p]$. It does not assume a characteristic-zero dihedral structure on the Tate module of the non-CM curve.

## 4. Exact boundary of the attempted import

Jaswal's 2026 preprint *The generalized Fermat equation $x^3+y^3=z^n$* uses the different upper parameters
$$
                       \{1/9,\ 4/9,\ 7/9\}.
$$
Their sum is $4/3$, so their monodromy at one has exceptional eigenvalue $e^{-2\pi i/3}$. Squaring that reflection is not scalar. Its order-three behavior is suited to a parameter $s=1+(w/u)^3$ and does not remove a general contact of even order at $J=1728$ under direct substitution. Altering the upper parameters to meet both projective conditions (2) gives exactly the symmetric square already treated above. [Preprint, §§1.3, 3, 5](https://manvirjaswal.github.io/papers/x3-y3-zn/jaswal-x3y3zn.pdf).

We have not used that preprint's main theorem or claimed that its entire proof has been verified. The theorem above only classifies the normalized hypergeometric systems (1) subject to (2). It does not rule out another rational parameter, additional singular fibers, a nonhypergeometric construction, or an argument that retains and controls more ramification. Such a construction would require its own map from the actual original curve and its own proof of the needed residual irreducibility. The absolute Serre uniformity gap is unchanged by this route boundary.

## Appendix: a rank-two bound for direct-$j$ abelian replacements

This is a boundary for the replacement construction, not an exclusion of an original exceptional prime. Unlike the normalized hypergeometric argument above, the lemma below does not assume rigidity, a companion matrix, regular unipotence, or a differential equation of hypergeometric type.

### 1. An elementary three-matrix inequality

Let $V$ be an $n$-dimensional vector space over an algebraically closed field of characteristic zero. Suppose $A,B,C\in\mathrm{GL}(V)$, $ABC=1$, act irreducibly. Write $z(A)=\dim\operatorname{Cent}_{\operatorname{End}(V)}(A)$, and similarly for $B,C$. Then

$$
                         z(A)+z(B)+z(C)\le n^2+2.                 \tag{A.1}

$$

Here is a linear-algebra proof, to fix the exact irreducibility input. Put $W=\operatorname{End}(V)$, and let $P,Q,R$ denote conjugation by $A,B,C$. Thus $PQR=1$. Consider

$$
 \mathcal D=\operatorname{im}(P-1)\oplus\operatorname{im}(Q-1)
                       \oplus\operatorname{im}(R-1)

$$
and the map

$$
 f:\mathcal D\longrightarrow W,\qquad
                (u,v,w)\longmapsto u+Pv+PQw.

$$
The trace pairing on $W$ is nondegenerate and invariant under conjugation. Its orthogonal complement to $\operatorname{im}f$ consists exactly of the endomorphisms fixed by $P,Q,R$. Indeed orthogonality to the three summands says successively that $Z$ is fixed by $P$, that $P^{-1}Z$ is fixed by $Q$, and that $(PQ)^{-1}Z$ is fixed by $R$. The first two conditions reduce these to simultaneous invariance. By irreducibility and Schur's lemma this space consists of the scalars. Consequently $\operatorname{rank}f=n^2-1$.

The map

$$
 d:W\longrightarrow\mathcal D,\qquad
 X\longmapsto((P-1)X,(Q-1)X,(R-1)X)

$$
has kernel the same one-dimensional scalar space, hence rank $n^2-1$. The telescoping identity $PQR=1$ gives $fd=0$. Therefore

$$
 \dim\mathcal D-(n^2-1)=\dim\ker f\ge n^2-1.

$$
Since $\dim\mathcal D=3n^2-z(A)-z(B)-z(C)$, this proves (A.1). It is the three-point End Euler/Scott inequality in a form requiring no cohomological citation. The equivalent Euler formula is also recalled in Guralnick–Harris–Katz, *Automorphic realization of residual Galois representations*, §4 ([authors' manuscript](https://web.math.princeton.edu/~nmk/combinedGHK9.pdf)).

### 2. The rank bound

**Lemma.** In addition to the hypotheses of §1, suppose

$$
            A^3\text{ is scalar},\qquad B^2\text{ is scalar},
       \qquad C=\gamma(1+N),\quad N^2=0,\quad \gamma\ne0.         \tag{A.2}

$$
Then $n\le2$.

The polynomial $X^3-a$, for the nonzero scalar $a$ in $A^3=aI$, is separable. Thus $A$ is semisimple with at most three eigenvalues. If their multiplicities are $a_1,a_2,a_3$, allowing zero multiplicities, then

$$
                       z(A)=\sum a_i^2\ge n^2/3.

$$
The same argument at $B$ gives $z(B)\ge n^2/2$. Write the Jordan type of $1+N$ as $2^r1^{n-2r}$, $0\le r\le n/2$. The elementary Jordan-block centralizer formula, obtained by adding $\min(s,t)$ for each ordered pair of block sizes, gives

$$
                          z(C)=(n-r)^2+r^2\ge n^2/2.

$$
Inserting these inequalities into (A.1) gives $4n^2/3\le n^2+2$, or $n^2\le6$. This proves the lemma.

For a geometric irreducible constituent of $H^1$ of an abelian family, the square-zero unipotent condition in (A.2) follows whenever the cusp monodromy has a **single scalar semisimple part**. The semistable monodromy theorem gives $(T^e-1)^2=0$ after a finite base change; in characteristic zero a power of a Jordan block retains its size, so all unipotent blocks already have size at most two. The published input is [SGA 7 I, Exposé IX, Proposition 3.5, Corollary 3.5.2 and the semistable reduction theorem 3.6](https://grothendiecksga.com/read/sga7/fr/9-3.html); (3.5.3) is exactly the square-zero assertion. The condition is inherited by subquotients.

Apply the lemma to the local monodromies on

$$
             U=\mathbf P^1_{\overline{\mathbf Q}}
                              \setminus\{0,1728,\infty\}.

$$
Thus any geometrically irreducible $H^1$-constituent satisfying the projective cubic and quadratic contact conditions at $0,1728$, and the single-scalar cusp condition, has rank at most two. In particular increasing the genus of a proposed auxiliary Jacobian does not produce a higher-rank geometrically irreducible replacement while keeping these three conditions.

### 3. What rank two means, geometrically

Suppose $n=2$. None of $A,B,C$ can be scalar: if one were scalar, the other two would commute, giving a common eigenline. Consequently $A$ has projective order three, $B$ projective order two, and $C$ is a nontrivial projective unipotent.

There is exactly one simultaneous projective conjugacy class of such irreducible triples with $ABC=1$. To check this directly, multiply $A,B$ by scalars and choose a basis so that

$$
 \operatorname{tr}A=-1,\quad\det A=1,\qquad B=\operatorname{diag}(1,-1).

$$
The two eigenvalues of $A$ are the distinct primitive cube roots. If
$A=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$, the condition that $AB$ have a repeated eigenvalue gives

$$
       (a-d)^2=4\det(AB)=-4,\quad a+d=-1,\quad bc=1/4.

$$
For either choice $a-d=\pm2i$, diagonal conjugation makes $b=1$, $c=1/4$. Interchanging the two eigenlines of $B$ exchanges the two choices, replacing $B$ by $-B$, which is the same projective element. This proves uniqueness.

The projective monodromy of the universal elliptic curve is one such triple. One may use the actual elliptic family over $U$

$$
       \mathcal E_j:\quad y^2=x^3-\frac{3j}{j-1728}x
                                      -\frac{2j}{j-1728}.

$$
Its $j$-invariant is $j$; the local projective monodromies have orders three and two at $0,1728$, and are nontrivial unipotent at infinity. Equivalently the standard modular generators
$\left(\begin{smallmatrix}0&-1\\1&1\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$
give this projective triple.

After conjugation, any other rank-two geometric representation in the lemma consequently has the form

$$
                       \mathcal V\simeq H^1(\mathcal E_j)\otimes\chi
                                      \quad\text{geometrically}.            \tag{A.3}

$$
Indeed projective equality makes the matrix quotient at every group element scalar; these quotients form a character $\chi$. If the local system has quasi-unipotent local monodromy, as $H^1$ does, each of the three generating local loops has root-of-unity image under $\chi$. Since the geometric three-punctured fundamental group is generated by two such loops, $\chi$ has finite image. Without quasi-unipotence, the scalar character in (A.3) need not be finite.

This statement concerns the **geometric** fundamental group. It does not assert that an arithmetic constituent over $\mathbf Q$ has dimension two, that its constant-field multiplicity space is trivial, or that its constant-field character is finite. After a finite cover killing the geometric character and an extension of constants needed to define the data, a rank-two arithmetic comparison can still differ by a character of the constant-field Galois group. Finiteness of that character requires an additional arithmetic argument; for example, equality of the two determinant characters would make its square trivial. No such determinant identification is being silently imposed here.

### 4. The precise limitation

The lemma does **not** cover cusp monodromy whose semisimple part has several distinct eigenvalues. In that case $z(C)\ge n^2/2$ need not hold: its Jordan blocks must be grouped by eigenvalue, and the preceding bound can decrease. Nor does it cover extra punctures, a ramified parameter cover with additional preimages of the distinguished values, or higher-weight cohomology with unipotent blocks of size greater than two.

These exclusions matter arithmetically. For example, on a cube-$J$ branch a rational cube-root parameter changes the marked base curve and its punctures. Such a construction must be analyzed on that actual base; it is not excluded by the direct-$j$, three-point lemma. Likewise a non-scalar finite cusp part can disappear at particular original pole orders only after proving the required divisibility for those orders. The conclusion here is a precise boundary for a direct weight-one replacement, not the nonexistence of all auxiliary abelian families and not a new bound for an original Serre prime.


## 补充：在同一个原参数曲线上更换椭圆族的范围

以下为完整失败路线边界，不计新原素数排除。它分别固定原单极点 Mordell 源与变化二分域的三尖点参数线，并保留所有算术及几何二扭。root 直接核读 Shioda–Schütt 原稿 §§2–4 的模型、唯一奇纤维和三个额外几何二扭；下文 Riemann–Hurwitz、六字母 monodromy、扭函数及原点专门化均自足证明。

## Appendix: an elliptic replacement over the original one-pole Mordell curve

This is a boundary for one proposed replacement of the original elliptic curve. It is not an exclusion of an original exceptional prime.

Let $k$ be a field of characteristic zero and let $C/k$ be a smooth projective genus-one curve with a specified $k$-point $O$. Suppose that an elliptic curve $\mathcal F/k(C)$ has nonconstant $j$-invariant and has good reduction at every geometric point of $C-\{O\}$. Then $C_{\bar k}$ has $j$-invariant zero. On a short model

$$
             C:\quad y^2=x^3+b,\qquad b\ne0,

$$
with origin $O$, its $j$-map is necessarily

$$
             j(\mathcal F)=-\frac{1728x^3}{b}.                 \tag{A1}

$$
In particular, on the actual invariant curve

$$
 C_\Delta:\ y^2=x^3-1728\Delta,\qquad
 R=(c_4,c_6),\qquad c_4^3-c_6^2=1728\Delta,

$$
it is the original map $x^3/\Delta$. The conclusion concerns a family over the whole original pointed curve; it does not assume that the point $R$ is integral.

## A1. The degree and all ramification indices

Work first over $\bar k$, and embed a field of definition into $\mathbf C$ when using covering monodromy below. Set $f=j(\mathcal F)$ and $d=\deg f$. Good reduction off $O$ makes $f$ regular there. Since $f$ is nonconstant, its unique pole is $O$, of order $d$.

At a zero of $f$, a good integral minimal equation gives
$f=c_4^3/\Delta_{\mathcal F}$ with $\Delta_{\mathcal F}$ a unit. Its zero order is a positive multiple of three. Likewise every zero of $f-1728=c_6^2/\Delta_{\mathcal F}$ has positive even order. Neither fiber contains $O$. Therefore $3\mid d$, $2\mid d$, and the numbers of distinct points in these two fibers are at most $d/3$ and $d/2$.

Riemann--Hurwitz for $f:C\to\mathbf P^1$ says that the total ramification is $2d$. The three fibers over $0,1728,\infty$ already contribute at least

$$
       (d-d/3)+(d-d/2)+(d-1)=\frac{13d}{6}-1.

$$
Consequently $d\le6$. Since $6\mid d$, we have $d=6$, equality in each estimate, and no ramification elsewhere. The three cycle partitions are exactly

$$
                       (3,3),\quad(2,2,2),\quad(6).           \tag{A2}

$$

This is a function-field argument. It has introduced no statement about the sizes of finite residue characteristics or about the height of a specialization.

## A2. A six-letter verification of the unique map

Let $A,B$ be the branch permutations above $0,1728$. Normalize
$A=(1\,2\,3)(4\,5\,6)$; $B$ is a matching of the six letters, and $AB$ is a six-cycle.

No pair of $B$ can lie inside one of the three-cycles of $A$: such a pair gives a fixed point of $AB$ (one of its endpoints is mapped to its predecessor by $B$). Thus $B$ matches the first three-cycle to the second. A bijection between two oriented three-cycles either preserves their cyclic orders or reverses them. In the reversing case $BAB=A^{-1}$, so $(AB)^2=1$, contrary to (A2). In the preserving case $A$ and $B$ commute. Hence the transitive monodromy group is the regular group
$\langle A,B\rangle\simeq C_6$.

It follows that the degree-six map is a cyclic Galois cover. Its deck group fixes $O$, the unique point above infinity. An elliptic curve in characteristic zero with a pointed automorphism of order six has a short equation $y^2=x^3+b$. Indeed a pointed automorphism of a short equation is
$(x,y)\mapsto(u^2x,u^3y)$; an element of order six forces its coefficient of $x$ to vanish. The invariant field of the order-six group is $\bar k(x^3)$. Thus $f$, which also has degree six, is a fractional linear function of $x^3$. Its unique pole at $O$ makes that function affine.

The points with ramification index three have $x=0$, so the affine function takes zero to zero. The points with ramification index two have $y=0$, hence $x^3=-b$, and they map to $1728$. This proves (A1). In particular it proves uniqueness on the specified pointed curve, not just uniqueness after changing the source curve.

If the pointed curve and the family are over $k$, the equality of functions just obtained descends to $k$. Any short model of the pointed curve over $k$ has its linear coefficient zero. No arithmetic assertion about a chosen sixth root of $b$ is needed.

## A3. The residual representation is the original one up to a quadratic twist

On $C:y^2=x^3+b$ consider

$$
       \mathcal E_0:\quad v^2=u^3-27xu-54y.                    \tag{A3}

$$
Its discriminant is $-2^6 3^9 b$, a nonzero constant, and its $j$-invariant is the right side of (A1). Thus it has good reduction at every geometric point off $O$.

Since the common $j$-invariant is nonconstant, it is neither $0$ nor $1728$ in $k(C)$. The usual classification of twists consequently gives

$$
                    \mathcal F\simeq\mathcal E_0^{(D)}
          \quad\text{for some }D\in k(C)^\times/k(C)^{\times2}. \tag{A4}

$$
This twist need not be a constant twist. At any geometric point away from $O$, both curves have good reduction. An odd valuation of $D$ would give a ramified quadratic twist of a good elliptic curve, hence nontrivial inertia $-1$ on its characteristic-zero Tate module and bad reduction. Therefore every such valuation of $D$ is even. The degree-zero condition on the principal divisor of $D$ makes its valuation at $O$ even as well.

Thus the geometric quadratic twisting cover is etale over the complete curve $C_{\bar k}$. There are four such geometric classes, including the trivial one, corresponding to $C[2]$; the nontrivial three must not be discarded. Over $k$ there can also be arithmetic twisting data. We assert neither that the twist is constant nor that its arithmetic character is preassigned.

For $C=C_\Delta$, (A3) has invariants
$6^4x,6^6y,6^{12}\Delta$. At the actual point $R=(c_4,c_6)$, it is therefore rationally isomorphic to the original $E$, after the usual change from a rational Weierstrass equation to a short one. For every specialization at which the two generic twists are represented by smooth fibers, and every odd prime $p$,

$$
          \mathcal F_R[p]\simeq E[p]\otimes\chi_R              \tag{A5}

$$
for the specialized quadratic twisting character $\chi_R$. Hence their projective representations are identical. In particular the original nonsplit-normalizer condition is preserved. Restriction to the original rotation field retains the same pair of projective characters. This family replacement has not supplied a projectively independent residual representation.

The same conclusion applies after a fixed extension of the ground number field: it is a geometric uniqueness statement followed by the genuine arithmetic twist (A4), not a choice of new mod-$p$ phase.

## A4. Exact scope and the classical model

The model (A3) is classical. Shioda--Schutt, *An interesting elliptic surface over an elliptic curve*, Proceedings of the Japan Academy, Series A **83** (2007), 40--45, Sections 2--4, exhibit it on $y^2=x^3-12^3$, with one fiber of type $I_6^*$, and explicitly retain the three extra twists arising from the base's two-torsion. The primary text is [arXiv:math/0611103](https://arxiv.org/pdf/math/0611103); the published DOI is [10.3792/pjaa.83.40](https://doi.org/10.3792/pjaa.83.40). Sections A1--A3 above supply the required uniqueness and specialization argument directly; they do not invoke a new classification theorem.

The hypothesis is good reduction of the generic family away from the single original pole. It is not automatic merely because one specialization happens to have controlled conductor. The argument does not cover:

* a family with additional bad points, whose specialization valuations would need separate control;
* a nontrivial cover of the base with several points above $O$, including the full level-six curve;
* higher-dimensional abelian fibers, or higher-weight motives;
* an isotrivial family;
* an auxiliary family defined only after a moving extension rather than over this fixed pointed source.

In particular, the elementary Riemann--Hurwitz computation does not prove the needed valuation control at any added bad point. Conversely, using a different elliptic formula on the same original Mordell curve while retaining good reduction everywhere off its sole pole cannot by itself avoid the original projective mod-$p$ representation. This is a completed route audit, with no change to the original uniformity gaps.


## A5. The same obstruction on the moving cubic two-division parameter line

There is also a genus-zero version which does not require a fixed Mordell target or a cube $J$.

Let $C=\mathbf P^1_k$, and let $S$ be a reduced divisor of three geometric points forming one Galois orbit over $k$. If a nonisotrivial elliptic curve $\mathcal F/k(C)$ has good reduction off $S$, its $j$-map is the unique Legendre $j$-map with cusp set $S$. In particular, it is the original $j$-map on the parameter line of elliptic curves with one specified irreducible two-division module. Any other such family has the same projective residual representations at its genuine specializations.

Here is the complete verification. All poles of $f=j(\mathcal F)$ lie in $S$. Transitivity and the nonconstancy of $f$ show that all three occur and that their orders are equal. The fibers over $0$ and $1728$, being disjoint from $S$, again have ramification orders divisible by three and by two. Thus $6\mid d=\deg f$. The total ramification for a map from a genus-zero curve is $2d-2$, while the three specified fibers contribute at least

$$
              (d-d/3)+(d-d/2)+(d-3)=13d/6-3.

$$
It follows that $d\le6$, hence $d=6$. All the inequalities are equalities. The branch partitions are

$$
                         (3,3),\quad(2,2,2),\quad(2,2,2).     \tag{A6}

$$
The six-letter argument from A2 applies with $AB$ now of type $(2,2,2)$. Again $B$ has no pair inside a three-cycle of $A$, because that would give a fixed point of $AB$. It must now reverse the orientations of the two three-cycles: the preserving case gives a six-cycle. Thus
$BAB=A^{-1}$, and the monodromy is the regular group $S_3$.

The map is therefore the quotient by an $S_3$ subgroup of $\operatorname{Aut}(\mathbf P^1_{\bar k})$. This group permutes the three poles faithfully, so it is exactly the full group of fractional linear transformations preserving their unordered set. Choose a coordinate $\lambda$ taking those three poles to $0,1,\infty$. The invariant field is generated by

$$
          j_{\mathrm{Leg}}(\lambda)=
            \frac{256(\lambda^2-\lambda+1)^3}
                        {\lambda^2(1-\lambda)^2}.

$$
Both this function and $f$ have degree six. Hence $f$ is a fractional linear function of $j_{\mathrm{Leg}}$. The pole fiber and the distinct ramification indices three and two force that fractional linear function to fix $\infty,0,1728$, respectively. It is the identity. Permuting the three choices of cusp coordinate leaves $j_{\mathrm{Leg}}$ unchanged, so this is uniqueness on the specified parameter line, and the resulting function descends to $k$.

For explicit connection with the original input, take any irreducible separable cubic over $k$, translate its generator so that its roots satisfy
$\theta_1+\theta_2+\theta_3=0$, and use the three abscissas

$$
                         r_i(s)=\theta_i-s\theta_i^2.

$$
Their differences are

$$
                   r_i(s)-r_j(s)
                     =(\theta_i-\theta_j)(1+s\theta_k).

$$
After a common translation to make the sum of the abscissas zero, these define an elliptic curve $\mathcal E/k(s)$ with the prescribed two-division module. Its $c_4,c_6$ have degrees at most two and three, and its discriminant is a nonzero constant times

$$
                       q(s)^2,\qquad
                       q(s)=\prod_i(1+s\theta_i).

$$
The three roots of $q$ are distinct and Galois-transitive; the irreducibility also ensures that none of the $\theta_i$ is zero. At each such root precisely two abscissas coincide, so the fiber has type $I_2$. At infinity this equation has potentially good reduction: the abscissas after dividing by $s$ have distinct limits $-\theta_i^2$. They are distinct because
$\theta_i=-\theta_j$ would force the third root to be zero. The quadratic twist $\mathcal E^{(q)}$ has good reduction at infinity and type $I_2^*$ at the three roots of $q$. One can see this without a fiber table by multiplying $c_4,c_6,\Delta$ by $q^2,q^3,q^6$: their degrees become at most $8,12,24$, with degree $24$ and nonzero leading coefficient for the discriminant. Thus the model with fundamental line bundle $\mathcal O(2)$ is good at infinity; away from the roots of $q$ it is a unit twist of a good model.

This gives an actual family good off $S$, so the uniqueness assertion is not about an empty family class. Its $j$-map is also the $j$-map of $\mathcal E$. An arbitrary elliptic curve over $k$ with this two-division algebra arises, up to a common affine change of the three abscissas and a quadratic twist, from a point of this parameter line: an abscissa generator in the cubic field has the form
$a+b\theta+c\theta^2$, and the common translation and scale leave the ratio $[b:c]$. The displayed chart has $b\ne0$, and $b=0$ is its point at infinity.

For completeness, there is no overlooked geometric twisting freedom between two families already good off the same transitive $S$. Their quadratic twisting function has even order at every point outside $S$. Its three orders at $S$ have the same parity by Galois invariance. If this parity were odd, the degree of its principal divisor would be odd, a contradiction. Thus its divisor is everywhere even. On $\mathbf P^1$ the half divisor is a principal divisor defined over $k$, because $\operatorname{Pic}^0(\mathbf P^1_k)=0$. After division by its square the twisting function is in $k^\times$. The two good-off-$S$ families therefore differ only by a constant quadratic twist. The original chart $\mathcal E$ itself need not be good at infinity; its explicit twist by $q$ above accounts for this and must be retained. At an individual actual specialization the comparison with the original curve is still a genuine quadratic twist, so their projective $p$-torsion representations agree.

This second version covers arbitrary moving irreducible cubic two-division fields. Its restriction is the same geometric one as before: all bad points of the generic auxiliary elliptic family must be among the original cusps. It supplies no conductor control for an additional bad point, no conclusion for a single exceptional specialization of such a family, and no restriction on higher-dimensional or higher-weight replacements. It is therefore another route audit, not an original-prime consumer.

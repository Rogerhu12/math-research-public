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

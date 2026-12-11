# R1924 — The full-degree ramified trace, its local cocycle and exclusion of every distinct principal series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-full-degree-ramified-trace-its-local-cocycle-and-exclusion-of-every-distinct-principal-series.md)。以下保留全部证明正文。

# The full-degree ramified trace, its local cocycle and exclusion of every distinct principal series

Use $N=24300$, $E:y^2=x^3+225$, and $Y$ as in [the complete positive moments](../notes/2026-12-11-prescribed-complete-positive-moments-along-an-isolated-horizontal-path.md). Let $p>11$ be a prime outside the fixed descent exceptions and $k=\overline{\mathbf F}_p$. Take distinct good primes $q,w$ prime to $p$ with
$$
       q\equiv-1\bmod120p,\qquad w\equiv-1\bmod 4Np .
$$
One can take $p\parallel q+1$ for the first-layer application. At $w$ use the actual scale
$$
           f(x)=[(w+1)/p](Y(x)+\pi_wY(x))\in E(\mathbf F_w)[p]
                                                     \simeq\mathbf F_p .
$$
The basic identity for the list at a fixed marked source is
$$
                           \sum_L f(x/L)=0                           \tag{1}
$$
by $a_q(E)=0$, with all $q$ lines $L$ included. We use multiplicative characters with values in $k^\times$ and a fixed nonzero additive logarithm
$$
                 \ell:\mathbf F_{q^2}^{\times}/\mathbf F_q^\times
                                                  \longrightarrow k .
$$

We give a trace on the supersingular graph with additional level, using the full degree of an endomorphism of trace possibly nonzero. Its indices are prime to $2Nwq$. One choice at index one gives exactly the original discriminant $-w$ total up to a fixed unit. At every index the contribution of **each distinct-character principal series of $\mathrm{GL}_2(\mathbf F_q)$** vanishes individually. We also give the exact local cohomology test for any representation using the action of a cyclic Sylow subgroup. The local test by itself does not assert nonvanishing of the global trace.

## 1. The angular operator and an exact local criterion

Let $G=\mathrm{GL}_2(\mathbf F_q)$ and $T=\mathbf F_{q^2}^\times$ in its multiplication action. Fix $\xi\in T\setminus\mathbf F_q^\times$, denote its conjugacy class by $\mathcal C$, and set $d=\mathrm N\xi$. For $g\in\mathcal C$ transport two lines $U,V$ to $\mathbf F_{q^2}$ by an isomorphism carrying $g$ to multiplication by $\xi$. Write
$$
                  \ell_g(U/V)=\ell(u/v)
$$
using any two nonzero representatives of the transported lines. This is well defined since the centralizer is $T$. For any finite dimensional representation $\rho$ over $k$ set
$$
           R_\rho(U,V)=\sum_{g\in\mathcal C}
                                \ell_g(U/V)\rho(g).                 \tag{2}
$$
This is additive on successive pairs and equivariant under simultaneous transport and conjugation. In particular $b_\rho(h)=R_\rho(hU,U)$ is a one-cocycle in the conjugation module $\operatorname{End}_k\rho$.

Write $T=S\times T'$ for its $p$ and prime-to-$p$ parts. For a $T'$ character $\theta$ record the Jordan block lengths of a generator $s$ of $S$ on the $\theta$ space of $\rho$. Extend $\theta$ trivially on $S$. Then
$$
 \boxed{\quad [b_\rho]\ne0
       \ \Longleftrightarrow\
       \text{some }\theta\text{ with }\theta(\xi)\ne\theta(\xi^q)
       \text{ has a block of length prime to }p .\quad}              \tag{3}
$$
For a linear combination over different choices of $\xi$ with the same torus and logarithm, use the corresponding linear combination of $\theta(\xi)-\theta(\xi^q)$ in (3). If every endomorphism commuting with the line stabilizer is scalar, then (3) also tests whether (2) is nonzero for some pair. Indeed a coboundary primitive must commute with that stabilizer, and a scalar primitive gives zero.

To prove (3), $S$ is Sylow in $G$ so restriction detects the class, by restriction and corestriction since the index is a unit. On the cyclic subgroup the class vanishes precisely when $b_\rho(s)$ belongs to the image of conjugation by $s$ minus the identity. By the perfect matrix trace pairing this means that it pairs to zero with all $D\in\operatorname{End}_S\rho$. For each such $D$ we have
$$
       \operatorname{tr}(D b_\rho(s))
          =\ell(s)\operatorname{tr}\big(D(\rho(\xi)-\rho(\xi^q))\big).
                                                                    \tag{4}
$$
Indeed every element of $\mathcal C$ outside $T$ has full conjugacy orbit under $S$, since every nonidentity element of $S$ has centralizer $T$. The traces against $D$ are constant on that orbit. Its logarithm sum telescopes, being the sum of $\ell_g(s^{1-j}U/s^{-j}U)$ for $j$ modulo $|S|$. The two surviving torus elements have opposite orientations, giving (4).

Split into individual Jordan blocks inside the $T'$ spaces. Only the diagonal blocks of $D$ enter the right side. Each is a polynomial in the block of $s$. The trace of the product on a block of length $r$ equals $r$ times the constant of that polynomial in $s-1$ times $\theta(\xi)-\theta(\xi^q)$. Conversely any one block projection is available as $D$. This proves (3).

For example the simple quotient of the sum-zero line module by constants has zero operator (2). On the line permutation module $T$ acts through the regular module of $T/\mathbf F_q^\times$. In passing to that quotient only the trivial $T'$ character changes, and all other blocks have the full length $|S|$. The line stabilizer has scalar commutant on the quotient: the nontrivial additive characters on the affine line each occur once and the dilations permute them transitively.

## 2. Full endomorphism degrees and the graph trace

Let $\mathcal V$ be the $k$ space on isomorphism classes $[X,e,h]$ of supersingular curves in characteristic $w$ with a full basis $e$ at $2N$ and a full basis $h$ at $q$. Use all Weil pairings. The old marking $C_e$ is generated by twice the first vector of $e$. Let $\rho(g)$ act on basis symbols by $h\mapsto hg^{-1}$ and $A_0$ by $e\mapsto e d_0^{-1}$, where
$$
                   d_0=\operatorname{diag}(1,-1)\bmod 2N .
$$
Write $F$ for relative Frobenius with transported bases and $T_m$ for the full Hecke correspondence on these symbols, summing over all kernels of size $m$, with $(m,2Nwq)=1$. These operators commute with the $G$ action. Put $W=A_0 F T_m$.

For every old marked vertex $x$ choose any one $q$ line $V_x$, transported to representatives of $x$. This makes sense because the old marked automorphisms are just the signs. Let $U,V$ be distinct fixed lines in the reference plane. Define diagonal operators
$$
      D_U[X,e,h]= f((X,C_e)/hU)[X,e,h],
   \qquad J_V[X,e,h]=\mathbf1_{hV=V_{(X,C_e)}}[X,e,h].
$$
Write $c_0=|\operatorname{Cent}_{\mathrm{GL}_2(\mathbf Z/2N)}(d_0)|$, a unit modulo $p$ since $N$ has prime factors $2,3,5$ only. The desired trace is
$$
             \mathcal T(m,\xi)=
                \frac{2}{c_0(q-1)^2}
                     \operatorname{tr}_{\mathcal V}
                              (R_\rho(U,V) W J_V D_U).               \tag{5}
$$
There is no division by $q+1$.

Here is its intrinsic expansion. For each old marked vertex $x$ take all geometric endomorphisms $\alpha$ of degree $wm$ such that there is a basis $e$ inducing its marking with $\alpha e=e d_0$, and the action of $\alpha$ on the $q$ torsion lies in $\mathcal C$. Then
$$
           \mathcal T(m,\xi)
             =\sum_{x,\alpha}\sum_{L\subset x[q]}
                      \ell_{\alpha}(L/V_x) f(x/L).                   \tag{6}
$$
Indeed the degree-$w$ part of any such endomorphism is relative Frobenius since the curve is supersingular. The factorization through the prime-to-$w$ kernel of order $m$ and then Frobenius accounts for the closed path in (5). The closing isomorphism is unique for fixed bases because the full old level has no automorphisms. The old bases for a given $\alpha$ are a centralizer torsor, and each gives the same marking since the centralizer has lower-left entry zero modulo $N$. For $L\ne V_x$ there are $(q-1)^2$ choices of $h$ carrying $U,V$ to $L,V_x$. The class element in (2) is then forced. The simultaneous sign on both bases is the only remaining marked identification, giving the factor two in (5). The omitted line has zero weight. This proves (6) and independence of $V_x$ by (1).

To relate (6) to the discriminant tests put $n=\operatorname{tr}(\alpha)/2$, $\beta=\alpha-n$, and $B=wm-n^2$. One has $Nw\mid n$: the old basis gives the divisibility by $N$ and reduction of the local division algebra at $w$ gives trace divisible by $w$ for norm of valuation one. Thus
$$
          \beta^2=-B,\quad B>0,\quad w\parallel B,\quad
          B\equiv-1\bmod 2N,\quad
                     (\beta-1)/2\in\operatorname{End}_N(x).
$$
In particular the order generated by $(1+\beta)/2$ has discriminant $-B$, split at $2,3,5$. At $q$ it is inert by the class condition, with the orientation given by $\xi-n$. At a fixed trace, any enlargement to the actual optimally embedded order is prime to these places and to $w$ in its index. The old condition selects exactly the marking summand with scalar $1$ for $\alpha$ modulo $2N$ on the corresponding full split line. Indeed in a split basis the two roots of $\alpha$ differ by twice a unit at two and by a unit at the odd old primes. A basis as above forces the first vector into the plus summand modulo $N$ and the eigenvalues to be $1,-1$ modulo $2N$ in the specified order. Conversely a split basis gives the required bases whenever the two eigenvalues have these residues and the marking is that summand.

Consequently, grouping by $n$, order and marking gives complete CM orbits in the ramified lifting description of [the positive-projection test](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md). The conditions on the eigenvalues are constant on each such orbit. The angular logarithm is the original one since adding $n$ preserves the eigenlines and the same oriented quadratic algebra acts. Thus under the vanishing hypothesis for the original ramified first moments, (6) is zero at every $m,\xi$. In particular at $m=1$ the inequality $|n|<\sqrt w$ gives $n=0$ and the discriminant is $-w$. If $-w$ is nonsquare at $q$ and $\xi^2=-w$ there, the maximal order case gives exactly the single marking of the isolation theorem, with no other discriminants. Here the extra factor of two in $w\equiv-1\bmod 4N$ ensures that the square root congruent to one modulo four is one modulo eight, as required at the full old basis level.

## 3. The angular operator on distinct principal series

Write $B_U$ for the stabilizer of a line. For this section use a principal series $\sigma$ induced from distinct characters $\chi_1,\chi_2$ of $\mathbf F_q^\times$, with $\chi_1$ acting on the line and $\chi_2$ on the quotient. This is a simple projective representation over $k$. Indeed the Borel order is prime to $p$, so the induction is projective. Its endomorphism space has dimension one by the two double cosets, the nonidentity intertwining term being zero since the characters differ. An indecomposable projective over the symmetric group algebra has its simple head isomorphic to its socle. If it were nonsimple, the head-to-socle map would give a nonscalar endomorphism. Thus this is a simple direct block. Denote its central projection by $e_\sigma$.

Set $\eta=\chi_1/\chi_2$. For each $U$ let $P_\chi^U,P_{\chi'}^U$ be the character projections for $B_U$ on the two characters with orders of the factors $(\chi_1,\chi_2)$ and $(\chi_2,\chi_1)$. They are the usual idempotents averaging over the Borel with inverse character. As operators on any $G$ module they are supported on this same block, by the induction description. Put
$$
          Z_\eta(\xi)=\sum_{u\in\mathbf F_q^\times}
                                  \eta(u)\ell(u+\xi).
$$
We claim the following identity on $\mathcal V$:
$$
 \begin{split}
 e_\sigma R_\rho(U,V)&=\chi_2(d)Z_\eta(\xi)(H_U-H_V),\\
      H_U&=\eta(-1)(P_\chi^U+qP_{\chi'}^U-e_\sigma).
 \end{split}                                                        \tag{7}
$$

To prove it, restrict to the simple block and model $\sigma$ by basis symbols $[x]$ for nonzero vectors modulo $[a x]=\eta(a)[x]$, with action $[x]\mapsto\chi_2(\det g)[gx]$. For distinct vector lines $x,y$, the elements of $\mathcal C$ carrying $x$ into $y$ are given by
$$
           gx=u y,\qquad gy=-(d/u)x+\operatorname{Tr}(\xi)y,
                              \qquad u\in\mathbf F_q^\times .
$$
Here $x,y$ also denote the chosen vectors. Torus coordinates in this basis send $x,y$ to $1,\xi/u$. For a line represented by $A x+B y$, summing $\eta(u)\ell(A+B\xi/u)$ gives zero if $A B=0$ and gives $\eta(B/A)Z_\eta(\xi)$ otherwise, by a change of variable. There are no diagonal coefficients. For $U$ the infinite line use representatives $(z,1)$ for affine lines. For two distinct affine lines the ratio $B/A$ for $U$ is $-1$. Thus the matrix for the $U$ term after extracting the common factors has zero first row and column and is $\eta(-1)$ times the all-ones matrix minus the identity on affine lines. The first line is the $\chi$ subspace and the affine sum is the $\chi'$ subspace. This gives $H_U$ in (7), and the same computation or change of basis gives it at every $U$.

The local scalar in (7) is not identically zero as $\xi$ varies. For fixed $\xi_0$ outside the ground field the values $Z_\eta(\xi_0+r)$ are an additive convolution of a nontrivial multiplicative character extended by zero with the function $r\mapsto\ell(\xi_0+r)$. The latter is nonconstant, since these represent all projective lines except the rational one, which has logarithm zero. The character has nonzero Fourier transform at every nonzero additive frequency by the Gauss sum product $\eta(-1)q$, a unit in $k$. Thus some value is nonzero.

## 4. Cancellation in the actual trace

For any equivariant family $H_U$ commuting with $W$ we have
$$
         \operatorname{tr}\big((H_U-H_V)W J_VD_U\big)
                              =q^{-1}\operatorname{tr}(H_U W D_U) .  \tag{8}
$$
Indeed conjugate the first term by $B_U$, which permutes the other $q$ lines transitively. The average of $J_V$ is $(1-J_U)/q$. In the second term conjugate by $B_V$, and the average of $D_U$ is $-D_V/q$ by (1). Conjugating this term to $U$ cancels the part with $J_U$. The identity never averages over all $q+1$ lines.

In (8) the $e_\sigma$ term of (7) has zero trace. The diagonal entries of $e_\sigma W$ are constant as the basis $h$ ranges over all choices above one old basis. The sum of the corresponding $D_U$ values is zero by (1). For the remaining terms use $q=-1$ in $k$. The difference $P_\chi^U-P_{\chi'}^U$ restricts the closed paths to those for which $\alpha$ preserves the transported $q$ line $L$. It gives, up to the common counting factor, the sum
$$
      \sum_{x,\alpha,L:\,\alpha L=L}
                      \Delta(a_L,d_L)\,f(x/L),                      \tag{9}
$$
where the old basis condition and degree are as before, the class condition at $q$ is dropped, and $a_L,d_L$ are the two actions of $\alpha$ on $L$ and the quotient. Here
$$
        \Delta(a,d)=\chi_1(a)^{-1}\chi_2(d)^{-1}
                              -\chi_2(a)^{-1}\chi_1(d)^{-1}.
$$
Indeed the $q$ bases carrying $U$ to $L$ number $|B_U|$, canceled by the projector denominator, with the old centralizer and simultaneous sign counted as in Section 2.

Pass to the dual marked edge. On $x/L$ the descended endomorphism $\alpha'$ has the same degree and old basis condition since the degree of the quotient is prime to $2N$. Its dual kernel line $L'$ has eigenvalue $d_L$ and the quotient eigenvalue is $a_L$, as seen by mapping the original $q$ torsion to the dual kernel. The change is bijective by duality. Hence (9) equals
$$
                        -\sum_{x,\alpha} f(x)
                                   \sum_{L:\,\alpha L=L}
                                           \Delta(a_L,d_L)=0 .
$$
For distinct split eigenvalues the two lines cancel. For equal eigenvalues every term is zero, and otherwise there is no rational line. Combining (7)–(9) yields
$$
                 \boxed{\operatorname{tr}\big(
                    e_\sigma R_\rho(U,V) W J_V D_U\big)=0 .}         \tag{10}
$$

Thus one can replace the angular operator in (5) by its projection away from every distinct-character principal series at once. The proof uses the particular terminal values and dual edges, even though the local operator in (7) can be nonzero. The remaining blocks need not be semisimple in characteristic $p$. In particular (3) on simple constituents cannot be used to discard extensions. Nonvanishing of the remaining projected trace is still required.

## 5. At index one the surviving spectrum is exactly odd and cuspidal locally

For the original case $\xi^2=-w$ one has $\xi^q=-\xi$. In (2) the terms for $g$ and $-g$ have opposite logarithms, by the change of torus coordinates through quadratic conjugation. Consequently
$$
                          \rho(-1)R_\rho(U,V)=-R_\rho(U,V).
$$
This excludes the entire even central subspace, including its extensions. Define the central projector
$$
               e_*=\frac{1-\rho(-1)}2
                     \left(1-\sum_{\{\chi_1,\chi_2\},\
                                         \chi_1\ne\chi_2}e_\sigma\right).
$$
By (10) one can use $e_*R_\rho(U,V)$ in (5) with exactly the same answer.

On $e_*\mathcal V$ there are no fixed vectors for the upper unipotent subgroup $D$ of $G$. Indeed any such space would have an eigenvector for the diagonal torus, of order prime to $p$. Its two inducing characters would be distinct because their product is odd on $-1$. This would give a map from one of the excluded simple principal series. The converse holds within the odd part since each excluded principal series contains such a vector. In this sense the remaining part is precisely cuspidal at $q$.

Moreover **every simple constituent** $\sigma$ of the retained part has a nonzero local class in (3). We give the dimension argument to include the modular case. Invariants under $D$ are exact since $|D|=q$, so the constituent also has none. The nontrivial characters of $D$ occur with equal multiplicities by diagonal conjugation. Each multiplicity is at most one. Indeed for a nontrivial character $\psi$ and its idempotent $e_\psi$ the algebra $e_\psi k[G]e_\psi$ is commutative by the anti-involution
$$
                 \begin{pmatrix}a&b\\c&d\end{pmatrix}
                      \longmapsto\begin{pmatrix}d&b\\c&a\end{pmatrix}.
$$
It fixes $D$ pointwise. Every double coset with $c\ne0$ has an antidiagonal representative fixed by this anti-involution. For $c=0$ use a diagonal representative, whose projection is zero unless its entries coincide by the character condition. Thus the anti-involution fixes each projected basis element. On the other hand this algebra maps onto the full endomorphism algebra of $e_\psi\sigma$ by the density theorem for simple modules over an algebraically closed field. This proves the bound.

It follows that $\dim\sigma=q-1$, and the commutant of the line stabilizer is scalar by the same multiplicity and transitivity argument. Some Jordan block in (3) has length prime to $p$ by this dimension. Every occurring $\theta$ has $\theta(-1)=-1$, so $\theta(\xi^q)=-\theta(\xi)$. Thus (3) gives a nonzero class on every such constituent. This is a local assertion about the angular operator. The trace still involves the Hecke correspondence, the old change of basis and the prescribed multiplication by $f$, so (5) does not follow to be nonzero merely from these local classes.

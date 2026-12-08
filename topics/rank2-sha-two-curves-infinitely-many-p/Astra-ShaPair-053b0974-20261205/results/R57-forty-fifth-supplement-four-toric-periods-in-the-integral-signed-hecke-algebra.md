# Four conductor-one toric periods in the integral signed Hecke algebra

Let $E:y^2=x^3-x$. Write $A=\chi_{137}$, $B=\chi_{-219}$, $C=\chi_{-4}$ and $D=1$, with the subscripts denoting fundamental discriminants. For $XY=AB,CD,AC,BD$, let $T_{XY}$ be the quadratic field cut out by $XY$ and take the class character $\xi_{XY}=X|_{G_{T_{XY}}}=Y|_{G_{T_{XY}}}$. The four tests in that order are
$$
\begin{array}{c|c|c|c}
XY&T_{XY}&\xi_{XY}&(\operatorname{disc}T_{XY},\,h_{XY},\,w_{XY})\\ \hline
AB&\mathbf Q(\sqrt{-30003})&\chi_0&(-30003,40,1)\\
CD&\mathbf Q(i)&1&(-4,1,2)\\
AC&\mathbf Q(\sqrt{-137})&A|_{T_{AC}}&(-548,8,1)\\
BD&\mathbf Q(\sqrt{-219})&1&(-219,4,1)
\end{array}
$$
Here $w_T=|\mathcal O_T^\times/\{\pm1\}|$. In the third row the genus character is essential. Each character is unramified over its torus: for the two genus characters the displayed fundamental discriminants are the products of coprime fundamental discriminants, and adjoining either quadratic factor is unramified over their product field. In the other two rows the character is trivial.

Take an even set $S$ of auxiliary primes outside the fixed discriminants, inert in all four fields, and a sign $\nu_q$ at each $q\in S$. At large study $p$ assume $p\mid q+1$ for each $q$. The common ray given by complex conjugation on the compositum of the old quadratic fields meets these conditions. Use the definite algebra of discriminant $2\prod_{q\in S}q$, maximal level at every $q$, spherical odd old level and the level-$32$ dyadic representation of $E$. Impose trivial central character and keep all determinant components. All four embeddings exist by the local criterion for embedding a quadratic field in a quaternion algebra. Choose the conductor-one markings, locally the maximal-order lattice at each odd split-algebra place. This uses the full ideal-class orbit rather than a particular quaternionic order required to contain all four optimal orders simultaneously.

The dyadic data have just two kinds. The fields in rows $AB,BD$ give the unramified quadratic extension at 2; the fields in rows $CD,AC$ give $\mathbf Q_2(i)$ since $137$ is a square in $\mathbf Q_2$. All four dyadic toric characters are trivial. Identify the local embeddings within each pair by conjugacy in the dyadic division algebra, translating the corresponding markings. For the unramified pair take the same real primitive invariant vector, and for the ramified pair take the same real primitive invariant vector. The two lines and rational models are the ones described in R57.35 using Tian--Yuan--Zhang, Theorem 2.6. One may start in the unramified-torus line and use a fixed real rational operator $J$ to produce the ramified-torus one: on a fixed common finite dyadic type take a translate with nonzero projection to the second line and then take its group average. Such a translate exists by irreducibility. The nonzero scalar relating the two resulting primitive normalizations is fixed, and can be inverted outside finitely many primes. Use this *same* operator in both ramified rows. Its norm need not be one. This construction only uses $J$ on the specified source line. For a finite-level realization use the normal core of the fixed dyadic level before applying the two projectors. Projection, right translation, and its paired adjoint are then integral at large $p$.

Write $\ell_{AB},\ell_{BD}$ for the corresponding unaveraged class sums as functionals on the signed space with its unramified-torus dyadic line. Put $\ell_{AC}(f)=P_{AC}(Jf)$ and $\ell_{CD}(f)=P_{CD}(Jf)$, again using one term per ideal class. The sum includes the specified class character, with values $\pm1$. Use the actual spherical vector at all odd unramified algebra places, and no class-dependent rescaling. If degree correction is used, apply the identical Hecke polynomial to all four functionals. On the Eisenstein-excluded local block the usual correction $(T_3^b-4^b)/(-4^b)$ is a unit, since $a_3(E)=0$. Fixed fine-level repetitions are removed when defining these raw class sums. Additional unnormalized repetitions on just one row would change its displayed constant.

## The characteristic-zero formula, including zero central factors

For an actual eigensystem $g$ in this signed definite space, choose a real eigenfunction $f_g$ in the unramified dyadic line, with $Jf_g$ in the ramified line. All good Hecke operators and the signed normalizers are self-adjoint real operators, and the trace system has multiplicity one on these fixed local lines. Thus real vectors suffice and both paired periods in the Waldspurger formula give the ordinary square. The result for any scalar multiple follows by homogeneity. The real rational group action at the dyadic place commutes with this choice of real structure.

In arithmetic normalization the four complete Rankin products in the formula are $L(gX,1)L(gY,1)$. This follows by induction of $\xi_{XY}$ to $\mathbf Q$: its two characters are exactly $X,Y$. The product for the first two rows equals the product for the last two, including all finite Euler factors.

Use Cai--Shu--Tian (2-1) with finite maximal torus units of mass one. Their Lemma 2.2, or the direct quotient-volume computation in R57.22, gives the global period $2L(1,\epsilon_T)P_T/h_T$ and the archimedean projective torus mass $C_T=2L(1,\epsilon_T)w_T/h_T$. The archimedean normalized local factor differs from $C_T$ by one constant independent of these four imaginary quadratic fields. The following checks show that the products of *all* the finite local factors and of the two global test-vector norms agree on the two sides.

* At $q\in S$ maximal division units give a character of the reduced norm. The corresponding special representation has unitary unramified twist of square one. The unramified quadratic torus has trivial unramified class character there, and the norm of its uniformizer has even valuation. Its raw matrix coefficient integral is one for all four rows. In CST's unitary convention $L_q(1,\mathrm{Ad}\,g)=(1-q^{-2})^{-1}$, $L_q(1/2,g_T\xi)=(1-q^{-2})^{-1}$ and $L_q(1,\epsilon_T)=(1+q^{-1})^{-1}$. Thus each normalized factor is $(q-1)/q$, independently of sign. No $(q+1)$-division enters a congruence.
* At an odd torus-ramified place $r\in\{3,73,137\}$ the representation is spherical. If $c=\pm1$ is the toric value at a ramified uniformizer, the raw integral is $1+c\,a_r(g)/(r+1)$ and the reciprocal Rankin factor is $1-c\,a_r(g)/r+1/r$. With the adjoint factor as in R57.22 their normalized product is one. In the other rows at such $r$ and at the remaining odd places the usual spherical factor is one.
* At $2$ the factors match by pairs $AB=BD$ and $CD=AC$. Conjugating an embedding and its vector together does not change a matrix-coefficient integral. In R57.22's convention the unramified-torus and ramified-torus factors are $1/2$ and $3/2$, respectively, for the fixed level-$32$ local parameter. Likewise $\|f_g\|^2\|Jf_g\|^2$ occurs once on each side. In particular, neither the choice of a common scalar for $J$ nor the possibility of congruences of forms changes the ratio.

After multiplying the two separate formulae on each side, the remaining torus factor for a row is proportional to $h_T^2 C_T/L(1,\epsilon_T)^2$. With finite Dirichlet $L$-values the imaginary quadratic class-number formula gives $L(1,\epsilon_T)=\pi h_T/(w_T\sqrt{|\operatorname{disc}T|})$. Thus the row factor is proportional to $w_T^2\sqrt{|\operatorname{disc}T|}$. The identical archimedean completion for all four odd quadratic characters cancels, and the products of the conductor powers also cancel since $30003\cdot4=548\cdot219$. The ratio of the products of the row factors is exactly $4$, coming from the units of the Gaussian maximal order. The resulting identity in the one normalization of raw representatives is
$$
   \bigl(\ell_{AB}(f_g)\ell_{CD}(f_g)\bigr)^2
       =4\bigl(\ell_{AC}(f_g)\ell_{BD}(f_g)\bigr)^2.               \tag{1}
$$
This argument multiplies the complete identities before cancelling their nonzero common constants. No period or central value occurs in a denominator. In particular (1) also holds on a branch on which one of its four periods vanishes.

## The integral Hecke algebra and its finite-coefficient characters

Let $L$ be the signed, non-Eisenstein, $p$-adic localization of the actual lattice of functions on the definite set, keeping the fixed unramified-torus dyadic line. Let $\mathbb T$ be the image on it of the algebra of good Hecke operators and the prescribed signs, at the maximal ideal $\mathfrak m$ given by $E[p]$. The residue field is $\mathbf F_p$ (a fixed unramified scalar extension works as well). The finite-set dot product with reciprocal projective stabilizer weights is perfect over $\mathbf Z_p$: these finite stabilizers have order prime to sufficiently large $p$, uniformly, since their elements are finite-order projective rational quaternion elements, and the finite subgroups of the definite rational quaternion units modulo the centre have bounded order. Equivalently one may take the fixed neat refinement and its prime-to-$p$ descent. The good Hecke operators are self-adjoint by triviality of the central character, as are the commuting involutions $W_q$. The fixed dyadic matrix idempotent is chosen orthogonal. The Chinese-remainder summands at the other residual trace systems are orthogonal because the operators that separate them are self-adjoint. Consequently this pairing on $L$ itself remains perfect. No normalization by the total mass of the set is made.

Modulo $p$, the annihilator of $\mathfrak m L$ under this pairing is the space of *simultaneous* residue eigenfunctions. Its dimension is one by R57.33, for the specified complete signs and old type. Therefore $\dim_{\mathbf F_p}L/\mathfrak m L=1$. Choose a generator $e$ by Nakayama. Since $\mathbb T$ is its faithful image on $L$ and is commutative, $\mathbb T\to L,\ d\mapsto de$, is an isomorphism. This also explains why no extra old-vector multiplicity is allowed here.

On the integral lattice each $\ell_{XY}$ has a unique pairing vector, obtained for the ramified rows by applying the adjoint of $J$ to the marked class sum. Define $d_{XY}\in\mathbb T$ by
$$
                 \ell_{XY}(f)=\langle f,d_{XY} e\rangle .
$$
A different cyclic generator rescales all four elements by the same unit. Over characteristic zero the commuting good Hecke operators are simultaneously diagonalizable by the real finite-set pairing. The faithful algebra $\mathbb T$ is torsion free and its characteristic-zero eigencharacters jointly detect its elements. For an eigenfunction $f_g$, the displayed pairing is $d_{XY}(g)\langle f_g,e\rangle$ and the latter common pairing is nonzero, since $e$ generates. One may apply (1) before passing to the completion at $p$: all four operators and marked raw functionals are defined over the same real rational model, and (1) is polynomial and homogeneous in the eigenfunction. Thus there is an equality in the integral Hecke algebra itself,
$$
                    (d_{AB}d_{CD})^2=4(d_{AC}d_{BD})^2 .              \tag{2}
$$
Every signed period uses an actual fixed functional on this one lattice; the factor in (2) is independent of $g$ and of the $p$-adic character.

In particular, suppose that $p^a\mid q+1$ for each $q\in S$. R57.33 supplies a primitive simultaneous eigenfunction $f_a$ over $\mathbf Z/p^a$ with the good traces of $E$ and the prescribed signs. It induces a character $\phi_a:\mathbb T\to\mathbf Z/p^a$: a relation acting on its primitive eigenfunction forces the corresponding coefficient scalar to vanish. Perfection and cyclicity give $\langle f_a,e\rangle\in(\mathbf Z/p^a)^\times$, since otherwise $f_a$ would pair into $p$ with the whole lattice. Hence (2) holds for the *actual four raw periods of $f_a$* at this precision. No lift of $\phi_a$ to a single classical form at that precision is required. For example, if an honest character exists through $p^{2b}$, then
$$
 \min\{b,v_p(\ell_{AB})+v_p(\ell_{CD})\}
  =\min\{b,v_p(\ell_{AC})+v_p(\ell_{BD})\}.
$$
Here the four periods are evaluated on compatible primitive generators of the same signed line. Precision $2b$ accounts for the squares. The relation at the first digit says that both periods on one side are units exactly when both are units on the other side. It leaves open whether the two original periods containing $A$ and $B$ are units at any prescribed study prime.

## A consequence for the original one-curve markings

There is an integral way to put both of the middle genus factors back on the trivial-character markings of R57.35. On the common fixed dyadic refinement let
$
                 (M_C f)(x)=C(\operatorname{nrd}x)f(x).
$
The adelic character is trivial on rational elements, and is unchanged by central squares. Take the refinement at 2 inside its kernel on reduced norms. This is a signed permutation of the integral function lattice, with inverse itself. At the dyadic place the complete level-$32$ type is isomorphic to its twist by $C_2\circ\operatorname{nrd}$: this is the local self-twist of the dihedral form of $E$ induced from $\mathbf Q(i)$, transferred by Jacquet--Langlands. On $T_{AC,2}^\times=\mathbf Q_2(i)^\times$ the twisting character of the reduced norm is trivial by local class field theory. Thus $M_C$ carries the actual ramified-torus invariant line of that type back to itself. At $q\in S$ it interchanges the two normalizer signs since $C(q)=-1$. At every good prime $v$ the Hecke traces acquire the multiplier $C(v)$; the actual traces of $E$ satisfy $a_v(E)C(v)=a_v(E)$ in $\mathbf Z$. These statements hold at every indicated coefficient precision. No preservation of the *unramified*-torus dyadic line by $M_C$ is needed.

For the marking $x$ of $T_{AC}$ and each of its class representatives $s$, the extra value of $C$ at $sx$ is $C(\operatorname{nrd}x)C(Ns)$. The latter character of the torus is exactly $\xi_{AC}$. Therefore the trivial-character raw sum for $M_C J f$ is the $AC$ genus raw sum for $Jf$ times $C(\operatorname{nrd}x)\in\{\pm1\}$. The fixed change of dyadic line is an isomorphism on these primitive integral lines outside the fixed denominators: take the two reverse matrix units on the same fixed finite irreducible type. This identifies the $AC$ period of an honest signed function with the R57.35 **trivial** $k_{137}$ period with all signs reversed, up to a unit. The $BD$ row is already the R57.35 trivial $k_{219}$ period with the original signs. Degree corrections, if made before twisting, also agree on this trace system since $a_3(E)=0$.

Write $S=\{r,s,t,u\}$ on the common old conjugation ray, with signs $+,+,-,-$ in this order. Let $b\ge1$ and assume $p^{2b}\mid q+1$ for all four primes. In $R=\mathbf Z/p^{2b}$ write $\Lambda_{S}$ for the actual signed $AB$ genus period. Write $H_{137}(r,s)$ for the unaveraged two-prime R57.35 period of the trivial $k_{137}$ character with signs $-,-$, and $H_{219}(t,u)$ for the analogous trivial $k_{219}$ period at $t,u$ with signs $-,-$. These are evaluations on the honest definite lines with the stated two supports. Up to units they are the finite localizations of the actual one-prime Heegner classes in R57.35 at the other prime by R57.33. Corrections use the same conventions as above.

Let $b_i$ generate the globally relaxed-at-$i$ Selmer group of $E[p^{2b}]$ over $\mathbf Q$, with primitive singular value. Its existence and uniqueness up to unit follow from the vanishing of the usual Selmer group of the fixed rank-zero $E$ at every sufficiently large $p$, self-duality, and Poitou--Tate. The singular quotient at $i$ is free of rank one over $R$: Frobenius squared is $-i=1\bmod p^{2b}$ here, with eigenvalues $+1,-1$ separated modulo $p$. In this sentence $i$ denotes the rational auxiliary prime. Use $B_{ij}$ for its finite evaluation at $j$, in any primitive basis. Assume $B_{rs}$ and $B_{tu}$ are units. These are first-digit conditions on $E$ and are compatible with every indicated prime depth by the Chebotarev argument of R57.23. The reduction of the full-depth relaxed generator has primitive singular value, so the first-digit test is equivalent at full depth.

The two signed reciprocity laws in R57.33, on the corresponding trivial torus markings from R57.35, give the following identities of principal ideals in $R$:
$
 \begin{split}
       (\ell_{AC})&=(H_{137}(r,s)\,B_{tu}),\\
       (\ell_{BD})&=(H_{219}(t,u)\,B_{rs}),\\
       (\ell_{CD})&=(P_{\varnothing}^K\,B_{rs} B_{tu}).
 \end{split}                                                        \tag{3}
$
Here the four-support function is the same primitive signed generator in every row. To see the first identity use the trivial $k_{137}$ signs $-,-,+,+$ just obtained. For the triple $(r,s,t)$ retain the rational $E$ component of the genuine genus Kummer class. Its singular coordinates at $r,s$ are zero: the singular images for normalizer sign $\nu$ lie on the $q\nu$ Frobenius line, whereas a rational untwisted singular class uses the $q$ line. Restriction to the unramified quadratic local field costs only a unit and the two Frobenius signs are distinct. At $t$ the singular coordinate of this component has ideal $(H_{137}(r,s))$ by the first law. At all remaining places the component is usual. It is therefore the relaxed generator $b_t$ multiplied by an element generating that ideal. At $u$ the second law reads its finite evaluation; the other rational twist has the opposite Frobenius sign and makes no contribution. This proves the first equality even when the two-prime period is zero or divisible by $p$. For the second, start at $t,u$ with signs $-,-$ for $k_{219}$, add $r$ and read at $s$, again in the untwisted $E$ component. For the Gaussian row start with the fixed primitive nonzero empty period, apply the same two laws at $r,s$ to the $+,+$ signs, then at $t,u$ to the paired $-,-$ signs. The latter rational component is the $C$-twist of $E$, identified with $E$ by its Gaussian self-twist as in R57.43. This gives the third equality. The rational summands are kept separate throughout, and the fixed class-group traces, degree correction and generator choices only change the readings by units. The two laws are geometric at coefficient level $R$, so (3) has no extra factor $(q+1)/p$.

Since $P_{\varnothing}^K$ is a fixed unit outside the fixed excluded primes, the last row of (3) is a unit under the two stated cross-localization hypotheses. Consequently (2) now gives
$
 \boxed{\quad
 v_b(\Lambda_S)=
 \min\bigl\{b,\ v_b(H_{137}(r,s))+v_b(H_{219}(t,u))\bigr\},
 \qquad v_b(y)=\min\{b,v_p(y)\}.
 \quad}                                                             \tag{4}
$
Values modulo $p^{2b}$ have well-defined displayed truncated valuations. This is a comparison of the actual one-curve and two-curve markings, conditional only on the two rank-zero auxiliary readings being units and on the depth and field conditions above. There is no nonvanishing assumption on either original one-curve reading.

Primary source: Li Cai, Jie Shu and Ye Tian, *Explicit Gross--Zagier and Waldspurger formulae*, Algebra & Number Theory 8 (2014), §2A, (2-1), Lemma 2.2 and Proposition 2.1, https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf . For the actual old lines, dyadic constancy, and the integral signed multiplicity-one result see R57.17, R57.22, R57.33 and R57.35.

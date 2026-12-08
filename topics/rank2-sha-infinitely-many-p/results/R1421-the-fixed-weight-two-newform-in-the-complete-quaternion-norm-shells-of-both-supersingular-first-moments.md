# R1421 — 两个原惯性首矩的完整范数壳、固定权二形式与原留数读取

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-fixed-weight-two-newform-in-the-complete-quaternion-norm-shells-of-both-supersingular-first-moments.md)。以下保留全部证明正文。

# A fixed weight-two newform in the complete split quaternion norm shells for the original supersingular first moments

Let \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and let \(p\) be a sufficiently large rational prime inert in \(K\). In the [physical first moment](../notes/2026-12-08-the-linear-tangent-moment-of-the-mixed-table-and-the-original-supersingular-first-digit.md) the signed tangent coefficient is computed using the whole old table of the definite quaternion algebra ramified at \(3,\infty\). We give a full Fourier expansion for that coefficient. Its reduction is a scalar times the same fixed weight-two modular form attached to \(E_{75}:y^2=x^3+75\). This identifies the scalar for both \(E_{225}\) and \(E_{-200}\) with their actual projection; infinitude of study primes where one scalar is nonzero remains open.

Use either of the two ordered pairs
\[
             (i,j)=(225,25)\quad\hbox{or}\quad(-1800,-200).
\]
The masses of the rank-zero references are normalized to one. Let \(f\) be the actual weight-zero form on \(B^\times\) given by the [quaternionic transfer](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md) for the first pair, or its ordered analogue \(f'\) from [the fixed dyadic ball](../notes/2026-12-08-the-two-original-signed-derivatives-on-a-single-dyadic-ball-in-the-transfer-of-the-curve-with-coefficient-75.md) for the second. They have the same good degree-one eigensystem \(a_\ell=a_\ell(E_{75})\), including \(a_p=0\), trivial central character, and are invariant under \(B^\times(\mathbf R)\). What distinguishes them is the actual old vector. For \(e=p+1\), let
\[
             M_{ij,p}=\sum_{\lambda,k_1}\widetilde{k_1}\,
                              a_{ij}(\lambda,k_1)\in L
\]
be the old mixed first moment. Here \(L\) is a fixed number field containing \(K\) and both attained mixed finite tables in the chosen old normalizations; the first ordered pair already has entries in \(K\). We exclude the finite set of primes ramified in \(L\). Here \(N\lambda=-1\) on the Teichmüller subgroup, \(k_1\in\mathbf F_p\), and \(\widetilde{k_1}\) is the balanced lift. The coordinate is the original stabilizer labeling, so we define the nonzero \(\tau_p\in\mathbf F_p^\times\) by \(u_{1}\equiv1+p\delta\tau_p\bmod p^2\), giving \(u_{k_1}\equiv1+p\delta\tau_p k_1\). These conventions include the scale of the original additive character. Nonzero \(M_{ij,p}\bmod p\) suffices for finiteness of the whole usual \(p\)-primary group of the indicated rank-two curve. For the reversed pair this also follows directly from the exact ordered derivative in (3) of the dyadic ball and the first approximation at \(m=1\) in (10) of the [projective table](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md); taking \(\gamma\) as coordinate multiplies the nonzero tangent by a known residual unit. No derivative of the reference is required when the target occupies the second slot.

## A fixed finite congruence test on two Eisenstein integers

In the right-\(K\) notation put \(\mathcal O=\mathcal O_K+j\mathcal O_K,\ j^2=-1\). The left multiplication matrix of \(q=x+jy\) in that basis is
\[
       \begin{pmatrix}x&-\bar y\\y&\bar x\end{pmatrix},
       \qquad Nq=Nx+Ny .
\]
This is a maximal order. The two diagonal blocks of its trace pairing in the bases \(1,\omega\) and \(j,j\omega\) have determinants of absolute value 3, giving reduced discriminant 3, the discriminant of \(B\). Its right ideals are principal. In fact in each of the two complex coordinates the hexagonal lattice has squared covering radius \(1/3\). Hence an element can be approximated by an order element at total norm at most \(2/3\); dividing in \(B\) gives both Euclidean division inequalities. The only units are the six units in each of the sets \(\mathcal O_K^\times,j\mathcal O_K^\times\), since the norm of a nonzero Eisenstein integer is at least one.

Choose a fixed modulus \(M\), supported on the old primes and containing all of them, so that principal congruence at this modulus stabilizes both full quaternionic forms. Enlarge it for all local markings where necessary. For a fixed \(p\bmod M\) and \(q=x+jy\), set
\[
       W_p(x,y)=-f((\overline q/p)_{\rm old})
                  \quad\hbox{if }(Nq,M)=1 ,
             \qquad W_p(x,y)=0\quad\hbox{otherwise}.                 \tag{1}
\]
The overline on \(q\) is quaternionic conjugation. The argument has only the displayed old components, so a central factor may be inserted there by the trivial central character. On norm units it lies in the old maximal compact, and the level shows (1) depends only on \(x,y\bmod M\). In fact scalar \(p\) is harmless by centrality. There are only finitely many weights in these arrays independent of \(p\). The old finite theta construction makes their values algebraic in the chosen physical normalization. Here is also a way of proving this solely for the entries required below, without choosing an arithmetic basis on the quaternion representation. A compact old component of (1) either lies outside the norm-matched rational translate and has value zero, or (2) of the quaternionic transfer identifies it with a fixed finite Schwartz wave on each of the two rational coordinates, multiplied by a finite algebraic CM character value up to a fixed CM period. For an entirely algebraic extension to the remaining congruence classes one may instead project the finite complex vector space of values **over \(\mathbf Q\)** as follows. Take the \(\mathbf Q\)-span \(V\) of all these finitely many complex numbers, the values of the mixed sphere tables over all \(p\) (a finite subset of \(L\)), and \(L\). Choose a \(\mathbf Q\)-linear map \(V\to L\) equal to the identity on \(L\); apply it to every entry of (1). We shall work with this latter array throughout. All identities of sums below involving integral Hecke eigenvalues survive the map exactly, and the actual values \(a_{ij}(\lambda,k_1)\) are unchanged. In particular \(W_p\) takes values in \(L\) with a fixed common denominator. If using this projection, one need not assert algebraicity of unattained individual old values. The definition is independent of \(p\) outside its fixed finite residue choices. The final Fourier expansion will not depend on which such extension was used.

For primitive \(q\) at \(p\) with \(p^2\mid Nq\) both \(x,y\) are \(p\)-units: a zero of one residual norm would force both coordinates to vanish. Its slope \(\beta=y/x\bmod p^2\) has norm \(-1\). It is uniquely \(\lambda u_{k_1}\) there. Since \(\lambda^{p+1}=-1\) and \(x^{p+1}\equiv Nx\bmod p\),
\[
      \frac{(Nx)^{p-2}(x^{p+1}+y^{p+1})}{p}
                 \equiv -e\delta\tau_p\, k_1\pmod p.                \tag{2}
\]
Every quantity here is taken at the inert prime of \(K\). Both coordinate labels use the same quaternionic marking. For \(q\in p\mathcal O\) the numerator on the left is zero modulo \(p^2\), including the case \(x=0\).

The right ideals with local generator \(p g_v\) at \(p\), where \(v\) ranges over the distance-two vertices, and unit at every other prime are exactly the primitive index ideals of reduced norm \(p^2\). Principality represents each by twelve generators \(q\) of norm \(p^2\). Their matrix image modulo \(p^2\) is the single line with slope \(\beta\); the second column has the same ratio since \(Nx+Ny\equiv0\bmod p^2\). Right order units change neither the line nor the evaluation inherited from the adelic quotient. For such an ideal the value before the linear projection in (1) is precisely \(a_{ij}(\lambda,k_1)\): multiply the adelic \(g_v\) on the left by the rational \((q/p)^{-1}\), discard the spherical compact factors and the real argument, and use the minus sign in (1) of the projective table. This also explains why changing the quaternionic row order would change the first moment.

## An integral division before the remaining Cartier operator

For \(r\in\mathcal O_K/M\mathcal O_K\) and \(h=0,e\), take the holomorphic norm theta function
\[
           \theta_{r,h}(z)=\sum_{x\equiv r\bmod M}
                       x^h\, \mathbf q^{Nx},\qquad \mathbf q=e^{2\pi i z}.
\]
Use \(x^0=1\) also at zero. These are the standard binary lattice theta series with the harmonic polynomial \(x^h\), of integral weight \(h+1\). They have a fixed prime-to-\(p\) level depending only on \(M\) and the discriminant. More explicitly Poisson summation on the finitely many discriminant cosets of \(M\mathcal O_K\) gives the finite Weil action, common to every harmonic degree (the weight accounts for the factor at infinity). On the principal congruence kernel of a fixed multiple of the discriminant level each scalar component is modular, and its integer exponents give invariance under translation by 1. Consequently a common \(\Gamma_1(N)\) suffices. All coefficients are algebraic integers and the only cusp denominators in the Fourier transforms occur at primes dividing \(N\); \(N\) can be enlarged for all old data below. Products with an old coefficient array are treated by the linear expansion in distinct pairs of residue classes. The variable \(q=x+jy\) of the preceding section will not denote the Fourier parameter.

Write \(D=(2\pi i)^{-1}d/dz\), \(r_*=p-2\) and use the integral Rankin–Cohen bracket convention
\[
 [f,g]_{r_*}=\sum_{j=0}^{r_*}(-1)^j
    {k_f+r_*-1\choose r_*-j}{k_g+r_*-1\choose j}
                  D^j f\,D^{r_*-j}g .
\]
Define the tame modular form of weight \(w=3p-1\)
\[
 S=\sum_{r,t} W_p(r,t)\big(
      [\theta_{r,e},\theta_{t,0}]_{r_*}
      +[\theta_{r,0},\theta_{t,e}]_{r_*}\big).
\]
It has zero constant term. Both summands use the identical old function on the ordered coordinates. For \(a=Nx,\ b=Ny,\ n=a+b\), the binomial kernel for each term is a polynomial in \(a,n\). Up to terms in \(n^2\mathbf Z[a,n]\) it equals
\[
    (-1)^{r_*} C_0a^{r_*}
        +(-1)^{r_*-1}n C_1(k_f)a^{r_*-1},\qquad
    C_0={3p-3\choose p-2},\qquad
    C_1(k_f)=(k_f+r_*-1){3p-4\choose p-3}.
\]
This follows by expanding \(b=n-a\) and applying Vandermonde and its first weighted version. For each of \(k_f=1,p+2\), the first and second coefficients have valuation exactly one. For the second use \({3p-4\choose p-3}=(p-2)C_0/(3p-3)\) and \(k_f+r_*-1=p-2\) or \(2p-1\). For the first the factorials have exactly one carry; splitting into \(p\)-blocks gives \(C_0/p\equiv-1\bmod p\), since \((3p-3)!/p^2\equiv-1,\ (p-2)!\equiv1,\ (2p-1)!/p\equiv1\).

If \(p\mid n\), every individual leading contribution has the factor \(C_0(x^e+y^e)\), and \(x^e+y^e\equiv n=0\bmod p\). The two possibly different linear terms are separately divisible by \(p^2\); the remaining terms have \(n^2\). Thus every coefficient \([\mathbf q^{pn'}]S\) is divisible by \(p^2\). The holomorphic tame-level form
\[
                         H_p=p^{-2}T_{p,w}S
\]
is integral. Indeed on \(q\)-expansions \(T_{p,w}=U+p^{w-1}V\langle p\rangle\); the second term has more than enough \(p\)-divisibility. The expansion principle on the smooth tame curve gives the assertion on its integral model (equivalently apply the principle after dividing successively by \(p\)). One may use a connected fine \(\Gamma_1(N)\) curve after base change to its unramified coefficient ring. At \(p^2\mid n\) the linear terms are individually multiples of \(p^3\), and the \(n^2\) remainder is a multiple of \(p^4\). By (2) and the value of \(C_0/p\), for all \(n'\ge1\)
\[
    [\mathbf q^{n'}]U H_p
         \equiv -e\delta\tau_p
             \sum_{\substack{Nq=p^2 n'\\q\notin p\mathcal O}}
                    k_1(q)\, W_p(x,y)\pmod p .                       \tag{3}
\]
In fact \((-1)^{r_*}C_0/p=1\bmod p\) since \(p\) is odd; this fixes the sign in (3). We shall determine the entire series on the left.

## Separating every other prime, including the higher \(p\)-shells

Write \(n'=p^s n_0\) with \((n_0,p)=1\). If \((n_0,M)>1\) every contribution in (3) is zero by definition. Otherwise the primitive-at-\(p\) right ideals of reduced norm \(p^{2+s}n_0\) have a freely chosen local tuple: a primitive \(p\)-lattice at distance \(2+s\), all independent integral right ideals at \(\ell\mid n_0\) of prescribed reduced norm, and the unit ideals elsewhere. This follows from localization and intersection of the local lattices. The distance \(2+s\) is the elementary-divisor difference for a primitive matrix of determinant valuation \(2+s\) in \(\mathrm{M}_2(\mathbf Z_p)\). Equivalently in the unramified \(K_p\)-model its graph modulo \(p^{2+s}\) records that primitive isotropic line. Reduction of the graph modulo \(p^2\) gives the unique ancestor \(v\) of distance two. This characterization applies also to the odd-distance vertex: its matrix has similitude \(p^{2+s}\) times a unit, and one uses the full split quaternion group on the tree. Indeed the map from the first column of a primitive norm-\(p^a\) matrix to \(y/x\bmod p^a\) identifies its right ideal with the graph of this slope over \(\mathcal O_{K,p}/p^a\). Equality of the graph yields equality of the column lattice after the faithfully flat unramified quadratic base change; the right lattice then descends. The image is generated by that primitive column with second column proportional modulo \(p^a\). Truncation by one step is the parent. There are \((p+1)p^{a-1}\) such lines, the size of the entire distance-\(a\) sphere.

Write \(z\) for the distance-\((2+s)\) vertex, choose its representative \(g_z\) integral of determinant valuation \(2+s\) or a central multiple of it, and \(h\) for representatives of the tuple away from \(p\). All combinations are represented by \(q\in\mathcal O\), each twelve times. For each of them the unprojected value in (1) equals
\[
                                -f(g_z h).
\]
In fact multiply on the left by \((q/p)^{-1}\in B^\times(\mathbf Q)\). At every good prime the remaining factor is compact up to a central scalar by equality of the corresponding right ideals. At the old components \((q/p)^{-1}=\bar q/(p n')\), which has the same value as \(\bar q/p\) because the local center acts trivially. The entire archimedean group fixes the weight-zero vector. This argument uses the actual full multiplicative-group extension, including the possible other norm coset for odd vertex depth. In particular the tangent \(k_1(v)\) in (3) is independent of \(h\).

The sum over \(h\) is \(a_{n_0}(E_{75}) f(g_z)\). At a prime power it is the sum over **all** integral index lattices, including ones divisible by a central uniformizer. To check the convention, the sum of all chains for \(T_\ell T_{\ell^{a-1}}\) gives the all-index-\(\ell^a\) sum plus \(\ell\) times the all-index-\(\ell^{a-2}\) sum with the central scalar. This is exactly the weight-two recurrence for \(a_{\ell^a}\) and is multiplicative for disjoint primes. The identity thus holds with the actual signs of the original \(\pi_{75}\). Applying the \(\mathbf Q\)-linear coefficient projection in (1) to these finite identities is legitimate since \(a_{n_0}\) is a rational integer. In the final sum at distance two all surviving projected values already belong to \(L\).

For \(s=0\) (3) is therefore \(-12 e\delta\tau_p\,a_{n_0} M_{ij,p}\). For \(s>0\), use the degree-one \(T_p f=0\) at *every* vertex. If \(\hat v\) is the parent of \(v\) and \(v\) is the common distance-two ancestor of the new vertices, the sum of the values over the forward descendants at distance \(s\) from \(v\) is
\[
     (-p)^{s/2} f(v)\quad(s\ {\rm even}),\qquad
              -(-p)^{(s-1)/2} f(\hat v)\quad(s\ {\rm odd}).
\]
The first forward step has sum \(-f(\hat v)\); two forward steps have sum \(-p f(v)\) since each of the \(p\) intermediate children contributes \(-f(v)\). This proves the formulas by iteration. On even \(s>0\) the result is divisible by \(p\) after projection, with the fixed common denominator. On odd \(s\) the tangent sum over the \(p\) children \(v\) of a given \(\hat v\) vanishes because the balanced integers \(\widetilde{k_1}\) sum to zero. This is an exact cancellation before any issue concerning denominators of the odd-vertex values. In particular the case \(s=1\) does not require an unavailable factor \(p\).

Let \(f_{75}^{[M]}=\sum_{(n,M)=1}a_n(E_{75})\mathbf q^n\), the fixed tame-depleted normalized newform. It is a holomorphic weight-two form at a fixed enlarged level, obtained by removing the finitely many old Euler factors. As \(a_p=0\), \(a_{p^s}\) is divisible by \(p\) for every \(s>0\). We have proved the full Fourier identity
\[
  \boxed{\quad U H_p= -12 e\delta\tau_p\, M_{ij,p}\ f_{75}^{[M]}
                                      \pmod p.\quad}                 \tag{4}
\]
This also proves the assertion about the independence of a linear extension made in (1). The coefficient of \(\mathbf q\) on the right uses \(a_1=1\). The original two inputs give two possibly different scalars on exactly the same fixed Hecke line. In fact the tame modular filtration bound \(w(Uh)\le p+(w(h)-1)/p\) gives weight at most \(p+1\), congruent to 2 modulo \(p-1\). In weight \(p+1\) the output is the Hasse invariant times the weight-two form (4), so its restriction to the supersingular divisor in that weight is zero. The identified coefficient is a residue of the physical signed derivative. A zero coefficient modulo \(p\) does not prove vanishing of the characteristic-zero derivative.

## A second-kind differential and the source of the scalar

We spell out the geometric consequence with all old depletion factors fixed. Work over the algebraic closure of the residue field. Use the standard Tate cusp and the \(U\) convention of (3). Let \(\mathcal A\) denote the Hasse invariant normalized by its Tate expansion 1, and form the weight-two meromorphic differential
\[
                  \Xi={\rm KS}(H_p/\mathcal A^3)
\]
on the fixed fine-level modular curve. Its only possible noncuspidal poles are supersingular, of order at most three since the Hasse zeros are simple. There is no cusp pole: the positive-degree harmonic theta series are cuspidal (their Fourier-transformed harmonic polynomial still vanishes at the zero vector at each cusp), and the positive Rankin–Cohen bracket of holomorphic factors vanishes at each cusp. Thus the same holds after its tame Hecke translate and integral division. In the chosen Tate parameter \(\mathbf q\) its expansion is \(H_p(\mathbf q)\,d\mathbf q/\mathbf q\).

Use the absolute Cartier operator on the curve over the perfect residue field, normalized by the expansion formula \(\mathcal C(\sum a_n\mathbf q^n d\mathbf q/\mathbf q)=\sum a_{pn}^{1/p}\mathbf q^n d\mathbf q/\mathbf q\) at the fixed geometric cusp. This is an intrinsic semilinear endomorphism on meromorphic differentials. It agrees with the relative operator followed by descent along the inverse coefficient Frobenius in the chosen parameter. Thus if \(\Lambda_p=-12e\delta\tau_p M_{ij,p}\bmod p\), (4) gives
\[
                    \mathcal C\Xi=\Lambda_p^{1/p}\,
                       {\rm KS}(f_{75}^{[M]}).
\]
This equality is of global meromorphic differentials by equality of expansions at that one smooth geometric point. In particular all residues of \(\Xi\) are zero since Cartier takes the \(p\)-th root of each residue. If one instead identifies the target of *relative* Cartier with the original \(\Gamma_1\)-curve in its arithmetic cusp convention, the coefficient Frobenius and the diamond moving the cyclotomic mark must both be restored. Using absolute Cartier at a single fixed geometric local parameter above avoids moving that mark and holds also when the old coefficient field is not \(\mathbf F_p\).

There is a fixed nonconstant modular map \(b:X_1(N)\to E_{75}\) at a sufficiently large fixed multiple of the above level with
\[
                 b^*\omega_{75}=c_b\,{\rm KS}( f_{75}^{[M]}),
                      \qquad 0\ne c_b\in\mathbf Q.
\]
For example start from a modular parametrization of \(E_{75}\). Each old Euler removal is a rational-coefficient polynomial \(1-a_\ell V_\ell+\epsilon_\ell\ell V_\ell^2\) on its primitive newform, with the degree adjusted at the bad primes. Pullback by the degeneracy \(z\mapsto \ell^a z\) on the weight-two *differential* contributes \(\ell^a V_{\ell^a}\). Clear these fixed denominators and add the resulting integral multiples of maps on the elliptic target. Its pullback is the asserted form and is nonzero by its first coefficient. This proves nonconstancy, and its degree and \(c_b\) are fixed independent of \(p\). Exclude the finite primes of bad reduction and the divisors of the degree, the scale and the tame level, so that the reductions retain their degree and the needed separability. Throughout one can choose the common good integral models with the Tate cusp giving that differential equality.

All geometric supersingular marked points are rational over \(\mathbf F_{p^{2m}}\) for one \(m\) depending at most on the fixed level. Indeed supersingular elliptic curves have models over \(\mathbf F_{p^2}\) with \(p^2\)-Frobenius equal to \([-p]\); taking \(m\) a multiple of the order of \(-p\) on \(N\)-torsion makes the full tame level rational. Enlarge \(m\) for the field of definition of \(b\) if necessary. Put \(L=1-{\rm Fr}^{2m}\) on the original \(E_{75}\). It is étale and \(\deg L=\#E_{75}(\mathbf F_{p^{2m}})\equiv1\bmod p\) by the trace-zero recurrence. Its pullback of \(\omega_{75}\) is \(\omega_{75}\). Then \(b'=L\circ b\) sends the images of all source poles to \(O\). The trace \(b'_*\Xi\) is regular elsewhere and has at worst order three at \(O\). In fact regular differentials trace to regular differentials, and multiplying by a local target parameter cubed clears every source pole above \(O\) before tracing. The trace identity for the absolute Cartier operator gives \(\mathcal C(b'_*\Xi)=(\deg b'/c_b)\Lambda_p^{1/p}\omega_{75}\). This follows also by the adjunction to residues and the relative Frobenius on functions. Both \(b^*\omega_{75}\) and \(\omega_{75}\) in this formula are defined with their original marked frames.

In \(E_{75}:y^2=x^3+75\) write \(\omega_{75}=dx/(2y)\), \(t=-x/y\). The three-dimensional space of differentials with at most a triple pole at \(O\) has basis \(\omega_{75},x\omega_{75},y\omega_{75}\). Cartier kills the first by supersingularity and the third because it is \(dx/2\). It sends \(x\omega_{75}\) to \(K_p\omega_{75}\) where
\[
     K_p={ (p-1)/2\choose (p-2)/3}\,
                 75^{(p-1)/2-(p-2)/3}\in\mathbf F_p^\times .
\]
Indeed multiply \(x\) by \((x^3+75)^{(p-1)/2}\) before extracting the \(x^{p-1}\) term of the Cartier numerator. No \(x^{2p-1}\) term occurs by degree. In particular if \(v\) is the coefficient of \(x\omega_{75}\) in \(b'_*\Xi\), then
\[
 \Lambda_p=\frac{c_b K_p}{\deg b'}\,v,\qquad
 v=\sum_{P\ {\rm supersingular}}
                 \operatorname{Res}_P \big((t\circ b')\Xi\big).      \tag{5}
\]
For the first equality use \(c_b,K_p,\deg b'\in\mathbf F_p\) after reduction and take the \(p\)-th power. For the second, \(t\,x\omega_{75}\) has residue one at \(O\), whereas \(t\,y\omega_{75}\) has residue zero (equivalently it equals \(-x\omega_{75}\)). Local residues commute with separable trace and regular input points above \(O\) contribute zero. At any supersingular \(P\), if \(s\) is a good source uniformizer and \(b^*\omega_{75}=g(s)\,ds\), then
\[
        (t\circ b')(s)=g(0)s+g'(0)s^2/2+O(s^3).
\]
Indeed \(Lb(P)=0\) and \(L\) acts as the identity in a translated local parameter up to degree \(p^{2m}-1\). Moreover \(\omega_{75}=dt+O(t^2)\,dt\) at \(O\). Hence the residue in (5) uses only these two fixed jets of the modular map and the leading two Laurent coefficients of the true divided form \(\Xi\) at each supersingular point, even if the map ramifies there. This gives the complete scalar in the fixed weight-two eigenspace. The weighted sum in (5) has not been shown nonzero for infinitely many \(p\).


---

# 完整补证：真实右单位整除、全超奇异点二阶极与四个原目标系数

源稿提交 5c5984e760b52de5a027d8f2641b14a5033cc1d9，blob 23527d8c35febfe291d25d2813732bdad71985c4，主代理与另外两位代理均已全文独审。原始RC输入整体除p、全部未分歧超奇异lift、实际商同源的两Gauss–Manin导数和逐列整trace均保留；本补篇加强上文的三阶极与两jet读取为二阶极及固定模参数的第一jet，但尚不推出真实标量非零。

# A second-kind differential with double poles and four target coefficients for both original quaternionic moments

Use the actual old arrays \(W\), the fixed coefficient field \(L\), and the two ordered pairs \((225,25),(-1800,-200)\) of the [complete quaternion norm-shell identity](../notes/2026-12-08-the-fixed-weight-two-newform-in-the-complete-quaternion-norm-shells-of-both-supersingular-first-moments.md). Let \(p>7\) be a good inert prime outside the same finite exclusions, \(e=p+1,\ r=p-2,\ w=3p-1=3e-4\). Write \(\mathcal A\) for the Hasse invariant with Tate expansion one. We prove that \(H=p^{-2}T_{p,w}S\) is divisible by \(\mathcal A\) in the special fibre. The differential \(\Xi={\rm KS}(H/\mathcal A^3)\) has poles of order at most two. Its trace to \(E_{75}\) therefore uses only the tangent of the fixed modular map. We also calculate which input coefficients can occur in each such local pairing. The four coefficients are taken at the actual Frobenius quotient, with its transported old marks.

## An integral division using the full right unit

For \(q=x+jy\), right multiplication by the rational order unit \(j\) sends \((x,y)\) to \((-\bar y,\bar x)\). It preserves \(W\) on every norm shell, including the vanishing condition at the old primes. In fact \(\overline{qj}=j^{-1}\bar q\); insert the global rational element \(j\) on the left of the adelic input, using the right spherical compact at every non-old prime and the full real invariance of the weight-zero form. The \(\mathbf Q\)-linear projection onto \(L\) also preserves this equality. This argument applies to each old vector separately.

Put \(a=Nx,\ b=Ny\), and denote by \(K_+(a,b),K_-(a,b)\) the two bracket kernels with ordered weights \((p+2,1),(1,p+2)\). Then \(K_+(b,a)=-K_-(a,b)\) since \(r\) is odd, and \(e\) is even. Averaging the original sum with its right-\(j\) translate gives the characteristic-zero identity
\[
 S_1=\frac Sp=\frac12\sum_{x,y}W(x,y)
 \left(K_+(a,b)\ell_p(x)+K_-(a,b)\ell_p(y)\right)\mathbf q^{a+b},
 \qquad \ell_p(x)=\frac{x^e-\bar x^e}{p}.                       \tag{1}
\]
Here \(\ell_p(x)\) is integral since conjugation on \(\mathcal O_K/p\) acts by \(p\)-power and both \(x^e,\bar x^e\) reduce to the same norm. The divided harmonic theta series \(\sum_{x\equiv v}\ell_p(x)\mathbf q^{Nx}\) is a genuine holomorphic form at our tame level: its two weight-\(p+2\) constituents have the same scalar level, and division by \(p\) is integral on the smooth model by the expansion principle at the geometric Tate cusp. Equivalently the polynomials \(x^e,\bar x^e\) have the same even harmonic degree in the finite Weil transformation. All statements on connected components use the corresponding expansion or a fine connected enlargement as in the preceding note.

The unbracketed input has weight \(p+3\). Put
\[
 B_p=\sum_{x,y}W(x,y)(\ell_p(y)-\ell_p(x))\mathbf q^{a+b},
                    \qquad {\rm wt}(B_p)=p+3.
\]
For \(0\le j\le r\), the coefficient of \(n^j a^{r-j}\) in the bracket polynomial with \(n=a+b\) is
\((-1)^{r-j}\binom{k_f+r-1}{j}\binom{3p-3-j}{r-j}\).
This follows by expanding the powers of \(n-a\) before Vandermonde. For \(0\le j<r\) the second factor is divisible by \(p\), since it is \(\binom{2p-1+r-j}{r-j}\) with \(0<r-j<p\). At \(j=r\) the first factor is \(-1\bmod p\) for \(k_f=p+2\) and \(+1\) for \(k_f=1\). With \(\theta=\mathbf q\,d/d\mathbf q\) we obtain the integral residue identity
\[
                     2S_1=\theta^{p-2}B_p\qquad\text{in \(q\)-expansions modulo \(p\)}. \tag{2}
\]
As a homogeneous Katz-form identity it reads \(2\mathcal A^{p-2} S_1=\theta^{p-2}B_p\). Both sides have weight \(p^2+1\).

## The Hasse factor at every supersingular point

At a geometric supersingular point \(P\) of the fine tame curve, choose any integral lift of the marked elliptic curve and nonvanishing differential over the completion \(R\) of a maximal unramified extension at \(p\). For every subgroup of order \(p\) in the generic fibre let \(\phi_D:E\to E_D=E/D\) be the quotient and choose an integral local frame \(\nu_D\) near its reduction, the same Frobenius quotient \(P^{(p)}\) with all tame marks pushed forward. Fix an integral local frame \(\nu\) at \(P\) and put \(\phi_D^*\nu_D=\lambda_D\nu\).

Here are the local field and derivative estimates required below. A height-two special formal group has \(p\)-series whose first nonzero term after reduction has degree \(p^2\). At an unramified lift the intervening coefficients are multiples of \(p\). Hence all nonzero \(p\)-division parameters have valuation \(1/(p^2-1)\). More explicitly, adjoining \(\rho^{p^2-1}=p\) and putting \(z=\rho v\) in the \(p\)-series, the equation after division by \(p\rho\) reduces to \(v+u v^{p^2}\), \(u\ne0\). Each of the \(p^2\) distinct roots lifts by Hensel. The conjugation \(\rho\mapsto\zeta\rho\) multiplies the reduced labels \(z/\rho\) by \(\bar\zeta\), equal to scalar multiplication by \(a\) on the group when \(\bar\zeta=a\in\mathbf F_p^\times\): addition reduces to addition of labels and reduction is injective on the \(p^2\) points. Consequently every cyclic \(D\) and its marked quotient are defined over the subextension of ramification index \(e\) fixed by \(\mathbf F_p^\times\). The entire set of subgroups is stable under Galois. The quotient power series has simple zeros at the \(p\) points of \(D\) and is a unit times their Weierstrass product in the unit disk near its special origin, since its reduction has inseparable degree \(p\) there. Its linear coefficient is a unit times the product of the \(p-1\) nonzero parameters. This proves
\[
          v_p(\lambda_D)=1/e,\qquad v_p(t_D)\ge 1/e,                 \tag{3}
\]
where \(t_D\) is any integral target parameter vanishing at a chosen unramified lift of \(P^{(p)}\). Every local expression below is evaluated in these actual quotient coordinates.

By the weight-\(w\) geometric Hecke formula the lift of \(H\) at the source is \(p^{-2}\sum_D\lambda_D^w S_1(E_D,\nu_D)\). The normalization follows from \(S=pS_1\) and \(T_{p,w}\) having the factor \(p^{-1}\) before the isogeny sum. Each summand has valuation at least \(w/e-2=1-4/e>0\). Their sum is defined over the original unramified ring and so vanishes modulo \(p\). Applying this at every geometric supersingular point proves, by the simple zeros of \(\mathcal A\), that there is a regular form
\[
        H=\mathcal A\, H^{(1)}\pmod p,\qquad {\rm wt}(H^{(1)})=2p.   \tag{4}
\]
In particular the pullback of \(t=-x/y\) on the target \(E_{75}\) only needs its first jet in (5) of the preceding note. If \(\mathcal A=s\,\nu^{p-1}\) locally in the special fibre, \({\rm KS}(\nu^2)=v(s)\,ds\), and \(b^*\omega_{75}=g(s)\,ds\) for the fixed modular map with any actual tame depletion included, that formula becomes
\[
     \Lambda_p=\frac{c_b K_p}{\deg b'}\sum_{P\ {\rm ss}}
          g(0)v(0)\left(H^{(1)}/\nu^{2p}\right)(P).                \tag{5}
\]
Here \(b'=(1-{\rm Fr}^{2m})b\), \(K_p\in\mathbf F_p^\times\) is the explicit Cartier coefficient of \(x\omega_{75}\), and \(\Lambda_p=-12e\delta\tau_p M_{ij,p}\) is the scalar for the particular original row. This uses \(\Xi={\rm KS}(H^{(1)}/\mathcal A^2)\); its zero residues also follow from its Cartier image being holomorphic. At a ramification point of \(b\) with \(g(0)=0\) the local summand is zero.

## Four coefficients on the actual quotient

Fix integral lifts of the two local uniformizers \(s,t\) and the de Rham frames \((\nu,\eta)\), \((\nu_D,\eta_D)\), normalized to have symplectic pairing one. Use common frames around the respective residual marked points. On the target disk write \(S_1=F(t)\nu_D^w\) and write the source Hecke expression relative to \(\nu^w\). Put
\[
     \nabla_{\partial_s}\nu=a\nu+b_0\eta,\quad
     \nabla_{\partial_t}\nu_D=a'\nu_D+b'_0\eta_D,\quad
     \phi_D^*\eta_D=c_D\nu+(p/\lambda_D)\eta .
\]
The constants \(b_0,b'_0\) are local units by Kodaira--Spencer. The entry \(c_D\) is integral since the subgroup extends to a finite flat subgroup of the good elliptic model and the isogeny acts on integral de Rham cohomology. On the generic fibre choose the local branch through \(D\); the degeneracy map to the source is étale there. Horizontality of its pullback gives, by equating the two coefficients of \(\nabla(\phi_D^*\nu_D)\),
\[
 t_D'=\frac{\lambda_D^2 b_0}{p b'_0},\qquad
 \lambda_D'=\frac{\lambda_D^2 b_0 c_D}{p}
            +\frac{\lambda_D^3 b_0 a'}{p b'_0}-\lambda_D a .       \tag{6}
\]
Here primes on \(t_D,\lambda_D\) denote source differentiation, and \(a',b'_0\) are target connection entries, evaluated at \(t_D\). In particular \(v_p(t_D'),v_p(\lambda_D')\ge 2/e-1\).

Let \(F_j=[t^j]F\). The finite functional giving \(H^{(1)}(P)/\nu^{2p}\) in the chosen coordinate \(\mathcal A/\nu^{p-1}=s\) is the reduction of
\[
   p^{-2}\sum_D\sum_{j=0}^3 F_j
       \left(w\,\lambda_D^{w-1}\lambda_D't_D^j
              +j\,\lambda_D^w t_D^{j-1}t_D'\right).                 \tag{7}
\]
Interpret the second term as zero when \(j=0\). Indeed \(H(0)=0\bmod p\) and this is the derivative of its local coefficient at \(s=0\), up to the discarded tail. The derivative of the full pullback section is a rigid convergent sum on each generic branch. For each \(j\) the valuation of each term including \(p^{-2}\) is at least \((j-3)/e\), by (3) and (6). The series of differentiated target terms converges at \(t_D\) by this same bound. For \(j\ge4\) the total Galois-stable sum has positive valuation and belongs to the unramified field, hence is zero modulo \(p\). For \(0\le j\le3\) the lower bound is strictly greater than \(-1\); the trace of each column is integral. Replacing any one of the four coefficients by a different lift of the same residue also changes (7) by a multiple of \(p\). This proves that the four coefficients of \(S_1\bmod (p,t^4)\) on this actual target suffice, including its true tame character. In a different parameter one divides the derivative in (7) by the unit derivative of \(\mathcal A/\nu^{p-1}\). All choices of lift and coordinates give the intrinsic expression (5).

The inputs in (7) vary with \(p\): (2) identifies them with the homogeneous divided differential operator on the actual norm theta series. Equations (4)--(7) establish a uniform bound of four on the number of local target coefficients and a first-jet formula for the fixed map. The nonvanishing of the resulting weighted sum for infinitely many \(p\) remains unresolved.



---

# 补篇续证：消去固定权四分量并精确校准非零读取

续证源稿提交 f2b81f3e2f724c9806fdd746f4a04d761fa1a078，blob 5f564c0e243fbe3495a86c46418dbd5af7c8383f。主代理及两位代理已全文独审。固定整Hecke多项式证明原标量杀掉整个 Hasse 乘权四子空间；真实Frobenius/Verschiebung结点的两微分因子则给出 θf75 基准的投影恰为1。该读取本身非零，两个真实B_p的投影仍须另证。


## The fixed weight-four subspace and the normalization on \(\theta f_{75}^{[M]}\)

Write \(f=f_{75}^{[M]}\) in its original rational \(q\)-normalization. All exclusions below enlarge the fixed finite set only. For a realized input, including a difference of two inputs, set \(D=S_1\bmod p\), and keep the homogeneous relation \(2D\mathcal A^{p-2}=\theta^{p-2}B\). The physical scalar vanishes on differences for which \(B\) belongs to \(\mathcal A M_4\); on the comparison input \(B=\theta f\) its geometric projection has value exactly one. Here is a proof of both assertions.

First specify the projection when the entire Cartier output has not already been identified with a multiple of \(f\). For any of the differentials of at most double pole on the supersingular divisor used here set
\[
 I(\xi)=\sum_{P\ {\rm ss}}\operatorname{Res}_P((t_{75}\circ b')\xi),\qquad
 {\cal L}(\xi)=\frac{c_b K_p}{\deg b'} I(\xi).
\]
The sum evaluates the double polar coefficients of \(\xi\) against the cotangent values of \(b^*\omega_{75}\) at the same points; changing any linear local test by a term of order at least two has no effect. Simple polar parts give zero. The trace to \(E_{75}\) has poles only at \(O\), of order at most two, hence its Cartier image is holomorphic and
\[
       b'_*\mathcal C\xi
           =(\deg b'/c_b)\,{\cal L}(\xi)^{1/p}\omega_{75}.
\]
This is the same calculation with \(x\omega_{75}\) as in the preceding note. It applies also before one knows whether individual residues of \(\xi\) vanish, because its trace has a single possible pole and \(t_{75}\) vanishes at that pole.

The functional \(I\) has good Hecke eigenvalues \(a_\ell(f)\). Indeed its local pairing is that between a double polar differential modulo simple poles and a cotangent value. For an étale change of parameter the two factors transform by inverse scalars. At a prime \(\ell\) away from the tame level and \(p\), the correspondence is étale on both sides above the supersingular points. On differentials its action is pullback on the quotient side followed by trace on the source side: the factor \(\ell^{-1}\) in the weight-two formula is exactly the Kodaira--Spencer change for the isogeny. Dividing the higher-weight numerator by the appropriate power of the Hasse invariant commutes with this operation in characteristic \(p\), since the Hasse section is compatible with pullback of frames under a prime-to-\(p\) isogeny. Thus the adjoint in this local pairing is the transposed Hecke correspondence on \(b^*\omega_{75}\), equivalently \(\langle\ell\rangle^{-1}T_\ell\). The fixed form has trivial diamond and is an eigenform at every such prime. This proves the assertion without inferring an eigenrelation on two meromorphic functions from their values at a single cusp.

Suppose \(B=\mathcal A G\) for \(G\in M_4\), on the original fixed tame level. There is a *fixed* polynomial \(P\) in finitely many good Hecke operators separating this space from the system \(\ell\mapsto\ell a_\ell(f)\). To see this, work first over a fixed number field containing the eigenvalues of the full characteristic-zero weight-four space, including Eisenstein series and old multiplicities. No constituent has the specified system of traces at all good primes: the semisimplified representation of the cyclotomic twist of \(f\) has Hodge--Tate weights \(\{1,2\}\), whereas every weight-four constituent has weights \(\{0,3\}\), also for the sum of the two Eisenstein characters. Chebotarev and equality of traces would identify these semisimplifications. Use a fixed auxiliary prime for the Galois representations, independently of the study prime. For each constituent choose a good prime at which a trace differs. A product of the corresponding linear factors, to sufficiently large fixed powers to kill any generalized space, annihilates \(M_4\); it is nonzero at the indicated twisted trace system. Outside a finite set this value is a unit, and the same fixed polynomial kills the full residual \(M_4\). Indeed coherent cohomology and base change on the fixed proper tame model identify that space with the reduction of a fixed characteristic-zero lattice outside finitely many primes. Exclude the finitely many primes used in the polynomial or in the coefficient lattice. One can take all coefficient conjugates upon choosing separating primes for all constituents: equivalently one can work throughout over a fixed larger unramified coefficient field at the study prime.

In weight \(w\) use \(P((\ell T_{\ell,w})_\ell)\). The \(q\)-expansion formula gives \(\ell T_{\ell,w}\theta^{p-2}G=\theta^{p-2}T_{\ell,4}G\bmod p\), including the diamond term, since \(w-4-2(p-2)=p-1\). Consequently \(P((\ell T_{\ell,w})_\ell)S_1=pC\) with \(C\) an integral tame form. Applying the same polynomial to \(H=p^{-1}T_{p,w}S_1\) gives \(T_{p,w}C\). Its reduction has filtration at most \(p+1\), by \(w(UC)\le p+(w(C)-1)/p\) and the weight congruence \(w(UC)\equiv2\bmod p-1\). Thus in the weight-\(w\) bundle it has at least two Hasse factors, so the corresponding divided differential has at most simple supersingular poles. Its \(I\) is zero. Hecke equivariance now gives
\[
         P((\ell a_\ell(f))_\ell)\,I(\Xi)=0,\qquad I(\Xi)=0 .       \tag{8}
\]
In particular for either physical input, nonzero \(\Lambda_p\) requires a nonzero projected component of the genuine supersingular quotient \(M_{p+3}/\mathcal A M_4\).

We compute the normalization on one explicit class of that quotient. The supersingular coefficient \(a_p(f)\) is zero and \(Uf=-p V f\) exactly in characteristic zero. This remains true after the fixed tame depletion. Hence \(U f\bmod p=0\) and \(\theta^{p-1} f=f\) in \(q\)-expansions modulo \(p\). The input \(B=\theta f\) therefore gives \(S_1=\mathcal A^3 f/2\) in weight \(3p-1\). For the comparison use the two integral forms
\[
 H_h=p^{-1}T_{p,w_h}(E_{p-1}^{\,h} f),\qquad
 w_h=h(p-1)+2,\qquad
 \Xi_h={\rm KS}(H_h/\mathcal A^h),\qquad h=2,3,                  \tag{9}
\]
where \(E_{p-1}\) is the normalized holomorphic Eisenstein lift. The geometric input for the stated normalization is \(\Xi_3/2\). Changing its chosen characteristic-zero lift of \(S_1\) by \(pC\) adds the already harmless \(T_{p,w}C\). The \(p\)-integrality in (9) follows from \(Uf=-pVf\) and \(E_{p-1}\equiv1\bmod p\) at the cusp. In the same cusp put \(E^\circ=(E_{p-1}-1)/p\), and define the meromorphic differential \(Y\) by its expansion \((U^2(E^\circ f)\bmod p)\,d\mathbf q/\mathbf q\). Its existence, with the inverse coefficient Frobenius if needed, follows from either of these global Cartier identities:
\[
                   \mathcal C\Xi_h=-{\rm KS}(f)+hY .               \tag{10}
\]
Indeed the huge \(p^{w_h-1}V\) correction disappears after division by \(p\), and \(E_{p-1}^h=1+hpE^\circ\bmod p^2\) in the Tate expansion. Both \(f\) and this expansion of \(E^\circ\) have rational coefficients. This calculation by itself need not identify the full \(Y\) with \(f\).

We compare the double polar parts of the two differentials in (9). At a supersingular point with fine tame marks use the crossed Frobenius and Verschiebung branches of the order-\(p\) correspondence, over the completed unramified ring. In the standard nodal description (Katz--Mazur, *Arithmetic Moduli of Elliptic Curves*, chapter 13, including the crossings theorem and the \(\Gamma_0(p)\) moduli problem), take as coordinates the differential factors \(\lambda,\mu\) of the isogeny and its dual, so \(\lambda\mu=p\). Here is why these particular factors give parameters. On the special Frobenius branch \(\lambda=0\) and \(\mu\) is the source Hasse invariant times a unit; conversely on the Verschiebung branch \(\mu=0\) and \(\lambda\) is the target Hasse invariant times a unit. These zeros are simple at the supersingular point. Thus they generate the maximal ideal of the regular node, and the exact duality product gives the indicated integral presentation. This use of a fine level avoids the thickness of the unmarked coarse curve.

Choose source and target local coordinates \(s,t\) whose reductions are the corresponding Hasse sections evaluated on the chosen frames. On the \(\mu=0\) component identify the source with the Frobenius twist of the target. If that identification sends \(\nu_t^{(p)}\) to \(c\nu_s\), then
\(\lambda=c\,t\) and \(s=c^{p-1}t^p\) there. The nonvanishing frame conversion \(c\) need not be constant along the branch. In particular the coefficients of \(\lambda\) in \(t\), and of \(\lambda^p\) in \(s\), have the *same* residual value \(r_0=c(0)^{-1}\). On the opposite branch \(s=d_0\mu+O(\mu^2)\), \(d_0\ne0\), with no prescribed frame sign.

At a branch over an integral lift with \(s=0\), \(v_p(\lambda)=1/e\) as above. Write \(\sim\) for equality of the leading terms at this valuation. Lifting the branch expansions to the node gives
\[
     \lambda^e/p\ \sim -d_0/r_0,\qquad
     {d\lambda\over ds}\ \sim-{\lambda^2\over d_0p},\qquad
     t\sim r_0\lambda,\qquad {dt\over ds}\sim r_0\,{d\lambda\over ds}.  \tag{11}
\]
For detail, along \(\mu=p/\lambda\), the two leading terms of \(s\) are \(r_0\lambda^p+d_0 p/\lambda\), both of valuation \(p/e\). Pure terms of higher degree on the branches, mixed terms, and \(p\)-corrections to their coefficients have strictly larger valuation. The derivative of the second term with respect to \(\lambda\) has valuation \((p-1)/e\); differentiating the first term brings an extra \(p\). Each term of the remainder has valuation after differentiating at least its original valuation minus \(1/e\), strictly larger than \((p-1)/e\). For \(t\), the single leading term has valuation \(1/e\) and the differentiated remainder has positive valuation. These arguments apply also to the actual Eisenstein coefficient \(E_{p-1}(E_D,\nu_D)=t_D+O(p)\); differentiating the integral target \(p\)-correction adds \(p O(1)\,dt_D/ds\).

The target value \(f(E_D,\nu_D)\) reduces at all these quotients to the target coefficient \(f(P^{(p)},\nu_t)\). In the derivative of a summand for \(H_3\), the derivative hitting this last factor contributes positive valuation, as do the higher terms discarded in (11). Compare the coefficient of \(f(P^{(p)},\nu_t)\) in that derivative with its coefficient in \(H_2(0)\). Before tracing, the latter coefficient has valuation zero since \(p^{-2}\lambda^{2p}t^2\) does. The ratio of leading factors is
\[
    (3p+2) r_0 \lambda^{p-1}{d\lambda\over ds}
              \ \sim\ (3p+2)\ \equiv 2\pmod{\mathfrak m}.
\]
This compares coefficients and so also treats a zero of \(f\) at the marked point. The trace belongs to the unramified ring in both cases. Consequently \(H'_3(0)=2H_2(0)\bmod p\). Also \(H_3(0)=0\bmod p\), by the same isogeny bound as in (4). The local divided differentials now give
\[
                    \Xi_3-2\Xi_2
                  \ \text{has at most simple supersingular poles}.    \tag{12}
\]
All are sent to \(O\) by \(b'\). Its trace is holomorphic on \(E_{75}\) (a single possible simple pole of a differential has residue zero), and the Cartier operator on the holomorphic line there is zero. Applying the trace to (10) and using (12) proves
\[
 b'_*(Y)=b'_*{\rm KS}(f),\qquad
 b'_*\mathcal C(\Xi_3/2)=b'_*{\rm KS}(f)
                     =(\deg b'/c_b)\omega_{75},\qquad
                     {\cal L}(\Xi_3/2)=1 .                           \tag{13}
\]
This fixes the normalization on the actual \(\theta f\) line of the supersingular quotient. The two old inputs in (1) still require their own component in this pairing. Equation (13) certifies that the pairing itself is nonzero for every sufficiently large inert study prime.


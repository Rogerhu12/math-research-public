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

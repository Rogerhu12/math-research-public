# Both ideal classes in the two-pivot angular coefficient and the unramified quartic periods

**Status: proved intermediate result.** All coefficient identities retain the original physical marks. The nonzero fixed toric reference periods do not yet prove nonvanishing of the original angular reading for infinitely many study primes.

Put $d=219,\ k=\mathbf Q(s),\ s^2=-d$, with the physical auxiliary ray and the primitive binary coefficient of index $dq$ in R57.151–158. Work over $R=\mathbf Z/p^e$, $p^e\mid q-1,\ p>3$, with the same finite exclusions as in R57.158, adjoining a fourth root of unity $\zeta$ when needed. Write $J$ for the original angular homomorphism. Let $\mathfrak p=(5,s+1)$, $\mathfrak c=\bar{\mathfrak p}/\mathfrak p$ and $\omega(\mathfrak p)=\zeta$, so $\omega$ generates the ordinary class character group of $k$. The normalized level-32 form and its Hamiltonic transfer are those of $E_1$. Every angular equality below is at this actual first physical coefficient, including its full bad-prime multiplicities.

Twist the first **integral ideal** of the full radial convolution by $\omega^\alpha(\mathfrak a)$, $0\le\alpha<4$. Apply the four fixed split-five translates exactly as in R57.158, with the twist still evaluated on the original integral ideal. For $s_1\in\mathbf Z/4$, take their sum after multiplying the $t$-th by $\zeta^{s_1t}/4$. Set $x=s_1+\alpha,\ y=\alpha\bmod4$, and call the resulting first coefficient $K_{x,y}$. Thus its two inducing characters before taking the $E_1$ tensor are $\lambda\omega^\alpha,(\lambda^c)^{-1}$, with $\lambda/\lambda^c=\omega^{s_1}(\chi_{-4}\circ N)^{e_2}$. In the rational tensor product the two induced constituents have class labels $y,x$, the latter also carrying the indicated dyadic norm twist. A common rational $\chi_{-4}$ twist of the $E_1$ representation is absorbed by its Gaussian endomorphism.

There are actual coefficients $U,V,W$ with the following matrix (order $0,1,2,3$ on both axes):
$
 (K_{x,y})=
 \begin{pmatrix}
 0&U&U&U\\
 U&V&(V+W)/2&V\\
 U&(V+W)/2&W&(V+W)/2\\
 U&V&(V+W)/2&V
 \end{pmatrix},
 \qquad U=J(B_q)/3.                                                   \tag{1}
$
Each individual dyadic sector $e_2=0,1$ is **half this matrix**. In particular adding the nontrivial genus factor on the first leg gives the physical $U$ when the original shift sector is the same genus character. Using a quartic shift instead gives the entry $(V+W)/2$. The latter has two nontrivial class labels. We compute the ordinary toric periods of all three nontrivial class characters below.

## The actual first and second ideal

Identify Hamilton pure quaternions with $\mathbf Q^3$, put $m_0=(-5,5,-13)$, and embed $s\mapsto m_0$. Put $j_0=i+j$, so $j_0^2=-2$ and $j_0s=-sj_0$. Let $\mathcal M$ consist of the 96 integral pure quaternions of norm $d$. Write $m_u=g_u^{-1}m_0g_u$. We use the four $G_t$ of R57.158, $0\le t<4$. Right multiplication by a Hurwitz norm-one unit applies any cyclic permutation and any even coordinate sign change. These twelve rotations of each of the four pivots are disjoint. Negating all these 48 points supplies the other 48, by left multiplication of each $g_u$ by $j_0$. For instance the four base vectors are
$
 (-5,5,-13),\quad(7,1,-13),\quad(7,-11,7),\quad(-13,1,7).
$
Their cyclic and even-sign orbits and the negatives exhaust the integer solutions, as one also sees from the three absolute shapes $(5,5,13),(1,7,13),(7,7,11)$. Give the first 48 the label $\delta_u=0$, the negatives $\delta_u=1$. This is the parity of $v_2(Ng_u)$.

In the two $m_0$-eigenaxes at 5 the lattice $g_u\mathbf Z_5^2$ is diagonal, with exponents $a_u,b_u$ indexed by $\mathfrak p,\bar{\mathfrak p}$. Put $I_u=\mathfrak p^{a_u}\bar{\mathfrak p}^{b_u}$ and $t_u=a_u-b_u\bmod4$. The oriented split-five calculation of R57.158 gives $t_u=t$ on the orbit of $G_t$; left multiplication by $j_0$ swaps the exponents. In particular $t_{-u}=-t_u$. The foregoing labels may be read from these fixed representatives. They are also unchanged by permissible changes of representative supported at $2,5$: the ratio on the left lies in $k^\times$, at 2 its rational norm has even valuation, and the extracted ideal over 5 changes only by a principal ideal after removing the principal inert power of 2.

For a normalized norm-$q$ row $\beta$ set $r=m_u\cdot\beta^\dagger m_v\beta$ and
$
 \Delta=g_v\beta g_u^{-1}=X+Yj_0,\qquad A=(dq-r)/2,\quad B=(dq+r)/4 .
$
The old rational vector associated to this pivot is $n=g_u(\beta^\dagger m_v\beta)g_u^{-1}=(Ng_u/Ng_v)\Delta^\dagger m_0\Delta$. Its old plane coordinate satisfies $\theta(j_0)=s/2,\ \theta(m_0\times n)=-s\theta(n)$ by R57.151. As $\Delta^\dagger s\Delta=(NX-2NY)s+2s\bar X Y j_0$, this gives exact identities
$
 A=2d(Ng_u/Ng_v)NY,\quad B=(d/2)(Ng_u/Ng_v)NX,\quad
 \theta=d(Ng_u/Ng_v)X\bar Y.                                         \tag{2}
$
There are no zero legs: the primitive shell line modulo $q$ is isotropic and the orthogonal plane of the norm-$d$ pivot is anisotropic. Thus $q\nmid r$, so $q\nmid AB$. Of each pair $\pm m_v$ exactly one gives odd $A$, since the two $A$'s sum to the odd $dq$. Its index has $\delta_u\ne\delta_v$ by (2) and evenness of the valuation of a rational norm at inert 2. When $A$ is odd, $B$ is integral by $A+2B=dq$.

Write $e=v_2(Ng_u)-v_2(Ng_v)$. On this half the two integral ideals are literally
$
 \mathfrak a=(\bar Y)(s)(2)^{(1+e)/2}\,I_u/\bar I_v,\qquad
 \mathfrak b=(X)(s)(2)^{(-1+e)/2}\,I_u/I_v.                            \tag{3}
$
Their norms are $A,B$, by the fixed supports of $Ng_u,Ng_v$. At 5, $\Delta$ sends $g_u\mathbf Z_5^2$ into $g_v\mathbf Z_5^2$. Its two diagonal entries are the two components of $X$; the off-diagonal entries are those of $Y$, up to the units from the invertible axis swap $j_0$. Thus $X\in I_v/I_u,\ Y\in I_v/\bar I_u$ locally, exactly the required integrality. At each of $2,3,73$ there is just one prime, so the already integral rational norms give integrality. Elsewhere the two projections are integral in the Hamilton order, since its $k+k j_0$ splitting has denominator supported on $2d$; all $g$'s are units there. The ideal product is $(\theta)(I_u/\bar I_u)$ by (2), because $I_u\bar I_u=(5^{a_u+b_u})$. Its corrected product is the original shifted condition. These integral ideals are unique: $(A,B)\mid dq$, $q\nmid AB$, and the common odd factors of $d$ are ramified, each admitting just one assignment with the specified norms. This also pays arbitrarily large 5-valuations and the two ramified legs without replacing them by unit residues. In particular
$
           [\mathfrak a]=[\mathfrak p]^{t_u+t_v},\qquad
           [\mathfrak b]=[\mathfrak p]^{t_u-t_v}.                       \tag{4}
$
For an additional oriented 11-step replace $I_u$ by its product with the corresponding ideal for the two 11-eigenaxes; the proof of (2)–(4) is identical. In (4) its class enters $t_u$. The two prime ideals above 11 have classes $[\mathfrak p]^{\pm1}$: the norm-11 element of the form $(5,1,11)$ at $(0,1)$ identifies their unordered pair. Equivalently the two integral pivots in the mixed table below have exactly the two required adjacent indices.

## The two finite endpoints and the projector

Let $c(m)$ be the dyadic colour of the old mark. Put $w_h(m)=4{\bf1}_{c(m)=h}-1$ and let $\chi$ run over the three nontrivial characters of the four-colour group. On each of the halves $\delta=0,1$ the four class rows $t=0,1,2,3$ have the following populations at colours $0,i,j,k$:
$
        \begin{pmatrix}12&0&0&0\\0&4&4&4\\0&4&4&4\\0&4&4&4\end{pmatrix}.
$
This follows by the twelve rotations, with $c(-m)=c(m)$. Write $I(x)={\bf1}_{x\ne0}$. One consequence used for each $\chi$ is
$
 \sum_{\delta_u=0}\zeta^{xt_u}\chi(c_u)=16 I(x),
 \qquad
 \sum_{\delta_v=1}\zeta^{yt_v}\chi(c_v)=16 I(y).                        \tag{5}
$

Use the rank-one matrix $\beta\bmod q$ in $B\otimes\mathbf F_q=M_2(\mathbf F_q)$. As $\beta^\dagger$ is its adjugate, the bilinear function $(m_u,m_v)\mapsto m_u\cdot\beta^\dagger m_v\beta\bmod q$ factors into two linear slot functions times a nonzero scalar. Every slot here is nonzero on these old marks. Since $A=-r/2\bmod q$ and $J(-1)=0$, their angular values split canonically as
$
       J(A_{u,v,\beta})=\ell_\beta+F_\beta^+(m_u)+F_\beta^-(m_v).         \tag{6}
$
Here extend $J(A)$ to both orientations by $J(-r/2)$, take $\ell_\beta$ to be its mean over all old $u,v$, and take each $F$ to have mean zero on all 96 old marks. These averages are integral over $R$. This fixes all projective scalar ambiguities. Both endpoint functions are even in their argument. Transposition gives $F_{\beta^\dagger}^+=F_\beta^-$, $\ell_{\beta^\dagger}=\ell_\beta$; the involution preserves both the entire representative set and $h_\beta$.

On the physical integral side of the unramified 5-translate, its old weight on $\beta^\dagger m_v\beta$ is
$
  \sum_{\chi\ne1}\chi(c_u)\chi(h_\beta)\chi(c_v).
$
For the listed $G_t$ this is R57.158's shift, since $c(m_t)=h_t$. For the other eleven members of its tetrahedral orbit, rotate the whole sum, including every $\beta$, $m_v$, and the three characters. The factor $\zeta^{\alpha(t_u+t_v)}$ is unchanged under these even rotations. All twelve sums are equal. Averaging over them and taking the four-moment projector gives exactly
$
 K_{x,y}={1\over48}\sum_{\substack{\delta_u=0,\ \delta_v=1\\\beta,\chi\ne1}}
  \zeta^{xt_u+yt_v}\chi(c_u)\chi(h_\beta)\chi(c_v)\,J(A_{u,v,\beta}).    \tag{7}
$
There is no factor $1/2$ in (7) since the actual odd half has already been selected.

Define
$
 L_*={16\over3}\sum_{\beta,\chi\ne1}\chi(h_\beta)\ell_\beta,\qquad
 Z_x={1\over3}\sum_{\delta_u=0,\beta,\chi\ne1}
              \zeta^{xt_u}\chi(c_u)\chi(h_\beta)F_\beta^+(m_u).
$
Taking the two endpoint sums in (6), (5) gives
$
 K_{x,y}=I(x)I(y)L_*+I(y)Z_x+I(x)Z_{-y}.                               \tag{8}
$
Indeed the $\delta=1$ half is the negative of the $\delta=0$ half with opposite class, and row transposition swaps the two $F$'s. Also $Z_1=Z_3$: apply the signed transposition $(x,y,z)\mapsto(y,x,-z)$, an integral rotation of spin norm 2, then negate the old mark. The signed transposition comes from the quaternion $i+j$; as a right rotation it changes $\delta$ and preserves the odd ideal index. Negation changes $\delta$ back and reverses the index. Rotate the quaternion rows by the same proper rotation and relabel the three colours. The mean-normalized $F$ is invariant under the simultaneous change and under negation of its old argument. At $x=0$, (7) with no twist on the class-zero other end and R57.158 (2) give $Z_0=J(B_q)/3$; equivalently this follows from the original three equal dyadic character readings. Set $V=L_*+2Z_1,\ W=L_*+2Z_2$. This proves (1) with all frame terms present.

For completeness the two mixed 11 choices after each of $G_t$ are exactly the eight rows in R57.158. At this coefficient their individual moments are zero for **each first-leg class character**. Here a separate check is necessary because the earlier per-line balance alone no longer implies that conclusion. For each of the eight mixed $g$, namely $G_t$ times the listed norm-11 pure quaternion, let $m(g)=g^{-1}m_0g$. Its true half is $\delta_v=1$. For every possible row colour $h$, the weight on $v$ is $4{\bf1}_{c(gm_vg^\dagger)=h}-1$. Indeed conjugating $\beta$ by an odd integral $g$ preserves $h_\beta$, since $\beta\equiv1+2B\bmod4$ and the Lipschitz ring modulo 2 is commutative. Division by a common odd scalar does not affect the pair colours. Use (6), and group each $\sum_{\beta:h_\beta=h} F_\beta^-(m)$ by the pair consisting of the absolute shape of $m$ and the absolute coordinate at the axis $h$ (for $h=0$ use the shape alone). Simultaneous proper signed permutations of the marks and rows, and evenness in the mark, justify this grouping. The same grouping applies to the plus endpoint after transposition; $\sum_{\beta:h_\beta=h}\ell_\beta$ only distinguishes $h=0$.

On the four 5-translates for either fixed 11 orientation perform the following finite check. For each $h$, each old $v$ of the indicated half, and each $t=0,1,2,3$, add
$
 (4{\bf1}_{c(gm_vg^\dagger)=h}-1)
              \zeta^{s_1t_{m(g)}+\alpha(t_{m(g)}+t_v)}
$
to the $\ell$-key of $h$ and the two $F$-keys of $(m(g),h),(m_v,h)$. Every resulting coefficient is zero in $\mathbf Z[i]$, for every $s_1,\alpha$. The exact loop in the certificate uses only 48 old marks, four colours and the four fixed quaternions per orientation. The common 11 class multiplying all four terms has already been absorbed in $t_{m(g)}$, which is $t+1$ or $t-1$ for the two orientations. Fourier inversion also gives the individual zero moments. The old class at 11 acts by $\nu(\mathfrak r)^{-1}(-1)^{e_2}$, while the class on the extra first-leg twist is still evaluated on the actual integral first ideal. Consequently the integral two-term idempotents give $K_{x,y}/2$ for both $e_2$. The fixed local types in R57.158 were established with the full old weight before applying any character split. Adding an unramified first-leg character does not change them.

## The four original class marks and the central values of the reference characters

Use Tian, Yuan and Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), Theorem 2.4, Lemma 2.5, the local proof of Theorem 2.6 and Theorem A.4 ([author PDF](https://web.math.princeton.edu/~shouwu/publications/cn.pdf)). Their Hamilton order is the Hurwitz maximal order $\mathcal O$. There are eight dyadic points $1+2z,\ z\in\mathcal O_2/(\mathbf Z_2+2\mathcal O_2)$. The six functions of Theorem 2.4 are genuine $E_1$-vectors. On an integral unit $v$, choose a Hurwitz norm-one unit $h$ with $h^{-1}v=1+2z$, then
$
 f_\Delta(v)=(-1)^{\operatorname{Trd}(\Delta z)},\qquad
 2\Delta=i-j,i+j,j-k,j+k,k-i,k+i.
$
The allowed choices give the same value. For the actual embedding $s=m_0$, let
$
                         f=f_{(i+j)/2}+f_{(j+k)/2}+f_{(k-i)/2}.
$
The subscript signs here reflect the specified embedding. Put $\varpi=(1+m_0)/2$. To verify the vector and its four marks, take the twelve $a+b\varpi\bmod4$ with $a,b$ in $\{0,1,2,3\}$ of which at least one is odd. They are all the units of the unramified quadratic order modulo four. On the eight representatives $1+2z$ with $z$ in the binary span of $i,j,(1+i+j+k)/2$, right multiplication by each of the twelve leaves $f$ unchanged. At class $t$ use the split-five idele with axis index $5^t$. Left clearing by the rational quaternion $G_t^{-1}$ makes the 5-component maximal-integral and gives dyadic coordinate $G_t^\dagger$, up to its rational scalar. Left clearing changes no other odd maximal order condition. On each of the twelve elements $G_t^\dagger(a+b\varpi)$, one obtains the same entry in
$
                             \big(f(C^t)\big)_{t=0}^3=(3,-1,-1,-1).   \tag{9}
$
For a direct finite certificate, the four by six matrix of unit sums of $f_\Delta$ is the column $(12,-4,-4,-4)^t$ times the row $(0,1,0,1,1,0)$. This computation uses the actual $G_t$, without matching a shape count to an unspecified toric vector. The embedding is optimal since $\varpi$ lies in $\mathcal O$ and generates the maximal quadratic order. The local toric line is precisely Tian–Yuan–Zhang's unique invariant line for an unramified quadratic extension at 2. The 2-component of *every* unramified class character here is trivial because the local uniformizer $2$ is a global principal ideal. At 2 the order $\mathcal O_{k,2}+4\mathcal O_2$ has index 16 in the maximal order (the optimal quadratic submodule is saturated). Its reduced discriminant is 32 and its unit group is $\mathcal O_{k,2}^\times(1+4\mathcal O_2)$. Thus the computed invariant vector is the correct order-fixed Gross–Prasad vector. The other local vectors are maximal-spherical and the weight-two archimedean transfer is constant. These give one Gross–Prasad vector for all four characters. Its norm squared in the probability normalization times the volume two is 6 (two values 3 and six values $-1$ on the eight points).

Therefore the unweighted period is zero and the integer class sum against each of $\omega,\omega^2,\omega^3$ equals 4. Theorem A.4 applies to these finite-order characters, including the two nonreal ones. All factors other than the central value agree: their conductors are one, the same vector and Petersson norms occur, and $(32,219)=1$ so no finite common-level Euler factors are deleted. In the arithmetic normalization,
$
 L(E_1/k,\omega,1)=L(E_1/k,\omega^{-1},1)
     = L(E_1/k,\omega^2,1)=L(E_1\otimes\chi_{-3},1)L(E_1\otimes\chi_{73},1)
     \ne0.                                                             \tag{10}
$
The final factorization is Artin formalism for the genus character of $-219=(-3)73$. Analytic nonvanishing in (10) follows directly from (9) and Theorem A.4. In particular the toric normalization of these fixed reference values is a unit at all sufficiently large study primes. The local dyadic norm twist $\chi_{-4}\circ N$ gives the same $L$-function by the rational self-twist of $E_1$.

There is also a marked use of (9) before expanding the class spectrum. Put $f_u=4[t_u=0]-1=4[c_u=0]-1$. For each nontrivial colour character $\chi$, each $x,y\ne0$, define the following finite sum on the same genuine marks:
$
 M_\chi(x,y)=
 \sum_{\delta_u=0,\ \delta_v=1,\ \beta}
  \zeta^{xt_u+yt_v} f_u\,{\chi(c_v)\over f_v}\chi(h_\beta)\,J(A_{u,v,\beta}).
$
All denominators divide three. For fixed $y\ne0$, the second endpoint has total zero since its four untwisted class totals are all 4. The first endpoint has total 48 for $x\ne0$. Hence (6) kills both $\ell_\beta$ and $F_\beta^+$ separately on each row, giving
$
 M_\chi(x,y)=48\sum_{\delta_v=1,\beta}
                  \zeta^{yt_v}{\chi(c_v)\over f_v}\chi(h_\beta)F_\beta^-(m_v).
$
Since $\sum_{y=1}^3\zeta^{yt_v}=f_v$, summing over the three nontrivial $y$'s now recovers
$
                      {1\over48}\sum_{y=1}^3 M_\chi(x,y)=J(B_q)/3.       \tag{11}
$
This is an endpoint-weighted angular reading. At the second end $\chi(c)/f(c)=1/3+\sum_{\chi'\ne1}\chi'(c)/3-\chi(c)$. In particular extracting fixed nontrivial toric labels in this marked sum uses a changed old function. Formula (8) gives the actual unmodified convolution coefficients; (11) does not supply an identification of their nontrivial-by-nontrivial block with $U$.

For $q=157,\ p=13,\ J(5)=1,\ \zeta=5\bmod13$, the certificate takes all 158 primitive quaternion rows and all 48 admitted signs on each of the fixed source pivots. At the rows $\alpha=0,1,2,3$ and columns $s_1=0,1,2,3$ it gives
$
 \begin{pmatrix}0&2&2&2\\0&12&0&2\\11&12&2&12\\0&2&0&12\end{pmatrix}.
$
It verifies both 11 choices integrally as linear functionals, independently of this auxiliary prime. On this prime $U=2,\ V=0,\ W=11$ and the mixed reference coefficient is $12$. Nonvanishing of the ordinary class sums in (9) leaves the angular reading $U$ for infinitely many study primes open.

## Reproducible finite certificate

The exact finite loops used above are in [the certificate](../scripts/r161-two-ideal-classes-and-the-original-quartic-toric-periods.mjs). The root session independently executed the complete script at 2026-12-09 04:04:01 UTC. All 158 original norm-157 rows, all sixteen projectors, both integral norm-11 functionals, the eight dyadic points and all twelve quadratic units passed. Only the script is stored; its regenerable console output is not a separate artifact. The proof of the general angular identities is (2)–(8); this finite prime calculation checks the normalization, and does not provide an infinitude argument.

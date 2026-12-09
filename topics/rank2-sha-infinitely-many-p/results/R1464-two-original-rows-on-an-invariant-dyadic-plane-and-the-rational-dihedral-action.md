# R1464 — 两条原行的二进不变平面与真实有理二面体作用

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-two-native-rows-on-an-invariant-dyadic-plane-for-the-norm-sixteen-comparison.md)。以下保留全部证明正文。

# A fixed midpoint vector and the two native rows of the norm-sixteen comparison

Use the ordinary split study ray, algebra $K+jK$, prime $p$, unit root and period convention of [the complete norm-sixteen computation](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md). Thus $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, $j^2=-1$, $jz=\bar z j$, and $h=\delta+jy$, $y=4+\omega$, $h^2=-16$. Write $H(t)=(\delta t-\bar y)/(yt-\delta)$ for the involution on the split study tree. The first version took the functions $\chi(z)$ for the actual toric labels $\chi$ in the column models at two and five. In these models the action is $R(g)F(z)=J(g^{-1},z)F(g^{-1}z)$, where $J$ is the real spherical multiplier on the norm-sixteen involution. Before restoring the determinant twist the physical vector of label $\chi$ is $F_\chi(z)=\bar\chi(z)$: on the compact torus $R(t)F_\chi(z)=\chi(t)F_\chi(z)$. The corrected coefficients below conjugate the local Fourier coefficients at two and five. The ternary basis is given by the action of the representation itself. In particular the five coefficients in (9) have changed in the first, second and fifth positions. The elliptic curves in each position use the original toric labels. The real matrices (8), (10) and (11) retain their entries.

We work in the same transfer of $\operatorname{AI}_K\phi_{750}$ throughout. All local vectors use the unitary phases of that computation, including its ternary and quinary bases. We shall distinguish the two ordered pairs
$$
 A=(22500,25),\qquad D=(-180000,-200).
$$
They differ by $\tau=\chi_{-2}\circ N_{K/\mathbf Q}$ on the toric line. At three $-2$ is a square, and at five an unramified quadratic composed with the norm from the unramified quadratic is trivial. Thus the two test vectors can have identical factors at three and five and the same spherical vectors at every other good place. The first has a nonzero unit-annulus mass. The second has zero mass, and its original logarithm is zero when $E_{-200}$ is bad. These statements use the original physical rows, with their separately nonzero comparison scalars as in the cited computation.

## Three quadratic characters and the midpoint

At two remove the twist $\chi_{-2}(\det)$ to use the compact picture on $T=\mathcal O_{K,2}^{\times}/\mathbf Z_2^\times$. The old vectors for $A,D$ in this picture are $f=F_{\gamma^2}$ and $\alpha f$, respectively, where $\gamma(\omega)=\omega^{-1}$ is the residual cubic and
$$
   \alpha=\chi_{-2}\circ N,\quad \beta=\chi_2\circ N,\quad
   \varepsilon=\alpha\beta=\chi_{-4}\circ N.
$$
Their conductors on $T$ are $3,3,2$ in the sense of the cited computation. This follows by the quadratic unit characters modulo eight and four and surjectivity of the unramified norm on principal units. For $z_*=10+\omega$ one has $Nz_*=91$, so $\alpha(z_*)=+1$ and $\beta(z_*)=\varepsilon(z_*)=-1$. For $i\ge1$ let $C_i$ be the coset of $z_*$ modulo the image of $1+2^i\mathcal O_{K,2}$. Its Haar probability is $1/(3\cdot2^{i-1})$. The first four are the successive shadows toward $ho$ from the spherical vertex $o$. Indeed the integral matrix of $h$ has elementary divisors $1,16$ and its kernel line modulo $16$ is $z_*$. The endpoints of the segment are interchanged by $h$.

Put $C=C_2\setminus C_3$, the single side shadow at the midpoint of this length-four segment. The tree is trivalent. For $0<k<4$, $h$ sends $C_k\setminus C_{k+1}$ onto $C_{4-k}\setminus C_{5-k}$ and it interchanges $T\setminus C_1$ and $C_4$. This follows by measuring from the other endpoint the first vertex at which a ray leaves the segment. In particular $hC=C$. On $C$ the two level-three characters have values opposite to their values at $z_*$, whereas the level-two character has the same value. All three values are constant on $C_3$. These observations give pointwise identities
$$
\begin{aligned}
(1-\alpha(z))(1-\alpha(hz))
 &= (1-\alpha(z))(1+\beta(hz))=4{\bf1}_C(z),\\
(1-\alpha(z))(1+\varepsilon(hz))&=0.                    \tag{1}
\end{aligned}
$$
For example when $\alpha(z)=-1$ and $z\notin C$, the first common segment has length at most one, so $hz\in C_3$. For the second formula, allowing length two still puts $hz$ in $C_2$, where $\varepsilon=-1$.

The explicit action in the stripped compact picture is
$$ (R(h)F)(z)=(-1)^k2^{k-2}F(hz),$$
where $k$ is the valuation of the common scalar in the primitive column $hz$ before division to return to $T$. On the four exterior shells this is their common-segment length, and on $C_4$ it is four. The removed determinant twist is one at $16$. In particular the multiplier is one on $C$. Set
$$
                      m_2(z)=4f(z_*){\bf1}_C(z).             \tag{2}
$$
Then $R(h)m_2=m_2$ exactly. It is the joint cut in the first line of (1) applied to $f$. If $M_\eta$ denotes multiplication by a torus character in the compact picture, the exact pullback is $R(h)^{-1}M_\eta R(h)=M_{\eta\circ h}$. Thus the second line of (1) implies the equality of whole vectors
$$          (1+M_\varepsilon)R(h)f=(1+M_\varepsilon)R(h)M_\alpha f.$$
These compact multipliers have been specified as local linear operations. A general uncut pullback has higher conductor: $\alpha(hz)$ has exact level seven and $\varepsilon(hz)$ has exact level six. Inside $C_4$, the two branches beyond the last vertex are transported to original first-level directions. Subsequent subdivisions there correspond to the original refinements shifted by four levels. The original primitive characters change in the last digit on every ball at their conductor, including those two branches. Conversely no more than four levels can be added by the segment. The same conductor assertion holds after multiplying by $f$ or $\alpha f$, which are constant on $C_4$.

There is also an entirely finite Fourier check. Put $u=R(h)f$. Its Fourier coefficient at $\chi$ is $-\bar\omega\chi(z_*)/4$ for $n=1,3$, $-\delta\bar\omega\chi(z_*)/12$ for $n=5$, and zero otherwise, with $n$ the conductor. Write $J(z)={\bf1}_{z\equiv z_*\bmod2}$. Then
$$
\begin{aligned}
 (1-M_\alpha)u&=\tfrac{\bar\omega}{4}(1-\alpha)(1+3\beta J),\\
 (1+M_\beta)u&=\tfrac{\bar\omega}{4}(1+\beta)(1-3\alpha J),\\
 (1+M_\varepsilon)u&=\tfrac{\bar\omega}{4}(1+\varepsilon)(1-3J).
\end{aligned}                                                       \tag{3}
$$
For all three identities the conductor-five characters cancel in pairs since multiplication by any of the three quadratics preserves that conductor. For the remaining coefficients one uses the subgroup $\{1,\alpha,\beta,\varepsilon\}$, its three translates by the residual cubic (including the trivial translate), and $\sum_{a=0,\pm1}\gamma(z/z_*)^a=3J(z)$. Thus the second and third cut preserve different members of the four reference and rank-two columns of the original norm-sixteen formula.

## The two native lines and the complete transported comparison

For a representative $z_m=z_*(1+4\omega)$ of $C$, the coefficients of (2) on the stripped toric characters are
$$
 m_\chi=\frac{f(z_*)}{3}\chi(z_m) \quad(n\le3),\qquad
 m_\chi=0\quad(n>3).                                                \tag{4}
$$
There are twelve terms. In particular $z_m$ and $z_*$ agree modulo four and differ in the last level-three digit. All primitive level-three characters change by $-1$ in (4) relative to using $z_*$. The coefficients at $\gamma^2,\alpha\gamma^2$ are $1/3,-1/3$.

At three choose the original $v_-$ with toric labels $X=\omega$ acting by one and $\delta$ by $-1$, and at five the original stripped vector $F_{\gamma_5}$ with actual character $\epsilon_5\gamma_5$, where $\epsilon_5=\chi_5\circ N$. Let $w_{00}$ have (2) at two, these vectors at three and five and the common remaining factors. For a test $K_0$ on the split study tree invariant under multiplication of the slope by $\mu_6$, rational $\omega,\delta$ impose their complete old eigencharacters. On the twelve dyadic terms the required cubic is exactly $\gamma^2$ and the sign of $\delta$ must be positive. Among the four dyadic quadratics only $1,\alpha$ have this sign: $N\delta=3$. Consequently in these fixed local normalizations the exact whole distribution on these tests is
$$
            I_{w_{00}}(K_0)=\tfrac13\big(I_{f_A}(K_0)-I_{f_D}(K_0)\big).
                                                                        \tag{5}
$$
Here $f_D$ uses precisely $M_\alpha f$ with the *unchanged* other places. In particular (5) applies to $U={\bf1}_{\mathbf Z_p^\times}$ and $L=U\log_p$. Its unit mass is $I_{f_A}(U)/3\ne0$. If $E_{-200}$ is bad, its value on $L$ is $I_{f_A}(L)/3$. This remains the reference logarithm with its own scale. Nonzero unit mass alone does not certify a nonzero value on $L$.

Write $w_{ij}$ for the vectors in which the ternary and quinary factors of $w_{00}$ are further translated by $h_3^i,h_5^j$, $i,j\in\{0,1\}$. With the complete transformed test, rational invariance gives
$$        I_{w_{1-i,1-j}}(K)=I_{w_{ij}}(K\circ H)                    \tag{6}
$$
for every locally analytic test, with the two vertices and their parents transported by the same root-fixing $H$. At two (2) was fixed, rather than replaced by one of its toric projections. The four choices in (6) are thus actual fixed old states. Equivalently combining $(v_-\pm R(h_3)v_-)$ and $(F_{\gamma_5}\pm R(h_5)F_{\gamma_5})$ gives whole $h_{\rm old}$-eigenvectors with the product of the two chosen signs. Both local pairs of vectors are independent: the two ternary ones are on opposite depth-three blocks and the quinary translation has components outside the initial line.

For completeness, the full expansion for $w_{11}$ before any filtering uses all three coefficients of (4) of the preceding note at three, denoted by $t_\sigma$, and all four of (5) there at five, denoted by $s_{b,e}$. Thus $v'_+,v'_-,e'_0$ have coefficients $\omega^2/2,-\omega^2/2,-\omega/\sqrt2$. The character vectors $F_\chi$ for $\chi=\gamma_5,\gamma_5^{-1},\epsilon_5\gamma_5,\epsilon_5\gamma_5^{-1}$ in the stripped picture have coefficients $1/2,\omega/2,1/2,-\omega/2$. With the same unit vectors $f_{\chi,\sigma,b,e}$ and sixth-root characters $\xi_{\chi,\sigma,b,e}$ as there, allowing also $n=0,2$ at two, the two readings are
$$
\begin{aligned}
 I_{w_{00}}(K\circ H)&=\sum_{\chi,\sigma,b,e}m_\chi t_\sigma s_{b,e}\,
           I_{f_{\chi,\sigma,b,e}}(P_\xi K),\\
 I_{w_{00}}(K)&=\sum_{\chi,\sigma,b,e}m_\chi t_\sigma s_{b,e}\,
           I_{f_{\chi,\sigma,b,e}}(P_\xi[K\circ H]).
\end{aligned}                                                          \tag{7}
$$
The raw sum has $12\cdot3\cdot4=144$ terms. Here $P_\xi K(t)=\frac16\sum_{z\in\mu_6}\bar\xi(z)K(zt)$ uses restored dyadic and quinary determinant characters, with $\xi(\omega/\bar\omega)$ and $\xi(-1)$ the products at $2,3,5$ on $\omega,\delta$. For $K=U$ or $L$ composition includes the unit indicator on the new slope. The same rule applied to the two unexpanded or singly translated factors gives the other two rows in (6).

There is an arithmetic removal valid even for the second, transformed reading in (7). Normalize the norm-genus involution at two to be positive on the spherical vector of the stripped principal series. A toric line of conductor $n$ in this compact picture has involution eigenvalue $(-1)^n$. Indeed translate the spherical vector to distance $n$; the whole translate has this sign because the local quadratic character of $K_2/\mathbf Q_2$ is unramified. Its projection onto each primitive toric character of conductor $n$ is nonzero: nonterminal depth-$n-1$ balls have constant value and integrate to zero, and the two final son values on the terminal parent differ by the factor $-2$, with opposite character integrals. For $n=1$ the root has three sons instead; the nontrivial residue character sums to zero on the three sons, and the singled-out nonconstant terminal value gives the same conclusion. The conductor-zero statement is the defining normalization. Removing the fixed determinant twist does not alter this relative norm-genus sign. This also follows directly because the compact projectors commute with the norm genus on the true representation.

The $\gamma^2$ native line has conductor one and positive global norm genus by its nonzero mass on the split study tree. Changing its local two-component to a toric line of even conductor therefore reverses the global genus. The other two local translations by $h$ preserve it since their determinants are $16$; their complete toric projections preserve it as well. A negative-genus vector vanishes pointwise on the entire original split study tree because its evaluation adèles are spherical away from the original old marks and change only at a split study place. See also [the three-character genus comparison](../notes/2026-12-09-the-three-cubic-characters-of-the-common-lift-and-the-empty-split-tree-component.md). Consequently all $4\cdot3\cdot4=48$ even-conductor terms vanish as distributions in both readings of (7). Equivalently, one may take the odd-conductor part of (2); it remains fixed by $h_2$ since the determinant has even valuation.

For a straight sixth-root-invariant test (7) initially selects 24 terms, since each of the three residual cubic choices at two occurs four times and has respectively one, two or three compatible ternary/quinary choices. Removing the seven even-conductor terms leaves exactly the seventeen rational sextic pairs listed in the norm-sixteen note. On those seventeen the coefficients are $-4/3$ times the previous product coefficients for dyadic conductor one and $+4/3$ times them for conductor three, by (3) there and (4) here. In the transformed reading the actual fixed-tree elimination leaves 96 terms with their individual $P_\xi[K\circ H]$, including the nontrivial sixth-root components. Formula (5) cannot simply be applied to $K\circ H$: that function has changed both its unit region and its angular components. Equations (5)–(7) give a finite signed old cycle with one native positive mass and the original rank-two term, while retaining the full transformed study-prime evaluation needed to draw any conclusion about the original logarithm.


## A two-dimensional dyadic space with an additional rational reflection

Let the superscript $+$ retain the odd conductors in the stripped compact picture. This is the part with the local norm-genus sign of the initial line. Define
$$
 s_0=12\bar\omega{\bf1}_{C_3},\qquad s_m=12\bar\omega{\bf1}_{C},\qquad
 s_\infty=R(h)s_0
 =12\bar\omega\left(\tfrac14{\bf1}_{T\setminus C_1}
                      -\tfrac12{\bf1}_{C_1\setminus C_2}\right).
$$
Here $f(z_*)=\bar\omega$. The last equality follows since $h^{-1}C_3=T\setminus C_2$, using the weights on the first two shells. On each nontrivial residual cubic $\chi$ the coefficient of $s_\infty$ is $-2\bar\omega\chi(z_*)$: the integral of $\chi$ off $C_1$ is $-\chi(z_*)/3$, and its integral on $C_1\setminus C_2$ is $\chi(z_*)/6$. There are no coefficients of conductor three there. The coefficients of $s_0$ on conductors one and three are $\bar\omega\chi(z_*)$ in both cases; those of $s_m$ have the same sign at one and opposite sign at three. Therefore $s_0^++s_m^++s_\infty^+=0$ as actual local vectors. Define
$$
         a_2=-s_\infty^+/2,\qquad b_2=(s_0^+-s_m^+)/2 .
$$
They have disjoint support, exactly the two conductor-one and six conductor-three characters, respectively, with coefficients $\bar\omega\chi(z_*)$ on their supports. Thus $s_0^+=a_2+b_2,\ s_m^+=a_2-b_2$ and
$$
 R(h)a_2=-(a_2+b_2)/2,\qquad R(h)b_2=(-3a_2+b_2)/2.              \tag{8}
$$
Both coefficients and signs in (8) are relative to the physical basis just defined. Its squared norms are $2,6$. On the unchanged ternary and quinary factors and a straight sixth-root-invariant test, $a_2$ gives precisely $f_A$ and $b_2$ gives $f_D$ with coefficient one. Thus $s_0^+$ gives their sum and $s_m^+$ their difference. On a bad prime for $E_{-200}$ both have the native logarithm of $A$, and this need not be nonzero.

In particular the $s_0^+$ row is carried by $h$ to $-2a_2$ with the translated factors at three and five. This expansion has $2\cdot3\cdot4=24$ genuine terms on a general test. Without suppressing any $P_\xi[K\circ H]$, its coefficients are eight times the products in the norm-sixteen computation restricted to $n=1$. In the straight reading precisely the entries
$$
 (3125,180),\quad (25,22500),\quad(2500,225),\quad
 (20,28125),\quad(12500,45)                                        \tag{9}
$$
remain. The respective coefficients in the same unit toric bases are
$$
             \omega/2,\quad \omega/2,\quad\omega^2/2,\quad
             -\omega^2/2,\quad -\omega^2/\sqrt2 .
$$
For example the last has stripped dyadic label $\gamma^2$, the singleton $e'_0$ at three, and the inverse cubic with extra parity at five; its old product coefficient before multiplying by eight is $(-1/4)(-\omega/\sqrt2)(-\omega/2)$. The reversed positive reference in (9) is related to the original $A$ by $j$, with the logarithm sign reversed. The penultimate and first entries in (9) are different fixed periods. The displayed relation uses the actual marked vectors for these pairs and is independent of a rank inference from the size of a local coefficient.

For all the states in (8), tensoring with the two local spans in (6) gives an eight-dimensional space stable under the three respective local involutions. Moving all three together is the rational change of variable (6). Separately moving just one is an adelic operation and does not give (6) with the other two positions held fixed.

There is a second rational transformation which also preserves this dyadic two-space and acts on the original study logarithm without introducing another logarithm. Set $n=j\delta\omega$, so $n^2=-3$. It fixes the original dyadic root and the midpoint. Indeed its semilinear multiplier is $r\overline{\delta\omega}\equiv1+5\omega\bmod8$ in the compact picture, whereas $z_*/\bar z_*\equiv1+\omega\bmod8$ (use $z_*\equiv2+\omega$). Their quotient is rational modulo four but not modulo eight: it is congruent to $5+4\omega$ modulo eight. Thus it interchanges $C_3,C$ and fixes the third direction. The determinant character at two is $\chi_{-2,2}(3)=1$. Hence $R(n)a_2=a_2,\ R(n)b_2=-b_2$; this follows equally from its permutation of $s_0,s_m$ and the linear relation among the positive parts. At the split study prime the slope map of $n$ is $t\mapsto\zeta/t$ for a sixth root $\zeta$, since $j$ acts by $-1/t$ and $\delta\omega/\overline{\delta\omega}\in\mu_6$. Thus it preserves $U$ and sends $L$ to $-L$ exactly. At three it acts on the original $v_-$ by $-v'_-$, since it is $j$ times $\delta\omega$ and the latter has eigenvalue $-1$. At five it sends the original stripped vector $F_{\gamma_5}$ to $-\omega^{-1}F_{\gamma_5^{-1}}$ in the true representation: the $\delta\omega$ eigenvalue is the product of the actual $\delta$ and $\omega$ characters and $j$ acts by conjugation with rational residue multiplier. All other good components are spherical units. Consequently for any old ternary/quinary tensor $v$ occurring in the orbit, with their simultaneous $n$ operator denoted by $n_{35}$, the native observations obey
$$
 \begin{array}{c|cc}
             &U&L\\ \hline
 I_{a_2\otimes n_{35}v}& I_{a_2\otimes v}(U)&-I_{a_2\otimes v}(L)\\
 I_{b_2\otimes n_{35}v}&-I_{b_2\otimes v}(U)& I_{b_2\otimes v}(L).
 \end{array}                                                       \tag{10}
$$
Here the entries on the left specify the vector to which the indicated column test is applied.

In fact the rational group involved is finite. Put $s=\bar\omega+j\delta$ of norm four, $w=s\omega s^{-1}$, and $d=s\delta s^{-1}$. A multiplication gives $sjs^{-1}=-h/4$ and $s^{-1}ns=j\delta\omega^2$; for the second, $ns=-3\omega^2+j\delta$ and $\bar s=\omega-j\delta$. In the projective group $h$ is the conjugated reflection, $n=h d w^2$, $nh=dw$, and $(hn)^3=d$. Here $w$ has order three, the central element $d$ has order two, and $hwh^{-1}=w^{-1}$. Since the subgroup generated by $h,w$ is the six-element dihedral group of the conjugated units and $d$ has nonsquare rational norm class $3$, the group generated by $h,n$ has order twelve. The vertex $so$ is the midpoint used above: its index-four kernel/image at two determines the initial two-edge direction to $ho$ (equivalently $sjs^{-1}$ fixes $so$, whose distance from $o$ is two, while $ho$ is at distance four). The three neighbours of $so$ are permuted as usual by $w,h$. The element $d$ acts trivially on their permutation module in the stripped picture because $\delta\equiv1\bmod2$ at the initial root, and its restored determinant twist is one at $3$. In particular it fixes $C_3$ and $C$ as sets. For a boundary direction in either of these two shadows, the paths from $o$ and $do$ pass through $so$ with the same distance from their respective roots to $so$: the remaining third direction at $so$ contains both $o$ and $do$. Thus the Busemann multiplier equals one on both shadows. It follows that $d$ fixes $s_0,s_m$ and their positive parts, which proves its triviality on the full two-space without an assumption on deeper dyadic functions. In columns in the basis $(a_2,b_2)$ the extra three-cycle is therefore
$$
              R(w)=R(n)R(h)=\tfrac12
                  \begin{pmatrix}-1&-3\\1&-1\end{pmatrix}.           \tag{11}
$$
The larger finite orbit requires translating the genuine local factors at three and five along with the dyadic matrix; only $n$ and the identity in the subgroup used in (10) give the indicated straight test actions. In particular neither (8) nor (11) says that $H$ itself preserves $U$ or $L$. A relation determining an original rank-two logarithm from the remaining finite set of transported periods has not been established.

## The twelve endpoints of the two study tests

The threshold on the finite-group argument can be seen on the original test functions themselves. Write $G=\langle h,n\rangle$ projectively. Its intersection with $K^\times/\mathbf Q^\times$ is trivial. In fact the two distinct quadratic subfields $K$ and $sKs^{-1}$ intersect in $\mathbf Q$. Every element of the other coset $sjK^\times s^{-1}$ squares to a rational scalar. The only nonidentity projective element of $K^\times$ with this property is $\delta$. But the $K$ component of $s^{-1}\delta s$ is $(N\bar\omega-N\delta)\delta/4=-\delta/2$, so this quaternion does not belong to $jK$. Its other component is nonzero as well, because the two nonzero coordinates of $s$ have opposite commutation signs with $\delta$. This also checks directly that the quadratic subfields used in the first case are distinct.

At the split study prime an element of $G$ fixing zero has its off-diagonal quaternionic coordinate zero, hence is in $K^\times$ and is the identity projectively. The element $n$ interchanges zero and infinity. It follows that the six left cosets $\langle n\rangle g$ give six disjoint pairs $g^{-1}\{0,\infty\}$ of algebraic endpoints. Outside finitely many primes their reductions are distinct and the matrices preserve the root of the split tree. For each coset the translated $U$ is the characteristic function of the complement of its two endpoint residue disks. The six such functions are linearly independent: compare values on each excluded disk with those on a common remaining disk. On that common disk $d(L\circ g)=d\log(g(t))$; its two simple poles in the projective line are exactly the indicated endpoints, with opposite nonzero residues. Any linear relation among the twelve translates of $U,L$ therefore first has zero coefficients on all six logarithms, by the rational differential identity and its residues, and then zero coefficients on the six characteristic functions. In this statement we take one representative per coset for each type of function. Thus the function space is $\operatorname{Ind}_{\langle n\rangle}^{G}{\bf1}\oplus\operatorname{Ind}_{\langle n\rangle}^{G}\operatorname{sgn}$, the regular representation of the group of order twelve. This identifies precisely which dependencies come from rational transport. Additional equalities of individual arithmetic integrals would require information about the actual measures.

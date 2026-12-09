# R1482 — 范数十的四个真实环分量与经过原225线的二进变形

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-four-native-toric-components-of-a-norm-ten-translate-and-a-dyadic-tower-through-the-original-coefficient-225-line.md)。以下保留全部证明正文。

# Four native toric components of a norm-ten translate and a dyadic tower through the original coefficient-225 line

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$ and $\mathcal O=\mathcal O_K+j\mathcal O_K$, with $j^2=-1,\ jq=\bar q j$ for $q\in K$. The quaternion algebra is ramified at three and infinity. We use the true ordinary model of $E_{1296}$, which is rationally three-isogenous to $E_{-48}$. It is the determinant twist by $\chi_{30}$ of the original $\pi_{750}$. The factors at two and five now have good spherical vectors, denoted by $s_2,s_5$. The unit-root boundary distribution at a study prime and its covariant changes of test have the same conventions as [the first angular moment](../notes/2026-12-09-a-nonzero-first-angular-moment-in-the-split-ordinary-table-and-its-derivatives-along-the-quinary-apartment.md). All study primes in view split in the fixed finite Galois field for that full ray.

For a physical vector $v$ write $M(v)=I_v(U)$, $J(v)=I_v(L)$, where $U={\bf1}_{\mathbf Z_p^\times}$ and $L(t)=U(t)\log_p t$. Rational quaternions $q$ of norm prime to $p$, integral at $p$, satisfy
$$
                    I_{R(q^{(p)})v}(\Psi)=I_v(\Psi(q_pt)).
$$
This is the full rooted change at every primitive vertex and its parent. At the root let $\ell(v)$ be the original value with spherical vectors at all finite places other than three; the notation below also permits marked good vertices. For a toric eigenvector with a compatible trivial-tame study character the unit mass is the same nonzero ordinary factor times this root value. In the calculation we report the root values themselves, so the values do not contain the ordinary Euler multiplier. Use the common scale from [the original twelve-dimensional root functional](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md).

## The three old factors of a single matrix

Put $G=1+j\delta$, $X=1-\delta\sim\omega$ and $a=1+3\delta$. In the original ternary basis write $e_b=R(G)^b e_0$, $e'_b=R(j)e_b$, for $b=0,\pm1$. Then $G^3=-8$ and the center has trivial character. The root functional equals $0,1,-1$ for $b=0,1,-1$ in either ordered triple. In particular it is invariant under the rational units and under $\delta$. The two units $X,a$ on $e_0$ act by $\omega^{-1},\omega^{-1}$ and $\delta$ by $-1$. On $e_{\pm1}$ the action of $X$ is trivial, $a$ has the same eigenvalue as on $e_0$ and $\delta$ is minus the transposition of the two vectors. Write $v_\pm=(e_1\pm e_{-1})/\sqrt2$. Thus the $\delta$-sign on $v_-$ is positive. Define
$$
 x_+=2-\omega,\quad x_-=2-\omega^2,\quad
       h_\pm=x_\pm+j\delta,\qquad h=h_+,\qquad \operatorname{Nrd}h=10 .
$$
These are true maximal-order matrices at all unmarked places. At three $G^{-1}h$ has $j$-component divisible by $3$ and $K$-component $(5-\omega)/4$, after an immaterial rational factor. Projectively this component is $1+4\delta\sim X^{-1}a\bmod 9$. Its inducing value is one. The complete old action is therefore $R(h_3)e_0=e_1$, including phase. At two and five $h$ moves the root by exactly one edge. Both local eigenvalues $a_2,a_5$ are zero, since these primes are good and inert in $K$.

On either of these good lines the target direction is measured by $z/\bar z$ in the unramified quadratic residue field. The semilinear model is $z\mapsto xz+r\bar y\bar z$ for $x+jy$, where $r_2=1$ in the residue field of characteristic two and $r_5=2$ in characteristic five. The image line of a rank-one reduction has coordinate $-r x/y$. This follows by dividing its two entries, using $r\bar r=-1$. The two directions of $h$ are consequently $(\omega,1)$. Denote the compact residue torus characters with the complete Kummer convention by $\eta_r=\kappa_r^2$, where $\varphi_d\kappa_u=\varphi_{du}$. The values are $\eta_{2,2}(\omega)=\omega^{-1}$ and $\eta_{5,5}(\omega)=\omega$: changing to the coordinate $z/\bar z$ sends the class of $\omega$ to $\omega^2$. Also $(\chi_5\circ N)_5(\delta)=-1$. For a positive dyadic sign exponent $\epsilon$ below these characters on the *directions* $\omega$ have values $\omega^{\epsilon}$ at two and $\omega^{-\epsilon}$ at five, respectively.

All first-neighbour vectors have mean zero over their compact residue torus, by $a_r=0$. They have nonzero components in every nontrivial residue character: the standard sphere at distance one in the unramified principal series has compact function a nonzero multiple of $1-(r+1){\bf1}_{\rm direction}$, with Satake ratio $-1$. At two those characters are the two nontrivial cubics. The projective tests $U,L$ at the study prime are invariant under simultaneous multiplication by the slope multipliers of the rational $\omega,\delta$. Since $X$ fixes $e_1$, compatibility with $\omega$ matches the two cubic labels with the same exponent $\epsilon=\pm1$ in the physical Kummer convention. For $\delta$, the dyadic cubic contributes one; the ternary sign then selects the quinary sign $(-1)^b$. Both split-torus conditions on the complete old product are necessary. In particular the two angles trivial on the quinary cubic subgroup never enter these native tests. They were present prior to applying the original test.

Let $v_{\epsilon b}$ denote the actual dyadic and quinary character projections of $R(h_2)s_2\otimes e_1\otimes R(h_5)s_5$, retaining the matching $\delta$ part at three. These are unnormalized projections of the original vector; no independent scale is assigned to a row. The full relative characters, up to simultaneous reciprocal reversal of their ordered two factors, are
$$
    \Omega_{\epsilon b}=\eta_3^{-1}(\eta_2\eta_5)^\epsilon
                                      (\chi_5\circ N)^b .           \tag{1}
$$
Indeed the residual $X$-characters of $\eta_2,\eta_5$ cancel at three by the two global principal-unit relations, each is trivial on $a$, and $\eta_{3,3}(a)=\omega$. The characters of rational $5$-adic or $2$-adic units in the cubic Kummer calculation are fixed here as in [the complete norm-sixteen old table](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md). Equivalently their ternary Kummer exponents are units, so after removing a local cube the Kummer class is in $1+\delta^2\mathcal O_{K,3}$ and its cubic pairing with $1+\delta^3\mathcal O_{K,3}$ is trivial. At three the full $\delta$ sign contributed by $\chi_5\circ N$ is $(3/5)=-1$, and this character is trivial over $K_2$ since it contains $\sqrt5$. At the other places all components are unramified. The global class number is one and these unit characters and the indicated ramified uniformizer sign specify the relative character. Thus (1) gives the four actual pairs
$$
\begin{array}{c|c|c}
\epsilon&b&\{\varphi_{1296}\Omega_{\epsilon b},\
               \varphi_{1296}\Omega_{\epsilon b}^{-1}\}
               \quad\text{(sextic coefficients)}\\ \hline
+&0&225,\ 2500\\
+&1&28125,\ 20\\
-&0&22500,\ 25\\
-&1&180,\ 3125 .
\end{array}                                                        \tag{2}
$$
For example $225/1296=(5/12)^2$, the second coefficient of its ordered pair is $2500$ modulo a rational sixth power, and a change of $b$ multiplies both coefficients by $125$. At $b=0,\epsilon=-1$ the factor is $30^{-2}$ or its reciprocal. The first pair contains the original rank-two curve; its companion and both curves in each of the other three pairs have strict nonzero central values from the fixed certificates. In particular $E_{20}$ already occurs in the sixteen extra rank-zero curves. No new rank determination is needed. The next calculation gives four actual common-scale coefficients on the same input.

## The finite root calculation, including the three cube phases

For every pair of one-edge vertices at two and five choose an integral quaternion $q=X_0+jY_0$ of norm ten generating the corresponding right ideal. Its old-root value with $e_1=R(G)e_0$ is $\ell(R(q_3^{-1}G)e_0)$. The right unit ambiguity preserves this answer. Since the integral binary norm equation is $NX_0+NY_0=10$, its possible nonzero pairs of norms are $(9,1),(7,3)$ and their reverses. Right $j$ exchanges the two coordinates up to signs and conjugation, and right multiplication by $\mu_6$ gives exactly the following remaining representatives:
$$
        A_u=3u+j,\qquad B_u^+=x_+u+j\delta,\qquad
        B_u^-=x_-u+j\delta,\qquad u\in\mu_6 .
$$
These eighteen choices exhaust the $3\cdot6$ vertices. For $u=1$ their two directions are $(1,-1),(\omega,1),(\omega^2,-1)$. Multiplying $u$ by $-1$ preserves the dyadic direction and reverses the quinary sign. Multiplication by $\omega^2$ simultaneously rotates the two cubic directions by $\omega^2$; it is obtained by left and right multiplication of the quaternion by $\omega$ and leaves the ternary reading unchanged because $X$ fixes $e_1$ and $\ell$ is invariant under the rational unit. These directions are pairwise different and cover both local spheres with multiplicity one.

Explicitly $q^{-1}G$ has the following two entries up to a rational scalar:
$$
             A=\bar X_0+\delta\bar Y_0,\qquad B=X_0\delta-Y_0.
$$
For either $B^+,B^-$ with $u=1$, the second belongs to $3\mathcal O_{K,3}$. The element is in the inducing group and the reading is $\ell(e_0)=0$. For $u=-1$, multiplying on the left by $G$ places the element in the inducing group: its first entry is $A+\delta B=\bar X_0-3X_0+6$, congruent to $-4\omega$ or $-4\omega^2\bmod9$, while its second entry is divisible by $3$. The two readings are $-\omega^2,-\omega$ by the value at $e_{-1}$. For $A_u$ first multiply on the left by $j^{-1}$ and then by $G^{-1}$. The first entry is proportional to $B+\delta A=3\delta(u+\bar u)-4$. For $u=\pm1$ this is $-4(1\pm3\delta)$ modulo nine. The second entry is divisible by three, and the root reading at $e'_1$ has positive sign. Thus the full array, using each entry with its three indicated simultaneous rotations, is
$$
 \begin{array}{c|rr}
        &u\in\mu_3&u\in-\mu_3\\ \hline
 A&\omega^2&\omega\\
 B^+&0&-\omega^2\\
 B^-&0&-\omega
 \end{array} .                                                     \tag{3}
$$
All local projectors use $\overline{\chi}$ in their defining average. Relative to the initial directions $(\omega,1)$ the complete projected root values are therefore
$$
 m_{\epsilon b}=\ell(v_{\epsilon b})
  =\frac{\omega^\epsilon}{6}
    \left((-1)^b\omega^2(1-\omega^{-\epsilon})
                       +\omega(1-\omega^{-2\epsilon})\right).
                                                                    \tag{4}
$$
Indeed $1/18$ is the probability of one combined residue cell, with three cells in each indicated group in (3). The outside factor is the change from the marked $h$-direction at two to the direction of the averaged cells; at five it is one. The full $\delta$ projection at three is already enforced by the quinary sign and the global rational relation, without another scalar on (4). In table order the values are
$$
                  0,\qquad \omega\delta/3,\qquad
                        -\omega^2/2,\qquad \omega^2\delta/6 .
$$
Their sum is zero, agreeing independently with the original root of $e_0$ under the rational norm-ten move. With class number one each complete root evaluation on its toric eigenline is also the compact global toric period, up to the same fixed nonzero Haar factor. Thus the nonzero values also detect their true central products by the toric period formula.

At both good places $j$ sends the direction $t=z/\bar z$ to $t^{-1}$ since the chosen residue $r$ is scalar. It interchanges the two real ternary blocks, preserving the $\delta$ sign and inverting $a$. If a prime on the notation $v_{\epsilon b}$ indicates construction with $e'_1$ instead of $e_1$, all the other h-directions held fixed, this gives
$$
 R(j^{(p)})v_{\epsilon b}=\omega^{-\epsilon}v'_{-\epsilon,b},
 \quad M(v_{\epsilon b})=\omega^{-\epsilon}M(v'_{-\epsilon,b}),
 \quad J(v_{\epsilon b})=-\omega^{-\epsilon}J(v'_{-\epsilon,b}).
                                                                   \tag{5}
$$
The dyadic phase in the first equality comes from comparing $\omega^{-1}$ and $\omega$ as directions: the torus multiplier with their ratio is represented by $\omega^2$, on which the inverse dyadic character is $\omega^{-\epsilon}$. At five the direction one is fixed. The p-action of $j$ is $-1/t$, and $\log_p(-1)=0$. Thus the ratio $J/M$ changes sign under reversal of each nonzero pair. Formula (5) does not determine an individual logarithm for any of the three nonzero centers.

## Two exact native readings on the same four lines

Writing $\lambda=x_+$, there are two projective identities over $\mathbf Q$:
$$
              h_-=\bar\lambda h_+\lambda^{-1}
                    \sim\delta h_+^{-1}\delta^{-1}.
$$
The first identity is equality of the underlying quaternions. Indeed the first entry is multiplied by $\bar\lambda/\lambda$, while the second entry is unchanged. At three $\lambda\sim1-2\delta\sim X^{-1}a^{-1}\bmod9$. Its inverse on $e_0$ and $\bar\lambda$ on $e_1$ have product one. At two $\bar\lambda$ is represented by $\omega^2$ modulo two, and at five by $\delta/2$. It follows that its two-character multiplier on (1) is $\omega^\epsilon(-1)^b$. The initial spherical factors are fixed by the units $\lambda^{-1}$ at both good places. All other components of $h_+$ and $h_-$ away from $p,2,3,5$ are units, including those at seven. Thus the two whole physical readings are
$$
 \begin{split}
       I_{e_0}(L(h_+t))&=\sum_{\epsilon,b}J(v_{\epsilon b}),\\
       I_{e_0}(L(h_-t))&=\sum_{\epsilon,b}
                         \omega^\epsilon(-1)^b J(v_{\epsilon b})
                        =-I_{e_0}(L(h_+^{-1}t)).
 \end{split}                                                       \tag{6}
$$
The last sign uses the genuine $\delta$-action on $e_0$ and the invariance of the logarithm under $t\mapsto-t$. The same two linear combinations with $M$ in place of $J$ both vanish. Indeed their center readings are the original zero value at $e_0$ and (4) checks the two cancellations individually. More explicitly, at the unit projections in (2) both study generators fix the finite markings, so that every $M(v_{\epsilon b})=(1-\alpha^{-1})^2m_{\epsilon b}$ on this ray, by the two removed axial shadows.

If the original $225$ first derivative vanishes, then $J(v_{+0})=0$ by its true native $225,2500$ factorization. In that case both left sides of (6) vanish if and only if the three remaining ratios $J(v_{\epsilon b})/M(v_{\epsilon b})$ agree. The two coefficient rows after deleting $+0$ have rank two, and (4) supplies their common kernel with no zero coordinate. This criterion retains the three actual rank-zero logarithms.

For any $q=x+jy$ with $xy\ne0$ one also has
$$
 q(jxy)q^{-1}=j\bar x y .
$$
This follows by multiplication of the two entries. For $q=h_\pm$ it interchanges the two native reflections $n_1=jx_+\delta$ and $n_2=jx_-\delta$ of norm $21$; their projective study actions are $t\mapsto (\bar x_+/x_+)/t$ and its reciprocal-scale counterpart. At seven, where $h_\pm$ fixes the root, the first equality for $h_-$ shows that one marked axial neighbour of $h_+$ is sent precisely to the opposite marked axial neighbour. The two products $h_+h_-=4+2n_2$ and $h_-h_+=4+2n_1$ return to the dyadic root after the central factor two and have primitive norm $25$ thereupon. This is an exact operator intertwining for one pair of reflections. It gives no permission to drop the other neighbours from a full $T_7$ sum.

## A simultaneous study ray and the positive-density dyadic deformation

Let $E_0/\mathbf Q$ be a fixed finite normal field securing the original ordinary marked ray, enlarged to include $J_0=\mathbf Q(\Delta)$, $\Delta^2=-15$. The characteristic roots of $h$ are $(5\pm\Delta)/2$ since its trace is five and its norm ten. Their ratio
$$
                         z=(5+\Delta)/(5-\Delta)=(1+\Delta)/4
$$
has unequal valuations at the two primes over two and is not a root of unity. There is a positive-density subset of the original split study primes on which the order of $z$ in $\mathbf F_p^\times$ is prime to six. We give the compatibility argument including the arbitrary fixed field $E_0$.

Let $C=\mathbf Q(\boldsymbol\mu_\infty)$ and $C'=E_0 C$. Write $D=[C':C]$. If $\beta^m=z$ and $\beta\in C'$, then $(N_{C'/C}\beta)^m=z^D$. The norm is a nonzero nontorsion element of a finite abelian extension of $\mathbf Q$. The absolute logarithmic height bound of Amoroso and Dvornicich yields
$$
 m\le 12D h(z)/\log 5 .
$$
This follows by applying their bound $\log(5)/12$ to that norm and using the exact height identity for powers. [Amoroso, Theorem 1.3, p. 30](https://www.numdam.org/article/JTNB_2007__19_1_27_0.pdf)

Choose once and for all compatible roots $z^{1/q}$ for $q$ supported on two and three. Collect the finitely many of these roots with $q$ at most the displayed bound and adjoining which to $C'$ is unnecessary because they belong to $C'$. Take the normal closure of the field they and $E_0$ generate, obtaining a finite field $E_1\subset C'$. Choose $a,b$ sufficiently large that the $2$- and $3$-parts of the conductor of $E_1\cap C$ divide $2^a3^b$ and so that the fixed ray at those primes is preserved. Take $n=2^a3^b$. On $C$ choose a cyclotomic automorphism fixing $E_1\cap C$ for which the cyclotomic residue $c$ has $v_2(c-1)=a,\ v_3(c-1)=b$, with identity at all other conductor factors. This is an invertible profinite residue by taking $a\ge1$. It extends over $E_1 C=C'$ with identity on $E_1$.

Since $\mu_n\subset C'$, the group of $C'(z^{1/n})/C'$ is a subgroup $\mu_d\subset\mu_n$. Its fixed power $(z^{1/n})^d=z^{1/(n/d)}$ belongs to $C'$, so $n/d$ is bounded as above and this chosen root already belongs to $E_1$. Consequently any extension of our cyclotomic lift moves $z^{1/n}$ by an element of $\mu_d$. Adjust the lift by the inverse such translation to fix $z^{1/n}$ itself. Restrict to the finite normal closure of $E_1$, $\mu_{6n}$ and the specified radical over $\mathbf Q$. It lies in $C'(z^{1/n})$, since the rational conjugates of $z$ are $z,z^{-1}$. Chebotarev for the conjugacy class so obtained gives positive density. At these primes the full $n$th-root system of $z$ lies in $\mathbf F_p^\times$ and $v_2(p-1)=a,\ v_3(p-1)=b$. This property is unchanged by conjugating the marked embedding of $J_0$; the other root is the inverse. It proves the required assertion on $d_p=\operatorname{ord}_{\mathbf F_p^\times}z$.

For one such $p$ let $t_3$ be the order of $R(h_3)$ on the finite ternary representation. Only two and three divide this order: the unit quotient of the local division algebra has residue multiplicative group of order eight and successive principal-unit quotients $3$-primary. Choose $k_0$ a positive multiple of $d_p$ congruent to $1\bmod 2t_3$, and $u>0$ with $p^u=1\bmod 2t_3$. Write $k_m=k_0p^{um}$. Then $k_m$ are odd and $R(h_3^{k_m})e_0=e_1$. At five $h^2=5(h-2)$, with $h-2$ integral of unit determinant at five. Thus every odd $h_5^{k_m}$ gives exactly the same first-neighbour vector $R(h_5)s_5$.

At the study prime $h^{k_m}$ is projectively $1+s_mH$, where $H=h-5/2$, and
$$
 s_m=\frac{2(z^{k_m}-1)}{\Delta(z^{k_m}+1)},\qquad
             s_m/k_m\longrightarrow\log_p(z)/\Delta\ne0 .
$$
The two reductions of the eigenvalues agree projectively after raising to $k_m$, so these transformations preserve the entire unit locus for large $m$. The infinitesimal variation of $\log t$ under $1+sH$ is $\delta(t^{-1}-1-t)$. For the native $e_0$, the full $U$-moments of exponents zero and $-1$ vanish and $M_1=I_{e_0}(Ut)\ne0$, by the cited first-angular-moment result. The expansion in $s$ is uniform on the units. Rational invariance, including unchanged root and parent, therefore gives
$$
 \lim_m\frac{I_{R(h_2^{k_m})s_2\otimes e_1\otimes R(h_5)s_5}(L)}{k_m}
                  =-\frac{\delta\log_p(z)}{\Delta}M_1\ne0 .         \tag{7}
$$
Other good places in (7) have stayed spherical. This puts the entire deformation on the same ternary vector and the same quinary neighbour as in (2).

At two the determinant has valuation one and the trace is odd. The two eigenvalues have distinct residues $1,0$, so they split integrally and $h_2^k o$ advances along one geodesic with initial direction $h_2o$. The first-level subgroup of the unramified compact torus acts transitively on the $2^{k-1}$ descendants in this direction. For odd $k$ their spherical-vector sum is $(-2)^{(k-1)/2}R(h_2)s_2$ by the forward recurrence $P_i=-2P_{i-2}$ with $P_0=1,P_1=0$. Thus the level-one toric projection of the entire old tensor at each $k_m$ is exactly $(-1/2)^{(k_m-1)/2}$ times the initial vector read in (6), insofar as the native $U,L$ functionals are concerned. The other dyadic toric projections are retained in the left side of (7).

In fact infinitely many dyadic character components of the fixed functional $v\mapsto I_{v\otimes e_1\otimes R(h_5)s_5}(L)$ are nonzero. With finite character support it would be a smooth contragredient vector, by the regular compact torus picture at two as in the quinary argument. A principal congruence subgroup would then act transitively on the two forward children at each sufficiently deep point of this geodesic. Its values $b_k$ would satisfy $b_{k-1}+2b_{k+1}=0$. On the odd integers the resulting nonzero sequence has constant $p$-adic norm, whereas (7) forces $b_{k_m}\to0$ with $b_{k_m}/k_m$ tending to a nonzero number. This contradiction establishes the claim. Thus (7) proves nonvanishing of this particular combined distribution while explicitly exhibiting all four native terms in its first-level truncation. It does not transfer that nonvanishing to the sole rank-two component of (2).

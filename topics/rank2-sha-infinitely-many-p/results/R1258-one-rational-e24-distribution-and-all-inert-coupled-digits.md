# R1258 — One rational distribution for both E24 characters and the complete coupled digits at every good inert prime

Date: 2026-12-07. Session: Astra-rank2-Sha-405cb21f-20261207.

## Statement

Fix the rank-two curve $E_{24}:y^2=x^3+24$ and its rationally $3$-isogenous curve $E':y'^2=x'^3-648$. There is one rational function $U\in\mathbf Q(E')$, normalized by $U(O)=1$, whose two $\mu_6$ components are exactly the original conductor-72 elliptic-unit characters. Its divisor, rational descent, and all multiplicities are constructed in Part 1. It has the exact distribution relations
$$
 \prod_{Q\in E'[p]}U(P+Q)=U([-p]P),\qquad
 \prod_{Q\in E'[2]}U(P+Q)=\prod_{Q\in E'[\delta]}U(P+Q)=1
$$
for every good inert $p>7$ in the first relation. In particular no scalar $\log2$ is left by the complete dyadic distribution. With the exact original divisor $\sum_T m_T[T]$, the function also has the explicit formula
$
 U(P)=\prod_T W(P-T)^{m_T},\qquad W=y'^2/x'^3=1-648/x'^3 .
$
The two induced rational maps and all five resulting whole-product identities are proved in Part 1.

For every sufficiently large inert $p$, take the strict Lubin–Tate coordinate for $[-p]Y=Y^{p^2}-pY$, put $\pi^{p^2-1}=p$, $S=P'(\pi)$, and set
$$
 x=(p/\pi)P_1\log U(S),\qquad
 y=(p/\pi^p)P_p\log U(S),\qquad
 \beta=(x-(1+p)y)/p^2 .
$$
Here $P_j$ is the full tame character projector, defined in Part 2. These quantities are in $\mathbf Z_p$; the original normalized, smoothed global pair is a single common unit times this pair, with that unit explicitly given there. The exact arithmetic bound is
$$
 \dim_{\mathbf F_p}\operatorname{Sel}_p(E_{24}/\mathbf Q)
       \le \min\{v_p(y),\,1+v_p(\beta)\}.
$$
Consequently a failure of any one of
$$
 x\in p^4\mathbf Z_p,\qquad y\in p^4\mathbf Z_p,\qquad
 x-(1+p)y\in p^5\mathbf Z_p
$$
proves $\Sha(E_{24}/\mathbf Q)[p^\infty]=0$. The earlier single third-digit criterion of R1257 also holds for all sufficiently large inert $p$.

All coordinates in this statement can be recovered modulo $p^5$ from **five complete rational functions** with prescribed strict-coordinate principal parts. Their construction and proof by every local principal part are in Part 2. Neither the higher Artin–Hasse columns nor the principal-unit part of the twist in an individual Néron coefficient is omitted.

Part 3 proves the actual divided Frobenius formula for the two horizontal columns. It shows that their highest iterated-integral terms coincide and cancel, leaving the specified lower Witt corrections. Part 4 supplies exact coordinates for all 72 spectral entries of R1257 in one degree-72 number field. Their relative norms contain a rank-five ordinary unit group; field generation by radicals of 2 and 3 does not reduce their general logarithms to the two rational Fermat quotients.

This result still requires a proof that one of these **complete** criteria succeeds at infinitely many different primes. It does not replace that quantifier by finitely many computations, by nonzero individual residues, or by multiple embeddings of the same rational coefficient.



## Part 1. One rational function on the original rational isogeny class


Put $K=\mathbf Q(\delta)$, $\delta=1+2\omega$, and use $x=\wp(z)$, $2y=\wp'(z)$ on $E_1:y^2=x^3+1$. All periods, primitive $72$-torsion points $T_b=\Omega b/72$, the character $w$, and the two original functions $G^\pm(z)=\sum_b^* w(b)^{\pm1}\mathcal E(T_b+z)$ are as in [R1257](../results/R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md) and the [original source proof](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Use the positive real sixth root $h=24^{1/6}$, $a=\delta h$, and $E':y'^2=x'^3-648$. Then $a^6=-648$. The scaling $(x',y')=(a^2x,a^3y)$ gives $z'=z/a$ for Néron differentials. $E'$ belongs to the same rational rank-two isogeny class as $E_{24}$.

### Both residues in one division field

The image of $G_K$ on $E_1[72]$ is the order-$432$ group of units $g$ of $\mathcal O_K/(72)$ congruent to $1\bmod 2\delta$. Indeed $E_1[2\delta]$ is defined over $K$, and the Weber function $X=x^3$ on a primitive point generates the full ray field $K(72)$ of degree $2592/6$. The finite twist character computed in the source proof gives $g(h)=w(g)h$ on this group. The equality is insensitive to the choice of sixth root, as $\mu_6\subset K$. For $b$ prime to $72$, one has $w(\bar b)=w(b)^{-1}$: $b\bar b$ is odd and $1\bmod3$, the quadratic factor on its square norm is $1$, and the cubic symbol of $\delta$ on the rational ideal $(b\bar b)$ is $1$ (conjugate ideals give inverse symbols since $\bar\delta=-\delta$ and $-1$ is a cube). The two normalizing marks $D=\Omega/2$, $R=\Omega/\delta$ are real. Hence the unit $\bar\Omega/\Omega$ is $1\bmod 2$ and $-1\bmod\delta$, giving $\bar\Omega=-\Omega$. For the Weber ray theorem see [Bourdon–Clark, Thm 2.8](https://msp.org/pjm/2020/305-1/pjm-v305-n1-s.pdf#page=53).

All the torsion shifts of $\mathcal E$ entering $G^\pm$ have algebraic, Galois-equivariant constants. For example, if $n>1$ is $1\bmod72$, then $\mathcal E(T)=(D\log\psi_n)(T)/(n(1-n))$ by the division formula. The zeta addition law and $\sum_b w(b)^{\pm1}=0$ then give meromorphic elliptic functions with the claimed Galois action. Namely $g(G^-)=w(g)G^-$ and $g(G^+)=w(g)^{-1}G^+$. Complex conjugation sends each function to its negative, by $T_b\mapsto T_{-\bar b}$. The unit rotations give the following identities of rational functions:
$$
G^-(z)=a\,x(z)R_-(X(z)),\qquad G^+(z)=(\delta/h) R_+(X(z)),\qquad R_\pm\in\mathbf Q(X). \tag{1}
$$
The functions have no pole at $O$. The inverse character has type $k\equiv5\bmod6$. The direct character has type $k\equiv1\bmod6$ and its constant is zero by the original central value. Consequently neither $R_\pm$ has a polynomial part.

Let $D_{72}(X)$ be the monic polynomial of all $432$ primitive $\mu_6$-orbits. It is irreducible over $K$ by the Galois action just computed; it has rational coefficients by conjugation. It has a real root $X_1$ (take $T_1=\Omega/72$), so $F=\mathbf Q(X_1)$ contains only the real sixth roots of unity. To construct $D_{72}$ with rational maps, let $X_n=x([n]P)^3$ on $E_1/\mu_6$ and let $A_n(X)$ be the monic numerator of $X_n+4$ in lowest terms. Then
$$
D_{72}=A_{24}/A_{12},\qquad \deg A_{24}=576,\qquad \deg A_{12}=144. \tag{2}
$$
Indeed $X=-4$ represents $E[3]\setminus E[\delta]$. Its preimages under $[24]$ have full $\delta^4$-part and $2$-part of exponent at most $8$. Those whose $2$-part has exponent at most $4$ are exactly the preimages under $[12]$. The target has trivial $\mu_6$ stabilizer, so all preimages are simple.

Write $R_\pm=N_\pm/D_{72}$, and $H_\pm=N_\pm(X_1)/D'_{72}(X_1)\in F$. At the pole $-T_b$, the derivative of $X$ with respect to $z$ is $-6 x_b^2y_b$, where $(x_b,y_b)=T_b$. Thus the embeddings $X_1\mapsto X_b=x_b^3$ give
$$
 H_{-,b}=-6 x_by_b w(b)^{-1}/a,\qquad
 H_{+,b}=-6x_b^2y_b w(b)h/\delta .
$$
In $F$ this yields the exact inverse relation and sextic equation
$$
 H_-H_+=-12X_1(X_1+1),\qquad H_-^6=-72X_1^2(X_1+1)^3. \tag{3}
$$
Together (2) and (3) recover both characteristic-zero functions up to a common sign, fixed by the displayed $b=1$ formula. In particular $R_\pm(X)=\operatorname{Tr}_{F/\mathbf Q}(H_\pm/(X-X_1))$. Put
$$
P'_b=\left(\frac{36X_b(X_b+1)}{H_{-,b}^2},
            \frac{3H_{-,b}^3}{X_b(X_b+1)}\right).
$$
Its coordinates are $(a^2 w(b)^2 x_b,a^3 w(b)^3y_b)$ and their product is $108H_{-,b}$. This is a primitive $72$-torsion point on $E'$. Since $X_b=x'(P'_b)^3/(-648)$, the field generated by $P'_1$ is exactly $F$. The set $\mathcal P$ of the $432$ distinct $P'_b$ has one point above each primitive $X_b$ and is a single rational Galois orbit. The six rotations of $\mathcal P$ by $\mu_6$ are disjoint.

### The rational function and its Euler distributions

The sum of the points of $\mathcal P$ belongs to $E'(\mathbf Q)[72]$, which is zero: $E'$ has 6 and 13 points over $\mathbf F_5$ and $\mathbf F_7$ respectively and both are primes of good reduction. Hence there is a function $g_0\in\mathbf Q(E')$ with divisor $\mathcal P-432[O]$. One can solve in the rational Riemann--Roch space $L(432[O])$ or descend the function by fixing its leading Laurent coefficient. Define
$$
 f(P)=\frac{g_0(P)}{g_0(-P)},\qquad
 U(P)=\frac{f(P)^2}{f([\omega]P) f([\omega^2]P)}\in\mathbf Q(E'). \tag{4}
$$
Both have value $1$ at $O$ and every point of $E'[2]$, and both invert under $[-1]$. The integer $432$ is even, which fixes the normalization at $O$.

On $E'$, set $X=x'^3/(-648)$. Equality (1) transforms the two differentials into
$$
 \eta_-=aG^-(az')\,dz'=x'R_-(X)\,dz',\qquad
 \eta_+=aG^+(az')\,dz'=-3R_+(X)\,dz'. \tag{5}
$$
Each has residue $-1$ at every $P'_b$ by (3); the residues at their other rotations follow by the $\omega^2$ and $\omega$ characters of pullback by $[\omega]$, respectively. For each of these characters let $e_i=\sum_{j=0}^2\omega^{-ij}[\omega^j]^*/3$. Matching all residues gives $\eta_-=-3e_2\,d\log f$. The holomorphic line has character $\omega$, which proves this equality without an additive constant. For the direct row the possible holomorphic term is zero as well. Indeed, on the scaled lattice the function $f$ is the product over $P\in\mathcal P$ of $K(z',-P)/K(z',P)$: the divisor and value at $O$ agree, and the multiplier is trivial because $\sum P=O$. Thus
$$
 (D'\log f)(O)=-2\sum_{P\in\mathcal P}\mathcal E'(P)
 =-\frac{a}{3}\sum_{b\bmod72}^*w(b)\mathcal E(T_b)=0.
$$
Here $\mathcal E'$ is the completed zeta function of $E'$; scaling the lattice and rotating the point multiply its value by $a w(b)$. Each orbit occurs six times in the final sum. This proves $\eta_+=-3e_1\,d\log f$. Adding yields the equality of full original differentials
$$
 \boxed{\ d\log U=-a\bigl(G^-(a z')+G^+(a z')\bigr)\,dz'.\ } \tag{6}
$$
In particular, for the native odd weights $k\equiv5,1\bmod6$ respectively, the complete coefficient of the inverse or direct row is $-a^{-k}[z'^{\,k-1}]D'\log U$. The rational coefficients belong to one power series on one curve. The smoothed coefficient $(25+5^k)b_k$ is obtained from $U(P)^{25}U([5]P)$ by the same formula. The twisting factor $a^{-k}$ is part of this coefficient identity.

At a prime $p\equiv-1\bmod72$ the divisors in (4) give the following characteristic-zero identities:
$$
 \prod_{Q\in E'[p]}U(P+Q)=U([-p]P),\qquad
 \prod_{Q\in E'[2]}U(P+Q)=1,\qquad
 \prod_{Q\in E'[\delta]}U(P+Q)=1.                         \tag{7}
$$
For the first formula $[p]$ acts on every primitive mark as $[-1]$, and $U(-P)=U(P)^{-1}$. Evaluation at $O$ fixes the constant by pairing $Q$ with $-Q$. For the other two, the actual Galois orbit on $E'$ is the kernel of $w$ in $(\mathcal O_K/(72))^\times$ acting on the base mark. This follows directly from $g:P'_1\mapsto[g/w(g)]P'_1$ on $g\equiv1\bmod2\delta$. A top dyadic element congruent to $1\bmod36$ with $w(g)=-1$ makes $[2]\mathcal P$ stable under $[-1]$. A top ternary element congruent to $1\bmod(72/\delta)$ with $w(g)=\omega$ makes $[\delta]\mathcal P$ stable under $[\omega]$. The former kills the pushforward of $\operatorname{div} f$, the latter the pushforward of $(2-[\omega]^*-[\omega^2]^*)\operatorname{div} f$. The constants are $1$ by the values on $E'[2]$ and the inverse pair on $E'[\delta]$. These arguments allow pushforward multiplicities. In particular the complete dyadic norm of the rational mother function carries no residual scalar.

The primitive criterion of the original source requires a nonzero complete coefficient modulo $p^3$ at infinitely many varying $p$, or another usual-Selmer detection result. Equations (1)–(7) place the two tame angular tests on the rank-two curve and give their exact common rational distribution. They do not establish such horizontal nonvanishing.

### An explicit rational function before convolution

There is also a formula for $U$ requiring only the elementary degree-six quotient
$$
 W(P)=y'(P)^2/x'(P)^3=1-648/x'(P)^3,\qquad
 \operatorname{div}W=2[E'[2]]-3[E'[\delta]]+[O].
$$
Brackets around a kernel mean the sum of **all** its geometric points, including $O$. For $\mathcal D=\operatorname{div}U=\sum_T m_T[T]$ both kernel-sums convolved with $\mathcal D$ vanish by the two pushforwards in (7). Hence $\mathcal D*\operatorname{div}W=\mathcal D$. Evaluation at $O$ fixes the factor by $W(-T)=W(T)$ and $m_{-T}=-m_T$. We obtain, exactly on $E'$,
$$
 U(P)=\prod_T W(P-T)^{m_T},\qquad
 D'\log U(P)=3888\sum_T\frac{m_T}{x'(P-T)y'(P-T)}.              \tag{8}
$$
Indeed $D'\log W=6(x'^3-y'^2)/(x'y')$. Every factor in (8) uses the original divisor multiplicities. For any rational function $H$ for which the expression is defined, write $[H](P)=\prod_T H(W(P-T))^{m_T}$. In particular $[W]=U$, with $W$ in the bracket denoting the identity variable. If $L_2,L_\delta$ are the rational maps induced on the variable $w=W$ by $[2],[\delta]$, then $[H\circ L_2]=[H\circ L_\delta]=1$ by the same pushforwards. The duplication and $\delta$-division formulae give
$$
 L_2(w)=\frac{(8w^2-36w+27)^2}{(9-8w)^3},\qquad
 L_\delta(w)=\frac{w(8w-9)^2}{(4w-3)^3}.
$$
For the latter use $x'([\delta]P)=-x'(P)(4W(P)-3)/3$. Applying the last two identities to $H(w)=w,1-w$ gives
$$
 [9-8w]=U^4,\qquad[1-w]=U^9,\qquad[4w-3]=U^3,\qquad
 [8w^2-36w+27]=U^6.                                             \tag{9}
$$
For instance, with $A=[w]$, $B=[9-8w]$, $C=[8w^2-36w+27]$, $D=[4w-3]$, $V=[1-w]$, the four relations are $C^2=B^3$, $AB^2=D^3$, $VA^3=B^3$ and $V=D^3$. The root constants are $1$ at $O$: each new factor is finite and nonzero at the primitive $72$-marks, since the excluded fibres are supported on points of lower $2,3$-power order. These identities retain the entire weighted product and do not evaluate an isolated branch at a constant.


## Part 2. All good inert primes and the complete fourth and coupled fifth digits


Use the rational curve $E':y'^2=x'^3-648$, the rational function $U$, $h=24^{1/6}$ and $a=\delta h$ from [the common unit proof, (1)–(7)](../notes/2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). The rank-two curve is $E_{24}$, rationally $3$-isogenous to $E'$. This note extends the complete tame coordinate comparison from the single class $-1\bmod72$ to every sufficiently large inert $p$, retains the fourth and coupled fifth digits, and gives a finite global rational function for the required two projections. It does not assert their failure at infinitely many primes.

### Removing the pointwise condition on the conductor

Let $p>7$ be inert in $K=\mathbf Q(\sqrt{-3})$, $q=p^2$, $M=q-1$, $\Phi=K_p$. On every such $p$ the character of [the primitive source](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md) satisfies
$$
 w(p)=-1,\qquad w(-p)=1.                                          \tag{1}
$$
Indeed $\mu(p)=-1$ by $p\bmod2\delta$, the quadratic symbol on $p^2$ is trivial, and $\delta^{p-1}=-1$ in the residue field while $(p+1)/3$ is even. Thus $[-p]$ permutes $\mathcal P$ and every rotated orbit in the divisor of $U$. Matching divisors and pairing the opposite nonzero $p$-torsion points at $O$ give the exact identities
$$
 \prod_{Q\in E'[p]} U(P+Q)=U([-p]P),\qquad
 \prod_{Q\in E'[2]} U(P+Q)=\prod_{Q\in E'[\delta]}U(P+Q)=1.     \tag{2}
$$
Only the first one depends on $p$.

For the actual original global unit $u_0={}_{(5)}z_{72p}$, put $F_0=K(72p)$ and $L=K(E_{24}[p])=K(E'[p])$. Over $K$, the image on $E'[p]$ is all $\mathbf F_q^\times$ already on $p$-inertia. The kernel of the residual CM character in $\operatorname{Gal}(F_0/K)$ has order $432$. Its prime-to-$p$ averaging is the normalized global norm. The two original conjugate idempotents both factor through this norm. The completion of $L$ at its unique $p$-place is $\Phi(\pi)$, $\pi^M=p$. This is true even when the old marks of conductor $72$ require a larger unramified field. The finite Gras and class-rank inequality of [R1250, §1](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md) applies to $u_0$ for this conductor as in [the original $E_{24}$ proof](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md); no new prime divides the index of that norm when $p>7$.

Use the Lubin–Tate group for $[-p]Y=Y^q-pY$, and its strict maps to the good models, with tangent coefficient $1$ in Néron coordinates. Both strict maps are defined over $\mathbf Z_p$: the two model endomorphisms are defined there, the reductions are the $q$-power Frobenius, and the strict isomorphism is unique. The sixth root $h$ and hence the unit $a$ belong locally to $\Phi$, because cubing is bijective on $\mathbf F_p^\times$ and its square roots belong to $\mathbf F_q$. Passing from the old $E_1$ point $P_1(Y)$ to its image on $E'$ under $(x,y)\mapsto (a^2x,a^3y)$ corresponds to $P'([a^{-1}]Y)$, by its Néron tangent coefficient. At $Y=\pi$ this is exactly $P'(\langle a\rangle_{\rm T}^{-1}\pi)$, where $\langle a\rangle_{\rm T}$ denotes the Teichmüller lift of the residue of $a$. This last substitution holds at the $p$-division point. In an individual characteristic-zero Néron coefficient the original factor is still $a^{-k}$, including its principal unit.

Here is the comparison of the full pair. For $v$ on $\Phi(\pi)$ use the two operations from R1250
$$
 x(v)=(p/\pi)P_1\log v,\qquad y(v)=\phi\big((p/\pi^p)P_p\log v\big),
 \quad P_j=M^{-1}\!\sum_{\zeta\in\mu_M}\zeta^{-j}\sigma_\zeta,\quad
 \sigma_\zeta\pi=\zeta\pi,
$$
where the unramified $\phi$ fixes $\pi$. In the tame/wild CRT for the primitive class use the tame mark $p^{-1}/72$ and the actual $p$-mark determined by $72^{-1}\bmod p$. In the first projection, reindexing $b=b_0p^{-1}$ gives the old weights $-w(b)$ by (1); in the second it gives $-w(b)^{-1}$ before $\phi$. The common external normalization is $1/2592$. For the inverse Kato–Robert smoothing, its logarithmic differential at $T+z$ is the negative of the $25$ times pole term plus the $5$ times $5T+5z$ term, up to an additive constant in the scalar derivative. This constant is zero for the reduced CM differential: the two translated weights add to the corresponding expression in $\mathcal E$ by the multiplication formula, or check for the unshifted theta that the difference of the scalar derivatives is a constant and both are odd. Summing with the two CRT weights and using $w(5)=-1$ gives $25G^\pm(z)+5G^\pm(5z)$. Any constants of integration disappear under both nontrivial $p$-tame projections. This calculation may be performed over the unramified splitting field of the tame marks, followed by the global character norm above. Each complete weighted product (using integer weight coordinates) descends to $\Phi$ since arithmetic Frobenius at $(p)$ acts by $[-p]$ on the old marks and preserves the complete weights by (1).

By (6) of the common unit proof these are the two angular parts of the same negative logarithm of $U(P')^{25}U([5]P')$. The residue classes $1$ and $p\bmod M$ detect only the direct and inverse $\mu_6$ types, respectively. Both operations acquire exactly the same Teichmüller scalar under any change $\pi\mapsto\tau\pi$: for the second use $\phi(\tau^p)=\tau$. On $E'[p]$, $[5]$ likewise gives the same Teichmüller scalar in both. Hence, up to one shared unit from the primitive $p$-mark, the pair of the actual global smoothed idempotent is
$$
 -\frac{25+\langle5\rangle_{\rm T}}{2592}\,
   \langle a\rangle_{\rm T}^{-1}
       \big(x(U(P'(\pi))),\,y(U(P'(\pi)))\big).                 \tag{3}
$$
The vector on the right lies in $\mathbf Z_p^2$: $U$ and the strict parametrization on $E'$ have rational $p$-adic coefficients. This permits dropping $\phi$ on this vector only. The two original Néron coefficient rows separately still have the twist factors just described.

Write $s_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{24}/\mathbf Q)$. For all sufficiently large inert $p$, the fourth-digit finite-line argument of R1252 applies without a change of local field. More explicitly, $E'[p]\simeq E_{24}[p]$ by the rational isogeny, the ordinary virtual-unit Kummer argument has one $p$-place in $L$, and at $2,3$ the fixed inertia character acts nontrivially on the residual line outside finitely many $p$. At other places away from $p$ the actual finite Selmer classes are unramified. These are the local hypotheses in addition to Rubin's finite Gras and the inert class-rank comparison. For the vector $(x,y)$ on the right of (3) one therefore has
$$
 s_p\le\min\{v_p(y),\,1+v_p((x-(1+p)y)/p^2)\}.
                                                                    \tag{4}
$$
In particular infinite whole usual primary $\Sha$ implies $x,y\in p^4\mathbf Z_p$ and $x-(1+p)y\in p^5\mathbf Z_p$. Failure of one congruence implies $s_p\le3$ and hence $\Sha(E_{24}/\mathbf Q)[p^\infty]=0$, by even usual corank, rational rank two and Cassels as in R1257. The arithmetic application of (4) is only for the complete vector.

For completeness the earlier bare single-column third-digit test also extends. The first-layer normal basis and the cyclotomic and anticyclotomic lower bounds of [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md) are over any unramified field containing the tame marks. The common rank-zero partner is $E_{-3}$ at ideal conductor $18$: the complete $16$-lift distribution from $18$ to $72$ multiplies its central mass by $4$. At order-$p$ interpolation the same change permutes the common wild coordinate by $4$ and contributes a character unit. This computation works at every inert $p\nmid 6$, since both tame supports are the same. Refining the old modulus in the CRT by a rational $p$-unit likewise permutes its complete tame labels; no pointwise Frobenius condition enters R1231. Thus $h_2=h_{p+1}=0$ for the full direct row as in [the single-column proof](../notes/2026-12-07-the-single-e24-tame-coefficient-and-its-sixfold-trace.md). Cartier fixes each dyadic logarithmic differential and conjugates the two finite weights. The trace in the other step there uses the sum of the complete row over $E[p]$: (2) or the permuted old-mark distribution and zero central value give the same trace zero. The resulting conclusions $b_p\in p^2$ and $b_{q+p-1}\equiv0\bmod p$ therefore hold on all sufficiently large inert primes, and so does the single-column *third*-digit sufficient test. This argument does not erase any of the higher columns in (4).

### All digits by fixed-pole rational functions

Set $S=P'(\pi)$ and $m_T=\operatorname{ord}_T U$. For a positive multiple $j$ of $M$ let $F_j(P)$ be the rational function on $E'$ with only pole $O$, Laurent principal part exactly $Y^{-j}$ in the strict coordinate, and any fixed choice of constant coefficient. It lies in $\mathbf Z_p[x'^3]$. Indeed the strict map is odd and $\mu_6$-equivariant, $x'^3$ starts in $Y^{-6}$ with leading coefficient one, and successive integral polynomial subtractions remove every negative exponent of $Y^{-j}$. Its sole ambiguity is a constant. Write
$$
 Z_k(P)=\sum_T m_T F_{kM}(P-T) .
$$
These functions are rational over $\mathbf Q_p$, integral away from the indicated tubes, and odd, since $m_{-T}=-m_T$ and each $F_{kM}$ is even. In particular $Z_k(O)=0$.

On this complement consider $V_p(P)=U([-p]P)/U(P)^q$. It equals $1$ modulo $p$, since $U$ is defined over $\mathbf Z_p$ outside its horizontal divisor and $[-p]$ reduces to the square of $p$-Frobenius. Exclude once and for all the finitely many primes of bad vertical coefficients of $U$. For $1\le n\le5$, there is a full rational congruence
$$
 {1\over p}\log V_p(P)=-\sum_{k=1}^{n}{p^{k-1}\over k} Z_k(P)
                       \pmod {p^{n}} .                            \tag{5}
$$
To prove it, pass to the unramified splitting field of all fixed tame marks and expand at a mark $T$ in the translate of the strict $Y$. Write $U(T+P'(Y))=Y^{m_T} u_T(Y)$ with $u_T$ an integral unit. Since $m_{[-p]T}=m_T$, the ratio is
$$
 (1-pY^{-M})^{m_T}\,
   \frac{u_{[-p]T}(Y^q-pY)}{u_T(Y)^q}.
$$
The second factor is a regular power-series unit congruent to $1\bmod p$, by Frobenius on both marks and residue coefficients. Its divided logarithm is regular. The principal part of the first divided logarithm modulo $p^n$ is exactly $-m_T\sum_{k=1}^n p^{k-1}Y^{-kM}/k$; the tail vanishes for $p>7$. The principal part agrees at every possible pole. The difference between the two sides of (5) is thus regular everywhere on the proper smooth curve modulo $p^n$, where global functions are constants. To see this argument integrally, the divided logarithm modulo $p^n$ is the finite rational expansion of $\log(1+pA)/p$ on the $p$-adically completed complement. Modulo $p^n$ use its Laurent expansions at the missing disjoint étale sections; absence of negative powers extends the difference across each section. The constant vanishes at $O$, as $V_p(O)=1$ and $Z_k(O)=0$.

As $[-p]S=O$, (5) gives $p\log U(S)\equiv Z(S):=\sum_{k=1}^5p^{k-1} Z_k(S)/k\bmod p^5$. Consequently the two exact coordinates needed in (4) are recovered modulo $p^5$ by
$$
 x=\pi^{-1}P_1 Z(S),\qquad y=\pi^{-p}P_p Z(S) \pmod {p^5}.       \tag{6}
$$
The error has the stated precision even after division: in the $a$-angle, integral elements of $\Phi(\pi)$ lie in $\pi^a\mathcal O_\Phi$ for $a=1,p$. Alternatively the seven finite ghosts in R1250 (3) may be applied to the single integral series $U(P'(Y))$, retaining the same normalization (3). For each $k$, both small pushforwards of $Z_k$ vanish. Its translated pole weights are primitive in the sense $[2]_*(\operatorname{div}U)=[\delta]_*(\operatorname{div}U)=0$ by (2); summing over either kernel first leaves identical functions for each image mark with zero total multiplicity. Thus full averaging at $2$ does not yield a surviving fixed $\log 2$ scalar at any of the five orders. Which of the two explicit projections in (6) violates (4) for infinitely many $p$ remains open.

## Part 3. Two original horizontal columns and their actual Frobenius correction


Let $p>5$ be on the inert ray $p\equiv-1\bmod72$ of [R1257](../results/R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md), and omit the fixed primes of bad reduction of the tame functions and points below. Put $q=p^2$. Work in the ring of integers $\mathcal O$ of an unramified completion containing the tame data and the external character values. Let $\phi$ denote the arithmetic Frobenius on **all coefficients**. Use $z=\int dx/(2y)$, $s=x^{-1/2}=z+O(z^7)$ on $E_1:y^2=x^3+1$, and $v(z)=s$. Retain the [two native conductor-72 sources](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md),
$$
 dF^\pm=G^\pm dz,\qquad F^\pm(O)=0,\qquad
 B_n^\pm=n[z^n]F^\pm(v(z)).
$$
Hereafter $F^\pm$ as formal power series have parameter $s$ unless a substitution is displayed. This $B_n$ is indexed by the exponent of the primitive, equivalently it is the coefficient at $z^{n-1}$ of the source. The two horizontal columns used here are $B_q^+,B_p^-$. The complete local Artin–Hasse coordinates also have higher columns.

### Integral source with both coefficient embeddings

The dyadic top sum in the conductor-72 calculation gives a common finite list of integral unit germs $U_i(s)\in1+s\mathcal O[[s]]$ and coefficients $c_i\in\mathbb Z[\omega]$ such that
$$
 F^+=\sum_i c_i\log U_i,\qquad F^-=\sum_i\bar c_i\log U_i .
$$
Indeed take the ratio at $P+X$ and $X$ of the same dyadic function $(x-x(D'))/y$, with the rotations $D'$ and bottom translates $X$ of that calculation. Its logarithmic derivative is the complete signed dyadic top sum. The dyadic signs are rational, and inverting the remaining finite weights conjugates them. All translates are disjoint from the zero and pole divisors at $O$ outside the fixed exceptions. The constants in the two logarithms are zero by the chosen ratio. This argument also works after either simultaneous substitution $F^\pm\mapsto 25F^\pm+F^\pm([5]P)$ or $F^\pm\mapsto F^\pm([5]P)-F^\pm/5$. Under $\mu_6$, $F^-$ has exponents $5\bmod6$, and $F^+$ has exponents $1\bmod6$. The vanishing of the native central mass $G^+(O)$ gives $F^+=O(s^7)$.

Write $F^\pm=\sum_m f_m^\pm s^m$. For an individual unit, $U_i(s)^p/\phi(U_i)(s^p)$ belongs to $1+p s\mathcal O[[s]]$, by reduction to the residue field. Since $\phi(\bar c_i)=c_i$, termwise logarithms give
$$
 A_p(s):=F^+(s)-\frac1p\phi(F^-)(s^p)
 =\frac1p\sum_i c_i\log\frac{U_i(s)^p}{\phi(U_i)(s^p)}
 \in s^7\mathcal O[[s]].                                             \tag{1}
$$
In particular, for $t<p$, $p f^+_{pt}\equiv\phi(f_t^-)\pmod p$. The denominators of $f_t^-$ for $t<p$ are units at $p$ because $dF^-/ds$ is integral.

In the original $s$ coordinate,
$$
 z=s\sum_{j\ge0}\frac{(-1)^j\binom{2j}{j}}{4^j(6j+1)}s^{6j}.
$$
It and its inverse $v$ are integral strictly below degree $q$. In fact if $6j+1<q$ is divisible by $p$, its valuation is one and $j\bmod p=(5p-1)/6>p/2$. The lowest base-$p$ digit in $j+j$ has a carry, so $p\mid\binom{2j}{j}$. Inversion preserves integrality up to the same cutoff.

### Exact difference of the two genuine columns

Use the rational coefficients of $v$ and set
$$
 W_p(z)=\frac{v(z)^p-v(z^p)}p .
$$
Its terms through degree $q$ are integral. In the first power only coefficients of $v$ through $q-p+1$ are used, and in the second substitution only its coefficients through $p$ are used. Reduction identifies the two numerators through the cutoff. Subtracting the two original coefficients, with the same $\phi$ as in (1), gives the characteristic-zero identity
$$
 \boxed{\quad
 \frac{B_q^+-\phi B_p^-}{p^2}
 =[z^q]\left\{ A_p(v(z))
   +\sum_{r\ge1}\frac{p^{r-1}}{r!}W_p(z)^r
          (\phi F^-)^{(r)}(v(z^p))\right\}. \quad}                   \tag{2}
$$
Every derivative in the sum is a derivative with respect to $s$. Indeed insert (1) into $q[z^q]F^+(v(z))$ and use $[z^q]\phi F^-(v(z^p))=\phi([z^p]F^-(v(z)))$. The Taylor expansion between $v(z^p)$ and $v(z)^p$ gives (2). It is finite after taking the coefficient because $W_p(0)=0$. Terms of $A_p(v(z))$ at degree $q$ use only coefficients of $v$ through $q-6$. For $r\ge1$, $(F^-)^{(r)}$ is integral since $(F^-)'$ is algebraic and integral at $O$, and subsequent derivatives preserve integral series. Thus every term displayed is integral, with valuation at least $r-1-v_p(r!)$ in the summation. Modulo $p^2$ on the right, only $r=1,2$ are needed. In particular the next horizontal digit retains the whole original unit quotient and the quadratic $pW_p^2(\phi F^-)''/2$ correction. Formula (2) holds for the genuine $5$-smoothing and the signed combination specified above.

### What happens to the fixed dilogarithm boundary

For any of the two germs put
$$
 J_i(F)=\sum_{m\ge1}\frac{f_m}{m^i}s^m,\quad
 I_N(H)=\operatorname{res}_O z(s)^{-N}H(s)\,d\log(z(s)/s),\quad
 K_N(F)=\operatorname{res}_O s^{-N}dF .
$$
The $J_1$ term is the iterated integral $\int F\,d\log s$. For every integer $r\ge1$, the exact two-column comparison of its highest iterated terms, including their coefficient and sign, is
$$
 B_q^+-K_q(F^+)-\sum_{i=0}^{r-2}q^{i+1}I_q(J_i(F^+))
          \equiv p^r\phi I_p(J_{r-1}(F^-))\pmod {p^{r+1}} .         \tag{3}
$$
The ordinary $p$-column formula has exactly $p^r I_p(J_{r-1}(F^-))$ as its last term at this precision.

To prove (3), use $Q_N=\sum_{m<N}m f_m s^m/(m-N)$. Integration by parts gives $B_N-K_N=N I_N(Q_N)$: the error in $dF-dQ_N+NQ_N d\log s$ is $O(s^{N-1})ds$, and $z^{-N}-s^{-N}=O(s^{6-N})$. Only terms with $m<N$ enter each $I_N$. At $N=q$ the functional sends integral inputs with order at least two to integral values: replace $z$ by its polynomial truncation strictly below degree $q$ without changing the residue. If $m$ is prime to $p$, the portion remaining after $r-1$ geometric-series terms has valuation at least $2r$. If $m=pt<q$, then $v_p(f_m^+)\ge-1$, and the same remainder modulo $p^{r+1}$ is $p^r(p f^+_{pt})s^{pt}/t^{r-1}$. Equation (1) identifies its coefficient modulo $p$ with the $p$th power of $f_t^-/t^{r-1}$. In the special fibre, for a polynomial truncation $Z$ of $z$ as above and any such input $H$,
$$
 \operatorname{res} Z^{-p^2} H^p\,d\log(Z/s)
     =\left(\operatorname{res} Z^{-p}H\,d\log(Z/s)\right)^p .
$$
This is the residue identity for Cartier, using $C(d\log(Z/s))=d\log(Z/s)$. The $p$-column uses only coefficients of $H$ below degree $p$, all integral for $J_i(F^-)$. This proves (3). The $p$-column assertion follows from the same geometric series with $m<p$.

At the third digit ($r=2$), both highest terms are the same after Frobenius. Explicitly,
$$
 B_q^+-\phi B_p^-\equiv
 K_q(F^+)-\phi K_p(F^-)
       +q I_q(F^+)-p\phi I_p(F^-)\pmod {p^3}.
$$
Thus introducing the signed fixed dilogarithm of the $5$-smoothing at this point does not supply an independent condition on the two native columns. Formula (2) gives the actual residual horizontal expression at the next digit; its $A_p,W_p$ depend on the study prime. The higher columns of the full Selmer test and horizontal nonvanishing at infinitely many primes remain to be controlled.

## Part 4. Exact coordinates of both fixed spectral arrays


Use all 36 original lifts $Y=Y_0+h$ and weights $c_Y$ of the [conductor-72 sum](../notes/2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Write
$$
 V_Y=\bar c_Y K(Y,6Y),\qquad W_Y=\bar c_Y K(2Y,3Y),\qquad V_0=V_{Y_0}.
$$
The [coordinate table](../scripts/data/e24_native_radical_coordinates.json) gives **every** coefficient of $V_Y/V_0$ and $W_Y/V_0$. The [exact BigInt script](../scripts/check_e24_radical_coordinates.js) reconstructs the table from torsion addition in characteristic zero, verifies all marked Miller powers and checks the linear ranks and unit assertions below. Run it with Node. These two arrays are precisely the arrays whose $p$th powers occur in the two paired [partial Fourier identities](../notes/2026-12-07-the-two-native-partial-fourier-identities-for-e24.md), for $p\equiv-1\bmod72$.

### Fields, orientation and coordinates

Let $\delta^2=-3$, $\omega=(\delta-1)/2$. In the chosen marking put
$$
 r^2=3,\qquad t^3-3t^2+1=0,\qquad u^3=2,\qquad v^2=2r.
$$
Use $K_0=\mathbf Q(\delta,r,t)=\mathbf Q(\zeta_{36})$ and $L=K_0(u,v)$. The two oriented points needed in the formulas are
$$
 P_4=\left(r-1,\frac{r(r-1)v}{2}\right),\qquad
 Q=\left(u^2 t,\frac{-9t^3}{t^3-2}\right).
$$
They satisfy $2P_4=D=(-1,0)$, $[\delta]Q=(-u^2,-\delta)$ and $[-3]Q=R=(0,1)$. Thus $P_4=\Omega/4$ and $Q=\Omega/\delta^3$ in a compatible embedding of the fixed division fields, as used in the table. For example the $\delta$-isogeny on $E_1$ is
$$
 (x,y)\longmapsto
 \left(-\frac{x^3+4}{3x^2},\,\frac{y(x^3-8)}{\delta^3x^3}\right).
$$
Its $x$-equation above gives $t^3-3t^2+1=0$. The cubic field is the real subfield of $\mathbf Q(\zeta_9)$ (translate $t$ by one and use the triple-angle equation). The choices of algebraic generators may equivalently be specified by the displayed torsion equations, requiring no choice by approximate complex magnitude.

In field terms $K(E_1[4])=K(i,v)$ with $K=\mathbf Q(\delta)$: the full dyadic degree is four, $r=x(P_4)+1$ supplies $i$ up to sign, and the above $y$ supplies $v$. At three, $K(E_1[\delta^3])=K(\zeta_9,u)$. The group has order nine, $K(E_1[3])=K(u)$ by $x^3=-4$, and the top kernel from $9$ to $\delta^3$ has norm one modulo nine, so fixes $\zeta_9$ by the Weil pairing. The cubic extensions $K(u)$ and $K(\zeta_9)$ are distinct since the former is nonabelian over $\mathbf Q$. These sizes also follow directly from CM reciprocity: $E_1[2\delta]$ is rational over $K$ and the ray action is the full unit group equal to $1\bmod2\delta$. The two local factors above are independent by CRT. In particular $[L:K_0]=6$ and $L=K(E_1[4\delta^3])$. A basis over $K_0$ is $1,u,u^2,v,uv,u^2v$.

An entry of the table consists of its mark $[m,n,a,b]$ and arrays $v,w$, each of size $6\times12$. Divide every integer by $72$. The outer index $d+3e$ denotes $u^dv^e$, and the inner index $i+2j+4k$ denotes $\delta^i r^j t^k$. For example the first $v$ is the vector for $1$. The common denominator works for both arrays. Among the 36 first-array entries, 34 have nonzero coefficients in all six radical directions, one has four and the base entry has one.

### Reconstructing the table without choosing sixth roots

Write
$$
 Y_0=[\delta]P_4+2Q,\qquad
 l=[m+n\omega]P_4+[a+b\omega]Q,\qquad h=[2\delta]l .
$$
Then $Y=Y_0+h$. Every $h$ is a six-torsion point. Put $\alpha(S)=K(S,-A)$ with $A=(2,-3)$ and always use the physical lift $h=2\delta l$. At $h\ne0$ its value or derivative is computed by the three actual signed dyadic translates:
$$
 \alpha(h)=(2\delta)^{-1}\sum_{j=0}^2\omega^{-j}F_D(l+jR),\qquad
 \alpha'(h)=(2\delta)^{-2}\sum_{j=0}^2\omega^{-j}\partial F_D(l+jR),
 \quad F_D=(-x^2-2x+2)/y .
$$
For $h\ne0,A$, write $m_h$ for the chord slope of $-h$ and $A$ (the tangent slope $-2$ when $-h=A$). The ratio of the two sections with equal multiplier is elliptic and is given by
$$
 \frac{\alpha(Y_0+h)}{\alpha(Y_0)}
 =-\alpha(h)\frac{x(Y_0)-x(A-h)}
 {y(Y_0)-y(A)-m_h(x(Y_0)-x(A))}.
$$
Indeed its divisor as a function of $Y_0$ is $(A-h)+(O)-(-h)-(A)$ and its expansion at $O$ starts with $\alpha(h) z$. At $h=A$ the formula becomes $\alpha'(h)/(x(Y_0)-2)$ by the double zero at $O$. At $h=0$ the ratio is one. These identities fix the actual magnetic phase independently of the sixth-power check. Multiplication by $\bar c_Y/\bar c_{Y_0}$ gives the first array. For the second, multiply each entry by the exact division-polynomial ratio $\psi_5\psi_6/(\psi_7\psi_2\psi_3)(Y)$ from the preceding partial Fourier note.

The $K_0$-span of the first array has dimension six. In the printed order the rows with zero-based indices $0,1,2,3,4,9$ have determinant with coefficient vector
$$
 \tfrac1{1728}(-15,-15,11,7,33,27,-17,-19,-6,-12,2,8)
$$
in the displayed twelve-dimensional basis of $K_0$. Over $\mathbf Q$ the 36 first-array entries instead have rank 35; their sole rational linear relation is $\sum_Y V_Y=0$. For the lower bound use the rank modulo 71 of the integer matrix of coordinates; the upper bound is the exact zero sum. The combined 72 elements of the two arrays have rational rank 43 by integer row reduction.

There are explicit linear transitions between the arrays, before taking powers. On a fixed $(a,b)$ slice write the first array in the four dyadic rows as $(x+h,x-h,y+k,y-k)$. The second array is $(x+ik,x-ik,y-ih,y+ih)$ with $i=-\delta/r$ in the chosen orientation. This is Fourier inversion on the four points with the actual multiplier $\langle2(h'_2-h_2),3Y\rangle^{-1}$ and the two old phases. The ternary analogue, normalized by $1/3$, has entries $\zeta_9^{m_{ab}}$ as obtained in the partial Fourier certificate. Explicitly, if $\xi=(\omega+1-t)/((1-t)^2-1)$, the $\zeta_9$ consistent with these coordinates is $\xi^7$. Thus the norms of the four-term and nine-term additive carries can be checked in the same field.

### The real units in the actual coefficients

Take $N_{L/K_0}$ of each normalized array entry. In each column there are six distinct norms, all in the totally real field $F=\mathbf Q(r,t)$ of degree six. Each is an ordinary algebraic unit. One direct certificate is the following characteristic-polynomial table, giving coefficients in increasing powers from the constant to the monic leading coefficient (one polynomial for each distinct norm, in order of first occurrence). All have constant one.

| | $N(V_Y/V_0)$ | $N(W_Y/V_0)$ |
|---|---|---|
| 1 | $1,-6,15,-20,15,-6,1$ | $1,-18,105,-230,162,-24,1$ |
| 2 | $1,-6,-246,520,-201,12,1$ | $1,-18,15,40,-9,-6,1$ |
| 3 | $1,12,-201,520,-246,-6,1$ | $1,-18,96,-68,-477,138,1$ |
| 4 | $1,6,-417,884,-417,6,1$ | $1,-18,33,122,-54,-12,1$ |
| 5 | $1,6,-30,20,15,-12,1$ | $1,-18,87,-40,-225,-102,1$ |
| 6 | $1,-12,15,20,-30,6,1$ | $1,-18,96,-148,-45,6,1$ |

For example the first column has norms in $\mathbf Z[r,t]$ and the second in $\tfrac13\mathbf Z[r,t]$. Since $3$ has a single prime above it in $\mathbf Q(\zeta_{36})$ ($\zeta_9$ gives total ramification and $i$ an unramified quadratic extension), it has a single prime in $F$ as well. Combined with absolute norm one, this gives a second check of integrality at $3$. The polynomial proof already treats all places.

The six second-column units generate a group of rank five, the maximum allowed by Dirichlet. For the first column the same test gives rank at least four. To see this, evaluate at the six distinct embeddings $F\hookrightarrow\mathbf Q_{71}$ obtained from
$$
 r=256,4785\bmod71^2,\qquad t=585,1735,2724\bmod71^2
$$
in lexicographic pair order. For each actual unit take $(a^{70}-1)/71\bmod71$ at each embedding. This is the logarithmic homomorphism on the reduction of ordinary units modulo $71^2$. The rows for the second column are
$$
 \begin{pmatrix}
25&31&42&61&32&22\\22&64&12&30&47&38\\55&34&9&45&63&7\\
8&57&50&7&6&14\\48&1&66&4&39&55\\63&17&35&37&9&52
 \end{pmatrix}.
$$
Their rank is five over $\mathbf F_{71}$. The first-column ranks and all polynomials are recalculated by the script. Thus the actual relative norms already contain a full-rank group of real units. The pure basis $u^3=2,\ v^4=12$ alone does not express the Fermat logarithms of its general linear combinations as multiples of the rational Fermat quotients of 2 and 3. The native criterion still involves the complete logarithm and quadratic carries of the original marked weight.


## Root verification

The root session checked the characteristic-zero descent, including the two residue types, the vanishing holomorphic constant, and the actual rational torsion orbit. For the all-inert extension it checked $w(-p)=1$, the single $p$-place after the order-432 global norm, the common Teichmüller factor for the complete two-coordinate vector, and the distinction between that factor and $a^{-k}$ in one Néron coefficient.

For the finite rational formula, the root checked that the strict coordinate is integral and $\mu_6$-equivariant, that each $F_{kM}$ exists by triangular subtraction in $\mathbf Z_p[x'^3]$, and that all negative powers of the divided logarithm are removed at every pole. The difference is a global constant on the proper smooth curve modulo $p^n$ and vanishes at $O$. Tame projection of the integral error has a factor $\pi^1$ or $\pi^p$, so dividing by that factor retains the asserted precision. The small-kernel identities hold separately for every $Z_k$ by zero pushforward of the exact divisor, including all fibre multiplicities.

The root independently reran [check_e24_radical_coordinates.js](../scripts/check_e24_radical_coordinates.js) using only the shipped [full integer coordinate table](../scripts/data/e24_native_radical_coordinates.json). It reconstructed every ratio by the elliptic group law, checked all 36 marked sixth powers, the two exact zero masses, the nonzero $K_0$-minor with denominator $1728$, rational ranks $35$ and $43$, all twelve integral monic constant-one characteristic polynomials, and the six $71$-adic embeddings. The two unit-log matrices have ranks $4$ and $5$ modulo $71$. All checks passed. This is an exact verification of the stated fixed algebraic inputs, and provides no assertion of infinitely many successful native primes.

# R2119. A single prime carrying the distance to a rational CM invariant, including the residual prime

Let $E/\mathbf Q$ be non-CM. Write $J=j(E)=A/B$ in lowest terms, $B>0$, and $h=\log\max(|A|,B)$. Say that $N=p^a$ is an actual level if $p>37$, $a\ge1$, and the original representation on $E[N]$ lies in the normalizer of an unramified nonsplit Cartan. Fix an elliptic curve $C/\mathbf Q$ of rational CM invariant $j_*$, an endomorphism $\alpha$ of its geometric CM order, and write $s=\operatorname{Tr}\alpha$, $m=\deg\alpha$. Suppose $s^2<4m$, and that $p\nmid s^2-4m$. Set $w=3$ for $j_*=0$, $w=2$ for $j_*=1728$, and $w=1$ otherwise. The logarithmic weight of an individual rational prime $q$ of positive contact is
$$
                 M_q=v_q(J-j_*)\log q,\qquad v_q(J-j_*)>0 .
$$
This notation includes $q=p$, $q=2,3$, supersingular contacts, and valuations divisible by the elliptic-point index.

For any $\eta>0$ there is an effective $N_0(C,\alpha,\eta)$ such that every such original level $N\ge N_0$ and every single prime $q$ satisfy
$$
 {M_q\over h}\ \le\ w(1+1/p)\,{2\sqrt{2m}\over9}+\eta.                 \tag{1}
$$
There is no global CM comparison of Galois modules in the hypotheses; the matrix of the endomorphism comes from one genuine local identification at $q$. All places above this same $q$ are accounted for in (1).

Here are ten CM invariants giving an absolute threshold strictly below one for every $p>37$. Index them by the order discriminants
$$
           -3,-4,-7,-8,-11,-12,-16,-19,-27,-28.                         \tag{2}
$$
For $-3,-4$ use a primitive cube root of unity or $i$. Otherwise take $(s+\sqrt D)/2$, with $s=1$ for odd $D$, $s=0$ for even $D$. Their norms in the latter eight cases are $2,2,3,3,4,5,7,7$. The test discriminant is $D$, so every $p>37$ is allowed. These classical rational CM orders can also be specified without any numerical table of $j$'s: use the lattice of their indicated order. The reduced primitive positive forms for each discriminant in (2) have a single class (enumerate $a\le\sqrt{|D|/3}$, $|b|\le a\le c$ with the usual positive boundary sign). The class polynomial is consequently linear over $\mathbf Z$ by the CM theorem. Each resulting integer is the invariant of a fixed rational elliptic curve, and the indicated element acts geometrically by multiplication on the lattice. The absolute maximum of the right-hand coefficient in (1), before adding $\eta$, is at most
$$
                  {42\over41}\,{2\sqrt2\over3}<1.                        \tag{3}
$$
For the last eight the sharper numerator is at most $2\sqrt{14}/9$.

Consequently if $M_q\ge \kappa h-O(1)$ for some $q$, where $\kappa$ exceeds the applicable right-hand coefficient uniformly in $p$ (for example any $\kappa>(42/41)2\sqrt2/3$ throughout (2)), **all** actual prime powers on these curves are effectively bounded in terms of the fixed margin, the additive bound and the finite list. Their full product is bounded by the lcm of the integers up to that bound. In particular the non-CM members of each family
$$
                      J=j_*\ \pm q^b,\quad q\ \text{any prime},\
                      b\ge1,\quad D\text{ in (2)}                        \tag{4}
$$
satisfy Serre's nonsplit uniformity with an effective absolute constant throughout these ten families. The same conclusion holds for $J=j_*\pm q^b/B$, $(B,q)=1$, $1\le B\le C_0q^b$, uniformly for fixed $C_0$, since $h\le b\log q+\log(1+(1+|j_*|)C_0)$. The level need not divide $b$. This conclusion covers a single prime of unbounded size and unbounded exponent simultaneously, even if it is the residual prime of the representation. It is a bound for the stated subfamilies. The remainder of the proof gives the local construction, orbit count and effective constants underlying it.

## 1. The anisotropic choice of polarization

Put $D_1=\{0\}\times E$, $D_2=E\times\{0\}$, $L_0=mD_1+D_2$ on $X=E^2$; identify a divisor and its associated line when recording its numerical class. Work temporarily over characteristic zero. Suppose $\gamma\in\operatorname{End}_{\mathbf Z/N}(E[N])$ has trace $s$, determinant $m$, and is nonscalar mod $p$. Form its graph $\Gamma$ of order $N^2$, $\pi:X\to Y=X/\Gamma$ and $\psi:Y\to X$ with $\psi\pi=[N]$. A divisor of $\mathcal O_X(dL_0)$ cannot vanish to order at least $k$ at every point of $\Gamma$ if
$$
              d<k\left({N\over\sqrt{2m}}-C_m\right),                    \tag{5}
$$
for an effectively fixed $C_m$ (one may take $2$). Indeed the Néron–Severi group of $E^2$ is the integral symmetric matrices as $\operatorname{End}_{\overline{\mathbf Q}} E=\mathbf Z$, with self-intersection twice the determinant. For an integral effective curve $D$ on $Y$, the matrix of $\pi^*D$ kills the graph, since its line is invariant under the kernel. Independence of $1,\gamma$ in the residue endomorphism ring implies independence modulo every power of $p$ by successive division. Thus the matrix equals $N\left(\begin{smallmatrix}u&v\\v&z\end{smallmatrix}\right)$. Its nonzero inner form is positive semidefinite by intersection with elliptic curves of rational slope and translates. Write $\nu=u+mz>0$. The canonical translations on the pullback line commute on the graph. Computing the theta commutator as the product of the Weil pairings for the first projection, second projection and addition gives exponent
$$
  (u-v)+(z-v)\det\gamma+v\det(1+\gamma)=u+m z+s v.
$$
For details of this pairing computation and the algebraically trivial part see §2 of the [higher-order determinant proof](R2119-higher-order-contact-masses-at-every-original-cartan-depth-and-cubic-scale-prime-families.md), formal commit ed7dc4913751fc7244757b1120939f5c8c7a7315 and immutable blob 03d62b23f91a0c67f4ce453e3b26ed6bc69842e9. Therefore $N\mid \nu+sv$. Since $|v|\le\sqrt{uz}\le\nu/(2\sqrt m)$ and $|s|<2\sqrt m$, the multiple of $N$ is positive and $\nu\ge cN$ for $c=(1+|s|/(2\sqrt m))^{-1}>1/2$.

The projection formula gives $(\psi^*L_0)\cdot D=N\nu$, $D^2=2(uz-v^2)\le\nu^2/(2m)$. For its multiplicity $\mu$ at zero one has $\mu(\mu-1)\le D^2$ by adjunction on the blowup and positive geometric genus of the integral curve. If $\mu\ge cN/\sqrt{2m}$ this gives $N\nu\ge(\sqrt{2m}N-2m/c)\mu$; if $\mu$ is smaller this follows from $\nu\ge cN$. Add over the components of any divisor. The pushforward of a divisor vanishing as above has multiplicity at least $kN^2$ (the quotient map is étale), and intersection with $\psi^*L_0$ equal to $2mdN^2$. This proves (5) with $C_m=1/c<2$. In particular restriction to the order-$<k$ jets on the graph has full source rank $n=md^2$, for every such $\gamma$, including ones outside the chosen Cartan and its normalizer.

## 2. Integral jets and the price of a graph of degree $m$

We use the marked Moret–Bailly determinant, complete integral jet flags and first nonzero exterior coefficient of the higher-order source just cited, §§3–5. We give the numerical changes and the part concerning colliding marked sections. Take $d$ even and positive satisfying (5). Use a marked Moret–Bailly model for each $(E,\mathcal O_E(md[0]),E[N])$ and $(E,\mathcal O_E(d[0]),E[N])$ over a common finite Galois number field; take the product with exterior tensor line $\mathcal L$. Both models' identity-component cotangents are the same semistable lattice $\omega_E$ by Bosch–Lütkebohmert–Raynaud, *Néron Models*, §7.4 Prop. 3 and Cor. 4. At a good place these are the proper good abelian schemes. The exact normalized source slope is $-h_F(E)+\frac14\log(md^2/(2\pi)^2)$ by Pazuki, *Theta height and Faltings height*, Th. 3.4(ii),(iv),(v); marked torsion lines have degree zero. A base change of either model preserves the section lattice by that theorem. The external product section space is the tensor product with the product $L^2$ norm (equivalently apply the theorem to the marked product).

Use the external direct sum of the jets at the $N^2$ individually indexed marked sections, even when several reduce to the same geometric point. Each order-$i$ grade has $i+1$ line factors of degree $i h_F(E)$. These are Taylor coefficients in the symmetric algebra of the two smooth conormal lines, with integral saturated steps and no factorial denominators. For a fixed graph choose the first generically nonzero Plücker grade in lexicographic order of the complete exterior flag. It gives a single determinant line map over the number field. Written in any integral local frame respecting the flag it is divisible by the sum of all Smith exponents of the jet restriction; the earlier exterior grades vanish identically. Its archimedean norm can be computed in any triangularly adapted frame. The individual coefficient rows are bounded by the Gaussian-frame polydisc estimate of that source: use radius $\min(1,\sqrt{\Im\tau/(md)})/4$ and Cauchy for orders $<k$ in the two coordinates. This changes the constants by a factor depending on $k,m$ only. Applying Hadamard in this one grade and dividing the Arakelov degree identity by the rank gives
$$
 {1\over n}\sum_{v\text{ finite}} n_v\,{s_v\over e_v}\log q_v
 \ \le\ \left(1+{N^2\Sigma_k\over md^2}\right) h_F^+(E)
       +O_{k,m}(\log(2N)+\log(2+h)),\quad
 \Sigma_k=\sum_{i<k}i(i+1)={k(k^2-1)\over3}.                            \tag{6}
$$
Here $n_v=[K_v:\mathbf Q_{q_v}]/[K:\mathbf Q]$, $e_v$ is its absolute ramification degree, $s_v$ the sum of the unnormalized Smith valuations, and $h_F^+=\max(h_F,0)\le h/12+O(1)$. The constants are effective. In particular (6) is proved for a single fixed determinant at every place, irrespective of membership of $\gamma$ in a local Cartan.

At a good place suppose all marked pairs of this graph lie, modulo a uniformizer power $t^M$, on the graph of a truncated endomorphism of degree $m$ on the good model, arising from an endomorphism on an isomorphic good truncated model. The closed graph in the truncated surface has ideal $I=(t^M,f)$ locally in the good surface. Its special fibre $Z$ is an elliptic curve with $Z^2=0$ and $L_0\cdot Z=2m$, including subgroup-scheme multiplicities for inseparable isogenies. For $0\le j<d/2$ the symmetric class $dL_0-jZ$ has square $2m(d^2-2dj)>0$ and positive intersection with $L_0$. Every effective integral curve on the abelian surface has nonnegative square, so the Hodge index theorem and the ample cone containing $L_0$ show this class has positive intersection with every effective curve. Nakai–Moishezon gives ampleness. Multiplication by large prime-to-characteristic integers, its trace splitting and Serre vanishing show $H^1=0$ in every characteristic. Riemann–Roch gives $m(d^2-2dj)$ independent sections.

The colon filtration of $I^j$ lifts this special-fibre space to $I^j\mathcal L$ sections, independent on reduction in the source lattice. Explicitly $(I^j:t^i)$ is generated by $t^{\max(M(j-l)-i,0)}f^l$ for $0\le l\le j$, by reduction modulo $t$ and regularity of $\bar f$. Its image on reduction cuts out $(j-\lfloor i/M\rfloor)Z$ for $0\le i\le Mj$, with kernel $t(I^j:t^{i+1})$ before the last step. Descending from $(I^j:t^{Mj})=(1)$ and the $H^1$ vanishings gives the surjection. At each marked section $x$, $I\subset(t^M)+I_x$, so in jets modulo $I_x^k$ these lifts have values divisible by $t^{M(j-k+1)}$ for $j\ge k$. Counting disjoint blocks of $M$ Smith thresholds for $k\le j<d/2$ therefore yields
$$
 {s_v\over n e_v}\ \ge\ {M\over e_v}\, {H_k(d)\over d^2},
 \qquad H_k(d)=d(d/2-k)(d/2-k+1).                                       \tag{7}
$$
The factor $m$ in the section count has cancelled the source rank factor $m$. This proof requires all pairs to match the indicated graph modulo $t^M$. It does not require disjoint reductions of the marked sections, a fact needed when the place in (7) is above $p$.

## 3. The thickness on good models at every rational prime

Fix one $q$ with $L=v_q(J-j_*)>0$. In this section valuations are normalized by $v(q)=1$. Over a finite local extension there are good models of $E$ and $C$ identified as pointed Weierstrass curves modulo an ideal of thickness
$$
                        u\ge L/w-c_q,                                   \tag{8}
$$
when the right-hand side is positive. The nonnegative $c_q$ depend only on the fixed reference and vanish outside an explicitly finite set; their products with $\log q$ are effectively bounded. The identification respects the group law, since it is an isomorphism of pointed elliptic curves over that base. We verify (8) without using a coarse deformation parameter at a supersingular point or at residue characteristic two or three.

For $j_*=0$ take $C:y^2=x^3+1$ (any fixed sextic twist becomes this model over a fixed finite extension). A short equation of $E$ after scaling has the form $y^2=x^3+A'x+1$ since $J\ne1728$. Then
$$
              (A')^3=-{27\over4}\,{J\over J-1728}.
$$
For $q>3$ this gives $v(A')=L/3$. The two equations are identical to this thickness and their discriminants are units. For $q=2,3$ the same identity gives $v(A')=L/3+O_q(1)$ when $L>v_q(1728)$. If $L\le v_q(1728)$, enlarge the fixed $c_q$ to cover it. For $j_*=1728$ take $C:y^2=x^3+x$ and scale $E$ to $y^2=x^3+x+B'$; then
$$
                 (B')^2=-{4\over27}\,{J-1728\over J}.
$$
This gives thickness $L/2$ outside $2,3$, and $L/2+O_q(1)$ at those primes once $L>v_q(1728)$.

For $j_*\ne0,1728$ choose the common family
$$
    y^2=x^3-3c(x_0)x-2c(x_0),\qquad c(x_0)={x_0\over x_0-1728},
$$
whose invariant is $x_0$. Both original curves with these invariants become isomorphic to the corresponding equations after finite extension. For $L>v_q(j_*-1728)$, one has
$$
 v\bigl(c(J)-c(j_*)\bigr)=L+v_q(1728)-2v_q(j_*-1728).
$$
Outside $q\mid6j_*(j_*-1728)$ and at positive contact, both reference coefficients and discriminant are units, giving thickness at least $L$. At primes in the fixed set, small $L$ again has bounded weight. To justify the claim for large $L$ in all three cases, fix once at each reference bad prime an admissible Weierstrass change over a finite extension taking the reference to an integral good model; potential good reduction follows from integral $j_*$. Apply the **same** change to the varying equation. Each change of a transformed coefficient is a fixed linear combination of the two short-coefficient errors (for $x=u_0^2X+r$ the additional constant contribution uses the fixed $r$), with fixed powers of $u_0$ in the denominators. The normalized thickness consequently decreases by a bounded fixed amount, and whenever the result is positive the new discriminant remains a unit. All constants can be computed: for a fixed curve one may enumerate algebraic coordinate changes over number fields with a specified place extending $q$, testing integrality and unit discriminant. Such a change exists by potential good reduction; approximation by algebraic numbers preserves the inequalities for the good model, or one can use its division field of level $l\ge3$ prime to $q$ and the usual integral reduction algorithm there. Thus the finitely many constants in (8) cost an effective $O_C(1)$ in the logarithmic weight. Choose the extension large enough to define $\alpha$; it extends to the good group scheme by the Néron property, and restricts to the common thickening together with $\bar\alpha=s-\alpha$. Their special-fibre degrees are $m$ by constancy of degree of an isogeny in good reduction.

## 4. Genuine $p^a$-groups on the common thickening

Write $C_{\rm loc}$ and $E_{\rm loc}$ for the good models just obtained. For $q\ne p$, restriction of the common model isomorphism at thickness $u$ identifies their $[N]$ finite étale groups. Over a strictly henselian DVR this identifies the full generic groups of marked points uniquely, by specialization of finite étale schemes, compatibly with addition. Thus there is a group isomorphism $F:E[N]\to C[N]$ whose points match in the common thickening to normalized depth $u$. All these statements can be made over a finite local extension containing the indicated coordinates. In particular the abstract endomorphism $\gamma=F^{-1}\alpha F$ gives a graph matching the geometric endomorphism on the thickening at every marked point; $s-\gamma$ does the same for $\bar\alpha$.

Here is the replacement for finite étaleness at $q=p$. If $u>2a$, the common isomorphism gives an additive bijection of the full characteristic-zero $p^a$-torsion groups at thickness $u-a$. Enlarge to a complete finite DVR where the charts, actual torsion and relevant value denominators are defined. For $P\in E[N]$, the image of $P\bmod t^{eu}$ under the common pointed group isomorphism lifts to a section $S$ on $C_{\rm loc}$ by smoothness and completeness. Here $e=v_t(p)$, so $eu$ is an integer. The formal parameter of $[N]S$ has depth at least $u$. In the smooth integral one-dimensional formal group of $C$, solve $[N]X=-[N]S$ with parameter of depth at least $u-a$. In a formal parameter $T$, $[N](T)=NT+O(T^2)$ with integral higher coefficients. Either Hensel's lemma at $T=0$, or iteration of $T\mapsto N^{-1}(t(-[N]S)-([N](T)-NT))$, gives the solution on this ball: increments gain at least $u-2a>0$ in normalized valuation. Nonzero arguments of depth $>a$ have $v([N](T))=a+v(T)$, so the formal $N$-torsion in that ball is zero.

Set $F(P)=S+X\in C[N]$. It is the unique $N$-torsion point on $C$ with the required congruence to $P$ at depth $u-a$ under the common pointed group identification. In particular it is independent of the lift $S$. The sum $F(P_1)+F(P_2)$ and $F(P_1+P_2)$ have identical reductions at depth $u-a$, and are both $N$-torsion, so are equal. If $F(P)=0$, then $P$ itself is $N$-torsion in the formal ball of depth $u-a>a$ on $E$, hence $P=0$. The two groups have the same cardinality $N^2$ in characteristic zero, proving surjectivity. This establishes a single $\mathbf Z/N$-linear group isomorphism for all marked points. It has invertible determinant. Even if the Weil pairing of a particular choice of ordered bases changes by that determinant, the trace and determinant of the conjugate endomorphism $\gamma=F^{-1}\alpha F$ are exactly $s,m$ in $\mathbf Z/N$. No symplectic normalization of $F$ is necessary for the theta calculation of §1. Naturality of the congruence with the integral $\alpha$ shows that $F(\gamma P)=\alpha F(P)$ identifies the entire graph with the truncated endomorphism, to depth $u-a$. The same assertion holds for $s-\gamma$.

Let $u'$ denote the available matching depth, and use zero if (8) gives no positive depth, or if $q=p$ and $u\le2a$. If the budget below has zero depth there is no need to choose a graph there. Altogether
$$
              u'\log q\ \ge\ {M_q\over w}
                         -O_C(1)-2\,{\bf1}_{q=p}\log N.                 \tag{9}
$$
For $q=p$ and $u>2a$ the actual loss from $u$ is only $a$. Normalized depths can be converted to integral exponents by finite extension; the maps are formed only to those ideals. Smoothness, trace and determinant here have been checked also for ramified good-model base change. We never identify the $p$-divisible groups of the two characteristic-zero curves at infinite precision.

## 5. One orbit of unordered pairs for all the places above $q$

Put $R=\mathbf Z/p^a$, $S=\mathcal O_{\mathbf Q_{p^2}}/p^a$ for the unramified quadratic ring, and let $\sigma:z\mapsto\bar z$ be conjugation. Use an actual marking in which the arithmetic image is contained in the normalizer $G=S^\times\rtimes\langle\sigma\rangle$. Indeed a normalizing element acts by an $R$-algebra automorphism on the full Cartan algebra spanned by the units, and the kernel is multiplication by units. Over this unramified quadratic ring its only automorphisms are the identity and conjugation. This argument does not assume an image equal to $G$.

Take any graph from a place over $q$ in §4 with positive $u'$. Both $\gamma$ and $s-\gamma$ have the nonscalar residual characteristic polynomial data required in (5): $\alpha$ has characteristic polynomial $T^2-sT+m$ on the characteristic-zero Tate module and its discriminant is a $p$-unit. Consider just the $G$-orbit of the unordered pair $\{\gamma,s-\gamma\}$. Its size is at most
$$
                               p^a(1+1/p).                              \tag{10}
$$
Here no commutation with the Cartan is imposed. To check this, put $D=2\gamma-s\,{\rm id}$. Every $R$-linear endomorphism of $S$ is uniquely $A+B\sigma$. For example evaluate on $1$ and a trace-zero unit $\xi$ with $\bar\xi=-\xi$ and solve using $2\xi\in S^\times$. The trace of $B\sigma$ is zero and the matrix trace of multiplication by $A$ is $A+\bar A$. Thus for $D=A+B\sigma$ one has $\bar A=-A$. If $B=0$, conjugation by $\sigma$ swaps $D,-D$. Otherwise write $B=p^j b$ with $b\in S^\times$, and take $z=\xi b$. Conjugation by $z\sigma$ sends $D$ to $\bar A+(z/\bar z)\bar B\sigma=-D$. In both cases the stabilizer of the unordered pair contains the scalars and a nonscalar outer element. Since $|G/R^\times|=2p^a(1+1/p)$, this proves (10).

To account for arithmetic places, take a finite Galois field containing all markings, twists and number-field data of the models. At one fixed place above $q$ choose the genuine local matching from §4. Every other place above **that same rational $q$** is obtained by transport under a Galois automorphism. The chosen graph is thereby conjugated by the actual torsion representation, a subgroup of $G$. Transferring its good-model identification gives a truncated endomorphism of the same degree at the transported place, and the normalized matching depth stays $u'$. When a local isomorphism was initially built after further finite local extension, perform (7) over this local compositum. Smith exponents of the downstairs map simply scale by ramification under base change. Thus no simultaneous preselection of global coordinates for Hensel lifts is necessary. Both members of the transported pair match, one for the transported endomorphism and the other for its difference from $s$. Choose one representative per unordered pair in the orbit, once over the number field. At every place above $q$ at least one of these selected representatives therefore gives (7) with $M/e_v=u'$ (or a larger depth). All normalized local degrees over $q$ add to one. The orbit in (10) can depend on $q$; these particular single-prime inequalities are not summed over different rational $q$.

## 6. The limiting coefficient and actual bounds

For the list just proved in (10), sum the separate global budgets (6) and retain their local lower estimates (7) above $q$. Using $h_F^+(E)\le h/12+O(1)$ gives
$$
 {H_k(d)\over d^2}u'\log q\ \le\
 N(1+1/p)\left[\left(1+{N^2\Sigma_k\over md^2}\right)
    \left({h\over12}+O(1)\right)+O_{k,m}(\log(2N)+\log(2+h))\right].    \tag{11}
$$
The inequality is vacuous when the chosen depth is zero; then (9) by itself suffices in the ensuing limit. For fixed $k$ choose any $0<\lambda<1/\sqrt{2m}$ and $d=2\lfloor\lambda kN/2\rfloor$. This satisfies (5) for all sufficiently large $N$, and $H_k(d)/d^2=d/4+O_k(1)$. The one-level original period estimate R1838, inequality (1) over the degree-at-most-two Cartan field, gives $N\ll1+h$ with an effective absolute constant, hence $h\to\infty$ and $(\log N+\log(2+h))/h\to0$ effectively and uniformly. Inserting (9) cancels the additive $O_C(1)+2\log N$ in this normalized limit, even at $q=p$. For fixed $k,\lambda$ the limsup bound for $M_q/h$ is
$$
 w(1+1/p)\left[{1\over3\lambda k}
                +{1-1/k^2\over9m\lambda^3}\right]                       \tag{12}
$$
up to an effective $o(1)$ as $N$ grows; equivalently divide the left side by $1+1/p$ before taking the limsup. Choose $k$ sufficiently large and then $\lambda$ sufficiently close to $1/\sqrt{2m}$ from below (or vice versa). This proves (1). To spell out effectivity, all constants in (6) are given by fixed jet estimates in the cited source, (5),(7) are integral numerical inequalities, and (8) has just a finite effectively computable list of exceptions. For a fixed margin first choose one $k,\lambda$ using (12), then solve the elementary decay of $(1+\log(2+h))/h$ and use $N\ll1+h$ for the remaining bounded $h$. This proves the stated effective prime-power bound. When all actual prime powers are $\le M$, their product over the separate primes divides $\operatorname{lcm}(1,2,\ldots,\lfloor M\rfloor)$; no independence assumption on the Cartan characters enters.

For (4) take $M_q=b\log q$, and use $h\le M_q+\log(1+|j_*|)$; enlarge the effective height bound for the finite small range before applying (1) and (3). The same proof with the stated additive constant treats the rational family with varying $B$. For example, $A=j_*B+q^b$ allows unrestricted square and cube valuations of the two elliptic-point numerators away from $q$ consistent with this identity, with no hypothesis concerning them in this result. The absolute bound for $j=\pm q^b$ includes negative $j$ and the entire contact at $2$ or $3$, and the bound for $j=1728\pm q^b$ allows every even contact order. The use of a single dominating contact and its single arithmetic orbit is what permits inert or supersingular reductions here.


## Verification and relation to the ordinary-contact results

The root, height and Kummer readers independently read the entire 25,018-character source. The integral-model inputs and the full global flag construction are those of the linked higher-order proof: Pazuki's marked model, Theorem 3.4(i)–(v), and Bosch–Lütkebohmert–Raynaud §7.4, Proposition 3 and Corollary 4. The remaining changes are proved above: the polarization has degrees $(md,d)$, the source rank is $md^2$, the local graph costs $2m$, and these factors cancel in the Smith estimate.

At the residual characteristic the common model is not used to assert an isomorphism of infinite $p$-divisible groups. The finite-group bijection is proved for each actual $p^a$ by a contraction at depth $u-a>a$; uniqueness gives its group law, and the depth lost in the final bound costs at most $2\log N$. The orbit estimate applies to the one genuine unordered pair and its transports above the same rational prime. It does not assume that unrelated rational primes supply the same orbit.

The maximum in (3) is strictly less than one by exact integer comparison:
$((42/41)2\sqrt2/3)^2=14112/15129<1$. Thus the gap used for the ten families is uniform, including a varying contact prime equal to the residual prime. The ordinary multi-prime results use a separate Frobenius matching argument and can be summed over their indicated primes; the present single-prime estimate is not silently summed over arbitrary primes.

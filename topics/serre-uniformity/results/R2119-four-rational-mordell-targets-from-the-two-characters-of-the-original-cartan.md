# Four rational Mordell targets from the two characters of the actual nonsplit Cartan

Let $E/\mathbf Q$ be non-CM and let $p>37$ be one of its actual nonsplit-normalizer primes. Write $K=K_p$ for its rotation field, $d_K$ for its rational squareclass, $J=j(E)$, and $d_2=[J-1728]\in\mathbf Q^\times/\mathbf Q^{\times2}$ for its two-division sign class. The point may have integral $J$. Let $p^*=(-1)^{(p-1)/2}p$ and $A_b:y^2=x^3+b^2$, with $b$ understood up to rational cubes. Superscripts in parentheses on elliptic curves are quadratic twists.

Use each of the following two entries at $p$, including both entries in the same column when $p=1,8\bmod9$. The width is $dp$.

| $p\bmod 9$ | $s$ at $d=3$ | $s$ at $d=6$ |
|---|---|---|
| $1,8$ | | $p,p^2$ |
| $2,7$ | $4p$ | $2p^2$ |
| $4,5$ | $4p^2$ | $2p$ |

Let $e=\pm1$ be the representative of $-dp/3\bmod3$, and put $b=sJ^e$. For each entry the two rational targets are

$$
 B_0=A_b^{(d_2^{[d=6]}d_K^{[p=2\bmod3]})},\qquad
 B_1=A_b^{(p^* d_2^{[d=6]}d_K^{[p=3\bmod4]})}.                 \tag{1}

$$
Here a bracket in an exponent denotes the indicator of its assertion. Define

$$
 L(p)=\frac{p(p-1)}2\log\frac{p(p+1)}{p-1},\qquad
 H=h(J)=\log\operatorname{den}(J)+\log^+|J|.

$$
For each of these four targets one has, with an effective absolute constant,

$$
 \operatorname{rank}B_i(\mathbf Q)=0\quad\Longrightarrow\quad
 \log\operatorname{den}(J)\le\tfrac12 L(p),\qquad
 H\le\tfrac12 L(p)+Cp^2.                                       \tag{2}

$$
Thus above the full-height bound all four rational ranks are positive. For a nonintegral $J$, one pole with order divisible by $p^2$ already forces all four to be positive for every $p>37$.

For either fixed table entry the extension detecting the new line can also be read directly from the rational point groups. Put

$$
 F=\mathbf Q\bigl(\sqrt{p^* d_K^{[p=3\bmod4]+[p=2\bmod3]}}\bigr).

$$
This is genuinely quadratic and ramified at $p$, since $K$ is unramified there. Rational quadratic-twist descent identifies the ranks of the two eigenspaces of $B_0(F)$ with the ranks of $B_0,B_1$. In particular above the height bound $\operatorname{rank}B_0(F)\ge2$, with both eigenspaces nonzero. A rational rank-one $B_0$ whose rank stays one over this specified $F$ satisfies (2). The type of a marking translate within the old $C$-invariant line alone cannot give this assertion.

### The two lines and the arithmetic sign

We use the modular curve, the adelic split marking and the normalized newvector from the [two rational Mordell twists](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md). Its first target is $B_0$. For the other target start with the *rational modular elliptic curve* $A'_s=A_s^{(p^*)}$. The corresponding newform is $f_s$ twisted by the quadratic Dirichlet character of conductor $p$; this follows by the quadratic twist of the two-dimensional Tate representation and equality at good primes. There is no auxiliary character to choose at a pole of $J$.

At 2 and 3 the twisting character is unramified, so the integral-unit types, the order-three marking line, and the sign at 2 when $d=6$ are unchanged. At $p$ write $V$ for the finite type of $A_s$ on $G=\mathrm{PGL}_2(\mathbf F_p)$, and $\eta(g)=(\det g/p)$. The new type is $V'=V\otimes\eta$. In the principal series case this twists the reciprocal cubic characters by the quadratic character of $\mathbf F_p^\times$. Both remain ramified, distinct and inverse, now of order six. In the depth-zero cuspidal case it multiplies the regular nonsplit cubic parameter by the quadratic character pulled back by the norm; the parameter is again regular, of order six. Both new central characters are trivial, the conductor exponent is still two at $p$, and the new rational form has the same conductor $(dp)^2$. Equivalently these assertions follow from the tame two-dimensional inertia, with the old distinct reciprocal order-three characters becoming distinct reciprocal order-six characters. The split-diagonal invariant line is still unique: in the cuspidal case all nonidentity regular split character values are zero, and in the principal series the free affine orbit contributes one while the two fixed points have nontrivial stabilizer characters. The normalized split pullback and its translates therefore give this one irreducible local type. Quadratic twisting at the level of the rational newform is essential here.

Let $C\subset G$ be the actual nonsplit Cartan. Its restriction of $\eta$ is its unique nontrivial quadratic character, by surjectivity of the norm modulo squares. The space $(V')^C$ is the quadratic-character line of $C$ in $V$. In the principal series model restriction to $C$ is regular since $C$ acts freely and transitively on $\mathbf P^1(\mathbf F_p)$. In the cuspidal model the torus character on nonidentity elements is $-\beta-\beta^{-1}$ with $\beta$ of order three and the identity contributes $p-1$. Thus the quadratic character has multiplicity one in this case as well. It is distinct from the old invariant line in both cases.

To compute its rational quadratic descent, take an element of the other normalizer coset, which acts on $C$ by inversion. Half the involutions of that coset are split and half nonsplit. For a split involution its determinant squareclass is $-1$; for a nonsplit involution it is the other squareclass. The old principal character has value $2$ on split involutions (the cubic parameters are trivial on $-1$) and $0$ on nonsplit ones. The old cuspidal character gives $0$ on split and $-2$ on nonsplit ones. Multiplying these values by $\eta$ and averaging on the coset yields the same scalar $(-1/p)$ on $(V')^C$ for both types. For instance the nonsplit contribution in the latter case is $(-2)(-(-1/p))/2$. Consequently the outside coset supplies precisely $d_K^{[p=3\bmod4]}$.

For the actual marked point project to $(V')^C$ at $p$, to the physical first-frequency cubic line at 3, and to the dyadic sign when present. Write $M=\mathbf Q(\sqrt{-3})$. On $G_M$ the line has character $\kappa_J^e\,d_2^{[d=6]}d_K^{[p=3\bmod4]}$: the cubic root $E_4/\eta_{\rm Ded}^8$ of $j$ transforms under translation by $dp/3$ as in the original table, so $e$ is unchanged. The starting homomorphism is to the rational curve $A'_s$, with no separate Galois character on its rational modular parametrization. The cubic coordinate change and then the quadratic sign twist give exactly $B_1$ in (1). Equivalently one may transfer $A'_s$ to $A_s$ over $\mathbf Q(\sqrt{p^*})$; this contributes the displayed $p^*$ **once**. That field is already inside the cyclotomic field of the $p$-marking. The $-3$ quadratic twist of each resulting curve is rationally 3-isogenous to it. Thus rank zero over $\mathbf Q$ kills the marked evaluations over $M$ after tensoring. This is an assertion about each $e_Cg$ output separately, with the actual small-prime marking and with the Cartan projection on the output.

### Finite and complex estimates for the twisted form

We give the checks for applying the previously proved quantitative estimates because $A'_s$ is a different modular quotient. Let $U$ be the unipotent group at a cusp. Twisting by $\eta$ is trivial on $U$; every nonzero additive character still has a rank-one projector $e_a$. Write $e_C$ for averaging in $V'$, and put $T'_a=p(p+1)\operatorname{tr}(e_ae_C)$. Since $V'$ has integral rational character, $T'_a$ is a real cyclotomic integer. Its nonzero-frequency conjugates are all positive: if they all vanished the invariant line would be fixed by $C$ and $U$, which generate a subgroup containing $\mathrm{PSL}_2(\mathbf F_p)$, impossible in this irreducible of dimension $p\pm1$. Their sum over $\mathbf F_p^\times$ is at most $p(p+1)$, exactly the input to the same norm upper bound. Conjugating the Cartan in the Tate frame relabels the frequency.

At each true pole $q$, $p\mid-v_qJ$ and $q\ge2p-1$, so all the finite averaging denominators are units. The normalized split form has first coefficient one and integral cusp expansions at $q$ as before, including after marking translations. Its Hecke coefficients are still bounded by $2n$ at every positive index $n$. The successive exponents on the selected $2,3$ line after 1 are $1+di$, $i\ge1$. The genuine zero logarithms first hold for the individual geometric $e_Cg$ outputs. After forming the Fourier combinations on the input, the first coefficients become $\operatorname{tr}(e_ae_C\rho'(g))$, simultaneously divisible by $q^{-v_qJ/p}$ at the chosen place. The argument and division by the indices in the radial integral are those of the rational Mordell table. Schur inversion applies over the unramified coefficient ring since $q\nmid|G|$. Reflection taking $a$ to $-a$ and the group-algebra antiinvolution give the same divisibility on the reversed product $e_Ce_a$, so $\operatorname{tr}(e_ae_Ce_a)$ pays twice the local order. This proves $\operatorname{den}(J)^2\mid |N_{\mathbf Q(\zeta_p)^+/\mathbf Q}T'_1|^p$ using one norm at all poles. This is the [squared-divisibility proof](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md) on the new type. The arithmetic-geometric mean bound proves the finite inequality in (2).

For the [quarter-leading archimedean bound](R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md), the integral correspondence and the Sturm cutoff use the conductor $(dp)^2$, the rational integral finite character and the one-dimensional split-diagonal invariant, just checked. The $3$-component stays supercuspidal in the same inertial class for the definite transfer. The character of $V'$ still has absolute value at most two on regular semisimple elements, and its dimension is still $p\pm1$; thus the fixed Brandt-tree return estimate gives $O(p/\log p)$ eigenforms with $a_5=0$ in this type. The selected rational form itself has $a_5=0$ since 5 is inert in $M$ and good. Consequently the same two-stage integral Hecke correspondence gives the $\exp(-Cp)$ lower bound for nonzero periods. The order of a torsion evaluation before the last descent is polynomial in $p$: its field $M(E[dp])$ is Galois of polynomial degree, and $A'_s$ has the full Eisenstein order over $M$. The CM torsion and rational isogeny argument of the [full-height proof](R2119-the-full-height-at-either-specified-rational-mordell-target.md), §2, applies without change. All component cusp and $\sqrt{p^*}$ markings are in this field. Clearing the CM and Cartan denominators on the individual maps likewise costs only a polynomial. The radial period argument thus gives zero integrals in the deep complex cusp, before taking external Fourier combinations. Matrix coefficient orthogonality there yields $T'_a\ll p^C |X|^{2d}$ with $X$ the width-$dp$ parameter. Removing that one embedding from the very same norm as above proves the full inequality (2); the shallower complex region costs $O(p^2)$. No comparison of the two different integer norms for $V$ and $V'$ was made.

### A rank-zero computation independent of both original quadratic fields

Suppose

$$
 p=5\bmod12,\quad p=2\ \text{or}\ 5\bmod9,\quad
 j=\begin{cases}2&p=2\bmod9,\\1&p=5\bmod9,\end{cases}\qquad
                   [J]_3=[2p^j]_3.                              \tag{3}

$$
Here $[\ ]_3$ denotes the global rational cube class, not a class in $\mathbf Q_3$. At width $3p$ one has $b=4p^{3-j}J$ and $p^*=p$. Condition (3) makes $b$ a rational cube. As $p=1\bmod4$, the additional target is precisely $A_1^{(p)}:y^2=x^3+p^3$, independently of $K$ and $d_2$. In the old row the target would instead be $A_1^{(d_K)}$.

Here is a general elementary rank calculation. If the signed squarefree integer $D$ has all its prime factors $5\bmod12$, including an empty product, then $A_1^{(D)}$ has rational rank zero. Translate its rational two-point to $X=0$. In the usual degree-two isogeny descent the curve and its dual have coefficients in $Y^2=X(X^2+aX+b')$ given by

$$
       (a,b')=(-3D,3D^2),\qquad (a',b'')=(6D,-3D^2).

$$
The descent class of a finite nonzero $X$ is $[X]_2$, and the two-point gives $[b']_2$ or $[b'']_2$, respectively. Everywhere the possible squareclasses have squarefree support dividing $3D$, by comparing valuations when $X$ is nonintegral or at primes not dividing the constant term. On the first curve they are positive since the quadratic factor has negative discriminant. At $l\mid D$, any odd valuation below or above one makes the right side have odd valuation. At valuation one, writing $X=Dz$ with $z$ a local unit forces a root of $z^2-3z+3$, respectively $z^2+6z-3$, modulo $l$. The discriminants $-3$ and $48$ are both nonsquares for $l=5\bmod12$. Hence neither image includes those primes. The first image is exactly $\{1,3\}$. The second is contained in $\{1,-1,3,-3\}$ and contains $-3$. The class $-1$ would give a primitive quartic solution

$$
                  z^2=-u^4+6D u^2v^2+3D^2v^4.

$$
If $3\nmid u$, reduction modulo 3 is impossible, and if $3\mid u$, then $3\nmid Dv$ and the right side has valuation one. Thus the second image is $\{1,-3\}$. The rational two-isogeny rank formula gives rank zero. Explicitly each curve has exactly one nonzero rational two-torsion point, say $T,T'$, which generate the respective isogeny kernels. If $T'=\phi(P)$ for a rational $P$, then $[2]P=\hat\phi(T')=0$. Thus $P$ is $O$ or $T$, both of which map to $O$, a contradiction. The two group-index sequences therefore give $2^{r+1}=|\alpha||\alpha'|/2$, hence $2^r=1$ for the two images just computed. This proof also allows replacing the squareclass of $D$ by $-3D$ by the rational 3-isogeny. In particular it applies with $D=p$ in (3).

For every actual input (3), including integral $J$, inequality (2) now holds with no unspecified rank, class-number or discriminant hypothesis. Since an attained prime is potentially good at itself and $v_pJ=j\bmod3$, $p$ is a true positive nontriple contact. The simultaneous lower height inequality (6) in the quarter-leading theorem, which uses the [sharp coefficient-prime contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md), implies for all sufficiently large such $p$:
* the attained depth at $p$ is exactly one;
* $p$ is the unique largest attained prime, and every other attained $r$ satisfies $r\le(1/\sqrt2+o(1))p$;
* if $N$ is the product of all attained large-prime powers, then $N/2^{\omega(N)-1}\le(1/(2\sqrt2)+o(1))p^2$.

When $J$ is nonintegral, every pole is outside $2,3,p$, and its order is divisible both by $N$ and by 3 from (3), hence by $3N$. The finite bound in (2) gives $3N\log(2p-1)\le L(p)/2$, in particular $N<p(p-1)/12$ for every $p>37$ in (3). A single pole of order divisible by $p^2$ is likewise excluded for all these $p$.

The application (3) has variable, nontrivial original cube class, unlike the four fixed-CM comparisons with $J$ a rational cube. The valuations at $p$ are compatible with the supersingular $j=0$ branch precisely because $p=2\bmod3$; the conditions do not prescribe good reduction at the coefficient prime. The dyadic table still applies, e.g. $v_2J=4$ is among its cubic-inertia possibilities. The proof gives necessary constraints for any original exceptional prime satisfying (3), without asserting existence of a non-CM curve with that exception. A single attained first layer of arbitrarily large $p$ is not excluded by these estimates.

### Relation to the existing determinant-twist identity

[R174, §6.1](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md) correctly shows that simultaneously twisting both a cuspidal parameter and its selected Cartan character changes its row only by column units. That statement concerns $(V,\varphi)\mapsto(V\otimes\eta,\varphi\eta|_C)$. The second line in (1) keeps the selected character equal to $1$ in the new type; in the old type it is $\eta|_C$, whereas the old target used $1$. Thus the two actual line conditions here are distinct, and the old column-unit identity does not identify them. Earlier conditional consumers of a $p^*$ twist do not give the explicit descent (1) or the rank computation (3). No central-value assumption or generic-fiber rank was inserted to produce this new zero-rank target.

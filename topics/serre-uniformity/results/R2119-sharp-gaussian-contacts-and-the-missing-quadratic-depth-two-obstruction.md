# Sharp Gaussian contacts at the coefficient prime and the missing-quadratic depth-two obstruction

Status: proved, using the established actual finite-layer inertia comparison and determinant construction specified below. The first result concerns an attained nonsplit-Cartan level at a prime of defect four. The application excludes the second attained level, above an effective absolute threshold, in the coefficient-prime quadratic-twist branch with a rank-zero comparison. It includes integral original invariants. It does not bound all first-layer exceptional primes.

Write $J=j(E)$ for the invariant of a non-CM elliptic curve over $\mathbf Q$, and use throughout the **full logarithmic height**

$$
 H=h(J)=\log\max(|A_J|,B_J),\qquad
 J=A_J/B_J,\quad (A_J,B_J)=1,\quad B_J>0.

$$
This is the same height in the upper and lower bounds below.

## 1. Statements and the actual scope

Let $r>37$, and suppose the actual representation on $E[r^a]$, $a\ge1$, is contained in the normalizer of an unramified nonsplit Cartan $C_{r^a}$. At $r$, let $\delta$ denote the minimal discriminant valuation, and assume

$$
                         \delta\in\{3,9\}.                 \tag{1}

$$
Normalize $v(r)=1$, and put

$$
 m=\frac12v_r(J-1728),\qquad
 \tau_b=\frac1{r^{2(b-1)}(r^2-1)},\qquad
 \epsilon_b=m-b+\frac r{r^2-1}.                             \tag{2}

$$
Then $r\equiv3\bmod4$, $m\in\frac12+\mathbf Z_{\ge1}$, and

$$
                            a\le\lfloor m\rfloor.          \tag{3}

$$
After the common good-reduction scaling, there is one group isomorphism between the actual $r^a$-torsion and that of a Gaussian CM comparison, defined by closest formal parameters. For a point of exact order $r^b$, $1\le b\le a$, the distance from its comparison point is exactly $\epsilon_b$. In particular the whole $r^a$-torsion is matched modulo precision

$$
                    \epsilon_a\ge\frac12+\frac r{r^2-1}.  \tag{4}

$$
The order-four automorphism transported by this isomorphism belongs to the **actual** $C_{r^a}$. It is one of its unique pair $\gamma,\gamma^{-1}=-\gamma$ with characteristic polynomial $X^2+1$. That pair is preserved by the global representation.

Set $N=r^a$, and define

$$
 d_N=2\left\lfloor\frac{N/\sqrt2-2}{2}\right\rfloor,\qquad
 G_N=\frac{d_N-2}{4},\qquad
 C(H,d)=\frac H{12}+C_0+\log(d+H+20),                       \tag{5}

$$
where $C_0$ is an effective absolute constant in the established positive-contact determinant estimate. Then the following finite inequality holds:

$$
 \boxed{\quad G_N\left(m-a+\frac r{r^2-1}\right)\log r
                       \ \le\ C(H,d_N).\quad}              \tag{6}

$$
There is no factor two on the right of (6): one fixed characteristic-zero graph minor works at every place above $r$, allowing the two inverse local automorphisms. In particular for every $\eta>0$, uniformly for sufficiently large $N$ depending only on $\eta$,

$$
                   H\ge
             \left(\frac3{2\sqrt2}-\eta\right)N\log r.      \tag{7}

$$

Here is the consumer. Let $p>37$ be an actual nonsplit-normalizer prime with $p\equiv1\bmod6$. Let $K$ be its rotation field, let $D_E$ be its projective division field, and put

$$
 M=\mathbf Q(\sqrt{-3}),\quad n=p+1,\quad
 p^*=(-1)^{(p-1)/2}p,\quad
 B:\ y^2=x^3+b,\qquad b=-1728\Delta_E
                              \quad\bmod\mathbf Q^{\times6}.   \tag{8}

$$
Here $B$ is the actual marked-neighbor target and $\Delta_E$ is the original discriminant class. Suppose that

$$
 B^{(p^*)}\ \text{is $K$-isogenous to an elliptic curve $A/\mathbf Q$,}
 \quad A\text{ is good at }p,\quad
                         A(K)\otimes\mathbf Q=0.           \tag{9}

$$
The curve $A$ is necessarily CM by the same quadratic field as $B$, since it is isogenous to it over $\overline{\mathbf Q}$. There is an effective absolute $p_0$, independent of $K,A,E$, such that

$$
 \boxed{\ p>p_0\ \Longrightarrow\
        E[p^2]\text{ is not contained in a nonsplit-Cartan normalizer.}\ } \tag{10}

$$
In (10), the first-level Cartan is the reduction of the putative attained second-level Cartan, as usual. No assumption that $J$ is nonintegral is made.

The explicit nonzero toric-period branch supplies (9) with $A=A_{16}:y^2=x^3+16$, when $3$ is inert in $K$, $3\nmid h_K$, and the stated $K$-isogeny at the $p^*$-twist holds. This application is discussed in §8. The complete local proof comes first; in particular it treats the potential half-depth $m=1/2$ before using any iteration requiring $m>1$.

## 2. Good models and the exact first error

Take a minimal short equation at $r$,

$$
 E:\ y^2=x^3+a_{\min}x+b_{\min}.

$$
Potential good supersingular reduction and the minimal discriminant identities of [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) give, under (1),

$$
 3v(a_{\min})=\delta,\qquad 2v(b_{\min})>\delta,\qquad
                         v(J-1728)=2v(b_{\min})-\delta.    \tag{11}

$$
Thus $m=v(b_{\min})-\delta/2$ is a positive half-integer. Let $u=r^{\delta/12}$, and use the good models

$$
 \mathcal E:\ y^2=x^3+A x+B,\qquad
 \mathcal E_0:\ y^2=x^3+A x,
 \quad
 A=\frac{a_{\min}}{u^4}\in\mathbf Q_r^\times,\quad
 B=\frac{b_{\min}}{u^6},\quad v(A)=0,\quad v(B)=m.           \tag{12}

$$
The extension adjoining $u$ has ramification index four. The comparison curve has good reduction already over an unramified extension. The common special curve has invariant $1728$. Since it is supersingular, $r\equiv3\bmod4$: if $r\equiv1\bmod4$, its Hasse scalar is
$\binom{(r-1)/2}{(r-1)/4}A^{(r-1)/4}$, a unit.

Use the formal parameter $T=-x/y$ on both models, and write

$$
             f(T)=[r]_{\mathcal E}(T),\qquad
             f_0(T)=[r]_{\mathcal E_0}(T).

$$
The universal short-equation formulas, localized at their unit discriminants, show that the difference of each coefficient is divisible by $B$. The linear coefficients are both $r$. Modulo $r$, multiplication by $r$ factors through relative Frobenius, whose pullback sends $T$ to $T^r$. Thus the differences in degrees $2,\ldots,r-1$ are divisible by $rB$.

Write $r=4h+3$. The coefficient in degree $r$, modulo $r$, is the Hasse scalar for the common invariant differential. The elementary expansion, also recorded in R294 (294.39)–(294.40), is

$$
 H_r(A,B)=B A^{h-1}
       \left(d_0+\sum_{j\ge1}d_j(B^2/A^3)^j\right),
 \qquad
 d_0=\frac{(2h+1)!}{(h+1)!(h-1)!}\in\mathbf Z_r^\times.     \tag{13}

$$
The bracket is a unit for every $m>0$. Consequently the difference of the degree-$r$ coefficients has valuation exactly $m$. For every $z$ with $0<v(z)\le\tau_1$,

$$
                    v\bigl(f(z)-f_0(z)\bigr)=m+r\,v(z).   \tag{14}

$$
Indeed a term of degree $j<r$ has valuation at least $1+m+jv(z)>m+rv(z)$, since $(r-j)\tau_1<1$; every difference of degree $j>r$ has valuation at least $m+jv(z)>m+rv(z)$. This also justifies the convergent power-series comparison. Formula (14) requires only $m>0$, so it is available at the provisional boundary $m=1/2$.

The Gaussian automorphism of $\mathcal E_0$ is

$$
                 \alpha(x,y)=(-x,iy),\qquad T\longmapsto iT, \tag{15}

$$
where $i^2=-1$ lies in the unramified quadratic extension of $\mathbf Q_r$.

## 3. A finite-flat isomorphism normalized on its entire special group scheme

Put $E':y^2=x^3+a_{\min}x$ over $\mathbf Q_r$. It has the same minimal discriminant valuation $\delta$; its good model after the same scaling $u$ is $\mathcal E_0$.

At the attained layer $r^a$, the full inertia comparison of [R2118](R2118-full-depth-inertia-and-principal-ideals.md), equation (1) and its finite-flat proof, applies to the actual representation. It also applies to $E'[r^a]$, using its genuine Gaussian coefficient-ring action and good supersingular reduction. With matched choices of unramified quadratic embedding, both inertia characters are

$$
 \psi_{\rm LT}\bmod r^a\cdot
 [(\omega_2^{B_\delta}/\bar\psi_{\rm LT})],
 \qquad B_\delta=1-\frac{\delta(r^2-1)}{12}.                \tag{16}

$$
The brackets denote the Teichmüller correction. Hence there is an isomorphism of the full $I_r$-modules $E[r^a]\simeq E'[r^a]$. This only concerns the attained finite layer.

The isomorphism is an inertia-fixed member of a finite set of torsion maps. It is therefore defined over a finite unramified extension $K_0/\mathbf Q_r$. Enlarge $K_0$ unramifiedly to include $i$, and put $L_0=K_0(u)$, $R_0=\mathcal O_{L_0}$, with $v(\pi_0)=1/4$. Since $4<r-1$, small-ramification full faithfulness extends this generic map, and also its inverse, to an isomorphism

$$
                F:\mathcal E[r^a]_{R_0}
                         \longrightarrow\mathcal E_0[r^a]_{R_0}. \tag{17}

$$
This is the same published finite-flat extension used in the sharp cubic-contact proof: [Raynaud, Théorème 3.3.3 and Corollaire 3.3.6(1)](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=28). It applies to the finite $r$-power groups here. No extension of the coefficient-ring action to the whole Tate module of $E$ is assumed.

The full inertia equivariance in (16), and uniqueness of extension, preserve the semilinear descent diagrams. If $\sigma(u)=\xi u$, the two good models have the same special-fibre descent map $(x,y)\mapsto(\xi^2x,\xi^3y)$. As $\xi$ has order four, this map is $\alpha$ or its inverse. Inertia fixes the residue field. Therefore $\bar F$ commutes with the geometric order-four automorphism on the **whole** special finite group scheme.

Here is the centralizer calculation needed to normalize (17). Over an algebraic closure $k$ of the residue field, the contravariant Dieudonné module $D$ of the special supersingular curve is free of rank two over $W(k)$; its $r^a$-torsion has module $D/r^aD$. The two distinct Teichmüller eigenvalues $i,-i$ of $\alpha$ split it into two rank-one summands. Frobenius interchanges them, since $r\equiv3\bmod4$. Its determinant has valuation one. Label bases so that

$$
 F_D(e_1)=u_1 e_2,\qquad F_D(e_2)=r u_2 e_1,\qquad
                         u_1,u_2\in W(k)^\times.

$$
The relation $F_DV_D=V_DF_D=r$ gives the further unit leg
$V_D(e_1)=\sigma_W^{-1}(u_2^{-1})e_2$.
An endomorphism commuting with $\alpha$ is diagonal, say $\operatorname{diag}(x,y)$. Commuting with these two unit legs gives

$$
                         y=\sigma_W(x)=\sigma_W^{-1}(x).

$$
It follows that

$$
 \operatorname{Cent}_{\operatorname{End}(\bar{\mathcal E}_0[r^a])}(\alpha)
           =W_a(\mathbf F_{r^2})=\mathbf Z[i]/r^a.          \tag{18}

$$
The converse follows from the same equations and the Gaussian action. Dieudonné anti-equivalence concerns all finite-group-scheme morphisms; both unit legs were used, so no uncontrolled last truncated layer remains. A published formulation of this classification is [Milne, Algebraic Groups, Theorem 11.46](https://www.jmilne.org/math/Books/iAG2017.pdf#page=240), together with Demazure, LNM 302, III §6.

The unit $\bar F^{-1}$ in (18) lifts to an element of $\mathbf Z[i]$ with norm prime to $r$, which acts invertibly on the CM $r^a$-torsion. Composing $F$ with it, we may arrange

$$
                              \bar F=\operatorname{id}.  \tag{19}

$$
This is an adjustment of a finite-flat group map, not an asserted isomorphism of whole elliptic curves.

All torsion on either special supersingular curve is supported at the identity. Let $P_a(T)$ be the distinguished monic polynomial of $[r^a]_{\mathcal E}(T)$; it has degree $r^{2a}$, constant term zero, and reduces to $T^{r^{2a}}$ modulo $\pi_0$. Represent the pullback of the target formal parameter by its unique remainder $g(T)$ of degree below $r^{2a}$ in $R_0[T]/(P_a(T))$. Equations (19) and $F(0)=0$ imply

$$
                          g(T)-T\in\pi_0 T R_0[T].         \tag{20}

$$
The same assertion holds for the inverse. Thus for corresponding nonzero parameters $z,q$,

$$
              v(q)=v(z),\qquad v(q-z)\ge\frac14+v(z).      \tag{21}

$$
Higher-degree terms of a finite-flat automorphism are all covered by (20).

## 4. The half-depth boundary, the iteration, and the necessary depth

First restrict the actual map (17) to $r$-torsion. On the unramified CM model every nonzero parameter has valuation $\tau_1$. Equation (21) gives the same valuation for all nonzero points on $\mathcal E[r]$, without presupposing $m>1$. Every distance between distinct $r$-torsion parameters on $\mathcal E$ also has valuation $\tau_1$: the formal group law expresses the parameter of their difference as their parameter difference times a unit.

For any good formal elliptic group, invariance of its differential gives valuation $1$ for $[r]'$ at an $r$-torsion root. Factoring its distinguished polynomial, the sum of the distances from a root to all the other roots is therefore $1$. Let $q$ be a nonzero CM $r$-torsion parameter and $z$ that of its inverse image under (17). By (21) their distance exceeds $\tau_1$, so all the distances to the other roots remain unchanged. We obtain

$$
       v(f(q))=v(q-z)+1\ge1+\frac14+\tau_1.                \tag{22}

$$
But (14), with $f_0(q)=0$, gives $v(f(q))=m+r\tau_1$. The value $m=1/2$ contradicts (22). Since $m$ is a positive half-integer,

$$
                                  m\ge3/2.               \tag{23}

$$
This proves the boundary directly. It is consistent with the already recorded R294 defect-four Hasse bound, but does not borrow an iteration valid only above that boundary.

We can now use $m>1$. On the unramified supersingular CM model the coefficients of $f_0$ of degrees $2,\ldots,r^2-1$ are divisible by $r$, and its degree-$r^2$ coefficient is a unit. The differences are divisible by $B$, of valuation $m>1$, so the same Newton polygon applies to $f$. Induction with $f(T)-T(Q)$ proves that on both curves every point of exact order $r^b$ has parameter valuation $\tau_b$. The formal group law then gives, for distinct torsion parameters of level at most $r^a$,

$$
                             v(z-z')\le\tau_1.             \tag{24}

$$
At an $r^b$-torsion root, the invariant-differential identity gives derivative valuation $b$, and hence

$$
                        \sum_{z'\ne z}v(z-z')=b.          \tag{25}

$$

Take a CM parameter $q$ of exact order $r^b$. Under $f_0$ its successive nonzero valuations are $\tau_b,\ldots,\tau_1$. At the first step, (14) gives error valuation $m+r\tau_b>1$. An existing error $w$ of valuation above one is propagated by $f$ with exact increase one: its linear Taylor term has valuation $v(w)+1$, since $f'$ is $r$ times a unit, whereas higher terms have valuation at least $2v(w)$. At the next step the new error supplied by (14) has smaller valuation than the propagated one, because

$$
                       r(\tau_{j-1}-\tau_j)<1\quad(j\ge2).

$$
Thus the newly inserted error dominates at every step, and

$$
                    v([r^b]_{\mathcal E}(q))=m+r\tau_1.  \tag{26}

$$
Further applications of $f$, after the CM point has reached zero, each increase the valuation by one. In particular for $b\le a$,

$$
             v([r^a]_{\mathcal E}(q))
                        =m+(a-b)+r\tau_1.                \tag{27}

$$

Apply (21) to a primitive $r^a$-torsion pair $z,q$. Its distance is at least $1/4+\tau_a>\tau_1$, so (24)–(25) and factorization give

$$
                 m+r\tau_1=v([r^a]_{\mathcal E}(q))
                                  \ge a+\frac14+\tau_a.   \tag{28}

$$
Since $r\tau_1<1/4$, this implies $m>a$, and the half-integrality of $m$ proves (3).

The same argument on the restricted level $r^b$, using (26), now gives the exact equality

$$
                              v(q-z)=m-b+r\tau_1
                                         =\epsilon_b.    \tag{29}

$$
It also proves uniqueness of the closest comparison root, since every other torsion distance is at most $\tau_1$, while (29) is larger. The matching is already the group isomorphism (17); no unproved additivity of a pointwise Hensel choice is needed. Any two normalized maps satisfying (20) have the same images by this uniqueness. The common weakest precision over all nonzero points is $\epsilon_a$.

The defect-four hypothesis has been used in the special-fibre centralizer and in the half-integrality. At good or quadratic-good reduction the descent does not impose this Gaussian centralizer; (3) must not be transferred to those branches. The separate special-fibre-discrepancy result treats their integral depths.

## 5. The actual global inverse pair

Transport (15) by the normalized group isomorphism:

$$
                         \gamma=F^{-1}\alpha F
                                  \quad\text{on }E[r^a]. \tag{30}

$$
Both $F$ and the Gaussian CM action commute with full inertia. The residual inertia in R294 is the full nonsplit Cartan in the defect-four case. In particular it contains an element whose two eigenvalues over $\mathbf F_{r^2}$ are distinct and are not in $\mathbf F_r$. Such an element lies in the Cartan of the attained normalizer; its centralizer over $\mathbf Z/r^a$ is precisely that unramified quadratic algebra. Therefore (30) belongs to the actual $C_{r^a}$.

Conjugacy with the Gaussian CM action gives trace zero, determinant one and $\gamma^2=-1$. In the unramified quadratic algebra there are exactly two roots of $X^2+1$, namely $\gamma$ and $-\gamma=\gamma^{-1}$; their distinct residual roots lift uniquely since $2$ is a unit. Global Galois normalizes the attained Cartan, and therefore preserves this one inverse pair.

In the good coordinates, (29) for $P$ and for $\gamma P$, together with $F(\gamma P)=\alpha F(P)$, gives

$$
                        v\bigl(T(\gamma P)-iT(P)\bigr)
                                      \ge\epsilon_a.      \tag{31}

$$
For the inverse choice replace $i$ by $-i$. Since $\epsilon_a<m$, the good equation $\mathcal E$ itself admits the automorphism (15) after truncation to precision $\epsilon_a$: its only discrepant coefficient is $B$, of valuation $m$. This identifies the actual torsion graph with a truncated degree-one elliptic graph to the stated precision.

At a different place above $r$, Galois transport may interchange the two Gaussian orientations. Our **fixed** global $\gamma$ is still one of that place's two true inverse automorphisms. Both give graphs of degree one with the same local section dimensions. There is no choice of a new global graph at different places.

## 6. One characteristic-zero minor and the contact budget

We specify how the established determinant argument is used at a coefficient prime. Work with $X=E^2$, $D_0=\{0\}\times E+E\times\{0\}$, $L=\mathcal O(d_ND_0)$ rigidified at zero, and the actual graph

$$
                          \Gamma=\{(P,\gamma P):P\in E[N]\}.

$$
The characteristic-zero evaluation has rank $d_N^2$. This is the trace-$s=0$ case of §1 of [the positive-contact proof](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md), whose zero estimate permits both characteristic polynomials $X^2+X+1$ and $X^2+1$. Its proof uses $\operatorname{End}_{\overline{\mathbf Q}}E=\mathbf Z$, the quotient by the full graph, and the nonscalar reduction at every divisor of $N$. All these conditions hold here. The number $d_N$ in (5) is the same admissible even degree; no change of its normalization is made.

Choose one invertible $d_N^2$-row minor over a number field once for all places. The Moret–Bailly section and fibre lattices, their compatibility with the good proper product model, and the archimedean norm estimate in that proof §2 give

$$
 \sum_{v\ {\rm finite}}
 \frac{[F_v:\mathbf Q_q]}{[F:\mathbf Q]}\,
       \frac{s_v}{e_vd_N^2}\log q
                              \le C(H,d_N).               \tag{32}

$$
Here $s_v$ is the sum of the Smith exponents of the full evaluation matrix, and $e_v$ is the ramification index over $\mathbf Q_q$. The valuation of the selected minor is at least this sum at every place; nonselected finite contributions are nonnegative. The bound is in terms of the full $H=h(J)$.

At a place above $r$, enlarge the local field so that all sections and the precision in (31) are integral. Write $k_v=e_v\epsilon_a$. The ideal of the truncated automorphism graph is locally
$I=(\pi_v^{k_v},g)$, where $\bar g$ cuts out a smooth degree-one elliptic graph. All actual graph sections evaluate $I$ into $(\pi_v^{k_v})$, by (31). The good-model sections may collide at the identity; this does not affect the following lattice argument.

For $1\le j<d_N/2$, the degree-one graph $Z$ on the special surface has

$$
 h^0(L_s(-jZ))=d_N^2-2jd_N,\qquad H^1(L_s(-jZ))=0.

$$
The colon-ideal filtration of the cited proof §3 lifts those sections through $I^jL$. Explicitly, the local generators of $(I^j:\pi_v^\ell)$ are
$\pi_v^{\max(k_v(j-h)-\ell,0)}g^h$, $0\le h\le j$.
Their successive reductions, and the displayed $H^1$-vanishing, give surjectivity onto $H^0(L_s(-jZ))$. Thus at least $d_N^2-2jd_N$ Smith exponents are at least $jk_v$. Summing the resulting bounds gives

$$
                       s_v\ge k_vd_N^2\,\frac{d_N-2}{4}
                                   =e_v\epsilon_a d_N^2G_N.  \tag{33}

$$
This computation uses finite flat sections and the proper smooth product, not finite étaleness of the $N$-torsion. Hence it remains valid at $r\mid N$; the former exclusion of coefficient primes concerned the missing torsion matching, now supplied by §§2–5.

Take $F/\mathbf Q$ Galois containing all these data. The fixed pair in §5 allows (33) at every $v\mid r$, for the same global $\gamma$ and the same minor in (32). Since
$\sum_{v\mid r}[F_v:\mathbf Q_r]/[F:\mathbf Q]=1$,
their total contribution is $G_N\epsilon_a\log r$. Equation (32) proves (6). In particular no averaging over two unrelated graphs, and no loss of half the places, occurs.

For completeness, (4) and (6) give

$$
 H\ge6G_N\log r-12C_0-12\log(d_N+H+20).                    \tag{34}

$$
As $G_N=N/(4\sqrt2)+O(1)$, this proves (7). If $H\ge N^2$, (7) is immediate for large $N$. Otherwise the last term of (34) is $O(\log N)$, uniformly negligible compared with $N\log r$. The threshold is effective and absolute for a fixed $\eta$.

## 7. The original missing quadratic character gives a full-height upper bound

Assume (8)–(9). The rotation field is imaginary quadratic, $p$ is inert and unramified in it, and $K\ne M$; these are the actual local normalizer consequences, with $p\equiv1\bmod6$ and $p$ split in $M$. The residual inertia is the full linear Cartan here, so the actual projective rotation group over $K$ is $C_n$, of order $n=p+1$.

Let

$$
                     \beta:G_K\longrightarrow\{\pm1\}

$$
be the character of $K(\sqrt{p^*})/K$. The Legendre character of the cyclotomic determinant factors through the original projective representation because scalar matrices have square determinant. On the linear nonsplit Cartan the determinant is the norm $\mathbf F_{p^2}^\times\to\mathbf F_p^\times$, and its Legendre character induces the unique nontrivial quadratic character of $C_n$. Thus $\beta$ is that actual quadratic rotation character, and its field lies in $D_E$. It is nontrivial since $K/\mathbf Q$ is unramified at $p$ whereas $\mathbf Q(\sqrt{p^*})/\mathbf Q$ is ramified there.

The twist isomorphism over $K(\sqrt{p^*})$ tensors the $G_K$-action on Mordell–Weil points by $\beta$. A nonzero $\beta$-projection of the original marked-neighbor array on $B$ would consequently give a nonzero trivial projection on $B^{(p^*)}$, and then on $A$ by the $K$-isogeny. It would belong to $A(K)\otimes\mathbf Q$, contradicting (9). Thus the whole original character of order two is absent. This statement applies in either CM coefficient type; there is only one order-two character.

Apply [the sparse cyclotomic norm theorem](R2119-a-sparse-cyclotomic-norm-for-missing-cm-rotation-characters-at-all-places.md), equation (2), with its parameters $m=2,e=1,s=n$. Its immutable proof blob is $\texttt{e0c28475c75f9f1e7f5192c29d86af2253070196}$. That theorem uses the true raw marked array and proves an inequality for $h(J)$, including its archimedean term. It gives

$$
 H\le B_p:=
       \frac{p(p-1)}4\log\frac{p^2}{p-1}
                  +C_s p\log(2(p+1)),                     \tag{35}

$$
where $C_s$ is an effective absolute constant. In particular

$$
                      B_p=\left(\frac14+o(1)\right)p^2\log p. \tag{36}

$$
The separate denominator inequality of that theorem is not being substituted for (35). This distinction permits the integral-$J$ application.

## 8. Good reduction of the twist forces precisely the Gaussian branch

The prime $p$ is unramified in $K$. Because $A$ has good reduction at $p$, the $K$-isogenous curve $B^{(p^*)}$ has good reduction at each place of $K$ above $p$. Good reduction descends through an unramified extension: the inertia criterion for good reduction is unchanged. Therefore $B^{(p^*)}$ is good over $\mathbf Q_p$.

At $p>3$, a curve $y^2=x^3+c$ is good if and only if $v_p(c)\equiv0\bmod6$. This follows directly by the minimal scaling and $\Delta=-432c^2$. The coefficient of the twist is $(p^*)^3b$. Since the original $b$ has valuation congruent to $\delta=v_p(\Delta_{E,\min})$ modulo six, (9) forces

$$
                                  \delta+3\equiv0\bmod6.

$$
Among the actual potentially good minimal values
$\{0,2,3,4,6,8,9,10\}$, this is exactly

$$
                                   \delta\in\{3,9\}.      \tag{37}

$$
Thus the local theorem applies. It also forces $p\equiv3\bmod4$, and hence $p\equiv7\bmod12$ in the consumer. This deduction uses the actual twist and its good reduction; no unsupported sextic-class choice has been introduced.

If a second level is attained, apply (34) with $N=p^2$, regardless of any higher attained level. Combining it with (35), using the monotonicity of the logarithm, gives the necessary finite numerical inequality

$$
       6G_{p^2}\log p
             \le B_p+12C_0+12\log(d_{p^2}+B_p+20).         \tag{38}

$$
Its left side has leading term
$(3/(2\sqrt2))p^2\log p$; the right side has leading term
$(1/4)p^2\log p$. Since $3/(2\sqrt2)>1/4$, (38) fails for all $p$ above an effective absolute threshold. For example $p_0$ may be defined by any effective point beyond which this displayed strict reverse inequality is guaranteed by the explicit constants $C_0,C_s$. This proves (10). No numerical value of those constants or unperformed scan is claimed.

For the stated explicit $A_{16}$ application, the already established coefficient-prime-twist toric-period proof gives a two-class quaternionic eigenfunction with integer values $2,-1$. When $3$ is inert in $K$, the unweighted maximal-order toric sum $P_0$ has $P_0\equiv-h_K\bmod3$. Thus $3\nmid h_K$ gives $P_0\ne0$. The matched Waldspurger identity and Nekovář's theorem for the trivial character, with $K\ne M$, then give $A_{16}(K)\otimes\mathbf Q=0$. Its reduction at $p>37$ is good. Hence any actual original target whose $p^*$-twist is $K$-isogenous to this $A_{16}$ satisfies (9), and the conclusion (10) follows. This paragraph consumes the established toric statement; it does not reinterpret a nonzero unshifted rational point as a trivial constituent after twisting.

The original coefficient-prime-twist result already excludes every nonintegral attained second layer for all $p>37$ by the sharper denominator argument. The added conclusion here is the absolute-threshold exclusion also when the original $J$ is integral, together with the exact Gaussian own-prime contact budget. The interval $37<p\le p_0$ has not been inspected by a computation.

## 9. Dependencies, prior scope, and the remaining problem

The arithmetic inputs are the actual inertia and finite-flat comparison in [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) and [R2118](R2118-full-depth-inertia-and-principal-ideals.md), and the lattice, zero-estimate, and metric proof in [the full positive-contact result](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md). The latter already allows trace zero and degree-one Gaussian graphs; its local restriction $q\nmid N$ was in the torsion-matching argument. The full Smith and Moret–Bailly compatibility used in (32)–(33) has no such restriction.

The [older single-prime contact result](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md), §4, assumed the coarse deformation precision $u>2a$. The sharp cubic result [at every attained depth](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md) concerns the nonintegral cubic branches. Here (14), (20), and the separate initial argument (22) prove the Gaussian half-integer case, and (29) supplies its exact error. Published and recorded prior local-depth statements at elliptic points are not being presented as a newly discovered general local theorem; the present purpose is to pay the actual graph, all-place precision, and the full-height consumer.

The toric input used only in the explicit application is [*A missing quadratic rotation and an integer toric-period divisor at the coefficient-prime twist*](R2119-a-missing-quadratic-rotation-and-an-integer-toric-period-divisor-at-the-coefficient-prime-twist.md), immutable blob $\texttt{58bf20ce538f2bd17525af1fb6f17953f4b3cd15}$, especially §5. The general theorem (9)–(10) needs only the stated good-reduction and rank-zero hypotheses, so its proof is independent of that particular construction of $P_0$.

Nothing here claims that a Gaussian order-four element detected at one coefficient prime is automatically in the actual Cartan at every other original prime. Accordingly (6) is stated on the one attained level $r^a$. No cross-factor phase was inserted. Nor does (10) exclude the first attained layer, control every twist class, or supply absolute Serre uniformity. Those remain separate consumers requiring further original input.

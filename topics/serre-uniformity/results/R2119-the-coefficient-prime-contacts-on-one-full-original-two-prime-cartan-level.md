# The coefficient-prime contacts on one full original two-prime Cartan level

Let $E/\mathbf Q$ be non-CM, and let $p,\ell>37$ be distinct actual nonsplit-normalizer primes for $E$. Keep their actual nonsplit Cartans $C_p,C_\ell$. Suppose that their quotient fields equal $M=\mathbf Q(\sqrt{-3})$ and that the three actual cubic fields

$$
 H_p,\quad H_\ell,\quad M(\sqrt[3]{\Delta})

$$
are distinct lines in one $C_3^2$-extension of $M$, as in [the remaining mixed-plane theorem](R2119-exact-own-prime-conditions-on-the-remaining-mixed-auxiliary-cubic-plane.md). Here $H_r$ is the unique cubic rotation subfield of $\mathbf Q(\mathbf P E[r])/M$, and $\Delta$ is the discriminant of a rational equation of $E$.

Write $J=j(E)=U/V$ in lowest terms, $V>0$, and put

$$
 \begin{split}
 N&=p\ell,\qquad H=\log\max(|U|,V),\\
 m_r&=\frac{v_rJ}{3},\qquad
 \tau_r=\frac1{r^2-1},\qquad
 \varepsilon_r=m_r-1+\tau_r\quad(r=p,\ell),\\
 X_N&=\sum_{\substack{q\nmid6N\\v_qJ>0\\3\nmid v_qJ}}
                   v_qJ\log q,\\
 d&=2\left\lfloor\frac{N/\sqrt2-2}{2}\right\rfloor,\qquad
 G=\frac{d-2}{4},\qquad
 C(H,d)=\frac H{12}+C_0+\log(d+H+20).
 \end{split}                                                    \tag{1}

$$
The effective absolute constant $C_0$ is the one in [the full composite positive-contact proof, §§1–4](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md).

Then

$$
 \boxed{\displaystyle
 G\left(\varepsilon_p\log p+\varepsilon_\ell\log\ell+
                                  \frac{X_N}{3}\right)
       \le 2C(H,d).}                                           \tag{2}

$$
In particular, for every $\eta>0$ there is an effective absolute $N_0(\eta)$ such that these same original curves with $N\ge N_0(\eta)$ satisfy

$$
 \boxed{\displaystyle
 H\ge\left(\frac1{2\sqrt2}-\eta\right)N\log N.}                  \tag{3}

$$
Both coefficient primes contribute to the same full level $N=p\ell$. There are two fixed characteristic-zero graph determinants, corresponding to the two simultaneous-inverse pairs of actual Cartan orientations. No graph or minor is chosen separately for different places.

The local assertion used below is slightly more general than the mixed-plane hypothesis: it needs, at $r=p,\ell$, the already established conditions

$$
 \delta_r=v_r\Delta_{\min}\in\{2,4,8,10\},\qquad
 v_rJ\in
 \begin{cases}
 4+3\mathbf Z_{\ge0},&\delta_r=2,8,\\
 5+3\mathbf Z_{\ge0},&\delta_r=4,10.
 \end{cases}                                                  \tag{4}

$$
Those conditions hold for every remaining mixed plane, not just when both $p+1$ and $\ell+1$ are divisible by nine. They give $m_r>1$ and $r\equiv2\bmod3$ by [R294, Theorem 294.2 and §5](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

The old [single-prime contact theorem, §4](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md) already constructed a genuine $r^a$-torsion matching at the residual prime when the common model thickness $u$ satisfies $u>2a$. Its resulting depth was $u-a$, and its orbit bound allowed endomorphisms outside the actual Cartan. For $a=1$, that criterion gives no positive contact at the smallest depths $m_r=4/3,5/3$ in (4). The new points here are the matching for every $m_r>1$, its membership in the actual Cartan, and its combination with the other torsion factor and all places at the full level $p\ell$.

## 1. The common good model and the exact torsion distances

Fix $r\in\{p,\ell\}$, and write $s$ for the other prime. Normalize valuations by $v(r)=1$. Choose a minimal short model at $r$,

$$
 E:\quad y^2=x^3+a x+b,\qquad
 \delta=v_r\Delta_{\min}.

$$
Its coefficients may be chosen rational: starting with a rational short model, the integral rescalings needed at $r>3$ are powers of $r$. Since $v_rJ>0$, one has $2v_r(b)=\delta$. Put $u=r^{\delta/12}$ and use $x=u^2X,\ y=u^3Y$. The good model and its CM comparison are

$$
 \mathcal E:\quad Y^2=X^3+A X+B,\qquad
 \mathcal E_0:\quad Y^2=X^3+B,
 \quad
 A=a/u^4,\quad B=b/u^6.                                      \tag{5}

$$
Here $v(A)=m_r$, while $B=b/r^{\delta/2}$ is a rational $r$-adic unit. Thus $\mathcal E_0$ has good reduction over the unramified base. Both models and their pointed group laws coincide modulo every ideal of normalized thickness at most $m_r$.

Use the formal parameter $T=-X/Y$ on both curves. For every nonzero point of $\mathcal E[r]$, [R294, (294.26)–(294.30)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) gives

$$
                   v(T(P))=\tau_r.                          \tag{6}

$$
This is the consequence of the Raynaud equation
$X_0^{r^2-1}=d_0^r d_1$, with $d_0$ a unit and $v(d_1)=1$, together with a unit linear coefficient between $X_0$ and $T$. In particular it holds for the actual marked $r$-torsion, not just for a comparison group.

The same equality holds for every nonzero point of $\mathcal E_0[r]$. Indeed the good $j=0$ curve at $r\equiv2\bmod3$ is supersingular. Over its unramified coefficient ring, the reduction of its formal $[r]$ has initial term a unit times $T^{r^2}$. Its linear coefficient in characteristic zero is $r$; all intervening coefficients are divisible by $r$. The Newton polygon of $[r](T)/T$ therefore has the one segment from $(0,1)$ to $(r^2-1,0)$, and all nonzero formal roots have valuation $\tau_r$.

For two distinct $r$-torsion points of either one of these groups,

$$
                 v(T(P)-T(P'))=\tau_r.                      \tag{7}

$$
To check this also when one point is zero, use (6). In general, formal subtraction is $(T_1-T_2)$ times an integral power series with constant term one. Its value is a unit for parameters of positive valuation; the difference point is a nonzero $r$-torsion point. This proves (7).

All calculations can be made in a finite extension containing the two groups and the good models. The unramified statements used in obtaining the comparison model do not assert that its $r$-torsion is unramified.

## 2. A unique near-neighbour is an additive group matching

Set $m=m_r$, $\tau=\tau_r$, and $\varepsilon=m-1+\tau$. In particular

$$
                   \tau<\varepsilon<m.                    \tag{8}

$$
Let $f(T)=[r]_{\mathcal E}(T)$, $f_0(T)=[r]_{\mathcal E_0}(T)$. The universal integral formal group of the short equation gives

$$
                   f-f_0\in A\,T\,\mathcal O[[T]].           \tag{9}

$$
Reduction at $A=0$ is exactly the second model, and both multiplication series have zero constant term; this proves the stated divisibility. Their equal linear term would permit a stronger estimate, but it is not needed.

Take $Q\in\mathcal E_0[r]\setminus\{O\}$, and put $t_0=T(Q)$. Since $f_0(t_0)=0$,

$$
                   v(f(t_0))\ge m+\tau>1+\tau.              \tag{10}

$$
The Weierstrass preparation theorem for the height-two formal group of $\mathcal E$ gives, on parameters of positive valuation,

$$
 f(T)=U(T)\prod_{P\in\mathcal E[r]}(T-T(P)),\qquad
                         U(t_0)\in\mathcal O^\times.         \tag{11}

$$
The distinguished degree is $r^2$, and all its roots are precisely the formal $r$-torsion. If every $v(t_0-T(P))$ were at most $\tau$, (11) would give $v(f(t_0))\le r^2\tau=1+\tau$, contrary to (10). Thus there is a root with distance valuation greater than $\tau$. There is only one by (7).

For this unique root $P$, all the other $r^2-1$ differences have valuation exactly $\tau$, again by (7). Their total contribution in (11) is one. Consequently

$$
                   v(T(P)-T(Q))\ge m-1+\tau=\varepsilon.    \tag{12}

$$
The same conclusion holds if $f(t_0)=0$, with $P$ the root with exactly that parameter. The zero root is matched to zero. Distinct $Q$'s give distinct $P$'s, because their mutual distance has valuation $\tau<\varepsilon$. Counting the $r^2$ points gives a bijection. Denote its inverse by

$$
                  F_r:\mathcal E[r]\longrightarrow
                                      \mathcal E_0[r].      \tag{13}

$$

This is a group isomorphism. To see this without any Lie-space inference, write $F,F_0$ for the two integral formal group laws. Their coefficients coincide modulo $A$. Substitution of matched parameters in their integral series is Lipschitz for the valuation; changing either input by an element of valuation at least $\varepsilon$ changes the output by at least $\varepsilon$. Evaluating $F-F_0$ at parameters of nonnegative valuation gives valuation at least $m>\varepsilon$. Hence

$$
 T(P_1+P_2)\equiv
 T(F_r(P_1)+F_r(P_2))
                      \pmod{\{x:v(x)\ge\varepsilon\}}.

$$
The right-hand sum is $r$-torsion on $\mathcal E_0$. The uniqueness just proved, including for the zero point, identifies it with $F_r(P_1+P_2)$. Thus (13) is an additive $\mathbf F_r$-linear isomorphism for the complete marked group.

After finite ramified extension, $e\varepsilon$ is an integer: $em$ is integral by (5), and $e\tau$ is integral because a nonzero $r$-torsion parameter has valuation $\tau$. Congruence (12) is therefore equality of the two sections in the common smooth model modulo a genuine ideal $(\pi^{e\varepsilon})$. The matching is Galois-equivariant over any field fixing the two equations and the parameter, by uniqueness. It is a matching to this finite thickness; an isomorphism of the two full characteristic-zero formal groups is not asserted.

## 3. The transported automorphism belongs to the actual Cartan

Fix one primitive cube root $\zeta$ in an unramified quadratic extension at $r$. On $\mathcal E_0$ put

$$
                 \alpha(X,Y)=(\zeta X,Y).

$$
It acts on the parameter as $T\mapsto\zeta T$. Define

$$
                 \gamma_r=F_r^{-1}\alpha F_r
                         \quad\hbox{on }E[r].              \tag{14}

$$
This has characteristic polynomial $x^2+x+1$ and determinant one, since these properties are preserved by conjugation. The same polynomial on the CM curve follows from $1+\alpha+\alpha^2=0$ and the fact that $r>3$.

We now identify its Cartan, rather than using its infinitesimal derivative. Let $\mathfrak l:E[r]\to\overline{\mathbf F}_r$ be the faithful $\mathbf F_r$-linear first-residue map in R294, (294.32)–(294.33). It is equivalent, up to a common nonzero residue factor, to dividing the good-model parameter by an element of valuation $\tau$. Because $\varepsilon>\tau$, (12) identifies those first residues. It follows that

$$
                     \mathfrak l(\gamma_r P)
                           =\bar\zeta\,\mathfrak l(P).       \tag{15}

$$
For a tame generator $i$ whose second fundamental character is a generator of $\mathbf F_{r^2}^{\times}$, R294 gives

$$
             \mathfrak l(i^{12}P)
                  =\omega_2(i)^{12}\mathfrak l(P).           \tag{16}

$$
Indeed $12B_\delta\equiv12\bmod r^2-1$ in that result. The scalar in (16) is outside $\mathbf F_r$, since $r+1>12$. The actual matrix $i^{12}$ belongs to $C_r$, and its centralizer in $\operatorname{GL}(E[r])$ is exactly this nonsplit Cartan. Equations (15)–(16) and injectivity of $\mathfrak l$ show that $\gamma_r$ commutes with it. Thus

$$
                              \gamma_r\in C_r.             \tag{17}

$$
The scalar $\bar\zeta\notin\mathbf F_r$, so $\gamma_r$ is nonscalar. This argument distinguishes actual group actions even when their special-fibre Lie actions alone would not.

We also need the other prime $s$. Since $s\ne r$, the $s$-torsion of both good models in (5) is finite étale. Over a strictly henselian good base, the coordinate identification modulo $A$ uniquely lifts to a group isomorphism

$$
                  F_s:\mathcal E[s]\longrightarrow
                                      \mathcal E_0[s]       \tag{18}

$$
whose sections agree to normalized thickness $m$. Define
$\gamma_s=F_s^{-1}\alpha F_s$.

This $\gamma_s$ is an actual inertia element or its inverse. In fact the good-reduction ramification index is $e_0=12/(12,\delta)\in\{3,6\}$. A tame generator with $i(u)=\xi u$, where $\xi$ has order $e_0$, descends to the geometric automorphism

$$
                       (X,Y)\longmapsto(\xi^2X,\xi^3Y)

$$
on the common $j=0$ fibre. The coefficient $B$ is unramified. Thus on the comparison $s$-torsion, its coefficient Galois action is trivial, and the specialization identifies its actual action with this automorphism. When $e_0=3$, take the generator or its inverse; when $e_0=6$, take its square or inverse square. One of these is $\alpha$. Uniqueness of the finite étale lifts proves the equality on the full characteristic-zero $s$-torsion, not just on its fibre. Hence $\gamma_s$ lies in the actual normalizer image, has order three and determinant one. A determinant-one element outside a nonsplit Cartan has square $-1$: writing it as $a\sigma$, its determinant is $-\operatorname N(a)$ and its square is $\operatorname N(a)$. Such an element cannot have order three. Therefore

$$
                             \gamma_s\in C_s.              \tag{19}

$$
The nontrivial three-part of $e_0$ is used here. A good $j=0$ reduction alone, without this inertia assertion, would not justify (19) for the other prime.

## 4. The full $p\ell$-graph has the required common thickening

The canonical primary decomposition gives

$$
 E[N]=E[r]\oplus E[s].

$$
Combine (13) and (18), using addition on $\mathcal E_0$, to obtain a $\mathbf Z/N$-linear group isomorphism

$$
 F_N:\mathcal E[N]\longrightarrow\mathcal E_0[N].

$$
For the $r$-part its sections match to thickness $\varepsilon_r$; for the $s$-part they match to thickness $m_r$. The integral group laws on the common truncated model show that all their sums match to thickness
$\min(\varepsilon_r,m_r)=\varepsilon_r$.

On the common model modulo this ideal, $\alpha$ is an actual group automorphism: the only coefficient in (5) obstructing $(X,Y)\mapsto(\zeta X,Y)$ is $A$, and it has the larger valuation $m_r$. Consequently, for

$$
 \gamma^{(r)}=F_N^{-1}\alpha F_N
                         =(\gamma_p^{(r)},\gamma_\ell^{(r)}),

$$
the complete characteristic-zero graph

$$
        \Gamma_{\gamma^{(r)}}=
                \{(P,\gamma^{(r)}P):P\in E[N]\}             \tag{20}

$$
is contained in the graph of $\alpha$ on the truncated good product model of normalized thickness $\varepsilon_r$. Both components are the actual Cartan elements proved in (17) and (19); each has trace $-1$, determinant one and is nonscalar. The inverse tuple has exactly the same property, with $\alpha^{-1}$ in place of $\alpha$.

This uses the whole original $N$-torsion group. In particular there are $N^2$ characteristic-zero marked sections, even though their $r$-primary parts all specialize to zero. The possible collisions of these sections do not alter the local Smith estimate in the next section.

## 5. Two fixed determinants, with all places counted

Each $C_r$ contains exactly two elements of order three and norm one, namely its two roots of $x^2+x+1$. Choose one $\beta_r$ for each $r=p,\ell$. The four tuples are divided by simultaneous inversion into the two pairs represented by

$$
             \gamma_+=(\beta_p,\beta_\ell),\qquad
             \gamma_-=(\beta_p,\beta_\ell^{-1}).             \tag{21}

$$
Both graphs have the same characteristic polynomial $x^2+x+1$ in every prime factor. These are precisely the hypotheses of the injectivity statement at the full composite level in the cited positive-contact proof, §1. Thus, for each one, the $d^2$-dimensional space of sections of the rigidified
$\mathcal O_{E^2}(d(\{0\}\times E+E\times\{0\}))$
injects into the values on its $N^2$ graph points. Fix a nonzero $d^2$-row minor for each graph once in characteristic zero.

Use one finite Galois number field $F$ containing the original $N$-torsion and the good models and comparison torsion needed at $p,\ell$, with semistable reduction elsewhere. Such enlargement is harmless for the normalized determinant bounds. The comparison curves at $p,\ell$ can be taken with the rational coefficients $B$ in (5). If a further local enlargement is convenient, the Smith exponents and the ramification index scale by the same factor.

Here are the two precise facts from §§2–3 of that prior proof that we use.

* For either fixed graph, the sum of its normalized finite Smith contributions, divided by $d^2$, is at most $C(H,d)$. Every nonzero characteristic-zero maximal minor has valuation at least the full-matrix Smith sum. Thus the same already selected minor works for all finite places.
* If the complete graph of marked sections lies on a truncated automorphism graph to thickness $k$ over a DVR with uniformizer $\pi$, then its Smith sum is at least
  
$$
                              k\,d^2G.                     \tag{22}
  
$$
  This assertion only uses the smooth good product model and the local graph ideal $(\pi^k,g)$, with $\bar g$ a nonzerodivisor. The colon-ideal filtration and the vanishing of $H^1(L_s(-bZ))$ give (22) by summing $d^2-2bd$ for $1\le b<d/2$. It does not require that $N$ be a unit in the DVR, or that the marked sections have distinct specializations.

For every place $v$ above a coefficient prime $r$, (20) selects one of the two inverse pairs in (21). Its chosen representative still matches an automorphism graph, using $\alpha$ or $\alpha^{-1}$. Its Smith sum is therefore at least

$$
                          e_v\varepsilon_r\,d^2G,

$$
where $e_v=v_\pi(r)$. Let $w_v=[F_v:\mathbf Q_r]/[F:\mathbf Q]$. Adding the two fixed determinant inequalities and summing over all $v\mid r$, the contribution is at least

$$
   \sum_{v\mid r}w_v
       \frac{e_v\varepsilon_r d^2G}{e_vd^2}\log r
                      =\varepsilon_r G\log r,              \tag{23}

$$
because $\sum_{v\mid r}w_v=1$.

No agreement of the orientation pair at $p$ and at $\ell$ is presumed. One can in fact use $K_p=K_\ell=M$ to see that conjugation changes both components by the same inversion, so the pair stays fixed above a given rational prime. Formula (23) needs only the two-pair count, and remains valid without this simplification.

At every prime $q$ counted in $X_N$, the old finite étale comparison gives a truncated automorphism graph of normalized thickness $v_qJ/3$. Its actual simultaneous inertia elements form one of the same two pairs (21). Applying (22) and the same all-place calculation adds $G X_N/3$. These are additional nonnegative contributions to the same two determinants already used at $p,\ell$. Their total upper bound is $2C(H,d)$. This proves (2).

## 6. The resulting height bound and its scope

Conditions (4) imply

$$
                  \varepsilon_r\ge\frac13+\tau_r.

$$
Dropping $X_N$ and the positive $\tau_r$-terms from (2) therefore yields

$$
 \frac G3\log N
       \le\frac H6+2C_0+2\log(d+H+20),

$$
or

$$
       H\ge 2G\log N-12C_0-12\log(d+H+20).                 \tag{24}

$$
Since $2G=N/(2\sqrt2)+O(1)$, this implies (3) effectively. For completeness, the logarithm on the right does not require any extra height upper bound: if $H\ge N^2$, (3) is immediate for large $N$; otherwise $\log(d+H+20)=O(\log N)$, uniformly and effectively, and the error in (24) is $o(N\log N)$.

The weighted inequality (2) is stronger than its minimal-depth consequence. For example a coefficient prime with $\delta_r=4$ or $10$ contributes at least $(2/3+\tau_r)\log r$; larger actual values $v_rJ$ contribute their full excess over the one unit of valuation lost in solving the residual-prime division equation.

For nonintegral $J$, the earlier mixed-plane own-prime theorem already gives the stronger lower bound $H\ge3N\log(2N-1)$: every denominator valuation is a positive multiple of $3N$, and every denominator prime is at least $2N-1$. The height consequence (3) also covers the integral branch, where that argument has no denominator prime. The additive contact budget (2) applies to both branches.

This result supplies the coefficient-prime terms previously excluded from the full two-prime positive-contact budget. It is a necessary height condition on the same original curve and same full original level. It does not bound those heights from above, prove a second independent Mordell–Weil point, or give absolute Serre uniformity.

## References and exact dependencies

1. [R294, §§2–5](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md): good short models, actual Raynaud $r$-torsion coordinate, faithful first residue, and exact own-prime inertia. The finite-flat extension and the rank-one Raynaud parameters are proved there from M. Raynaud, *Schémas en groupes de type $(p,\ldots,p)$*, Bull. Soc. Math. France **102** (1974), especially Cor. 3.3.6.
2. [The actual mixed-plane own-prime theorem](R2119-exact-own-prime-conditions-on-the-remaining-mixed-auxiliary-cubic-plane.md), formal commit `0c6de9f758a6f042820b954911af252f4aa8d24a`: precisely (4), including the full-inertia branches. No additional two-division hypothesis is introduced.
3. [The full composite positive-contact proof](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md), immutable proof blob `aab82b1b1b0bcba5b4f43ce71b87ee7341852e90`: the characteristic-zero full-$N$ injectivity, one fixed determinant per graph, normalized Moret–Bailly height budget, local colon/Smith estimate, and simultaneous-inverse orientation count. Its published height input is J.-B. Bost's model theorem as stated in F. Pazuki, *Theta height and Faltings height*, Bull. Soc. Math. France **140** (2012), Thm. 3.4, [published primary source](https://www.numdam.org/articles/10.24033/bsmf.2623/).
4. [The earlier single-prime residual contact proof](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md), immutable blob `2e19478fb07cd5899530411d0f6c4c4b82f5e13d`, §4: the generic $u>2a$ matching already registered. The refinement in §§1–4 above is supplied in full rather than inferred from that more restrictive criterion.

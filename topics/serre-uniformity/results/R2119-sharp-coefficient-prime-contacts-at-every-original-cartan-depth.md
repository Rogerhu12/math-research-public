# Sharp coefficient-prime contacts at every original Cartan depth

Let $E/\mathbf Q$ be non-CM and put $J=j(E)=U/V$ in lowest terms, $V>0$, and $H=\log\max(|U|,V)$. Choose a nonempty finite set $T$ of actual nonsplit-normalizer primes $r>37$, and for each choose an **attained** normalizer exponent $a_r\ge1$. Thus the actual representation on $E[r^{a_r}]$ preserves a nonsplit Cartan up to its involution. Put

$$
 \begin{split}
 N&=\prod_{r\in T}r^{a_r},\qquad t=|T|,\\
 S&=\{r\in T:v_rJ>0,\ 3\nmid v_rJ\},\\
 m_r&=v_rJ/3,\qquad
 \tau_{r,b}=\frac1{r^{2(b-1)}(r^2-1)},\\
 \varepsilon_r&=m_r-a_r+\frac r{r^2-1}\quad(r\in S),\\
 X_N&=\sum_{\substack{q\nmid6N\\v_qJ>0\\3\nmid v_qJ}}
                                  v_qJ\log q,\\
 d&=2\left\lfloor\frac{N/\sqrt2-2}{2}\right\rfloor,\qquad
 G=\frac{d-2}{4},\qquad
 C(H,d)=\frac H{12}+C_0+\log(d+H+20).
 \end{split}                                                     \tag{1}

$$
Here $C_0$ is the effective absolute constant from [the full composite positive-contact theorem](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md). Assume $S\ne\varnothing$.

Then every $s\in T$ satisfies $s\equiv2\bmod3$, and

$$
                  a_r\le\lfloor m_r\rfloor
                         \quad(r\in S).                         \tag{2}

$$
For these same actual levels, with no upper bound imposed on any $a_r$,

$$
 \boxed{\displaystyle
 G\left(\sum_{r\in S}\varepsilon_r\log r+\frac{X_N}{3}\right)
                    \le 2^{t-1}C(H,d).}                         \tag{3}

$$
In particular $\varepsilon_r\ge1/3+r/(r^2-1)$. For every $\eta>0$, an effective absolute $N_0(\eta)$ gives, uniformly for $N\ge N_0(\eta)$,

$$
 \boxed{\displaystyle
 H\ge\left(\frac1{\sqrt2}-\eta\right)
       \frac{N}{2^{t-1}}\log\prod_{r\in S}r.}                    \tag{4}

$$
One may choose all the attained maximum powers of the original curve.

The exact local depth bound (2) is already a known local conclusion: E. Studnia's preprint *On $\mathbf Z_{p^2}/(p^n)$-actions on the torsion of elliptic curves over local fields*, arXiv:2611.37466v1, Corollaries A.2–A.3, treats the corresponding local normalizer depth. Its argument is not used as a premise here. Sections 1–4 below prove the precise necessary implication needed here, using the full-depth inertia comparison already proved in R2118, published finite-flat full faithfulness and the classical Dieudonné classification. Sections 5–7 give the sharper matching and the contribution at $r\mid N$ on the **whole original level**, which is the new consumer.

The former single-prime contact proof gave a matching when its model thickness $u$ satisfies $u>2a$, with contact $u-a$. The previous full composite contact inequalities excluded $q\mid N$. Here the automatically necessary $a_r\le\lfloor m_r\rfloor$ is sufficient for the sharper contact $\varepsilon_r=m_r-a_r+r/(r^2-1)$, including $m_r=a_r+1/3$ and $a_r+2/3$. The coefficient-prime terms in (3) are added to the same $2^{t-1}$ fixed graph determinants as the other positive cubic contacts.

## 1. Good models and all torsion distances

Fix $r\in S$, write $a=a_r$, and normalize $v(r)=1$. Choose a minimal short equation at $r$,

$$
 E:\quad y^2=x^3+a_{\min}x+b_{\min},\qquad
 \delta=v_r\Delta_{\min}.

$$
By [R294, §§2 and 5](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md),

$$
 \delta\in\{2,4,8,10\},\quad
 r\equiv2\bmod3,\quad
 m:=v_rJ/3>1,\quad m\in\mathbf Z+\{1/3,2/3\}.                \tag{5}

$$
The minimal good-reduction ramification index is
$e_0=12/\gcd(12,\delta)\in\{3,6\}$. With $u=r^{\delta/12}$, the good models to be compared are

$$
 \mathcal E:\ Y^2=X^3+AX+B,\qquad
 \mathcal E_0:\ Y^2=X^3+B,\qquad
 A=a_{\min}/u^4,\quad B=b_{\min}/u^6.                        \tag{6}

$$
Here $v(A)=m$, while $B=b_{\min}/r^{\delta/2}$ is an $r$-adic unit already in $\mathbf Q_r$. The good $j=0$ comparison is therefore defined over the unramified base. Its reduction is supersingular. Use the common formal parameter $T=-X/Y$, and put

$$
 f=[r]_{\mathcal E},\qquad f_0=[r]_{\mathcal E_0},\qquad
 \tau_b=\frac1{r^{2(b-1)}(r^2-1)}.

$$
The formal group law and each multiplication series have coefficients in the universal integral short-equation ring. Consequently

$$
 f-f_0\in A T R[[T]],\qquad
 [r^b]_{\mathcal E}-[r^b]_{\mathcal E_0}\in A T R[[T]]        \tag{7}

$$
over any integral good base $R$ containing (6).

The coefficient of $T$ in either $f$ or $f_0$ is $r$. Because the comparison is good supersingular over an unramified DVR, the coefficients of $f_0$ of degrees $2,\ldots,r^2-1$ are divisible by $r$, and its $T^{r^2}$-coefficient is a unit. By $m>1$ and (7), the same assertions hold for $f$. The Newton polygon, or the distinguished polynomial of $f(T)/T$, shows that all nonzero $r$-torsion parameters have valuation
$\tau_1=1/(r^2-1)$.

Inductively, if $Q$ has exact order $r^b$ and parameter of valuation $\tau_b$, the Newton polygon of $f(T)-T(Q)$ has its first segment from $(0,\tau_b)$ to $(r^2,0)$. The intermediate coefficients have valuation at least one, and the subsequent coefficients have nonnegative valuation. Thus all its roots have valuation $\tau_b/r^2=\tau_{b+1}$. This proves, on both curves,

$$
      v(T(P))=\tau_b\quad
               \text{for every point of exact order }r^b.       \tag{8}

$$
All these points specialize to the identity.

For a one-dimensional integral formal group the divided difference of subtraction has a unit constant term. Hence for two different torsion points

$$
 v(T(P)-T(Q))=v(T(P-Q))\le\tau_1.                            \tag{9}

$$
We will also need a sum, not merely this upper bound. The invariant differential is $g(T)dT$, with $g(T)\in R[[T]]^\times$ and $g(0)=1$. Its pullback under $[r^b]$ gives

$$
 [r^b]'(T)=r^b\frac{g(T)}{g([r^b](T))}.

$$
In particular the derivative at any $r^b$-torsion root has valuation $b$. Weierstrass preparation gives a degree $r^{2b}$ distinguished polynomial for $[r^b]$, times a power-series unit. All its roots are the torsion parameters. Differentiating at one of them proves

$$
 \sum_{\substack{Q\in\mathcal E[r^b]\\Q\ne P}}
                  v(T(P)-T(Q))=b.                         \tag{10}

$$
The same holds on $\mathcal E_0$. These statements have been proved before using (2), and so will not introduce a circular depth assumption.

## 2. The exact error at a CM torsion parameter

We first refine (7). For $0<v(z)\le\tau_1$,

$$
                    v(f(z)-f_0(z))=m+r\,v(z).              \tag{11}

$$
Here is the coefficient verification.

Over the universal short-equation ring in characteristic $r$, multiplication by $r$ is Verschiebung composed with relative Frobenius. In the parameter $T$, the latter pulls back to $T^r$. Thus the coefficients of $f$ of degrees $1\le i<r$ are divisible by $r$ before specialization. Their differences at $A$ and at $0$ are divisible by $rA$; the linear difference is zero. The coefficient of $T^r$ modulo $r$ is the scalar of the differential of Verschiebung. This is the Hasse scalar in the common invariant differential. R294, equations (294.25), (294.34)–(294.35), gives

$$
 H_r(A,B)=A B^{(r-5)/6}
                   \left(c_0+\sum_{j\ge1}c_j(A^3/B^2)^j\right),
       \qquad c_0\not\equiv0\bmod r.                        \tag{12}

$$
It follows that the $T^r$-coefficient of $f-f_0$ is $A$ times a unit. All the remaining coefficient differences are divisible by $A$. The $T^r$-term in (11) therefore has valuation $m+r\,v(z)$. Terms of smaller degree have valuation at least $m+1+i\,v(z)>m+r\,v(z)$; terms of larger degree have valuation at least $m+i\,v(z)>m+r\,v(z)$. There can be no cancellation of its unique minimum. This proves (11).

A second elementary equality controls propagation of an error. If $v(x)>0$, $v(d)>1$, then

$$
                v(f(x+d)-f(x))=1+v(d).                    \tag{13}

$$
The linear Taylor term has this valuation by the invariant-differential formula. All higher Taylor coefficients are integral, and $2v(d)>1+v(d)$.

Now take $q=T(Q)$ for a point $Q\in\mathcal E_0[r^a]$ of exact order $r^a$. Put
$q_j=f_0^{\,j}(q)$ and
$d_j=f^{\,j}(q)-q_j$. For $0\le j<a$,
$v(q_j)=\tau_{a-j}$. Equation (11) starts the induction with
$v(d_1)=m+r\tau_a>1$. At the next step,

$$
 d_{j+1}=
 \bigl(f(q_j+d_j)-f(q_j)\bigr)+
                         \bigl(f(q_j)-f_0(q_j)\bigr).

$$
If $b=a-j\ge1$, the valuations of these two terms are respectively

$$
                  m+1+r\tau_{b+1},\qquad m+r\tau_b.

$$
The latter is strictly smaller, because

$$
             1+r\tau_{b+1}-r\tau_b
                        =1-r^{1-2b}>0.

$$
Induction, including the final $q_a=0$, therefore proves the exact identity

$$
 \boxed{\displaystyle
        v([r^a]_{\mathcal E}(q))=m+r\tau_1.}                \tag{14}

$$
Its right side is independent of $a$. This calculation concerns evaluation of the original formal series at an actual CM torsion parameter. It does not assert that the two curves already have isomorphic $r^a$-torsion.

## 3. An actual finite-flat isomorphism normalized on its special fibre

We now use the attained original level $r^a$. Let

$$
                         E':y^2=x^3+b_{\min}.

$$
It has the same minimal discriminant valuation $\delta$, and after the same scaling $u$ it is $\mathcal E_0$. Its CM field at $r$ is the unramified quadratic extension.

The exact inertia formula [R2118, (1) and its finite-flat proof](R2118-full-depth-inertia-and-principal-ideals.md) applies to the actual representation of $E[r^a]$. It also applies to $E'[r^a]$: the comparison in its proof only requires the genuine coefficient-ring action and good supersingular reduction after a tame extension, both of which hold for the CM curve. With matched embeddings, both inertia characters are

$$
 \psi_{\rm LT}\bmod r^a\cdot
        [(\omega_2^{B_\delta}/\bar\psi_{\rm LT})],
 \qquad B_\delta=1-\delta(r^2-1)/12.                         \tag{15}

$$
The residual exponent and its sign are those of R294. Thus there is an isomorphism of the two **full $I_r$-modules**

$$
                              E[r^a]\simeq E'[r^a].        \tag{16}

$$
This uses the actual finite layer; no action on the complete Tate module of $E$ is inferred.

Because the isomorphism belongs to a finite set of torsion homomorphisms and is fixed by inertia, it is defined over a finite unramified extension $K_0/\mathbf Q_r$. Enlarge $K_0$ unramifiedly to include $\mathbf Q_{r^2}$ and the $e_0$-th roots of unity. Set

$$
 L_0=K_0(u),\qquad R_0=\mathcal O_{L_0},\qquad
                     v(\pi_0)=1/e_0.

$$
The ramification index of $L_0/\mathbf Q_r$ is $e_0\le6<r-1$. Raynaud's full faithfulness extends (16), after the good-model scalings, uniquely to an isomorphism of finite flat group schemes

$$
             F:\mathcal E[r^a]_{R_0}\longrightarrow
                                      \mathcal E_0[r^a]_{R_0}.    \tag{17}

$$
Apply the same theorem to the generic inverse to see that (17) is an isomorphism, not just a map.

The generic isomorphism (16) commutes with the whole inertia group. For $\sigma\in\operatorname{Gal}(L_0/K_0)$ with $\sigma(u)=\xi u$, both good models have the same descent map on their common special fibre,

$$
                       (X,Y)\longmapsto(\xi^2X,\xi^3Y).    \tag{18}

$$
Uniqueness in full faithfulness preserves the semilinear descent diagram for $F$. Inertia acts trivially on the residue field, so the special-fibre group-scheme automorphism $\bar F$ commutes with (18). As $e_0=3$ or $6$, it commutes with the genuine geometric order-three automorphism
$\alpha:(X,Y)\mapsto(\zeta_3X,Y)$.

We spell out why this makes $\bar F$ an actual CM endomorphism modulo $r^a$. Work over an algebraic closure $k$ of the residue field and use the contravariant Dieudonné module of the supersingular special curve. Its full module $D$ is free of rank two over $W(k)$; the module of its $r^a$-torsion is $D/r^aD$. The two distinct Teichmüller eigenvalues of $\alpha$ split $D$ into two rank-one summands. Frobenius, which is $\sigma_W$-semilinear, interchanges them. Its determinant has valuation one (the height is two and the dimension is one), so one leg is a unit and the opposite leg is $r$ times a unit. After labeling bases $e_1,e_2$,

$$
 F_D(e_1)=u_1e_2,\qquad F_D(e_2)=r u_2e_1,\qquad
                         u_1,u_2\in W(k)^\times .

$$
The relation $F_DV_D=V_DF_D=r$ then gives a unit leg
$V_D(e_1)=\sigma_W^{-1}(u_2^{-1})e_2$ in the same direction.

An endomorphism commuting with $\alpha$ on $D/r^aD$ is diagonal, say $\operatorname{diag}(x,y)$. Commutation with the two displayed unit legs of $F_D$ and $V_D$ gives the two exact equations

$$
             y=\sigma_W(x),\qquad y=\sigma_W^{-1}(x).

$$
Hence $\sigma_W^2(x)=x$, so

$$
 \operatorname{Cent}_{\operatorname{End}(\bar{\mathcal E}_0[r^a])}
                         (\alpha)
          =W_a(\mathbf F_{r^2})=\mathcal O_M/r^a,
                \qquad M=\mathbf Q(\sqrt{-3}).              \tag{19}

$$
Conversely these diagonal matrices commute with both operators and arise from the CM action. The finite group-scheme anti-equivalence ensures that (19) is an equality of endomorphisms of the **whole finite group scheme**, not an assertion only about its Lie algebra. In particular the unit $F_D$ and $V_D$ conditions eliminate possible extra endomorphisms in the last truncated layer.

Choose $\beta\in\mathcal O_M$ whose action modulo $r^a$ is $\bar F^{-1}$ in (19); this is possible since $r$ is inert in $M$. Its norm is prime to $r$. Thus $\beta$ acts as a finite-flat automorphism of $\mathcal E_0[r^a]$. Replacing $F$ by $\beta F$ makes

$$
                               \bar F=\operatorname{id}. \tag{20}

$$
We have only normalized the finite group map. There is no claim that $F$ is induced by an isomorphism between the elliptic curves or between their complete formal groups.

Finally (20) gives the coordinate precision that will be used. The coordinate algebra of $\mathcal E[r^a]$ on its formal neighborhood is

$$
 R_0[[T]]/([r^a]_{\mathcal E}(T))
            =R_0[T]/(P_a(T)),

$$
where $P_a$ is the distinguished monic polynomial of degree $r^{2a}$, $P_a(0)=0$, and $P_a(T)\bmod\pi_0=T^{r^{2a}}$. Write the pullback of the target parameter under $F$ as its unique polynomial remainder $g(T)$ of degree $<r^{2a}$. Equation (20) says $g(T)-T\in\pi_0R_0[T]$. Preservation of the identity says $g(0)=0$. Therefore

$$
                              g(T)-T\in\pi_0T R_0[T].     \tag{21}

$$
The inverse map has the same property. This accounts for all higher terms of a finite-flat automorphism; no lifting to an isomorphism of the whole models is needed.

The published input for (17) is [Raynaud, Théorème 3.3.3 and Corollaire 3.3.6(1)](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=28). The classification used in (19) is Demazure, *Lectures on $p$-Divisible Groups*, Lecture Notes in Mathematics 302 (1972), III §6; see also [Milne, *Algebraic Groups* (2017), Theorem 11.46, p. 229](https://www.jmilne.org/math/Books/iAG2017.pdf#page=240). The latter includes finite group-scheme morphisms and perfect-field base change. All the centralizer equations needed here were displayed above.

## 4. The necessary actual-depth bound

Take a primitive $r^a$-torsion point $Q$ on $\mathcal E_0$, and $P=F^{-1}Q$ using the normalized finite-flat isomorphism in §3. Let $q=T(Q)$, $z=T(P)$. These have valuation $\tau_a$ by (8). From (21),

$$
                        v(q-z)\ge1/e_0+\tau_a>\tau_1.      \tag{22}

$$
Every other $\mathcal E[r^a]$-root $z'$ satisfies
$v(z-z')\le\tau_1$ by (9), hence $v(q-z')=v(z-z')$.
Factoring the distinguished polynomial at $q$, and using (10) at $z$, gives

$$
 v([r^a]_{\mathcal E}(q))
      =v(q-z)+\sum_{z'\ne z}v(z-z')
      \ge a+1/e_0+\tau_a.                                  \tag{23}

$$
Equation (14) supplies the left side exactly. Since
$r\tau_1=r/(r^2-1)<1/6\le1/e_0$, (23) implies $m>a$.
By the nonintegral congruence class in (5), this is precisely
$a\le\lfloor m\rfloor$, proving (2).

The order-three descent in (18) is essential. At defect $e_0=1$ or $2$ there is no such centralizer restriction, and this argument makes no bound on the attainable local levels. It must not be applied to the integral-$m$ good or quadratic-good branches. This also explains why a Lie-algebra comparison without the complete finite-flat group map would not have proved (2).

## 5. The exact closest-root matching at the attained power

Keep the notation of §§1–4. We construct the actual group identification with the precision required for the graph, rather than relying on the initially chosen finite-flat isomorphism.

If $q$ is the parameter of a CM point of exact order $r^b$, $1\le b\le a$, (14) at level $b$ and the linear dominance of $f$ at parameters of valuation $>1$ give

$$
             v([r^a]_{\mathcal E}(q))
                         =m+(a-b)+r\tau_1.                \tag{24}

$$
Indeed after the first $b$ iterations the value has valuation $m+r\tau_1>1$, and each remaining multiplication by $r$ raises it by exactly one.

Among the finitely many roots of $[r^a]_{\mathcal E}$, choose $z$ for which $c=v(q-z)$ is largest. Let $c_i=v(z-z_i)$ for its other roots. If $c\le\tau_1$, then

$$
                 v(q-z_i)=\min(c,c_i).

$$
For unequal valuations this is the ultrametric equality. If $c=c_i$, the valuation is at least $c$, and maximality of the chosen root prevents it from being larger. Equations (9)–(10) therefore show

$$
 v([r^a]_{\mathcal E}(q))
       =c+\sum_i\min(c,c_i)\le\tau_1+\sum_i c_i
                                      =a+\tau_1.           \tag{25}

$$
On the other hand (2), (5) and (24) make its valuation strictly greater than $a+\tau_1$. Thus $c>\tau_1$. This root is unique by (9). All the other root distances from $q$ now equal the corresponding distances from $z$, whose sum is $a$. Equation (24) gives the exact distance

$$
                         v(q-z)=m-b+r\tau_1.               \tag{26}

$$
Match $q$ to this unique $z$, and match the zero point to zero. Distinct CM torsion points cannot have the same matching: their mutual distance is at most $\tau_1$, whereas both matching distances are larger. As both groups have $r^{2a}$ geometric points, this is a bijection. Its least matching precision is

$$
                  \varepsilon=m-a+r\tau_1>\tau_1,         \tag{27}

$$
attained at primitive $r^a$-points.

This bijection is a group isomorphism. The two formal group laws differ by terms in $A\,T_1T_2R[[T_1,T_2]]$, since the laws coincide on either axis and their coefficient differences are divisible by $A$. On torsion parameters their evaluations differ to valuation at least $m+2\tau_a$. Integral formal laws are Lipschitz on the maximal ideal; replacing each input by its matched input changes the output to valuation at least $\varepsilon$. Since $m+2\tau_a>\varepsilon>\tau_1$, the sum of two matched points is within precision $>\tau_1$ of the CM sum. Uniqueness of the closest root proves compatibility with addition. The same argument includes zero sums. Denote the resulting group isomorphism by

$$
                 F_a:\mathcal E[r^a]\longrightarrow
                                             \mathcal E_0[r^a].   \tag{28}

$$
It is equivariant for every Galois automorphism that fixes the coefficients of the two good models, because the matching is defined by a unique valuation condition.

Let $\alpha:(X,Y)\mapsto(\zeta_3X,Y)$ on $\mathcal E_0$, and set
$\gamma_r=F_a^{-1}\alpha F_a$. This is an element of the **actual** Cartan $C_{r^{a_r}}$. To verify that assertion, take a tame inertia element $i$ with $\omega_2(i)$ generating $\mathbf F_{r^2}^{\times}$. Its twelfth power fixes $u$ and $\zeta_3$. Both (28) and $\alpha$ commute with $i^{12}$; hence so does $\gamma_r$. The residual matrix of $i^{12}$ is nonscalar: the quotient of its two residual characters has order at least
$(r+1)/\gcd(r+1,12)>1$, by R294 or the orientation check in R2118. It belongs to the actual Cartan at level $r^a$, since the normalizer quotient is unchanged by reduction.

The centralizer of such a matrix over $\mathbf Z/r^a$ is precisely the unramified quadratic algebra defining that Cartan. For clarity, choose a vector $v$ for which $v,i^{12}v$ are a basis modulo $r$; they remain a basis modulo $r^a$. A commuting matrix is determined by its value at $v$ and is therefore a unique polynomial of degree at most one in $i^{12}$. This rank-two algebra is the given Cartan algebra, since it already contains $i^{12}$. Consequently

$$
                           \gamma_r\in C_{r^a}.            \tag{29}

$$
It has characteristic polynomial $x^2+x+1$, determinant one and nonscalar residual reduction. This argument uses the actual torsion matching and a faithful nonscalar inertia matrix at the stated layer. A common action on tangent spaces alone would not give (29).

## 6. All the other factors and the whole original graph

Still work at $r\in S$, and let $s\in T$, $s\ne r$. On the two good models, the $s^{a_s}$-torsion is finite étale. Over the common model modulo the ideal of thickness $m=m_r$, finite étale lifting gives a unique group identification

$$
 F_s:\mathcal E[s^{a_s}]\longrightarrow
                              \mathcal E_0[s^{a_s}]         \tag{30}

$$
whose sections agree to that thickness. It agrees with their canonical identification by the common geometric special fibre. This may be obtained over a strictly henselian good base and then over a finite extension, since only finitely many sections are involved. Put $\gamma_s=F_s^{-1}\alpha F_s$.

Here $\gamma_s$ is again in the actual original Cartan at $s^{a_s}$. The original $s^{a_s}$-torsion is unramified over the good extension at $r$. A tame generator of its descent has on the special fibre exactly (18); a generator of the order-three part is $\alpha$ or its inverse. The finite étale specialization is an isomorphism on this torsion, and $\mathcal E_0$ is defined over the unramified coefficient field. Thus one of these actual inertia elements is, through (30), exactly $\gamma_s$. It has order three and determinant one. In a nonsplit Cartan normalizer over $\mathbf Z/s^{a_s}$, an element outside the Cartan has form $z\sigma$, with square $\operatorname N(z)$ and determinant $-\operatorname N(z)$. Determinant one would make its square $-1$, which is incompatible with order three. This proves

$$
                            \gamma_s\in C_{s^{a_s}}.       \tag{31}

$$
The reduction of $\alpha-1$ on this torsion is invertible since its degree is three and $s>37$; thus $\gamma_s$ is nonscalar modulo $s$. An element of order three and determinant one in a nonsplit Cartan can then exist only for $s\equiv2\bmod3$. Together with (5), this proves the asserted congruence for every $s\in T$. No equality of the global quadratic quotient fields has been used.

Combine (28) and all the maps (30) using the primary decomposition of $E[N]$. Since the two good group laws agree modulo thickness $m$, their sums define a group isomorphism

$$
                  F_N:\mathcal E[N]\longrightarrow
                                         \mathcal E_0[N]

$$
matching every section to thickness $\varepsilon_r$. Indeed the own-$r$ part has precision $\varepsilon_r$, every other part has precision $m_r$, and
$0<\varepsilon_r<m_r$. On the model truncated to thickness $\varepsilon_r$, the formula for $\alpha$ is a genuine automorphism: its only obstruction is the coefficient $A$, whose valuation is $m_r$.

Thus the complete graph of

$$
            \gamma^{(r)}=F_N^{-1}\alpha F_N
                      =(\gamma_s^{(r)})_{s\in T}            \tag{32}

$$
lies on this truncated automorphism graph to thickness $\varepsilon_r$. Every component is the actual Cartan element established in (29) or (31), with the same characteristic polynomial $x^2+x+1$. The inverse tuple has the identical assertion with $\alpha^{-1}$. There are $N^2$ characteristic-zero marked graph sections, including all original prime-power factors. Their possible collisions in characteristic $r$ do not change the assertion.

## 7. One finite list of fixed determinants and all local weights

For each $s\in T$, the actual unramified quadratic Cartan modulo $s^{a_s}$ has precisely two roots of $x^2+x+1$, both determinant one. This follows either from its two primitive cube roots of unity or from simple-root lifting. Their CRT tuples form $2^t$ possibilities, partitioned into $2^{t-1}$ pairs by simultaneous inversion. Fix one representative from each pair in characteristic zero.

Each tuple is nonscalar at every prime factor and has the same trace $-1$ and determinant one. The full composite positive-contact proof, §1, therefore proves injectivity of evaluation of the $d^2$-dimensional space

$$
 H^0\!\left(E^2,\,
 \mathcal O\bigl(d(\{0\}\times E+E\times\{0\})\bigr)
       \otimes(\text{origin fibre})^{-1}\right)

$$
on its complete $N$-torsion graph. For each tuple select a nonzero maximal minor once. There are precisely $2^{t-1}$ fixed characteristic-zero determinants; none will be selected again at a local place.

We recall the two estimates, with their hypotheses, from §§2–3 of that proof. A finite Galois field containing the torsion and all the finitely many needed models may be enlarged for semistable reduction. The Moret–Bailly model and its section lattice agree with the rigidified bundle on the smooth good product model at every place used for a contact. The normalized finite sum of the full evaluation's Smith exponents, divided by $d^2$, is at most $C(H,d)$ for each fixed graph. Every nonzero fixed maximal minor dominates these Smith exponents at every finite place, because their sum is the valuation of the ideal of maximal minors.

The local estimate is as follows. If every marked graph section lies on an automorphism graph on the truncated good model of integral thickness $k$, then

$$
                    s_v\ge k\,d^2G,                       \tag{33}

$$
where $s_v$ is the full-matrix Smith sum. The graph ideal on the smooth product is $(\pi^k,g)$, with $\bar g$ a nonzerodivisor. The colon-ideal filtration and the vanishing of the first cohomology of the successively restricted bundles give (33), by the same sum of $d^2-2bd$ for $1\le b<d/2$ used in the cited proof. This estimate needs neither an invertible $N$ in the local ring nor distinct reductions of the marked points. Only containment of every section in that ideal is used. Hence it applies to (32) at the coefficient primes themselves.

For a place $v\mid r$, $r\in S$, one of the fixed inverse pairs matches (32); if the selected representative is its inverse, use the graph of $\alpha^{-1}$. Its local thickness is $k=e_v\varepsilon_r$, where $e_v=v_\pi(r)$. After containing the torsion and the matching in the field, this is an integer; alternatively one may enlarge it without changing normalized contributions. Equation (33) contributes at least

$$
              \varepsilon_r G
                    \frac{[F_v:\mathbf Q_r]}{[F:\mathbf Q]}
                              \log r

$$
to that fixed determinant. The chosen pair can depend on the place; the sum of all the fixed determinant inequalities includes it in every case. Since

$$
                   \sum_{v\mid r}
                     \frac{[F_v:\mathbf Q_r]}{[F:\mathbf Q]}=1,

$$
the total contribution at this rational prime is at least
$G\varepsilon_r\log r$.

For each $q$ counted in $X_N$, the old finite étale comparison at full $N$ supplies thickness $v_qJ/3$ on one of the same order-three inverse pairs. All-place summation adds $Gv_qJ\log q/3$. These contacts and the coefficient-prime contacts are disjoint, and all other finite contributions are nonnegative. Summing the $2^{t-1}$ fixed determinant upper bounds therefore proves (3).

The bound is on the same original graph representations at all factors. No tensor independence of different Galois representations, disjointness of their fields, or common choice of an orientation at different rational primes is required.

## 8. Height consequence, mixed-plane specialization and limits

From (2), (5), and (27), each $r\in S$ has
$\varepsilon_r\ge1/3+r/(r^2-1)$. Dropping $X_N$ and the last positive fractions in (3) gives

$$
 H\ge\frac{4G}{2^{t-1}}\log\prod_{r\in S}r
                   -12C_0-12\log(d+H+20).                  \tag{34}

$$
Now $4G=N/\sqrt2+O(1)$. Since every selected prime exceeds 37,

$$
            2^t\le N^{\log2/\log41}.

$$
Also $S\ne\varnothing$ gives $\log\prod_{r\in S}r\ge\log41$. If $H\ge N^2$, (4) is immediate for large $N$. Otherwise the last error in (34) is $O(\log N)$, which is uniformly negligible compared with
$(N/2^{t-1})\log\prod_{r\in S}r$. This proves (4) with an effective absolute threshold depending only on $\eta$.

For the remaining actual mixed auxiliary cubic plane, [its own-prime theorem](R2119-exact-own-prime-conditions-on-the-remaining-mixed-auxiliary-cubic-plane.md) places both original primes $p,\ell$ in $S$. Taking **any attained powers**
$N=p^a\ell^b$ in (3) gives

$$
 G\left[
 \left(\frac{v_pJ}{3}-a+\frac p{p^2-1}\right)\log p+
 \left(\frac{v_\ell J}{3}-b+\frac\ell{\ell^2-1}\right)\log\ell+
                  \frac{X_N}{3}\right]\le2C(H,d),           \tag{35}

$$
and, for every fixed $\eta>0$ and sufficiently large $N$,

$$
        H\ge\left(\frac1{2\sqrt2}-\eta\right)
                                      N\log(p\ell).        \tag{36}

$$
No restriction to the first level or to the double-nine congruence branch occurs. For $a=b=1$, this strengthens the previously recorded coefficient-prime contact depths while retaining its leading $N\log N$ height consequence. For arbitrary $a,b$, the logarithmic factor in (36) is $\log(p\ell)$; it must not be silently replaced by $\log N$.

The additive budget (3) retains the full excess $v_rJ/3-a_r$ at every original coefficient prime. It also applies when the numerator is integral and there are no pole primes available. There is still no upper bound on $H$, and primes with $3\mid v_rJ$ have deliberately not been added by this argument. Thus (3)–(36) are necessary simultaneous height conditions and do not complete absolute Serre uniformity.

## References and scope of the proof

* [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), especially (294.25), (294.34)–(294.37), supplies the good-model coefficients, the Hasse polynomial with its unit linear term, and the exact original first-layer inertia. Its proof identifies the Hasse scalar with the differential of Verschiebung over the actual nonreduced base.
* [R2118](R2118-full-depth-inertia-and-principal-ideals.md), equation (1) and the section proving finite-flat comparison at the stated level, supplies the full inertia isomorphism (16). That section reconstructs the comparison from the published finite-flat classification and unit equations; it does not assume an integral action on the entire Tate module.
* Raynaud, *Schémas en groupes de type $(p,\ldots,p)$*, Bull. Soc. Math. France **102** (1974), Théorème 3.3.3 and Corollaire 3.3.6(1), gives the small-ramification extension of (16). Demazure, *Lectures on $p$-Divisible Groups*, LNM **302** (1972), III §6, gives the special-fibre finite group-scheme classification used in (19). The actual centralizer, its CM normalization and the polynomial remainder precision are proved in §3.
* [The full composite positive-contact proof](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md), immutable proof blob aab82b1b1b0bcba5b4f43ce71b87ee7341852e90, supplies the characteristic-zero zero estimate, one fixed minor per graph, the Moret–Bailly slope bound and the local Smith filtration. Its scalar-extension and good-model lattice compatibility allow their use also at $r\mid N$; the former exclusion of such primes concerned torsion matching.
* [The older single-prime coefficient-prime comparison](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md), §4, assumed $u>2a$ for its matching. Equations (14), (22)–(26) above prove the present exact-error and closest-root statements instead.
* Studnia, [arXiv:2611.37466v1](https://arxiv.org/abs/2611.37466), posted 27 November 2026, gives prior local depth statements at the elliptic points. The primary title and version were checked against its PDF. Its unproved-as-input status is respected here: the local necessary implication (2) is established by §§1–4, and none of its deformation-space conclusions are used.

The local centralizer step concerns finite group schemes, the matching step concerns actual geometric torsion at every selected power, and the determinant step sums all normalized local places of a fixed finite list. None can be replaced by a count of residual directions, a single tangent eigenvalue, or a graph chosen anew at each place.

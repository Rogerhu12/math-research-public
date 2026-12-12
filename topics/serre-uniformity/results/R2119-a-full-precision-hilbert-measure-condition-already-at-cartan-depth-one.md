# A full-precision Hilbert measure condition already at Cartan depth one

Let $E/\mathbf Q$ be non-CM and $p>37$ an actual nonsplit-normalizer prime. Assume that the residual image is the full nonsplit normalizer and that over $\mathbf Q_p$ a quadratic twist has good supersingular reduction. Write $K$ for the imaginary Cartan field, $K_0=K_p=\mathbf Q_{p^2}$, $\mathcal O=W(\mathbf F_{p^2})$ and $z\mapsto\bar z$ for the nonidentity automorphism of $K_0$. Let $h\ge1$ be the exact Cartan depth over $K$. We use the group and local consequences of [R1737](R1737-original-full-Cartan-depth-Miller-units-and-maximal-projective-split-quotient.md) as in [the single-place theorem for the point tower](R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md). In the main vanishing assertion assume $j(E)\in\mathbf Z$. We give the exact modification at poles in §6.

Take a compatible primitive tower $pP_{d+1}=P_d$. Use the integral local Cartan structure to label the local $p^d$-torsion by $\beta P_d$, $\beta\in\mathcal O/p^d$, as specified below. For $m\in\mathbf Z_p$ with $m(m^2-1)\in\mathbf Z_p^\times$ put
$$
              f_m(X)=\frac{\Delta_E}{(x(X)-x([m]X))^6}.
$$
Here and below an integer representative at the indicated torsion level is sufficient. In particular $f_2$ is the function of order twelve of [the universal norm theorem](R2119-exact-universal-norms-on-the-point-and-cyclic-subgroup-towers.md).

**Theorem (proved).** Fix two such $m,n$. Write $L_d=K_0(E[p^d])$ and fix compatible primitive roots $\zeta_{p^d}\in L_d$. There is a unique bounded $\mathbf Z_p$-valued measure $\mu_{m,n}$ on $\mathcal O^\times$ with
$$
   \mu_{m,n}(\beta+p^d\mathcal O)
     \equiv H_d(\beta)\pmod {p^d},\qquad
   \zeta_{p^d}^{H_d(\beta)}
           =(f_m(P_d),f_n(\beta P_d))_{L_d,p^d}.                    \tag{1}
$$
For every $\alpha\in\mathcal O$ of residue outside $\mathbf F_p$ one has
$$
            \boxed{\displaystyle
       \int_{\alpha+p^h\mathcal O}
           \frac{\alpha-\bar\alpha}{\beta-\bar\beta}
                                      \,d\mu_{m,n}(\beta)=0.}       \tag{2}
$$
In particular, for **every** $d\ge h$, including all $d>h$, the following is a congruence modulo $p^d$:
$$
          \sum_{\substack{\beta\bmod p^d\\\beta\equiv\alpha\bmod p^h}}
                      \frac{\alpha-\bar\alpha}{\beta-\bar\beta}
                             H_d(\beta)=0\quad\text{in }\mathbf Z/p^d.
                                                                    \tag{3}
$$
There is also a formula on one cyclic isogeny quotient of degree $p^{d-h}$ for (3). The condition concerns two directions independent modulo $p$. Even when $h=1$, the values at depth $d$ use the $p^d$-Hilbert symbol. This does not assert that (2) fails on any given local lift.

## 1. Local orientation and the point stabilizer

Fix one embedding of $\overline{\mathbf Q}$ into $\overline{\mathbf Q}_p$ and use it throughout. We use the covariant Tate module. On the good short equation the formal group over $\mathcal O$ is Lubin–Tate for $-p$ since $[-p](t)\equiv t^{p^2}\bmod p$. This gives a rank-one $\mathcal O$-module structure on the Tate module for which the local image over $K_0$ is all of $\mathcal O^\times$. Equivalently use the full integral local Cartan in the single-place theorem. A quadratic twist changes the action by a scalar sign. Indeed over $K_0$ a quadratic character coming from $\mathbf Q_p$ is trivial or cuts out $K_0(\sqrt p)$, contained in the first torsion field. It factors through the residue units and kills $-1$, so multiplying by this sign is an automorphism of the unit group. The full Cartan and fields are unchanged under the local twist identification. The normalized functions are unchanged as well. These facts give
$$
      D_d=\operatorname{Gal}(L_d/K_0)=(\mathcal O/p^d)^\times.
$$
Choosing $P_d$ as generator identifies $\beta\mapsto\beta P_d$ compatibly at all levels. This uses the module action on points, with local Galois acting by multiplication. It does not use a choice between local arithmetic and geometric reciprocity. The determinant of multiplication by $u$ is $u\bar u$, which is its action on $\mu_{p^d}$ by the Weil pairing.

Let $H_d^{\rm glob}=K(E[p^d])$, $B_d=K(P_d)$, $G_d=\operatorname{Gal}(H_d^{\rm glob}/K)$, and regard $D_d$ as the decomposition subgroup at the chosen embedding. For $\alpha$ as in the theorem put $Q_d=\alpha P_d$. This is an actual global torsion point via the fixed embedding. No global endomorphism by $\alpha$ is assumed. The pair $(P_d,Q_d)$ is a basis. For example we may choose all the primitive roots globally by $e_{p^d}(P_d,\tau P_d)$ for one fixed $\tau\in\mathcal O$ of nonrational residue. The Weil pairing gives the indicated compatibility of the roots, and a change to any other compatible choice rescales all exponents by one common $p$-adic unit.

By the single-place theorem, for $d\ge h$ the stabilizer $J_d=\operatorname{Gal}(H_d^{\rm glob}/B_d)$ consists in this basis of exactly the matrices
$$
               \begin{pmatrix}1&a\\0&b\end{pmatrix},\qquad
        a\in p^h\mathbf Z/p^d,\qquad b\in1+p^h\mathbf Z/p^d.        \tag{4}
$$
In fact the residual Cartan through level $h$ acts freely on the primitive $P_h$, and the full congruence kernel occurs beyond it. The local units act simply transitively on primitive points. Consequently $G_d=D_dJ_d$ with unique factorization, so $J_d$ is a set of representatives for $D_d\backslash G_d$. This is also the fact that $B_d$ has one place over $p$ and every place over it in $H_d^{\rm glob}$ is split.

## 2. The exact distribution, including the cyclic quotient

On any elliptic curve in characteristic zero put $r_E(X,Y)=\Delta_E/(x(X)-x(Y))^6$. If $\psi:E\to E'$ has kernel $C$ of odd order $a$ and $j\ge2$ is an integer with $j(j^2-1)$ prime to $a$, then
$$
     \boxed{\displaystyle
      \prod_{T\in C}r_E(X+T,Y+[j]T)=r_{E'}(\psi X,\psi Y).}          \tag{5}
$$
This is a rational identity. At actual torsion points we use it only where the inputs are admissible. In particular for $Y=[j]X$ it gives the distribution of $f_j$. It applies both to $C=E[p]$ with $\psi=[p]$ and to any cyclic group of $p$-power order.

Here are details of the constant. Choose short equations, write $\psi^*\omega'=u\omega$ and take $g$ of divisor $[C]-a[O]$ with leading term $u t^{1-a}$ at $O$, $t=-x/y$. For $r\ge1$ prime to $a$ put
$$
        c_r=\frac{[r]_*g}{g}
                     =r^{a-1}\prod_{S\in E[r]\setminus\{O\}}g(S).
$$
This is constant by the divisor and computed by the leading term at $O$. We use
$$
        c_2^4=\Delta_E^a/\Delta_{E'},\qquad c_r^3=c_2^{r^2-1}.       \tag{6}
$$
The first is the two-torsion calculation of [the transverse vanishing theorem](R2119-automatic-isotropy-of-all-transverse-normalized-coordinate-differences.md). Explicitly the identity
$$
 \frac{g(X+Y)g(X-Y)}{g(X)^2g(Y)^2}
            =\frac{x'(\psi X)-x'(\psi Y)}{(x(X)-x(Y))^a}
$$
follows by divisors and $Y\to O$. Multiply its squares at the three pairs of distinct nonzero two-torsion points, using $\Delta=16\prod_{i<j}(x_i-x_j)^2$ at the three roots. The second formula in (6) follows by commuting the pushforwards $[2]_*$ and $[r]_*$, which act by fourth and $r^2$th powers on constants.

Write $g_r$ for the division function with divisor $[E[r]]-r^2[O]$ and first term $r t^{1-r^2}$. Weil reciprocity on $g,g_r$ gives
$$
                \prod_{T\in C\setminus\{O\}}g_r(T)
                                    =u^{1-r^2}c_r .
$$
Indeed the only common support is $O$ and the local tame factor there is $u^{1-r^2}r^{a-1}$ with positive sign since $a$ is odd. We have $x(X)-x([j]X)=g_{j-1}(X)g_{j+1}(X)/g_j(X)^2$ by the division formula, with constant one by the first terms. Thus
$$
       D_j=\prod_{T\in C\setminus\{O\}}(x(T)-x([j]T))
                     =u^{-2}c_{j-1}c_{j+1}/c_j^2,\qquad
                  D_j^6=u^{-12}c_2^4 .
$$
Finally the product over $C$ of $x(X+T)-x(Y+[j]T)$ has the same divisor as $x'(\psi X)-x'(\psi Y)$ since $j,j-1,j+1$ permute $C$. Its ratio to the latter is $u^2D_j$ by taking both variables to $O$ on a generic tangent. Raising to the sixth power and applying (6) proves (5).

## 3. Compatibility and the measure

This step is local. Regard $H_d$ in (1) as a function on $(\mathcal O/p^d)^\times$. For each unit $\beta$,
$$
      \sum_{\substack{\gamma\bmod p^{d+1}\\
                         \gamma\equiv\beta\bmod p^d}}
                      H_{d+1}(\gamma)\equiv H_d(\beta)\pmod{p^d}.   \tag{7}
$$
To see this, at level $d+1$ the second inputs multiply to $f_n(\beta P_d)$ by (5) for $[p]$, as the points range over all lifts under $[p]$. For $p$-adic $n$ choose an integer $j\ge2$ in its class modulo $p^{d+1}$. Reducing the Hilbert exponent modulo $p^d$ is the $p^d$-symbol in $L_{d+1}$ because the chosen roots are compatible. Since the second input is now in $L_d$, the projection formula for the Hilbert pairing takes the norm of $f_m(P_{d+1})$ to $L_d$. That norm is $f_m(P_d)$ by (5) and the simple transitivity on all lifts. The local invariant of a corestriction is the upstairs invariant, with no degree multiplier. This proves (7).

For a residue class $U=\beta+p^d\mathcal O$ define
$$
        \mu_{m,n}(U)=\lim_{r\to\infty}
                  \sum_{\gamma\bmod p^r,\ \gamma\in U} H_r(\gamma)
                           \quad\text{in }\mathbf Z_p ,
$$
using arbitrary integral lifts of the summands. The consecutive sums agree modulo $p^r$ by (7). These limits are integral and additive under subdivision, so define a bounded measure on the clopen sets and hence on continuous functions. Conversely any measure satisfying (1) has these same values by subdivision, proving uniqueness. Notice that (1) alone does not identify a full $p$-adic value with a single finite-level exponent.

## 4. Global reciprocity and the orientation of the weight

At a finite place away from $p$, if $j(E)$ is locally integral pass to a finite extension giving good reduction. On a good equation the discriminant is a unit. The torsion labels $X,[m]X$ are nonzero and distinct up to sign on reduction by étaleness and the assumption on $m$. Their $x$-coordinates are integral with distinct reductions, since $x$ is the degree-two quotient by inversion also in residue characteristics two and three. Thus $f_m(X)$ is a unit. A change of Weierstrass equation cancels in the normalized expression, and the valuation zero descends from the extension. This works for every nonzero $p$-power label. At $p$ there is no such unit assertion. For example the primitive value of $f_2$ has positive valuation as in the universal norm theorem. The local Hilbert symbol of two units away from $p$ is trivial by the tame formula. Hence under global integrality the only terms in the product formula are above $p$, since the field also has no real places.

Apply reciprocity over $H_d^{\rm glob}$ to the two global inputs $f_m(P_d),f_n(Q_d)$, measuring all exponents with respect to the same global $\zeta_{p^d}$. The places above $p$ correspond to embeddings $\iota\circ g$ for the fixed embedding $\iota$ and representatives $g\in J_d$ of $D_d\backslash G_d$. For (4) we have
$$
       gP_d=P_d,\qquad gQ_d=aP_d+bQ_d=\beta P_d,\qquad
                \beta=a+b\alpha,\qquad
                  b=\frac{\beta-\bar\beta}{\alpha-\bar\alpha}.
$$
The equality with $\beta P_d$ is made in the chosen local identification. The elements $\beta$ run once over the residue classes modulo $p^d$ congruent to $\alpha$ modulo $p^h$, since $1,\alpha$ are a $\mathbf Z_p$-basis. Now $g\zeta_{p^d}=\zeta_{p^d}^{\det g}=\zeta_{p^d}^{b}$. The local value at this embedding, measured in the fixed local root, is $H_d(\beta)$. Thus the exponent in the transported global root is **$b^{-1}H_d(\beta)$**. Left multiplication by a local decomposition element changes numerator and transported root by the same determinant, as it must. Summing proves (3).

The weight in (2) is integral and continuous on the disk, constant modulo $p^d$ on each residue class modulo $p^d$. By (1), the integral reduces modulo $p^d$ to exactly (3). This proves (2), and conversely gives (3) at every depth.

## 5. A single isogeny and the first precision beyond the attained depth

For $d\ge h$ put $C=\langle [p^h]P_d\rangle$, let $\pi:E\to E'=E/C$ be the quotient over $B_d$, and take $L=B_d(\mu_{p^d})$ globally. By (4) the group of $H_d^{\rm glob}/L$ consists of the translations by $C$ on $Q_d$. Consequently
$$
              N_{H_d^{\rm glob}/L} f_n(Q_d)
                              = f_{n,E'}(\pi Q_d)                  \tag{8}
$$
by (5). The extension $L/B_d$ has group $1+p^h\mathbf Z/p^d$ and is split at the unique place of $B_d$ over $p$. Grouping by $b$ in (3) now gives, in the original local field $L_d$,
$$
  \left(f_m(P_d),\ \prod_{b\in1+p^h\mathbf Z/p^d}
           f_{n,E'}([b]\pi Q_d)^{\,b^{-1}}\right)_{L_d,p^d}=1.        \tag{9}
$$
Here $b^{-1}$ in an exponent means any integral representative modulo $p^d$. For each fixed $b$ the translations by $aP_d$ give the entire kernel $C$, so (8) applies directly to that block of the local sum. This also proves equivalence with (3) without a choice of generators for the translation group.

For example take $d=h+1$ and use $c\in k=\mathbf F_{p^2}$ for the shifts of $\alpha$ by $p^h$. Write $\lambda_\alpha(c)=(c-\bar c)/(\alpha-\bar\alpha)\bmod p$. With $[\ ,\ ]_{d}$ denoting the exponent of the $p^d$-symbol over $L_d$, (3) reads
$$
  [f_m(P_d),f_n(Q_{d-1})]_{d}
       =p^h\sum_{c\in k}\lambda_\alpha(c)
                          H_d(\alpha+p^hc)\pmod{p^{h+1}}.           \tag{10}
$$
Indeed $b^{-1}\equiv1-p^h\lambda_\alpha(c)\bmod p^{h+1}$, and the unweighted product is $f_n(Q_{d-1})$ by (5) for $[p]$. The left side reduces to $H_h(\alpha)=0$ modulo $p^h$ by (7) and (3) at level $h$. Thus after division by $p^h$ this tests a mixed-order exponent against a first moment of the mod-$p$ exponents of genuinely independent directions. In the minimal case $h=1$ the mixed exponent here is a $p^2$-symbol. Triviality of the $p$-symbol of its two inputs gives the divisibility alone.

## 6. The pole correction without integrality

For an arbitrary denominator keep the good-up-to-quadratic-twist branch at $p$ and the full residual nonsplit normalizer image. All the local and group arguments above still hold. For every pole $l$ of $j$ put $t_l=v_p(-v_l(j))$. Let $R_{d,w}$ be the exponent in the global root of the $p^d$-symbol of $f_m(P_d),f_n(Q_d)$ at $w\mid l$ in $H_d^{\rm glob}$. Then the left side of (3) equals
$$
                          -\sum_{l}\sum_{w\mid l} R_{d,w}
                                           \pmod {p^d}.             \tag{11}
$$
All those exponents are given by the tame symbol formula. In particular each lies in $p^{\min(d,(t_l-d)_+)}\mathbf Z/p^d$. To verify this, pass locally to a split Tate equation, at a cost of a ramification factor at most two. Normalize by $v(l)=1$ and write the Tate parameter as $Q$, $v(Q)=-v_l(j)$. Up to inversion, a torsion label has representative $z=\zeta Q^{c/p^d}$ with $0\le c<p^d/2$. For $z,[m]z$ let the corresponding representatives use $c,c_m$. By the Tate expansion the valuation of the difference is $\min(c,c_m)v(Q)/p^d$. At positive equal exponents the leading roots of unity are distinct modulo the maximal ideal, and at zero exponent the leading function $z/(1-z)^2$ separates the nonidentity labels modulo inversion. This is the same computation as in the pole clause of the single-place theorem. Since $v(\Delta)=v(Q)$ in the Tate equation,
$$
                v(f_m(X))=\left(1-\frac{6\min(c,c_m)}{p^d}\right)v(Q).
$$
For $t_l\ge d$ every such valuation in the integral normalization of the original field is divisible by $p^{t_l-d}$, since the extra quadratic ramification is prime to $p$. The tame formula gives the claimed divisibility. Thus (3) holds modulo $p^e$ whenever $1\le e\le d$ and every pole has $t_l\ge d+e$. Integrality gives (2) at all depths without any pole terms. The proof uses only the indicated unit or valuation facts away from $p$, and does not infer nonvanishing of the pole product when that sufficient divisibility condition fails.

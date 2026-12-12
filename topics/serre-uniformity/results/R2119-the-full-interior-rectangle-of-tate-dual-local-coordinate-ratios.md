# Two local coordinates and simultaneous primitivity at Tate-dual weights

Let $p>37$. Use a good short equation $y^2=x^3+Ax+B$ over $\mathbf Z_p$ with supersingular special fibre, allowing a quadratic twist to achieve this. Write $z$ for the additive parameter of $dx/(2y)$ and $X(z)=\wp(z)=\sum X_m z^m$ as in [the odd angular test](R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md). Let $e=p^2-1$, $s=p(p+1)$, $\lambda^e=p$, $F=\mathbf Q_{p^2}(\lambda)$, and label the nonzero $p$-torsion by $v\in\mathbf F_{p^2}^\times$ via §1 there. Put $C=\mathbf F_{p^2}^\times/\{\pm1\}$. For an even exponent $k$ use the orbit idempotent $e_{[k]}\in\mathbf Z_p[C]$ of the distinct characters of exponents $k,pk$ modulo $e$. Its action on local ratios comes from inertia, taking the idempotent in the even part of the full group ring. Denote by $W^{\rm loc}$ the span in $F^\times/F^{\times p}$ of all ratios
$$
       R(v,w;r,t)=\frac{x(v)-x(w)}{x(r)-x(t)}
$$
on pairs of nonzero labels distinct up to sign. Only these ratios are used, so the twist has no effect.

**Theorem (proved).** For all
$$
     2\le a,b\le p-2,\qquad a+b\ \text{even},\qquad
     k=a+pb,\qquad k'=b+pa,\qquad l=s-k
$$
one has
$$
 \begin{aligned}
 e_{[k]}W^{\rm loc}\ne0
 &\quad\Longleftrightarrow\quad
           (X_{k-2},X_{k'-2})\not\equiv(0,0)\pmod p\\
 &\quad\Longleftrightarrow\quad e_{[l]} W^{\rm loc}\ne0 .             \tag{1}
 \end{aligned}
$$
The two orbits are Tate dual since the cyclotomic character has exponent $p+1$. On each nonzero orbit the image is a single simple $\mathbf F_p[C]$-module. In the global integral case of [the full coordinate unit theorem](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md), nonvanishing forces the full global unit lattice on **both** orbits to be generated over $\mathbf Z_p$ by the coordinate ratios. Their localizations modulo $p$ are then injective on both orbits. These are also tests for the local images of actual ratios when there are poles away from $p$.

The local Hilbert symbol between the two projected spaces is identically trivial for every such lift. In particular in the integral case the corresponding necessary global reciprocity tests on ordered pairs of ratios impose no further restriction on the lifting parameter. This extends the cancellation phenomenon of [R1267](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md) to this full range of two digits on arbitrary good supersingular equations, with the entire lattice of ratios. We leave the digit boundaries outside the stated range separate.

## 1. Local readings

Use the Artin–Hasse calculation in [R1267, §§2–3, (IH.4)](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md). Its local argument works with our $F$ verbatim. In particular each exponent $m=k,k'$ lies strictly between $p+1$ and $e$ and is prime to $p$. In the corresponding orbit the only possible depths up to $s$ are exactly these exponents, counted once each. The layers below $s+1$ suffice since the units of depth $s+1$ are $p$th powers by the logarithm. In depth $m$ the additive coordinate of a unit $f$ is
$$
                       \frac1m[T^m]T f'(T)/f(T)
$$
using the reduction modulo $p$ with $\lambda$ represented by $T$. Indeed the integral Artin–Hasse factor of argument $[u]\lambda^m$ has that coordinate $u$ and has no further logarithmic derivative terms below $e$ since $mp>e$. This detects the whole projection by the filtration proof there. No ordinary exponential in shallow depth is used.

Write $i(v,w)=[v+w]+[v-w]-2[v]-2[w]$ and $I=i(v,w)-i(r,t)$. Write $I_m$ for evaluation by $[v]\mapsto v^m$. The coordinate of $R$ in depth $m$ is
$$
                 u_m=-\frac{X_{m-2}}{m(m-1)} I_m .                     \tag{2}
$$
Indeed apply (4) and (5) of the odd angular test before taking norm-one products. The two denominators here are units, and $I_{k'}=I_k^p$. The $I_k$ span $\mathbf F_{p^2}$ for $a\ne b$ and $\mathbf F_p$ for $a=b$, by the augmentation quotient in §2 of the full coordinate unit theorem. Its only lost characters are $2,p+1,2p$, all excluded here. Equivalently, one nonzero value and its Cartan multiples suffice. Thus (2) gives the first equivalence and the simplicity statement. For a global source the local marking differs at most by multiplication and conjugation, and inertia has full image. The local extension from the coordinate field to $F$ has order two, so restriction on Kummer classes is injective. In the integral case global units modulo roots of unity have rank one on each nontrivial character over the unramified splitting ring by Dirichlet, and $p$-primary roots of unity occur only at exponent $p+1$. Simplicity and reduction modulo $p$ thus imply the asserted global consequences wherever the local image is nonzero.

## 2. The transpose identity including the last row

On the special fibre write $D=d/(dx/(2y))$, $U=D^{p-2}x$, $\delta=DU\in\mathbf F_p^\times$. We prove
$$
      (a-2)!\,\delta^{p-a} X_{a+pb-2}
         =(p-b-2)!\,\delta^b X_{p-b+p(p-a)-2}\pmod p .                 \tag{3}
$$
In the interior this is the symmetry underlying [R1763, (6)](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md). Its stated range of $q$ ends at $p-2$, whereas $a=2$ needs $q=p-1$. We give the argument through that boundary, using also the rational derivative construction of [R1813, §3](R1813-original-growing-complementary-Hilbert-angles-and-four-point-shallow-ratios.md).

Put $\Theta(w,t)=\sigma(w+t)/(\sigma(w)\sigma(t))$, with $\zeta=\sigma'/\sigma$, $\zeta'=-X$, using the normalized odd sigma function in characteristic zero. Write
$$
 h_q(V;P(w))=[t^q]\,t\Theta(w,t)\exp((V-\zeta(w))t).
$$
These polynomials through $q=p-1$ are integral rational functions on the good curve, regular off the origin, by taking coefficients of
$$
   \frac{t}{\sigma(t)}
       \exp\left(Vt-\sum_{j=2}^{p-1}\frac{D^{j-2}x(P)}{j!}t^j\right).
$$
Indeed through that degree the logarithm of $\sigma(t)/t$ requires only the integral $X_{j-2}$ divided by $j(j-1)$ for $j<p$. The polynomials satisfy $\partial_V h_q=h_{q-1}$.

Take the special-fibre formal parameter $Z$ of [R1763, (3)](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md), with $dZ=dx/(2y)$ and the same coefficients as the truncated logarithm modulo $p$ through degree $p^2-1$. Thus $x(Z)$ agrees with the reduced Laurent series through degrees $<p^2-3$. With $w=Z^p$ the relation there takes the form
$$
                U=\delta Z+\Xi(w),\qquad
                \Xi(w)=\zeta(w)+\theta w+O(w^p)
$$
where the second equality means coincidence of the coefficients through degree $p-1$ after reduction, for some $\theta\in\mathbf F_p$. Indeed $\delta$ is the negative of the $\beta$ there, and the formal coordinate at $P^{(p)}$ is $Z^p$ since the coefficients are rational over $\mathbf F_p$.

For $0\le j\le p-1$ the series $h_j(\Xi(w);P(w))$ has pole order at most one in $w$, with a pole only at $j=1$. Through degree $p-2$ it equals the reduction of
$$
               [t^{j-1}]\,\Theta(w,t)\exp(\widehat\theta wt),
$$
where $\widehat\theta$ is any integral lift. To see the precision, first compute over the fraction field, replacing $\zeta(w)+\widehat\theta w$ by an integral series with the same coefficients below degree $p$. The error starts at $w^p$ and its powers multiply lower coefficients of the same kernel. All have at most the one simple pole because $\Theta(w,t)=w^{-1}+\zeta(t)+O(w)$. The error thus starts at degree at least $p-1$. The polynomial formula with the integral replacement proves integrality of all retained terms, since evaluating the polynomials at $P(w)$ uses the expansions of $x$ and its derivatives in $w$. More explicitly each monomial of weight at most $j$ has total pole order at most $j$, assigning $V$ weight one and $D^i x$ weight $i+2$. Through degree $p-2$ it needs only input Laurent coefficients with relative degree at most $p-2+j<p^2-1$. Those of $x$ are integral and agree with the special-fibre parameter in this range. This gives the assertion even at $j=p-1$.

Now put $H_q=h_q(U;P^{(p)})$ on the special fibre. Expanding in $\delta Z$ gives
$$
                 H_q=\sum_{j=0}^q
            \frac{(\delta Z)^{q-j}}{(q-j)!}\,h_j(\Xi(w);P(w)).
$$
Hence for $1\le q\le p-1$ the pole order of $H_q$ is at most $p-q+1$ at the origin, and it is regular elsewhere. Also $H_1=U$ and $D H_q=\delta H_{q-1}$ by Frobenius. Put $J_q=\delta^{q-1}D^{p-1-q}x$. These have the same bounds and recurrence. The difference $H_2-J_2$ has zero derivative and pole order less than $p$, so is constant. Inductively a nonzero constant difference at any $2\le q\le p-2$ is impossible since the next difference would have nonzero constant derivative and pole order less than $p$. A pole of such order would survive differentiation and a regular function would be constant. Therefore $H_q=J_q$ through $p-2$ and $H_{p-1}-J_{p-1}$ is at worst constant.

Take the coefficient of $Z^{pb}$ for $q=p+1-a$. This positive degree ignores the last possible constant. Only $j=q$ contributes on the $H_q$ side. On the $J_q$ side the coefficient is $\delta^{p-a}(a-2)!X_{a+pb-2}$, and the source index is below $p^2-3$. Thus this number is
$$
              \overline{[t^{p-a}w^b]\Theta(w,t)\exp(\widehat\theta wt)} .
$$
Symmetry gives (3), also when either transposed row is the last one. Since all its prefactors are units, (3) and its swapped version prove the second equivalence in (1).

## 3. The Hilbert test

For $a\ne b$ put $l'=s-k'$. The two orbits are disjoint, since $a+b=p$ would have the wrong parity. In (2) put $L_m=-X_{m-2}/(m(m-1))$. For another projected ratio on the dual orbit write $J_l,J_{l'}$ for the two label values. By (IH.4) of R1267 only depths adding to $s$ contribute, so up to a common sign the exponent of the symbol is
$$
  \operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}
     \left((k L_k L_l I_k J_l+k'L_{k'}L_{l'}(I_k J_l)^p)/\Gamma^p\right),
    \qquad \Gamma=\overline{(\zeta_p-1)/\lambda^{p+1}} .
$$
Here $\Gamma^p=-\Gamma$. We have
$$
   k L_k L_l=k' L_{k'}L_{l'}
   \quad\Longleftrightarrow\quad
  \frac{X_{k-2}X_{l-2}}{a(a^2-1)}
        =\frac{X_{k'-2}X_{l'-2}}{b(b^2-1)}\quad\text{in }\mathbf F_p .
$$
The latter equality follows from (3) twice, since
$(a-2)!(p-a-2)!\,a(a^2-1)=(-1)^a$ by Wilson and $a,b$ have equal parity. Thus the trace vanishes. For $a=b$ each orbit has just one depth with coordinate in $\mathbf F_p$; the single trace term already vanishes. This proves the local isotropy. Globally, at integral invariants the ratios are units away from $p$, where their mutual symbols are trivial. There is just one place over $p$ by the good local model. Hence these are exactly the pairings at issue in the product formula, computed here without any global source assumption on the local lift.

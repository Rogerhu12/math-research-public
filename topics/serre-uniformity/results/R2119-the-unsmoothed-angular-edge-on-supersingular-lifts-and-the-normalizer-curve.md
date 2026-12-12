# Recovery of the independent angular edge from self-pairings

Let $p>37$, $k=\mathbf F_{p^2}$, $W=W(k)$, $R=W/p^2W$, and let $\tau\in W^\times$ satisfy $\tau^p=-\tau$ (Teichmüller). Use the alternating form
$$
         d(X,Y)=\frac{\bar X Y-X\bar Y}{2\tau}
$$
on $R$, with values in $\mathbf Z/p^2$. Its reduction on $k$ will have the same notation. It satisfies $d(cX,cY)=c\bar c\,d(X,Y)$.

**Theorem (proved).** The Frobenius sums of weighted angular self-pairings on supersingular lifts modulo $p^2$ recover a unique edge $F_E^\circ$ satisfying (1), by the finite linear system of §6. Its class in the minus parabolic cohomology of the nonsplit normalizer with $\mathbf F_p$ coefficients intertwines the geometric Brandt and matrix Hecke operators at all primes $\ell>7$ different from $p$. It annihilates every inert CM trace of conductor prime to $p$, and the Hecke span of each actual rational source of the angular test. We do not assume that this class map is nonzero.

## 1. An injection on the Manin edges

Suppose $F:k\setminus\mathbf F_p\to k$ satisfies
$$
 F(\alpha)=F(1/\alpha)=F(\alpha^p),\qquad
 F(-\alpha)=-F(\alpha),\qquad
 F(\alpha)=F(1+\alpha)+F\left(\frac{\alpha}{1+\alpha}\right).
                                                                    \tag{1}
$$
For $2\le m\le p-2$ set
$$
       M_m=-6([1+m]+[1-m]-2[1]-2[m])\in\mathbf Z[\mathbf F_p^\times].
$$
For an integral combination $M=\sum a_u[u]$ of these vectors define
$$
            U_M F(\alpha)=\sum_{u,v} a_u a_v uv F(v\alpha/u).
$$

**Lemma (proved).** If $U_M F=0$ for every such $M$, then $F=0$.

Decompose under $\alpha\mapsto c\alpha$, $c\in\mathbf F_p^\times$. On a component transforming by $c^j$, necessarily $j$ odd, the scalar of $U_M$ is
$$
        \left(\sum a_u u^{1-j}\right)\left(\sum a_v v^{1+j}\right).
$$
For each even residue exponent $i\not\equiv2\bmod p-1$ the functional $\sum a_u u^i$ is nonzero on the span of the $M_m$. At exponent zero it is $12$ on every $M_m$. For $4\le i\le p-3$ this follows since $(1+X)^i+(1-X)^i-2-2X^i$ has degree $i-2$ with leading coefficient $i(i-1)$, and there are $p-3$ tests. Two proper hyperplanes do not cover the span, and integral combinations realize all residues. Hence $F$ is supported on exponents $1,-1$.

Write $\tau$ also for its residue. Put $\delta=\tau^2$, a nonsquare in $\mathbf F_p$, and $D(t)=t^2-\delta$. Write $\alpha=(t+\tau)/h$ with $h\ne0$ and $t,h\in\mathbf F_p$. The two possible scaling exponents mean that $F=h^{-1}A(t)+hB(t)$. Conjugation gives oddness of $A,B$, and inversion sends $(t,h)$ to $(-t,-D(t)/h)$. Thus $A(t)=D(t)B(t)$. The last relation of (1), with $s=t+h$, gives
$$
 (D(t)+h^2) B(t)-(D(s)+h^2)B(s)
              =(D(t)+D(s)) B\left(\frac{ts-\delta}{s-t}\right) .
                                                                    \tag{2}
$$
In fact $\alpha/(1+\alpha)$ has coordinates $((ts-\delta)/h,D(s)/h)$.

At $t=0$ this gives $(2s^2-\delta)(B(\delta/s)-B(s))=0$. If $2s^2=\delta$ apply it at $\delta/s=2s$, where the factor is $3\delta\ne0$. Thus $B(\delta/s)=B(s)$ for every $s\ne0$.

## 2. The polynomial calculation

Represent $B(t)$ by its odd polynomial of degree $\le p-2$, writing $b_i$ for the coefficients. Put $b=b_{p-2}$. Sum (2) over $s\ne t$, using the permutation
$$
            u=t+D(t)/(s-t),\qquad
               D(s)=D(t)D(u)/(u-t)^2 .
$$
The left side gives $2t\sum_s sB(s)=-2tb$ by oddness. For $j=1,2$,
$$
               \sum_{u\ne t}\frac{B(u)}{(u-t)^j}
                                      =-B^{(j)}(t)/j!
$$
by expanding in powers of $u-t$. Thus on the right the sum is
$-D(t)(2B+2tB'+D(t)B''/2)$. The resulting polynomial on reversing this sign has degree at most $p$ and coefficient $b$ at degree $p$. We obtain the exact polynomial equality
$$
             D B''+4t B'+4B=2b\frac{t^p+t}{D}.                     \tag{3}
$$
Here $D$ divides $t^p+t$ because $\tau^p=-\tau$. If the inversion equality $B(\delta/s)=B(s)$ holds everywhere on $\mathbf F_p^\times$, then $b=\delta b_1$ and $b_{p-4}=\delta^3 b_3$. Comparing degrees $1$ and $p-4$ in (3) yields
$$
   8 b_1-6\delta b_3=-2b/\delta,\qquad
   8 b_{p-4}-6\delta b=2\delta b.
$$
These force $b_1=b=0$. The remaining odd coefficients then vanish successively in (3) since $(i+2)(i+1)\delta\ne0$ for $1\le i\le p-4$.

## 3. The averaged edge

Use the setup of [the mixed angular test over $W$](R2119-the-mixed-angular-test-on-every-supersingular-lift-modulo-p-squared.md) and its Cartier coefficient $\beta_E$. Write $P_X=[X]P$ in the fixed strict labels at order $p^2$. Let $n>7$ be prime and different from $p$. Use the Sharifi–Venkatesh basic edge $Z_n$ with the normalization of [the single matrix transfer theorem](R2119-a-single-matrix-transfer-for-the-entire-transverse-smoothed-symbol.md). Write $b_E(X,Y)$ for its Hilbert exponent modulo $p^2$ at $P_X,P_Y$ with independent reductions, using the whole sum over $n$-kernels. The auxiliary point does not affect this edge by the trace argument in that theorem. Thus
$$
          b_E(cX,cY)=c\bar c\,b_E(X,Y)\qquad(c\in R^\times).
$$
For any function satisfying this covariance set
$$
       (\Pi b)(x,y)=\sum_{Y\equiv y\bmod p}
                          \frac{b(X,Y)}{d(X,Y)}
                 \quad (X\equiv x\bmod p)                         \tag{4}
$$
at independent $x,y\in k$. Every denominator is a unit. The value is independent of the lift $X$ and invariant under simultaneous scaling of $x,y$ by $k^\times$. Indeed (4) sums $b/d$ over the lifts of the ordered pair modulo the free simultaneous action of $1+pR$. Fixing the first lift selects one representative in each orbit. Right multiplication of rows by a matrix of unit determinant modulo $p$ permutes the corresponding orbits bijectively, and multiplies $d$ by its determinant. Thus for any such matrix $g$ one has
$$
                  \Pi(g^* b)=(\det g)\bar g^*\Pi b,                \tag{5}
$$
where $\bar g$ here means reduction modulo $p$ and the determinant on the right is taken modulo $p^2$.

Define
$$
          Z_E(x,y)=\frac{\Pi b_E(x,y)+\Pi b_{E^\varphi}(x,y)}
                                      {2p\beta_E}\pmod p .          \tag{6}
$$
To see divisibility of the numerator by $p$, note that before dividing by $d$, reduction of the unweighted sum at fixed $X$ gives the first-level edge. Indeed the theta functions are fixed by pushforward under $[p]$, and the norm of a primitive input from $L_2$ to $L_1$ is its first-level value. For the latter assertion the Galois action permutes the lifts simply transitively, and the auxiliary point introduces no constant in the Kummer group. Apply distribution in the second input and the Hilbert norm formula in the first. The denominators $d$ are constant modulo $p$ in that sum. The Frobenius sum of the first-level raw edge is zero on every such model by [the all-transverse vanishing theorem, §2](R2119-automatic-isotropy-of-all-transverse-normalized-coordinate-differences.md).

Now $F_E(\alpha)=Z_E(1,\alpha)$ satisfies (1). Interchange follows from the two alternating signs of the edge and $d$. The individual theta functions are even, giving the negative sign on replacing one argument by its negative. Conjugation negates both the exponent and $d$ on conjugating the labels and exchanging the two curves. Finally the exact triangle identity of the single matrix transfer theorem is preserved by (5), giving the last equality of (1). The same identity and the sign rules hold before division by $p$. The isomorphism rule in §4 of the mixed angular test on every supersingular lift applies here too, using independence of the auxiliary point and the sum over all cyclic subgroups.

We claim that $F_E$ depends only on the lifted isomorphism class modulo $p^2$. For a formal vector $M=\sum_m b_m M_m$ set $f=\prod_m f_m^{b_m}$. Write $\mathcal A_f$ as in (1) of that theorem. The exact identity is
$$
      U_M F_E(\alpha)=\frac{n^3}{d(1,\alpha)}
            \left((n+1)\mathcal A_f(E,\alpha)
                    -\sum_{|C|=n}\mathcal A_f(E/C,\alpha)\right).
                                                                    \tag{7}
$$
Indeed apply the unsmoothing identity (9) of the all-transverse vanishing theorem to the vectors $M$ in the two inputs, now in Kummer groups modulo $p^2$. Its proof uses only the theta identities, invertibility of $n$ and the scalar action $\sigma_n$ on the two inputs with multiplier $n^2$ on the root. These hold also on the full order-$p^2$ module since $[n]$ acts there by the scalar Galois element. The normalized quotients transport the strict labels by the identity, by their differential multiplier one. Applying (4) converts each pair $u,v$ in $M$ into the factor $uv$ by (5), and converts the function pairing into $S_E(f,f;\alpha)/d(1,\alpha)$ using the Teichmüller lifts. The denominator in that last identity is read modulo $p^2$ until dividing by $p$. The normalized target coefficient $\beta_{E/C}=n\beta_E$ now gives (7).

The right hand side depends only on the lifted isomorphism class modulo $p^2$ by the mixed angular theorem over $W$, since prime-to-$p$ kernels lift uniquely and the quotients commute with base change. Apply the lemma of §§1–2 to the difference of the two edges. This gives the claimed precision for the basic edge without dividing by either of the exceptional scalar weights.

## 4. The Hecke relation in cohomology

Let $\Gamma=\mathrm{SL}_2(\mathbf Z)$ and let $M_R$ now denote the permutation module of functions on ordered independent rows over $k$, modulo simultaneous $k^\times$ and conjugation, with values in $\mathbf Z/p^2$. Write $M_0$ for the corresponding $\mathbf F_p$ module. Use the action on functions by pullback on row labels. The cocycle of (6) is obtained by applying the same average to the specialized basic cocycle, and then dividing by $2p\beta_E$. More explicitly its value at the standard inversion is the displayed edge, up to the one common generator sign of the big cocycle, and it vanishes at the designated elementary shear. These generators give the cocycle on all of $\Gamma$. Since the average is divisible by $p$ on generators it is divisible on the whole group. The class lies in parabolic cohomology by the shear vanishing. Denote it by $[Z_E]$.

For primes $\ell>7$ distinct from $p,n$, the matrix Hecke action with integral determinant-$\ell$ representatives satisfies
$$
                  T_\ell[Z_E]=\sum_{|C|=\ell}[Z_{E/C}]
                             \quad\text{in }H^1(\Gamma,M_0).       \tag{8}
$$
Here are details of the specialization and division. Use the big cocycle identity of R. Sharifi and A. Venkatesh, [*Eisenstein cocycles in motivic cohomology*](https://doi.org/10.1112/S0010437X24007322), Compositio Math. **160** (2024), 2407–2479, Theorem 6.5.5 in the [preprint numbering](https://arxiv.org/pdf/2011.07241v2), as in §1 of [the prime-to-$p$ isogeny theorem for the zero-digit symbols](R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test.md). Use auxiliary level $Y_1(7)$, so all primes used in the specialization are prime to this level. The universal curve exists and the same regularity proof there applies to all independent order-$p^2$ rows. Their reductions are independent, so all the primitive combinations in the cocycle avoid $E[n]$. The finite-set residue argument applies to the possible coboundary as well. One may choose a lift with transcendental $j$ in each permitted disk by (6)–(7) and the lemma.

For the coboundary choose one auxiliary point of order seven over an unramified extension $K'/K_0$ of degree dividing six. This is possible since the special $q$-Frobenius is $[-p]$ and the seven-torsion is étale. The inertia group $R^\times$ still acts fully on the primitive labels over $K'$ and fixes this auxiliary point. Thus even the specialized coboundary primitive, evaluated on all rows and passed through the Hilbert exponent in $K'(\pi)$, satisfies the covariance needed in (4). Divide these exponents by $[K':K_0]$, a unit modulo $p^2$, so they agree with the original exponents on symbols defined over $K_0(\pi)$ by the restriction formula. The theta values themselves are independent of the auxiliary point as in §3. There is no averaging over a group of order divisible by $p$ in this covariance argument.

Apply (4) to the resulting cohomological equality before dividing by $p$. By (5) every matrix Hecke term acquires the common multiplier $\ell$. The geometric side is the sum over all $\ell$-kernels of the same averaged cocycle for the normalized quotient, as the auxiliary point is immaterial in its values. Add the conjugate equation. The two sides are fixed by conjugation of the row labels, and any coboundary witnessing their equality can be projected to that fixed module by averaging with the involution, since $2$ is invertible. We thus have equality in $H^1(\Gamma,M_R)$.

The natural map $H^1(\Gamma,M_0)\to H^1(\Gamma,M_R)$ induced by multiplication by $p$ on lifted coefficients is injective. Indeed every invariant in $M_0$ lifts to an invariant in $M_R$ by lifting a constant on each orbit. Apply the exact sequence for $0\to M_0\to M_R\to M_0\to0$. Dividing the equality by $2p\beta_E$ is therefore legitimate in cohomology. The factor $\ell$ on the matrix side cancels the geometric multiplier $\beta_{E/C}/\beta_E=\ell$, proving (8).

Finally the independent rows modulo simultaneous scaling and conjugation form the usual nonsplit-normalizer coset set. The $\Gamma$-action is transitive since the nonsplit Cartan determinant is surjective. Its stabilizer is the inverse image of the determinant-one part of the nonsplit normalizer. The normalized matrix action in (8) is consequently the ordinary action on its Shapiro module, with no determinant twist left.

The raw edge in (6) is recovered injectively from this parabolic class. To see this take the upper shear as the generator on which the cocycle vanishes, exchanging the two coordinates if necessary. A coboundary primitive fixed by the shear is a function of the imaginary coordinate $y$ of $\alpha=x+\tau y$ alone, since the shear adds one to $\alpha$. Conjugation makes this function even in $y$. Inversion acts on the ratio by $\alpha\mapsto-1/\alpha$, so its value in the coboundary is even under $\alpha\mapsto-\alpha$. But the edge in (6) is odd under this operation. Thus if the class is zero the edge itself vanishes.

## 5. Inert CM traces at full angular precision

Let $\mathscr D$ denote the set of isomorphism classes of the lifts modulo $p^2$ in [the degree-system rigidity theorem](R2119-only-constants-have-the-degree-system-on-all-supersingular-lifts-modulo-p-squared.md). Each imaginary quadratic order $\mathcal O$ of conductor prime to $p$, with $p$ inert, gives a vector $g_{\mathcal O}$ on $\mathscr D$ by taking the CM points over its class group and their good lifts modulo $p^2$ with the special scalar Frobenius. More explicitly use a model over the ring class field $H$ good at the places above $p$ with the required Frobenius, as in §5 of [the supersingular CM vector theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md). The local identifications $H_v\simeq K_0$ at these places extend a single identification of the inert quadratic completion, so all differential embeddings of the CM action use the same orientation. The prime $p$ splits completely over the quadratic field in $H$, since the prime ideal $(p)$ is principal and prime to the conductor. Its places in this construction give precisely the class-group points with multiplicity.

The vectors are well defined on $\mathscr D$. Indeed two geometrically isomorphic good models with this special Frobenius are isomorphic over $W$. Over the algebraic closure the isomorphism extends by good reduction and is given by a unit scaling on the short models. Its reduction is defined over $k$ since it commutes with the respective $q$-Frobenius maps $[-p]$. The scale lifts to $W$ by Hensel applied to the unit short coefficient of weight four or six, with the prescribed residual scale, and then satisfies the other equation by uniqueness. Also the span of the $g_{\mathcal O}$ is stable under the divisor Brandt action dual to $\mathcal B_\ell$ for $\ell\ne p$, with exactly the formula of the supersingular CM vector theorem, §6. Indeed cyclic subgroups lift uniquely, each quotient of a CM lift is the CM lift of the corresponding overlattice, and its reduction again has scalar Frobenius. The preceding isomorphism argument applies before reducing the lift modulo $p^2$.

We claim
$$
                       \sum_{E\in g_{\mathcal O}}\mathcal A_f(E,\alpha)=0 .
                                                                    \tag{9}
$$
To check the precision of the common root, take a global generator $P$ of $E[p^2]$ over $\mathcal O/p^2$ and take $\zeta_*=e_{p^2}(P,\tau P)$ in the orientation above. The global Galois image over $H$ is contained in $R^\times$ by complex multiplication, and at every $v\mid p$ the local group has its full order by Lubin–Tate theory. Thus in the global torsion field there is one place above each $v$. Let the local strict label of $P$ be $u_v$ and write $\zeta_*=\zeta_{p^2}^{a_v}$ at that place. Since multiplication by CM elements acts by their differential on the strict law, the global label $bP$ has local label $bu_v$ for every $b\in R$. Moreover the first-level Weil pairing normalization of the supersingular CM vector theorem gives
$$
           a_v\bmod p=\kappa\,(u_v\bar u_v\bmod p)\beta_{E_v}
$$
for one common nonzero $\kappa\in\mathbf F_p$, by raising the two primitive roots to $p$.

For every global pair of inputs $f(P),f(bP)$ the values are units away from $p$ by potential good reduction and the normalized coordinate differences. Apply reciprocity in the torsion field for $b$ varying over all lifts of $\alpha$, and sum with the weights of the angular test, using one common root $\zeta_*$ for all places. This gives
$$
         \sum_{v\mid p}\frac{u_v\bar u_v}{a_v}\,
                           S_{E_v}(f,f;\alpha)=0\pmod{p^2}.
$$
Subtract the same formula at $\alpha^p$. The difference at every place is the Frobenius sum in (1) of the Witt precision theorem, hence is divisible by $p$ individually. We may therefore divide by $p$ and use the displayed formula for $a_v$ modulo $p$, with no assumption on its second digit. This proves (9).

## 6. Removing the smoothing

Let $\mathscr L$ be the space of edges (1). For $M=\sum_m b_m M_m$ keep the tuple entry indexed by the chosen coefficients $b_m$ and let $U$ be the map $F\mapsto(U_M F)_{(b_m)}$. It is enough to use the finitely many vectors with $0\le b_m<p$ in the lemma. One may also use an arbitrary additional finite list. On $\mathscr D$ form the corresponding tuple
$$
   A(E)=\left(\alpha\longmapsto
             \frac{\mathcal A_{\prod f_m^{b_m}}(E,\alpha)}{d(1,\alpha)}
                                                 \right)_{(b_m)}.
$$
Extra test integers $m$ with $m(m^2-1)$ prime to $p$ are allowed, using their residual vectors in $U$ and the actual integers in the functions. They give the same (7) since (5) depends only on the label reductions after division by $p$.

Write $D_n=(n+1)-\mathcal B_n$ on functions of the lift. By (7), $D_n A$ belongs to $\operatorname{im} U$ pointwise for all primes $n>7$, $n\ne p$. Thus the class of $A$ modulo that image is constant by the degree-system rigidity theorem on $\mathscr D$. The constant is zero by (9), since for some inert imaginary quadratic field the maximal order has class number prime to $p$, as in [the disjoint Hecke support theorem, §4](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md). Therefore there exists a unique edge $F_E^\circ\in\mathscr L$ with
$$
                 U F_E^\circ=A(E),\qquad
                       D_n F_E^\circ=n^{-3}F_E .
$$
The second assertion uses the edge $F_E$ associated with $n$ above and the injectivity of $U$. Uniqueness makes this independent of the finite list, and (9) implies $\sum_{E\in g_{\mathcal O}} F_E^\circ=0$.

There is a canonical linear passage $\mathscr L\to H^1_{\rm par}(\Gamma,M_0)$, with the chosen generator normalization of §4. Indeed the swap rule, oddness and triangle condition (1) are exactly the two basic-edge relations for the inversion and the order-three generator modulo the central sign. One sets the shear value to zero and uses the presentation of $\mathrm{PSL}_2(\mathbf Z)$ as the free product of the order-two and order-three groups. The odd sign gives the minus part under the reflection, as in [the nonsplit injection theorem](R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md). The final paragraph of §4 proves injectivity for this entire space. Use brackets to indicate this passage, with $F_E$ mapping to (6) in the chosen convention.

For each fixed $\ell>7$, $\ell\ne p$, the expression
$$
               T_\ell[F_E^\circ]-\mathcal B_\ell[F_E^\circ]
$$
is killed by all $D_n$ with $n>7$, $n\ne p,\ell$, by (8) and commutativity of the geometric Brandt operators. Thus it is constant on $\mathscr D$ by the same degree-system rigidity. The first term kills all the CM vectors by (9) and the second by their Brandt stability. The constant is again zero. This proves the unsmoothed identity
$$
             \boxed{\quad T_\ell[F_E^\circ]
                            =\sum_{|C|=\ell}[F_{E/C}^\circ].\quad}
$$
For any rational actual source of [the angular theorem](R2119-a-full-precision-hilbert-measure-condition-already-at-cartan-depth-one.md), including [the pole cancellation case](R2119-exact-cancellation-at-each-pole-in-the-full-precision-angular-condition.md), $F_E^\circ=0$ by the original global angular sums and the lemma. Therefore the class map kills its whole geometric Hecke span as well.

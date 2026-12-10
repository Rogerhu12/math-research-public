# Positive shifted contact at every original quartic own prime

Let $E/\mathbb Q$ be non-CM, $J=j(E)$, and let $p>37$ be an actual exceptional prime. Assume that $v_p(J-1728)$ is odd. Write $K$ for its nonsplit-Cartan quotient, $D=|\operatorname{disc}K|$, and put

$$
 V^{(p)}=\prod_{\substack{q\ge5,\ q\ne p\\v_q(J-1728)>0\ {\rm odd}}}q .

$$
For each fixed $\epsilon>0$, all sufficiently large such original $p$ satisfy

$$
                           \frac{V^{(p)}}{\sqrt D}>p^{1-\epsilon}.            \tag{1}

$$
In particular none of the true poles, the positive cubic contacts or the prime $p$ itself is included in $V^{(p)}$. The conclusion applies to both signs of $J-1728$, to integer and noninteger $J$, and to every Cartan field including $\mathbb Q(i)$.

## 1. The original conductor and the integer reduction

Use the full residual normalizer theorem [R1](R1-exact-remaining-image.md). The own prime is potentially good supersingular and cannot be a pole. The equality $J-1728=c_6^2/\Delta$ and the tame defects at $p>37$ show that this is exactly the quartic own case. In particular $p=3\bmod4$. In one of the two compatible choices of orientation the own projective exponent is $B=1+(p+1)/2$, prime to $p+1$, so the full-inertia quartic results apply. Use [R1743](R1743-original-finite-Honda-Cartan-depth-and-exact-j-divisibility.md) and the [matched quartic theorem, §1](R2119-the-full-odd-cartan-character-family-forces-an-integral-j-at-a-quartic-own-prime.md).

Write $T=\mathbb F_{p^2}^\times/\mathbb F_p^\times,\ n=p+1$, let $\lambda:G_K\to T$ be the original rotation and choose a faithful character $\xi$ of $T$. Let $c$ be the prime-to-$p$ ring conductor of $\xi^3\lambda$. Then, with absolute constants,

$$
              D\,c\asymp V^{(p)}.                                           \tag{2}

$$
Indeed, at $q\ge5,\ q\ne p$, good or potentially good reduction has $v_q(J-1728)$ odd exactly in defect four, by $12/\gcd(12,v_q\Delta_{\min})$. The contact in this case is positive. A geometric inertia generator has order four, squares to $[-1]$ and has projective order two. If it is outside the Cartan then $q$ ramifies in $K$, and over $K$ the inertia is projectively trivial. If it is inside then $K$ is unramified, and the involution is detected by $\xi^3$ at ring exponent one. At defects one, two, three, six there is no such inertia: an outside inertia element would have determinant one and square $-I$, and the inside projective inertia is killed by the cube. At a potentially multiplicative place the unipotent action is absent in the prime-to-$p$ normalizer, so both the quotient and the projective rotation are unramified. This partitions the full support above three exactly between $D$ and $c$. The place $p$ is unramified in $K$. At $2,3$ both factors have absolutely bounded exponents: the quadratic discriminant is bounded there, and outside $p$ the image over $K$ lies in its cyclic projective torus with geometric inertia of order $1,2,3$. The cubed character on local units thus has order dividing two. It kills all squares; for a quadratic local algebra every sufficiently deep principal unit is a square, uniformly at these two fixed primes. At a split prime the conjugate components give one rational conductor factor. This proves (2).

For nonintegral $J$, [the matching-external-inertia theorem](R2119-only-the-matching-external-inertia-bounds-a-nonintegral-original-curve-at-large-full-additive-primes.md) already gives

$$
                       p\ll_\delta (\sqrt D\,c)^{1+\delta}

$$
for each fixed $\delta>0$, including $p=11\bmod12$ with unbounded opposite cubic conductor. With (2) this proves (1). Now assume $J$ integral and put $k=\mathbb Q(\sqrt{J-1728})$. The prime $p$ ramifies in $k$, so $k\ne\mathbb Q,\mathbb Q(i)$. The only quadratic subfield of $k(i)$ unramified at $p$ is $\mathbb Q(i)$. Thus when $K\ne\mathbb Q(i)$ we can apply [R2090 (2090.1),(2090.4)](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md): integrality gives

$$
               p V^{(p)}\asymp |\operatorname{disc}k|
                             \gg_\delta p^{4-\delta}.

$$
Since $D\ll V^{(p)}$, this gives $V^{(p)}/\sqrt D\gg_\delta p^{3/2-\delta}$. This integral input is an application of the earlier theorem. The outstanding case for (1) is the integer input with actual $K=\mathbb Q(i)$.

## 2. A matched physical character at the fixed complex cusp

Suppose $K=\mathbb Q(i)$, $J$ integral and $c\le p^{1-\epsilon}$. We derive a contradiction. Fix the actual complex cusp approached by the marked curve, its degree-one frequency $a\in\mathbb F_p^\times$, its additive character $\psi$ and nonsplit basis $\mathbb F_{p^2}=\mathbb F_p(\tau)$, $\tau^2$ a nonsquare. As in [R181 (181.7–11)](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md), these data are fixed before choosing a finite type. Set $\delta=\xi^{n/2}$, and take precisely the following pairs:

$$
 \phi_s=\xi^s,\quad\theta_s=\phi_s^B=\phi_s\delta,\qquad
 \begin{cases}
     s\text{ odd}, &p=7\bmod12,\\
     s=3\bmod6, &p=11\bmod12 .
 \end{cases}                                                               \tag{3}

$$
All $\phi_s\lambda$ have the same external conductor $c$: each detects the external involution and kills any external three-inertia (the latter is absent at $p=7\bmod12$). Each order is divisible by four; at order four $\theta_s=\phi_s^{-1}$ and the required physical line is absent. For order $>4$ it has multiplicity one by the restriction of the finite $R_{\theta_s}$ to $T$. Its complete toric parameter is precisely $\theta_s$ on local residue units and one on the rational uniformizer.

We show that one of the pairs in (3), necessarily of order $>4$, has

$$
        |\mathcal B_{\theta_s,\phi_s}(a,b)|\ge p^{-C}
                               \quad\hbox{for some } b\in\mathbb F_p^\times, \tag{4}

$$
with an absolute $C$. This is a statement at the original complex frequency. Here is a quantitative proof retaining the normalization of the genuine cusp rows. Put $H=\ker N$, $m=4$ in the first line of (3) and $m=12$ in the second. On $H$ the characters $\theta_s$ have indices $-2Bs$. These cover all indices congruent to $m/2\bmod m$, hence exactly all characters with the specified nontrivial quadratic restriction $\gamma$ to $\mu_m$. Define

$$
 S(y)=\sum_{t\in\mathbb F_p}\delta([t+\tau])\psi(ty),\quad
 F(w)=1_{w=a}-p^{-1}\psi(-\operatorname{Tr}(\tau w))S(N(w-a)/a).

$$
On $Nw=ab$ the Fourier sum of $F$ with weight $\theta_s(w)$ equals $n\mathcal B_{\theta_s,\phi_s}(a,b)$, by the exact Kirillov formula [R174 (174.9–12)](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md), using $\theta_s/\phi_s=\delta$. In the Weyl basis $D_w$ of [R177, §§2–4](R177-weil-parity-obstruction-and-complete-cuspidal-row-ideals.md), put

$$
 \Pi_\delta=n^{-1}\sum_{u\in T}\delta(u)K_u,\qquad
 Q_a=\sum_{h\in\mu_m}\gamma(h)D_{ha}.

$$
The $D_w$-coefficient of $\Pi_\delta Q_a$ is
$n^{-1}\sum_{h\in\mu_m}\gamma(h)F(w\bar h)$.
Indeed $K_t=-p^{-1}\sum_v\psi(tNv/a)D_v$, and multiplication on the right by $D_{ha}$ supplies the factor $\psi(-\operatorname{Tr}(\tau w\bar h))$. The $K_\infty=I$ term gives the indicator in $F$. This coefficient vanishes at $w=0$ by $\gamma\ne1$. At every other index cyclic Fourier inversion on that norm shell bounds its absolute value by $m$ times the maximum row magnitude in (4); the change of basepoint multiplies the Fourier terms by complex units.

The $D_w$ are pairwise orthogonal for the Hilbert–Schmidt inner product and have squared norm $p$. Meanwhile $\Pi_\delta$ is the orthogonal projection onto a true torus eigenline. The linear $K$-normalization has character regular minus trivial; the standard Weil normalization differs by a torus character and has exactly the same eigenvectors. For a unit eigenrow $v$, the nonsplit oscillator autocorrelation bound gives

$$
 |\langle vD_{ha},vD_{h'a}\rangle|\le2/\sqrt p\qquad(h\ne h').

$$
It applies because the Weyl displacement $(h-h')a$ is nonzero; see Gurevich–Hadani–Sochen, [equation (I.1) and §IV-B.1](https://people.math.wisc.edu/~sgurevich/IEEE-Journal.pdf), also used in [R2091, §3](R2091-the-original-visible-inertia-direction-and-the-five-fourths-discriminant-bound.md). Thus $\|\Pi_\delta Q_a\|_{\rm HS}^2\ge m-2m(m-1)/\sqrt p$. The upper bound from the $p^2$ coefficients is $p^3m^2\max_{s,b}|\mathcal B_{\theta_s,\phi_s}(a,b)|^2$. This proves (4). Fix this $s,b$. For **every** normalized $f$ of the indicated finite type, R181 (181.7–11) realizes the same value (4) as the actual first coefficient of $i_\alpha^*(e_{\phi_s}P_b\nu^*\omega_f)$. Its Petersson norm is $\ll p^C$ by the finite projector and polynomial-degree pullback estimates of R2062. No first coefficient of a different physical type has been substituted.

## 3. Many distinct true rank-zero systems in this one slot

Use the division algebra ramified at $p,\infty$ and the actual toric period for $\Omega=(\phi_s\lambda)^{-1}$. The local division type at $p$ is the two-dimensional induction of the corresponding character of the unramified quadratic extension; its $\theta_s^{\pm1}$ lines give the matching local test. All finite split-algebra places use the spherical representation, with the torus lattice chosen to have the actual conductor. The compact stabilizer in $K$ then has multiplier order $\mathcal O_c$ away from $p$; at $p$ the chosen weight vector transforms by $\Omega_p$. The Riesz vector $w$ of this period is the weighted class sum over $\operatorname{Pic}(\mathcal O_c)$, with transported unit vectors at $p$. Its pairings with eigenforms are their actual toric periods; hence every cuspidal system in its support has nonzero central value by the definite Waldspurger identity used in the matched full-inertia theorem. This argument uses the period of the specified character, without requiring every individual central value to be nonzero.

We recall the quantitative class-sum argument to check its scope at $K=\mathbb Q(i)$. Write $R=\lfloor p^{\epsilon/5}\rfloor$, reducing $\epsilon$ to a number in $(0,1/2)$ if needed. Use primes $R/2<r<3R/4,\ r\nmid 2pc$, of which there are $\gg R/\log p$. Subtract from $T_rw$ its horizontal part, zero when $r$ is inert and $(\Omega(\mathfrak r)+\Omega(\bar{\mathfrak r}))w$ when $r$ splits. Then $v_r$, consisting only of edges descending to multiplier order $\mathcal O_{cr}$, lies in the same Hecke support. There are $\asymp h r$ such labels, $h=h(\mathcal O_c)\gg c\,p^{-o(1)}$ by the exact ring-class formula at the fixed field.

For $r,s'$ in this interval the count of nonparallel ordered pairs with common geometric target is

$$
                  C_{rs'}\ll p^{o(1)}\,4c^2rs'/p .                        \tag{5}

$$
This is precisely the all-maximal-orders, optimal-embedding count of R2091 (9), including diagonal self-comparisons; it is stated there for the original $D,c$ with bound $Dc^2rs'/p$. Its input is the pair of normalized axes of discriminants $-Dc^2r^2,-Dc^2{s'}^2$; each normalized embedding with its unique ascending edge recovers its descending label. For this unmarked spherical test the axes use $D=4$; forgetting any finite fiber retains (5) as an upper bound for pairs, since the only local weight fiber at $p$ is the transported unit vector determined by the label. Parallel comparisons occur only for identical normalized CM lifts and the same returning prime, up to units of the class-sum stabilizer. Their phases agree by the principal-idèle relation. In particular the Gaussian unit group is included, and noncentral automorphisms of a target not preserving its embedding are counted in (5). The stabilizer of the target order $\mathcal O_{cr}$ is $\{\pm1\}$ since $cr>1$.

For $r=s'$ this gives diagonal inner product $\asymp hR$ up to an additive $O(C_{rr})$, and for different primes absolute inner product $\ll C_{rs'}$, with the stabilizer-weighted Hermitian metric. For $k_0\asymp R/\log p$ primes the Gram trace-square bound as in R2091 (10–11) gives

$$
     \operatorname{rank}(\langle v_r,v_{s'}\rangle)
         \gg k_0/\{1+k_0p^{o(1)}(cR/p)^2\}\gg k_0 .

$$
Indeed $c R^{3/2}\le p^{1-7\epsilon/10}$. Every distinct system contributes at most one dimension to the span, as each Hecke operator acts by its eigenvalue even on a repeated system. Discard at most one norm-character system; the remaining $\gg k_0$ systems are cuspidal and all use the already chosen physical pair. Their finite type has order $>4$, excluding CM here, and their actual quotient on the full twist has finite rational points by the full-inertia theorem and R172. The nonzero support is stable under simultaneous coefficient conjugation of $\Omega,\theta_s,\phi_s$ and the newform system.

## 4. The period of the original point

On the entire determinant-component union of the full-level twist take the finite-type central sum for $R_{\theta_s}$ and the symmetric torus projector for the pair $\phi_s^{\pm1}$, clearing each finite group denominator. Both operators are rational on the twist after the indicated simultaneous coefficient trace: its arithmetic action conjugates the finite group by the original normalizer, which permutes the two torus directions, and the weights of a finite central sum are class functions. They commute with the good Hecke operators. The field for both labels is $F=\mathbb Q(\zeta_m+\zeta_m^{-1})$ in this paragraph with $m=\operatorname{ord}\phi_s$: $\theta_s=\phi_s^B$ has the same order. The exact torus pair distinguishes all embeddings of $F$. We take simultaneous coefficient conjugates on this full union. Under a simultaneous determinant twist the modular factor acquires the Dirichlet character and the finite factor its inverse in the descended tensor, so this operation preserves the rank-zero property of the actual factor (R166 §5).

Use the simultaneous trace construction [R2062 §§V,VII](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md) in its [full cuspidal form, §4](../notes/2026-12-07-the-missing-physical-eigenlines-for-the-full-three-primary-rotation.md). For clarity, each fixed finite type has $M_0\ll p$ distinct systems, by the cochain multiplicity bound $O(\dim R_{\theta_s})$ on the full-level cover (or R2091 §4). A Sturm submatrix of the good Hecke operators of polynomial index separates those systems. Multiply these $M_0$ operators by the paired finite-type/torus sum, take traces using the $[F:\mathbb Q]$ bounded-conjugate basis elements $2\cos(2\pi j/m)$, and count the resulting integral combinations on all unwanted systems and their conjugates. There are $M_0[F:\mathbb Q]$ independent variables and at most $(M_0-\mathrm{const}\,k_0)[F:\mathbb Q]$ unwanted real coordinates. Distinct integral evaluation vectors differ by at least one in sup norm, since all conjugates of a nonzero algebraic-integer difference are among their coordinates. The pigeonhole bound gives a nonzero genuine integral endomorphism $T'$, supported on the good slots and their simultaneous conjugates, with

$$
                      \log(2+\|T'\|)\ll (p/k_0)\log p=o(p).                \tag{6}

$$
Here the $O(p)$ multiplicity bound first uses the module for the **full** $p$ fiber (dimension $\asymp p$) in the regular cover of the three-punctured line; its first cochains consist of boundedly many regular modules per transitive component system. Equivalently one uses the regular module for $\mathrm{SL}_2(\mathbb F_p)/\{\pm I\}$ on one component and induces to all determinant components. Only occurrences of this one finite type are counted. The finite sum norms and cusp-width factors are polynomial in $p$. The endomorphism acts on the selected slot by a scalar for each surviving system. Let $e_j$ be the integral projections of the product Jacobian onto its pairing-multiplier components $j\in\mathbb F_p^\times$. Each such component is rational on the original twist, since the ratio of two Weil pairings is Galois invariant. With the Rosati adjoint for the product principal polarization form the genuine integral rational endomorphism

$$
                 T_1=\sum_j e_j (T')^\dagger T'e_j .

$$
On the complex direct sum only, let $D_\nu$ multiply component $j$ by $\nu(j)$. Orthogonality of the characters of $\mathbb F_p^\times$ yields

$$
 (p-1)T_1=\sum_{\nu} D_\nu (T')^\dagger T' D_\nu^{-1}.

$$
A finite deck operator changes $j$ by its determinant, and a good $T_b$ changes it by $b\bmod p$, or by the inverses in the dual convention. Conjugation by $D_\nu$ thus changes the two labels by the simultaneous determinant and Dirichlet twist. The Hermitian adjoint acts on the same slots by complex conjugate eigenvalues: the good Hecke operators are commuting normal operators (the adjoint differs by a diamond), and the finite isotypic and symmetric torus projectors are commuting orthogonal projections. The displayed sum on each joint slot is a sum of squared moduli. Consequently one surviving eigenvalue for $T'$ supplies nonzero eigenvalues for $T_1$ at every simultaneous determinant twist of that slot. Every slot in their union still contributes a rank-zero descended tensor. Also $\|T_1\|\le\|T'\|^2$ by orthogonality of the component projections, so (6) retains its order of magnitude.

The rational coefficient orbit now allows the original labels $(R_{\theta_s},\phi_s^{\pm1})$ to be selected, and the simultaneous twist can be undone within this surviving orbit. Apply [R181 (181.7–11)](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md) to a surviving normalized newform with precisely these physical labels. Its component-normalized pullback has the first coefficient from (4) at the designated cusp. Because $T_1$ preserves components, restriction of that differential belongs to the cotangent image on the original component. In the rest of the proof use $T_1$ in place of $T'$.

Let $P$ be the original rational full-twist point on its component, $c_0$ the actual complex cusp, $L=\mathbb Q(E[p])$. Over $L$, which contains $\mu_p$, the full twist is identified with the standard full-level curve; the geometric cusps are $L$-rational. For the rational divisor $dP-\sum c'_0$, with the sum over the component cusp orbit of size $d$, the $T'$-image is torsion by those rank-zero images. All differences of cusps within that component are torsion by Manin–Drinfeld. It follows that $T'[P-c_0]$ is torsion over $L$.

Choose two different primes $\ell_1,\ell_2$ of polynomial size by Linnik in the progressions $-1,4p-1\bmod 8p$. Both are inert in $K=\mathbb Q(i)$ and $\ell_j=-1\bmod p$. Every Frobenius lift acts on $E[p]$ by an outside matrix $A$ with $A^2=-\ell_j I=I$, so the residue degree in $L$ divides two, also when $L$ ramifies. On the standard full-level Jacobian at $\ell_j$ original $L$-rational torsion of order prime to $\ell_j$ injects into the good special fiber. Twice applying Eichler–Shimura there shows $T_{\ell_j}^2-(\ell_j+1)^2$ kills it: Frobenius squares to one on its reduction and the diamond of $\ell_j=-1\bmod p$ is trivial on the coarse full-level modular curve. The product of the two integral operators kills the whole torsion point. It preserves every surviving cuspidal system by $|a_{\ell_j}|\le2\sqrt{\ell_j}<\ell_j+1$; its norm costs $O(\log p)$ in (6). Call the composite $T''$.

Finally R2065 (2) for the same integral curve gives $1+h(J)\gg p^2$ at $D=4$. The cusp coordinate $t$ of width $p$ therefore satisfies $0<|t|\le\exp(-c_0'p)$. Its initial Abel path norm on the source Jacobian is $\ll p^C|t|$; the shortest nonzero integral source period has norm $\ge p^{-C}$ by [R2062 §§I–III](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md). Those bounds apply on the original full-level components: they are complex modular covers of polynomial Belyi degree, with the same canonical Jacobian metric. For the period lower bound the components of each fixed Weil multiplier of the twist already give rational models of the corresponding complex modular curves. Alternatively apply Autissier's average bound over the cyclotomic field, where all conjugate standard components are isomorphic Belyi covers with identical injectivity radius. For the product Jacobian its shortest period is the minimum for the components. The norm of the image path under $T''$ is $o(p^{-C})$ by (6). It is an integral period because $T''[P-c_0]=0$, hence is the zero vector. But for a surviving system its physical differential in (4) has first coefficient $\gg p^{-C}$, Petersson norm $\ll p^C$, and integral equal to that first coefficient times $t$ plus $O(p^C|t|^2)$ on this cusp disk by the local Cauchy estimate in R2062. Its integral is nonzero. This contradiction proves $c>p^{1-\epsilon}$ for sufficiently large $p$ at $K=\mathbb Q(i)$, with an arbitrarily small adjustment of $\epsilon$ to absorb bounded factors in (1).

The nonintegral input uses the single matching external conductor. The integer non-Gaussian input comes from the already proved signed two-division discriminant theorem. The new fixed Gaussian comparison uses the actual full-level physical $\phi_s$-lines and their matched depth-zero systems, with the opposite cubic support unrestricted. The positive shifted contact can grow and (1) leaves that case open.

# Integral j at every full cubic own prime from two rotated finite difference operators

Let $E/\mathbb Q$ have full residual nonsplit-normalizer image at $p>37$, with additive potentially supersingular own reduction of defect $3$ or $6$ and full inertia $C=\mathbb F_{p^2}^{\times}$. Put $n=p+1,\ T=C/\mathbb F_p^\times$, and write $K$ for its imaginary quadratic normalizer quotient, $D=|\operatorname{disc}K|$. Both possible full-inertia cubic orientations are included. Fix a generator $\xi$ of the character group of $T$.

**Theorem.** For each $s\equiv1\bmod3$ put $\phi_s=\xi^s$ and $c_s=$ the exact prime-to-$p$ ring conductor of $\Xi_s=\phi_s\circ\rho|_{G_K}$. If $p\equiv5\bmod12$, take only even $s$ in this prescription. For the orders $r_s=\operatorname{ord}(\phi_s)>6$, assume at least one of these bounds for each $c=c_s$:

$$
 p\ge M,\qquad\text{or}\qquad
 p>\frac{u_c c_D^2\,4^{\omega(D)}16^{\omega(c_0)}\mathcal T(M)^2 M}{h L_c^2}.       \tag{1}

$$
Here $M=Dc^2,\ c_D=\prod_{l\mid D}l^{v_l(c)},\ c_0=c/c_D,\ h=h(\mathcal O_c),\ u_c=|\mathcal O_c^\times|/2,\ L_c=\prod_{l\mid c}(1-\chi_K(l)/l)^{-1}$, and $\mathcal T(M)=\max_{1\le m<M}\tau(m)$. Then $j(E)$ is an integer.

For $p\equiv5\bmod12$ only the actual order-three prime-to-$p$ conductor $c_3$ is used. For $p\equiv11\bmod12$ at most the two conductors $c_3,c_2c_3$ are used, where $c_2,c_3$ record the disjoint places with the indicated projective inertia over $K$, retaining their conductor exponents. The same assertion holds if the actual rank-zero quotients below have been supplied independently of (1). There is no class-number-one, higher-depth, or restriction-on-the-denominator hypothesis. The assertion concerns the pole obstruction on the specified original curve; it leaves integral $j$ and the unrestricted conductor range open.

## 1. From a true pole to a torus projector

In the orientation with positive initial term the original tame exponent on $T$ is $B=1+b(p^2-1)/e\bmod n$, with $(b,e)=1$ and $e=3$ or 6. Thus $B-1$ has exact additive order three, and $(B,n)=1$ by full inertia (R1743 §7). Put $\theta_s=\phi_s^B$. For $s=1\bmod3$ the ratio

$$
                 \eta=\theta_s/\phi_s=\xi^{B-1}

$$
is a fixed character of exact order three. For $r_s>6$ the two characters $\phi_s^{\pm1}$ differ from $\theta_s^{\pm1}$ since $\phi_s^{-1}=\theta_s$ would give $\phi_s^6=1$. They occur in the restriction of the finite cuspidal representation $R_{\theta_s}$ to $T$, which is regular minus $\theta_s,\theta_s^{-1}$. All $r_s$ are divisible by three. An order 3 or 6 can occur only when $3\Vert n$. In that case $B\not\equiv1\bmod3$ by the order of $B-1$, and $B$ is a unit modulo $n$. Thus $B=-1\bmod3$ and, being odd, $B=-1\bmod6$. The wanted $\phi_s=\theta_s^{-1}$-line at either small order is identically absent from the finite representation: its matrix row is zero at every allowed residue characteristic. No small-order central value is required.

The full-inertia matched-type proof gives the actual $\phi_s^{\pm1}$ rank-zero quotients on every original pairing branch for each $r_s>6$ under (1). Explicitly, the anticyclotomic character $\Omega_s=\Xi_s^{-1}$ has the torus restriction $\theta_s$ on units at inert $p$, with $\Omega_s(p)=1$; the norm conductor is $p^2c_s^2$. Projective inertia away from $p$ has order $1,2,3$. The specified $s$ preserve every order-three restriction, and preserve order two exactly when $s$ is odd. Pi's admissible pair and stable average, or the R213 lower bound for the singular term against (213.14), select a nonzero central value in $R_{\theta_s}$. Order $>6$ excludes a CM newform and gives a rotation of order $>2$ even on the inner-twist kernel. R172 applies to $\operatorname{Ind}\Xi_s$ as in the full-inertia theorem. No simultaneous choice of one form for all finite types is used.

Suppose a true pole $q$ exists. Then $q\equiv\pm1\bmod p,\ q>p+1$, and $q\nmid 6p(p^2-1)$. Use one actual branch, its neighboring cusp, and one residue embedding for every $s$. As in R72/R169/R181, equality of the images of the cusp and original point in a rank-zero quotient forces its specified integral differential row to vanish. Manin–Drinfeld, good formal group torsion-freeness at the pole, and optimal cotangent saturation apply as in the quartic case. The selected normalized modular pullbacks and their unipotent/torus projectors require only $p(p+1)$ in the denominator. Integrality of a Hecke idempotent is unnecessary.

Use the fixed nontrivial additive character $\lambda$ and frequency $a\in\mathbb F_p^\times$ of that cusp. All operators will now be over the algebraic closure $k_0$ of the same residue field at $q$. Write $k=\mathbb F_{p^2}=\mathbb F_p(\tau),\ \tau^2=z$ nonsquare, $H=\{h\in k^\times:Nh=1\}$. Put $c_t=[t+\tau]\in T,\ c_\infty=1$, and

$$
 S(y)=\sum_{t\in\mathbb F_p}\eta(c_t)\lambda(ty),\qquad
 F(w)={\bf1}_{w=a}-p^{-1}\lambda(-\operatorname{Tr}(\tau w))S(N(w-a)/a).

$$
The exact norm-shell identity R174 (174.9–12), using the weight $\theta_s/\phi_s=\eta$, gives

$$
                  \sum_{Nw=ab}\theta_s(w)F(w)=0\qquad(b\in\mathbb F_p^\times).    \tag{2}

$$
This is valid also for the identically absent small-order rows just discussed: it follows from the full $\mathrm{PGL}_2$ character table and the multiplicity-one nontrivial unipotent frequencies, independently of geometric restriction to $\mathrm{PSL}_2$.

Choose $\kappa\in H$ of order three. Under compatible generators, restriction from $T$ to $H$ sends an index $u$ to $-2u\bmod n$. Hence the $\theta_s|_H$ run through precisely the even indices congruent to $-2B\bmod3$. If $p=5\bmod12$, the second lift of each such character replaces $s$ by $s+n/2$; here $n/2$ is an odd multiple of three, so one lift is even and the restriction is unchanged. These characters of $H$ give exactly one fixed nontrivial character on $\langle\kappa\rangle$ and are trivial at $-1$. Fourier inversion of (2) on each nonzero norm shell thus annihilates the $\mu_6$-weighted sum selecting precisely that restriction. At $w=0$ the same sum automatically vanishes since its cubic weights sum to zero.

For clarity give the resulting matrix identity in the R177 normalization. The Weyl matrices $D_v$ form a basis of the $p\times p$ matrix algebra over $k_0$, with

$$
 D_uD_v=\lambda(-\operatorname{Tr}(\tau u\bar v)/a)D_{u+v}.

$$
The torus representation $K_\infty=1,\ K_t=-p^{-1}\sum_v\lambda(tNv/a)D_v$ has character regular minus trivial; these formulas follow from the anisotropic Gauss sum $-p$. The order-three projector $\Pi=n^{-1}\sum_c\eta(c)K_c$ has integral rank one and remains rank one modulo $q$. The coefficient of $D_w$ in $\Pi D_a$ is $F(w)/n$. Since $K_cD_vK_c^{-1}=D_{(\bar c/c)v}$, where $c\mapsto\bar c/c$ maps $T$ isomorphically onto $H$, rotating the coefficient index rotates $D_a$. Fourier inversion gives, for one primitive cube root $\epsilon\in k_0$,

$$
          \Pi Q_v=0,\qquad
 Q_v=\sum_{j=0}^2\epsilon^j\bigl(D_{\kappa^jv}+D_{-\kappa^jv}\bigr),\quad v=a.       \tag{3}

$$
Either orientation of $\epsilon$ is allowed throughout the proof. In particular $\Pi Q_{tv}=0$ for **every** $t\in H$, by conjugating (3). We use just one further rotation. All choices take place over $k_0$ at the original prime $q$.

## 2. Two fixed sets of six displacements

Put $w=\kappa v,\ e_1=v,\ e_2=(w+3v)/7$; these are independent over $\mathbb F_p$. The rotation

$$
 t=\frac{2+3\kappa}{2+3\kappa^2}=\frac{-5+3\kappa}{7}

$$
has norm one. In the $e_1,e_2$ basis the triples $v,w,-v-w$ and $tv,tw,-tv-tw$ are respectively

$$
 (1,0),\quad(-3,7),\quad(2,-7);\qquad
 (-2,3),\quad(3,-8),\quad(-1,5).                                                 \tag{4}

$$
For example $tw=(-3v-8w)/7=3e_1-8e_2$. Each triple and its negatives are used with coefficients $1,\epsilon,\epsilon^2$ on the indicated pairs. If $X=D_{e_1},\ Y=D_{e_2}$ then $XY=\omega YX$ with $\omega$ of exact order $p$. The displacement with coordinates $x,y$ is $\omega^{-xy/2}X^xY^y$, with $1/2$ taken in $\mathbb F_p$.

We first carry out algebra with **formal** invertible symbols $X,Y$ with this same relation, over the field $k_0$ and with this very same primitive $\omega$. Denote by $P,P'$ the two six-term expressions from (4); evaluation at the finite matrices is $Q_v,Q_{tv}$. No transcendence assumption on $\omega$ is made. The integer exponent pairs in (4) are lifts for these formal Laurent polynomials. Evaluation obeys the Weyl relation exactly; no claim about preserving formal $Y$-degree after imposing $Y^p=1$ is needed.

We construct a **nonzero** Laurent polynomial $C(X)$ supported between $-28$ and $28$ in the right ideal generated by $P,P'$, before evaluation. This means a genuine polynomial identity with right multipliers, which is the side needed for left row kernels.

Write terms as $Y^j f_j(X)$, coefficients on the right. Extend the coefficient field in this paragraph to $k_0(X)$, and use the valuation at $X=0$. Shifting any coefficient past $Y^l$ scales $X$ by a power of $\omega$; this preserves its valuation and its nonzero leading term. For each nonzero operator consider the lower convex hull of the points $(j,\operatorname{ord}_0 f_j)$ at its nonzero coefficients. The edge slopes of a product, with their horizontal lengths, are the multiset union of those of the factors. Indeed for each real $u$ minimize $\operatorname{ord}_0 f_j+uj$. In a product the smallest and largest $j$ attaining the minimum are the respective sums of the two minima's extreme indices: their contributing extreme pairs are unique and have nonzero products of leading coefficients after the indicated scaling. This proves additivity of every exposed horizontal length and of the total width. It works for rational coefficients and for this root of unity in the present positive characteristic.

For $P$, the lower vertices are $(-7,2),(0,-1),(7,-3)$, with slopes $-3/7,-2/7$. For $P'$, they are $(-8,3),(-5,1),(3,-2),(8,-3)$, with slopes $-2/3,-3/8,-1/5$. These lists follow directly from (4); where several terms share a $Y$-degree the smallest $X$-degree has a unique, nonzero root-of-unity coefficient. Thus specialization in $\omega,\epsilon$ has caused no cancellation at the vertices, and the two slope lists are disjoint. Right multiplication by a power of $Y$ simply translates the lists in their horizontal coordinate.

Use $30$ columns of formal operators

$$
 (P Y^{7})Y^l\quad(0\le l<16),\qquad (P'Y^{8})Y^l\quad(0\le l<14)

$$
in the basis of $Y$-degrees $0,\ldots,29$, with coefficients on the right. They are linearly independent over $k_0(X)$ on the right. Otherwise there would be a nonzero equality $(P Y^7)A=(P'Y^8)B$ with the $Y$-degrees of $A,B$ respectively confined to $0,\ldots,15$ and $0,\ldots,13$. A product of two nonzero operators is nonzero by the extreme-index observation, so both $A,B$ would be nonzero. The three slopes of $P'$ have total horizontal length 16. Since none occurs in $P$, the product rule forces $A$ to supply length at least 16, exceeding its width. This contradiction proves independence without any factorization theorem for difference operators.

Let $S$ be their ordinary $30\times30$ coefficient matrix over the commutative Laurent ring $k_0[X,X^{-1}]$, its rows being the indicated $Y$-degrees. Its determinant $C(X)$ is nonzero by the independence just proved. Multiply $S$ on the right by column zero of $\operatorname{adj}S$. The output has $C(X)$ in row zero and all other entries zero. Because the coefficients of each operator are written on the right, this is the identity expressing $C(X)$ as a sum of those operators multiplied on the **right** by the indicated Laurent polynomials. It is an identity over the Laurent ring; its evaluation uses no rational-function denominator.

In any monomial of the determinant expansion the sum of the underlying displacement $y$'s is zero: the sum of the chosen row indices $0+\cdots+29$ is the sum of all column shifts $7+l,\ 8+l$ in the display. For each selected displacement, replacing $x$ by $x+3y/8$ thus preserves its total $X$-exponent. In the first triple of (4) and its negatives, $|x+3y/8|\le1$; in the second, $|x+3y/8|\le7/8$. There are 16 first columns and 14 second columns. Therefore the absolute value of the integral total exponent is at most $16+14(7/8)=28.25$, hence at most 28. This proves the asserted support for $C(X)$.

## 3. A support contradiction in the same residue field

Let $r\ne0$ be a row of $\Pi$. From (3), its rotation, and the evaluated right-ideal identity, $rC(X)=0$. Choose a fixed vector for $X$, and take its successive $Y^j$-translates as a basis $f_j$. These have distinct $X$-eigenvalues $\omega^j$; the existence follows because $Y$ cycles every $X$-eigenvalue by this primitive root. The row $r$ can therefore be supported at no more than 56 indices, since $X^{28}C(X)$ is a nonzero polynomial of degree at most 56.

On the other hand $rP=0$ gives, with $r_j=r(f_j)$,

$$
             L_j r_{j+7}+M_j r_j+N_j r_{j-7}=0\qquad(j\in\mathbb F_p).

$$
All three coefficients are nonzero. The middle coefficient is $\omega^j+\omega^{-j}$, whose vanishing would make $-1$ a $p$-th root. Each outer coefficient is the sum of an $\epsilon$-weighted and an $\epsilon^2$-weighted power of $\omega$, by the first triple of (4). Vanishing would require a $p$-th root to equal $-\epsilon$ or $-\epsilon^2$, which have order six in characteristic $q>p$. Thus two consecutive zeros in the cyclic step-seven progression force the entire row to vanish, and two zeros at distance two on that progression force a middle zero by the equation. Every two zeros are separated by at least three positions. A nonzero $r$ has support at least $\lceil 2p/3\rceil$. For prime $p>83$, this is greater than 56, a contradiction. Thus a true pole cannot exist at these levels. The remaining levels are treated in §4.

The arithmetic inputs are Qinghua Pi, *Central values of twisted base change L-functions associated to Hilbert modular forms*, Theorem 1.1 ([DOI](https://doi.org/10.1016/j.jnt.2018.03.005)), [R213](R213-actual-depth-zero-uniform-central-nonvanishing.md), [R172](R172-cuspidal-central-values-and-actual-rank-zero-quotients.md), and [the full-inertia matched-type argument](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md). The fixed-cusp integral row and matrix normalization use [R169](R169-cuspidal-whittaker-lattices-and-the-specified-cusp-row.md), [R174](R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md), [R177](R177-weil-parity-obstruction-and-complete-cuspidal-row-ideals.md), and [R181](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md). All linear algebra here takes place at the original $q$; no numerical evaluation or new central value is assumed.


## 4. The remaining levels and the public exact calculation

For $p>37$, the full cubic own-prime congruence is $p\equiv2\pmod3$. Below 84 the only levels are 41,47,53,59,71,83. At 53 and 71 one has $9\mid p+1$; [the proved matched-eigenspace argument](R2119-integrality-from-the-matched-cubic-eigenspaces-of-the-original-full-inertia-twist.md), §§2–4, excludes the pole. Its character indices match §1 here: $B\equiv1\pmod3$, and multiplication by the odd unit $B$ permutes precisely the chosen indices and their even lifts. It therefore needs exactly the central values already assumed above.

### The remaining finite cubic levels, by an integral norm certificate

This completes the small-$p$ step of the order-three Mellin argument. At $p=41,47,59,83$ (and independently at $101$), in every characteristic $\ell>p+1$, no odd row which is an eigenvector of the full nonsplit Weil torus can annihilate its six weighted displacements

$$
 Q=D_v+D_{-v}+\beta(D_w+D_{-w})+\delta(D_{-v-w}+D_{v+w}),
 \qquad w=\kappa v,\quad \kappa^2+\kappa+1=0.

$$
Here $\beta=\tau^{-1}$, $\delta=\tau^{-2}$ for **either** primitive cube root $\tau$. This directly excludes the needed row of the cubic projector at the actual cusp. It also applies to every primitive additive character and every nonzero cusp frequency, without changing that frequency inside an argument.

Indeed set $X=D_v,\ Y=D_w,\ \gamma=\Psi(\omega(v,w))$ for the Weyl pairing, so $XY=\gamma^2 YX$ and $\gamma$ is a primitive $p$-th root. Take $f_0=\sum_j e_j$ in the original basis (here $v=a$ as in the Mellin argument) and $f_j=Y^j f_0$. Then $Xf_j=\gamma^{2j}f_j,\ Rf_j=f_{-j}$ and, for all $A,B\in\mathbb F_p$,

$$
 D_{Av+Bw} f_j=\gamma^{A(2j+B)}f_{j+B}.

$$
Thus an odd kernel row $r$ is determined by $r_0=0,r_1=1$ up to scalar; its recurrence is

$$
 (\beta+\delta\gamma^{2j+1})r_{j+1}
 +(\gamma^{2j}+\gamma^{-2j})r_j
 +(\beta+\delta\gamma^{-2j+1})r_{j-1}=0.

$$
Nonzero solutions have nonzero $r_1$ since neither outer coefficient vanishes. The ratio $-\beta/\delta$ has order six. Do the following calculation in $\mathbb Z[\xi]$, $\xi=\zeta_{3p},\ \gamma=\xi^3,\ \tau=\xi^p$. Every actual pair of primitive roots in characteristic $\ell$ is the image of these roots at some homomorphism of this ring: the two prescribed generators of the coprime-order factors uniquely determine the image of a primitive $3p$-root. In particular a possible simultaneous zero at the given cusp would divide each of the integer norms below by $\ell$.

The [source at the verified commit](https://github.com/Rogerhu12/math-research-public/blob/9b69de016f0ee459470f9e920602633daba2e353/topics/serre-uniformity/scripts/full_inertia_small_cubic_weil_20261210.gp) constructs the row by the recurrence through $m=(p-1)/2$ and odd reflection. It uses no division: multiply the normalized row by the product of all forward coefficients at $j=1,\ldots,m-1$, which is nonzero in every relevant residue field. It checks the resulting full cyclic recurrence over the cyclotomic integer ring at every $j$. For every $u=x+y\kappa$ of norm one, conjugating by the corresponding torus element carries $Q$ to $Q_u$, with its three directions now $u,u\kappa,u\kappa^2$ (in units of $v$). A torus eigenrow in the kernel of $Q$ must therefore annihilate every $Q_u$. Compute individual entries $(rQ_u)(f_j)$ from the displayed Weyl formula, adding both signs with the indicated weights. Take the absolute field norms of the nonzero entries and their gcd, omitting prime factors $\le p+1$; stop once this integer is one. For each of the five listed $p$, **two nonzero entries already suffice**. Hence no prime of residue characteristic $\ell>p+1$ can annul all of them. This is an integer divisibility obstruction, rather than a test at a selected finite-field embedding.

[Public Actions run 48491421101, job 148962977636](https://github.com/Rogerhu12/math-research-public/actions/runs/48491421101/job/148962977636), commit $\mathtt{9b69de016f0ee459470f9e920602633daba2e353}$, used the explicit levels $[41,47,59,83,101]$. Script SHA-256 $\mathtt{393129d4b77635823359f30356bc3c594e359f8e510db2d05170b350940aa300}$; stdout SHA-256 $\mathtt{18a84735d7af0a77c767e8c6eb18d3a6ae203298fbbcfbc2ac9a4c8d9f4c9777}$. The level $101$ also falls in the general large-$p$ argument. The levels $53,71$ below its cutoff have $9\mid n$, already covered by the three eigenspace dimensions. This completes the integrality conclusion for all the full cubic own-prime levels $p>37$ under the article's matched rank-zero hypotheses.


The committed, reproducible source is also [full_inertia_small_cubic_weil_20261210.gp](../scripts/full_inertia_small_cubic_weil_20261210.gp). No regenerable certificate or Actions output is stored with this result.

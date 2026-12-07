# The whole first wild augmentation bound on both fixed twists by 506

Let $K=\mathbf Q(\sqrt{-7})$, $E=E_{506}$ or $E_{-506}$, and let $\Phi$ be its original complete signed function with $\Phi(O)=1$, from [the conductor and divisor calculation](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Fix a sufficiently large good inert $p$, $q=p^2$, $M=q-1$, $\mathcal O=\mathcal O_{K_p}$, and $k=\mathbf F_q$. All individual statements below apply on either curve in its native coordinates. To transport the two curves and $X_0(49)$ simultaneously over $\mathbf Q_p$, one may further take $p\equiv1\bmod4$ and $(506/p)=1$.

In the true strict Lubin–Tate coordinate $[-p]Y=Y^q-pY$, let $y$ be a primitive $p^2$-division point, $z=y^M$, and $D$ the invariant derivative. With $g=D\log\Phi$, set
$$
 H(z)=\frac1M\sum_{t\in\mu_M}g([t]y)-g(0)=A z,\qquad
 A=\sum_{d\in k} a_d[d]\in R=\mathcal O[(k,+)].
$$
The basis convention is $[d]:y\mapsto[1+p\tilde d]y$. Let $\mathfrak n=(p,[d]-1:d\in k)$, and write $I$ for the augmentation ideal of $k[(k,+)]$. Then
$$
 A\in\mathfrak n^s,\qquad \bar A\in I^s.                                      \tag{1}
$$
In particular
$$
 \sum_d\bar a_d\,d^{i+pj}=0\quad(0\le i,j<p,\ i+j<s).                         \tag{2}
$$
For infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ one can take $s\ge4$ on the positive twist and $s\ge5$ on the negative twist, by [the original parity and rank bounds](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Thus all cubic moments vanish in the first case and all quartic moments in the second, with both mixed indices retained. This uses an integral two-variable zeta element and a bounded local functional. It does not require interpolation of a signed one-variable function in a third direction.

## The global determinant

Let $\rho$ be the $\mathcal O$-linear character on the Tate module $T_0=T_pE$ over $K$; choose the CM embedding inducing the formal Lubin–Tate character at $p$. Let $T=T_0^{-1}(1)$, where the inverse is the $\mathcal O$-linear dual. The Weil pairing identifies $T$ with the coefficient conjugate of $T_0$ as CM lattices, so the underlying local point conditions correspond. Write $\Gamma$ for the full two-variable pro-$p$ group, $\Lambda=\mathcal O[[\Gamma]]$, and $\mathfrak m=(p,I_\Gamma)$. The good local division tower at $p$ has Galois group $\mathcal O^\times$. Globally the division tower has image contained in this abelian group and contains the full local image, so it has this same group; its prime-to-$p$ subgroup is $\Delta=\mu_M$. Its pro-$p$ subextension is unramified outside $p$ because the old inertia in these CM twists has order prime to $p$. Class number one, finite global units and local class field theory identify it with the full $\mathbf Z_p^2$ extension.

Use the integral characterwise theorem of [Johnson-Leung–Kings, §§3.2–3.4, 4.3, Theorem 5.1 and Lemma 6.1](https://epub.uni-regensburg.de/13800/1/MP52.pdf). Take the finite character $\omega(\rho)^{-1}$ and twist by the integral character $\langle\rho\rangle^{-1}$ of $\Gamma$. Their coefficient lattice becomes $T$. The auxiliary ideal is $(5)$; the smoothing factor is a unit for $p>5$ outside the fixed prime divisors of $25\pm5$. The prime-to-$p$ part of the conductor is exactly $\mathfrak f=(2024\sqrt{-7})$, by the displayed quadratic characters of the two twists. This use of Theorem 5.1 is on one tame character, over the regular local ring $\Lambda$. The split-prime equivariant theorem 5.5 is unnecessary. With the usual inverse action in Iwasawa cohomology, equivalently the inverse group-ring convention throughout, the global elliptic-unit class $\mathbf z$ generates
$$
 \det_\Lambda^{-1} C,\qquad C=R\Gamma_{\rm Iw}(\mathcal O_K[1/p],T)
$$
in the generic one-dimensional $H^1$ of $C$. The normalization is up to a $\Lambda$-unit. Inversion of all group elements preserves the maximal and augmentation ideals.

Here the unramified cohomology away from $p$ is the direct-image sheaf convention of that theorem. At a bad prime the finite prime-to-$p$ inertia acts by a nontrivial quadratic character on the residual line. Its invariants, as well as the local cohomology, vanish: the wild group of residue characteristic different from $p$ has no positive $p$-cohomology, the tame pro-$p$ inertia commutes with the prime-to-$p$ tame part, and taking invariants under the latter is exact. If the quadratic sign occurs on wild inertia the same vanishing follows already upon taking its invariants. Thus one can compute the complex by allowing ramification at the bad primes; the ordinary local Selmer condition is preserved. At other primes away from $p$ the unramified condition contains the usual finite local condition.

The semilinear twist in Lemma 6.1 acts on a group element by its wild character value times that group element. It preserves the integral ring and its maximal ideal. Before this twist the coefficient character used in Definition 3.5 is $\omega(\rho)^{-1}$, so the trace weighted by this character selects precisely the $\omega(\rho)$ part of the actual units, not its reciprocal. After the twist the local Coleman row below is linear for the ordinary group action. The global complex is perfect. Its derived reduction modulo $\mathfrak m$ is the complex for $\bar T=T/p$; this is the derived coefficient/base-change identity for the Iwasawa complex (equivalently reduce Shapiro cochains). It has cohomology in degrees 1 and 2 only: tame inertia at $p$ kills $H^0$ and the odd-prime global cohomological dimension is two. A minimal finite free representative has precisely those two terms. By Theorem 5.1 its generic ranks in cohomology are $1,0$, so it has the shape
$$
 C:\ \Lambda^{n+1}\xrightarrow{B}\Lambda^n .
$$
In this model the vector of signed maximal minors of $B$ is the canonical image of a basis of $\det^{-1} C$ in the generic kernel. This follows by contracting the basis of $\bigwedge^{n+1}\Lambda^{n+1}$ with the $n$ rows of $B$. Consequently the actual vector representing $\mathbf z$ equals this vector times a unit, also inside the integral free first term. This argument retains the entire presentation even if the degree-two cohomology has support of codimension two.

## An integral local row and its residual kernel

Over $K_p$ both $H^0(K_p,\bar T)$ and $H^0(K_p,\bar T^\vee(1))$ vanish by fundamental tame inertia. Local duality kills $H^2(K_p,\bar T)$. The same minimal-complex argument shows that local Iwasawa cohomology is a free module in degree one; its reductions to $T$ and $\bar T$ give the ordinary local cohomology. In particular the map to $H^1(K_p,T)$ is onto. Via Kummer it is the module of norm-compatible local units twisted by $T_0^{-1}$ and taking $\Delta$ invariants. The valuation summand has trivial tame character and contributes nothing. This identification and its rank two are also given in [Burungale–Kobayashi–Ota, §§2.1–2.2](https://doi.org/10.1017/S147474802300021X).

Fix a compatible Lubin–Tate generator. Write $g_u=D\log\operatorname{Col}(u)$ for the integral invariant logarithmic derivative of a local norm-compatible unit, extended $\mathcal O$-linearly on the tensor with a fixed dual generator. Put
$$
 \Theta(u)z=\frac1M\sum_t g_u([t]y)-g_u(0).
$$
The right side belongs to the maximal ideal of the $\mu_M$-fixed wild field. That ideal is freely generated over $R$ by $z$. Indeed $z(z-p)^M=p$, so its trace is $Mp$, nonzero in the ideal modulo $p$ times the ideal. The socle of $k[(k,+)]$ is the norm element and every nonzero ideal contains it. This proves injectivity of the reduced basis map, hence bijectivity by dimensions and Nakayama. For a wild automorphism $b$, the Coleman series is composed with $[\rho(b)]$; invariant differentiation multiplies by $\rho(b)$. The twist by $T_0^{-1}$ cancels that scalar, also in the subtracted constant. Thus $\Theta$ is a bounded $\Lambda\to R$ linear row with the actual group action. No division by a character Gauss sum is involved.

For every such $u$,
$$
 \Theta(u)\bmod\mathfrak n=g_u(0)\bmod p .                                   \tag{3}
$$
In fact the Coleman norm identity, differentiated at zero, gives $\sum_{S\in E[p]}g_u(S)=-p g_u(0)$. If $g_u(Y)=\sum c_mY^m$, all nonzero $p$-points satisfy $Y^M=p$, hence $qg_u(0)+M\sum_{\ell\ge1}c_{\ell M}p^\ell=-p g_u(0)$. It follows that $c_M\equiv g_u(0)\bmod p$. On the other hand $[d]z\equiv z\bmod z^2$ and the coefficient of $z$ in $\Theta(u)z$ reduces to $c_M$. This proves (3).

The integral row (3) annihilates the residual local finite condition. For precision, [Schneider–Venjakob, Corollary 8.7 in this preprint, the special case of Kato's reciprocity law](https://warwick.ac.uk/fac/sci/maths/people/staff/david_loeffler/jhc70/schneidervenjakob.pdf) gives at $r=1$
$$
 \exp^*(\mathrm{cores}(u\otimes\eta^{-1}))=(1+1/p)g_u(0)d_1
$$
with the compatible de Rham basis $d_1$ (a simultaneous sign choice has no effect on the kernel). Each residual Kummer class of a point lifts to an integral local Kummer class in $H^1(K_p,T)$ and then to local Iwasawa cohomology by the surjectivity above. Its dual exponential vanishes in characteristic zero. Thus $g_u(0)=0$ for this lift. Any other lift of the same residual class differs by $\mathfrak m$ times the local free module and gives the same reduced row. In particular the factor $1+1/p$ is retained; no claim of its integrality is required.

Compose localization with $\Theta$. Since the target local complex is free and concentrated in degree one, the derived localization can be represented by a row map on the global first free term. Adjoin the resulting row over $R$ beneath $B_R$. The determinant of this $(n+1)$-square matrix is $\Theta(\mathrm{loc}\,\mathbf z)$ up to a unit by expansion along the last row. Its residual kernel contains the full usual Selmer group over $K$ with coefficients $\bar T$: the use of derived base change identifies $\ker(\bar B)$ with the full residual global $H^1(K,\bar T)$ with the stated ramification conditions. There is no requirement that a residual global class lift to $H^1(C)$. In particular, classes meeting a nonzero $\operatorname{Tor}$ term from $H^2(C)$ in an underived specialization are retained in $\ker(\bar B)$. Their local Kummer restriction is sufficient for the appended row to vanish. Its $k$-dimension is $s$. Indeed quadratic restriction splits the rational Selmer groups of $E$ and $E^{(-7)}$ over $\mathbf F_p$; multiplication by $\sqrt{-7}$ gives their rational $7$-isogeny. Passing to the CM coefficient line, or its conjugate, divides this $\mathbf F_p$ dimension $2s$ by two. Over the local ring $R$ remove any unit pivot by elementary operations until all entries in the remaining block belong to $\mathfrak n$. That block has size at least $s$. Hence the determinant belongs to $\mathfrak n^s$.

## Recovering the original marked function

This determinant uses the $5$-smoothed norm, so its identification with the stated unsmoothed $\Phi$ matters. At every $p^n$-layer one takes the same trace as in Johnson-Leung–Kings Definition 3.5 and Lemma 3.7. On passing first to $K(E[p^n])$ the tame conductor marks in that norm are the $\varepsilon(v)=+1$ labels, where $\varepsilon$ is the fixed primitive quadratic old character of $E$. Indeed a unit $v\bmod\mathfrak f$ acts on the old mark as $\varepsilon(v)v$ when its action on the $p^n$-point is fixed, and the CRT allows every $v$; passing from generators to ideals divides by the old $\{\pm1\}$. Pairing the two signs of the variable $P$ in the odd tame component converts twice this norm to the signed product over every old mark. This is exactly the finite-level norm argument in [the original source](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md); it works for each $n$, since only CRT coprimality was used. Starting with $\Omega/(\mathfrak f p^n)$ using a fixed generator of $\mathfrak f$, the simultaneous negation $(-1)^n$ does not change Kato's even theta. It makes the $p$-point compatible under $[-p]$. The old unit factor $(-p)^{-n}$ fixes the signed family since $\varepsilon(-p)=1$. The fixed $p$-unit factor $\mathfrak f^{-1}$ in the new $p$-mark is just a change of compatible generator. More explicitly the relative old ray group has size $|(\mathcal O_K/\mathfrak f)^\times|/2$; each positive sign appears once after dividing by $\{\pm1\}$. Passing from that norm to the trace tensored with the finite inverse tame character is $M$ times the idempotent $e_{\omega(\rho)}$, by Johnson-Leung–Kings Lemma 3.7. This factor is a unit. Their Definition 3.5 writes a product of moduli, and can therefore use an additional $p$-power when the character conductor already contains $p$. The norm from that higher ray stage to the desired stage returns the lower elliptic unit exactly by their Proposition 3.3(2) at a prime already dividing the modulus. Each old prime of $\mathfrak f$ occurs in the actual tame character conductor since its nontrivial sign survives modulo odd $p$. Thus no omitted imprimitive Euler factor is being assumed invertible.

One can also see the smoothing action before taking any logarithms. Kato's theta has divisor $25[O]-[E[5]]$. For the product $\prod_v\theta(P+T_v)^{\varepsilon(v)}$ the divisor is
$$
 -25\,\mathrm{div}(\Phi(P))-\mathrm{div}(\Phi([5]P)),
$$
because $\varepsilon(-1)=\varepsilon(5)=-1$. Its constant at $P=O$ is one by pairing the opposite old marks and the evenness of theta. Using the inverse theta or the opposite old-mark convention reverses both signs. The original unsmoothed units themselves are norm compatible: $\prod_{S\in E[p]}\Phi(P+S)=\Phi([-p]P)$ by equality of the divisors using $\varepsilon(-p)=1$, and equality at $O$ by $\Phi(-S)=\Phi(S)^{-1}$. All these identities are identities of functions. They therefore identify the local Coleman series in the determinant as well as their torsion values. In the twisted local row, $D\log(\Phi([5]P))=5(D\log\Phi)([5]P)$. Thus the smoothing acts on the normalized $R$ output by $\pm(25+5[\langle5\rangle])/2$, up to the fixed generator translation and a unit basis factor. Its residue is $\pm15$, nonzero. The combined equality proves (1) for precisely $A$ defined above. Replacing this $g$ by a completed-zeta divisor sum changes at most a common sign and an additive constant; the latter is removed in $H$.

Finally the $(i+j)$-degree polynomial $d\mapsto d^i(d^p)^j$ on the two-dimensional additive group has zero mixed finite differences of every larger total order; this proves (2). Write $h_\ell=[Y^{\ell M}]g(Y)\bmod p$. For $\ell\le p$, the local law gives $[d]z=z/(1-dz)\bmod z^{p+1}$, as in [the full normal-basis expansion](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md). Thus $h_\ell=0$ for $1\le\ell\le\min(s,p)$. For instance $h_{4,+}\ne0$ or $h_{5,-}\ne0$ suffices separately for finiteness of the corresponding entire usual primary group. The two-variable minors are over $(p,I)$; the pure inclusion in $I^s$ stated in (1) is after reduction modulo $p$. A comparison of these original wild moments with the nonzero third and fourth derivatives *in the curve parameter* from [the fixed contact computation](2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md) remains to be proved. No infinitude claim follows here.


## Pure two-variable augmentation at the actual infinite Selmer corank

Let $\mathfrak a=\ker(\Lambda\to\mathcal O)$ and let $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$. This $r$ counts the divisible part of the usual $\Sha$ together with the rational rank. Localize the complete free complex at $\mathfrak a$; its residue field is $K_p$. Derived specialization gives the usual global $V=T[1/p]$ cohomology, with the stated tame conditions. The same restriction and isogeny splitting identifies the $K_p$ dimension of its usual finite Selmer group with $r$. At $p$ the local finite subspace has $K_p$ dimension one, by the local point logarithm and the lattice identification above. Thus the kernel of localization of the finite Selmer group at $p$ has dimension at least $r-1$. Poitou–Tate gives the same lower bound for $\dim_{K_p} H^2(C\otimes_\Lambda^{\mathbf L}K_p)$: use the strict Selmer subspace for $V^\vee(1)$, whose usual rank is again $r$ by coefficient conjugation. Its classes vanish also at the bad places by the local vanishing already checked. Global duality identifies the kernel of localization on $H^2$ with the dual of the strict kernel on $H^1$ for this dual representation (over the chosen set of places). In the matrix $B$, the same lower bound applies to the residual cokernel at $\mathfrak a$. The signed minors and hence the localized elliptic unit vector have coefficients in $\mathfrak a^{r-1}\Lambda_{\mathfrak a}$ if $r\ge1$. In fact
$$
  \mathfrak a^j\Lambda_{\mathfrak a}\cap\Lambda=\mathfrak a^j.
$$
Indeed write the two power-series variables as $X,Y$. Multiplication modulo $(X,Y)^j$ by any element with nonzero augmentation is injective, by its nonzero diagonal in the total-degree filtration of the finite free $\mathcal O$-module. Applying this entrywise and then localizing the cochain at $p$ gives the integral two-variable inclusion
$$
 \mathrm{loc}_p(\mathbf z)\in\mathfrak a^{r-1}H^1_{\rm Iw}(K_p,T).
 \tag{4}
$$
Here the local module is free over $\Lambda$. This proof does not divide an elliptic unit in global $H^1$ by an augmentation generator.

There is an exact refinement of (3), at all $p$-adic precisions. The sum of $g_u$ over all primitive $p^2$-points is $(p^2+p)g_u(0)$, by subtracting the once-differentiated $[-p]$-norm from the twice-iterated one. There are $q$ wild conjugates of the tame average, and $\mathrm{Tr}(z)=Mp$. Hence
$$
 \operatorname{aug}\Theta(u)
   =\frac{(p^2+p)/M-q}{Mp}\,g_u(0)
   =\frac{1+2p-p^3}{(p^2-1)^2}\,g_u(0).                              \tag{5}
$$
In particular this is an exact unit multiple of $g_u(0)$, including its sign for the stated trace convention.

Lift the row $\Theta$ from $R$ to a row $\widetilde\Theta$ over $\Lambda$, by lifting its two entries in any local basis. Every such lift specializes at augmentation to exactly (5), because the augmentation of $\Lambda$ factors through $R$. At the residue field of $\Lambda_{\mathfrak a}$ the kernel of the augmented square matrix therefore contains the entire finite Selmer group of dimension $r$, by the characteristic-zero dual exponential. Pivot removal as above, followed by contraction of $\mathfrak a^r\Lambda_{\mathfrak a}$, proves
$$
 \widetilde\Theta(\mathrm{loc}_p\mathbf z)\in\mathfrak a^r,\qquad
 A\in(\ker(R\to\mathcal O))^r.                                          \tag{6}
$$
More generally the first inclusion holds for every integral $\Lambda$-linear functional on the local module whose exact augmentation kills $H^1_f(K_p,V)$. This yields vanishing of the full characteristic-zero Taylor jets below $r$ in both variables for these bounded functions. One must use $r$ in this assertion; finite residual Sha can increase $s$ without increasing $r$. At the *first finite wild layer* one even has $A\in I_R^s$ for every $s$, where $I_R=\ker(R\to\mathcal O)$. Here $\operatorname{aug}A=0$ exactly by (5) and the original characteristic-zero zero $g(0)=0$. For any generator $T=[d]-1$ the order-$p$ binomial relation is $pT\cdot v=-T^p$ with $v\equiv1\bmod I_R$ a unit of $R$. Hence $pI_R\subset I_R^p$, and $p^aI_R^b\subset I_R^{b+a(p-1)}$ for $b\ge1$. Expand (1) by binomial ideals. All terms with $b\ge1$ belong to $I_R^s$; the term $p^s c$ with $b=0$ must have $\operatorname{aug}c=0$ and belongs there too. This finite quotient argument does not replace $r$ by $s$ in the characteristic-zero two-variable statements before taking the quotient.


## A specified analytic character and its original local function

There is a canonical analytic row, over $\mathbf C_p$ after choosing the Lubin–Tate Fourier period $\Omega_p$. It does not require choosing $\widetilde\Theta$. Use [Schneider–Teitelbaum, $p$-adic Fourier theory, Theorems 2.3 and 3.6](https://ems.press/content/serial-article-files/25890). To the rigid function $g_u(Y)$ on the open unit disk attach its locally $K_p$-analytic distribution $\nu_{g_u}$ on $\mathcal O$. For one variable $s'$ in the closed unit disk put
$$
 \mathcal M(u;s')=\int_{\mathcal O^\times}
        \langle x\rangle^{s'}\,d\nu_{g_u}(x),\qquad
 \langle x\rangle=x/\omega(x).
$$
The expression is analytic on a neighborhood of that disk. On each of the finitely many unit residue disks the logarithm is divisible by $p$ in the unit disk analytic norm. The exponential series therefore converges as a series of locally analytic test functions for $|s'|<p^{1-1/(p-1)}$, on every strictly smaller closed disk. Applying the distribution gives the claimed analytic function. Coleman interpolation is continuous in the inverse-limit topology: evaluation of integral norm-fixed series is continuous from the compact coefficient space to the Hausdorff inverse limit of units, and the Coleman bijection gives a homeomorphism (one may take principal units before the scalar extension). Coefficient convergence of integral series gives uniform convergence on every closed subdisk of the open source disk; the Fourier isomorphism identifies this with the distribution topology. In particular the group action and the following calculation extend continuously from finite group-ring combinations. Equivalently use the universal Kummer pairing and the two local free generators.

Dilation $Y\mapsto[\rho(b)]Y$ corresponds to pushing the distribution forward by $x\mapsto\rho(b)x$. After cancellation of the derivative scalar by the Tate twist, $\mathcal M$ is a row over the map $\gamma\mapsto\langle\rho(\gamma)\rangle^{s'}$ on $\Lambda$. In a rational basis of principal-unit logarithms with one real and one trace-zero direction this map has nonzero derivative on both basis vectors; it is the $K_p$-linear logarithm of $\rho$, as opposed to its trace or its trace-zero projection alone. The two groups $\operatorname{Gal}(K_\infty/K)$ and $\operatorname{Gal}(K_{p,\infty}/K_p)$ were identified above.

The Fourier average of the $q$ characters parameterized by $E[p]$ is $\mathbf 1_{p\mathcal O}$. Thus
$$
 \mathcal M(u;0)=g_u(0)-q^{-1}\sum_{S\in E[p]}g_u(S)
                =(1+1/p)g_u(0).
$$
Append this explicit analytic row to $B$ after the indicated map to $\mathbf C_p[[s']]$. At $s'=0$ the residual kernel contains the finite Selmer group with characteristic-zero coefficients, by the same exact reciprocity law. The signed-minors formula and elimination give $\operatorname{ord}_{s'=0}\mathcal M(\mathrm{loc}\,\mathbf z;s')\ge r$. The $5$-smoothing has factor $\pm(25+5\langle5\rangle^{s'})/2$ up to an invertible generator change, hence the same order holds for the *original* distribution associated to $g=D\log\Phi$. Its tame average gives exactly the same function, since the test functions are invariant under $\mu_M$. In particular the original integrals of $\mathbf 1_{\mathcal O^\times}\log(\langle x\rangle)^j$ vanish in characteristic zero for $0\le j<r$.

This function is nonzero for each of the primes in the theorem. In fact, for every positive multiple $m$ of $M$, differentiation of the Fourier character at zero gives the exact value
$$
 \mathcal M(g;m)=
 \left(1-\frac{(-p)^{m+1}}q\right)\Omega_p^{-m}(D^m g)(0).
$$
Here $\mathcal M(g;m)$ denotes the integral defined from the original $g$. On units its test function is $x^m$; for the omitted residue disk use the finite Fourier average above with the same moment inserted, and differentiate the once-iterated Coleman norm identity $m$ times. In the complex uniformization $g$ is, up to sign and a constant, the signed sum of completed Weierstrass zeta functions at the original conductor shifts. Its $m$-th derivative at zero for $m\ge2$ is up to fixed nonzero period and factorial factors the absolutely convergent lattice sum of $\varepsilon(v)/v^{m+1}$ over primitive residue classes. Since the finite character is quadratic, $m$ is even, and the ideal character is the original one, this is a nonzero scalar times $L(\bar\psi^{m+1},m+1)$. Its Euler product converges absolutely and is nonzero for $(m+1)/2>1$ in unitary normalization. Thus the analytic order is finite at every such $p$. No uniform upper bound separating it from $4$ or $5$ follows from these positive-weight values.
# The infinite place in the original Cartan determinant, and prime support of ring class polynomial values

Let $E/\mathbf Q$ be non-CM, $J=j(E)=A/B$ written in lowest terms with $B>0$, and $H=\log\max(|A|,B)$. Use one actual $N=p^a$, $p>37$, for which the original representation on $E[N]$ lies in the normalizer of the unramified nonsplit Cartan. A bound for every such $N$ bounds the full product of levels by an effective lcm. It is not necessary to identify the quadratic Cartan quotient.

Fix an imaginary quadratic order $\mathcal O$ of discriminant $D$, an integral basis $1,\alpha$ for it and a complex singular modulus $j_*$ of that order. Write $m=\deg\alpha=\mathrm N(\alpha)$, $s=\operatorname{Tr}\alpha$ and set $w=3,2,1$ as $j_*$ is $0,1728$, or neither. Put $c=w\,2\sqrt{2m}/9$. With an effective error tending to zero as $N\to\infty$ uniformly in $E$ for each fixed order and basis, we prove
$$
 \log^+{1\over|J-j_*|}\le [c(1+1/p)+o(1)]H.                       \tag{1}
$$
This estimate concerns the usual complex absolute value; it is vacuous up to a bounded term for nonreal $j_*$. The proof uses the complex deformation of the full marked evaluation determinant. Bounds for its individual archimedean rows alone do not give the small factor in (1).

Here and below a primitive basis generator is nonscalar on $C[p]$ for *every* prime $p$, where $C/\mathbf C$ has endomorphism ring $\mathcal O$. Otherwise $(\alpha-u)$ kills $C[p]$ for an integer $u$, factors through $[p]$, and $(\alpha-u)/p$ belongs to the geometric endomorphism ring. Its $\alpha$-coordinate in the basis $1,\alpha$ is $1/p$, a contradiction. Thus discriminant primes can also be used, although the residual matrix there has a repeated eigenvalue. The characteristic polynomial is always $T^2-sT+m$ and $s^2<4m$. We use nonscalarity, with no separability assumption on this polynomial.

There are consequences for rational approximation to the ten rational invariants of discriminants $-3,-4,-7,-8,-11,-12,-16,-19,-27,-28$, and for numerator values at higher-degree singular moduli. Let $H_D(X)$ be the monic integral ring class polynomial, $d_D=\deg H_D=h(\mathcal O)$, and
$$
                        F_D(A,B)=B^{d_D}H_D(A/B).
$$
The integer is nonzero. For $t\ge0$ remove from $|F_D(A,B)|$ its $t$ largest full prime powers $q^{v_q(F_D(A,B))}$, counting distinct primes and deleting all if there are fewer than $t$. Call the remaining positive integer $R_t$. For each fixed $D,\alpha,t$,
$$
   \log R_t\ \ge\
   [d_D-(t+1)c(1+1/p)-o(1)]\,H.                                      \tag{2}
$$
This uses the single-prime finite-place determinant in addition to (1). It holds for every rational $J$ in the original problem, with simultaneous arbitrary numerator and denominator and including $q=2,3,p$. Numerical cases and the construction of an order giving a positive coefficient for *each* prescribed $t$ are below.

## 1. The global graph budget and the marked analytic deformation

We recall the geometric result used here, with notation chosen to keep the source rank separate from the ring class degree. On $E^2$ use $L_0=mD_1+D_2$ where $D_1=\{0\}\times E$ and $D_2=E\times\{0\}$. For a matrix $\gamma$ on $E[N]$ of trace $s$, determinant $m$, and nonscalar reduction, use jets of total order less than $k$ at the $N^2$ points of its graph. For even $d<k(N/\sqrt{2m}-2)$ restriction of $dL_0$ has full source rank $n=md^2$. Indeed the graph quotient pulls a nonzero effective curve back to an integral symmetric matrix $N(\begin{smallmatrix}x&y\\y&z\end{smallmatrix})$; the theta commutator gives $N\mid x+sy+mz$. Matrix positivity and $|s|<2\sqrt m$ force $x+mz\gg_m N$. The multiplicity and projection computation giving the stated bound is §1 of [the single-prime CM contact theorem](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md).

Over a Galois number field $K$ carrying the marks, take the marked Moret–Bailly model and the complete integral monomial jet flag. The first nonzero Plücker grade gives one nonzero map between determinant lines for this $\gamma$, denoted by $s_\gamma$. The normalized degree of its line, divided by $n$, is at most
$$
 \left(1+{N^2\Sigma_k\over md^2}\right)h_F^+(E)+O_m(\log(2+d)),
 \quad \Sigma_k={k(k^2-1)\over3},\quad h_F^+(E)\le H/12+O(1).
 \tag{3}
$$
All its finite valuations are nonnegative, by integral jet restriction. The degree follows from the source slope $-h_F(E)+\tfrac14\log(md^2/(2\pi)^2)$, torsion-fibre degree zero and order sum at most $N^2\Sigma_k$ in the selected grade. At any complex embedding its normalized logarithmic norm is at most $O_{k,m}(\log(2N)+\log(2+H))$ by a Gaussian-frame jet estimate on the complex torus. These are the integral flags and archimedean *upper* bounds of [Higher-order contact masses at every original Cartan depth](R2119-higher-order-contact-masses-at-every-original-cartan-depth-and-cubic-scale-prime-families.md), and the anisotropic variant in §2 of the cited single-prime source. We will replace this upper bound by a strictly smaller one at matching embeddings. The underlying determinant uses the same global Plücker index at every place for each global graph.

Fix $\tau_*$ in the upper half-plane representing $j_*$. Choose a fixed closed disk $|\tau-\tau_*|\le R$ inside the upper half-plane. It may be shrunk so that $j(\tau)-j_*$ has its only zero there at $\tau_*$ of order $w$, and its quotient by $(\tau-\tau_*)^w$ is bounded above and below by positive constants in absolute value. The ramification order is the stabilizer order in the projective full modular group; $j$ is a coordinate on the coarse modular curve (Milne, *Modular Functions and Modular Forms*, §§2.2, 4, especially Prop. 4.3). The disk and bounds are effective for the fixed CM lattice, for instance from the convergent Eisenstein series followed by a strict tail estimate on a sufficiently small rational-radius circle. For all $J$ sufficiently close to $j_*$ there is a representative $\tau$ within the disk of half that radius, by the local inverse theorem applied to a holomorphic $w$th root after removing the zero. We have
$$
          \log {R\over|\tau-\tau_*|}
             ={1\over w}\log {1\over|J-j_*|}+O_D(1).
 \tag{4}
$$
The complement of this neighborhood has bounded contribution to (1).

On the family $E_\tau=\mathbf C/(\mathbf Z+\tau\mathbf Z)$ all $N$-torsion sections have flat labels $(a,b)$ at $a+b\tau$, with $a,b\in N^{-1}\mathbf Z/\mathbf Z$. Multiplication by $\alpha$ on the fibre at $\tau_*$ gives an integral homology matrix with trace $s$ and determinant $m$. Keep its action on these labels, modulo $N$, at the nearby actual $\tau$. This defines a single genuine abstract torsion matrix $\gamma_0$ on $E[N](\mathbf C)$ via a complex isomorphism of the original curve to $E_\tau$. It need not act analytically as an endomorphism on $E_\tau$. Its graph, and likewise that of $s-\gamma_0$, is the deformation by flat labels of a graph of a true endomorphism on the central fibre.

At the one archimedean place of $\mathbf Q$, all embeddings of $K$ give the same original complex curve. The conjugates of $\{\gamma_0,s-\gamma_0\}$ are contained in an orbit of size at most $N(1+1/p)$ of unordered pairs. Here is the group calculation, valid irrespective of $p\mid D$. In the quadratic unramified ring $S$ modulo $N$, write a trace-zero matrix $2\gamma_0-s=A+B\sigma$ with $\sigma$ conjugation, $\bar A=-A$. All matrices have this expression by evaluation on $1$ and a trace-zero unit $\xi$ and the invertibility of $2\xi$. If $B=0$, $\sigma$ sends the trace-zero matrix to its negative. If $B=p^j b$ with $b$ a unit, conjugation by $\xi b\,\sigma$ has the same effect, since $(\xi b)/\overline{\xi b}$ times $\bar B$ is $-B$. Thus the stabilizer of the pair in the normalizer contains the scalars and an outer element. The projective normalizer has order $2N(1+1/p)$, giving the claim. Select one matrix in each pair. For each embedding at least one selected matrix maps to $\gamma_0$ or $s-\gamma_0$, so it matches the marked deformation just constructed. This argument does not require that the local Cartan contain the CM endomorphism or that its orbit be independent of $E$.

## 2. Vanishing of every analytic minor at the CM fibre

For the fixed labels form the analytic restriction map of sections of $dL_0$ to the jets of total order $<k$. At $\tau=\tau_*$ let $Z$ be the graph of the chosen endomorphism of degree $m$ (either CM conjugate). Use the surface family completed along the parameter $T=\tau-\tau_*$. This is a smooth proper abelian scheme over $\mathbf C[[T]]$: it is given by the Weierstrass family with coefficients the convergent Eisenstein series and nonzero central discriminant. The marked sections are given by the flat analytic labels, or their Taylor expansions in that model. The formal source is free of rank $n$ and commutes with reduction: the line is relatively ample and has $H^1=0$ on the central abelian surface. This is also obtained by lifting each central basis through the successive thickenings. The analytic and formal section and jet maps agree under completion, by proper cohomology and base change, or using the theta basis below (the holomorphic theta sections are a basis already on the central fibre and hence after completion).

The inverse image of the central graph has ideal $I=(T,f)$ locally along $Z$ in the full family, where $\bar f$ cuts out the smooth Cartier graph. For an integer $0\le j<d/2$ the central line $dL_0-jZ$ has positive square $2m(d^2-2dj)$ and positive intersection with $L_0$, hence is ample: all effective curves on abelian surfaces have nonnegative square, and the Hodge index theorem gives positive intersection with every such curve. Its first cohomology vanishes and it has $m(d^2-2dj)$ sections. The restriction of $I^j(dL_0)$ maps onto these sections. To verify lifting, filter by $(I^j:T^v)$ for $0\le v\le j$, whose image modulo $T$ cuts out $(j-v)Z$ and whose kernel under reduction is $T(I^j:T^{v+1})$ before the last step. These formulas follow directly from $(T,f)$ and regularity of $\bar f$. Descending from the whole line at $v=j$, the first cohomology vanishings give the surjection. The reductions in the full source thus have dimension $m(d^2-2dj)$.

At every marked section $P$, its specialization lies on $Z$, so $I\subset(T)+I_P$. In its jets modulo $I_P^k$, the sections just lifted have coefficients divisible by $T^{j-k+1}$ if $j\ge k$. In Smith coordinates for the formal restriction map, the reduction in the source of vectors with $T^u$-divisible image is contained in the span of the coordinates whose exponents are at least $u$. This gives, by summing the distinct thresholds $j-k+1$, the order bound on **every** maximal minor
$$
     M\ \ge\ m H_k(d),\qquad
     H_k(d)=\sum_{k\le j<d/2}(d^2-2dj)
           =d(d/2-k)(d/2-k+1).
 \tag{5}
$$
An identically vanishing minor satisfies this as well. Full rank at the actual non-CM fibre and analytic continuation give generic full rank on the disk for the chosen graph. All assertions hold after any analytic change of source basis or any regular Taylor splitting of the target. In particular (5) applies to the analytic determinant for the actual first nonzero Plücker index, with no requirement that this index remain the first one on neighboring fibres.

## 3. A holomorphic normalization whose supremum is polynomial per row

The order (5) has to be compared with the value of the arithmetic map at the actual complex embedding. We record the normalization explicitly; using an unspecified change between theta bases on different tori can cost an exponential in the polarization.

For a positive even degree $D'$ on $E_\tau$, use the theta line with automorphy factors $1$ and $\exp(-\pi iD'\tau-2\pi iD'z)$ for $1,\tau$. A basis of its sections is
$$
 \Theta_j(z,\tau)=\sum_{n\in\mathbf Z}
  \exp\{\pi iD'(n+j/D')^2\tau+2\pi iD'(n+j/D')z\},
 \quad 0\le j<D'.
$$
The series converge uniformly on compact subsets; translation gives the factors and the disjoint real Fourier modes give independence. Riemann–Roch gives the dimension $D'$. This theta line represents $\mathcal O(D'[0])$: the degree-one theta section vanishes at $(1+\tau)/2$ by pairing terms and has no other zero since its degree is one; this two-torsion point multiplied by even $D'$ is zero in the group. Over the disk the relative class agrees with the required class up to a line from the base, trivial there. Equivalently one may use the theta line throughout the disk: the central ampleness, ranks and graphs in (5) depend on the stated fibre line. On the actual fibre any constant rescaling of its metric cancels between $\det V$ and the $n$ target fibre factors. A section $f(z)$ in this frame has norm $|f(z)|\exp(-\pi D'(\operatorname{Im}z)^2/y)$, $y=\operatorname{Im}\tau$; this is the invariant-curvature metric. Integrating with probability Haar measure on $z=x+t\tau,\ 0\le x,t<1$, the theta basis is orthogonal and
$$
            \|\Theta_j\|_2^2=(2D'y)^{-1/2}.
$$
In fact the $x$ integral kills unequal frequencies, and the remaining translated intervals in the Gaussian $\exp(-2\pi D'y(n+j/D'+t)^2)$ tile the real line. Take the product basis for degrees $md,d$ in the two factors.

For each flat torsion label choose $0\le a,b<1$ with point $z_P=a+b\tau$. Use the following holomorphic coefficient frame around the point, with local coordinate $z=z_P+v$:
$$
     f\ \longmapsto\
     \exp(\pi iD'b^2\tau+2\pi iD'bv)\, f(a+b\tau+v,\tau).
 \tag{6}
$$
The absolute value of this function times $\exp(-\pi D'(\operatorname{Im}v)^2/y)$ equals the actual metric norm at $z_P+v$. It gives a unit-norm frame at $v=0$ and removes the potentially order-$d$ linear and constant changes in the logarithm of the metric when varying $\tau$. Use products of these formulas at pairs of labels. The order-$i$ Taylor coefficients are holomorphic in $\tau$ without factorial derivatives; their monomials split the same integral jet order flag after complexification, with normalized Hodge norm $(c_F y)^{i/2}$ for a unit-frame monomial. Indeed the factor coordinates always span the two prescribed invariant cotangents, while changing a fiber frame equal to a unit at the origin only changes higher terms triangularly.

On the fixed closed disk $y$ stays between two positive constants. The shortest period is bounded below there. Around any marked pair use two disks of radius $\epsilon_0/\sqrt{d}$ in the $v$ coordinates, choosing $\epsilon_0>0$ depending only on $m,\tau_*,R$ so each embeds. The product metric factor left after (6) is bounded below by an absolute positive constant depending on this fixed data. Integrating the square of the Taylor series in these disks with Haar density $1/y^2$, orthogonality of the circular monomials shows each Taylor coefficient of order $i<k$ has absolute value
$$
             \ll_{k,m,\tau_*} (1+d)^{(i+2)/2}\|f\|_2.
$$
No disjointness between disks at different points is used. In particular every entry in the selected square evaluation matrix in the holomorphic product-theta basis is bounded by a fixed power of $2+d$, uniformly on the fixed $\tau$ disk, on all labels, and on all jet index sets. Hadamard bounds any such analytic determinant $\mathcal D(\tau)$ on its circle by $\exp(O_{k,m,\tau_*}(n\log(2+d)))$ (also $\log n=O_m(\log(2+d))$). Its vanishing to order at least $mH_k(d)$ at the centre by (5) and the maximum principle for $\mathcal D(T)/T^{mH_k(d)}$ now give
$$
 {1\over n}\log|\mathcal D(\tau)|
 \le O_{k,m,\tau_*}(\log(2+d))
       -{H_k(d)\over d^2}\log{R\over|\tau-\tau_*|}.                    \tag{7}
$$
At the actual fibre its value for the arithmetically selected index computes $s_\gamma$ in these frames. More precisely earlier Plücker coordinates vanish there for the fixed global flag, so any adapted Taylor splitting gives this same projection to its graded tensor line. Each product-theta basis element has $L^2$ norm $(4md^2y^2)^{-1/4}$, and the Hodge factors in the target contribute powers $(c_F y)^{i/2}$ with $i<k$. Thus changing (7) to $\log\|s_\gamma\|_\sigma/n$ costs $O_{k,m,\tau_*}(\log(2+d))$. The estimate retains the full second term. A different scaling of a fibre metric in a comparison with the arithmetic model changes each input and output by the same scalar, leaving this determinant norm unchanged.

## 4. Summing the archimedean savings

Take the orbit representatives in §1. For each embedding choose one representative matching $\gamma_0$ or its CM conjugate; their total normalized archimedean embedding weight is one, counting conjugate complex embeddings with the standard weights. For a matching representative use (4) and (7); for the other embeddings use the upper bound following (3). The normalized degree formula for the nonzero section $s_\gamma$ is its positive finite divisor minus its archimedean logarithmic norm. Discard its nonnegative finite divisor, then sum over these representatives. If $J$ lies in the prescribed neighborhood this gives
$$
 {H_k(d)\over d^2}\left({1\over w}\log {1\over|J-j_*|}-O_D(1)\right)
 \le N(1+1/p)
 \left[\left(1+{N^2\Sigma_k\over md^2}\right)
       \bigl(H/12+O(1)\bigr)+O_{k,m,D}(\log(2N)+\log(2+H))\right].
 \tag{8}
$$
The additive fixed constant in the left parenthesis occurs once, even when the orbit is large: only one assigned matching representative per embedding is needed. Off this neighborhood (1) follows from boundedness of the left side and $N\ll1+H$.

For fixed $k$ take $d=2\lfloor\lambda kN/2\rfloor$, $0<\lambda<1/\sqrt{2m}$. For large $N$ the required injectivity inequality holds. One has $H_k(d)/d^2=\lambda kN/4+O_k(1)$ and $N^2\Sigma_k/(md^2)=(k^2-1)/(3m\lambda^2k)+O_{k,\lambda,m}(1/N)$. The established original period inequality R1838 over the at-most-quadratic Cartan field gives the effective $N\ll1+H$. Thus the upper coefficient for the logarithm in (8), divided by $H$, is
$$
 w(1+1/p)\left({1\over3\lambda k}+{1-k^{-2}\over9m\lambda^3}\right)+o_{k,\lambda,D}(1).
$$
Choose $\lambda$ sufficiently close below $1/\sqrt{2m}$ and $k$ sufficiently large for the desired margin, and then take $N$ sufficiently large. The error is effective and uniform, since $(1+\log(2+H))/H$ decays once $N\to\infty$. This proves (1).

## 5. Each finite prime in a ring class norm and the combined threshold

We give the finite-place input to (2) explicitly for arbitrary fixed $D$, so that a chosen local root need not be rational. The CM theorem gives distinct algebraic-integer roots $j_i$ of $H_D$, one for each proper ideal class of $\mathcal O$. For any rational prime $q$ dividing $F_D(A,B)$, primitivity and monicity imply $q\nmid B$. In a splitting field completion use $v(q)=1$, and choose $j_i$ maximizing $v(J-j_i)$. The other valuations are nonnegative and are at most $v(j_i-j_l)$ for the corresponding other root $j_l$, by the ultrametric inequality. Consequently
$$
 v_q(F_D(A,B))\log q\le v(J-j_i)\log q+
                  \tfrac12 v_q(|\operatorname{disc}H_D|)\log q .
 \tag{9}
$$
For degree one the latter term is zero. The fixed exceptional terms are effective even when multiple embeddings of roots coalesce at a small prime.

The finite single-prime result has the following precise extension to an algebraic CM reference of this fixed order (also proved in full in [the ring class polynomial finite-place theorem](R2119-prime-power-divisors-of-ring-class-polynomials-on-the-original-invariant.md)). In a finite extension of this completion choose a curve $C$ with invariant $j_i$ and the actual geometric endomorphism $\alpha$. At $q>3$ away from the norms of $6j_i(j_i-1728)$ for nonspecial $j_i$, the short family with $c(x)=x/(x-1728)$ identifies the two curves on good models to normalized depth $v(J-j_i)$ after finite extension; for special $j_i$ the two short coefficient identities in §3 of the single-prime source give depth $v(J-j_i)/w$. At the finitely many problematic places, use that same fixed reference good Weierstrass change on both equations: for nonspecial $j_i$, $c(J)-c(j_i)$ has valuation $v(J-j_i)+v(1728)-2v(j_i-1728)$ once $v(J-j_i)>v(j_i-1728)$. The change then loses at most a fixed effective amount, and a positive remaining thickness makes the varying discriminant a unit. The special cases use the fixed $j_i=0,1728$ curves in the cited source. This proves at least $v(J-j_i)/w-c_q$ thickness with $\sup c_q\log q=O_D(1)$, including at $2,3$.

For $q\ne p$ the resulting torsion isomorphism to this depth uses finite étale specialization. For $q=p$, from common depth $u>2a$ it gives an additive bijection of the generic $p^a$-torsion to depth $u-a$: lift a point by smoothness, correct its $[p^a]$ error of depth $u$ in the formal group, whose linear term is $p^a T$ and whose higher coefficients are integral. The correction is unique in depth $u-a>a$ by Hensel, which also gives additivity and injectivity; equal cardinalities give surjectivity. For $u\le2a$ the lost logarithmic weight is at most $2\log N$. Transporting $\alpha$ through the bijection supplies a matrix of trace $s$, determinant $m$, nonscalar modulo $p$ by the primitive-generator argument, and a true match in the common thickening. Over a common Galois number field, transport of the chosen place by every embedding may change $j_i$ and the reference curve to conjugates. It gives the same depth for $J\in\mathbf Q$, and places the transported matrix in the single orbit of §1, with the same $s,m$ and at most $N(1+1/p)$ unordered pairs. Further finite local extensions for good models scale the Smith valuations with the ramification degree. The local colon and anisotropic determinant estimates (6)–(12) of the single-prime source thus give
$$
        v_q(F_D(A,B))\log q\le[c(1+1/p)+o_D(1)]\,H                      \tag{10}
$$
uniformly for the *individual* prime $q$. Formula (9) costs only a fixed constant. Neither $q$ nor the maximizing local root stays fixed as $E$ varies. This proof invokes no companion comparison and does not require $p\nmid D$.

At the complex place use the chordal distance with factor for the fixed root absorbed into constants. Directly,
$$
   d_D H-\log |F_D(A,B)|
       =\sum_i-\log {|A-Bj_i|\over\max(|A|,B)}.
$$
When $|J|$ exceeds twice the maximum of $1$ and the $|j_i|$, every summand is bounded. In the remaining compact range the denominator $\max(1,|J|)$ is bounded and the distinct roots admit disjoint fixed disks. Only one summand can be unbounded above, and (1) applies to it, with the others bounded. Thus
$$
   d_D H-\log |F_D(A,B)|\le[c(1+1/p)+o_D(1)]\,H+O_D(1).
$$
Remove the $t$ largest full prime-power factors using (10) at each prime. For fixed $t$ the sum of the errors is still effective $o_{D,t}(H)$ as $N\to\infty$. This proves (2). Different local primes and the complex place may use different matrix orbits; (2) explicitly pays for at most $t+1$ budgets.

## 6. Original-curve consequences

* Use the generator $\alpha=(s+\sqrt D)/2$ of each indicated CM order, with $s=1$ for odd $D$ and zero for even $D$ (for $-3$ one may equivalently choose the other primitive sixth or third root). For the ten rational invariants listed above the largest $c(1+1/p)$ is at most $(42/41)\,2\sqrt2/3<1$. Therefore for each of the ten families $J=j_*\pm M/B$ with $M$ a **fixed** positive integer and $B$ any coprime positive denominator, the actual levels are effectively bounded in terms of $M$. More generally $\log M\le(1-(42/41)c-\eta)H$ suffices for a fixed margin $\eta>0$, by (2) with $d_D=1,t=0$. In particular $J=1/B$ and $1728\pm1/B$ are covered for arbitrary $B$, including arbitrarily many poles.
* For $D=-7,-8$ the rational invariants are $-3375,8000$, the generator has $m=2$ and $w=1$. In each case deleting the largest full prime power of $|A-j_*B|$ leaves logarithm at least $[1-(1+1/p)8/9-o(1)]H$. The coefficient before the error is at least $11/123$. This holds for both fixed shifts of the same $J$ at once. In particular actual levels of **all** $J=j_*\pm q^n/B$, $(B,q)=1$, $q$ any prime, $n\ge1$, are bounded uniformly with no size relation between $q^n$ and $B$. If a shift has numerator 1 the same bound follows by (2) with no removed prime.
* For $D=-15,-20,-24,-32,-35,-36$ the ring class degree is two and the generator norms are respectively $4,5,6,8,9,9$. These class numbers follow directly by enumerating the reduced primitive positive forms with leading coefficient $\le\sqrt{|D|/3}$, or the order class number formula. Here $w=1$ and $(42/41)\,2\sqrt{2m}/9<1$ throughout. Hence all primitive $(A,B)$ for which the fixed binary quadratic $F_D(A,B)$ has absolute value one or a prime power have uniformly bounded actual levels. This permits unbounded units in the real quadratic field generated by a root; there is no balance condition on the two real conjugate factors.
* At $D=-15$ one can allow **two arbitrary distinct prime factors** of $F_{-15}(A,B)$, with arbitrary exponents and arbitrary real-quadratic units. Here $d_D=2$, $m=4$, and the two finite budgets together with the archimedean budget have coefficient at most $3(42/41)2\sqrt8/9=56\sqrt2/41<2$. Indeed $2^2\cdot41^2-56^2\cdot2=452>0$. Thus (2) with $t=2$ gives a positive multiple of $H$ for the logarithm remaining after removing both prime powers, while that logarithm is zero. The effective level threshold and the bounded-height period estimate give the assertion. This removes the balancing condition for two-prime norms; the earlier balanced three-prime construction remains a different valid family.
* For every given $t\ge0$ there is an effective *single fixed* monic ring class polynomial for which any rational invariant with $\omega(|F_D(A,B)|)\le t$ has bounded actual levels. Indeed take $k=\mathbf Q(i)$, $f>1$ a squarefree product of odd primes $\ell\equiv3\bmod4$, and $\mathcal O=\mathbf Z+f\mathbf Z[i]$, $D=-4f^2$, $\alpha=fi$, $m=f^2$. This order has $w=1$ and
$$
              d_D={f\over2}\prod_{\ell\mid f}(1+1/\ell).
$$
For this formula, extension of proper invertible ideals to $\mathbf Z[i]$ gives the usual order exact sequence with kernel $(\mathbf Z[i]/f)^\times/((\mathbf Z/f)^\times\mathbf Z[i]^\times)$: represent ideal classes by ideals prime to $f$ and use principality in $\mathbf Z[i]$. An extension $\lambda\mathbf Z[i]$ has trivial contracted ideal class precisely when after a Gaussian unit its generator is a rational unit modulo $f$, which gives the stated quotient after clearing a rational denominator prime to $f$. At inert $\ell$ the local quotient has order $\ell+1$; the image of the Gaussian units modulo rational units has order two. This proves the formula. The products over such primes of $1+1/\ell$ are unbounded. For instance as $s\downarrow1$ the difference between the sums of $\ell^{-s}$ on the two odd residue classes stays bounded by the Euler product and $L(1,\chi_{-4})=\pi/4$, while their sum diverges by the pole of $\zeta(s)$; the prime-power errors of order two and higher are bounded. Enumerate successive primes until $d_D>(t+1)(42/41)2\sqrt{2m}/9$. The strict margin in (2) then proves the assertion, including levels at those $p>37$ dividing $f$. More precisely, above an effective level threshold $R_t$ has logarithm at least a computable positive multiple of $H$: at least $t+1$ distinct rational primes divide this same binary-form value with quantitatively large weight outside every set of $t$ primes.

For bounded $H$ in each conclusion the original period estimate already bounds $N$. For families of bounded numerator support, the support restriction is on the explicitly indicated ring class norm at the original rational invariant, with no restriction on $B$ itself. The argument proves no sparsity of those values at unrestricted rational invariants and leaves the full absolute uniformity problem open.


## Sources, independent verification, and the remaining quantifier

The integral determinant and all finite local arguments are the two complete R2119 proofs linked above; the present §§2–4 give the additional analytic vanishing estimate, including a holomorphic theta frame whose metric contributes only logarithmic growth. The same arithmetic first nonzero Plücker coordinate is used at every place. The factor $t+1$ in (2) pays separately for every selected finite prime and the infinite place, so no shared-orbit claim across unrelated primes is used.

For the modular coordinate and order class number formula, see J. S. Milne, [Modular Functions and Modular Forms](https://www.jmilne.org/math/CourseNotes/MF.pdf), Proposition 4.3 and Remark 4.4 (the normalization there is $j=1728J$), and Remark 12.5. The root directly read these sections. The source of 26,983 characters was checked in full independently by the root and global readers; the finite-prime, class-polynomial and consumer sections were also checked by the Kummer reader. The root repeated the Gaussian norm integral, the holomorphic frame identity, the exact coefficient $11/123$, and the strict two-prime $D=-15$ inequality above. The Gaussian order and the real quadratic norm order are not interchangeable.

No bound on the number of prime factors of these class values for unrestricted original invariants is asserted. The general absolute exceptional-prime bound is still unproved here, and these conclusions are registered only with their stated original-input hypotheses.

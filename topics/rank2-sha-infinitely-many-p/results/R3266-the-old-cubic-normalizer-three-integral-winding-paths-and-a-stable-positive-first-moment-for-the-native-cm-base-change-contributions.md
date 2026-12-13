# R3266 — The old cubic normalizer, three integral winding paths and a stable positive first moment for the native CM base-change contributions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-old-cubic-normalizer-three-integral-winding-paths-and-a-stable-positive-first-moment-for-the-native-cm-base-change-contributions.md)。以下保留全部证明正文。

# The old cubic normalizer, three integral winding paths and a stable positive first moment for the native CM base-change contributions

Let $N=\operatorname{cond}(y^2=x^3+225)$, $K=\mathbf Q(\sqrt{-3})$ and $\kappa=\chi_K$. Fix a good prime $t\equiv1\bmod3$ not dividing $N$. Let $M$ be squarefree with all factors inert in $K$ and prime to $Nt$, and put $\Theta=T_t-1-t$. We use the absolute homology cycles
$$
       c=\Theta\{0,\infty\},\qquad
       d=\Theta\big(\{1/3,\infty\}-\{-1/3,\infty\}\big).
$$
The intersection number is the oriented integral intersection on the compact complex modular curve. We orient it so that a real period on the first cycle and a positive imaginary period on the second have positive determinant.

1. For any fixed $D\mid N$, the integer $(c,d)_{X_0(DM)}$ is bounded independently of $M$. Outside a fixed finite set of prime divisors it is **eventually constant on each residue class of $M$ modulo a fixed integer**, with both constants depending only on the fixed data. The same statement holds after any fixed finite list of good Hecke correspondences is inserted on the cycles and the variable level is taken prime to their indices.
2. Summing over **all complex embeddings of all normalized primitive forms of exact level $NM$ and trivial character**, there is a constant $C_N$ independent of the number and sizes of the inert auxiliary primes such that
$$
     0\le \sum_{f\ {\rm native}}\alpha_f\le C_N,\qquad
     \alpha_f=
       \frac{\sqrt3\,(a_t(f)-1-t)^2}{4\pi^2}
       \frac{L(f,1)L(f\otimes\kappa,1)}{\langle f,f\rangle_{NM}}.          \tag{1}
$$
Here $\langle f,f\rangle_{NM}=\int_{\Gamma_0(NM)\backslash\mathfrak H}|f(z)|^2dx\,dy$. In (1) the second $L$-function is understood with its Euler factor at 3 removed if the primitive twist has such a factor. For the marked lifts below it is the native primitive value. The bound is for unnormalized Petersson area. Stable Rankin first moments have a substantial literature, including [Feigon–Whitehouse](https://bfeigon.ccny.cuny.edu/Average_L-values.pdf), [Nelson](https://arxiv.org/abs/1202.6313) and [Martin](https://arxiv.org/abs/2006.04914). Here the underlying integral pairing, its elementary congruence-class stability, and its selected primary valuation are part of the assertion.
3. For a genuine lift $g$ in the all-sign construction with an even number $m$ of auxiliary inert primes, $p$ sufficiently large split and all exact monodromy depths $a\ge2$, let $F_g$ be its Hecke field and $\lambda$ the specified degree-one place. Then $\alpha_g\in F_g$ and, at that place,
$$
       v_\lambda(\alpha_g)
       =\ell\operatorname{Sel}(\mathbf Q,A_g)
            +\ell\operatorname{Sel}(\mathbf Q,A_{g\otimes\kappa}),          \tag{2}
$$
with infinite valuation for zero. In particular a totally positive contribution can have nontrivial primary content after all native Tamagawa terms have canceled. If $\alpha_g\ne0$, set $d_g=[F_g:\mathbf Q]$ and let $\mathfrak d(\alpha_g)$ be the denominator ideal of this particular algebraic number. Then
$$
     \operatorname{Norm}\mathfrak d(\alpha_g)
        \ \ge\ p^{\,v_\lambda(\alpha_g)}
                     (d_g/C_N)^{d_g}.                                    \tag{3}
$$
The absolute bound in (1) is independent of the original excess corank. Equation (3) exhibits the remaining denominator in a deduction from positivity to a primary upper bound.

## The cubic translation on the actual integral lattices

The original integral model has discriminant of 3-adic valuation seven, hence is minimal there and has additive reduction. In particular $9\mid N$. The automorphism $\tau:z\mapsto z+1/3$ normalizes $\Gamma_0(NM)$ and has order three on its curve. Indeed the lower-left entry is divisible by nine and $a\equiv d\bmod3$ in any matrix of this group, giving integrality of the conjugate by $\tau$. Fourier expansions show that convergence to the cusps extends the automorphism algebraically over $K$: for example the pullback on functions with rational expansions at infinity replaces the Fourier parameter by $\zeta_3$ times itself, and the $q$-expansion principle identifies the field of definition. Complex conjugation interchanges $\tau$ and $\tau^{-1}$.

On a native form $g$ of the indicated old local type, $a_{3n}(g)=0$ for all $n$. Thus on differentials $R=\tau^*-(\tau^{-1})^*$ sends $g$ to $\sqrt{-3}(g\otimes\kappa)$ and $1+\tau^*+(\tau^{-1})^*$ kills both forms. Here the primitive quadratic twist has the same old conductor: its inertial type at the old primes is identified by the CM self-twist. More generally $\tau^*-(\tau^{-1})^*$ always gives the Fourier twist, with the Euler factor at 3 removed when necessary. On these two native factors $R^2=-3$. The corresponding map of their actual isotypic newform subvarieties in the classical Jacobian is an isogeny over $K$ with kernel killed by 3, since the reverse map composed with it is $[-3]$. Differential identification of these factors follows also by good Hecke equivariance with the twist and multiplicity one at their native level. Dualizing gives the same assertion on the corresponding cohomology eigenspaces. At every $p>3$ this interchanges the saturated integral Betti eigenlines, reversing complex-conjugation sign, with no contribution from an unspecified isogeny degree.

The cusps $0,\infty$ have boundary action $T_t=1+t$. The same is true of the two cusps with denominator 3 on every level $DM$ in this note. Indeed $t$ is prime to the level and acts as 1 both on the numerator-class labeling those cusps and on its inverse labeling; the standard upper-triangular Hecke representatives give total multiplicity $1+t$. Equivalently the good Hecke action on cusp divisors is the sum of the two cusp Galois actions with respective multiplicities $1,t$, and $t\equiv1\bmod3$. Thus $c,d$ come integrally from absolute homology by the exact sequence of the pair. At level $NM$, $T_t$ commutes with the translation on this degree-three orbit, also seen directly from the Fourier expansions for $t\equiv1\bmod3$. Consequently $d=\tau_*c-\tau^{-1}_*c$ there.

To see the three-path lattice explicitly, take generators of the saturated plus and minus cohomology eigenlines of $g$, and let $\nu_f=v_p L^{\rm can}(f,1)$. Up to independent choices of their unit generators, their values on $c,\tau_*c,\tau^{-1}_*c$ form the table
$$
          \begin{pmatrix}
             A&-A/2&-A/2\\0&B/2&-B/2
           \end{pmatrix},\qquad v_p(A)=\nu_g,\quad v_p(B)=\nu_{g\otimes\kappa}.
                                                                            \tag{4}
$$
The first row follows by complex conjugation and the vanishing of the three-translate sum on the native component. The difference of the two last entries in the second row is the evaluation on $c$ of $R$ applied to the primitive minus cohomology eigenvector. The resulting primitive plus eigenvector belongs to the twist, since $R^2=-3$ there. The scalar $\Theta(g)=a_t(g)-1-t$ is a $p$-unit for sufficiently large $p$: its reduction is $a_t(E)-1-t\ne0$. This proves (4) with the plus periods used for the integral congruence theorem. Where both centers are nonzero, the two Smith lengths of the path table are the two valuations sorted increasingly.

## Stability of fixed absolute modular-symbol chains

We give the topological argument also for $D$ with $9\nmid D$; only the fixed paths are needed on those levels. Fixed rational cusp paths can be written as sums of a fixed finite number of oriented Farey edges by continued fractions. Fixed good Hecke operators on a variable level prime to their indices have a fixed finite list of upper-triangular rational representatives, so they still give fixed cusp paths before subdivision. This remains true when boundary-zero paths are regarded as cycles on each compact quotient.

An absolute chain can be smoothed by separating coincident edge interiors into parallel copies in a thin strip and connecting incoming and outgoing ends by chords in small discs around the vertices. All pairwise intersections of the smoothed chains are bounded by a constant depending only on the original number of edges with multiplicity. Indeed distinct Farey edges have disjoint interiors. Within the disc at a vertex, two connecting chords can be made to meet at most once. One may subdivide the tessellation at its order-two and order-three points to work with an ordinary oriented surface cellulation; any local stabilizer has degree at most three. This proves the uniform bound, including across quotients with different cusp widths.

Here are details that yield actual eventual periodicity. Include all the finitely many matrices labeling edges, opposite orientations and subdivisions in the fixed input. Equality of labeled edges in the quotient by $\Gamma_0(DM)$ is tested by divisibility of one of finitely many fixed lower-left entries by $DM$, allowing the finite edge stabilizers. For $M$ sufficiently large this condition is equality of the entry to zero. The same observation handles interior vertices. For a cusp choose matrices
$$
        g_i=\begin{pmatrix}a_i&b_i\\c_i&d_i\end{pmatrix}
$$
sending infinity to the various lifted endpoints, with edge germs described by a fixed integral translate of a reference germ. At a cusp equivalence is tested by whether $g_j T^n g_i^{-1}\in\Gamma_0(DM)$ for some integer $n$, with $T:z\mapsto z+1$. Thus the test and the offset in its cyclically ordered cusp link are given by
$$
            c_i c_j n\equiv c_j d_i-c_i d_j\pmod {DM}.                   \tag{5}
$$
Fixed edge-germ integer translations just add fixed offsets. The cusp at infinity, $c_i=0$, has width one and cannot coincide with an endpoint with fixed $c_j\ne0$ for large $M$. For the remaining endpoints exclude the finitely many prime divisors of their nonzero $c_i$ from $M$. Write $h=\gcd(c_ic_j,DM)$; it then depends only on $D,i,j$. Solvability in (5) is fixed. When the endpoints are equivalent their denominators have the same truncated valuations at primes of $DM$, because a matrix in $\Gamma_0(DM)$ preserves $\gcd(c,DM)$ on primitive cusp columns. Hence $h=\gcd(c_i^2,DM)$ and $W=DM/h$ is the width at these endpoints.

After division by $h$, (5) becomes $A n=B\bmod W$ with fixed nonzero $A$, fixed $B$, and $(A,W)=1$. In a representative $0\le n<W$ its relative location $n/W$ is $k/A+B/(AW)$, where the finitely many possibilities for $k$ are fixed by $W\bmod |A|$ and the half-open convention for all sufficiently large $W$. This follows directly from $An=B+kW$; any endpoint wrap when $k/A=0$ or 1 is determined by the sign of the fixed tail. Choose one reference for all incident endpoints in each common cusp. The cyclic order of the finitely many offsets relative to that reference becomes constant when $M$ ranges over a fixed residue class modulo a sufficiently divisible fixed integer. Distinct leading fractions eventually have fixed order. For equal fractions their fixed tails or exact coincidences determine it; the ordering of parallel copies may then be chosen identically in all these levels. Thus edge identifications, orientations, and every local cyclic order needed to smooth and pair the two cycles stabilize. Their algebraic intersection is determined by these data. This proves assertion 1 for the finite set of $D$ and all stipulated fixed correspondences.

## Positive primitive contributions and elimination of old factors

For a real normalized eigenform $f$ put $\omega_f=2\pi i f(z)\,dz$. The integral on $\{0,\infty\}$ in the given orientation is $-L(f,1)$. On the difference of the two translated paths it is $-\sqrt{-3}\,L^{(3)}(f\otimes\kappa,1)$, by summing its Fourier expansion with multiplier $\zeta_3^n-\zeta_3^{-n}$. The Riemann bilinear formula evaluates the intersection through an orthogonal holomorphic basis by adding
$$
  \frac{\operatorname{Im}(\overline{\int_c\omega}\int_d\omega)}
                      {(i/2)\int\omega\wedge\bar\omega}
$$
for its members. For a primitive form of the exact level this is precisely $\alpha_f$ of (1). The product $L(f,1)L(f\otimes\kappa,1)$ is nonnegative by Waldspurger's formula for trivial character of the imaginary quadratic torus, using the matching quaternion algebra when the product is nonzero. For the general toric formula and its test vectors see [Cai–Shu–Tian](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-s.pdf). Removing a primitive Euler factor at 3 multiplies by a positive real number: for good reduction the two conjugate tempered roots give a positive quadratic expression at $1/3$, and a Steinberg factor has coefficient of absolute value one. This proves positivity of the primitive contributions at every $DM$.

At a prime $v\mid M$ missing from the native conductor of $f$, the two degeneracy translates of its differential, in the normalization $f(z),vf(vz)$, have untwisted central vector proportional to $(1,1)$ and quadratic central vector proportional to $(1,-1)$. This remains true for any old degeneracy away from $v$. The Fricke operator at $v$ exchanges the two translates with the same unit phase after the standard identifications; equivalently their two by two Petersson Gram matrix has equal diagonal entries and symmetric off-diagonal. The two vectors pair to zero under its inverse. The oldvector Gram matrix factors over the distinct primes, by the multiplicative Petersson oldform formula. Thus the whole contribution of every form missing even one auxiliary prime vanishes, at every $D$.

It remains possible for the conductor to be $D'M$ with $D'$ a proper divisor of $D$. Its old block at level $DM$ has absolute total contribution at most a fixed multiple of its nonnegative primitive contribution at $D'M$. To verify this, use the translates $u f(uz)$ with $u\mid D/D'$. Their two central functionals have coordinates $1$ and $\kappa(u)$ times the corresponding primitive functionals. The Gram matrix in the norm at level $DM$ is the native norm times the bounded index of the fixed level change times a tensor of local oldvector Gram matrices. Their inverses have uniformly bounded norm here. For example the explicit prime-power oldvector orthogonalization in [Blomer–Milićević, §5, equation (5.6) and the following orthogonal-basis lemma](https://arxiv.org/pdf/1404.7845) gives bounded change of basis for each fixed power: at a good prime $\ell$ its first normalized correlation is $a_\ell/(\ell+1)$ with absolute value at most $2\sqrt\ell/(\ell+1)<1$, and the further normalization contains only the additional positive factor $1-\ell^{-2}$. At a Steinberg prime the first absolute correlation is at most $\ell^{-1}$ with geometric successive correlations, and at conductor exponent at least two the ramified translates are orthogonal for trivial character. All powers and primes in this comparison are fixed. The Hecke multiplier $\Theta$ is the same on the whole block. This bounds its contraction by the primitive nonnegative contribution with a constant independent of $M$ and $f$, including when either value is zero.

Now induct over divisors $D\mid N$. The whole integral intersection has bounded absolute value by assertion 1. All terms old at auxiliary primes vanish. All terms from proper $D'$ have bounded total absolute value by the preceding estimate and induction, since their primitive terms are nonnegative. The remaining primitive terms at $DM$ are nonnegative and therefore their sum is bounded uniformly. Taking $D=N$ proves (1). The argument asserts congruence-class stability for the **integral whole intersection**; a separate bound and positivity suffice for the primitive sum.

## Valuation at the selected newform

For $g$ of exact level the Petersson-isotypic projector $e_g$ on the single embedded complex eigenpacket is defined after scalar extension to $F_g$. This follows by the good Hecke action and multiplicity one at its native level. It acts on the holomorphic and antiholomorphic eigenlines, and its Hecke-orthogonal complement is also orthogonal for the intersection and evaluation pairings. Hence $\alpha_g=(e_gc,e_gd)$ is algebraic with precisely the conjugates appearing in (1).

In the $\lambda$-adic lattice let $u^+,u^-$ be primitive generators of the plus and minus cohomology eigenlines. Their cup-product ideal has valuation $ma$. This is the [classical congruence pairing computation](../notes/2026-12-13-the-two-steinberg-congruence-factors-are-exactly-the-pairing-index-of-one-saturated-winding-line-on-the-classical-modular-curve.md) using [Böckle–Khare–Manning, §7.1, Theorem 7.5, second comparison](https://doi.org/10.1017/S1474748024000021), with their even discriminant set $Q$ equal to all $m$ new inert primes. We specify why the hypotheses persist. The residual image on $\mathbf Q(\mu_p)$ is absolutely irreducible, witnessed by the determinant-one diagonal and swapping elements of the split Cartan normalizer. The old level is minimal, the norm $-1$ exceptions at old primes are absent for sufficiently large $p$, and the lattice is finite flat at $p$. At **each** auxiliary prime the quaternionic problem takes the actual sign; this is required at the vexing residue $-1$. The all-sign lifting construction has native signed deformation ring $\mathbf Z_p$ for this entire list. Thus the characteristic-zero quaternionic multiplicity module on the localized signed branch has one system and rank one after splitting, with no old drops by residual minimality. Its self-dual congruence length is zero. The inertial projective depths in the classical-versus-quaternionic formula are all exactly $a$, giving $ma$ in the single Betti sign. Poincaré duality identifies the saturated evaluation-dual line with the opposite-sign cohomology line, so this is the valuation of the cup product of $u^+,u^-$. The same argument includes the twisted opposite signs. For $m=0$ use the fixed ordinary curve and exclude its finitely many congruence primes.

In two dimensions the intersection of projected cycles is the determinant of their evaluations by $u^+,u^-$ divided by the cup product of those cohomology vectors, up to the uniform orientation convention. Formula (4) therefore gives
$$
          v_\lambda(\alpha_g)=\nu_g+\nu_{g\otimes\kappa}-ma.
$$
The [integral transfer](../notes/2026-12-13-deep-congruences-transfer-the-integral-cyclotomic-main-conjecture-from-the-original-cm-curve-to-every-simultaneously-raised-ordinary-form.md) and its [native rank-zero specialization](../notes/2026-12-13-the-minimum-absolute-central-value-valuation-of-genuine-steinberg-lifts-is-the-entire-original-truncated-selmer-length.md) give $\nu_g=\ell\operatorname{Sel}(\mathbf Q,A_g)+a\,\#\{v:U_v(g)=+1\}$ and the corresponding equality for its fixed quadratic twist. Their split places partition $Q$ since $\kappa(v)=-1$ everywhere on $Q$. This proves (2).

For nonzero $\alpha_g$ its conjugates are all positive and sum to at most $C_N$ by (1). The arithmetic–geometric mean gives $\operatorname{Norm}_{F_g/\mathbf Q}\alpha_g\le(C_N/d_g)^{d_g}$. The numerator ideal has norm at least $p^{v_\lambda(\alpha_g)}$, since the selected place has residue degree one and (2) is nonnegative. Separating the coprime numerator and denominator ideals proves (3). The stable integer in assertion 1 involves all residual Hecke systems at that level. The rational eigenpacket projector occurring in (2) can introduce denominator primes away from the selected place; the formula above quantifies their required norm.

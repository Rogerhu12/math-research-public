# A bound of $(1/4+o(1))p^2\log p$ for the full height at a specified rank-zero Mordell target

Keep the actual $p,d,m=dp,Y=X_0(m^2),f=f_s,A_s,B_s$ and $T_a$ from the [rational Mordell targets](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md) and the [archimedean period bound](R2119-the-full-height-at-either-specified-rational-mordell-target.md). The input is a non-CM $E/\mathbf Q$ with the attained prime $p>37$, its actual original $J=j(E)$, and a **specified** one of the entries in that table satisfying $\operatorname{rank} B_s(\mathbf Q)=0$. It includes integral invariants. Put

$$
       L(p)=\frac{p(p-1)}2\log\frac{p(p+1)}{p-1}.

$$
We have with an effective absolute constant

$$
                         h(J)\le \tfrac12 L(p)+C p^2 .                    \tag{1}

$$
In particular the leading constant in front of $p^2\log p$ is at most $1/4$, for the full absolute logarithmic height on each row. The proof uses a single, fixed, good Hecke operator. It requires no uniform arithmetic normalization theorem about elliptic modular parametrizations.

## 1. Counting systems with $a_5=0$ in the exact finite type

Write $\rho=\otimes_{v\mid m}\rho_v$ for the self-dual finite marking type of the split pullback. As in the archimedean period bound it has $O(p)$ weight-two systems, all of exact trivial-nebentype conductor $m^2$. Its component at 3 is always the cuspidal type of conductor exponent two with primitive fourth character of $\mathbf F_9^\times$. At $p$, $\rho_p$ is either the depth-zero cuspidal type with cubic parameter or the principal series induced from distinct reciprocal cubic parameters. Its dimension $d_p$ is $p-1$ or $p+1$. Its finite character, inflated from $\mathrm{PGL}_2(\mathbf F_p)$, has absolute value at most two on every regular semisimple element. All these assertions concern the actual two types in the Mordell table.

We show that the number of complex systems under consideration with $a_5=0$ is $O(p/\log p)$. In particular this counts all Galois conjugates as complex systems. The selected rational form always has $a_5(f)=0$: the prime 5 is unramified and inert in the CM field $\mathbf Q(\sqrt{-3})$.

Let $D$ be the definite quaternion algebra ramified precisely at $3,\infty$, and $G=D^\times/\mathbf G_m$. Weight two transfers to the trivial infinite type. Jacquet–Langlands transfers every system under consideration to $G$ since its component at 3 is supercuspidal. Fix a product compact level with maximal factor at each prime outside $2,3$, independently of $p$. At 2 a principal congruence at 2 suffices for either row. The compact at 3 can be fixed to admit invariants in the transferred local types. Indeed the primitive fourth cuspidal type determines the supercuspidal inertial class up to unramified twist. Unramified twists agree on integral units, and the transferred representation is smooth. Equivalently one may take a sufficiently deep fixed congruence in the units of the local division order. In particular all our fixed compact factors are contained in the images of units of maximal orders. We permit any extra automorphic representations in the resulting quaternionic space: only an upper bound for the multiplicity is needed. Give its $p$-factor the coefficient space $V_p=\rho_p^\vee$. A transferred system with the original type contributes at least one eigenvector in this space and has the same $T_5$-eigenvalue. Central characters are trivial. This is the coefficient-space construction of definite Hecke modules; for the trace argument below we give its local expansion rather than assume a limit multiplicity formula. For the relation between inertial types and integral-unit representations see [Weinstein, *Hilbert modular forms with prescribed ramification*, §§2.1–2.3](https://doi.org/10.1093/imrn/rnn161). For the definite ideal-class realization compare [Voight, *Quaternion Algebras*, Chapter 41](https://doi.org/10.1007/978-3-030-56694-4_41).

Let $K$ be that fixed compact level in $G(\mathbf A_f)$, and choose representatives $x$ of the finite set $G(\mathbf Q)\backslash G(\mathbf A_f)/K$. We can and do take $x_p=1$ outside a fixed finite set of primes. Enlarging absolute constants takes care of that finite exceptional set of $p$. The walks below use the unramified auxiliary prime 5, where $K_5$ is maximal. The coefficient-module space is the direct sum

$$
                   \mathcal V_p=\bigoplus_{x} V_p^{\Gamma_x},
        \qquad \Gamma_x=G(\mathbf Q)\cap xKx^{-1}.

$$
Every $\Gamma_x$ is finite. The projection to the summand is obtained by averaging its finite stabilizer. In particular all walk weights and all stabilizer orders apart from the traces on $V_p$ belong to a fixed finite-level problem.

Let $A=T_5$ be the unnormalized five-adic adjacency, of row degree 6. Its infinite local model is adjacency $A_*$ on the 6-regular tree with chosen vertex $o$. For integers $0\le l\le 4R$, provided $C_0^{4R+1}<p$ for a sufficiently large fixed $C_0$, one has

$$
  \operatorname{tr}_{\mathcal V_p} A^l
   = m_K d_p\,\langle A_*^l\delta_o,\delta_o\rangle
          +O(C_0^{\,l+1}),\qquad
      m_K=\sum_x|\Gamma_x|^{-1}.                               \tag{2}

$$
To see this, from each $x$ lift each of the $6^l$ local walks to an adelic path changing only the factor at 5. A walk returning to the same double class acts by a transporter in $G(\mathbf Q)$, up to the fixed stabilizer; on the full coefficient space use the stabilizer average to compute its trace on $V_p^{\Gamma_x}$. For a path returning to its original **tree vertex**, one can take transporter $1$; among its stabilizer translates exactly one is $1$. Its contribution from that term is $d_p/|\Gamma_x|$. Conversely a scalar transporter, i.e. the identity in $G(\mathbf Q)$, can occur only for such a return in the tree. This gives precisely the displayed tree return term. All other transporters are noncentral rational quaternions modulo scalars.

Here are uniform size and regularity details for these other terms. A closed transporter, with any one of its finite stabilizer translates, belongs to $xK_v x^{-1}$ at $v\ne5$ and sends the initial lattice class at 5 to a vertex at distance at most $l$. Multiplying by a rational scalar, take its positive reduced norm to be $1$ or $5$, since it has even norm valuation away from 5. At the finitely many places where $x$ or the reference integral order differs from the maximal integral coordinates, the matrix denominators of this representative are bounded by a fixed constant. This follows from compactness with prescribed reduced norm of valuation zero. At 5, elementary divisors at distance at most $l$ and total valuation 0 or 1 give denominators bounded by $5^{l+O(1)}$, including the conjugation by the fixed $x_5$. Thus multiplication by a fixed integer times $5^{l+O(1)}$ puts the representative in one fixed integral quaternion lattice, which may be chosen an order. Its reduced norm is bounded by $C_1^{l+1}$. By real definiteness its nonscalar discriminant is a nonzero rational integer of absolute value at most four times this norm. For $p>C_1^{l+1}$ after enlarging $C_1$, it reduces to a regular semisimple matrix at $p$; the scaling integer and the order coordinates are $p$-units outside the fixed omitted set. Consequently its coefficient trace is bounded by 2. The number of terms is at most a fixed multiple of $6^l$; this proves (2). The constants are effective from any fixed Brandt representatives and integral order. In particular this accounts for vertices with automorphisms, and does not use freeness of a varying-level quotient.

For $j\ge1$ let $P_j(A_*)$ be adjacency to the sphere of radius $j$. Its size is $v_j=6\cdot5^{j-1}$. These are polynomials $P_1(T)=T,\ P_2(T)=T^2-6,\ P_{j+1}=T P_j-5P_{j-1}$ for $j\ge2$; put $P_0=1$. Sphere vectors $P_j(A_*)\delta_o$ are pairwise orthogonal with squared norm $v_j$. Since $P_{2j}(0)=(-1)^j6\cdot5^{j-1}$, set

$$
 G_R(T)=1+\sum_{j=1}^{R}(-1/5)^jP_{2j}(T),\qquad
 G_R(0)=1+6R/5,\qquad
 \|G_R(A_*)\delta_o\|^2=1+6R/5 .

$$
The sum of absolute monomial coefficients of $G_R^2$ is $\le C_2^{R+1}$ by the recurrence. Apply (2) to this polynomial, enlarging the error base accordingly, to obtain

$$
          \operatorname{tr}_{\mathcal V_p}G_R(A)^2
              =m_K d_p(1+6R/5)+O(C_3^{R+1}).

$$
The operator is self-adjoint in the positive definite automorphic inner product. The zero eigenspace therefore contributes its dimension times $(1+6R/5)^2$ to the left. Taking $R=\lfloor c\log p\rfloor$ with a sufficiently small fixed positive $c$ satisfies the regularity condition of (2) and makes $C_3^{R+1}\ll\sqrt p$. This gives the asserted upper bound $O(p/\log p)$. No prime varying with the original curve was chosen. The type multiplicity bound continues to hold when both split and cuspidal choices occur as $p$ varies.

## 2. An integral correspondence with norm at most $\exp(Cp)$

On $Y$ use the integral self-adjoint type projector up to scalar $B_\rho$ of the archimedean period proof. Over the $O(p)$ systems in the type let $S_1$ be those with $a_5(g)\ne0$. The polynomial

$$
                      F_1(T)=\prod_{g\in S_1}\bigl(T-a_5(g)\bigr)

$$
has rational integer coefficients by Galois stability and integrality. At every form in the zero eigenspace $F_1(T_5)$ is multiplication by the same nonzero integer. Its contribution to the operator norm is at most $C^{p}$, since $\|T_5\|\le6$ and $|a_5(g)|\le6$. This first operator annihilates all the systems in $S_1$ at once at bounded cost per system.

For the remaining systems, use the integer good Hecke combination $T$ of polynomial norm separating all the systems in this type, furnished by the split-level Sturm argument in the archimedean period bound. Multiply by the factors $T-\lambda_g$ for $g\ne f$ with $a_5(g)=0$ only, keeping $B_\rho F_1(T_5)$. Their product again has rational integer coefficients, $f$ being rational, and there are at most $C p/\log p$ of them. Thus the resulting integral self-adjoint correspondence kills every other system and acts as a nonzero scalar on the $f$-plane, with total Hodge norm $\le\exp(Cp)$. Applying the same integral homology lower bound to its image as before gives, for the normalized $f$-period lattice on $Y$,

$$
                   \min_{0\ne z\in\Lambda_f}|z|\ge\exp(-C'p).
                                                                    \tag{3}

$$
This estimate is independent of the periods of any chosen Weierstrass model, the arithmetic Manin constant, and its possibly changing conductor.

## 3. Combining a squared archimedean coefficient bound and the finite divisibility

Keep $F_p^+=\mathbf Q(\zeta_p)^+$, $r=[F_p^+:\mathbf Q]=(p-1)/2$ and $S=p(p+1)/2$. The [squared common trace norm](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md) gives, with $D_J=\operatorname{den}J$,

$$
 D_J^2\mid{\cal N}^p,\qquad {\cal N}=
      \big|N_{F_p^+/\mathbf Q}T_a\big|,\qquad
 \sum_{\sigma:F_p^+\hookrightarrow\mathbf R}\sigma(T_a)\le S .
                                                                  \tag{4}

$$
In particular $p\log{\cal N}\le pr\log(S/r)=L(p)$. Conjugation of Cartans in the various Tate frames only relabels the first frequency, leaving $\mathcal N$ unchanged. For integral $J$, (4) holds as well since $D_J=1$.

If $|J|$ is bounded there is nothing further to prove. Otherwise the archimedean cusp has parameter $X$ of width $dp$ with $\log|J|=-dp\log|X|+O(1)$. When $|X|\ge\exp(-C_4p)$ we have $\log^+|J|=O(p^2)$, and (4) proves (1). Fix $C_4$ sufficiently large and take the opposite range. For every $g\in G_p=\mathrm{PGL}_2(\mathbf F_p)$, start at the split differential, apply $e_a$, next $g$, and finally $e_C$, keeping the same small-prime projections as in the rational Mordell theorem. The individual input translates furnish honest elliptic maps after clearing bounded CM denominators and the Cartan order $p+1$. Their evaluations are torsion of polynomial order, as in the archimedean period proof. The same proof applies to arbitrary marking translates, whose normalized differentials have polynomial bounds uniformly in all $g$. Thus their radial integrals vanish as complex numbers by (3). The intermediate $e_a$, an external average over the input unipotents, is formed only after the vanishing of the individual integrals. The resulting averaged integrals are still bounded polynomially on $|X|\le1/2$; in this paragraph the complex norm is the one at the chosen cusp, always with the same path.

With $A=e_ae_C$, the first integral coefficient is

$$
                    \varphi_g=\operatorname{tr}(A\rho_p(g))

$$
up to a common unit phase. Indeed the first-coefficient functional equals itself times $e_a$, and $e_a$ is one-dimensional with the incoming vector normalized to have first coefficient 1. The remaining indices are $1+dj,\ j\ge1$ by the character under translation fixing the other marking at 3 and, where necessary, the sign at 2. These commute with all the varying $G_p$-operations. By the polynomial bound on the circle $|X|=1/2$, Cauchy's bound for the coefficients, and $|X|\le1/4$, the zero of each integral implies

$$
                       |\varphi_g|\le C p^C |X|^d
                                      \qquad(g\in G_p).

$$
Over $\mathbf C$ use the invariant unitary structure. Matrix coefficient orthogonality yields

$$
     \sum_{g\in G_p}|\varphi_g|^2
        =\frac{|G_p|}{\dim\rho_p}\operatorname{tr}(AA^*)
        =\frac{|G_p|}{\dim\rho_p}\frac{T_a}{p(p+1)} .

$$
Here $e_a,e_C$ are orthogonal projectors and the last trace is that of $e_ae_Ce_a$. Summing the common upper bound gives $T_a\le C p^C |X|^{2d}$. Therefore

$$
                   \log^+|J|\le-\frac p2\log T_a+O(p\log p).

$$
The product of the other $r-1$ real conjugates in (4), counting embeddings even when $T_a$ lies in a proper subfield, is at most $(S/(r-1))^{r-1}$. Combining the finite part *in this same norm* gives

$$
 \begin{split}
 h(J)&\le \frac p2\log({\cal N}/T_a)+O(p\log p)\\
     &\le \frac p2(r-1)\log(S/(r-1))+O(p\log p)
      \le \tfrac12 L(p)+O(p\log p).                              \tag{5}
 \end{split}

$$
Along with the previous range of $|X|$ this proves (1).

## 4. Actual attained levels, including integral $J$

The $H$ used in both [the sharp coefficient-prime contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md), (4), and [the sharp Gaussian contact theorem](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md), (7), equals precisely $h(J)$ on the left of (1). For all sufficiently large $p$ under the rank hypothesis the attained depth at $p$ is exactly one in either of the following circumstances:

$$
              v_pJ>0,\quad 3\nmid v_pJ,\qquad\hbox{or}\qquad
                    v_p\Delta_{\min}\in\{3,9\}.

$$
Indeed at attained level $p^a$, the respective lower bounds are
$(1/\sqrt2-o(1))p^a\log p$ and $(3/(2\sqrt2)-o(1))p^a\log p$.
If $a\ge2$, each exceeds the upper bound $(1/4+o(1))p^2\log p$, uniformly. The bound concerns integer $J$ as well. At a nonintegral $J$ the finite divisibility had already excluded depth two for all $p>37$, without an own-prime contact condition. At an integral $J$, reduction types outside the two displayed hypotheses are still governed by the full height estimate (1). For example if a reciprocally selected row in the earlier 2-Selmer descent forces $v_pJ$ to be nonzero modulo three by its actual global cube-class condition, potential good reduction forces $v_pJ>0$ at the attained coefficient prime; in that situation the displayed depth exclusion needs no separate local test.

The cubic theorem also applies at the entire attained product $N=\prod_{r\in T}r^{a_r}$. Write $h=|T|$ and $S_T=\{r\in T:v_rJ>0,\ 3\nmid v_rJ\}$. Whenever this set is nonempty it gives the simultaneous comparison

$$
       \left(\frac1{\sqrt2}-o_{N\to\infty}(1)\right)
       \frac{N}{2^{h-1}}\log\prod_{r\in S_T}r
         \ \le\ \tfrac12 L(p)+O(p^2).                           \tag{6}

$$
The lower theorem is uniform in the true coefficients and their depths. The specified rank-zero measurement on the right uses its original $p$; that prime may be included among $T$.

In particular take another attained prime $r\ne p$. If $p$ or $r$ has positive nontriple order of $J$, then for $p$ sufficiently large it is impossible to have $r\ge p$. To check this with both levels one, (6) supplies at least $(1/(2\sqrt2)-o(1))\,pr\log p$ whenever $r\ge p$, whether the contributing prime is $r$ or $p$. If $p$ itself contributes, one gets the stronger explicit asymptotic $r\le(1/\sqrt2+o(1))p$, even if $r<p$. If both contribute, $r\le(1/(2\sqrt2)+o(1))p$: on any subsequence where $r/p$ stays positive one has $\log r/\log p\to1$, and subsequences where $r/p\to0$ already satisfy the assertion. These are constraints on attained levels of the same original curve; they do not presuppose an auxiliary field with a prescribed Frobenius element. A rank-zero assumption is still required on at least one of the true targets.


## 5. The varying-class three-isogeny test is an actual contact input

Take the hypotheses (6)--(7) of [the three-isogeny consumer](R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md), with the original $p\equiv2,5\bmod9$, $j=1,2$ respectively, and $m_0$ the positive cube-free representative of $p^jJ$. Use $m_0$ here to distinguish that integer from the modular width $m=dp$. That theorem proves rank zero on the actual width-three target $A_{4m_0}^{(D_K)}$, with no condition on the original two-division sign.

Its condition $p\nmid m_0$ gives $v_pJ\equiv-j\not\equiv0\pmod3$. The actual nonsplit-normalizer input is potentially good at $p$, so $v_pJ\ge0$, and therefore $v_pJ>0$. Thus $p$ itself lies in the set $S_T$ of §4. For all sufficiently large $p$, the attained depth at $p$ is one, even if $J$ is integral, and every other attained prime $r$ satisfies

$$
                         r\le(1/\sqrt2+o(1))p.

$$
In particular this $p$ is the unique largest attained prime. This uses the actual cancellation at the coefficient prime and the original height; it does not assume an auxiliary prime of a desired Frobenius class. The size of this largest $p$ is not bounded by these conclusions.

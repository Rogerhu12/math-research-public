# The only polynomial line in the common ordinary moment lattice is the original section

**Proved.** Use the [two local jet lattices](2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md) for the fixed physical $C=s_{225}=U P(w^6)$, $U=(\sigma/w)^{90}$, $w=x^{-1/2}$. Among rational polynomials $f(X)$ with $f(0)=0$ the conditions $\mathcal M_{p,N}$ for **every** $N$, at a suitable **finite** set of split primes, already force $f\in\mathbf Q P$. The finite set can be chosen outside any prescribed finite exceptional set. We use the unsaturated condition for containment, and take rational spans in the uniqueness statement. Each selected prime still tests the whole power series.

## Recovering the global eigencondition from integral moments

Let $p=a\pi$, $\pi=\bar a$ connected in the chosen ordinary embedding. Suppose $f$ satisfies the first lattice condition at this $p$ in every degree. Set $S=U f(w^6)$. The ordinary disk series gives a bounded measure $\mu$ on $\mathbf Z_p$ as in the [connected trace calculation](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Here global holomorphy is not required: $U$ is an integral unit on the disk and $f$ is integral at $p$. Its mass is zero, and by sixth-root symmetry it is invariant under the sixth roots of unity. Take $b=\pi/a$ and $\kappa=\eta_C/a$ with the original eigenvalue $\eta_C$. Put
$$
                  \nu=\mu-\kappa[b]_*\mu.
$$

Then $\nu$ is supported on the units. Indeed any polynomial integral against it agrees with that against a unit measure of norm at most one: go to a large enough $N$, extend to all degrees by sixth-root averaging, and use the defining moment condition. Consequently its absolute value is bounded by the supremum of that polynomial on the units. Approximate the characteristic function of any residue ball in $p\mathbf Z_p$ uniformly on $\mathbf Z_p$ by polynomials (Mahler expansion). This gives zero on each such ball. There is no compactness assumption on the coefficient ring. Since $v_p(b)=1$, we have proved
$$
              \mu|_{p\mathbf Z_p}=\kappa[b]_*\mu .
$$
Fourier inversion on the connected $p$-torsion and the rigidified trace formula, applied now **in reverse**, show on the ordinary disk that
$$
 W_{90}(a)S=\eta_C S,\qquad
     W_{90}(a)=\pi^{-1}\operatorname{Tr}_{[\pi]}[a]^*.               \tag{1}
$$
Concretely $\Phi(y)=S_{\rm hol}(\Omega_p\log(1+y))$ satisfies
$p^{-1}\sum_{D\in E_1[\pi]}\Phi(y+D)=\kappa\Phi([b]y)$ in the formal group notation of that calculation. Put $y=[a]x$ to obtain (1). Both sides are meromorphic sections on $E_1$, since
$$
               S=\sigma^{90}x^{45}f(x^{-3}).
$$
Equality of germs gives global equality.

If $\deg f>15$, the two points $R_\pm=(0,\pm1)$ have genuine poles and are the only poles. Both are of order three, by their horizontal flex tangents. Pick $Y$ above $R_+$ under $[a]$ but not in $E_1[3]$; $p>3$ and multiplication by $a$ permutes $E_1[3]$, leaving $p-1$ such choices. No other point of $Y+E_1[\pi]$ maps under $[a]$ to either pole: the image of the difference would belong both to $E_1[\pi]$ and to $E_1[3]$, and $a$ acts invertibly on $E_1[\pi]$. Moreover $[\pi]Y$ cannot be in $E_1[3]$, since then $[3]Y$ would lie in both coprime kernels. The trace is étale in characteristic zero and its rigidified line isomorphisms have no zeros. It thus has an uncancelled pole at $[\pi]Y$, impossible in (1). This proves $\deg f\le15$ from a single prime.

## Multiplicity one using all three old factors

Put $\mathcal V=H^0(E_1,\mathcal O(90[O]))$ over $\mathbf C$, of dimension $90$. For $R\in E_1[90]$ choose any lift $G_R$ to the theta group. The $90^2$ lines spanned by $G_R$ give a direct sum decomposition of $\operatorname{End}\mathcal V$. Indeed conjugation by $G_T$ acts by the Weil character of $R$ at $T$, and the pairing is perfect. The same argument makes the commutant of all the $G_T$ scalar and their action irreducible (one may choose lifts in a finite central extension).

For each prime as in (1), $W=W_{90}(a)$ satisfies
$$
                 W G_R=c(a,R)G_{(\pi/a)R} W,\qquad c(a,R)\ne0.       \tag{2}
$$
To see this, lift the input translation through $[a]$ by the unique $90$-torsion lift and project by $[\pi]$ on the output. The two line identifications over the common pullback differ by a scalar since they lift the same translation. This is also the [oriented trace argument (3)](2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md), with no need to normalize lifts at even order. Since $W$ is nonzero on $C$, irreducibility gives invertibility. In particular its conjugation action permutes exactly the endomorphism lines in (2).

Use distinct rational primes in selecting the operators. They commute, including with the automorphisms $\mu_6$. Indeed composing the two trace correspondences for $a_1,a_2$ gives the single correspondence for $a_1a_2$, with normalizing scalar $1/(\pi_1\pi_2)$. More explicitly in the fiber product $[a_1]Y_1=[\pi_2]Y_2$ the map $Z\mapsto([\pi_2]Z,[a_1]Z)$ is an isomorphism by Bézout for the two coprime elements. The composed identifications on the pullback line equal the rigidified identification for the product by uniqueness. Interchanging the indices gives the same formula. Unit automorphisms commute by the same uniqueness. Each operator is diagonalizable: some positive power fixes all the endomorphism lines, and its resulting scalar actions on them are a character of the finite translation group by multiplication of the lifts. A further power thus acts trivially by conjugation and is scalar on $\mathcal V$.

At modulus $90=2\cdot9\cdot5$ the classes $\pi/a$ from a finite set of such primes generate the image of $u\mapsto\bar u/u$ on $(\mathcal O_K/90)^\times$. For each needed $u$ choose a degree-one prime generator $a$ in its residue class by the prime ideal theorem in ray classes. There are infinitely many choices, so distinct rational primes suffice; if the ordinary embedding is reversed the multiplier is inverted, leaving generation unaffected. Associate changes multiply it by a sixth root of unity, which is included separately. All the corresponding operators on $C$ are the physical eigenoperators with the stated old scalars, as in the [oriented unary transform](2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md).

Here is the full orbit count on the torsion, identified with $\mathcal O_K/90$. At $2,5$ the images are the norm-one subgroups of orders $3,6$, giving $2,5$ orbits respectively, including zero. These images occur independently by CRT. Adjoining $-1$ from the unit action thus also allows $-1$ confined to the $9$-factor. There write $\mathfrak r=(\delta)$; the modulus is $\mathfrak r^4$. On $(\mathcal O_K/\mathfrak r^j)^\times$ for $1\le j\le4$, the kernel of $u\mapsto\bar u/u$ consists of the rational units modulo $3^{\lceil j/2\rceil}$. Indeed the conjugation-invariant summand is the image of the rationals since two is invertible, by averaging. The image of the full unit group under the ratio map therefore has respective orders $1,3,3,9$ after dividing the unit group orders $2,6,18,54$ by those kernel sizes. The ratio is always $1$ modulo $\mathfrak r$, so $-1$ doubles each order. The nonzero strata of additive valuation $4-j$ are torsors for the unit group at level $j$, giving $1,1,3,3$ orbits. Including zero gives nine. Altogether there are at most $2\cdot9\cdot5=90$ orbits.

A simultaneous invariant in $\operatorname{End}\mathcal V$ is determined by at most one scalar per orbit, by (2). The joint commutant has dimension at most $90$. On the other hand simultaneous diagonalization gives its dimension as $\sum m_i^2$ for the joint multiplicities, with $\sum m_i=90$. Hence every multiplicity is one. The section $S$ has the same unit action as $C$, since the variable $w^6$ is invariant and the reduced frame has the same unit action. By (1) it lies on the same joint eigenline. Its rational polynomial is therefore proportional to $P$ over $\mathbf Q$.

Conversely $P$ itself satisfies the moment conditions away from the fixed exceptions. With integral coefficients at all other places imposed as in the two-lattice construction, the intersection on integer polynomials is generated by the primitive integral multiple of $P$ (enlarge the finite exceptional set once for its normalization). This identifies the entire polynomial input space of the first lattice. It does not decide whether the same vector belongs to the second lattice at all but finitely many primes.

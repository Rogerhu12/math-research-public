# R2509 — All-depth fixed-level contractions and separation of the unary residues without raising the level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-depth-fixed-level-contractions-and-separation-of-the-unary-residues-without-raising-the-level.md)。以下保留全部证明正文。

# All-depth fixed-level contractions and separation of the unary residues without raising the level

Let $E:y^2=x^3+225$, $N=24300$. Fix a positive nonsquare integer $a$ and an odd character $\eta$ modulo $60$. Let $p,q$ be sufficiently large distinct primes inert in $\mathbf Q(\sqrt{-3})$ with $a$ nonsquare at both and $p^m\mid q+1$, $m\ge1$. We use the integral quaternary lattices of [the fixed weight-three test](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md) with the actual cyclic derivative at $q$. The level below is always
$$
                         M_0=\operatorname{lcm}(16N,4a).
$$
We separate the unary variable modulo $p$ **at this same level**, retaining the full readings modulo $p^m$. We permit varying weights, so the separated series are explicit linear combinations of modular forms of different weights.

At a supersingular marked vertex $s$ put $L_s=(\mathbf Z+2R_s)^{\operatorname{tr}=0}$, use the fixed old scalar marking $\nu$ modulo $60$, and write $B=\operatorname{nrd}(w)$ for $w\in L_s$. In the crystal write $w$ as $\left(\begin{smallmatrix}u&pb\\c&-u\end{smallmatrix}\right)$ with $c=b^\sigma$. Use a fixed choice $\kappa^2=a$ in $k=\mathbf F_{p^2}$ and put
$$
 \mathcal L_s^+=\{(w,n)\in L_s\oplus\mathbf Z:\bar u=\kappa n\},
                 \qquad Q=(B+a n^2)/p.
$$
Here $\bar u$ specifies one of the two embeddings, with the opposite overall convention equivalent to replacing $\kappa$ by $-\kappa$. At $q$ fix a square root $\sqrt a$ and a surjective logarithm on the nonsplit projective torus with values in $\mathbf Z/p^m$.

For $p\nmid B$ and $q\nmid n$ with $B+a n^2\equiv0\bmod pq$, let $Z(B,n)$ denote the sum over all these marked $s,w$ of the given norm on $\mathcal L_s^+$ of
$$
                      \eta(\nu(w))\,J_{s,w,n}.
$$
$J$ is the actual logarithmic reading of the $q$-line derivative on the CM lift specified by $w$. The nonsplit matrix root at $q$ is $n\sqrt a$, the logarithm orders the lines from any origin and the local point reading is $\log_E([B_p]P)/(pB_p)$ with $B_p=(p+1)^2$. We sum with the old automorphism convention $2/|R_s^\times|$. Set $Z=0$ outside the stated conditions, including $B\le0$. Simultaneous negation of $w,n$ preserves the physical lift and the line labels and reverses the marking character. Thus $Z(B,-n)=-Z(B,n)$.

For **each** $v\in\mathbf F_p^\times$ the series
$$
                 \sum_{k_0\ge1} X^{k_0}
                 \sum_{n\equiv v\bmod p} Z(pqk_0-a n^2,n)             \tag{1}
$$
is a linear combination modulo $p^m$ of reductions of cusp forms at $\Gamma_1(M_0)$ in weights
$$
                    2+j p^H,\qquad j=1,3,\ldots,p-2,                \tag{2}
$$
for every sufficiently large even $H$. These forms are understood as sections over the indicated finite coefficient ring. Their explicit construction uses no factor $p$ or $q$ in the descended level. A nonzero coefficient in (1), including a nonunit, implies finiteness of the entire usual $\Sha(E/\mathbf Q)[p^\infty]$.

## Odd degrees tending to zero

Write $W=W(k)$ with an unramified enlargement for any necessary prime-to-$p$ roots of unity. On the unit chart put $D=u^2+pbc$, $r=\sqrt D\equiv u\bmod p$, $x=-b/(u+r)$. We need an approximation slightly different from the even-degree one of [the all-depth ternary calculation](../notes/2026-12-12-all-witt-depths-of-the-full-heegner-derivative-on-the-same-study-prime-quaternion-lattice.md). For $L=j p^H$ the solid harmonic of degree $L$ for $x^i$ is again
$$
 H_{L,i}=(-1/2)^i b^i\sum_{0\le t\le(L-i)/2}
       \frac{(-1)^t}{4^t}
       \frac{\binom{L-i}{2t}\binom{2t}{t}}{\binom{t+i}{i}}\,
                      p^t u^{L-i-2t}(bc)^t.                         \tag{3}
$$
Now $L$ tends $p$-adically to **zero**. The function $x^i$ itself is harmonic for the inverse-form Laplacian by the isotropic gradient identity in the ternary calculation. Consequently at $L=0$ the coefficient recurrence in (3) gives the series of $x^i$ on the unit chart after its leading factor is removed. More explicitly, the comparison series for $r^L x^i$ after removing $(-1/2)^i b^i u^{L-i}$ is
$$
              (1+z)^{L/2}\left(2/(1+\sqrt{1+z})\right)^i,
                                  \qquad z=pbc/u^2.
$$
Its coefficients are integral, polynomial over $\mathbf Q$ in $L$ at each fixed order, and at zero they have the same harmonic recurrence and initial coefficient one. The terms in (3) have valuation at least $t-i\log_p(t+i+1)$ before the remaining integral factors. Thus truncating both tails first and then taking $H$ large proves $H_{L,i}=r^Lx^i\bmod p^m$ on this chart, with polynomial coefficients integral at $p$. On $p\mid u$ all terms are zero to this precision, by the same tail bound and the powers of $u$ at bounded $t$.

For each actual marked $q$-line quotient use the polynomial in $x$ of the all-depth Witt calculation for its point reading. The degrees are bounded before choosing $q$ by that calculation. Apply (3) linearly to it. For the transported CM action this is the same construction in the transported crystal frame, since the isogeny is prime to $p$. Both the branch $r$ and its residual diagonal entry are preserved in corresponding frames. On $\mathcal L_s^+$ at a unit we have
$$
                         r^L=[\kappa n]^j\bmod p^m,                  \tag{4}
$$
where brackets denote Teichmüller lifts. Indeed $H$ is even, $k$ has degree two, and $p^H$ kills principal units at the prescribed precision. We use the enlarged field for coefficients, while $r$ itself belongs to $W(k)$. The resulting homogeneous polynomial is harmonic for the quaternary form too, since it is independent of the unary coordinate. Choose global harmonic approximations at the required precision on the lattice, as in the ternary construction. At each source we have thus obtained integral polynomial weights for the individual lines before inserting the finite logarithm.

## Descent at the auxiliary prime over a finite ring

We give the details needed beyond the residue field. Work over a sufficiently large unramified coefficient ring modulo $p^m$. The permutation module on the $q+1$ lines has the free sum-zero quotient by constants, since $q+1=0$ and a constant vector is primitive in the sum-zero module. On a nonsplit shell the additive logarithm vector has sum zero, since each residue occurs equally often and $p$ is odd. Its class is independent of its origin. The quotient-valued nonsplit weight at a matrix $A$ and unary residue $t$ is the logarithm for root $t\sqrt a$ when $t\ne0$ and $A^2=a t^2 I$, zero otherwise.

The Fourier calculation (3) of [the finite Weil weights](../notes/2026-12-11-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md) holds over this coefficient ring. For detail, on a split shell the torus order $q-1$ is a unit. On a nonsplit shell the regular action identifies invariant classes with additive homomorphisms to the coefficient ring, freely generated by the chosen logarithm. On nilpotent and zero shells the unipotent order $q$ is a unit and its invariants in the quotient vanish by the affine orbit and the fixed point. These are free shell coordinates. Split invariance follows by the same triangular-matrix Fourier sum. In the quotient the proof by Gaussian completion, additive inversion and the Salié identity uses only units $2,q$ and the Gauss sum, whose square is a signed $q$. The coefficient equalities (5) there use only equality on intersecting subsets and oddness. Thus the odd kernel is a scalar times the sine difference there. That scalar is a unit, because the induced Fourier operation is invertible by its square and every entry would otherwise vanish modulo the maximal ideal. The final Gaussian completion gives the same scalar $-q$. This proves the claimed formula without lifting an equality of reduced matrices by assumption.

Accordingly the four-variable finite Fourier inversion fixes the weight modulo constants and the split shell differences, by the computation with determinant character $-1$ in the fixed weight-three test. The constant errors vanish after contraction: at $p\mid u$ the polynomials vanish pointwise, and at units the factor in (4) is common to all targets and the full neighbor trace is $a_q(E)=0$ up to fixed cusp torsion. For split errors the two eigenlines give horizontal ideal translations. At fixed $n,B$, old marking and optimal order they permute the complete orbit preserving the selected $p$-type and its factor (4). Their difference sums to zero. These cancellations also apply to the fractional exponents in the transformed expansion.

The lattice with the old marking kernel has level dividing $M_0$ and is self-dual at $p$ by the local calculation of the fixed weight-three test. Using its $q$-multiple with form $Q/q$ gives the initial modular series of weight $L+2$. The same finite inversion, phases and old scalar transformations now show invariance modulo $p^m$ on $\Gamma_1(M_0)$, with the marking character on the old scalar action. To be precise, use the full-level curve of prime-to-$p$ level $M_0q$ with prescribed pairing. All cusp expansions are integral by the lattice transformation and self-duality at $p$. The $q$-expansion principle gives equality of the sections modulo $p^m$, also by induction on $m$ from the reduced principle using flatness. Descent on the open curve is finite étale descent, with no division by the order of its group. Regularity and cuspidality extend by the local parameters at the cusps. This is the same descent as in the fixed-level construction over the thicker base.

## Recovering a single unary residue

By (4) the coefficient of the descended form in weight $L+2$ is
$$
                    \sum_n [\kappa n]^j Z(pqk_0-a n^2,n).
$$
Divide by $[\kappa]^j$. The characters $[n]^j$ for odd $j$ are exactly the odd characters of $\mathbf F_p^\times$. Since $p-1$ is invertible and the coefficient function grouped by $n\bmod p$ is odd, Fourier inversion gives (1). In particular one may read a single signed residue, without pooling different residue pairs.

Finally, group each term in $Z$ by the old marking and optimal intersection order. At each the sum is the complete derivative for the indicated type. For an imprimitive vector the rescaling is a unit at $p,q$ and at the marking primes on the support. Tracing away the extra conductor gives a sum of translates at conductor $q$ by the Hecke norm relations; the cyclic derivative and complete Hilbert sum are invariant under those translations modulo $p^m$. Thus nonzero in (1) implies a nonzero complete one-prime Kummer class for a fundamental field. The finite-level signed argument of the all-depth ternary calculation then excludes an infinite usual primary. This leaves the nonvanishing of at least one of the actual separated sums at unbounded study primes.

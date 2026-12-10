# A rational scalar in the full convolution of the original quaternionic and theta rows

Keep the original comparison pair $T=E_{225}$, $R=E_{5625}$ and a sufficiently large inert study prime $p$. Write $P_{T,h},P_{R,h}$ for the raw centered Laurent rows of the [definite table](2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md), and $b_h^{C,B},b_h^{C,C},b_h^{B,B}$ for the actual ordered pairs of [the full old theta graphs](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). The section $C$ is the spherical degree-$90$ numerator. The original graph reference $B=(x\sigma^2)^{45}$ has $B(0)=1$. The arithmetic reference is the different section
$$
 R_0=a_{5625}/a_{5625}(0),\qquad R_0(0)=1,
$$
on the same degree-$90$ line; its actual vectors, including the opposite cubic at five, are given in [the scalar-five comparison](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). In a common invariant frame set
$$
 F=D_C/D_B,\qquad F_0=D_C/D_{R_0},\qquad U=D_{R_0}/D_B .
$$
Here all $D$ are coordinates of the tame sums. The two denominators have augmentation $r=p+1$, so $U$ is an integral Iwasawa unit with $U(0)=1$, $F=UF_0$, and $F'(0)=F_0'(0)$.

The generator is the same pro-$p$ unit $g=(1+p\delta)/(1-p\delta)$ in the norm-one coordinate using local Hilbert 90, and the centered quaternionic coordinate is taken in that generator. Reversing the Artin marking consistently gives the same comparison. Neither list of rows is being identified pointwise with the other.

There is a fixed $\kappa\in\mathbf Q^\times$ such that for each retained $p$ one choice $\kappa_p\in\{\kappa,-\kappa\}$ works at every depth $h\ge1$ in the identity
$$
      P_{T,h}*b_h^{R_0,R_0}=\kappa_p P_{R,h}*b_h^{C,C}
      \quad\hbox{in }\mathbf Q[\mathbf Z/p^{2h-1}].                \tag{1}
$$
The product is cyclic convolution on the entire wild group. In particular opposite frequencies, absent even-order-exponent characters and the augmentation are all treated in the same group ring. A change of the fixed relative section normalization changes the scalar in the indicated formulas. For the original graph reference the corresponding identity is
$$
 (U U^\iota)_h*P_{T,h}*b_h^{B,B}
       =\kappa_p P_{R,h}*b_h^{C,C},                                 \tag{1a}
$$
where the subscript is the image in the finite group ring over the coefficient ring.

## Comparing the two complex period formulas before signed interpolation

Use the actual trivial old toric lines in both definite representations, a common circle base with $j$ acting by inversion in the wild coordinate, and the same tame orbit divided by six. Write $\Theta_i(S)$ for the signed limits, where $S=X+X^{-1}-2$ and $Y=X-1$. If $\xi$ is a character of exact order $p^{2h-1}$ then the ratio of the two squared quaternionic periods is given by the complex ratio
$$
 c_1\ \frac{L(1,\bar\psi_T\xi)L(1,\bar\psi_T\xi^{-1})}
               {L(1,\bar\psi_R\xi)L(1,\bar\psi_R\xi^{-1})}.        \tag{2}
$$
Here and below ratios at a zero stand for their cross-multiplied identities. The constant $c_1$ is independent of $p,h,\xi$. The norm of the finite period vector, the local volume at $p$, the local primitive test matrix coefficient and the signed cyclotomic divisor are identical in both rows: at an inert good prime their spherical representations coincide and $a_p=0$. At the remaining good places the usual spherical factors are precisely the factors of the primitive numerator and denominator in (2). The actual toric test at each old nonsplit place is unchanged by $\xi$, including the order-two class of the uniformizer at three, and the archimedean test is fixed once. The automorphic norms and old local pairings left in the ratio are fixed nonzero scalars of the two representations. The base change of the CM induction has the two inverse-character factors displayed. The centered inversion symmetry and real old tests identify the squared absolute orbit readings with the literal squares of their real centered readings. These are the period formula and the cycle normalizations in [Burungale–He–Kobayashi–Ota, §3, Proposition 4.3 and Theorem 4.9](https://arxiv.org/pdf/2408.13932).

Independently use the complex one-variable Yang formula on the two scalar-five rows. With the real arithmetic normalization, use the quotient $F_0=D_C/D_{R_0}$ in the degree-ninety rigid frame. At $\alpha=\xi(g)$ the ratio of the true local/global unary theta readings is $F_0(\alpha-1)$, with inversion if both Artin conventions are reversed. This follows from the marked eigenfunctional and cancellation of its common frame in [the complete integral comparison](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). The dilation $[2]^*$ used on both sections in degree $360$ transports their common frame, and hence cancels exactly in this ratio. A global scalar chosen for $C$ is absorbed into the fixed normalization. We use the sections before applying any first-slot-only angular cutoff; an independently inserted cutoff would change the identity.

Each primitive Yang squared reading gives one central Hecke value. At $p$ the positive scalar-five Weil model, the vector norm $(p+1)p^{h-1}$, its stabilizer with its actual character, and the local correction are the same for both sections. At $2,3,5$ the original two fixed old vectors enter their respective old constants. At good split places the $\xi$-dependent Euler factors are kept, and the archimedean Gaussian is common. Complex conjugation on the two orbit readings has a common phase: on the selected displacement it sends $v$ to $-\bar v$, and on $t$ in its norm-one orbit it sends $t$ to $t^{-1}$. Reindexing by $-\bar v/v$ gives the same stabilizer multiplier for each section. Thus the quotient of absolute squares equals the square of the algebraic quotient up to a fixed normalization. These are precisely (4)–(8) and the paragraph before (9) of [the primitive wild comparison](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md), using [Yang, Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). In particular the *complex* ratio of single central values is
$$
   L(1,\bar\psi_T\xi)/L(1,\bar\psi_R\xi)=c_2 F_0(\alpha-1)^2.           \tag{3}
$$
Both sides here denote their matched algebraic specializations with fixed archimedean periods in $c_2$. One can equivalently use both copies of (3) before choosing embeddings. The two root displacement phases cancel separately at each character, and a common change of Artin convention interchanges the factors in their product. No Coates–Wiles evaluation occurs in (2) or (3).

Combining (2) and the two copies of (3) makes the ratio
$$
 \frac{\Theta_T(S)^2}
      {\Theta_R(S)^2\,F_0(Y)^2 F_0(\iota Y)^2},\qquad \iota Y=X^{-1}-1,
$$
the constant $c=c_1c_2^2$ on the primitive characters of this parity, independently of the study prime. One common nonzero specialization shows the combined constant is algebraic (all matched readings there are algebraic); the period formulas fix its same complex value before changing $p$. For each retained $p$ the functions are bounded after a scalar change and the reference theta reading has nonzero augmentation. Weierstrass preparation gives the cross-multiplied square identity in the power series ring. Since its fraction field is a field, after extending constants it gives
$$
 \Theta_T(S)=\kappa_p\Theta_R(S)F_0(Y)F_0(\iota Y)
   =\kappa_p\Theta_R(S)\frac{F(Y)F(\iota Y)}{U(Y)U(\iota Y)},
                 \qquad \kappa_p^2=c .                              \tag{4}
$$
The sign in (4) is common to all depths and frequencies at this $p$.

## Full cyclic convolution and descent of the scalar

The integral projection formula for both definite rows is
$P_{i,h}=(-1)^{h-1}C_h\Theta_i$ in the cyclic group algebra, with the same centered cyclotomic divisor $C_h$. For any two sections the graph identity uses their own angular coordinates, as shown by evaluation on every primitive eigenspace, its inverse, and the augmentation in [the all-depth graph calculation](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). In particular $b_h^{C,C}=F_0F_0^\iota b_h^{R_0,R_0}=FF^\iota b_h^{B,B}$ and $b_h^{R_0,R_0}=UU^\iota b_h^{B,B}$ in the finite group ring. Formula (4) now gives (1) and (1a) without inverting a finite cyclotomic divisor. In particular the choice between centered and ordinary monomials in the cyclotomic divisor has canceled on the two sides.

The normalized section $R_0$ is defined over $\mathbf Q$ in this frame. Here are the descent details. For a rational norm-one scalar $a$ integral with inverse at $2,3,5$, take the raw pullback and fiber trace of its polarization-preserving isogeny correspondence. Its two maps and its line identification, rigidified at the origin, are defined over $K$, since the CM endomorphisms are defined there. Use the unnormalized fiber sum for this assertion: a common normalization by the square root of the lattice index has no bearing on eigenspaces or ratios. The scalar acts in the old local Schrödinger spaces by the norm-one rotations, up to the same scalar in every line. This follows from covariance with every old Heisenberg translation; the auxiliary lattice scalar is nonzero for the norm-one rotation (equivalently take the split auxiliary denominators and the common unramified spherical factor). The eigenvalue on $C$ belongs to $K$ since $C$ is the rational six-sigma section. The ratio of the eigenvalues on $R_0$ and $C$ lies in $\mu_3\subset K$: their true local torus characters differ by the cubic Kummer character of $5$, up to inversion, with the common oscillator splitting and common outside-old factors removed. These raw operators therefore specify eigenvalues over $K$ on $R_0$. At each of $2,3,5$ the two norm-one tori in the local $U(1)\times U(1)$ correspondence are nonsplit. A character that occurs has a one-dimensional eigenspace on the oscillator: the commuting partner is itself a torus and local theta correspondence has multiplicity one. One can equally use the low dyadic line, the unique conductor-four orbit at three with its specified coefficients, and the opposite cubic line at five in the displayed scalar-five calculation. Rational norm-one scalars are dense in the product of these local tori by the rational parametrization, and a finite set suffices to separate the prescribed characters on the finite old space. The resulting common eigenline is thus defined over $K$. Its vector with value one at zero is defined over $K$. The conjugation calculation in the scalar-five comparison fixes the real normalized section: the high coefficients at $3$ obey $\gamma(\bar k)=\overline{\gamma(k)}$, and the finite waves at $2$ and $5$ are real. This proves the asserted descent.

Both same-slot graph rows are rational coefficient by coefficient. They initially lie in $K$ and satisfy $\overline{b_h^{A,A}(j)}=b_h^{A,A}(-j)$ for $A=C,R_0$ (also for $A=B$), by conjugating the two rigidified sections. They are even as well: in the complete sum with graph slope $\vartheta$ the swap of the two coordinates gives the sum with slope $\vartheta^{-1}$, by the bijection $x\mapsto\vartheta x$ on $\mathcal O_K/p^h$. One may take the old lifted value $\vartheta x$ as lift of the new first coordinate: changing $\vartheta^{-1}\vartheta$ by a multiple of $p^{2h}$ gives no extra fiber phase, by the slope and lift invariance in (1) of the full old graph proof. Inversion sends $\theta_0\epsilon g^j$ to another slope of index $-j$, since $N\theta_0=-1$ and $\theta_0^{-2}\in\mu_{p+1}$. Thus conjugation fixes every coefficient. Both definite rows have rational integer coefficients. At sufficiently deep primitive characters at least one coefficient of $P_{R,h}*b_h^{C,C}$ is nonzero, since the bounded nonzero signed series of both rows have only finitely many zeros and the common primitive cyclotomic divisors do not vanish. Equation (1) therefore gives $\kappa_p\in\mathbf Q^\times$ by division of two rational coefficients. This proves that $c$ itself is the square of a rational number and establishes the fixed two-element set in the statement, independently of the selected embeddings.

## A fixed square class for the two different raw moments

Write $f_R(1)$ for the rational root value in the chosen definite reference, $r=p+1$ and
$$
 A_{p,h}=(-1)^{h-1}p^{1-h}\sum_{k=1}^{(p^{2h-1}-1)/2} k^2 h_h(k),
 \qquad B_{p,h}=p^{1-h}\sum_{j\in I_{p^{2h-1}}}j\,b_h^{C,B}(j).
$$
Here $I_n$ denotes the symmetric set of integer representatives modulo odd $n$, and $h_h$ is the original normalized tame row of the target definite table. The first signed congruence gives $A_{p,h}\equiv[S]\Theta_T\bmod p^h$. The directed graph congruence gives $B_{p,h}\equiv-rF'(0)\bmod p^h$. Also $B_{p,h}\in\delta\mathbf Q$ by conjugation with this symmetric lift; all fixed old denominators are allowed as in the graph formula. Since $\Theta_R(0)=-r f_R(1)/6$, taking the $S$-linear coefficient in (4) yields, for sufficiently large retained primes,
$$
          A_{p,h}\equiv
                \frac{\kappa_p f_R(1)}{6(p+1)}\,B_{p,h}^{\,2}
                                                       \pmod{p^h}.   \tag{5}
$$
Indeed $F_0(Y)F_0(\iota Y)=-F_0'(0)^2S+O(S^2)$ and $F_0'(0)=F'(0)$. Thus the $B_{p,h}$ in (5) still uses the original $b_h^{C,B}$, at every depth and the stated precision. No identification of the two full reference spectra is needed at first order. Exclude the finitely many prime divisors of the fixed rational constants when reading square classes. For $p\equiv5\bmod12$ the sign of $\kappa_p$ is itself a square modulo $p$, while $\delta^2=-3$ is a nonsquare. Thus all nonzero first moments $A_{p,1}\bmod p$ are in the quadratic coset determined by the one fixed rational number $-3\kappa f_R(1)/6$. Formula (5) allows either side to vanish. It does not imply that a nonzero first moment occurs for infinitely many study primes.

**Correction to the original version.** The original full-spectrum comparison used the frame $B$ in the arithmetic-reference slot in (1), (3) and (4). The primitive Yang period in that slot uses $R_0$. Equations (1), (1a), (3) and (4) above give the two full-spectrum identities with their actual references. The identity $U(0)=1$ supplies the original first-moment consequence (5).

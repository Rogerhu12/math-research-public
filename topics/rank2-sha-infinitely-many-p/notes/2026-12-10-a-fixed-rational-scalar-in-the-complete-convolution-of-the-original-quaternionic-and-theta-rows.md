# A rational scalar in the full convolution of the original quaternionic and theta rows

Keep the original comparison pair $T=E_{225}$, $R=E_{5625}$ and a sufficiently large inert study prime $p$. Write $P_{T,h},P_{R,h}$ for the raw centered Laurent rows of the [definite table](2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md), and $b_h^{C,B},b_h^{C,C},b_h^{B,B}$ for the actual ordered pairs of [the full old theta graphs](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). The generator is the same pro-$p$ unit $g=(1+p\delta)/(1-p\delta)$ in the norm-one coordinate using local Hilbert 90, and the centered quaternionic coordinate is taken in that generator. Reversing the Artin marking consistently gives the same comparison. Neither list of rows is being identified pointwise with the other.

There is a fixed $\kappa\in\mathbf Q^\times$ such that for each retained $p$ one choice $\kappa_p\in\{\kappa,-\kappa\}$ works at every depth $h\ge1$ in the identity
$$
      P_{T,h}*b_h^{B,B}=\kappa_p P_{R,h}*b_h^{C,C}
      \quad\hbox{in }\mathbf Q[\mathbf Z/p^{2h-1}].                \tag{1}
$$
The product is cyclic convolution on the entire wild group. In particular opposite frequencies, absent even-order-exponent characters and the augmentation are all treated in the same group ring. A change of the fixed relative section normalization changes the scalar in the indicated formulas.

## Comparing the two complex period formulas before signed interpolation

Use the actual trivial old toric lines in both definite representations, a common circle base with $j$ acting by inversion in the wild coordinate, and the same tame orbit divided by six. Write $\Theta_i(S)$ for the signed limits, where $S=X+X^{-1}-2$ and $Y=X-1$. If $\xi$ is a character of exact order $p^{2h-1}$ then the ratio of the two squared quaternionic periods is given by the complex ratio
$$
 c_1\ \frac{L(1,\bar\psi_T\xi)L(1,\bar\psi_T\xi^{-1})}
               {L(1,\bar\psi_R\xi)L(1,\bar\psi_R\xi^{-1})}.        \tag{2}
$$
Here and below ratios at a zero stand for their cross-multiplied identities. The constant $c_1$ is independent of $p,h,\xi$. The norm of the finite period vector, the local volume at $p$, the local primitive test matrix coefficient and the signed cyclotomic divisor are identical in both rows: at an inert good prime their spherical representations coincide and $a_p=0$. At the remaining good places the usual spherical factors are precisely the factors of the primitive numerator and denominator in (2). The actual toric test at each old nonsplit place is unchanged by $\xi$, including the order-two class of the uniformizer at three, and the archimedean test is fixed once. The automorphic norms and old local pairings left in the ratio are fixed nonzero scalars of the two representations. The base change of the CM induction has the two inverse-character factors displayed. The centered inversion symmetry and real old tests identify the squared absolute orbit readings with the literal squares of their real centered readings. These are the period formula and the cycle normalizations in [Burungale–He–Kobayashi–Ota, §3, Proposition 4.3 and Theorem 4.9](https://arxiv.org/pdf/2408.13932).

Independently use the complex one-variable Yang formula on the two scalar-five rows. With the original real normalization, let $F=D_C/D_B$ be the degree-ninety angular quotient in the common rigid frame. At $\alpha=\xi(g)$ the ratio of the true local/global unary theta readings is $F(\alpha-1)$, with inversion if both Artin conventions are reversed. This follows from the marked eigenfunctional and cancellation of its common frame in [the complete integral comparison](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). The dilation $[2]^*$ used on both sections in degree $360$ transports their common frame, and hence cancels exactly in this ratio. A global scalar chosen for $C$ is absorbed into the fixed normalization. We use the sections before applying any first-slot-only angular cutoff; an independently inserted cutoff would change the identity.

Each primitive Yang squared reading gives one central Hecke value. At $p$ the positive scalar-five Weil model, the vector norm $(p+1)p^{h-1}$, its stabilizer with its actual character, and the local correction are the same for both sections. At $2,3,5$ the original two fixed old vectors enter their respective old constants. At good split places the $\xi$-dependent Euler factors are kept, and the archimedean Gaussian is common. Complex conjugation on the two orbit readings has a common phase: on the selected displacement it sends $v$ to $-\bar v$, and on $t$ in its norm-one orbit it sends $t$ to $t^{-1}$. Reindexing by $-\bar v/v$ gives the same stabilizer multiplier for each section. Thus the quotient of absolute squares equals the square of the algebraic quotient up to a fixed normalization. These are precisely (4)–(8) and the paragraph before (9) of [the primitive wild comparison](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md), using [Yang, Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). In particular the *complex* ratio of single central values is
$$
   L(1,\bar\psi_T\xi)/L(1,\bar\psi_R\xi)=c_2 F(\alpha-1)^2.           \tag{3}
$$
Both sides here denote their matched algebraic specializations with fixed archimedean periods in $c_2$. One can equivalently use both copies of (3) before choosing embeddings. The two root displacement phases cancel separately at each character, and a common change of Artin convention interchanges the factors in their product. No Coates–Wiles evaluation occurs in (2) or (3).

Combining (2) and the two copies of (3) makes the ratio
$$
 \frac{\Theta_T(S)^2}
      {\Theta_R(S)^2\,F(Y)^2 F(\iota Y)^2},\qquad \iota Y=X^{-1}-1,
$$
the constant $c=c_1c_2^2$ on the primitive characters of this parity, independently of the study prime. One common nonzero specialization shows the combined constant is algebraic (all matched readings there are algebraic); the period formulas fix its same complex value before changing $p$. For each retained $p$ the functions are bounded after a scalar change and the reference theta reading has nonzero augmentation. Weierstrass preparation gives the cross-multiplied square identity in the power series ring. Since its fraction field is a field, after extending constants it gives
$$
       \Theta_T(S)=\kappa_p\,\Theta_R(S)F(Y)F(\iota Y),
                       \qquad \kappa_p^2=c .                         \tag{4}
$$
The sign in (4) is common to all depths and frequencies at this $p$.

## Full cyclic convolution and descent of the scalar

The integral projection formula for both definite rows is
$P_{i,h}=(-1)^{h-1}C_h\Theta_i$ in the cyclic group algebra, with the same centered cyclotomic divisor $C_h$. The exact finite graph identity is
$b_h^{C,C}=F(Y)F(\iota Y)b_h^{B,B}$ at the same marking. Hence (4) gives (1) on the whole ring, without inverting a finite cyclotomic divisor. In particular the choice between centered and ordinary monomials in the cyclotomic divisor has canceled on the two sides.

Both same-slot graph rows are rational coefficient by coefficient. They initially lie in $K$ and satisfy $\overline{b_h^{A,A}(j)}=b_h^{A,A}(-j)$ for $A=C,B$, by conjugating the two rigidified sections. They are even as well: in the complete sum with graph slope $\vartheta$ the swap of the two coordinates gives the sum with slope $\vartheta^{-1}$, by the bijection $x\mapsto\vartheta x$ on $\mathcal O_K/p^h$. One may take the old lifted value $\vartheta x$ as lift of the new first coordinate: changing $\vartheta^{-1}\vartheta$ by a multiple of $p^{2h}$ gives no extra fiber phase, by the slope and lift invariance in (1) of the full old graph proof. Inversion sends $\theta_0\epsilon g^j$ to another slope of index $-j$, since $N\theta_0=-1$ and $\theta_0^{-2}\in\mu_{p+1}$. Thus conjugation fixes every coefficient. Both definite rows have rational integer coefficients. At sufficiently deep primitive characters at least one coefficient of $P_{R,h}*b_h^{C,C}$ is nonzero, since the bounded nonzero signed series of both rows have only finitely many zeros and the common primitive cyclotomic divisors do not vanish. Equation (1) therefore gives $\kappa_p\in\mathbf Q^\times$ by division of two rational coefficients. This proves that $c$ itself is the square of a rational number and establishes the fixed two-element set in the statement, independently of the selected embeddings.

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
Indeed $F(Y)F(\iota Y)=-F'(0)^2S+O(S^2)$. Exclude the finitely many prime divisors of the fixed rational constants when reading square classes. For $p\equiv5\bmod12$ the sign of $\kappa_p$ is itself a square modulo $p$, while $\delta^2=-3$ is a nonsquare. Thus all nonzero first moments $A_{p,1}\bmod p$ are in the quadratic coset determined by the one fixed rational number $-3\kappa f_R(1)/6$. Formula (5) allows either side to vanish. It does not imply that a nonzero first moment occurs for infinitely many study primes.

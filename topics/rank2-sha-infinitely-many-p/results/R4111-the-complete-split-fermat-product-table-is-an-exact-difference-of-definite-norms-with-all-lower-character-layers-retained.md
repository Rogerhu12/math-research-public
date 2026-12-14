# R4111 — The complete split Fermat product table is an exact difference of definite norms with all lower character layers retained

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-split-fermat-product-table-is-an-exact-difference-of-definite-norms-with-all-lower-character-layers-retained.md)。以下保留全部证明正文。

# The complete split Fermat product table is an exact difference of definite norms with all lower character layers retained

Let $q=19$ or $37$ and use the [integral weight-three table](../notes/2026-12-14-one-rational-integer-on-each-pure-wild-layer-recovers-the-original-quadratic-coefficient-through-the-weight-three-cm-hecke-recurrence.md) $X_n$ on $C_{p^n}$. Keep its original rank-two character $\nu$ and its full old Euler deletions. The ordinary primes and the normalization $D_*>0$ are those of that note. Write $*$ for simultaneous inversion of the group element and conjugation of the Eisenstein coefficients. Inflation between two consecutive coefficient tables means repeating each parent at its $p$ children. Its value at an inflated character is $p$ times the parent's value.

There are raw definite toric tables $T_n\in\mathcal O_K[C_{p^n}]$ with coefficients of absolute value $\ll_q p$, a fixed integral-denominator old Euler multiplier $P_n$ compatible under projection, and a fixed number $c_q\in\mathbf Q_{>0}$ such that
$$
 X_n+\operatorname{inf}X_{n-1}
   =c_q\bigl(Y_n-\operatorname{inf}Y_{n-1}\bigr),\qquad
 Y_n=(P_nT_n)(P_nT_n)^*.                                             \tag{1}
$$
Here $X_0=T_0=0$. All the nonprimitive characters are included. For the same raw $T_n$, let
$$
 D_n(u)=\sum_{j\bmod L}[u j]_L\,T_n(j),\qquad L=p^n,
$$
where $u$ is a unit and $[\,]_L$ denotes the centered representative. If the original Katz quadratic coefficient vanishes, then $D_n(u)\in p^n\mathcal O_K$ for every $n,u$. Thus its genuine positive norm is divisible by $p^{2n}$. For each $p,n$ a common $u$ for both curves and their parents gives
$$
                |D_n(u)|\ll p L^{3/2}\log(2L).                        \tag{2}
$$
The indicated $u$ is an existence choice among honest generators. The implication about divisibility holds at every generator.

## The finite periods

Take the Jacquet–Langlands transfer of the level-$27$ newform of the Fermat cubic $F_1$ to the definite quaternion algebra containing $K$ and ramified at $3,\infty$. Its weight is two, so its value on the definite set is a function. At $3$ use the toric line for the trivial local character. The fixed cubic twists at $q$ are cubes in $\mathbf Q_3$; the varying odd $p$-power character is also trivial on $K_3^\times$ since it is unramified there and a ramified quadratic uniformizer has square in $\mathbf Q_3^\times$. The line and this fixed old vector can be taken over $\mathbf Q$: all good Hecke eigenvalues are rational, the relevant compact invariants are rational conditions, and the local toric character at $3$ is trivial. Fix an integral scaling. The place $3$ is the only finite place at which the base change local sign is negative, as also follows from [Burungale, He, Kobayashi and Ota, *Hecke $L$-values, definite Shimura sets and mod $\ell$ non-vanishing*, Lemma 3.2](https://pure.mpg.de/rest/items/item_3644727_2/component/file_3644728/content). Ramification of the varying characters at split primes preserves the definite algebra.

At $q$ choose a split outward point of conductor $q$. At $p$ choose consecutive vertices on one fixed outward ray from the split CM apartment, of conductor $p^{n+1}$. Sum the integral vector on the ring class group of conductor $q p^{n+1}$, weighting by $\nu$ and recording the wild class in $C_{p^n}$. This gives $T_n$. Its coefficient is bounded by a constant times $p-1$ because the discarded torus quotient consists of the bounded old part at $q$ and the $p-1$ tame classes at $p$, modulo global CM units. Class number one removes an additional ideal-class factor. Choices of base ray translate all layers compatibly. The projection at the trivial wild character is zero at every level: the $\nu$-toric period is identically zero on the global representation since its central base-change $L$-value has the rank-two zero. This also follows by the global Waldspurger identity for arbitrary pure vectors.

For a primitive character of order $p^n$, the explicit formula gives
$$
 p^{n+1}\frac{\ell_\nu(\chi)\ell_{\nu^{-1}}(\chi^{-1})}{a_0^2}
                   = c_q' |P_n(\chi)T_n(\chi)|^2.                    \tag{3}
$$
We detail the normalizations. In [Cai, Shu and Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Theorem 1.10](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), the ring class conductor is $c=q p^{n+1}$, coprime to $27$, and the finite toric period is a sum over classes. Its square is divided by $c$, by the fixed norm of the vector and by the square of the unit index. The test vector at $q,p$ is obtained by moving the spherical vertex to the vertex of the indicated conductor. Conjugating the maximal order this way preserves its volume and the norm. Both split factors are ramified at the primitive local character. Thus all factors at the varying $p$ are accounted for by the displayed $p^{n+1}$, with no adjoint correction. At $3$ the local data and the omitted factor are fixed. The base-change $L$-value splits as $L(D\nu\chi,1)L(D\nu^{-1}\chi^{-1},1)$ by conjugation of the second Hecke factor. It has the common real period convention after division by $a_0^2$.

For the fully imprimitive tables, let $r$ be the other old split prime in $\{19,37\}$ and choose $\mathfrak r\mid r$. With $z_n=[\mathfrak r]\in C_{p^n}$ after projection of its Artin symbol, put
$$
 P_n=(1-D(\mathfrak r)\nu(\mathfrak r)z_n/r)
       (1-D(\mathfrak r)\nu^{-1}(\mathfrak r)z_n^{-1}/r).
$$
The four removed local terms for the pair of rows are precisely $P_n(\chi)\overline{P_n(\chi)}$: conjugating replaces $\mathfrak r$ by $\bar{\mathfrak r}$. The complex absolute values of the two local roots divided by $r$ are $r^{-1/2}$, so $P_n(1)\ne0$ and its value is a local unit at all sufficiently large $p$. This multiplier commutes with transfer, since its Artin elements project compatibly.

Finally $c_q'>0$ is rational. Apply the same theorem to the passive unramified-at-$q,p$ period over the maximal order, using the same rational vector. It is nonzero since $L(D,1)\ne0$ and is rational since it is a sum of rational values. This divides out the common Petersson and CM period scales. The remaining factors in the quotient are rational. In particular, the change of $c$ after the displayed $p^{n+1}$ is $1/q$, the ratio of the squared unit indices is $9$ (the order for $c>1$ has only the rational units), and the passive old Euler products are rational. All old vector norms, if different fixed rational scalings were used, are rational in the definite height pairing. These observations prove (3) with the same constant in every $p,n,\chi$.

At a character of exact order $p^k$ with $k<n$, the projection of the spherical period along the tree gives
$$
 T_n(\chi)=h_{n-k}T_k(\chi),\qquad
 h_d=\sum_{i=0}^d\pi^i\bar\pi^{d-i}.
$$
Indeed summing the $p$ outward children is the adjacency sum minus the incoming parent. For the first step above the character's conductor the incoming term sums to zero by primitivity; after that the incoming contribution is $p$ times its value two levels back. Thus the coefficients are $h_0=1$, $h_1=a_p(F_1)$ and $h_d=a_p h_{d-1}-p h_{d-2}$. For the weight-three coefficients $B_d$ of the preceding note,
$$
              h_d^2-p h_{d-1}^2=B_d+p B_{d-1}
$$
with negative suffixes taken as zero. This follows by expanding the two geometric sums. Testing (1) at each character now proves it, with $c_q=D_*c_q'$. At the trivial character all terms vanish. No integral projector to a single primitive layer has been used.

## Divisibility on both CM lines

Inversion of the torus conjugates the old cubic weight. More explicitly choose a rational quaternion $J$ normalizing $K$ by conjugation, with $J^2=-1$, in the model $K+KJ$ for the algebra. It is an order unit outside $3$ in the original standard maximal lattices. At the old bad place the local $K_3^\times$-invariant toric test line is preserved by $J$, so its action is a sign. At $q$ the conjugate of the selected outgoing direction belongs to the same orbit under the split unit torus. At $p$ the conjugate of the full outgoing ray likewise differs by one split unit, independent of the depth: the boundary slopes are units and the torus acts by multiplication on them. Left translation by rational $J$ and these local reidentifications in the class sum yield, compatibly at all finite levels,
$$
                       T_n^*=\epsilon [z_n']T_n.                       \tag{4}
$$
Here $\epsilon$ is the fixed toric sign times the value of the cubic character on the old unit and $z_n'$ is the wild projection of the unit relating the rays. This uses the whole tame projection; changing the base ray replaces $z_n'$ by the corresponding translated phase.

Let $\alpha=\bar\pi$ be the unit root and put $M_n=\alpha^{-(n+1)}(T_n-\alpha^{-1}\operatorname{inf}T_{n-1})$ and $M_0=0$. The same calculation with the adjacency operator shows $\operatorname{pr} M_n=M_{n-1}$. This gives an integral measure $M$. Define $M^c$ by the same stabilization of $T_n^*$ using the **same** unit root, so (4) says that $M^c$ is a unit multiple and group translate of $M$. At primitive characters the parent is annihilated. Equations (3) and the ordinary interpolation of the original product therefore identify that product with a nonzero scalar times $P P^* M M^c$ on the wild group. Equality on complete primitive orbits determines a bounded measure: in a finite coefficient field this follows from Weierstrass preparation, or directly by summing the valuations of its zeros in the open unit disk. The augmentation of $M$ is zero. Since $P(1)\ne0$, vanishing of the original quadratic coefficient forces the linear coefficients of both $M$ and $M^c$ to vanish. The local CM period in the scalar plays no role in this implication.

At each finite level the first moment of $M_n$ is then zero modulo $L$, since the function $j$ is well defined modulo $L$. The corresponding moment for an inflation is $p$ times the parent moment modulo $L$: the shifts sum to $p^{n-1}p(p-1)/2$. Induction gives $D_n(1)\equiv0\bmod\pi^n$ since $p/\alpha=\pi$. Applied to $T_n^*$ this also gives $\overline{D_n(1)}\equiv0\bmod\pi^n$, using the centered representatives. This proves full divisibility by the rational $p^n$ in $\mathcal O_K$. Replacing the generator by any unit preserves the assertion.

## A small representative for both rows

For $m=p^a$ let $f_m(z)=[z]_m$ on the units. Its mean is zero. Every normalized multiplicative Fourier coefficient is $O(\sqrt m\log(2m))$. For a primitive character, expand the centered sawtooth on the full additive group: its nonconstant normalized coefficients are $O(m/|h|)$ at centered frequency $h$. In the normalized multiplicative transform the resulting Gauss sums have absolute value at most $\sqrt m/\varphi(m)$. For an imprimitive character of conductor $d\mid m$, the sum of the centered lifts of a given $z\bmod d$ is exactly $(m/d)[z]_d$; hence its normalized coefficient equals the one at $d$. This proves the uniform estimate.

Decompose the arguments of $D_n$ according to $j=(L/m)z$ with $z\in(\mathbf Z/m)^\times$. On the latter group the multiplicative convolution of the bounded coefficient table with $f_m$ has unnormalized root mean square $\ll_q \varphi(m)p\sqrt m\log(2m)$ by Plancherel. Multiply by $L/m$ and sum the geometric series over $m\mid L$ to obtain the root mean square in (2), over actual $u\in(\mathbf Z/L)^\times$. The reductions of $u$ at parent levels are uniform. Averaging the sum of the squared normalized bounds supplies a single $u$ for the two rows and both parents. The resulting norm bound is $O(p^2 L^3\log^2(2L))$. The bad-center divisibility is $L^2$ and does not contradict this real bound.

# Balanced lifting of the definite rows, the first and last wild digits, and the failure of periodicity

Keep the single primitive integral $182$-coordinate definite table $f$ for $E:y^2=x^3+225$ and the inert prime $p>5$ of [the integral quadratic moment theorem](2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md). Let $N_m=p^{2m-1}$, $I_n=[-(n-1)/2,(n-1)/2]\cap\mathbf Z$ for odd $n$, and set
$$
 P_m(X)=\sum_{k\in I_{N_m}}h_m(k)X^k,\qquad S=X+X^{-1}-2 .
$$
All congruences for $\Theta(S)$ use its original even-sphere sign, with $P_1=U_1$. We show that its reduction modulo $p$ recovers its full integral lift. For every generator of the wild group this reduction is nonrational as a power series in $X-1$. We also give a formula for the next digit of the usual Selmer test that involves only the first and last wild digits. The nonrationality concerns arbitrarily large angular orders and holds independently of the order of the original series at the augmentation.

## Exact lifting and a two-digit correlation

Put $\phi_j(X)=\sum_{a\in I_p}X^{a p^{j-1}}$, $C_m=\prod_{j=1}^{m-1}\phi_{2j}$. In the cyclic group algebra of order $N_m$ one has the integral equality
$$
   P_m(X)=(-1)^{m-1}C_m(X)\Theta(S).                                \tag{1}
$$
Indeed the difference $\Theta-U_m$ in the signed construction is divisible by $S\prod_{a=1}^m\phi_{2a-1}$. Multiplying by $C_m$ gives a multiple, up to a unit monomial, of $(X-1)(X^{N_m}-1)$. The substitution in the finite group algebra converges $p$-adically.

The normalized tame orbit contains $(p+1)/6$ weights, each of absolute value at most two, as certified by the [primitive integral table](2026-12-10-gaussian-reflections-of-the-original-first-wild-rows-and-the-integral-comparison-at-thirteen.md). Thus $|h_m(k)|\le(p+1)/3<p/2$. Reduce (1) modulo $p$ and take the balanced integer lift of each of its cyclic coefficients. This recovers $P_m$ exactly. Division by $C_m$ in the Laurent polynomial ring and the signed inverse limit now recover $\Theta$. In particular the characteristic-zero lift is unique among signed rows satisfying this same size bound. The corresponding lifting operation is nonlinear.

For $m\ge2$ put $n=p^{2m-3}$ and write the centered integer representatives uniquely as $k=r+ns+npt$ with $r\in I_n$ and $s,t\in I_p$. The last child sum is exactly
$$
       \sum_{t\in I_p} h_m(r+ns+npt)=-h_{m-1}(r)
$$
by the one-step spherical recursion at a vertex of depth $2m-1$: all its forward children sum to the negative of its parent because $a_p=0$. Let $M_m=\frac12\sum_k k^2h_m(k)$ and $a_m=(-1)^{m-1}p^{1-m}M_m$. Expanding the square and using $\sum_{s\in I_p}s=0$ and $\sum_r h_{m-1}(r)=0$ gives exactly
$$
 M_m+pM_{m-1}
 =np\sum_{r,s,t}(r+ns)t h_m(r+ns+npt)
   +\frac{n^2p^2}{2}\sum_{r,s,t}t^2 h_m(r+ns+npt).
$$
Consequently the increment of the integral moment has digit
$$
 \frac{a_m-a_{m-1}}{p^{m-1}}
    \equiv (-1)^{m-1}\sum_{r,s,t}(r\bmod p)t\,h_m(r+ns+npt)\pmod p. \tag{2}
$$
All intermediate digits in the sum are unweighted. If $p^{m-1}\mid a_{m-1}$, the new test $p^m\mid a_m$ requires the right side of (2) to cancel $a_{m-1}/p^{m-1}$ modulo $p$. This retains the carry from the preceding sphere.

## No fixed displacement is an asymptotic period

Fix $p$ and any wild generator $\gamma$. For every nonzero integer $L$ the proportion of $k\in\mathbf Z/N_m$ for which
$$
                       h_m(k+L)\ne h_m(k)                              \tag{3}
$$
has positive lower limit as $m\to\infty$. The bound may depend on $p,L$ and $\gamma$.

We use [Cornut–Vatsal, *CM Points and Quaternion Algebras*, Definition 2.8 and Theorem 2.9](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf). Take $P=p$, the totally definite discriminant-three algebra, and the collection with single member $S_0=\varnothing$. The finite adelic test is our actual class function, with the other finite places fixed and a compact open subgroup fixing it. On the Galois side take the image of an open subgroup of the finite ideles of $K$ with wild local units at $p$ and other unit components sufficiently small to fix the tests. Its image is an open compact subgroup by class field theory. At the CM points used here the progress through the $p$-isogeny class has local conductor exponent $2m\to\infty$, so it escapes compact subsets at fixed level. Haar average over this Galois subgroup is precisely the uniform average in the wild coordinate: away from $p$ the base marks are the identity and the chosen local units fix the tests. At the finitely many places of any further fixed translate the subgroup may be shrunk in advance. Centering the orbit by a tame or wild element in the source just permutes uniform coordinates. The $p$-rationality criterion in Definition 2.8 is precisely membership of the local projective representative in $K^\times\mathbf Q_p^\times/\mathbf Q_p^\times$.

The tame group $D$ at $p$ has order $p+1$. Its projectively rational torsion is the order-six subgroup $D_0$ generated by $\omega,\delta$. Indeed $z\mapsto z/\bar z$ on rational representatives lands in $K^\times$, whose torsion is $\mu_6$; the indicated elements realize all six. Write $D/D_0$ using any lifts. Each $h_m(k)$ is the sum of the values of $f$ at the corresponding translates. The joint limiting law for any set of distinct classes modulo $p$-rationality is the product of the invariant laws on the norm fibers, by Theorem 2.9. More explicitly one may use the norm-one adelic fiber as a compact probability space $X_0$ after passage to right stabilizers. All component labels in these averages have the same image at the test level as the identity: determinants $p^{2m}$ are squares and can be removed by the local center, and the local norms of units at $p$ are absorbed by the spherical stabilizer. Right translates supported away from $p$ used below can be tested on this same fiber, shrinking the right stabilizer if necessary. Locally constant nonempty open sets in the fiber have positive measure.

The restriction of $f$ to this fiber is nonconstant. Its root value is zero. One of the radius-two vertices at $17$ has nonzero value by the [complete first-circle certificate](2026-12-10-an-all-prime-order-comparison-and-three-complete-first-wild-spheres.md). The determinant at $17$ is $17^2$ up to a unit in the spherical stabilizer, so this vertex also has a representative in the identity norm fiber. This supplies a fixed nonzero value for the fiber test at every study prime.

If $\gamma^L$ is not in the product of the rational projective subgroup with $D$, the two lists of tame translates are disjoint modulo $p$-rationality. Their component variables are independent in the limit. Since $f$ is nonconstant on $X_0$, the two independent identically distributed sums differ with positive probability. This proves (3) in this case.

In the remaining case write $\gamma^L=d z$ projectively, with $d\in D$ and $z\in K^\times$. The tame shift only permutes the summands. Rational translation trades $z$ at $p$ for $g=(z^{-1})^{(p)}$ away from $p$ (with component $1$ at $p$). Hence in the limiting product the difference in (3) is the sum of independent copies of $f(xg)-f(x)$ for $x$ on $X_0$. The right translation stays in the identity component up to a right stabilizer at $p$ and central scalings: the rational norm of $z^{-1}$ removes the away-from-$p$ norm and its component at $p$ is a norm of a local unit times a rational square. One may choose a representative $z$ of $p$-adic valuation zero. A correcting spherical unit at $p$ restores exact determinant after left rational translation by an element of that rational norm; these corrections do not change the test. The resulting transformation on the norm fiber preserves its invariant probability measure. Thus if the difference were zero almost surely, $f(xg)=f(x)$ on $X_0$. Independence forces each summand to be constant, and its mean is zero. Equivalently, all tame components can be set to the same point by full support of the limiting product, giving the same conclusion.

We verify that this invariance is impossible. At some split rational prime $\ell$ the valuations of $z$ at the two primes over $\ell$ are distinct. Otherwise the fractional ideal of $z$ would have equal conjugate exponents at every split prime, hence would be rational up to the ramified prime generated by $\delta$, and $z$ would be a rational scalar times a unit times a power of $\delta$. Its $p$-adic projective class would then be tame, contrary to the nonzero wild element $\gamma^L$. This $\ell$ is outside $2,3,5,p$, so the original test is right spherical there. The invariance by $g$ on the component may be iterated in either direction there; central, rational-left and right $p$-unit choices give the same componentwise identity. More explicitly, adjoining the full right center and $\mathrm{GL}_2(\mathbf Z_p)$, the orbit of the exact identity norm fiber under these groups is preserved by $g$ up to rational left translation. Both $f$ and $x\mapsto f(xg)$ are invariant under these right groups. The equality on this enlarged locus therefore gives equality there for all powers of $g$. Conjugating the right $\mathrm{SL}_2(\mathbf Z_\ell)$ by these powers gives invariance under the group they generate in $\mathrm{SL}_2(\mathbf Q_\ell)$. It is the whole group: in an integral split-Cartan basis at $\ell$, the two elementary unipotent groups are expanded without bound in opposite directions by the ratio of the two diagonal entries of $g_\ell$. The other local components cancel in this conjugation. Finally $\mathrm{SL}_1(B)$ is simply connected and split at $\ell$. Strong approximation away from $\ell$ now makes $f$ constant on the identity norm fiber. This contradicts the two certified values there. The locally constant inequality has positive probability and proves (3).

## A consequence for the original signed series

Suppose that the reduction of $\Theta$ in $\mathbf F_p[[X-1]]$ were rational in $X$. In lowest terms its denominator is nonzero at $X=1$. Over a finite field the nonzero roots of this denominator are roots of unity. Allowing a Laurent monomial and taking a sufficiently divisible $L>0$ (including a power of $p$ for multiplicities) shows that $(X^L-1)\Theta$ is a Laurent polynomial modulo $p$. Equation (1) then gives $(X^L-1)P_m$ modulo $p$ supported at $O_L(p^{m-1})$ cyclic indices: $C_m$ has $p^{m-1}$ monomials and the other polynomial is fixed. Since $N_m=p^{2m-1}$, this proportion tends to zero. The balanced bound implies equality of the two integer values everywhere outside that support. This contradicts (3). Therefore $\Theta(S(X))$ modulo $p$ is nonrational in every generator.

This rules out eventual constant-coefficient finite recurrences over $\mathbf F_p$ for the Taylor coefficients of the entire original series. It does not rule out divisibility by $S^2$. Determining whether the initial signed coefficient is nonzero at infinitely many varying primes still requires information about the actual correlation and carries in (2), beyond the nonperiodicity of the unweighted rows.

# One positive-density class excluding all four original Mordell perfect-power sequences

**状态：已证明（含可重算的有限域计算）。** 本文排除的是正密度素数类上四个指定的完整比较支及其等价的所有指标完幂，不排除全部非 CM 曲线或全部惰性素数。

For $d=19,43,67,163$ write $k_d=\mathbf Q(\sqrt{-d})$, $G_d$ for the generator of [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) on $M_d:y^2=x^3+27d^3$, and $B_{d,r}$ for the positive square root of the reduced denominator of $x([r]G_d)$.

**Theorem.** There exists one finite Galois extension of $\mathbf Q$, unramified at 5, such that for **every** sufficiently large prime $p$ in the Frobenius class of 5 the four conditions
$$
              B_{d,r}=Z^p>1,\qquad r\ge1,\qquad Z\in\mathbf Z
$$
are all impossible, simultaneously for all indices. The class has positive natural density. Its primes are inert in three of the four indicated fields and split in $k_{19}$. For the three inert fields every rational point on the full normalized comparison $X_{A_d}^1(6p)$ has invariant $j(A_d)$. There is also a positive-density class **inert** in $k_{19}$ with the last property for $d=19$, excluding all the indicated powers in that sequence. The claims for the two classes need not hold on their union for every $d$.

## What was computed, and why it is enough

Use the [two-jet theorem](R2119-all-rotation-convolutions-and-a-two-jet-test-on-the-four-original-comparison-disks.md) and [fixed-shift transfer](R2119-fixed-shift-frobenius-transfer-for-the-two-jet-test-on-the-four-original-comparison-disks.md). We compute on the good family at zero with the actual binary orientation and three-line partition. The assertion checked for each needed test prime $l$ is
$$
    U_1 V_0\notin \mathbf F_d\, U_1 W_2
                  \quad\text{in }\overline{\mathbf F}_d[Z]/(Z^{l+1}-1). \tag{1}
$$
It holds at $(d,l)=(43,5),(67,5),(163,5),(19,13)$, all inert. These are tests of finite tables only; no small-prime rank or uniformity statement is used. By the transfer theorem choose the at most two shifts at each of the first three tables and lift them independently to elements of the respective CM orders congruent to one modulo $6d$. Their norms are prime to 5. Form the compositum of the three resulting Galois extensions and $k_{19}$. It is unramified at 5. Its Frobenius class at 5 maps to the required class in every factor and is split in $k_{19}$ since $-19=1\bmod5$. Thus (1) excludes any extra rational invariant in the three inert comparisons. For the last table use the transfer at 13 separately.

To see the assertion for all indices, if it failed for arbitrarily large $p$ take such a sequence with $d$ fixed. By [R1336 §5 and §§1–4](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) the largest prime factor of the index tends to infinity, its denominator is a nontrivial $p$-th power at that very same exponent, and $p$ is inert in $k_d$. This disposes of the split case. In the inert case the same result supplies a non-CM simultaneous comparison at $6,p$; the [local multiplier theorem](R2119-the-exact-local-weil-multipliers-at-the-ramified-prime-of-the-five-fixed-cm-targets.md) places it on the stated symplectic component after at most a rational twist. This contradicts the invariant conclusion. A common threshold exists since there are only four fields.

## The marked computation

The [script](../scripts/fixed_cm_two_jets_20261210.py) takes $d,l$ as its two arguments (the variable named `p` in the script is the test prime $l$). The good family is
$$
 y^2=x^3+a x+t,\qquad a=t_0/48,\qquad
 t_0=-96,-960,-5280,-640320
$$
in the order of the four $d$'s. Indeed $c_4(A)^3=-d^3j(A)$, and the short coefficient divided by $d$ is $t_0/48$ by R1335 §1. Work over $R=(\mathbf Z/d^2)[z]/(g)$ for monic $g$ irreducible modulo $d$ of degree $e=2f$ with $f=\operatorname{ord}_{l}(-d)$. The script tests irreducibility by $z^{d^e}=z$ and the gcd tests for proper divisors of $e$. Inverses of units use the residue Euclidean algorithm and one Newton lift. A residue square root uses the successive two-part cancellation of Tonelli–Shanks, then one lift. All required square roots are checked. Randomness only selects an irreducible presentation, torsion generators and auxiliary elements, never the truth of a congruence.

On the special curve, put $i(x,y)=(-x,\iota y)$, $\iota^2=-1$, and let $\pi$ be $d$-Frobenius. Then $\pi^2=[-d]$ by trace zero. The specialization of $\sqrt{-d}$ is $\pm i\pi$. Indeed it is purely inseparable of degree $d$, hence a unit times $\pi$, with units $\{\pm1,\pm i\}$. A Frobenius lift fixing the chosen fourth root of $d$ acts by $\pi$ in the special chart and negates $\sqrt{-d}$ since it negates $\iota$. This rules out $\pm\pi$. Thus the script can use $s=i\pi$, with at most inversion on the projective Cartan. On three-lines $s$ acts by the unique order-two element of the inert projective Cartan of order four, so $L,sL$ is a block of its preserved two-pair partition. Indeed a cyclic four-cycle preserves exactly the partition into opposite pairs. For the binary order either choice of orientation works, since all ordinates change sign together.

The special group over $\mathbf F_{d^e}$ is the kernel of $[(-d)^f-1]$. Both $l$ and 3 divide this integer: $f$ is even by inertness and $d=1\bmod3$. For $r=l,3$ multiplication by $|(-d)^f-1|/r$ followed by rejecting zero gives a point of order $r$. The code checks its order and the independence of its image by $s$. It enumerates the projective orbit of $h+s$ in the basis $P,sP$ via multiplication modulo $l$, tuning $h$ until the orbit has $l+1$ distinct lines. The line key is the least abscissa tuple among representatives up to sign. Permuting the initial label and changing generator sends both convolutions through the same permutation.

We use the ring $R[t]/t^3$; its ideal $(d,t)$ has fourth power zero. The three binary roots lift by Newton on the cubic. For each odd-order point write $j=(r-1)/2$ and regard $y$ as the branch through the chosen ordinate, lifted by Newton at each trial $x$. The equation
$$
                   x([j]P)-x([j+1]P)=0
$$
has a simple zero there. The two multiples are opposite, neither at a branch point of the abscissa, and their infinitesimal difference after negating one uses multiplication by $2j+1=r$, a unit. All intermediate multiples are finite and operations in the scalar chains use unit denominators, with doubling on equal points. The residual derivative is computed by the difference under $x\mapsto x+d$ of the constant coefficients, divided by $d$. Three corrections with this fixed inverse residual derivative suffice, each raising the error by one ideal power; final vanishing is checked. For scalar products used solely on the special fiber, a pair of opposite reductions is treated as infinity, and only the reduction of any resulting affine coordinates is used.

For each lifted line take $x$ once per nonzero sign pair of kernel points. The normalized Vélu quotient and the transported abscissa at a label $z$ are
$$
 \begin{split}
 A'&=a-10\sum_x(3x^2+a),\\
 B'&=t-14\sum_x(5x^3+3ax+2t),\\
 z'&=z+\sum_x\left(2\frac{z^3+az+t+x^3+ax+t}{(z-x)^2}-2z-4x\right).
 \end{split}
$$
These are the usual short-equation Vélu formulas (J. Vélu, *Isogénies entre courbes elliptiques*, 1971); the last formula adds the two translates minus twice the kernel abscissa via the chord law. Put $D=(e_0-e_1)(e_1-e_2)(e_2-e_0)$ on the three transported binary abscissas and $H=(r_0+r_1)^2+4A'/3$ on the transported three-block. With $S=A'^3+27B'^2/4$, the discriminant and cubic resolvent in R1336 §1 give
$$
 D^2=-4S,\qquad H^3=64S/27,\qquad
 X=-4A'/H,\qquad Y=27\iota B'/D .
$$
Thus $(-4X)^3$ is the target invariant and $Y^2=X^3+27$. The resolvent follows also by factoring the monic three-division quartic into its two blocks and comparing the coefficients. These identities are checked through degree two. The maps agree with the normalized ones of the disk theorem up to a common deck unit: on the connected six-level component both are maps over $j$; the formula uses one fixed orientation and one fixed partition independent of the kernel, so does not introduce any line-dependent phase. A common deck unit multiplies all logs and their derivatives by one scalar and preserves (1). For $u,w$ expand $dX/(2Y)$ through degree one and integrate. When $Y$ reduces to zero use $dY/(3X^2)$ instead. The code checks the reflected signs and the stated residue field on the resulting three arrays.

For the divided constant put $P=(X(0),Y(0))$. Its residual order $r$ divides $(d+1)^2-a_d^2$ and is a $d$-unit by the two-jet theorem. The script computes $a_d$ by point counting and strips factors from the order by scalar tests on the reduction. At order two, the inverse doubling slope $2Y/(3X^2)$ has valuation at least one. Otherwise use the inverse chord slope joining $P$ and $[r-1]P$, with all intermediate scalar steps finite. This too has valuation at least one; the difference of the ordinates is a unit. In either case writing the inverse slope as $z$, the formal parameter $-X/Y$ at the sum is $z\bmod d^2$ by the addition formulas (zero for an exactly vertical line). Thus $v=z/(rd)\bmod d$ by the formal logarithm. This computation does not divide by a nonunit slope denominator on the truncated ring.

## Reproducibility

Public script commit `a73f29eeb8cf5f10ae2e6ee643a5dfb986c2f127`, [Actions run 48508480304, job 149020348978](https://github.com/Rogerhu12/math-research-public/actions/runs/48508480304/job/149020348978), Python 3.14.4. Arguments in run order: $(43,7),(67,11),(163,7),(19,13),(43,5),(67,5),(163,5)$. For each the test for (1) is that the list of residue scalars satisfying **all** coefficient equalities is empty. The run checked (1) also for the three unused test pairs. SHA-256 of the concatenated script stdout, excluding workflow metadata: `5c76e9d6166a236a91d3f63fd9dc27e1435e51b7ef96011a8ed3fb1f16bd0362`. No tables are needed in the repository.

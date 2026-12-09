# R1476 — 原本原系数格与其环类的精确阶

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-coefficient-lattice-and-a-ring-class-of-the-original-primitive-hamilton-shells.md)。以下保留全部证明正文。

# The coefficient lattice and a ring class of the original primitive Hamilton shells

Keep $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and write $\mathcal O=\mathbf Z[\omega]$. The primitive norm-$n$ shell, its $24$ generators per ideal, the fixed integral weight $W(q)$ and the functions $F_n,\widehat F_n$ are those of [the two-variable Hamilton criterion](../notes/2026-12-09-a-quadratic-order-and-an-absolute-frobenius-test-for-the-two-hamilton-logarithms.md). In particular $\overline{\widehat F_n}=\widehat F_n^{-1}$ under conjugation of the coefficients and all its vertical Gauss valuations are zero. Choose a primitive integral numerator $A\in\mathcal O[T]$ in lowest terms. Then $\widehat F_n=\kappa A/\bar A$ for $\kappa\in\mu_6$. The exponent $e=e_n=\prod_{\ell\mid n}(\ell^2-1)$ kills this unit for the relevant $n>1$, all of whose prime divisors are prime to $30$. If $P=A^e=\sum_i(x_i+y_i\omega)T^i$, the previous criterion uses the rational integer $c(P)=\gcd_i(y_i)$, with nonnegative gcd and with zero allowed. Multiplying $A$ by a global unit has no effect on $P$ for these exponents. We determine a second, smaller lattice which bounds $c(P)$, and identify its class at an inert primitive shell without extracting a $p$-power root of the original product.

## The matrix of the primitive coefficients

Put $M(A)=\sum_i\mathbf Z a_i$, where $A=\sum_i a_i T^i$. Define
$$
 \Delta(A)=\gcd_{i,j}\left|\frac{a_i\bar a_j-\bar a_i a_j}{\delta}\right|.
                                                                    \tag{1}
$$
When $A/\bar A$ is nonconstant this is a positive integer. Indeed the expressions in (1) are the signed ordinary determinants of pairs of columns of the two-row coefficient matrix in the basis $1,\omega$. Rank one over $\mathbf Q$ means that all coefficients are on a common rational line and $A/\bar A$ is constant. The first Smith divisor is one: a rational prime dividing all entries would divide every coefficient in $\mathcal O$, contradicting primitivity. Thus when $\Delta>0$ the Smith divisors are $(1,\Delta)$ and $[\mathcal O:M(A)]=\Delta$. These statements concern the additive lattice; its extension $M(A)\mathcal O$ is the unit ideal. Powers of $A$ need not have the same additive lattice.

Let $p>3$, $r=v_p\Delta(A)$, and assume $\Delta(A)>0$. Put $S=\mathcal O\otimes\mathbf Z_p$. For $r>0$ choose a coefficient $x$ which is a unit of $S$. Such a coefficient exists also at split $p$: the reductions of the coefficients span a single nonzero $\mathbf F_p$-line, and neither projection of this line to a factor of $S/p$ can vanish, by primitivity over $\mathcal O$. The local lattice is
$$
       M(A)\otimes\mathbf Z_p=x(\mathbf Z_p+p^r S).                   \tag{2}
$$
In fact one elementary divisor is a unit and the second has order $r$. Hence $M(A)_p$ contains $p^r S$ and has a cyclic reduction of exact order $p^r$. The unit $x$ is a generator of that reduction. Scaling by $x^{-1}$ proves (2).

For an element of $S$ we use valuation in the sense of the largest rational power of $p$ dividing it in $S$. In particular zero has valuation $+\infty$. We have the exact formula
$$
 v_p c(A^e)=
 \begin{cases}
 0,& r=0,\\
 \min\{v_p((x/\bar x)^e-1),\ r+v_p(e)\},& r>0 .
 \end{cases}                                                        \tag{3}
$$
This holds for every positive integer $e$ with the stated choice of $A$, even when $p\mid e$. The zero test reduces to a polynomial equality: $p^j\mid c(A^e)$ if and only if $A^e-\bar A^e$ vanishes modulo $p^j$ coefficient by coefficient. This uses $\omega-\bar\omega=\delta$, a $p$-unit. Each of $A,\bar A$ has Gauss valuation zero at every place over $p$. At $r=0$, the reductions are not constant multiples in the residue rational function field. For inert $p$ this follows from rank two by comparing two nonproportional coefficients with their conjugates. For split $p$ the two rows of the reduced polynomial in the product ring are likewise independent. A nonconstant rational function over a field remains nonconstant to every positive power, including powers divisible by the characteristic. This gives the first case.

At $r>0$ write $L=(\bar x/x)A/\bar A$. The polynomial $(\bar x/x)A-\bar A$ vanishes modulo $p^r$ by (2). After division by $p^r$, at least one coefficient is a unit modulo $p$ in each factor, because $x$ is a lattice pivot and the second divisor has order exactly $r$. The coefficient at the pivot index itself is zero. As the pivot coefficient of $\bar A$ is a unit, the first reduction of $(L-1)/p^r$ is a nonconstant rational function. For split $p$, conjugation interchanges the two factors and replaces $L$ by $L^{-1}$, so this holds in both. Expanding $(1+(L-1))^e$ over the Gauss valuation ring at an odd prime shows that $L^e-1$ has valuation $r+v_p(e)$ and its first reduction there is a nonzero residue scalar times the preceding nonconstant rational function. This follows by successively taking $p$th powers and then taking the prime-to-$p$ power. Finally $(A/\bar A)^e=(x/\bar x)^e L^e$. Even at equal valuations the scalar first reduction of $(x/\bar x)^e-1$ cannot cancel the nonconstant first reduction. This proves (3). In particular the part of $c(A^e)$ away from $2,3$ divides $e\Delta(A)$. This bound uses the primitive coefficients before the large power $e$. The equality for the Gauss content of the physical rational test remains $3c(A^e)^2$.

## An oriented numerator for the actual inert shell

Now let $n=p^{2m}$ with $p>5$ inert and good, and $m\ge1$. The split-prime shift in $\widehat F_n$ is empty. More generally the following orientation works for $n$ supported on good inert primes. In the original model $q=x_q+b y_q$ with $b^2=-2$ and $b a=\bar a b$. Thus
$$
 F_n(T)=\prod_{q\in\mathcal P(n)}
     \left(\frac{x_q T-2\bar y_q}{y_q T+\bar x_q}\right)^{W(q)},
       \qquad V_n=F_n(\infty),\quad U_n=V_n^2.                       \tag{4}
$$
At every inert factor of $n$, primitivity makes both coordinates units and the norm relation is $Nx_q+2Ny_q=n$. The logarithmic product uses the original weights also at every bad place. For each $\zeta\in\mu_6$ left multiplication $q\mapsto\zeta q$ preserves the shell, acts freely, and preserves $W(q)$. Indeed the old right torus character on the principal global unit $\zeta$ is trivial after multiplication of all its old factors: it is unramified elsewhere and trivial at infinity. The same statement holds for its conjugate, hence for the imaginary integral weight. On the slope the multiplication changes $qT$ to $(\zeta/\bar\zeta)qT$. The product of these six scalars is one. Taking one representative per orbit therefore gives $H(T)\in K(T)^\times$ with $H^6=F_n$. Different choices change $H$ by a sixth root of unity. Since $(H\bar H)^6=1$ and $H\bar H$ is positive at a real argument where it is finite and nonzero, $H\bar H=1$. Each vertical Gauss valuation of $H$ is zero because the same holds for $F_n$.

Writing $H=C B/\bar B$ in lowest terms with $B$ primitive integral now gives $C\in\mathcal O^\times=\mu_6$. To see this, primitivity at every place makes the Gauss valuation of $B$ and of $\bar B$ zero, so $C$ has no nonzero finite valuation. Consequently
$$
             F_n=A/\bar A,\qquad A=B^6\ \text{primitive integral}.    \tag{5}
$$
If $F_n=1$ we take $A=1$ in (5). The same positivity and orbit argument excludes a different constant sixth power here: a constant $H$ of Gauss valuation zero everywhere is a unit. The class below is unchanged by a global unit choice of primitive numerator. The orientation in (5) avoids a possible sign from an unrecorded scalar $\kappa$.

At an inert $p^a\parallel n$, the algebraic identity
$$
 \frac{qT}{q\infty}-1=-\frac{n}{x_q(y_qT+\bar x_q)}
$$
shows that $F_n/V_n\equiv1\bmod p^a$ in the Gauss valuation ring, without choosing a logarithm for its residue. Each $V_n$ is a unit at such $p$. Inserting (5) and using the primitive denominator gives the coefficientwise congruence
$$
                       a_i\equiv V_n\bar a_i\pmod{p^a}
                                \quad\hbox{for every }i.              \tag{6}
$$
It follows for nonconstant $F_n$ that $p^a\mid\Delta(A)$. At the same prime any unit pivot $x$ satisfies $x/\bar x\equiv V_n\bmod p^a$. Thus the factor of $p^a$ in the shape determinant $\Delta(A)$ is automatic for both vanishing and nonvanishing native derivatives; (3) retains the essential scalar pivot term.

## The proper ideal of the ring order

For any $n$ supported on good inert primes form the order $\mathcal O_n=\mathbf Z+n\mathcal O$ and the lattice
$$
                  I_n=M(A)+n\mathcal O\ \subset\mathcal O .          \tag{7}
$$
It is an $\mathcal O_n$-ideal. Indeed $n\mathcal O$ times any coefficient lies in $n\mathcal O$. Its extension to $\mathcal O$ is the unit ideal. Locally away from $n$ it equals the maximal order. At $p^a\parallel n$, (6) shows that the coefficient lattice reduces to a rank-one line over $\mathbf Z/p^a$: take a unit pivot $x$, divide (6) for each $a_i$ by (6) for $x$, and obtain $a_i/x=\bar a_i/\bar x\bmod p^a$. The fixed subring is precisely $\mathbf Z/p^a$ since $p$ is unramified and odd. The pivot generates the line. Thus
$$
                   (I_n)_p=x(\mathbf Z_p+p^a S)
$$
including when $F_n=1$. This proves local principality and proper invertibility on the full order.

The elementary class description for class number one identifies $\operatorname {Pic}\mathcal O_n$ with
$$
  (\mathcal O/n)^\times/
      \big((\mathbf Z/n)^\times\mathcal O^\times\big).
$$
One can obtain this directly by extending an invertible ideal to $\mathcal O$, rescaling its principal extension to $\mathcal O$, and using the local generators of its residue line at $p\mid n$. The residual generators are taken modulo rational residue units, and rescaling the principal extension introduces exactly the global units. Equivalently this is the standard ring class/ray class exact sequence. For our odd unramified $n$, the map $x\mapsto x/\bar x$ identifies this description with the product of the local residue norm-one groups, modulo the **diagonal image** of $\mu_6$, namely $\mu_3$. Surjectivity follows locally from cyclicity modulo $p$ and the logarithm or the norm on the successive principal-unit quotients; the kernel is the rational residue units. In this convention (6) gives the physical class:
$$
                  [I_n]\ \longleftrightarrow\
           \big(V_n\bmod p^a\big)_{p^a\parallel n}\bmod\mu_3 .        \tag{8}
$$
Using inverse Artin throughout inverts both readings. In particular no independent cube root of unity can be chosen in each local factor of (8).

For $n=p^{2m}$, the original shell congruence, in the same fixed integral normalization of $w$, is
$$
 \delta\log_p U_n\equiv-24(-p)^m A_p\bmod p^{2m},
             \qquad U_n=1\bmod p.                                    \tag{9}
$$
Here $A_p$ is the complete supersingular signed logarithmic derivative for $E_{225}$ and reference $E_{400}$. See [the norm-one Hamilton products](../notes/2026-12-08-global-norm-one-products-for-every-depth-of-the-principal-hamilton-derivative.md). Since $\mu_3$ has order prime to $p$, the square class $[I_n]^2$ lies in the $p$-primary subgroup. Its exact order is
$$
      \operatorname{ord}([I_{p^{2m}}]^2)
          =p^{\max(0,m-v_p(A_p))},\qquad v_p(0)=+\infty.             \tag{10}
$$
Indeed for $m>v_p(A_p)$ the valuation of $U_n-1$ is exactly $m+v_p(A_p)$ by (9) and the integral logarithm. At $m\le v_p(A_p)$ equation (9) gives $U_n=1\bmod p^{2m}$. This also proves (10) when $A_p=0$. At $p\equiv5\bmod12$ the original $V_n$ is a square in $K^1$ by pairing the Hurwitz generators with their negatives after the $b$-normalizer pairing. The earlier shell proof gives $V_n\equiv1\bmod p$, because the order of the norm-one residue group is $2\bmod4$ and $V_n^2=1\bmod p$. Its class is therefore itself $p$-primary, and has the same order as its square. In particular each $I_{p^{2m}}$ is principal on this progression if $A_p=0$. In either inert congruence class, unbounded order in (10) is equivalent to $A_p\ne0$.

The reciprocity in (8) is a linear CM division-field reading. The ring class field is contained in the ray class field of modulus $n\mathcal O$, which is generated by Weber values on $n$-torsion for a CM elliptic curve with full endomorphism ring over $K$. The Weber function divides out its automorphisms, so changing the sextic model to $E_{225}$ does not remove this subfield of $K(E_{225}[n])$. Equivalently the usual CM Artin action on prime-to-conductor torsion differs from ideal multiplication only by a global unit for a principal ideal, already removed in (8). A prime which splits $E_{225}[p^m]$ acts trivially on the corresponding *same-level* ring class subfield. Its affine Kummer evaluations on division points of the two Mordell--Weil generators can still be independent. Thus (8)–(10) determine the order of a class built from the coefficients of the original shell, while a comparison with a nonzero affine Weil-pairing witness requires a further relation. Neither the automatic divisibility $n\mid\Delta(A)$ nor the elementary upper bound from (3) decides infinitude of the study primes with nonzero $A_p$.

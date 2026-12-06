# Reversed numerator primes and cubic residue tests at every ordinary contact

Let $J=m/n$, $(m,n)=1$, $n>0$, be the invariant of an original non-CM rational elliptic curve with exceptional prime $p>37$ and true Cartan field $M=\mathbf Q(\sqrt{-3})$. Thus $p\equiv2\bmod3$. Fix the CM embedding by comparing the original linear representation with $A_1:y^2=x^3+1$ at $p$ as in R21, R294 and R2052. Let $\gamma=b^2\in\mathbf Q^\times/\mathbf Q^{\times3}$ be the resulting cubic twist, with $A_b:y^2=x^3+b^2$. Define
$$
                          U=4\gamma/J .
$$
This class exists at every $3$-adic depth of $p+1$. The following tests apply also when the two original cubic extensions over $M$ are distinct.

## The local units at ordinary numerator primes

For $t\in\mathbf Q_q^\times$, use the marked sextic character $\theta_t=\psi_{y^2=x^3+t}/\psi_1$ on $G_M$, and write $c(t)=\theta_t^4$. Over a field containing $\mu_3$, $c(t)$ is faithful to the Kummer class modulo cubes. For every $q\ge5$, $q\ne p$, split in $M$ with $v_qJ>0$, put $k=J/(J-1728)$ and $B=-2k$. On $G_{\mathbf Q_q}$ the local linear characters of the two fixed markings satisfy one of
$$
  \kappa\psi_1\theta_\gamma=\psi_1\theta_B,\qquad
  \kappa\psi_1\theta_\gamma=(\psi_1\theta_B)^p ,
$$
where $\kappa^4=1$ is the original discrepancy (for $p\equiv5\bmod12$ it is quadratic). Indeed on $E_*:y^2=x^3-3kx-2k$ and $y^2=x^3+B$ use the same sixth root of $B$ as in R2052 IV. After scaling, the linear coefficient has positive valuation $v_qJ/3$ and both constant terms equal one. The good special fibres agree equivariantly on prime-to-$q$ torsion. The canonical model $E_*$ can differ from the given curve by a quadratic twist, which is absorbed by $\kappa$. Both compared local representations take values in the multiplicative group of the same quadratic finite field. After scalar extension their characters are $\rho,\rho^p$ and $\rho',(\rho')^p$. Semisimplicity and actual equivalence give equality of these multisets of characters on the entire decomposition group. This proof includes $3\mid v_qJ$, where there need not be an inertia element of order three.

We have $B\sim 2J$ in $\mathbf Q_q^\times/\mathbf Q_q^{\times3}$, since $1728=12^3$, $J$ reduces to zero and cubing is invertible on principal units. Taking fourth powers in the two comparisons gives respectively
$$
       c(U)=1,\qquad c(2J\gamma)=\psi_1^{4(p-1)}.
$$
Here $4\equiv 1/2$ modulo rational cubes. In the second comparison the unramified Frobenius of $\psi_1$ is represented by a generator $\pi_q$ of one of the two prime ideals over $q$, with the actual fixed CM unit. Necessarily $(\pi_q/\bar\pi_q)^{12}=1\bmod p$. For $p\equiv5\bmod12$ the exponent is six, since the original $\kappa$ has order at most two and $\theta_B,\theta_\gamma$ have order dividing six. Both exclusions are independent of the choice of generator. The six-power exception requires $q\ge p^2/4$ by R2052 IV.1.

In particular **every split prime divisor of $m$ outside the indicated reversal candidates is a splitting prime of $M(\sqrt[3]U)/M$**, including primes whose exponents in $m$ are divisible by three. If $\pi_q/\bar\pi_q$ qualifies for the exceptional case, the two displayed local equalities still give a finite test. The second equality retains the Frobenius value in the same CM embedding as $c$, so no independent orientation of two cubic residue symbols is allowed.

## The global support of the discrepancy

Call $q\ge5$, $q\ne p$, active if $3\nmid v_q m>0$. An active $q$ is forward or reversed according as $v_q\gamma$ is $v_qJ$ or $-v_qJ$ modulo three. These are the only possibilities. At a numerator place of potential defect divisible by three the actual linear inertia has a primitive order-three element; comparison with $A_b$ gives precisely these two nonzero possibilities. If $3\mid v_qm$, the tame good-reduction defect has no factor of three, and if $q\mid n$ the Tate inertia has no factor of three on the original finite rotation. Thus $v_q\gamma=0$ in both cases. At a good place outside $6pmn$ the same conclusion follows from absence of cubic inertia. At $p$ the same residual embedding as R294 gives $v_p\gamma=v_pJ\bmod3$ (the opposite embedding cannot occur, since the inertia characters of $A_1$ differ by a character of order $p+1>12$). Units of $\mathbf Q_p$ are cubes. These facts for $\gamma$ are also proved in the original all-support isogeny note.

Consequently the valuations of $\gamma/J$ outside $6p$ are $v_q m$ at a reversed active numerator prime (because $-2=1$ in $\mathbf F_3$), $v_q n$ at a pole, and zero elsewhere. If $[\gamma]_3=[J]_3$ and $v_2J\equiv1\bmod3$, one of the following must occur:

* some reversed active numerator prime $q$ is not $\pm1\bmod9$;
* some $q\mid n$ with $3\nmid v_qn$ is not $\pm1\bmod9$.

To see this, the projective cubic inertia of $E$ at two is nontrivial. Indeed the potentially good defect must be divisible by three because $3\nmid v_2J$, by discriminant change to a good model. The true inertia survives on $p$-torsion. The projective cubic part of $A_b$ therefore also has nontrivial inertia. If $v_2\gamma=1\bmod3$ then $b$ has the class of $4$ in $\mathbf Q_2^\times/\mathbf Q_2^{\times3}$ (all units are cubes), so $A_b$ is isomorphic there to $y^2=x^3+16$, which has good reduction. For the latter use $x=4X,y=8Y+4$ to get $Y^2+Y=X^3$. The original residual discrepancy has order dividing four. We conclude that $v_2(\gamma/J)\ne0\bmod3$. Its class at $3$ is one, its valuation at $3$ vanishes modulo three, and $p$ cancels. A rational unit at three is a local cube exactly when its unit residue is $\pm1\bmod9$. The nonzero power of $2$ must consequently be compensated by an actual prime of the two listed kinds. Arbitrarily many forced-forward numerator primes, of any cubic residue modulo nine, make no contribution to this obstruction.

## An explicit matrix for the positive square-denominator branch

Suppose $p\equiv5\bmod12$, $n$ is a square, and $J>1728$. R1927 and R2036 A.4 give $J-1728=3w^2$, $3\nmid n$, $v_3J=3$, $[\gamma]_3=1$ and $[J]_3\in\{1,[2]\}$. In detail there can be no wild cubic inertia since the quadratic character on the original $E[2]$ over $M_3$ is unramified nontrivial. Its residue Frobenius acts as a transposition and cannot centralize a true three-cycle, whereas $G_{M_3}$ acts on $E[p]$ through an abelian Cartan faithful on finite inertia. The unramified cubic anticyclotomic character at the ramified quadratic place is trivial. If $v_3w\ge2$, then $J=1728(1+(w/24)^2)$ gives $[J]_3=1$. For $v_3w=1$, the true rational two-line over $\mathbf Q_3$ gives $J/27\equiv2\bmod9$ by the short equation of R2036 A.4. Thus
$$
       [U]_3=[4/J]_3\in\{[4],[2]\}
$$
is nontrivial in **both** cases. Its rational support is
$$
                U=2^z\, n\prod_{q\in\mathcal R}q^{v_qm}
                      \quad\bmod \mathbf Q^{\times3},
$$
where $\mathcal R$ consists exactly of the reversed active numerator primes different from $2,3,p$. Here $n$ is prime to $6p$ by the original Tate and residual-prime restrictions, and its exponents divisible by three can of course be removed. The exponent $z$ can be further restricted by the actual dyadic test of R2052 III.5.

The following matrix has only computable input. Take as columns $2$, the distinct prime factors of $n$ of nonzero exponent modulo three, and an upper set $\mathcal B$ for $\mathcal R$. For $\mathcal B$ one may take all active inert primes and the active split primes satisfying the sixth-power exception above. R2052 III.4 removes any additional inert primes forced forward by its quartic criterion. The columns are distinct. For a row take any split $q\mid m$ outside the sixth-power exception. This includes primes dividing $m$ to a multiple of three. All columns are $q$-units. The entries are the cubic residue logarithms of the columns at $q$, using either generator of $\mu_3(\mathbf F_q)$ once for that row. Add the row at three given by the logarithm modulo $\{\pm1\}$ of the unit modulo nine with base $2$. All entries are in $\mathbf F_3$.

If the row at three lies in the span of the ordinary rows, this original input is impossible. Indeed the true exponent column of $U$ pairs to zero with each ordinary row, and nontrivially with the row at three. The stronger affine version fixes each pole exponent to $v_qn$ and restricts each candidate exponent to $0$ or $v_qm$ modulo three. In that version one can directly test the two possible nonzero values at three, or the known single value from $J$. No class number, count of primes, bound on their size, hypothesis on the two cubic fields, or analytic estimate is needed.

For integral $J=1728+48v^2$ with $v$ odd and $9\mid v$ the preceding witness theorem always forces a genuine reversed $q\not\equiv\pm1\bmod9$. If this prime is split then $p\le2\sqrt q$. Every inert active prime is $5\bmod12$ here: from $q\mid v^2+36$ one has $q\equiv1\bmod4$. Its permitted reversal must satisfy $(q/p)=[-1]_{4,p}[-1]_{4,q}$ by R2052. This can discard an arbitrarily large set of forward primes without requiring their product to be small.

## The conductor of the surviving direction

More generally in the $p\equiv5\bmod12$ square-denominator branch, suppose $J$ and the actual $\gamma$ are both local cubes at three. This includes the positive branch with $v_3 w\ge2$. In the notation of R2036 let $a$ represent $J$ modulo cubes, and $m_0$ the parameter of the actual projective cubic twist. On the inertia at *all* numerator places outside $6p$ the geometric Kummer cocycle giving $m_0^{-2}$ is that of the original $\gamma$ with a single common sign, by passage from the same linear Cartan to its faithful projective character. At poles both have zero cubic inertia. The same comparison holds at three up to a cubic character unramified over $M_3$, which is trivial by anticyclotomicity. Thus $[m_0]_3=1$, and one $i\in\{1,-1\}$ gives an effective prime-to-$6p$ radical exactly
$$
 R_i=\prod_{q\in\mathcal R}q \ \prod_{q\mid n,\ 3\nmid v_qn}q .
$$
Both ternary classes $am_0^i$ are cubes. In particular at this *same* $i$ the odd and even root numbers are opposite by R2036 A.(3), since the genuine quadratic twists agree on $M$, can be represented by $D=d=\pm1$, and $S_D=1$. The heat-kernel proof of R2034/36 and R2052 IV–V now uses length $O(pR_i)$ and the actual Euler factors of the product character. An unramified factor after cancellation is included as an unramified factor even if each separate cubic character was ramified. The tame character at $p$ has conductor exactly one in the fixed $k$ windows, including when the original source is a ramified $j=0$ lift, by R2029 and its ramified-source supplement: the power of a global generator acts on every true labelled line. At the prime-to-$p$ places only the fixed finite list of $2,3$ types remains beyond $R_i$. For $R_i\le p^{1-\varepsilon}$ the primitive-orbit average is nonzero for all sufficiently large $p$ in the positive-sign parity. In the odd parity $i=-1$ uses the first slot and $i=1$ the slots $5,11,17$. In the even parity $i=1$ uses $2,8$ and $i=-1$ uses $4,10,16$. Their original common-zero exclusions are R2034 and R2036 A.2. Thus for every fixed $\varepsilon>0$, any sufficiently large actual exceptional $p$ in this branch forces $R_i>p^{1-\varepsilon}$. Eliminating a denominator prime from this product requires its pole exponent to be divisible by three. No estimate for the radical of the forward numerator factors occurs.

R2052 IV–V used ordinary orientation and effective angular conductors on the $11\bmod12$ side in its stated positive-sign windows. The full unit at an ordinary contact, the extra rows from exponents divisible by three, and the $5\bmod12$ positive-branch matrix and true reversed-direction conductor above use different information. An input which passes the matrix has not thereby produced an exceptional curve.

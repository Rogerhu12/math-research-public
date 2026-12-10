# Exact Cassels–Tate radicals on the unramified cubic lines from one class and its two translates

**Proved.** Impose the local hypotheses of [the width-six dimension theorem](R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves.md). They are $p>37$ an actual exceptional prime congruent to one modulo three, $J=a^3/b^p$ reduced, $2\mid D$ for the fundamental discriminant of the two-division sign field $F$, $D\sim-1$ or $3$ at three, $p$ nonsplit in $F$, and
$$
 q\mid b,\quad 3\nmid v_q(b)
 \quad\Longrightarrow\quad
 q\mid D\quad\text{or}\quad(q\equiv1\bmod3,\ q\text{ inert in }F).
$$
We also allow $b=1$. The same local proof then has no denominator primes, and the [compulsory line theorem](R2119-every-width-six-target-contains-the-original-two-division-class-at-a-prime-congruent-to-one-modulo-three.md) includes this case. The rotation field is arbitrary. Use every actual width-six parameter $s$ and also $s=1$. Let
$$
 t=s/b,\quad n=2t,\quad B_s:y^2=x^3+D^3t^2,\quad
 \phi_s:B_s\to B'_s,\quad F'=\mathbf Q(\sqrt{-3D}).
$$
The bit $\eta\equiv v_3(D)+{\bf1}_{b\equiv\pm4\bmod9}\bmod2$ is the local Kummer dimension for $\phi_s$ at three. Use the table
$$
\begin{array}{c|ccc}
 \text{side}& A & h & \mathcal R_s\\\hline
 \phi_s&F&\eta&\operatorname{rad}\operatorname{Sel}_{\phi_s}(B_s)\\
 \hat\phi_s&F'&1-\eta&\operatorname{rad}\operatorname{Sel}_{\hat\phi_s}(B'_s).
\end{array}
$$
The radicals are for the first Cassels–Tate pairings. For either row put $\mathcal U_A=\operatorname{Hom}(\operatorname{Cl}(A),\mathbf F_3)$. This entire space lies in the indicated isogeny Selmer group, with equality when $h=0$.

## Statement of the class test

For each line $l\subset\mathcal U_A$ let $L=L_l$ be its cubic field. For $q$ nonsplit in $A$ write $\lambda_q$ for its unique prime with completion $\mathbf Q_q$, so that
$$
                L\otimes\mathbf Q_q=\mathbf Q_q\times A_q .
$$
This follows by inversion on the unramified cubic character as in [the ordinary-class argument](R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six.md). It applies at three and all primes with $3\nmid v_q(n)$, for both rows.

Write $I^{(3)}_L$ for fractional ideals prime to three. Let $P_h$ consist of the principal ideals $(a)$ in this group, with the following extra condition only for $h=1$:
$$
                 a_{A_3}\in\mathbf Q_3^\times A_3^{\times3}
                     \quad\text{in the quadratic factor}.                 \tag{1}
$$
Here one takes the image of the subgroup of such generators. Form the finite group
$$
          G_{l,h}=I^{(3)}_L/(P_h(I^{(3)}_L)^3),\qquad
          c_q=[\lambda_q]\in G_{l,h}\quad(q\ne3).
$$
For $h=0$ this is simply $\operatorname{Cl}(L)/3$. For $h=1$ it is a quotient of the ray class group modulo $9O_L$, with no real places in the modulus: every element of $1+9O_{A_3}$ is a cube by the local logarithm and exponential, dividing the logarithm by three. In particular all tests below take place in finite groups determined by the line and the row.

The exact test is
$$
 \boxed{\qquad l\subseteq\mathcal R_s\quad\Longleftrightarrow\quad
        b_l+v_2(s)c_2+v_p(s)c_p=0\ \text{ in }G_{l,h},\qquad
        b_l=c_2-\sum_{q\mid b,\ 3\nmid v_q b}v_q(b)c_q. \qquad}              \tag{2}
$$
For the original two-division line in the first row $b_l=0$, even in the ray quotient. In particular when $p\equiv1\bmod9$ that line lies in both actual radicals or in neither, according as $c_p=0$ or $c_p\ne0$. In the latter case both targets have the nondivisible Tate–Shafarevich and the full Selmer losses of [the second descent theorem (1)](R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent.md). In the other two congruence classes the test on the original line uses $c_2+c_p$ or $c_2+2c_p$.

More generally for $p\equiv1\bmod9$, write $j=0,1,2$ and $w_j=\dim(\mathcal U_A\cap\mathcal R_{p^j})$. Let $N_*$ count the lines with $b_l=c_p=0$, and $N_1$ count the lines with $c_p\ne0$ and $b_l\in\langle c_p\rangle$. Then
$$
                    \sum_{j=0}^2(3^{w_j}-1)=6N_*+2N_1.                     \tag{3}
$$
Indeed each line passes all three, exactly one, or none of the tests. In the row $h=0$, these are the full radical dimensions. Thus the opposite full three-Selmer dimensions equal the opposite isogeny Selmer dimension plus $w_j$ in that row. This statement concerns actual full three-descent, without any finiteness conjecture or assumption that the radicals are rational Kummer images.

## Local diagonal cubics

Fix a row and a line. Let $C$ be the trace-zero torsor $\operatorname{Tr}U=0,\ NU=n Z^3$ over $\mathbf Q$. By the [exact second descent, (4)](R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent.md), radical membership is equivalent to a coefficient $a$ of norm $n$ in $L$ with
$$
                    Y_a:\quad \operatorname{Tr}(a v^3)=0
$$
everywhere locally soluble in the projective plane. For the dual row use the same construction with $-3D$ as the twist parameter.

At $q\ne3$ nonsplit in both quadratic fields and dividing $2Dps$ or with $3\nmid v_q b$, write $a=(a_0,a_1)$ in $\mathbf Q_q\times A_q$. The norm map
$$
       A_q^\times/A_q^{\times3}\longrightarrow
       \mathbf Q_q^\times/\mathbf Q_q^{\times3}
$$
is an isomorphism in these cases. It is surjective by the scalar subgroup. For a ramified quadratic extension the dimensions agree because the residue fields agree. For an unramified one the prime is odd and $q\equiv1\bmod3$, so the dimensions also agree by the unit filtration. At 2 the extension is ramified on both sides. These cases cover all primes dividing $2Dp$ and all denominator primes with exponent prime to three, by the hypotheses and $p\equiv1\bmod3$. Consequently $a_1$ is a scalar times a cube in the quadratic factor. The cubic has a local point: take zero in the linear coordinate and a nonzero trace-zero quadratic element divided by the relevant cube root in the other coordinate, since its cube still has trace zero.

Away from three and these primes, $L$ is unramified and $3\mid v_q n$. For soluble $Y_a$ the valuation vector of $a$ must come from a rational scalar modulo cubes, by §3 of the second descent theorem. Conversely such a vector yields local solubility by smooth reduction after removing scalars and cubes. At the real place a homogeneous cubic in three real variables has a projective zero by oddness.

At three, $L_3=\mathbf Q_3\times A_3$. Here $A_3$ is either the unramified quadratic field or $\mathbf Q_3(\sqrt3)$, neither containing $\mu_3$. The classes of coefficients with norm $n$ modulo scalar times cube are parametrized by
$$
 \{w\in A_3^\times/A_3^{\times3}:Nw=[n]\},\qquad w=[a_1/a_0].
$$
Indeed a scalar takes any representative of norm class $[n]$ to exact norm $n$. The norm is surjective by scalars, and the dimensions of the two multiplicative cube quotients are three and two by the local unit theorem. Thus there are three possibilities, one of which has $a_1$ a rational scalar times a cube and gives a soluble covering as above.

We check that these three give all local second coverings up to isomorphism over $C$. For two coefficients $a,b_0$ of equal norm the diagonal transformations $v_i\mapsto r_i v_i$ with $r_i^3=a_i/(b_0)_i$ and $\prod r_i=1$ give three projectively distinct geometric isomorphisms over $C$. This exhausts them by the degree of the map. A rational isomorphism exists precisely if the vector of the $r_i$ is projectively rational over the base in the étale algebra. Indeed the restriction of a projective linear transformation to the smooth cubic determines it. The projective rationality entails equality of the coefficient classes modulo scalar times cube, and conversely if $a/b_0=c r^3$, the equality of norms forces $cN r=1$ in $\mathbf Q_3$ since it has no nontrivial cube roots of unity. Then the projective transformation by $r$ works.

The geometric automorphism group over $C$ is the kernel of the opposite isogeny, so twists over $C$ form a torsor for its local $H^1$, of size three by the local Euler characteristic and the absence of invariants on both sides. This proves exhaustion. Since $C$ has a local point, identify it with its Jacobian and take the opposite isogeny as reference cover. The locally soluble twists are exactly the image of the opposite Kummer map. This follows directly by taking a local point on the base and the torsor of its preimages. The number of soluble twists is consequently $3^{1-h}$. Thus for $h=0$ all are soluble. For $h=1$ the unique soluble one is exactly (1).

## Assembly

Put $\mathfrak b=\prod_{3\nmid v_q n}\lambda_q^{v_q n}$. All factors are away from three. For a soluble coefficient of exact norm $n$, the valuations in each quadratic decomposition give
$$
                   (a)=c\,\mathfrak b\,\mathfrak d^3
$$
for a rational scalar and fractional ideal as in the ordinary-class proof. At three the valuation of the norm is zero. Remove the scalar to make both valuations divisible by three and, by multiplying by a global cube with prescribed valuations at three (weak approximation), make both zero. These changes preserve (1) and the norm class. The resulting generator shows that $\mathfrak b$ is zero in $G_{l,h}$.

Conversely if its class is zero, there is a generator $a$ of $\mathfrak b\mathfrak d^3$ satisfying the required local condition at three, where $\mathfrak d$ is prime to three. The norm of $\mathfrak b$ equals $n$ modulo rational cubes, since the primes $\lambda_q$ have degree one. The sign is a cube as well. Scale $a$ by a rational number to get exact norm $n$ without affecting (1). The preceding local analysis gives points at three and all nonsplit support primes. At every other finite place the valuations come from a rational scalar modulo cubes and smooth reduction applies. This proves (2). Formula (3) and the statements about the original line follow by counting and the rational base representation at $s=1$.

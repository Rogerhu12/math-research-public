# Three fixed pairs for a rank-zero Cardano side of the original integral invariant

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)\in\mathbf Z$, and let $p>37$ be an actual nonsplit-normalizer prime with Cartan field and two-division sign field both $M=\mathbf Q(\zeta_3)$. Use the physical cubic class $b$ of the [double-depth theorem](R2119-a-specific-Mordell-curve-from-the-original-double-depth-character.md), so that the cubic part of the residual comparison with $A_1:y^2=x^3+1$ is $\kappa_b^{-1}$, where $\kappa_a(\sigma)=\sigma(\sqrt[3]a)/\sqrt[3]a$. Write
$$
 J=1728-3w^2=27UV,\qquad U=8+w/3,\quad V=8-w/3.
$$
For either choice of the sign of $w$, set $c=b/U$ as a rational cube class. There is an absolute threshold such that, for every actual $p$ above it,
$$
 \operatorname{rank} A_c(\mathbf Q)=0
 \quad\Longrightarrow\quad ([V],[c])\in
 \{([2],[9]),([4],[2]),([12],[18])\},\qquad
                         3\mid v_p(J).
 \tag{1}
$$
Here $A_c:y^2=x^3+c^2$. In particular one can test the complementary Cardano class $[V]$ alone. Outside the three specified values the **other**, physically attached curve $A_{b/U}$ has positive rational rank, whatever the prime factorization of $U$. Applying the test in both orders gives both positive ranks when neither class belongs to that three-element set. The absolute threshold includes the sufficiently-large-prime thresholds of the cited conductor theorems. We do not assert (1) at every $p>37$.

### The distant valuations and the coefficient prime

At each $q\ge5,\ q\ne p$ with $v_qJ>0$ not divisible by three, the two contact theorems, [the first differential](R2119-a-first-differential-at-every-genuine-cubic-contact-on-one-original-cardano-side.md) with [its all-inert-prime extension](R2119-the-specified-cardano-contact-for-every-inert-coefficient-prime.md) and [the second differential at the inverse cubic contact](R2119-a-second-original-cardano-rank-from-the-inverse-cubic-contact.md), give
$$
              v_qU=v_qJ,\qquad v_qb\equiv v_qJ\pmod3.
 \tag{2}
$$
Indeed the inverse orientation gives both positive ranks, and on the remaining orientation the first differential forces positive rank on the side $b/V$ if the active prime divides $U$, and on $b/U$ if it divides $V$. The denominators of $U,V$ divide three since $w$ is integral, and $U+V=16$. At other $q\ge5,\ q\ne p$ the actual comparison $\kappa_b$ is unramified: the reference has good reduction and actual geometric inertia has no order-three part, by the usual discriminant formula $v_q\Delta\equiv-v_qJ\bmod3$ at potential good places. Thus $[V],[c]$ are both supported on $2,3,p$.

The low marked field $M(\sqrt[3]V)$ is one of $\chi_2^{\pm1}\chi_J^{\pm1}$, where $\chi_2=\kappa_{U/V}$, $\chi_J=\kappa_{UV}$ after choosing orientations. The distinct nontrivial low fields for large $p$, and all three rows of [R2075 §1](R2075-first-prime-exclusions-for-the-two-original-low-division-comparisons.md), apply. This low marked field has prime-to-$3p$ conductor at most 2. Consequently it is nontrivial at 2 and 3 and trivial at $p$. At the inert prime $p\equiv2\bmod3$ all rational $p$-adic units are cubes. At 2 all rational dyadic units are cubes as well. Degree two restriction is injective on cube classes. Therefore we may and do write
$$
 V=v y^3,\qquad v\in\{2,4,6,12,18,36\},\quad y\in\mathbf Q^\times .
 \tag{3}
$$

To remove the $p$-part of $c$, keep the same orientation at every prime. The class denoted by $\gamma$ in [R2092 §II, (2092.3)](R2092-simultaneous-physical-characters-and-the-original-eisenstein-conductor-directions.md) is $b^{-1}$. Indeed its convention is $c_0(x)=\psi_{x^4}/\psi_1$ for the short coefficient $x^4$, hence $c_0(x)=\kappa_x$ by the change of variables for $A_{x^2}$. Its cubic comparison $c_0(\gamma)$ is our $\kappa_b^{-1}$. In particular $v_p\gamma=v_pJ\bmod3$ in the actual coefficient frame. If $3\nmid v_pJ$, (2) makes the entire positive-direction product $Q_+$ in that theorem one: it requires $v_q\gamma=v_qJ$, whereas here $v_q\gamma=-v_qJ$ at every active $q\ne p$. The pole product is also one. This contradicts (2092.3) for all large $p$, uniformly in the opposite product. Thus $3\mid v_pJ$ and $3\mid v_p b$; (3) now implies $3\mid v_pU$ and $3\mid v_pc$. In particular $c=2^i3^j$ modulo rational cubes, with $i,j\in\{0,1,2\}$.

### Two true rotation products at the small places

Put $L=3^{v_3(p+1)}$, and choose a faithful character of the $L$-quotient of $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ that is inversion on $\mu_3$. Such a character exists for every $L$ because $\mu_3$ embeds into $C$. Let $\rho$ be its pullback along the true projective rotation and $\Gamma$ its pullback by the residual CM character of $A_1$ in the same frame. The full comparison has sixth power one since $J-1728=-3w^2$, by [the fixed trace theorem, Part 1](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md). Consequently $\rho=\Gamma\kappa_b$.

The full local character $\Gamma_3$ is trivial. On inertia at the ramified $M_3/\mathbf Q_3$ the CM character of $A_1$ has order dividing two, and the remaining unramified odd character is anticyclotomic. At 2 we have $\Gamma_2=\kappa_4^{-1}$: $A_4$ has good reduction (model $Y^2+Y=X^3$), its CM character is the product of that of $A_1$ with $\kappa_4^{-1}$, and its projective odd character at the inert place is trivial. For the last assertion its Frobenius over $\mathbf F_4$ is the scalar $-2$, or use that conjugation fixes the unramified quotient and inverts the character.

Consider $Z=\rho/\kappa_U=\Gamma\kappa_c$ and $\Omega=\rho/\chi_J=\Gamma\kappa_{c/V}$. The first uses both marked low angles, the second just the three-partition angle. Both have true conductor at most 2 outside $3p$, including the dyadic factor since only tame cubic characters occur there. When $L>3$ they have order $L$; when $L=3$ a trivial product gives $H_R=M(\sqrt[3]U)$ or $H_R=M(\sqrt[3]J)$ respectively. These are excluded for large $p$ by [R2062](R2062-an-absolute-prime-bound-on-the-original-mixed-six-division-plane.md) and [R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md). In the first case the direction $U$ is genuinely mixed by distinctness of the two marked low fields.

For nontrivial $Z$, [R2076](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md) forces $Z_3\ne1$. For $\Omega$, if $\Omega_3=1$, use [R2081 B](R2081-the-true-dyadic-sign-and-full-relative-three-primary-rotation.md); and if $\Omega_3\ne1,\Omega_2\ne1$, use R2081 A since the two-sign field $M$ is unramified at two. The nontrivial local odd character at three is necessarily nontrivial on units by anticyclotomicity. Both alternatives would force the bounded conductor to grow with $p$. Hence from $\Omega_2=1$, $Z_3\ne1$ we have the two conditions
$$
                    i\equiv 2+v_2(v)\pmod3,\qquad [c]_3\ne1.       \tag{4}
$$
The same proof also gives $[c]_3\ne[v]_3$.

If $v\in\{2,6,18\}$, (4) leaves $c=3,9$. If $v\in\{4,12,36\}$, it leaves $c=2,6,18$. The choices 3 and 6 have positive rank, witnessed by $(-2,1)\in A_3$ and $(-3,3)\in A_6$. At 5 and 11 they have good supersingular reduction of orders 6 and 12, so their rational torsion order divides 6 (the standard prime-to-residue-characteristic injections suffice, or use the good formal group at both odd primes). There is no rational two-torsion because $c^2$ is not a rational cube, and the displayed points are not three-torsion by the polynomial $3X(X^3+4c^2)$.

### The split residue tests

At $r=7,13$ the actual residual representation on $G_{\mathbf Q_r}\subset G_M$ is that of $A_b$ up to a quadratic scalar twist. This follows from the ordered Cartan line and its conjugate in the CM comparison. Thus, whenever both models admit good reduction up to local quadratic twist, their good trace squares agree: the signed trace congruence modulo $p$ becomes equality up to sign by Hasse and $p>37$.

With (3), a model up to quadratic twist for the original curve is
$$
 Y^2=X^3+3UvyX+2Uv(8-V).
 \tag{5}
$$
Before twisting by $y$ its two short coefficients are $3UV,2UV(8-V)$, giving $j=27UV$ by $UV+(8-V)^2=64$. All factors in (5) are integral at both $r$. If $y=0\bmod r$, model (5) has good reduction with constant coefficient $256v$; $A_b$ similarly has coefficient $256c^2$ there, since $b=cU$ in cube classes. For split $r\ge5$ equality of their trace squares forces $cv$ to be a cube modulo $r$. Indeed their CM Frobenius elements are $\zeta_6^h\pi,\zeta_6^k\pi$ for a generator of a chosen prime above $r$ and the standard cubic comparison of the two coefficients modulo quadratic twists. Equal traces up to sign force the two elements to be equal up to sign or conjugate up to sign. The conjugate alternative is impossible since $(\pi)\ne(\bar\pi)$. Equivalently this follows by the elementary $j=0$ trace sum below. Thus the ratio of the coefficients must be a cube and $v/c^2$ represents $cv$.

At 7 let $C_0=\{\pm1\}, C_1=\{\pm2\}, C_2=\{\pm3\}$ be the cube cosets in cyclic order. If $v\in C_0$, equality forces $c\in C_0$. To see this when $y\ne0\bmod7$, $V=1,-1$, and $U=2-V$ is nonzero. At $V=1$ the invariant is $1728\bmod7$ with trace zero, whereas $A_b$ is ordinary. At $V=-1$ it is $J=3\bmod7$, with absolute trace one (the model $Y^2=X^3+3X+2$). The absolute traces of $A_h$ at 7 for $h\in C_0,C_1,C_2$ are respectively $4,5,1$, by summing the quadratic character of $X^3+h^2$. Here $h=cU=3c$, forcing the claim. The $y=0$ test gives the same condition. This excludes $(6,9)$ and both $(36,2),(36,18)$.

At 13 use $C_0=\{\pm1,\pm5\}, C_1=2C_0,C_2=4C_0$. The absolute traces of $A_h$ for the three cosets are $2,7,5$, respectively, by the same sum. The following are all the nonzero-$y$ residues for the two pairs under test. The required column is the absolute trace of $A_{cU}$; the last column is the actual value for an elliptic curve at the indicated $j$, up to quadratic twist (both possible values at 1728 are listed).

| $(v,c)$ | $V\bmod13$ | $J=V(3-V)\bmod13$ | required | at $J$ |
|---|---|---|---|---|
| $(18,9)$ | $1,5,8,12$ | $2,3,12,9$ | $2,2,5,7$ | $1,5,\{4,6\},1$ |
| $(4,18)$ | $4,7,6,9$ | $9,11,8,11$ | $2,5,7,5$ | $1,2,3,2$ |

All the entries at a non-stack invariant follow from the explicit sum $\left|\sum_{x\bmod13}(\frac{x^3-3kx-2k}{13})\right|$, $k=J/(J-1728)$; at 1728 use $13=3^2+2^2$, or sum $x^3+ax$ for the quartic classes. Both $U$ and $V$ are units in the rows. The starting model with coefficients $3UV,2UV(8-V)$ has discriminant $-16\cdot108\cdot64(UV)^2$, hence is good even at the stack residue. In both rows $cv$ is a noncube modulo 13, excluding $y=0$ also.

Finally $(v,c)=(12,2)$ is impossible at three. Here $v_3V=1\bmod3$ is at least one since $V\in3^{-1}\mathbf Z$, so $v_3U=0$. By the actual local Cardano calculation [R2036, Part B, (1)](R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md), the lines of $b$ and $U/V$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ agree. For clarity, this local statement uses just the geometric three-inertia: its three-part is faithful on both the true Cartan line and $E[2]$, whereas $A_1$ has no cubic inertia on $G_{M_3}$. After the sign giving equality on inertia is chosen, their quotient is unramified and anticyclotomic, hence trivial since $M_3/\mathbf Q_3$ is ramified. Degree-two restriction on rational classes is injective. This argument is independent of the additional size and congruence conditions used in R2036 for its *global* six-sign exclusions. Now $v_3(cU)=0$ while $v_3(U/V)\ne0\bmod3$, a contradiction. These tests leave precisely the three necessary alternatives (1).
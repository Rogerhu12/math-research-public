# Two Laurent residues of the full ramified cubic CM orbit and the shell of valuation thirteen

Use the setting of [the cubic unit construction](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md) in the totally ramified case at two. Thus $F$ has signature $(1,1)$, $L$ is its normal closure, $k$ the imaginary quadratic resolvent, $p>67$ is unramified in $L$ and the cubic character of $L/k$ has ring class conductor $c$. Write $F_2=\mathbf Q_2(\pi)$, $\pi^3=2$, using the unique embedding into this local field. Take the divisor $Z_{\rm CM}$ of (5) there, using the specified complex conjugation.

Fix a split $2$-new fundamental factor $f$, a map $\varphi$ and the map $B(P)=\varphi([3P-r^*r(P)])$ with $r$ the binary forgetful map, as in [the fine calculation](R2119-at-most-two-parameters-per-direction-at-any-frobenius-fixed-marking-on-the-deep-cubic-shells.md). Fix a dyadic coefficient place and use a primitive coordinate of its torus cocharacter lattice over the local ring $R$. Consider the two coordinates $(C_1,C_2)$ of twice the torus logarithm of the sum of $B$ over $w_2 Z_{\rm CM}$, on $\pi,\pi^2$, dropping the constant slot. This is the comparison direction for $\varphi(Z_{\rm CM})$, since on degree zero the two maps differ by $-3$.

We give finite formulas for
$$
                    C_1\bmod2,\qquad (C_2-2C_1)/4\bmod2.              \tag{1}
$$
The second expression is integral. They use the reductions modulo eight of the CM deformations of order $\mathcal O_{c/2}$ and only the residues of three positive coefficients of the logarithmic derivative on each indicated fine annulus. Markings at $p$ need not be fixed by Frobenius.

**Application.** Suppose $C_1$ and the coarse slope $m$ at the canonical order-three marking ($p\equiv-1\bmod3$) are units in $R$. If an original point in this field has $v_2J>12$, $3\nmid v_2J$ and its binary logarithm is on the CM line, then
$$
                v_2J=13,\qquad A/m\equiv 0\text{ or }1\pmod{2R},     \tag{2}
$$
where $A$ is the first regular coefficient of the coarse Laurent unit. Given the CM direction there is at most one parameter on that shell. The line condition holds in particular when $\varphi(Z_{\rm CM})$ is nontorsion and the standard multiplicity is one, by [the CM rank theorem](R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection.md). Neither unit hypothesis is automatic.

## 1. Unramified target models and the three-line choice

The prime two is inert in $k$ and $2\Vert c$. Indeed the cubic character is ramified at two by §1 of the cubic unit construction, and the group $1+2\mathcal O_{k,2}$ is pro-two. Applying $w_2$ to each ascending isogeny replaces it by a descending binary line on a curve of CM order $\mathcal O_{c/2}$, with the transported $p$-marking. Retain all terms with their signs and multiplicities. Put $W=W(\mathbf F_4)$ and let $\sigma$ be its Frobenius.

Here are details that the good models needed on this list can be taken over $W$. The CM vertex has integral invariant and hence potentially good reduction. Its good special fiber is supersingular since the CM field is inert at two. Equivalently the local quadratic field cannot embed into the rational endomorphisms of an ordinary geometric $2$-divisible group, which preserve its two one-dimensional slope pieces. Identify the marked special fiber of the underlying elliptic curve with $C:y^2+y=x^3$. Every geometric endomorphism of $C$ is defined over $\mathbf F_4$ since fourth-power Frobenius is the scalar $-2$.

Use the fine deformation parameter $a$ of $y^2+a xy+y=x^3$ with a chosen lifted three-point as in [the fine annuli, §1](R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md). Choose a CM endomorphism reducing modulo two in the order to a generator of $\mathbf F_4^\times$. Its degree is odd. Its special endomorphism $\beta$ gives a self-map of the deformation disc over $W$. Lift the étale kernel, quotient, and identify the special target by $\beta$. The CM deformation is a fixed point by its lifted endomorphism. On the tangent space at the residual point the derivative is nonidentity. Indeed the tangent scalar of $\beta$ on $C$ is a primitive cube root, as the differential action of the order factors through an embedding of its residue field. In characteristic two the Hasse invariant in these coordinates is $a$ with respect to the invariant differential. It is functorial under odd isogeny and of weight one, so rescaling the target differential on pullback by that primitive cube root multiplies the Hasse coordinate to first order by a primitive cube root. Hence the fixed point equation has simple reduction at zero. By Hensel its unique solution reducing to zero lies in $2W$, also when allowing ramified extensions. This gives the required unramified model. The parameter argument concerns a deformation with fixed special identification, so extra automorphisms of the special fiber do not require quotienting the disc.

There is a unique choice among the four special three-lines making $a\in4W$. Indeed the special abscissae are the four elements of $\mathbf F_4$ since the division polynomial reduces to $x^4+x$. If the selected flex is moved to the origin with tangent of slope $r_0$, the coefficient of $xy$ becomes $a+2r_0$ before scaling. The denominator of that slope reduces to one and $r_0$ reduces to the square of the abscissa. The new coefficient of $y$ reduces to one and the cube-root scaling is a unit over $W$. Thus the four choices give all possible corrections to $a/2$ modulo two. Write $a=4D$, $D\in W$ in this chosen chart.

## 2. The local entries to sum

Let $e$ be the resulting $p$-marking on $C$. It is defined over $\mathbf F_4$ because fourth-power Frobenius is scalar. Use the fine binary parameter $z$, $a=z^2+2/z$. For the specified descending line there is a unique $\zeta\in\mu_3(W)$ for which
$$
            z=-\zeta\pi y,\qquad y^3-2\pi\,(\zeta D)y=1,\qquad
                         y\equiv1\bmod\pi .
$$
This follows from Hensel's lemma on the three simple residual roots after dividing $z$ by $-\pi$. The data of the particular line, including $\zeta$, are retained in the sum.

Take initially individual integral torus coordinates. On this fine annulus a lift of $B$ has slope $M$ and regular Laurent unit $F_e(z)$. Write $c_j$ for the positive coefficients in $zF_e'/F_e$. They are in $W$, since the lift descends over $W[1/2]$ by the constant period argument of [the inert calculation, §2](R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md). The logarithm, up to a constant, is
$$
 M\log z+\sum_{j\ge1}\frac{c_j z^j-\sigma(c_j)(-2/z)^j}{j}.          \tag{3}
$$
Indeed the binary involution carries the marking to its Frobenius conjugate, the distinguished three-line is carried to the same special three-line at abscissa zero, and the fine coordinate changes to $-2/z$. The last statement follows from $u=-z^3$, $u\mapsto-8/u$ and the rational choice on the underlying fine family before adding the $p$-marking. The isogeny identifies the special target by relative Frobenius. The two lifts have constant product by the minus sign on the quotient. Applying $\sigma$ to one lift gives a lift on the conjugate marking, proving (3). No Frobenius-invariance of $e$ is used.

Replace $D$ by $\zeta D$ and $c_j$ by $\zeta^j c_j$ for the rest of this local calculation. Then (3) is evaluated at $-\pi y$ since $\sigma(\zeta)=\zeta^{-1}$. Define two entries over $W/2$ by
$$
 \boxed{\quad
                 b_1=c_1,\qquad
 b_2=\sigma c_7+c_5+M D^2+c_1D .\quad}                                    \tag{4}
$$
Sum the two entries separately over $w_2Z_{\rm CM}$ with all integral multiplicities. The sums descend to $\mathbf F_2$ in each individual coordinate. Project the resulting vectors linearly to $R/2R$. The two answers are exactly (1).

## 3. Precision check

The logarithmic coefficients satisfy
$$
          c_{2^i}\equiv \sigma c_{2^{i-1}}\pmod{2^i W}\quad(i\ge1).
$$
For this, factor off the positive part as in §2 of the fine calculation, now over $W$. In detail, in the node ring $W[[X,Y]]/(XY-2)$ with $X=z$, $Y=2/z$, successive approximation in $(X,Y)$ factors the Laurent unit as a constant times a positive unit and a negative unit. Each mixed monomial reduces to a constant times a pure power since $XY=2$. Factoring the positive unit further into $\prod_{d\ge1}(1-u_d X^d)$ gives $c_j=-\sum_{d\mid j}d\,u_d^{j/d}$. The congruences follow by repeated squaring from $u^2\equiv\sigma u\bmod2$. They survive the $\zeta$ scaling.

Let $(V_1,V_2)$ be the coordinates of twice (3) in the two nonconstant slots over $W[1/2]$. For $D=0$, direct substitution of $z=-\pi$ after the scaling gives
$$
 \begin{aligned}
 V_1&\equiv -2c_1-2\sigma c_2+c_4 &&\pmod4,\\
 V_2&\equiv -2\sigma c_1+c_2-2\sigma c_4+c_8-4c_5 &&\pmod8 .
 \end{aligned}                                                      \tag{5}
$$
Indeed the positive term of index $j$ contributes in slot $j\bmod3$ with coefficient valuation $1+\lfloor j/3\rfloor-v_2(j)$ before multiplying by $c_j$. The negative one uses $2j$ in place of $j$ in the slot and floor. These bounds give the displayed list by inspection through $j=16$, with all larger indices negligible. The monomial has no nonconstant logarithm at $D=0$.

For the variation, $r=y-1=2\pi D/3+O(\pi^8)$ by the equation in §2. Hence
$$
        2\log y\equiv 4\pi D+4\pi^2D^2\bmod8.
$$
The ratio of the Laurent units at $-\pi y,-\pi$ differs from one by $-a_1\pi r$ modulo $\pi^6$, where $a_1$ is the positive linear coefficient of the Laurent unit. All higher positive and all negative terms have difference of order at least $\pi^2 r$. Since $a_1\equiv c_1\bmod2$, the doubled logarithm of this ratio is $4\pi^2 c_1 D\bmod8$. These variations leave $V_1\bmod4$ unchanged and add $4(MD^2+c_1D)$ to $V_2\bmod8$.

By (5), $V_1\equiv c_1\bmod2$ and
$$
 V_2-2\sigma V_1
 \equiv 2\sigma c_1+c_2+\sigma c_4-4c_5+4(MD^2+c_1D)\pmod8,
$$
using $c_8\equiv\sigma c_4\bmod8$ and $\sigma c_4\equiv c_2\bmod2$. It follows that $V_1\equiv b_1\bmod2$ and
$$
     \frac{V_2-2\sigma V_1}{4}\equiv
       \frac{\sigma c_1+c_2}{2}+\frac{\sigma c_4-c_2}{4}
                            +c_5+MD^2+c_1D\pmod2.                  \tag{6}
$$

To reduce (6) to the differential in characteristic two, sum (3) over the three roots of $z^3-az+2=0$ with the marked vertex fixed. The sum is constant because the $B$-images add to zero and the period lattice is discrete. The monomial contributes a constant by the root product. Use the original coefficients before the $\zeta$ scaling for this computation. If $z_0^3=-2$ then near $a=0$ the corresponding root has expansion
$$
             z=z_0(1+t/3+O(t^3)),\qquad t=a/z_0^2 .
$$
The quadratic term vanishes by substitution. The Laurent logarithm can be differentiated termwise there by convergence on interior annuli. At degree one in $a$, summation over the three $z_0$ gives
$$
         \sum_{j\equiv2\ (3)} c_j(-2)^{(j-2)/3}
         +\sum_{j\equiv1\ (3)} \sigma c_j(-2)^{2(j-1)/3}=0.
$$
Thus $c_2+\sigma c_1\equiv2c_5\bmod4$. At degree two, after multiplication by two, the equality is
$$
 \sum_{j\equiv1\ (3)} \frac{j-1}{3}c_j(-2)^{(j-4)/3}
 -
 \sum_{j\equiv2\ (3)} \frac{j+1}{3}\sigma c_j(-2)^{2(j-2)/3}=0,
$$
with the zero term at $j=1$ omitted. Modulo eight this gives
$c_4-\sigma c_2\equiv4c_7-12c_{10}$. These two congruences remain valid after scaling, by $\sigma(\zeta)=\zeta^{-1}$. Finally $c_{10}\equiv\sigma c_5\bmod2$ by the product expansion. Consequently (6) equals $\sigma c_7+c_5+MD^2+c_1D$ modulo two, proving (4).

The logarithm of the sum differs from the sum of the logarithms only by a period correction in the constant slot. The same holds for the invariant abelian logarithm, since valuations and the logarithms of periods give rational constants in the local field variable. The divisor is defined over $F$, so the summed nonconstant slots are in $\mathbf Q_2$ in each integral coordinate. Consequently $\sigma$ on their sum is the identity, proving the descent and (1).

## 4. The original shells

Write $b_1^*,b_2^*$ for the projected sums in (4). If $b_1^*$ is a unit the CM direction has finite slope
$$
                    \rho\equiv 2+4 b_2^*/b_1^*\pmod{8R}.            \tag{7}
$$
In particular $v_2(\rho)=1$. In the notation of [the ramified canonical directions](R2119-ramified-binary-directions-on-the-canonical-order-three-annulus.md), a unit $m$ leaves only the shells $\ell=1,2,7$. In the setting of (2), $\ell=v_2J-11>1$. The presence of a totally ramified binary cubic forces $3\nmid\ell$, since for $3\mid\ell$ a rational cube root of the shell parameter and the convergent integral series $T=\tau(1+T)^{1/3}$ would give a rational binary line. Since $3\nmid v_2J$, only $\ell=2$ remains.

On this shell let $b$ be the odd dyadic unit in §2 of that calculation, with $\rho=f(4b^3)/(2b g(4b^3))$. Formula (1) there gives
$$
         f(4b^3)\equiv m(1+b^3)+2A\pmod4,\qquad
                       2g(4b^3)\equiv m\pmod2 .
$$
Indeed the linear coefficient is $m+2A\bmod4$ by the Laurent unit expansion there, the degree-four logarithmic term contributes $5mb^3/81$, and all later terms vanish at the indicated precision. Thus $\rho\equiv2\bmod4$ forces $2A/m\equiv 2b-1-b^3\bmod4$. According as $b$ is one or three modulo four this gives (2). The uniqueness on that shell follows from the ramified direction calculation.

For completeness, whenever the canonical marking is used on either of the two other shells with $m$ a unit, (7) requires
$$
  b_2^*/b_1^*=0\quad(\ell=1),\qquad
  b_2^*/b_1^*\in A/m+\{0,1\}\quad(\ell=7)
                    \qquad\text{in }R/2R .
$$
The first follows from $\rho\equiv2\bmod8$ there. For the second, $f(2^7b^3)\equiv m+2A\bmod4$ and $2g(2^7b^3)\equiv-m/3\bmod4$ give $\rho\equiv-2b/3+4bA/m\bmod8$. These are tests on the actual CM class sum. They do not assert its primitivity or bound the number of varying fields.

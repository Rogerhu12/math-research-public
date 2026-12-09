# An odd set of original poles from the local squareclasses at two and three

Let $E/\mathbf Q$ be non-CM and suppose that at least one actual nonsplit-normalizer prime $p>37$ has quadratic rotation field $M=\mathbf Q(\sqrt{-3})$. Put $J=j(E)$, let $d$ be the signed squarefree integer representing $-3(J-1728)$, and let

$$
 k_2=\mathbf Q(\sqrt{J-1728})=\mathbf Q(\sqrt{-3d}),\qquad
 \mathcal B(d)=\{q\ge5:q\mid d,\ (3/q)=-1\},\qquad
 \epsilon(q)=(-3/q).

$$
The field $k_2$ is the sign field of the actual action on $E[2]$, and may be trivial. Define $r_2=1$ if $2$ ramifies in $k_2$, and $r_2=0$ otherwise. Define $r_3=1$ if the squareclass of $d$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times2}$ is $[-1]$ or $[3]$, and $r_3=0$ for the classes $[1]$ or $[-3]$.

**Theorem.** Every prime in $\mathcal B(d)$ is a true pole of the original $J$. Moreover

$$
                    |\mathcal B(d)|\equiv r_2+r_3\pmod2.       \tag{1}

$$
In particular $r_2\ne r_3$ forces a nonempty, explicitly prescribed odd set of poles, and excludes integral $J$ on this entire subset. These assertions have no rank, class-number, height, or bounded-positive-contact-support hypothesis.

For any finite choice $T$ of actual exceptional primes $l>37$ on the same curve, with arbitrary attained depths $a_l$, put

$$
 N=\prod_{l\in T}l^{a_l},\qquad
 N_M=\prod_{\substack{l\in T\\K_l=M}}l^{a_l}.

$$
Whenever $\mathcal B(d)\ne\varnothing$, one has the exact divisibilities

$$
 \begin{split}
 N_M&\mid \gcd_{q\in\mathcal B(d)}(q-\epsilon(q)),\\
 N&\mid \gcd_{q\in\mathcal B(d)}(q^2-1),\\
 N&\mid -v_qJ\quad(q\in\mathcal B(d)),\qquad -v_qJ\text{ odd},
 \end{split}                                                   \tag{2}

$$
and therefore

$$
 \log\operatorname{den}J\ge N\sum_{q\in\mathcal B(d)}\log q,
 \qquad q\ge2N_M-1\quad(q\in\mathcal B(d)).                       \tag{3}

$$
Thus the full product of all actual attained levels, allowing different Cartan fields, divides a specific integer computed from $d$ alone. The separate $M$-part has the sharper first gcd. We only multiply divisibilities at already attained levels; no additional Galois layer is asserted.

For example, the easily checked sufficient local condition

$$
                  2\text{ ramifies in }k_2,\qquad
                         d\in\mathbf Q_3^{\times2}

$$
has $r_2=1,r_3=0$. If $d$ is even in any original input with $K_p=M$, the proof also gives

$$
 p\equiv11\pmod{12},\qquad v_2J=6,\qquad
 v_2(J-1728)=7,\qquad d/2\equiv1\pmod4.                         \tag{4}

$$
The condition $r_2\ne r_3$ also includes the complementary local possibilities: it is not restricted to a square at 3 or to negative $d$.

## 1. Which odd primes of the squareclass can be nonpoles?

Fix one original $p$ with $K_p=M$. It is inert in $M$, hence $p\equiv2\pmod3$, and the original curve is potentially good supersingular at $p$. Let $q\in\mathcal B(d)$.

First $q\ne p$. If $q=p$, then $(3/p)=-1$ and $p\equiv2\pmod3$ imply $p\equiv5\pmod{12}$. There is no pole at an original exceptional coefficient prime. Since $v_p(J-1728)$ is odd, it is then positive, so $J\equiv1728\pmod p$. But $1728$ is an ordinary invariant when $p\equiv1\pmod4$, contradicting the actual supersingular reduction after goodization. This only excludes $p$ from $\mathcal B(d)$; it does not claim $p\nmid d$. The own-prime fact is also part of the [original Gaussian contact analysis](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md).

Suppose now that $q$ is not a pole. Since $q\ge5$ and $v_q(J-1728)$ is odd, $J\equiv1728\pmod q$ and $v_qJ=0$. For any integral Weierstrass invariants,

$$
      v_q\Delta=3v_qc_4,\qquad
             v_q(J-1728)=2v_qc_6-v_q\Delta.

$$
Thus $v_q\Delta\equiv3$ or $9\pmod{12}$. Tame geometric inertia has order four. Its determinant is one, and it lies in the original nonsplit Cartan, because $M/\mathbf Q$ is unramified at $q$. This first requires $p\equiv3\pmod4$, since the norm-one part of that Cartan has order $p+1$. Tame Frobenius conjugates the order-four generator by its $q$-th power. The actual Cartan quotient, on the other hand, fixes that generator when $\epsilon(q)=1$ and inverts it when $\epsilon(q)=-1$. Consequently

$$
                     (-1/q)=\epsilon(q)=(-3/q),

$$
which would give $(3/q)=1$. This contradiction proves that every $q\in\mathcal B(d)$ is a true pole. This step reuses the original correlated tame-inertia calculation; the nonemptiness conclusion below is the additional ingredient.

## 2. The even squareclass at 2

Suppose $2\mid d$. The original invariant has no pole at 2, by the [actual Tate criterion](R35-prime-power-tate-criterion.md). Over the maximal unramified base the finite geometric inertia of the potentially good curve embeds faithfully into $E[p]$. Its image is in the Cartan since $M_2/\mathbf Q_2$ is unramified, so it is cyclic.

The possible cyclic orders in the automorphism group of a geometric elliptic curve in characteristic two are $1,2,3,4,6$. One can check the only supersingular case on $y^2+y=x^3$: its automorphisms fixing the origin are

$$
 (x,y)\longmapsto(u^2x+r,\ y+u^2r^2x+t),\quad
 u^3=1,\quad r^4=r,\quad t^2+t=r^3.

$$
For $u=1,r\ne0$ their squares are $(x,y)\mapsto(x,y+1)$, so they have order four. For $u\ne1$ their cubes fix $x$ and have order at most two. The remaining possibilities have order one or two. The ordinary case has only the order-two group.

Since $d$ is even,

$$
             v_2\Delta=2v_2c_6-v_2(J-1728)

$$
is odd. Let $e$ be the degree of the minimal good extension over the maximal unramified field, equivalently the order of this finite geometric inertia. Good discriminant change requires $12\mid e\,v_2\Delta$, hence $4\mid e$. The cyclic list therefore gives $e=4$. In particular $3\mid v_2\Delta$ and $3\mid v_2J$. An order-four determinant-one element in the nonsplit Cartan requires $p\equiv3\pmod4$, so $p\equiv11\pmod{12}$.

Frobenius at 2 is in the exterior coset for $M$ and inverts the inertia generator. The same conjugation relation holds on $E[3]$; its inertia generator $I$ still has order four and $I^2=-1$. For instance the finite order-four inertia injects after reduction of its $3$-adic representation, whose principal congruence kernel is torsion free. Its centralizer in $\mathrm{GL}_2(\mathbf F_3)$ is $\mathbf F_9^\times$. Frobenius is outside that centralizer, is semilinear, and has determinant $2=-1$. It consequently has trace zero and eigenvalues $+1,-1$. Its projective permutation of the four lines is a transposition; the projective permutation of $I$ is a fixed-point-free involution. They commute projectively. A transposition commuting with a double transposition preserves its two pairs. The entire local action therefore has two orbits of size two on the four 3-lines. Their abscissa quartic factors into two monic quadratics over $\mathbf Q_2$.

Use the short model

$$
 y^2=x^3+A x+B,\qquad A=-\frac{3J}{J-1728},\quad
 B=-\frac{2J}{J-1728}.

$$
Quadratic twisting from the original curve preserves these four lines. Their monic equation is

$$
                 X^4+2AX^2+4BX-A^2/3=0.

$$
Write the factors as $X^2+cX+e_0$ and $X^2-cX+f_0$. As $B\ne0$, $c\ne0$. Comparing coefficients gives

$$
 e_0+f_0=2A+c^2,\qquad c(f_0-e_0)=4B,\qquad e_0f_0=-A^2/3,

$$
and elimination gives

$$
        (c^2+4A/3)^3=16B^2+64A^3/27=-\Delta/27,\qquad
               \Delta=\frac{1728^2J^2}{(J-1728)^3}.

$$
There is a unique $t=\sqrt[3]J\in\mathbf Q_2$, since $3\mid v_2J$ and cubing is bijective on dyadic units. Substitution yields

$$
                         c^2=\frac{4t^2}{t^2+12t+144}.         \tag{5}

$$
The denominator in (5) must be a square.

As $v_2(J-1728)$ is odd while $v_2J$ is a nonnegative multiple of three, only $v_2J=3$ or 6 is possible. In the first case $t=2u$, $u$ odd, and the denominator divided by four is $u^2+6u+36$, which is 3 or 7 modulo 8. It is not a square. In the second case $t=4u$, and the denominator divided by 16 is $u^2+3u+9\equiv2+3u\pmod8$; its being a square forces $u\equiv5\pmod8$. Hence $v_2(J-1728)=7$, and the unit squareclass of $d/2$ is

$$
                         -3(u^3-27)/2\equiv1\pmod4.

$$
This proves (4), without any condition at 3.

## 3. Hilbert reciprocity makes the prescribed set odd

For an odd $d$, the local formula gives

$$
 (3,d)_2=(-1)^{(d-1)/2}=(-1)^{r_2},

$$
since the sign field has squareclass $-3d$, which is congruent to $d$ modulo 4. For even $d=2u$, §2 gives $u\equiv1\pmod4$, and

$$
                    (3,d)_2=(3,2)_2(3,u)_2=-1=(-1)^{r_2}.

$$
At 3 put $\beta=v_3d\in\{0,1\}$, $d_0=d/3^\beta$. The odd-prime Hilbert symbol formula is

$$
                        (3,d)_3=(-1)^\beta(d_0/3)=(-1)^{r_3}.

$$
This is negative precisely for the squareclasses $[-1]$ and $[3]$. At every $q\ge5$, $(3,d)_q=(3/q)^{v_qd}$, and the infinite symbol is positive because $3>0$. Hilbert reciprocity therefore gives

$$
               (-1)^{|\mathcal B(d)|}
                  =(3,d)_2(3,d)_3=(-1)^{r_2+r_3},

$$
proving (1). In particular integral original inputs must have $r_2=r_3$. The even-squareclass restriction in §2 is needed here: for an arbitrary even signed squarefree integer the 2-symbol need not equal $(-1)^{r_2}$.

## 4. Every attained layer on the same curve

At each prescribed true pole $q$, the original full-depth Tate test for any actual $l^{a_l}$ gives $l^{a_l}\mid-v_qJ$ and $q^2\equiv1\pmod{l^{a_l}}$. A coefficient prime is never itself a pole, so these tests are away from their respective coefficient prime. If $K_l=M$, the precise sign is

$$
                            q\equiv\epsilon(q)\pmod{l^{a_l}}.

$$
Indeed in the inner Cartan a Frobenius preserving the primitive Tate line is scalar over the unramified quadratic algebra modulo $l^{a_l}$, while in the exterior coset it has trace zero. In the graded Tate representation its two eigenvalues have ratio $q$. The inertia part gives the valuation divisibility. These are the already established full-depth local inputs in [R35](R35-prime-power-tate-criterion.md) and [R2118](R2118-full-depth-inertia-and-principal-ideals.md).

The prime powers belonging to distinct $l$'s are coprime. Multiplying these actual divisibilities gives (2). Because $q\mid d$, $v_q(J-1728)$ is odd, and at a pole it equals $v_qJ$; hence the negative order is an odd multiple of $N$. Formula (3) follows. The inequality $q\ge2N_M-1$ uses that $q-\epsilon(q)$ is a positive even multiple of the odd integer $N_M$.

If the global cube class of $J$ has trivial valuation at every $q\in\mathcal B(d)$, then each of these pole orders is also divisible by three. Thus $3N\mid-v_qJ$ and the first inequality in (3) gains a factor three. This applies, for example, to the four [moving width-six rows](R2119-the-full-local-image-of-the-rational-group-on-a-moving-width-six-mordell-twist.md) with cube representative $4p,4p^2,p,p^2$: the primes in $\mathcal B(d)$ are neither 2 nor their actual coefficient prime $p$.

## 5. Scope

The tame order-four comparison and the full-depth Tate divisibilities are reused original inputs. The new conclusion combines the actual dyadic four-line factorization with the two Hilbert symbols to force a nonempty set of specified poles from just the original local squareclasses at 2 and 3. It then uses those same poles to constrain every already attained level on the same curve. No auxiliary prime has been promoted to an original pole.

The test can exclude an integral original input or a nonintegral input whose displayed gcd is incompatible with an actual prime power. It does not bound $d$, the prescribed primes, or these gcds absolutely over all original curves. When $r_2=r_3$, the set can be empty, and when it is nonempty all its primes may still grow. These remaining cases, and the other Cartan fields without such an $M$-slot, are not excluded by this theorem.

# Three separate CM contact products and their split Frobenius tests on the odd cubic unit line

Use the actual odd cubic line with $3\parallel p+1$ of [the forced orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md). In particular $p>37$ is a nonsplit-normalizer prime of rotation field $M=\mathbf Q(\sqrt{-3})$, and
$$
 \begin{gathered}
     Y=2c^3-1,\quad D=1-c^3,\quad J=6912c^3D,\quad c\in\mathbf Z
                 \text{ odd},\\
     B:y^2=x^3+3cD x-DY,\qquad A_C:y^2=x^3+C,\qquad
                      C=-D/L^2,\qquad B[p]\simeq A_C[p] .
 \end{gathered}
$$
Here $L$ is the actual opposite product. Define the three integers
$$
           T=4Y^2+121,\qquad H_+=3c^3-128,\qquad H_-=3c^3+125,
$$
and the fixed set $S=\{2,3,5,11,17,23\}$. These give the contacts
$$
         J-54000=-432T,\qquad
         J+12288000=-768 H_+H_-.
$$
The first target has order discriminant $-12$ and the second $-27$.

**Theorem.** For **each** $W\in\{T,H_+,H_-\}$ one has
$$
         \prod_{\substack{q\notin S\\3\nmid v_q W}}q
                                 \gg \frac{p^2}{\log^3 p}.           \tag{1}
$$
The supports are disjoint outside $S$, so at least two bounds hold unchanged on deleting $p$, and all three hold on that deletion with $p$ in the numerator.

At any $q\notin S\cup\{p\}$ dividing $W$ and split in $M$ use the following table. The entries of $r$ and $s$ are rational units, tested for cubeness modulo $q$. Write $\epsilon$ for the indicated sign.
$$
 \begin{array}{c|c|c|c|c}
      W&\text{automatic condition}& \epsilon&r&s\\ \hline
      T   &q\equiv1\bmod4,\quad 2\text{ cubic}
           &(-1)^{(q-1)/4}&L&L\\
      H_+ &3/2\text{ cubic}&(-1)^{(q-1)/2}&2L&L\\
      H_- &3\text{ cubic}&+1&L&L/2
 \end{array}                                                       \tag{2}
$$
If $\epsilon=+1$ and $r$ is cubic, the two twists of the equianharmonic curve in the comparison below are already isomorphic over $\mathbf F_q$. In **all other cases** the prime has a representation
$$
       4q=x^2+3y^2,\qquad
       \begin{cases}
                p\mid y&(\epsilon=+1),\\
                p\mid x&(\epsilon=-1),
       \end{cases}
       \qquad x,y\in\mathbf Z,\quad xy\ne0,                         \tag{3}
$$
with $x,y$ both even precisely when $s$ is cubic. In that even case $6\mid y$ if two is also cubic. In particular $q<(p^2+3)/4$ forces the isomorphic case. At $H_-$ the threshold improves to $(3p^2+1)/4$. At $T$ with $L$ cubic, the only way to avoid the isomorphic case is
$$
                  q\equiv5\bmod8,\qquad q=p^2 u^2+27v^2,
        \qquad 2\mid v,\quad uv\ne0,\qquad q\ge p^2+108.            \tag{4}
$$
At $H_+$ with $L$ cubic and $q\equiv7\bmod12$ one has $q\ge4p^2+3$.

The split tests do not require $3\nmid v_qW$. The automatic conditions also hold for inert $q\notin S$ dividing the corresponding integer. No assertion that a specified contact product has split support is needed.

## 1. Separate lower bounds

The identities for the two shifts follow by expansion. Outside $S$ no prime can divide both $H_+$ and $H_-$ by their difference $253$. At either root $Y\equiv\pm253/3$ we have $9T\equiv4\cdot253^2+9\cdot121=257125=5^3\cdot11^2\cdot17$, so $T$ is disjoint from the other two outside $S$.

Take $z=c^3$ in [the two-shift bounds](R2119-cubic-support-at-every-rational-shift-with-fixed-binary-sign-and-at-any-two-shifts-without-it.md). For $T$ use (2) there with the quadratic $4(2z-1)^2+121$. For $H_\pm$ use the second inequality of (1) there pairing each of $128/3,-125/3$ separately with zero, since $R_3(z)=1$. Finally $\log(2+|c^3|)\asymp 1+h(J)\gg p^2$ by [R2061, Part A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md). This gives (1) with the stated deletion.

## 2. Explicit isogenies at the three factors

At any of these primes $cD$ is a unit, since $c^3=0$ or $1$ would give $T=125$ or $H_\pm$ a signed $125$ or $128$ modulo $q$. In particular $L$ is a unit. At $T$ write $Y=\pm11i/2$ modulo $q$ with $i^2=-1$. Then
$$
            c^3=(2\pm11i)/4=(2\pm i)^3/4 ,
$$
so $2$ is cubic. At $H_+$ we have $c^3=128/3$, and at $H_-$ we have $c^3=-125/3$, giving the remaining automatic conditions in (2).

For $W=T$ set $a=5Y/(22c)$. The identities $c^3D=125/16$ and $Y^2=-121/4$ give $a^2=-cD/5,\ a^3=-DY/22$. Thus the reduction of $B$ is
$$
                y^2=x^3-15a^2x+22a^3.
$$
This is the quotient of $A_{a^3}$ by $(-a,0)$, seen by translating this root to zero, using the degree-two quotient of $y^2=x^3-3ax^2+3a^2x$ and translating back on the quotient. With $b=a^3$ this gives
$$
                   C/b=22/(YL^2)=\mp4i/L^2.                        \tag{5}
$$

For $W=H_\pm$ take $a=40Y/(506c)$. Here $c^3D=-16000/9$ and $Y=\pm253/3$, so $a^2=-cD/40$, $a^3=-DY/506$. Now $B$ reduces to
$$
               y^2=x^3-120a^2x+506a^3.
$$
This is a degree-three quotient of $A_{2a^3}$. Indeed the kernel consists of zero and the two points of abscissa $-2a$, of order three by the division polynomial and stable as a set. In the short-model Vélu formula the sums over these points of $3x^2$ and $5x^3+4a^3$ are $24a^2$ and $-72a^3$, giving the displayed coefficients. With $b=2a^3$ this gives
$$
                      C/b=253/(YL^2)=\pm3/L^2.                    \tag{6}
$$

## 3. The sign and the second cube test

Assume $q$ split. The comparison $B[p]\simeq A_C[p]$ and the isogenies just constructed give identical Frobenius characteristic polynomials modulo $p$ on $A_b,A_C$. Let $\Pi_0\in\mathcal O_M$ be Frobenius of $A_1$ with norm $q$. Write the Frobenius elements as
$$
                       \alpha\Pi_0,\qquad \eta\alpha\Pi_0
$$
respectively. Here $\alpha,\eta\in\mu_6$ are the values on $b,C/b$ of the same multiplicative sextic character, by scaling coordinates by the square and cube of a sixth root. In particular $\eta^3$ is the quadratic character of $C/b$. In (5) it is $(-1)^{(q-1)/4}$, since $-1$ is square. In (6) it is $(-1)^{(q-1)/2}$ on $H_+$ and $+1$ on $H_-$, since $-3$ is square. This proves $\eta^3=\epsilon$.

The equality $\eta=1$ is equivalent to $\epsilon=+1$ and $C/b$ cubic. By (5), (6) and the automatic conditions the latter is exactly cubeness of $r$ in the table. When $\eta\ne1$, its reduction modulo the inert prime $p$ is still nontrivial. Comparing the two Frobenius polynomials then gives
$$
                       \bar\Pi_0=\eta\alpha^2\Pi_0\bmod p .
$$
Write $\eta\alpha^2=\epsilon\zeta^2$ for the unique $\zeta\in\mu_3$. Then $\zeta=1$ if and only if $(C/b)b^2$ is a cube. At $T$ this is the previous test, and at $H_\pm$ it tests $\pm12/L^2$ since $b=2a^3$. As $3/2$ is cubic on $H_+$ and $3$ is cubic on $H_-$, these are exactly the tests for $s$.

Set $\zeta\Pi_0=(x+y\sqrt{-3})/2$. It has norm $q$ and its conjugate equals $\epsilon$ times itself modulo $p$. This proves (3), with nonzero coordinates because $q>3$ is prime. Since $A_1$ has full two-torsion here, $\Pi_0\equiv1\bmod2\mathcal O_M$. Thus $\zeta=1$ gives even $x,y$ and $\zeta\ne1$ gives odd $x,y$, using $\mathcal O_M/2=\mathbf F_4$. If also $2$ is cubic, $A_1$ has full three-torsion by the two independent points $(0,1),(-(\sqrt[3]2)^2,\sqrt{-3})$. Hence $\Pi_0\equiv1\bmod6\mathcal O_M$ in this case, which implies $6\mid y$ when $\zeta=1$. These congruences follow by factoring Frobenius minus one through multiplication by two or six, respectively, on the ordinary curve of maximal CM order.

The general thresholds now follow from (3). At $T$ when $L$ is cubic the nonisomorphic case forces $\epsilon=-1$ and $\zeta=1$. Write $x=2pu,\ y=6v$. Since $q\equiv1\bmod4$, $v$ is even, proving (4). At $H_+$ in the specified case we have $\epsilon=-1,\ \zeta=1$, so $q=p^2u^2+3v^2$. Here $q\equiv3\bmod4$ forces $u$ even and gives the last lower bound.

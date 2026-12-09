# The three fixed Dickson fibers behind the two Cartan rows

Status: proved identities and exact valuations at the field characteristic. The external-prime common-unit statement G12 remains open. No new original-prime scan or additional Cartan line is used.

We use the exact coordinates in [the two fixed Pries--Ulmer rows](2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md), especially §§6--7. This note supplies an explicit polynomial description of its three trace subsets and their first nonzero moments. All parameters stay fixed.

Let $p>3$, $p\equiv2\pmod3$, and write $p+1=6k$. Choose $\beta\in\mathbf F_{p^2}$ with $\beta^p=-\beta$, put $D=\beta^2\in\mathbf F_p^\times$, and fix the identification of the cubic roots of unity with the coefficient roots of unity. The element $D$ is a nonsquare. For
$$
 {\cal W}=\{w:w^{p+1}=-1\}
$$
put
$$
 z_w=\beta(w+w^{-1}),\qquad
 h(w)=\beta^{(p-1)/2}w^{3k}\in\{1,-1\},\qquad
 \Theta(w)=-w^{2k}\in\mu_3.
$$
Let $S_j$ be the trace set with $h=1$ and $\Theta=\zeta_3^j$, and set
$$
 E_j(s)=\sum_{z\in S_j}\psi(-sz/2)\quad(s\in\mathbf F_p^\times).
$$
The previously proved coordinate identities are
$$
 B(s)=2E_0(s)-E_1(s)-E_2(s),\qquad
 C(s)=(\zeta_3-\zeta_3^2)(E_1(s)-E_2(s)).
 \tag{1}
$$
The same coefficient place is used in both terms.

## 1. Exact completely split fibers

Define the Dickson polynomials by
$$
 D_0(X,D)=2,\quad D_1(X,D)=X,\quad
 D_{m+1}(X,D)=X D_m(X,D)-D D_{m-1}(X,D).
$$
Their defining identity, proved immediately by the recurrence, is
$$
 D_m(r+D/r,D)=r^m+(D/r)^m.                         \tag{2}
$$

There is a nonzero $a\in\mathbf F_p$ with $a^2=3D^k$ such that, after choosing its sign once to match the specified label $\Theta=\zeta_3$,
$$
 \begin{aligned}
 S_0&=\{z\in\mathbf F_p:D_k(z,D)=0\},\\
 S_1&=\{z\in\mathbf F_p:D_k(z,D)=a\},\\
 S_2&=\{z\in\mathbf F_p:D_k(z,D)=-a\}.
 \end{aligned}                                                   \tag{3}
$$
Each polynomial in (3) has exactly $k$ simple roots in $\mathbf F_p$. In particular,
$$
 D_{3k}(X,D)
  =D_k(X,D)\bigl(D_k(X,D)-a\bigr)\bigl(D_k(X,D)+a\bigr)              \tag{4}
$$
is completely split and squarefree over $\mathbf F_p$. Its roots are precisely the $z$ with $\eta(z^2-4D)=-1$.

To prove this, set $r=\beta w$. Then $N(r)=D$ and
$$
 h(w)=r^{3k}/\beta,\qquad \Theta(w)=-r^{2k}/D^k,\qquad
 z_w=r+r^p=r+D/r.
$$
On the half $h=1$ we have $r^{3k}=\beta$. Consequently for $v=r^k$,
$$
 v^3=\beta,\qquad v^p=D^k/v,\qquad (v^p)^3=-\beta.
$$
Writing $t=v+v^p=D_k(z_w,D)$ gives
$$
                 t^3=3D^k t.                                    \tag{5}
$$
Moreover $\Theta=-v/v^p$. Thus $\Theta=1$ forces $t=0$; for either nontrivial cubic value,
$$
 (v+v^p)^2=3D^k\ne0.
$$
For each fixed pair $(h,\Theta)$, two possible $r$'s differ by an element $\lambda$ satisfying $\lambda^{3k}=\lambda^{2k}=1$, so $\lambda^k=1$. Their $v=r^k$ and hence their $t$ agree. The two nontrivial labels therefore give the two opposite square roots of $3D^k$.

For a fixed trace and norm the two possible $r$'s are $r,r^p$. They are distinct, since $D$ is not a square in $\mathbf F_p$. Their $h$ signs are opposite:
$$
 (r^p)^{3k}/\beta=\beta^p/\beta=-1.
$$
The trace map is thus injective on the half $h=1$. The norm shell has $6k$ elements; its quadratic and cubic characters have independent images, so each specified pair $(h,\Theta)$ has $k$ elements. Formula (5) has now produced $k$ different roots of each monic degree-$k$ polynomial in (3), proving all assertions about those fibers.

The composition identity
$$
 D_{3k}(X,D)=D_3(D_k(X,D),D^k)
            =D_k(X,D)^3-3D^k D_k(X,D)
$$
follows from (2), which proves (4). Finally the traces of elements of norm $D$ are exactly those whose trace--norm quadratic $T^2-zT+D$ is irreducible over $\mathbf F_p$. Repeated roots are impossible since $D$ is nonsquare. This proves the asserted description of all $3k$ traces.

The sign choice for $a$ interchanges $S_1,S_2$ and multiplies $C$ by $-1$; it never changes the two-generator ideal.

## 2. The first unequal moments

For $t\in\{0,a,-a\}$ put
$$
 P_m(t)=\sum_{D_k(z,D)=t} z^m\in\mathbf F_p.
$$
All roots in the sum are simple. Then $P_0(t)=k$, and for $0<m<k$ the value $P_m(t)$ is independent of $t$. More precisely,
$$
 P_k(t)=P_k(0)+kt,                                                \tag{6}
$$
and for $m<2k$ the polynomial expression for $P_m(t)$ has degree at most one in $t$. At $m=2k$ the coefficient of $t^2$ is exactly $k$.

Indeed write
$$
 D_k(X,D)-t=X^k+c_1X^{k-1}+\cdots+c_{k-1}X+c_k-t.
$$
The Newton identities for the power sums give (6), with the constant term first entering at degree $k$. For higher powers the recurrence is
$$
 P_m(t)+c_1P_{m-1}(t)+\cdots+c_{k-1}P_{m-k+1}(t)
                  +(c_k-t)P_{m-k}(t)=0.
$$
Induction gives degree at most $\lfloor m/k\rfloor$ in $t$. At $m=2k$ the sole quadratic contribution is $tP_k(t)$, with coefficient $k$. These identities are also valid when $k=1$, interpreting empty intermediate ranges as empty.

Thus the difference $P_m(a)-P_m(-a)$ first occurs at $m=k$, with value $2ka$, while
$$
 2P_m(0)-P_m(a)-P_m(-a)
$$
vanishes for $m<2k$ and is $-2ka^2$ at $m=2k$.

These are identities in the field characteristic $p$. They are not identities modulo an unrelated coefficient prime. In particular they must not be substituted for the external $q$-adic common-unit claim.

## 3. Exact valuations at $p$

Fix $\psi(x)=\zeta_p^x$, put $\varpi=\zeta_p-1$, and normalize $v_\varpi(\varpi)=1$ in a field containing $\mu_{3p}$. Choose its prime above $p$ compatibly with the fixed cubic labeling. Let $c=-s/2\in\mathbf F_p^\times$. The preceding moments give
$$
 \begin{aligned}
 C(s)&\equiv
 (\zeta_3-\zeta_3^2)\frac{2ka c^k}{k!}\,
              \varpi^k\pmod{\varpi^{k+1}},\\
 B(s)&\equiv
 -\frac{2ka^2 c^{2k}}{(2k)!}\,
              \varpi^{2k}\pmod{\varpi^{2k+1}}.
 \end{aligned}                                                   \tag{7}
$$
The displayed coefficients are interpreted in the residue field for the leading terms. In particular
$$
                    v_\varpi C(s)=k,\qquad
                    v_\varpi B(s)=2k.                            \tag{8}
$$

For clarity, take the exponent of each $\zeta_p^{cz}$ to be its representative $e\in\{0,\ldots,p-1\}$. In
$$
 (1+\varpi)^e=\sum_{j=0}^{p-1}\binom ej\varpi^j
$$
the coefficient $\binom ej$ modulo $p$ is a polynomial in $cz$ of degree $j$, leading coefficient $1/j!$. Hence the vanishing moments give coefficients divisible by $p$ before the indicated first index, and the first coefficient is exactly the moment divided by its factorial. Since $v_\varpi(p)=p-1$ and $2k=(p+1)/3<p-1$, none of these earlier coefficients can affect the stated leading term. This proves (7) and (8).

One can also record the normalized ratio
$$
          \frac{B(s)}{C(s)^2}
             \equiv \binom{2k}{k}^{-1}\pmod{\varpi}.                \tag{9}
$$
Indeed $(\zeta_3-\zeta_3^2)^2=-3$, so the quotient of the two leading coefficients is
$$
 \frac{(k!)^2}{6k(2k)!};
$$
here $6k=p+1\equiv1\pmod p$. All its denominators are units at $p$.

Equation (9) is only a local statement at $p$. It does not assert that $B/C^2$ is integral at any external coefficient prime. The already registered example where one fixed row acquires an external prime factor and the other stays a unit forbids replacing this local statement by such a global divisibility assertion.

## 4. Exact remaining question

For each prescribed coefficient prime $q\ge2p-1$, $q\equiv\pm1\pmod p$, the three functions in (3) are evaluated through the same additive root $\zeta_p$ in the residue field. The unresolved condition is exactly
$$
 \left(E_0(s)-E_1(s),E_0(s)-E_2(s)\right)=\mathcal O_q,
$$
equivalently $(B(s),C(s))=\mathcal O_q$. The Dickson factorization, its separability over $\mathbf F_p$, and the precise valuations (8) at $p$ supply no external-prime Bezout relation. No new original exceptional prime is excluded by this note.

# R3065 — A short mixed point with fixed integer coefficients reads all its usual primary lengths in one finite field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-short-mixed-point-with-fixed-integer-coefficients-reads-all-its-usual-primary-lengths-in-one-finite-field.md)。以下保留全部证明正文。

# A short mixed point with fixed integer coefficients reads all its usual primary lengths in one finite field

Keep $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, the original point $X_N$ and $k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]$ of the [mixed graph formula](../notes/2026-12-13-one-mixed-graph-on-the-original-curve-retains-every-prime-power-denominator-through-all-conductors-on-an-infinite-set.md). All orders below allow $k_p=\infty$. There exist a fixed integer $d$, an infinite increasing sequence $\mathcal P$ of strong split study primes and positive integers $a_i$ associated to $p_i\in\mathcal P$ with the following property. Let $S$ be any nonempty finite set of indices and $N=\prod_{i\in S} p_i^{b_i}$ with arbitrary $b_i\ge1$. Write
$$
 \begin{split}
  \mathcal T_S&=\left\{\prod_{i\in S\setminus\{\min S\}}a_i^{u_i}:
                                             0\le u_i<d\right\},\\
  B_N&=\sum_{a\in\mathcal T_S}[a]\sigma_{a^{-1}}X_N,\qquad
  D=\operatorname{lcm}_{i\in S}\varphi(p_i^{b_i}),\qquad
  H=\prod_{i\in S}p_i^{b_i-1}.
 \end{split}
$$
All coefficients and graph labels in this sum are ordinary integers or their modular inverses. The set of $d^{|S|-1}$ indices is independent of every depth. For any preassigned increasing unbounded function $f\ge1$, the sequence can be chosen so that even $\sum_{a\in\mathcal T_S} a\le f(\max_{i\in S}p_i)$ for every $S$.

There is a positive-density selection of split auxiliary primes $q$ from congruences and the original two rational points at each $p_i$, for which
$$
  \boxed{\quad \operatorname{ord}_{\,A(\mathbf F_{q^D})}
           \left((\operatorname{Fr}_q^H-1)\operatorname{red}_{\mathfrak q} B_N\right)
                \bigg|_{\mathrm{primes\ in}\ N}
                =\prod_{i\in S} p_i^{(b_i-k_{p_i})_+} .\quad}             \tag{1}
$$
The notation on the left retains the factor of the ordinary point order supported on primes dividing $N$. Here $\operatorname{Fr}_q$ is the $q$-power map. Any one common prime above the selected degree-one prime $\mathfrak q$ may be used. The same selection works for *all* subsets and all lower positive exponents, using their own $D,H$ and indicated points. There is no division by a possibly nonunit orbit length. The formula uses neither a CM coefficient on a point nor a quotient in the finite group. It does not express the full global Stickelberger numerator as this short sum.

## The study primes and the integer labels

Refine the induction of the mixed graph formula. Keep all its old splitting requirements and its choices forcing
$$
          p_i\nmid p_j-1,\qquad v_{p_i}(C_{p_j,l})=0\quad
                               (i\ne j,\ l\ge1).                         \tag{2}
$$
The first condition follows from the reverse prescription $(1,t)$ with $t\ne1$, and from increasing the primes. The symbols $C$ denote the full deletion scalars there.

Take the fixed finite set $S_0$ in that construction large enough to contain every old modulus prime, $2,3$ and the rational primes ramifying in the fixed old fields. Fix the exact $S_0$-part $d$ of $p_i-1$ as follows. Start with an auxiliary prime split in all fixed fields and congruent to one on the fixed old ray and modulo $8$, choosing a compatible prime over it splitting in the joint extension. Fix forever its norm congruences to one digit past the valuation of the norm minus one at each member of $S_0$, together with its old generator congruences. This is a consistent fixed Chebotarev condition by construction. It introduces only ramification over $S_0$.

Require every new $p_j$ to be different from one modulo *all* prime divisors outside $S_0$ of earlier $p_i-1$. At every such odd prime where a Legendre symbol was prescribed by the triangular system for the $D_{p_i}$, both signs are available away from one (all these primes are at least five). At previous study primes the norm residue was already a square different from one. Take the fresh reserved prime for the norm-parity prescription off the earlier supports. The other norm requirements are free. These choices are therefore compatible with that induction. In particular
$$
               p_i-1=d c_i,\qquad (c_i,d)=1,\qquad (c_i,c_j)=1\ (i\ne j).
                                                                         \tag{3}
$$

Before choosing $p_i$ take a new rational prime $a_i$ equal to one modulo every previous study prime, outside $S_0$ and outside the finite supports of all congruences at this step, including the fresh reserved prime. Choose it distinct from all earlier labels. Require $a_i$ to generate the order-$d$ quotient of $\mathbf F_{p_i}^\times$. For this impose a generator of the cyclic Kummer group of $a_i^{1/d}$ over $K(\mu_d)$ as Frobenius. The study primes split on $\mu_d$. At a prime over $a_i$ the polynomial $X^d-a_i$ is Eisenstein, and the extension is totally ramified there. Thus over $K(\mu_d)$ its intersection with the extension for the already chosen Frobenius conditions is trivial since that extension is unramified there. The required joint Frobenius therefore exists, and conjugation preserves the generator condition. The residue action is by $a_i^{(p_i-1)/d}$, proving the desired property. Choose $p_i$ larger than all prior labels and $a_i$, and large enough that
$$
                     f(p_i)\ \ge\ \prod_{j\le i}(1+a_j+\cdots+a_j^{d-1}).
$$
Later labels are one modulo earlier primes, so all are units at the needed study primes. This proves the coefficient bound.

## One Frobenius and a transversal at every depth

Apply the [one-vertex selection](../notes/2026-12-13-one-unstabilized-point-on-the-original-curve-reads-every-strict-heegner-digit-at-a-full-order-split-frobenius.md) at every $p_i$ in $S$. In the chosen embedding at $p_i$ specify the two coordinates $x_i,y_i$ of $\psi_A(\mathfrak q)$ by
$$
       x_i\equiv g_i\bmod p_i^{\max(2,b_i)},\qquad
       y_i\equiv1+p_i^{b_i}\bmod p_i^{b_i+1},
$$
with $g_i$ a primitive root at the stated modulus. In addition impose the old principal ray. Take the rational point $R_{p_i}$ reducing the primitive strict logarithmic relation of the two rational basis points modulo $p_i$, and require $R_{p_i}\notin\bar\pi_i A(\mathbf F_q)$ after reduction. All congruences coexist by ray reciprocity. On the absolute commutator of $G_K$ the residual Kummer maps of these points are surjective to each additive $\mathbf F_{p_i}$ by the one-vertex selection proof. They are jointly surjective since their orders are pairwise coprime. Thus in the prescribed ray classes the extra tests have simultaneous relative density $\prod_{i\in S}(1-1/p_i)$ by finite Chebotarev. At a lower exponent $b'_i$ the same test applies: the opposite scalar is still one modulo $p_i^{b'_i}$ and the residual Kummer class is still primitive. Equivalently this is the simultaneous lower-depth assertion of the one-vertex theorem.

Let $G=\prod_{i\in S}(\mathbf Z/p_i^{b_i})^\times$ and let $F$ be the label of $\mathfrak q$, with coordinates $x_i/y_i$ modulo $p_i^{b_i}$. Each coordinate generates the full group. In particular $\langle F\rangle$ has order $D$. By (2) and (3), its projection already accounts for the entire prime-to-$d$ part of $G$: the numbers $c_i p_i^{b_i-1}$ are pairwise coprime and prime to $d$. On the order-$d$ quotients use the individual Frobenius coordinates as generators. Then $F$ gives the diagonal vector of ones. The vectors of the $a_i$ for $i\in S\setminus\{\min S\}$ have zero entries in all earlier coordinates and unit entries on their own diagonal. With the vector of ones first, they form a basis over $\mathbf Z/d$. Hence $\mathcal T_S$ represents $G/\langle F\rangle$ exactly once.

## The reduction on each factor

Fix $i$, abbreviate $p=p_i$, $b=b_i$, $\pi=\pi_i$, and put $D_i=\varphi(p^b)$. The finite group $A(\mathbf F_{q^D})$ has cyclic $\pi$-part of order exactly $p^b$ since
$$
              v_p(x_i^D-1)=1+v_p(D/(p-1))=b .
$$
Here one uses the primitive root modulo $p^2$ and $p\nmid D/D_i$ from (2). Identify this part with the $\pi^b$ quotient. Write $\operatorname{pr}_i$ for the projection. A term $[a]\operatorname{pr}_i\operatorname{red}(\sigma_{a^{-1}} X_N)$ is unchanged if $a$ is multiplied in $G$ by $F$: the extra inverse Frobenius on the point acts by $x_i^{-1}$ and the coefficient picks up $x_i/y_i=x_i\bmod p^b$. Thus in this projection one may use any transversal.

The subgroup $G^{(i)}$ with $i$th entry one maps onto $G/\langle F\rangle$ with kernel of size $D/D_i$. In this subgroup the integer weight is one modulo $p^b$. Consequently
$$
  [D/D_i]\operatorname{pr}_i\operatorname{red} B_N
     =\operatorname{pr}_i\operatorname{red}
                            \operatorname{Tr}_{L_N/L_{p^b}}X_N .         \tag{4}
$$
On this last field the whole group is generated locally by Frobenius. Its action on this projection is the ratio label itself, since the two agree on Frobenius. The complete deletion recurrence of the mixed graph formula therefore evaluates on the right of (4) as multiplication of the one-vertex projection by $\prod_{j\in S\setminus\{i\}} C_{p_j,b_j}$. Any invariant translation ambiguity projects to zero, as $x_i-1$ is a unit. The displayed product and $D/D_i$ are $p$-units. The extension from degree $D_i$ to $D$ leaves the $\pi$-part unchanged. The one-vertex order theorem now gives precisely $p^{(b-k_p)_+}$ for the projection on the left.

Finally $H$ is prime to $p-1$, so $x_i^H-1$ is a unit. On the opposite primary, $v_p(y_i^H-1)=v_p(y_i^D-1)$ since $D/H$ is prime to $p$. Thus $\operatorname{Fr}_q^H-1$ kills the entire opposite primary and preserves the order on this one. This works for all $i$ at once and proves (1), including at lower depths. In a nonzero reading with $p$-part of order $p^a$ it gives the full usual length $2(b-a-e_p)$. Establishing a nonzero reading for infinitely many different study primes remains necessary.

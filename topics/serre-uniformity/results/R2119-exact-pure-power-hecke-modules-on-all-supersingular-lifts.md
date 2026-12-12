# All pure powers of the lift coordinate and their exact Hecke action

Keep the notation of [the full lift theorem via Hu–Wang](R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set.md). Thus $p>37$, $K=\overline{\mathbf F}_p$, $k=\mathbf F_{p^2}$, and $\mathscr D$ consists of the supersingular scalar-Frobenius lifts modulo $p^2$ up to isomorphism. On each marked curve with a chosen special frame let
$$
                  s=\theta/\beta,\qquad \bar s=s^p.
$$
These are two coordinates for polynomial expressions, with unique interpolation in bidegrees less than $p$. Under normalized order-$\ell$ quotients and frame scalings the first coordinate changes by
$$
              s_C=s-b_C/(\ell\beta),\qquad s_{uX}=u^{1-p}s_X .
$$
Let $P_d$ for $0\le d\le p-1$ denote the space of scalar functions on $\mathscr D$ polynomial in $s$ alone, of degree at most $d$ in each frame. Write $V_0$ for functions on the unmarked special curves and $S_v$ for level-one cusp forms of weight $v$ over $K$. Denote by $\mathcal B_\ell$ the sum over all order-$\ell$ quotients on lifts, and by $A_0(\ell)$ the corresponding sum on special classes.

**Theorem (proved).** There are explicit Hecke isomorphisms, for $1\le d\le p-1$,
$$
   (P_d,\mathcal B_\ell)\simeq (V_0,A_0(\ell))\oplus
                               (S_{d(p-1)},\ell T_\ell).            \tag{1}
$$
The two terms are disjoint in good Hecke support. In the second term every simultaneous eigenline is unique for its system. For a system absent from $V_0$ the eigenspace on $P_{p-1}+\iota^* P_{p-1}$ is therefore either zero or two-dimensional, with one line of each Frobenius sign. Its eigenvectors in the first pure direction have exactly the least degree at which that system occurs on a graded piece.

## 1. A derivation and its quotient rule

Use a formal variable $t$ of weight two. On the graded ring of modular forms with $t$ adjoined, extend the Serre derivative $\partial$ as a derivation by
$$
                   \partial t=-t^2-E_4/144 .
$$
Set $\mathfrak d=\partial+w t$ on weight $w$. This too is a derivation, of weight increase two. Evaluation at $t=E_2/12$ on expansions turns it into $\Theta=q\,d/dq$ by the Ramanujan identity. We write $h_C(t)$ for transport with $t$ replaced by $\ell t-b_C$ and the modular coefficients taken on the normalized quotient. Use the Serre field on the cyclic marking as in [the first lift theorem](R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md). Then
$$
                     (\mathfrak d h)_C=\ell\mathfrak d(h_C).         \tag{2}
$$
On modular forms this follows from $(\partial h)_C=\ell\partial(h_C)+w b_C h_C$. To check it on $t$, the constant-term identity in $t$ is
$$
          b_C^2-E_{4,C}/144=-\ell\partial b_C-\ell^2 E_4/144,
$$
and the two nonconstant coefficients match directly. For the constant-term identity one may work first over the complex cyclic marking at $C=\langle1/\ell\rangle$. There $\ell E_2/12-b_C=\ell^2 E_2(\ell\tau)/12$, as in the first lift theorem. Differentiation by $\Theta$ and the Ramanujan identity give the claim. This is an algebraic identity in the marked modular forms and descends and reduces since the marking is étale away from $\ell$ on the open moduli stack. The product rule gives (2).

For a modular form $g$ of weight $w$ one has
$$
       \frac{\partial}{\partial t}\mathfrak d^m g
          = m(w+m-1)\mathfrak d^{m-1}g .
$$
Indeed commuting $\partial/\partial t$ past $\mathfrak d$ on a homogeneous input contributes its weight times that input. The two terms from differentiating $-t^2$ and the change of weight by $-2$ cancel. Summing over the $m$ steps gives the formula. In particular, writing $H$ for the Hasse invariant, $\mathfrak d^2 H$ is independent of $t$ since $2((p-1)+1)=0$ and its degree is below $p$. It is zero since its expansion after setting $t=E_2/12$ is $\Theta^2(1)=0$. Also $\mathfrak d H$ restricts to $\beta$ on the supersingular locus.

## 2. The isomorphism

Define
$$
             L_d(g)(E)=\left.\frac{\mathfrak d^d g}{\beta^d}
                           \right|_{x,\ t=\theta(E)},
                     \qquad g\in S_{d(p-1)} .
$$
Its weight is zero, and $\beta_C=\ell\beta$ together with (2) and $\sum_C g_C=\ell T_\ell g$ gives the Hecke assertion. The product rule and the identities for $H$ give
$$
               L_d(Hg)=d L_{d-1}(g).
$$
The leading $s^d$ coefficient of $L_d(g)$ is
$$
       \prod_{i=0}^{d-1}(d(p-1)+i)\cdot g(x)=(-1)^d d!\,g(x).        \tag{3}
$$
Indeed each step on the leading power $t^i$ adds the factor $d(p-1)+2i-i$. This is invertible throughout our range.

For $a=d(p-1)$ the degree-$d$ quotient $P_d/P_{d-1}$ is exactly the functions $V_a$ of weight $a$ on the framed special points, by taking the coefficient of $s^d$. Conversely every such coefficient times $s^d$ descends under changes of frame by the stated scaling law. The map $S_a\to V_a$ is onto with kernel $H S_{a-(p-1)}$. For details, write $p-1=12r+4i+6j$ with $i,j\in\{0,1\}$. There are $r$ nonelliptic supersingular classes and the two elliptic classes occur for $i=1$ and $j=1$ respectively. Thus
$$
                \dim V_a=r+i\mathbf 1_{6\mid a}+j\mathbf 1_{4\mid a}.
$$
The kernel assertion follows from the simple Hasse zeros, with cuspidality retained since $H$ has constant term one. From $M_*=K[E_4,E_6]$ and $S_* = \Delta M_{*-12}$ the difference $\dim S_a-\dim S_{a-(p-1)}$ equals this dimension, including $d=1$ where $S_0=0$. Equivalently this is the evaluation sequence for the Hasse divisor on the compactified modular stack with the cusp subtracted, whose cokernel is zero because the complementary weight $2-(d-1)(p-1)$ has no forms. Now (3) and induction using $L_d(Hg)$ give (1), with the first summand embedded by pullback and the second by $L_d$.

## 3. Uniqueness and disjointness

In weight $a=d(p-1)$ with $1\le d\le p-1$ a cusp form killed by $\Theta$ on expansions is zero. Indeed $a$ is prime to $p$, so $H\partial g+a(\partial H)g=0$ forces divisibility by $H$ by evaluation at its simple zeros. Division retains the expansion, and repeating reaches weight zero. Thus the prime-to-$p$ Fourier coefficients separate forms in every one of these weights. Since $[q]T_n g=[q^n]g$ for $n$ prime to $p$, a simultaneous good eigenvector is specified by its first coefficient.

By supersingular evaluation $V_0$ has Hecke action $T_\ell$ on $M_{p+1}$. If there were a common system, take normalized eigenforms $f\in M_{p+1}$ and $g\in S_a$. The prime-to-$p$ expansion test also justifies normalization in weight $p+1$ since $M_2=0$. Then the positive coefficients of $g$ away from $p$ are those of $\Theta^{p-2} f$ by the good Hecke recurrences, including the determinant factors. Apply the modular theta operation $h\mapsto H\partial h+v(\partial H)h$ in weight $v$ successively to $f$, with weight increases $p+1$. The initial form is indivisible by $H$, and all input weights are prime to $p$, hence the result is indivisible by $H$. Its final weight is $(p-1)(p+1)$, prime to $p$. Subtracting $H^{p+1-d}g$ gives a form killed by theta yet indivisible by $H$, a contradiction.

The two pure spaces intersect in $V_0$ by the uniqueness of bivariate interpolation. Localizing at a system absent from $V_0$ makes their sum direct. Frobenius exchanges them, proving the dimension and sign assertions. If the system first occurs in degree $d$, the localization on $P_d$ contains a common eigenline and the lower degrees contain none. Uniqueness on the whole space $P_{p-1}$ gives the assertion about exact degree. These arguments apply as well with finitely many good primes omitted, by the finite weight filtration and the usual lift and Chebotarev argument in the full lift theorem.

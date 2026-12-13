# R2979 — A fixed split prime with a simple zero in the purely descending CM trace for the original wild derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-fixed-split-prime-with-a-simple-zero-in-the-purely-descending-cm-trace-for-the-original-wild-derivative.md)。以下保留全部证明正文。

# A fixed split prime with a simple zero in the purely descending CM trace for the original wild derivative

Use the fixed Artin form $g=\theta(\Omega)$ for $K=\mathbf Q(\sqrt{-3})$ and the cubic extension $K(\sqrt[3]{3})/K$. For each sufficiently large split study prime $p$ write $\mathcal G_p(T)$ for the weight-one angular family on the canonical ordinary branch with constant term $g^{[p]}$ and first coefficient $D_p$. The fixed old $\mu_B$-toric test $D$ for $B:y^2=x^3+2025$ gives $P_p(T)=D(\mathcal G_p(T))$, with $P_p(0)=0$ and $h_p=[T]P_p(T)$. These conventions and the implication from $h_p\ne0$ to finiteness of the usual primary are in [the original wild center](../notes/2026-12-13-the-original-wild-central-order-in-one-overconvergent-weight-one-cm-reading-at-the-study-prime-itself.md).

At the single auxiliary prime $7$, let $D^{(k)}$ be the trace over all strictly descending paths of length $k$ from the original toric CM test, with no backtracking and with the usual weight-one Hecke normalization at each step. All endpoints have exact local conductor $7^k$; the trace involves only that conductor. For every $k=3m+2$ with $m\ge0$,
$$
 \begin{split}
 D^{(k)}(g^{[p]})=D^{(k)}(D_p)&=0,\\
 [T^2]D^{(k)}(\mathcal G_p(T))&=
          -\,\frac{12m+13}{7}\,a_7'(0)\,h_p .                              \tag{1}
 \end{split}
$$
The factor $a_7'(0)$ is the normalized logarithm of a fixed non-torsion algebraic number times a nonzero cube-root difference. It is nonzero at every such $p$. More generally these traces increase the exact order of $P_p(T)$ by one, for every $p$ and $m$ in question.

There is an unconditionally nonzero comparison on precisely the same local conductor strata. Replace $\mu_B$ by the unitary CM character of $B_0:y^2=x^3+9$. A single old translated compact toric test $D_0$ can be chosen independently of $p$ and $k$ so that
$$
              D_0^{(k)}(D_p)
                  =-\,\frac{12m+13}{7}\,a_7'(0)\,D_0(g^{[p]})               \tag{2}
$$
is transcendental over $\overline{\mathbf Q}$ at every sufficiently large split $p$ for every $k=3m+2$. In particular each one of these fixed pure-conductor packets contains an individual CM point with transcendental reading at each such $p$.

## The trace polynomials at the split prime

Use the variable $a=a_7(T)$ for the weight-one Hecke eigenvalue. If $7=(z)(\bar z)$, then in the group-ring expansion
$$
 a_7(T)=\Omega((z))(1+T)^{b_p}
          +\Omega((z))^{-1}(1+T)^{-b_p},\qquad
 b_p=\log_p(z/\bar z)/\log_p(1+p).
$$
The nonzero cubes modulo $7$ are $1$ and $-1$, so $\Omega((z))\ne1$ and $a_7(0)=-1$. Thus $a_7'(0)=(\Omega((z))-\Omega((z))^{-1})b_p$. Both $B$ and $B_0$ reduce to $y^2=x^3+2$ modulo $7$. The nonzero cubes $1,-1$ each have three preimages. Among $2,3,1$, the quadratic characters are $1,-1,1$, respectively. Hence the trace of Frobenius of either elliptic curve is $-1$.

In weight one the two horizontal edges on the initial toric packet have total multiplier $h=a_7(B)/7=a_7(B_0)/7=-1/7$. To see the normalization, a weight-one Hecke sum on the spherical model uses $7^{-1/2}$ times each edge, and the diagonal torus translates on the two horizontal edges contribute the mutually inverse unramified values of the unitary test character. Their sum is $a_7(B)/\sqrt7$ for the first test, and similarly for $B_0$. Equivalently, in the algebraic isogeny convention the two numerators are the conjugate CM Frobenius values, and the normalization divides by $7$. The unitary or reciprocal convention for the test gives the same sum. Work on old translates which are spherical at $7$.

Let $J_k(a)$ be the multiplier for the normalized sum over strictly descending paths. The Bruhat–Tits tree gives
$$
  J_0=1,\qquad J_1=a-h,\qquad J_2=aJ_1-6/7,\qquad
  J_{k+1}=aJ_k-J_{k-1}\quad(k\ge2).                                      \tag{3}
$$
Indeed the base has two horizontal and six descending neighbors. A two-step walk from a descending neighbor back to its parent carries factor $1/7$, as the scalar double isogeny is $[7]$, the weight is one, and the central diamond at $7$ is trivial. At the next levels each parent has seven forward children, leading to the final coefficient one in the recurrence. A nonbacktracking extension away from the horizontal apartment raises the local conductor by one. Thus (3) gives the weighted single-stratum trace, without retaining any base or horizontal CM points.

Put $U_{-1}=0$, $U_0=1$ and $U_{j+1}=aU_j-U_{j-1}$. For $k\ge1$,
$$
                       J_k=U_k-hU_{k-1}+7^{-1}U_{k-2},
$$
with the last term omitted at $k=1$. At $a=-1$ the $U_j$ repeat $1,-1,0$. Their derivatives at successive indices $3m,3m+1,3m+2$ are $m,m+1,-2(m+1)$, respectively, by differentiating the recurrence starting at $U_0,U_1$. Consequently
$$
            J_{3m+2}(-1)=0,\qquad
            J_{3m+2}'(-1)=-\frac{12m+13}{7}\ne0.                          \tag{4}
$$
Since $D^{(k)}(\mathcal G_p)=J_k(a_7(T))P_p(T)$ by (3), this proves (1) and the exact order assertion. The factors $z/\bar z$ and $1+p$ are multiplicatively independent modulo torsion: the first has norm one and nonzero valuations at the places over $7$, while the second has norm $(1+p)^2$. Both are $p$-adic units for $p\ne7$. By the $p$-adic logarithm theorem the quotient $b_p$ is transcendental. See [Brumer, *On the units of algebraic number fields*](https://doi.org/10.1112/S0025579300003703).

## The nonzero comparison on the same pure strata

The twists $\psi_{B_0}\Omega^{\pm1}$ give the CM characters for $E_1:y^2=x^3+1$ and $E_{81}:y^2=x^3+81$, in some order. Both have nonzero central values by [the fixed cubic-twist certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). Thus the two factors for the toric period of $g$ against $\mu_{B_0}$ have nonzero product. For clarity, the toric test lies on the split modular curve. At every finite place away from $3$ the local component of $g$ is spherical principal series and has no transfer to the division algebra. At infinity its weight-one limit of discrete series has the matching compact torus character. The global root number is positive, so the local toric sign criterion gives the split algebra at the sole remaining place $3$ as well. The toric period theorem then gives a nonzero translated old test. One may take a single tensor of old translates of the newvector, since these span the local representations. At $7$ and all other unramified places for both data take the spherical vector, whose unramified toric integral is nonzero. This uses the local dichotomy and the Waldspurger formula in [Waldspurger, *Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie*](https://www.numdam.org/item/CM_1985__54_2_173_0/).

In algebraic CM normalization $D_0(g)$ is a nonzero algebraic number, with fixed algebraic weights and invariant differentials. On deleting the two Euler roots at $p$, the horizontal quotient acts on this toric test by a fixed old unit $u_\pi$ times $1/\bar\pi$, for the Lie prime $(\pi)$. Hence
$$
        D_0(g^{[p]})=
         (1-u_\pi\Omega((\pi))/\bar\pi)
         (1-u_\pi\Omega((\bar\pi))/\bar\pi)\,D_0(g)
              \in\overline{\mathbf Q}^{\,\times}.
$$
The units have complex absolute value one and $|\bar\pi|=\sqrt p$. This is the same weight-one canonical quotient calculation as in [the fixed-old-weight comparison](../notes/2026-12-13-one-fixed-old-cm-weight-sequence-and-the-divided-congruence-for-the-original-wild-derivative.md). Apply (3) to $D_0$ and take its first coefficient using (4); this gives (2). Its algebraic factors are nonzero, proving transcendence. Since the old weights and the fixed isogeny normalizations are algebraic, at least one individual value in the finite support is transcendental. For each fixed $k$ one individual point in that packet works on a set of split primes of positive upper relative density by finite pigeonhole.

The reference and original have identical split-prime trace polynomials. In (1) the remaining factor is the original unknown $h_p$; in (2) it is the explicitly nonzero undeformed toric period.

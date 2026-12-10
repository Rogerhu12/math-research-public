# R1590 — The connected trace defect of the raw Euler primitive

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-connected-trace-defect-of-the-raw-euler-primitive-with-arbitrary-integer-lifts.md)。以下保留全部证明正文。

# The full connected trace defect of the raw Euler primitive with arbitrary integer lifts

**Proved.** Let $C=s_{225}$ in the original reduced frame, with additive operator $I=(z\,d/dz)^{-1}$ on zero-constant germs, primitive of constant zero. At a sufficiently large ordinary prime write $T$ for the Igusa parameter, $z=\Omega\log(1+T)$. Use the **unaveraged** measure $\mu$ of $C$, with
$$
       \nu=\mu|_{\mathbf Z_p^\times},\qquad
       \mu=\nu+\kappa[b]_*\mu,\qquad b=\pi/a,\quad\kappa=\eta_C/a
$$
as in the [connected trace formula](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), $p=a\pi$ and $\pi$ connected. Both masses are zero. Put $m=\int\log_p x\,d\nu(x)$, where the logarithm is zero on tame roots. Thus $m=\log_p(1+p)A_p/(p-1)$ with $A_p$ the [original ordinary reading](../notes/2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md); tame averaging preserves it.

Let $h\ge1$, $d_h=\varphi(p^h)$, and let $\mathcal A$ be **any** set of ordinary integer lifts of the units modulo $p^h$. Write $\xi$ for a primitive $p^h$th root and $Q_\xi=\xi-1$ for the corresponding disk point. The sum of the raw germs
$$
               J_{\mathcal A}(T)=\frac1{d_h}\sum_{u\in\mathcal A}
                                     (IC)([u]T)                     \tag{1}
$$
converges on $|T|<p^{-1/\varphi(p^{h+1})}$. Its connected trace defect is
$$
 J_{\mathcal A}(Q_\xi)-
      \frac1{d_h}\sum_{u\in\mathcal A}\log_p u\ C(\xi^u-1)
       =-m\left(\sum_{l=0}^{h-2}\kappa^l+
                           \frac p{p-1}\kappa^{h-1}\right).          \tag{2}
$$
The first sum on the right is empty if $h=1$. For every $h$ the parenthesis is nonzero. The left side therefore tests the entire usual primary group **at any one level**, and the correction uses algebraic coefficients and logarithms of integers. We give an exact vanishing criterion with a nonzero correction below. Individual summands of (1) need not converge at $Q_\xi$: all evaluations use the combined germ.

## A local difference

Put $B_y=(1+T)^y-1$. If $y,t$ are units equal modulo $p^h$, write $v=\log_p(y/t)$. As in the [full-disk expansion of projected primitives, (3)](../notes/2026-12-10-all-ordinary-euler-primitive-radii-and-the-actual-logarithmic-moments-at-each-connected-orbit.md),
$$
           I(B_y-B_t)=\sum_{j\ge1}\frac{v^j}{j!}\Theta^{j-1}B_t,
                 \qquad\Theta=z\,d/dz.
$$
It converges uniformly in the lifts on every smaller closed disk of the asserted radius: the Stirling expansion there bounds $\Theta^i B_t$ by $\max(1,\|\log(1+T)\|)^i$, and the logarithm has norm strictly below $p^{h-1/(p-1)}$. Thus
$$
                   I(B_y-B_t)(Q_\xi)=v(\xi^t-1).                    \tag{3}
$$

## The unit part and every inner contribution

Let $N$ be the transform of $\nu$. Write $r(x)$ for the element of $\mathcal A$ representing a unit $x$. In the sum of $N([u]T)$ replace each integrand $B_{ux}$ by $B_{ux}-B_{r(ux)}$. This does not change the sum because multiplication by $x$ permutes the unit classes and $\nu$ has mass zero. Apply (3) and integrate:
$$
 \frac1{d_h}\sum_u (IN)([u]Q_\xi)
  =\frac1{d_h}\int\sum_u
    (\log_p u+\log_p x-\log_p r(ux))(\xi^{ux}-1)\,d\nu(x).
$$
Again the left side means evaluation of the combined series. The last logarithm contributes zero by the same permutation. The first gives the correction with $N$ in place of $C$. For the middle one the average over $u$ of $\xi^{ux}$ is $-1/(p-1)$ for $h=1$ and zero for $h>1$. The resulting terms are $-pm/(p-1)$ and $-m$ respectively.

For the $l$th inner term $\kappa^l N([b^l]T)$ with $l<h$, the point in (3) becomes $\xi^{b^l}$, of order $p^{h-l}$. The average over all lifts projects uniformly onto the shallower classes. The identical computation holds: the discarded sum involving $r(ux)$ is still independent of $x$. Alternatively keep the original lifts and use (3) at the lower-order point. For $l\ge h$, $[b^l]T$ on the stated open disk lies strictly inside the first circle, and at $Q_\xi$ it is zero. The sum over these $l$ converges on each smaller closed disk since $[b^l]T$ tends uniformly to zero. This proves (1)–(2).

The eigenvalue $\eta_C$ is a root of unity and $|\kappa|_\infty=1/\sqrt p$. For $h=1$ the multiplier is visibly nonzero. For $h\ge2$ the part beyond the leading $1$ has absolute value at most $\frac p{p-1}/(\sqrt p-1)<1$ for our primes. Thus (2) is nonzero precisely when the entire usual primary group is finite.

## Nonzero algebraic coefficients and two independent sets of lifts

All $C(\xi^u-1)$ are algebraic numbers in the chosen $p$-adic embedding. In fact write $C=U P(w^6)$ with $U=(\sigma/w)^{90}$, and take $n=p^h$. The quotient
$$
                     U([n]Z)/U(Z)^{n^2}
$$
in reduced coordinates is an algebraic elliptic function: $\sigma(nz)/\sigma(z)^{n^2}$ is the division function up to a rational leading constant, and the even powers of $w$ are rational. Equivalently this is the rigidified pullback identity for the symmetric theta line. The formal identity holds on the ordinary disk, using integral invertibility of $U$ there. Thus at a point of order $n$ the rational function has a finite nonzero value and determines $U(Z)^{n^2}$ since $U(0)=1$. The remaining factor is algebraic as well. None vanishes: $C(T)$ is $T^6$ times an integral unit at the good large primes by its actual leading coefficient $35\Omega^6$.

Choose the representatives $u$ to be distinct positive primes by Dirichlet's theorem. Their logarithms are linearly independent over $\mathbf Q$ by unique factorization (a rational unit at $p$ of logarithm zero is $\pm1$), hence over $\overline{\mathbf Q}$ by A. Brumer, [*On the units of algebraic number fields*, Mathematika 14 (1967)](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784), applied to their $(p-1)$st powers. Thus the correction in (2) is nonzero at every primitive point. Two disjoint prime lists give independent corrections even if the primitive point is chosen differently in the two lists. In particular at least one raw sum (1) is nonzero for any pair of primitive points, whether or not $m$ vanishes. It is equality to the explicitly nonzero correction, not vanishing of (1), which characterizes an infinite ordinary primary group.


## 补证：Independent period translates and the actual residue transform

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-independent-period-translates-of-the-original-euler-primitive-and-its-exact-ordinary-residue-transform.md)。以下保留全部证明正文。

# The independent period translates of the original Euler primitive and its exact ordinary residue transform

For the original target $C_{\rm hol}=s_{225}$ on $E_1:y^2=x^3+1$ in the reduced degree-ninety frame, write
$$
       \mathcal I(z)=\int_0^z C_{\rm hol}(v)\,\frac{dv}{v},\qquad
       G(z)=\sigma(z)^{-90}\mathcal I(z),\qquad
       R(z)=\sigma(z)^{-90}C_{\rm hol}(z)\in\overline{\mathbf Q}(E_1).
$$
The integrand has a removable singularity at zero since $C_{\rm hol}(z)=35z^6+\cdots$. The primitive is entire, and $G$ is meromorphic on the complex plane. Every finite set of its distinct period translates $G(z+\lambda)$, $\lambda\in\Lambda$, is linearly independent over $\mathbf C$. In particular $G$ is not D-finite over $\mathbf C(E_1)$, **independently** of any $p$-adic extension or trace condition. The same failure of differential finiteness holds after any positive number of successive Euler integrations of $C$ in this meromorphic frame.

At a good ordinary split prime, a finite multiplicative Fourier transform of the actual logarithmic residues of this same primitive gives the native measurement of every primitive wild character. We give the exact transform, the normalization for the original reference, the recovery of the whole ordinary tangent and a first-digit trace through the $2p-1$ jet. Individual nonzero residues and the Fourier weighted tangent are distinguished throughout.

## Independent translates

Write $D=d/dz$ and $\mathscr L=D+90\zeta(z)$, where $\zeta'=-x$. For $\lambda\in\Lambda$ put $G_\lambda(z)=G(z+\lambda)$ and $\eta_\lambda=\zeta(z+\lambda)-\zeta(z)$. Then
$$
                   (\mathscr L+90\eta_\lambda)G_\lambda
                                    =\frac{R(z)}{z+\lambda}.          \tag{1}
$$
The two primitives $z,\zeta(z)$ are algebraically independent over $\mathbf C(E_1)$: their increments on a lattice basis are linearly independent by Legendre's relation, and the integer span of the two resulting vectors is Zariski dense in $\mathbf G_a^2$. Evaluate a putative polynomial relation on all translates of any ordinary point to conclude that all its elliptic coefficients are zero. Thus the right side of (1) belongs to the genuine rational function field $B(Z)$ with $B=\mathbf C(E_1)(\zeta)$ and $Z=z$. The derivation restricts to $B$ and has $DZ=1$.

If $\sum_{\lambda\in H}c_\lambda G_\lambda=0$ for distinct elements of a finite set $H$, apply the commuting product of the operators in (1). The summand from $\lambda$ is now
$$
              c_\lambda\prod_{\mu\in H,\ \mu\ne\lambda}
                   (\mathscr L+90\eta_\mu)\frac{R}{Z+\lambda}.
$$
At the prime $Z+\lambda$ of $B[Z]$ its pole has order $|H|$ and leading coefficient $c_\lambda(-1)^{|H|-1}(|H|-1)!R$ when $c_\lambda\ne0$. All other summands are regular there. This is a valuation in $B(Z)$, so poles of the elliptic coefficient at points of the complex period lattice do not alter this argument. Each $c_\lambda$ must vanish. If $G$ satisfied a homogeneous linear equation over the elliptic function field, its translates would solve that same equation and belong to a finite-dimensional complex solution space at an ordinary point. Finally if the meromorphic-frame $j$th Euler primitive were D-finite for some $j>1$, multiplication by $z$ and the operation $\mathscr L$ would take it to a D-finite $(j-1)$st primitive. Here $z$ and $\zeta$ are D-finite over the elliptic function field, and finite differential spans are closed under products and sums. Repetition contradicts the case $j=1$.

## The connected torsion residues and all multiplicative characters

Fix a sufficiently large ordinary split prime $p$ in its original CM marking. In the ordinary Igusa coordinate $T$ let $z(T)=\Omega\log(1+T)$. Denote the actual bounded Amice series of $S=C,V$ by $S(T)$, with $V=a_{5625}/a_{5625}(0)$ and $V(0)=1$. Write $\mu_S$ for its measure on $\mathbf Z_p$, and $\nu_S$ for the restriction of $\mu_S$ to the units. The [original connected Euler formula](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) gives
$$
      \nu_S=\mu_S-\kappa_S[b]_*\mu_S,\quad
            b=\pi/a,\quad p=a\pi,\quad v_p(b)=1,\quad
            \kappa_S=\eta_S/a\ \text{a unit}.
$$
In particular $\nu_C(1)=0$, and $\nu_V(1)=1-\kappa_V$. In the formulas where the reference is divided out we use the original ordinary marking with $\nu_V(1)$ a unit, as in the native bounded ratio comparison. The target-only tangent formula below needs no reference division.

For $Q=\xi-1\ne0$ with $\xi$ of $p$-power order, set
$$
          B_S(\xi)=\operatorname{res}_{T=Q}
                       \left(S(T)\frac{dz(T)}{z(T)}\right)=S(Q).
                                                                    \tag{2}
$$
This uses the simple zero of $\log(1+T)$ at $Q$ and the same ordinary frame at every point. For $V$ one may equally use the primitive of $(V-V(0))\,dz/z$ in the primitive-character transform below, since constants have zero primitive transform. For the unmodified target all the nontrivial torsion residues in (2) have exact valuation $6/\varphi(p^N)$ at order $p^N$: the sheet has $C(T)=T^6$ times an integral unit. The coefficient $35\Omega^6$ is a unit here. Each further integration of the original target against $dz/z$ creates a local term $C(Q)(\log z)^j/j!$ in the $j$th primitive. This is a local expression up to terms of smaller logarithmic degree and analytic terms vanishing at $Q$. It follows inductively in the local parameter $z=z(T)$, starting with (2).

Let $N\ge2$, $M=p^N$, $\zeta_M$ primitive, and $\theta$ a primitive character of $(\mathbf Z/M)^\times$ trivial on the tame subgroup. Use
$$
           \tau(\theta^{-1})=\sum_{t\in(\mathbf Z/M)^\times}
                                    \theta(t)^{-1}\zeta_M^t.
$$
Then
$$
 \sum_{t\in(\mathbf Z/M)^\times}\theta(t)^{-1}B_S(\zeta_M^t)
                    =\tau(\theta^{-1})\int_{\mathbf Z_p^\times}
                                                  \theta(x)\,d\nu_S(x).
                                                                    \tag{3}
$$
Indeed $B_S(\zeta_M^t)=\int \zeta_M^{tx}d\mu_S(x)$. For $x$ a unit the inner sum is the indicated Gauss sum times $\theta(x)$ after reindexing; for $p\mid x$ it vanishes by primitivity. This discards the actual inner ball with its correct sign without replacing either section. The Gauss sum is nonzero. In these conventions its valuation is $N/2$: its product with the inverse-character Gauss sum is $\theta(-1)M=M$, and the automorphism inverting $\zeta_M$ conjugates these two Gauss sums since the character has $p$-power order. The choice of reciprocal Artin orientation inverts the characters on both sides.

Take $g=1+p$ and $\ell(x)=\log\langle x\rangle/\log g$ on the units, so $\int\theta\,d\nu_S$ is the native multiplicative Amice series evaluated at $\theta(g)-1$. Thus the quotient of the two left sides of (3) for $C,V$ is the finite-character value of the actual native physical ratio. At $N=1$ its sole tame-trivial value is the augmentation zero. For $j\ge1$ use $0\le a_j(x)<p^j$ with $a_j(x)\equiv\ell(x)\bmod p^j$. Finite Fourier inversion on the multiplicative principal quotient of order $p^j$ reconstructs its coset masses from all characters of that quotient, applying (3) separately at each exact conductor and using the actual mass at the trivial character. Consequently $\int a_j(x)\,d\nu_C(x)$ is determined by these residues and differs from the physical linear moment
$$
                         A=\int \ell(x)\,d\nu_C(x)
$$
by an element of $p^j\mathcal O$. This recovers every $p$-adic digit with no limit of individual primitive roots toward zero. The original second-difference reading uses $(p-1)A$ for the convention with $\log(t^{p-1})/\log g$. Division by $\nu_V(1)$ gives the original mass-zero ratio's tangent.

## An additive trace for the first digit

For $M=p^2$ and $p\nmid t$, put
$$
          B_C^0(t)=\frac1{p-1}\sum_{\epsilon\in\mu_{p-1}}
                                     B_C(\zeta_M^{\epsilon t}).
$$
The Teichmüller exponent is reduced modulo $p^2$. The first digit is
$$
 A\equiv-\frac{p-1}{p}\sum_{t\in(\mathbf Z/p^2)^\times}
                 B_C^0(t)\frac{\zeta_{p^2}^{-t}}{1-\zeta_p^{-t}}
                                                       \pmod{p\mathcal O},
 \qquad \zeta_p=\zeta_{p^2}^{\,p}.                                \tag{4}
$$
In fact its right side is exactly $\int a_1(x)\,d\nu_C(x)$ before taking the congruence. To verify the normalization, first use the additive Fourier inversion for masses modulo $p^2$ with normalization $p^{-2}$, using the Amice transform of $\nu_C$. Write a unit uniquely as $\epsilon(1+p)^j\bmod p^2$ with $0\le j<p$. The discrete logarithm $a_1$ is $j$. For primitive additive frequency $t$ the inner sum uses
$$
          \sum_{j=0}^{p-1}j\,(\zeta_p^{-t\epsilon})^j
                         =-p/(1-\zeta_p^{-t\epsilon}).
$$
Reindexing by $t\epsilon$ gives the tame average and factor in (4). At additive frequency zero the measure mass is zero. For nonzero additive frequencies divisible by $p$, the inner additive sum has a constant weight independent of the frequency, because $\sum_\epsilon \zeta_p^{-t'\epsilon}=-1$ for $t'\ne0\bmod p$. Their total transform also vanishes, since $\nu_C$ has unit support and zero mass.

For primitive additive frequency, the tame average of the inner-ball correction $\kappa_C C(\zeta_{p^2}^{\,bt}-1)$ is zero. In fact $b$ has valuation one, and the points in that average run over all nonidentity connected $p$-torsion points. Their sum of the **values of $C$** is zero by the connected trace formula at the identity and $C(0)=0$. This justifies the bare residues (2) in (4).

Only the original $T$ coefficients of $C$ of degrees at most $2p-1$ are needed in (4) modulo $p$. Indeed over the fixed completed unramified base, the cyclotomic extension at level $p^2$ has ramification index $e=p(p-1)$ and different exponent $d=p(2p-3)$. This follows by differentiating $\Phi_{p^2}$ at $\zeta_{p^2}$. Write $v_{\rm top}(\zeta_{p^2}-1)=1$, so $v_{\rm top}(1-\zeta_p)=p$. An omitted $T^{2p}$ tail, also after every tame substitution with integral coefficients, has valuation at least $2p$; after division by $1-\zeta_p$ it has valuation at least $p=2e-d$. Its full Galois trace is therefore divisible by $p^2$, by the inverse different. After the division by $p$ in (4) the ambiguity is zero modulo $p$. The roots in this trace are conjugated over the unramified base of the original Igusa series, so all the indicated coefficients stay fixed.

The independence of the complex period translates concerns the actual entire Euler primitive. The $p$-adic conclusion is the finite weighted transform (3) and its tangent recovery (4). No nonvanishing of the native weighted sum in (4) follows from the nonzero individual residues.

# R2525 — A power-saving classical weight cutoff for the entire inert Hilbert test by four rational phases

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-power-saving-classical-weight-cutoff-for-the-entire-inert-hilbert-test-by-four-rational-phases.md)。以下保留全部证明正文。

# A power-saving classical weight cutoff for the entire inert Hilbert test by four rational phases

Take $E:y^2=x^3+225$, $N=24300$ and sufficiently large primes
$$
                    p,q\equiv11\bmod120,\qquad p\mid q+1,
                    \qquad q\le p^C
$$
with $C$ fixed. Put $P=pq$. Use the full one-conductor reading modulo $p$ at $q$ from [the first Witt test](../notes/2026-12-12-the-full-first-heegner-derivative-as-one-harmonic-quadratic-ternary-theta-series-at-the-study-prime-itself.md), varying over **all** fundamental imaginary quadratic fields split at $2,3,5$ and inert at $p,q$. We give a power saving for its detection by homogeneous cusp forms on one fixed level.

Fix $0<\delta<1/24$. If any reading is nonzero, one of the [classical forms of the Tate interpolation](../notes/2026-12-12-classical-homogeneous-weights-for-the-full-katz-measure-by-the-tate-formal-group.md) with $a=2$ or $120$, $m=1$, has a nonzero coefficient at
$$
            k\ll_N Pp^{-2\delta},\qquad
            \text{weight}\ll_N Pp^{-\delta},\qquad
            \text{level }\Gamma_1(16N).                              \tag{1}
$$
The converse holds for any nonzero coefficient of those forms. If $q\ge p^2$ one may take any $\delta<1/12$, using just $a=120$. The parameters are nonsquares at both primes since $(2/11)=-1$ and $(3/11)=(5/11)=1$ with the same residue classes at the relevant moduli. We can take the fixed odd marking character with the prescribed local Atkin–Lehner signs. The nonvanishing in (1) implies vanishing of the whole usual $p$-primary. The assertion is an equivalence of tests, conditional on no lower bound for their values.

## Starting with a small fundamental discriminant

We record the bound used here because the original generic-square argument was stated on the other local lattice. If any of the stated readings is nonzero then one has such a reading with
$$
                    D=|\operatorname{disc}(F)|\le C_0P,
                         \qquad C_0=24N.                            \tag{2}
$$
Indeed use the unscaled trace-zero norm $B=\operatorname{nrd}(w)$ and the harmonic quadratic of the first Witt test. Sum the individual quotient-line polynomials against the nonsplit logarithm weight for each nonsquare shell at $q$ and against the odd marking character on $\nu(w)\bmod60$. The same norm selects both crystalline orientations with equal readings and the old signs make the eight marking contributions agree. Thus any nonzero fundamental reading gives a nonzero component. Conversely original nonzero coefficients of this vector at square-imprimitive indices give a nonzero fundamental reading at an index no larger, by the complete Hecke norm argument of the first Witt test. At $p\mid B$ the polynomial vanishes pointwise modulo $p$.

Apply the [generic-square norm](../notes/2026-12-11-a-linear-index-bound-for-the-entire-inert-theta-test-by-a-generic-square.md) with exponents $B/q$. On this lattice the kernel of the old scalar residue has level dividing $16Np$: the old local norm away from $p$ is $-u^2-4Nvw$ with the scalar coordinate divisible by $4,3,5$ at the respective places, and the local diagonal valuations at $p$ are $0,1,1$. The old local discriminant modules are common across the marked vertices. For the doubled lattice the weight is seven. The finite action at $q$ is the tensor square of the ternary action, and the nonsplit quotient applies as before: constants cancel by the full Hecke sum and split differences cancel by the horizontal permutations on both types, with the old scalar retained. These statements apply to the fractional exponents of the transforms too. Thus a generic linear combination squared has at each slash for the cosets from full level inside $\Gamma_0(16Np)$ nonzero reduction and order at least $2 B_{\min}/q$. The choice avoids finitely many proper linear subspaces over the algebraic closure because the quotient transformations are invertible. The weight-seven norm bound gives
$$
      B_{\min}\le(7/24)q[\mathrm{SL}_2(\mathbf Z):\Gamma_0(16Np)]
                      =(56/5)Nq(p+1)\le C_0P .
$$
This proves (2).

## At least one phase with no small-denominator obstruction

For each $a\in\{2,120\}$ choose the two roots $n_{a,+},n_{a,-}$ of
$$
                         a n^2\equiv-D\bmod P
$$
having the same reduction at $p$ and opposite reductions at $q$. These are units. We will use a prime multiplier on **one** of these four phases. Choose $\epsilon>0$ with $24\delta+12\epsilon<1$, and put
$$
 X=P^{1/2}p^{-\delta},\qquad
 H=\lfloor p^{\delta+\epsilon}\rfloor,\qquad
 Y=\lfloor X p^{-2\delta-\epsilon}\rfloor .
$$
There is a root $n_0$ in the list such that for every $1\le h\le H$ and $j=0,1,2$, the phase $h n_0/P+j/3$ has a reduced approximation $b/r$ with
$$
        p^{2\delta+\epsilon}<r\le Y,\qquad
              |h n_0/P+j/3-b/r|\le1/(rY).                          \tag{3}
$$
For otherwise, choose one offending $h,j$ for each root. Dirichlet approximation gives a denominator at most $p^{2\delta+\epsilon}$ for each such phase. Clearing it gives for each root integers $d_i,m_i$ with
$$
  1\le d_i=3h_i r_i\ll p^{3\delta+2\epsilon},\qquad
  m_i\equiv d_i n_i\bmod P,\qquad
  |m_i|\le3P/Y\ll P^{1/2} p^{3\delta+\epsilon}.
$$
For each $a$ put
$$
                 z_a=(m_+d_-+m_-d_+)/q,\qquad t_a=d_+d_- .
$$
This is integral by the opposite signs at $q$, and
$$
 qz_a\equiv 2 n_{a,+}t_a\bmod p,\quad
 0<|z_a|\ll\sqrt{p/q}\,p^{6\delta+3\epsilon},\quad
                   t_a\ll p^{6\delta+4\epsilon}.
$$
In particular $z_a$ cannot be zero as the small denominators are units at $p$. The two congruences force
$$
                  2z_2^2t_{120}^2\equiv120z_{120}^2t_2^2\bmod p .
$$
Both sides are $O((p/q)p^{24\delta+14\epsilon})$. Take $\epsilon$ smaller if necessary so $24\delta+14\epsilon<1$. Since $q>p$, the equality holds in the integers for large $p$. This is impossible since $60$ is not a square. When $q\ge p^2$ the single pair for $a=120$ already gives $0<|z_a|=o(1)$ with $6\delta+3\epsilon<1/2$. In that case choose $\epsilon$ by this last inequality and omit the two-parameter comparison. This proves (3).

## A short multiplier preserving the entire reading

Write $\|\,\|$ for distance to an integer. There are $\gg Xp^{-\delta}/\log X$ primes $\ell$ in $(X/2,X]$ with
$$
                \ell\equiv2\bmod3,\qquad
                   \|\ell n_0/P\|\le p^{-\delta}.                    \tag{4}
$$
For detail, use the classical Vaughan bound for the von Mangoldt exponential sum at a reduced approximation of error at most $r^{-2}$,
$$
         \ll (Xr^{-1/2}+X^{4/5}+\sqrt{Xr})\log^4(2X),
$$
as in [Montgomery–Vaughan, Chapter 17](https://personal.science.psu.edu/rcv4/Vol2/Vol2.pdf) or [Kumchev's application of Vaughan's Theorem 3.1](https://tigerweb.towson.edu/akumchev/a23.pdf). Use (3) for both endpoints, inserting the condition modulo three by additive characters. Uniformly for $1\le h\le H$ the sum is $O(Xp^{-\delta-\epsilon/2}\log^4(2X))$ after taking $\epsilon$ sufficiently small, since $X\ge p^{1-\delta}$ and $(1-\delta)/5>\delta+\epsilon/2$. The sum of the weights is asymptotic to $X/4$ by the prime number theorem modulo three. Weighted Erdős–Turán therefore gives the required interval mass, since $H^{-1}$ and the normalized errors times $\log(2H)$ are $o(p^{-\delta})$ for $q\le p^C$. Prime powers contribute $O(\sqrt X\log^2 X)$, proving (4). We can avoid every prime dividing $6Np qD$ by (2).

Let $n$ be the least absolute residue of $\ell n_0\bmod P$ and put $B=\ell^2 D$. Thus
$$
                     k=\frac{B+a n^2}{P}
                         \le (C_0+120)P p^{-2\delta}.                \tag{5}
$$
The complete coefficient $Z_\eta(B,n)$ is nonzero. Here it matters that the multiplier is inert for the **target** CM field. To verify this use the [square-change identity (6)](../notes/2026-12-11-the-fixed-weight-three-form-under-hecke-trace-and-square-changes-of-the-unary-parameter.md) on the unit chart. The linear polynomial reading there is twice the chosen eigenvalue times the local logarithmic reading, with the common choice of sign at the crystalline line. That eigenvalue is multiplied by $\ell$. The new $n$ can replace $\ell n_0$ since the two label conditions use only its residues modulo $p,q$. Canceling the unit eigenvalue and the factor $\ell$ in (6) gives
$$
           Z_\eta(\ell^2D,n)=
                \eta(\ell)\left(a_\ell(E)-\left(\frac{-D}{\ell}\right)\right)
                                         Z_\eta(D,n_0) .
$$
The lower square term is absent since $\ell\nmid D$. Equivalently the full norm from conductor $\ell$ contributes the Hecke sum less the horizontal terms, and the old imprimitive copies restore one. Since $a_\ell(E)=0$ the displayed multiplier is a unit. Both roots at $q$ are allowed, as changing the sign just negates the chosen relative logarithm. At the old orientations the fixed matching character gives the same nonzero reading times a unit by the [fixed character comparison](../notes/2026-12-12-the-full-translation-rank-of-the-hilbert-measure-from-one-physical-coefficient.md).

Apply the homogeneous interpolation theorem with $K=\lceil(C_0+120)P p^{-2\delta}\rceil$. At least one form must have some nonzero coefficient through $K$ by (5) and exact recovery. Since $v_p(J!)\le J/(p-1)$ the weight bound in (1) follows. Both old levels equal $16N$. Conversely a nonzero form coefficient requires a nonzero complete sum by its expansion, and that sum descends to a fundamental field. This finishes the finite detection theorem. It does not establish that any one of these tests succeeds as $p$ ranges over an infinite set.

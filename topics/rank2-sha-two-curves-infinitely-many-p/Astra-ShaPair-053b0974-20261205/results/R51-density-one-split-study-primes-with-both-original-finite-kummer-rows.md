# Density-one split study primes with simultaneous original finite Kummer rows

**已证明（中间结果）。** This supplies auxiliary primes of controlled size for the two original rank-two curves. The nonvanishing of an original Katz/Robert coefficient, and hence the infinitely-many-primes assertion for the usual Tate–Shafarevich groups, remains open.

Fix independent rational points $P_d,Q_d$ on each $E_d$, $d=137,219$, using the registered rank-two certificates of the mother topic. Put $D=8\cdot137\cdot219$. Fix
$$
                    \frac12<\beta<\frac{17}{32}.
$$
For all sufficiently large real $P$, put $X=P^{1/\beta}$. Except for
$$
 O_{D,P_d,Q_d,\beta}\left(\frac{P}{(\log P)^2}
                                  +P^{1/\beta-1}\right)
 \tag{1}
$$
primes $p\in(P,2P]$ with $p\equiv1\pmod4$, each such $p$ has
$$
                         \gg \frac{X}{P\log X}
 \tag{2}
$$
distinct primes $q\in(X,2X]$ satisfying all of the following:
$$
 \begin{gathered}
 q\equiv-1\pmod{Dp},\qquad v_p(q+1)=1,\\
 \operatorname{im}\bigl(\langle P_d,Q_d\rangle
              \longrightarrow E_d(\mathbf Q_q)/pE_d(\mathbf Q_q)\bigr)
                    \ne0\quad(d=137,219).
 \end{gathered}
 \tag{3}
$$
Both nonzero images use the **same** $q$. The target in (3) is the usual local Kummer quotient and is cyclic of order $p$.

In particular these study primes have relative density one among the split rational primes. One can prescribe any further fixed reduced congruence class for $p$ compatible with splitting and obtain the same relative-density-one assertion in that class. Any fixed number of distinct auxiliary primes can be chosen simultaneously for each sufficiently large surviving $p$.

## 1. The published prime-progression input

Use É. Fouvry, *On binary cyclotomic polynomials*, Algebra & Number Theory **7** (2013), 1207–1223, [Lemma 7, printed p. 1212](https://msp.org/ant/2013/7-5/ant-v7-n5-p07-p.pdf). In the notation needed here, for any fixed $\kappa<17/32$ and sufficiently large $X$, all but $O(R/(\log R)^2)$ integers $r\in(R,2R]$, with $R<X^\kappa$, satisfy
$$
 \pi(2X;r,-1)-\pi(X;r,-1)
             \ge \alpha_\kappa\,\frac{X}{\varphi(r)\log X}
 \tag{4}
$$
for a positive constant $\alpha_\kappa$. This is the lemma's fixed residue $s=-1$; its inverse is also $-1$, so the reciprocal-residue convention makes no change.

Choose $\beta<\kappa<17/32$, set $R=DP$, and apply (4) to the actual integer moduli $r=Dp$. The inequality $DP<X^\kappa$ holds for large $P$. Among primes in $(P,2P]$, at most $O_D(P/(\log P)^2)$ give an exceptional modulus. For all others, since $\varphi(Dp)=\varphi(D)(p-1)$,
$$
 \#\{q\in(X,2X]:q\equiv-1\pmod{Dp},\ q\text{ prime}\}
                    \ge c_D\,\frac{X}{P\log X}
 \tag{5}
$$
with $c_D>0$ independent of $p,P$.

Restricting these moduli to $p\equiv1\pmod4$, or to any additional fixed reduced progression, does not increase the exceptional count. The prime number theorem in the chosen fixed progression gives $\asymp P/\log P$ candidate primes, so the exceptional set is of relative density zero.

Since $\beta>1/2$, for large $P$ one has $P^2>2X+1$. Thus every $q$ in (5) has $v_p(q+1)=1$, and a prime $q\in(X,2X]$ can belong to (5) for at most one prime $p\in(P,2P]$. These two facts will permit removal of the actual marked-point exceptions without changing the leading count.

## 2. The local groups on the original curves

Every $q$ in (5) is a prime of good reduction for both original equations and satisfies $q\equiv3\pmod4$. For either $d$, write $\chi_q$ for the quadratic character of $\mathbf F_q$, extended by zero. Replacing $x$ by $-x$ in
$$
                 \sum_{x\in\mathbf F_q}\chi_q(x^3-d^2x)
$$
changes its sign because $\chi_q(-1)=-1$. The sum is therefore zero, and
$$
                          \#E_d(\mathbf F_q)=q+1=ph,
            \qquad h\le\frac{2X+1}{P},\quad (p,h)=1.
 \tag{6}
$$
The $p$-primary subgroup has order $p$, hence $E_d(\mathbf F_q)/pE_d(\mathbf F_q)$ is cyclic of order $p$. Reduction induces
$$
 E_d(\mathbf Q_q)/pE_d(\mathbf Q_q)
                       \simeq E_d(\mathbf F_q)/pE_d(\mathbf F_q).
 \tag{7}
$$
Indeed reduction is surjective at good reduction, and its formal-group kernel is uniquely $p$-divisible since $p\ne q$; the inverse follows from the formal inverse function theorem for the multiplication-by-$p$ series, whose linear coefficient is a $q$-adic unit. Composing (7) with the Kummer injection gives precisely the usual finite local image in $H^1(\mathbf Q_q,E_d[p])$.

If both $P_d,Q_d$ have zero image in (7), their reductions lie in the subgroup $pE_d(\mathbf F_q)$ of order $h$. Consider the $(L+1)^2$ points
$$
             aP_d+bQ_d,\qquad 0\le a,b\le L,\quad
             L=\lfloor\sqrt h\rfloor+1.
$$
There are more such pairs than elements in that subgroup. Two reduce to the same point, so
$$
 S=aP_d+bQ_d\ne O,\qquad
 (a,b)\ne(0,0),\quad |a|,|b|\le L,\qquad S\bmod q=O.
 \tag{8}
$$
The point $S$ is non-torsion because $P_d,Q_d$ are independent modulo torsion. These are the fixed original points on $E_d$; no auxiliary twist or modified local condition has entered.

## 3. A uniform bound on all marked-point exceptions

On the fixed integral Weierstrass model, write $x(S)$ as a reduced rational number. At a good prime, reduction of $S$ to $O$ implies that $q$ divides its denominator. Consequently, for every fixed nonzero integral pair $(a,b)$,
$$
 \sum_{\substack{q\ {\rm good}\\(aP_d+bQ_d)\bmod q=O}}\log q
                 \le h\bigl(x(aP_d+bQ_d)\bigr).
 \tag{9}
$$
The usual canonical-height comparison on this fixed curve gives
$$
 h\bigl(x(aP_d+bQ_d)\bigr)
       =2\widehat h(aP_d+bQ_d)+O_{E_d}(1)
       \ll_{E_d,P_d,Q_d} a^2+b^2+1.
 \tag{10}
$$
Here the last step is the upper bound for the fixed quadratic canonical-height form on the two-point lattice. This is the same fixed-point denominator input used in [the registered private R185 thin-packet argument](https://github.com/Rogerhu12/math-research/blob/fe1b0872781ba4f75f7a8b94aa1d185434184f4d/topics/bsd-rank-two-sha-finite/Astra-Sha2-834295e7-20261202/results/R185-full-marked-cartan-trace-nontorsion-in-a-thin-packet.md), now applied to all short combinations of the original independent pair.

By (6)–(8), a single box $|a|,|b|\le C\sqrt{X/P}$ covers every possible exception for this row in the whole interval. Summing (9)–(10) over that box gives
$$
 \sum_{\substack{q\in(X,2X]\\
     \text{both fixed points of row }d\text{ vanish for its }p}}
                    \log q
       \ll (X/P)^2.
 \tag{11}
$$
Indeed $\sum_{|a|,|b|\le T}(a^2+b^2+1)=O(T^4)$; counting a prime more than once only increases this upper bound. Since $\log q\ge\log X$, the number of exceptional $q$ for either of the two rows combined is
$$
                           O\left(\frac{X^2}{P^2\log X}\right).
 \tag{12}
$$
Each such $q$ has at most one candidate $p$ in the study interval, as noted after (5).

Remove all $q$ counted by (12). If a nonexceptional modulus $Dp$ loses at least half of its lower bound (5), it accounts for at least $c_D X/(2P\log X)$ removed primes. The number of such $p$ is therefore at most
$$
 O\left(\frac{X^2}{P^2\log X}\,
                       \frac{P\log X}{X}\right)=O(X/P).
 \tag{13}
$$
For every other $p$, at least half of (5) remains, and each retained $q$ satisfies both original nonvanishing assertions in (3). Combining (13) with the published exceptional-modulus count proves (1)–(3).

The ratio of (1) to $P/\log P$ tends to zero, since
$$
              P^{1/\beta-2}\log P\longrightarrow0
                          \quad\text{for }\beta>1/2.
$$
Summing the same bound over dyadic intervals proves relative natural density one, and (2) tends to infinity. This proves the stated fixed-number-of-auxiliaries conclusion as well.

## 4. Four fixed rational marks on an infinite split-prime subfamily

There is also a choice of four fixed rational points for which all four local images survive together. This conclusion chooses a basis once from a finite list; it does not assert the same for an arbitrarily prescribed pair of individual marks.

For $k\in\{0,1,2,3,4\}$ put
$
       A_{d,k}=P_d+kQ_d,\qquad B_{d,k}=P_d+(k+1)Q_d.
$
This is a unimodular change of each original two-point basis. At any pair $(p,q)$ satisfying (3), let $\lambda_d:\mathbf F_p^2\to\mathbf F_p$ be the nonzero local row in that basis. If $\lambda_d(Q_d)=0$, both displayed points have nonzero image for every $k$. Otherwise each of their two vanishing equations excludes exactly one residue class of $k$ modulo $p$. The two curves together exclude at most four classes. For sufficiently large $p$ the five chosen integers are distinct modulo $p$, so at least one common $k$ makes all four images nonzero.

For each surviving $p$, assign each of its auxiliary primes to one such $k$. Some $k$ works for at least one fifth of the count (2). Since there are infinitely many surviving $p$ and only five choices, one fixed $k$ works for infinitely many of them, with $\gg X/(P\log X)$ common auxiliary primes along that subfamily. Thus the four rational marks $A_{137,k},B_{137,k},A_{219,k},B_{219,k}$ can be fixed independently of the subsequently selected infinite study-prime family. No residual projection on an auxiliary abelian variety is used in this choice.

## 5. The size available for a later original comparison

For example take $\beta=33/64$. Every surviving $p$ has the simultaneous original rows at primes of size $q\asymp p^{64/33}$, with
$$
 \frac{q+1}{p}\ll p^{31/33},\qquad
       \left(\frac{q+1}{p}\right)^2\log q=o(p^2).
 \tag{14}
$$
Thus a separately supplied original trace point with the usual squared-fiber height bound would fall within the known fixed-curve height-gap range. Such a point's existence, non-torsion, and comparison with the original central Selmer class are additional statements. The present theorem supplies the two usual rational-point local rows and their common auxiliary primes. It does not assert independence of rows belonging to different auxiliary primes, specify in advance which of the original named basis points survives, or produce a nonzero Katz/Robert central coefficient. The fixed alternative bases in §4 have their separately stated existential quantifier.

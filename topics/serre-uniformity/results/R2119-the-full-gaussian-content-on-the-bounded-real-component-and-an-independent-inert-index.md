# The full odd Gaussian content on the bounded real component and an independent inert index

Let $E/\mathbf Q$ be a non-CM original curve with $0<J=j(E)<1728$. Let $N>1$ be any product of its attained nonsplit-Cartan-normalizer levels with coefficient primes $>37$, and put

$$
 Q_N=\max\{\sqrt{N+1},\,\max_{p^a\parallel N}(2p^a-1)\},\qquad
 H=h(J),\qquad D=\operatorname{den}J .

$$
The true Tate constraints give $(D,6N)=1$ and $N\mid -v_qJ,\ q\ge Q_N$ at each $q\mid D$. Write $R$ for the Gaussian rational mark on $B:y^2=x(x^2-d')$, with $J=f(R)$, $f=1728x^2/d'$, as in [the two-mark theorem](R2119-inherited-contacts-and-simultaneous-kummer-extensions-for-two-rational-cm-marks.md). We use a nontorsion mark. The finitely many rational torsion invariants have bounded exceptional primes, by the bounded-degree fixed-twist argument there and Serre's open image theorem on each fixed non-CM invariant.

If $R=[m]S$ with $m$ a positive integer, then $m$ is odd: $R$ is off the identity real component. In particular the following test concerns *all* of its literal rational content. It applies also to the odd part of the content modulo rational torsion, since the rational torsion of a Gaussian quartic twist is $2$-primary. Indeed for an odd prime $l$, take a good prime $q\equiv3\bmod4,\ q\equiv1\bmod l,\ q\ne l$ by Dirichlet. The trace-zero reduction has order $q+1\not\equiv0\bmod l$, and reduction is injective on rational $l$-torsion. Then for $J_0=f(S)$ either

* $J_0$ is an integer in $\{1,\ldots,1727\}$, with $[J_0]_4=[J]_4$ and $[J_0-1728]_2=[J-1728]_2$, or
* there is a true pole $q$ at which the *same preceding point* has a pole, and

$$
 \log D\ \ge\
 m^2\left(N\log Q_N-4\log m-C\right).
 \tag{1}

$$
Here and below $C$ is an absolute constant, and $[\,]_j$ denotes rational classes modulo $j$-th powers. If $m$ has no prime factor dividing $D$, the term $4\log m$ can be deleted. In particular it is absent for $m=p^t$ at an actual $p$, with arbitrary $t\ge1$. The result requires no character support or rank assumption on the curves of isogeny neighbors.

For a fixed finite choice of cube classes $[J]_3$, the first alternative occurs for only finitely many $J$; consequently it is excluded for all sufficiently large actual coefficient primes. This applies in particular to all positive rational cubes, with no condition on the quadratic sign field. For varying unrestricted cube class, keep the finite integer alternative. At $m=p^t$ it too is excluded for all sufficiently large $p\equiv1\bmod4$. At $p\equiv3\bmod4$ a surviving integer $i$ must satisfy $J\equiv i\bmod p$, in addition to both class conditions. Thus it cannot occur at positive contact with $0$ or $1728$ for large $p$. When the original rotation field differs from the two-division sign field, it also cannot occur for large $p\equiv1\bmod3$ or $U=1$, where $U$ is the original positive nontriple-contact support.

## 1. Real components and exact finite depths

Here $d'>0$. On the real curve the identity component has $x\ge\sqrt{d'}$ or is the origin, and the other component has $-\sqrt{d'}\le x\le0$. The given strict inequalities on $J$ place $R$ on the latter. The component group has order two, so $m$ is odd and $S$ belongs to this same component. Its endpoints are torsion and $0<J_0<1728$. For odd multiplication the descent homomorphism to $\mathbf Q^\times/\mathbf Q^{\times2}$ given by the squareclass of $x$ on $y^2=x(x^2-d')$ makes $x(R)/x(S)$ a square. Consequently $J/J_0$ is a fourth power. Also $z-1=y^2/(d'x)$, with $z=J/1728$, giving the second claimed class. The marks here avoid all branch points.

Normalize over $\alpha^4=d'$ to $y^2=x^3-x$, where $f=1728x^2$. At a pole of $J_0$ its image $S'$ is in the formal neighborhood of $O$: $v_q(x(S'))<0$, also at $2,3$ because $v_q(1728)\ge0$. In the formal parameter $T=-x/y$, $v_q(x)=-2v_q(T)$. The formal group of this integral cubic at its smooth origin is integral, including at $2,3$, so multiplication preserves positive depth and never decreases it. Thus a pole of $J_0$ remains a pole of $J$, even when $q\mid m$. In particular $q$ is a true pole and cannot be $2,3$ or any prime divisor of $N$.

Put $b_q=-v_q J_0>0,\ d_q=-v_qJ>0$. For these $q\ge Q_N\ge 81$, $v_q(T)=b_q/4\ge1/4>1/(q-1)$, using absolute valuations. The integral formal logarithm converges isometrically here: for each term of degree $j\ge2$ its denominator divides $j$, and $(j-1)v_q(T)>v_q(j)$. The same holds at $[m]T$, and $\log_B([m]T)=m\log_B(T)$. Therefore at every such rational prime

$$
                  d_q=b_q+4v_q(m).
 \tag{2}

$$
This is an equality of the original rational valuations, irrespective of the ramification of the quartic normalization. In particular the correction at several inherited poles, summed with weights $\log q$, is at most $4\log m$ altogether.

Use the [fixed duplication-height comparison](R2119-the-gaussian-content-of-the-four-original-mordell-sequences-and-a-comparison-at-two-supersingular-reductions.md), for which $\widehat h_I(z)=4\widehat h_{\rm ell}(S)$ and $|\widehat h_I(z)-h(z)|<23/3$. Multiplication by $m$ scales it by $m^2$. As the two rational invariants belong to the bounded interval, their heights differ from their respective log denominators by values in $[0,\log1728]$. Moving between $z$ and $1728z$ also costs at most $\log1728$. Thus $\log D\ge m^2(h(J_0)-C)$ for an absolute $C$. If the inherited pole set is nonempty, (2) gives the more detailed inequality

$$
     \log D\ge m^2\left(\sum_{q\mid\operatorname{den}J_0}
                  d_q\log q-4\log m-C\right),
 \tag{3}

$$
and (1) follows.

For the fixed cube-class assertion the two other classes take only finitely many values in the integer alternative. Specifying $[J]_2$ and $[J]_3$ specifies $[J]_6$, so there are representatives $a,b\ne0$ in a fixed finite list with $J=a X^6,\ J-1728=bY^2$. Each $bY^2=aX^6-1728$ has smooth projective hyperelliptic model of genus two: the degree-six polynomial has six distinct nonzero roots in characteristic zero. Faltings's theorem gives finitely many rational points on each such model. The old Gaussian-content proof used these curves with *height-bounded* predecessors from $m\gg\sqrt H$; here the bounded real component gives the finite list already for **every integral predecessor**, without any size relation between $m$ and the output. For the finitely many exceptional rational $J$ choose one rational curve each. All other curves with the same nonspecial $J$ are its quadratic twists, with the same projective mod-$p$ image, and the fixed curve has only finitely many exceptional primes.

For the other assertions take $m=p^t$. At a Gaussian split $p$, the [exact split-index theorem, (1)](R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks.md) gives $N\log Q_N\le 2p\widehat h(S)+C$. The height of $S$ in the integer alternative has an absolute upper bound by its quotient height; this excludes all sufficiently large $p$. At an inert $p$, on the normalized supersingular special fiber $y^2=x^3-x$ one has $[p]=-\mathrm{Fr}_p^2$ since its trace over $\mathbf F_p$ is zero. On the quotient $z=x^2$ the minus sign is invisible. The quotient value of $S$ reduces in $\mathbf P^1(\mathbf F_p)$, hence multiplication by any $p^t$ fixes that residue. This argument allows ramified twists by first transporting the points to the fixed good curve. Finally, an integer predecessor bounds $|\operatorname{disc}\mathbf Q(\sqrt{J-1728})|\le4\cdot 1727$, and this field is imaginary quadratic in our interval. Under the stated $K\ne k_2$ hypotheses the first bound of [R1325](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) contradicts this for large $p$.

## 2. Quantitative content for the four Mordell sequences

For the four original fixed $M_d,G_d$ take a prime index $r$ with $B_r(G_d)=Z^p>1$ and $0<J=1728z_M([r]G_d)<1728$. This sign condition is equivalent to $x([r]G_d)<0$; no assertion that it holds for every input is made. One has

$$
          H=6r^2\widehat h_{\rm ell}(G_d)+O(1),\qquad
          J=(-4x([r]G_d)/d)^3 .

$$
All true poles $q$ here are of good reduction on $M_d$ and $\bar G_d$ has exact order $r$, by [the Gaussian-content theorem, §3](R2119-the-gaussian-content-of-the-four-original-mordell-sequences-and-a-comparison-at-two-supersingular-reductions.md). The rational two-torsion point then gives $2r\le \#M_d(\mathbf F_q)\le q+1+2\sqrt q<2q$ for odd $r$ and $q\ge81$, hence $q>r$. In addition the whole Gaussian rational content $m_I=o_d(r)$ by the first part of that same theorem. Thus no true pole divides $m_I$ once $r$ is large. The finite integral-predecessor case was excluded above for all sufficiently large actual $p$, since all these $J$ are cubes. Applying (3) to the entire Gaussian content gives

$$
 m_I^2\bigl(N\log\max(Q_N,r+1)-C\bigr)
             \ \le\ 6r^2\widehat h_{\rm ell}(G_d)+O(1).
 \tag{4}

$$
Bounded $r$ only gives finitely many $J$. The constants excluding finitely many $J$ are ineffective here. In particular the Gaussian mark is $p$-primitive on this sign branch as soon as $r=o(p^{3/2}\sqrt{\log p})$. More precisely for each fixed $\varepsilon>0$ it is primitive for sufficiently large actual $p$ whenever

$$
 r\le \bigl((6\widehat h_{\rm ell}(G_d))^{-1/2}-\varepsilon\bigr)
                 p^{3/2}\sqrt{\log(2p-1)}.

$$
When $r\ne p$ the Mordell mark is also $p$-primitive, being $\pm[r]G_d$ modulo torsion. The joint rank-four Kummer and, at $p\equiv11\bmod12$ with $v_pJ=v_p(J-1728)=0$, the prescribed ordinary division-field conclusions of the Gaussian-content theorem consequently apply here. Their prior $r\le Dp$ range did not require this sign condition. Neither a nonzero class quotient nor a lower bound on the rank of a group of points is a contradiction. Formula (4) bounds the **whole** Gaussian content, even when $p$ already does not divide it.

More generally (1), without the four fixed curves, gives $m\ll_{C_0}\sqrt p$ throughout $H\le C_0p^2\log p$ whenever the integral-predecessor alternative is unavailable. Indeed the uniform positive minimum of $\widehat h_I$ at rational nontorsion quotient coordinates and its height comparison first give $m\ll_{C_0}p\sqrt{\log p}$. This makes $4\log m$ negligible compared with $N\log Q_N$. For the positive minimum note that $|\widehat h_I(z)-h(z)|<23/3$; Northcott leaves a finite list below any fixed positive height and canonical height zero corresponds to torsion.

## 3. New poles from an auxiliary odd index inert in the Gaussian field

There is also a level exclusion with no assumption that an actual coefficient prime divides the content. Let $i=1728x(S)^2/d'$ vary over the rational numbers in $(0,1728)$, with $S$ nontorsion on a rational Gaussian twist. Suppose $J=f([m]S)$ is an actual invariant in this interval and $m$ is odd. Put $h_0=\widehat h_I(i/1728)$. For every sufficiently large prime $l\mid m$, with an absolute threshold, there is a true pole $q_l>l$ where the rational twist is good and the reduction of the original $S$ has exact order $l$. Distinct $l$'s require distinct $q_l$'s. With $e_l\in[0,N-1]$ the residue of $v_{q_l}(m)$ modulo $N$,

$$
         4(N-e_l)\log q_l\ \le\ l^2h_0+C,\qquad q_l\ge Q_N.
 \tag{5}

$$
Consequently if $l=P^+(m)$ is sufficiently large,

$$
         4N\log\max(Q_N,l+1)\ \le\ l^2h_0+C .
 \tag{6}

$$
This holds in particular when $l\equiv3\bmod4$, a Gaussian inert index, with arbitrary powers of $l$ and arbitrary smaller prime factors in $m$. For a split index the [independent split-index theorem](R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks.md) already has the stronger cost linear in $l$. The present argument uses the bounded real component to pay a quadratic cost for a rational integer index having no two conjugate degree-$l$ Gaussian factors.

To prove (5), put $i_l=f([l]S)$. All three invariants $i,i_l,J$ remain in the bounded interval. Thus

$$
       \log\operatorname{den}i_l=l^2h_0+O(1),\qquad
       \log\operatorname{den}i=h_0+O(1),

$$
with absolute constants. Every pole of $i$ or $i_l$ remains a true pole of $J$ by the formal-group argument of §1. The contribution to $\log\operatorname{den}i_l$ at the old poles of $i$ is at most $\log\operatorname{den}i+4\log l$, using (2) with multiplier $l$. The positive uniform minimum of $h_0$ shows that for all sufficiently large $l$ there must be a new pole $q_l$ of $i_l$ not dividing $\operatorname{den}i$.

Write $q=q_l\ge81$, and take the rational fourth-power-free short model at $q$. Over a quartic normalization the point $S'$ specializes to a nonidentity point and $[l]S'$ specializes to the origin. Thus $\bar S'$ has exact order $l$. If the rational twist had nontrivial ramified quartic part, inertia would act on $\bar S'$ by a nontrivial $\epsilon\in\mu_4$ and also fix its residue, since the original $S$ is rational. The kernel of $[\epsilon-1]$ is killed by its norm, an integer in $\{2,4\}$, impossible at this odd order, including if initially $q=l$. Hence the rational twist has good reduction at $q$. The exact order $l$ now holds in its rational special fiber, which contains its rational two-torsion section. The Hasse estimate gives $2l<2q$. This proves $q>l$, and the order characterizes $l$ from $q$ independently of the other index factors.

On the good rational twist the formal depth of $[l]S$ at $q$ is an integer $b\ge1$; the fourth root used in normalization is a unit after rational integral scaling. Thus $-v_q i_l=4b$ and $-v_qJ=4(b+v_q(m/l))=4(b+v_q(m))$ by (2). Since $N$ is odd, $N\mid b+v_q(m)$, so $b\ge N-e_l$, also when $e_l=0$. Comparing this one pole with the full log denominator of $i_l$ proves (5). When $l=P^+(m)$ the larger $q$ cannot divide $m$, proving (6).

In particular an original coefficient $p$ is excluded if $4p\log(2p-1)>l^2h_0+C$ under (6), even when $p\nmid m$ and both original marks were $p$-primitive. For a fixed admissible $i$ this bounds $N\ll_i l^2/\log l$, independently of the exponents in $m$. For example $S=(-1,1)$ on $y^2=x^3-2x$ gives $i=864$, and $[2]S=(9/4,-21/8)$ proves nontorsion by Nagell–Lutz. All odd-indexed outputs have compact real coordinate. Taking $m=l^b$ for a sufficiently large Gaussian inert prime $l$ gives the displayed bound independently of $b$; this is an exclusion on possible exceptional levels, not a claim that any output has an exceptional prime. The principal new case of the small-source exclusion already comes from these bounded integral sources. Indeed, if $l=P^+(m)<2p-1$, any *nonintegral* source pole cannot divide $m$ and by (2) already gives $h(i)\ge N\log Q_N$.

For completeness the remaining integral-source alternative has an explicit index restriction when $H\le C_0p^2\log p$. Its finite nontorsion list has $c\le h_0\le C'$ for absolute $c>0,C'$. In particular $m\ll_{C_0}p\sqrt{\log p}$. Uniformly on this list, $f([u]S)$ is nonintegral for every odd $u\ge A$, with $A$ absolute, since its log denominator is $u^2h_0+O(1)$. If $u\mid m$, (2) applied to $[u]S$ and multiplier $m/u$ gives $N\log Q_N\le C'u^2+4\log m+O(1)$. For large $p$ there is consequently no divisor of $m$ between $A$ and $c'\sqrt{p\log p}$, for sufficiently small absolute $c'>0$. Multiply all prime factors of $m$ below $A$, with multiplicities: if their product first reaches $A$, that partial product is at most $A^2$, impossible. All other prime factors exceed $c'\sqrt{p\log p}$, and there can be at most one, counted with multiplicity, because $m\ll_{C_0}p\sqrt{\log p}$. If that prime $l$ exists, it is inert in $\mathbf Q(i)$: it is the largest prime factor and the split-index inequality would require $N\log Q_N\le 2l\widehat h_{\rm ell}(S)+O(1)\ll_{C_0}p\sqrt{\log p}$. Thus an index at a finite surviving source consists of an absolutely bounded factor and at most one large Gaussian inert prime. In particular the bound (1) and its four-curve application do not discard a possible inert prime index at arbitrary unrestricted integral sources.
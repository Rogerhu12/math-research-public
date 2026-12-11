# The exact common field of two omitted directions and a joint Mordell–Weil lattice obstruction

Keep the noncyclic hypotheses of [the omitted-direction theorem](R2119-full-rational-selmer-height-after-removing-a-transverse-direction-throughout-the-noncyclic-upper-half.md). Take $m=b+r$, $b\ge2$, $1\le r\le b$ and
$$
                 A=P_b/P_m=\mathfrak{sl}_2(\mathbf Z/p^r).
$$
A plane $H$ will mean a free rank-two direct summand of $A$ whose reduction does not contain the nonsplit axis. Put $Z_H=K_m^H$. If two lines $U,V$ span $H$, this is $Z_U\cap Z_V$.

**Theorem.** For any admissible receiver $t$, at every completion $Z$ of $Z_H$ above $p$,
$$
                N_{Z/\mathbf Q_p} B(Z)
                       = p^{b-2+\lceil r/2\rceil} B^2.                     \tag{1}
$$
Thus on passing to the intersection the rational norm exponent drops by exactly $\lfloor r/2\rfloor$ from its value on either field.

Suppose also that $t$ has infinite-order projective Frobenius with first principal index $e$, and $b\ge e+1$. The exact part of $\mathscr L$ that restricts into the localized $p^\infty$ Selmer group of $Z_H$ is
$$
                         \mathscr L[p^{b-2+\lceil r/2\rceil}].              \tag{2}
$$
Here $\mathscr L$ is the rational divisible line in [the exact invariant theorem](R2119-every-selmer-height-at-each-sufficiently-high-good-projective-level.md). For a joint integral consequence take $H$ reducing to the transverse plane, and let $\mathcal U$ be a set of lines in $H$ pairwise distinct modulo $p^s$, $1\le s\le r$. One may take $(p+1)p^{s-1}$ lines. Let $\Lambda$ be the free localized Mordell–Weil lattice over $K_m$ and $V(m)$ its rationalization. Define
$$
                Q(\mathcal U)=
           \frac{\Lambda\cap\sum_{U\in\mathcal U}V(m)^U}
                       {\sum_{U\in\mathcal U}\Lambda^U}.
$$
Write $d_U$ as in the omitted-direction theorem for the exponent index of the image of $\mathscr L[p^{m-2}]$ in the localized Tate–Shafarevich group over $Z_U$. If $d_U\le D$ for all $U\in\mathcal U$ and $a=\lfloor(r-s+1)/2\rfloor-D>0$, then
$$
             Q(\mathcal U)\ \text{contains}\quad
                    (\mathbf Z/p^a)^{|\mathcal U|-1}.                      \tag{3}
$$
In particular this measures a failure of saturation of the **sum** even when using the full fixed lattice for each individual line. The result does not require the individual fields to contribute disjoint Mordell–Weil representations.

## 1. A cyclic tower starting above the full principal levels

At a chosen place use the enlarged local tower $L_i$ of [the sharp relative norm theorem](R2119-sharp-relative-norms-and-every-invariant-selmer-height-in-the-noncyclic-projective-tower.md). We can take $L_1=\mathbf Q_{p^2}(\varpi)$, $\varpi^{p+1}=p$, where $\mathbf Q_{p^2}$ is unramified quadratic. Indeed the residual projective field is tame, with inertia of order dividing $n=p+1$ and Frobenius a reflection, by §1 of [the disjointness theorem](R2119-the-original-projective-tower-and-the-whole-maximal-pro-p-extension-of-the-cyclotomic-field.md). In tame generators choose a Frobenius fixing the prime-to-$p$ roots of $p$. Its square and the $n$-th power of an inertia generator act trivially on the projective residual field, giving this containment. All the principal groups occur on inertia, so every enlarged level has common residue field $\mathbf F_{p^2}$. Norms to $\mathbf Q_p$ are unchanged by the prime-to-$p$ enlargement.

Put $D_0=L_b$. The enlarged completion of $Z_H$ gives a cyclic tower $D_k/D_0$, $0\le k\le r$, of degrees $p^k$. Write
$$
            S=p^{3(b-1)},\quad
            B=\beta_3(S-1),\quad
            \beta_3=\frac{j+(n-j)p^2}{p^3-1},
$$
with the transverse jump $j$ as in the sharp relative norm theorem. Then
$$
          S_k=S p^k,\qquad B_k=B+nS\frac{p^k-1}{p-1},\qquad
                                  w_k=S_k+B_k .
$$
The absolute index of $D_k$ is $nS_k$, and the break of $D_{k+1}/D_k$ is $B_{k+1}$. Indeed the cyclic quotient sees the last, axial jump in every grade by the condition on $H$, which is unchanged by transport to any place. In the upper numbering over $D_0$ these jumps are $B+kn S$ for $1\le k\le r$, by [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). Conversion gives the stated lower breaks. The different exponent at the step out of $D_k$ is
$$
           nS_{k+1}+\delta,\qquad
                  \delta=(p-1)(B+1)-nS=(p-1)(B_k+1)-nS_k .               \tag{4}
$$
All these cyclic steps have trace of integers of absolute valuation at least $1/5$ by (4).

We may continue the cyclic tower by one further step with the same formulas, without requiring that step to be projective. Indeed $D_0$ lacks $\mu_p$ by its absolute index. Its multiplicative pro-$p$ completion is free over $\mathbf Z_p$ by the valuation factor, the logarithm on sufficiently deep units and absence of $p$-power torsion. By local reciprocity the character of order $p^r$ lifts under multiplication by $p$ to one of order $p^{r+1}$. Its jump increases by exactly $nS$: at the last jump and one higher, taking $p$-th powers maps the corresponding unit groups onto the unit groups with index increased by $nS$, since both initial indices exceed $nS/(p-1)$. This proves the continuation assertion.

## 2. Two-step division at the depth needed for the rational trace

Use the formal coordinate over $\mathbf Q_p(\varpi)$ and the notation of [the even-step theorem](R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower.md), §§1–2. In particular
$$
          V(X)=\sum b_{pk}X^k=f(X^p)+\varpi^2g(X),\qquad
                      f'(0)\equiv g'(0)\equiv-1
$$
for $[p](X)=\sum b_kX^k$. These signs depend only on the receiving group. Write $\operatorname{ord}_k$ for integer depth at $D_k$. Choose uniformizers $\pi_k$ so that $\pi_0^S/\varpi$ and $\nu_{D_{k+1}/D_k}\pi_{k+1}/\pi_k$ have residue one, with $\nu$ ordinary field norm. This is possible by rescaling by residue units since each residue power in question is a $p$-power. Then $\pi_k^{S_k}/\varpi$ always has residue one. In $D_0$ choose $\pi_0$ fixed by a lift $\iota$ of the reflection fixing $\varpi$, of order two. Such a lift exists by the odd order of the principal group. The reflection-fixed subfield has a uniformizer still of depth one, and the residue rescaling may be made in $\mathbf F_p^\times$.

Take a point of parameter $x$ of depth $a\ge1$ in $D_{k+2}$, with $y$ its first point norm, $z$ the ordinary norm of $x$ down one step and $z_0$ the next ordinary norm. Put $y_0=f(z_0)$ in $D_k$. With $v(p)=1$ we have $y\equiv V(z)$ and $z^p\equiv z_0$ modulo valuation at least $1/5$. The first assertion is the monomial trace calculation (7) of [the uniform bound](R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md), and the second follows from the intermediate coefficients of the conjugate polynomial of $z$, all sums of traces. Consequently $y\ominus y_0$ has depth at least
$$
                      \min(2p S_k+a,\ n p S_k/5)
$$
in $D_{k+1}$. With $T=\operatorname{Tr}_{D_{k+1}/D_k}/p$ put
$$
                 R_k(x)=y_0\oplus\log^{-1}T\log(y\ominus y_0).
$$
This is defined for every input. Indeed the depth bound for the divided trace is obtained by adding $\delta$, dividing by $p$ and rounding down, by (4). The first term gives
$$
        \left\lfloor\frac{2p S_k+a+\delta}{p}\right\rfloor
                       = w_k+1+\left\lfloor\frac{a-w_k-1}{p}\right\rfloor, \tag{5}
$$
and the second gives a bound greater than $3 S_k$. Both bounds exceed $nS_k/(p-1)$ for large $p$, since $w_k\ge(1+1/5)S_k$ by $b\ge2$ and $\beta_3>1/4$. The original difference is also in the logarithm range. Thus
$$
                        N_{D_{k+2}/D_k}x=[p]R_k(x).
$$
Whenever $a<w_k$ the output $R_k(x)$ has depth $a$ with leading residue $-\alpha$ if the input has leading residue $\alpha$. This follows from (5) and the two successive ordinary norms on leading terms.

## 3. The tie at the bottom

For $k=0$ and $a=w_0$ the residue of $R_0(x)$ on that grade is
$$
                                  -\alpha-\alpha^p.                       \tag{6}
$$
We include the trace multiplier check, since the quotient plane need not be preserved by a reflection. Write $u=B_1=B+n S$ and
$$
                    \sigma\pi_1/\pi_1=1+c\pi_1^u+\cdots
$$
for a generator of $D_1/D_0$, with residue $c\ne0$. Here $u\equiv j\not\equiv0\bmod p$. We claim $c^{p-1}=-1$.

Use as reference the cyclic quotient of the same bottom step by the transverse plane in the first principal grade. It is preserved by $\iota$, acting by inversion on its cyclic group. A reflection-fixed uniformizer with the required normalization gives $c^p=-c$ there. To compare with an arbitrary quotient, the ordinary norm on unit grade $u$ has residue map
$$
                              \alpha\longmapsto\alpha^p-c^{p-1}\alpha.    \tag{7}
$$
Indeed expand the norm of $1+\alpha\pi_1^u$ using Teichmüller lifts. The intermediate terms of degrees $2$ through $p-1$ have traces of depth at least $u+1$ by the different $(p-1)(u+1)$. For the linear trace use the polynomial in $\sigma-1$. At initial depth $u$ the $(p-1)$-st power has multiplier $(p-1)!u^{p-1}c^{p-1}=-c^{p-1}$ in depth $p u$. All other terms have coefficients divisible by $p$ and greater depth since $(p-1)u<n p S$. This gives (7).

The image of (7) is contained in the kernel of the reciprocity map on that grade and has codimension at most one over $\mathbf F_p$. By local reciprocity with upper ramification, the image of the unit group of depth $u$ in the full abelian principal layer is precisely the last axis, and the next unit group maps to zero. Thus all quotient lines seeing the axis have exactly the same codimension-one kernel on this grade. This identifies the images in (7) for all these quotients. The image equals $c^p$ times the trace-zero residue line, as is seen by substituting $\alpha=c\beta$. Equality of the images forces the ratio of the two $c$'s to lie in $\mathbf F_p^\times$, proving the claim.

Now $y_0$ has leading residue $-\alpha$ in depth $w_0$. The logarithm of the difference has leading residue $-\alpha^p$ at depth $d=2p S+w_0$ by §2. Since $d\equiv u\bmod p$, the same trace polynomial gives multiplier $-c^{p-1}=1$ in depth
$$
                           d+(p-1)u=pw_0+n p S .
$$
The other terms again have greater depth. Dividing by $p$ preserves the residue multiplier by the normalization of the uniformizers. This proves (6).

## 4. Attaining both parities

For $r=2l$ we have containment in the right side of (1) by $l$ applications of §2 and the sharp relative norm theorem at level $b$. For equality choose a top input of depth $w_0$ with leading residue one. Every pair above the bottom preserves that depth and negates the residue since $w_k>w_0$ for $k>0$. The bottom pair gives a nonzero residue in $\mathbf F_p$ by (6). Thus the norm to $D_0$ is $p^l$ times a point $y$ of depth $w_0$ with reflection-positive leading term.

Such a $y$ generates the rational norm image at level $b$ after taking its norm down to $\mathbf Q_p$. Indeed it lies in the logarithm range. The different exponent of $D_0/L_1$ is
$$
                          (b-1)nS+S-1-B
$$
by the full-step formula in §1 of the sharp relative norm theorem. Adding $w_0=S+B$ gives $(b-1)nS+2S-1$, so the trace divided by $p^{b-1}$ induces a residue isomorphism from depth $w_0$ to depth one over $L_1$. It is reflection-equivariant, giving a nonzero positive residue. Divide this logarithm by the rational tangent coefficient of weight one of §1 of the rational norm theorem, whose ratio to $\varpi$ has residue in $\mathbf F_p^\times$ since the coordinate is over $\mathbf Q_p(\varpi)$. The final trace to $\mathbf Q_p$ is a unit on this residue since the degree is $2n$. Hence the rational logarithm of the norm of $y$ generates $p^{b-1}\mathbf Z_p$, proving equality.

For $r=2l+1$ take the top $2l$ steps in pairs first. The remaining cyclic norm to $D_0$ sends all points into $W(D_0)+B(D_0)^{2S}$ of §2 of the omitted-direction theorem: modulo valuation at least $1/5$ it has parameter $V(z)=f(z^p)+\varpi^2g(z)$. Each of the $b-1$ full steps below $D_0$ then contributes a factor of $p$ by (5) there and the deep trace with cutoffs $2s_k$ on the full tower. The final image at $L_1$ after division lies at depth at least two. This proves the upper containment in (1). The reverse follows by taking the even calculation at $r+1$ through the cyclic continuation in §1. The even proof uses the original bottom degree-$p$ quotient and only the breaks and degrees thereafter.

Equation (2) now follows by local duality as in §1 of the exact invariant theorem. At all other places the rational line already meets the required local conditions over $K_b$ by $b\ge e+1$, and the rational classes keep their order by restriction further to $K_m$.

## 5. Simultaneous relations in the free lattice

Assume the reduction of $H$ is the transverse plane and fix $s$ as in (3). Put $H'=p^{s-1}H$ and $Z'=K_m^{H'}$. This is the same plane construction starting at $b'=b+s-1$ with $r'=r-s+1$. Its exact exponent in (2) is $m-2-\lfloor r'/2\rfloor$.

We need a descent observation. Suppose a class on $\mathscr L$ restricts at level $m$ to a point class represented by a vector of $V(m)^{H'}$. Its order on $\mathscr L$ is at most $p^{m-2-\lfloor r'/2\rfloor}$. Indeed the vector descends in rationalized points to $Z'$ by averaging. At the chosen completion of $Z'$ the rational class differs from a Kummer class by an inflation from $H^1(H',C)$ since the whole group occurs locally and the only torsion over $F_m$ is $C$. This error vanishes modulo local Kummer classes by a tame rotation argument.

Specifically the local normalizer of $H'$ contains a lift of a residual rotation of order greater than two acting without invariant vectors on $H'/pH'$. To check this take any prime-to-$p$ lift of such a rotation, obtained by powering an arbitrary lift to remove its principal part. The trace-zero part of a matrix representative spans its nonsplit axis over $\mathbf Z/p^{r'}$. The perpendicular plane is preserved by the lift. Every plane reducing to the transverse plane is a principal conjugate of it: the orthogonal parameter lines are precisely lifts of the residual axis line, and the orbit of one such line has $p^{2(r'-1)}$ elements by the centralizer count of §3 of [the good intermediate-field theorem](R2119-large-ranks-or-large-tate-shafarevich-exponent-over-each-of-many-intermediate-fields.md). This is the total number of lifts and the full principal group occurs locally. Thus $H^1(H',C)$ has no trivial quotient for the chosen rotation. The image of the error modulo Kummer classes is fixed since the original class is rational. This proves the observation by (1) and the exact rational local test.

Choose a generator $z$ of $\mathscr L[p^{m-2-D}]$. For each $U\in\mathcal U$, its point class over $Z_U$ lifts to a vector $v_U\in V(m)^U$. Their reductions in $V(m)/\Lambda$ are all the same by restriction. Fix $U_0\in\mathcal U$. The elements $v_U-v_{U_0}$ for $U\ne U_0$ are integral and give classes in $Q(\mathcal U)$. Any relation between these classes can be written
$$
                     \sum_U(c_U v_U-\lambda_U)=0,
                \qquad \sum_U c_U=0,\qquad \lambda_U\in\Lambda^U ,
$$
with $c_U\in\mathbf Z_p$.

On the abelian group $H$, a character of order at least $p^s$ can be trivial on at most one of the $U$. Indeed after taking a power to order $p^s$ it cuts out one primitive kernel line modulo $p^s$. Decomposing the relation into characters therefore shows that each individual summand is fixed by $p^{s-1}H=H'$. It represents the restriction of $c_U z$. By the descent observation $p^a$ divides every $c_U$. Thus the lattice of relations on the $|\mathcal U|-1$ classes is contained in $p^a$ times the coefficient lattice. The quotient is finite by rational spanning and its elementary divisors give (3). The count of possible lines is the cardinality of the projective line over $\mathbf Z/p^s$.

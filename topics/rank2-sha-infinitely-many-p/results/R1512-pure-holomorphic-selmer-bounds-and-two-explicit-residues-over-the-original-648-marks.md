# R1512 — 纯全纯值的通常Selmer下界及原648旧标上的两个显式余数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-pure-holomorphic-values-from-the-actual-local-elliptic-unit-and-two-finite-sums-over-its-original-marks.md)。以下保留全部证明正文。

# Pure holomorphic values from the actual local elliptic unit and two finite sums over its 648 original marks

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\omega=dx/(2y)$, and $p>11$ a sufficiently large inert prime. Set $F=K_p$, $\mathcal O=\mathcal O_F$, $q=p^2$, $Q=q-1$, and let $W$ be the completed integers of the maximal unramified extension of $F$. Reduction is at the marked place. Let $\psi$ be the arithmetic Grossencharacter of $E/K$, with conductor $(90)$, and $\mathcal A$ the orbit of $\Omega/90$ under the kernel of its finite character for the lattice $\Omega\mathcal O_K$ of $\omega$. This is the same set of 648 marked torsion points as in [the published determinant argument and its two-variable local realization](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md). All the finite exclusions on $p$ below come from these fixed data or the earlier integral comparison.

Use the Honda parameter $T$ for the formal CM group for $-p$, with logarithm
$$
 z=\ell(T)=\sum_{j\ge0}T^{q^j}/(-p)^j .
$$
It is taken in the fixed differential coordinate $dz=\omega$. Indeed the $q$-power Frobenius on the good reduction is $[-p]$; the original odd Néron parameter $w=x^{-1/2}\sim z$ is an integral parameter with this special endomorphism. Its $[-p]$-series is a Lubin–Tate series for $-p$ over $\mathcal O$. The same is true for the Honda series, and the strict Lubin–Tate change has derivative one. The special differential in the resulting parameter is $dT$. Write $[v]$ for formal multiplication by $v\in\mathcal O$.

For a marked torsion point $A$, write $Z_A=E_1^*(A)$ for the completed zeta value with the given period; it is algebraic. The physical sixfold average is
$$
 {\cal Z}_A(P)=Z_A-\frac{x_A^2y_A}{x(P)^3-x_A^3},\qquad
 G=\sum_{A\in\mathcal A}{\cal Z}_A=\sum_{i\ge0}g_iT^i.                 \tag{1}
$$
Here $x_A=x(A),y_A=y(A)$ and the $g_i$ are integral. The logarithmic derivative of the actual smoothed elliptic unit, in its primitive Betti basis and after the sixfold average, is $S_\beta G=\beta^2G+\beta G\circ[-\beta]$ with $\beta=11$, as in the cited proof. Its augmentation smoothing factor $132$ is a unit. The same observation applies after the full tame average, which keeps all indices $dQ$. The constant $G(0)=\sum_A Z_A$ is zero by the actual central value of $E$. Distribution gives $\mathcal T{\cal Z}_A={\cal Z}_{[-p]A}$, where $\mathcal T=(-p)^{-1}\operatorname{Tr}_{[-p]}$. Since the finite character of $-p$ is one, $[-p]$ permutes $\mathcal A$ and $\mathcal T G=G$. No smoothing subgroups appear in (1).

## Local rows in a different character direction

Let $\mathcal P=\{B\in W[[T]]:\mathcal T^kB=B \text{ for some }k>0\}$. The trace on functions for the formal isogeny, with the target coordinate identified through that isogeny, is $W$-linear. Modulo $p$ the corresponding extension of Laurent series fields is purely inseparable of degree $q$; its trace is zero. Thus $\mathcal T$ preserves the integral lattice, commutes with all $[v]$, and is $p$-adically nonexpanding. On a period-$k$ module its inverse is $\mathcal T^{k-1}$. The definitions agree on all intersections, and the inverse is likewise nonexpanding on $\mathcal P$ (use a common period for a pair). All constructions extend to its $p$-adic completion. For example $(\mathcal T+p)^{-1}=(1+p\mathcal T^{-1})^{-1}\mathcal T^{-1}$ preserves each period by its convergent geometric series. Here trace does not act by arithmetic Frobenius on $W$.

For $l\ge1$ define
$$
 \Lambda_l(B)=p^{l-1}[z^{lQ}] B(\ell^{-1}(z)).
$$
This is integral on arbitrary $B=\sum b_iT^i\in W[[T]]$. Only $b_{dQ}$ for $1\le d\le l$ occur since $\ell(T)/T$ is a series in $T^Q$. To see integrality for all $l$, put $X=T^Q/p$, $Y=z^Q/p$ and
$$
 L(X)=\ell(T)/T=1-X+\sum_{j\ge2}(-1)^j p^{(q^j-1)/Q-j}X^{(q^j-1)/Q}.
$$
One has $Y=XL(X)^Q$ and its formal inverse $X=\iota(Y)$ is integral. Consequently
$$
 \Lambda_l(B)=\sum_{d=1}^l p^{d-1}c_{l,d}b_{dQ},
 \qquad c_{l,d}=[Y^l]\iota(Y)^d.                                     \tag{2}
$$
Replacing $L$ by $1-X$ preserves every coefficient modulo $p^{q-1}$; formal substitution and recursive inversion of unit-linear series work over $\mathbf Z_p/p^{q-1}$ itself. Thus this uniform error involves no division by $l$, including for arbitrarily large $l$. Lagrange's rational expression will be applied only after this comparison to the unperturbed integral inverse. Through $l\le q$ it is exact, since the first altered term in $L$ has degree $q+1$. In that case Lagrange inversion gives
$$
 c_{l,d}=\frac d l\binom{lq-d-1}{l-d}.
$$
For $1\le l<p$, $c_{l,1}\equiv(-1)^{l-1}\bmod p$ and $c_{l,l}=1$. Equivariance $\Lambda_l(B\circ[v])=v^{lQ}\Lambda_l(B)$ is exact, since in the logarithm coordinate $[v]$ multiplies by $v$. In particular $\Lambda_l$ already kills the nontrivial tame summands.

Take $a=1,\ 1\le l<p$, or $2\le a<p,\ l=p^{a-1}$. Then $c_{l,1}$ is a unit. In the second case use $L=1-X\bmod p^{q-1}$ and the identity $c_{l,1}=\binom{lq-1}{l}/(lq-1)$ for that inverse; Lucas's theorem applies as $lq-1$ has all lower base-$p$ digits equal to $p-1$. For $d<a<p$ the coefficient ratio for this inverse is
$$
 \frac{d(l-1)(l-2)\cdots(l-d+1)}
      {(ql-2)(ql-3)\cdots(ql-d)}.
$$
It is $1\bmod p^{a-1}$ for $a\ge2$, because all displayed denominator factors are units and $p^{a-1}\mid l$. The same is true for $d=a$ when this last term is needed. In the case $a=1$ only the leading coefficient will enter.

A nonzero $p$-division coordinate $T_1$ has valuation $1/Q$, and the others are its multiples by the $Q$ Teichmüller units. Write $\tau=T_1^Q/p$. It belongs to $\mathcal O$ since all $p$-division conjugates have the same $Q$th power, and $L(\tau)=0$ shows $\tau\equiv1\bmod p^{q-1}$. Summing over the entire kernel gives the exact identity
$$
 (\mathcal T B)(0)+pB(0)=(1-q)\sum_{d\ge1}p^{d-1}\tau^d b_{dQ}.
$$
The term $pB(0)$ accounts for all $q$ constant terms divided by $-p$. It follows that the integral row
$$
 \Xi_l(B)=\frac{1-q}{c_{l,1}}\Lambda_l\big((\mathcal T+p)^{-1}B\big)
 \quad(B\in\mathcal P)
 \qquad\text{satisfies}\qquad \Xi_l(B)\equiv B(0)\pmod {p^a}.          \tag{3}
$$
For $a=1$ use (2) modulo $p$. For $a\ge2$ use the ratio above in (2); all terms with $d>a$ already have the desired divisibility. The congruence holds on the whole periodic module. It is compatible with $\mathcal O$-descent and with $[v]$, including the full tame group. On the actual $G$ the inverse in (3) is simply multiplication by $(1+p)^{-1}$. The normalization is thus always a unit on $G$.

In the actual BKO coefficient convention the identification of the rank-two local Iwasawa module with its Coleman differential rows is semilinear for the CM coefficient field. Composing the value with coefficient conjugation, exactly as in the cited determinant proof following its formula (7), makes this an $\mathcal O$-linear row; on the principal-unit CM tower its specialization character is $v\mapsto\bar v^{lQ}$. In the conjugate convention both the row and this character are conjugated. In either case the character is trivial modulo $p^a$ in the indicated range. The original bottom evaluation $B(0)$ is the integral Bloch–Kato quotient row in that same normalization. This invokes the established Coleman description on the integral Iwasawa lattice. Equations (2)–(3) construct a new character direction there; evaluation on the global Robert unit alone would not prove the required bottom-row assertion.

## The Selmer determinant on this row

For $e\ge a$ use the finite quotient of $1+p\mathcal O$ cut out by $\bar v^{lQ}\bmod p^e$ and let $R$ be its group ring over $\mathcal O/p^e$. Specialization to the indicated character agrees with augmentation modulo $p^a$. Use the global two-term free complex $R^{d+1}\xrightarrow{D}R^d$, the semilocal model $R^2[-1]$ at $p$ and the actual localization chain map $M:R^{d+1}\to R^2$ of [the same determinant proof](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md). In particular the signed maximal minors of $D$ give the actual global elliptic unit up to an integral factor, with no invertibility needed for that factor. This uses the original CM lattice, the published basic-element theorem of Kataoka–Sano (Theorem 3.20) and functoriality of determinant diagrams; all the residual hypotheses and freeness of the local two-variable model were verified there. The finite quotient here is a quotient of that very principal-unit tower. It introduces no new ramified places.

To obtain a row over $R$, choose a basis of the free rank-two local Iwasawa module. Its two images under the specialized integral $\Xi_l$ can be lifted as *constants* of $R$. The resulting row $\rho$ specializes to $\Xi_l$ modulo $p^e$, by its verified equivariance (the chosen division basis $b_0$ changes the answer by $b_0^{-lQ}$ or its conjugate, a unit), and at the augmentation modulo $p^a$ is the original evaluation on both basis vectors by (3). Both equalities therefore hold on the full respective modules by linearity. The smoothing and tame factors on the actual global input are units: $S_\beta$ acts under $\Lambda_l$ by $\beta^2+\beta(-\beta)^{lQ}$, whose reduction is $132$, and corestriction over the full tame orbit has prime-to-$p$ size. The row $\rho M$ on the global Robert class is an integral multiple of $\det(D;\rho M)$. Modulo $p^a$ the specialization of the stacked matrix has kernel containing the usual Selmer group. Outside $p$ the local bottom conditions and the primitive ramified characters are exactly those in the cited proof. The log-size of that usual kernel over $\mathcal O$ is at least $2a+\log_p\#\Sha(E/\mathbf Q)[p^a]$: restriction to $K$ and the rational $3$-isogeny to the quadratic twist give two copies of the rational Selmer size over $\mathbf Z_p$, and $\mathcal O$ has residue degree two. Smith normal form truncated at level $a$ then gives the same lower bound for the valuation of any integral lift of the specialized determinant, truncated if necessary at $e$. Passing through arbitrarily large $e$ yields
$$
 v_p\big(\Lambda_l(G)\big)\ \ge\ 2a+\log_p\#\Sha(E/\mathbf Q)[p^a].     \tag{4}
$$
No finiteness of the full primary group is used. The absolute special value in this formula has a pure holomorphic weight:
$$
 \Lambda_l(G)=p^{l-1}
  (90/\Omega)^{lQ+1}\,
     L^{(90)}(\bar\psi^{\,lQ+1},lQ+1).
$$
In the logarithm coordinate (1) is the sixfold average of the zeta translate. Its coefficient at the positive even degree $lQ$ is the absolutely convergent lattice sum of the inverse $(lQ+1)$st powers. Summing over the complete primitive orbit gives the identity with the precise old Euler factors indicated. In particular these individual values are nonzero by their absolutely convergent Euler products. Here integrality and divisibility mean those of their displayed algebraic normalization.

The dimension of $\Sha(E/\mathbf Q)[p]$ is even. Its divisible part has even corank because $E$ has sign $+1$, Mordell–Weil rank two and satisfies the rational $p$-parity theorem of [Dokchitser and Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf). The $p$-torsion of its finite quotient by divisible elements has even dimension by the alternating Cassels–Tate pairing at odd $p$. Assume now that $\Sha(E/\mathbf Q)[p]\ne0$. Then (4) at $a=1$ for $l=1,2,3,4$ and the unit diagonal in (2) give
$$
 v_p(g_Q)\ge4,\quad v_p(g_{2Q})\ge3,\quad
 v_p(g_{3Q})\ge2,\quad v_p(g_{4Q})\ge1.                                \tag{5}
$$
At $a=1$, rank two by itself gives $g_Q\in p^2 W$ and $g_{2Q}\in pW$. In addition (3) gives a compatibility at the next digit. Using $G(0)=\mathcal T G(0)=0$, the exact trace gives $\sum_{d=1}^3 p^{d-1}g_{dQ}=0\bmod p^3$. For $l=p$ the first coefficient is a unit and
$c_{p,2}/c_{p,1}=(1-p)/(1-pq/2)$,
$c_{p,3}/c_{p,1}=(1-p)(1-p/2)/((1-pq/2)(1-pq/3))$.
Subtract the trace identity, now modulo $p^4$, from (2) divided by $c_{p,1}$. The coefficient ratio of the $d=4$ term is $1\bmod p$, and (4) at $a=2$ gives
$$
       g_{2Q}/p\equiv-3g_{3Q}/2,\qquad
       g_Q/p^2\equiv g_{3Q}/2\pmod p .                                 \tag{6}
$$
Thus the first new residue in (5) already reads the first pure holomorphic value after division by $p^2$.

## A second Cartier operation at the actual 648 torsion marks

All the following operations are on the special fiber over $\overline{\mathbf F}_p$. Write $g_i$ also for the reduction of the coefficient when no confusion is possible. Put $\alpha=G\omega$, with the unsmoothed $G$ in (1). Its only poles are the six translates $B=uA$ for each $A\in\mathcal A$, $u\in\mu_6$. They are distinct because the primitive old character takes $u$ to $u^{-1}$, and none of the marks has $x_A y_A=0$. The residue at $B=uA$ is
$$
 n_{uA}=-\frac{x_A^2 y_A}{6x_{uA}^2 y_{uA}}=-u/6 .
$$
Thus $\alpha$ has character one in the weight convention $[u]^*\alpha=u\alpha$. Let $\mathcal C$ be the usual Cartier operator on differentials, with $\mathcal C(b^p\nu)=b\,\mathcal C(\nu)$. Write $k=(p+1)/6$, $a_p=\binom{(p-1)/2}{k}225^k\bmod p$, a unit of $\mathbf F_p$. Use the rational $C_p$ and the Laurent series $Z_p$ of [the torsion Cartier calculation, (4)–(8)](../notes/2026-12-09-fixed-torsion-differentials-after-cartier-descent-and-the-complete-weighted-hamilton-germ-at-an-inert-prime.md):
$$
  Z_p^p=C_p+a_p T,\quad dZ_p=-x\omega+a_p T^{p-1}dT,\quad
  C_p(B)=Z_B^p,\qquad
  Z_B=-\frac{D^2\psi_{90}(B)}{2\cdot90^2 D\psi_{90}(B)},\quad D=d/\omega .
$$
The rational function $C_p$ has principal part $T^{-p}$ at its sole pole $O$ and weight one. The series $Z_p$ has principal part $T^{-1}$ and weight minus one. Define for $0\le i\le3$
$$
 \beta_i=\sum_{A,u}\bar n_{uA} Z_{uA}^i
                  \frac{y+y_{uA}}{x-x_{uA}}\,\omega .
$$
The bar denotes coefficient conjugation on $K$, which equals inverse $p$-Frobenius on $n_B$. Each slope differential has residues $1$ at $B$ and $-1$ at $O$. Since $Z_{uA}=u^{-1}Z_A$, all residues cancel at $O$ in each of the four sums. The weights are $-(i+1)$.

For $0\le i\le3$ the residue of $\mathcal C(C_p^i\alpha)$ at $B$ is $\bar n_B Z_B^i$. Its possible pole at $O$ has order at most $i$ by the local Cartier rule. For $i=1,2,3$ the weights $4,3,2$ modulo six exclude every available nonzero polar term $T^{-s}dT,\ 1\le s\le i$. There is no pole there for $i=0$. The difference from $\beta_i$ is a holomorphic form, whose only possible nonzero weight would be one. Thus $\mathcal C(C_p^i\alpha)=\beta_i$ including the fourth column. The two Cartier operations give
$$
 a_p^j\,\mathcal C(T^j\alpha)
    =\sum_{i=0}^j(-1)^i\binom ji Z_p^{j-i}\beta_i,\qquad
 [T^j]\frac{\mathcal C^2(T^j\alpha)}{dT}=g_{(j+1)Q}^{1/q},
 \qquad 0\le j\le3.                                                   \tag{7}
$$
The last equation follows by keeping degrees $q(j+1)-1$ in $T^jG(T)dT$. Each $C_p^i$ used in the rational step evaluates on the actual six rotates of the 648 original marks. It is not necessary to reconstruct another smoothing divisor.

We now compute the finite Laurent part needed on the right of (7). With $t=w^6$, set
$$
 Y=(1+225t)^{1/2},\quad Y^{-1}=\sum_i d_i t^i,\qquad
 V(t)=\sum_{i\ge0}\frac{d_i}{6i+1}t^i,\qquad
 U^\circ(t)=-\sum_{i\ne k}\frac{d_i}{6i-1}t^i.
$$
Use only the terms needed through degree $4p+3$ in $w$. In particular the terms displayed from each series have integral coefficients, since the first positive multiple of $p$ congruent to $1\bmod6$ is $5p$ and the only positive multiple congruent to $-1\bmod6$ up to this bound is $p$. We take $p$ sufficiently large, so any fixed extra Taylor terms in multiplying by the Laurent principal parts remain below $5p$. In characteristic zero we have $x=w^{-2}$, $y=-w^{-3}Y$, $\omega=Y^{-1}dw$, $z=wV(t)$, and
$$
 \zeta(z)=w^{-1}U^\circ(t)-d_k w^p/p .
$$
The last equality is the truncation of the fixed normalized zeta series to the indicated precision. Reduction of $d_k=\binom{-1/2}{k}225^k$ is $a_p$. In the required window $T=z$ as series in $w$, since the next term of the Honda logarithm has degree $q$. Consequently $\zeta(z)+d_k T^p/p$ has integral coefficients in that window. On reduction it equals
$$
             Z^\circ(w)=w^{-1}U^\circ(t)+d_k w^p \log V(t).            \tag{8}
$$
Indeed $V-1$ has $w$-order at least six. Below order $6p$ the binomial coefficients in $(V^p-1)/p$ reduce to those of $\log V$. Differentiation in characteristic zero before reduction gives
$dZ^\circ=-x\omega+a_p T^{p-1}dT$ to the available precision. Hence $Z_p-Z^\circ$ has zero differential in that finite window, has no principal part and has character $-1$ under $\mu_6$. The only positive exponent at most $4p+3$ which is a multiple of $p$ with that character is $p$. There is a scalar $\kappa$ with
$$
                    Z_p=Z^\circ+\kappa T^p+O(T^{4p+4}).               \tag{9}
$$
The value of this scalar will cancel from the tests.

Define four finite residues directly on the original orbit:
$$
 b_j=\sum_{A\in\mathcal A}
 [w^{p(j+1)}]\,
 (Z^\circ(w)-Z_A)^j\,
 \frac{1-y_A w^3/Y}{1-x_A w^2},\qquad 0\le j\le3 .                   \tag{10}
$$
Then the exact triangular comparison in the residue field is
$$
            a_p^{pj}g_{(j+1)Q}^{1/p}
                  =\sum_{h=0}^j\binom jh\kappa^h b_{j-h}.
                                                                         \tag{11}
$$
To verify it, set $N=p(j+1)$. The coefficient $[T^{N-1}]$ of a differential in $dT$ is its residue after division by $T^N$. The outer Cartier in (7) therefore extracts precisely this residue followed by a $p$th root. Use (9) inside the binomial on the right of (7). Each term with $\kappa^hT^{ph}$ reduces the denominator $T^{p(j+1)}$ to $T^{p(j+1-h)}$. It can be replaced by $w^{p(j+1-h)}$ for this residue: in the required window $T=wV(w^6)$, $V=1+O(w^6)$, so their ratio after taking the indicated $p$th power differs from one only in degree $\ge6p$. The worst possible pole of the numerator at $O$ has order at most $j+1$ before summing. In particular all discarded terms have zero residue.

For the remaining residue sum over $B=uA$ of $\bar n_B(Z^\circ-Z_B)^i(y+y_B)\omega/(x-x_B)$, change the argument $P$ to $uP$. Then $w\mapsto uw$, $Z^\circ(uw)=u^{-1}Z^\circ(w)$ and the slope times $\omega$ changes to the corresponding unrotated factor at $A$ with multiplier one. The root factors from the denominator, the degree $i$ and $\bar n_B=-u^{-1}/6$ leave precisely $-1/6$, since $p\equiv-1\bmod6$. All six terms give one negative of the unrotated residue. Substituting $x=w^{-2},y=-w^{-3}Y$ then gives exactly (10), including its sign. Raising the indicated coefficient in (7) to the $p$th power proves (11). The finite field of definition may be larger than $\mathbf F_q$; the $p$th root in (11) is literal.

It follows unconditionally that $b_0=b_1=0$. Moreover $b_2$ is a unit multiple of $g_{3Q}^{1/p}$, whose first pure holomorphic digit is specified by (6). When $b_2=0$, the value $b_3$ is a unit multiple of $g_{4Q}^{1/p}$. Therefore
$$
         (b_2,b_3)\ne(0,0)
               \quad\Longrightarrow\quad\Sha(E/\mathbf Q)[p^\infty]=0. \tag{12}
$$
Indeed a nonzero primary group has nonzero $p$-torsion, and then (5) and (11) force both residues to vanish. This is a pair of explicit finite tests from the pure holomorphic character direction. The [quadratic anticyclotomic coefficient](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md) instead combines $g_{3Q},g_{(p+2)Q},g_{(2p+1)Q},g_{(p+1)Q}$. There is a shared coefficient. No linear independence between these digit readings or nonvanishing of (10) for infinitely many $p$ is asserted.

# R1536 — 三条原环面线的有理对合及完整中心化系统

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-rational-involution-between-three-marked-toric-lines-in-the-ordinary-representation-of-the-curve-with-coefficient-1296.md)。以下保留全部证明正文。

# A rational involution between three marked toric lines in the ordinary representation of the curve with coefficient 1296

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $\mathcal B=K+jK$, $j^2=-1$, $jx=\bar xj$. The order used here is $\mathcal O_K+j\mathcal O_K$. Write $\theta_d=\varphi_d/\sqrt{\mathrm N}$ for the unitary character of $y^2=x^3+d$, $\eta_a=\theta_{a^2}/\theta_1$, and $\chi=\chi_{-2}\circ\mathrm N$. Use the definite transfer of $\pi=\mathrm{AI}_K^\mathbf Q(\theta_{1296})$ on $\mathcal B$. It is the original $\pi_{-48}$, spherical at both two and five. The ordinary study primes in the nonvanishing result below split in $K$. They vary through a nontrivial finite old ray, which will be specified by a nonzero Fourier coefficient. All local vectors, norms of projections and root periods before the ordinary stabilization are independent of this study prime.

The element
$$
 y=4+\delta,\qquad q=(1+jy)\delta,\qquad \mathrm N y=19,\qquad q^2=-60
$$
moves one original rank-two toric line into two other original rank-two lines with squared unit-vector projections $1/240$ and $1/720$. This gives a finite operator calculation with its entire complementary space retained. At a positive-density family of split primes, the moved line has nonzero ordinary unit mass. A normalizer gives a nonzero first logarithm of a specified moved vector on the same family. We also compute the centered equations of these two operators on the entire finite space.

## The three ordered products in one rational representation

In [the quartic comparison](../notes/2026-12-09-one-quartic-cm-lift-for-the-three-scalar-five-rows-and-their-complete-supersingular-mixed-coefficient.md) take $\Psi=\theta_{1296}\lambda$ and $\Omega_a=\lambda\eta_{a/36}$, with $\lambda^2=\chi$. Replace the inducing character by $\Psi\lambda^{-1}=\theta_{1296}$. To preserve the first factor multiply its toric character by $\lambda$, and to preserve the second multiply by $\lambda^{-1}$. This gives the following three actual products for the new induction. The toric vector transforms on the right by the inverse of the relative character in the table.
 
| Line | Relative character | Ordered coefficients | Rational ranks |
|---|---|---|---|
| $D$ | $\chi\eta_{9/36}$ | $-648,-2592$ | $2,0$ |
| $A$ | $\eta_{50/36}$ | $2500,225$ | $0,2$ |
| $B$ | $\chi\eta_{5/36}$ | $-200,-180000$ | $2,0$ |

Indeed the unpreserved coefficient changes by its $-2$ twist, up to a sixth power. The three positive central values of the reference curves are certified in [the full table](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). The factors at three and five keep the same marks, since $\lambda$ is trivial in both local fields. At two the representation of the new induction is the unramified principal series. Its restriction to $K_2^\times/\mathbf Q_2^\times$ in the compact model is the regular representation since that torus acts simply transitively on the lines in $K_2$ over $\mathbf Q_2$. In particular each of the specified vectors exists and is unique locally. The choices away from two, three and five are spherical. These are products for this specified representation, with the standard holomorphic weight-two component at infinity and the chosen definite transfer.

At two $D,B$ have the same conductor-three character, the product of $\chi_2$ with a cubic of conductor one. The local cube classes of the rational units $5,9$ are trivial at two. The first-level character of $A$ is cubic. At five $D$ is spherical and the two output characters are inverse nontrivial cubics. At three $D$ is the imaginary-block vector $v$ of (2) in the quartic comparison and both outputs have vector $v_-=(e_1-e_{-1})/\sqrt2$. We choose unit vectors $v_D,v_A,v_B$ in these three global tame lines. All projection weights below use the invariant unramified Hermitian inner products and the orthonormal ternary basis. Rescaling the three algebraic eigenlines in a toric period identity rescales the corresponding columns and readings together.

## The ternary entries of the involution

Put $G=1+j\delta$, $k=1+j$, $e_b=R(G)^b e_0$, $e'_b=R(j)e_b$ for $b=0,1,-1$. The local action on the four blocks and the old inducing character on $x\sim\omega^i(1+3\delta)^t$ are the ones in [the twelve-dimensional table](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md). In particular the inducing value is $\omega^{-i-t}$, the pure $3j$ subgroup acts trivially, $R(\delta)e_b=-e_{-b}$ and
$$
 \sqrt6\, v=R(k)\sum_b\omega^b e_b-R(jk)\sum_b\omega^{-b}e_b .
$$
Here $R(\delta)v=v$. Write $l=1+jy$. Then $lk=jA_0,\ ljk=B_0$, where
$$
 A_0=(5+\delta)+j(3-\delta),\qquad B_0=(-5+\delta)+j(-3-\delta).
$$
In multiplying $(x+jY)G^b$ the new entries are $x-\bar Y b\delta,\ Y+\bar x b\delta$. Left multiplication by $G^{-c}$ makes the second entry divisible by three for $c=b+1$ on $A_0$ and $c=b-1$ on $B_0$, with indices modulo three. The inducing $K$-coordinate is
$$
 x-\bar Y b\delta-c\delta(Y+\bar x b\delta).
$$
At $c=1,-1$ this is respectively $2(1-\delta),-4(1-\delta)$ for $A_0$, and $4(1+\delta),-2(1+\delta)$ for $B_0$. At $c=0$ it is $2(1+2\delta),-2(1-2\delta)$, respectively. Modulo nine, projectively, $1+2\delta\sim(1-\delta)(1+3\delta)$ and $1-2\delta\sim(1+\delta)(1+3\delta)^{-1}$. The full six entries are therefore
$$
 \sqrt6\,R(q_3)v=-\omega e_0-\omega^2 e_1-\omega e_{-1}
                         +e'_0+\omega^2 e'_1+e'_{-1}.             \tag{1}
$$
In the $\delta$-even line $v_-$ the coefficient is $\delta/\sqrt{12}$, of squared absolute value $1/4$. Its primed coefficient is $\omega$ times this coefficient. In the two $\delta$-odd lines $(e_1+e_{-1})/\sqrt2$ and its primed mate the ratio of the primed to the unprimed entry is $-\omega$. The $e_0,e'_0$ terms have nontrivial $X=1-\delta$ characters and are retained until the global unit projections.

## Dyadic and quinary projection weights

At two and five the arithmetic spherical trace is zero. If $s_x$ is the unit spherical vector at vertex $x$ of its local tree, then the inner product of $s_x,s_z$ is a function $\phi_\ell(d(x,z))$ with $\phi_\ell(0)=1$, $\phi_\ell(1)=0$ and $\ell\phi_\ell(d+1)=-\phi_\ell(d-1)$ for $d\ge1$. This follows from the spherical Hecke equation including the parent. In particular all odd distances have zero inner product.

Let $o$ denote the dyadic root and let $o'=qo$. Their distance is two. In fact $q$ has determinant of valuation two and is primitive at two. In the semilinear model $z\mapsto xz+r\bar Y\bar z$, $\mathrm N r=-1$, choose the coordinate with $r=1\bmod2$. Both terms of the reduction of $q$ are nonzero, and the $\mathbf F_2$-linear maps $z$ and $z^2$ on $\mathbf F_4$ are independent over $\mathbf F_4$. Its image direction in the coordinate $z/\bar z$ is one since $x=\delta,\ Y=y\delta$ and $y=1\bmod2$. Thus the direction of the edge from $o$ towards $o'$ is one; the other two directions are $\omega,\omega^2$. The element $j$ inverts the direction coordinate at this level.

The unitary calculation can be made without a choice of signs of the sphere representatives. There are twelve vertices of distance three from $o$. A conductor-three character projects the spherical vector at a marked such vertex to
$$
       f_\tau=\frac1{12}\sum_{z:\,d(o,z)=3}\overline{\tau(t_z)}s_z ,
$$
with the torus elements $t_z$ sending the mark to $z$. At each one of the six distance-two parents the two coefficients are opposites. The corresponding sibling differences $H_x=s_{x_1}-s_{x_2}$ have squared norm three and are pairwise orthogonal. Thus $\|f_\tau\|^2=1/8$. At a distance-three vertex its pairing with $s_z$ has magnitude $1/8$, obtained from $(1-\phi_2(2))/12$. At every smaller distance its pairing is zero. After transport from $o'$ to $o$, the three pairings with the first neighbours of $o$ are $0,c,-c$ with $|c|=1/8$. Indeed the back neighbour has distance one from $o'$, and the others are siblings of distance three from $o'$. Each of the two cubic characters gives a vector $f_\gamma$ of squared norm $1/2$ on this first sphere. The absolute value of its pairing with the translated $f_\tau$ is $\sqrt3/24$ by the two nontrivial third roots. After normalizing both vectors, the squared projection onto each cubic is $1/12$. The resulting first-level component is $j$-odd, since its two nonzero directions are interchanged by $j$.

For the conductor-three projections viewed from $o$ and $o'$ there is exactly one shared distance-two parent: it is the third neighbour of the midpoint between $o,o'$. At that parent both sibling pairs coincide. Differences at distinct parents in the two decompositions have inner product zero. Indeed, unless both forward fans point toward the other parent, one sibling pair is equidistant from each vertex of the other pair. Both fans pointing inward would put those two parents in order on the path between the roots, whose length is two whereas the two root-to-parent distances already sum to four. At the shared parent the absolute pairing of the two projected vectors is $3/144$ before normalization. Hence the squared projection onto *every* one of the six conductor-three characters is $1/36$. A translated function has conductor at most five, since a common initial segment of length five at $o$ determines one of length at least three at $o'$, including the unramified change of the radial factor. Even conductor components vanish by parity of the distances in the two sphere sums. The total squared norm at conductor five is consequently $2/3$. These remaining characters include the full finite torus quotient at that level in the operator formulas below.

At five $q$ has determinant of valuation one. It takes the spherical vector to a first neighbour. All five nontrivial torus characters on $\mathbf F_{25}^\times/\mathbf F_5^\times$ have squared projection $1/5$, by the same spherical equation with $\phi_5(2)=-1/5$. The constant has zero projection. The direction is
$$
        d_5=-2x/Y=-2/(4+\delta)=-\omega^2\bmod5 ,
$$
in the semilinear model of [the norm-ten table](../notes/2026-12-09-four-native-toric-components-of-a-norm-ten-translate-and-a-dyadic-tower-through-the-original-coefficient-225-line.md), in which $r=2\bmod5$. Here $j$ also inverts directions. When the input already has a primitive first-sphere component at five, its translate is supported at conductors zero and two, by the same radius bound and odd-distance orthogonality.

Write $Q=R(q^{(p)})$ on the tame representation; outside $2,3,5$ it fixes the spherical factors. On the three old lines $P=\sum_i P_{v_i}$ is the orthogonal projection. The involution is self-adjoint. In the ordered basis $D,A,B$ the entire compression is
$$
 T=P Q P=
 \begin{pmatrix}0&\bar a&\bar b\\a&0&0\\b&0&0\end{pmatrix},
 \qquad |a|^2=1/240,\quad |b|^2=1/720 .                           \tag{2}
$$
For example the first product is $(1/12)(1/4)(1/5)$ and the second $(1/36)(1/4)(1/5)$. The zero entries use precisely the quinary parity. Phases in (2) are those of the chosen normalized lines; choosing each output in the direction of its projection from $Qv_D$ makes $a,b$ both positive. In particular a comparison of the zero of a toric logarithm in (2) needs no arbitrary equality of two periods.

## A nonzero moved mass on a specified set of split rays

Let $\ell(w)$ be the value of the definite form at the identity with its tame vector $w$ and a spherical study component. On a split good study prime let $\alpha$ be its ordinary root, write $U={\bf1}_{\mathbf Z_p^\times}$, and set $M(w)=I_w(U)$, $J(w)=I_w(U\log_p t)$. For an arbitrary tame vector in the finite space in question the ordinary vertex and parent formula is
$$
 M(w)=(1+\alpha^{-2})\ell(w)-
       \alpha^{-1}\{\ell(R(t_p)w)+\ell(R(t_p^{-1})w)\},              \tag{3}
$$
where $t_p$ is the tame old action of a generator of one of the two study primes (taking the other generator interchanges the two terms). To obtain (3), sum the stabilized values over all $p+1$ first shadows, then subtract the two axial shadows. Their evaluations are the old translates shown, by principality and spherical invariance at the other good places. This formula uses the unramified vector of $\pi$ at the study prime and works without a triviality assumption on the old residue of that generator.

At every nonzero full compact toric root projection the old product is unchanged by rational $\mu_6$ and $\delta$, with the full ternary ramified uniformizer sign retained. At the good unmarked places the spherical vectors are fixed, and the definite archimedean component of weight two is trivial. Class number one shows that the marked old characters here are precisely finite anticyclotomic characters on a finite ray quotient: the values on the old unit groups, together with the ternary $\delta$-sign determined by the global principal relation, give the whole character, unramified elsewhere. Thus the old torus translations $t_p$ in (3), in the fixed finite scalar reading $\ell$, can be evaluated on such a finite group. Principal split primes realize every ray class in this quotient. Indeed apply Chebotarev over $K$ in the ray class field, and discard degree-two primes, which have density zero. Below we use a union of rays invariant under conjugation for the underlying rational ordinary primes.

The native root $\ell(v_D)$ is zero: its two factors include $E_{-648}$ with zero center. The distinguished toric vector has the full period as its root up to fixed nonzero Haar and old factors, by class number one and the original marks. Each native unit mass is zero as well since the two translates in (3) multiply the root by character values. Also $\ell(Qv_D)=0$. Here rational $q$ transports the spherical root to itself at the study prime, with trivial central and archimedean actions. Put $u=Qv_D$ and write $a_\tau=\ell(P_\tau u)$ for its complete compact torus components. Then
$$
               M(u)=-\alpha^{-1}\sum_\tau
                a_\tau\{\tau(t_p)+\tau(t_p)^{-1}\}.                 \tag{4}
$$
All non-matching components have zero root coefficient; the sum includes every matching component of $u$.

We show that the finite group function on the right of (4) is nonzero. Use the two nonself pairs $(28125,20)$ and $(180,3125)$ of the norm-ten table, its equation (2) with quinary sign $b=1$. In its actual common normalization their unprimed root values are $\omega\delta/3$ and $\omega^2\delta/6$. In either pair the right-character projection of $u$ onto the same unprimed line is nonzero by (1), the two nonzero dyadic cubic projections, and the first sphere at five. Thus $a_\tau\ne0$. The reversed coefficient can be measured on the same line since $\ell(R(j^{(p)})w)=\ell(w)$, from the rational $j$ fixing the study root. In particular $a_{\tau^{-1}}=\ell(P_\tau R(j^{(p)})u)$.

On the dyadic first-level part $j$ contributes the factor $-1$ just computed. At three, on the stipulated $\delta$-minus symmetric lines, $j$ replaces the unprimed coefficient by $-\omega$ times it by (1). At five it changes the direction $d_5$ to $d_5^{-1}$, whose relative multiplier is the direction $d_5^{-2}$. Its value under either of these physical characters is a cube root of unity. At other places $j$ fixes the spherical components. It follows that
$$
                 a_{\tau^{-1}}/a_\tau\in\mu_3,\qquad
                         a_\tau+a_{\tau^{-1}}\ne0 .                 \tag{5}
$$
The two pairs have distinct unordered actual characters and are non-self-dual at two. No other matching local tensor supplies a second copy of one of them, by toric multiplicity one and the unchanged spherical factors. Independence of characters in the finite group therefore proves the claim. In particular, on the positive-density union of split rays where the finite sum in (4) is nonzero, $M(Qv_D)\ne0$. This criterion fixes the union before varying the study prime. On the completely trivial old ray (4) gives zero as it should.

There is an exact normalizer reading on the same rays. Take $n=jy$, so $n^2=-19$, $nq=-qn$ and its study action is $t\mapsto c/t$ with $c=-\bar y/y$. Consequently $N=R(n^{(p)})$ commutes with $Q$, and on every vector under discussion
$$
 M(Nw)=M(w),\qquad J(Nw)=-J(w)+\log_p(c)M(w).                       \tag{6}
$$
This is the rational change on the whole stabilized measure, including its unit mask and parents. At nineteen $N$ sends the spherical vector to its specified axial neighbour since $y$ is a split prime generator. At two, three and five it inverts the torus characters with their actual local multipliers. The notation $Nv_D$ means precisely this whole tensor; omitting its nineteenth component would change (6). With $v_D^+=(v_D+Nv_D)/2$ one obtains
$$
 M(v_D^+)=J(v_D^+)=0,\qquad
 J(Qv_D^+)=\tfrac12\log_p(c)M(Qv_D)\ne0                             \tag{7}
$$
on the rays of (4). The first equality uses $M(v_D)=0$. The last logarithm is nonzero: $c$ is a study-adic unit for $p\ne19$ and has unequal valuations at the two primes above nineteen, and so cannot be a root of unity. Both sides use the same $p$-adic embedding of the algebraic compact-type coordinates. Any fixed normalization common to the vertex distribution multiplies both sides in (7). This nonzero reading is at the explicitly moved tame vector.

The involution is related to the previously measured first angular moment by an exact conjugacy. Put $s=\delta-j=-jG$, $q_0=(1-2j)\delta$. Then $q_0^2=-15$, $s^2=-4$, and $q+2q_0=3s$, so $q s=2s q_0$. The element of norm ten in the original deformation is $2-\omega+j\delta=(5-q_0)/2$. This identity transports its torus, old vector and study test together. At three $s$ sends $e_0$ to $e'_1$, at two it moves two edges, and at five it fixes the root.

## The exact centered system on the full finite span

For the same unitary projection $P$ put $W=(1-P)QP$, with columns $w_D,w_A,w_B$, and write $V=P\pi+W\pi$, using only the three displayed tame inputs. Each complementary column is a concrete finite Fourier sum. If $P_{\tau_v}$ denotes the complete local torus projector with its character-conjugate probability weight, the sum giving $w_i$ ranges over
$$
 P_{\tau_2}P_{\tau_3}P_{\tau_5}\,Qv_i
$$
for all triples except the three selected in $P$. For $i=D,B$ the dyadic conductors are $1,3,5$; for $i=A$ they are $1,3$. All characters of the indicated finite quotients are included, with zero coefficients permitted. At three this is the full twelve-character decomposition of the compact type. At five the conductor is one for $D$, and zero or two for $A,B$. The latter range includes the genuine order-five wild characters. Other good factors stay spherical. These finite projectors give the coefficients and the complete old markings even for the nonsextic characters. The native readings $J(w_i)$ retain every resulting reference logarithm, including those of the strict rank-zero pairs in (5).

In the column coordinates $[P,W]$ the exact operator rules are
$$
 W^\dagger W=I-T^2,\qquad QP=PT+W,\qquad
                 QW=P(I-T^2)-WT.                                    \tag{8}
$$
Indeed $Q^\dagger=Q$ and $Q^2=1$. The eigenvalues of $T$ are $0,\pm1/\sqrt{180}$. Therefore $I-T^2$ is invertible and the three complementary columns are independent. They are also orthogonal to $P$. This proves that (8) is a closed six-dimensional space, while preserving the full vectors represented by its columns.

Adjoining $N$ gives the direct sum $V+NV$. At nineteen these spaces have respectively the fixed spherical vector and its first axial translate. Those vectors are linearly independent: their normalized inner product has absolute value at most $2\sqrt{19}/20<1$ by the weight-two spherical eigenvalue bound. All operations $P,Q$ used to form $V$ preserve its common nineteenth factor. On $NV$ the $Q$-matrix is the same by commutation; $N$ interchanges the two summands.

Explicitly center by $J_c=J-\frac12\log_p(c)M$. In row notation set $\lambda_i=J_c(v_i)$, $\mu_i=J_c(w_i)$. Equations (6) and (8) give all the rows on this span:
$$
 \begin{split}
  J_c(QP)&=\lambda T+\mu,\\
  J_c(QW)&=\lambda(I-T^2)-\mu T,\qquad
       J_c(Nx)=-J_c(x)\quad(x\in V).
 \end{split}                                                        \tag{9}
$$
Thus (7) has centered reading exactly zero. If the three genuine native logarithms vanish, $\lambda=0$ because their masses vanish. The three complementary readings in (9) remain independent coordinates for these operator relations: every row $(0,\mu)$ extends to $V+NV$ with the prescribed action of $N$ and with both equations in (9). This is a calculation of what follows from the two rational operators and their finite projections; the actual global functional may have additional constraints. The nonzero uncentered right side (7) by itself therefore supplies no nonzero linear combination of the three native derivatives. The finiteness problem at infinitely many study primes still requires an additional arithmetic input.

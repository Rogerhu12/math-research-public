# Most mixed cyclic fields over one study prime have a nonzero original Heegner point

**已证明。** 给定原 $q$-环上的完整长迹，可在其后选择无穷多个真正 $p$-Kolyvagin 素数 $t$。在 $L_qL_t$ 的 $p-1$ 条满导子 $p$ 次方向中，至少 $p-1-r\ge(p+1)/2$ 条的原全属、全 Hall Heegner 点非挠，其中 $r$ 是原 $q$ 迹在范数核中的真实增广阶。另有一个整二择：若各方向的完整迹均可除到 $r+1$ 阶，则这些实际根在 $t$ 处的归约由一个次数至多 $r$、常数非零的多项式给出。这里 $t$ 在 $q$ 和原首存活类确定以后才选择。

## The same marked point and the actual new prime

Keep $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, the original fixed $E_{137}$, the fixed point map $\Phi$ and the selected $(q,p)$ of [the complete Hall trace](R1082-a-long-residual-orbit-for-the-complete-hall-trace-on-the-original-elliptic-curve.md) and [its first surviving binomial](R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md). Let $L_q/K$ denote the actual degree-$p$ ring-class subextension and $s$ its fixed generator. Put $e=p-1$, $X=s-1$. Its signed point $S_q$ has norm zero, valuation $r$ in the integral norm kernel, $r$ even and $0\le r<e/2$. The old class $y_q\in\operatorname{Sel}_p(E/K)^+$ is nonzero, is strict at $q$, and restricts to a nonzero fixed scalar multiple of the Kummer class of $X^{e-1-r}S_q$. The unsigned $P_q=N_{H_q}\Phi(Q_q)$ has the same cyclic module and its corresponding top class differs by a scalar unit: modulo torsion $S_q=2(1+s^b)P_q$ for a fixed Artin exponent $b$. Denote the original negative rational-twist point class by $Z$. It has nonzero finite value at $q$.

Choose $t$ inert in $K,I$, with $v_p(t+1)=1$, so that both $\operatorname{loc}_t y_q$ and $\operatorname{loc}_t Z$ are nonzero in their respective finite lines. Here is a precise simultaneous prescription. Over $D=K I(E[p],\mu_{p^2},L_q)$ the residual representation is trivial. The two classes inject on restriction to $D$: the CM torsion group over $K$ has a central scalar different from one, which remains central over the full indicated compositum. In detail the $L_q$ extension is independent of the $p$-power part at $p$, by total ramification at $q$ and the other fields being unramified at $q$. The cyclotomic factor only enlarges the group inside the product with an abelian factor; a lift of a central scalar remains central in that product. The fixed field also contains the CM field, and the CM normalizer over $K$ has its full central scalar image for sufficiently large $p$. Sah's lemma now gives the asserted injectivity. The joint translation module of the two classes over $D$ is all $E[p]^2$: its projections surject by absolute irreducibility over $K$, and a proper joint submodule would be a scalar graph by absolute simplicity. The classes have opposite complex conjugation signs and are individually nonzero.

Start the Frobenius prescription with complex conjugation on $K,I,E[p],L_q$. On $\mu_{p^2}$ lift its exponent to $-1+p$. The cyclotomic first wild layer is disjoint from the residual CM torsion (whose degree over $K I$ is prime to $p$) and from $L_q$ as above. Working over the compositum of the two actual residual cocycle fields, vary the lift by a translation in $E[p]^2$. Its square evaluates independently on the two indicated Frobenius eigenspaces: on an added translation in the appropriate eigenspace the multiplier for a conjugation-sign $\epsilon$ class is $1+\epsilon\,c_E$, which is two on that eigenspace. This works even if the initial lift had a nonzero square translation. Chebotarev gives infinitely many such $t$. In particular $(t)$ is principal in every ring class group prime to $t$, and $(q)$ is principal in the ring class group of conductor $t$. The primes above $t$ in $K$ split completely in $L_q$, and conversely above $q$ in $L_t$.

Let $t_0$ denote a generator of the degree-$p$ conductor-$t$ circle, and set $U=L_q L_t$, $\Gamma=\langle s,t_0\rangle=C_p^2$. The two fields are independent by their disjoint ramification. The label $H_q$ (respectively $H_t$) here denotes the full prime-to-$p$ subgroup of the conductor-$q$ (respectively conductor-$t$) circle. Define the unsigned point
$$
 W=N_{H_q}N_{H_t}\Phi(Q_{qt})\in E(U).
$$
The ring class group is the genuine direct product of the two circles, since $K$ has class number one, so $W$ includes all the original $136$ fixed twisting labels, both full auxiliary Hall sums and the original horizontal level flag. The two Hecke norms vanish separately: $N_sW=N_{t_0}W=0$, because $a_t(E)=a_q(E)=0$. It will suffice to use this unsigned point inside the proof. The true signed point $2(1-c)W$ differs modulo torsion by $2(1+s^i t_0^j)W$ for the physical Artin origin, by the same Fricke computation as at one conductor. This multiplier is a unit on all the $p$-adic lattices, and at the invariant residue endpoint used below it has augmentation four. Hence the support and all the lattice valuations asserted here apply to the original signed point as well.

At the full set of $p$ primes of $U$ over the prime $(t)$ of $K$, take the reductions of a point, keeping every entry. At $t$ the extension in the $t_0$ direction is totally ramified while all $s$ branches split. The coefficient-zero reduction of the actual downward Hecke edges gives
$$
  \operatorname{red}_t W
     =h_t\,\operatorname{Fr}_t \operatorname{red}_t P_q,
   \qquad h_t=(t+1)/p .
 \tag{1}
$$
Every conductor-$qt$ child reduces to the Frobenius quotient of its own conductor-$q$ parent with transported tame flag. Summing over $H_t$ gives precisely $h_t$. Summing over $H_q$ gives the full marked parent $P_q$. Congruences are taken separately over each marked $t$-prime, and $\operatorname{Fr}_t$ acts on the finite elliptic curve point in each coordinate. To compare different $s$-translates, use its field action to identify residue fields over the residue field of $K_t$. These identifications commute with the finite-field Frobenius on $E$. Thus (1) is equivariant for permutation by $s$. A simultaneous translation of the initial phase permutes these coordinates and is harmless. The identical assertion with $q,t$ reversed also holds.

In reductions below use their $p$-primary part, hence a literal $\mathbf F_p$-vector space. Indeed at $t$ each residue field is $\mathbf F_{t^2}$ and $E(\mathbf F_{t^2})=E[t+1]$ since $\operatorname{Fr}_t^2=-t$. Its $p$ subgroup has exponent $p$ and identifies canonically with the quotient modulo $p$ by the inverse of the natural map of this subgroup to that quotient. The same holds at $q$. As $t$ splits in $L_q/K$, restriction preserves the nonzero finite Kummer value of $y_q$ at every $t$-prime. Equation (1) and $p\nmid h_t$ give the exact length
$$
 X^{e-1-r}\operatorname{red}_t W\ne0,\qquad
 X^{e-r}\operatorname{red}_t W=0 .
 \tag{2}
$$
Here $P_q$ is annihilated by $X^{e-r}$ modulo $p$ and the first expression is the actual nonzero local binomial top. It is constant across the $s$ branches.

## Detecting actual characteristic-zero mixed lines

For $c\in\mathbf F_p^\times$ let $C_c/K$ be the cyclic quotient field defined by $s\mapsto z,\ t_0\mapsto z^c$, and $B_c=N_{\ker(\Gamma\to\langle z\rangle)} W$. Write $M_c=\ker N$ in its actual torsion-free Mordell–Weil group. We work integrally at $p$; $E(U)[p]=0$ as before and this does not lose any of the displayed reductions. The rational nonzero supports of $W$ among the $p-1$ possible mixed rational representations are exactly the $c$ for which $B_c$ has infinite order, since rational projection is $N_{\ker}/p$. There is no trivial or single-prime support, by the two norm identities.

If exactly $k$ such lines occur, the integral operator
$$
 \prod_{B_c\ \mathrm{non\!-\!torsion}}(t_0-s^c)
$$
annihilates $W$ modulo torsion. Equivalently one can use $\prod_c(s-t_0^{c^{-1}})$. On the $p$-part of the reduction at $t$, $t_0$ is inertia and acts trivially, so the latter product becomes $X^k$. Equation (2) proves $k\ge e-r$. The same conclusion holds for the signed trace. Each of the $k$ nonzero points is the full original Heegner trace on that specific conductor-$qt$ cyclic quotient; no claim that any one preassigned slope is among them is needed.

## Integral dichotomy and the full polynomial of actual reductions

Either some nonzero $B_c$ has $X$-valuation at most $r$ in $M_c\otimes\mathbf Z_p$, or every $B_c$ has an actual norm-zero $(r+1)$st root in its own field:
$$
 B_c=X^{r+1}T_c,\qquad T_c\in M_c\otimes\mathbf Z_p.
 \tag{3}
$$
In (3) the roots can be taken in the integral torsion-free group, since the quotient by $X^{r+1}$ is $p$-primary. Zero components have $T_c=0$. Clear prime-to-$p$ torsion as in the one-prime binomial proof, or take $p$-primary reductions throughout. Relative norm zero implies those reductions are in $E[p]$. Each $C_c$ ramifies totally at both old prime places, so each $\operatorname{red}_t T_c$ (respectively $\operatorname{red}_q T_c$) is constant on all branches above that place. In case (3), put $D=e-r-1>0$.

For $(a,b)\in\mathbf F_p^2$ let $v=s^a t_0^b$; use pairs other than $(0,0)$. There is a unit $U_v\in\mathbf Z_p[\langle v\rangle]$ of residual augmentation $-1$ with
$$
 p-N_v=U_v(v-1)^e .
$$
Indeed lift the value $p/(\zeta_p-1)^e$ from $\mathbf Z_p[\zeta_p]$ to the group ring. Its residual value is $-1$ by the cyclotomic polynomial at $1$. The displayed identity holds both on the trivial character and on all faithful characters, hence integrally. On the line $c$ define $A_{c,v}=(s-1)/(v-1)$ only when $a+bc\ne0$. This is an integral cyclotomic unit in the $p$-adic label, reducing to $(a+bc)^{-1}$. The actual point relation in $E(U)\otimes\mathbf Z_p$ is
$$
 U_v(v-1)^D W=\sum_{a+bc\ne0} A_{c,v}^{\,r+1} T_c.
 \tag{4}
$$
For verification on each nontrivial line use that $B_c$ is $p$ times the rational projection of $W$. On an excluded line the left side is zero since $D>0$. All terms belong to the stated integral lattice, so checking the rational projections proves the integral identity without projecting any individual point with a factor $1/p$.

Reduce (4) at $t$. On its left $v$ acts as $s^a$ and $X^{D+1}$ kills $\operatorname{red}_t W$. On its right inertia kills $X$ on each reduced $T_c$. Since $D=p-1-(r+1)$, taking the positive power $D$ also inserts the excluded slopes with weight zero. We obtain for every $a,b$
$$
 \sum_{c\in\mathbf F_p^\times} (a+bc)^D\,m_t(c)
     =a^D V_t,\quad
 m_t(c)=\operatorname{red}_t T_c,\quad
 V_t=-X^D\operatorname{red}_t W\ne0 .
 \tag{5}
$$
The same formula at $q$ has $b^D V_q$ on the right, where $V_q=-(t_0-1)^D\operatorname{red}_q W$ is allowed to vanish. Indeed taking $(a,b)=(0,1)$ in (4) first shows that this $D$th difference is constant and the $(D+1)$st one is zero, because every root in its right side is constant there. The units have the same residual augmentation.

Write the function $m_t:\mathbf F_p^\times\to E(\mathbf F_{t^2})[p]$ as its unique vector-valued polynomial of degree at most $p-2$. Since $D<p$, expanding (5) and comparing the coefficients of $a^{D-j}b^j$ gives 
$$
 \sum_c m_t(c)=V_t,\qquad \sum_c c^j m_t(c)=0\quad(1\le j\le D).
$$
Orthogonality on $\mathbf F_p^\times$ says exactly that $m_t(c)$ has degree at most $r$ and constant coefficient $-V_t\ne0$. These are the actual reductions of the global roots in the individual cyclic fields. The complete polynomial is retained; its value at a specific nonzero slope could vanish.

For completeness, the remaining highest coefficient has a second physical interpretation. In the unsigned convention $c_{\rm conj}W=-s^i t_0^jW$ modulo torsion. On $M_c$ it follows from (3) and $r$ even that $c_{\rm conj}T_c$ is $T_c$ times a group-ring unit of residual augmentation $+1$, because conjugation inverts $s$. Thus the reductions in (5) lie on the respective positive Frobenius lines at the two residue fields. The unique descent of the Kummer of $D_1T_c$, with $D_1=\sum j z^j$, is usual away from $q,t$ by unramified norm descent and is purely transverse at both. The actual inertia generators coming from the $q$- and $t$-circles map respectively to $z,z^c$. Their values under this class reduce to $-m_q(c)$ and $-c\,m_t(c)$; the second identity follows from summing the $c$ conjugates of the first inertia formula in this totally ramified cyclic field. The cocycle proof is exactly $\tau R-R-T_c$ at a generator, where $pR=D_1 T_c$ and $N T_c=0$. Pair with the one fixed global point $Z^-$. Its finite evaluations at both places are nonzero by construction. Local Tate duality now fixes two nonzero scalar coordinate functionals $b_q,b_t$ on the positive residue lines and gives
$$
 b_q m_q(c)=-c\,b_t m_t(c).
 \tag{6}
$$
The coordinates include the original choice of each physical tame generator and Weil pairing; neither depends on $c$. In the $q$ analogue of (5) take $a=0,b=1$ and use (6). Since $D+1=p-1-r$, this computes $b_q V_q$ as the coefficient of $c^r$ in $b_t m_t(c)$. In particular a zero $V_q$ removes its highest possible coefficient. It need not remove the already nonzero constant. No propagation to a specified one-prime first derivative follows from (5) alone.
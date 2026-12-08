# Two principal-ideal logarithms of the same compulsory quadratic factor

**Status and scope.** Proven for the actual primitive quadratic generator of a five-field record and the actual shallow poles of its original curve. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. The complete source c6ad0049863e255f416967415d0ef84e8223dc6c was read by root and independently by global and kummer. The conclusions assume the explicitly stated nonzero minimum on the pole side; the two-prime conclusion also assumes the displayed principal-logarithm congruence. The proof keeps both conditions on the same original input.

Work in any of the five original CM comparison families, with $d=11,19,43,67,163$, $k=\mathbf Q(\eta)$, $\eta=\sqrt{-d}$, and $A=A_d$ the rational maximal-order CM comparison curve. The original curve $E/\mathbf Q$ is non-CM and carries the actual simultaneous marking $E[N]\simeq A[N]$. Its true poles $r$ have orders $n_r=-v_r(j(E))$, of gcd $N$. Let $p>37$ be an original prime for this family, inert in $k$, and $P=p^h\mid N$, $h\ge1$. Use the normalized bare parameters $(X,Z)$, and the actual primitive generator
$$
 U=A_0X+B_0Z,\qquad c=\gcd(U-Z,2Z),\qquad
 \xi=(U+\eta Z)/c,\quad I=2Z/c,\quad T=2U/c,\quad Q^*=\xi\bar\xi .
$$
$A_0,B_0$ are the fixed binary-form constants. We use $Q^*$ pointwise, with its true integer content removed. The compulsory quadratic-factor theorem gives an odd integer $Q^*>1$, coprime to $dI$, supported on primes split in $k$. At each $q\mid Q^*$ write $m_q=v_q(Q^*)$ and orient the prime over $q$ by divisibility of $\xi$. For its CM Frobenius generator $\pi_q$ with $\pi_q\bar\pi_q=q$ write
$$
 t_q=\pi_q/\bar\pi_q,\qquad
 t_\xi=\xi/\bar\xi=\prod_{q\mid Q^*}t_q^{m_q}.
$$
Indeed the two prime ideals above $q$ cannot both divide $\xi$, from primitivity (or $q\nmid I$). Class number one and the units $\{\pm1\}$ give the identity with no constant factor.

Define $s_r=v_p(n_r)$, $\mathcal R=\{r:h\le s_r<2h\}$, and $e_r=2h-s_r$. Write $L_r$ for any epimorphism from the norm-one group of $\mathcal O_k/r$ to $\mathbf Z/p^{e_r}$. The fixed cubic splitting field $K$ and its three units $u_i$, with $u_1u_2u_3=1$, are those of [the original pole-unit theorem](R2119-fixed-cubic-units-and-full-power-residue-tests-at-every-original-pole.md), §§1–2. A choice of place above $r$ identifies the actual root of the cubic parameter at $r$. At that place
$$
                   w_r=-u_{\nu(r)}=t_\xi\bmod r.
$$
For split $r$ use the chosen factor of the split norm-one group throughout. For inert $r$ the identified residue lies in the norm-one group of $\mathbf F_{r^2}$. In both cases the class of $w_r$ is evaluated using the same embedding as that of $t_q$ in $L_r$. Put
$$
 g_r=s_r-h+v_p(L_r(w_r)),
$$
with $g_r=+\infty$ if $L_r(w_r)=0\bmod p^{e_r}$. All finite values lie between 0 and $h-1$ and are independent of the chosen epimorphisms (and signs of orientations).

**Actual pole and numerator constraint.** Suppose exactly one $r\in\mathcal R$ attains the minimum $v$ of the $g_r$ and $v<h$. Then at least one $q\mid Q^*$ has $f_q=v_p(m_q)\le v$ and satisfies one of the following two elementary integer tests:
$$
 \begin{split}
   h-v+f_q &\le v_p((\pi_q-\bar\pi_q)/\eta)\le h+v-f_q,\\
   h &\le v_p(\pi_q+\bar\pi_q)\le h+v-f_q.
 \end{split}                                                       \tag{1}
$$
In particular, when $v=0$ an actual $q$ with $p\nmid m_q$ has valuation **exactly $h$** on one of the indicated integers. Such a $q$ is at least $P^2/4$ in this case. Either integer can be computed from a generator of either prime above $q$; changing sign or conjugating preserves the tests. Both integers are nonzero, since $\pi_q$ has split prime norm and its two ideals are distinct.

If in addition
$$
                    t_\xi^{\,p+1}\equiv1\bmod p^{h+v+1},
                                                                     \tag{2}
$$
then at least **two distinct** $q\mid Q^*$ attain the same minimum of
$$
          j_q=f_q+v_p(t_q^{\,p+1}-1),\qquad \min_q j_q\le h+v.        \tag{3}
$$
At each such prime $f_q<h+v$. For $h=1$ the two assertions together require a prime with $p\nmid m_q$ and $p\parallel(\pi_q-\bar\pi_q)/\eta$ or $p\parallel\pi_q+\bar\pi_q$, and require at least two different prime divisors of $Q^*$ with $p\nmid m_q$ and $t_q^{p+1}\not\equiv1\bmod p^2$. Moreover among the latter prime divisors at least two have **different actual relative-marking coefficients** $\mathrm N(b_q)/\delta_q\bmod p$, defined below. The two primes in (3) need not both satisfy (1). Condition (2) holds whenever $p^{h+v+1}\mid I$ or $p^{h+v+1}\mid T$. An inert $p$ never divides $\xi$; in the first case $t_\xi\equiv1$ and in the second $t_\xi\equiv-1$ through that depth. For instance $p^{h+v+1}\mid Z$ suffices, since $c\mid2|A_0|$ with prime factors at most 29. 

## 1. The full logarithm of every ordinary column

Write $O=\mathcal O_k\otimes\mathbf Z_p$. On $O^\times$ take the $p$-adic logarithm killing the Teichmüller units, defined by $\log_p(t)=\log(t^{p^2-1})/(p^2-1)$. Put $\ell_q=\log_p(t_q)/\eta$. Then $\ell_q\in p\mathbf Z_p$: conjugation negates both the logarithm of a norm-one element and $\eta$. The residue of $t_q$ has order dividing $p+1$ in the unramified quadratic residue field, so
$$
               v_p(\ell_q)=v_p(t_q^{p+1}-1).                         \tag{4}
$$
In fact $p+1$ is a unit and $\log$ preserves positive valuation on $1+pO$. For a split prime $q$ the value is finite, since if the algebraic number $t_q$ is killed by $p+1$ its two distinct prime ideals have the same valuation, contrary to its factorization.

Use the common units $c_r\in(\mathbf Z/p^{e_r})^\times$ of the doubled shallow-pole character. We need the principal reciprocity formula and the *true geometric* conjugacy computation in §§1–2 of [the original doubled ray character](R2119-one-doubled-ray-character-on-all-ordinary-contacts-and-actual-shallow-poles.md). Put
$$
 \mathscr L_q=\sum_{r\in\mathcal R}p^{h-e_r}c_rL_r(t_q)\in\mathbf Z/P .
$$
For each $q\mid Q^*$ both $E$ and $A$ have good ordinary reduction with the same geometric $j$. To check every prime of this particular factor, $q\nmid 2d$ and $q\nmid G$ by the primitive quadratic-factor theorem. The fixed $A_d$ is good there. The marking gives trivial inertia on $E[p]$ at $q$, and $E$ is potentially good since $q$ is not a pole. Its finite inertia image on $T_pE$ therefore lies in $1+pM_2(\mathbf Z_p)$, which is torsion-free for this odd $p$ by the matrix logarithm. The Néron–Ogg–Shafarevich criterion gives good reduction of $E$, including at $q=3$. The exact factor $Z(Q_d/4)C_3/G^2$ in $j(E)-j_d$, with multiplier $4096d$ and $Q_d= c^2 Q^*$, gives positive contact at such $q$. The split CM reduction is ordinary and its geometric endomorphism algebra is $k$. A special $j=0$ or $1728$ at $q>3$ would give a quadratic automorphism field different from $k$. At $q=3$ the common value $0=1728$ is supersingular; the only split possibility among the five fields is $d=11$. Thus the two geometric models differ by a quadratic sign also there. All $q\mid Q^*$ are different from $p$ since $p$ is inert.

Fix an integral lift of the global marking at $p$. At each such $q$ transport the Tate lattice by the geometric isomorphism of the reductions. Relative to the global lift the resulting map on $O$ is $a_q+b_q\sigma$, where $\sigma$ is conjugation, with determinant $\delta_q=\mathrm N(a_q)-\mathrm N(b_q)$ a unit. Set $W_q=\mathrm N(b_q)/\delta_q\in\mathbf Z_p$. In the global frame the diagonal coefficient of arithmetic Frobenius modulo $P^2$ is
$$
 \epsilon_q\big(\pi_q+W_q(\pi_q-\bar\pi_q)\big),\qquad
 a_q(\epsilon_q\pi_q-\pi_q)\equiv b_q(\epsilon_q\pi_q-\bar\pi_q)
          \equiv0\bmod P,                                                   \tag{5}
$$
where the quadratic descent sign belongs to $\{1,-1\}$. Formula (5) follows on multiplying
$(a_q+b_q\sigma)^{-1}(\epsilon_q\pi_q)(a_q+b_q\sigma)$ and using its exact original reduction $\pi_q\bmod P$. The logarithm of the twelfth power of its diagonal entry divided by $\pi_q$ is $P\eta\mathscr L_q/2$ modulo $P^2$. Indeed the ray character is the twelfth power of the quotient of the diagonal and CM characters and its value at $(\pi_q/\bar\pi_q)$ doubles its value on the oriented Frobenius. The local coefficients $c_r$ are chosen once, in common for all $q$. This uses the true shallow conductor, with order $p^{e_r}$ at each $r$ and no $p$-adic inertia contribution.

We claim the following uniform identity in $\mathbf Z_p/P^2$ through all depths $h$:
$$
                            P\mathscr L_q=24W_q\ell_q.                 \tag{6}
$$
To prove it put $u=v_p(\pi_q-\bar\pi_q)$, $z=1-t_q^{-1}$. In the plus case with $u>0$, $v_p(z)=u$ and $v_p(W_q)\ge 2\max(0,h-u)$ by (5). Thus $W_qz\in PO$, so $\log(1+W_qz)\equiv W_q z\bmod P^2$. In addition
$\log_p(t_q)=-\log(1-z)\equiv z\bmod p^{2u}$, since $p>2$ and $u\ge1$. In particular $W_q(\log_p(t_q)-z)\equiv0\bmod P^2$, including when $0<u<h$. Multiply by $24/\eta$. In the plus case with $u=0$, equation (5) gives $P\mid b_q$, so $P^2\mid W_q$ and both sides of (6) vanish. In the minus case $P\mid a_q$, $b_q$ is a unit, and $\pi_q+\bar\pi_q\equiv0\bmod P$. Then $W_q\equiv-1\bmod P^2$ and the diagonal divided by $\pi_q$ is $-t_q^{-1}\bmod P^2$. The logarithm of $-1$ is zero. This proves (6) with the same coefficient $24$ and both possible geometric signs.

All the products $W_q\ell_q$ in (6) modulo $P^2$ are independent of the arbitrary lift of the global marking. This also follows directly: if $0<u<h$ then $b_q\equiv0\bmod p^{h-u}$, so changing its lift modulo $P$ changes its norm by a multiple of $p^{2h-u}$, and the change of the inverse determinant has valuation at least $h$. The latter times $\mathrm N(b_q)\ell_q$ has valuation at least $h+2(h-u)+u\ge2h$. For $u\ge h$ only $W_q\bmod P$ is needed; for $u=0$ the above cases force $W_q\equiv0$ or $-1\bmod P^2$. These observations also show why replacing a residue-class generator by its Teichmüller part alone loses necessary information.

## 2. The weighted sum, the unweighted sum, and the two integer tests

The principal factorization and the congruence $t_\xi=w_r$ at each actual pole give two identities, in $\mathbf Z_p$ and in $\mathbf Z_p/P^2$, respectively:
$$
 \begin{split}
  \lambda_\xi:=\eta^{-1}\log_p(t_\xi)&=\sum_{q\mid Q^*} m_q\ell_q,\\
  \frac{P}{24}\sum_{r\in\mathcal R}p^{h-e_r}c_r L_r(w_r)
                 &\equiv\sum_{q\mid Q^*}W_q m_q\ell_q\pmod{P^2}.       \tag{7}
 \end{split}
$$
The second formula follows by summing (6) for the oriented primes with their actual integer multiplicities. Its left side is well-defined modulo $P^2$. A unique minimum $v$ of the indicated cusp valuations forces the right side to have exact valuation $h+v<2h$, since every $c_r$ is a unit. Several minimum terms can cancel, and the pole theorem passes to the selected actual cusp at each $r$. One cannot use the product of all three cusp units in place of this selected value. The proofs also work whenever the actual weighted ray sum is independently known to have exact valuation $v$ before multiplication by $P$.

There is at least one $q$ for which
$$
                       v_p(W_q m_q\ell_q)\le h+v.                     \tag{8}
$$
We first check (1), as (4) alone would only give a bound on the Frobenius quotient to its Teichmüller lift. In the plus case $u=0$ is impossible by $P^2\mid W_q$. For $u>0$ one has $v_p(\ell_q)=u$ and $v_p(W_q)\ge2\max(0,h-u)$. Consequently (8) implies
$$
                       f_q+h+|u-h|\le h+v .
$$
In the minus case $P\mid\pi_q+\bar\pi_q$, $W_q$ is a unit, and $v_p(\ell_q)=v_p(t_q+1)=v_p(\pi_q+\bar\pi_q)$. This proves (1). The integer expressions are the coefficients in
$4q=(\pi_q+\bar\pi_q)^2+d((\pi_q-\bar\pi_q)/\eta)^2$, giving the asserted size bound at $v=0$. Even if all the large-mass alternatives with very deep scalar Frobenius hold, a single known nonzero minimum now also requires an exponent prime to $p$ in the exact shell at $v=0$.

Let $J_0=h+v$. Under (2) we have $v_p(\lambda_\xi)>J_0$, by the same log isometry as (4). If all $v_p(m_q\ell_q)>J_0$, the second identity in (7) contradicts (8). If the minimum $a\le J_0$ of these valuations occurred at a unique prime, their unweighted sum would have valuation exactly $a$, again impossible. This proves the assertion about two different primes. It also supplies a geometric refinement at every depth. For any $\omega\in\mathbf Z_p$, some $q$ with $j_q\le J_0$ satisfies
$$
                  v_p(W_q-\omega)+j_q\le J_0.                         \tag{9}
$$
Indeed the difference of the two sums with coefficients $1,-\omega$ has exact valuation $J_0$. Choose $\omega$ to equal the coefficient of any one active prime; there must then be another one whose difference from it has valuation at most $J_0-j_q$. In particular the active weights cannot all agree modulo $p^{J_0+1-a}$. In (9) any full lift of the original marking can be used: each product $(W_q-\omega)m_q\ell_q$ is lift-independent modulo $P^2$, by §1. For $h=1$ there is only $v=0$, all active $j_q$ equal 1, and (9) gives the asserted inequality of actual residual weights modulo $p$. The residual coefficient can be read as
$$
       W_q=\frac{\mathrm N(b_q)}{\mathrm N(a_q)-\mathrm N(b_q)}\bmod p
$$
directly on the true comparison at $E[p]$. Changing the geometric isomorphism by its sign preserves it.

Here is an alternative which only uses fixed congruences on a prescribed pole and the factorization of the actual integer $Q^*$. Let $r_0$ be one pole with $s_{r_0}=h$ and $L_{r_0}(w_{r_0})\not\equiv0\bmod p$. Assume $t_\xi^{p+1}\equiv1\bmod p^{h+1}$. If there is no second pole $r\ne r_0$ with $s_r=h$ and $L_r(w_r)\not\equiv0\bmod p$, then (1) holds with $v=0$ and (3) has at least two distinct minimizing primes. If either test fails, the additional pole is required. All other poles with $p^{h+1}\mid n_r$ are allowed in arbitrary numbers, as are poles of the first depth where the selected actual cusp logarithm vanishes modulo $p$. For $h=1$ the second test with the extra inequality of actual residual weights can be used as well.

## 3. Simultaneous local parameter classes

The conditions on $r_0$ and on the principal logarithm can be imposed together on the binary parameters, even with split scalar original torsion data at $r_0$ prescribed. Fix $d$, and take any inert $p>37$ outside the finite effective set of indices of the fixed cubic-field unit subgroup in the pole-unit theorem. Fix $h\ge1$. Let $K_0=K(\zeta_p)$ and let $\mathcal U=K_0(u_1^{1/p},u_2^{1/p},u_3^{1/p})$. The unit-plane proof in §3 of the cited pole-unit source gives
$$
 \operatorname{Gal}(\mathcal U/K_0)=
   \{(t_1,t_2,t_3)\in\mathbf F_p^3:t_1+t_2+t_3=0\}.
$$
In particular $(1,1,-2)$ is available. It can be prescribed while requiring a prime to split completely in $D=K(A[2P])$. Indeed $D/K$ is abelian with $K_0\subset D$, and $D\cap\mathcal U=K_0$. For the last assertion lift cyclotomic inversion in $\operatorname{Gal}(K_0/K)$: conjugation acts by minus one on the displayed plane as the radicands are in $K$. Its commutators exhaust that plane, so an abelian subextension over $K$ is contained in $K_0$. Chebotarev for the compositum now gives infinitely many rational primes $r$ outside the fixed bad set, with identity action on $D$ and all three cusp-unit Kummer symbols nonzero. The latter assertion is stable under conjugation; at an actual place it allows a simultaneous rescaling and permutation of the three coordinates without cancelling any one. In particular $r\equiv1\bmod 2P$ and at any root $w_r=-u_{\nu}$ the residual logarithm modulo $p$ is nonzero: a unit has a nontrivial $p$-Kummer symbol in $\mathbf F_r$ exactly when it is not a $p$-th power there.

Set $Z=p^{h+1}$. All three roots of the monic cubic $G_d(X,1)$ are simple and rational modulo the selected $r$. Lift any one to $\mathbf Z_r$, and require $X/Z$ to agree with it modulo $r^P$ and to disagree modulo $r^{P+1}$. Simultaneously impose $X\equiv1\bmod p^{h+1}$. There are infinitely many integer $X$ in these congruence classes, all prime to $Z$. They have $v_r(G_d(X,Z))=P$, so $v_p(2v_rG_d)=h$, and $t_\xi\equiv1\bmod p^{h+1}$. Moreover $G_d(X,Z)\equiv1\bmod p^{h+1}$, which is locally a $P$-th power in $\mathbf Q_p^\times$ by the logarithm and exponential on $1+p\mathbf Z_p$. At $r$ one may require that the unit $G_d/r^P$ be $1\bmod r$: the derivative is a unit at a simple root and $Z$ is a unit, so this is one choice of lift off that root modulo $r^{P+1}$. This makes the value locally a $P$-th power in $\mathbf Q_r$, and preserves its exact valuation. These are simultaneous local inputs for the alternative in §2. They do not assume that the resulting integer is a global perfect power, nor that its other prime divisors meet a prescribed pattern.

The pole-unit rows alone describe $t_\xi$ modulo the denominator primes. The extra test compares the two moments (7) at the inert original prime, one with the geometric weights of the actual $E$ and one from the principal generator itself. If the minimum on the pole side can cancel, or if the principal logarithm does not satisfy (2), the corresponding two-prime conclusion in this proof is unavailable. The integer shell (1) still applies whenever the weighted ray value is known to be nonzero with its stated valuation.


## Original quantities retained in the conclusion

The ordinary contact at **every** prime of $Q^*$ is verified in §1, including residue characteristic three; no selected finite set is silently deleted from either sum. Both moments in (7) use the same oriented principal factorization of $\xi$, the same original multiplicities $m_q$, and the same global torsion marking. The coefficients on the pole side are the genuine primitive coefficients of [the doubled character](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). Their local cusp values are selected by the actual reductions of the binary parameters; the product of all three fixed cubic units does not replace those selected values. The local classes in §3 show compatibility of the imposed congruences and local power conditions only. They do not assert the global binary-cubic perfect-power equation.

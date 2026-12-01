# The angular upper tame residues give the actual conductor-$q$ Kolyvagin derivative

**已证明。** 对同一条惰性 $q$ 边，数的驯惯性估值给完整范数，而未分歧 Frobenius 读取每一轨的仿射斜率。忘记新边后，起端最大的全部轨消失；终端最大的轨给出真正的 $\sum k\sigma^k$ 加权点。取输出的正共轭投影会恢复输入的负共轭属除子。起点选择、各轨常数、非水平标记和 $p'$ 部分都在原雅可比上核算。所得上层导出点的非零仍须给出独立证据。

Keep $q,p,D,C,L,P,y$, the upper curve $Y'$, the map $\pi_0$, the characters $\chi=\gamma\psi,\psi$, and all individual upper tame values of [the inert-edge result](R1082-auxiliary-inert-edge-two-component-symbols-and-divided-hecke-norm.md). Over $H_D$ the local $q$ index of the ring class group has order $n=q+1$: all units of $\mathcal O_{D,q}$ occur and the index for $\mathbf Z_q+q\mathcal O_{D,q}$ is $q+1$. Use the common marking field $H_{D,32p^3q}$ and fix one place above $q$. Its $q$ inertia subgroup over $D$ is cyclic of order $n$, and projects isomorphically to the inertia at the same upper edge with any of the weaker $2,p$ conductors on our points. This follows from the ring class idèle quotient and the same unit index at every such level. The uniformizer $q$ of $D_q$ gives a principal idèle class modulo these conductors, since it is rational and its away unit components lie in the local orders. Thus the residue field at this place of the common ring class field is $\mathbf F_{q^2}$. Adjoining $\mu_p$ preserves this residue field since $p\mid q+1$. Use the original cyclic $32$-subgroups on $X_0(32p^3q)$, already defined over the stated ring class fields. No full symplectic $32$ marking or $\mu_{32}$ is required. The signs and $3$-power character coefficients are formal scalars, using their chosen embedding in $\mathbf F_p$. Any auxiliary old $-55$ field needed for the two marked reference points is split at the inert ideal $(q)$ before adjoining the $q$ edge and likewise costs no extra residue degree.

Choose a generator $\sigma$ of this $q$ inertia group. Its local tame character is the primitive $\xi\in\mu_n(\mathbf F_{q^2})$ specified by $\sigma(\varpi)/\varpi\bmod w$ for a uniformizer $\varpi$ of the chosen ring class completion. Choose a lift $g$ of arithmetic residue Frobenius of that completion, fixing the common marking field and $\mu_p$. For each individual tame value $t$ define $b(t)\in\mathbf F_p$ by the action of $g$ on its $p$th root using a fixed primitive $\zeta\in\mu_p$. This is defined even when $t$ has nonzero valuation. If $u$ is a unit, then its $p$th root is unramified up to the choice of a root of unity and
$$
           \zeta^{b(u)}=\bar u^{(q^2-1)/p}.
$$
The coefficient $b(t)$ for nonunits can depend on the chosen lift $g$.

### The angular value on every true child

The individual endpoint function differences have coefficients in $H_D$ and $\sigma$ fixes their labels. The upper tame values along a full $q$ orbit are therefore $\sigma^kt$, $0\le k<n$. Their ratios with $t$ are units and have residues $\xi^{k\operatorname{ord}_w(t)}$, by the tame character and the trivial action of inertia on residues. Thus
$$
       b(\sigma^kt)=b(t)+k\,\varepsilon\,\operatorname{ord}_w(t)
             \quad\pmod p,\qquad
       \zeta^\varepsilon=\xi^{(q^2-1)/p}\ne1.                 \tag{1}
$$
Indeed $q-1$ is a $p$-unit and the $p$-part of the order of $\xi$ is exactly $p^j$. The same $\varepsilon$ works on every orbit of every actual nonzero individual tame value. The integer valuation is $n v_q$. It is $-1$ or $+1$ on the unique matching initial or terminal maximal summand of a horizontal lower path, respectively. At a nonmatching summand it is zero, including all nonhorizontal $2,p$ paths by the fixed characteristic-zero separation in the inert-edge proof. Equation (1) retains their possibly nonzero constant values.

These are simultaneous actual finite residue tests if desired. Choose a good rational $r$ with a place whose Frobenius agrees with $g$ on the finite common field of the marked coefficients and all their $p$th roots. Such primes exist by Chebotarev. They split in the undivided marking field and $\mu_p$. Then $\zeta^{b(t)}=\bar t^{(r-1)/p}$ at that single place for every original $t$, after omitting the finitely many nonunits at $r$. If ordinary old first-division test translations at $r$ are prescribed too, the three commutators of [the second-prime integral test](R1082-second-split-prime-unnormed-inert-edge-boundary-at-extra-digit.md) adjust them while fixing all these scalar actions and $T_pJ$. This angular test only uses $\mu_p$ and does not freeze the next cyclotomic layer. In particular the lift of $q^2$ Frobenius at the upper completion must be taken before adjoining any unramified extension of degree divisible by $p$.

### The derivative and its conjugation sign

For any fixed marked point $z$ on $Y$ with $D$ multiplication and conductor prime to $q$, its $q+1$ neighbors form the free orbit of this cyclic inertia. Choose one $y_z$ on $Y$ from this orbit, using the transported original flags, and put
$$
  D_q[z]=\sum_{k=0}^{n-1} k\,\big([\sigma^k y_z]-[\infty]\big)
                                 \quad\text{in }J(B)/p.
$$
Here $B$ can be the common cyclic marking field enlarged by $\mu_p$; all coefficient signs are formal. A change $y_z\mapsto\sigma^h y_z$ changes this element by minus $h$ times the full neighbor sum modulo $p$ because $p\mid n$. That sum is the actual $T_q([z]-[\infty])$, since $T_q[\infty]=n[\infty]$, and it vanishes modulo $p$ in $J(B)$. Indeed $T_q=p^{2j}R_q$ as an endomorphism. This proves independence separately for each starting point. It also gives $\sigma D_q[z]=D_q[z]$ modulo $p$. No field norm has been applied to a single value in (1).

This construction commutes with the prime-to-$q$ correspondences used here in the following precise sense. A finite correspondence applied to the chosen child acts on the transported cyclic $q$ subgroup by the prime-to-$q$ isogeny. It gives one child of each marked image of the parent, with the actual correspondence multiplicities. The cyclic $q$ inertia commutes with the correspondence defined on these objects. The resulting choices of children may differ from the choices made separately at the image parents, which do not affect $D_q$ by the preceding norm calculation. This applies to $S_{\mathbf Z}$ and $W_{p^3}$, keeping the original markings and each signed coefficient. For complex conjugation the relation in the generalized dihedral ring class field is $c\sigma c^{-1}=\sigma^{-1}$. Modulo $p$, replacing $k$ by $-k$ in a full orbit has the effect
$$
                       cD_q[z]=-D_q[cz].
                                                               \tag{2}
$$
The change of the first child is disposed of by the same full $T_q$ relation.

Now weight every upper point by $b(\partial_x\Theta')$ with its original character coefficients, push by $\pi_0$, and take its pointed Jacobian class (subtract $[\infty]$ per label). For a fiber with maximal initial end, all $n$ points push to the single parent $z$. Its constant sums to $n b(t)$, and its slope sums to $\varepsilon\operatorname{ord}_w(t)n(n-1)/2$. Both vanish modulo the odd prime $p$. For a fiber with maximal terminal end the $n$ points push to the full set of $q$ neighbors of its lower parent. Its constant gives $b(t)T_q([z]-[\infty])=0$ modulo $p$. Its slope gives $\varepsilon\operatorname{ord}_w(t)D_q[z]$. All the nonmatching terms are thereby discarded for their actual zero slope, with their whole constants already accounted for. The cusp terms vanish in the original weighted tame symbol. Using $B_0=\sum_z\chi(C)\gamma(a)\psi(L)^\delta y^{3\epsilon'}[z]$ from the inert-edge proof (the sign $\epsilon'$ labels the $p^3$ direction), we obtain exactly
$$
        \left[\pi_{0*}\sum_x b(\partial_x\Theta')([x]-[\infty])\right]
                                =\varepsilon D_q B_0
                                           \quad\text{in }J(B)/p.
                                                               \tag{3}
$$
The notation for subtracting the cusp means the lower pointed image of each geometric label; changing to degree-zero full orbit notation has the same effect.

In particular by (2) and the actual correspondence transport,
$$
 (1+c)e_+S_{\mathbf Z}\!
    \left[\pi_{0*}\sum_x b(\partial_x\Theta')([x]-[\infty])\right]
       = \varepsilon\,c_q\,D_q\!\left(S_{\mathbf Z}e_+D_*\right),
 \qquad c_q=\psi(C)\frac{y^3+y^{-3}}2\,
                      \big(\psi(L)-\psi(L)^{-1}\big).           \tag{4}
$$
Indeed $(1-c)e_+S_{\mathbf Z}B_0=c_q S_{\mathbf Z}e_+D_*$ on horizontal divisors. The factor $c_q$ is a $p$-unit because $y^3+y^{-3}=-1$ and $\psi(L)$ has odd order nine. Thus the actual angular residue test supplies the unnormalized first conductor-$q$ derivative of the **original signed horizontal packet**, with the positive conjugation on its output. The same identity holds after taking the original good primary projection.

One may further take its Kummer class over $B$ and the unramified good-place reads at $r$. Formula (4) is a calculation in the actual upper marked Mordell–Weil quotient. Invariance under $\sigma$ alone would not justify a unique class over a field with nonzero $J[p]$ invariants; no extra descent to such a field has been used. Neither the primitive angular scalar $\varepsilon$ nor the known reference readings proves that the right hand side of (4) is nonzero. For example evaluating the derivative on the residue field at the original ramified $q$ after passing to the field of its children makes every $\sigma^k y_z$ reduce to the same point, so the sum of its $k$ coefficients already vanishes modulo $p$.

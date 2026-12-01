# A second split prime reads the entire unnormed inert-edge boundary at its required extra digit

**已证明。** 固定原惰辅助素数 $q$，记 $j=v_p(q+1)$。可再取一个完全分裂的辅助素数 $r$，在同一剩余域中逐个读取上层每个实际驯符号值的 $q$ 处估值，精度为 $p^{j+1}$。同时可令原两个比较点的一级 Kummer 取值给出本原 Weil 配对。保留全部 $q+1$ 条边后，$j$ 位损失恰由这一次额外精度补足。同一 $r$ 的两个非常数 Kummer 类可出自真正特征零 Hecke 函数在特殊纤维的整次根。

Fix the study prime $p$ and the auxiliary inert $q$ of [the divided inert-edge norm](R1082-auxiliary-inert-edge-two-component-symbols-and-divided-hecke-norm.md). Put $a=j+1$ with $j=v_p(q+1)>0$. Continue to use $Y=X_0(32p^3)$, $Y'=X_0(32p^3q)$ and $J=\operatorname{Jac}Y$. Let $t_{x,A,B}$ be each individual nonzero tame value of the two endpoint differences at a horizontal support point of the upper symbol, before applying either a field norm or the original character coefficients. Include their conjugates. Cusps are omitted after their exact cancellation. Use the valuation at one chosen place of an actual common marking field, as follows.

### A single valuation functional and two independent point translations

One can use $B'=H_{D,32p^3 q}$ for all the upper marked points and tame values: at least one end is maximal, and the stabilizer of its cyclic subgroup is the unit group of the endpoint order (with conductor dividing $32p^3q$). The two extreme ends cannot both be maximal. Hence every individual tame value is a nonvanishing difference or its inverse. At our place over $q$, $B'$ has ramification degree exactly $q+1$: in the ring class quotient the local unit index contributed by the previously absent inert $q$ is $q+1$, both global unit groups being $\{\pm1\}$. The other local conductor factors cost no $q$-ramification. Also include the fixed signs, the character coefficient field, $\mu_{32}$, and $\mu_{p^a}$. Markings needed for the lower tester can be included as well: its $-55$ parents have horizontal $p$ paths, a prime-to-$p$ quarter translation and fixed prime-to-$2p$ good correspondences. They are defined in finite ring class extensions of conductor prime to $p,q$ for this purpose, with the quarter-translation field $\mathbf Q(i)$. Take $q$ outside the finite exceptional set of these fixed indices. These last fields are unramified at $q$. Call the resulting common finite Galois field $B$. At its chosen place $w\mid q$ use integer valuation $\operatorname{ord}_w=(q+1)v_q$.

Let $K_\times$ be the Galois extension of $B$ obtained by adjoining the $p^a$th roots of all individual tame values and their conjugates. Choose a compatible tame-inertia generator over $B_w$ at $q$. Its action on each indicated root is multiplication by $\zeta_a^{\,\operatorname{ord}_w(t)}$ for a common primitive $p^a$th root $\zeta_a$: units have unramified $p^a$th roots after an unramified extension, and the action on a uniformizer root gives the generator. This inertia fixes the full $p$-adic Tate module of $J$ and the division points of the two old marked points $P_5,P_-$, since the varieties have good reduction at $q$, the points are defined over the unramified old fields, and multiplication by $p$ is étale there. We take these actions in one common algebraic closure.

We verify that preserving this entire scalar action still permits independent first-division translations of $P_5,P_-$ while fixing the entire $T_pJ$. Over the old reference mod-$p$ torsion and sign field, the two translation modules are $V\chi_5,V\chi_{-7}$, with $V=X_0(32)[p]$. They are full and independent for large $p$ by the fixed two nontorsion points and their distinct inertia signs at $5,7$, as in [the original reference periods, after (1)](R1082-two-fixed-horizontal-cm-packets-detect-the-original-first-coefficient.md). Thus start with any element $x$ fixing the reference torsion and the signs, with prescribed translations.

There is an element $b$ of inertia at $p$ acting as $-1$ on $V$ and trivially on $B$ and on $\mu_{p^a}$. To check this in the actual finite compositum, take the prime-to-$p$ part of a lift of a generator of tame inertia and take its $(p^2-1)/2$ power (equivalently keep the primitive niveau-two tame parameter). The Gaussian supersingular $V$ has fundamental inertia characters $\omega_2,\omega_2^p$, hence both values are $-1$. At $p$, $D$ is split; the prime-to-$p$ inertia order at $p$ in its ring class field divides $p-1$. The other indicated $-55$ marking fields and the fixed signs are unramified at $p$. The prime-to-$p$ order of the cyclotomic inertia image divides $p-1$. These all become trivial. The construction may use a lift with the specified prime-to-$p$ behavior on this finite compositum; no property of its action on the full $T_pJ$ is needed.

For $d=5$ or $7$ choose $b_d$ in the inertia there acting negatively on precisely the corresponding old quadratic sign. Its action on $T_pJ$ and $V$ is trivial by good reduction. Take successive group commutators, using $[s,t]=sts^{-1}t^{-1}$,
$$
               [b,x],\qquad [b_d,[b,x]],\qquad [b,[b_d,[b,x]]].
$$
The first fixes $B$, since $b$ fixes the normal field $B$. The second still fixes $B$ and fixes $T_pJ$ because $b_d$ acts identically there. The last also fixes $K_\times$: on that extension both entries fix $B$ and its Kummer kernel is abelian. At the old point translations the three operations act respectively by $-2$, by $-2$ on the selected sign and zero on the other, and by $-2$. Each initial translation is in the full elementary module where this computation is exact. Thus the whole selected old first-division translation survives with an invertible multiplier, with zero on the other. The two choices of $d$ provide arbitrary independent $u,v\in V$ without changing the common marked scalar data or the entire Tate module.

By the homothety theorem applied to $J$ over the finite extension containing $K_\times$ and the first divisions of the old points, there is a homothety $z=1+p^s$ on $T_pJ$ fixing these finite fields, for arbitrarily large $s\ge a$. Combine it with the $q$-inertia prescription and the two old translations. Choose $u=v\ne0$. Chebotarev in a sufficiently deep finite quotient gives infinitely many good $r$, with an indicated place, such that
$$
 \begin{split}
 &r\text{ splits completely in }B,\qquad
       \kappa_{p^a}(t)(\mathrm{Fr}_r)=\zeta_a^{\operatorname{ord}_w(t)}
                 \quad\text{for every unnormed tame value},\\
 &\mathrm{Fr}_r=z\text{ on }J[p^b],\qquad
   \kappa_p(P_5)(\mathrm{Fr}_r)=u,\quad
   \kappa_p(P_-)(\mathrm{Fr}_r)=v.
 \end{split}                                                    \tag{1}
$$
Here $b$ may exceed $3s$ by any fixed index cost in the good Hecke order. In (1) the left Kummer action in the first line is on units after reduction at $r$; avoid their finitely many bad primes. The Frobenius class permits a place with the stated labeling, rather than an unspecified simultaneous conjugate. The involutive old ray used at $q$ has been retained independently. See [Bogomolov, §2, Theorem 3](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1843&what=fullteng) for the homothety input.

### Actual split-prime Hecke functions at precision $p^a$

Write $\ell_r(t)$ for the exponent of $\zeta_a$ in (1). The Weil multiplier implies $r\equiv z^2\bmod p^b$, so $v_p(r-1)=s$ and $J(\mathbf F_r)[p^\infty]=J[p^s]$. With $b$ as just specified the good Eichler–Shimura identity gives
$$
 T_r-2z=p^{3s}R_r\quad\text{in the integral good Hecke order}.
$$
Indeed its action on the full Tate lattice is zero modulo $p^b$ and the fixed saturation exponent of the rational Hecke span suffices, exactly as in the original inert-prime construction. Choose an actual integral good Hecke expression for $R_r$. Then $E_r=T_r-2z-p^{3s}R_r$ on divisors acts as zero on $J$. For each degree-zero marked divisor $C$ on $Y$, its lower $r$-rational specialization satisfies
$$
 \operatorname{div}\bar H_{r,C}=(r+1-2z)\bar C
                         -p^{3s}\operatorname{sp}_r(R_r C),
 \qquad  \operatorname{div}H_{r,C}=E_r C .                    \tag{2}
$$
Use a local scaling to make the vertical order zero; a rational function with the characteristic-zero divisor exists over its field of definition. On any rational special-fiber point the two graph branches of $T_r$ give the Frobenius point and $r$ copies of its inverse Frobenius point. Both are the original point because all the markings split at $r$. This proves (2) also when the marked reduction is ordinary.

Let $m=1\bmod p^s$ annihilate $J(\mathbf F_r)[p']$. The integral divisor $m\operatorname{div}\bar H_{r,C}/p^s$ is principal over $\mathbf F_r$. Indeed $(r+1-2z)\equiv p^{2s}\bmod p^{3s}$, so its class and the Hecke term vanish on the $p$-primary group after division by $p^s$; the prime-to-$p$ part is killed by $m$. Let $G_{r,C}$ have this divisor. Thus $G_{r,C}^{p^s}$ equals $\bar H_{r,C}^m$ up to a constant. Its own divisor is a multiple of $p^a$ and its geometric Kummer restriction is
$$
 \frac{\operatorname{div}G_{r,C}}{p^a}\ \longmapsto\
            m p^{s-a}[\bar C]
             =\kappa_{p^a}([\bar C])(\mathrm{Fr}_r)\in J[p^a].  \tag{3}
$$
The correction in (2) contributes a multiple of $p^{2s-a}$, which kills $J[p^s]$ since $s\ge a$. The last equality uses $F_r-1=p^s$ on a $p^a$-division of the $p$-primary point, as is ensured by the depth in (1). Constants in this Miller construction disappear upon cupping with the constant Kummer class of $t$. In particular this split ray uses its explicit $p^s$th special-fiber root. The integer $r+1$ is itself a $p$-unit on this ray.

### The one remaining digit in the whole marked readout

After applying the original integer character coefficients and their fixed embeddings, put
$$
       C(r)=(1-c)e_+ S_{\mathbf Z}\pi_{0*}
                        \sum_x\ell_r(\partial_x\Theta')[x]
                  \quad\bmod p^a.
$$
Use the geometric label involution before reducing. The coefficients at *every individual tame point* in (1) are its integral $q$ valuation $(q+1)v_q$. Hence the full preceding inert-edge norm, now with no rational denominator, gives
$$
        C(r)=c_q\,\big((q+1)+T_q\big)M\pmod {p^{j+1}}.         \tag{4}
$$
Here $c_q$ is the same $p$-unit and $M=S_{\mathbf Z}e_+D_*$. On point classes $T_q\in p^{2j}\mathbb T$ drops out at this precision because $j\ge1$. Thus all $q+1$ branches survive until *after* the integral identity, and the actual output of (4) is $p^j$ times a unit times $[M]$.

Take the $p^a$-Kummer of the marked $C_5=e e_+\beta_*D_5$ as first Weil argument, using an integral Hecke representative of $e$ modulo $p^a$ and the unit denominator $2$. Pair it with the $p^a$-Kummer of (4) as supplied by (3). The result lies in the subgroup $\mu_p$ and is
$$
   \Lambda_r^{\,\overline c_q\,(q+1)/p^j},\qquad
   \Lambda_r=e_p^J\big(\kappa_p(C_5)(F_r),\kappa_p(M)(F_r)\big)
            =(\Lambda_{0,r})^{\,4H'(0)} .
$$
The passage from $p^a$ to $p$ uses
$e_{p^a}(x,y)^{p^j}=e_p(p^j x,p^j y)$ with $a=j+1$. All individual factors can equivalently be evaluated by the proper-curve cup and trace with the actual Kummer input $t_{x,A,B}$ and the two classes (3). For the denominator, the old two-packet identities $NS=-\Pi^*\Pi_*$, $d_+^\vee C_5=-2[i]P_5$ and $d_+^\vee P=2P_-$ still give
$$
                   \Lambda_{0,r}=e_p^X([i]u,v)^{2/(p+1)}.
$$
This is primitive on the split ray by the actual choice $u=v\ne0$: since $p=3\bmod4$, $[i]u$ and $u$ are linearly independent. The original global residual relation on $P_D,P$ then gives the asserted exponent. This construction supplies one split residue field for both the unnormed upstairs numbers and the downstairs Jacobian data, with their entire $p^j$ cost. It does not assert $H'(0)\ne0$. In particular matching this split $r$ with the old local cup at $q$ would require independent control at the extra digit: $v_p(q^2-1)=j$, so $\mathbf F_{q^2}$ does not even contain $\mu_{p^{j+1}}$.

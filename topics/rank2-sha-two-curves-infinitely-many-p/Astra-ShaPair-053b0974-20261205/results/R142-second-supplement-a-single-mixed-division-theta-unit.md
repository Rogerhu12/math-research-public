# A single elliptic unit at a mixed division point for the first effective singular cofactor

Use the simultaneous R142 study primes $p=\varpi\bar\varpi$, the old labels $p_*,t_*=9p_*\in E[\delta]$ on $E=E_{137}$, and the actual $h=\lambda g_{-P,T}$, $C_Q$, $Z_Q=C_Q^8$ of R355–R356. Here $\delta=11-4i$. On the original angular side use the R136/R138 chart with the separable $E_1[\pi_Q]$ at the auxiliary place $\bar\pi_Q$; at the study place use either fixed embedding of the Gaussian coefficient field in $\mathbf Q_p$. We prove that a single fixed division ratio of the original degree-one theta supplies the marked Kummer target in an effective split-Cartan family with $p\mid N_Q$. All source weights will be kept in comparing the precision of the original angular row.

## Two marked translates of the old kernel

Fix complementary nonzero points $A\in E[\varpi]$ and $B\in E[\bar\varpi]$. Put
$$
 X_0=[p^{-1}\bmod137]p_*,\qquad Y_0=[p^{-1}\bmod137]t_*,
 \qquad X=X_0+A,\qquad Y=Y_0+B,\qquad \beta=\delta p .
$$
These are fixed algebraic points for the chosen $p$. Use the field
$$
 F=K(E[\delta],E[p],\mu_{p^2},\sqrt2,\sqrt{137}),\qquad K=\mathbf Q(i).
$$
For a good $Q$ split here write $j_2(v)$ for the exponent of $v^{(Q-1)/p^2}$ in a chosen $\zeta_{p^2}$, and $j_1$ for its reduction using $\zeta_p=\zeta_{p^2}^p$. Choose a nonzero $u\in\mathbf F_p$. There is a positive-density family of the R142 auxiliary primes, retaining the synchronizing congruence
$\bar\pi_Q\equiv\bar\varpi\bmod 2\delta(\bar\varpi-1)$, on which
$$
 C=\bar\pi_Q|_{E[p^2]}=\operatorname{diag}(1+pu,(1+pu)^{-1}),\qquad
 \tau=(\bar\pi_Q-1)/(2\delta)=p e,\qquad [e]P=X,\quad[e]T=Y                \tag{1}
$$
in the auxiliary fibre. The coordinates of $C$ are ordered by the chosen study embedding. Its determinant is one, so that $p^2\mid Q-1$ and $N_Q=Q+1-a_Q=0\bmod p^2$. In particular $e$ is a unit at both primes above $p$.

Indeed the synchronized abelian ray and finite old markings have degree prime to $p$ as in the preceding R142 supplement. Impose the split-Cartan residues by its two local inertia directions. The two genuine Kummer translation coordinates of $P$ and $T$ modulo $p$ can be assigned independently over these data. This follows from the full-translation argument of R112 and the full-depth Kummer proof in the 6f31 session, *Full-depth independent Kummer and singular cofactor*, §§1–3 (proof blob c409ee3587863a03a0c11f8d4daeacd9c179e2a8). For clarity, over $K(E[p])$ the translations of the two independent points fill $E[p]^2$. The Cartan lift to $p^2$ cannot impose a quotient of these translations: conjugation by the Cartan scalar $-I$ is $-1$ on them and trivial on the abelian lift. Adding the synchronized prime-to-$p$ old extension preserves their range. At $Q$, for any $p$-division lift $\widetilde P$ of $P$, the Frobenius translation $(\mathrm{Fr}_Q-1)\widetilde P=[2\delta e]P$, with the identical formula for $T$. Since $p[e]P=p_*$, the difference $[e]P-X_0$ belongs to $E[p]$, and multiplication by $2\delta$ on it is an isomorphism. Thus the prescribed translations $2\delta A,2\delta B$ are exactly the final two equalities of (1). Chebotarev gives the assertion with compatible primes of the fixed fields. Every individual prime in this family splits $F$.

Let $d_p(X,Y)$ be the leading coefficient at $O$ in
$\operatorname{Nm}_{[p]} g_{-X,Y}$ on the Néron curve $E$, and set
$$
 D_{A,B}=c_* d_p(X,Y)^{137}=\operatorname{Nm}_{[\beta]}g_{-X,Y}\in F^\times,
 \qquad c_*=\operatorname{Nm}_{[\delta]}g_{-p_*,t_*}.                       \tag{2}
$$
The second norm in (2) is a constant as a function of the target point. All indicated nonzero marks and their sums stay distinct at the good primes used below. On the family (1),
$$
             C_Q=D_{A,B}\qquad\text{in }\mathbf F_Q^\times/
                                         (\mathbf F_Q^\times)^{p^2}.         \tag{3}
$$
In fact, writing $L(e)$ for the leading coefficient of $\operatorname{Nm}_{[e]}h$, the tower $[\tau]=[p][e]$ gives the literal auxiliary scalar $L(\tau)=L(e)^{p^2}d_p(X,Y)$. The further old norm is $C_Q=c_*L(\tau)^{137}$. Thus the potentially varying $L(e)$ disappears in (3) with its full exponent. This argument uses the degree $p^2$ of the endomorphism $[p]$.

For nonvanishing on the marked side, take the oriented filtration and the row $r$ and column $s$ of R116's Frobenius-cofactor formula, with the last Kummer column given by $P$ and the dual row given by $2T$. Then its exact identity gives
$$
 \frac{j_2(C_Q)}p
   =\frac18\,\bar r\operatorname{diag}(u,-u)\bar s\ne0\quad\bmod p.          \tag{4}
$$
Here $\bar s=2\delta A$, and $\bar r$ is the nonzero Weil covector corresponding, with the fixed R116 sign, to $4\delta B$. The cofactor is $N_Qz+r\operatorname{adj}(1-C)s$ modulo $p^2$, and $\operatorname{adj}(1-C)/p=\operatorname{diag}(u,-u)$ modulo $p$. The column and the point defining the covector lie on complementary lines and the Weil pairing is perfect between them. No inverse of $N_Q$ is taken.

## Descent to one original theta division ratio

Use the twist $\iota:E\longrightarrow E_1$, $x_1=x_E/137$, $y_1=y_E/137^{3/2}$, and the unique odd-kernel lifts to the doubled R85 frame. For every Gaussian $\gamma$ use the original rational ratio
$$
 B_\gamma(z)=\frac{U(\gamma z)}{U(z)^{\mathrm N\gamma}},
 \qquad U(0)=1.
$$
In the formulas which follow a torsion argument designates its indicated lift. Put $Z=\iota(X-Y)$ and $n=\mathrm N\beta=137p^2$. We have
$$
                    D_{A,B}=B_\beta(Z)^{-1}\quad\text{in }F^\times/F^{\times p^2}.
                                                                            \tag{5}
$$
To fix the scale, for $V,W,V+W$ nonzero in $H=E[\beta]$ and $\Sigma_E'(0)=1$ put $W_{\beta,E}(z)=\Sigma_E(\beta z)/\Sigma_E(z)^n$. This is elliptic for the odd $\beta$: the zero divisor is $H$, its group sum is zero by pairing $S,-S$, and the square-lattice sigma multipliers cancel (equivalently the odd Gaussian action preserves the sigma semicharacter). Then
$$
 \operatorname{Nm}_{[\beta]}g_{V,W}
  =\frac{\ell_E(V)\ell_E(W)}{\ell_E(V+W)},\qquad
                 \ell_E(V)=\frac{D_\omega W_{\beta,E}(-V)}{\beta}.           \tag{6}
$$
For generic marks $v,w$, the leading scalar of their norm is
$W_{\beta,E}(-v)W_{\beta,E}(-w)/W_{\beta,E}(-v-w)$ by the monic sigma formula. Set $v=V+t a$, $w=W+t b$ in invariant local coordinates, with $ab(a+b)\ne0$. This scalar has leading term $-t ab/(a+b)$ times the ratio of the three derivatives. The remaining function $g_{\beta v,\beta w}$ at a generic target has leading term $-(a+b)/(\beta t ab)$ by the same monic formula. Their product gives (6), independently of the path. This also covers the odd kernel without a branch or leading-sign ambiguity.

The twist changes $\ell_E(V)$ to $(\sqrt{137})^n\ell_1(\iota V)$ because $\iota^*\omega_1=\sqrt{137}\omega_E$. On the original doubled $E_1$ frame, $s=\Sigma/U$ is an elliptic function with $Ds(0)=1$, and $W_{\beta,1}(z)=s(\beta z)B_\beta(z)/s(z)^n$. The odd lift of $-V$ is killed by $\beta$ already on the doubled curve, so
$$
                \ell_1(\iota V)=s(-\iota V)^{-n} B_\beta(-\iota V).
$$
The twist and $s$ factors in (6) are genuine $p^2$-th powers in $F$. For $V=-X,W=Y$, the points $-\iota V$ and $-\iota W$ each have at most one of the two $p$-primary Gaussian directions. Choose a Gaussian $\gamma\equiv1$ modulo their individual annihilator and modulo $4$, such that $\mathrm N\gamma\not\equiv1\bmod p$; take the other $p$ component different from one by CRT. For any such point $U_0$, commutation of the two rational division ratios gives
$$
        B_\beta(U_0)^{\mathrm N\gamma-1}=B_\gamma(U_0)^n.                   \tag{7}
$$
Indeed $\gamma U_0=U_0$ and $\beta U_0=0$. All these values are units at odd good places, since the zero divisor of $U$ lies above nonzero two-torsion, the arguments have odd order, and $B_\gamma(0)=1$ fixes the vertical normalization. The exponent on the left of (7) is invertible modulo $p^2$ in the two pure cases. Applying (6) leaves precisely the mixed term in (5).

There is a fixed element $E_{A,B}\in F^\times$ such that
$$
 E_{A,B}^{\,p}=B_\beta(Z),\qquad
             \frac{j_2(C_Q)}p=-j_1(E_{A,B})\ne0
                       \quad\text{on the family (1)}.                        \tag{8}
$$
This root has a rational division-ratio construction. For $\gamma=1+4\delta p$, put $d=(\mathrm N\gamma-1)/p=88+2192p$, prime to all sufficiently large $p$. By (7) the number $\zeta=B_\beta(Z)^d/B_\gamma(Z)^{137p}$ lies in $\mu_p$. Choose $\xi\in\mu_{p^2}$ with $\xi^p=\zeta$, and integers $c,k$ with $cd+kp=1$. Then take $E_{A,B}=(\xi B_\gamma(Z)^{137})^c B_\beta(Z)^k$. All choices change the root only by $\mu_p$, which consists of $p$-th powers in $F$. Equation (8) follows from (3)–(5). The mixed term is therefore a $p$-th power whose fixed first root has a nontrivial Kummer character. A single old point and one of the $p$ axes could not have supplied this character in (5).

## The Kummer field of the mixed theta value

In fact
$$
              F(E_{A,B}^{1/p})=F(E[p^2]).                                   \tag{9}
$$
This is the degree-$p$ lift in the split Cartan with determinant one. To prove it, write $\chi_E:G_F\to\mathbf F_p$ for the Kummer character of the element in (8), and $u:G_F\to\mathbf F_p$ for the first diagonal entry of $(C-1)/p$ on $E[p^2]$. Both are homomorphisms: $F$ contains $E[p]$ and $\mu_{p^2}$, and CM diagonalizes the action on both axes. The other diagonal entry is $-u$. Write $s_P,s_T:G_F\to E[p]$ for the two Kummer translations of the fixed points. These are homomorphisms as well. We first claim that
$$
           \chi_E\big|_{\ker(u,s_P,s_T)}=0 .
$$
Fix one $u_0\ne0$ and an element $g_0$ in the nonempty Frobenius conditions (1). The original marked and abelian synchronizing conditions beyond $F(E[p^2],P/p,T/p)$ factor through a fixed finite extension of degree prime to $p$ over $F$, as in the first paragraph. For any $\sigma$ in the displayed kernel raise it to the degree of a normal extension specifying those extra conditions; this degree may be taken prime to $p$ using the actual old Galois group and abelian ray. Then $g_0\sigma^d$ has the same Cartan, both Kummer translations and the same old constraints as $g_0$. Apply Chebotarev in a common finite normal closure over $K$, including the Kummer root in (8), and select primes above the degree-one primes realizing the respective elements. The value of $\chi_E$ is the same at the two elements by (4), (8): the right side is the fixed contraction of the two prescribed nonzero coordinates and $u_0$. Hence $d\,\chi_E(\sigma)=0$, proving the claim. In particular $\chi_E$ is an $\mathbf F_p$-linear functional of the tuple $(u,s_P,s_T)$ on its image.

There is an element $\sigma_0\in G_K$ acting by $-1$ on both old $E[\delta]$ and $E[p]$, fixing $\sqrt2,\sqrt{137},\mu_{p^2}$. For example prescribe an E1-primary Gaussian Frobenius generator congruent to $-1$ at both primes above $137$ and at both primes above $p^2$, and $1\bmod8$. Its norm is a square modulo $137$ so the given twist has the same action, and the primes in this ray give the prescribed element. It preserves $F$ and acts on $Z$ by $-1$, including on its old component. The ratio $B_\beta$ is even. Thus $\sigma_0 E_{A,B}/E_{A,B}$ belongs to $\mu_p\subset F^{\times p}$ and $\chi_E$ is invariant under this conjugation; the coefficient $\mu_p$ is fixed. The conjugation acts as $-1$ on both Kummer translations because $P,T$ are fixed over $K$, and it fixes the Cartan coordinate. On the tuple image the idempotents $(1\pm\sigma_0)/2$ therefore separate the Cartan coordinate from the translations. The invariant functional $\chi_E$ must be a scalar multiple of $u$. This scalar is nonzero by (4), (8). Because the kernel of $u$ on $G_F$ is the kernel of its action on $E[p^2]$, this proves (9). The statement concerns the concrete root of the mixed original division ratio, with the old and two-adic fields kept.

The exact division identity also determines the old character of this mixed symbol:
$$
       B_{\delta p}(Z+s)=B_p(\delta Z)\,B_\delta(Z+s)^{p^2}
                       \qquad(s\in E_1[\delta]).                             \tag{9a}
$$
It holds on the common odd lifts since $\delta s=0$ there. In particular all these values have the same class modulo $F^{\times p^2}$, and $\delta Z=\iota(\delta(A-B))$ has no old component. The mixed Kummer input can therefore be represented already by $B_p(\iota(\delta(A-B)))$. Its $p$-th root can be formed over $K(E_1[p],\mu_{p^2})$ by the same commuting argument (7) with $\beta=p$ and $\gamma=1+4p$; the argument $\iota(\delta(A-B))$ is a geometric point of $E_1[p]$ and is therefore rational over its full division field. For any two old shifts the ratio in (9a) is an explicit $p^2$-th power. Thus the nontrivial multiplicative old Legendre projection of these Kummer classes vanishes. The original angular row below uses the signed additive projection of R136; equality with its value cannot be inferred just by applying the multiplicative old projector to (8).

## The same precision on the original angular row

The relative Weil reading of $M_{Q,j_1}$ in the preceding supplement can in this family use the fixed monic function $g_{-X,Y}$ before the $p$-norm. Indeed in characteristic zero
$$
           \operatorname{Nm}_{[p]}g_{-X,Y}=d_p(X,Y)g_{-p_*,t_*}.
$$
In the auxiliary fibre the pulled-back marked function is literally as in (3). In the study fibre, decompose $P,T$ into the $r$-torsion lifts of their reductions and their formal components as in that supplement. Synchronization gives $\tau P_{\rm et}=p_*$ and $\tau T_{\rm et}=t_*$. Here $\tau$ is divisible by $p$ in $\mathbf Z[i]$, so the two formal differences in $\tau P,\tau T$ are in $\widehat E(p^2\mathbf Z_p)$. Thus the monic part of $\operatorname{Nm}_{[\tau]}h$ is also $g_{-p_*,t_*}$ modulo $p^2$. At this study place the endomorphism $[p]$ is finite flat. The comparison uses the norm, its pushed-forward integral divisor, and its monic factor: the generic special fibre of the smooth curve has nonzero norm for a unit there, so its scalar has zero vertical valuation. At the disjoint arguments $T_0+I+E_1[\pi_Q]$ all logarithmic derivatives in the target are integral. This reasoning does not divide any individual summand by the nonunit $p$ in the study fibre.

Finally the full R132 Euler factor has exactly one study digit here. In the R138 orientation on $A_Q=E_1[\pi_Q]$ let $M_{Q,j}=\sum_{t\in A_Q^\times}j(t)P_{137,\rm ar}(t)$. The actual formula is
$$
 H_{i_Q}(x)=-\frac{s_Q}{\pi_Q}\sum_tP_{137,\rm ar}(t)U_{\rm ar}(\delta_0xt).
$$
The source mass is zero and the complete unit reference mass is $\pi_Q-1$ on this opposite chart, by R132 after interchanging the roots. In the full unit sum $j(x)=j(\delta_0xt)-j(t)-j(\delta_0)$, followed by division by four for the fourth-root orbits. Consequently
$$
        \sum_x j(x)H_{i_Q}(x)
              =\frac{s_Q(\pi_Q-1)}{4\pi_Q}M_{Q,j}.
$$
Under (1), at the declared study embedding $\bar\pi_Q=1+pu$ and $\pi_Q=(1+pu)^{-1}$ modulo $p^2$. The real moment vanishes on this original plus packet, and the imaginary-coordinate product is the literal $\mathcal B_{Q,\Im}$ of R129. With $i_p$ the value of $i$ at the same study place this yields
$$
          \frac{j_2(\mathcal B_{Q,\Im})}{p}
                    =-\frac{s_Q u}{4i_p}\, M_{Q,j_1}\pmod p .               \tag{10}
$$
The chart of R132(2) itself uses the other kernel, $\bar\pi_Q$ and the inverse slope; (10) is the chart in which the original single-moment comparison above was made. Equations (8)–(10) identify the marked target's actual first nonzero digit and the source's actual remaining digit at the same auxiliary primes. The subsequent registered private R363, *The integral angular comparison on the singular Cartan fibres* (research 73d911ee1f86d059496e4a923e2c9adf6c1bc079, canonical c6213d7e822947aaef58aa9cfe0d02ca891a5c02), extends the same compatible scalar $c_p$ to this family at every depth. Its actual point-level Shapiro cochain fixes the singular local primitive without dividing by $N_Q$. Applying its $j_2(\mathcal B_{Q,\Im})=c_p s_Q j_2(Z_Q)$ and $Z_Q=C_Q^8$ to (8) and (10) gives the exact original additive reading
$$
 M_{Q,j_1}=32i_p c_p u^{-1}j_1(E_{A,B})\pmod p .
$$
Thus the comparison on this window is now available with the actual scalar. The nonzero geometric character alone does not prove $c_p\ne0$, or that its reduction is a unit. R129's whole-primary implication still shows that a nonzero original angular digit at any depth suffices for finiteness. The preceding norm and old-character calculations remain independent of this subsequent comparison.

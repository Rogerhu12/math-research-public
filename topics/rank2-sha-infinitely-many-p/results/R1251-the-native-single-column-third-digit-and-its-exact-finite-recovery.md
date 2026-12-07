# R1251 — One native weight-p column detects whole-primary finiteness at its third digit

Fix a sufficiently large good prime \(p\equiv5\pmod{222}\), put \(q=p^2\), and keep the original two curves \(E_j:y^2=x^3+37^j\), \(j=1,3\). In the fixed ordered \(37\)-quotient put
\[
 d^6=37,\quad d>0,\qquad
 M=m\lambda=7+9d+4d^2+d^4,\quad \tau=\lambda^6,
 \qquad
 \pi_i\!\left(\sum_{s=0}^5b_s d^s\right)=b_i d^i.
\]
The quantities \(m,\lambda\) and the odd Laurent polynomial \(P_k^-\) are those of the [complete original six-mark recurrence](../notes/2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md), with its [exact radical marking](../notes/2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md). The letter \(M\) in this result is the displayed weight-one form; when needed \(M_0=q-1\) denotes the tame group order.

The following is an unconditional sufficient criterion for the **whole usual** primary group:
\[
 T_p^-=m^pP_p^-(\lambda)
       ={4\over3}M^p\bigl(1+pL_p(\tau^{-1})\bigr),
 \qquad
 \pi_j(T_p^-)\in p^2\mathcal O,
 \tag{A}
\]
\[
 \boxed{\quad
 \pi_j(T_p^-)\not\equiv0\pmod{p^3}
 \ \Longrightarrow\
 |\Sha(E_j/\mathbf Q)[p^\infty]|<\infty,\qquad j=1,3.
 \quad}
 \tag{B}
\]
Here the polynomial \(L_p\) means the actual marked Bell polynomial in the exact identity (A). The characteristic-zero factor \(M^p\) is retained. All statements use the complete \(36\)-line original trace, with no chosen replacement character or isolated point substituted for it.

There is also an exact finite reconstruction at every precision \(k\ge2\): the Fourier coefficients of the **same target form** \(X_1=m^pP_p^-(\lambda)\), at
\[
 1\le n\le6p+4,\qquad p\nmid n,
\]
taken modulo \(p^k\), determine both original projections
\(\pi_1X_1,\pi_3X_1\bmod p^k\). Their divisor formula is given in (10) below. For (B), \(k=3\) suffices; it includes the second divided Fermat digit when needed.

The global input is the original unit's divisibility in the **full** unit lattice proved in [R1250](R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md). The second digit in (A) is automatic, and the apparently surviving correction to (B) is exactly the already vanishing original coefficient \(h_{p+1}\). Both statements are proved here. No infinitude of the primes satisfying (B) is claimed.

## The two tame coefficients in the same fixed field

Use $u={}_{(5)}z_{\mathfrak f p}$, $\mathfrak f=2\sqrt{-3}\,(37)$, the original Kato unit. Under the two coefficient embeddings the CRT idempotent weights on the primitive marked arguments $T_b+[t]P$ are, up to a fixed scalar unit, $w_j(b)t^{-1}$ and $w_j(b)^{-1}t^{-p}$, respectively. Here $t\in\mu_{q-1}$, $T_b$ is the original primitive $\mathfrak f$-point, and $P$ is a primitive point of $E[p]$. Indeed the CM character on a principal residue $(b,t)$ is $\epsilon_j(b)t$ and $w_j=\epsilon_j^{-1}$. The simultaneous $\mu_6$ ambiguity of the generator cancels in these weights. The CRT change from the primitive $\mathfrak f p$-generator rescales the old marking by the inverse of $p\bmod\mathfrak f$ and changes the primitive $P$ by a unit; these give a tame phase, absorbable in the old scalar and the choice of $P$. The angular projectors divide by prime-to-$p$ orders only. The two old phases can be chosen mutually conjugate.

Let $Y$ be the strict Lubin–Tate parameter on $E_0$ with $[-p]Y=Y^q-pY$ and differential normalized to have leading coefficient $1$. Choose $\varpi=Y(P)$, so $\varpi^{q-1}=p$. For each mark consider the logarithm of the normalized unit germ $f_T(Y)/f_T(0)$ for the actual $(5)$-smoothing. Its logarithmic derivative is integral because the divisor of the smoothing is disjoint from the primitive marks and $Y$ is an integral parameter. Sum with the original $w_j$ or $w_j^{-1}$ and denote the resulting derivative by $\sum_{n\ge0} b^\pm_n Y^n$. The sign $+$ refers to $w_j$ and $-$ to $w_j^{-1}$; the common inversion convention for the Kato theta changes both by the same sign. The constants $\log f_T(0)$ disappear in either nontrivial $t$-projection.

The angular $a$ projection of the logarithm divided by $\varpi^a$ is
$$
                 \sum_{i\ge0}{p^i b_{a+i(q-1)-1}\over a+i(q-1)}
                         \qquad (a=1,p).                            \tag{2}
$$
In this normalization the projected local logarithm lattice is contained in $p^{-1}\mathcal O$ at each place. Indeed for a principal unit $1+v$ the valuation of its logarithm is at least $\min_{h\ge0}(p^h/(q-1)-h)=-1+1/(q-1)$, and the $a$-isotypic exponents are $a\bmod(q-1)$. The tame projector preserves this bound. For a single scalar coefficient embedding the bound is attained at each of $a=1,p$ by the appropriate projection of $\log(1+\varpi)$, from its term of degree $q$ or $p$, respectively. For divisibility below only the containment is required; it is not a claim of independent simultaneous saturation for the two embeddings.

If $\Sha(E_{37^j}/\mathbf Q)[p^\infty]$ is infinite, the cited global theorem gives $e_{\xi_j}u\in p^3 V_0^{\xi_j}$ and the conjugate containment as well. In (2) both normalized values therefore belong to $p^2\mathcal O$. For $i\ge2$, $a=1$ or $p$, one has $v_p(a+i(q-1))\le i-2$. For $i=2,3$ this follows by reduction modulo $p$; for $4\le i<p$ it is again immediate except an index $i\equiv a\bmod p$, which is absent. For $i\ge p$ use $a+i(q-1)<p^{i-1}$. Thus the only two terms surviving modulo $p^2$ are $i=0,1$, with their indicated possible negative valuation. In particular
$$
 b^+_{q-1}+p b^+_0\equiv0\pmod {p^3},\qquad
 b^-_{p-1}-p^2 b^-_{q+p-2}\equiv0\pmod {p^3}.                     \tag{3}
$$
In the second congruence $(q+p-1)^{-1}\equiv-1\bmod p$ was used. All $b_n^\pm$ are integral. The exact fixed centre has $b^+_0=0$ on both rank-two lines. We check below which of the earlier divisibilities hold automatically on these two curves.

For the marked horizontal uniformizing coordinate $z=\int\eta$, the formal logarithm satisfies
$$
 z(Y)=Y+cY^q+O(Y^{2q-1}),\qquad
                    c=-1/[p(1-p^{q-1})].
$$
Teichmüller covariance gives the exponents, and comparison in $z(Y^q-pY)=-p z(Y)$ gives $c$. If $B^\pm_n=[z^n]\partial_z\sum w_j^{\pm1}\log f_T(z)$, exact substitution into the differential gives
$$
 b_0^+=B_0^+,\quad b_{q-1}^+=B_{q-1}^++qcB_0^+,\quad
 b^-_{p-1}=B^-_{p-1},\quad
 b^-_{q+p-2}=B^-_{q+p-2}+(q+p-1)cB^-_{p-1}.                       \tag{4}
$$
The whole last sum is integral; the two terms need not be separately integral.

For odd $k\equiv1\bmod6$ define $T_k^+=m^kP_k^-(\lambda^{-1})$ and for odd $k\equiv5\bmod6$ define $T_k^-=m^kP_k^-(\lambda)$. The superscript on $P_k$ denotes odd parity in $\lambda$. All these are in the same sextic field: the exponents $s$ of $\lambda$ in the selected Laurent polynomial satisfy $s\equiv k\bmod6$, so the individual terms become $M^k\tau^{(s-k)/6}$. The actual fixed-frame horizontal coefficient, in the relevant slot, is
$$
 B_{k-1}^\pm=
   -54\,\varepsilon_j^\pm\,{25+5^k\over(k-1)!}\,
                \pi_{\mp j\bmod6}(T_k^\pm),                          \tag{5}
$$
up to the single common inversion sign for the theta. The old phases have absolute value one and do not affect the divisibility. Here (5) is for the old weighted sum with all the $36$ genuinely noneigen lines; the common tame idempotent denominator and CRT normalization in (2) may likewise be removed as units.

To verify (5), $\partial_z\log f_T$ for the $(5)$-theta is $25\zeta^*(T+z)-5\zeta^*(5T+5z)$ up to that sign, by the divisor formula for the division sigma quotient. Summation eliminates any linear quasiperiod term. Multiplication by $5$ fixes every old dyadic mark, swaps $R$ with $-R$, and fixes the $37$-slope. Its finite character value is $-1$, giving $25+5^k$ after $k-1$ further derivatives. Norm distribution of the completed zeta on each differential-normalized $37$-quotient sends the fully summed differential on the line upstairs to that downstairs; the removed zero point gives the same source contribution for every line and vanishes in the nontrivial $37$-character. On the quotient the original dyadic weights are $s\omega^i$ and $s\omega^{-i}$, respectively. From $D\log y=2\zeta^*(2\,\cdot)-4\zeta^*$, the doubling contribution dies against the old dyadic weight sum. Consequently the six zeta derivatives give $-6/4$ times $m^kP_k(\lambda^{-1})$ or $m^kP_k(\lambda)$. The true marked three-isogeny pairs $m'=-m,\lambda'=-\lambda$, so summing the two lines takes odd parity in both cases. The remaining rotations fix the resulting term; all $36$ lines then give $36$ times their normalized original Kummer projection. This proves the factor $-54$. For $k=1$, $T_1^+=-(4/3)M$, reproducing $72(25+5)\varepsilon_j^+\pi_{-j}M$, including the nonzero [rank-zero normalization](../notes/2026-12-07-the-exact-rank-zero-central-value-from-the-same-ordered-thirty-seven-isogenies.md). On each unramified completion, arithmetic Frobenius sends $d$ to $-r/d$, where $r^3=37$ in $\mathbf Q_p$, since $d\,\sigma(d)\in\mathbf Q_p$ has cube $-37$. Thus after applying $\sigma$ the $\pi_j$ and $\pi_{-j}$ outputs of (5) do have the same Kummer marking, with factor $(-r)^j/37$ on the increasing basis. The normalized local $\varpi$ and coefficient embedding must still be kept in comparisons of (2).

## The automatic second digit

Write $G^\pm(z)=\sum_T w_j(T)^{\pm1}\zeta^*(T+z)$ in its holomorphic expansion at $O$ (the total weight is zero), before $(5)$-smoothing. Put $g_n^\pm=[Y^n]G^\pm(P(Y))\,dz/dY$ and $M_0=q-1$. The following stronger cancellation holds on each of the original curves:
$$
                    g^+_{M_0}\equiv g^-_{p-1}\equiv0\pmod {p^2}.
                                                                    \tag{6}
$$
First $G^+(O)=0$ is precisely the full original mass zero. On our ray $p\equiv5\bmod222$, put $n=-p$. The completed-zeta distribution first gives $\sum_{A\in E[p]}G^+(P+A)=n\sum_T w_j(T)\zeta^*(nP+nT)=n w_j(n)^{-1}G^+([n]P)$. Here $n\bmod6=1$ fixes the old dyadic and ternary marks and, at $37$, it acts by the rational scalar $-5\bmod37$ which fixes each slope. Thus $w_j(n)=1$ and $P=O$ gives zero because $G^+(O)=0$. This is the **weighted full trace**: it does not presume $[-p]T=T$ individually at the $37$-marks. Removing $A=O$ subtracts zero. If $a_n=[Y^n]G^+(P(Y))$, the integral coefficients and $\varpi^{M_0}=p$ therefore give $a_{M_0}=-p a_{2M_0}-p^2a_{3M_0}-\cdots$. The original [rank-two first-layer result](R1231-two-original-inert-directions-and-one-lower-native-coefficient.md) gives $a_{2M_0}\equiv h_{2,j}=0\bmod p$. The full mass has zero constant, so $g^+_{M_0}=a_{M_0}$ by (4).

For the second congruence, $G^\pm\eta=-\tfrac14\sum_T w_j(T)^{\pm1}\,d\log y(P+T)$ exactly: the $[2]$ term in the duplication identity dies on each complete old dyadic fibre. These translated $y$ have integral normalized unit germs at $O$. For any such unit $h(Y)=h(0)\prod_{n\ge1}(1-A_nY^n)^{-1}$ over unramified integers, its logarithmic derivative coefficient at $Y^{k-1}$ is $\sum_{n\mid k} n A_n^{k/n}$. In particular its $k=p^2$ coefficient equals the unramified Frobenius of the $k=p$ coefficient modulo $p^2$. This follows termwise from $A_1^{p^2}\equiv\sigma(A_1^p)\bmod p^2$ and $p A_p^p\equiv p\sigma A_p\bmod p^2$. Summing gives $g^+_{M_0}\equiv\sigma g^-_{p-1}\bmod p^2$ since $\sigma(w_j^{-1})=w_j$ in this residue characteristic. Explicitly the summation pairs $B_{p^2}(T_b)$ with $\sigma B_p(T_b)=B_p(\sigma T_b)$ for each fixed index $b$, where $B_k(T_b)$ is the ghost of $y(P(Y)+T_b)/y(T_b)$. The strict isomorphism on the rational short model is Frobenius-equivariant by uniqueness for the rational series of $[-p]$ with tangent one. Therefore $\sum_b w_j(b)\sigma B_p(T_b)=\sigma(\sum_b w_j(b)^{-1}B_p(T_b))$ exactly; no argument is declared fixed. If one instead reindexes by $\sigma T_1=T_\alpha$ and $\sigma T_b=T_{\alpha\bar b}$, this is $w_j(\alpha)\sum_b w_j(b)^{-1}B_p(T_b)$, since $w_j(\bar b)=w_j(b)^{-1}$. The latter follows from $w_j(b\bar b)=1$ (the rational norm is $1\bmod3$, its $37$-slope is diagonal, and its dyadic component is trivial). Our formulas keep the semilinear $\sigma$ and hence have common factor exactly one. The same identity at $k=p$ gives $g^-_{p-1}\equiv\sigma g^+_0$ modulo $p$. These are statements in the actual chosen unramified coefficient algebra and allow both the marked arguments and their coefficients to move under $\sigma$.

Thus (5), $k=p$, implies that $\pi_j T_p^-$ is divisible by $p^2$ already. The full Bell expression $T_p^-=(4/3)M^p(1+pL_p(\tau^{-1}))$ is essential here. In particular the two $j$-projections of $\Phi(M)((p-\widehat\Phi)\log_p M/p+L_p(\tau^{-1}))$ vanish modulo $p$ after the true degree-six specialization: the fixed-unit and genuine polynomial contributions cancel. The horizontal projection divided by only $p$ cannot detect whole-primary finiteness on either of these curves.

## The surviving correction also has weight p

Use the original fixed strict parameter, $C_p$ and $S=S_p$ from the [fixed supersingular primitive](../notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md) and the [low Kronecker calculation](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Put $e_T^+=-w_j(T)$, $a_T=\mathcal E_1^*(T)$, $r_T(z)=\zeta(z-T)-\zeta(z)+\zeta(T)$. Let $E_2^+(z)=\sum_T e_T^+ F_{-T,2}(z)$ with the reduced Kronecker theta normalization of that calculation. Then, with the bare source and in the chosen unramified residue algebra,
$$
           (g^-_{q+p-2})^{1/p}=-C_p\,\overline{[z^p]E_2^+(z)}.
                                                                    \tag{7}
$$
The coefficient on the right is integral on the rank-two pair.

In fact $C(G^-\eta)=G^+\eta$ exactly in characteristic $p$ by the above sums of logarithmic differentials and their weights. This handles the potential holomorphic term at the first step. For $C(SG^-\eta)/C_p$, the only new possible pole is at $O$, before Cartier of order at most $p-4$ since the $\mu_6$-type of $G^-$ starts at degree four. Its possible residue is a multiple of $g^-_{p-1}\bmod p$, already zero. At the other poles $S(T)=C_p a_T^p$ gives residues $e_T^+ a_T$. These sum to zero by the mass identity. Thus $C(SG^-\eta)/C_p=\sum e_T^+ a_T r_T\eta$: the pullback character of both sides under $\mu_6$ is trivial, excluding an added holomorphic multiple of $\eta$. The same fixed zeta addition identity and mass zero give $G^+=\sum e_T^+r_T$.

Take the residue of $Y^{-q-p+1}G^-\eta$ and apply Cartier to $YG^-\eta$. With $Z=(S-Y)^{1/p}/C_p$ this gives
$$
 (g^-_{q+p-2})^{1/p}/C_p=[Y^p]\left(\sum e_T^+a_T r_T-ZG^+\right)
$$
in the strict parameter, whose invariant differential reduces to $dY$. At the indices required here, $Z$ agrees with $\zeta(z)-[z^p]\zeta(z)\,z^p$ up to a multiple of $z^p$, by $dZ=-(x+C_p^{-1}Y^{p-1})dY$, its prescribed leading pole and its $\mu_6$-type. The potentially nonintegral coefficient $[z^p]\zeta(z)$ and the unspecified term both multiply the exactly zero constant of $G^+$. All lower positive coefficients of $\zeta$ in use are integral and $z(Y)=Y+O(Y^q)$. Finally $F_{-T,2}=((\zeta-a_T+r_T)^2-x(z-T))/2$ and $r_T^2=x(z)+x(z-T)+x(T)$ give $E_2^+=\zeta G^+-\sum e_T^+a_T r_T$. Here $\sum e_T^+a_T=0$ is the full original mass, and $\sum e_T^+$, $\sum e_T^+a_T^2$, $\sum e_T^+x(T)$ vanish by their nontrivial unit types. This proves (7), including its sign and integrality.

Use the central source derivation in the [ordered-chart formula (4)](../notes/2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md) and put
$$
 V_p^+=\frac{m^{p+2}}{9\cdot37}\,
                   \mathcal B_p\!\left(P_p^+(\lambda^{-1})\right).
$$
Here $P_p^+$ is the **even** part in $\lambda$. Its use before differentiating is forced because the one genuine Serre derivative reverses parity. The output has odd $\lambda$ type and belongs to the same sextic field after substitution $e=E\lambda^3$. The shifted theta expansion with powers $z^p v^1$ gives
$$
 [z^p] E_2^+(z)={1\over p!}\,\mathscr S\!\left(D^{p-1}G_t^+(O)\right)_0
        =-\frac{54\varepsilon_j^+}{p!}\pi_{-j}(V_p^+).
$$
For the first equality use the two-slot expansion as in [R1235, (1), (7)](R1235-two-integral-invariant-operators-on-one-fixed-deformation.md): for a $z^a v^1$ coefficient the horizontal shifted lattice has weight $a$, one modular derivative and denominator $a!$. The sign before the normalized shifted modular form is minus for odd $a$, and that modular form is $-D^{a-1}G_t^+(O)$ by the zeta addition identity. At the original equianharmonic centre the almost holomorphic derivative equals the holomorphic Serre derivative. The second equality follows from the same old-line traces as (5), this time taking their derivative before central evaluation. In particular $\pi_{-j}(V_p^+)/p!$ is integral; the statement concerns the **projected** quantity.

For the smoothing, $b^-_{p-1}=(25+5^p)g^-_{p-1}$. Modulo $p$, $b^-_{q+p-2}=30g^-_{q+p-2}$. Indeed the bare differential is acted on by $25+[5]^*$ and $[5]Y=5Y+c_5Y^q+O(Y^{2q-1})$ with $c_5$ integral. At this coefficient the only lower contribution is $(q+p-1)5^{p-1}c_5g^-_{p-1}$, zero modulo $p$. Combining (3), (5), (6) and (7), and cancelling the common units, proves the necessary condition
$$
 \boxed{\qquad
 \Sha(E_{37^j}/\mathbf Q)[p^\infty]\ \text{infinite}
 \quad\Longrightarrow\quad
 \frac{\pi_j(T_p^-)}{p^2(p-1)!}
       + C_p^p\,\sigma\!\left(\frac{\pi_{-j}(V_p^+)}{p!}\right)
             =0\pmod p .\qquad}                                    \tag{8}
$$
The first term is integral by (6), the second by (7). The factor $\sigma$ on the entire reduced marked value, including the Kummer component, is essential: $\sigma(d)=-r/d$ as above and $\sigma(\varepsilon_j^+)=\varepsilon_j^-$. In deriving (8), $(25+5^p)/30=1\bmod p$ is only used **after** the first term is known divisible by $p^2$. This is the genuine remaining three-digit condition on one scalar embedding of the tame unit. A stronger simultaneous lattice condition on both embeddings can give an additional test; its proof is separate. The remaining shifted term can in fact be evaluated exactly on this original pair, as follows.

## The second Serre reading vanishes by the other original low coefficient

In characteristic $p$ let $\mathcal L^\pm=G^\pm\eta$. The two logarithmic differential identities above give $C(\mathcal L^+)=\mathcal L^-$ as well as $C(\mathcal L^-)=\mathcal L^+$. With $M_0=q-1$ and $h_\ell=[Y^{\ell M_0}]G^+$, carry out one Cartier on the **fixed** original coordinate:
$$
 h_{p+1}^{1/p}=\operatorname{Res}_O Y^{-(p+1)p} C(Y^p\mathcal L^+)
     =\operatorname{Res}_O Y^{-q-p+1}\mathcal L^-
     =\bar g^-_{q+p-2}.
$$
Here $\eta=dY$ in characteristic $p$. Here the full completed-zeta sum $G^+$ has exactly the R1231 nonconstant rational part $-6\sum_{T/\mu_6}w_j(T)y_Tx_T^2/(x^3-x_T^3)$ and its missing mass is zero. Both coefficient lines use the same strict coordinate on $E_0$ and, after switching $w_j$ and $w_j^{-1}$ by Cartier, no change of twist or alternative formal parameter is made. The first equality follows by applying Cartier to $Y^{-(p+1)(q-1)-1}=Y^{-(p+1)q}Y^p$ and taking the residue. By R1231 the left side is zero on each of the rank-two curves. Therefore the second term in (8) is zero on this original pair, including its marked Frobenius. In particular a **single horizontal third digit** is sufficient:
$$
 \boxed{\quad \pi_j(T_p^-)\not\equiv0\bmod p^3
       \quad\Longrightarrow\quad |\Sha(E_{37^j}/\mathbf Q)[p^\infty]|<\infty ,
       \qquad j=1,3 .\quad}                                         \tag{9}
$$
The lower divisibility $\pi_j(T_p^-)\in p^2$ holds unconditionally by (6). The source in (9) is exactly $T_p^-=(4/3)M^p(1+pL_p(\tau^{-1}))$, with the actual marked Bell polynomial. Thus (9) reads the third digit of the whole source, including the characteristic-zero $M^p$. It is equivalent to failure of the second scalar congruence in (3) on these rank-two curves. The first scalar and the simultaneous local lattice may impose further constraints. Infinitely many failures of (9)'s necessary divisibility have not been proved.

## Exact recovery of this projected horizontal column to every depth

Write $A=E_{p-1}$, $C=12\mathscr S A\bmod p$, and use the level $\mathcal G=\Gamma(2)\cap\Gamma_1(3)$, its width-six cusp and $M=m\lambda$ from the [signed divisors on the ordered target](../notes/2026-12-07-the-first-fermat-quotients-determine-both-original-third-coefficient-readings.md). All forms below have integral lifts in their tame level algebra. For every $k\ge2$ the positive Fourier coefficients of the target form $X_1=m^p P_p^-(\lambda)$ at $1\le n\le6p+4$, $p\nmid n$, taken modulo $p^k$, determine both true projections $\pi_1 X_1,\pi_3 X_1\bmod p^k$ at the actual $37$-quotients. The required exact coefficients, in the earlier notation, are only
$$
 [Q^n]X_1={2\over3}\sum_{ab=n}L(a,b)\big(b^{p-1}-z a^{p-1}\big),
 \quad Q=q_{\mathrm{Tate}}^{1/6},\quad z=-\delta^{1-p}.             \tag{10}
$$
For (9) take $k=3$, so both digits of each divided Fermat power may be needed. No condition is imposed on the omitted Fourier coefficients or on the constant. This finite reconstruction concerns the target form before applying the original isogenies.

Here is the integral precision argument. Write $\Theta f=A\mathscr Sf+w f\mathscr S A$ on a reduced weight-$w$ modular form: its Fourier operator is $\theta=q_{\mathrm{Tate}}\,d/dq_{\mathrm{Tate}}$, of weight $w+p+1$. Suppose an integral form $f$ of weight $p$ in the same dyadic type has its indicated unit coefficients divisible by $p^2$. First $\Theta\bar f=0$ by the weight-$2p+1$ degree bound at this cusp, so $\bar f=c M^p$. This theta-kernel calculation uses the true three-element weight-one basis as in the signed-divisor note: division by $M^p$ leaves a function with zero differential, its $p$th root is holomorphic as a weight-one form, and the original rotation selects $M$.

Since $\mathscr S\bar f=0$, $J=(\mathscr S f)/p$ is an integral modular form of weight $p+2$. The Serre derivative in this formula acts in characteristic zero before division. In Fourier series,
$$
 \theta f/p=J+(E_2/12)f .
$$
The $\theta$ derivative of this series vanishes modulo $p$ through $Q^{6p+4}$. Indeed each unit coefficient of $f$ in that window was zero modulo $p^2$, and multiplication of a $p$-multiple coefficient by $(n/6)^2/p$ is zero modulo $p$. Homogenizing the resulting reduced Fourier identity gives, through the same order,
$$
                     12 A\Theta\bar J=-cM^p\Theta C .
$$
Both sides have weight $3p+2$, so the old Hodge degree two and the width-six cusp imply equality everywhere. Accordingly $\theta f/p\bmod p$ has *all* its nonzero exponents divisible by $p$. At the positive $p$-multiple index $pn$, its coefficient is $(n/6)[Q^{pn}]\bar f=c(n/6)[Q^n]M^p_{\rm coeff}$, where the last notation means the $p$th power of the coefficient $[Q^n]M$. The constant of $\theta f/p$ is zero. This determines the complete Fourier series as $c(\theta M)^p$. Multiplication by powers of $A$ and $q$-expansion now give the global same-weight identity
$$
       12 A^{p+2}\bar J
           =c\big(12(\Theta M)^p-A^{p+1}CM^p\big).
$$
On the supersingular actual $37$-target used in the signed-divisor note, $A=0$ and $\Theta M=M\mathscr S A\ne0$. Thus $c=0$. In particular $f$ was itself divisible by $p$. Repeating the argument for $f/p$ while the unit coefficients have precision at least two gives, from input precision $k$, divisibility of $f$ by $p^{k-1}$. The final one-digit theta-kernel statement then gives $f\bmod p^k=p^{k-1}c' M^p$ with the last factor interpreted modulo $p$. Its two original projections vanish modulo $p^k$ since the odd part of $\bar M^p$ is $9d^p$ in the $d^5$ direction. This proves the recovery claim at all depths without lifting the omitted coefficients arbitrarily.


## Scope of the finite reconstruction

The reconstruction assertion determines the two original evaluations from the finite Fourier data. It does not reverse an evaluation condition into vanishing of those Fourier coefficients. Only finitely many marked \(37\)-targets are evaluated, whereas the weight-\(p\) space grows with \(p\). The genuine divisor-sum formula for this particular Eisenstein source must therefore be used in any proposed reverse implication.

The characteristic-\(p\) residue computation reducing \(h_{p+1}\) to \(g^-_{q+p-2}\), the global-unit digit bound, and the all-precision modular-form reconstruction have been checked separately. In particular the two global modular identities in the final proof have respective weights \(3p+2\) and \(p^2+2p\); the first uses the full width-six cusp bound \(6p+4\), and the second is evaluated at the actual supersingular target with \(M\,\mathscr SA\ne0\). The last remaining ambiguity is \(p^{k-1}cM^p\), whose odd part has only the \(d^5\) coordinate on this precise progression. It is therefore killed by **both** original \(j=1,3\) projections.

A proof that (B) succeeds for infinitely many different study primes, or an alternative proof meeting the topic's whole-primary completion criterion, remains required.

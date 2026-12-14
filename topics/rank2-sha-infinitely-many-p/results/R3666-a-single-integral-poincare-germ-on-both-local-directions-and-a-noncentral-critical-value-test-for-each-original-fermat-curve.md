# R3666 — A single integral Poincaré germ on both local directions and a noncentral critical-value test for each original Fermat curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-integral-poincare-germ-on-both-local-directions-and-a-noncentral-critical-value-test-for-each-original-fermat-curve.md)。以下保留全部证明正文。

# A single integral Poincaré germ on both local directions and a noncentral critical-value test for each original Fermat curve

Let $K=\mathbf Q(\omega)$, $O=\mathbf Z[\omega]$, and fix $q=19$ or $37$. Let $\nu$ mark the original rational Fermat cubic of Mordell–Weil rank two, and $\eta=\nu^{-1}$ its rank-zero companion. Put $M=3q$. These are the primitive old tests, with the other passive prime restored. Let $p$ be sufficiently large and inert in $K$. We compare the complete first wild table at conductor $p^2$, including its mixed characters, with two signed one-variable main conjectures at the original curve.

There is one integral formal function $B$ of two variables at the CM identity, constructed below from fixed old Poincaré sections and the full tame projector. An explicit coefficient of $B$ is
$$
 A_{q,p}=
 \frac{C_{\nu;2p,2}C_{\eta;0,0}-C_{\nu;p,1}C_{\eta;p,1}}
 {C_{\eta;0,0}^2}.                                                     \tag{1}
$$
Here each $C$ is a classical Eisenstein–Kronecker number on the original lattice. The two numerator terms in (1) use off-center critical values. If $A_{q,p}$ is a $p$-unit, the entire usual $\Sha(F_q/\mathbf Q)[p^\infty]$ is finite. A second sufficient test is a first wild mixed character with original/reference value of valuation $2/(p-1)$ suffices. Both tests apply without a signed two-variable main conjecture. We prove the integral specialization and the requisite two different signed one-variable bounds. A unit in (1) for infinitely many $p$ is still needed for the horizontal problem.

The [two independent first-layer characters](../notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) already use the cyclotomic and anticyclotomic signed bounds together for the curves $y^2=x^3+37^j$, obtaining restrictions on their one-variable strict-coordinate coefficients. Here the two fixed Fermat rows use a two-variable integral Poincaré average, which identifies the entire mixed table and isolates (1) at the critical positions $(2p,2)$ and $(p,1)$. The use of both signed bounds has that earlier priority.

## The two positions of the old marking

Fix the CM curve of conductor $27$ with a rational algebraic invariant differential, lattice $\Gamma=\Omega O$, and $A=\operatorname{area}(\Gamma)/\pi$. Use the reduced Kronecker function $\Theta(z,w)$ and the pairing $\langle z,w\rangle=\exp((z\bar w-w\bar z)/A)$. Set $R_a=a\Omega/M$ and let $c_\alpha(a)=\overline{\epsilon(a)\alpha((a))}$ on the units of $O/M$, extended by zero, with $D((a))=\epsilon(a)a$ the conductor-$27$ Grössencharacter. Write
$$
 G_\alpha(z,w)=\sum_{a\bmod M}c_\alpha(a)e^{-w\bar R_a/A}\Theta(z+R_a,w)
              =\sum_{i,j\ge0} C_{\alpha;i,j} z^i w^j.                 \tag{2}
$$
The pole at $w=0$ has residue $\sum c_\alpha=0$, and the $z$-poles avoid the CM identity. The coefficients in the indicated algebraic differential are algebraic, and explicitly
$$
 C_{\alpha;i,j}=\frac{(-1)^{i+j}}{j!A^j}
            \sum_{a\bmod M} c_\alpha(a)e^*_{j,i+1}(R_a,0).
                                                                         \tag{3}
$$
Use [Bannai–Kobayashi, Theorems 1.13, 1.17 and 2.9](https://arxiv.org/pdf/math/0610163). The lattice sum after continuation is proportional to the old-marked sum of $\bar\lambda^{\,j}/\lambda^{i+1}$. When $i+j$ is a multiple of six, the finite character in the corresponding positive weight is fixed and the holomorphic or conjugate Hecke infinity exponent has absolute value $i+j+1$. For example $(2p,2),(p+1,p+1),(2,2p)$ belong to the one weight-$2p+4$ CM form, in its three critical positions $2p+1,p+2,3$ in the $\bar\lambda$ convention. Also $C_{\nu;0,0}=0$ and $C_{\eta;0,0}\ne0$ by the respective old central values. The latter is a fixed algebraic number.

Both primitive rows satisfy
$$
              G_\alpha(z,w)=G_\alpha(w/M,Mz),\qquad
                C_{\alpha;i,j}=M^{i-j}C_{\alpha;j,i}.                 \tag{4}
$$
For details put $\widehat c(t)=M^{-2}\sum_a c(a)\langle-\Omega a,R_t\rangle$. Then $G_c(z,w)=M G_{\widehat c}(w/M,Mz)$. To check this identity at a pole $z=-R_a$, apply the symmetry of $\Theta$ followed by its translation by $-\Omega a$ in the first argument. The residue on the right is $e^{-w\bar R_a/A}\sum_t\widehat c(t)\langle\Omega a,R_t\rangle$, as required by Fourier inversion. Both sides have the same automorphy in $z$ by the reduced theta transformation. For generic $w$ their difference is a holomorphic section of a nontrivial degree-zero line and is zero. Meromorphic continuation gives the identity.

The alternating Fourier transform normalized by $M^{-1}$ is an involution. Primitivity and $\overline{c(t)}=c(\bar t)$ give $M\widehat c(t)=e(c)c(t)$ on all residues: on the units change the variable by $\bar t^{-1}$; on nonunits use a unit in the kernel of the lower conductor with nontrivial character. Thus $e(c)=\pm1$. It is $+1$ for the $\eta$ row by its nonzero constant. The two rows give the same sign. The factor at $3$ is common; at split $q$ the two multiplicative characters of a row in $\mathbf F_q^\times\times\mathbf F_q^\times$ are $\lambda,\lambda^{-1}$, interchanged on changing rows. The alternating form paired against a rational unit has arguments $t,-t$ in the two factors. The product of these Gauss sums is invariant on interchanging $\lambda,\lambda^{-1}$, by the substitution $x\mapsto-x$ in both factors. The CRT scales at both local factors are rational units, with the same character on the two rows. This proves (4).

## Integral section, tame action and specialization

Work over the completion of a fixed unramified old coefficient ring at $p$, enlarged by the unramified quadratic field if necessary. All integrality assertions are away from a fixed finite old set. On $E\times E^\vee$ take the normalized Poincaré line $\mathcal P$, identify $E^\vee$ using the polarization, and use its rigidifications on the axes. Its algebraic Kronecker section, including its invariant differential factor, has at most simple poles along the two axes with standard residue. The construction and its isogeny comparisons hold for elliptic schemes over a base; see [Sprang, Definition 3.1 and §3.3](https://doi.org/10.1017/fms.2019.29).

First consider $(Z,W)\mapsto(Z+R_a,[M]W)$. The line after this pullback is canonically identified with $(1,[M])^*\mathcal P$: the translation factor is trivialized by the rigidification at $[M]R_a=0$. Analytically the resulting section is $e^{-Mw\bar R_a/A}\Theta(z+R_a,Mw)$ in the common reduced frame. Near the formal identity there is no pole from $Z=-R_a$. The $W=0$ residue in the common rigidification is $1/M$ for every $a$, so the sum extends integrally across the divisor. This uses the integral algebraic section, the old torsion of order invertible on the base, and the common rigidification, not an integrality assertion about a single reduced-theta Taylor series. Precomposition in $W$ by the formal automorphism $[M]^{-1}$ now gives an integral section of $\mathcal P$ on the full formal product, with reduced characteristic-zero expression (2).

Write $\Delta=\mu_{p^2-1}\subset O_p^\times$. Its action on the formal product is $(Z,W)\mapsto([\delta]Z,[\bar\delta^{-1}]W)$. It acts integrally on the same rigidified formal line. Here is one proof that also fixes the frame in characteristic zero. For $a,b\in O$ the rigidified isogeny comparison gives an integral isomorphism
$$
                  (a,b)^*\mathcal P \simeq(\bar b a,1)^*\mathcal P.
$$
In the reduced frames on the universal cover it is the identity: the cross Hermitian forms on both sides are the same, the semicharacters agree, and the rigidifications fix the scalar. Choose one formal integral unit frame $e$ of $\mathcal P$. Its comparison with the reduced characteristic-zero frame is an invertible formal series over the local fraction field, after adjoining fixed algebraic old coefficients if necessary. This last algebraicity can also be seen by using the algebraic Kronecker section times the two local parameters divided by the addition parameter as a rational formal frame. The elliptic formal logarithm and the corresponding reduced theta frame have algebraic expansions for this CM differential. At $j=0$ the reduced one-variable theta is the normalized Weierstrass sigma function in the algebraic differential, since the weight-two linear correction vanishes by the order-three automorphism.

In the frame $e$, the multiplier of the displayed isomorphism is the quotient of this one fixed formal change of frame evaluated at $(az,bw)$ and $(\bar b az,w)$ in logarithmic coordinates. Take $a\to\delta$, $b\to\bar\delta^{-1}$ through $O$. Coefficient by coefficient the quotient and its inverse converge over the local fraction field, as the arguments and every finite jet converge. The coefficients of all the approximating isomorphisms in integral parameters are integral, so both limits are integral. They identify the limiting pullback with $\mathcal P$. Composition agrees in the reduced frame, proving the group law. This argument supplies the whole formal action even at a supersingular place. At a formal torsion point the integral approximants and their multipliers converge as well, by truncation on a smaller closed disc.

Take normalized tame averages of the sections $G_\alpha$ using this action. The average of $G_\eta$ at the origin is the fixed $C_{\eta;0,0}$ in the common rigidification; normalize the reduced and the integral frames to coincide there. Thus this section is a unit frame on the entire formal bidisc for every sufficiently large $p$. Denote the ratio of the two averaged sections by $B$. It is an integral formal function. Its reduced logarithmic expression is exactly
$$
 B(z,w)=
 \frac{\sum_{i-pj\equiv0\ (p^2-1)} C_{\nu;i,j}z^i w^j}
      {\sum_{i-pj\equiv0\ (p^2-1)} C_{\eta;i,j}z^i w^j}
             =\sum B_{i,j}z^i w^j.                                     \tag{5}
$$
The fraction field expression alone would not imply regularity at formal torsion points. The interchange $(z,w)\mapsto(w/M,Mz)$ conjugates the tame action by $\delta\mapsto\bar\delta^{-1}$. Hence $B_{i,j}=M^{i-j}B_{j,i}$.

To identify the complete table, let $P=\Omega/p$, $P_2=\Omega/p^2$, and $s\in(O/p)^\times$. Use $[s]P$ for its second coordinate and
$$
 \chi_s(\tilde u(1+px))=e_p(xP,[s]P),
$$
where $\tilde u$ is the Teichmüller lift modulo $p^2$. All primitive characters trivial on the tame deck occur once. For the fixed period normalization the value $B(P,[s]P)$ is the primitive old quotient
$$
                \frac{L_{Mp}(\overline{D\nu}\chi_s,1)}
                     {L_{Mp}(\overline{D\eta}\chi_s,1)}.                \tag{6}
$$
The normalization by an old period on each row, when used, changes (6) by a fixed $p$-unit. The denominator is nonzero throughout this mixed table.

For a verification work with CM representatives $a_u=\tilde u$, $b_u\equiv\overline{\tilde u}^{-1}\bmod p^2$, with $M\mid b_u$, and use any fixed representative of $s$. At $\tilde u P_2+R_h$, Fourier transformation over the full $p$-torsion gives $pK_1(\tilde uP+pR_h,sb_u P,1)$, with pairing orientation as in the [cyclic isogeny norm](../notes/2026-12-14-one-poincare-section-and-one-cyclic-isogeny-norm-for-the-entire-first-wild-rubin-orbit-of-a-fixed-rank-two-fermat-curve.md). The $pR_h$ mark is merely a relabeling by the same nonzero scalar character on the two rows. Pass to the flat second-variable frame $H(z,w)=e^{-w\bar z/A}\Theta(z,w)$. The phase from the old shift is one by $M\mid b_u$, and the remaining phase is independent of $u$: the determinant of the two integral representatives $sb_u,a_u$ equals the determinant of $s,1$ modulo $p^2$, since $b_u\bar a_u\equiv1\bmod p^2$. The phase can be nontrivial for a mixed character; it cancels before taking the quotient. In the flat frame the comparison from $(a_u,b_u)$ to $(\bar b_u a_u,1)$ is still the identity, since $b_u w\overline{a_u z}=w\overline{\bar b_ua_u z}$. A change from $\bar b_ua_u P$ to $P$ by a period leaves the periodic first coordinate of that frame unchanged. These calculations hold for all integral approximants close enough to the specified tame elements. In particular they compute the exact integral tame average at $(P,[s]P)$. Finally the lattice variables $\lambda\equiv Mv\bmod p^2$, $\lambda\equiv p^2h\bmod M$ combine as in the cited norm. The extra $\chi_s(M)^{-1}$ is common also for the mixed characters. This proves (6) with its complete old projection.

## What the first two homogeneous terms measure

Use the Lubin–Tate coordinate $T$ with $\pi=-p$ and $[\pi](T)=\pi T+T^{p^2}$. Such a change from the parameter with the fixed algebraic differential is strict and integral: $[\pi]$ on the special fiber is the square of the $p$-Frobenius of the curve of trace zero, hence the original multiplication series is itself in the Lubin–Tate class for $\pi$. Compare [Ito, §4](https://doi.org/10.1017/S0027763000021164). In this coordinate $[\delta]T=\delta T$ by the Lubin–Tate uniqueness. Its logarithm is $T+O(T^{p^2})$, by comparing degrees below $p^2$ in the logarithm equation. Consequently the coefficients in (5) for $i+j<p^2$ are the actual integral coefficients in $(T,U)$, since $B$ is integral there. We use logarithms to compare finite jets only. The division point itself is evaluated in $(T,U)$, where $t=T(P)$ has $t^{p^2-1}=p$ and $T([s]P)=[s]_{\rm Teich}\,t$.

Below total degree $p^2-1$, a retained pair is precisely
$$
 (i,j)=(c+pe,e+pc),\qquad c,e\ge0,\qquad d=c+e\le p-2 .
$$
Indeed multiplication by $p$ cyclically interchanges the two base-$p$ digits modulo $p^2-1$. The total degree is $d(p+1)$. With bars denoting reduction in the fixed unramified coefficient field, define
$$
 Q_d(X,Y)=\sum_{c+e=d}\overline{B_{c+pe,e+pc}} X^e Y^c .
$$
Each $Q_d$ is symmetric by (4), since $M^{i-j}\equiv1\bmod p$ on the retained exponents. $Q_0=0$. For $s\ne0$ the first $d<p-1$ with $Q_d(s,s^p)\ne0$ gives exactly $(p-1)v_p B(P,[s]P)=d$. If there is no such $d$, the latter quantity is at least $p-1$. Distinct degrees in this range give distinct valuations modulo one. A vanishing residue costs a full extra power of $p$ because the Teichmüller representative and all coefficients are in the unramified ring. The remaining integral series starts in total degree $p^2-1$ and has valuation at least one on this orbit.

There are two distinct arithmetic axes in this same table. If $s\in\mathbf F_p^\times$, the character kills rational wild units, and (6) reads the polynomially normalized first anticyclotomic Rubin specialization, up to a $p$-unit. Its valuation is at least $r_p/(p-1)$ with $r_p$ the usual $p^\infty$-Selmer corank of the original rational curve. This follows from signed anticyclotomic control and interpolation as in the [full supersingular disc comparison, (8)–(9)](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md). Restoring the omitted passive prime changes the valuation by zero. Its two unramified local Euler factors at a first wild character reduce to their fixed nonzero characteristic-zero untwisted factors apart from finitely many $p$, since $\chi_s\equiv1$ at the prime over $p$.

If $s^p=-s$, the pairing against $s$ is a nonzero multiple of $\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(x)$. Hence $\chi_s$ comes from the norm and a primitive even Dirichlet character of conductor $p^2$, of order $p$. Here (6) reads the ratio of the two $+$ cyclotomic values; the Gauss sum, the signed local polynomial, and its sign in the primitive interpolation cancel. The Néron period ratio for the two fixed cubic twists is algebraic and a $p$-unit outside finitely many primes. The rank-zero plus function has constant term $(p-1)L(F_\eta,1)/\Omega_\eta$, a unit for large $p$. The usual base Selmer group restricts into the $+$-Selmer invariants with finite kernel: rational local points belong to the positive norm subgroup, and $F_\nu[p]$ has no fixed vector in the cyclotomic $\mathbf Z_p$-tower since the residual supersingular tame inertia already acts without invariants. The cyclotomic main conjecture therefore puts $T^{r_p}$ in the plus function as a factor, by localizing its dual Selmer module at $(T)$ and comparing the length with the dimension of its quotient by $T$. It follows that this second axis also has $v_p B(P,[s]P)\ge r_p/(p-1)$. These are specifically the order-$p$ and trivial-character formulas (10), (12), the main theorem 7.3 and the base control of Lemma 8.3 in [Pollack–Rubin](https://math.bu.edu/people/rpollack/Papers/Main_conjecture_for_CM_elliptic_curves_at_ss_primes.pdf).

The unconditional $r_p\ge2$ forces $Q_1=0$, since a symmetric linear form is a multiple of $X+Y$ and the first axis is $(s,s)$. Thus all mixed rows have valuation at least $2/(p-1)$. In particular the actual off-center critical coefficient $C_{\nu;p,1}$ belongs to $p\mathcal O_p$, by the coefficient of $(p,1)$ in (5). If the usual primary group is infinite, the signed parity theorem for the fixed even-sign rational rank-two Fermat curve gives $r_p\ge4$, as in the cited Rubin comparison. In fact the following quadratic step only needs $r_p\ge3$, which already follows from positive excess corank without invoking parity.

Write $Q_2=A(X^2+Y^2)+DXY$. At $(s,s)$ the quadratic test is $2A+D$; at $(s,-s)$ it is $2A-D$. If $r_p\ge3$, both vanish, so $A=D=0$ for odd $p$. In particular every first mixed value then has valuation at least $3/(p-1)$. The coefficient $A=\overline{B_{2p,2}}$ is the reduction of exactly (1): in the quotient (5) the only lower contribution to $(2p,2)$ is the sum of two copies of $(p,1)$. This proves the finiteness criteria in the introduction with no parity input. More precisely the first mixed valuation test holds for at least one $s$ if and only if $Q_2\ne0$, and in that case even one of the two arithmetic axes has exactly the same minimal valuation. The units in (1) form a sufficient subset of that test. If $r_p\ge4$, a remaining possible cubic is necessarily a multiple of $(X+Y)(X-Y)^2$. The trace-zero constraint in odd degree holds automatically by symmetry; it gives no additional cubic equation.

The source of (1) differs from a high-weight central specialization on the anticyclotomic axis. It uses the uncoupled endpoint $(2p,2)$ and a correction from weight $p+3$. The fixed rank-zero row gives an integral denominator for the complete two-variable average and the two usual Selmer restrictions give the simultaneous vanishing implication. Neither the individual reduced-theta coefficients at arbitrary bidegree nor a density assertion for the nonzero residues in (1) follows from these comparisons.

# R1265: Complete cyclic traces, normal residue classes, and the two native symbols on the semistable modular model

**Status.** The statements below are proved for the original complete units on the fixed pair \(E_{\pm506}\), at every sufficiently large good inert prime. The normal orders are \(r_0=2,3\), respectively. No claim of infinitely many successful study primes is made here. In particular, independence as modular functions, a non-normalizer full basis, and a nonzero transverse coefficient are not the canonical CM evaluation required by the original usual Selmer problem.

This result records five independently checked arguments, with their full proofs. The original conductor, all old torsion labels, rigidification, and both external coefficient embeddings are retained. Throughout, \(\omega\) in a character expression is the physical CM tame character; a Hodge section denoted by the same traditional letter is local to its stated subsection. The symbols \(r\) and \(r_0\) in these geometric arguments mean the fixed normal contact order, not the usual Selmer corank.

The source notes are the cyclic-isogeny calculation at commit \(\texttt{18ea1b1628d5b14896aa51e1570accd7200a1c16}\), and the four completed normal/Igusa/Drinfeld notes at commit \(\texttt{8aa09d86345f6a5f26b42bfc28cc65fc27690886}\). The root reviewer read the full notes and the added Chinese-remainder construction of the genuine marked isogenies; the primary model, canonical Igusa section, and cyclic-subgroup height formulas were checked in Edixhoven–Parent §2, Gross §5, and Buzzard Theorem 3.3(v)–(vi), respectively.

The precise outcome is:

- Every cyclic \(p^n\) quotient detects the original order \(r_0\), with its full Hodge scaling and exact valuation. Its first nonzero raw character remains different from the two native characters.
- The full usual residual Selmer bound forces two explicit residue classes of the actual normal mass coefficients to vanish. The tame action is realized through genuine CM isogenies fixing every old torsion label.
- The full marked Igusa differential satisfies an exact Cartier relation. Its forced high unit stays in the normal contact class.
- Both true native symbols have explicit nonzero restrictions to ordinary components. Pushing an actual cyclic quotient back to them loses exactly one factor of \(p\), computed without a missing Jacobi scalar.
- The leading pair on the supersingular Drinfeld component is explicit. It vanishes at the canonical CM axes, while a non-normalizer basis changes the character against the physical Galois action.

## 1. The original transverse contact on every cyclic inert isogeny shell

Let $E=E_{506}$ or $E_{-506}$ over $K=\mathbf Q(\sqrt{-7})$. Write $\Phi$ for the [complete normalized signed function](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md) on its own curve, $g=D\log\Phi$ for the derivative with respect to its invariant differential, and $r=2$ or $3$, respectively. At a fixed normal parameter through its CM point the mass $g(0)$ of the transported conductor marking has characteristic-zero order exactly $r$, proved in [the complete contact calculation](../notes/2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md). In particular $g(0)=0$. The leading normal coefficient is algebraic and a unit away from finitely many primes.

At every sufficiently large good inert $p$, in a fixed unramified field containing the original tame level and its residue Frobenius conjugate, let $C_n$ be **any** cyclic subgroup of order $p^n$ of $E[p^n]$. Put
$$
 e_n=(p+1)p^{n-1},\qquad d_n=1+p+\cdots+p^{n-1},\qquad
 S(C_n)=\sum_{P\in C_n} g(P).
$$
Normalize $v(p)=1$. Then
$$
 v(S(C_n))=\frac{d_n+r}{e_n}.                                                \tag{1}
$$
The sum on generators of $C_n$ has this same valuation for $n\ge1$. At $n=1$ put $g(Y)=\sum b_i Y^i$ in the integral strict Lubin–Tate coordinate. It follows in particular that
$$
 b_{j(p-1)}\equiv0\bmod p\quad(1\le j\le r),\qquad b_{(r+1)(p-1)}\not\equiv0\bmod p .       \tag{2}
$$
These are cross-prime assertions about the entire original marked functions, with $r$ fixed independent of $p$ and $n$.

The global Selmer determinant selects specific tame angles. For an explicit comparison, let $\omega$ denote the fundamental Teichmüller character on the Lubin–Tate tower. The first nonzero term of the scalar $S(C_n)$ has tame angle $\omega^{(p-1)k_n}$, where
$$
 k_n\equiv
 \begin{cases}
   r+1 & n\ {\rm odd},\\
   -r & n\ {\rm even}
 \end{cases}\pmod{p+1}.                                                     \tag{3}
$$
As a logarithmic derivative this term comes from the raw unit angle $\omega^{1+(p-1)k_n}$. The two successive angles are exchanged by arithmetic Frobenius on the coefficient field. For $r=2,3$ and $p$ sufficiently large neither is $\omega$ or $\omega^p$, the two reciprocal local angles of the original elliptic Galois representation. In particular applying the [first wild determinant bound](../notes/2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md) directly to the first nonzero term of this trace would use a different tame character.

### The mass and the differential scale on the actual quotient

Fix a full auxiliary level prime to $p$ supporting all conductor points. It can be chosen once, outside a finite set of primes. Mark every point on $E/C_n$ by the image of the corresponding original one under the isogeny $\lambda_n:E\to E/C_n$. Distinct old points have distinct images. The multiplicities and the sum-to-zero divisor condition are preserved. Thus the norm of $\Phi$ under $\lambda_n$ has exactly this pushed-forward divisor. Its constant factor drops under logarithmic differentiation. If $\omega_n$ is a good integral differential on $E/C_n$ and $\lambda_n^*\omega_n=c_n\omega_E$, the exact identity is
$$
 S(C_n)=c_n\,(D_{\omega_n}\log\operatorname{Norm}_{\lambda_n}\Phi)(O).
                                                                            \tag{4}
$$
In fact $\lambda_n^*\operatorname{Norm}_{\lambda_n}\Phi(P)=\prod_{Q\in C_n}\Phi(P+Q)$. No choice of local normalization on the target curve converts the sum over $C_n$ to a single original $p$-point.

The quotient has good reduction over the local field defining $C_n$, since it is an isogenous quotient of an abelian scheme by the schematic closure of the finite subgroup (finite flat over the valuation ring). Its special-fiber isogeny is relative Frobenius iterated $n$ times followed by an isomorphism: an order-$p$ subgroup from any step on a supersingular elliptic special fiber is the kernel of relative Frobenius. The reduced prime-to-$p$ marking is consequently the corresponding Frobenius conjugate, including every original sign.

Recall the Hodge height theorem of Katz and Lubin, stated with its individual cases in [Buzzard, Theorem 3.3(v),(vi)](https://www.ma.imperial.ac.uk/~buzzard/maths/research/papers/wild6.pdf). A quotient of a too supersingular curve by any line has Hodge height $1/(p+1)$ and its canonical subgroup is the dual kernel. A subsequent quotient by a noncanonical line divides this height by $p$ and has dual kernel as its new canonical subgroup. Here the original model is unramified and supersingular, hence too supersingular. At each subsequent step the line is noncanonical: the inverse image of a dual kernel would contain the full $p$-torsion of the preceding curve, whereas the kernel of the two-step composition is cyclic. Thus
$$
 v(\mathrm{Ha}(E/C_n))=1/e_n .
$$
The equality concerns the nontruncated Hasse lift whenever this valuation is $<1$; any two lifts of the same Hasse invariant in a fixed integral differential differ by $p$.

The prime-to-$p$ level imposes no deformation equation at the marked special point. In the quartic chart of the original proof, fixing $b$ and varying $a$ is an étale chart for the one-dimensional deformation, since the displayed derivative of $j$ at $a_0$ is nonzero after fixed exclusions. Changing the good differential multiplies the mass by a unit. At the fixed unramified canonical lift of the Frobenius-conjugate marking, $a=a_0$ and any integral Hasse lift lies in $p\mathcal O$. Its derivative in the chart is a unit by the simplicity of the supersingular Hasse zero, also checked in the [normal-derivative calculation](../notes/2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md). Therefore the valuation of $a(E/C_n)-a_0$ is $1/e_n$. This uses the fact that for a parameter $u$ of positive valuation the unit-linear term of a power series with simple reduction has valuation $v(u)$ when $v(u)<1$; if $v(u)\ge1$ the whole series here has valuation at least one.

In the étale conductor chart the normalized mass is an integral power series away from fixed primes: the divisor with its étale sections and trivial sum in the relative elliptic group gives the same normalized function at every fiber, and the value of its logarithmic derivative at the section $O$ is regular. The fixed contact theorem and its Galois conjugates give its expansion $u^r\cdot(\mathrm{unit})$ at each of the fixed conjugate characteristic-zero markings. Only a fixed finite number of such conjugates occur, for all $p,n$. The pushforward uses exactly these sections after matching their reduction, by uniqueness of prime-to-$p$ étale lifting. Hence the last factor of (4) has valuation $r/e_n$.

For the remaining factor, in an integral coordinate at $O$ an isogeny of formal groups with connected special-fiber kernel of degree $p^n$ has a Weierstrass factorization: its first nonzero coefficient modulo the maximal ideal is a unit in degree $p^n$, and its roots in the maximal ideal are exactly the kernel points. Evaluating its first derivative at zero gives
$$
 v(c_n)=\sum_{Q\in C_n\setminus\{O\}}v(Y_Q)
       =\sum_{j=1}^n \frac{p^{j-1}(p-1)}{p^{2(j-1)}(p^2-1)}
       =\frac{d_n}{e_n}.
$$
Here a primitive Lubin–Tate point of level $j$ is a uniformizer of the full level field, with the valuation used in this formula. This proves (1). For $n\ge2$, the difference of (1) and its value for $pC_n$ is $(1-r(p-1))/e_n<0$. Subtracting the trace over $pC_n$ proves the primitive assertion; for $n=1$ use $g(O)=0$.

### The actual Teichmüller character

Choose a primitive generator $Q_n$ of $C_n$. The field of the line is the fixed field $F_n$ of $(\mathbf Z/p^n\mathbf Z)^\times$ in the full local division field $L_n$, since a unit of $\mathcal O/p^n$ stabilizes the cyclic line precisely when it acts by a rational unit on this generator. Thus $F_n$ is totally ramified of degree $e_n$ over the chosen unramified base. A uniformizer $\pi_n$ is the norm of $Y_{Q_n}$ from $L_n$ to $F_n$. For $t\in\mu_{p^2-1}$ one has $[t]Y=tY$ in the chosen coordinate and the local group is abelian, so
$$
 t(\pi_n)=t^{p^{n-1}(p-1)}\pi_n .
$$
The scalar $S(C_n)$ belongs to $F_n$. In its associated graded piece at exponent $d_n+r$ its coefficient is a nonzero residue-field element, fixed by tame inertia. Thus its character is $t^{p^{n-1}(p-1)(d_n+r)}$. Reducing $p$ to $-1$ modulo $p+1$ proves (3). In the local-unit module the derivative of composition by $[t]$ contributes the additional scalar $t$, which accounts for the stated raw angle. Conjugation sends $1+(p-1)k$ to $1+(p-1)(1-k)$ modulo $p^2-1$, as claimed.

Finally for $n=1$, put $\xi=Y_{Q_1}^{p-1}$, with $v(\xi)=1/(p+1)$. Summing over the rational Teichmüller scalars on $C_1$ gives the convergent exact expansion
$$
 S(C_1)=(p-1)\sum_{j\ge1}b_{j(p-1)}\xi^j .
$$
The coefficients belong to an unramified ring. The valuations $j/(p+1)$ for $1\le j\le r+1$ are distinct and less than one. Since all later terms have larger valuation, (1) gives (2). The theorem calculates the first nonzero term on every cyclic shell. It does not evaluate the higher terms in its projection to the two original Selmer angles.


### The actual low coefficient and its invariant derivatives

This calculation also applies directly to the coefficient $f_{p-1}$ whose third or fourth normal derivative is a unit. For a fixed $j\ge1$ set $m=j(p-1)$ and take $p>r+j$. Then
$$
 v\left(\sum_{P\in C_n}D^m g(P)\right)
          =\frac{(m+1)d_n+r+j}{e_n}\qquad(n\ge1).                         \tag{5}
$$
For $j=1$ the target mass before multiplying the isogeny differential is *exactly* $(p-1)!\, f_{p-1}$ in the compatible frame. The leading raw-unit angles in (5) are again precisely (3), including for $j=1$.

To see this, differentiate the full isogeny norm in (4) a further $m$ times before setting the variable to $O$. The differential factor is now $c_n^{m+1}$. In the integral deformation chart the invariant derivation satisfies $D^p=\mathrm{Ha}\,D$ on each characteristic-$p$ fiber: $D^p$ is invariant, and if $\eta(D)=1$ the Cartier pairing gives $(\mathcal C\eta(D))^p=\eta(D^p)-D^{p-1}(\eta(D))=\eta(D^p)$. This identifies the scalar with the Hasse invariant in the chosen frame. In particular $D^{j(p-1)}=\mathrm{Ha}^{j-1}D^{p-1}$ as operators for $j\ge1$. The relation holds also in the relative special fiber, either by the relative Cartier formula or fiberwise in the reduced parameter curve. By [the integral low-coefficient identity](../notes/2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md), $D^{p-1}g(O)=(p-1)!f_{p-1}$ has normal order $r+1$ modulo $p$ in the chart. Hence $D^m g(O)$ has normal order exactly $r+j$ modulo $p$. All coefficients of the characteristic-zero germ are integral, since it was obtained by iterated invariant differentiation of the same integral function. On a parameter of valuation $1/e_n$, the lower coefficients divisible by $p$ cannot affect the unit term of valuation $(r+j)/e_n<1$. Equation (5) follows. For $n\ge2$, subtracting the preceding full trace again leaves this leading term because the valuation difference is $(1-r(p-1))/e_n<0$.

In passing from the scalar in (5) to a raw-unit character, the invariant derivative of order $m+1$ contributes $t^{m+1}$. Thus the exponent on raw units is
$$
 (m+1)+(p-1)p^{n-1}\big((m+1)d_n+r+j\big).
$$
For odd $n$, the factor in large parentheses reduces to $r+1-j\bmod p+1$; for even $n$, its product with $p^{n-1}$ reduces to $-r-j$. Adding the $j(p-1)$ in $m+1$ gives (3) in both cases. Consequently the angular separation persists when the normal unit is read using the original $f_{p-1}$ and all these invariant derivatives. The calculation concerns the leading trace over the full cyclic kernel; higher character components and wild weights on individual generators are separate evaluations.

---

## 2. Two residue classes of the actual normal mass on the marked deformation

For either of the original twists $E_{\pm506}$, let $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $M=p^2-1$. Take a sufficiently large good inert prime, the complete normalized divisor function $\Phi$, and $g=D\log\Phi$, so $g(0)=0$. The [first wild determinant](../notes/2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md) bounds the original weight-one tame component. We apply it to actual cyclic $p^2$- and $p^3$-isogenies, not to an arbitrary choice of a test polynomial in a deformation parameter.

Extend the unramified base sufficiently to define all fixed prime-to-$p$ markings. On the one-dimensional local Serre–Tate deformation of the special elliptic curve with its marking, choose a normal parameter $U$ centered on its unramified CM lift and an invariant differential $e$, both eigenvectors for the action of $\mu_M$ as described below. The original signed mass in this frame is
$$
 m(U)=(D_e\log\Phi_U)(O)=\sum_{i\ge1}m_iU^i,
$$
where the coefficients are integral in the unramified ring. Then
$$
 \begin{array}{ll}
 m_{j(p+1)}=0\bmod p& 1\le j<\min(s,p),\\
 m_{p+j(p+1)}=0\bmod p& 0\le j<\min(s-1,p).
 \end{array}                                                               \tag{1}
$$
The second formula is initially read at the Frobenius-conjugate marking and transported back. For example, if the positive twist has infinite usual primary group, the even layer forces indices $p+1,2(p+1),3(p+1)$ and the odd layer forces $p,2p+1,3p+2$. On the negative twist the respective lists also include $4(p+1)$ and $4p+3$ in the same event. These index sets do not contain the fixed leading indices $2,3$ of the two native mass germs.

### Integral equivariant frames

Use the framed deformation of the height-two connected $p$-divisible group of the supersingular special curve. It represents the marked elliptic deformation by Serre–Tate, with the prime-to-$p$ torsion extending uniquely over each infinitesimal lift. See [Chai–Oort, Theorem 2.7](https://math.nyu.edu/~tschinke/books/cmi-chai-oort/CMIPchaioort.pdf). A special-fiber group automorphism acts on this deformation by changing its framing. This does not require that that automorphism itself lift as an endomorphism of every varying elliptic curve. It also acts on the Hodge line of the universal group, which identifies with the elliptic Hodge line. We use the subgroup $\mu_M$ of the unramified CM units. The canonical point is fixed, as the complete CM action lifts on its formal group.

A smooth one-dimensional deformation has ring $W(k_0)[[v]]$ with $v=0$ at the canonical point. The cotangent line along that point has a single character of $\mu_M$. Project $v$ to this character by the Reynolds idempotent. The resulting $U$ equals $v$ times a unit with unit constant coefficient; every group element fixes the canonical section. The Hodge line along that section similarly has a character; projecting any frame lifting a generator gives an eigenframe $e$ which is still a generator. Both constructions are integral since $M$ is invertible. In particular no pure multiple of $p$ with nonzero constant term translates the normal coordinate. The characteristic-zero mass is regular with integral coefficients, as follows from the original normalized principal divisor with its distinct étale sections away from $O$.

Write $C_n=\langle Q_n\rangle$ for a cyclic subgroup of order $p^n$. On $E/C_n$ transport the marked sections by the isogeny $\lambda_n$. Evaluate $U,e$ and the mass on the corresponding deformation of the special-fiber target, using the Frobenius-conjugate of the canonical point and the frame. Set $\lambda_n^*e=c_n\omega_E$, $U_n=U(E/C_n)$. The [actual cyclic isogeny calculation](../notes/2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md) gives
$$
 S(C_n):=\sum_{P\in C_n}g(P)=c_n m(U_n),\quad
 v(U_n)=1/e_n,\quad v(c_n)=d_n/e_n,\quad
 e_n=(p+1)p^{n-1},\ d_n=1+\cdots+p^{n-1}.
$$

The use of an eigenframe gives exact characters here, including all terms of the power series. For $t\in\mu_M$ the formal CM automorphism $[t]$ of the fixed source carries $C_n$ to $tC_n$ and induces an isomorphism of their quotient $p$-divisible groups. In compatible special framings the induced automorphism is $[t^{p^n}]$, by the relation with the $n$-fold relative Frobenius. Tame Galois acts trivially on the original prime-to-$p$ points and on the special fiber, so $U_{tC_n}=t_{\rm Gal}(U_n)$ with the stated frames. Changing the quotient framing acts on $U$ and $e$ by characters, and pulling the differential back from the source multiplies by a further scalar character $t^{\pm1}$. Thus $U_n$ and $c_n$ are exact tame eigenvectors. There is a convenient convention-free determination of their characters: in the field of $C_n$ a uniformizer is $\operatorname{Norm}(Y_{Q_n})$ from the full division field, on which $t$ acts by $t^{(p-1)p^{n-1}}$. The inertia action on the residue field is trivial. The valuations above therefore force the characters of $U_n,c_n$ to be respectively $t^{(p-1)p^{n-1}}$ and $t^{(p-1)p^{n-1}d_n}$, with no undetermined principal-unit factor.

For an explicit check on the full elliptic markings, let $N$ kill the old level and choose $\alpha_i\in\mathcal O_K$ congruent to $1$ modulo $N\mathcal O_K$ and to $t$ modulo $p^{n+i}$ in $\mathcal O_{K_p}$. The Chinese remainder theorem gives these choices, of norm prime to $p$. The genuine CM endomorphism $[\alpha_i]$ fixes every old point individually and sends $C_n$ onto $tC_n$. Its descended isogeny $h_i:E/C_n\to E/tC_n$ satisfies $h_i\lambda_{C_n}=\lambda_{tC_n}[\alpha_i]$, so carries each $\lambda_{C_n} T_v$ to the corresponding $\lambda_{tC_n}T_v$. The maps on quotient $p^j$-torsion stabilize once $i\ge j$: each such point is lifted from the source $p^{j+n}$-torsion. Their limit is the isomorphism of quotient $p$-divisible groups induced by $[t]$. On the special framing the limit is $[\sigma^n t]=[t^{p^n}]$ by commutation with relative Frobenius. Thus this action relates two marked points of the deformation space via a change of framing. It requires no elliptic automorphism lifting $[t]$ or identifying these two different marked curves. The differential comparison is functorial already for the actual $h_i$ and passes to the limit on the formal groups.

In particular at $n=2$ the first character is $t^{-(p-1)}$, the second trivial. At $n=3$ both characters are $t^{p-1}$. The $p^2$ Frobenius transport of the fixed special curve satisfies $\mathrm{Fr}^2=[-p]$, and on the complete signed tame labels $\varepsilon(-p)=1$. Hence relabeling the entire marked family by $[-p]$ fixes the original divisor function. At $n=3$ only the single arithmetic Frobenius transport remains; it maps the entire original labeled germ to its conjugate, not to the other quadratic twist. Frobenius-conjugate eigenframes can be used, and a zero mod $p$ transports back to a zero. Finally any two eigenparameters on the same point satisfy $U'=U V(U^{p+1})$ for a unit series $V$, since the parameter character has order $p+1$ by the computation at $n=2$; two Hodge eigenframes differ by another invariant unit. Consequently initial vanishings within each of the two residue classes in (1) are unchanged by these choices.

### The finite traces

Write $P_0$ for averaging $S(C_n)$ by all tame units $t\in\mu_M$. For $n\ge2$ the generators of $C_n$ split into rational Teichmüller units and the real wild subgroup $H_n=(1+p\mathbf Z_p)/(1+p^n\mathbf Z_p)$. The tame-fixed field of the level-$n$ Lubin–Tate tower is $T_n$ with wild group $(1+p\mathcal O)/(1+p^n\mathcal O)$. Its subfield $F_n=T_n^{H_n}$ has degree $p^{n-1}$ over the unramified base. For any local twisted unit $u$ one has the bounded equivariant row
$$
 B_n(u)=\mathrm{Tr}_{T_n/F_n}
 \left(\frac1M\sum_{t\in\mu_M}(D\log\operatorname{Col}u)([t]Y_{Q_n})
                  -(D\log\operatorname{Col}u)(0)\right).
$$
The full Tate twist exactly cancels the derivative scalar. Before trace the expression lies in $\mathfrak m_{T_n}$. The genuine unsmoothed local unit in its $\omega$-component has $g(0)=0$, and
$$
 P_0(S(C_n)-S(pC_n))=(p-1) B_n(\Phi) .                                   \tag{2}
$$
Indeed each rational Teichmüller multiplier acts trivially after averaging and there are $p-1$ of them. The actual unsmoothed tower is obtained from the global zeta element by an invertible group-ring factor as in the determinant proof; all bounds by ideals are preserved.

For $n=2$ the row is the trace of $A z$ in the notation of that theorem. The integral augmentation bound for $A$ is $A\in I^s$. The element $\mathrm{Tr}_{T_2/F_2}z$ has positive valuation and hence lies in $\mathfrak m_{F_2}$. Wild inertia on any totally ramified field acts trivially on each associated graded piece for the maximal-ideal filtration, so each augmentation difference increases the integral order by at least one. For $n=1$, $P_0 S(C_1)=0$ exactly by the once-differentiated norm and $g(0)=0$. It follows that
$$
 \operatorname{ord}_{F_2} P_0 S(C_2)\ \ge\ s+1.                            \tag{3}
$$

For $n=3$ the group $\operatorname{Gal}(T_3/K_p)$, with the chosen unramified extension understood, has upper breaks 1 and 2, by Lubin–Tate reciprocity on the principal unit filtration. Its two successive nontrivial lower breaks are $1,q+1$, by Herbrand's formula ($q=p^2$). Lower numbering restricts to $H_3$, cyclic of order $p^2$, and its sizes on these two lower intervals are $p^2,p$. The relative different exponent is
$$
 2(p^2-1)+q(p-1)=p^3+p^2-2.
$$
The trace ideal formula for a totally ramified extension follows by testing against inverse-different ideals and local trace duality. It gives $\mathrm{Tr}_{T_3/F_3}\mathfrak m_{T_3}\subset\mathfrak m_{F_3}^{\,p}$, since $\lfloor(1+p^3+p^2-2)/p^2\rfloor=p$. Thus $B_3(u)\in\mathfrak m_{F_3}^{\,p}$ for every $u$. The original unsmoothed local unit lies in $(p,I)^{s-1}$ times the local module: in the determinant proof omit the last local row and use that only one local condition was imposed, equivalently $H^2$ of the residual global complex has dimension at least $s-1$. For the latter inequality, the full usual residual Selmer group of the dual line has dimension $s$, and its strict kernel at $p$ has codimension at most one, since the local Kummer subspace is one-dimensional; Poitou–Tate injects its dual into the dimension accounting for $H^2$ (indeed the localization kernel in $H^2$ is dual to this strict kernel). Apply the signed minors in the first free term, then localize the cochain at $p$.

A wild difference raises integral order by at least two on $\mathfrak m_{F_3}^{p}$: write an element in a uniformizer with unramified residue representatives and use $(1+v)^p=1\bmod\mathfrak m_{F_3}^2$ for $v$ of positive order. It raises all other orders by at least one. Multiplication by $p$ raises order by $p^2$. Therefore $(p,I)^{s-1}\mathfrak m_{F_3}^p\subset\mathfrak m_{F_3}^{p+s}$ for $s\ge2$. The order of (3) in $F_3$ is at least $p(s+1)$. Equation (2) yields
$$
 \operatorname{ord}_{F_3} P_0 S(C_3)\ \ge\ p+s.                            \tag{4}
$$

Apply the exact tame characters of the eigenframes:
$$
 \begin{aligned}
 P_0 S(C_2)&=c_2\sum_{j\ge1}m_{j(p+1)}(U_2^{p+1})^j,\\
 P_0 S(C_3)&=c_3 U_3^p\sum_{j\ge0}m_{p+j(p+1)}(U_3^{p+1})^j .
 \end{aligned}
$$
Here $U_n^{p+1}$ has integral order one in $F_n$; $c_2$ has order one in $F_2$, and $c_3 U_3^p$ has order $p+1$ in $F_3$. The $m_i$ are in the unramified base. If one of the indicated $j<p$ coefficients is the first unit of its series, the bracket has exactly order $j$: earlier nonunits have order at least the ramification index, and every later term has order greater than $j$. This contradicts (3) or (4) for precisely the ranges in (1). This proves the stated coefficient vanishings in the genuine equivariant normal frame. No passage from them to the fixed initial normal coefficient is used.

---

## 3. An Igusa divisor formula for the two complete marked masses

For either twist $E_{\pm506}$ from [the complete conductor calculation](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md), let $p$ be a sufficiently large good prime inert in $K=\mathbf Q(\sqrt{-7})$. Enlarge the fixed prime-to-$p$ level to a full level defining all its old markings, and pass to one geometric component of its modular curve in characteristic $p$. Continue the original signed divisor along these markings. Write $\Phi$ for the associated relative function, rigidified by $\Phi(O)=1$. Indeed, the weighted sum of its marked sections of the elliptic group is zero by the original divisor identity on the constant full level module. The relative degree-zero line bundle is consequently pulled back from the base. Rigidification along the disjoint origin trivializes this factor. Put $f=(d_{\rm rel}\log\Phi)|_O$, a section of the Hodge line.

On the Igusa curve above this component let $a$ denote the canonical Hodge section, $a^{p-1}=\mathrm{Ha}$, and put
$$
 F=f/a,\qquad \eta=\mathrm{KS}(a^2).
$$
Use the Kodaira–Spencer normalization sending $(dz/z)^2$ on a Tate curve of period $q$ to $dq/q$. Choose the generator $P$ of the étale kernel of $V:E^{(p)}\longrightarrow E$ paired with the multiplicative Igusa structure so that it is represented by $q$ on the Tate curve of period $q^p$ at the corresponding standard Igusa cusp. This fixes the sign of the pairing and of the formula below. Here $E^{(p)}$ is the relative Frobenius twist with **all** marked sections Frobenius-transformed; $\Phi^{(p)}$ is the corresponding base change of the complete function. On the ordinary Igusa curve one has the following equality of meromorphic differentials:
$$
 (F+F^p)\eta=-\sum_{k\in\mathbf F_p^\times} k^{-1}
       d\log\!\left(\Phi^{(p)}([k]P)\right).                              \tag{1}
$$
In particular the Cartier operator $\mathcal C$ on this curve satisfies
$$
                  \mathcal C(F\eta)=F^p\eta,\qquad
                  \mathcal C^2(F\eta)=F\eta.                              \tag{2}
$$
These statements apply to all the indicated inert primes; there is no condition that $p^2$ fix every individual old mark.

### Differential on the original marked orbit

Write $g^{(p)}=d_{\rm rel}\log\Phi^{(p)}/a^{(p)}$. The canonical Igusa differential satisfies $V^*a=a^{(p)}$: this holds on the Tate cusp since $V$ is induced there by the identity on the multiplicative coordinate, and hence holds generically. Because $V\mathrm{Fr}=[p]$, the pushforward of the divisor of $\Phi^{(p)}$ is the old divisor relabeled by $v\mapsto pv$. On the primitive signed array this permutes the marks with scalar $\varepsilon(p)=-1$. Thus $\mathrm{Norm}_V\Phi^{(p)}$ equals $\Phi^{-1}$ times a function of the base. Its relative logarithmic derivative is independent of this factor. At the origin the separable norm identity now gives
$$
 \sum_{k\in\mathbf F_p}g^{(p)}([k]P)=-F,\qquad g^{(p)}(O)=F^p.             \tag{3}
$$
Every value sampled at $[k]P$ is finite and, for the functions in (1), invertible, since the support of $\Phi^{(p)}$ consists of nonzero prime-to-$p$ torsion.

For the absolute derivative of an individual value work in the same Tate chart. Before evaluating at $z=q^k$, the function on $E^{(p)}$ has period $q^p$ and all its base coefficients are $p$-th powers in the full cusp field; this includes the Frobenius twist of its rigidification and its labels. Therefore
$$
 d\log\Phi^{(p)}([k]P)=k g^{(p)}([k]P)\,dq/q.
$$
This also holds for a cusp parameter $x$ of width $N$ since $dq/q=N\,dx/x$. Identities of rational differentials are determined in this completed field. Each geometric component can use its own full old basis at a cusp. Equation (3) gives (1). The $\mathbf F_p$ coefficients of the absolute logarithmic derivatives are fixed by Cartier. Also $\mathcal C\eta=\eta$ by its Tate expansion. Applying Cartier to (1) and using $\mathcal C(F^p\eta)=F\eta$ proves (2). For the Igusa scheme, the canonical section, its Tate normalization and its simple supersingular zeros see [Gross, *A tameness criterion for Galois representations associated to modular forms*, §5, Proposition 5.2](https://www.math.purdue.edu/~tongliu/seminar/Mlift/Gross.pdf).

### A high supersingular coefficient fixed exactly by the native contact

At the supersingular reduction of either marked canonical CM point, choose any Hodge frame $e$ on the base and write
$$
 U=\mathrm{Ha}/e^{p-1},\qquad f=m(U)e,\qquad
 J(U)=\mathrm{KS}(e^2)/dU .
$$
The Hasse invariant has a simple zero, so $U$ is a uniformizer and $J(0)\ne0$. Upstairs $t=a/e$ is a uniformizer, $U=t^{p-1}$. Then
$$
 F\eta=(p-1)t^{p-1}m(t^{p-1})J(t^{p-1})\,dt,\qquad
 F^p\eta=(p-1)m(t^{p-1})^p J(t^{p-1})\,dt .
$$
Extraction of the coefficients at exponents equal to $p-1\bmod p$ gives the full identity
$$
 \sum_{n\ge0}\big([U^{pn}](Jm)\big)^{1/p}U^n=J(U)m(U)^p.                  \tag{4}
$$
The roots are taken in the perfect residue field. The order of the original $m$ is $r=2$ for $+506$ and $r=3$ for $-506$, over all sufficiently large inert residues, by [the two original contact orders](../notes/2026-12-07-the-two-fixed-contact-orders-and-the-original-transverse-units.md). Comparing the first nonzero term on the right of (4) yields
$$
 \begin{split}
 [U^{pn}](Jm)&=0\quad(0\le n<pr),\\
 [U^{p^2r}](Jm)&=J(0)^p\,([U^r]m)^{p^2}\ne0 .                            \tag{5}
 \end{split}
$$
This furnishes the indicated high unit in an arbitrary Hasse coordinate and Hodge frame. It also identifies the initial order of the whole sum in (1): at that point it is $(r+1)(p-1)$ relative to $dt$, because $F^p\eta$ has higher order.

In the particular tame eigenframe of [the two native residue classes](../notes/2026-12-07-two-residue-classes-of-the-actual-normal-mass-from-the-full-wild-selmer-bound.md), $J$ is invariant under the framing subgroup $\mu_{p^2-1}$. To check this, write $c$ for the Hodge eigencharacter, equal to the tautological character on the special cotangent line after fixing the CM embedding (or its conjugate if every action is inverted). In these conventions the Hasse parameter has character $c^{1-p}$. A change of framing by the CM unit induces a similitude on the universal polarized height-two group, with multiplier $c^{p+1}$. Naturality of the Hodge filtration and its Gauss–Manin connection gives character $c^2/c^{p+1}=c^{1-p}$ on $\mathrm{KS}(e^2)$: in a polarized frame the formula is the pairing of $e$ with $\nabla e$, and the alternating pairing scales by the multiplier. Equivalently each such identity can first be checked for the actual prime-to-$p$ isogenies inducing this change and then on every finite infinitesimal quotient by continuity. Indeed choose CM endomorphisms congruent to $1$ on the old level and convergent to the chosen unit $p$-adically. The prime-to-$p$ kernels lift uniquely on each elliptic deformation. Their quotient maps induce the corresponding change of special framing in the Serre–Tate functor, with multiplier the actual norm, which tends to $c^{p+1}$. Hence $J(U)$ belongs to $k[[U^{p+1}]]^\times$.

Writing $m$ as a sum of series with indices in fixed residue classes modulo $p+1$, (4) restricts to each original class: both sides transport it to its negative since $p\equiv-1\bmod p+1$. In particular (5) remains in the class $r$ and [the full first-wild Selmer determinant](../notes/2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md) constrains other classes. A relation between this unit and the original usual Selmer coordinate is still needed.

---

## 4. Restriction of both original tame unit symbols to every ordinary Igusa component

Use the marked functions $\Phi$ on the two fixed twists, with the notation of [the full Igusa divisor formula](../notes/2026-12-07-the-complete-igusa-logarithm-and-cartier-law-for-the-two-minus-seven-masses.md). Fix a good inert $p$ sufficiently large for the native contact calculation, $k=\mathbf F_{p^2}$ and $M=p^2-1$. Write $\omega(v)=[v]\in W(k)$ for Teichmüller lift, setting $[0]=0$ in additive sums of character values. We keep the two true local unit characters $\chi=\omega,\omega^p$ separate.

On the full tame-and-$p$ modular curve with a prime-to-$p$ auxiliary marking, let $\alpha:k\to E[p]$ be the universal Drinfeld level, using a fixed $\mathbf F_p$-basis of $k$. In additive notation for units tensored with $W(k)$, put
$$
 {\cal U}_{\chi}(\alpha)=\frac1M\sum_{v\in k^\times}\chi(v)^{-1}
                         \otimes\Phi(\alpha(v)).                            \tag{1}
$$
The formula is integral on the noncuspidal good model since the original tame support is disjoint from the entire $p$-group scheme. At the canonical CM point with $\alpha(v)=[v]Q$ given by the original CM action on its $p$-torsion, this is the actual unsmoothed projected unit. The $5$-smooth Kato norm differs by the integral unit of [the original conductor calculation](../notes/2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Restriction of (1) here and below retains the original full conductor divisor.

### Ordinary components of the mixed-characteristic modular symbol

Choose an identification of the one-dimensional quotient of $k$ determining a component with $\mathbf F_p$. The resulting functional is $\ell(v)=\mathrm{Tr}_{k/\mathbf F_p}(bv)$ for a $b\in k^\times$. On the component the universal elliptic curve and marking are $E^{(p)}$ and $\mathrm{Fr}(T_v)$. Its full Drinfeld level is $\alpha(v)=[\ell(v)]P$ for the generator $P\in E^{(p)}[V]$. Replacing the identification rescales $b$ and $P$ inversely. This is the exotic Igusa description of the full-level special fiber, [Katz–Mazur, 13.7.6, as stated with the explicit isomorphism by Edixhoven–Parent, §2, Theorem 2.1](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf). Use the same $P,a,\eta,F$ normalization as in the full divisor formula.

For every component, reduction of coefficients and taking the absolute logarithmic derivative in (1) give
$$
 d\log{\cal U}_{\chi}\big|_{\ell}=\overline{\chi(b)}(F+F^p)\eta.           \tag{2}
$$
Indeed, for $k_0\in\mathbf F_p^\times$ the sum of the inverse character over $\ell(v)=k_0$, reduced to $k$, is $\overline{\chi(b)} k_0^{-1}$. For $\chi=\omega$ the remaining constant is $\sum_{\mathrm{Tr}(x)=1}x^{-1}=1$, by evaluating the logarithmic derivative of $Z^p+Z-1$ at $Z=0$. For $\omega^p$ raise this identity to the $p$-th power. The terms on the zero fiber are evaluations of $\Phi$ at $O$, which is $1$. Since $M=-1$ modulo $p$, [the Igusa divisor formula (1)](../notes/2026-12-07-the-complete-igusa-logarithm-and-cartier-law-for-the-two-minus-seven-masses.md) gives (2), including its sign.

On each component these two native symbols have nonzero absolute differential. At the original supersingular marked point the differentials have exact order $(r+1)(p-1)$, with $r=2,3$ for the positive and negative twists. Over the union of all components the two differentials are linearly independent over the constant field: use $b=1$ and any $b\in k^\times\setminus\mathbf F_p^\times$. The two rows of multipliers are $(1,1),(b,b^p)$ with determinant $b^p-b\ne0$. Thus even the complete pair of symbols in the function field of the good integral modular model does not reduce to a single constant-coefficient row. This is a statement about functions on the modular curve. Evaluation at the one supersingular CM lift does not preserve independence of functions or their differentials.

### The opposite map from an actual cyclic quotient

Now work in characteristic zero at the original point with a complete basis $\alpha(v)=[v]Q$. Fix $C=\ker\ell$ as a cyclic subgroup of $E[p]$, $\lambda:E\to E/C$, and choose the generator $P^\vee\in\ker\lambda^\vee$ such that $\lambda(\alpha(v))=[\ell(v)]P^\vee$. Give $E/C$ the prime-to-$p$ markings $\lambda(T_v)$. Define
$$
 {\cal W}_\ell=\sum_{k_0\in\mathbf F_p^\times}[k_0]^{-1}
                  \otimes \Phi_{E/C}([k_0]P^\vee).
$$
The transported normalized original function equals $\mathrm{Norm}_{\lambda}\Phi$ divided by its value at $O$. The latter factor is removed by $\sum[k_0]^{-1}=0$ in $W(k)$, before any projection. The genuine quotient therefore gives exactly
$$
 {\cal W}_\ell=\sum_{\ell(v)\ne0}[\ell(v)]^{-1}\otimes \Phi([v]Q),\qquad
 e_\chi{\cal W}_\ell=J_{\chi,\ell}\,{\cal U}_\chi(\alpha),                 \tag{3}
$$
where the action on the original CM orbit uses $\sigma_v Q=[v]Q$ and
$$
 J_{\chi,\ell}=\sum_{\ell(v)\ne0}\chi(v)[\ell(v)]^{-1}
             =(p-1)\chi(b)^{-1}\sum_{\mathrm{Tr}(x)=1}\chi(x).
$$
The last two sums over the trace-one line are equal for $\chi=\omega,\omega^p$ since Frobenius permutes that line. Their common value $S$ satisfies
$$
 S\equiv p\pmod{p^2},\qquad
 J_{\chi,\ell}/p\equiv-\overline{\chi(b)}^{-1}\pmod p.                    \tag{4}
$$

To see the full precision elementarily, choose $d\in\mu_M$ with $d^p=-d$. A complete set of lifts of trace-one residues is $1/2+d z$ with $z\in\{0\}\cup\mu_{p-1}$. Raising to $q=p^2$ gives their Teichmüller lifts modulo $p^2$. Summing the binomial expansions over $z$ leaves $p2^{-q}$ and the powers $j(p-1)$ for $1\le j\le p+1$, each with factor $p-1$. If $p\nmid j$ then $\binom q{j(p-1)}$ is divisible by $p^2$, by $\binom qi=(q/i)\binom{q-1}{i-1}$. The only remaining case is $j=p$; $\binom q{p(p-1)}=\binom{p^2}p\equiv p\bmod p^2$ by Lucas after removing the factor $p$, and $d^{p(p-1)}=-1$. It follows that $S\equiv p2^{-q}-(p-1)p2^{-p}\equiv p\bmod p^2$. This proves (4).

In (2) the trace-one scalar comes from the inverse character in the original idempotent and is a unit. In (3) the cyclic pushforward, followed by the idempotent, gives the direct character and loses precisely one $p$. Both formulas concern the actual old marks and the two original CM characters. They do not supply a bound on the valuations after CM evaluation.

---

## 5. Leading terms of the two native logarithms on the supersingular Drinfeld component

Use the original good inert setup, the primitive order-$p$ point $Q$, $k=\mathbf F_{p^2}$, $M=p^2-1$, $r=2,3$ on $E_{506},E_{-506}$, and [the two complete unit symbols](../notes/2026-12-07-the-two-native-tame-symbols-on-every-igusa-component-and-the-exact-cyclic-cofactor.md). In the strict Lubin–Tate coordinate $Y$ put $\pi=Y_Q$, so $\pi^M=p$. Set
$$
 d=(r+1)(p-1)+1=rp+(p-r),\qquad C=[Y^{d-1}]D\log\Phi(Y).
$$
Then $C$ is a unit at every sufficiently large good inert prime, by [the genuine cyclic quotient calculation](../notes/2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md).

For an $\mathbf F_p$-linear labeling $\alpha:k\to E[p]$ and $c\in W(k)$ take the integral scalar coordinate
$$
 V_c(\alpha)=\prod_{v\in k^\times}\Phi(\alpha(v))^{
             \mathrm{Tr}_{W(k)/\mathbf Z_p}(c[v]^{-1})/M}.
$$
Powers here are the convergent binomial powers of principal units near the supersingular marked point. These two $\mathbf Z_p$ coordinates, for any integral trace-dual basis, recover both external coefficient embeddings of the original tame symbol. Write $z_v=Y_{\alpha(v)}/\pi$ on the finite part of the supersingular Drinfeld component. On that component their reductions take the form $\bar z_v=A v+B v^p$. Then
$$
 \frac{\log V_c(\alpha)}{\pi^d}\equiv
  \frac{\bar C}{d}\left(\bar c A^{rp}B^{p-r}+
                  \bar c^p A^{p-r}B^{rp}\right)\pmod\pi .                 \tag{1}
$$
The congruence includes integrality of the quotient. The same formula holds for $(V_c-1)/\pi^d$.

In particular this specializes on the original characteristic-zero CM elliptic curve to **each** of its full bases. For $\alpha(v)=[h(v)]Q$, $h(v)=A v+B v^p$ with $A,B\in k$, the pair of leading terms vanishes exactly for the normalizer bases $A B=0$. When $AB\ne0$, at least one of the two integral scalar coordinates has valuation exactly $d/M$. The assertion only involves the original functions evaluated on that same $E[p]$. A basis outside the normalizer uses a different permutation of the entire tame character in comparison with the actual CM Galois action.

### A finite integral expansion

First work directly at the original curve, where $z_v=[h(v)]$ exactly. Introduce an auxiliary formal variable $H$, and before setting $H=\pi$ form the integral product
$$
 \prod_{v\ne0}\Phi_{\rm CM}(H z_v)^{
             \mathrm{Tr}(c[v]^{-1})/M}\in\mathcal O[[H]] .
$$
Use its *formal* logarithm only through degree $d$. For each rational Teichmüller unit $a\in\mu_{p-1}$ one has $z_{av}=[a]z_v$; the exponent is rescaled by $[a]^{-1}$. Thus the formal log retains only degrees $n\equiv1\bmod p-1$. Its linear coefficient is zero because the original CM mass vanishes.

In the strict coordinate the invariant logarithm is $Y+O(Y^{p^2})$, by comparing its first terms under $[-p]Y=Y^{p^2}-pY$. Therefore for our entire range $n\le d$, the coefficient of $Y^n$ in $\log\Phi_{\rm CM}$ is $[Y^{n-1}]D\log\Phi/n$. For $n=1+j(p-1)$, $1\le j\le r$, its numerator belongs to $p\mathcal O$ by the cyclic quotient calculation. Only $n=p$ has a denominator divisible by $p$. The true opposite window of [the complete Selmer bound](R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md) gives the classical $f_{p-1}\in p^s\mathcal O$, $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge2$. Through degree $p-1$ the strict $D\log\Phi$ and classical expansions coincide. So the divided coefficient at $n=p$ still belongs to $p\mathcal O$. For $n=d$ the coefficient is $C/d$, a unit.

In exponentiating back through degree $d$, the smallest possible positive degree is $p$, so the factorial denominators needed are at most $\lfloor d/p\rfloor!$, prime to $p$. Terms involving any of the indicated $p$-divisible coefficients disappear modulo $\pi^{d+1}$ after evaluating $H=\pi$, because $M>d$. Terms above $d$ have integral coefficients in the original binomial product, including the full tail. It follows that $(V_c-1)/\pi^d$ reduces to
$$
 \frac{\bar C}{Md}\sum_{v\ne0}
   (\bar c v^{-1}+\bar c^p v^{-p})(A v+Bv^p)^d .                          \tag{2}
$$
Here and in (1) all residue-field integer scalars have their literal images. For the first character, the term with $j$ factors $Bv^p$ survives only if $j\equiv-(r+1)\bmod p+1$. Since the two base-$p$ digits of $d$ are $r,p-r$, Lucas's theorem allows exactly $j=p-r$ in that residue class with a nonzero binomial coefficient. Indeed the other possible $j=p-r+k(p+1)\le d$ have $1\le k\le r-1$, and their units digit is $p-r+k>p-r$. For the second character use $j\mapsto d-j$ and interchange $v$ with $v^p$; its only term has $j=rp$. Both binomial coefficients reduce to $1$, and the sum of $1$ over $k^\times$ cancels $M$. This proves (1) for the actual CM fibers. Since $d/M>1/(p-1)$, the convergent $p$-adic logarithm of this **whole product** has the same leading term as the product minus one. Using a high-degree tail of the separate logarithms without this bounded-product argument would require additional estimates.

### The full supersingular component

We explain why the same calculation applies before evaluating at the canonical point. Extend the CM coordinate to the framed one-dimensional deformation, taking the original canonical section as $u=0$. Apply the integral $\mu_{p-1}$ idempotent to its power series coordinate to arrange that $[a]Y=[a]Y$ for rational Teichmüller multipliers (the left notation means formal multiplication). This keeps its restriction to the CM section. The universal $[-p]$-series then has the form
$$
 [-p]_uY=Y^{p^2}-pY+uY^p L(Y,u),\qquad L(0,0)\in\mathcal O^\times .
$$
Indeed the difference vanishes at $u=0$, the linear coefficient is always $-p$, and all exponents are $1\bmod p-1$. In characteristic $p$ the coefficient at $Y^p$ is a unit multiple of the Hasse invariant (factor the $p$-series into relative Frobenius and Verschiebung). Its simple supersingular zero gives the asserted unit. The local semistable model on the smooth affine part of the exceptional component has scaled universal division coordinates $Y_{\alpha(v)}/\pi$ regular, with reductions linear in $v$ over $\mathbf F_p$, since the linear terms of the formal group law are additive. The equation of that component is a nonzero constant value of the Moore determinant of two reduced coordinates, equivalently $A^{p+1}-B^{p+1}=c_0\ne0$ after the fixed change of basis. These facts follow directly from [Edixhoven–Parent, §2.2 and (15)–(18)](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf); changing the integral division coordinate by a unit linear coefficient only rescales the special coordinates.

At every affine component point some $z_v$ is invertible, by the determinant equation. Substituting $Y=\pi z_v$ in the displayed $[-p]$-series gives $u\in\pi^{p^2-p}$ in the local chart. In particular all integral coefficients of the original marked function agree with their CM values modulo $\pi^{p^2-p}$. The original tame sections extend uniquely, and the rigidification at $O$ extends with them. Since $d+1\le p^2-p$, this change does not affect the bounded product computed above. The exact rational multiplication identity $z_{av}=[a]z_v$ holds in the family. Hence the entire proof of (2) also works on this chart and proves (1).

The two separate residual functions obtained using two trace coordinates are proportional to $A^{rp}B^{p-r}$ and $A^{p-r}B^{rp}$. Their differentials on this component have orders $p-r-1$ and $(r+1)p$ respectively at its canonical point $B=0$, where $A$ is a unit and $B$ is a uniformizer. This follows from $A^p dA=B^p dB$. Both differentials and values are generically nonzero. The true CM evaluation is at the exceptional axes, where the whole leading pair vanishes. In particular the $p(p-1)$ choices of full basis cannot all be used as zeros of either fixed leading polynomial on the basis orbit.

## 6. A precise consequence at the other full bases

The calculation in §5 also detects failure of \(p\)-divisibility at any full basis outside the normalizer, but only for that relabeled symbol. Indeed choose a trace coordinate with the nonzero leading value. Its scalar unit has
\[
 \operatorname{ord}_{\pi}(V_c-1)=d=(r_0+1)(p-1)+1<M,\qquad p\nmid d.
\]
In a local field with \(\operatorname{ord}_{\pi}p=M\), a \(p\)-th power principal unit whose nonzero depth is below \(M\) has depth divisible by \(p\). To verify this directly, write its root as \(1+x\), with \(n=\operatorname{ord}_{\pi}x\). If \(n<M/(p-1)=p+1\), its \(p\)-th power has depth \(pn\); if \(n\ge p+1\), every binomial term has depth at least \(M\). A possible residue-field unit is removed by its Teichmüller factor. Thus this \(V_c\) is not a \(p\)-th power.

This does not give the needed conclusion for the original component: for the canonical CM labeling one has \(B=0\) (or the conjugate normalizer axis), and both leading values in §5 are zero. The finite \(\mathrm{GL}_2(\mathbf F_p)\) change of basis generally fails to commute with the original CM character idempotents. The displayed nondivisibility therefore cannot be substituted for a native Selmer bound.

## 7. Relation to the current arithmetic target

[R1262](R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md) controls the entire usual residual Selmer group and supplies both native integral coefficient windows. [R1264](R1264-one-original-coefficient-at-all-large-primes-and-two-fixed-precision-series.md) gives the all-prime low coefficient and fixed series. The geometry proved here preserves those inputs exactly. It neither establishes an upper bound on the usual Selmer dimension nor proves that one of the original canonical coefficients is nonzero for infinitely many study primes. The next calculation must still connect an actual original native coefficient, including every end term and integral normalization, to a nonvanishing quantity.

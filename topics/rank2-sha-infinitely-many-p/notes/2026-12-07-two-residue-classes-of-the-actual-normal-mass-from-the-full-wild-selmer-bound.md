# Two residue classes of the actual normal mass on the marked deformation

For either of the original twists $E_{\pm506}$, let $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $M=p^2-1$. Take a sufficiently large good inert prime, the complete normalized divisor function $\Phi$, and $g=D\log\Phi$, so $g(0)=0$. The [first wild determinant](2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md) bounds the original weight-one tame component. We apply it to actual cyclic $p^2$- and $p^3$-isogenies, not to an arbitrary choice of a test polynomial in a deformation parameter.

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

## Integral equivariant frames

Use the framed deformation of the height-two connected $p$-divisible group of the supersingular special curve. It represents the marked elliptic deformation by Serre–Tate, with the prime-to-$p$ torsion extending uniquely over each infinitesimal lift. See [Chai–Oort, Theorem 2.7](https://math.nyu.edu/~tschinke/books/cmi-chai-oort/CMIPchaioort.pdf). A special-fiber group automorphism acts on this deformation by changing its framing. This does not require that that automorphism itself lift as an endomorphism of every varying elliptic curve. It also acts on the Hodge line of the universal group, which identifies with the elliptic Hodge line. We use the subgroup $\mu_M$ of the unramified CM units. The canonical point is fixed, as the complete CM action lifts on its formal group.

A smooth one-dimensional deformation has ring $W(k_0)[[v]]$ with $v=0$ at the canonical point. The cotangent line along that point has a single character of $\mu_M$. Project $v$ to this character by the Reynolds idempotent. The resulting $U$ equals $v$ times a unit with unit constant coefficient; every group element fixes the canonical section. The Hodge line along that section similarly has a character; projecting any frame lifting a generator gives an eigenframe $e$ which is still a generator. Both constructions are integral since $M$ is invertible. In particular no pure multiple of $p$ with nonzero constant term translates the normal coordinate. The characteristic-zero mass is regular with integral coefficients, as follows from the original normalized principal divisor with its distinct étale sections away from $O$.

Write $C_n=\langle Q_n\rangle$ for a cyclic subgroup of order $p^n$. On $E/C_n$ transport the marked sections by the isogeny $\lambda_n$. Evaluate $U,e$ and the mass on the corresponding deformation of the special-fiber target, using the Frobenius-conjugate of the canonical point and the frame. Set $\lambda_n^*e=c_n\omega_E$, $U_n=U(E/C_n)$. The [actual cyclic isogeny calculation](2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md) gives
$$
 S(C_n):=\sum_{P\in C_n}g(P)=c_n m(U_n),\quad
 v(U_n)=1/e_n,\quad v(c_n)=d_n/e_n,\quad
 e_n=(p+1)p^{n-1},\ d_n=1+\cdots+p^{n-1}.
$$

The use of an eigenframe gives exact characters here, including all terms of the power series. For $t\in\mu_M$ the formal CM automorphism $[t]$ of the fixed source carries $C_n$ to $tC_n$ and induces an isomorphism of their quotient $p$-divisible groups. In compatible special framings the induced automorphism is $[t^{p^n}]$, by the relation with the $n$-fold relative Frobenius. Tame Galois acts trivially on the original prime-to-$p$ points and on the special fiber, so $U_{tC_n}=t_{\rm Gal}(U_n)$ with the stated frames. Changing the quotient framing acts on $U$ and $e$ by characters, and pulling the differential back from the source multiplies by a further scalar character $t^{\pm1}$. Thus $U_n$ and $c_n$ are exact tame eigenvectors. There is a convenient convention-free determination of their characters: in the field of $C_n$ a uniformizer is $\operatorname{Norm}(Y_{Q_n})$ from the full division field, on which $t$ acts by $t^{(p-1)p^{n-1}}$. The inertia action on the residue field is trivial. The valuations above therefore force the characters of $U_n,c_n$ to be respectively $t^{(p-1)p^{n-1}}$ and $t^{(p-1)p^{n-1}d_n}$, with no undetermined principal-unit factor.

For an explicit check on the full elliptic markings, let $N$ kill the old level and choose $\alpha_i\in\mathcal O_K$ congruent to $1$ modulo $N\mathcal O_K$ and to $t$ modulo $p^{n+i}$ in $\mathcal O_{K_p}$. The Chinese remainder theorem gives these choices, of norm prime to $p$. The genuine CM endomorphism $[\alpha_i]$ fixes every old point individually and sends $C_n$ onto $tC_n$. Its descended isogeny $h_i:E/C_n\to E/tC_n$ satisfies $h_i\lambda_{C_n}=\lambda_{tC_n}[\alpha_i]$, so carries each $\lambda_{C_n} T_v$ to the corresponding $\lambda_{tC_n}T_v$. The maps on quotient $p^j$-torsion stabilize once $i\ge j$: each such point is lifted from the source $p^{j+n}$-torsion. Their limit is the isomorphism of quotient $p$-divisible groups induced by $[t]$. On the special framing the limit is $[\sigma^n t]=[t^{p^n}]$ by commutation with relative Frobenius. Thus this action relates two marked points of the deformation space via a change of framing. It requires no elliptic automorphism lifting $[t]$ or identifying these two different marked curves. The differential comparison is functorial already for the actual $h_i$ and passes to the limit on the formal groups.

In particular at $n=2$ the first character is $t^{-(p-1)}$, the second trivial. At $n=3$ both characters are $t^{p-1}$. The $p^2$ Frobenius transport of the fixed special curve satisfies $\mathrm{Fr}^2=[-p]$, and on the complete signed tame labels $\varepsilon(-p)=1$. Hence relabeling the entire marked family by $[-p]$ fixes the original divisor function. At $n=3$ only the single arithmetic Frobenius transport remains; it maps the entire original labeled germ to its conjugate, not to the other quadratic twist. Frobenius-conjugate eigenframes can be used, and a zero mod $p$ transports back to a zero. Finally any two eigenparameters on the same point satisfy $U'=U V(U^{p+1})$ for a unit series $V$, since the parameter character has order $p+1$ by the computation at $n=2$; two Hodge eigenframes differ by another invariant unit. Consequently initial vanishings within each of the two residue classes in (1) are unchanged by these choices.

## The finite traces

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

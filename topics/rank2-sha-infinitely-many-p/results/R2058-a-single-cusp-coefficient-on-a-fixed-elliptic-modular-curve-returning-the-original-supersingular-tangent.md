# R2058 — A single cusp coefficient on a fixed elliptic modular curve returning the original supersingular tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-cusp-coefficient-on-a-fixed-elliptic-modular-curve-returning-the-original-supersingular-tangent.md)。以下保留全部证明正文。

# A single cusp coefficient on a fixed elliptic modular curve returning the original supersingular tangent

Use the fixed odd section $D=\sigma^{90}x^{43}y$, the symmetric old weight $H(a)=H(\bar a)$, and the binary harmonic theta forms $F_s=\sum a^s H(a)q^{Na}$ of [the fixed weight-two zero divisor](../notes/2026-12-11-a-weight-two-theta-series-and-the-original-tangent-on-its-fixed-zero-divisor.md). Put $F=F_1$, $d=90$, $M=3d$, $Q=-q^M$, $A=E_{p-1}(Q)$ and $P=(A-1)/p$. In the original Fourier variable $\tau$ use $\theta=q\,d/dq$ and
$$
 D_k f=A\theta f-\frac{k}{p-1}(\theta A)f .
$$
For every sufficiently large inert $p$, let
$$
 G_p=(F_p-AF)/p,\quad J_p=(F_{p+2}-D_2F)/p,\qquad
 \mathscr C_p=\frac{D_{p+1}F_p+A F_{p+2}-2A D_2F}{p}.               \tag{1}
$$
The last expression is an integral holomorphic form of weight $2p+2$. We prove that its normalized local value $\mathscr C_p/A$ at the original marked CM point is a unit multiple of $u_{p+1}(C)/p$. We then recover this very value as **one** Fourier coefficient at the unique cusp of a fixed genus-one modular curve. The unweighted Hecke return, also computed here, has a different value.

## The cyclotomic Fourier expression and the original first jet

At each norm $m$ prime to $p$, the product $(a^{p+1}-m)(\bar a^{p+1}-m)$ vanishes modulo $p^2$. As $a^{p+1}\bar a^{p+1}=m^{p+1}$, symmetry of the original $H$ gives
$$
 F_{p+2}+\theta F_p\equiv(\theta+\theta^p)F\pmod{p^2},\qquad
 F_{p+2}\equiv\theta F,\quad F_p\equiv F\pmod p .
$$
For the first equality symmetrize the factor $a^{p+1}(a+\bar a)$, giving $(a^{p+1}+\bar a^{p+1})(a+\bar a)/2$. If $p\mid m$, inertness gives $p\mid a$ and the required congruences remain valid with all terms at that index. Applying the tame Fourier expansion principle as in the fixed weight-two calculation shows that $G_p$ and $J_p$ are integral forms. The bracket satisfies $D_{p+1}(AF)=A D_2F$ exactly, hence
$$
                   \mathscr C_p=D_{p+1}G_p+A J_p.                     \tag{2}
$$
Reduction of the numerator in (1) through order $p^2$, with $A=1+pP$, gives
$$
        \mathscr C_p\equiv
         \frac{\theta^pF-\theta F}{p}-2P\theta F-3(\theta P)F
                                                   \pmod p .            \tag{3}
$$
Indeed the correction to $D_{p+1}F_p$ is $P\theta F+(\theta P)F$, that to $A F_{p+2}$ is $P\theta F$, and that to $-2A D_2F$ is $-4P\theta F-4(\theta P)F$. This is the expansion at the original Tate cusp; the modular form (1) gives its transformation at every other cusp.

Use $\sigma=M\tau-1/2$, so the CM point is $\sigma=(-1+i\sqrt3)/2$. Pull back the forms of $\tau$ as functions of $(\sigma+1/2)/M$. Evaluate in the same algebraic Néron differential $\omega_v$ of $E_v:y^2=x_E^3+v x_E+1$ as in the fixed weight-two comparison, and denote the point $v=0$, including all its old data, by $P_0$. In this paragraph derivatives are in $v$. The Hasse lift $A$ is zero there in characteristic zero and $A_1=A'(0)$ is a unit at a sufficiently large inert prime. Both $F_{p+2}$ and $F$ have order at least six at $P_0$ by the two orientations of the harmonic formula, as $p+2\equiv1\bmod6$. The bracket with this $A$ preserves that order, so $J_p$ has order at least six as well. Write $k(v)dv$ for the Kodaira–Spencer image of the square of the chosen differential, using the Tate convention $dq_\sigma/q_\sigma$ for weight two in $\sigma$, and put $\ell(v)=M/k(v)$. The bracket in these frames is $\ell(v)(A f'-kf A'/(p-1))$ on an input of weight $k$; derivatives of the frame cancel. Both $k(0)$ and $\ell(0)$ are units. Formula (2) and $G_p(0)=0$ now show, exactly, that
$$
 \mathscr C_p(0)=0,\qquad
 \left.\frac{\mathscr C_p}{A}\right|_{P_0}
              =-\frac{2\ell(0)}{p-1}G'_p(0).                          \tag{4}
$$
Since $A/v$ is a local unit, the quotient extends in the integral completed local ring at $P_0$. The fixed odd-reference formula gives
$$
 G'_p(0)=\frac{\alpha}{b_0a_0^p}
       \left(\frac{-\omega_0}{\bar\omega_0}\right)^p
       \frac{u_{p+1}(C)\overline{u_1(D)}}{p},\qquad u_1(D)=-1 .
$$
Here $\alpha,b_0,a_0$ are the fixed algebraic constants in that formula, units outside its fixed exclusions. This is the native first digit.

## An unweighted return to an explicit fixed weight-four form

The series $X_p=(\theta^{p-1}F-F)/p$ is integral. At unit indices this follows from Fermat's theorem, and the coefficient of $F$ at any $p$-divisible index is divisible by $p$ by the binary weight-one harmonic factor $a$ and inertness. Formula (3) becomes
$$
             \mathscr C_p\equiv \theta(X_p-2PF)-(\theta P)F .
$$
Since $P\equiv-2\sum_{n\ge1}\sum_{j\mid n,\,p\nmid j}j^{-1}Q^n$, it follows that
$$
                 \theta P\equiv \frac{M}{12}
                                      \left(E_2(Q)-E_2(Q)^p\right).
$$
Indeed at $p\nmid n$ the differentiated divisor sum is $\sigma_1(n)$ and at $p\mid n$ it vanishes; subtracting $E_2(Q^p)$ makes exactly this deletion modulo $p$. Applying $U_p$ kills the $\theta$-derivative modulo $p$ and $U_p(E_2(Q)^p F)=E_2(Q)U_pF=0$ modulo $p$. Define the genuine fixed weight-four Serre derivative
$$
           F_4=\theta F-\frac M6 E_2(Q)F .
$$
Its modularity follows by pulling the ordinary weight-two Serre derivative back through the fixed $\sigma$-change. We obtain
$$
              U_p\mathscr C_p\equiv\tfrac12 U_p F_4\pmod p.
$$
In the original integral-exponent Fourier variable both forms may be taken on $\Gamma_1(N)$ for a common fixed tame $N$: take a principal level and use invariance under $T$. The usual prime-to-level Hecke formula gives $T_p\equiv U_p$ on these Fourier expansions since both weights exceed one. On putting the weights equal, the modular identity is $T_p\mathscr C_p\equiv A^2 T_pF_4/2$. The Cartier kernel in this return is significant. In characteristic $p$, $D_{p+1}G_p$ represents $d(A G_p)$ in the Frobenius pullback coefficient line $\omega^{2p}$, using Kodaira–Spencer and the same factor $M$. It is an exact differential. This explains why the unweighted return alone misses the local contribution of $G'_p(0)$ in (4).

## A fixed modular function isolating the interior point

Let $\Gamma_\eta$ be the kernel in $\mathrm{PSL}_2(\mathbf Z)$ of the weight-two character of $\eta(\sigma)^4$. Its quotient is cyclic of order six and $T$ maps to a generator, by the transformations of $\eta$ at $T$ and $S$. The order-two and order-three elliptic stabilizers have nontrivial images, so the group is torsion-free and has one cusp of width six. It is a congruence group: the abelianizations of $\mathrm{PSL}_2(\mathbf F_2)$ and $\mathrm{PSL}_2(\mathbf F_3)$ give characters of orders two and three whose joint character generates the abelianization of $\mathrm{PSL}_2(\mathbf Z)$. Thus $\Gamma(6)\subset\Gamma_\eta$. Its compact curve has genus one by the index-six genus formula. More explicitly, with $O$ its cusp,
$$
        X=E_4(\sigma)/\eta(\sigma)^8,\qquad
        Y=E_6(\sigma)/\eta(\sigma)^{12},\qquad Y^2=X^3-1728 .
$$
These functions have respective pole orders two and three only at $O$. The relation follows from $E_4^3-E_6^2=1728\eta^{24}$. The map to the nonsingular cubic has degree one since its pole at infinity has the same multiplicity for $X$. The image $P_\eta$ of $P_0$ is one of the two points $(0,\pm24\sqrt{-3})$, both of order three by the tangent line to this cubic.

Let $\pi:\mathcal X\to X_\eta$ be a fixed fine connected tame modular cover in the $\sigma$-variable carrying all original level structures and the chosen mark. Extend the fixed number field if needed to rationalize its cusps and $P_0$. Choose one cusp $c$ of $\mathcal X$. There is a fixed rational function $t$ on $\mathcal X$ with only these permitted poles: a double pole at $P_0$, normalized to have leading coefficient $1$ in $v^{-2}$, and a pole of bounded order at $c$. For example choose $n$ with $\deg(nc)>2g(\mathcal X)-2$. The exact sequence for $\mathcal O(nc+2P_0)/\mathcal O(nc)$ and the vanishing of $H^1(\mathcal O(nc))$ prescribe the two negative coefficients at $P_0$; one may also set the $v^{-1}$ coefficient to zero. This gives an explicit degree bound on the permitted pole divisor independent of $p$. After extending the finite exclusion set the construction remains integral, with this principal part, on all good fibers. A particular such $t$ can be kept for every prime.

One can take a selector exhibiting the elliptic part of $t$ explicitly. On a geometric fiber over $P_\eta$ all points are distinct. Choose a function $B$ regular outside $c$ having distinct values on that fiber; Riemann–Roch interpolation permits pole order at $c$ strictly greater than $2g(\mathcal X)-2+\deg\pi$. Over a fixed splitting field put
$
 e_0=\prod_{P'\ne P_0,\ \pi(P')=P_\eta}
                 \frac{B-B(P')}{B(P_0)-B(P')}.
$
The function $e_0$ equals one at the mark and vanishes at every other point of the fiber. If $Y_0=Y(P_\eta)$, the addition law on the cubic gives the fixed function
$
 X(Q'-P_\eta)=\frac{2Y_0(Y(Q')+Y_0)}{X(Q')^2}.
$
It has a double pole only at $P_\eta$ and is regular at the other point with $X=0$. Take $t$ to be $e_0^2$ times its pullback, scaled by the reciprocal of its leading Laurent coefficient at $P_0$. The old selector cancels every unwanted double pole. If the pole bound for $B$ is $b$ and $\deg\pi=n$, the cusp pole of this $t$ is at most $2b(n-1)$; the elliptic factor is already regular there. In particular this gives a fixed-function construction and degree bound while keeping the individual mark.

Write $\widehat{\mathscr C}_p(\sigma)=\mathscr C_p((\sigma+1/2)/M)$ and set
$$
        T_p^*(\sigma)=\operatorname{Tr}_{\mathcal X/X_\eta}
                              (t\,\widehat{\mathscr C}_p)(\sigma).
$$
The trace is the unnormalized sum of the level translates at weight $2p+2$. It uses the full old section; it need not factor into the trace of $t$ and a trace of the form. Its cusp pole order is bounded by a fixed $J$ independently of $p$, since the form is holomorphic at all cusps and the only poles in the individual products come from the fixed $t$. This can be seen in integral Tate frames on each cusp upstairs: summing the local branches cannot worsen the largest fixed pole. The only possible interior pole downstairs is at $P_\eta$ and is at most simple by (4). The modular covering is unramified in the interior in sufficiently large characteristic.

## The one-coefficient formula

The weight $-2$ form $R=\eta(\sigma)^{-4}$ is regular and nowhere zero in the interior of $X_\eta$. Its only pole is simple at $O$. On using $q_6=e^{2\pi i\sigma/6}$ its expansion is $q_6^{-1}(1+O(q_6^6))$ with integral coefficients. In particular $R(P_0)$ in the same Néron frame is a unit after fixed exclusions. Apply the residue theorem in characteristic $p$ to the scalar differential defined by the weight-two section $R^p t\,\widehat{\mathscr C}_p$ upstairs, equivalently by $R^p T_p^*$ downstairs after trace. The only possible interior residue comes from the single point $P_0$. The leading Laurent coefficient of $t=v^{-2}+O(v^{-1})$ is one, $R$ is regular and nonzero there, and $\widehat{\mathscr C}_p(0)=0$. Thus the residue is
$$
          k(0)R(P_0)^p\,\widehat{\mathscr C}'_p(0)
       =-\frac{2M}{p-1}R(P_0)^p A_1 G'_p(0).
$$
Trace on differentials preserves the sum of residues above a point. At the single cusp downstairs the Tate differential is $dq_\sigma/q_\sigma=6\,dq_6/q_6$. Frobenius gives $R^p=q_6^{-p}(1+O(q_6^{6p}))$ modulo $p$. Once $5p>J$, none of the subsequent terms can contribute a constant against the bounded cusp pole of $T_p^*$. Hence the cusp residue is precisely $6[q_6^p]T_p^*$. Adding the two residues gives
$$
 \boxed{\quad [q_6^p]\,T_p^*
       \equiv \frac{M}{3(p-1)}R(P_0)^p A_1\,G'_p(0)\pmod p .\quad}    \tag{5}
$$
This retrieves the prescribed supersingular first jet, including its full old marking, from one Fourier coefficient. The exterior factor on the right is a unit. Consequently (5) is zero for every sufficiently large inert prime with infinite usual primary group, while a nonzero value proves finiteness there.

There is a corresponding rational-function formulation on the explicit cubic. The function $T_p^*/(\eta^4)^{p+1}$ has poles only at $O$ (order at most $p+1+J$) and at $P_\eta$ (order at most one). Its simple pole at $P_\eta$ is present modulo $p$ precisely when (5) is nonzero. In the other case it is a polynomial in $X,Y$ on the affine cubic. For example $(Y+Y(P_\eta))/X$ has a simple pole at $P_\eta$ and at $O$ and is regular at the other point over $X=0$. Subtracting a suitable multiple of this one fixed function always leaves a polynomial. Formula (5), rather than the unweighted return, detects the presence of that summand. When transforming the trace to the cusp one may use (1) at every original old representative with its full weight slash before division by $p$. The simpler inhomogeneous expansion (3) is asserted only at its stated cusp. No global nonvanishing of the polynomial's missing simple-pole coefficient at infinitely many primes is assumed here.

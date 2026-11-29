# R1081：CM−7原首formal核与完整水平Fourier

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 保全部原16标，首formal系数为(p−1)t·DlogU，实际Gauss=40√−7，split/inert变换使用正确q阶Weil对偶框。坏s≥4迫原S0,S1,S2零；惰q时前两恒零，唯有norm-circle二次仍待非零。深λ角色原norm回第一层，不能代替此门。

Let $B=X_0(49)^{(5)}$, $E=B^{(2)}$, $\delta=\sqrt{-7}$ of positive imaginary part, $F=40\delta$ and $D=280$. Use the physical differential $\omega$, the period lattice $\Omega\mathcal O_K$, and every genuine label $T_t=\Omega t/F$ with weight $\epsilon(t)=\epsilon_B(t)\vartheta(t)$, as in (U1). The normalized function $U$ has divisor $\sum_t^*\epsilon(t)[T_t]$. Put $f=d\log U/\omega$. It is even and $f\omega$ has simple poles with residues $\epsilon(t)$. Translation by either physical order-two point $4C_+$ or $4C_-$ negates $f$, by the original sixteen odd–odd order-eight weights.

## The native formal coefficient

Let $p=\pi\beta$ be sufficiently large in the fixed ray, $A$ primitive in $B[\pi]$, and let $\lambda=(\alpha)$ be an auxiliary prime away from $pF$, with primitive point $C$. Set $Z=\beta C$, $A'=\beta A$. The prime-to-$p$ level, including $C$, is unramified at the physical $\pi$-place. The first formal division extension has ramification index $p-1$. Choose $t$ with $\omega=(1+O(t))dt$. The element $t_{A'}$ is a uniformizer. Choose integers $r_a=a^{-1}\bmod p$ for $a\in\mathbf F_p^\times$ with exact sum zero. Then in the local splitting field
$$
 \prod_{a\ne0}U(Z+aA')^{r_a}
 \equiv 1+(p-1)t_{A'} f(Z)\pmod {t_{A'}^2}. \tag{1}
$$
The factor at $Z$ cancels by the zero sum. Each $t_{aA'}=a t_{A'}+O(t_{A'}^2)$; translation gives precisely the indicated invariant derivative. The tame poles and zeros do not reduce to $Z$. A principal unit that is a $p$th power has zero first grade in this field. Thus, for each fixed $p$, the actual inverse research Teichmüller component before taking the norm by $H'$ is nonzero at all but finitely many auxiliary primes: the reduction of $f$ has its specified residues and a finite zero set, while $Z$ retains its exact auxiliary order. Applied at $Z=O$, (1) and the rank-two base augmentation in (U1) give $f(O)=0\bmod\pi$ for infinitely many primes of the fixed ray. Hence $f(O)=0$ in characteristic zero.

Let $\ell:(\mathcal O_K/\lambda)^\times\to\mathbf F_p$ be a surjection, $H'=\ker\ell$. If $p\parallel N\lambda-1$ and the two original residual Frobenius eigenvalues at $\lambda$ are both $-1$, the augmentation Smith argument of (U1)–(U3) applies to the physical elliptic unit on this ray. For $s\ge4$, restrict its coefficient quotient $\mathbf F_p[X]/X^3$ to the full marked splitting field. It becomes the actual sum of Kummer classes with group-ring weights $(1+X)^{\ell(h)}$. Taking their first principal-unit coefficients by (1) gives
$$
 S_i(Z)=\sum_{h\in(\mathcal O_K/\lambda)^\times}
 {\ell(h)\choose i}f(hZ)=0,\qquad 0\le i\le2. \tag{2}
$$
The opposite Shapiro convention changes $\ell$ to $-\ell$, preserving this collection of three equations. Fixed smoothing and the $\beta$-factor have unit augmentation as in (U1). No inverse restriction or $p$-index norm is taken here. For $\Psi_j(X)=\prod_{\ell(h)=j\,/\,\{\pm1\}} (X-x(hZ))$, using one representative per pair, the short model $\omega=dx/(2y)$ gives the same rows as
$$
 S_i=-4\sum_{T/\{\pm1\}}\epsilon(T)y(T)\sum_j {j\choose i}
             \frac{\Psi_j'(x(T))}{\Psi_j(x(T))}. \tag{3}
$$
Indeed $f(P)=2\sum_{T/\{\pm1\}}\epsilon(T)y(T)/(x(P)-x(T))$, by residues, evenness and $f(O)=0$. All original labels remain, and the supports are disjoint.

## The actual dual frame

Use $A_\Lambda=\operatorname{area}(\mathbf C/\Omega\mathcal O_K)/\pi$ and $e_n(P,Q)=\exp(n(z_P\bar z_Q-z_Q\bar z_P)/A_\Lambda)$. With $P_0=\Omega/D$, the finite Gauss factor is
$$
 \mathfrak g=\sum_t^*\epsilon(t)e_D(P_0,T_t)=40\delta=F . \tag{4}
$$
In fact the additive phase is $\exp(2\pi i\operatorname{Tr}(t)/280)$, using the basis $1,(1+\delta)/2$. At $8$ the two quadratic Gauss factors have product $+8$, with their additive coordinates both multiplied by $35^{-1}=3\bmod8$. At $5$ the quadratic norm lift from $\mathbf F_5$ to $\mathbf F_{25}$ gives $-5$ by the quadratic Hasse–Davenport identity, since $56^{-1}=1\bmod5$. At $7$ the actual additive parameter is $2\cdot40^{-1}=6\bmod7$, giving $(6/7)\delta=-\delta$. These are the factors of the genuine character; $\epsilon(\bar t)=\epsilon(t)$.

Use the reduced Kronecker kernels $K(z,w)$, periodic in $w$, and $K^*(z,w)$, periodic in $z$, with the residue-one conventions of (N14) for E63. For a split $\lambda=(\alpha)$ of norm $q$ and $B'\in B[\bar\alpha]$, $B'\ne O$, the function $\sum_{P\in B[\alpha]}e_q(P,B') f(W+P)$ equals $\alpha\sum_t^*\epsilon(t)K(\alpha(W-T_t),\alpha B')$. Their residues at $W=T_t-P$ agree; translation by $B[\alpha]$ has the same nontrivial character on both sides, killing any regular constant difference. At $W=O$ choose the lift of $B'$ with $qz_{B'}\in D\Lambda$. The elementary factor between $K$ and $K^*$ is one, since each $DT_t$ is in $\Lambda$. In the resulting expression reindexing $T_t$ by $\alpha T_t$ contributes $\epsilon(\alpha)^{-1}$. The elliptic function $\mathcal F(Y)=\sum_t^*\epsilon(t)K^*(-T_t,DY)$ has residues at $Y=\Omega b/D$ equal to $(\mathfrak g/D)\epsilon(b)$ for $b$ primitive modulo $F$, and zero otherwise, by the primitive finite Fourier transform. To see the phase at such a pole, the change $DY\mapsto DY+\Omega b$ multiplies the principal part by $e_D(\Omega b/D,T_t)$. Both $\mathcal F$ and $(\mathfrak g/F)f([D/F]Y)$ are negated by the same physical order-two translation $4C_+$. For the first, this follows from its additive phase at $D(4C_+)$: the dual order-two coordinate is paired with an odd coordinate of every primitive $T_t$. For the second, $D/F=-\delta$ acts as the identity on the order-two point. Their difference has zero residues and only simple potential poles, so it is constant and thus zero. Consequently
$$
 \sum_{P\in B[\alpha]}e_q(P,B')f(P)
       =\alpha\epsilon(\alpha)^{-1} f([\alpha/F]B'). \tag{5}
$$
Here division by $F$ on the indicated prime-to-$F$ torsion means the actual inverse isogeny. The zero argument follows from the full norm and $f(O)=0$.

For an inert rational auxiliary prime $q$, one uses instead $\lambda=(q)$, the complete plane $B[q]$, its alternating pairing of order $q$, and $B'\in B[q]$. Use $K(q(W-T_t),B')$ with $qz_{B'}\in D\Lambda$ in the same residue argument. Thus the two appropriate changes in (5) give
$$
 \sum_{P\in B[q]}e_q(P,B')f(P)
       =q\epsilon(q)^{-1}f([F^{-1}]B'). \tag{6}
$$
The $q^2$-Weil pairing restricts trivially to $B[q]\times B[q]$ and cannot be used in this formula. The finite transforms (5)–(6) are algebraic identities at disjoint labels and reduce at the research place.

## The inert rational auxiliary retains just the second norm-circle moment

Take $q$ inert in $K$ and $p\parallel q-1$, away from the fixed bad places. There are infinitely many such $q$ for fixed $p$ by Dirichlet. At $\lambda=(q)$ the original sign is $\epsilon(q)=(q/7)=-1$: the other two finite characters take value $+1$ on $q^2$. Its residual Frobenius and the Tate dual both have value $-1$. This is the same acyclic auxiliary local situation as in (U3); it involves a ray of residue cardinality $q^2$ with complete cyclic multiplicative group.

Choose an $\mathcal O/q$-generator $Z$ of $B[q]$ and set $\psi(h)=e_q(hZ,Z)$, a nontrivial additive character of $\mathbf F_{q^2}$. The adjoint of $b$ in the pairing is $\bar b$. The order-$p$ quotient is $\ell(h)=\ell_q(Nh)$, where $\ell_q:\mathbf F_q^\times\to\mathbf F_p$ is surjective, and $\ell$ is invariant under conjugation. Set $M_i=\sum_{u\ne0}{\ell(u)\choose i}\psi(u)$. For $h\ne0$ additive change of variable gives
$$
 \sum_{b\ne0}\ell(b)\psi(\bar b h)=M_1+\ell(h),\qquad
 \sum_{b\ne0}{\ell(b)\choose2}\psi(\bar b h)
  = M_2-(M_1+1)\ell(h)-{\ell(h)\choose2}.
$$
The point $h=0$ contributes zero by $f(O)=0$. Multiply (6) by these weights and sum over $b$. The scaling $b\mapsto F b$ on its right adds only lower binomial rows. The zeroth row is zero independently of any bad assumption, by the full norm. Since $q\epsilon(q)^{-1}=-q=-1\bmod p$, the linear row satisfies $S_1=-S_1$, hence always vanishes. With both lower rows zero, the second equation is an equality of $-S_2$ with itself. The genuinely sufficient finite test that remains is therefore
$$
 \sum_{t\in\mathbf F_q^\times}{\ell_q(t)\choose2}
       \sum_{Nh=t} f(hZ)\ne0\quad\hbox{in characteristic }p. \tag{7}
$$
Neither (5) nor (6) proves this nonvanishing.

## What a fixed auxiliary tower actually detects

J. Lamplugh, *An analogue of the Washington–Sinnott theorem for elliptic curves with complex multiplication I*, JLMS 91 (2015), 609–642, doi:10.1112/jlms/jdv004, §2 and Theorem 5.1 with its following remark (pp. 625–626), fixes split auxiliary $q$ and allows a fixed twist on $V_q=\mu_{q-1}$ while varying sufficiently deep characters of $U_q=1+q\mathbf Z_q$. Here the principal character is trivial and the needed jet arises from the order-$p$ quotient of $V_q$. Theorem 4.9 does give nonvanishing of appropriate fixed sums of independent Teichmüller pullbacks at sufficiently deep points. For the original quotient the extra norm at depth $n$ is exact:
$$
 \sum_{R\in B[\lambda^{n-1}]} f([h]C_n+R)
 =\alpha^{n-1}\epsilon(\alpha)^{-(n-1)} f([h]C_1),\qquad
 C_1=[\alpha^{n-1}]C_n.
$$
This follows by differentiating the full normalized $U$-distribution. It takes the deep raw evaluations back to the original first layer. Lamplugh's theorem does not decide (7) or the two positive split-prime rows of (2).

# R17 — The first-division CM quotients are exactly the first zeros of the fixed period, with an entrywise trace formula

**已证明；中间进展。** Fix $a\in\{1,3,137,219\}$, $A=-a^2$ and the fine marked Weierstrass chart $E_t:y^2=x^3+Ax+t$ with differential $dx/(2y)$ at the actual marked canonical Frobenius lift. At any sufficiently large inert $p$, write $M=p+1$, $e^M=p$, $v(p)=1$. Let $t_C$ be the actual normalized parameter of the quotient by each of the $M$ cyclic lines of the source $p$-torsion. Use exactly the algebraic eigenframe and labeling of the [mother two-resonance calculation](../../../rank2-sha-infinitely-many-p/results/R1082-the-first-two-resonances-of-the-actual-isogeny-row-are-two-central-cm-jets-of-linear-weight.md), [matched 219/3 calculation](../../Astra-ShaPair-4ec5e805-20261203/results/R4-e219-e3-matched-central-squareclasses-and-original-row.md) and [whole short block](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md). The coefficient field $K$ is unramified, enlarged for the fixed tame marks. On the chart put $z(t)=-27t^2/(4A^3)$ and
$$
 B(t)={}_2F_1(1/12,5/12;1/2;z(t)),\qquad
 U(t)={}_2F_1(7/12,11/12;3/2;z(t)).
$$
Both converge for $v(t)>0$.

**Theorem.** The zeros of $B$ on the closed disk $v(t)\ge1/M$ are exactly the $t_C$, and they are simple. For every $F\in\mathcal O_K[[t]]$, every integer $n\ge0$ with
$$
 2(n+M)<p^2-1-M,
$$
one has a characteristic-zero difference in $p\mathcal O_K$:
$$
 [t^n]\frac{F(t)}{B(t)}-
       \sum_C F(t_C)(1-z(t_C))U(t_C)t_C^{-n}\ \in\ p\mathcal O_K.  \tag{1}
$$
The two individual terms can both have denominators. The difference is integral in the stated stronger sense. In particular, for a finite collection $F_i\in\mathcal O_K[[t]]$, integers $u_i\ge0$ with every $u_i+u_j$ in range, the fixed local coefficient matrix
$$
 K_{ij}=[t^{u_i+u_j}]\,F_i(t)F_j(t)/B(t)
$$
differs entrywise by $p\mathcal O_K$ from a matrix of characteristic-zero rank at most $M$ on the actual line nodes. The $F_i$ can be chosen over a fixed global marked germ and conjugated simultaneously with its Frobenius marking. Integrality of all entries of $K$ is required to state a residual rank bound without rescaling. In particular it holds if all $u_i+u_j<M$.

### Exact identification of every marked point

The true Hecke operator on the fine chart has pullback $J\mapsto a(t)J(A_\alpha(t))$, $A_\alpha\in t\mathcal O_K[[t]]$. The mother result proves the precise identities $A_\alpha(t_C)=t_{\alpha C}$ and $\lambda_C a(t_C)=\alpha\lambda_{\alpha C}$. Indeed the characteristic-zero isogeny square induces $E/C\to E/\alpha C$, and relative Frobenius conjugates the reduced Gaussian action to the endomorphism $[\bar\alpha]$ specifying this étale branch. The prime-to-$p$ kernel is its unique lift. Because $\alpha\equiv1$ at the full tame marking, the transported level is exactly the chosen one. The chart's unique unit fourth-root scaling at the marked origin fixes $a_4=A$, with the fine level removing any residual $1728$ automorphism. Thus the first equality is in this very coordinate. In particular $A_\alpha^M(t_C)=t_C$, since the residue of $\alpha^M$ belongs to $\mathbf F_p^\times$ and preserves each line.

Take $\gamma=\bar\alpha/\alpha$ as there with angular residue of order $M$ and $v(\langle\gamma\rangle-1)=1$. Then $\gamma^M\ne1$. The characteristic-zero eigenframe satisfies $X=tU/B$ and $X(A_\alpha)=\gamma X$. After $M$ iterations and clearing denominators we get the identity of formal series
$$
 A_\alpha^M(t)\,U(A_\alpha^M(t))B(t)=
 \gamma^M\,t U(t) B(A_\alpha^M(t)).
$$
The superindex on $A_\alpha$ here denotes iteration. Its series preserves the closed disk. Both $B(ey)$ and $U(ey)$ are restricted integral series by the coefficient bounds of R5. We may evaluate the cleared identity at $t_C$, giving $(1-\gamma^M)t_CU(t_C)B(t_C)=0$. The first factor is nonzero, $v(t_C)=1/M$, and $U(t_C)$ has residue one by R5. Hence $B(t_C)=0$ exactly, with no evaluation of the period-ratio series at a pole. The reductions of $t_C/e$ are the $M$ distinct nonzero multiples $D_a^{-1}\zeta$, $\zeta\in\mu_M$. Since $\overline{B(ey)}=1-D_a^2y^M$, Weierstrass preparation in the Tate algebra shows that the $M$ listed zeros exhaust the disk and are simple.

### A larger annulus and its integral positive coefficients

Let $\theta=2/(p^2-1-M)<1/M$, and choose a geometric radius $v(t)=\theta$. Write $b_n=[t^n]B(t)$. The period estimate R5 gives $v(b_n)\ge-\lfloor\log_p(n+1)\rfloor$; its scaled first-disk formula also gives $v(b_n)\ge0$ for $n<M$ and $v(b_M)=-1$. At $v(t)=\theta$ the $M$-th monomial strictly dominates every other one. For $n<M$ compare $0$ with $-1+M\theta<0$. For $M<n<p^2-1$, compare $-1+n\theta>-1+M\theta$. For $n\ge p^2-1$, put $k=\lfloor\log_p(n+1)\rfloor\ge2$. Then $(n-M)\theta>k-1$: this follows at $k=2$ from $(p^2-1-M)\theta=2$, and the successive minimal values $p^k-1-M$ increase by at least $p^2(p-1)$ for each unit increase of $k$. The same dominance holds for $\theta\le v(t)<1/M$ since for $n>M$ the weighted gap increases and the constant coefficient first ties at $1/M$. Thus the closed disk $v(t)\ge\theta$ contains no extra zeros, and on its boundary $v(B)=-1+M\theta$.

Put $\mathcal P(t)=\sum_C F(t_C)/(B'(t_C)(t-t_C))$. Then $H=F/B-\mathcal P$ is analytic on this larger closed disk by removal of the simple poles. Equivalently apply Weierstrass division after clearing the monic product over the nodes. On its boundary $\mathcal P$ expands only in negative powers, using $|t_C|<|t|$. Consequently the nonnegative Laurent coefficient $H_n$ is the nonnegative Laurent coefficient of $F/B$. The Gauss coefficient estimate there gives
$$
 v(H_n)\ \ge\ 1-(M+n)\theta.
$$
All $H_n$ belong to $K$ because the true node set is Galois stable (also the complete zero set of $B$ on the disk), and $F,B$ are defined over $K$. For $n$ in the theorem's range this valuation is strictly positive, hence at least one. Taking the expansion of $\mathcal P$ at the origin yields $[t^n](F/B)=-\sum_C F(t_C)t_C^{-n-1}/B'(t_C)+H_n$.

The Wronskian identity is
$$
 B(t)(tU(t))'-(tU(t))B'(t)=(1-z(t))^{-1}.
$$
Indeed the two functions solve the pullback of the same Gauss hypergeometric equation, whose Wronskian in $z$ is proportional to $z^{-1/2}(1-z)^{-1}$; multiplication by $dz/dt$ and the initial value $1$ give the displayed identity. Thus $-1/(t_CB'(t_C))=(1-z(t_C))U(t_C)$ at every actual node. This proves (1). Taking $F=F_iF_j$ gives the claimed separable trace by using row factors $t_C^{-u_i}F_i(t_C)$ and the displayed common diagonal weights. Rank at most $M$ holds in characteristic zero even if individual row factors have denominators.

### Exact differential multipliers of the original finite Fourier row

Use the original source-to-target differential multiplier $\lambda_C$ in the primitive marked frame. Since $a(t)q(A_\alpha(t))=\bar\alpha q(t)$, we have $B(A_\alpha(t))=a(t)B(t)/\bar\alpha$. Combining with $X(A_\alpha)=\gamma X$ and canceling the common nonzero formal factor gives the exact formal identity
$
 A_\alpha(t)U(A_\alpha(t))=\frac{a(t)}{\alpha}\,tU(t).
$
It converges on the closed first disk. At the actual nodes the isogeny square gives $\lambda_C a(t_C)=\alpha\lambda_{\alpha C}$. Thus $\lambda_C/(t_CU(t_C))$ is constant along $C\mapsto\alpha C$. The angular generator makes this action transitive, so there is a common $L_{a,p}\in K^\times$ with
$
 \lambda_C=L_{a,p}\,t_CU(t_C)\qquad\text{for all }C.
$
Indeed the quotient is invariant also under the Galois action over the unramified field of the framed source and target; it is a unit since $v(\lambda_C)=v(t_C)=1/M$ and $U(t_C)$ is a unit. Taking $\lambda_C/s_C\equiv-1$ and $t_C/s_C\equiv D_a^{-1}$ gives $\bar L_{a,p}=-D_a$. In the notation of the mother calculation, $\theta(C)=s/s_C$, $N=p^2-1$, and $H_a=\sum_C\theta(C)\lambda_C F_a(t_C)/(Ns)$ for the original odd section. Therefore
$
 H_a=\frac{L_{a,p}}{N}\sum_C \frac{t_C}{s_C} U(t_C)F_a(t_C).
$
Relative to the quadrature weights in (1), its additional node factor is $t_C/[s_C(1-z(t_C))]$. This is an exact identity with the original cyclic subgroups and primitive differential. Its residue is constant, whereas its higher digits are part of the arithmetic weights.

The trace formula applies without any hypothesis on either Tate–Shafarevich group. It does not by itself supply greater rank loss when the original central digit vanishes.

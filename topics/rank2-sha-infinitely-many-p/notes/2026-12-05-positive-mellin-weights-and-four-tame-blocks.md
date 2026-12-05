# Two positive weights and the four blocks of the positive tame coordinate

Let $E:y^2=x^3+17$, $e=p-1$, $h=e/6$, $t=-x/y$, $z=17/y^2$ and $J(z)=z(1-z)^2/17=t^6$. Write $w(t)=\int_O^t\varpi$, $H(z)=w(t)/t$, and let $t(w)=\sum_{n\ge1}C_n w^n$ be the inverse formal series, with $C_1=1$. The $\mu_6$ symmetry gives $C_n=0$ unless $n\equiv1\bmod6$. All these statements are formal germs in characteristic zero.

Write $\mu$ and $\mathcal M(k)$ for the actual original R1142 measure and its unit Mellin branch, and $\tau_k=\sum_{a=1}^{p-1}\omega_p(a)^k\zeta_p^a$. For $k=1,2$ one has
$$
 \mathcal M(k)=\frac{b^{-k}}{\tau_k}
        \sum_{a\ne0}\omega_p(a)^k(D_\varpi^k g)([a]T).
$$
Indeed $D^k g$ is the Amice transform of $b^k x^k\,d\mu$. The complete Fourier sum over $a$ vanishes on multiples of $p$, and at a unit $x$ equals $\omega_p(x)^{-k}\tau_k$. The sum has $v_p(\tau_k)=1-k/e$. To see this from $\zeta_p=1+\lambda$, expand $\sum_a\omega_p(a)^k(1+\lambda)^a$. Up to degree $e-k-1$ the coefficients $\sum_a \omega_p(a)^k{a\choose j}$ are divisible by $p$, by polynomial degree and the prime-field sum of powers. The constant is exactly zero. At degree $e-k<p$ the leading monomial $a^{e}/(e-k)!$ survives with unit sum. Higher terms have larger valuation.

R1142's double zero gives, for units $k$ in $\mathbb Z_p$,
$$
 \frac{\mathcal M(k)}{k^2}\equiv\frac{p^2}2 A_2+k\frac{p^3}6A_3\pmod{p^4}.
$$
Consequently $\mathcal M(e)/e^2$ is congruent to $(2-e)\mathcal M(1)+(e-1)\mathcal M(2)/4$, hence to $3\mathcal M(1)-\mathcal M(2)/2$. The final substitution costs $p\big(\mathcal M(2)/4-\mathcal M(1)\big)\in p^4$. Thus the two fixed positive weights retain the full original derivative, whose unit factor in R1142 is $b^e/(1-\pi^p/p)$.

## The actual positive eigenparameter

In the formal group over $\mathbb Z_p$, define
$$
 W_p(t)=\frac1e\sum_{u\in\mu_e}u^{-1}[u]_E(t).
$$
The series $[u]_E(t)$ is integral, since the integral endomorphisms $[n]_E$ converge coefficientwise as $n\to u$ in $\mathbb Z_p$. Indeed each coefficient is a polynomial over $\mathbb Q_p$ in $n$, from the formal identity $[n]_E(t)=t(nw(t))$. Thus $W_p(t)=t+O(t^2)$, and $W_p([a]T)=\omega_p(a)W_p(T)$ for all $a$ prime to $p$. The ratio $W_p(t)/t$ is invariant under $\mu_6$ and is integral in $z$ because $t^6=J(z)$ changes parameter with unit linear term at the selected $p$.

Applying the exact finite character projection in the formal series variable $w$ gives
$$
 \frac{W_p(t)}t =
 \sum_{d\ge0} C_{1+de} J(z)^{dh} H(z)^{1+de}
 \quad\text{in }\mathbb Q_p[[z]].
$$
Only $d=0,1,2,3$ contribute to degrees $<4h$. The polynomial
$$
 P_p(z)=[z^{<4h}]\sum_{d=0}^3 C_{1+de}\,J(z)^{dh}\,H(z)^{1+de}
$$
has rational coefficients and is $p$-integral. Define $\widetilde W(P)=t(P)P_p(z(P))$. Then $v_p(\widetilde W(P)-W_p(t(P)))\ge4+1/e$ at every nonzero formal division point. This uses integrality of the full character projection and $v_p(z(P))=1/h$. It makes no substitution of $T$ into a composition of the logarithm and its inverse outside the convergence range of the inverse. In particular $P_p\bmod z^h$ is precisely $H\bmod z^h$. On the residual degree-$h$ invariant special fibre it is the common first layer; the other three summands are the genuine corrections in the specified blocks.

For $k=1,2$ the unweighted trace $B_k=\sum_{P\ne0\in E[\pi]}(D^k g)(P)\widetilde W(P)^k$ lies in $K$. Since $g$ has order six at $O$ and good integral expansion, $v_p((D^kg)(P))\ge(6-k)/e$. Replacing the $k$th power of $\widetilde W(P)$ by that of $W_p(P)$ costs valuation at least $4+k/e$ before multiplication. The sum of the errors has valuation at least $4+6/e$ and belongs to $K_\mathfrak p=\mathbb Q_p$ by local Galois covariance. Hence
$$
 B_k\equiv b^k\tau_k W_p(T)^k\,\mathcal M(k)\pmod{p^5}.
$$
The explicit factor $b^k\tau_k W_p(T)^k$ has valuation one. Four-digit relative interpolation of the linearizer therefore suffices for the five raw digits of the trace, by the last rounding argument. The rational polynomial has prime-dependent blocks; this gives no common small-height four-digit linearizer yet.

## A uniform bound allowing polar order comparable to $p$

Suppose a window trace function has only fixed prime-to-$p$ torsion poles, and has integral Laurent coefficients in good local algebraic parameters at the selected $p$. Write $a$ for its maximum pole order. With the partial fractions notation for the fixed-support window note,
$$
 u_{B,j}=\operatorname{Res}_B(w_B^{j-1}G\varpi),\qquad w_B=\int_B\varpi.
$$
A coefficient of $u^n$ in $w_B$ has denominator dividing $n$ in the local integer ring. Since $(p-1)v_p(n)\le n-1$, the denominator loss in a coefficient of degree at most $a-1$ of the product $w_B^{j-1}$ is at most $\lfloor(a-j)/(p-1)\rfloor$. The other loss from the normalized kernel $Z_j(-\pi B)$ is at most $\lfloor(j-1)/(p-1)\rfloor$ by the factorial denominator and integral derivatives at the fixed prime-to-$p$ points (with the finite exclusions for $Z_1$). Thus
$$
 v_\mathfrak p\big(\pi^j u_{B,j} Z_j(-\pi B)\big)
 \ \ge j-\left\lfloor(a-1)/(p-1)\right\rfloor.
$$
For $a=O(p)$ the window still has a bounded number of columns after a fixed ray partition; for the five raw digits the possible nonsuppressed terms have $j\le4+\lfloor(a-1)/(p-1)\rfloor$. The term $p c_m$ in the trace remains separate. This observation permits wider windows, at the cost of a larger fixed number of columns.

## A single trace for the exact valuation inequality

Put $Y_k=B_k/p$ and $u_k=b^k\tau_k W_p(T)^k/p$, units for $k=1,2$. The congruences above give $Y_k\equiv u_k\mathcal M(k)\bmod p^4$. In the residue field, $bW_p(T)/(\zeta_p-1)=1$ since the linear terms of $W_p(t)$ and $\eta(t)$ are $t$ and $bt$. Write $\lambda=\zeta_p-1$. Then $p/\lambda^e=\prod_{a=1}^{e}(1-\zeta_p^a)/\lambda^e$ reduces to $\prod_a(-a)=-1$. The leading-coefficient calculation for $\tau_k$ above gives $\tau_k/\lambda^{e-k}\equiv e/(e-k)!$ in the residue field. Wilson's theorem yields $u_1\equiv1$ and $u_2\equiv-2$. These residues hold modulo $p$ in the completed unramified coefficient ring: inertia acts on $W_p(T)^k$ by $\omega_p^k$ and on $\tau_k$ by $\omega_p^{-k}$, and $b$ is unramified.

Since $\mathcal M(2)/4-\mathcal M(1)\in p^3W$, if $v_p\mathcal M(1)=2$ then $3Y_1+Y_2/4\equiv\mathcal M(1)\bmod p^3$ and both this quantity and the original moment have valuation two. If $v_p\mathcal M(1)\ge3$, then also $v_p\mathcal M(2)\ge3$, so
$$
 3Y_1+Y_2/4\equiv3\mathcal M(1)-\mathcal M(2)/2
 \equiv\mathcal M(e)/e^2\pmod{p^4}.
$$
The double zero exhausts these two cases. We obtain a single fixed-field inequality equivalent to the complete original sufficient test,
$$
 v_{\mathfrak p}D_\varpi^{p-2}S(O)<4
 \quad\Longleftrightarrow\quad
 v_{\mathfrak p}\left(\sum_{0\ne P\in E[\pi]}
 \big(12\widetilde W(P)Dg(P)+\widetilde W(P)^2D^2g(P)\big)\right)<5.
$$
The equivalence concerns the threshold. When the first normalized moment has valuation two, its higher numerical digit may still depend on the units $u_k$.

## Sources

- [R1142, The original fourth digit is a ramified elliptic-unit logarithm](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md), for the original measure, the rank-two Mellin cancellation and the formal-period normalization.
- [R1139, One fixed rational elliptic unit has the original CLS derivative](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), for the original rational primitive and its sixfold symmetry.
- [A fixed-field Hecke trace for the complete original fourth digit](2026-12-05-a-fixed-field-hecke-trace-for-the-original-fourth-digit.md), for the four-digit negative-weight trace and its finite pairing calibration.
- [Fixed polar support for one window of original Hecke traces](2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md), for the fixed-support partial fractions, distribution and constant column.

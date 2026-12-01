# The primitive supersingular Mellin moment and the finite order of the original arithmetic zero

**已证明。** 原第一分点积分严格等于原完整椭圆单位的 Schneider–Teitelbaum 分布在单位群上的二阶对数矩，比例因子为 $pN^2/2$。第一分点归一与平滑原临界值之间的周期因子有确定极限 $p$。对每个充分大的惰素数，原权一算术点的真实解析零阶有限，并且至少等于原通常 Selmer 余秩。所得有限阶的上界仍须控制到二才能解决无穷素数问题。

Use $q=p^2$, $N=q-1$, the original complete unit $g$, strict formal group $\mathscr F$, logarithm $z$, and the normalized moments $A_{p^a}(g)$ of [the arithmetic-point first-division disk formula](R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md). Let $\Phi$ be the unramified quadratic $p$-adic field and let $\Omega$ be a Lubin–Tate period for a primitive character of the dual Tate module. Work over $\mathbf C_p$. For any actual local norm-coherent $u$ put $f_u=(d\log u/dz)_0$, where the subscript on this function means its unit-scalar tame component. In other words use the $\omega$-component of the differential and divide by $dz$. It is rigid analytic on the open formal disk: $u$ and $u^{-1}$ are integral and the invariant differential in the strict coordinate is integral with unit constant term and integral inverse.

By Schneider–Teitelbaum's Fourier isomorphism there is a unique locally $\Phi$-analytic distribution $\mu_u$ on the additive group $\mathcal O_\Phi$ whose Fourier transform is $f_u$. Its evaluation character near zero has Taylor expansion $\exp(\Omega xz(w))$. Thus, for $n\ge0$ divisible by $N$,
$$
 \mu_u(x^n)=n!\,\Omega^{-n}h_{n+1}(u).
$$
Translation through a point $t\in\mathscr F[p]$ multiplies the character kernel by its value at $t$. Summing all $q$ translations gives $q\,1_{p\mathcal O_\Phi}(x)$ by perfect finite additive duality. The unprojected Coleman norm, differentiated in the invariant frame, says that this full translate-sum of $f_u$ is $-p f_u([-p]w)$; the same identity holds after the displayed tame projection. Multiplication by $[-p]$ on the Fourier coordinate is pushforward under multiplication by $-p$ on the additive group. Uniqueness of the Fourier transform therefore gives a literal distribution equality
$$
 \mu_u|_{p\mathcal O_\Phi}=-p^{-1}[-p]_*\mu_u.
$$
These steps use Theorems 2.3 and 3.6, Lemma 4.6, the support criterion preceding Proposition 5.1, and its Mellin comparison in Schneider–Teitelbaum, *p-adic Fourier theory*, Documenta Math. 6 (2001), 447–481. The local Fourier theorem suffices on the original base-changed formal disk; no global splitting hypothesis on a further conductor field is being introduced. [Authors' paper](https://arxiv.org/pdf/math/0102012)

For $x\in\mathcal O_\Phi^\times$ write $\langle x\rangle$ for its principal-unit part. Set
$$
 M_u(U)=\mu_u(1_{\mathcal O_\Phi^\times}\exp(NU\log\langle x\rangle)).
$$
This is rigid analytic on $|U|\le1$. Indeed, on each residue class of units the logarithm of the principal unit is analytic in its coordinate on $p\mathcal O_\Phi$ with supremum norm at most $p^{-1}$. The character expansion in $U$ converges in the fixed Banach space of functions analytic on those finitely many balls, on which the locally analytic distribution is continuous. At $m=p^a$ the integral exponent $Nm$ is even and the distribution identity gives
$$
 M_u(m)=(1+p^{Nm-1})(Nm)!\,\Omega^{-Nm}h_{1+Nm}(u),
 \qquad
 M_u(0)=(1+p^{-1})a_1(u).                                       \tag{1}
$$
The Euler factor is from the entire additive subgroup $p\mathcal O_\Phi$ on this differential; it is not inserted into the primitive local unit of the determinant theorem.

Consequently $A_m(u)=J_m M_u(m)$ for every $u$, with
$$
 J_m=\frac{p^{m-1}\Omega^{Nm}}
 {(1+p^{Nm-1})(Nm)!\binom{qm-1}{m-1}}.
$$
The scale has the exact limit
$$
 \lim_{a\to\infty}J_{p^a}=p .                                   \tag{2}
$$
For this step alone take $\beta\equiv1\bmod p$ satisfying $\beta^N=1+p$. The polynomial $u(w)=\beta-w$ is an actual norm-coherent principal unit since the product of $\beta-y$ over $[-p]y=[-p]w$ is $[-p]\beta-[-p]w=\beta-[-p]w$. Its $a_1=-1/\beta$ is nonzero. The first-division sphere computation on this unit gives $\lim A_m(u)=(p+1)a_1(u)$, whereas (1) and analytic continuity give $\lim M_u(m)=(1+p^{-1})a_1(u)$. Division proves (2). A change of the primitive generator of the dual Tate module scales $\Omega$ by a unit of $\mathcal O_\Phi$, whose $Np^a$-th powers tend to one. The test polynomial is used only for the common scalar.

For the original marked elliptic unit, $M_g$ is a *nonzero analytic function on that very disk*. At $U=1$ its moment involves $h_q(g)$ by exactly (1) with $Nm=N$, or directly by the same distribution identity. The smoothing factor is nonzero for this positive index. The unchanged classical Hecke value in [the complete logarithmic comparison](R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md) is nonzero by the absolutely convergent Euler product at index $q>2$. This verifies nonidentity on the same $\omega$-component without changing fields or omitting the fixed markings.

Let $e=\operatorname{ord}_{U=0}M_g$, which is finite. Its leading coefficient is $p^{-1}\lim A_{p^a}(g)/p^{ae}$ by (2). The arithmetic-point minor and finite-row comparison in the linked first-division formula gives $e\ge r$, where $r$ is the usual rational Selmer corank. Indeed if $e<r$, the asymptotic expansion through $e$ there would give zero for the same limit, contradicting the analytic leading coefficient. In particular $M_g(0)=M'_g(0)=0$ and
$$
 \lim_{a\to\infty}\frac{A_{p^a}(g)}{p^{2a}}
 =\frac p2M_g''(0)
 =\frac{p N^2}{2}\,\mu_g\!\left(1_{\mathcal O_\Phi^\times}
                          (\log\langle x\rangle)^2\right).
$$
This identifies the endpoint integral with the true primitive Mellin moment at the arithmetic point. Finiteness of $e$ supplies no uniform upper bound $e\le2$.

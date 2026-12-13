# An exact unpowered doubling law and an integral torsion-label coordinate at one fixed external place for every large split study prime

On $A=E_{225}$ keep the [two original chord values](2026-12-13-two-unpowered-chord-values-generate-the-full-ordinary-division-field-over-the-original-graph-base-at-its-exact-degree.md), but mark their division points coherently as $Q,2Q$. Write $[N]Q=P$, $W_0=[N]U$ of fixed old prime order $\ell\ge7$, $R=W_0+P$, and normalize the simple-pole section as before. For every nontorsion $P$ and $S\in A[N]\setminus\{O\}$ one has the **unpowered** equality
$$
 \frac{\beta_S(2P;2Q)}{\beta_S(P;Q)^2}
       =\frac{x(S-R)-x(P)}{x(R)-x(P)} .                                \tag{1}
$$
The right side is invariant under every simultaneous change $(Q,2Q)\mapsto(Q+T,2Q+2T)$. As a function of the label $S$, this exact correction separates the entire $N$-torsion whenever $[2N]R\ne O$ and the formula is regular. The assertion applies over residue fields as well. The bound on collisions for arbitrary independent root choices is unnecessary for the coherent evaluations in (1).

## The root of unity is exactly one

For indeterminate $P$ set
$$
              f_P(X)=\frac{x(X-R)-x(P)}{x(R)-x(P)} .
$$
Its divisor is $[W_0]+[W_0+2P]-2[R]$ and $f_P(O)=1$. This follows from the two points above $x(P)$ under the degree-two quotient. It follows by Weil reciprocity that the two sides of (1) have the same $N$-th power, as rational functions of $Q$ with $P=[N]Q$. Their quotient is a constant in $\mu_N$ since the function field is a field. At $Q=O$ both chord ratios are one: the section is finite and nonzero at $U$ because $W_0\ne O,S$. As $P\to O$, the pole $x(P)$ dominates the other terms in both numerator and denominator of $f_P(S)$ since $W_0\ne O,S$. Its value there is also one. This proves (1) with the specified phase. For independent choices the same formula is multiplied by the character of their discrepancy.

Over any field of characteristic different from two the value of $f_P(S)$ gives $x(V)$ with $V=S-R$. Its two possible lifts are $V,-V$. Since $[N]V=-[N]R$, exactly one sign works if $[2N]R\ne O$. There is even a rational inverse on these points. The function $y([N]V)/y(V)$ is fixed by negation, hence is a rational function $H_N(x(V))$. At the specified points $V,[N]V$ are affine and neither is two-torsion. Consequently
$$
          x(V)=x(P)+(x(R)-x(P)) f_P(S),\qquad
          y(V)=\frac{y(-[N]R)}{H_N(x(V))},\qquad S=V+R .               \tag{2}
$$
Every denominator in (2) is a unit whenever the stated inequalities hold on a good special fiber and the coordinates of $P,R,V$ reduce to affine points with $x(R)\ne x(P)$. The assertion for $H_N$ follows by taking its value as the ratio of the two regular nonvanishing $y$-coordinates on that fiber, or by specializing the multiplication functions there when $N$ is prime to the residue characteristic.

## One fixed inert place and two fixed rational shifts

Fix an old torsion point $U\in A[\ell]$ of exact order $\ell$. Choose a good inert rational $q$ with $q\ne2,3,\ell$, arithmetic Frobenius over the unique $\mathfrak q$ of $K$ acting on $A$ in the special fiber as $[-q]$, and $-q\not\equiv1\bmod\ell$. Also require that some fixed original nontorsion $P_1\in A(\mathbf Q)$ have order greater than two in the reduction. There are infinitely many such choices: at good inert primes the trace of Frobenius over $\mathbf F_q$ is zero by CM, so its square is $[-q]$ on $A/\mathbf F_{q^2}$. The condition modulo $\ell$ and inertness hold on a nonempty Dirichlet progression, and the order condition excludes only finitely many primes, by good reduction of the distinct points $P_1,[2]P_1$ away from $O$.

For every sufficiently large strong split $p$ and $N=p^b$, the prime $\mathfrak q$ splits completely in the graph field $L=K((\psi_A/\bar\psi_A)\bmod N)$ since $[-q]$ is scalar. Let $Y^0$ be the centered original numerator in $A(L)$, take any specified place over $\mathfrak q$, and put
$$
                  P_j=Y^0+[jN]P_1,\qquad j=1,2.
$$
Both points are nontorsion by the negative graph involution on $Y^0$ and rationality of $P_1$. For at least one $j$ the reduction of $P_j$ is not $O$, since $[N]P_1$ remains nonzero after excluding the finitely many prime factors of the fixed order of $\bar P_1$. Each $P_j$ reduces over $\mathbf F_{q^2}$ whereas $\bar W_0$ does not. Thus for $R=W_0+P_j$ one has
$$
             (\operatorname{Fr}_{q^2}-1)\bar R=[-q-1]\bar W_0
$$
of exact order $\ell$. In particular $[2N]\bar R\ne O$. For a choice with $\bar P_j\ne O$, neither $\bar R=\pm\bar P_j$ nor $\bar R=\bar S$ is possible by the Frobenius and order conditions. The value in (1) is a unit: its numerator could vanish only at $\bar S=\bar W_0$ or $\bar W_0+[2]\bar P_j$, and both of the latter have a nonzero old component, as witnessed by $\operatorname{Fr}_{q^2}-1$. The same conditions supply integral recovery by (2) for every $S$ simultaneously. Using both fixed shifts in the table avoids making a global choice of a different rational point at every $p$.

For a doubly primitive label and $d=\operatorname{ord}_\ell(-q)$, the remaining residue extension generated by the single correction over the residue field of $L(U)$ has exact degree
$$
                          \operatorname{ord}_{N}((-q)^d).
$$
Indeed the residue field before adjoining $S$ is $\mathbf F_{q^{2d}}$ and its Frobenius acts on $S$ as that scalar. Formula (2) identifies its entire residue field with that of the correction. This works for every depth, including when the displayed order grows with $b$.

## Which part of the full degree a fixed place can see

Let $\mathfrak l$ be any fixed good prime of $K$. At all sufficiently large study primes the genuine [one-sided strict rational Kummer field](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) splits completely over the full torsion field at every place above $\mathfrak l$, at all depths. To see this, exclude the residue characteristic and the primes dividing the norm of $\bar\psi_A(\mathfrak l)-1$, a fixed nonzero algebraic integer. In the one-sided affine Kummer action on the rational reference class, the Frobenius then has linear part $u$ with $u-1$ a unit. Any affine transformation $x\mapsto ux+t$ in this finite module is conjugate by translation to $x\mapsto ux$, by solving for its unique fixed point. Taking the Frobenius power that fixes the full torsion makes this linear action the identity and therefore also makes its affine action the identity. The Kummer extension is unramified here. This proves the complete splitting also on its genuine shortened subextension.

Consequently the local degree at the fixed inert place reads the entire torsion label through an explicit unit. Any finite list of fixed good places gives trivial relative Frobenius over the full torsion for all sufficiently large study primes, independently of the original usual primary. Obtaining the additional global degree in the preceding paper still requires information beyond these residue degrees.

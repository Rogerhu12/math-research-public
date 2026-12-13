# R3161 — A nonzero first derivative reading of the original primary obstruction over the Eisenstein integers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md)。以下保留全部证明正文。

# A nonzero first derivative reading of the original primary obstruction over the Eisenstein integers

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and $G$ the [fixed marked elliptic function and measure](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md). Use $\partial$ dual to $dz=dx/(2y)$. Let $p=\pi\bar\pi$ be a sufficiently large split prime with $\pi=\psi(\mathfrak p)$ connected, $D=(\mathcal O_K/\pi)^\times=\mathbf F_p^\times$, $e=p-1$ and $\omega:D\to\mu_e$ the Teichmüller lift in the marked embedding. Fix any $J\in K(A)$ with simple zero at $O$ and only simple torsion poles. One can take $J=-x/y$.

For a fixed positive integer $b$ clearing old denominators, put
$$
 W_a=\frac b\pi\sum_{T\in A[\pi]\setminus\{O\}}J(T)(\partial G)([a]T),
 \qquad W(\chi)=\sum_{a\in D}\chi(a) W_a.                       \tag{1}
$$
Every $W_a$ is in $\mathcal O_K$. The true reading $W(\omega)$ is a **nonzero** algebraic integer with
$$
 v_\pi W(\omega)=v_\pi C_p(p)\ \ge\
 2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty],        \tag{2}
$$
where $C_p$ is the original trivial tame series with $[1+p]=1+X$. All archimedean conjugates of $W(\omega)$ have absolute value $O(p^{3/2}\log p)$. For every integer $m\ge1$ there are lifts $\beta_a\in\mathcal O_K$, $|\beta_a|\ll p^{m/2}$, $\beta_a\equiv\omega(a)\bmod\pi^m$, giving a **nonzero**
$$
 H_m=\sum_a\beta_a W_a\in\mathcal O_K,\quad
 |H_m|\ll p^{1+m/2}(\log p)^{3/2},\quad
 \min(v_\pi H_m,m)=\min(v_\pi C_p(p),m).                           \tag{3}
$$
In particular $m=4$ and $\pi^4\nmid H_4$ suffice for finiteness of the entire usual primary because positive excess corank is even. The test needs one derivative, no reference point and no Jacobi sum. It uses the full characteristic-series divisibility. In contrast, the [two-weight calculation](../notes/2026-12-13-two-small-positive-weight-moments-and-one-tame-jacobi-carry-give-a-quadratic-first-layer-test-for-the-original-ordinary-critical-value.md) extracts information from a single critical value.

## Integrality and the exact positive-weight identity

The full sum in (1) is fixed by Galois over $K$. At the old finite places choose good models after potential good reduction. All nonzero study labels have exact order $p$ on reduction there, disjoint from the fixed old poles. Fixed vertical denominators are therefore sufficient. Elsewhere away from $p$ the same disjointness applies. At the places over $p$ the reductions have order $p$ or one and again avoid all poles. At $\pi$ all $T$ reduce to $O$, so every summand has strictly positive valuation. Since the sum is in $K$, its valuation there is at least one, proving the assertion with a fixed $b$.

Choose one generator $T_0$, and in the ordinary formal torus let $1+u=\exp(\eta z)$ as a formal identity, $\eta$ an unramified unit. Write $\zeta=1+u(T_0)$, a primitive $p$th root. If $\mu$ has Amice transform $G$ in this coordinate, then
$$
 \begin{split}
 W(\omega)&=\frac b\pi
 \left(\sum_{j\in D}\omega(j)^{-1}J([j]T_0)\right)
 \left(\sum_{j\in D}\omega(j)\partial G([j]T_0)\right),\\
 \sum_{j\in D}\omega(j)\partial G([j]T_0)
 &=\eta\,\tau(\omega)\int_{\mathbf Z_p^\times}\langle x\rangle\,d\mu(x)
 =\eta\,\tau(\omega) C_p(p),\qquad
 \tau(\omega)=\sum_{j\in D}\omega(j)\zeta^j .
 \end{split}                                                        \tag{4}
$$
The first identity reindexes $T=[j]T_0$. The second differentiates by $\eta(1+u)d/du$ and uses the finite Fourier transform, zero on nonunits. No exponential is evaluated on the boundary to obtain $\zeta$.

The first parenthesis has valuation $1/e$: the linear coefficient in $\zeta-1$ is a unit by $J'(O)\ne0$ and $\sum\omega(j)^{-1}j\equiv-1\bmod p$. The same argument gives valuation $1/e$ for $\tau(\omega^{-1})$, so $\tau(\omega)\tau(\omega^{-1})=-p$ gives $1-1/e$ for the other Gauss sum. This proves equality in (2). For the inequality use the [one-sided comparison, including the translation of the origin](../notes/2026-12-13-one-study-prime-elliptic-unit-logarithm-at-inverse-weight-bounds-the-original-usual-corank-and-gives-the-augmentation-of-every-angular-table.md) and the rank and parity in J. Coates, Z. Liang and R. Sujatha, *Tate Safarevich groups of elliptic curves with complex multiplication*, 2009, [Theorem 2.5 and (31), (32), (37)](https://arxiv.org/pdf/0901.3832#page=7). In particular $X^{2+t_p}\mid C_p(X)$ integrally for the usual excess $t_p$.

## The boundary Hecke value cannot vanish

We justify the boundary case of the [higher derivative resolvent argument](../notes/2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md). Use $\Lambda=\Omega\mathcal O_K$ and $G(Z)=f^{-1}\sum_{d\bmod f} t(d)E_1^*(Z+\Omega d/f)$, with primitive finite mark $t$ extended by zero and $t(u)=u$ for $u\in\mu_6$. Choose $T_0=\Omega/\pi$ in a complex embedding fixing $K$. For any complex character $\chi$ satisfying $\chi(u)=u$ on the reduced units, the second parenthesis with $\chi$ replacing $\omega$ equals
$$
 -\frac1f\left(\frac{f\pi}\Omega\right)^2 t(\pi)^{-1}\chi(f)^{-1}
 \lim_{s\downarrow0}\sum_{(a,f\pi)=1}
        \frac{t(a)\chi(a)}{a^2|a|^{2s}}.                              \tag{5}
$$
Indeed, for a fixed shift $w$ the sums of $(w+\lambda)^{-2}|w+\lambda|^{-2s}$ over the lattice tend to $\wp(w)$. The unshifted sum excluding zero vanishes by sixfold symmetry and the difference converges absolutely, uniformly for $0\le s\le1/2$ in the tail by the derivative bound $O(|\lambda|^{-3})$. This is the required derivative with a minus sign, since the completion term has zero holomorphic derivative. For $s>0$ use the Chinese remainder theorem with residue $\pi d+fj\bmod f\pi$. The extra scale to the power $2s$ tends to one.

The series in (5) is six times the incomplete Hecke series at $1+s$ of the unitary character $\xi((a))=t(a)\chi(a)(|a|/a)^2$. It is well-defined because of the unit condition and class number one. Here is a direct nonvanishing argument. Both $\xi$ and $\xi^2$ have ideal partial sums $O_{p}(\sqrt X)$ up to norm $X$: in every residue class modulo $f\pi$ compare the corresponding angular function on the disk with its integral divided by the covolume. The angular integral vanishes, boundary cells cost $O_p(\sqrt X)$ and the gradient $O(1/r)$ gives the same total error off the central cells. Thus both series are holomorphic near one. For $\sigma>1$ the product
$$
 \zeta_K^{(f\pi)}(\sigma)^3 |L^{(f\pi)}(\sigma,\xi)|^4
                 |L^{(f\pi)}(\sigma,\xi^2)|
$$
is at least one by taking Euler logarithms and using $3+4\cos v+\cos(2v)\ge0$. The first zeta factor before cubing is $O_p((\sigma-1)^{-1})$ by lattice counting. A zero for $\xi$ at one is impossible. The marked character has exactly the required unit restriction, and the other parenthesis was already proved nonzero locally. This proves nonvanishing of (2) for every sufficiently large split prime.

## Short simultaneous lifts

For the complex grid $\Omega\mathcal O_K/\pi$ modulo $\Lambda$ the distance from each fixed old pole is $\gg p^{-1/2}$ and the number of labels in a disk of radius $r$ is $O(1+pr^2)$. The first statement follows on multiplying by the fixed pole order and $\pi$. Dyadic annuli yield
$$
 \sum |J(T)|^2\ll p\log p,\qquad
 \sum |J(T)|\ll p,\qquad
 \sum|\partial G(T)|\ll p\log p .
$$
The same estimates hold on the conjugate grid. The factorization in (4) gives the claimed house bound. By the triangle inequality in $\ell^2(D)$, writing the sum as a linear combination of permutations of the $J$ row with weights from the derivative row,
$$
                      \|W\|_2\ll p(\log p)^{3/2}.
$$
For each $a$ take four representatives in the required class modulo $\pi^m$ forming a fundamental parallelogram around zero. A convex combination gives mean zero and all are $O(p^{m/2})$. Take independent choices with these weights. Then $\mathbf E|H_m|^2\ll p^m\|W\|_2^2$, so some choice meets (3). It can also be made by conditional expectations. If its sum is zero, change one representative by $\pi^m$ at an index with $W_a\ne0$, which exists by (4) and (5). This preserves the bound and the congruence. The size in (3) leaves open divisibility by $\pi^4$ at $m=4$, since the complex spacing of that ideal is $p^2$.

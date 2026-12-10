# Ordinary Euler separation, algebraic independence and full support of the physical inert ratio

**Theorem (proved).** Fix a sufficiently large inert study prime $p$ for the original pair $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$ on $E_1:y^2=x^3+1$. Write $F_p=D_C/D_V$ for their actual bounded angular ratio, and $X=1+T$. On $|T|_p<1$ the family
$$
                 \big\{ F_p(\xi X-1):\xi\in\mu_{p^\infty}\big\}
                                                               \tag{1}
$$
is algebraically independent over $\mathbf C_p(X,\log X)$. In particular the restriction of the measure of $F_p$ to **every** nonempty disk in $\mathbf Z_p$ is nonzero. At any one finite level the transforms of these restrictions are themselves algebraically independent over the same field.

This concerns a single original ratio at one study prime. The auxiliary primes below vary independently of that prime. The argument uses only algebraic horizontal jets at the study prime; no comparison of logarithmic derivatives between two completions is needed.

## Removing one connected Euler term

Use $K=\mathbf Q(\sqrt{-3})$ and the rigidified line $\mathcal L_M=\mathcal O(M[O])$ for even $M$ as in [the raised-section construction, (1)–(4)](2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md). Let $S$ be an algebraic global section, and $h_n(S)=n![z^n]S_{\rm hol}(z)$ in the reduced additive frame. Choose a split prime $\ell=a\bar a$ prime to $6M$, and use an embedding at $\pi=\bar a$, so $[\pi]$ is connected on the special fiber and $a$ is a unit. Suppose
$$
 W_M(a)S=\pi^{-1}\operatorname{Tr}_{[\pi]}[a]^*S=\eta S .
$$
For each class $c\bmod(\ell-1)$ there is a continuous function $Z_{S,c}$ on $\mathbf Z_\ell$ satisfying
$$
 Z_{S,c}(n)=\Omega^n h_n(S)
      \left(1-\frac{\eta}{a}\left(\frac{\pi}{a}\right)^n\right)
 \quad(n\ge0,\ n\equiv c\bmod\ell-1),                               \tag{2}
$$
where the unit $\Omega$ is common to all sections.

Here are details including the descent scalar. Over the completed maximal unramified ring identify the ordinary formal group with $\widehat{\mathbf G}_m$ by $\iota$, with $\log_E\iota(T)=\Omega\log(1+T)$. Indeed the dual of its connected height-one divisible group is étale and becomes constant over this strictly henselian ring; dualizing compatible generators gives the identification. The action of $\mathcal O_K$ is through the chosen embedding by the differential. In the parameter $t=-x/y$, the normalized reduced sigma series has $\sigma(t)/t$ integral with unit constant term. This follows from B. Mazur, W. Stein and J. Tate, [*Computation of p-adic Heights and Log Convergence* (2006), Theorem 1.3](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/Computation-of-p-Adic-Heights-and-Log-Convergence.pdf#page=4): the order-three automorphism, defined over $\mathbf Z_\ell$, takes the unique correction constant to its product by a nontrivial cube root, hence the constant is zero. Write $S_{\rm hol}=\sigma^M f_S$ with $f_S$ an algebraic elliptic function of pole order at most $M$ at zero and no other poles. Its expression in the basis of $x^i,x^iy$ of pole order at most $M$ shows that the formal expansion
$$
                  \Phi_S(T)=S_{\rm hol}(\Omega\log(1+T))
$$
has bounded coefficients. This uses the composition as a formal identity at zero; the bounded series, not a substitution in an additive germ of limited radius, gives the function on the entire open disk. It is the Amice transform of a bounded measure $\mu_S$ on $\mathbf Z_\ell$, since its coefficients prescribe the integrals of the binomial basis. Its $n$th moment is $\Omega^n h_n(S)$.

Denote evaluation in this ordinary frame at a formal point $x$ by $\Phi_S(x)$. The rigidified equal-degree identification of the two pullbacks is identity in their pulled-back frames on the formal disk. In fact in the reduced additive frames the two automorphy factors agree: their Hermitian forms scale by the same norm, and the even power removes the sign. The identity of frames takes value one at zero, so it is the rigidified identification. Equivalently the quotient of the corresponding powers of $\sigma(az)$ and $\sigma(\pi z)$ is elliptic and gives the identification in meromorphic coordinates with the leading factors accounted for. The identity of frame multipliers at the level of formal series over the algebraic coefficient field therefore holds in the ordinary disk frames, which are analytic and nowhere vanishing there by the sigma calculation. All points $D\in E[\pi]$ are in this disk. Evaluating the trace over $[\pi]x$ uses the same output frame on each branch:
$$
 \Phi_{W_M(a)S}([\pi]x)
     =\pi^{-1}\sum_{D\in E[\pi]}\Phi_S([a](x+D)).
$$
As $[a]$ is a formal automorphism permuting the kernel, this yields
$$
 \frac1\ell\sum_{D\in E[\pi]}\Phi_S(y+D)
                   =\frac{\eta}{a}\Phi_S([\pi/a]y).                \tag{3}
$$
On the multiplicative disk the average is translation by all $\ell$th roots of unity. It restricts $\mu_S$ to $\ell\mathbf Z_\ell$ by finite Fourier inversion, while the right side scales the argument of the measure by $\pi/a$ with the displayed scalar. Integrating $t^n$ over the complement gives (2), with
$$
 Z_{S,c}(s)=\int_{\mathbf Z_\ell^\times}
                       \omega_\ell(t)^c\langle t\rangle^s\,d\mu_S(t).
$$
In particular the connected trace removes one oriented factor; there is no square in (2).

## A common set of algebraic samples

Choose any distinct $\xi_1,\ldots,\xi_d\in\mu_{p^k}$, $k\ge1$. Put $r=p+1$, $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$. It has infinite order since $v_p(g-1)=1$. Choose $h\ge k+1$, $N=p^h$, $M=90N^2$, and $\zeta$ of order $p^{2h-1}$. Write $\chi_j$ for the tame-trivial norm-one character modulo $N^2$ taking $g$ to $\zeta\xi_j$. Use the same marked point for all the raised sections $C_j=C_{\chi_j}, V_j=V_{\chi_j}$ in the cited construction. For $n\ge0$ divisible by $r$,
$$
    h_n(V_j)\ne0,\qquad R_{j,n}:=\frac{h_n(C_j)}{h_n(V_j)}
                               =F_p(\xi_j\zeta g^n-1).             \tag{4}
$$
All entries on the left are algebraic in a common number field. After omitting finitely many $n$ we have all $R_{j,n}\ne0$. Indeed $F_p$ is not the zero function, for instance by the [positive primitive layers](2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md) and the original interpolation, and each sequence of arguments is injective and lies in a compact subset of the disk. Alternatively the original nonzero positive horizontal weights already give nonidentity. Let $\mathcal A$ be the set of all sufficiently large multiples of $r$.

Fix an old ray class of generators modulo $180$ on which the two old eigenvalues $\nu_C,\nu_V$ differ by a nontrivial cube root. Simultaneously prescribe $a\bmod N^2$ so that $a/\bar a=g\bmod N^2$ (take $1+p\sqrt{-3}$ there). There are infinitely many split prime generators in this combined class by the prime ideal theorem in ray classes; exclude primes dividing $6Mr$ or the numerator or denominator ideals of $g$. For each such $a$ the eigenvalues in (2) are
$$
        A_j=\nu_C\chi_j(g)^{-1},\qquad B_j=\nu_V\chi_j(g)^{-1}.
$$
The $2d$ constants are fixed as $a$ varies, and pairwise distinct: the $\chi_j(g)$ are distinct and a nontrivial cube root has order prime to $p$. They are roots of unity. Put
$$
 m_j(v)=\frac{1-B_jv}{1-A_jv},\qquad
                  v_{a,n}=\frac{\bar a^n}{a^{n+1}} .
$$
Then on each residue class $c$ as in (2), for $n\in\mathcal A$ in that class,
$$
 R_{j,n}=\frac{Z_{C_j,c}(n)}{Z_{V_j,c}(n)}m_j(v_{a,n}).            \tag{5}
$$
All denominators and numerators here are nonzero, since $v_{a,n}$ has strictly positive valuation at $\pi$.

## Infinitely many tangent directions at the same point

Consider any polynomial $P(Y,L,U_1,\ldots,U_d)$ over $\overline{\mathbf Q}$ satisfying
$$
            P(g^n,n,R_{1,n},\ldots,R_{d,n})=0
                          \qquad(n\in\mathcal A).                  \tag{6}
$$
For each auxiliary $a$ and each $n\in\mathcal A$ it follows that
$$
 P\left(g^n,n,\left(R_{j,n}\frac{m_j(v)}{m_j(v_{a,n})}\right)_{j=1}^d\right)
                          =0\quad\text{in }\overline{\mathbf Q}(v). \tag{7}
$$
Indeed embed (6) at $\pi$, fix $c$ and substitute (5), replacing $v_{a,n}$ by a free variable $v$. The other factors extend continuously in $s\in\mathbf Z_\ell$ after clearing denominators: $n$ becomes $s$, and $g^n$ becomes $\omega_\ell(g)^c\langle g\rangle^s$ since $g\in\mathbf Q_\ell^\times$ is a unit. Multiply by sufficiently high powers of all $Z_{V_j,c}(s)(1-A_jv)$ to obtain a polynomial $\sum_i f_i(s)v^i$ with continuous coefficients. For any $s$ one can approach it by $n\to+\infty$ in $\mathcal A$ congruent to $c$ modulo $\ell-1$, provided the class occurs. This is the Chinese remainder theorem since $\ell\nmid r(\ell-1)$. Along these indices $v_{a,n}\to0$ at $\pi$. Thus $f_0(s)=0$ everywhere. Divide out $v$, which was nonzero at every sample, and repeat to obtain $f_i=0$ for all $i$. Specializing at the given $n$ and undoing the nonzero factors proves (7) by injectivity of the embedding on algebraic numbers. Treating each occurring $c$ separately is essential: **the set of indices in (7) does not shrink when the auxiliary prime varies**.

Fix now $n\in\mathcal A$. Differentiate (7) in $v$ at $v=v_{a,n}$. Its derivative is the value at $v_{a,n}$ of the single rational function
$$
 \sum_{j=1}^d R_{j,n}\,
             P_{U_j}(g^n,n,R_{1,n},\ldots,R_{d,n})
       \left(\frac{A_j}{1-A_jv}-\frac{B_j}{1-B_jv}\right).         \tag{8}
$$
As $a$ runs over generators of distinct prime norms, the $v_{a,n}$ are pairwise distinct by their divisors in $K$, with no poles of (8) among them. Hence (8) vanishes identically. Reading its poles at $1/A_j$ and using $R_{j,n}\ne0$ proves (6) with $P$ replaced by each $P_{U_j}$.

If a nonzero relation (6) existed, one of least total $U$-degree would thus have degree zero in all $U_j$, in characteristic zero. But the sequences $n^b(g^i)^n$ for distinct pairs $i,b\ge0$ are linearly independent on this tail of an arithmetic progression. Indeed the shift by $r$ has distinct eigenvalues $g^{ir}$ on the separate polynomial blocks, and subtracting the corresponding scalar lowers the degree on exactly that block, acting invertibly on the others. The individual powers of $n$ are independent on the progression. This proves that (6) has only the zero solution.

For any finite list of monomials used in (6) the evaluation matrix has algebraic entries and full column rank, witnessed by a finite minor. The same holds over $\mathbf C_p$ in the marked embedding. In a putative polynomial relation between (1), $X$ and $\log X$, evaluate at $X=\zeta g^n$. This replaces the two additional variables by $\zeta g^n$ and $n\log g$ respectively, where $\log g\ne0$. These invertible rescalings and (4) contradict the finite-minor assertion. Clearing denominators proves the theorem over the stated field.

## The individual cylinders

For $b\bmod p^k$ the restricted transform is
$$
          F_{k,b}(X)=\int_{b+p^k\mathbf Z_p} X^t\,d\mu_F(t)
           =p^{-k}\sum_{\xi^{p^k}=1}\xi^{-b}F_p(\xi X-1).
$$
This is an invertible linear change of all $p^k$ translates, proving the last assertion and full support. Moreover each fixed restriction has nonzero values at all sufficiently deep primitive roots: its expansion at $X=1$ is nonzero with bounded coefficients in a discretely valued finite coefficient field, so the first coefficient of minimal valuation dominates for $|X-1|_p<1$ sufficiently close to one. The assertion is uniform over the finitely many disks of any *fixed* depth. It does not bound this threshold as the depth varies. In particular nonzero restrictions need not have nonzero total mass or first moment, and (1) does not assert nonvanishing of $F_p'(0)$.

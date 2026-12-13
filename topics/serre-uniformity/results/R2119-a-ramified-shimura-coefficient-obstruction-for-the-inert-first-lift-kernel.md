# A ramified Shimura coefficient obstruction for the inert first-lift kernel

Let $p>37$, $K=\overline{\mathbf F}_p$, $h=(p-1)/2$ and $p^*=(-1)^h p$. Let $S_a$ be the level-one cusp space of weight $a$ over $K$. Write $\mathcal K\subseteq S_{p-1}$ for the space of $f$ whose first lift
$$
              U_f(E)=(\theta(E)f(x)-\partial f(x))/\beta_x
$$
kills all inert CM traces. Take the Hasse invariant $H$, $B=\partial H$, $\beta_x=B(x)$, the framed supersingular classes $\mathscr S$ and the interpolation
$$
                    g_f(x^\varphi)=\beta_x^2f(x)
$$
as in [the crystalline correction formula](R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice.md). Here $\varphi$ acts only on the framed curve. Use $w_x=|\operatorname{Aut}(x)|$.

Write $\mathcal B$ for the reduction over $K$ of the full Fourier-integral lattice at $p$ in the characteristic-zero plus cusp space $S^+_{h+1/2}(\Gamma_0(4))$. For $\psi=\sum b_n q^n\in\mathcal B$ put
$$
          \mathcal S\psi=\sum_{m\ge1}\left(
               \sum_{d\mid m} d^{p-2} b_{p(m/d)^2}\right) q^m .
                                                                    \tag{1}
$$

**Theorem (proved).** This is a Hecke-equivariant map to $S_{p-1}$. For $f\in\mathcal K$ and every $\psi\in\mathcal B$ one has
$$
             \sum_{x\in\mathscr S}
                    \frac{g_f(x)(\mathcal S\psi)(x)}
                         {w_x\beta_x^2}=0 .                         \tag{2}
$$
For each joint prime-to-$p$ Hecke system $\mathfrak m$,
$$
         \dim_K\mathcal K_{\mathfrak m}
                         \le \dim_K(\ker\mathcal S)_{\mathfrak m},   \tag{3}
$$
using generalized eigenspaces. In particular every system in $\mathcal K$ has a nonzero simultaneous eigenvector $\psi\in\mathcal B$ of that system with
$$
                        b_p=0 .
$$
On simultaneous eigenvectors this is equivalent to $b_{pm^2}=0$ for every $m\ge1$. Thus nonvanishing of the one coefficient $b_p$ on every nonzero simultaneous eigenvector would give $\mathcal K=0$. No nonvanishing hypothesis or semisimplicity is used in (2) or (3).

## 1. The ramified index

We use W. Kohnen and D. Zagier, [*Values of L-series of modular forms at the center of the critical strip*, Invent. Math. 64 (1981), (1), (2), (4)](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01389166/fulltext.pdf#page=2). The characteristic-zero modified Shimura map of fundamental discriminant $p^*$ has the inner sum in (1) with $d^{p-2}$ replaced by
$$
                       (p^*/d)d^{h-1}
$$
using the Kronecker symbol, including at two. This reduces to (1) since $(p^*/d)=(d/p)$, including zero for $p\mid d$. The map commutes with Hecke, and on a corresponding eigenform gives $b_p$ times the normalized integral-weight eigenform.

For clarity one may take a finite extension of $\mathbf Q_p$ containing the coefficients of an algebraic eigenbasis on both sides, then extend residue scalars to $K$. The Fourier-integral lattices are full by bounded denominators at tame level. For half-integral weight one can multiply by a power of $\vartheta=\sum_{s\in\mathbf Z}q^{s^2}$ to get integral even weight, clear denominators on the proper tame model and use that $\vartheta$ has constant one at infinity. Integrality at infinity gives integrality on the model by the expansion principle and irreducibility as in [the inert trace form theorem, §1](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). Reduction injects into series by the definition of the full lattice. These lattices are Hecke stable. For instance the coefficient at $n$ of the prime operator on the plus space is
$$
     b_{\ell^2 n}+\left(\frac{(-1)^h n}{\ell}\right)\ell^{h-1}b_n
                       +\ell^{2h-1}b_{n/\ell^2}
$$
at allowed indices, taking the last coefficient to be zero for a nonintegral or disallowed index. This follows also at $\ell=2$ from (2) of Kohnen–Zagier on an eigenbasis by writing $(-1)^h n=D u^2$ with $D$ fundamental. The second term uses the Kronecker symbol.

The classical plus-space correspondence identifies the two characteristic-zero Hecke modules. Consequently $\mathcal B$ and $S_{p-1}$ have the same prime-to-$p$ composition multiplicities. Indeed the characteristic polynomials of finite linear combinations of the integral Hecke operators agree before reduction, and one can separate the finitely many joint residual systems by one such combination over $K$.

## 2. A cusp form of weight $p-1/2$

For $\psi\in\mathcal B$ the series
$$
                        A=\sum_{n\ge1}b_{pn}q^n
$$
is a cusp form of weight $p-1/2$ on $\Gamma_0(4)$ with the ordinary theta multiplier in that weight. Its support is in $0,1$ modulo four since $p\equiv(-1)^h\bmod4$.

Indeed use $L_v=\partial_v+vB/H$ of the inert trace form theorem, increasing the weight by two at each step and acting on expansions as $\Theta=q\,d/dq$. In weight $v=p/2$ the first step has no pole at supersingular points since $v=0$ in $K$. Each subsequent step increases the pole bound by at most one, and all steps preserve cusp vanishing. Thus
$$
                H^p\psi-H^{p-2}L^{p-1}\psi
$$
is a holomorphic cusp form of weight $p(p-1/2)$ with expansion $A(q^p)$. Divide by $\vartheta^{p(2p-1)}$. The quotient is a modular function with zero differential by the expansion at infinity, hence a $p$th power over $K$. Multiply the root function by $\vartheta^{2p-1}$. This is cuspidal by orders and has expansion given by inverse Frobenius on the coefficients of $A$. Applying coefficient Frobenius gives the asserted form. This argument does not need a lifting theorem for arbitrary half-integral weight forms over $K$.

## 3. The constant coefficient and two residue computations

For $f\in\mathcal K$ use the polynomial $P(J)$ and weak weight-$3/2$ Zagier form $G$ of [the ramified trace theorem](R2119-vanishing-of-all-the-ramified-coefficients-of-a-first-lift-zagier-representative.md), reduced modulo $p$. In particular $G$ vanishes at every supersingular point of level four. In the Serre parameter $z$ at a framed supersingular point we have
$$
                P(J)=\frac{g_f(x)}{\beta_x}z+O(z^2),
             \qquad H=\beta_x z+O(z^2).                           \tag{4}
$$
These are the first-order terms of that theorem. The product
$$
                          V=AG/H
$$
has weight two and trivial multiplier, with poles allowed only at cusps. Its expansion has no term of index $2$ modulo four since $G$ is supported on $0,3$ modulo four and $H$ has expansion one.

We verify that $[q^0]V=0$. The missing class gives
$$
                      \sum_{j=0}^3(-1)^j V(\tau+j/4)=0 .
$$
This identity holds on a common level of two-power order by the expansion principle. Pull back the differential by $\tau\mapsto-1/(4\tau)$ and take constant coefficients at infinity. Write $c_\infty,c_0,c_{1/2}$ for the three residues in local cusp parameters, so the width at zero is included. The four matrices in the weight-two slash action with determinant factor are
$$
                        M_j=\begin{pmatrix}j&-1\\4&0\end{pmatrix}.
$$
For $j=0$ the constant is $c_0$ by width four. For $j=2$ it is $c_{1/2}$ since
$$
        M_2=\begin{pmatrix}1&0\\2&1\end{pmatrix}
                     \begin{pmatrix}2&-1\\0&2\end{pmatrix}
$$
and the width there is one. For $j$ odd write $M_j=\gamma_j\left(\begin{smallmatrix}1&r\\0&4\end{smallmatrix}\right)$ with $jr\equiv-1\bmod4$ and $\gamma_j\in\Gamma_0(4)$. The constant is $c_\infty/4$. Thus $c_0+c_{1/2}=c_\infty/2$. Their sum with $c_\infty$ is zero by the residue theorem on $X_0(4)$, proving the claim.

Write $P(J)=\sum_{1\le m<p}u_m J_m$ using the monic Faber functions $J_m=q^{-m}+O(q)$. This is possible since the constant of $P(J)$ at infinity is zero. The negative part of $G$ is
$$
                 -\sum_{1\le m<p} u_m \sum_{r\mid m}r q^{-r^2}.
$$
Indeed by D. Zagier (2002), [*Traces of singular moduli*, §6, Theorem 5(ii)–(iii), (16)–(19)](https://people.mpim-bonn.mpg.de/zagier/files/tex/TracesSingModuli/fulltext.pdf#page=10), the trace form for $J_m$ can be taken as $-\sum_{r\mid m} r g_{r^2}$ where $g_{r^2}$ has sole negative term $q^{-r^2}$. Equivalently this is the negative Hecke translate of $g_1$ by the recurrence for $g_D$ in that proof.

Put $C=\mathcal S\psi$. As $A$ is cuspidal, the constant computation becomes
$$
    0=-[q^0]V=\sum_{1\le m<p}u_m\sum_{r\mid m} r b_{pr^2}
             =\sum_{1\le m<p}u_m m[q^m]C
             =[q^0]P(J)\Theta C .                                 \tag{5}
$$
The middle equality is exactly (1) with $r=m/d$ and $m<p$.

Now use the level-one differential $P(J)\,d(C/H)$. Its cusp residue is zero by (5), since $H$ has expansion one. Its only remaining possible poles are supersingular. By (4) the residue in a framed parameter at $x$ is
$$
                         -g_f(x)C(x)/\beta_x^2 .
$$
Summing on a fine auxiliary level and cancelling the common factor gives the weights $1/w_x$ as in [the complementary bracket theorem, §1](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md). This proves (2).

## 4. The system-by-system obstruction

The supersingular pairing of $S_{p-1}$ with $S_{p+3}$ used in (2) is perfect by that same theorem. Under it the adjoint of $T_\ell$ on $S_{p-1}$ is $\ell^{-2}T_\ell$ on $S_{p+3}$ for $\ell\ne p$, by reversing the normalized isogeny. The interpolation $f\mapsto g_f$ is a linear isomorphism by evaluation, and $T_\ell g_f=\ell^2 g_{T_\ell f}$ by (13) of the crystalline correction formula and $\beta_{x/C}=\ell\beta_x$. Thus (2) uses a perfect Hecke self-adjoint pairing on two copies of $S_{p-1}$. Distinct generalized systems are orthogonal. Since $\mathcal K$ is Hecke stable, its dimension on each system is at most the dimension of the cokernel of (1) there. This equals the dimension of the kernel there by §1.

Every nonzero such kernel contains a simultaneous eigenvector. On eigenvectors $b_p=0$ forces $\mathcal S\psi=0$, since a level-one cusp eigenform of weight $p-1$ with zero first coefficient has all coefficients away from multiples of $p$ zero by the good Hecke recursions. The valence bound then forces it to vanish. Finally triangular inversion in (1) shows that $\mathcal S\psi=0$ is equivalent on all of $\mathcal B$ to vanishing of every $b_{pm^2}$.

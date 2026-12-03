# R48. A linear Coleman test and the full first-order Witt character of the original source

**已证明（中间进展）。**

Use R20's fixed CM and Weil frames, the strict LT parameter $w$, $\Phi=\mathbf Q_{p^2}$, $q=p^2$, and $N=q-1$. For a good inert $p$ as in R43 and R47 let $X_d$ be the genuine first source for either $d=137,219$. For either principal coordinate $T_j$, let $\mathcal W_{d,j}(z)\in\mathcal O$ denote the vector of R43 closed-point values over all exterior functionals: uniquely, for each $\mathbf Z_p$-linear $\lambda:\mathcal O\to\mathbf Z_p$, its image under $\lambda$ modulo $p^h$ is the R43 Witt character with the $j$th first binomial weight, at $z\in k_s=\mathbf F_{q^s}$. Here the closed-point value is taken over the indicated field, without normalizing by $s$. This vector exists by linearity in $\lambda$ at each precision and compatibility. We give its exact formula. In the unramified coefficient field $B_s/\Phi$ put $\Phi_0(t)=t^q-pt$ and let
$$
 \Phi_0^{\circ s}(\beta_z)=\beta_z,\qquad
                  \bar\beta_z=z^{-1}\quad(z\ne0).
$$
The notation $\phi$ below means the nonidentity coefficient automorphism of $\Phi/\mathbf Q_p$. Then
$$
 \mathcal W_{d,j}(z)
     =\phi\!\left(\beta_1\,\mathrm{Tr}_{B_s/\Phi}(\beta_z^{-1})\right)
          \mathcal W_{d,j}(1),\qquad \mathcal W_{d,j}(0)=0.                  \tag{1}
$$
On the right the point $1$ is evaluated over $k$; $\beta_1^N=1+p$, $\beta_1\equiv1\bmod p$. The factor in (1) is multiplied **inside** any exterior $\lambda$. Neither a complex nor a Lubin–Tate period enters the comparison.

For any $z\ne0$ the polynomial defining $\beta_z$ has derivative $-1$ modulo $p$ at the given residue; Hensel gives its unique lift. Uniqueness also gives $\Phi_0(\beta_z)=\beta_{z^q}$, and unramified arithmetic $q$-Frobenius acts by that same permutation. Set $w_n=w(P_n)$ and $\beta_{z,n}=\beta_{z^{q^{-n}}}$, the negative power meaning inverse finite-field Frobenius iteration. The units $V_{z,n}=\beta_{z,n}-w_n$ satisfy
$$
 \operatorname{Norm}_{B_s L_{n+1}/B_s L_n}(\beta_{z,n+1}-w_{n+1})
             =\Phi_0(\beta_{z,n+1})-w_n=V_{z,n},
$$
by the monic minimal polynomial of $w_{n+1}$. Units here may be replaced by their principal parts; prime-to-$p$ Teichmüller factors have zero Kummer class. The norm down the unramified direction is the same fixed Coleman polynomial at every ramified level:
$$
        G_z(w_n),\qquad G_z(w)=\prod_{l=0}^{s-1}(\beta_{z^{q^l}}-w)
                              \in\mathcal O[w].                            \tag{2}
$$
It is norm fixed, and is the Coleman series of the resulting unit system by uniqueness. Removing a constant prime-to-$p$ part from (2) if necessary preserves norm compatibility ($q\equiv1\bmod N$) and its logarithmic derivative.

At each depth $h$ take $n\ge2h+2$. R43 gives conductor below $v_{L_n}(p)$ for the folded first character. In that truncated equal-characteristic quotient, $V_{z,n}$ differs from $1-z^{q^{-n}}w_n$ by the unramified coefficient-field scalar $\bar\beta_{z,n}$. On that torus the character vanishes; the difference in the actual unramified lifts is divisible by $p$. After taking unramified norm the set of conjugates of $z^{q^{-n}}$ is the very set of conjugates of $z$ with multiplicity. Thus (2) realizes *exactly* the R43 closed-point test, modulo every $p^h$. In detail the projection formula folds the Hilbert sum against $\operatorname{Norm}_{B_sL_n/L_n}V_{z,n}$, with the same Weil root, weight $\bar u^{-1}$ and twist norm as R43. There is no division by $s$; this also works for $p\mid s$.

Write $Y_z$ for the second R20 column from (2), twisted by $\bar\psi^{-1}$ and tamely projected. The finite sum (3) of R20 with this column and actual first source has the normalization $N^{-2}$. Thus without any exterior functional
$$
       \mathcal W_{d,j}(z)=N^2[T_j][X_d,Y_z]_{\rm Iw}
                          =N^2\langle x_j,Y_z(0)\rangle_\Phi .            \tag{3}
$$
The second equality uses $X_d(0)=0$, the linearity in the first input and the usual local Tate specialization; the involution on a constant coefficient has trivial action. Here $x_j\in H_f^1(\Phi,T_X)$ is the actual linear coefficient from R47. The equality of the first two terms at all precisions follows by the monomial readout and the preceding norm computation.

For the last step use the original untwisted arithmetic weight-one Coates–Wiles row on the $\psi^{-1}$-twisted branch, as in [the mother's complete supersingular critical-value theorem](../../../rank2-sha-infinitely-many-p/results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md), section on the integral comparison, and J. Dee, *Selmer Groups of Hecke Characters and Chow Groups of Self Products of CM Elliptic Curves*, Propositions 4.1.2, 4.1.4, 4.2.4 and Theorem 4.2.2 ([paper](https://arxiv.org/pdf/math/9901155)). Its kernel in the augmentation is the elliptic finite line and its value on an ordinary norm-coherent scalar unit with Coleman series $G$ is $(d\log G/dw)(0)$, in the original invariant tangent frame. To apply it on the *second* branch, coefficient conjugation gives a semilinear identification from the first-twisted module to the second-twisted module. Explicitly on the scalar unit lattice tensored with $\mathcal O$ it is $u\otimes t\mapsto u\otimes\phi(t)$, keeping the Galois elements fixed. It sends each $\psi^{-1}$ twisting coefficient to $\bar\psi^{-1}$ and the corresponding tame projector to the required projector. At augmentation it preserves the elliptic finite conditions under the semilinear identification of the Tate lattices. This last assertion also follows directly from Galois functoriality of the crystalline finite condition for coefficient conjugation. Consequently the second-branch $\mathcal O$-linear singular row $\ell_Y$ can be chosen by conjugating both the input and the output of the first row. For the second column from a scalar unit $G$ this gives $\ell_Y(Y_G(0))=\phi((d\log G/dw)(0))$, up to the same fixed unit if different twist generators are used. In particular the value for $G_1=\beta_1-w$ is a unit. By (2),
$$
       \ell_Y(Y_z(0))/\ell_Y(Y_1(0))
          =\phi(\beta_1 \mathrm{Tr}_{B_s/\Phi}(\beta_z^{-1})).
$$
Because $\ker\ell_Y=H^1_f(\Phi,T_Y)$ and the two finite lines annihilate each other, (3) proves (1) integrally. In particular no assumption that $x_j$ itself is nonzero is used.

For $s=1$ one has $\beta_z=[z]^{-1}\beta_1$ for the Teichmüller lift; this also checks the coefficient conjugation directly by the second tame branch. Indeed the scalar units are then tame translates of the $z=1$ unit, up to prime-to-$p$ constants. Formula (1) together with (3) proves that the entire first-order Witt family for a given $j$ is zero exactly when $x_j=0$: the singular generator $Y_1(0)$ pairs perfectly with the finite line. Thus the single primitive linear polynomial suffices at *all* $p$-adic precisions for these first-order tests. It gives no cross-prime nonvanishing of the original first-order vector.

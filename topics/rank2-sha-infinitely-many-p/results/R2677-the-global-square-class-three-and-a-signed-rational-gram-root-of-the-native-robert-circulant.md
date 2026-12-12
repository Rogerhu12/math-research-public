# R2677 — The global square class three and a signed rational Gram root of the native Robert circulant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-global-square-class-three-and-a-signed-rational-gram-root-of-the-native-robert-circulant.md)。以下保留全部证明正文。

# The global square class three and a signed rational Gram root of the native Robert circulant

Take $K=\mathbf Q(\sqrt{-3})$ and $E=A:y^2=x^3+225$ or $E=A_0:y^2=x^3+5625$. At all sufficiently large split $p$ use the fixed integral definite quaternionic vector for $E$, with the Gross markings in [the unstabilized native calculation](../notes/2026-12-12-one-unstabilized-integer-cm-orbit-recovers-every-native-ordinary-taylor-coefficient-with-logarithmic-precision-loss.md). Write $P_E(\eta)$ for the unaveraged integral orbit polynomial at a primitive character $\eta$ of order $p^i$, evaluated at its own conductor $p^{i+1}$. In this notation integral refers to the coefficients before character evaluation. Use the Gross representatives of the square formula below (in particular no independent angular translation). Let $c_{\eta,E}$ and $J$ be the logarithmic derivatives and fixed clearing integer of [the primitive central norm](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md).

**Theorem.** For each $E$ there is a **fixed positive rational** $r_E$, independent of the split prime and depth, such that
$$
    -J^2 c_{\eta,E}c_{\eta^{-1},E}/p^{i+1}
                            =3r_E^2 P_E(\eta)^2.                   \tag{1}
$$
The period $P_E(\eta)$ is real. In particular the common square class of the two comparison constants is precisely $3$.

For the target $A$, enlarge $J$ by a fixed positive integer if necessary so $r_A$ is integral. Let $\alpha,\bar\alpha$ be the roots of its Frobenius polynomial at $p$, with trace $a_p$. Put
$$
     b_p=|(\alpha-\bar\alpha)/\sqrt{-3}|\in\mathbf Z_{>0},\qquad
     w_j=2p^{j+1}-\alpha^{2j+2}-\bar\alpha^{2j+2}\quad(j\ge0).
$$
In [the rational Robert circulant](../notes/2026-12-12-the-bare-rank-two-robert-spectrum-and-one-common-denominator-in-every-entry-of-a-rational-circulant.md), formula (1), use weights $w_{n-i}$ in place of $d_{n-i}$, with this same $J$. Denote the resulting symmetric matrix by $W_n$. Thus $W_n$ has zero constant eigenvalue, and at $\eta$ of order $p^i$, $1\le i\le n$, its eigenvalue is
$$
              w_{n-i}\,\frac{-J^2c_{\eta,A}c_{\eta^{-1},A}}
                                     {p^{i+1}(2-\eta(g)-\eta(g)^{-1})^2}
$$
for the chosen compatible generator $g$. Write $A_n$ for the actual unstabilized integral orbit polynomial at the top level, in the group ring of $C_{p^n}$ with variable $g$. Define $V_n$ by
$$
        (2-g-g^{-1})V_n=A_n,\qquad \operatorname{aug} V_n=0
                                     \quad\text{in }\mathbf Q[C_{p^n}].
$$
View $V_n$ as a circulant by multiplication in the group basis. Then
$$
       W_n=R_n R_n^t,\qquad R_n=3r_A b_p V_n .                      \tag{2}
$$
For $t=v_p(U_p'(0))$, with infinity allowed, the reduced denominators of **every** entry of $R_n$ and of $W_n$ are respectively
$$
                      p^{(n-2t)_+},\qquad p^{(n-4t)_+}.            \tag{3}
$$
In particular the signed root uses a single original orbit and retains twice the precision on the derivative. The unshifted usual primary is finite exactly when this root fails to be integral at some depth.

## The square constant

Use [Burungale–He–Kobayashi–Ota, Theorem 3.12, Lemma 4.2 and Proposition 4.3](https://arxiv.org/pdf/2408.13932v3#page=20). Both forms have rational coefficients and trivial central character, and their only old primes are $2,3,5$, none split in $K$. The local toric vector away from the new prime is fixed: the odd-order wild character is trivial locally at each old place because the inert primes are rational principal and the ramified prime has square rational principal. One may take a rational generator of the fixed test line and clear its denominators. The test line is defined by the rational Hecke eigenvalues and the old trivial torus conditions, or by projecting the rational old space onto those local lines. The quaternion algebra and these old choices are independent of $p$. The original central sign of each of the two CM characters is positive. In the displayed interpolation formula of Proposition 4.3 the split old character factor is absent, $\epsilon(\pi_p)=1$, and the primitive conductor exponent is $h=i+1$. The stabilized evaluation is $\alpha_E^{-h}P_E(\eta)$ since the back edge has zero primitive sum. Cancelling its square against $\alpha_E^{-2h}$ on the other side gives
$$
          P_E(\eta)^2=C_E\,p^h
              L_K(\bar\psi_E\eta,1)L_K(\bar\psi_E\eta^{-1},1)
                                                                    \tag{4}
$$
with $C_E>0$ fixed. Here one uses automorphic induction and conjugation of ideals for the two factors. Any omitted old factors are constant, and both new local factors are one. In the square formula the period normalization is positive and the global sign factor is $+1$. By the nonnegativity of the individual self-dual central values, as used in [the positive cyclotomic correlation](../notes/2026-12-12-the-totally-positive-cyclotomic-integer-of-the-cubed-conductor-and-three-integral-correlation-moments-deciding-first-wild-nonvanishing.md), $P_E(\eta)$ is real, including at zeros.

On the other hand $c_{\eta,E}=\kappa_E p^h L_K(\bar\psi_E\eta,1)$ in the common convention with purely imaginary fixed $\kappa_E$, by the primitive Robert formula. This also holds on the reference, whose complex period is scaled by a positive real number and whose old smoothing and differential convention are the same. Thus (1) holds with a fixed positive constant $q_E$ in place of $3r_E^2$. This constant is rational. Indeed use $i=2$, where the primitive values are nonzero for both curves by the native central norm calculation. The left side is in the real cyclotomic field by translation cancellation, inversion and reality. Cyclotomic conjugacy over $K$ permutes its labels in exactly the same way as on the rational group-ring period. Hence the quotient is fixed by the full cyclotomic group.

To determine its rational square class keep $i=2$ and let $\nu$ be a primitive character of $(\mathbf Z/p^h)^\times$ of order $p^i$. Put
$$
       \tau=\sum_{a\in(\mathbf Z/p^h)^\times}\nu(a)\zeta_{p^h}^a,
       \qquad Z=\frac{Jc_{\eta,E}}{P_E(\eta)\tau}.
$$
Use the compositum over $K$ of the degree-$p^i$ anticyclotomic field and $K(\mu_{p^h})$. There is an involution $\iota$ over $K$ fixing the former and inverting the cyclotomic roots: the intersection has odd degree and is fixed by inversion. At either marked place over $p$ this involution belongs to inertia. Indeed the local cyclotomic extension is totally ramified, and the remaining degree divides $p^i$, so both the index of the decomposition group and the residue degree are odd. The extension is abelian. Thus the order-two element lies in the decomposition group and acts trivially on the residue field.

It sends $c_{\eta,E}$ to $c_{\eta^{-1},E}$, fixes $P_E(\eta)$ by reality and satisfies $\tau\tau^\iota=p^h$. Consequently
$$
                              ZZ^\iota=-q_E .
$$
For all large split primes $q_E$ is a unit, and hence so is $Z$. Reduction proves that $-q_E$ is a square in an odd-degree extension of $\mathbf F_p$, hence in $\mathbf F_p$. This holds at every sufficiently large split $p$. By quadratic Chebotarev the square class of $-q_E$ is either trivial or that of $-3$: any other quadratic field has inert primes splitting in $K$ of positive density. Negativity eliminates the trivial case. This proves (1).

## A single signed orbit at the top

The stabilization identity (3) in the unstabilized calculation gives for every character of exact order $p^i$, $1\le i\le n$,
$$
 A_n(\eta)=s_{n-i}P_A(\eta),\qquad
 s_j=\sum_{b=0}^j\alpha^{j-b}\bar\alpha^b
             =\frac{\alpha^{j+1}-\bar\alpha^{j+1}}{\alpha-\bar\alpha}.
$$
Indeed at each step above $i$ the back-edge multiplier is $p/\alpha=\bar\alpha$, and the stabilized term after removing its normalization is $\alpha^{n-i}P_A(\eta)$. The mass is zero. Thus $A_n$ is symmetric. In particular $V_n$ exists uniquely by cyclic Fourier inversion. We have
$$
               w_j=(4p-a_p^2)s_j^2=3b_p^2s_j^2.
$$
The quantity $b_p$ is integral by the Eisenstein integral basis and is a $p$-unit by ordinarity. Equation (1) and evaluation on every nonconstant character now give (2), since each of the two sides vanishes on constants.

## Denominators before and after squaring

Let $m=p^n$ and $N=1+g+\cdots+g^{m-1}$. The integral orbit lies in the square of the augmentation ideal by the unstabilized theorem. Since $2-g-g^{-1}=-g^{-1}(g-1)^2$, take an integral solution $V$ before imposing the zero-mass condition. If $a=\operatorname{aug} V$ then $V_n=V-aN/m$. Moreover $-a$ modulo $m$ is precisely $M_{n,2}$ of that theorem, by taking the second binomial coefficient modulo $(g^m-1)$ and $m$ (the two low positive coefficients of the relation are multiples of $m$). It follows that $\min(n,v_p a)=\min(n,2t)$. Every entry of the centered matrix is an integer minus $a/m$. The entries of $V_n V_n^t$ are integers minus $a^2/m$, by multiplying out the constant correction. The integral scalar $3r_A b_p$ is a $p$-unit for all sufficiently large $p$. This proves (3). The additive denominator in this exact rational Gram identity still needs to be greater than one for infinitely many distinct study primes.

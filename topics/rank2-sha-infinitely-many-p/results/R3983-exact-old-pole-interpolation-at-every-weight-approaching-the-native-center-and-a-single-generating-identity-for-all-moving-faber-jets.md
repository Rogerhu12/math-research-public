# R3983 — Exact old-pole interpolation at every weight approaching the native center and a single generating identity for all moving Faber jets

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-exact-old-pole-interpolation-at-every-weight-approaching-the-native-center-and-a-single-generating-identity-for-all-moving-faber-jets.md)。以下保留全部证明正文。

# Exact old-pole interpolation at every weight approaching the native center and a single generating identity for all moving Faber jets

Use $E:y^2=x^3+225$, the original rational elliptic function $G$, its invariant derivative $D$, and its formal additive parameter $z$ with $dz=dx/(2y)$. Its fixed simple poles are denoted by $\Sigma$, with residues $r_U$ at the actual pole $U$. Let $\pi$ be the geometric connected Frobenius generator at any sufficiently large ordinary prime. Write $N=p^b$ for $b\ge1$ and set
$$
  \psi_b(X)=\prod_{T\in(E[\pi^b]\setminus O)/\{\pm1\}}(X-x(T)),\qquad
  f_b=\pi^b\psi_b(x),\qquad m=(p-1)p^{b-1}.
$$
The integer $m$ belongs to the native positive-weight sequence approaching zero at this marked place. Our equalities are before any factorial or period normalization of the original coefficient.

## Interpolation supported on the primitive old poles

Take the distinct values $c=\psi_b(x(U))$ for $U\in\Sigma$. None is zero. Put
$$
  R_b(P)=\prod_{c}\left(1-\frac{c}{\psi_b(x(P))}\right)^2,\qquad
  \mathcal F_m(P)=\frac{D^{m-2}x(P)}{(m-1)!}.
$$
Alternatively one may take the product over the whole fixed marked list, allowing repetitions. Both conclusions below hold with that convention. The complete polar part of $\mathcal F_m$ is $z^{-m}$, and its only pole is the origin. The orders at the two types of marked points are
$$
  \operatorname{ord}_U R_b\ge2\quad(U\in\Sigma),\qquad
  \operatorname{ord}_O(1-R_b)\ge N-1 .
$$
Indeed $\psi_b(x)$ has its only pole at the origin, of order $N-1$. These two conditions give the characteristic-zero reading
$$
       m[z^m]G=
          \sum_{T\in E[\pi^b]\setminus O}
               \operatorname{res}_{P=T}(1-R_b(P))\mathcal F_m(P)dG(P).
                                                                         \tag{1}
$$
At each old pole the residue on the right integrand agrees with that of $\mathcal F_m dG$, because $R_b$ has a double zero. At the origin the new integrand is regular since $N-1\ge m$. Apply the global residue theorem first to $\mathcal F_m dG$ and then to $(1-R_b)\mathcal F_m dG$. Each nonzero division point is a simple zero of $\psi_b(x)$, so at most $2|\Sigma|$ derivatives of $G$ occur in each summand. The high-order input $\mathcal F_m$ and its derivatives are explicitly present.

The scalar used to calibrate a double cover has disappeared algebraically. In fact, if $Y=1-q/\psi_b(x)$ and $Y_U=1-q/\psi_b(x(U))$ for any $q\ne0$, then $(Y-Y_U)/(1-Y_U)=1-\psi_b(x(U))/\psi_b(x)$. This also explains why changing among the [different two-isogenous calibrations](../notes/2026-12-14-three-distinct-division-values-on-a-fixed-two-isogenous-model-and-the-exact-old-pole-error-after-comparing-the-original-central-kernels.md) does not change this old-point interpolant.

## One addition formula for all the cofactors

For a variable point $Z$ one has the following identity of rational functions of $Z$:
$$
 \sum_{T\ne O,\ [\pi^b]T=O}
       \operatorname{res}_{P=T}(1-R_b(P))x(P+Z)dG(P)
               =D(R_b DG)(-Z).                                         \tag{2}
$$
To see the sign, for generic $Z$ the extra double pole at $P=-Z$ has residue $D((1-R_b)DG)(-Z)$. The old residues are $-r_U(Dx)(U+Z)$. Moreover
$$
                 \sum_U r_U(Dx)(U+Z)=D^2G(-Z).
$$
Indeed $D^2G(P)$ and $-\sum_U r_U(Dx)(P-U)$ have the same polar parts. Their difference is constant, and it is the invariant derivative of a rational elliptic function. A nonzero constant cannot be such a derivative, since its primitive would have no poles and would be constant. The global residue theorem proves (2) at generic $Z$, and hence rationally.

Expanding (2) at $Z=O$ and taking coefficient $z^{m-2}$ gives $(m-1)$ times (1). More generally its left coefficient at index $n$ retains the full $D^nx/n!$, with no integral denominator suppressed. The cofactor separately satisfies an exact fixed-weight distribution:
$$
 \sum_{[\pi]S=O} D^j\mathcal F_m(P+S)
                   =\pi^{m+j}(D^j\mathcal F_m)([\pi]P),\qquad j\ge0.    \tag{3}
$$
In fact $\sum_Sx(P+S)-\pi^2x([\pi]P)$ has no poles and is constant. Differentiate $m-2+j>0$ times and keep $(m-1)!$ on both sides. Equation (3) transports a fixed weight. It does not identify the next weight $pm$ with $m$.

## Uniform old coordinates for all large ordinary primes

For clarity include all old labels with multiplicities. Take the old reference $U_*=(0,15)$ and the fixed reduced-sigma values $W_U$ normalized by $U_*$ in the [phase-free division formula](../notes/2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md). Its first-layer equality is $f_1(U)/f_1(U_*)=\operatorname{Fr}(W_U)/W_U^p$; changing a sign of the marking changes no division value, and the same ratio convention can be used at the actual poles. The Frobenius acts on a fixed old normal field. At all these good unramified places its action on the old torsion equals the geometric CM endomorphism $[\pi]$. For any $b$ one has exactly
$$
               \frac{f_b(U)}{f_b(U_*)}
                       =\frac{\operatorname{Fr}^{\,b}(W_U)}{W_U^{p^b}}.  \tag{4}
$$
Indeed the odd-degree division composition law gives $f_b(P)=\prod_{j=0}^{b-1} f_1([\pi]^jP)^{p^{b-1-j}}$. Substituting the Frobenius translates of the first-layer formula in the ratio telescopes. Thus the full interpolant (1) is the evaluation of a polynomial in one rational function $f_b(U_*)/f_b(P)$, with coefficients given by finite sums of products of the fixed old numbers in (4). At primes splitting their fixed normal field these products are fixed algebraic bases raised to $1-p^b$, with fixed integer multiplicities. No auxiliary Chinese-remainder interpolation is involved.

For every fixed old $U$, the ratio $\rho_{U,b}(P)=f_b(U)/f_b(P)$ also satisfies, if $[\pi]U=U$,
$$
            \rho_{U,b+1}(P)=\rho_{U,b}([\pi]P)\rho_{U,1}(P)^{p^b}.
$$
The unrestricted version replaces the numerator in the first factor by $f_b([\pi]U)$. This is a nonlinear transfer in the division field. The right side of (2) agrees with $D^2G(-Z)$ through the required coefficient, precisely because $R_b-1$ vanishes through order $N-2$ and $G$ is regular at $O$. Thus the fixed number of genuine source derivatives in (1), even together with the exact global calibrations (4), does not itself bound the central order of the original Mellin function.

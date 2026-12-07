# R1302. Cartier and a single level-one cusp for the supersingular pairing

The [source proof](../notes/2026-12-07-cartier-and-a-single-level-one-cusp-for-the-native-supersingular-pairing.md) gives the full construction below.

Use the notation of the [highest-pole calculation](../notes/2026-12-07-the-native-cubic-derivative-in-a-single-supersingular-hasse-pole.md), in the residue field at one sufficiently large $p\equiv5,23\bmod24$. Write $A_H$ for the reduced Hasse invariant and $D A_H$ for its Kodaira–Spencer derivative at its zeros, with $\operatorname{KS}((du/u)^2)=dq/q$ on the Tate curve. On a fine geometrically connected fixed tame cover $X'$ of degree $e$ over the original modular curve, put $P=\bar P_0$, of weight $p^2+1$, and let $h_*$ be the fixed rational weight-two Gram row. Pull all the old data to that cover, and keep the normalized trace by $1/e$. The highest polar coefficient from that calculation is
$$
 S=\frac1e\sum_{x\in X'_{\rm ss}(\bar k)}
                  \frac{P(x)h_*(x)^p}{(D A_H(x))^{p+1}} .                \tag{1}
$$
Here $m^{p-1}=1$ in the residue field for $m=p+1$. In particular
$12k_{\rm old}(L_\gamma/p)Q'_A(1)=\binom{2l}{l}18^l S\bmod p$ with $l=(p+1)/6$. All coefficient Frobenius actions below are written explicitly.

## A weight $2p$ form with the prescribed supersingular values

Let $\mathcal L=\omega^{p-1}$. Kodaira–Spencer identifies $P/A_H$ with a differential with coefficients in $\mathcal L^{\otimes p}$, with at worst simple poles at the supersingular points. At cusps it is regular as a logarithmic differential and its residue is zero. Cartier on such a differential is defined in a local frame $v$ by $C_{\mathcal L}(v^p\alpha)=v C(\alpha)$; change of frame is consistent by the basic Cartier identity. We use absolute, inverse-coefficient-semilinear Cartier over the perfect residue field, with descent to rational models. Define
$$
                       R=A_H\, C_{\mathcal L}(P/A_H) .                    \tag{2}
$$
The Cartier image has weight $p+1$ and at worst simple poles. Thus $R$ is holomorphic of weight $2p$ on the fixed tame curve, and cuspidal. At the Tate cusp, in the canonical frame, its coefficient of $q^n$ is $[q^{pn}]P$ to the power $1/p$. If a full-level component is labelled by a root of unity, interpret absolute Cartier with its conjugate coefficient embedding, or use the full Frobenius-stable tame curve before normalization. The formula is intrinsic and no choice of a complex lift of a cusp changes (1).

At a supersingular point choose a parameter $v$ and a frame $\xi$ with $\operatorname{KS}(\xi^2)=\kappa\,dv$. Write $A_H=a(v)\xi^{p-1}$ at the simple zero. The scalar residue of $P/A_H$ in the $\mathcal L^{\otimes p}$ frame is $P(x)\kappa(x)/a'(x)$. Cartier takes its $p$-th root as scalar residue in the $\mathcal L$ frame. On multiplying back by $A_H$ and undoing Kodaira–Spencer one obtains
$$
                  R(x)^p=P(x)\,(D A_H(x))^{p-1}.                         \tag{3}
$$
This identifies the leading sum with an entire weight-$2p$ object:
$$
              S^{1/p}=\frac1e\sum_{x\in X'_{\rm ss}(\bar k)}
                            \frac{R(x)h_*(x)}{(D A_H(x))^2}.              \tag{4}
$$
If the original tame multiplication and its coefficients are written on several components, use the same normalized sum of (2) on them.

## A level-one formula

Let $B=E_{p+1}\bmod p$, $\Delta=q\prod_{n\ge1}(1-q^n)^{24}$,
$J=(p^2-1)/12$ and $\epsilon=-\left(\frac{-1}{p}\right)$. Andrew Baker's [*A supersingular congruence for modular forms*, Proposition 1.3 and Theorem 1.4, pp. 93–94](https://www.maths.gla.ac.uk/~ajb/dvi-ps/modforms.pdf#page=4) give on the supersingular divisor
$$
                       B=12D A_H,\qquad B^{p-1}=\epsilon\,\Delta^J.       \tag{5}
$$
The first constant uses Baker's derivation $12q\,d/dq-kE_2$ on a weight-$k$ modular form. Its zero-order connection term vanishes at $A_H=0$. Baker uses $A_H=E_{p-1}$ and $B=E_{p+1}$ with constant term one throughout.

Consider the meromorphic differential on $X'$ corresponding to the weight-two expression
$$
                  W=\frac{R h_* B^{p-2}}{A_H\,\Delta^J}.                  \tag{6}
$$
It is regular off the supersingular points and cusps. At a supersingular point its residue is $R h_* B^{p-2}/(D A_H\,\Delta^J)$, equal by (5) to $12\epsilon\,R h_*/B^2$. Thus (4) equals $12\epsilon/e$ times the sum of the supersingular residues of (6). By the global residue theorem the latter sum is the negative of the cusp residues. Define the holomorphic cuspidal level-one form
$$
                  F=\frac1e\operatorname{Tr}_{X'/X(1)}(R h_*)           \tag{7}
$$
of weight $2p+2$, using the ordinary unnormalized slash-sum for the trace. In particular $e$ here is the degree of $X'$ over the original old curve, and is not generally the degree over $X(1)$. The separate cusp widths are included by the trace: on a cusp of width $w$ the differential $dq/q$ pulls back to $w\,d(q^{1/w})/(q^{1/w})$. The unnormalized coset sum over the $w$ translates gives exactly this residue; ramification at the two elliptic points has no bearing on the cusp statement. Choosing $p$ away from the fixed degrees permits the displayed normalizing factor.

At the level-one cusp $A_H(q)=1$ and $B(q)=E_2(q)=1-24\sum_{n\ge1}\sigma_1(n)q^n$ modulo $p$ (the Kummer congruence of weights $p+1$ and $2$). In $\Delta^{-J}$ the exponents $-24J=2-2p^2$ give the product $\prod(1-q^n)^2/\prod(1-q^{np^2})^2$ times $q^{-J}$. Since $J<p^2$, its denominator has no effect in the required coefficient. Thus the exact result is
$$
          S^{1/p}=-12\epsilon\,[q^J]\,
             F(q)\,\frac{E_2(q^p)}{E_2(q)^2}
                       \prod_{n\ge1}(1-q^n)^2 .                           \tag{8}
$$
This uses the actual $P$ in (2), retaining all dyadic and cubic marks. Only coefficients through $J$ of the fixed kernels in (8) enter. The level-one modular form $F$ itself is determined by its Fourier coefficients up to $\lfloor(2p+2)/12\rfloor$: a nonzero holomorphic modular form of weight $2p+2$ cannot vanish at this cusp to higher order, by the level-one valence bound (or the triangular monomial basis in $\Delta,E_4,E_6$). Thus at most order $p$ coefficients of the traced modular form determine the whole answer. The integrality and correct normalization of (8) do not show that its coefficient is nonzero at infinitely many primes.

# R4027 — Exact cancellation of the entire beta tail and the Frobenius eigenvalue of that tail for the undepleted original rational function

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-exact-cancellation-of-the-entire-beta-tail-and-the-frobenius-eigenvalue-of-that-tail-for-the-undepleted-original-rational-function.md)。以下保留全部证明正文。

# Exact cancellation of the entire beta tail and the Frobenius eigenvalue of that tail for the undepleted original rational function

Let $e=p-1$ and $B_n(d)$ be the rational kernels of the [beta expansion of the complete ordinary branch](../notes/2026-12-14-a-pole-free-beta-series-on-the-entire-weight-disc-for-the-original-ordinary-mellin-transform-and-exact-missing-intervals-at-positive-weights.md). In the [normalized first quotient](../notes/2026-12-14-the-first-tame-quotient-has-an-exact-three-point-euler-kernel-and-one-artin-hasse-coefficient-gives-the-native-central-digit.md), use $A_n^\times$ for the coefficients of the complete tame projection of the unit-deleted source and $A_n^0$ for those of the same tame projection of $G$ itself. Both have exponential decay. Put $h=\bar\pi=p/\pi$, with the native physical unit deletion $G^\times=G-h^{-1}G\circ[\pi]$. For either row $A$, let
$$
     L_k(A)=\sum_{n=1}^k A_n B_n(-k),\qquad
     U_k(A)=\sum_{n\ge pk} A_n B_n(-k)\qquad(k\ge1).
$$
The missing interval $k<n<pk$ is identically zero. The entire infinite tail satisfies exactly
$$
 U_k(A^\times)=0,\qquad
 U_k(A^0)=-h^{-1}\pi^{ek}L_k(A^0),\qquad
 L_k(A^\times)=(1-h^{-1}\pi^{ek})L_k(A^0).                            \tag{1}
$$
In particular the identities at positive native weights are finite even when the formal quotient coefficients are used, and before deletion the tail is determined by an actual geometric Frobenius scalar.

## The finite head by inversion at the origin

Let $F(X)=\sum A_nX^n$ be either row, $a^e=-p$ and $Z=\log(1+T)$. The actual formal identity is $Z/a=y(1-y^e)$, $X=y^e$. Lagrange inversion at zero gives
$$
 [Z^{ek}]F(y^e)=(-p)^{-k}
       \sum_{n\le k}\frac nk\binom{pk-n-1}{k-n}A_n.                    \tag{2}
$$
The moment of $u^{ek}$ for the corresponding full additive measure is $(ek)!$ times this coefficient. The tame projection preserves this moment. Here the full additive measure for $A^0$ includes the nonunits. For $n\le k$ direct evaluation of the uncancelled rational product at $d=-k$ yields
$$
 B_n(-k)=-\binom{k-1}{n-1}\big/\binom{pk-1}{n}
  =-\frac{k!(ek-1)!}{(pk-1)!}\,\frac nk\binom{pk-n-1}{k-n}. 
$$
The scalar in front of the last factor also equals $(p/e)\Gamma_p(1-pk)(ek)!(-p)^{-k}$ by the defining finite product of Morita's gamma function. Thus the finite head $L_k$ reads precisely $(p/e)\Gamma_p(1-pk)$ times the corresponding full moment.

## The full series by endpoint integration

The proof of the beta formula applies to $A^0$ as well as $A^\times$, with the same unit restriction on its right. Indeed for a spectral unit $u$ the difference of the endpoint primitives of $Z^{ed}d(1+T)^u$ at $\zeta-1$ and zero is $(ed)!u^{-ed}(\zeta^u-1)$ at integer $d>0$. For $u\in p\mathbf Z_p$ the same difference is zero, including $u=0$. Equivalently the nonunit transform is $h^{-1}G\circ[\pi]$ and its endpoint integral is zero by pullback, since $Z^{ed}$ itself is a scalar times a pullback and $[\pi]$ takes every first-layer mark to zero. This argument applies to the entire nonunit measure without integrating a singular factor $u^{-ed}$ near zero. Interpolation then shows that for either row $L_k+U_k$ reads precisely $(p/e)\Gamma_p(1-pk)$ times the unit-restricted positive moment. For the undepleted source its nonunit moment equals $h^{-1}\pi^{ek}$ times the full one by the genuine additive distribution relation. Subtracting the head proves (1).

There is also a direct formula for both rows from the fixed physical Taylor series $G(\exp_E z)=\sum g_j z^j$. In the undepleted row put $c_j=g_j$; in the deleted row put $c_j=(1-h^{-1}\pi^j)g_j$. With the physical period $\Omega$ one then has
$$
 A_n=\sum_{\lceil n/p\rceil\le j\le n}
       (-p)^j\Omega^{ej}c_{ej}(-1)^{n-j}\binom{ej}{n-j}.              \tag{3}
$$
This follows by substituting $z=\Omega a y(1-y^e)$ and averaging the true tame action, so only powers divisible by $e$ survive. Formula (3) is an identity of formal coefficients at the origin; it does not require the initial logarithm series of $G$ to converge at all first-layer marks. Equations (1)–(3) hold independently of the central order. An upper bound for that order requires further information on the actual $g_j$.

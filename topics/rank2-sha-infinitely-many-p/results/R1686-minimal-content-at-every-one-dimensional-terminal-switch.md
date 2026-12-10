# R1686 — Minimal content at every one-dimensional terminal switch

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-ordinary-and-fixed-ring-minima-on-every-terminal-tuple-with-one-switched-dimension.md)。以下保留全部证明正文。

# The ordinary and fixed-ring minima on every terminal tuple with one switched dimension

Work with the two genuine systems over $F=\mathbf Q(\sqrt{-11})$ for $E:y^2=x^3+225$. Put $d=n+2=\dim\operatorname{Sel}_p(E/\mathbf Q)$ with $n>0$. Use the respective eligible prime sets and the primitive negative point condition throughout. The following assertions concern **preassigned tuples**.

* At precision $a>c$ for the [stable ordinary content](../notes/2026-12-10-one-nonzero-derivative-stabilizes-the-content-at-all-depths-and-tests-every-initial-conductor.md), a tuple $J$ of $d-1$ primes deep to $a$ has $|\langle\kappa_{J,a}\rangle|=p^{a-c}$ if and only if the residual switched group has dimension one.
* In the [fixed-ring system](../notes/2026-12-10-an-exact-content-identity-for-all-the-mixed-derivatives-of-one-initial-heegner-trace.md) at an initial conductor $i$, for any $n$ new primes $J$ the order $\delta_J$ equals $\rho_i$ if and only if the residual group switched at $J\cup\{i\}$ has dimension one. This includes the prime sets of [arbitrary extra depth](../notes/2026-12-10-nonzero-primitive-heegner-layers-at-every-depth-from-a-single-shallow-initial-conductor.md) with the same fixed-place splitting.

In both cases the asserted condition is equivalent to independence of the $d-1$ positive rows and vanishing of the negative switched group. Indeed the ordinary positive joint kernel has dimension at least one, and independence alone makes the positive switched dimension one by successively imposing independent rows. We use the same elliptic residual conditions in the fixed-ring case.

## A reversible exchange

In either system divide by the known common block and take the residual system. The cited proofs give at least one nonzero tuple of the stated size, strictness at that size, and necessity of the dimension condition. In the fixed-ring case the divided classes are obtained by dividing the points by $w_i^{\rho_i}$ before the residual descent. Their comparison states equivalence of nonzero finite and transverse values, which suffices below.

Take a tuple satisfying the dimension condition, without assuming a nonzero derivative on it. For any removable place $v$ (always retain the initial $i$ in the fixed-ring case), the negative switched group on deleting $v$ is a line with nonzero finite value there. This follows from the zero negative group and the local hyperbolic plane. Choose a fresh place $h$ detecting this line, the present positive strict line, and the original negative point. The new tuple has zero negative space by switching, and independent positive rows since the row at $h$ is nonzero on the old kernel. Both tuples therefore satisfy the dimension condition.

Pair the derivative on the enlarged tuple including both $v,h$ with the negative line on their common part. There are only two possible contributions, at $v,h$. The finite values of the test are nonzero at both, so nonvanishing of the two transverse coordinates is equivalent. The comparison at $h$ detects exactly nonvanishing of the old derivative since the old positive line is detected there. The comparison at $v$ does the same for the new derivative. Indeed the old row at $v$ is nonzero on the new joint kernel since all $d$ rows on the union are independent. This proves equivalence of nonvanishing across this exchange.

## Connecting arbitrary tuples

Given two tuples satisfying the condition, mark one place for removal on each and choose the **same** fresh prime for both exchanges. There are at most two positive lines and three negative lines to detect, including the old negative point. The ordinary joint evaluation argument supplies all these detections with the required depth and splitting. Keep the new prime on both sides, then repeat on the remaining original places until the tuples coincide. Each step preserves the dimension condition, and each exchange is reversible for nonvanishing. Connecting to one minimizing tuple proves both assertions.

Thus the deep slope estimate with one shallow conductor applies to every eligible tuple of the specified size with this residual condition. Its interpolation proof uses only the attained order and this dimension. The argument does not require a simultaneous choice of auxiliary tests for all preassigned tuples.

# R14 supplement — Differentiating the Euler row retains an inert arithmetic tail

**已证明，中间结果。主目标尚未解决。** Use the original individual conductor-800 numerator, the algebraic source parameter and Gaussian pullbacks of [R14](R14-the-original-euler-equation-forces-a-positive-raw-arithmetic-tail.md). Suppose a fixed finite centered vector over a number field satisfies
$$
 D^2U+\sum_{i\le j}(P_i-1)(P_j-1)V_{ij}=J,\qquad D=X\partial_X.
$$
For a one-form $\omega=f(t)dt$, define its joint raw arithmetic tail by applying R14's place-normalized maximum through coefficients of degrees $0,\ldots,n-1$ of $f$. This is unchanged by shifting the coefficient cutoff by one. If $U\ne0$ and $k=\operatorname{ord}_tU$, then
$$
 \tau\bigl(dU,(dV_{ij})\bigr)\ge
 \begin{cases}
  1/2,&k=1,\\
  1,&k>1.
 \end{cases}                                                        \tag{1}
$$
The same bounds hold for the sum of the scalar component tails. If the primitive $U$ is invariant under the original fourth-order rotation, its nonzero initial degree is a positive multiple of four, so the second case applies. There is no assertion here for $U=0$: the genuine pure-angular differential equation is the different object treated in [R19](R19-integral-ordinary-derivatives-of-the-same-fixed-gaussian-equation.md).

## Integral pullbacks and the Lie derivative

Differentiation commutes with every actual Gaussian pullback. If $D=g(t)\partial_t$, its Lie derivative on one-forms is
$$
 \mathcal L_D(f(t)dt)=(g f'+g'f)dt,
 \qquad d(D^2U)=\mathcal L_D^2(dU).
$$
Consequently the actual differential equation is
$$
 \mathcal L_D^2(dU)+\sum_{i\le j}(P_i^*-1)(P_j^*-1)dV_{ij}=dJ.          \tag{2}
$$
After deleting a fixed finite set of places, the source coordinate and every marked Gaussian map are integral, with unit tangent. Thus their pullbacks on all finite one-form jets preserve integrality. Moreover $dJ$ is the pullback of the integral invariant differential under the genuine algebraic numerator map, and is integral at every order at those places. All leading coefficients used below are units after one further fixed finite exclusion. No division by a primitive coefficient index is used in (2).

Here is the elementary local calculation needed at either kind of prime. Suppose the linear coefficient of $g$ is one, its coefficients below degree $r$ are integral, and its first nonintegral coefficient is $c=[t^r]g$ with valuation $-1$. Suppose also that $dU=a t^{k-1}dt+\cdots$, with $a$ a unit, and all the input one-form coefficients through degree $r+k-2$ are integral. In that target degree the only nonintegral contribution to $\mathcal L_D^2(dU)$ comes from one occurrence of $c t^r$ and the leading term of $dU$. All higher coefficients of $g$ or of $dU$ enter strictly later. The nonlinear integral terms of $g-t$ likewise shift the possible negative term to a higher degree. The term with two occurrences of $c t^r$ is later as $r>1$.

On a monomial $a t^{k-1}dt$ the Lie derivative of $t\partial_t$ is multiplication by $k$, while that of $c t^r\partial_t$ gives $c a(r+k-1)t^{r+k-2}dt$. The two cross compositions therefore give
$$
 p[t^{r+k-2}]\bigl(\mathcal L_D^2(dU)/dt\bigr)
       \equiv (pc)a(r+k-1)(r+2k-1)\pmod p.                           \tag{3}
$$
The integral terms contribute zero after multiplication by $p$. This proves the formula even if the primitive $U$ itself has nonintegral coefficients of indices divisible by $p$; it assumes only integrality of its differential, as required.

## Inert places

For each sufficiently large inert $p$, R14's exact first-period calculation gives
$$
 g=(1-ct^2)T B=t+\cdots+c_p t^{p+2}+\cdots,
 \qquad v_p(c_p)=-1,
$$
with all coefficients below degree $p+2$ integral. This is the original Picard–Fuchs Euler field, not a replacement derivation. Suppose every differential component in (2) had integral jets through degree $p+k$. Formula (3), with $r=p+2$, becomes
$$
 p[t^{p+k}]\bigl(\mathcal L_D^2(dU)/dt\bigr)
       \equiv(pc_p)a(k+1)(2k+1)\not\equiv0\pmod p.                   \tag{4}
$$
Here $k$ is fixed and $p$ is sufficiently large. All Gaussian-difference terms in (2) and its right hand side are integral through that degree, a contradiction. At every retained place above every sufficiently large inert prime, some differential component therefore has a negative coefficient by degree $p+k$.

## Ordinary places when the leading primitive degree exceeds one

At a sufficiently large split prime use the original integral Serre–Tate coordinate $s=q-1$ with integral inverse in $t$. One-form jet integrality is equivalent in these two coordinates, since both the substitution and its Jacobian are integral with unit constant. The Euler field is
$$
 D=\log(1+s)(1+s)\partial_s.
$$
For an odd prime the first nonintegral coefficient of its multiplier is $[s^p]\log(1+s)(1+s)=1/p$ plus an integral term, so $r=p$ and $pc\equiv1\pmod p$ in (3). The initial degree of the primitive remains $k$, and the initial differential coefficient is still a unit. If $k>1$, integrality of all differential components through degree $p+k-2$ would contradict
$$
 p[s^{p+k-2}]\bigl(\mathcal L_D^2(dU)/ds\bigr)
       \equiv a(k-1)(2k-1)\not\equiv0\pmod p.                      \tag{5}
$$
For $k=1$ this particular residue is zero. We make no ordinary lower-bound claim from it.

## Summation

At any retained unramified place a negative coefficient has valuation at most $-1$. For a cutoff $n$, all inert primes $p\le n-k-1$ contribute at least $\log p$ to the joint place-weighted cost, after summing the weights over the places above $p$. If $k>1$, the same is true of the split primes up to $n-O(k)$. Fix the lower prime cutoff first and then let $n$ tend to infinity, as in R14. The prime number theorem in the inert progression gives $1/2$; adding the split progression gives $1$. A finite number of excluded places changes neither limit. This proves (1).

Thus differentiation removes the primitive-logarithm tail of a genuine algebraic map, but an Euler component in the extended equation still incurs the separate Picard–Fuchs tail proved here. The pure angular equation of R19 must be assessed on its own actual arithmetic costs.

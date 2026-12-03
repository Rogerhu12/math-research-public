# R27 lemma — The critical exponential of the original two-variable kernels

**Status: proved supporting lemma for [R27](R27-all-even-digit-boxes-of-the-original-kronecker-kernels.md). All marked kernels and Lie coordinates are unchanged.**

Fix either of the two original actual divisors, or the two rank-zero references of R5 supplement, on the common square-period curve. Let $p$ be any sufficiently large inert prime, $M=p^2-1$, $\lambda=p/M$, and choose $\xi$ with $v_p(\xi)=\lambda$, normalizing $v_p(p)=1$. In the original Lie coordinates there is an exact formal identity
$$
 \xi H_d(\xi u,\xi z)=B_{d,p}(u,z)
              \exp\!\big(c_p(u^pz+uz^p)\big),\qquad
 v_p(c_p)=1/(p-1).                                                     \tag{1}
$$
The series $B_{d,p}$ converges on a closed bidisc of a common radius strictly bigger than one. The scalar $c_p$ is the same for every one of these divisors. Formula (1) is in characteristic zero and has all original marking factors. It gives control of the original array in the interior of the critical cone, as (8) below illustrates.

## An isolated term of the square sigma logarithm

Use the exact $\ell(t),a_j,b_n$ and the parameter $t=x^{-1/2}$ of [#53 R8, (4)–(6)](../../Astra-ShaPair-371d49f5-20261204/results/R8-two-variable-inert-divisibility-on-the-unchanged-pivot.md). In particular, for $W=4n$,
$$
 Wb_n=a_n-\sum_{j=1}^{n}\frac{a_ja_{n-j}}{4j-1},\qquad
 a_j=4^{-j}\binom{2j}{j},\qquad
 \log\frac{\sigma(\ell(t))}{t}=\sum_{n\ge1}b_nt^{4n}.                \tag{2}
$$
Set $n_0=(p+1)/4$ and $W_0=p+1$. In (2) at $n=n_0$ precisely the term $j=n_0$ has denominator divisible by $p$. Its numerator is a unit since $2n_0<p$ and $a_0=1$. Therefore $v_p(b_{n_0})=-1$ and
$$
 \kappa=b_{n_0}\xi^{p+1},\qquad v_p(\kappa)=1/(p-1).                \tag{3}
$$
For every $W\ne W_0$ the estimate $W\lambda\ge A+B+1/(p-1)$ of #53 R8 (6) is strict, where $A=v_p(W)$, $B=\max_{j\le n}v_p(4j-1)$. Indeed its only equality case among the four cases in that proof is $A=0,B=1,W=p+1$. Moreover $A+B\le2\log_p(W+1)$. Hence
$$
 \inf_{4\mid W,\ W\ge4,\ W\ne W_0}
    \frac{W\lambda-A-B-1/(p-1)}{W}>0.                                \tag{4}
$$
The finitely many initial terms have a positive minimum and the sequence tends to $\lambda>0$. Accordingly there is a rational $\rho<\lambda$, with $\rho>0$, arbitrarily close to $\lambda$, such that at $v(\xi')=\rho$ the omitted-index series
$\sum_{n\ne n_0} b_n(\xi' t)^{4n}$ belongs to the Tate algebra of the closed unit disc and has Gauss valuation strictly greater than $1/(p-1)$. Its exponential and inverse converge there.

The change of parameter causes no other critical term. Write
$L_{\xi'}(y)=\ell(\xi'y)/\xi'$, $U_{\xi'}=L_{\xi'}^{-1}$. At $\rho=\lambda$ every nonlinear term of $L_{\xi'}$ has Gauss valuation at least some $\delta>0$. Explicitly, at degree $d'=4j+1>1$ the lower bound is $(d'-1)\lambda-v_p(d')$. It is strictly positive for $p\nmid d'$. For $v_p(d')=1$ use $d'\ge3p$, and for $v_p(d')=b\ge2$ use $(p^b-1)\lambda>b$ for $p\ge7$. These bounds grow to infinity, as do the same bounds for $\rho\ge\lambda/2$. Shrinking $\lambda-\rho$ if necessary retains the simultaneous bound $\delta/2>0$ on the nonlinear part. Successive substitution in $y=w-(L_{\xi'}(y)-y)$ converges in the unit-disc Tate algebra. This gives $U_{\xi'}(w)/w=1+E(w)$ with $v_{\mathrm G}(E)\ge\delta/2$. Shrink $\lambda-\rho$ again so $(p+1)(\lambda-\rho)<\delta/2$. Then
$$
 v_{\mathrm G}\!\left(b_{n_0}(\xi')^{p+1}
          (U_{\xi'}(w)^{p+1}-w^{p+1})\right)>1/(p-1).
$$
Exponentiating this difference, substituting $U_{\xi'}$ in the omitted-index exponential, and multiplying by $U_{\xi'}(w)/w$ therefore proves
$$
 S(\xi w)=\exp(\kappa w^{p+1})\,V(w),\quad
 S(t)=\sigma(t)/t,\qquad V^{\pm1}\in K\langle p^{-\epsilon}w\rangle,
 \quad \epsilon=\lambda-\rho>0.                                     \tag{5}
$$
Here the Tate notation means convergence on $|w|\le p^\epsilon$, including its boundary, after a finite scalar extension. Equality with the single critical exponential is formal, so does not assert that this exponential by itself converges on the enlarged disc.

## The original algebraic marking factors

For each mark of fixed order dividing $N$, let
$\sigma_T(w)=\exp(c\bar T w)\sigma(w-T)/\sigma(-T)$ in the original normalization, and $G_T=(\sigma_T/\sigma)^N$. By #53 R8 (9), $t^NG_T(\ell(t))$ belongs to $1+t\mathcal O[[t]]$ at all study primes. Its unique $N$th root $g_T(t)$ with constant one is integral, since $p\nmid N$. Write $t(w)=\ell^{-1}(w)$. Then formally
$$
 \rho_T(w):=\sigma_T(w)/S(w)
       =\frac{w}{t(w)}g_T(t(w)),\qquad\rho_T(0)=1.                   \tag{6}
$$
At $w=\xi' x$ the first factor and its inverse converge in the unit-disc algebra by the strict inverse construction above. The argument $t(\xi'x)=\xi' U_{\xi'}(x)$ of the second factor has positive Gauss valuation. Thus both $\rho_T(\xi z)^{\pm1}$ converge on the enlarged disc. This proves the necessary splitting of a torsion translate; the translate itself also contains (5)'s critical exponential.

In #53 R8 (11), factor out $S(\xi(u+z))/(S(\xi u)S(\xi z))$. After multiplying by $\xi$, the remaining factor is
$$
             \frac1u\sum_T r_T
                     \frac{\rho_T(\xi(u+z))}{\rho_T(\xi z)} .
$$
It converges on the enlarged bidisc, including $u=0$, since $\sum r_T=0$ and division by the coordinate $u$ after the vanishing constant term is bounded there. The three $V$ factors from (5) and their inverses likewise converge there. In $(u+z)^{p+1}-u^{p+1}-z^{p+1}$ the two extremal mixed coefficients are $p+1$, and every other mixed coefficient is divisible by $p$. After at most a further shrinking of $\epsilon$ to make $(p+1)\epsilon<1$, their exponential with scalar $\kappa$ and its inverse converge on the enlarged bidisc. This proves (1) with $c_p=(p+1)\kappa$ and exhibits $B_{d,p}$ explicitly. In particular, for some $C=C_{p,d}$ its coefficients satisfy $v_p(B_{ij})\ge\epsilon(i+j)-C$.

## Exact reproduction at interior simultaneous Frobenius powers

Let $C_{k,l}=[u^kz^l]\xi H_d(\xi u,\xi z)$. Put $J=p^h$ and fix $a,b\ge0$. The following holds for these very coefficients:
$$
 \lim_{h\to\infty}\left(\frac{J!}{c_p^J}\right)^2
            C_{(p+1)J+a,(p+1)J+b}=C_{a,b}.                            \tag{7}
$$
In particular every fixed minor with nonnegative indices, of either actual kernel, is the limit of the minors with all rows and columns shifted by $(p+1)p^h$ after the same entry normalization. If its determinant is nonzero, then for all sufficiently large $h$ the translated determinant satisfies
$$
 v_p\det\left(C_{(p+1)J+a_i,(p+1)J+b_j}\right)_{i,j=1}^r
                         =v_p\det(C_{a_i,b_j})+2r/(p-1).               \tag{8}
$$
The same translated entries have strictly positive row index, and hence are genuine raw moments with their explicitly displayed Taylor normalizations.

To prove (7), expand the exponential in (1), shift its two power indices to $J+r,J+s$, and put
$i=a-pr-s$, $l=b-r-ps$. The left side of (7) before the limit is
$$
 \sum B_{i,l} F_J(r)F_J(s),\qquad
 F_J(r)=c_p^r\frac{J!}{(J+r)!},                                      \tag{9}
$$
with $r,s\ge-J$, $i,l\ge0$. For $r\ge0$ we have $r\le (J+a)/p<J$ eventually, whence $v_p F_J(r)=s_p(r)/(p-1)\ge0$ by Legendre's formula. For $r=-u<0$, $1\le u\le J$,
$$
 v_pF_J(-u)=h-\frac{1+s_p(u-1)}{p-1}\ge-1/(p-1);
$$
this tends to infinity for fixed $u$. The same statements apply to $s$. The integer linear map $(r,s)\mapsto(i,l)$ is injective, and $v_p B_{i,l}\to\infty$ with $i+l$. The uniform lower bound on the $F_J$ thus permits passing through the sum. For fixed nonnegative $r$ one has $F_J(r)\to c_p^r/r!$ as $J\to0$ $p$-adically. Consequently precisely the terms for $r,s\ge0$ survive, giving the coefficient $C_{a,b}$ in the original (1). Formula (8) follows since $v_p(c_p^J/J!)=1/(p-1)$ for $J=p^h$.

No assertion concerning the valuation of the growing R4 determinant follows just from (8): the threshold in $h$ here depends on the finite minor. The common separation (1) also applies if a fixed algebraic pullback changes the complete marked divisor. Any usual-primary arithmetic effect on a growing determinant must therefore retain a further restriction on the actual $B_{d,p}$ or on its interaction with the displayed universal exponential.

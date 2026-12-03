# R40 补充 — The full formal square of the unique angular antiderivative coefficients

**已证明的中间结论；主目标未完成。** Retain R40's marked reference chart, $\gamma$, $\delta=\delta_\gamma$ and the characteristic-zero analytic space $\mathcal H$. Choose the topological generator of the original signed Galois line whose $\vartheta$-value is $\gamma$, and let $Z$ denote that group generator minus one in its Iwasawa algebra. Thus its weight-$m$ value is $Z_m=\gamma^m-1$. Let $B_0=F_b^0$, $a_0=B_0(0)=F_b(0)\ne0$. For $F\in\mathcal H$ define $\mathcal R_F(Z)\in\mathbf C_p[[Z]]$ by
$$
         F\equiv \mathcal R_F(\delta)B_0
                       \pmod{\delta^n\mathcal H}\qquad(n\ge1).
 \tag{1}
$$
This means evaluation of the polynomial of degree $<n$ obtained by truncating the series; existence and uniqueness with consistent truncations is R40(8). For the actual tame-projected theta section and the exactly framed original Iwasawa coefficient of R33 there is an identity of complete formal germs
$$
 \boxed{\displaystyle
      \frac{A^{\rm geom}_{d,p}(Z)}{C\sqrt\ell}
          = c_\theta^2 (1+Z)^\lambda\,
                          \mathcal R_{F_\theta^0}(Z)^2,\qquad
       \lambda=\frac{\log(\bar u/u)}{\log\gamma}\in\mathbf Z_p .}
 \tag{2}
$$
Here as always $u\bar u=\ell$ and finite labels, $c_\theta$, $u$, and $C$ use the simultaneous R23/R33 convention. In particular the signed series converges on some neighborhood of zero, is nonzero, and its order is exactly half the finite order of the original $A^{\rm geom}_{d,p}$ at zero. For every integer $r\ge1$, that original order is at least $2r$ if and only if $F_\theta^0\in \delta^r\mathcal H$. This is a local equality of analytic germs; no unit-disk convergence or integral-coefficient square root is assumed.

## A ratio estimate for every whole-disk analytic remainder

Fix $G\in\mathcal H$, with arbitrary $\mathbf C_p$ coefficients. For $j=p^\nu$ and $m=Mj$,
$$
           \lim_{\nu\to\infty}
            \frac{\kappa_{G,m}}{\kappa_{b,m}}=\frac{G(0)}{a_0}.
 \tag{3}
$$
The proof only uses bounds on a fixed strict closed disk, which may depend on $p$ and $G$. Use the same integral tame coordinate $Z_{\rm tame}$ as in R27, distinct from the Iwasawa coordinate above. Write $x=Z_{\rm tame}^M/p$, $\Phi=p X^{-M}=P(x)/x$. On $|x|=1$, $P$ and $x\Phi'$ have Gauss norm at most one. There is a disk of radius strictly greater than one in $x$ on which $P$ is analytic and $T/t=U$ is a unit upstairs, by the original R27 bounds.

Because $G$ is whole-disk analytic and tame invariant in the weight-one frame, $GB\,d\log X=G\,dt/((1-z)tU)$ descends on that disk to $\omega_x$ with at most a simple pole at zero of residue $G(0)/M$. Indeed the action on $Z_{\rm tame}$ is linear, the differential is invariant, and the pullback of $dx/x$ has residue $M$ at zero. Therefore $M\omega_x-G(0)dx/x$ is analytic on a disk of radius strictly greater than one. Integrating termwise after slightly shrinking its radius gives an analytic primitive $K_G$ of this difference, with bounded Gauss norm on the closed unit disk. No integrality or uniform bound in $G$ has been used. The original formal change of variable at zero gives
$$
 p^j\kappa_{G,Mj}
       =M\operatorname{Res}_{x=0}\Phi^j\omega_x
       =G(0)\mathcal B_j
          -j\operatorname{Res}_{x=0} K_G\Phi^{j-1}d\Phi,\qquad
 \mathcal B_j=[x^j]P(x)^j .
$$
The last residue has absolute value bounded by $\|K_G\|$ uniformly in $j$, using only $|x|=1$, where $\Phi$ and $x\Phi'$ have norm at most one. Thus the error is $O_p(j)$ with a constant allowed to depend on $G$. For the reference one gets the same formula with $a_0$ and its own constant. R27 gives $\mathcal B_j\bmod p=c_b^j\binom{Mj}{j}\ne0$ when $j=p^\nu$ by Lucas' theorem, and $p^j\kappa_{b,Mj}$ is a unit at those indices. Dividing the two estimates proves (3), including boundedness for the whole sequence.

## Extraction of every Taylor coefficient

For each $n$, (1) gives an analytic $G_n\in\mathcal H$ with $F=\sum_{r<n} a_r\delta^rB_0+\delta^nG_n$, $a_r=[Z^r]\mathcal R_F$. Since $\delta$ acts on the coefficient $\kappa_m$ as multiplication by $\gamma^m-1$, evaluation along $m=M p^\nu$ gives
$$
 \frac{\kappa_{F,m}}{\kappa_{b,m}}
      = \sum_{r<n}a_r Z_m^r
            + Z_m^n\frac{\kappa_{G_n,m}}{\kappa_{b,m}} .
 \tag{4}
$$
Here the tame reference agrees in those degrees with the original reference. For each fixed $n$ the final ratio is bounded by (3). Thus the sequence has the indicated formal asymptotic expansion to every order as $Z_m\to0$ through nonzero values. More precisely this proves an error $O_{p,n}(|Z_m|^n)$ after truncating through degree $n-1$. The constants may depend on $n$; convergence will follow separately.

R33 and R23 give the **exact** equality at these same indices
$$
 \frac{A^{\rm geom}_{d,p}(Z_m)}{C\sqrt\ell}
      = \ell^{-m}\biggl(c_\theta\bar u^m
                 \frac{\kappa_{\theta,m}}{\kappa_{b,m}}\biggr)^2
      =c_\theta^2(\bar u/u)^m
                 \biggl(\frac{\kappa_{\theta,m}}{\kappa_{b,m}}\biggr)^2.
$$
In the inert quadratic local field $\bar u/u$ has norm one, with its finite residue character killed by $M=p+1$. Its principal logarithm lies in the anti-invariant $p\mathbf Z_p$-line generated by $\log\gamma$, so $\lambda\in\mathbf Z_p$ and $(\bar u/u)^m=(1+Z_m)^\lambda$ for these $m$. The ratio on the right is bounded by (3); squaring its expansion (4) is therefore allowed to every fixed order. The analytic function on the left already has an ordinary Taylor series in $Z$. If the two formal series in (2) first differed in degree $h$, take the estimates through degree $h$ with error $O(|Z_m|^{h+1})$ and divide by $Z_m^h$ along this sequence to obtain a contradiction. This proves (2) without presuming convergence of $\mathcal R_{F_\theta^0}$.

The integral signed coefficient $A^{\rm geom}$ is not identically zero by the original nonzero central value at $m=M$ from R23/#17 R1. Its Taylor series at zero is therefore nonzero. Equation (2) gives it even order $2s$ and uniquely determines the square of the leading coefficient of the formal root. After extracting $Z^{2s}$ and this nonzero leading scalar, the remaining analytic unit has value one at zero. On a sufficiently small disk its square root with value one is given by the convergent binomial series ($p$ is odd). Formal uniqueness with that choice of leading coefficient identifies $\mathcal R_{F_\theta^0}$ with a convergent germ. Equation (1) gives the claimed correspondence of orders and divisibility. For a direct normalization check, R40 gives $F_\theta^0=\delta W_\gamma/\log\gamma$ and $W_\gamma(0)=-I_*$. Hence
$$
     [Z]\mathcal R_{F_\theta^0}
             =-\frac{I_*}{a_0\log\gamma}.
$$
Putting $Z=\gamma^m-1=m\log\gamma+O(m^2)$ in (2) gives exactly the previously registered R33 quadratic coefficient in the $m$ coordinate. Higher divisibility in this local analytic module has not been ruled out at infinitely many primes.

# R57.394. Cancellation of every apparent inert weight pole by the actual isogeny trace

Use $a\in\{1,3,137,219\}$ for a row, $(d,b)=(137,1),(219,3)$ for the two pairs, and let $p$ be any sufficiently large inert prime. Set $N=p+1$. The previous no-carry restriction on the actual rational quotient can be **removed completely**. In the exact frames of R287, R289 and R393 put
$$
 B_n^*=(-1/s_0)^n\binom{Nn}{n}.
$$
There exist overconvergent functions $\mathcal K_a(W)$ on the whole closed weight disk over the complete unramified coefficient ring $O$, with
$$
               K_{n,a}= B_n^*\,\mathcal K_a(n)\qquad(n\ge0).
                                                                    \tag{1}
$$
Both $\mathcal K_b$ are units. With $h=2$ if $w_d=2$ and $h=4$ otherwise, we have
$$
 \mathcal K_d(W)\in p^h W^2 O\langle W\rangle,\qquad
 \mathcal K_d(W)/(p^2 W^2)\equiv u_d\bmod p\quad\text{if }w_d=2,          \tag{2}
$$
where $u_d\ne0$ is R393 (3). In particular (2) of R393 for the rational numbers $R_d(Nn/4)$ holds at **every** positive integer $n$, irrespective of the number and length of carries.

## 1. The formal obstruction

Retain the variable $S$, $G=(1-S/s_0)G_0=D/E$, $L=D-NSD'+NSDE'/E$ of R393. Define
$$
 P_{k,a}(W)=[S^k]\,G_0(S)^{NW} L(S)Y_a(-pS),
 \qquad
 f_{k,a}(W)=(-s_0)^k P_{k,a}(W)
                   \frac{\prod_{i=0}^{k-1}(W-i)}{\prod_{i=1}^k(pW+i)}.
$$
At each nonnegative integer $n$, R289 (5) gives $K_{n,a}/B_n^*=\sum_{k=0}^n f_{k,a}(n)$. Every subsequent summand is zero. In the weight disk the rational functions can have simple poles at **all** negative integers $-m,\ m\ge1$. We first prove
$$
        \sum_{k\ge pm}\operatorname{Res}_{W=-m} f_{k,a}(W)\,dW=0
                         \qquad\text{for each }m\ge1.                   \tag{3}
$$
Here the sum of residues is taken before making any assertion about convergence of the uncorrected series at other weights.

At $-m$, direct cancellation of the one denominator factor $p(W+m)$ gives the individual residue for $k\ge pm$:
$$
 \frac{(-1)^{pm-1}(Nm-1)!}{p(m-1)!(pm-1)!}\,
   \binom{k+m-1}{Nm-1}s_0^k P_{k,a}(-m).
$$
For $0\le k<pm$ the binomial is zero. The estimates of R393 (4) also hold on donor rows with $h=0$, so the sums converge. Apart from a nonzero scalar, their sum is the residue at $S=s_0$ of
$$
       S^{m-1}G(S)^{-Nm} L(S)Y_a(-pS)\,dS
               = x^m D(S)Y_a(-pS)\,\frac{dx}{x},
             \qquad x=S/G(S)^N .                                     \tag{4}
$$
Indeed expand $G_0^{-Nm} L Y_a$ in powers of $S$, then take the residue after multiplying by $S^{m-1}(1-S/s_0)^{-Nm}$; this gives the same binomial times $(-s_0)^{Nm}s_0^{-pm}$ in addition to $s_0^k$. All these operations involve fixed-order derivatives of convergent series.

## 2. The trace on the marked correspondence

Here we use the **whole** original marked section and both horizontal periods. Write $A(B),C(B)$ for $a(B),b(B)$ in R286 (2), and let $F(B)$ be the outgoing algebraic section there for our row. The common rescaling of R287 only inserts fixed nonzero constants: in that frame take $q=C/(\beta A)$, $\beta=-3/4$, using the normalized equation, and use the same rescaling at both ends.

First work on a small characteristic-zero neighborhood of the canonical **source**, with coordinate $B_{\rm in}$. All its $N$ cyclic quotients extend separately there, with the original prime-to-$p$ marks sent by the quotient. Write $B_i$ for their outgoing coordinates, and $\lambda_i$ for the multipliers pulling back their invariant differentials to the source differential. Then identically as a germ
$$
                            \sum_i \lambda_i F(B_i)=0 .                  \tag{5}
$$
Indeed the distribution of R284 gives the sum over each line of the marked logarithmic derivative on the source. On summing over all lines the origin is counted $p+1$ times, every nonzero point of $E[p]$ once. For each source mark $Q$ the sum is therefore
$$
                       p\,h(Q)+p\,h([p]Q).
$$
Here $h$ is the unshifted smoothed logarithmic derivative. The second term follows by distribution for $[p]$, whose differential multiplier is $p$; equivalently sum the completed zeta over the full $p$-torsion as in R390. These identities hold in the varying family, by the same norm-of-divisors proof as R284. The original labels are the kernel of $\varepsilon_a$ modulo the Gaussian conductor, where $\psi_a((z))=\varepsilon_a(z)z$. At inert $p$, $\varepsilon_a(p)=\varepsilon_a(-1)=-1$ by primarity and the quadratic norm twist, as in R282 (6). Thus multiplication by $p$ on the labels sends the source marking set to its negative. This holds on every lift since multiplication by a rational integer respects the finite étale marking. The section $h$ is odd, proving (5). Auxiliary level used to rigidify the curves does not enter this sum.

Next, by the constant antidiagonal matrix throughout the connected supersingular isogeny tube in R286, there are two nonzero constants $c_1,c_2$, independent of $i$ and of the source parameter, with
$$
  \lambda_i A(B_{\rm in})=c_1 C(B_i),\qquad
  \lambda_i C(B_{\rm in})=c_2 A(B_i).
$$
These equations are the Hodge-line pullback in the two horizontal bases, not an identification of two independently trivialized Hodge sections. It follows that
$$
 q(B_i)=\frac{c_2}{c_1\beta^2 q(B_{\rm in})},\qquad
          \sum_i A(B_i)F(B_i)=\frac{C(B_{\rm in})}{c_2}
                                    \sum_i\lambda_i F(B_i)=0.           \tag{6}
$$

Now $U^N=-pS$. Near $S=s_0$ this has $N$ unramified inverse branches $U_i(S)$, one above each first-shell point by R287. Use its integral frame $K(U)A(B(U))=D(S)$, and the definition of $Y_a$ there as the invariant average of $F/K$. In particular
$$
 D(S)Y_a(-pS)=\frac1N\sum_i A(B(U_i(S)))F(B(U_i(S))),\qquad
                  x=\frac{q(B(U))^N}{-p\kappa^N}.                      \tag{7}
$$
For the second equality use $q=\kappa U E/D$. Compute (4) separately on each branch of the first equality, changing variable to the corresponding **source** coordinate $z=q(B_{\rm in})$ by the isogeny of that branch. This is a valid local change: $1/q$ on the outgoing disk has a simple zero at each of the points by $D=(1-S/s_0)E G_0$; $S$ is a local parameter there up to translation, and (6) makes $1/q(B_i)$ a nonzero constant times $z$. The quotient maps vary analytically since the characteristic-zero kernel is étale. Thus in each summand we obtain $x=c z^{-N}$ with the **same** constant $c$. Residue invariance under each change of uniformizer yields
$$
 \operatorname{Res}_{S=s_0}\left(x^m D Y_a\,dx/x\right)
  =-c^m\operatorname{Res}_{z=0} z^{-Nm}
                \left(\sum_i A(B_i(z))F(B_i(z))\right)\,dz/z=0
$$
by (6). This proves (3). The individual substitutions $S=S_i(z)$ need not be identical. In particular the vanishing of the trace does **not** say that $D Y_a$ in (7) vanishes at arbitrary nearby $S$.

## 3. Convergence, including the former poles

Use the Gauss norm with $v(W)=-1/32$. As in R393 (4) the binomial cost for $P_{k,a}$ from $G_0^{NW}$ is at most $(1/32+1/(p-1))k$ in degree $k$, so the bound $3k/4$ there persists for large $p$. For $f_{k,a}$ the denominator costs at most $\lfloor k/p\rfloor$ in this Gauss valuation and the numerator falling product costs $k/32$. Consequently $v_{\rm G} f_{k,a}\ge 2k/3$ for large $p$. This is a rational-function norm estimate, not yet analyticity.

For each simple pole $-m$ with $1\le m\le k/p$, its residue $c_{k,m}$ has valuation at least
$$
   3k/4-1-v_p((pm-1)!)-v_p((k-pm)!)\ \ge\
                       3k/4-1-(k-1)/(p-1).
$$
Here use the derivative of the denominator at $-m$ and integrality of the falling numerator there. Subtract all the fractions $c_{k,m}/(W+m)$ to obtain $g_{k,a}$. The remaining possible poles have absolute value $p$, so $g_{k,a}$ is analytic on the indicated larger closed disk. Its Gauss valuation is at least $2k/3-1$; the Gauss norm there computes the analytic norm since all inside poles are gone. Thus $\mathcal K_a=\sum_{k\ge0} g_{k,a}$ converges even on this larger disk.

At any fixed nonnegative integer $n$, we can sum the subtracted terms in either order: $v_p(n+m)\le\log_p(n+k)$ for the indices present, while the residue bound increases linearly. By (3) their aggregate is zero. This proves (1) exactly, not just a congruence to precision smaller than $p$.

At ordinary Gauss radius 1, the terms $k<p$ need no subtraction and their denominators are Gauss units. On a donor they give $\mathcal K_b\equiv Y_b(0)\ne0\bmod p$, by $G_0,L\equiv1$ and $Y_b(-pS)\equiv Y_b(0)$. On a target all are divisible by $p^h$ by R393 (4); for $h=2$ their sum divided by $p^2$ reduces to $u_d W^2$ by R393 (3). Terms $k\ge p$ have ample extra valuation by the preceding bound. Finally $\mathcal K_d(0)=0$. Its linear term is zero: at $n=p^t$ the scaled values are divisible by $p^{h+2t}$ by R393 and (1), since $B_n^*$ is a unit. Divide by $p^t$ and pass to the limit. This finishes (2).

The ratio of the interpolants therefore gives, by R289 (3)–(4),
$$
 \frac{\mathcal K_d(n)}{\gamma_{db,p}\mathcal K_b(n)}=
                         R_d(Nn/4)^2\qquad(n\ge0).
$$
At every positive index the factors $B_n^*$ cancel in characteristic zero. In particular by R393 (8) the donor integers have **exact** valuation $2v_p(n!)+2c(n)$; this same common square divides the two corresponding target integers as well. For either pair the extra valuation in the integer quotient is at least $h+2v_p(n)$, with equality everywhere in the branch $w_d=2$. This controls every carry but does not establish that the minimal branch occurs at infinitely many distinct primes.

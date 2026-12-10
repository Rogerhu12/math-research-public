# All ordinary Euler primitive radii and the actual logarithmic moments at each connected orbit

**Proved.** Retain the original $C=s_{225}$ in the Néron chart. At a sufficiently large split prime choose the ordinary parameter $T$, with $z=\Omega\log(1+T)$. Write $L=\log(1+T)$, $\Theta=L(1+T)d/dT=z\,d/dz$, and $I=\Theta^{-1}$ on germs of constant term zero, always taking primitive of constant zero. Let
$$
       C_0(T)=\frac{1}{p-1}\sum_{\epsilon\in\mu_{p-1}} C([\epsilon]T),
               \qquad [x]T=(1+T)^x-1.
$$
The subscript zero denotes this particular trivial tame projection. It is essential. The [full raw section](2026-12-08-a-fixed-euler-primitive-for-the-original-mellin-derivative-and-its-full-local-radius.md) already has nonzero residues before any higher test.

Let $\mu$ be the bounded measure of $C_0$. Its unit part $\nu$ is the tame average of the actual unit restriction of $C$. Both masses are zero. In the notation $p=a\pi$ use
$$
   \mu=\nu+\kappa[b]_*\mu,\qquad
       b=\pi/a\in p\mathbf Z_p^\times,\qquad \kappa=\eta_C/a
$$
by the [ordinary connected trace identity (3)](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). In particular no term of the inner ball is replaced by a formal vanishing hypothesis. Put $\mathcal L(x)=\log_p x$ on the units, zero on Teichmüller units, and $\rho_h=p^{-1/(p^{h-1}(p-1))}$ for $h\ge1$.

For $j,h\ge1$, the following are equivalent:

* The Taylor radius of $I^j C_0$ in $T$ is greater than $\rho_h$.
* For each $t\bmod p^h$ prime to $p$ and each $0\le i<j$,
$$
                    \int_{x\equiv t\bmod p^h}\mathcal L(x)^i\,d\nu(x)=0.      \tag{1}
$$
* At each character of $1+p\mathbf Z_p$ of order dividing $p^{h-1}$ the original unit Mellin transform (trivial tame) has a zero of order at least $j$.

Whenever these hold, the primitive converges on $|T|<\rho_{h+1}$. Write $N$ for the Amice transform of $\nu$. At every $\xi^{p^h}=1$ the actual values satisfy
$$
 \begin{split}
 (I^j N)(\xi-1)&=\frac{1}{j!}
        \int_{\mathbf Z_p^\times}(\xi^x-1)\mathcal L(x)^j\,d\nu(x),\\
 (I^j C_0)(\xi-1)&=\frac{1}{j!}\sum_{l=0}^{h-1}\kappa^l
        \int_{\mathbf Z_p^\times}(\xi^{b^l x}-1)\mathcal L(x)^j\,d\nu(x).
 \end{split}                                                               \tag{2}
$$
Thus the least $h$ failing (1) gives **exactly** the radius $\rho_h$. The condition with $h=0$ is empty and $I^j C_0$ always converges on $|T|<\rho_1$ by the logarithm coordinate there.

## Calculation on a full disk

The operator $\Theta$ commutes with substitution by $[b]$, as does $I$ on the chosen germs. On any disk of radius less than one,
$$
                    I^jN=I^jC_0-\kappa(I^j C_0)([b]T)
$$
gives convergence of the left side from the right. Conversely sum the iterates with factors $\kappa^l$; the substitutions by $[b^l]$ tend uniformly to zero on smaller closed disks by the formal multiplicative group law (or the exponential of $b^lL$). The series converges there, so it is enough to treat $N$. Evaluation at the torsion points then gives the second line of (2).

Assume (1). In each unit class modulo $p^h$ choose a lift $t\in\mathbf Z_p^\times$, and for $x$ in that class write $u=\log_p(x/t)\in p^h\mathbf Z_p$. With $B_t(T)=(1+T)^t-1$, the formal exponential of $\Theta$ gives
$$
 B_x(T)=\sum_{m\ge0}\frac{u^m}{m!}\Theta^m B_t(T).
$$
This follows on each $L$-coefficient since $\exp(u)=x/t$. Integrating on the class kills all $m<j$, also for powers of $u$ by translation. Hence
$$
 I^jN(T)=\sum_{t\bmod p^h}^{*}
       \int_{x\equiv t}\sum_{m\ge j}
           \frac{u^m}{m!}\Theta^{m-j} B_t(T)\,d\nu(x).               \tag{3}
$$
The asterisk restricts to unit classes. The subtraction of $1$ in $B_t$ uses the mass zero of $\nu$ and fixes the primitive constant.

For a closed radius $R<\rho_{h+1}$, the logarithm satisfies $\|L\|_R<p^h\rho_1$: the maximum of $p^l R^{p^l}$ over $l\ge0$ at the boundary $\rho_{h+1}$ is $p^h\rho_1$ (the two maximizing indices are $h,h+1$). For $k\ge1$ one has
$$
          \Theta^k B_t=(1+T)^t\sum_{i=1}^k {k\brace i}(tL)^i
$$
with integral Stirling numbers of the second kind. The Gauss norms in (3) are therefore bounded by
$p^{-hm}p^{m/(p-1)}\max(1,\|L\|_R)^{m-j}$, tending geometrically to zero uniformly in $x$. This proves convergence on the asserted disk. At a $p^h$-torsion point $L=0$, only $m=j$ contributes. The term has $\xi^t=\xi^x$, and replacing $u^j$ by $\mathcal L(x)^j$ changes only lower moments on that class. This proves (2).

## Necessity and the designated derivative

Suppose $I^jN$ converges beyond $\rho_h$. Then $I^iN$ vanishes at every such torsion point for $0\le i<j$, since each results from applying $\Theta$ at least once. First, finite additive Fourier inversion of $N$ gives (1) in degree zero. Inductively assume the conditions below $i$; the already proved first line of (2) for $i$ now shows that every additive Fourier coefficient of the vector of $i$th moments equals the same scalar. Hence the vector is supported on the zero class. As the measure is on units this gives zero everywhere, proving (1).

Finally multiplicative Fourier inversion on the unit classes, using tame invariance, gives the stated Mellin equivalence. Indeed logarithmic differentiation in the weight character multiplies the measure by $\mathcal L(x)$, with a fixed nonzero scalar if the principal generator is changed, and the logarithmic derivatives up to degree $j-1$ detect precisely the indicated order of vanishing.

In particular at every nontrivial first-level point $\xi$ one gets
$$
      IC_0(\xi-1)=-\frac p{p-1}\int\mathcal L(x)\,d\nu(x)
                 =-\frac{p\log_p(1+p)}{(p-1)^2}A_p,                \tag{4}
$$
where $A_p$ is the actual logarithmic reading of the [ordinary comparison, (1)](2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md). Here $\xi^x$ has tame average $-1/(p-1)$ and the inner terms are zero. The differential of $I^2C_0$ thus has at each such point the same residue (4), of valuation $2+v_p(A_p)$ for a nonzero reading. Its radius is $\rho_1$ precisely when the whole usual primary group is finite; otherwise its radius is at least $\rho_2$. No individual value of the unprojected primitive is used.

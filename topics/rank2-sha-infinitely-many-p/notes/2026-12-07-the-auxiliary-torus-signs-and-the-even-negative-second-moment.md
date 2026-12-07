# The two auxiliary signs, an exact four-term sigma formula, and the surviving even moment

Use the definitions and both theta normalizations of the [holomorphic marking and exact old return](2026-12-07-holomorphic-markings-and-the-exact-single-prime-43-return.md). Write $b=17$ for the coefficient of $E$ and $F=\mathcal F_{(-\delta,-1,0,0,0,0)}$. All formulas below concern the original six-factor source $S$.

## The full section on $E\times E$

Use $x=x(z)$, $y=y(z)$, $X=x(w)$, $Y=y(w)$. In exactly the sigma trivialization of the marking one has
$$
 F(z,w)=S(z)\sigma(w)^4\left(X^2+xX+\frac{2b}{x}
                              +\frac{2yY}{\delta x}\right).
 \tag{1}
$$
The rational expression extends across its displayed denominators by the original holomorphic identity. To prove it, expand $F$ in the basis $\sigma(w)^4\{X^2,Y,X,1\}$ of $V_4$. At $w=0$, the leading terms are $1,-w,w^2,w^4$, respectively, and the next corrections in each lie at least six powers higher, by the equianharmonic symmetry. Thus $F(z,0)=S$ gives the first coefficient. The first derivative is
$$
 H=-\frac{S}{\delta}D\log x=-\frac{2yS}{\delta x}.
$$
For the second derivative use $\zeta'=-x$, $y^2=x^3+b$, and
$$
 x(\delta z)=\delta^{-2}x(1+4b/x^3),\qquad
 y(\delta z)=\delta^{-3}y(1-8b/x^3).
$$
These division identities follow by twice logarithmically differentiating $\sigma(\delta z)=\delta x\sigma(z)^3$ and then differentiating once more. It follows that
$$
 \partial_w^2 F(z,0)=S\big((D\log x/\delta)^2-\delta^2 x-x(\delta z)\big)=2xS .
$$
Finally $F(z,\delta z)=0$ because the factor $\sigma(\delta z-w)$ vanishes. Substituting the two division identities determines the remaining coefficient to be $2bS/x$. This proves (1).

In particular the entire odd part in $w$ is the pure tensor $-H(z)\sigma(w)^4 y(w)$. Its second factor vanishes at $w=0$. The three even first factors are $S,xS,S/x$.

## The actual even and odd auxiliary projectors

Let $\ell$ be an odd rational prime, split in $K$, prime to $2\cdot3\cdot17p$. Suppose $M=\ell^n$ and $A^2+34B^2=M^2$, with $A,B$ units at $\ell$, $A\equiv M$ and $B\equiv0\bmod136$. Put
$$
 G_\pm=\begin{pmatrix}A&\mp2B\\ \pm17B&A\end{pmatrix},\qquad
 R_\pm(z)=F(Az,\pm17Bz).
$$
In the degree-$34M^2$ theta space define $C_\ell$ to be the local Weil action of $-I$ on the $\ell$-primary part, fixing the level-$34$ factor and normalized to fix the scalar-isogeny old line in the $\ell$ factor. Explicitly on the standard theta basis with frequency index $j\bmod34M^2$ it sends $j$ to $rj$ where $r\equiv1\bmod68$ and $r\equiv-1\bmod M^2$. This permutation implements the indicated clock and shift automorphism, and fixes the pulled-back old sections. Then for **every** $F_0\in V_{34}\boxtimes V_4$,
$$
 C_\ell^{(z)}G_+^*F_0=G_-^*F_0,\qquad C_\ell R_+=R_- .
 \tag{2}
$$
On the product of zero-characteristic standard theta sections, both pullbacks have coefficients one on their respective frequency supports, as in the proof of the old scalar. In the scaled indices $(j_z/34,j_w/4)=(s,t)$ those supports reduce modulo $M^2$ to
$$
 (s,t)=(Ah\pm2Bk,\mp17Bh+Ak),\qquad
 t\equiv \mp 17B A^{-1}s\bmod M^2 .
$$
The determinant is $M^2$ and $A$ is a unit, so each whole graph occurs. The indicated permutation changes precisely the sign of $s$ on this primary component. All other frequency components agree. Both maps intertwine each lower clock and shift by the same label, since $G_\pm\equiv MI\bmod136$ and $C_\ell$ fixes the entire prime-to-$\ell$ theta group. The orbit of the test vector spans the lower product representation, which proves (2); restriction at $w=0$ gives the second equality.

Here $-I$ is the unit $-1$ in the split norm-one torus at $\ell$. Thus $(R_+-R_-)/2$ is supported entirely on characters $\chi$ with $\chi(-1)=-1$, to all orders. Every character of $p$-power order is even for $p>7$. In particular projection onto the whole block of $p$-power angular characters kills this antisymmetric difference exactly. The assertion uses only the order-two projector and does not require division by $\ell-1$.

This also applies when the auxiliary prime is chosen separately at each study prime and $\ell-1$ has arbitrarily large $p$-adic valuation. More explicitly, fix positive $k$ and $N>2k$ and take $L=\mathbf Q(\sqrt{-34})$. In $\mathcal O_L\otimes\mathbf Z_p$ take a norm-one unit $h=(1+p^k\sqrt{-34}/2)/(1-p^k\sqrt{-34}/2)$. Choose degree-one prime ideals $(\alpha)$ of $L$ with $\alpha\equiv h\bmod p^N$, $\alpha\equiv1\bmod136$ and rational norm $\ell$ split in $K$. Infinitely many exist by the ray-class prime-ideal theorem with Chebotarev in the compositum with $KL$. The prescribed Frobenius conditions are compatible since $KL/L$ ramifies at $3$ and the ray class field used here is unramified there. Prime ideals of absolute residue degree greater than one have density zero among prime ideals of $L$. Put $A+B\sqrt{-34}=\alpha^2$ and $M=\ell$. The two conjugate factors of $\ell$ show $A,B$ are units at $\ell$, and the ray gives $\ell\equiv1\bmod p^N$, $v_p(17B/M)=k$. In particular increasing $N$ relative to $k$ does not change the conclusion of (2).

## The second directional derivative on the even block

Fix the branch $u=(1-2v^2/17)^{1/2}$ with $u(0)=1$. In the ordinary normalization of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md),
$$
 \left.\frac{d^2}{dv^2}J_p\big(F(uz,vz)\big)\right|_{v=0}
 =-\frac{2\Omega_p^2}{\log_p(1+p)}
      \int_{\mathbf Z_p^\times} a^{-2}\,d\nu_{xS}(a).
 \tag{3}
$$
Indeed for the six additive variables put $X_0=\sum c_i x_i$, $Y_0=\sum d_i x_i$. On $X_0$ a unit the normalized logarithm has second derivative $(u''(0)-(Y_0/X_0)^2)/\log_p(1+p)$. The constant integrates to zero by the true unit mass of $S$. Pushing forward $Y_0^2$ times the product measure gives $\Omega_p^2\nu_{\partial_w^2F(z,0)}$ and (1) identifies the section. The first derivative on the odd block remains the proven nonzero $\Omega_p N_p(H)/\log_p(1+p)$. Formula (3) identifies a distinct integral in the even block. Averaging by $-1$ alone does not project further onto the full unramified angular character.

A possible higher-weight Katz comparison for $m=-2$ would have infinity type $(-1,2)$, conjugate to $(2,-1)$. It requires the actual finite eigenvector components and their periods. The generalized Rubin formula of Longo, Vigni and Wang, Theorem A (Theorem 6.18), assumes that the corresponding Katz value outside the interpolation range is nonzero; Remark 6.19 distinguishes this assumption from a nonzero complex derivative. It therefore gives no unconditional nonzero value for (3). [Primary text](https://arxiv.org/pdf/2501.03673).

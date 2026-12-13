# Every additive residue of the native Amice measure is an opposite point value and one integral two-variable family contains the original Mellin axis

Take the original conductor-$f=90$ elliptic function $G$ on $A:y^2=x^3+225$, the old character $t$, and a sufficiently large ordinary mark $p=\pi\bar\pi$. The connected axis is $A[\pi^\infty]$ and $\lambda=\bar\pi$ is a unit at the study place. Let $\iota:\widehat{\mathbf G}_m\to\widehat A$ be the chosen original connected trivialization. The bounded measure $\nu_G$ on $\mathbf Z_p$ has Amice transform $G(\iota(X))$. Its unit restriction on the trivial tame component is the genuine native ordinary Mellin series.

Choose compatible primitive roots $\zeta_{p^b}$ and put $C_b=\iota(\zeta_{p^b}-1)$. Let $Y_b\in A[\lambda^b]$ be the unique point satisfying $e_{p^b}(C_b,Y_b)=\zeta_{p^b}^{-1}$ for the [original symplectic pairing convention](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Put $T_b=[\pi^b/f]Y_b$ on the opposite kernel. Then $[\lambda]T_{b+1}=T_b$ and
$$
 \boxed{\displaystyle
    \nu_G(j+p^b\mathbf Z_p)
                =\left(\frac{t(\lambda)}{\lambda}\right)^b
                            G([j]T_b)}
       \qquad(b\ge1,\ j\in\mathbf Z/p^b).                              \tag{1}
$$
The equality holds before projecting to characters, including zero and every nonprimitive label. It gives the native measure itself at the study prime, with a genuine compatible point on the unramified axis. The [first-layer Fourier companion for $\partial G$](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) concerns the differentiated source and its distinct companion. Equation (1) concerns $G$ and all depths.

## Symplectic reciprocity at arbitrary depth and the precise generator

The complete self-dual identity extends from a split prime to $N=p^b$:
$$
          \sum_{U\in A[N]}e_N(U,P)G(U)=N\,G([f]^{-1}P).
$$
Indeed in the cited proof with the old Kronecker kernel the partition of the defining lattice series by $N\Lambda$ is valid for any integer $N$ prime to $f$. The exchanged old kernel is the same fixed function $H=G$ by its old residues, zero trace and already determined sign. The only remaining scalar is $t(N)^{-1}=1$, since $t(p)=1$. At $P=O$ both sides are zero by the distribution law and $G(O)=0$.

Take $P=[f]T$ with $T\in A[\lambda^b]$. Split $U=S+S'$ along the two kernels. The pairing with $S'$ is trivial by isotropy. Summing over $S'$ applies the old distribution formula to give $\lambda^b t(\lambda)^{-b}G([\lambda^b]S)$. Replace $[\lambda^b]S$ by a new variable $S$ and move its inverse through the pairing by the dual isogeny. This gives exactly
$$
   \sum_{S\in A[\pi^b]}e_N(S,[f/\pi^b]T)G(S)
               =\pi^b t(\pi)^{-b}G(T).
$$
Division by $N$ and finite additive Fourier inversion of the Amice transform at $\zeta_N^k-1$ prove (1) with the indicated sign. The pairing compatibility at successive $p$-power levels gives $[p]Y_{b+1}=Y_b$, hence $[\lambda]T_{b+1}=T_b$. A different compatible primitive system of roots multiplies both $C_b$ and the exponent of the target pairing by the same unit and leaves $Y_b$ unchanged. Every other $\lambda$-compatible primitive system on the opposite axis is a single fixed $\mathbf Z_p^\times$ multiple of this one.

## The bounded integral unramified period with the longest possible initial agreement

Use $\phi$, $\Omega_p$, $\gamma=1+p$, $v=\log_p\Omega_p/\log_p\gamma$, $\phi v=v-a$, $h=v_p(a)$ of the [connected-period calibration](2026-12-13-the-genuine-connected-period-centers-the-opposite-moments-and-its-frobenius-depth-gives-the-exact-radius-and-factorial-denominators.md). Write $U=\widehat{\mathbf Q_p^{\mathrm{ur}}}$. There is an explicit integral unit
$$
 \mathcal Y(X)=(1+X)^v
         \prod_{j\ge h+1}(1+X^{p^j})^{-a/p^j}
                  \in 1+X\mathcal O_U[[X]],\qquad
 \phi\mathcal Y=(1+X)^{-a}\mathcal Y.                                \tag{2}
$$
The expression is taken coefficientwise as a characteristic-zero formal series. Its first possible difference from the actual period power occurs in degree $p^{h+1}$, where the difference of the coefficients is exactly $-a/p^{h+1}$, of valuation $-1$. The period power itself has valuation $-1$ in this coefficient. Thus no integral series can agree longer. Changing $\Omega_p$ by a $\mathbf Z_p^\times$ multiple multiplies $\mathcal Y$ by precisely the corresponding integral translation $(1+X)^{\log_\gamma\langle u\rangle}$.

For integrality write $\log\mathcal Y=\sum_{n\ge1}c_n X^n/n$, where
$$
      c_n=(-1)^{n-1}\big(v-a\max(v_p(n)-h,0)\big).
$$
Since $p$ is odd, $c_{pn}-\phi c_n$ is $(-1)^{n-1}a$ when $v_p(n)<h$, and zero otherwise. Therefore the coefficients of $\log(\mathcal Y(X)^p/\mathcal Y^\phi(X^p))$ belong to $p\mathcal O_U$. Dwork's integral power-series criterion gives (2). For completeness the criterion here follows inductively: if $F\in1+XU[[X]]$ and $F^p/(F^\phi(X^p))\in1+pX\mathcal O_U[[X]]$, divide by an integral polynomial matching the already integral initial coefficients. Its corresponding quotient is $1$ modulo $p$ by Frobenius. The first remaining coefficient $c$ of the normalized series contributes $pc$ to that degree, hence $c$ is integral. This proves the claim at every degree.

At any nonzero $s\in\mathbf Z_p$ the correction on the genuine weight $X=\gamma^s-1$ satisfies
$$
 v_p\!\left(\frac{\mathcal Y(\gamma^s-1)}
                   {\exp(s\log_p\Omega_p)}-1\right)
            =p^{h+1}(1+v_p(s))-1 .
$$
In its logarithm the first product factor in (2) gives that valuation, and all later ones have strictly larger valuations. The substitution is inside the common convergence disk. In the language of [Loeffler and Zerbes, Section 3, Proposition 3.6](https://arxiv.org/abs/1108.5954), integral Frobenius eigenseries describe the unramified Yager module. Formula (2) specifies a bounded basis for the indicated scalar transformation law: any other integral eigenseries divided by $\mathcal Y$ is integral and Frobenius invariant, and conversely. If the transformation is imposed only for $\phi^d$, the coefficient field after division is the unramified extension of degree $d$.

## The two axes in one integral family

Let $W$ denote the point with independent Néron formal parameter $w=-x/y$. Define the following $\mathcal O_U[[w]]$-valued measure on $\mathbf Z_p$ by all its additive cosets:
$$
  \mathcal D_W(j+p^b\mathbf Z_p)
      =\left(\frac{t(\lambda)}{\lambda}\right)^b
             G([\lambda]^{-b}W+[j]T_b),\qquad b\ge1.                 \tag{3}
$$
Here $[\lambda]^{-b}$ is the inverse on the study formal group, an integral automorphism. At every label, including the origin, the reduction of the $p$-power point misses the nonzero prime-to-$p$ old poles. The old function has integral expansion on each such residue disk, uniformly bounded in the integral power-series norm. The sum of the $p$ terms above one label at the preceding level agrees with it by the $\lambda$-kernel distribution formula. This proves compatibility and boundedness of (3).

Form the opposite unit-restricted, tame-trivial transform
$$
 \mathcal D(w,X)=\int_{\mathbf Z_p^\times}(1+X)^{\log_\gamma\langle x\rangle}
                                                   d\mathcal D_W(x).
$$
Take $d$ sufficiently divisible to fix the old data and kill the tame part of $q_p^d$. In (3) the action of $\phi^d$ on $T_b$ is multiplication by $q_p^d$. It fixes the coefficients of the formal group law and the independent parameter $w$. Thus $\phi^d\mathcal D=(1+X)^{-da}\mathcal D$, and the entire quotient $\mathcal D(w,X)/\mathcal Y(X)$ belongs to $\mathcal O_{\mathbf Q_{p^d}}[[w,X]]$, with $\mathbf Q_{p^d}$ denoting the unramified degree-$d$ extension. In particular this division preserves, through degree $p^{h+1}-1$, the Taylor series obtained using the actual period $(1+X)^v$. It provides a bounded correction on the entire disk, including the first four digits in positive integral weights.

With $M_G(X)$ denoting the original unit-restricted tame-trivial Mellin series in the $\gamma$ coordinate, the two specializations are exactly
$$
 \mathcal D(0,X)=M_G(X),\qquad
 \mathcal D(w,0)=G(W)-\frac{t(\lambda)}{\lambda}G([\lambda]^{-1}W).
                                                                         \tag{4}
$$
The first is (1). For the second sum the first-level entries over $j\in(\mathbf Z/p)^\times$, using the distribution formula to evaluate the complete $\lambda$-kernel trace and subtracting its single omitted entry. If one first rescales $W$ by $\lambda$ this is $(t(\lambda)/\lambda)$ times the more usual expression $(\lambda/t(\lambda))G([\lambda]W)-G(W)$.

Finally substitute $W=\iota(Z)$ in the second axis, view its bounded power series as the additive Amice transform in $Z$, and take the connected unit restriction and trivial tame Mellin transform. In the arithmetic weight notation $X=\gamma^s-1$ the result is
$$
        \left(1-\frac{t(\lambda)}{\lambda}\langle\lambda\rangle^{-s}\right)
                              M_G(\gamma^s-1).                         \tag{5}
$$
This follows by pushforward of the measure under the unit $\lambda^{-1}$. The multiplier is nonzero at the center because $\lambda$ is not a root of unity. Thus either axis recovers the original central order, and the first one identifies its exact nonarchimedean measure without any Gauss factor. The nonzero Teich mass of the [opposite integral](2026-12-13-nonzero-continuous-logarithmic-moments-of-the-original-opposite-integral-at-the-torsion-center-and-bounded-valuation-on-moving-primitive-wild-layers.md) belongs to $\log\mathbf f$; the measure in (1) uses its invariant point derivative $G$ and has zero mass. Its second logarithmic moment remains the substantive arithmetic question.

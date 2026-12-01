# Two quaternary neighbor sums of fixed norm in the actual ordinary Fourier expression

**已证明。** 对分裂正则环素 $\ell$，普通投影截断后含 $\ell^2,\ell^4$ 的两个 Fourier 指标，可以严格改为固定四元二次格属中范数 $n$ 的向量和。两项分别经过一条及两条真实 $\ell$-邻边。原格中可除 $\ell$ 的高斯坐标所贡献的固定指标项，在一阶角上全部抵消。对正规化的完整反向有限二次曲面还可准确求出角和。原 Fourier 表达式中每条路径仍带终点、标量和有限标记。

Use the split regular construction and its [uniform finite ordinary projection](R1082-a-uniform-finite-ordinary-projection-for-the-first-angular-coefficient-at-the-split-regular-prime.md). Put $I=\mathbf Q(i)$, $K=\mathbf Q(\sqrt{-7})$, and set $L=\mathcal O_I\oplus\mathcal O_K$ in $V=I\oplus K$, with positive definite integral quadratic form
$$
 Q(x,y)=N_I x+N_K y,\qquad
 B(v,w)=Q(v+w)-Q(v)-Q(w).
$$
The discriminant squareclass is $7$. Take $\ell$ inert in $I$, split as $\mathfrak l\bar{\mathfrak l}$ in $K$, with $\ell\equiv1\bmod m$, $m=p^a$, and $(137/\ell)=-1$. The coefficient ring is $\mathcal O[C_m]$ with digit $d_+$ on the actual single-prime ray $\mathfrak l$. The weight-one theta in the holomorphic product is $\theta_K(\nu\rho)$ with $\rho(\mathfrak b)=[d_+(\mathfrak b)]$. At $\mathfrak l$ exclude ideals divisible by that prime even at augmentation. The Gaussian factor is $f_\kappa=\theta_I(\psi^{\kappa-1})$, $\kappa$ even, on the level-$32$ curve $E_1$. We use the unstabilized-at-$p$ tame product $h=f_\kappa\theta_K(\nu\rho)$, as permitted in the finite ordinary expression. Fix $n=p^Jn_0>0$ before choosing $\ell$ and discard $\ell\mid n$.

### Removing the entire imprimitive contribution

Write $a_j=a_{\ell^{2j}n}(h)$ and let $P_j$ be the part of this coefficient in which the Gaussian ideal is prime to $\ell$. For $j=1,2$ put $u=\ell^{\kappa-1}$. Write
$$
      \omega=\rho(\bar{\mathfrak l})^2
$$
for the actual group element, which depends on the single-prime ray. It is defined since the conjugate prime is prime to $\mathfrak l$. Then
$$
       a_j=u\omega a_{j-1}+P_j.                         \tag{1}
$$
Indeed divisibility of the Gaussian ideal by the inert prime $(\ell)$ divides its norm by $\ell^2$. The other ideal has norm divisible by $\ell^2$ as well and is prime to $\mathfrak l$, so it must be divisible by $\bar{\mathfrak l}^{\,2}$. Removing these two factors, and reinserting them, is a bijection on pairs of ideals satisfying the fixed prime-to-conductor conditions. The factors of the coefficients are
$$
      \psi((\ell))^{\kappa-1}=(-\ell)^{\kappa-1},
      \qquad \nu(\bar{\mathfrak l})^2=(137/\ell)=-1.
$$
Here $\psi((\ell))=\chi_{-4}(\ell)\ell$ is the restriction of the CM character of the original elliptic curve. All $2$ and $137$ finite parts are included in these formulas.

The operator $S_\ell=U_\ell^2-u$ for total weight $\kappa+1$ has precisely the fixed term $u$, since the fixed nebentype at $\ell$ is $1$. It follows from (1), integrally before truncation, that
$$
     a_n(S_\ell^2h)
        =u^2(\omega-1)^2a_0+u(\omega-2)P_1+P_2.          \tag{2}
$$
The first term is identically zero in the angular ring modulo $([\delta]-1)^2$. In particular the coefficient at fixed index $n$ in the unmodified product does not provide a separate unshifted contribution.

### Actual neighbors and the finite fixed set of norm vectors

Since $I$ and $K$ have class number one, the unrestricted ideal sum is equivalently a sum over pairs of nonzero integral elements with weight
$$
 \frac18\,\psi((x))^{\kappa-1}\nu((y))\rho((y)).
$$
The factor $8$ is the product of the two unit-group orders. At the fixed conductors use zero when an ideal is forbidden. At $\mathfrak l$ require $y_+\ne0\bmod\ell$, where $y_+,y_-$ denote the two split coordinates. All three conditions $x\not\equiv0$, $y_+\ne0$, $y_-\ne0$ hold on $P_j$: the identity $N_I x+y_+y_-=0\bmod\ell$ and inertness of $I$ prove the last one. The ray digit on principal ideals is the corresponding digit of $y_+$ or its fixed reciprocal convention.

For an integral lattice $M$ locally unimodular at the odd prime $\ell$ and an isotropic line $a$ of $M/\ell M$, lift a generator to $v\in M$ with $\ell^2\mid Q(v)$ and define
$$
  M(a)=\ell^{-1}\mathbf Z v+
       \{w\in M:B(w,v)=0\bmod\ell\}.
$$
This is the unique $\ell$-neighbor attached to $a$. Changing the lift with the same isotropic line and norm divisible by $\ell^2$ gives the same lattice. It is integral, is in the genus of $M$, and agrees away from $\ell$. The displayed formula shows that if $w\in M$ is primitive modulo $\ell$ with $\ell^2\mid Q(w)$, then $w/\ell$ is in precisely this neighbor for $a=\langle\bar w\rangle$: use $w$ itself for the lift, and observe that $\ell M(a)\bmod\ell$ is the line $a$. [Chenevier, *Statistics for Kneser $p$-neighbors*, §1.3](https://arxiv.org/abs/2104.06846).

The first mod-$\ell$ lines in $P_j$ are exactly among
$$ e(t)=(t,1,-N_{\mathbf F_{\ell^2}/\mathbf F_\ell}(t)),\qquad t\in\mathbf F_{\ell^2}^{\times}. $$
This parametrizes the complete nonaxis part of the quadric, with the actual unit $y_+$ as scalar. For $j=1$ a vector $v$ in $P_1$ therefore gives the unique path $L\to L_1$ containing $v/\ell$. For $j=2$, $v/\ell$ is primitive modulo $\ell$ in $L_1$: otherwise $v\in\ell^2 L_1\subset\ell L$. Its norm is divisible by $\ell^2$; thus it gives the unique next neighbor containing $v/\ell^2$. This step cannot return to $L$. Conversely for each such length-$j$ path with endpoint $M$ and each $z\in M$ of norm $n$, set $v=\ell^jz$. Keep exactly those $v$ with the stated unit conditions in $L/\ell L$ and the original fixed conductor conditions. The successive uniqueness just proved recovers precisely this path. Indeed $\ell L_{i+1}\subset L_i$, so for $j=2$ also $v/\ell\in L_1$. This is a bijection, counting actual paths, without automorphism averages.

Choose fixed representatives $M_c$ for the finite genus and a rational isometry $g_\pi:M_c\overset\sim\to M$ for each endpoint. In the inverse sum use exactly
$$
     v=\ell^j g_\pi z,\qquad z\in M_c,\quad Q(z)=n.       \tag{3}
$$
Positivity makes the collection of these $z$ over the fixed representatives finite and independent of $\ell$. At any $v$ compute the original weight on its actual two coordinates as just specified, including the $137$ character, the finite CM character at $2$, the whole factor $\psi((x))^{\kappa-1}$, and the ray digit of $y_+$. Changing an isometry permutes the complete set of $z$ and leaves the resulting sum unchanged. Equation (3) keeps fixed-norm vectors even at the second shell, and introduces no $p$-denominators. Replacing the first-variable form or the $137$ level by a separate finite trace requires transporting its actual old arrows as well. Formula (3) is for the stated product before any further tame traces.

There is a precise distinction between the known finite norm set in (3) and prescribing its angular factors by Kummer theory. Locally $\ell^j g_\pi\bmod\ell$ has image contained in the first isotropic line, since $\ell^j M\subset\ell L_1$. On any path contributing to the sum this map has rank one. Its coefficient along $e(t)$ is a nonzero linear functional $f_\pi$ on $M_c/\ell M_c$: the actual input to $d_+$ is $f_\pi(z)$. Equivalently its representing vector via the bilinear form is the pullback under the adjoint map of the functional $y_+$. This vector is isotropic modulo $\ell$: locally one can use the exact isotropic dual vector $(0,0,1)$, and the adjoint of $\ell^j g_\pi$ is an integral similitude of multiplier $\ell^{2j}$. The fixed vector $z$ alone therefore does not determine the ray symbol independently of the path. Changing from an isotropic projective line to a normalized vector on it also introduces its scalar.

### A complete normalized finite sum

In the split coordinates just used, for any fixed residue vector $z=(x,y_+,y_-)$ with $Q(z)=n\ne0$ and $y_+y_-\ne0$, one can compute exactly the *unfiltered* normalized reverse sphere:
$$
 \sum_{\substack{t\in\mathbf F_{\ell^2}^{\times}\\ B(e(t),z)\ne0}}
       d_+\big(B(e(t),z)\big)
    =-\ell\,d_+(n/y_+)-d_+(y_-)
    =d_+(y_+/y_-)-d_+(n)\pmod m .                       \tag{4}
$$
In fact
$$
 B(e(t),z)=\frac n{y_+}-y_+N(t-x/y_+).
$$
As $t$ traverses the entire quadratic residue field, each nonzero possible value occurs $\ell+1$ times except the nonzero value $n/y_+$, which occurs once. The product of these nonzero values is $(n/y_+)^{-\ell}$, because the product of the nonzero base-field elements is $-1$ and $\ell+1$ is even. Deleting $t=0$ removes $y_-$; applying the digit gives (4). For $z$ in the original lattice these last symbols are respectively fixed quadratic-field and rational Kummer inputs. A general endpoint in (3) has its own isometry and its own marked path. Substituting (4) for that filtered sum would additionally require the appropriate distribution of endpoints, the actual scales of $f_\pi$, and the transported fixed weights. No such distribution or nonzero global first moment is asserted here.
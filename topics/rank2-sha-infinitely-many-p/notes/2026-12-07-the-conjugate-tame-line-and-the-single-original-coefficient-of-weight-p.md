# The conjugate tame line bounds the original coefficients of indices $p-1+l(p^2-1)$

Use either fixed quadratic twist by $506$ in its own native formal coordinates. Put $q=p^2$, $M=q-1$ at a sufficiently large good inert prime and let $f_n=[z^n]D\log\Phi(t(z))$ be the coefficients of its complete function. With $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, the complementary finite character gives
$$
 \boxed{\qquad v_p(f_{p-1+lM})\ge s-l\qquad(l\ge0).\qquad}           \tag{1}
$$
This is a second row of the [two-variable global determinant](2026-12-07-the-entire-first-wild-selmer-augmentation-bound-on-the-two-minus-seven-twists.md); its indices supplement the [first scalar rows](2026-12-07-an-integral-selmer-bound-for-every-invariant-logarithm-coefficient-on-the-two-quadratic-twists.md). In particular, on the positive twist an infinite usual primary group forces $p^4\mid f_{p-1}$, and on the negative twist it forces $p^5\mid f_{p-1}$. A failure for one of the two curves proves finiteness on that curve. All these coefficients are taken on the original fixed curve before changing to its strict Lubin–Tate parameter.

## Two distinct scalar operations

Use the same $\mathcal O=\mathcal O_{K_p}$, residue field $k=\mathbf F_q$, physical Tate character $\rho$, formal variable $Y$, compatible sequence of division points, invariant derivative $D$ and Coleman function for each actual unit as in the determinant argument. Write $\sigma$ for the nontrivial automorphism of $\mathcal O/\mathbf Z_p$, and $\bar\rho=\sigma\circ\rho$. Form the module of norm-compatible units tensored *externally* with $\mathcal O$. On it use the semilinear isomorphism
$$
 \iota\left(\sum_i U_i\otimes a_i\right)=\sum_i U_i\otimes\sigma(a_i).
$$
It fixes each actual unit $U_i$, at every layer. The same scalar operation on the complete global and local complexes sends the coefficient character $T=\rho^{-1}(1)$ to $T'=\bar\rho^{-1}(1)$, since the cyclotomic character takes rational $p$-adic values. The dual Tate basis is replaced by its conjugate basis. It sends the finite Kummer subspaces to each other: the two coefficient-conjugate lattices are the CM lattices on the same underlying $p$-adic representation, with the corresponding point Kummer maps. Equivalently the Weil identification exchanges the dual-conjugate CM lines, and the underlying point Kummer map is defined integrally. The global residual Selmer dimension on the conjugate complex is thus the same $s$. Applying $\iota$ to the integral free presentation, its determinant basis and its primitive elliptic-unit vector gives the corresponding presentation and vector for $T'$. This operation fixes the group elements and acts on the character values in the group-ring coefficients. It does not replace the curve, the physical formal coordinate or the invariant differential by their conjugates.

Let $\omega$ be the Teichmüller part of $\rho$. The actual unit in the second complex has idempotent
$$
 e_{\omega^p}=\frac1M\sum_{a\in\mu_M}a^{-p}[a]=\iota(e_\omega).
$$
In the physical coordinate $[a]Y=aY$. If $g_U=D\log\operatorname{Col}(U)$, one has $g_{[a]U}(Y)=a g_U(aY)$. Consequently
$$
 g_{e_{\omega^p}U}(Y)=\sum_{n\equiv p-1\ (M)}[Y^n]g_U(Y)\,Y^n.       \tag{2}
$$
For $\gamma$ in the wild group the dual twist cancels $\bar\rho(\gamma)$, while physical differentiation gives $\rho(\gamma)$. The scalar row extracting the invariant-logarithm coefficient in degree $m=p-1+lM$ therefore transforms by $\rho(\gamma)^{m+1}/\bar\rho(\gamma)$. On tame inertia this character is trivial because $a^{m+1}=a^p$; on the wild group it reduces to $1$ modulo $p$.

## Residual finite kernel and the entire old divisor

Let $Y(z)=\ell^{-1}(z)$ and $U_*(Z)=Y(\pi Z)/\pi$ for $\pi^M=p$. The scaled inverse $U_*$ belongs to $\mathcal O[[Z]]$ and reduces to $\sum_{i\ge0} Z^{q^i}$ by the proof of the first scalar rows. For a local vector $u'$ on this conjugate component, write $c_n(u')=[Y^n]g_{u'}(Y)$. Its integral scalar row is
$$
 B_l'(u')=p^l[z^m]g_{u'}(Y(z))
     =[Z^m]\sum_{j=0}^l p^j c_{p-1+jM}(u')\,U_*(Z)^{p-1+jM}.        \tag{3}
$$
Here the common scaling factor $\pi^{p-1}$ is cancelled on both sides before the coefficient is taken, so the displayed expression lies in the unramified base ring. Writing $\bar U_*=ZH(Z^M)$ gives $H=1+wH^q$. Lagrange inversion on the integral lift of this last relation gives
$$
 B_l'(u')\equiv b_l' c_{p-1}(u'),\qquad
 b_l'=\frac{p-1}{ql+p-1}\binom{ql+p-1}{l}
        \equiv\binom{ql+p-1}{l}\pmod p.                            \tag{4}
$$
The denominator is prime to $p$. At $l=0$ the scalar is one.

For a single physical unit $U_i$, the functional equation gives $\ell'(Y)=(1-pY^M)\ell'(Y^q-pY)\equiv1\bmod p$ in integral power series by iteration. Thus $g_{U_i}\equiv(\operatorname{Col}(U_i))'/\operatorname{Col}(U_i)\bmod p$. Expanding an integral unit power series in Euler factors $1-a_jY^j$ gives
$$
 c_{p-1}(U_i)\equiv c_0(U_i)^p\pmod p
$$
(the constant coefficient of the unit can first be divided out). Indeed in the logarithmic derivative times $Y$ the only divisors of $p$ are $1,p$, and the term with factor $p$ disappears. For the external scalar extension one must therefore use
$$
 c_{p-1}(u')\equiv\sum_i a_i c_0(U_i)^p
       =\sigma\!\left(\sum_i\sigma(a_i)c_0(U_i)\right)
       =\sigma\big(g_{\iota u'}(0)\big)\pmod p .                     \tag{5}
$$
The outer $\sigma$ in (5) acts on a **residue-field scalar after evaluation**. It does not act on the analytic variable, the physical torsion points or the source function. The formula extends continuously from finite tensors. By the local reciprocity and lifting step for the first complex, $g_{\iota u'}(0)$ reduces to zero on the residual finite Kummer subspace. Equations (4)–(5) prove the same vanishing for the new integral row.

At each $p^n$-division layer, apply $\iota$ to the original Johnson-Leung–Kings vector with its trace of the mixed-conductor elliptic unit. The actual unit and each of the original conductor shifts stay fixed by definition of $\iota$. More explicitly the CRT relative norm is the product over exactly the positive $\varepsilon(v)$ old labels, where $\varepsilon=\chi_\pm$ is the original quadratic old character of the twist in question. The factors changing the compatible old mark by $(-p)^{-n}$ preserve this signed family since $\varepsilon(-p)=1$. In the same physical unit tower, the quotient of this product by its value at $-P$ is the signed product over *all* original marks. Kato's smoothing divisor gives the identity
$$
 U(P)/U(-P)=\Phi(P)^{-25}\Phi([5]P)^{-1}.
$$
The constants agree at $O$, as in the [complete signed divisor calculation](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Both $e_\omega$ and $e_{\omega^p}$ are odd. It follows in the second component that $2e_{\omega^p}U=-e_{\omega^p}(25\Phi+[5]\Phi)$ in additive unit notation. CRT generator changes are Galois units, and the trace scalar $M$ is a unit. This identity of Coleman functions, followed by applying (3), gives the original $p^l f_m$ times $\pm(25+5^{m+1})/2$ up to a generator unit. Since $m+1\equiv1\bmod(p-1)$, this multiplier is $\pm15\bmod p$.

Specialize the globally conjugated matrix over $\gamma\mapsto\rho(\gamma)^{m+1}/\bar\rho(\gamma)$ and append (3) after localization. Its residual kernel contains the $s$-dimensional usual Selmer subspace by (5). Unit-pivot elimination puts the determinant in $p^s\mathcal O$; the primitive signed-minors identity and the smoothing unit identify this determinant with the stated original coefficient up to a unit. This proves (1). Even if $p\mid l$, the two embeddings in the specialized wild character remain present. No extra factor $p^{v_p(l)}$ on every wild generator was used.

Finally the [complete first normal derivative identity](2026-12-07-the-entire-high-quartic-coefficient-as-one-normal-derivative.md) gives
$$
 f_{q+p-2}\equiv
     \frac{\sigma((\partial_a f_{p-1})/p)}{\partial_a\mathscr H}
       \pmod p
$$
in the original model, where the denominator is a unit. Equation (1) with $l=1$ and the known rank at least two therefore gives $p^2\mid(\partial_a f_{p-1})(a_0)$ on each curve. With $l=0$ the entire valuation test uses just $f_{p-1}$ on one fixed curve, independently of this derivative. A proof that one of the two bounds forced by an infinite primary group fails at infinitely many distinct primes remains open.

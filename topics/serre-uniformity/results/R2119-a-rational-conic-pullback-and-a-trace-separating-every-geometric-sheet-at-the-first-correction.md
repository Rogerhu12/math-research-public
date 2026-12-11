# A rational conic pullback and a trace separating every geometric sheet at the first correction

**Proved.** Let $p>37$, $p\equiv3\bmod4$, $k=(p^2-1)/24$, $s=(p-1)/2$. Write $X^+=X_{\rm ns}^+(p)$ and $X^0=X_{\rm ns}(p)$ for the normalizer curve and its oriented double cover. There are explicit functions $t$ on $X^+$ and $v$ on $X^0$ over $\mathbf Q$ such that
$$
 \boxed{\quad
    \mathbf Q(X^+)=\mathbf Q(j,t),\qquad
    \mathbf Q(X^0)=\mathbf Q(j,t,v),\qquad
                   t^2+p v^2=-4p .\quad}                               \tag{1}
$$
The function $t$ has pole order $k$ at every cusp and no other poles. After a single choice of sign, $t^p-j^k$ has pole order **exactly** $pk-1$ at every cusp. For the actual points of [the norm minus p theorem](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md) this gives
$$
           t(P)=pX/B^k,\qquad
           K=\mathbf Q\left(\sqrt{-p(t(P)^2+4p)}\right),\qquad
                           (pX)^p\equiv A^k\bmod B.                    \tag{2}
$$
Here $J=A/B^p$ is reduced and $X$ denotes the integer of that theorem, with corresponding sign choice. The congruence has a single sign at all poles, of either residue class modulo $p$.

## 1. The oriented extension

With the full-level product $r$ of (3) of the norm minus p theorem, take
$$
                  t=\sqrt{-p}(r+r^{-1}),\qquad v=r-r^{-1}.
$$
The multiplication generator $z$ sends $r$ to $-r^{-1}$ and conjugates $\sqrt{-p}$ to its negative. The outer involution from field conjugation sends $r$ to $-r$ and also negates $\sqrt{-p}$. Thus $t$ is invariant under the normalizer, and $v$ is invariant under the Cartan and negated by the other coset. These are function-field identities preceding specialization. Since $r$ has a nonzero cusp order, $v$ is nonzero, hence generates the quadratic extension, and direct expansion proves the conic relation. Equivalently $X^0$ is the normalization of the pullback by $t$ of the conic double cover. At an actual non-CM point $t$ is the trace of $\rho$ and the orientation character is the square class of $-(t^2+4p)/p$. This proves the first two assertions of (2).

The full-level orders of $r$ are $\pm k$ at every cusp, and both modular curves have cusp width $p$ (the respective groups have order prime to $p$). Thus $(t)_\infty=k\sum_c(c)$ and $(j)_\infty=p\sum_c(c)$ on $X^+$. There are $s$ geometric cusps: the determinant-one normalizer has size $2(p+1)$ and acts freely on nonzero vectors. These cusps form one rational Galois orbit. For instance on the connected full-level component, vectors modulo that subgroup are indexed by the norm modulo sign. Transport under the full normalizer multiplies these labels by the determinant modulo sign, acting transitively. Equivalently the cusp of the standard full-level Tate frame is fixed under the diagonal coefficient action and the determinant lifts in the normalizer supply every norm multiplier modulo sign.

## 2. Recovering the norm form

Work near infinity in the full-level parameter $w=e^{2\pi i\tau/p}$ and write $\zeta=e^{2\pi i/p}$. A geometric sheet over $j$ specifies an anisotropic binary norm form $Q(x,y)$ up to scalar. Normalize by $Q(0,1)=1$. The resulting monic irreducible quadratic
$$
                    f(U)=Q(1,U)
$$
determines the sheet, since the similitude group of an anisotropic binary plane is its Cartan normalizer. More explicitly, after identifying the plane with the quadratic field and the form with its norm, a similitude can be composed with multiplication to fix $1$. It then preserves trace and norm, hence is the identity or field conjugation. There are $p(p-1)/2$ forms, also the geometric degree of $j$.

Replace $r$ on that sheet by its reciprocal if needed so that the distinguished line $x=0$ has exponent $+1$. This leaves $t$ unchanged. In the Siegel product the other lines $(1,b)$ then have exponents $\chi(f(b))$, where $\chi$ is the Legendre symbol. We get
$$
 \begin{aligned}
     r&=c\,w^k\left(1-D_f w+O(w^2)\right),\\
     t&=c_0\,w^{-k}\left(1+D_f w+O(w^2)\right),\\
     D_f&=\sum_{b\in\mathbf F_p}\chi(f(b))\zeta^b,\qquad
                     c_0=\sqrt{-p}/c\in\{\pm\zeta^i:i\in\mathbf F_p\}.
 \end{aligned}                                                          \tag{3}
$$
Indeed the line $x=0$ contributes the constant, up to sign, $\prod_{u=1}^s(\zeta^u-\zeta^{-u})$, whose square is $-p$ by pairing factors in the cyclotomic product. Its normalized series starts with $1+O(w^p)$. On each other line use representatives with first coordinates $\pm1,\ldots,\pm s$ modulo sign. There is exactly one first-order factor $1-\zeta^b w$, from the pair with first coordinate $\pm1$. The other leading coefficients on the line multiply to a sign times a $p$-th root: the initial phases with denominator $p^2$ for the even lifts combine using $p\mid\sum_{u=1}^s u^2$, and subsequent reductions only introduce signs and $p$-th roots. The reciprocal term in $t$ dominates with relative correction from its partner of order $2k>1$. The normalized series in (3) have integral coefficients away from $p$, by the same products.

The numbers $D_f$ are nonzero and pairwise distinct. If two sums agree, their coefficient difference is constant by the minimal polynomial of $\zeta$. Both coefficient totals are $-1$, by counting solutions of $y^2=f(x)$ after completing the square and factoring the resulting difference of squares. The difference is therefore zero termwise. Modulo $p$ the two polynomials $f^s$ and $g^s$ agree on every element of $\mathbf F_p$ and have degree $p-1$, so they coincide. Monicity implies $f=g$. A vanishing sum would require constant coefficients, impossible with total $-1$.

It follows that no two geometric translates of $t$ on different sheets are identical: divide the first correction by the leading coefficient and recover $f$. Thus adjoining $t$ to $j$ gives the whole geometric function field, and also the rational one by equality of degrees. This finishes (1). This generic separation does not assert that all specialized values of $t$ at a fixed finite $j$ are distinct.

## 3. Simultaneous cancellation

At each cusp the leading value of $t^p/j^k$ is $c_0^p=\pm1$ by (3). This function is rational and all the cusps are conjugate, so the sign is common. Change $t$ to $-t$ if necessary. Since $j=w^{-p}(1+O(w^p))$, the first coefficient of the quotient after the constant is $pD_f\ne0$. This gives the exact drop of one in the pole order.

At an actual pole $q\mid B$, $v_q(w)=v_q(B)$ in the corresponding Tate frame. Integrality away from $p$ gives $t(P)^p/J^k\equiv1\bmod q^{v_q(B)}$. Using $(A,B)=1$ proves the last assertion of (2). In particular these two rational functions record both the same marked curve generically and a simultaneous arithmetic constraint at all its poles. The reduction to the plane model still requires excluding its isolated non-CM rational points as $p$ varies.

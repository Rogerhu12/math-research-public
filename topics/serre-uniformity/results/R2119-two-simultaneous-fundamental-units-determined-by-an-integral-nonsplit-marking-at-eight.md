# Two simultaneous fundamental units determined by an integral nonsplit marking at eight

Use (1) of [the two Pell sequences](R2119-two-pell-sequences-and-eight-residue-classes-for-integral-invariants-with-a-nonsplit-marking-at-eight.md), including $A,B,e,n,a,J,H=\log|J|$ and $\epsilon=1+\sqrt2$. This statement only needs that parametrization, not an exceptional prime. Let $z=A/B$, $X=a+2$, $d=\operatorname{sf}(X^2+2)$ the positive squarefree kernel, and set
$$
  Y=-2\frac{z^4-4z^3-4z^2+24z-28}{(z^2-2)^2},\qquad
  U(t)=t^2+1+t\sqrt{t^2+2}.
$$
Then $Y$ is an even integer. Write $R_b$ for the ordinary regulator of $\mathbf Q(\sqrt b)$.

**Theorem.** For sufficiently large $|n|$, the fundamental units greater than one of $\mathbf Q(\sqrt d)$ and $\mathbf Q(\sqrt{2d})$ are precisely $U(|X|)$ and $U(|Y|)$, respectively. In particular
$$
 \begin{aligned}
 R_d&=\tfrac12 H-2\log2+O(e^{-H/4}),\\
 R_{2d}&=\tfrac12 H-\log2+O(e^{-H/8}),\\
 d&\gg H^2/\log^2(2+H).
 \end{aligned}                                                      \tag{1}
$$
The binary sign field $D=\mathbf Q(\sqrt{-d})$ determines $e,n,J$ uniquely among all such sufficiently large points. If $K$ is an actual rotation field and $w>0$ is squarefree of class $[D][K]$, then $|\operatorname{disc}K|\gg H^2/(w\log^2(2+H))$. The threshold in this result need not be effective.

## 1. The two elements of norm minus two

Here $X$ is odd, $d\equiv3\bmod8$, so neither of the two real quadratic fields is $\mathbf Q(\sqrt2)$. For integrality of $Y$ clear the denominator $B$ in its formula. If $(A^2-2B^2)^2=4$ then $A$ is even and $B$ is odd, so the homogeneous quartic in the numerator is divisible by four. With $F(z)=3z^4+8z^3-12z^2-16z+44$ the two identities are
$$
 \begin{aligned}
 X^2+2&=(3z^2-4z+2)^2 F(z)/(z^2-2)^4,\\
 Y^2+2&=2(z^2-4z+6)^2 F(z)/(z^2-2)^4 .
 \end{aligned}
$$
Both follow by expansion. In each case $t=|X|$ or $|Y|$ gives an integer of the relevant quadratic field $t+\sqrt{t^2+2}$ of norm $-2$, and $U(t)=(t+\sqrt{t^2+2})^2/2$ is an integral unit of norm one.

The expression for $J$ gives $\log U(|X|)=\tfrac12 H-2\log2+O(e^{-H/4})$. From the Pell formula $z$ approaches $\sqrt2$ or $-\sqrt2$ within $O(\epsilon^{-2|n|})=O(e^{-H/8})$. At these two limits the value of $Y/X$ by cancellation is $z$ itself. Thus $\log U(|Y|)=\tfrac12 H-\log2+O(e^{-H/8})$.

## 2. Bounded exponents

Write $U(|X|)=\eta_d^k$ and $U(|Y|)=\eta_{2d}^{k'}$ with $\eta_b$ the respective fundamental unit. For $N=|4n-1|$, equation (2) of the two Pell sequences gives
$$
   0<|kR_d-2N\log\epsilon+\log2|\ll e^{-H/8},\qquad
   0<|k'R_{2d}-2N\log\epsilon|\ll e^{-H/8}.
$$
The first form is nonzero since two is not a unit and the second since the two real quadratic fields there are distinct. In each use the refined parameter of [Matveev as in the actual-field calculation, §1](R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound.md) with the varying fundamental unit last. Precisely, for $b=d,2d$, the field degree is at most four, the product of modified heights is $O(R_b)$, and $B''\ll 3+H/R_b$ since the other arguments are fixed. It follows that $H/R_b\ll\log(3+H/R_b)$. Thus both exponents are absolutely bounded. They are odd since an even exponent would put $\sqrt2$ into the corresponding quadratic field by §1.

## 3. The odd-power covers

Suppose an odd prime $\ell$ divides one exponent. The construction in [the actual-field calculation, §2](R2119-the-actual-rotation-field-determines-the-large-pell-invariant-and-has-a-quadratic-discriminant-lower-bound.md) gives a rational point $(z,t)$ satisfying
$$
          f(z)=P_\ell(t),\qquad
          P_\ell(T)=
       \frac{(T+\sqrt{T^2+2})^\ell+(T-\sqrt{T^2+2})^\ell}
            {2^{(\ell+1)/2}},
$$
where $f$ is $X$ or $Y$ as a rational function and $t\in\mathbf Z$. Both rings of integers are $\mathbf Z[\sqrt b]$, as needed for the integral coordinate, and the oddness of $P_\ell$ absorbs the sign.

The smooth model of this curve has genus $\ell-1$. Indeed the two maps to the common value line have degrees four and $\ell$, so their function fields are linearly disjoint even over $\overline{\mathbf Q}$ by coprimality. The degree-$\ell$ map has one pole totally ramified. Its only finite branch values are $\pm\sqrt{-2}$, each with $(\ell-1)/2$ simple ramification points and one unramified point. This follows from
$$
       T=(v-1/v)/\sqrt2,\qquad P_\ell(T)=(v^\ell-v^{-\ell})/\sqrt2.
$$
The map $v\mapsto v^\ell$ is unramified on the multiplicative group, and each of $v^\ell=\pm i$ contains one of the two points $v=\pm i$ where the first quotient branches. The others are paired by $v\mapsto-1/v$.

Now pull the degree-$\ell$ map back by $f$. Its two poles at $z=\pm\sqrt2$ both have order two, so each still gives total ramification of index $\ell$. The four simple roots of $F$ give precisely the odd-multiplicity preimages of the two finite branch values, by §1. Indeed $F$ has discriminant $2^{23}$, its values at the poles are $32$, and its resultants with the indicated two quadratic factors are $2^{13}\cdot 9$ and $2^{13}\cdot3$ respectively. Above each of the four simple roots the ramification contribution is $(\ell-1)/2$. All even preimages give no ramification, by the local normalization of a square root. Thus total ramification for the degree-$\ell$ map to the $z$-line is $4(\ell-1)$, giving the asserted genus.

By Faltings' theorem there are only finitely many rational points on each smooth model, and singular points of the original model add only finitely many possibilities. There are just finitely many $\ell$ by §2, so both exponents are one for sufficiently large $|n|$. This proves the regulator formulas. The ordinary quadratic class number formula gives $R_d\ll \sqrt d\log(2d)$, implying the last estimate of (1). Since $d\le w|\operatorname{disc}K|$, this gives the stated estimate for $K$ as well.

## 4. Recovery from one field

Knowing $D$ fixes $R_d$. By (1) and the Pell height formula this fixes the integer $N$ for large $|n|$, since $R_d=2N\log\epsilon-\log2+o(1)$. Thus $n$ is fixed as $4n-1$ has prescribed residue modulo four. Also $U(|X|)$ fixes $|X|$. It remains to distinguish $e=0,1$.

Put $u=\epsilon^n$ and $v=(-1)^{n+e}\epsilon^{-n}$. Then $X=5+(u-v)^3(\epsilon^{-1}u+\epsilon v)/2$. For fixed $n$ changing $e$ negates $v$. The difference between the two values of $X$ is
$$
           (\epsilon-3\epsilon^{-1})u^3v+
                     (3\epsilon-\epsilon^{-1})uv^3,
$$
nonzero because both coefficients are positive and the terms have the same sign. The two values of $X$ have the same sign for sufficiently large $|n|$ by their dominant term. Consequently $|X|$ distinguishes the two values of $e$ and the invariant is unique.

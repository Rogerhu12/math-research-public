# R150: the entire translation-singular original quadric locus is empty in the four-reduced-unit branch

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved exclusion of the entire stated original parameter locus.** In the essential-four outer-mean branch with four reduced unit points and one isolated reduced zero point, a complete original critical point cannot have $d=2F1$. Equivalently, the original second-gradient quadric is smooth at the common active translation point. This removes the whole parameter locus where its translation-linear coefficient is the zero form, including all of the conditional base-divisor and repeated-eigenvalue cases retained in the preceding spectral classification.

The proof uses the original means, original second-gradient values and original highest values at the same five physical points. It is purely algebraic and involves no executed calculation. The complementary parameter locus remains open.

## 1. Original objects and already proved consequences on the hypothetical locus

Assume
$$
\operatorname{rank}\operatorname{Cat}_{3\times4}(y)=3,\qquad
\dim\operatorname{ess}(T_3)=4,\qquad
y\notin\operatorname{ess}(T_3),
\tag{1}
$$
with a reduced length-five support on which the same normalizing element is zero at one point and a unit at the other four. Use the exact original tensors
$$
\begin{split}
y&=\sum_{i=1}^4a_i u_i,\qquad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\\
V&=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad\sum_i a_i=1.
\end{split}
\tag{2}
$$
These are the same five independent physical curve vectors and unchanged form $K$ in [the five-point original-gradient model](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md).

Let
$$
\begin{gathered}
a=(a_1,a_2,a_3,a_4)^{\mathsf T},\quad
\tau(X)=a^{\mathsf T}X,\quad A=\operatorname{diag}(a_i),\\
G_{ij}=u_i^{\mathsf T}Ku_j,\quad U_i=u_i^{\mathsf T}Kw,\quad
D=GA,\quad d=D1,\quad F=\tfrac12\tau(d),\quad m=\tau(U).
\end{gathered}
\tag{3}
$$
The complete original forms are
$$
\begin{split}
P(X)&=\frac12\tau((X-\tau(X)1)^3),\\
N_B(X)&=\frac12\tau((d-F)X^2)-\tau(X)\tau(dX)
 +F\tau(X)^2+\frac14\tau(XDX),\\
T_3(X,R)&=P(X)+R^3,\qquad
N(X,R)=N_B(X)+mR^2.
\end{split}
\tag{4}
$$

Suppose, for contradiction, that
$$
d=2F1.
\tag{5}
$$
The [entire $HKy=0$ exclusion](R150-appendix-essential-four-unit-four-reduced-points-original-HKy-zero-exclusion.md) and the [complete original translation-singular spectrum](R150-appendix-essential-four-unit-four-reduced-points-translation-singular-spectrum-and-quadric-projection.md) have proved the following consequences from the same original equations:
$$
F\ne0,\qquad m\ne0,\qquad G\ \text{invertible},
\tag{6}
$$
$$
e_i:=\sum_j a_jG_{ij}^2=8F^2,\qquad
\operatorname{tr}(D^3)=-8m^3.
\tag{7}
$$
The space $C_\tau=\ker\tau$ is invariant under $D$, and, with $D_0=D|_{C_\tau}$,
$$
\chi_{D_0}(t)=t^3+2Ft^2+\frac83m^3,\qquad
D_0^{-1}=-\frac3{8m^3}(D_0^2+2FD_0).
\tag{8}
$$
For clarity, (7) does not come from an arbitrary spectral ansatz. The first equation is the complete active mean specialized at (5); the second is the weighted sum of the four actual equations
$$
N_B(G_{i,\bullet})+mU_i^2=0
$$
together with the actual zero-point mean $\tau(U^2)=2m^2$. The latter sum is exactly
$$
\frac14\operatorname{tr}(D^3)+2m^3=0.
\tag{9}
$$
All original gradient equations remain in force.

## 2. The original inverse Gram has a forced diagonal

Let
$$
\Pi=1\otimes\tau=1a^{\mathsf T}.
$$
The decomposition $\mathbb C^4=\mathbb C1\oplus C_\tau$ gives
$$
D\Pi=\Pi D=2F\Pi.
$$
Extending (8) from $C_\tau$ to the whole active space therefore gives the exact identity
$$
D^{-1}
=-\frac3{8m^3}(D^2+2FD)
+\left(\frac1{2F}+\frac{3F^2}{m^3}\right)\Pi.
\tag{10}
$$
On $\mathbb C1$, the first summand is $-3F^2/m^3$, and the correction restores the required inverse eigenvalue $1/(2F)$. On $C_\tau$, the correction is zero and (8) applies. No distinct-eigenvalue assumption is used.

The original physical diagonal satisfies $D_{ii}=G_{ii}a_i=0$, while (7) gives
$$
(D^2)_{ii}=a_i e_i=8a_iF^2.
$$
Taking the diagonal entries of (10) yields
$$
(D^{-1})_{ii}=\frac{a_i}{2F}.
\tag{11}
$$
Since $G^{-1}=AD^{-1}$, this is
$$
\boxed{(G^{-1})_{ii}=\frac{a_i^2}{2F}.}
\tag{12}
$$
Also, $Ga=2F1$ gives
$$
G^{-1}1=\frac a{2F}.
\tag{13}
$$

## 3. A zero-diagonal inverse correction forces equal weights

Define the ordinary symmetric matrix
$$
C=G^{-1}-\frac{aa^{\mathsf T}}{2F}.
\tag{14}
$$
Equations (12)--(13) imply
$$
C_{ii}=0,\qquad C1=0.
\tag{15}
$$
Moreover $\operatorname{rank}C=3$: subtracting a rank-one matrix from the invertible $G^{-1}$ leaves rank at least three, and (15) supplies a nonzero kernel vector.

A symmetric four-by-four matrix with zero diagonal and row sums zero has the exact form
$$
C=
\begin{pmatrix}
0&x&y&z\\
x&0&z&y\\
y&z&0&x\\
z&y&x&0
\end{pmatrix},\qquad x+y+z=0.
\tag{16}
$$
The four vectors
$$
\begin{split}
v_0&=(1,1,1,1)^{\mathsf T},\\
v_1&=(1,1,-1,-1)^{\mathsf T},\\
v_2&=(1,-1,1,-1)^{\mathsf T},\\
v_3&=(1,-1,-1,1)^{\mathsf T}
\end{split}
$$
are an orthogonal basis for the ordinary coordinate pairing, with respective eigenvalues $0,2x,2y,2z$ for $C$. Rank three therefore gives $xyz\ne0$. This fixed diagonalization concerns only the auxiliary matrix $C$. It makes no semisimplicity assumption on the original $D$ or $D_0$; in particular the entire characteristic-discriminant locus $4F^3+9m^3=0$ remains included.

Here the ordinary space
$$
C_\Sigma=\{X:1^{\mathsf T}X=0\}
$$
is used, rather than the earlier Frobenius-orthogonal space $C_\tau=\ker\tau$. They are not identified before the weights are determined.

Let $T$ be the inverse of $C$ on $C_\Sigma$, extended by zero on $\mathbb C1$. Explicitly,
$$
T=\frac{v_1v_1^{\mathsf T}}{8x}
 +\frac{v_2v_2^{\mathsf T}}{8y}
 +\frac{v_3v_3^{\mathsf T}}{8z}.
\tag{17}
$$
Thus
$$
TC=CT=I-\frac14\,11^{\mathsf T},\qquad T1=0,
$$
and every diagonal entry of $T$ has the same value
$$
t_*=\frac18\left(\frac1x+\frac1y+\frac1z\right).
\tag{18}
$$

Set
$$
b=Ta,\qquad s_*=a^{\mathsf T}Ta.
$$
There is an exact inverse identity
$$
\boxed{
G=T-b1^{\mathsf T}-1b^{\mathsf T}
 +(2F+s_*)\,11^{\mathsf T}.
}
\tag{19}
$$
One can check it directly without any new matrix inversion. If the right side is $G_*$, then
$$
CG_*=I-a1^{\mathsf T},\qquad
a^{\mathsf T}G_*=2F1^{\mathsf T}.
$$
Multiplying by $C+aa^{\mathsf T}/(2F)=G^{-1}$ therefore gives $G^{-1}G_*=I$.

The unchanged physical condition $G_{ii}=0$ now gives
$$
0=t_*-2b_i+2F+s_*\qquad(i=1,2,3,4).
\tag{20}
$$
Hence all $b_i$ are equal. On the other hand $1^{\mathsf T}b=1^{\mathsf T}Ta=0$, so $b=0$. The kernel of $T$ is exactly $\mathbb C1$, and $Ta=0$ therefore makes $a$ proportional to $1$. The original normalization fixes
$$
\boxed{a_1=a_2=a_3=a_4=\frac14.}
\tag{21}
$$
This conclusion used both the original diagonal of $G$ and the diagonal of its actual inverse obtained from the original equations. No new free Gram matrix has been substituted.

## 4. The remaining original Gram and all four highest values

With (21), the equation $Ga=2F1$ says that every row sum of $G$ equals $8F$. Its symmetry and zero diagonal then give
$$
G=
\begin{pmatrix}
0&p&q&r\\
p&0&r&q\\
q&r&0&p\\
r&q&p&0
\end{pmatrix},
\qquad p+q+r=8F.
\tag{22}
$$
The complete active means in (7) give
$$
p^2+q^2+r^2=32F^2,\qquad pq+pr+qr=16F^2.
\tag{23}
$$
Consequently
$$
p^3+q^3+r^3
=(8F)^3-3(8F)(16F^2)+3pqr
=128F^3+3pqr.
\tag{24}
$$

Every active row is a permutation of $(0,p,q,r)$. Its first, second and third $\tau$-moments are therefore
$$
2F,\qquad 8F^2,\qquad
\frac14(128F^3+3pqr).
$$
Substituting in the actual central cubic (4) gives, for each $i$,
$$
P(G_{i,\bullet})
=\frac12\left[\frac{128F^3+3pqr}{4}
 -3(2F)(8F^2)+2(2F)^3\right]
=\frac38pqr.
\tag{25}
$$
There are four active triangles and six orientations of each. Hence
$$
\operatorname{tr}(G^3)=24pqr,\qquad
D=\frac14G,\qquad
\operatorname{tr}(D^3)=\frac38pqr.
\tag{26}
$$
No physical edge $p,q,r$ has been divided out. If one were zero, (7) and (26) would already contradict $m\ne0$. Combining (7), (25) and (26) yields the same value at all four active nodes:
$$
P(G_{i,\bullet})=-8m^3.
\tag{27}
$$

The original highest equation evaluated at each active physical point is
$$
P(G_{i,\bullet})+U_i^3=0.
$$
It follows that
$$
U_i^3=8m^3\qquad(i=1,2,3,4).
\tag{28}
$$
This step retains the coefficient one of the fifth point's cubic moment. It would not hold for a model which omitted that original point.

## 5. A complete finite root count finishes the contradiction

Since $m\ne0$, define
$$
\zeta_i=\frac{U_i}{2m}.
$$
Equation (28) gives $\zeta_i^3=1$. The actual definition $m=\tau(U)$ and the forced weights (21) also give
$$
\zeta_1+\zeta_2+\zeta_3+\zeta_4=2.
\tag{29}
$$

Let $\omega$ be a primitive complex cube root of unity, and let $n_0,n_1,n_2$ count the occurrences of $1,\omega,\omega^2$ among the four $\zeta_i$. These are nonnegative integers with sum four. Equation (29) is
$$
n_0+n_1\omega+n_2\omega^2=2.
$$
Using $\omega^2=-1-\omega$ and the linear independence of $1,\omega$ over $\mathbb Q$ gives
$$
n_1=n_2,\qquad n_0-n_2=2.
$$
Together with $n_0+n_1+n_2=4$, this gives $3n_2=2$, impossible for an integer.

Thus the hypothetical parameter condition (5) cannot hold at a complete original critical point.

## 6. The exact new original condition and the remaining geometric locus

We have proved, in the entire stated branch,
$$
\boxed{d-2F1\ne0.}
\tag{30}
$$
Let
$$
M=H-\frac14yy^{\mathsf T}
$$
be the original centered second tensor. Direct substitution of (2) gives
$$
MKy=\frac14\sum_i a_i(d_i-2F)u_i.
$$
The active vectors are independent, so (30) is equivalently
$$
\boxed{MKy\ne0.}
\tag{31}
$$

The common active translation point is $p_{\rm tr}=[1:1:1:1:0]$. The original polarization identity
$$
N_B(1,X)=\frac14\tau((d-2F)X)
$$
now makes the gradient of the original quadric nonzero at $p_{\rm tr}$. Hence $p_{\rm tr}$ is a smooth point of that quadric, although it remains the vertex of the original cubic cone.

Writing $X=Z+s1$, $\tau(Z)=0$, the complete ordinary quadric is
$$
N=sL(Z)+N_B(Z)+mR^2,\qquad
L(Z)=\frac12\tau((d-2F)Z),
\tag{32}
$$
with $L$ a nonzero linear form. On the geometric open $L(Z)\ne0$, the original equation therefore gives the exact recovery
$$
s=-\frac{N_B(Z)+mR^2}{L(Z)}.
\tag{33}
$$
The central physical polars and $R$ are independent, so this nonzero $L$ cannot vanish identically on the projected physical curve. Thus (33) describes a dense open of that curve.

The parameter assertion $L\not\equiv0$ must not be confused with deleting the geometric plane section $L(Z)=0$. Points of that section, possible passages of the physical curve through $p_{\rm tr}$, and every other original gradient equation remain to be treated. The conditional translation-singular spectrum and base-divisor classifications remain correct statements, but their complete-critical locus has now been excluded by (30).

No part of this argument establishes that the complementary unit $1+1+1+1$ branch is empty, nor does it provide a Bell-power or Hilbert invariant-subspace conclusion.


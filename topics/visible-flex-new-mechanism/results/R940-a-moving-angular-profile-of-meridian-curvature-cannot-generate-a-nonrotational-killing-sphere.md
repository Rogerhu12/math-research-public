# A moving angular profile of meridian curvature cannot generate a nonrotational Killing sphere

**Proved.** Let $X$ be a $C^2$ isometric immersion of a regular two-pole sphere with metric
$$
        ds^2+R(s)^2d\theta^2,\qquad 0<s<L,\quad\theta\bmod 2\pi .
$$
Here $s$ measures arclength from a pole, $R>0$ between poles, $R(0)=R(L)=0$, $R'(0)=1$, $R'(L)=-1$, with the usual nonsingular polar charts. Take $R$ of class $C^2$ in the open interval with continuous intrinsic curvature $K=-R''/R$ up to the poles. Denote by $k$ the meridian component of the derivative of a continuous unit normal.

1. If the functions $k(s,\cdot)$ with their angular means removed lie in a common real space of dimension one, then the sphere is a surface of revolution. This includes arbitrary continuous angular functions with infinite Fourier support. It requires no restrictions on curvature zeros.
2. Suppose one pole has positive $K$ and each interior zero of $K$ has a finite power on each side. More precisely $|K|\asymp |s-s_*|^a$ on each sufficiently short side of a zero, for some $a>0$ allowed to depend on that side. Even the representation
   $$
            k(s,\theta)=k_0(s)+b(s)f(\theta+\phi(s))                        \tag{1}
   $$
   with an arbitrary fixed smooth periodic $f$ forces a surface of revolution. Neither a bound on phase speed nor a limiting phase at a pole is needed.
3. More generally under the same polar and curvature assumptions, suppose the nonzero mean-removed angular profiles, divided by their maximum absolute value, belong to a fixed compact set in $C^\infty$ of the angular circle. If the immersion is nonrotational, the closure of those normalized profiles must contain a pure sine wave of some integer frequency $j\ge2$, allowing an angle shift. In fact a sequence realizing a pure wave can be taken approaching the positive pole.

Here and below the angular action is then an ambient rotation. The results constrain a proposed large movement by angular sliding. In particular one fixed Jacobi elliptic profile of meridian curvature, even with freely moving angular origin and arbitrarily chosen latitude coefficients in (1), does not suffice under the hypotheses of part 2. A general profile evolving with latitude remains possible.

## Common equations

Let $k,m,n$ be the meridian, mixed and parallel components of $dN$ in the orthonormal frame $(X_s,X_\theta/R)$. Use a prime on a function of $t$ for the derivative in
$$
    t=\int_{s_0}^s R^{-2}\,ds,\qquad
    P=Rn,\quad M=R^2m,\quad Q=R^3 k,\quad Z=-R'/R,\quad \xi=R^4 K ,
$$
where $R'$ in the definition of $Z$ is the original arclength derivative. The open interval becomes the full real line. At either end $R|t|\to1,\ Z/t\to1$ and $P,M,Q$ are respectively $O(|t|^{-1}),O(|t|^{-2}),O(|t|^{-3})$. We have
$$
              PQ=M^2+\xi,\qquad P'=M_\theta-ZQ,\qquad M'=Q_\theta .          \tag{2}
$$
The differentiated identities hold distributionally by the frame equations, or by commuting derivatives of $N$ as in the [radial saddle construction](R940-an-inward-saddle-annulus-can-change-image-under-a-fixed-flat-circular-rim-by-moving-straight-radial-lines.md). A bar will denote angular mean and a tilde the remainder. The mean of $M$ vanishes by (2) and its decay.

If $\widetilde Q=0$ everywhere, (2) and decay give $M=0$ and $\widetilde P=0$. The frames and positions after shifting $\theta$ then satisfy the same first-order system as before. Matching one frame and position by a proper rigid motion matches the whole immersion by ordinary differential equation uniqueness along paths. These motions form a continuous circle action fixing the poles, hence rotations about one axis. Regularity at a pole gives the standard angular speed up to a choice of axis orientation.

## 1. One fixed profile, including nonsmooth input

Suppose $\widetilde Q=B(t)f(\theta)$, with mean-zero nonconstant $f$ and $B$ nonzero somewhere. Write $A=\bar Q$. By (2),
$$
       M=C f_\theta,\qquad
       P=D+E f+F f_{\theta\theta},\qquad
       C'=B,\quad F'=C,\quad E'=-ZB .                                       \tag{3}
$$
Use primitives from $-\infty$ and $D=\bar P$. Initially these identities are in angular distributions. Pairing the first with a smooth test detecting $f_\theta$ gives $C=O(|t|^{-2})$ at both ends, justifying the primitive $F$. Since neither $C$ nor $F$ is identically zero, the two formulas in succession imply $f\in C^2$.

At a positive maximum of $|C|$ we have $B=0$, and Gauss there reads
$$
             A(D+E f+F f_{\theta\theta})=C^2 f_\theta^2+\xi .
$$
Here $A$ cannot vanish, since $f_\theta^2$ cannot be constant for a nonconstant periodic real function. In particular
$$
                  f_\theta^2=a+b f+c f_{\theta\theta}                      \tag{4}
$$
for constants $a,b,c$. At another station $BF\ne0$. Indeed on an interval with $B\ne0$, the relation $F''=B$ prevents $F$ from vanishing throughout. Substituting (4) into Gauss there gives
$$
                 (p+q f) f_{\theta\theta}=r_0+r_1 f+r_2 f^2,\qquad q\ne0 .
$$
On an open subarc where $f_\theta\ne0$ avoiding the exceptional value $-p/q$, both $f_{\theta\theta}$ and $f_\theta^2$ are rational functions of $f$. The derivative of the latter rational function with respect to $f$ equals twice the former. A rational derivative has no simple pole, so the linear denominator must cancel. Thus $f_{\theta\theta}$ is affine in $f$, also at the exceptional value by continuity. If the exceptional value occupies an interval, the affine expression vanishes there by continuity at an endpoint and the constancy on the interval.

Now (4) says $f_\theta^2$ is affine in $f$. It vanishes at the two distinct extreme values, an impossibility. This proves part 1.

## 2. A pure moving harmonic

For use in (1), suppose the only nonzero angular frequencies of $\widetilde Q$ are a pair $\pm j,\ j\ge1$. Then $M,\widetilde P$ have the same restriction by (2) and decay. Write $C=M_j,G=P_j$ for the complex coefficients of $e^{ij\theta}$. Equation (2), including the coefficient of order $2j$ in Gauss, gives
$$
                Q_j=C'/(ij),\qquad G'=ijC-Z C'/(ij),\qquad GC'=ijC^2 .
$$
On each component of $C\ne0$, put $u=C'/C$. Both $u$ and $G$ are nonzero and $G=ijC/u$ makes $u$ continuously differentiable. Substitution yields
$$
             u'=-Z u^3/j^2,\qquad
                1/u^2=R^{-2}/j^2+\text{constant}.
$$
Here $(R^{-2})'=2Z$. On the component the real part of $u$ has fixed sign or is identically zero, since the right side stays on a horizontal line in the complex plane and avoids zero. Thus $|C|$ is monotone or constant. It goes to zero at both ends of the component, including any infinite ends, a contradiction. This argument also covers the highest frequency of any fixed finite Fourier range.

## 3. What angular shapes can persist up to a positive pole?

For the rest assume the normalized angular profiles belong to a compact subset of $C^\infty$. In particular
$$
            \|\partial_\theta^j\widetilde Q(t)\|_\infty
                    \le C_j \|\widetilde Q(t)\|_\infty                       \tag{5}
$$
for every $j$. All the angular derivatives used below are continuous jointly on closed substrips, by compactness, continuity of the fields and (2) integrated from a pole. Choose the positive pole to correspond to $t\to+\infty$ by reversing $s$ if needed.

If the second form at this pole is anisotropic, the radial limit of $k$ there is a constant plus a nonzero pure second harmonic by evaluation of the limiting quadratic form on unit radial vectors. Consequently a normalized second harmonic belongs to the closure, as claimed. Suppose instead the form is isotropic, with nonzero rate $\kappa$. Thus
$$
    t^3\bar Q\to\kappa,\qquad t\bar P\to\kappa,\qquad
                 t^3\|\widetilde Q\|_\infty\to0 .
$$
Assume the angular part is nonzero arbitrarily far out. Choose $T\to\infty$ at successive positive tail maxima, so that
$$
             S=T^3\|\widetilde Q(T)\|_\infty
                  =\sup_{t\ge T} t^3\|\widetilde Q(t)\|_\infty>0 .
$$
Such maxima are attained by continuity and decay, starting from arbitrarily large lower bounds for the tail. We use $S\to0$.

Integrate (2) backwards to obtain
$$
 M(t)=-\int_t^\infty Q_\theta(u)\,du,\qquad
 \widetilde P(t)=\int_t^\infty
       \left[(u-t) Q_{\theta\theta}(u)+Z(u)\widetilde Q(u)\right]\,du .
$$
By (5) these are $O(S/t^2)$ and $O(S/t)$ for $t\ge T$. The mean-removed Gauss equation therefore gives
$$
                     \widetilde P(t)+t^2\widetilde Q(t)=o(S/t)              \tag{6}
$$
uniformly on this tail. Indeed the two quadratic errors are $O(S^2/t^4)$ before division by $\bar Q$.

Set $x=\log(t/T)\ge0$ and $w(x,\theta)=t^3\widetilde Q(t,\theta)/S$. These functions have norm at most one with equality on the first circle. For every fixed Fourier index $j>0$, (6) becomes
$$
 w_j(x)+\int_0^\infty
       \left[(1-j^2)e^{-v}+j^2 e^{-2v}\right]w_j(x+v)\,dv=o(1)               \tag{7}
$$
uniformly in $x$. This uses $Z(u)=u+o(u)$. The integrals on the left are equicontinuous by translation continuity of the integrable kernels. Hence along a subsequence every coefficient converges on compact $x$ intervals. The angular derivative bounds (5) give uniformly summable Fourier tails, so the functions converge there uniformly to a real mean-zero $w^*$ with $\|w^*(0,\cdot)\|_\infty=1$.

The limiting coefficients satisfy (7) exactly with right side zero by dominated convergence. Applying $(\partial_x-1)(\partial_x-2)$ gives
$$
                     ((\partial_x-2)^2-j^2)w_j^*=0.
$$
For example $\int_0^\infty e^{-a v}w_j^*(x+v)\,dv$ has derivative equal to $a$ times itself minus $w_j^*(x)$. Boundedness now forces $w_1^*=0$ and
$$
                      w_j^*(x)=w_j^*(0)e^{(2-j)x}\qquad (j\ge2).
$$
As $x\to\infty$ the lowest nonzero frequency dominates after normalization. For each fixed $x$ the limit has positive norm, and its normalized angular function belongs to the closure of the original profiles. The same holds for the final pure harmonic as $x\to\infty$. This proves the assertion whenever angular dependence reaches arbitrarily near the pole. Up to this point no interior power assumption was used.

## 4. No first departure through a finite power turn under (5)

To finish part 3 we must exclude the possibility that an exactly rotational cap first develops angular variation further along the meridian. At a proposed first station use $t=0$ there, increasing into the new side. One can reverse the original arclength before defining this coordinate. In particular $M(0)=\widetilde P(0)=\widetilde Q(0)=0$. Put
$$
                  S(t)=\sup_{0\le u\le t}\|\widetilde Q(u)\|_\infty .
$$
By (2),(5) on a sufficiently small interval,
$$
            \|M(t)\|_{C^1_\theta}+\|\widetilde P(t)\|_\infty
                             \le C t S(t).                                 \tag{8}
$$
If $P(0)\ne0$, Gauss gives $\|\widetilde Q(t)\|_\infty\le C t S(t)$, ruling out departure by taking the supremum. Here one divides by $P$ bounded away from zero and compares any two angles.

Suppose $P(0)=0$. Then $\xi(0)=0$ and $Z(0)\ne0$. Indeed on the rotational part the angular frame equations are
$$
             T_\theta=R'E,\qquad E_\theta=-R'T-PN,\qquad N_\theta=PE ,
$$
where $M=0$. If $R'=P=0$ at that latitude, $E$ would be constant around a closed regular curve. Thus $Z$ is bounded away from zero on a short interval. Put $a>0$ for the power of $|\xi|$ on the new side and $b=(a+1)/2$. We first prove
$$
                 P(t,\theta)^2=-2\int_0^t Z \xi\,du+o(t^{2b})              \tag{9}
$$
uniformly. In particular the integral with its displayed sign has to be positive and $|P|\asymp t^b$.

Here are details to handle even large finite $b$. Let $\mathcal P,\mathcal M$ be the suprema of $|P|,|M|$ on $[0,t]$ over all angles. Since both start at zero, both are small. All their angular derivatives are bounded on a fixed short interval by integration of (2) using (5). For each $\epsilon>0$ small, the first and second angular derivatives are bounded by $C_\epsilon\mathcal P^{1-\epsilon}$ and $C_\epsilon\mathcal M^{1-\epsilon}$ respectively for the two fields. This follows directly by splitting the Fourier series at frequency $\mathcal P^{-\epsilon/4}$ or $\mathcal M^{-\epsilon/4}$, using the sup norm below the split and a sufficiently high derivative above it, with the zero case immediate.

From $M'=(M_{\theta\theta}-P'_\theta)/Z$, integration by parts gives
$$
 \mathcal M\le C_\epsilon\mathcal P^{1-\epsilon}
                           +C_\epsilon t\mathcal M^{1-\epsilon}
       \ \Longrightarrow\
 \mathcal M\le C'_\epsilon(\mathcal P^{1-\epsilon}+t^{1/\epsilon}).
$$
Apply this to the exact equation
$$
           (P^2)'=2P M_\theta-2Z(M^2+\xi).
$$
The error in (9) on the entire interval is bounded by
$$
        C_\epsilon t\big(\mathcal P^{2-2\epsilon}
                                      +t^{(1-\epsilon)/\epsilon}\big).
$$
Indeed $\mathcal M^{1-\epsilon}\mathcal P$ and $\mathcal M^2$ satisfy the bound inside parentheses up to constants. Choose $\epsilon$ with $2b\epsilon<1$ and $1/\epsilon>2b+1$. If $\mathcal P\ge t^b$, the error is $o(\mathcal P^2)$ and absorption gives $\mathcal P=O(t^b)$. That upper bound holds also in the opposite case, so the error is $o(t^{2b})$. This proves (9) and yields $\mathcal M=O(t^{b-\delta})$ with $\delta=b\epsilon<1/2$.

We can now retain one linear factor of $S(t)$ using (8). The exact equation for $P^2$ bounds its deviation from the integral in (9) by $C t^{2+b-\delta} S(t)$. Since $P$ has one sign and magnitude comparable to $t^b$, this gives
$$
               \|\widetilde P(t)\|_\infty\le C t^{2-\delta} S(t).
$$
Finally $Q=\xi/P+M^2/P$. For the first term the oscillation is at most $C t^{a-2b}\|\widetilde P(t)\|_\infty$, and for the second the magnitude is at most $C t^{b-\delta}t S(t)/t^b$. As $a-2b=-1$, we obtain
$$
                   \|\widetilde Q(t)\|_\infty\le C t^{1-\delta}S(t).
$$
Taking the running supremum forces $S=0$ on a short interval, as required. Together with the polar argument this proves part 3.

In (1) the normalized profiles lie among translates and sign reversals of a single normalized smooth function, a compact set. A pure harmonic in this set forces the function itself to be a pure harmonic after its mean is removed. Section 2 excludes it. This proves part 2.

The angular regularity condition at a first departure matters. For example, in the [moving straight radial stations](R940-an-inward-saddle-annulus-can-change-image-under-a-fixed-flat-circular-rim-by-moving-straight-radial-lines.md) the meridian rate takes opposite sector values across narrowing wedges. The angular derivative estimate (5) cannot hold there with a uniform constant.

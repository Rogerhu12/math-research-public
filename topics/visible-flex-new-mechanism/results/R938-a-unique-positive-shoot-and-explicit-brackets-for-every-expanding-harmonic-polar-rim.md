# A unique polar shooting parameter and explicit brackets for every nonnegative terminal level

Use the [exact even-harmonic polar disk](a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md). Fix a level $\tau\ge0$. For $W>\tau$ take the regular real solution
$$
 w_{ss}+s^{-1}w_s=-\sinh w,\qquad w(0)=W,\quad w_s(0)=0 .
$$
Let $S(W,\tau)$ be its first descending crossing of $w=\tau$, and set $b(W,\tau)=-S w_s(S)$. Then $W\mapsto b(W,\tau)$ is a continuous strictly increasing bijection $(\tau,\infty)\to(0,4)$. In particular each prescribed inward slope $-1<V<1$ and radius $P>0$ has a **unique** shooting parameter for this family at the selected level. The physical scale is $c=S e^{\tau/2}/(2P)$, and $a=c e^{-W}$. This is uniqueness within the specified harmonic-two family at fixed phase and chosen normal. It does not constrain a general isometric disk.

## Strict comparison in the integrated radial equation

The first crossing is finite and simple. For $\tau=0$ this follows from the positive $J_0$ comparison in the disk construction; for $\tau>0$ it occurs earlier. Ordinary continuous dependence at the regular pole and transversality at the crossing give continuity in $W$. Before $w=0$ use the strictly increasing independent variable and positive state
$$
                 x=-s w_s,\qquad J=s^2\sinh w .
$$
Since $x_s=s\sinh w$, their exact regular equations away from $x=0$ are
$$
             w_x=-x/J,\qquad J_x=2-x\coth w .                    \tag{1}
$$
Both off-diagonal derivatives in $(w,J)$ are positive. Near the origin $x=s^2\sinh W/2+O(s^4)$ has analytic inverse in $s^2$; from (1) and the regular initial solution,
$$
       w(x)=W-x/2+O(x^2),\qquad
       J(x)=2x-\tfrac12\coth(W)x^2+O(x^3).
$$
For $W_2>W_1>0$, $w_2>w_1$ and $J_2>J_1$ on a common sufficiently short interval $x>0$. Where these inequalities hold, both differences have strictly positive derivatives by (1). Consequently they persist to the first limiting endpoint of the two positive solutions; in particular $w_2-w_1\ge W_2-W_1$. The larger solution cannot reach $\tau$ first. At the smaller crossing it is still strictly above $\tau$ with $J_2>0$. For $\tau=0$, where $J_1\to0$, strict positivity of $J_2$ there follows from the positive difference already obtained on an earlier compact subinterval. Thus $b(W_2,\tau)>b(W_1,\tau)$, including the parabolic level.

For $\tau>0$ the derivative at fixed $x$ satisfies $\partial_W w\ge1$ by this same comparison and smooth parameter dependence. The implicit function theorem at the crossing in (1) gives
$$
            \partial_W b(W,\tau)
              = \frac{S^2\sinh\tau}{b(W,\tau)}\,
                   \partial_W w\big|_{x=b(W,\tau)}
              \ \ge\ \frac{S^2\sinh\tau}{b(W,\tau)}>0 .
$$
The derivative formula does not require or assert a positive lower bound at $\tau=0$.

## Global range and computable sign brackets

Integrate the identity
$$
 \frac{d}{ds}\left[s^2\left(\frac{w_s^2}{4}
                +\frac{\cosh w-\cosh\tau}{2}\right)\right]
                    =s(\cosh w-\cosh\tau).
$$
Together with $b=\int_0^S s\sinh w\,ds$ it gives
$$
               b(1-b/4)=\int_0^S s(\cosh\tau-e^{-w})\,ds>0 .     \tag{2}
$$
Thus $0<b<4$ at every finite $W$. To obtain every value in this open interval, fix $0<B<4$. Define
$$
 W_{\mathrm{lo}}=\tau-2\log(1-B/4).
$$
Because $\coth w>1$ strictly, (1) implies $J(x)<2x-x^2/2$ and $w(x)<W+2\log(1-x/4)$ while $w>0$. If the crossing for $W_{\mathrm{lo}}$ had $b\ge B$, the latter bound at $B$ would put $w$ strictly below $\tau$. The strict inequality survives at the endpoint by its integrated positive gap on any earlier compact interval. Hence $b(W_{\mathrm{lo}},\tau)<B$.

Choose any $H\ge\tau$ with $4\tanh H>B$, and any $\epsilon>0$. Set
$$
      W_{\mathrm{hi}}=H-2\tanh H\log(1-B/(4\tanh H))+\epsilon .
$$
While $w\ge H$, equation (1) gives $J(x)\ge 2x-x^2\coth H/2$. Thus for $x\le B$ in this interval,
$$
        w(x)\ge W_{\mathrm{hi}}
                    +2\tanh H\log(1-x/(4\tanh H))\ge H+\epsilon .
$$
The solution cannot first reach $H$ at or before $B$; the positive lower bound for $J$ also permits continuation on each compact subinterval away from zero. Consequently $b(W_{\mathrm{hi}},\tau)>B$. These strict brackets and continuity give existence; the comparison gives uniqueness. The range and endpoint limits follow. Choosing $B=2(1+V)$ proves the physical statement. For the received five positive-level plans, the exact input levels $0.07,0.17,0.29$ and their specified slopes are covered individually by the brackets. The same reasoning works for other nonnegative levels, regardless of whether a prior numerical solver located their roots.

The [uniform Cartesian support estimate](R938-a-common-radial-center-through-three-tenths-of-the-rim-radius-on-the-whole-expanding-Smyth-cap.md) applies to these genuine disks when $V\ge0$. An interval enclosure for the unique $W$ and the corresponding radial and rim frames would concern the actual prescribed material. Selecting a nearby dyadic $W$ without verifying its received slope instead specifies a different disk. Global injectivity of all offsets, transition to a noncircular shoulder and the complete family require their respective additional conditions.

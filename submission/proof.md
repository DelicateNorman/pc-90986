---
title: "Finite stopping for a dry-friction string from a missing difference"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-90986"
---

# Statements

Use the fixed ends, normalization and energy solution of [PC-90986](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/). Thus
$$
 u_{tt}-u_{xx}=-f,\quad v=u_t,\quad f\in{\rm Sgn}(v),
 \qquad 0<x<L,\quad {\rm Sgn}(0)=[-1,1],
$$
and $u_0\in H^1_0$, $u_0',u_1\in L^\infty$. Extend the displacement and velocity oddly with period $P=2L$. Set $w=u_0'+u_1$ on the resulting circle. Use
$$
 E(t)=\tfrac12\int_0^L(u_x^2+v^2)\,dx,\qquad E_0=E(0).
$$

**Theorem 1.** For arbitrary such data there is a fixed-end equilibrium $U$, $|U''|\le1$, with
$$
       \|u_x(t)-U'\|_\infty+\|v(t)\|_\infty\longrightarrow0 .
$$
This is convergence at all large times, without a rate.

**Theorem 2.** Suppose on **one** open arc of length $d$ on the circle, $0<d\le P$,
$$
                 \sigma Dw\le K\,ds                              \tag{1}
$$
in distributions, for some $\sigma=\pm1$ and finite $K\ge0$. Put $N=\lfloor 2L/d\rfloor$. If the string does not stop in finite time, there is an integer $1\le n\le N$ for which the limit in Theorem 1 satisfies
$$
  U''=\epsilon_j\ \text{a.e. on } ((j-1)L/n,jL/n),\qquad
       \epsilon_j\in\{-1,1\},\quad 1\le j\le n.                  \tag{2}
$$
For this particular $U$ one must also have
$$
\begin{aligned}
 E_0&>E_U:=\tfrac12\int_0^L(U')^2\,dx\ge L^3/(24n^2),\\
 E_0&\ge E_U+\int_0^L |u_0-U|\,dx,\\
 \int_0^P |w|\,ds&\ge 2\int_0^L |U'|\,dx\ge L^2/(2n).
\end{aligned}                                                    \tag{3}
$$

Thus either $E_0\le L^3/(24N^2)$ or $\|w\|_1<L^2/(2N)$ suffices for finite stopping. More generally one may test the finite list (2) using (3). There is no condition on the variation or oscillations outside the single arc. 

**Theorem 3.** Let $C$ be the set of labels having no neighborhood on which (1) holds for either sign and any finite $K$. If $C-C$ is not the whole circle modulo $P$, the string stops in finite time, with no size restriction. In particular a single arc as in (1) of length $d>L$ suffices, since $C$ then lies in a closed arc shorter than half the circle. Another sufficient condition is that $C$ is countable, since $C-C$ is then countable.

The question of sufficiency for arbitrary bounded data is due to Haraux [1]. Our proposal [2] gives initial classes including finite piecewise Lipschitz data. Soga [3] proves finite stopping for BV profiles with one-sided bounds on a finite partition and a compatibility condition for jumps. We use the comparison from [2] and localize the derivative estimate of [2,3]. The new steps below concern uniform convergence, the creation of regular arcs by pursuit, a finite group restriction on the limiting shape, and a sum of wave identities with signs fixed by that shape. We do not settle the unrestricted question.

# Characteristics

The energy identity is
$$
      E(t)+\int_0^t\!\int_0^L|v|\,dx\,dr=E_0.                    \tag{4}
$$
For instance, project the linear equation with its given bounded source onto Dirichlet sine modes, take the energy limit on finite intervals, and use $fv=|v|$. With the odd extension also of $f$ the equation holds on the line, as follows by testing with the odd part of the periodic test function. In coordinates $s=t+x,\ p=t-x$, write $A(s,p)=2(u_x+v)(t,x)$. Then
$$
\begin{aligned}
 A(p,s)&=2(u_x-v)(t,x),\qquad A(s+P,p-P)=A(s,p),\\
 A_p(s,p)&\in-{\rm Sgn}(A(s,p)-A(p,s)),\qquad A(s,-s)=2w(s).
\end{aligned}                                                     \tag{5}
$$
The transport equation gives these facts by integration along rays. Use a periodic full-measure set of good first labels $s$ with the 1-Lipschitz representatives $A(s,\cdot)$ on $[-s,\infty)$. By Fubini and countably many translations take periodicity everywhere along these rays and the inclusion for almost every second coordinate on each. We may discard any further periodic null set. All comparisons in the first label use good labels unless an extension is specified.

For any good $a<b$, both quantities
$$
        \big(\pm[A(b,p)-A(a,p)]-(b-a)\big)_+                     \tag{6}
$$
are nonincreasing on $p\ge-a$. Indeed $|A(p,b)-A(p,a)|\le b-a$ at almost every $p$. Where the positive part is positive, the ordering of the arguments of the two sign graphs gives the derivative inequality. In particular
$$
 |A(b,p)-A(a,p)|\le b-a+2|w(b)-w(a)|
$$
by comparing at $-a$. No BV assumption occurs here.

# Uniform convergence

By (4) the displacement converges in $L^1$ and, by the uniform spatial $1/2$-Hölder bound from the energy, uniformly to some $U$ with zero endpoint values. Average the equation over $[0,T]$ and let $T\to\infty$. The average of $u_{tt}$ tends to zero in distributions by the energy bound on $v$. Thus $U''$ is bounded in absolute value by one, also on the odd periodic extension. Set
$$
                  g(z)=2U'(z/2).
$$
It is even, 1-Lipschitz and **$2P$-periodic**. In general $P$ is not a period of $g$.

We first prove a bound for the moving target on each ray. For any fixed $H>0$,
$$
 \sup_{s+q\ge R}\int_q^{q+H}|A(p,s)-g(s-p)|\,dp
                           \longrightarrow0\quad(R\to\infty).     \tag{7}
$$
Here and below a supremum over rays of $A(s,\cdot)$ uses good $s$. In (7) the integrand uses good $p$ only, so $s$ can be arbitrary. Write $B(s,p)=A(s,p)-g(s-p)$. The integral **without** absolute values of $B(p,s)$ over any interval in $p$ is small uniformly when the entire interval is late. Indeed
$$
          \partial_p (u-U)((s+p)/2,(s-p)/2)=-B(p,s)/4,
$$
where $U$ is time independent. Hence that integral is bounded by $8\sup_{t\ge R/2}\|u(t)-U\|_\infty$ when $s+p\ge R$. This identity holds on almost all lines and extends to all $s$ by continuity of the primitive in $s$ using second-coordinate Lipschitz continuity. The solution is locally Lipschitz in spacetime by (5) and bounded initial waves.

On any rectangle of fixed side lengths in $s+p\ge R$,
$$
              \iint |B(s,p)-B(p,s)|\,ds\,dp=o(1)
$$
uniformly in the rectangle location. Indeed the difference is $4v$, the Jacobian is constant and a bounded number of spatial periods suffices in (4). For $0<\delta<1$, average $B(s,\cdot)$ from $p$ to $p+\delta$. The change from $B(s,p)$ costs at most $2\delta$ by Lipschitz continuity. In the average replace $B(s,r)$ by $B(r,s)$. In $L^1$ of the rectangle this costs $o(1)$ by the last estimate on the enlarged rectangle. The remaining average is uniformly $o(1)/\delta$ by the primitive bound. Taking $R\to\infty$ and then $\delta\downarrow0$ gives $\iint |B(s,p)|=o(1)$, and likewise for the transpose. Finally the integral in (7) is $2H$-Lipschitz as a function of $s$. Its average over any fixed short interval $[s,s+\delta]$ tends to zero uniformly, proving (7).

To pass to the pursuer fix $H=2P$, $\eta>0$ and a good $s$. Write $y(p)=A(s,p)$, $k(p)=g(s-p)$ and $e=y-k$. By (7) the exceptional set on each late block $[q,q+H]$ where $|A(p,s)-k(p)|>\eta$ has length at most $\beta$, for arbitrarily small fixed $\beta>0$ if $s+q$ is large enough. While $e>\eta$,
$$
           e'\le -1-k'+2\,{\bf1}_{\rm exceptional}
$$
almost everywhere. The first two terms sum to a nonpositive function. If $e$ stays above $\eta$ on the whole block it drops by at least $H-2\beta$, by periodicity of $k$. Otherwise its final value is at most $\eta+2\beta$, by starting at the last crossing if necessary. The same argument applies to $-e$. Choose $\beta<H/4$. At the common starting level $s+q=R$, $|e|$ is uniformly bounded by $2\|w\|_\infty+R+\|g\|_\infty$ by (5). Thus after a uniformly finite number of blocks $|e|\le\eta+2\beta$ at each block end. Within each later block $|e|\le\eta+4\beta$ by the same last-crossing estimate. We have proved
$$
           \sup_{s+p\ge R,\ s\ {\rm good}}|A(s,p)-g(s-p)|
                                  \longrightarrow0 .               \tag{8}
$$
By (5) this proves Theorem 1 at almost every late time with uniform bounds. Continuity into $L^2$ of both fields passes any such essential bound to every later time.

# Local regularity after reflection

Call a label regular if on some bounded open interval $I$ about it and for all sufficiently large $p$,
$$
          |A(z,p)-A(r,p)|\le z-r\qquad (r<z\text{ in }I).         \tag{9}
$$
The set $G$ of regular labels is open and $P$-periodic by (5). On a compact interval in $G$, (9) holds for all large $p$ by a finite cover and subdivision at good labels. If $G$ is the whole circle, we have the bound locally on each slice throughout $s+p>C$ for one $C$. Indeed take a finite cover of representatives with margins, and use $(s,p)\mapsto(s+jP,p-jP)$ to lift it so the second coordinate on the representative is sufficiently large. Thus on any interval of such a slice $A(\cdot,p)$ has a 1-Lipschitz extension. When $s+p>C+P$ take the last $q=s+jP\le p$. Then $A(s,q)=A(q,s)$ by (5). On $[q,p]$ the pursuer $A(s,\cdot)$ stays equal to its 1-Lipschitz target $A(\cdot,s)$. In fact the absolute difference cannot increase where positive, by (5). Hence $v=0$ almost everywhere after a finite time and $L^2$ continuity gives stopping.

We next explain what (1) gives on its own arc $I$. After changing the sign of the solution if needed take $\sigma=1$. One then has, for all large $p$ on this fixed lift,
$$
            A(z,p)-A(r,p)\le z-r\qquad(r<z\text{ in }I).           \tag{10}
$$
Here are details of the localization of the derivative argument in [2,3]. Work at continuity points of the locally BV representative of $w$ in $I$, restricting good labels accordingly. From (6) the first-label profiles are locally BV there. Also
$$
        A(z,p)-A(r,p)\le z-r+2(w(z)-w(r))_+\le(1+2K)(z-r)
$$
for $p\ge-r$. In particular the singular part of the derivative in $I$ is nonpositive. Fix an integer $m\ge K$ and $p$ with $s+p>mP$ throughout $I$. At a common differentiability point $s_*$ of the two BV profiles write $w'(s_*)=\gamma\le K$ and $\partial_s A(s_*,p)=\lambda$. Values at good labels agree with the continuous traces there by the two-point estimate following (6). If $\lambda>1$, choose good $r<s_*<z$ tending to it, $h=z-r$. For any fixed $0<\delta<1/2$ and small enough $h$, every good $y\in(r+\delta h,z-\delta h)$ satisfies
$$
       A(z,p)-A(y,p)>z-y,\qquad A(y,p)-A(r,p)>y-r .
$$
This follows from the uniform $o(h)$ error in the first-order expansion. Both inequalities persist at earlier common second coordinates by (6). Choose $m$ distinct integers $j$ with $-s_*<s_*+jP<p$, possible by the length condition. At $q=y+jP$ we have $A(y,q)=A(q,y)$. Thus $A(z,q)>A(q,z)$ and $A(r,q)<A(q,r)$ by 1-Lipschitz continuity in the second coordinate. The difference $A(z,q)-A(r,q)$ has derivative $-2$ almost everywhere on these $m$ disjoint central intervals of length $(1-2\delta)h$ lying in $(-r,p)$ for small $h$. It is nonincreasing throughout $[-r,p]$ by (6). Its starting value is at most $h+2(w(z)-w(r))$. Divide by $h$, take the limit and then $\delta\downarrow0$ to get $\lambda\le1+2\gamma-2m\le1$, a contradiction. This proves (10), including singular parts. No variation bound on the complementary arc was used.

# Producing a regular arc

We continue with (10). Let $m_0$ be any point where $g$ takes its global minimum. Then
$$
                         I+m_0\subset G.                          \tag{11}
$$
For $c\in I$ put $r_0=c+m_0$ and choose $a<c<b$ in $I$. Consider first labels $r$ near $r_0$ in a fixed bounded interval and the crossing of $[a_j,b_j]=[a+2jP,b+2jP]$ as $j$ tends to positive infinity. Put $c_j=c+2jP$. On this crossing write
$$
       y(p)=A(r,p),\qquad h(p)=A(p,r),\qquad k(p)=g(r-p).
$$
The function $h(p)-p$ is nonincreasing on good labels there, because $A(p,r)=A(p-2jP,r+2jP)$ and (10) applies. Also $y,h$ are uniformly close to $k$ by (8), for $h$ on good labels. At $r=r_0$ we have $k(c_j)\le\min(k(a_j),k(b_j))$. Hence in a fixed neighborhood of $r_0$, for all its good $r$ and all sufficiently large $j$,
$$
         y(c_j)-y(a_j)<c-a,\qquad y(b_j)+b_j>y(c_j)+c_j.           \tag{12}
$$

The first inequality implies $y\ge h$ at some good point before $c_j$, since otherwise $y'=1$ almost everywhere up to $c_j$. Once true it stays true at later good points. To see this, $y-p$ is continuous and nonincreasing, and can decrease only where $y\ge h$ by (5). If $y(p)-p<h(p)-p$ at a later good point, then $y(q)-q$ could not have decreased below the constant $h(p)-p$ on the preceding interval, because $h(q)-q\ge h(p)-p$ there. This contradiction does not require continuity of $h$.

Consequently
$$
 y(b_j)+b_j=\max\left\{y(c_j)+c_j,\
             {\rm ess\,sup}_{c_j<p<b_j}(h(p)+p)\right\}.
$$
Indeed $y+p$ is nondecreasing, dominates $h+p$ almost everywhere after $c_j$, and can increase only at equality. By the second inequality of (12) **only the supremum is needed**. Each $A(p,r)$ under this supremum is 1-Lipschitz in $r$ for good $p$, so $A(r,b_j)$ satisfies (9) on that neighborhood. By (6) this propagates to all later second coordinates. This proves (11). With the other sign in (1) the same argument uses a maximum of the original $g$.

# Limiting curvatures

Assume there is no finite stop. Then $B=(\mathbb R/P\mathbb Z)\setminus G$ is a nonempty closed proper subset, by Sections 4 and 5. On the real line put
$$
     D=\{z:\ g\text{ is not affine of slope }+1\text{ or }-1
                              \text{ on any neighborhood of }z\}.
$$
It is symmetric by evenness. We claim
$$
                    r\in B,\ z\in D\quad\Longrightarrow\quad
                         r-z\in B\pmod P .                        \tag{13}
$$
Take any real lift of $r$. Otherwise $s_0=r-z$ is regular and one can take $a<s_0<b<c$ in its regular interval. Since $g$ is 1-Lipschitz and $z\in D$,
$$
                  |g(r-a)-g(r-b)|<b-a
$$
by the equality case of the Lipschitz inequality on a segment. The strict inequality persists with a fixed margin for first labels $r'$ in a neighborhood of $r$. Shift $a,b,c$ by $2jP$ as before. For large $j$, the targets $A(p,r')$ have 1-Lipschitz extensions in $p$ on $[a_j,c_j]$ by (9) and (5), and the pursuers $A(r',p)$ have absolute increment strictly less than $b-a$ from $a_j$ to $b_j$ by (8). They must meet their targets on $[a_j,b_j]$, since otherwise they would move at a constant velocity of magnitude one. After contact they stay together. Choose $c$ good. Thus $A(r',c_j)=A(c_j,r')$ for all good $r'$ there. The right side is 1-Lipschitz in $r'$ and (6) propagates the bound, contradicting $r\in B$.

By symmetry and closedness, $B$ is invariant under the closed subgroup generated by the projection of $D$ modulo $P$. This subgroup is proper, hence consists of the $n$ multiples of $P/n$ for some positive integer $n$. Indeed a subgroup with arbitrarily small positive representatives is dense, and otherwise the least positive step in its real lift generates that lift. Since $B$ contains a whole translated orbit and avoids the open arc (11) of length $d$, necessarily $d\le P/n$. The set $D$ is thus contained in $(P/n)\mathbb Z$. On each intervening interval $g$ is affine with one fixed slope $\pm1$ by connectedness. As $g(z)=2U'(z/2)$ this gives exactly (2) on $0<x<L$. Note the two periods in the proof. Crossings were shifted by $2P$ to keep the limiting profile unchanged, while regularity of labels is taken modulo $P$. There is no parity restriction on $n$.

# Tests from the initial data

The first two energy inequalities in (3) follow from (4), Theorem 1 and the integrated displacement bound. Equality $E_0=E_U$ forces zero motion. For the last test, set $W(t,x)=u_x+v$ on the periodic extension. For a differentiable convex $\Phi$ with bounded derivative, integrate the transport equation along characteristics. For almost all $t$,
$$
 \frac d{dt}\int_0^P\Phi(W(t,x))\,dx
     =-\int_0^L f(t,x)\big[\Phi'(u_x+v)-\Phi'(u_x-v)\big]\,dx\le0 .
$$
The chain rule holds on almost all rays with bounded right-hand side. Apply the result to smooth approximations of absolute value and pass to the limit in time. This gives the first inequality for $\|w\|_1$. On each cell of length $l=L/n$, the minimum integrals of the square and absolute value of an affine function of slope $\pm1$ are $l^3/12$ and $l^2/4$, respectively, attained by centering the zero. Summing proves (3).

For an example take $L=1$. On $(0,\delta)$ let $w$ alternate between $M$ and $-M$ on successive dyadic intervals $(\delta 2^{-j-1},\delta 2^{-j})$, $j\ge0$. Set $w(2\delta-s)=-w(s)$ there and $w=0$ off $(0,2\delta)$ on the circle. Its mean vanishes, so take $u_0'$ and $u_1$ to be its even and odd parts on $(0,1)$, respectively, and integrate the slope from zero. For $M\ge1$, $\delta=1/(8M)$, the regular arc has length $2-2\delta>1$ and $\|w\|_1=1/4<1/2$. The string stops even though the profile has infinite variation and $E_0=M/16$ can be arbitrarily large. The argument gives no uniform bound on the first stop.

# A missing difference forces stopping

Let $C$ be the closed set defined in Theorem 3. If $C-C$ misses any point then there is at least one arc as in (1). Assume no finite stop, so Sections 4–6 apply. In fact
$$
                  B\subset C,\qquad B-B\subset C-C .              \tag{14}
$$
To see this, every global maximum or minimum point of $g$ belongs to $D$. Hence $G$ is invariant under translation by all such points modulo $P$ by (13) and symmetry. Applying (11) to each open arc where either one-sided bound holds therefore places the **original** arc in $G$, regardless of the sign in (1).

Let $h=L/n$ with $n$ from Section 6, and use the full odd periodic extension. Denote by $\sigma_j$ the curvature $U''$ on the cell $(jh,(j+1)h)$, so $\sigma_j=\pm1$ and indices repeat modulo $2n$. Write
$$
                    e=u-U,\qquad q=e_{tt}-e_{xx}=U''-f .
$$
Thus $\sigma_j q\ge0$ in that cell. Since $B$ is invariant under translation by $2h=P/n$ and $B-B$ is compact and symmetric, there exists $0<a<h/2$ with $2a\bmod P\notin B-B$. Indeed the missing set is nonempty, open, symmetric and invariant under the same translation. Put two points in every cell,
$$
            x_{j,1}=jh+a,\qquad x_{j,2}=jh+h-a .
$$
For all $x$ in fixed small neighborhoods of these points and all $t$, at least one of $s=t+x,p=t-x$ modulo $P$ lies in a fixed compact subset of $G$. Otherwise a limit would put $2x_{j,i}\bmod P$ in $B-B$.

## The sign at the selected points

In these neighborhoods at almost every sufficiently late spacetime point,
$$
                              \sigma_j v\ge0 .                    \tag{15}
$$
It suffices to prove this for $\sigma_j=1$, by negating the solution in the other case. Put
$$
             R=A(s,p)-g(s-p),\qquad Q=A(p,s)-g(s-p).
$$
Then $R-Q=4v$, $R_p=q$ and $Q_s=-q$ because $g'=1$ in these coordinates. By compactness we can fix $\ell>0$ so that for either label lying in the indicated compact subset of $G$, its preceding interval of length $\ell$ has (9) on late slices, by a finite cover and translated representatives as in Section 4. Choose $\ell$ small enough to stay in the same cell when decreasing either coordinate by up to $\ell$.

If $s$ is the regular label in this compact set, increase the first coordinate from $s-\ell$ to $s$ with $p$ fixed. The pursuer $A(p,\cdot)$ has a 1-Lipschitz target $A(\cdot,p)$ on this segment, using its extension. After any meeting they stay equal. Thus ending with $Q>R$ requires $Q>R$ throughout the segment. This would give $Q_s=-2$ almost everywhere by (5), impossible by (8) when $|Q|<\ell/2$. If the label in the compact set is $p$, increase the second coordinate from $p-\ell$ to $p$ with $s$ fixed. Now $R<Q$ throughout would give $R_p=2$ almost everywhere, again impossible. This proves (15).

By convergence to zero of $e$ we obtain $\sigma_j e(t,x)\le0$ at all late times throughout the neighborhoods, first for almost every $x$ by time integration and then everywhere by continuity. In particular
$$
             F(t)=-\sum_{j=0}^{2n-1}\sum_{i=1}^2
                                \sigma_j e(t,x_{j,i})
$$
is nonnegative for all late $t$, and tends to zero.

## Summing wave identities

For $t>h$ the wave equation gives
$$
\begin{aligned}
 &e(t+h,x)+e(t-h,x)-e(t,x+h)-e(t,x-h)\\
 &\hspace{20mm}=\tfrac12\int_{-h}^h\int_{x-h+|r|}^{x+h-|r|}
                                    q(t+r,y)\,dy\,dr .
\end{aligned}                         \tag{16}
$$
This follows by adding the forward and backward wave formulas from $t$, valid by the linear wave representation with bounded source. Evaluate at the selected points, weight by $\sigma_j$ and sum over a period. Since $x_{j,i}\pm h=x_{j\pm1,i}$, the left side is at most
$$
                         -F(t+h)-F(t-h)+2F(t)
$$
for late $t$, because the two neighboring weights each have modulus one and $-\sigma_j e(t,x_{j,i})=|e(t,x_{j,i})|$.

The summed right side is nonnegative. Indeed, upon folding onto a period the multiplier of $|q(t+r,y)|/2$ for $y$ inside cell $k$ is
$$
          \sigma_k\!\sum_{j\in\mathbb Z,\, i=1,2:\,
                           |y-x_{j,i}|\le h-|r|}\sigma_j .
$$
For a radius less than $h$, only cell $k$ and its immediate neighbors can occur. Each counted neighboring point has its reflection in the common cell boundary strictly closer to $y$ and in cell $k$. These reflections are distinct. Two points from opposite neighbors with the same reflection would be $2h$ apart, too far to be counted together. This proves nonnegativity. For every interior $y$ there is also an open interval of radii in $(0,h)$ with strictly positive multiplier. The nearest point in its own cell is strictly closer than any point outside and less than $h$ away.

Consequently $F(t+h)+F(t-h)\le2F(t)$. On each late progression with step $h$ the successive differences are nonincreasing. None can be negative since $F\ge0$ on the entire tail. Since $F$ tends to zero, it vanishes there. The summed right side of (16) must therefore vanish for every sufficiently late $t$. Integrate over $t\ge T$ for one such late $T$. By Tonelli and the positive-measure set of lags just proved for each interior $y$, $q=0$ almost everywhere for times beyond $T+h$. The free periodic wave $e$ now has constant energy, which tends to zero by Theorem 1. This forces stopping, proving Theorem 3.

# References

1. A. Haraux, [A sharp lower bound for the stopping time of the string with dry friction](https://arxiv.org/abs/2612.22629), Theorem 1, Remark 3 and Remark 8.
2. X. Zhang and Z. Cui, [Can a string with bounded data keep moving forever?](https://github.com/DelicateNorman/friction-reflections/blob/a02641b5dc3eea349787aba0b5b673e214b6d3bc/proof.md), [proposal 8862](https://github.com/OpenRSI-Foundation/physics-commons/issues/8862), Sections 4–9.
3. Y. Soga, [Finite stopping for a string with finitely many changes of the direction of a one-sided derivative bound](https://github.com/gawakkyu0603-bit/physics/blob/5e489a129d1fba9f6b0589d1fbbf248eee7e8cdf/OpenRSI-Physics/physics-commons-pc90986/solution.md), [submission 9615](https://github.com/OpenRSI-Foundation/physics-commons/issues/9615), especially the local density and pursuit estimates.

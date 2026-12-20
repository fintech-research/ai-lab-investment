# Analytical reductions for Propositions 1 and 3

> *Note on numbering:* Result labels in this historical working note follow the pre-#244 manuscript numbering (Prop 1(i) -> Prop 1, Prop 1(ii) -> Lemma 1(i), Prop 1(iii) -> Prop IA.1, Lemma 1 -> Lemma 1(ii), Prop A.1 -> Prop 3, Prop 3(i)--(ii) -> Prop 4(i)--(ii), Prop 3(iii)--(v) -> Numerical Finding 1, Numerical Finding 1 -> Numerical Finding 2 / Internet Appendix B).

This note uses the appendix's model of record. The main gains are a proof of the stopping regions, a closed form in incomplete beta functions for the single firm's switching value, and an explicit parameterization of the follower's response including shutdown and par debt. Inverting the parameterizations generally still takes a scalar root. The proofs concern continuous demand and scale.

## 1. A single crossing for both versions of Proposition 1(iii)

Write $v=\sigma^2/2$, $D=x\partial_x$, $b=\beta_L^+$, $n=\beta_L^-$, $h=\beta_H$, $d=\delta/r$, $m=\gamma-1$, $u=1-\alpha$, $w=\alpha m/\gamma$, and $g=g(\phi^*)$. Let $P=P_g$ be the optimized immediate payoff in Lemma 1. Use the scale coordinate $t=\gamma c K^m/(d+\gamma c K^m)$, between zero and one. The scale FOC gives the following explicit curve for any coefficient $a$.

$$
k_0=(d/(\gamma c))^{1/m},\quad K=k_0[t/(1-t)]^{1/m},\quad
p=u/m,\quad C_a=d k_0^u/(\alpha a),
$$
$$
x_a(t)=C_a t^p(1-t)^{-p-1},\qquad
P_a(x_a(t))=\frac{dK}{\alpha(1-t)}(u+wt).
$$

In particular $e=D\log P=1/(u+wt)$ and $Dt=mt(1-t)/(u+mt)$. The H trigger has coordinate $T=(1/h-u)/w$ by smooth fit. Write $H=x_{A_H}(T)$ and let $F$ be the H option, using either the tangent line or the optimized envelope above $H$.

**Sufficient condition.** In addition to A1–A2 suppose

$$
2\gamma/(\gamma-\alpha)-1+\mu_L/v >
m/u + m^2/(4u^2)+wm/(2u^2).
$$

The two sides are about 2.047 and 1.146 at baseline, independently of the arrival rate. Under this condition the precommitted problem has exactly one optimal trigger. In the flexible problem the same conclusion holds whenever Lemma 1 gives finite entry. In both cases immediate exercise is optimal everywhere above the trigger.

**Proof.** First $g<A_H$ since the $\ell^{1/u}$ norm of $(r-\mu_H,\lambda)$ is bounded by its sum, below $r-\mu_L+\lambda$. Hence $P/F$ increases strictly. Below $H$ the elasticity of $P$ exceeds $h$. Above $H$ it exceeds the H envelope elasticity because $x_g(t)>x_{A_H}(t)$ and elasticity decreases with $t$. The tangent line has still lower elasticity than the H envelope because its cost divided by its revenue slope is $\Theta(K_H^*)/(A_H(K_H^*)^\alpha)$, increasing with scale when evaluated at larger capacities.

Put $R=-Q_L(D)P/P=r+\lambda-\mu_L e-v(e^2-e+De)$. Differentiation gives

$$
DR=(-De)v[2e-1+\mu_L/v+D\log(-De)],
$$
$$
D\log(-De)=\frac{m(1-2t)}{u+mt}
-\frac{m^2t(1-t)}{(u+mt)^2}-2weDt.
$$

The displayed condition bounds the bracket strictly above zero using $e\ge\gamma/(\gamma-\alpha)$, $e\le1/u$ and $t(1-t)\le1/4$. Thus $R$ increases. The exercise residual $J=Q_L(D)P+\lambda F$ is positive wherever $R\le0$, and thereafter $J/F=\lambda-RP/F$ decreases strictly. It starts positive since $P/F\to0$. At infinity $R\to-Q_L(\theta)>0$, $\theta=\gamma/(\gamma-\alpha)$. In the tangent case $F/P\to0$. In the flexible case $\lambda F/P\to\lambda(A_H/g)^\theta<-Q_L(\theta)$ exactly in the finite-entry case. Thus $J$ changes sign once from positive to negative.

Let $S$ be the switching value. Factoring $Q_L(D)=v(D-n)(D-b)$ gives

$$
(D-b)(P-S)=\frac{x^n}{v}\int_0^x J(y)y^{-n-1}\,dy .
$$

The lower endpoint contributes zero by the small-demand powers. The integral first increases, then decreases to minus infinity since $J$ is asymptotic to a negative multiple of $x^\theta$. Its unique zero $x_*$ therefore maximizes $(P-S)x^{-b}$, strictly after the residual changes sign. The maximum is positive since the ratio decreases to zero. Below $x_*$ use the premium formula of Step 7, above it use $P$. This function dominates exercise, is continuously differentiable, solves the continuation equation below and has negative residual above. Discounted Itô verification with switch payoff $F$ gives an upper bound on every strategy, attained by first passage or immediate exercise. Localization is justified by growth bounded by a constant times $1+x^\theta$ and $Q_L(\theta)<0$ (one may increase the exponent slightly). This proves uniqueness of the optimal pair, without requiring unimodality of every fixed-scale search objective. $\square$

## 2. Closed form for the Green integrals

Define $M_j(l,z)=\int_l^z F(y)y^{-j-1}dy$. Split at $H$. On the low branch integrate $F(H)y^h/H^h$ directly, and on the precommitted high branch integrate the affine terms. On the flexible high branch use $C=C_{A_H}$ and $t_y=x_{A_H}^{-1}(y)$, with $t_\infty=1$. Then

$$
M_j(l,z)=\frac{d k_0 C^{-j}}{\alpha}
\sum_{i=0}^2 a_i
B_{[t_l,t_z]}\left(1/m-pj+i,(p+1)j-1/m-1\right),
\quad (a_0,a_1,a_2)=(up,u+wp,w).
$$

Here $B_{[s,t]}(a,b)$ integrates $q^{a-1}(1-q)^{b-1}$ directly between the indicated limits. Negative parameters are harmless at interior endpoints. At infinity the required index $j=b>\theta$ guarantees convergence. The formula follows by multiplying the payoff in Section 1 by $x^{-j}d\log x$, using $d\log x=(p+t)dt/[t(1-t)]$. Thus

$$
S(x)=\frac{\lambda}{v(b-n)}
[x^n M_n(0,x)+x^b M_b(x,\infty)].
$$

At entry the entire upper integral cancels. Solve just

$$
(b-e)P=\frac{\lambda}{v}x^n M_n(0,x),\qquad x=x_g(t).
$$

This also proves that the two triggers coincide if the precommitted trigger lies below $H$ under the single-crossing condition. At baseline the inverse scale coordinate is algebraic, since $t^6=(x/C)^5(1-t)^{11}$. The beta formula removes quadrature but does not supply a radical expression for this inverse or an explicit generic trigger.

## 3. Proposition 3(i) with shutdown and par debt

Fix rival training $T_L$, write $a(K)=A_H K^\alpha s_F(K)$ and $\eta=D_K\log a=\alpha(2-s_F)$, where $D_K=K\partial_K$. Let $0\le\ell<1$, $B=r_c\ell/r\ge0$, $Q=dK+B cK^\gamma$, $y=a(K)x/Q$, $j=\beta_H^-<0$, $z_D=j/(j-1)$. Above shutdown the entry payoff is $Q f(y)-(1-\ell)cK^\gamma$ with

$$
f(y)=y-1+(1-z_D)(y/z_D)^j,\quad Y=y f'(y).
$$

For perpetual operation substitute $f=y-1$ on $y>1$. The following is an explicit response curve indexed by $y$.

$$
z=f-Y/h,\quad
K=\left[\frac{dz}{c(1-\ell-Bz)}\right]^{1/m},\quad
q=1+\frac{mBz}{1-\ell},\quad
E=q-\gamma/h+(\gamma-q)f/Y .
$$

Use $z>0$, $Bz<1-\ell$. Set $s=2-E/\alpha$. For $0<s\le1$ the rival, follower trigger and capacity are given parametrically by

$$
T_L=K[(1-s)/s]^{1/\alpha},\qquad
X_F=yQ/(A_H K^\alpha s),\qquad K_F=K.
$$

**Derivation and uniqueness.** Maximizing the payoff times $x^{-h}$ over demand gives $z=(1-\ell)cK^\gamma/Q$. Differentiating in scale at fixed demand gives $q f+(\eta-q)Y=\gamma z$ with $q=D_K\log Q$, hence $\eta=E$.

The elasticity $Y/f$ decreases strictly from infinity to one. Indeed with $l=\log(y/z_D)>0$, $Y=z_D(e^l-e^{jl})$ has strictly decreasing log derivative. Since $f=\int_0^l Y(s)ds$, $f/Y$ increases strictly by integrating $Y(l-t)/Y(l)$ over $0<t<l$. The perpetual case follows directly. Thus $z=f(1-Y/(hf))$ increases from zero to infinity on its positive branch. For each scale the demand maximum is unique by the sign of $Y-h(f-(1-\ell)cK^\gamma/Q)$. Along that maximum $E$ increases strictly since $q$ is nondecreasing, $q<\gamma$ and $0<f/Y<1$. Its limits are $1-1/h$ and $\gamma(1-1/h)$, the latter also when $B>0$ because $q\to\gamma$. By A2 these straddle $\alpha$. The actual elasticity $\eta$ is nonincreasing from at least $\alpha$ to $\alpha$. Thus the optimized coefficient derivative has sign $\eta-E$ and crosses zero exactly once. This replaces a two-dimensional numerical maximization by a monotone inversion.

**Why exercise above the trigger is optimal.** In log demand and log scale, log installed equity is concave. Indeed $\log Q+\log f(\exp(\log a+\log x-\log Q))$ is concave in the two inputs $\log a+\log x,\log Q$, increasing in the first and decreasing in the second since $Y/f>1$. The first input is concave and the second convex. Restrict to the operating domain, a convex set. Subtracting the equity outlay preserves log concavity on the positive-payoff domain because $\log(e^U-e^V)=U+\log(1-e^{V-U})$ is concave, increasing in $U$ and decreasing in $V$, and log outlay is affine. Maximizing this log payoff over log scale preserves concavity by projection of the hypograph.

Consequently the optimized positive payoff has nonincreasing elasticity, at most $h$ above the trigger and positive by monotonicity. There the H generator less discount applied to the payoff, divided by payoff, is $Q_H(e)+vDe\le0$ since $0\le e\le h$. This inequality holds in distributions too, as any singular curvature of the log payoff is negative. Joining to the maximizing power below the trigger gives a majorant with no upward slope jump. Discounted supermartingale verification (or generalized Itô with the negative curvature measure) gives optimality, with equality by first passage from below. This covers scale chosen at observed demand. The fixed-scale version follows by omitting the projection.

## 4. Independent numerical checks and limits

Using the paper primitives, direct evaluation of Section 2 and scalar bisection gave the following values.

| Arrival rate | H scale | Trigger | Capacity |
|---|---|---:|---:|
| 0.03 | either | 0.0004393162 | 0.0001707026 |
| 0.05 | fixed | 0.0055156085 | 0.0070398014 |
| 0.05 | flexible | 0.0172922496 | 0.0288988204 |
| 0.10 | fixed | 0.0092583031 | 0.0157836334 |

At 0.10 the flexible switching value at half the pure-power trigger is 0.0017413669. For Section 3, inserting the cached leader policies into the monotone equation reproduces both follower outputs to within $2.0\times10^{-7}$ relative error across 27 envelope rows with par convention, including all ten unlevered rows.

The follower proof uses a coupon fixed by scale. A fair coupon depends on entry demand and the proof does not carry over directly. The pre-switch strategic problem also has endogenous rival responses and a switching payoff from mutual waiting. Neither the single-firm residual comparison nor the absorbing-regime log concavity proof controls that difference. The leader's allocation, the equilibrium and rent-equalization triggers, leverage effects and mismatch-loss rankings remain numerical. The results above do not establish impossibility of further closed forms.

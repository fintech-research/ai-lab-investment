# Strategic entry, fair financing and belief errors

> *Note on numbering:* Result labels in this historical working note follow the pre-#244 manuscript numbering (Prop 1(i) -> Prop 1, Prop 1(ii) -> Lemma 1(i), Prop 1(iii) -> Prop IA.1, Lemma 1 -> Lemma 1(ii), Prop A.1 -> Prop 3, Prop 3(i)--(ii) -> Prop 4(i)--(ii), Prop 3(iii)--(v) -> Numerical Finding 1, Numerical Finding 1 -> Numerical Finding 2 / Internet Appendix B).

This note continues [the single-firm and follower derivations](analytical_reductions.md). It uses the same primitives, Tullock shares and irreversible entry. Write $v=\sigma^2/2$, $D=x\partial_x$, $b=\beta_L^+$, $n=\beta_L^-$, $h=\beta_H$, $j=\beta_H^-$, $d=\delta/r$, $I=cK^\gamma$. A demand derivative holds the installed policy fixed unless specified. The calculations below use the existing equilibrium and dilemma caches as checks. They do not change the model or the caches.

## 1. Strategic leader

### 1.1 A global best response from low demand

Let $M$ be either firm's selected H continuation payoff when neither firm has entered and $W$ its pre-switch waiting value. Write $L^*$ for the optimized leader payoff including the sunk contribution. Suppose
$$
H_*=\max_{y>0}(L^*(y)-W(y))y^{-b}>0
$$
is attained at $a$. Starting at $x\le a$, **no general stopping time improves on first passage to $a$**. Indeed the incremental value over waiting at any stopping time $\tau$ before the switch $\zeta$ is bounded by
$$
H_* E_x[e^{-r\tau}X_\tau^b 1_{\tau<\zeta}]\le H_*x^b
$$
by optional sampling of the nonnegative killed martingale. Continuity and the first-passage transform give equality at $a$. This applies even if the upper exercise set is disconnected. If the follower payoff at that policy satisfies $F(a)\ge L^*(a)$, its continuation exceeds the leader's by $(F(a)-L^*(a))(x/a)^b$. It cannot gain by leading at any earlier stopping time, by the same bound. This proves the low-demand incentive constraints conditional on global maximization, the stipulated role protocol and correctly solved continuations. A finite scan alone cannot certify the global maximum.

### 1.2 A timing equation using only lower-demand integrals

Fix inference $N$, training $T$, $K=N+T$, coupon $C$, lower exit boundary $s$, and any higher pre-switch follower boundary. Put $q=\delta K+C$, $J=(1-\ell)I$ and let $U$ denote installed leader H equity including strategic dilution. Before follower entry, $Q_L(D)E=-G$ with $G(y)=N^\alpha y-q+\lambda U(y)$. Since $E(s)=DE(s)=0$, integrating $v(D-n)(D-b)E=-G$ gives
$$
(D-b)E(x)=-\frac{x^n}{v}\int_s^x G(y)y^{-n-1}dy.
$$
For $W$ replace $G$ by $\lambda M$ and $s$ by zero. Thus an interior par or unlevered leader optimum satisfies
$$
\boxed{vbJ x^{-n}=\int_s^x G(y)y^{-n-1}dy-
\lambda\int_0^x M(y)y^{-n-1}dy.}
$$
This follows by the envelope theorem at a smooth optimum. All multiples of $x^b$ drop out, even when there is a finite upper matching boundary. Upper-tail information still enters through $s$ and the installed H policy. Below the H follower trigger the first integral is elementary since $U$ is piecewise affine plus two powers. Below the H race trigger the second integral is elementary too. Above the race trigger the relevant continuation is the reoptimized H follower payoff.

One can also remove the H leader's boundary scan. Let $f$ denote the H follower trigger, $R=A_HT^\alpha$, and $e_f$ the leader equity matched there. Starting from zero value and slope at $z<f$, its value at $f$ is
$$
B(z)=\int_z^f\frac{(f/y)^h-(f/y)^j}{v(h-j)}
[q-(r-\mu_H)Ry]\frac{dy}{y}.
$$
This is variation of constants for the H equation. The kernel is positive. Hence $B$ decreases strictly up to $q/[(r-\mu_H)R]$ and increases thereafter to zero if the turning point is below $f$. It diverges positively at zero for $q>0$. For $e_f>0$ there is exactly one solution to $B(z)=e_f$. For zero terminal equity use the interior root if the turning point is below $f$, otherwise exit throughout. The interior solution is nonnegative since it first rises and, beyond the flow sign change, cannot have a negative interior minimum. This establishes uniqueness for this boundary independently of the calibration.

### 1.3 An explicit leader allocation condition

Suppose the follower waits for the switch in a neighborhood of the policy, as at the baseline equilibrium. Vary $N$ **holding $T$ fixed**. The H rival sees exactly the same training stock, so its response is unchanged. Let $A$ be the discounted expected time until leader exit, including time in H. Define
$$
B_L=\frac{x-s(x/s)^n}{r+\lambda-\mu_L}.
$$
This is discounted demand exposure until exit or switching, by subtracting the continuation at first passage to $s$ from the perpetual L integral. Smooth pasting removes exit-time derivatives in equity. Thus $E_N|_C=\alpha N^{\alpha-1}B_L-\delta A$ and $E_C=-A$. For par debt $C=r_c\ell I$, so
$$
\boxed{\phi_L=1-\frac1K
\left[\frac{\alpha B_L}{(\delta+r_c\ell I')A+(1-\ell)I'}\right]^{1/(1-\alpha)}.}
$$
With positive coupon the model's zero H recovery gives $A=[D_{\rm debt}(x)-R_s(x/s)^n]/C$, where $R_s$ is recovery at L exit. With zero coupon use the unit annuity at the same exit policy. The identity is conditional on equilibrium scale and boundaries. It removes the derivative of the follower's capacity from one of the two policy equations. In particular $\phi_L<\phi^*$ iff $\alpha B_L$ exceeds the denominator inside the brackets times $[K(1-\phi^*)]^{1-\alpha}$. This is a test, not a universal sign restriction.

Across all 15 positive-par, envelope-scale rows with infinite L follower boundary, substituting the cached claims gives a maximum absolute training-share discrepancy of $3.57\times10^{-5}$. The formula omits the moving L follower boundary when that boundary is finite.

### 1.4 Symmetric random delay on a regular interval

There is also a local solution to the mixing question in Appendix A. Wherever $F>L^*$ and both players mix with a finite intensity, indifference forces value $L^*$. The opponent's hazard must be
$$
\rho(x)=-\frac{Q_L(D)L^*(x)+\lambda M(x)}{F(x)-L^*(x)}.
$$
This follows by adding $\rho(F-L^*)$ to the continuation equation. It is nonnegative on any smooth region where immediate leadership solves the assigned stopping problem. With these boundary values, killed Itô verification on compact subintervals proves local indifference. Conditional on the demand path and no switch, the probability neither invests by time $t$ inside that interval is $\exp(-2\int_0^t\rho(X_u)du)$. This does not specify play at rent equalization, simultaneous investment, or continuation in the preemption region. A global symmetric equilibrium needs those choices.

## 2. Fair debt

### 2.1 The post-switch follower has a unique optimal pair

Assume $0<\ell<1$ and zero H recovery as in the solver. Let $a(K)=A_H K^\alpha s_F(K)$, $\eta=\alpha(2-s_F)$, $z_D=j/(j-1)$, and use the normalized demand $y=a(K)x/Q$ with $Q=dK+C/r$. For $y>z_D$ define
$$
w=(y/z_D)^j,\quad f=y-1+(1-z_D)w,\quad Y=y-z_Dw,\quad
R=\ell/(1-w),\quad A=-jRw/[(1-w)(1-\ell)].
$$
Fair pricing gives **exactly** $C=rRI$, $Q=dK+RI$ and $x=yQ/a(K)$. Write $U=(1-\ell)I/Q$. The entry payoff is $Q(f-U)$. In these coordinates there is no inner coupon iteration.

At fixed scale $\partial_{\log y}\log Q=-AU$. Differentiating the option coefficient $Q(f-U)x^{-h}$ gives
$$
Y-AUf=h(f-U)(1-AU).
$$
Consequently, putting $Z=f-Y/h$ and $B=1+A(1-1/h)f$, the relevant solution is
$$
\boxed{U=\frac{2Z}{B+\sqrt{B^2-4AZ}},\qquad
K=\left(\frac{dU}{c(1-\ell-RU)}\right)^{1/(\gamma-1)}.}
$$
At fixed $y$ the scale elasticity of $Q$ is $q=1+(\gamma-1)RU/(1-\ell)$. The remaining condition is
$$
\eta(K)=q-\gamma/h+(\gamma-q)\frac{f}{h(f-U)}.
$$
Thus for a given rival only one scalar inversion remains. Equivalently call the right side $e$, set $s_F=2-e/\alpha$ and recover $T_L=K[(1-s_F)/s_F]^{1/\alpha}$, $X_F=yQ/a(K)$ and the spread $r(R/\ell-1)$. Retain $0<s_F\le1$, $0<U<f$, $RU<1-\ell$ and $AU<1$.

**Proof of branch and global uniqueness.** Maximize over all $K,y$ with positive payoff first. For fixed $K,x$ a higher coupon strictly reduces operating equity while alive, so a maximizer selects the smallest feasible coupon. At fixed $K$, $yQ$ diverges at both ends and has a unique minimum because $AU=(-j)wRI/[(1-w)Q]$ decreases strictly from infinity to zero. The minimum cannot maximize the coefficient since its log-demand-coordinate payoff derivative there is $Q(Y-f)>0$ with $Y-f=1-w$. Hence $AU<1$. The timing equation implies $h(f-U)>f$, so $U<(1-1/h)f$. The quadratic $AU^2-BU+Z$ is negative at $(1-1/h)f$ since $Y>f$. The admissible root must be the smaller one and requires $Z>0$.

Existence follows from the upper bound $Q f<a(K)x$ and $x>z_D(dK+\ell I)/a(K)$. The coefficient is bounded by a constant times $a(K)^h(dK+\ell I)^{1-h}$, tending to zero at both scale extremes by A2. On compact scale intervals it tends uniformly to zero at both demand-coordinate extremes. Positive values are attainable at large finite $y$.

For uniqueness take $k=\log K$, $t=\log y$, $P=\log Q$, $G=\log f$, $J=\log[(1-\ell)I]$. The log coefficient is
$$
\log(e^{P+G}-e^J)-hP-ht+h\log a.
$$
The first term is concave in its displayed inputs on $P+G>J$ by the log-difference identity. At a stationary point the total coefficient on $P$ in its supporting plane is $f/(f-U)-h<0$. The coefficient on $G$ is positive. Now $P$ is convex in $(k,t)$ by log-sum-exp and convexity of $-\log(1-w)$, $G$ is strictly concave in $t$ by the decreasing elasticity proved in the earlier note, $J$ is affine, and $\log a$ is concave in $k$. The supporting plane therefore bounds the entire objective above by a strictly concave function tangent at the candidate. Strictness in $k$ follows from the two distinct powers in $Q$. Its gradient vanishes there, proving global uniqueness even if the original positive-payoff domain is not convex. This proves uniqueness of the trigger-coefficient optimum. It does not assume that every stationary point on the high-coupon branch is feasible.

**Immediate exercise above the trigger.** There is a way to verify the entire stopping set without differentiating the optimized payoff. Keep the actual H pricing and default exponent $j$ fixed. Replace only the exponent on demand in the coefficient maximization by $\beta\in(\theta,h]$, where $\theta=\gamma/(\gamma-\alpha)$. Throughout this interval A2 holds with $\beta$ in place of $h$. All the existence and uniqueness arguments just given still apply. Write $x_\beta$ for the unique maximizing demand and $B_\beta$ for the maximum coefficient.

The maximizer varies continuously by uniqueness and the uniform bounds on compact exponent intervals in the existence proof. Comparing the two maximizing inequalities for different exponents shows $x_\beta$ increases weakly as $\beta$ falls. In fact $x_\beta\to\infty$ as $\beta\downarrow\theta$. Otherwise along a bounded sequence scale stays bounded above since $x>z_D(dK+\ell I)/a(K)$, and bounded away from zero since the coefficient is bounded below by a fixed positive candidate and $a(K)\to0$. The normalized demand then stays in a compact interior interval and the payoff stays positive. A limiting pair would attain the global maximum at $\theta$ and obey the same first-order conditions. But there
$$
\alpha\le\eta=q-\gamma/\theta+(\gamma-q)f/[\theta(f-U)]
<\gamma(1-1/\theta)=\alpha,
$$
an impossibility. Here $q<\gamma$ and $\theta(f-U)>f$ follow as before.

Every $x\ge X_F=x_h$ is therefore touched by some power $B_\beta x^\beta$ dominating the entry payoff everywhere. Since $Q_H(\beta)\le0$, the discounted power is a nonnegative supermartingale. No stopping time can improve on exercise at its point of contact. Below $X_F$ the $h$-power bound is attained by first passage, with strict dominance over immediate entry by uniqueness. Thus the upper exercise set follows analytically also for fair debt when the follower can choose scale at exercise.

**Check.** Plugging the 17 cached fair-debt leader training stocks into the scalar equation reproduces $X_F$ and $K_F$ within $1.36\times10^{-7}$ relative error and the annual spread within $8.7\times10^{-11}$ absolute error. These are checks conditional on the leaders, not new leader equilibria.

### 2.2 The fair leader before switching

Use $\mathcal D(x,N,T,C)$ for debt value, including recovery and endogenous exit. On a regular smallest-root branch with $\mathcal D_C>0$, eliminate the coupon derivative by imposing $\mathcal D=\ell I$. For the timing equation in Section 1.2 add $v x^{-n} A D\mathcal D/\mathcal D_C$ to its **left** side, since $DC=-D\mathcal D/\mathcal D_C$ and $E_C=-A$. Here $D\mathcal D$ holds coupon fixed. For Section 1.3 replace the denominator inside the brackets by
$$
\delta A+(1-\ell)I'+A(\ell I'-\mathcal D_N)/\mathcal D_C .
$$
Both partials include movements of the recovery and default boundaries. This is why replacing the par rate by the observed fair spread in the par FOC is incorrect. At a debt-capacity fold or a recovery kink this differentiable reduction need not apply. The strategic training condition and coupled pre-switch pricing remain implicit.

## 3. Dario's dilemma

### 3.1 Exact rankings for the allocation channel

Write $p=1/(1-\alpha)$, $t=\lambda_{\rm true}A_H$, $z=\lambda_{\rm belief}A_H$. At common entry demand and capacity, the belief chooses $\phi=z^p/(1+z^p)$, so the only belief-dependent revenue factor and its slope are
$$
G_t(z)=\frac{1+t z^{p-1}}{(1+z^p)^\alpha},\qquad
G'_t(z)=(p-1)(t-z)\frac{z^{p-2}}{(1+z^p)^{1+\alpha}}.
$$
The following are global comparisons for any finite matched pair with positive arrival rates, in the single-firm going-concern problem.

* **Equal level errors.** If $\alpha\le1/2$, the pessimist loses strictly more. The weight multiplying $t-z$ decreases strictly, so integrating equal distances on each side proves the claim.
* **Equal errors in expected years.** Under the same condition the optimist loses strictly more. Substitute $z\mapsto1/z$, $t\mapsto1/t$ and use $G_t(z)=tG_{1/t}(1/z)$. This reverses the sides.
* **Equal log errors.** For any $0<\alpha<1$, the pessimist loses more exactly when $\lambda_{\rm true}>r-\mu_H$. At equality the losses agree. Indeed at distance $s>0$ the ratio of the optimistic to pessimistic marginal loss magnitudes in log coordinates is
$$
\left[\frac{e^{ps}+t^p}{1+t^p e^{ps}}\right]^{1+\alpha}.
$$
Its sign relative to one is independent of $s$, which proves the integrated result.

These rankings survive optimizing scale under the truth separately for each imposed allocation at the same demand, since the optimized payoff increases in its revenue coefficient. They do not automatically apply to policies that also choose timing and scale under the mistaken belief, or to the paper's averaged decomposition. At true rate 0.05 the allocation-only log ranking actually favors the pessimist, illustrating the distinction.

### 3.2 Total loss with endogenous timing and scale

For any finite mistaken entry level $x_i\ge x_0$, including immediate entry at its reoptimized scale, put
$$
H_i=\frac{x_i K_i^\alpha G_t(z_i)/(r-\mu_L+\lambda_{\rm true})-\Theta(K_i)-S(x_i)}{x_i^b}.
$$
Set $H_i=0$ for waiting forever in L. All $S,b$ here use the truth. Then
$$
\mathcal L_i=\frac{H_0-H_i}{H_0+S(x_0)x_0^{-b}},
$$
where subscript zero denotes the correct policy. This follows by subtracting the common switching claim. In particular **all pairwise loss ratios are independent of reference demand while it stays below all relevant triggers**, provided the denominator loss is nonzero. This holds also for mistaken leaders facing a common waiting continuation and fixed policy choices in that range, replacing the payoff and switching claim by their strategic versions. Immediate investment can break invariance.

For an interior smooth policy write $u=\log(\lambda_{\rm belief}/\lambda_{\rm true})$, $a(u)$ for its vector of decisions and $H(a)$ for the true premium coefficient. Let $B=H_0+S(x_0)x_0^{-b}$. At the true optimum $H_a=0$. Hence
$$
\mathcal L(u)=A_2 u^2+A_3u^3+O(u^4),\qquad
A_2=-H_{aa}[a',a']/(2B),\quad
A_3=-\{H_{aaa}[a',a',a']+3H_{aa}[a',a'']\}/(6B).
$$
All derivatives are at zero, assuming four smooth derivatives and no regime change. To obtain them without reoptimizing nearby policies, write the scalar entry equation of the earlier note as $R(t,u)=0$ in its scale coordinate $t$ (local to this equation). Then
$$
t'=-R_u/R_t,\qquad t''=-(R_{uu}+2R_{ut}t'+R_{tt}t'^2)/R_t.
$$
The strict residual crossing ensures $R_t\ne0$ there. Substitute the explicit demand, capacity and allocation curves.

For symmetric relative errors $s$ in rates, log rates or expected years, respectively, the optimistic loss minus the pessimistic loss has leading cubic coefficient
$$
2(A_3-A_2),\qquad 2A_3,\qquad 2(A_3+A_2).
$$
This follows by using $\log(1\pm s)$, $\pm s$ and $-\log(1\mp s)$. In particular $-A_2<A_3<0$ means pessimism is locally worse in levels and logs while optimism is worse in years. A zero coefficient needs higher orders.

For the precommitted model at half the true trigger, numerical evaluation of the even and odd differences at log steps $10^{-4}$ and $10^{-6}$ gave the following estimates. These are numerical signs, not interval-certified bounds.

| True rate | $A_2$ | $A_3$ | More costly nearby in levels / logs / years |
|---:|---:|---:|---|
| 0.05 | 0.227696 | −0.725435 | pessimism / pessimism / pessimism |
| 0.10 | 0.045750 | −0.040566 | pessimism / pessimism / optimism |
| 0.20 | 0.021501 | 0.011869 | pessimism / optimism / optimism |

For finite errors the exact premium formula and scalar trigger from the earlier note give baseline losses of 32.4645%, 1.3205%, 13.2521%, 4.3334% and 1.0250% at beliefs 0.02, 0.18, 0.50, $0.10/1.8$ and $0.10/(2-1/1.8)$, respectively. The 0.02 firm enters immediately at the reference demand. These calculations use the full policy, independently of the cubic approximation.

### 3.3 Exact role-switch penalty

When a mistaken follower takes the lead and obtains the same true value as the mistaken leader, write $V_F,V_L$ for correctly informed initial values and $p=1-V_L/V_F$. Then
$$
\mathcal L_F=p+(1-p)\mathcal L_L,\qquad
p=\frac{[F(X_L)-L^*(X_L)](x_0/X_L)^b}{V_F}.
$$
The second equality uses the common waiting claim and assigned roles. In the unlevered cache $p=0.0346498$ for all seven role reversals. Thus even a switch into the informed leader's exact policy would forfeit 3.465% of the informed follower's value. A follower who retains its role and waits for the switch under both beliefs loses zero if the continuation policies coincide. These identities leave the locations of the role changes to the strategic comparison.

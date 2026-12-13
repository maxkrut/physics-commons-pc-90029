# PC-90029 · Uniform growth bound via a positive kernel

[Maksim Krutikov](https://orcid.org/0009-0004-2011-6630) · Independent researcher · ORCID 0009-0004-2011-6630 · [maxkrut](https://github.com/maxkrut)

**Claim.** For [revision 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/405), every growing eigenmode has $\sigma<17/100$. Consequently $\Gamma_*\le 17/100$. We retain the proposer’s lower endpoint $L_0=0.07349546544$ without rechecking its separate certificate. The resulting width is $0.09650453456$ and the reduction is exactly $1/\sqrt{12}-17/100>0.11867$. The target width is $0.001$.

## 1. Energy inequality

Use $c=a+ib$ with $b>0$, $D=U-c$, $U=\tanh z$, $k\in[3/20,4/5]$ and $\sigma=kb$. A smooth branch of $\sqrt D$ exists on the interval. Substituting $w=\sqrt D F$ in the given differential equation gives

$$
(DF')'-k^2DF-\tfrac12 U''F+\frac{N_q^2-U'^2/4}{D}F=0.
$$

Multiply by $\overline F$ and integrate by parts with zero boundary data. Taking the imaginary part and dividing by $b$ gives the starting identity of the proposal. Extend $F$ by zero to the line, so $F\in H^1(\mathbb R)$, and write

$$
0<E(F)=\int_{\mathbb R}(|F'|^2+k^2|F|^2)
=\int_{-12}^{12} \frac{U'^2/4-N_q^2}{|D|^2}|F|^2
\le I=\int_{\mathbb R} V|F|^2,
$$

$$
G(z)=\tfrac14(\operatorname{sech}^4z-\operatorname{sech}^2(4z)),
\qquad V(z)=\frac{k^2 G(z)}{\sigma^2+k^2(\tanh z-a)^2}.
$$

Indeed $q\ge1/2$ and $\cosh(4z)\ge\cosh^2 z$. Thus $V$ is nonnegative, bounded and integrable. The two moment conditions are unnecessary for this upper estimate.

## 2. A necessary row bound

Use the whole-line Green function $R(x,y)=e^{-k|x-y|}/(2k)$ for $-\partial_x^2+k^2$. The derivative jumps by $-1$ at $y$. Let $H(x)=\int R(x,y)V(y)F(y)\,dy$. This is in $H^1$ since $R$ and its first derivative as convolution kernels are integrable and $VF\in L^2$. Its weak equation gives

$$
I^2\le E(F)E(H),\qquad
E(H)\le\iint R(x,y)V(x)V(y)|F(x)F(y)|\,dx\,dy \le M I,
$$

where $M=\sup_x\int R(x,y)V(y)\,dy$. The first inequality is energy Cauchy–Schwarz. The last uses symmetry and $2|uv|\le |u|^2+|v|^2$. Since $0<E(F)\le I$, we must have $M\ge1$. No sign assumption on the actual eigenmode enters.

## 3. Pairing and exact masses

By reflection it suffices to bound the majorant for $a\ge0$. If $a>1$, replacing it by 1 increases the kernel pointwise. For $y\ge0$ put $t=\tanh y$. The larger of the two weights from $y,-y$ is the one at $+y$. Write $u=e^{-k|x-y|}$ and $v=e^{-k|x+y|}$. Then $u+v\le 1+uv\le 1+e^{-2ky}\le 1+e^{-2kt}$. Set $B_\pm=(k/2)/(\sigma^2+k^2(t\mp a)^2)$. Decomposing $uB_+ + vB_-$ as $u(B_+-B_-)+(u+v)B_-$ and using $B_+\ge B_-\ge0$ gives

$$
uB_+ +vB_- \le B_+ +e^{-2kt}B_-.
$$

The pushforward of $G(y)\,dy$ on the positive half-line has cumulative mass

$$
A(t)=\frac{t-t^3/3}{4}-\frac{t(1+t^2)}{4(1+6t^2+t^4)},\qquad 0\le t\le1,
$$

by integrating the two terms separately and using $\tanh(4y)=4t(1+t^2)/(1+6t^2+t^4)$. Here $A(0)=0$ and $A(1)=5/48$. Thus for $\sigma\ge s=17/100$ we need

$$
1\le M\le\int_0^1\left[
\frac{k/2}{s^2+k^2(t-a)^2}+
\frac{k/2}{s^2+k^2(t+a)^2}\,\frac{1}{1+2kt+2k^2t^2}
\right]\,dA(t).
$$

We used $e^r\ge1+r+r^2/2$ for $r\ge0$.

## 4. Finite, outward-rounded certificate

Use $N=240$, $S=10^{12}$. For $i,j=0,\ldots,N-1$ and $p=3N/20,\ldots,4N/5-1$, let $t,a,k$ belong respectively to the **closed** cells with left endpoints $i/N,j/N,p/N$ and width $1/N$. On such a box, $N|t-a|\ge d=\max(0,|i-j|-1)$ and $N(t+a)\ge h=i+j$. Define the following integers with upward rounding.

$$
W_i=\left\lceil S(A((i+1)/N)-A(i/N))\right\rceil,\quad
B_{p,d}=\left\lceil S\frac{(p+1)/(2N)}{s^2+(pd/N^2)^2}\right\rceil,
$$

$$
D_{p,i}=\left\lceil \frac{S}{1+2pi/N^2+2p^2i^2/N^4}\right\rceil .
$$

Here $pi$ denotes the product $p\cdot i$. Upper-bound the numerator using the right endpoint of the $k$ cell, and every nonnegative denominator contribution using left endpoints or the distance bounds. Endpoint overlap has zero mass. An upper bound for the integral throughout a parameter box is

$$
S^{-3}\sum_{i=0}^{N-1}W_i\big(S B_{p,d}+D_{p,i}B_{p,h}\big).
$$

[verify.py](../verify.py) evaluates every one of the 37,440 sums with integers and rational masses. The largest numerator, at $(p,j)=(191,112)$, is

~~~
978322831148291825440283963028732854
~~~

It is strictly smaller than $S^3=10^{36}$, contradicting $M\ge1$. This excludes every growing branch in the indicated range without sampling eigenvalues, assuming an optimizer exists or discretizing the differential operator.

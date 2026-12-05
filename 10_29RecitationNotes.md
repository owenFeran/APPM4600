p2(x)= 1\*(x-1/2)(x-1)/1/2 + e^1/2 \*(x)(x-1)/-1/4 + e\*(x)(x-1/2)/(1/2) error: e/6 max\_x\\in\[0,1] |(x)||(x-1/2)||(x-1)|

can separate each term in product to max with different x. thus error bounded by e/6 \* 1 \* 1/2 \* 1





hermite error exactly the same, product term at end is just multiplyin centering terms, hermite uses each center twice, so squaring it



**Cubic Spline:**



3rd degree polynomial on two points



single interval spline err <= max\_aeta \\in \[a,b] f^(4) (aeta)/4! \* prod\_i\_{0}^{2} (x-x\_i)^2



notice centering terms are squared because we need 4th degree but only have two points, so just square each respective centering term



entire spline domain,

sum individual errors for each interval, or larger bound is multiply maximum error in interval, multiply by number of intervals



|f-p\_3| = sum\_{j=0}^{n-1} ||f^(4)||\_{inf}/4! h\_{max}^4

&#x09;= n\*||f^(4)||\_{inf}/4! h\_{max}^4










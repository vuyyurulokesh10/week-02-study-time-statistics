# Calculation Steps

For study hours x = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]:

- Mean = sum(x) / 8 = 22.5 / 8 = 2.8125
- Median = average of the 4th and 5th sorted values = (2.5 + 3.0) / 2 = 2.7500
- Population variance = sum((x - mean)^2) / 8 = 1.5586
- Sample variance = sum((x - mean)^2) / 7 = 1.7812
- Population standard deviation = sqrt(1.5586) = 1.2484
- Sample standard deviation = sqrt(1.7812) = 1.3346

For paired quiz marks y = [42, 48, 55, 62, 68, 74, 81, 88]:
- Dot product = sum(x_i * y_i) = 1606.0
- Population covariance = 18.6406
- Pearson correlation = 0.9950

Outlier experiment: change the final study-hour value from 5 to 25.
- Original mean = 2.8125; outlier mean = 5.3125
- Original median = 2.7500; outlier median = 2.7500
- Original population variance = 1.5586; outlier population variance = 56.2461

The constant vector [5, 5, 5, 5, 5, 5, 5, 5] has standard deviation 0.
Pearson correlation is undefined because the denominator includes the product
of standard deviations, which is zero.

Small vector example:
- a = [1, 2, 3], b = [4, 5, 6]
- a · b = (1×4) + (2×5) + (3×6) = 32

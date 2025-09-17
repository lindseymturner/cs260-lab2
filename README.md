[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/WhPkt0Rf)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=20427021&assignment_repo_type=AssignmentRepo)
## CS260 Lab 2: Modeling Climate Change

Name 1: Lindsey Turner

Name 2: Kripa Lamichhane

Number of Late Days Using for this lab: 0

---

### Analysis

Part 2: Describe the patterns you see in the residuals. Based on these patterns, which model do you think is a better fit for this data?

The residuals for the linear model (Model 1) show a curved pattern, with mostly negative residuals early on, positive values in the middle years, and negative again near the end. This indicates that Model 1 is underfitting the data and is not capturing the overall trend.
The residuals for the quadratic model (Model 2) are more randomly scattered around zero with no clear pattern, which suggests the model fits the data more accurately.
This is supported by the total absolute residuals: Model 1 had a sum of 15.12 while Model 2 had a smaller sum of 12.77. Therefore, Model 2 is the better fit for this dataset.


Part 3: Describe what you observe. Based on these visualizations, which model do you think is a better fit? How would you advise governments who are trying to make policy decisions based on this type of model fitting process?

The linear model (y = 190.5 − 0.0922x) fits the overall downward trend in September sea ice extent from 1979–2020. It aligns well with both the earlier training points (pink, 1979–2012) and the actual observed points from 2013–2020 (green).

The quadratic model (y = -15150.2 + 15.2834x − 0.003852578x²) fits the earlier data but curves down too steeply, falling well below the actual green points. This shows it overfits the older data and fails to generalize to the more recent observations.

Therefore, the linear model is the better fit because it accurately captures both past and recent data.

Policy Implications:

Governments making policy decisions based on these models should:

- Prefer simpler models (like the linear one) that are consistent with current observed trends.

- Be cautious with overly complex models (like the quadratic here) that look accurate on older data but fail on newer data.

- Continuously validate models with the most recent data before using them for projections or policy decisions.


Part 4: Describe the pattern you observe (in the polynomial models). Based on these preliminary visualizations, which model would you choose and why?
As the polynomial degree increases, the models fit the training data more closely. The degree 1 model underfits and misses the curvature. Degrees 3, 5, and 6 fit the main pattern well, capturing the rise and fall of the data without adding too many unnecessary oscillations. The degree 9 model fits nearly every point exactly but shows sharp, unrealistic wiggles, which indicates overfitting. We would choose the degree 6 model.

Looking at the elbow plot, which degree would you choose? Explain your answer.

In the elbow plot of RSS vs polynomial degree, the residual sum of squares drops steeply between degrees 0 and 3, then plateaus after degree 3. This means increasing complexity beyond degree 3 does not meaningfully reduce error.

Based on this, we would choose degree 3 as the best model: it balances accuracy with simplicity and avoids overfitting while still capturing the key trend in the data.


MORE: we tried sorting x values because we didn't know if that's what was asked. If we didn't sort then we would have made scatterplot of those values as they look bad in graph. 

---

### Lab Questionnaire

(None of your answers below will affect your grade; this is to help refine lab
assignments in the future)

1. Approximately, how many hours did you take to complete this lab? (provide
  your answer as a single integer on the line below)
- 5 hours

2. How difficult did you find this lab? (1-5, with 5 being very difficult and 1
  being very easy)
- 3

3. Describe the biggest challenge you faced on this lab: 
 
- we forgot to clear plots every single time.

---

### Coefficients for Part 4

~~~
deg_0_coef = [1.13010595]

deg_1_coef = [2.4464070947147207, -2.816353589568698]

deg_2_coef = [2.522610178119313, -3.27003073191282, 0.4743087284609393]

deg_3_coef = [1.2231425230496584, 10.649616212253513, -34.083679747347574, 23.590230897814727]

deg_4_coef = [0.8075214798200756, 17.32934850900337, -62.32907523274797, 66.75220156315058, -21.61184507602993]

deg_5_coef = [1.1537400009153576, 9.784042834672174, -14.963934203443742, -54.05134690879839, 111.9406595086277, -53.20467363235635]

deg_6_coef = [1.6031281515537332, -2.212955964351817, 87.09165569133722, -440.6384252637192, 832.5418657076268, -698.5859135919, 221.439066525518]

deg_7_coef = [1.0048620515132924, 17.4112052205856, -133.45588391947206, 713.2351017847259, -2320.831952624806, 3938.208550304347, -3249.3507974432723, 1036.2869129041017]

deg_8_coef = [0.8889729225247591, 21.927863684690806, -196.3956341264095, 1135.1023058754872, -3863.15628401735, 7177.078002707203, -7143.712758937181, 3524.932857125692, -654.5246542101304]

deg_9_coef = [6.455577860121968, -214.55025432038786, 3518.6484115354933, -28016.264919570815, 126197.74461140906, -343436.25785927917, 574211.0815161027, -575789.2765246094, 317309.99905972165, -73803.67907566673]

deg_10_coef = [5.571266255808752, -173.07147738443035, 2771.613686468927, -21023.423222254118, 87668.04317051847, -210606.67961073387, 280101.8712329003, -158297.13764038868, -49517.323077016044, 107648.64893355407, -38599.19918692205]
~~~


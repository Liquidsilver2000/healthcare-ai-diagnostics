# Methodology

5,000 unitless measurement vectors at default scale. A and D share variation. An abstract condition is sampled from a logistic probability with Bernoulli noise. No missing values are simulated.

Stratified splitting assigns 60% to training, 20% to sigmoid calibration and 20% to final reporting. Only A–F enter the training-only standardizer and classifier.

Fit logistic regression, calibrate decision scores on separate observations, then freeze the test probabilities. Compare with the constant training prevalence estimate. Changing the decision threshold or assumed prevalence reuses these scores.

Sensitivity is TP/(TP+FN), specificity is TN/(TN+FP), and PPV is TP/(TP+FP). Expected counts distribute 1,000 hypothetical observations by assumed prevalence, then apply observed test sensitivity and specificity.

When the condition is uncommon, false positives can outnumber true positives even at the same sensitivity and specificity.

Rates assume stable class-conditional measurements as prevalence changes. Empty denominators are undefined (NaN). The artificial condition has no clinical interpretation.

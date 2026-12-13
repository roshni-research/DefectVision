# DefectVision --- Evaluation Report

## 1. Evaluation scope

DefectVision classifies NEU-DET steel surface images into six
categories: crazing, inclusion, patches, pitted_surface,
rolled-in_scale, and scratches.

The results below are the recorded project results. The official
validation set and the internal holdout set are distinct evaluations and
should not be conflated.

## 2. Dataset splits

  Split                            Images   Per-class count
  ------------------------------ -------- -----------------
  Official training split           1,440               240
  Official validation split           360                60
  Internal training subset          1,008               168
  Internal validation subset          216                36
  Internal holdout test subset        216                36

The internal 70/15/15 split was made from the original 1,440-image
training portion and stratified by class. It is an internal holdout from
the same source dataset, not an external industrial test set.

An exact-duplicate audit across the original official train and
validation splits found no exact duplicates. A perceptual-hash audit
found no pairs at distance 4 or below, one pair at distance 8 or below,
and three pairs at distance 12 or below. This audit does not establish
that the separate internal holdout split is free of near-duplicates;
that split should be audited independently before making strong
generalization claims.

## 3. Model comparison

  Model        Evaluation split                      Accuracy   Macro F1
  ------------ ----------------------------------- ---------- ----------
  Custom CNN   Official validation                     76.94%     75.25%
  ResNet50     Official validation                    100.00%    100.00%
  ResNet50     Internal holdout test, 216 images      100.00%    100.00%

The ResNet50 official validation result was used during model selection,
so it is not an unbiased final test estimate. The 216-image internal
holdout result is the more useful internal test estimate, but it still
comes from the same dataset source and requires independent reproduction
and leakage checks.

## 4. Custom CNN class-level results

  Class                 Precision   Recall           F1
  ------------------- ----------- -------- ------------
  crazing                  1.0000   0.9000       0.9474
  inclusion                0.5342   0.6500       0.5865
  patches                  0.8955   1.0000       0.9449
  pitted_surface           0.7463   0.8333       0.7874
  rolled-in_scale          0.8169   0.9667       0.8855
  scratches                0.5714   0.2667       0.3636
  **Macro average**           ---      ---   **0.7525**

The baseline struggled particularly with scratches and inclusion,
motivating the use of transfer learning.

## 5. ResNet50 holdout result

Recorded internal holdout result:

-   Correct predictions: 216 / 216
-   Accuracy: 1.0000
-   Test loss: 0.0029
-   Support: 36 images per class
-   Per-class precision, recall, and F1: 1.0000 for all six classes

These unusually strong results should be verified by independently
rerunning the split and evaluation. Do not describe this as proof of
perfect real-world accuracy.

## 6. Application smoke test

The Streamlit app was manually tested with one original training image
per class. All six displayed predictions matched the expected class
names, with the following displayed confidence values:

  Expected class    Displayed prediction     Displayed confidence
  ----------------- ---------------------- ----------------------
  crazing           crazing                                99.94%
  inclusion         inclusion                              99.97%
  patches           patches                               100.00%
  pitted_surface    pitted_surface                         99.81%
  rolled-in_scale   rolled-in_scale                        99.92%
  scratches         scratches                              99.93%

Because these images were selected from the training dataset, this is a
functional smoke test only. It must not be presented as an independent
test-set accuracy result. Confidence is the model's softmax score, not a
guarantee that a prediction is correct.

## 7. Explainability

The app produces Grad-CAM heatmaps using the final convolutional stage
of ResNet50. Grad-CAM is intended to provide a qualitative view of
regions associated with a class score. It does not prove that the model
relies only on defect-relevant evidence. Review heatmaps for multiple
correct and incorrect cases and include examples in the repository only
after visual inspection.

## 8. Required follow-up validation

Before claiming broader generalization:

1.  Run a near-duplicate audit across the exact internal train,
    validation, and holdout partitions.
2.  Reproduce the 216-image holdout result from a clean runtime and
    saved split indices.
3.  Evaluate on a genuinely external dataset or newly collected images.
4.  Report a confusion matrix and per-class metrics for the final
    holdout.
5.  Measure calibration and test low-confidence/ambiguous examples.
6.  Evaluate robustness to lighting, camera, scale, blur, and surface
    variation.

## 9. Honest conclusion

On the recorded NEU-DET experiments, ResNet50 substantially outperformed
the custom CNN and achieved perfect scores on the reported internal
holdout. The Streamlit prototype also completed a six-class functional
smoke test. However, the evidence is limited to one benchmark dataset
and does not establish production readiness or generalization to unseen
factories, cameras, or operating conditions.

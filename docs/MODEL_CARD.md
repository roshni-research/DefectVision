# DefectVision --- Model Card

## Model identity

-   **Project:** DefectVision
-   **Task:** Six-class steel surface defect image classification
-   **Architecture:** ResNet50
-   **Initialization:** ImageNet-pretrained weights
-   **Fine-tuning:** Final ResNet block and classification head
-   **Input:** Steel surface image, resized and normalized for model
    inference
-   **Output:** Six class scores/probabilities

## Intended use

This model is intended for educational, research, and portfolio
demonstration of transfer learning and visual inspection workflows on
NEU-DET-like images.

## Out-of-scope use

Do not use this prototype as the sole basis for production quality
control, safety decisions, financial decisions, or rejection of
manufactured goods. It has not been validated on a representative
deployment population or under industrial operating conditions.

## Classes

-   crazing
-   inclusion
-   patches
-   pitted_surface
-   rolled-in_scale
-   scratches

## Performance summary

Recorded results include 100% accuracy on the 360-image official
validation split and 100% accuracy on a 216-image stratified internal
holdout from the original training split. These unusually high results
require independent reproduction and additional leakage/near-duplicate
checks. They do not imply 100% accuracy in real-world use.

## Known limitations

-   Training and evaluation evidence is limited to NEU-DET.
-   External factory, camera, lighting, and material conditions are
    untested.
-   Softmax confidence is not calibrated certainty.
-   Grad-CAM is qualitative and may highlight correlated or irrelevant
    features.
-   A six-image app smoke test used training images and is not an
    independent evaluation.

## Human oversight

A qualified inspector should review predictions. The app should be
treated as a demonstration and decision-support prototype only.

## Ethical and operational considerations

False negatives may miss defects; false positives may cause unnecessary
reinspection or rejection. Any real deployment would require
representative data, documented acceptance criteria, monitoring, human
review, and a formal validation process.

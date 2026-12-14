# DefectVision

### AI-Powered Industrial Surface Defect Classification

DefectVision is a computer-vision research prototype that classifies
steel-surface images into six defect categories using a fine-tuned
ResNet50 model. The application provides class probabilities and a
Grad-CAM visualization to help users inspect image regions that
influenced a prediction.

> **Research prototype notice:** This project was developed and
> evaluated using the NEU-DET dataset. It is not validated for
> production inspection, safety-critical decisions, or use on arbitrary
> industrial camera feeds. Predictions should be reviewed by a qualified
> inspector.

## Features

-   Six-class steel surface defect classification:
    -   `crazing`
    -   `inclusion`
    -   `patches`
    -   `pitted_surface`
    -   `rolled-in_scale`
    -   `scratches`
-   Transfer learning with an ImageNet-pretrained ResNet50.
-   Fine-tuning of the final ResNet block and classification head.
-   Top-three class probabilities in the Streamlit interface.
-   Grad-CAM visualization for qualitative model inspection.
-   Training/evaluation artifacts and a documented holdout evaluation.

## Demo

Run the application locally:

``` bash
python -m streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

Upload an original steel-surface image (`.jpg` or `.png`) to view the
predicted class, confidence, top-three probabilities, and Grad-CAM
heatmap.

## Dataset

This project uses the **NEU Surface Defect Database (NEU-DET)**,
obtained from the Kaggle dataset page:

https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database

The working dataset contains six classes. The official training split
contains 1,440 images (240 per class), and the official validation split
contains 360 images (60 per class).

Dataset files are not included in this repository. Obtain the dataset
from its original source and follow the dataset provider's terms. Do not
assume that the dataset's redistribution rights are the same as this
project's source-code license.

## Model and training

The primary model is ResNet50 with an ImageNet-pretrained backbone.
Training was performed in Google Colab using a Tesla T4 GPU. The
workflow first trained the classification head and then fine-tuned the
final ResNet block and head.

A custom CNN was also trained as a baseline.

### Recorded results

  ---------------------------------------------------------------------
  Model / evaluation                  Accuracy                 Macro F1
  ------------------- ------------------------ ------------------------
  Custom CNN ---                        76.94%                   75.25%
  official validation                          
  split                                        

  ResNet50 ---                         100.00%                  100.00%
  official validation                          
  split                                        

  ResNet50 ---                         100.00%                  100.00%
  internal stratified                          
  holdout test (216                            
  images)                                      
  ---------------------------------------------------------------------

The internal holdout was created by splitting the original 1,440-image
training portion into 70% training (1,008 images), 15% internal
validation (216 images), and 15% holdout test (216 images), stratified
by class. The holdout test contained 36 images per class.

**Interpretation:** These are results on the NEU-DET dataset, not on an
independently collected industrial dataset. The perfect scores should be
treated cautiously and independently reproduced. They do not establish
real-world generalization, calibration, or production readiness. The
six-image manual app check used images from the training dataset and is
only a functional smoke test, not an independent accuracy evaluation.

See [`docs/EVALUATION.md`](docs/EVALUATION.md) for evaluation details
and [`docs/MODEL_CARD.md`](docs/MODEL_CARD.md) for intended use and
limitations.

## Project structure

The following is the recommended repository layout. Keep your existing
trained model and application files; adjust paths only if your actual
filenames differ.

``` text
DefectVision/
├── app.py
├── resnet50_best.pth
├── requirements.txt
├── README.md
├── .gitignore
├── artifacts/
│   ├── holdout_results.json
│   ├── gradcam_visualizations.png
│   └── training history / other evaluation artifacts
└── docs/
    ├── EVALUATION.md
    └── MODEL_CARD.md
```

Do not commit the full dataset, temporary archives, Python virtual
environments, or large duplicate checkpoints. Consider Git LFS or a
release asset if you later decide to publish model weights; first check
the hosting limits and the dataset/model terms.

## Installation

The application has been launched successfully on Windows in the project
environment. The recorded local package versions include Python 3.14,
PyTorch 2.15.0, Torchvision 0.29.2, and Streamlit 1.68.0.

1.  Open Command Prompt in the project folder (the folder containing
    `app.py`).

2.  Install dependencies:

    ``` cmd
    python -m pip install -r requirements.txt
    ```

3.  Start the app:

    ``` cmd
    python -m streamlit run app.py
    ```

4.  Open `http://localhost:8501` in your browser.

If the app is already running successfully, do not reinstall packages
just for this README. For a fresh environment, use compatible PyTorch
and Torchvision builds for your Python version and operating system.

## Reproducibility and artifacts

Keep the following files, if present, with the project:

-   Best ResNet50 checkpoint used by `app.py`.
-   Holdout evaluation JSON.
-   Training history and classification report.
-   Confusion matrix image, if generated.
-   Grad-CAM examples.

Record the Python, PyTorch, Torchvision, CUDA, and hardware versions
used for training in the final report. The local Windows app environment
may differ from the Colab training environment.

## Limitations and next steps

-   Evaluate on an external steel-defect dataset or newly collected
    industrial images.
-   Audit the exact holdout split for near-duplicate or related images
    across train/validation/test.
-   Report per-class precision, recall, F1, confusion matrix, and
    confidence calibration.
-   Test robustness to lighting, scale, blur, camera changes, and
    surface variation.
-   Inspect Grad-CAM examples across correct and incorrect predictions;
    heatmaps are qualitative explanations, not proof of causal
    reasoning.
-   Add automated tests for preprocessing, checkpoint loading, and
    prediction output.
-   Record the exact model checkpoint hash and training configuration.

## Acknowledgements

-   NEU Surface Defect Database (NEU-DET), accessed via the Kaggle
    dataset page linked above.
-   PyTorch and Torchvision.
-   Streamlit.
-   Grad-CAM methodology for visual model inspection.

## License

Choose and add a license only after checking the rights for your own
code, model weights, and any third-party assets. A code license does not
override dataset terms.

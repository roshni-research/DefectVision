# DefectVision



### AI-Powered Industrial Surface Defect Classification



DefectVision is a computer-vision research prototype that classifies steel-surface images into six defect categories using a fine-tuned ResNet50 model.



It provides class probabilities and Grad-CAM visualizations to help inspect image regions that influenced a prediction.



> \*\*Research prototype notice:\*\* This project was developed and evaluated using the NEU-DET dataset. It is not validated for production inspection or safety-critical decisions.



## Features



\- Six-class steel surface defect classification:

&#x20; - Crazing

&#x20; - Inclusion

&#x20; - Patches

&#x20; - Pitted surface

&#x20; - Rolled-in scale

&#x20; - Scratches

\- Transfer learning using ResNet50.

\- Top-three prediction probabilities.

\- Grad-CAM explainability visualization.

\- Interactive Streamlit web application.



## Application Screenshots



### 1. Home Screen



!\[DefectVision Home Screen](screenshots/home.png)



### 2. Defect Prediction



!\[Defect Prediction Results](screenshots/prediction.png)



### 3. Grad-CAM Explainability



!\[Grad-CAM Visualization](screenshots/gradcam.png)



## Dataset



Dataset: \[NEU Surface Defect Database (NEU-DET)](https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database)



\- Training images: 1,440

\- Official validation images: 360

\- Classes: 6

\- Training performed using Google Colab and Tesla T4 GPU.



The dataset is not included in this repository. Please obtain it from the original source and follow its terms.



## Model and Evaluation



The primary model is ResNet50 with an ImageNet-pretrained backbone. A custom CNN was also trained as a baseline.



| Model | Evaluation split | Accuracy | Macro F1 |

|---|---|---:|---:|

| Custom CNN | Official validation | 76.94% | 75.25% |

| ResNet50 | Official validation | 100.00% | 100.00% |

| ResNet50 | Internal holdout (216 images) | 100.00% | 100.00% |



\*\*Important:\*\* These results are from the NEU-DET dataset. The perfect scores should be treated cautiously and independently reproduced. They do not establish real-world industrial generalization. The six-image manual app check used training images and is only a functional smoke test.



See \[Evaluation](docs/EVALUATION.md) and \[Model Card](docs/MODEL\_CARD.md).



## Installation



The application was successfully tested locally on Windows.



1\. Open Command Prompt in the project folder.

2\. Install dependencies:



```cmd

python -m pip install -r requirements.txt

```



3\. Run the application:



```cmd

python -m streamlit run app.py

```



4\. Open http://localhost:8501 in your browser.



## Project Structure



```text

DefectVision/

â”œâ”€â”€ app.py

â”œâ”€â”€ resnet50\_best.pth

â”œâ”€â”€ requirements.txt

â”œâ”€â”€ README.md

â”œâ”€â”€ screenshots/

â”‚   â”œâ”€â”€ home.png

â”‚   â”œâ”€â”€ prediction.png

â”‚   â””â”€â”€ gradcam.png

â”œâ”€â”€ docs/

â”‚   â”œâ”€â”€ EVALUATION.md

â”‚   â””â”€â”€ MODEL\_CARD.md

â””â”€â”€ artifacts/

```



## Limitations and Future Improvements



\- Evaluate on an independent external industrial dataset.

\- Audit the holdout split for near-duplicate images.

\- Test robustness under different lighting and camera conditions.

\- Evaluate confidence calibration.

\- Add automated tests for preprocessing and prediction.

\- Inspect Grad-CAM explanations across correct and incorrect predictions.



## Acknowledgements



\- NEU Surface Defect Database.

\- PyTorch and Torchvision.

\- Streamlit.

\- Grad-CAM methodology.



## License



Please check the dataset and model-weight terms before redistribution. A separate license for the project code may be added after reviewing applicable rights.



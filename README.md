Biscuit Quality Detection using Image Processing

-Project title
Biscuit Quality Detection System

-Problem Description
In biscuit production, identifying broken and intact biscuits is important for quality control. Manual inspection is slow and error-prone.
This project automates the process using image processing techniques.

-Tools and Libraries Used
Python
OpenCV (cv2)
NumPy
OS module

-Image processing methods used
1.Image smoothing using Gaussian Blur
2.Color space conversion (BGR → HSV)
3.Color thresholding to detect biscuits
4.Morphological operations (closing and opening)
5.Contour detection
6.Shape analysis using:
  Circularity
  Rectangle fitting
  Solidity
7.Classification:
  Intact Biscuit
  Broken Biscuit

-Instructions to run the code
1. Install required libraries:
    pip install opencv-python numpy
2. Place input images inside the inputs folder
3. Run the program:
    python main.py
4. Output images will be saved in:
    output_images/

-Example output images
The system successfully detects and classifies biscuits as:
Intact
Broken

This project demonstrates how computer vision can be used for automated quality inspection in biscuits.

   

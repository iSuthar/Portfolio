# Phase 1 — Foundations (L1–8)

## Lectures
- L1: Course intro, what is computer vision
	
	Discussed difference between machine vision and computer vision. 
	Machine vision used for industrial applications like a camera is fitted on a mechanical part and its degradation could be observed.
	Computer vision is the a branch which focuses on how computers sees, understands and interprets data.

- L2: Filters and convolution
	
	Traditionally and still in some applications, handmade filters are used. Like sobel, prewitt filter, laplacian filter etc. for image processing. Convolution is a mathematical operation where a small matrix (a kernel or filter) slides across image and computes weighted sum of neighbouring pixels at each position.


  Deep vs shallow neural network

  ![shallow vs deep NNs](images/shallow_deep_NN.png)
	**Lecture 3 — Key Points**

	- Model: Shallow linear neural network — no hidden depth, no internal activation functions, no convolutions.
	- Dataset: Five Flowers (5 classes: Daisy, Dandelion, Roses, Sunflowers, Tulips) — 1,000 images per class (5,000 images total).
	- Preprocessing: Convert JPEG → RGB tensors, scale pixel values 0–1, resize to 224×224×3.
	- Input pipeline: CSV metadata → `tf.data` dataset → parsing, label mapping (to 0–4), batching (batch size 16) and prefetching.
	- Architecture: `Flatten` → `Dense` → `Softmax` (softmax used only to produce probabilities; model remains linear).
	- Training: Optimizer: Adam. Loss: Categorical cross-entropy. Metric: Accuracy.
	- Results: Training accuracy ~45–55%; validation accuracy ~40–41% (better than random baseline 20%, but far from state-of-the-art).
	- Takeaway: Linear (shallow) models can learn some signal from images but cannot capture complex nonlinear patterns — use deeper networks, nonlinear activations (ReLU, sigmoid, tanh, leaky ReLU) and convolutional layers to introduce complexity, non-linearity and improve performance.
	


- L4: Neural network for image classification
- L5: Hyperparameter tuning with W&B
- L6: Regularization, Dropout, Early Stopping, Batch Normalization
- L7: Transfer learning — pretrained embeddings, fine-tuning, differential learning rates
- L8: *(Lecture 8 slot)*

## Key concepts

## Code snippets / gotchas

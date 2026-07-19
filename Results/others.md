training review and testing review: 
Total Training Reviews (Source): 6000
Total Testing Reviews (Target): 2000

Vocabulary Size: 402143

--- Model 1: Multinomial Naive Bayes (Tuned) ---
Best Alpha: 0.1
Cross-Domain Accuracy: 0.8025
Cross-Domain F1-Score: 0.7653

--- Model 2: K-Means Clustering ---
Cross-Domain Accuracy (best mapping): 0.5045
Cross-Domain F1-Score (best mapping): 0.6600

--- Model 3: Standard RNN ---
Epoch 1/15
c:\Users\USER\AppData\Local\Programs\Python\Python313\Lib\site-packages\keras\src\layers\core\embedding.py:123: UserWarning: Argument `input_length` is deprecated. Just remove it.
  warnings.warn(
43/43 ━━━━━━━━━━━━━━━━━━━━ 9s 112ms/step - accuracy: 0.5119 - loss: 0.7260 - val_accuracy: 0.2350 - val_loss: 0.7815 - learning_rate: 0.0010
Epoch 2/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 5s 105ms/step - accuracy: 0.5093 - loss: 0.7241 - val_accuracy: 0.1850 - val_loss: 0.8174 - learning_rate: 0.0010
Epoch 3/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 5s 91ms/step - accuracy: 0.5317 - loss: 0.7093 - val_accuracy: 0.1750 - val_loss: 0.8206 - learning_rate: 0.0010
Epoch 4/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 4s 92ms/step - accuracy: 0.5252 - loss: 0.7080 - val_accuracy: 0.1933 - val_loss: 0.8313 - learning_rate: 2.0000e-04
Epoch 5/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 4s 95ms/step - accuracy: 0.5243 - loss: 0.7085 - val_accuracy: 0.1800 - val_loss: 0.8266 - learning_rate: 2.0000e-04
63/63 ━━━━━━━━━━━━━━━━━━━━ 2s 30ms/step
Cross-Domain F1-Score: 0.6231

--- Model 4: LSTM ---
Epoch 1/15
c:\Users\USER\AppData\Local\Programs\Python\Python313\Lib\site-packages\keras\src\layers\core\embedding.py:123: UserWarning: Argument `input_length` is deprecated. Just remove it.
  warnings.warn(
43/43 ━━━━━━━━━━━━━━━━━━━━ 28s 476ms/step - accuracy: 0.5506 - loss: 0.6848 - val_accuracy: 0.0033 - val_loss: 0.7916 - learning_rate: 0.0010
Epoch 2/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 41s 475ms/step - accuracy: 0.5802 - loss: 0.6767 - val_accuracy: 0.1983 - val_loss: 0.8410 - learning_rate: 0.0010
Epoch 3/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 20s 455ms/step - accuracy: 0.6896 - loss: 0.6420 - val_accuracy: 0.2350 - val_loss: 1.0469 - learning_rate: 0.0010
Epoch 4/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 19s 410ms/step - accuracy: 0.7520 - loss: 0.5605 - val_accuracy: 0.3117 - val_loss: 0.7744 - learning_rate: 2.0000e-04
Epoch 5/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 17s 394ms/step - accuracy: 0.7702 - loss: 0.5272 - val_accuracy: 0.3617 - val_loss: 0.8173 - learning_rate: 2.0000e-04
Epoch 6/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 23s 441ms/step - accuracy: 0.7776 - loss: 0.5089 - val_accuracy: 0.3150 - val_loss: 0.9625 - learning_rate: 2.0000e-04
Epoch 7/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 17s 391ms/step - accuracy: 0.8054 - loss: 0.4688 - val_accuracy: 0.4267 - val_loss: 0.8637 - learning_rate: 1.0000e-04
Epoch 8/15
43/43 ━━━━━━━━━━━━━━━━━━━━ 17s 387ms/step - accuracy: 0.8096 - loss: 0.4592 - val_accuracy: 0.3733 - val_loss: 0.9442 - learning_rate: 1.0000e-04
63/63 ━━━━━━━━━━━━━━━━━━━━ 4s 44ms/step
Cross-Domain F1-Score: 0.7254

Loading Domain: books...
  -> 2000 reviews loaded.
Loading Domain: dvd...
  -> 2000 reviews loaded.
Loading Domain: kitchen...
  -> 2000 reviews loaded.
Loading Domain: electronics...
  -> 2000 reviews loaded.
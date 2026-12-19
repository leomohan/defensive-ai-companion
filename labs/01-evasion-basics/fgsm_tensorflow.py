#!/usr/bin/env python3
"""
Lab 01 (optional) - The same FGSM attack in TensorFlow / Keras.
Use a SEPARATE environment: pip install -r environment/requirements-tensorflow.txt

Companion code for "Defensive AI" by Mohan Krishnamurthy.
https://github.com/leomohan/defensive-ai-companion  (MIT License)
Educational use only: run on your own machine with the synthetic or public data provided.
"""
import tensorflow as tf


def build_model():
    # The last layer outputs LOGITS (no softmax), so the loss uses from_logits=True.
    return tf.keras.Sequential([
        tf.keras.Input(shape=(28, 28, 1)),
        tf.keras.layers.Conv2D(32, 3, activation="relu"),
        tf.keras.layers.MaxPooling2D(),
        tf.keras.layers.Conv2D(64, 3, activation="relu"),
        tf.keras.layers.MaxPooling2D(),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(128, activation="relu"),
        tf.keras.layers.Dense(10),
    ])


LOSS = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True)


def fgsm(model, x, y, eps):
    x = tf.convert_to_tensor(x)                 # tape.watch() needs a tensor, not a NumPy array
    with tf.GradientTape() as tape:
        tape.watch(x)
        loss = LOSS(y, model(x, training=False))
    grad = tape.gradient(loss, x)
    return tf.clip_by_value(x + eps * tf.sign(grad), 0.0, 1.0)


def main():
    (x_tr, y_tr), (x_te, y_te) = tf.keras.datasets.mnist.load_data()
    x_tr = (x_tr[..., None] / 255.0).astype("float32")
    x_te = (x_te[..., None] / 255.0).astype("float32")[:2000]
    y_te = y_te[:2000]

    model = build_model()
    model.compile(optimizer="adam", loss=LOSS, metrics=["accuracy"])
    model.fit(x_tr, y_tr, epochs=1, batch_size=128, verbose=2)

    print("\n  eps    accuracy under FGSM")
    for eps in [0.0, 0.1, 0.2, 0.3]:
        x_adv = fgsm(model, x_te, y_te, eps) if eps > 0 else x_te
        _, acc = model.evaluate(x_adv, y_te, verbose=0)
        print(f"  {eps:.1f}    {100 * acc:6.2f}%")


if __name__ == "__main__":
    main()

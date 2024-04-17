# cnn digit recognizer

import numpy as np
from keras.models import model_from_json
from pathlib import Path


class DigitRecognizer:
    # singleton cnn model for digit recognition

    _inst = None
    _mdl = None

    def __new__(cls):
        if cls._inst is None:
            cls._inst = super().__new__(cls)
        return cls._inst

    def __init__(self):
        if self._mdl is None:
            self._load()

    def _load(self):
        # load cnn model
        mdir = Path(__file__).parent / "weights"

        with open(mdir / "modelconv2.json", "r") as f:
            mjson = f.read()

        self._mdl = model_from_json(mjson)
        self._mdl.load_weights(str(mdir / "modelconv2.h5"))
        self._mdl.compile(
            loss='categorical_crossentropy',
            optimizer='rmsprop',
            metrics=['accuracy']
        )

    def predict(self, dimg):
        # get probabilities for each digit
        norm = np.divide(dimg, 255.0)
        ch = norm[..., np.newaxis]
        batch = np.array([ch])
        return self._mdl.predict(batch, verbose=0)[0]

    def recognize(self, dimg):
        # recognize digit from image
        probs = self.predict(dimg)
        return int(np.argmax(probs))

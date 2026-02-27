import pvporcupine
import sounddevice as sd
import numpy as np
import time

ACCESS_KEY = "NBNsrxq3HInHdzNKmgDoFCemwXzvlu5zMxK8+EKBvD8GDd8rGn+DdA=="


def listen_wake_word():
    print("Listening for wake word...")

    porcupine = pvporcupine.create(
        access_key=ACCESS_KEY,
        keywords=["jarvis"]
    )

    detected = False

    def audio_callback(indata, frames, time_info, status):
        nonlocal detected

        pcm = indata.flatten().astype(np.int16)
        result = porcupine.process(pcm)

        if result >= 0:
            detected = True

    with sd.InputStream(
            channels=1,
            samplerate=porcupine.sample_rate,
            blocksize=porcupine.frame_length,
            dtype='int16',
            callback=audio_callback):

        while not detected:
            time.sleep(0.01)

    porcupine.delete()

    print("Wake word detected")
    return True
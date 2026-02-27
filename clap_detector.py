import sounddevice as sd
import numpy as np
import time

DEVICE_INDEX = 1
CLAP_THRESHOLD = 0.005

def detect_double_clap():
    print("Waiting for double clap...")

    claps = 0
    last_clap_time = 0

    def callback(indata, frames, time_info, status):
        nonlocal claps, last_clap_time

        volume = np.linalg.norm(indata) / len(indata)
        now = time.time()

        if volume > CLAP_THRESHOLD and now - last_clap_time > 0.25:
            claps += 1
            last_clap_time = now
            print("Clap detected")

    with sd.InputStream(
                        channels=1,
                        samplerate=48000,
                        blocksize=1024,
                        callback=callback):

        while claps < 2:
            time.sleep(0.1)

    return True
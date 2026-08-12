import cv2
from threading import Thread, Lock

class CameraStream:
    def __init__(self, src=0):
        # 1. Camera connect kar rahe hain (0 matlab default webcam)
        self.stream = cv2.VideoCapture(src)
        
        # 2. Pehli photo read karke check karte hain ki camera chal raha hai ya nahi
        self.grabbed, self.frame = self.stream.read()
        
        # 3. Thread ko rokne ke liye flag
        self.stopped = False
        
        # 4. Memory lock banaye hain taaki ek saath read/write se crash na ho
        self.lock = Lock()

    def start(self):
        # Dedicated background thread launch karte hain jo update() function chalayega
        t = Thread(target=self.update, args=(), daemon=True)#program band hote hi thread bhi band ho jayega)
        t.start()
        return self

    def update(self):
        # Ye loop background me continuous chalega aur hamesha latest photo kheenchtarahega
        while not self.stopped:
            grabbed, frame = self.stream.read()
            
            with self.lock:
                self.grabbed = grabbed
                self.frame = frame
                
            if not grabbed:
                self.stop()

    def read(self):
        # Main thread is function se sabse latest photo maange gi
        with self.lock:
            return self.grabbed, self.frame.copy() if self.frame is not None else None

    def stop(self):
        self.stopped = True
        self.stream.release()
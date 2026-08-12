import cv2
import time
from stream import CameraStream

def start_sentinel():
    print("[INFO] Starting Sentinel Vision Pipeline...")
    
    # 1. Stream start kar rahe hain
    cam = CameraStream(src=0).start()
    
    time.sleep(1.0)  # Camera ko warm-up hone ke liye 1 sec ka time de rahe hain
    prev_time = time.time()

    while True:
        # 2. Background thread se sabse latest frame maanga
        grabbed, frame = cam.read()

        if not grabbed or frame is None:
            print("[ERROR] Camera frame nahi de raha!")
            break

        # 3. FPS calculate kar rahe hain (1 second me kitni photos process hui)
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else 0
        prev_time = curr_time

        # 4. Green text likh rahe hain photo par
        cv2.putText(frame, f"Sentinel Vision | FPS: {int(fps)}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        # 5. Screen par dikhao
        cv2.imshow("Sentinel Vision - Day 1", frame)

        # 6. Agar 'q' key dabayein toh exit ho jao
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Camera band karo aur window close karo
    cam.stop()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_sentinel()
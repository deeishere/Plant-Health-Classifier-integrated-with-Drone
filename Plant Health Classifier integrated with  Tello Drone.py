import cv2
from djitellopy import Tello
from ultralytics import YOLO
import time

# 1. Load your custom trained model
# Replace 'best.pt' with the path to the file you downloaded from Colab
print("Loading model...")
model = YOLO("best.pt")

# 2. Connect to Tello
print("Connecting to Tello...")
me = Tello()
me.connect()
print(f"Battery: {me.get_battery()}%")

# 3. Start Video Stream
me.streamon()
# Give it a second to warm up
time.sleep(2)

# 4. Main Loop
try:
    while True:
        # Get frame from Tello
        frame = me.get_frame_read().frame

        # Resize to speed up inference (optional, helps on slower laptops)
        frame = cv2.resize(frame, (640, 480))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Run YOLOv8 Inference
        # conf=0.5 means only show detections with >50% confidence
        results = model(frame, conf=0.5, verbose=False)

        # Plot the results on the frame
        annotated_frame = results[0].plot()

        # Display the frame
        cv2.imshow("Tello Plant Health", annotated_frame)

        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    pass

finally:
    # Cleanup
    me.streamoff()
    cv2.destroyAllWindows()
    # me.land() # Uncomment if you want it to land automatically on exit
    print("Disconnected.")

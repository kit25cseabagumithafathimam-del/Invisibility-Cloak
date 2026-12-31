import cv2
import numpy as np
import time

# Open camera using the default Windows backend
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found!")
    exit()

# Give the camera time to start
for i in range(30):
    ret, frame = cap.read()

if not ret:
    print("Could not read camera!")
    cap.release()
    exit()

print("Get ready...")
print("Move away from the camera!")
print("Capturing background in 3 seconds...")

time.sleep(3)

# Capture background
ret, background = cap.read()

if not ret or background is None:
    print("Could not capture background!")
    cap.release()
    exit()

print("Background captured!")
print("Show the RED cloth to test the invisibility cloak.")
print("Press Q to quit.")

while True:

    ret, frame = cap.read()

    if not ret or frame is None:
        print("Cannot read camera frame")
        break

    # Mirror view
    frame = cv2.flip(frame, 1)

    # Resize background
    background_resized = cv2.resize(
        background,
        (frame.shape[1], frame.shape[0])
    )

    # Convert to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # RED color detection
    lower_red1 = np.array([0, 100, 70])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 100, 70])
    upper_red2 = np.array([180, 255, 255])

    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 | mask2

    # Clean mask
    kernel = np.ones((5, 5), np.uint8)

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_DILATE,
        kernel
    )

    # Smooth edges
    mask = cv2.GaussianBlur(
        mask,
        (7, 7),
        0
    )

    # Inverse mask
    inverse_mask = 255 - mask

    # Replace RED area with background
    cloak_area = cv2.bitwise_and(
        background_resized,
        background_resized,
        mask=mask
    )

    normal_area = cv2.bitwise_and(
        frame,
        frame,
        mask=inverse_mask
    )

    # Combine
    result = cv2.add(
        cloak_area,
        normal_area
    )

    cv2.imshow(
        "Invisibility Cloak",
        result
    )

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
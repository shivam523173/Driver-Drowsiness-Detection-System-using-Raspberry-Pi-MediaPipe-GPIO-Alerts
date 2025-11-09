import cv2
import mediapipe as mp
import numpy as np
from gpiozero import LED, Buzzer
import time

# --- GPIO Setup ---
led = LED(17)
buzzer = Buzzer(27)

# --- MediaPipe Setup ---
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True,
                                  min_detection_confidence=0.5, min_tracking_confidence=0.5)

# --- Camera Setup ---
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("❌ Camera not detected. Check USB connection.")
    exit()

print("✅ Driver Drowsiness Detection started... Press 'q' to quit.")

# --- EAR calculation (Eye Aspect Ratio) ---
def eye_aspect_ratio(landmarks, eye_indices):
    p = np.array([(landmarks[i].x, landmarks[i].y) for i in eye_indices])
    A = np.linalg.norm(p[1] - p[5])
    B = np.linalg.norm(p[2] - p[4])
    C = np.linalg.norm(p[0] - p[3])
    ear = (A + B) / (2.0 * C)
    return ear

# Eye landmark indices (MediaPipe FaceMesh)
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

# Thresholds
EYE_AR_THRESH = 0.26
EYE_AR_CONSEC_FRAMES = 20
COUNTER = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            left_ear = eye_aspect_ratio(face_landmarks.landmark, LEFT_EYE)
            right_ear = eye_aspect_ratio(face_landmarks.landmark, RIGHT_EYE)
            ear = (left_ear + right_ear) / 2.0

            if ear < EYE_AR_THRESH:
                COUNTER += 1
                if COUNTER >= EYE_AR_CONSEC_FRAMES:
                    cv2.putText(frame, "⚠️ DROWSINESS ALERT!", (30, 60),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                    led.on()
                    buzzer.on()
            else:
                COUNTER = 0
                led.off()
                buzzer.off()

            # Optional visualization
            h, w, _ = frame.shape
            for i in LEFT_EYE + RIGHT_EYE:
                x, y = int(face_landmarks.landmark[i].x * w), int(face_landmarks.landmark[i].y * h)
                cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)

    cv2.imshow("Driver Drowsiness Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
led.off()
buzzer.off()
print("🔚 Program Ended.")

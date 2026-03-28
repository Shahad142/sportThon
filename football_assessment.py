

Skip to content
Using Gmail with screen readers
2 of 104
source code for assessment
Inbox

Shams Abdullah <shamsabdullah45@gmail.com>
Attachments
Thu 19 Mar, 16:45 (9 days ago)
to me

source code 
 
 One attachment
  •  Scanned by Gmail
import cv2
import mediapipe as mp
import numpy as np

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
pose = mp_pose.Pose()

# ===== حساب الزاوية =====
def calculate_angle(a,b,c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine = np.dot(ba,bc)/(np.linalg.norm(ba)*np.linalg.norm(bc))
    cosine = np.clip(cosine, -1.0, 1.0)
    angle = np.arccos(cosine)

    return np.degrees(angle)

# ===== تقييم الوضعية =====
def pose_analysis(knee_angles, elbow_angles, balances, exercise):

    # ===== SQUAT (أعمق نقطة فقط) =====
    if exercise == "squat":
        best_idx = np.argmin(knee_angles)

        knee_angle = knee_angles[best_idx]
        elbow_angle = elbow_angles[best_idx]
        balance_val = balances[best_idx]

        ideal_knee, ideal_elbow = 90, 160

        knee_diff = abs(knee_angle - ideal_knee)
        elbow_diff = abs(elbow_angle - ideal_elbow)

        knee_score = max(0, 100 - knee_diff * 1.2)
        elbow_score = max(0, 100 - elbow_diff * 1.2)
        balance_score = max(0, 100 - balance_val * 120)

        pose_score = (knee_score*0.5 +
                      elbow_score*0.2 +
                      balance_score*0.3)

        return pose_score

    # ===== باقي التمارين =====
    if len(knee_angles) == 0:
        return 0

    indices = np.argsort(knee_angles)[-5:]
    scores = []

    if exercise == "sprint":
        ideal_knee, ideal_elbow = 160, 90
    elif exercise == "shooting":
        ideal_knee, ideal_elbow = 150, 110

    for i in indices:
        knee_diff = abs(knee_angles[i] - ideal_knee)
        elbow_diff = abs(elbow_angles[i] - ideal_elbow)
        balance_val = balances[i]

        knee_score = max(0, 100 - knee_diff * 1.2)
        elbow_score = max(0, 100 - elbow_diff * 1.2)
        balance_score = max(0, 100 - balance_val * 120)

        frame_score = (knee_score*0.4 +
                       elbow_score*0.3 +
                       balance_score*0.3)

        scores.append(frame_score)

    return np.mean(scores)

# ===== تقييم الحركة =====
def motion_analysis(knee_angles, exercise):

    if len(knee_angles) < 2:
        return 0

    knee_angles = np.array(knee_angles)
    velocity = np.diff(knee_angles)

    if exercise == "sprint":
        score = np.std(velocity) * 40
    elif exercise == "squat":
        score = (np.max(knee_angles) - np.min(knee_angles)) * 2
    elif exercise == "shooting":
        score = np.max(np.abs(velocity)) * 5

    return min(100, score)

# ===== تحليل الفيديو =====
def analyze_video(video_path, exercise):

    cap = cv2.VideoCapture(video_path)

    width = int(cap.get(3))
    height = int(cap.get(4))
    fps = cap.get(cv2.CAP_PROP_FPS)

    out = cv2.VideoWriter(
        video_path.replace(".mp4", "_output.mp4"),
        cv2.VideoWriter_fourcc(*'mp4v'),
        fps,
        (width, height)
    )

    knee_angles = []
    elbow_angles = []
    balances = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(image)

        if results.pose_landmarks:

            mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

            lm = results.pose_landmarks.landmark

            hip = [lm[23].x, lm[23].y]
            knee = [lm[25].x, lm[25].y]
            ankle = [lm[27].x, lm[27].y]

            shoulder = [lm[11].x, lm[11].y]
            elbow = [lm[13].x, lm[13].y]
            wrist = [lm[15].x, lm[15].y]

            knee_angle = calculate_angle(hip, knee, ankle)
            elbow_angle = calculate_angle(shoulder, elbow, wrist)

            balance = abs(lm[11].y - lm[23].y)

            knee_angles.append(knee_angle)
            elbow_angles.append(elbow_angle)
            balances.append(balance)

            cv2.putText(frame, exercise.upper(), (30,40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1,(0,255,255),2)

        out.write(frame)

    cap.release()
    out.release()

    # ===== التقييم =====
    pose_score = pose_analysis(knee_angles, elbow_angles, balances, exercise)
    motion_score = motion_analysis(knee_angles, exercise)

    # ===== الدمج =====
    if exercise == "squat":
        motion_score = max(60, motion_score)
        final_score = (pose_score * 0.95) + (motion_score * 0.05)

    elif exercise == "sprint":
        final_score = (pose_score * 0.4) + (motion_score * 0.6)

    elif exercise == "shooting":
        final_score = (pose_score * 0.5) + (motion_score * 0.5)

    status = "CORRECT" if final_score >= 80 else "WRONG"

    print(f"{exercise.upper()} -> Pose: {int(pose_score)} | Motion: {int(motion_score)} | Final: {int(final_score)} | {status}")

    return final_score, status

# ===== التشغيل =====
print("Analyzing Sprint...")
sprint_score, sprint_status = analyze_video("wrongSpr.mp4", "sprint")

print("Analyzing Squat...")
squat_score, squat_status = analyze_video("wrongSQU.mp4", "squat")

print("Analyzing Shooting...")
shoot_score, shoot_status = analyze_video("wrongShoot.mp4", "shooting")

# ===== النتيجة النهائية =====
final = (sprint_score + squat_score + shoot_score) / 3

print("\n===== FINAL RESULT =====")
print(f"Sprint: {int(sprint_score)} | {sprint_status}")
print(f"Squat: {int(squat_score)} | {squat_status}")
print(f"Shooting: {int(shoot_score)} | {shoot_status}")
print(f"Final Score: {int(final)}")

if all([sprint_status=="CORRECT",
        squat_status=="CORRECT",
        shoot_status=="CORRECT"]):
    print("✅ Qualified for Football Academy")
else:
    print("❌ Needs Improvement")
football_assessment.py
Displaying football_assessment.py.

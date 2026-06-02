detector = FER(mtcnn=False)

def detect_emotion(frame):
    results = detector.detect_emotions(frame)
    data = []

    for face in results:
        x, y, w, h = face["box"]
        emotions = face["emotions"]
        mood = max(emotions, key=emotions.get)
        confidence = emotions[mood]

        data.append({
            "box": (x, y, w, h),
            "mood": mood,
            "confidence": confidence
        })

    return data
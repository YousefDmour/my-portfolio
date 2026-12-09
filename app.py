from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    projects = [
        {
            "name": "Football Ball Detection and Tracking Using Deep Learning",
            "visual": "pitch",
            "category": "Computer vision · Object tracking",
            "tags": ["YOLOv8n", "Object tracking"],
            "description": (
                "An independent computer vision project that fine-tunes YOLOv8n "
                "to detect a football and applies tracking to improve detections "
                "across video frames."
            ),
            "results": [
                {"label": "YOLOv8n baseline", "value": "265 / 600"},
                {"label": "Fine-tuned", "value": "331 / 600"},
                {"label": "With tracking", "value": "351 / 600"},
            ],
            "evaluation_scope": (
                "Frames with detections within 20 pixels · Two clips from one match"
            ),
            "url": (
                "https://github.com/YousefDmour/"
                "Football-Ball-Detection-and-Tracking-Using-Deep-Learning"
            ),
        },
        {
            "name": "ExamWatch - AI Exam Monitoring System",
            "visual": "dashboard",
            "category": "Computer vision · Desktop application",
            "tags": ["MediaPipe", "YOLO"],
            "description": (
                "A local desktop application that combines MediaPipe facial "
                "landmarks and YOLO object detection to flag exam events for "
                "human review."
            ),
            "highlights": [
                "Supports live cameras and recorded exam videos",
                "Includes event review, screenshots, and session reports",
                "Evaluates alerts against ground truth using precision, recall, and F1",
            ],
            "url": "https://github.com/YousefDmour/ai-exam-monitoring-system",
        },
    ]
    return render_template("index.html", projects=projects)

if __name__ == "__main__":
    app.run(debug=False)
import argparse
import os
import cv2
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(
        description="Real-time object detection and tracking using YOLOv8 + ByteTrack."
    )
    parser.add_argument(
        "--source", default="0",
        help="Video source: 0 for webcam, or a video filename such as input_video.mp4"
    )
    parser.add_argument(
        "--model", default="yolov8n.pt",
        help="YOLO model weights (default: yolov8n.pt; downloaded automatically if needed)"
    )
    parser.add_argument("--confidence", type=float, default=0.4)
    parser.add_argument("--save", action="store_true", help="Save annotated output to output/")
    args = parser.parse_args()

    # Convert numeric source strings to webcam indices.
    source = int(args.source) if args.source.isdigit() else args.source

    model = YOLO(args.model)
    if source == 0:
      cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    else:
      cap = cv2.VideoCapture(source, cv2.CAP_FFMPEG)

    if not cap.isOpened():
        print(f"Error: Could not open video source: {args.source}")
        return

    writer = None
    print("Object Detection and Tracking started. Press Q to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Video ended or frame could not be read.")
            break

        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=args.confidence,
            verbose=False
        )

        annotated = results[0].plot()

        if args.save:
            if writer is None:
                height, width = annotated.shape[:2]
                fps = cap.get(cv2.CAP_PROP_FPS)
                if not fps or fps <= 0:
                    fps = 20.0
                output_path = os.path.join("output", "tracked_output.mp4")
                writer = cv2.VideoWriter(
                    output_path,
                    cv2.VideoWriter_fourcc(*"mp4v"),
                    fps,
                    (width, height)
                )
                print(f"Saving annotated video to: {output_path}")
            writer.write(annotated)

        cv2.imshow("YOLOv8 Object Detection and Tracking", annotated)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    if writer is not None:
        writer.release()
    cv2.destroyAllWindows()
    print("Object tracking stopped.")


if __name__ == "__main__":
    main()

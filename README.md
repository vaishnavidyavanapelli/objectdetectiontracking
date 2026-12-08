# Real-Time Object Detection and Tracking

A beginner-friendly internship project using **YOLOv8**, **OpenCV**, and **ByteTrack**.
Object Detection and Tracking is a computer vision project that identifies and tracks multiple objects in real time using artificial intelligence and deep learning. This project uses YOLOv8 for object detection, OpenCV for video processing, and ByteTrack for tracking objects across video frames with unique IDs. It supports both webcam input and pre-recorded video files and can be applied to surveillance, traffic monitoring, and security systems.

## Features
- Live webcam input or a saved video file
- Pretrained YOLO object detection
- Bounding boxes, class labels, and confidence scores
- ByteTrack object tracking with IDs
- Optional saving of annotated video

## 1. Requirements
- Python 3.9 or newer 
- Webcam (for live camera mode), or an MP4/video file
- Internet connection on first run to download the pretrained YOLO weights

## 2. Install dependencies
Open Command Prompt/Terminal in this project folder and run:

```bash
python -m pip install -r requirements.txt
```

## 3. Run with webcam
```bash
python object_tracking.py
```
The default source `0` uses your computer's first webcam. Press **Q** in the video window to quit.

## 4. Run with a video file
Copy a video into this folder, then run:
```bash
python object_tracking.py --source input_video.mp4
```

## 5. Save the annotated result
For webcam:
```bash
python object_tracking.py --save
```
For a video file:
```bash
python object_tracking.py --source input_video.mp4 --save
```
The result is saved as `output/tracked_output.mp4`.

## 6. Change confidence threshold or model
```bash
python object_tracking.py --confidence 0.5
python object_tracking.py --model yolov8s.pt
```
`yolov8n.pt` is the lightweight default model. Ultralytics downloads the model weights automatically if they are not already present.

## Project workflow
1. Open a webcam or video using OpenCV.
2. Run YOLO on each frame to detect objects.
3. Draw bounding boxes and labels.
4. Use ByteTrack to associate detections across frames and assign tracking IDs.
5. Display the annotated video and optionally save it.

## Troubleshooting
- **Camera not opening:** Close other apps using the webcam. Try `--source 1` if your camera is not device 0.
- **ModuleNotFoundError:** Run `python -m pip install -r requirements.txt` using the same Python interpreter used to run the script.
- **Slow performance:** Use the default `yolov8n.pt`, reduce video resolution, or use a computer with a supported GPU.
- **No tracking IDs:** Ensure multiple consecutive frames are being processed; tracking IDs are assigned when the tracker associates detections.

## Included sample video
The ZIP includes `input_video.mp4`, a short synthetic animated street scene. It is provided to test that the program can open and process a local MP4 file. Because it is computer-generated with simple shapes rather than real camera footage, YOLO may not reliably recognize its drawn figures as people or vehicles. For convincing detection results, test with your webcam or a real-world video.

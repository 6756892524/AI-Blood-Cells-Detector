🩸 AI Blood Cell Detection System :
--An AI-powered full-stack web application that detects and classifies blood cells from microscopic images using YOLO Object Detection.
The system allows users to upload an image, analyze blood cells, visualize predictions, and generate downloadable reports.

🔍 Project Overview :
--This project combines Machine Learning, Computer Vision, and Web Development to create an end-to-end blood cell analysis tool.
It automates the detection process and provides accurate visual results with bounding boxes and labels.

✨ Features:
--Upload microscopic blood cell images
--Automatic RBC / WBC / Platelet detection
--Bounding boxes with class labels
--Real-time prediction display
--Downloadable PDF report generation
--Simple and responsive web interface

🛠️ Tech Stack Used->
Backend & AI:
1.Python
2.YOLO (Object Detection)
3.Flask
4.Computer Vision & Processing
5.OpenCV
6.NumPy
7.Matplotlib
8.Report Generation
9.ReportLab

Frontend:
1.HTML
2.CSS
3.JavaScript

⚙️ How It Works
1.User uploads an image through the web interface
2.Image is processed using YOLO model
3.Blood cells are detected and labeled
4.Output image with bounding boxes is displayed
5. PDF report is generated for download

📁 Project Structure
AI-Blood-Cell-Detection
│
├── app.py              # Flask server
├── models/             # YOLO weights & configs
├── static/             # CSS, JS, Images
├── templates/          # HTML files
├── outputs/            # Detection results
└── requirements.txt    # Dependencies

🚀 Installation & Run
1. Clone Repository
git clone https://github.com/6756892524/AI-Blood-Cells-Detection-And-Counting
cd AI-Blood-Cell-Detection

2. Install Dependencies
pip install -r requirements.txt

3. Run Application
python app.py

4. Open Browser
http://localhost:5000

📊 Output
--Detected blood cells with bounding boxes

🎯 Learning Outcomes
1.Object Detection using YOLO
2.Flask Web Application Development
3.Image Processing with OpenCV
4.Full-Stack AI Project Integration
5.Automated Report Generation
6.Classification labels
7.Downloadable PDF reports

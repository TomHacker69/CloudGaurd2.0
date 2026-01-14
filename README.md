Project Title

CloudGuard – Intelligent Cloud Misconfiguration Security Scanner

Project Overview

CloudGuard is a web-based cloud security tool that scans cloud configuration files and detects common security misconfigurations such as public storage access, open network ports, excessive permissions, and missing encryption. The project uses Python and Flask and presents results on a modern dashboard with an animated video background for better visualization and presentation.

Technologies Used

Python, Flask, HTML, CSS, JSON, Video-based animated background (MP4)

Project Folder Structure
CloudGuard
│── app.py
│── static
│     └── background.mp4
│── sample_config.json
│── sample_insecure.json
│── sample_secure.json
│── sample_medium.json
│── README.md

How to Run the Project

First, make sure Python 3 is installed on your system.

Open Command Prompt or Terminal inside the CloudGuard folder and install Flask (only once):

pip install flask


Now start the application:

python app.py


Open your browser and visit:

http://127.0.0.1:5000


Upload any sample JSON file and click Scan to view results.

Sample Files

sample_insecure.json → Shows multiple HIGH and MEDIUM risks

sample_medium.json → Shows partial security issues

sample_secure.json → Shows SAFE configuration

sample_network_risk.json → Shows network-related risks

These files are used for testing and demo purposes.

Video Background Note

The animated background video must be placed inside the static folder and named:

background.mp4


If the video does not play:

Refresh the browser

Ensure the file name matches exactly

Use a modern browser (Chrome / Edge)

Project Use Case

This project is suitable for:

College hackathons

Cloud security demonstrations

Learning cloud misconfiguration risks

Academic project submissions

Future Enhancements

Live cloud integration, auto-remediation, compliance checks, ML-based risk scoring, downloadable reports, and alert systems can be added in future versions.

Team Instructions

Each team member should:

Extract the project ZIP

Install Flask

Run python app.py

Open browser and test using sample files

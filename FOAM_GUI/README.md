\# CFD-FOSSEE Screening Task Submission



\## Overview

This repository contains my submission for the \*\*CFD-FOSSEE Screening Task\*\*.  

The submission includes solutions for both required tasks:



\- \*\*Task 1:\*\* Binary Tree implementation with YAML integration in Python

\- \*\*Task 2:\*\* Blender Addon for cube distribution and mesh operations



The ZIP also includes my \*\*Resume\*\*, \*\*Statement of Purpose (SOP)\*\*, and detailed instructions to install and run the solutions as required.



---



\## Folder Structure



FOAM\_GUI.zip

│

├── Resume.pdf

├── SOP.pdf

├── README.md

│

├── Task\_1/

│ ├── requirements.txt

│ ├── setup.py

│ ├── test\_script.py

│ ├── sample.yaml

│ └── <python\_package>/

│ ├── init.py

│ └── main.py

│

└── Task\_2/

└── blender\_addon/

├── init.py

├── panel.py

├── operators.py

└── utils.py





---



\## Task 1: Binary Tree \& YAML Integration



\### Features Implemented

\- Binary Tree Node class

\- Create, add, delete, edit, and print tree nodes

\- Print full tree or partial tree

\- Parse YAML file to generate a binary tree

\- Write binary tree data to a YAML file

\- Installable Python package (via `pip`)



---



\### Requirements

\- Python \*\*3.8+\*\*

\- Virtual environment (recommended)



---



\### Installation Steps (Task 1)



\#### 1. Create and activate virtual environment

```bash

python -m venv .venv



Windows



.venv\\Scripts\\activate



Linux / macOS



source .venv/bin/activate



2\. Install dependencies



pip install -r requirements.txt



3\. Install the package



pip install -e .



Running the Test Script



python test\_script.py



This script demonstrates:



&nbsp;   Creating a binary tree



&nbsp;   Adding nodes using paths



&nbsp;   Printing the tree



&nbsp;   Loading tree from a YAML file



&nbsp;   Writing tree data back to YAML



Task 2: Blender Addon

Features Implemented



&nbsp;   UI Panel in Blender



&nbsp;   Input box for natural number N (<20)



&nbsp;   Popup warning for invalid input



&nbsp;   Distribute N cubes in a 2D grid layout



&nbsp;   Delete selected cubes



&nbsp;   Merge selected meshes having a common face



Requirements



&nbsp;   Blender 3.x or above



&nbsp;   No external Python libraries required



Installation Steps (Task 2)



&nbsp;   Open Blender



&nbsp;   Go to Edit → Preferences → Add-ons



&nbsp;   Click Install…



&nbsp;   Select the blender\_addon folder or zip it and install



&nbsp;   Enable the addon



&nbsp;   Open the 3D Viewport → Sidebar → Task Panel



Usage Instructions



&nbsp;   Enter a value N (less than 20) and click Distribute Cubes



&nbsp;   Select cubes and click Delete Cubes to remove them



&nbsp;   Select two meshes sharing a face and click Merge Mesh



Notes



&nbsp;   All tasks follow the specifications provided in the screening task PDF.



&nbsp;   Code is modular, readable, and documented.



&nbsp;   Task 1 is fully testable via the provided test script.



&nbsp;   Task 2 can be tested interactively inside Blender.



Author



Pranav Singal

B.Tech Computer Science \& Engineering


# Plivo IVR Demo: InspireWorks

This repository contains a working demonstration of a multi-level Interactive Voice Response (IVR) system built using Plivo's Voice API and Python (Flask). 

This project is designed to initiate an outbound call to a target number and route the answered call through a branching IVR menu based on DTMF input.

## Features
* **Outbound Calling:** Automated call initiation using the Plivo REST API.
* **Level 1 IVR:** Language selection (English/Spanish).
* **Level 2 IVR:** Branching logic to either play an audio file or forward the call to a live associate.
* **Error Handling:** Graceful fallback for invalid or missing DTMF inputs.

## Prerequisites
* Python 3.8+
* [ngrok](https://ngrok.com/) (to expose the local Flask server to the internet)
* Plivo Credentials (Auth ID, Auth Token, Source Number, Target Number)

## Setup Instructions

1. **Clone the repository and navigate to the directory:**
   ```bash
   git clone <your-repo-link>
   cd <your-repo-folder>
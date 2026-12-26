# JalRakshak AI

An AI-based water monitoring and leak detection system for college campuses.

**Status:** Working software prototype | Hardware validation pending

## About the Project

I started JalRakshak AI to explore how artificial intelligence could help reduce water wastage on college campuses.
## Live Demo

- [Launch Interactive Dashboard](https://jalrakshak01.streamlit.app)
- [Project Website](https://vedi01.github.io/JalRakshak-AI/)

The dashboard demonstrates AI-based water consumption monitoring and suspected leak detection using simulated sensor data.

The project uses machine learning to identify unusual water consumption patterns and flag suspected leaks for maintenance inspection.

## Project Website

https://vedi01.github.io/JalRakshak-AI/

## Features

- Simulated water consumption dataset
- Machine learning-based anomaly detection
- Time-aware water consumption analysis
- Interactive monitoring dashboard
- Suspected leakage alerts
- Date-based filtering
- Model performance comparison
- Downloadable monitoring reports

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Isolation Forest
- Matplotlib
- Plotly
- Streamlit
- HTML and CSS

## Model Performance

The initial model struggled to distinguish normal peak-hour consumption from actual simulated leakage.

Version 2 incorporates time-aware features and expected consumption patterns to improve detection.

| Metric | Version 1 | Version 2 |
|---|---:|---:|
| Precision | 0% | 97.70% |
| Recall | 0% | 99.33% |

These results are based on simulated data and do not represent validated real-world performance.

## Detection Results

### Version 1

![Initial Model](leak_detection_graph.png)

### Version 2

![Improved Model](leak_detection_v2.png)

## How to Run Locally

Clone the repository:

```bash
git clone https://github.com/Vedi01/JalRakshak-AI.git
cd JalRakshak-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the dashboard:

```bash
python -m streamlit run dashboard.py
```

## Future Development

- ESP32 integration
- Physical water flow and tank level sensors
- Real-time data collection
- Automated maintenance notifications
- Campus pilot testing
- Water savings estimation

## Limitations

The current prototype uses simulated sensor data. Suspected leaks require human verification. Real-world sensor testing and independent model validation are pending.

## Development Approach

AI-assisted coding tools were used during development, debugging and documentation.

## Developer

**Arun Bedi**

B.Tech Biotechnology  
Kanpur Institute of Technology

This project is an independent learning initiative exploring artificial intelligence, IoT and environmental sustainability.

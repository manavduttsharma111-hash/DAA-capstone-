# SwiftRoute — Smart Courier Delivery & Route Optimization System

Individual DAA capstone project.

- Student: Niriksha Tiwari
- Roll No.: 2501730353
- Faculty Guide: Mrs. Ritu Devi

## Features
1. Overview dashboard with parcel statistics and charts
2. Merge Sort for deadline and priority sorting
3. 0/1 Knapsack using dynamic programming
4. Dijkstra shortest path calculation
5. Nearest Neighbor multi-stop route planning
6. Network route visualization

## Run on Windows
Open PowerShell in this folder:

```powershell
py -m pip install -r requirements.txt
py -m streamlit run main.py
```

Open the local URL shown in the terminal, normally http://localhost:8501.

## Performance analysis
```powershell
py performance.py
```
The chart is saved in `screenshots/performance_comparison.png`.

## Structure
- `main.py`: Streamlit user interface
- `sorting.py`: Merge Sort and parcel CSV loader
- `knapsack.py`: 0/1 Knapsack dynamic programming
- `graph.py`: Graph loader, Dijkstra and path reconstruction
- `route_optimizer.py`: Nearest Neighbor route heuristic
- `performance.py`: timing comparison and chart
- `data/`: sample CSV datasets

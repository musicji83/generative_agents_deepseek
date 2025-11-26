#!/bin/bash

echo "🧹 Cleaning Python cache..."
find . -name "*.pyc" -delete
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null

echo "🔄 Activating conda environment..."
source ~/miniconda3/etc/profile.d/conda.sh
conda activate Neuro_Agent_Accelator

echo "🚀 Starting simulation..."
cd /Users/link4eeg/Downloads/Research/NeuroTime_Sandbox/generative_agents/reverie/backend_server
python reverie.py